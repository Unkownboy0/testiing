import {
  analyzeTaskComplexity,
  deduplicateContextChunks,
  renderPonytailOptimizationMandate,
} from "./ponytail-optimizer.js";
import { excludePatternMatches } from "./exclude-patterns.js";

export interface SpeculativeExecutionConfig {
  enabled: boolean;
  draftModel: string;
  verifierModel: string;
  maxRefinements: number;
  minDraftLength: number;
  protectedFilePatterns: string[];
  draftCostPer1kTokens: number;
  verifierCostPer1kTokens: number;
  directCostPer1kTokens: number;
}

export const DEFAULT_SPECULATIVE_CONFIG: SpeculativeExecutionConfig = {
  enabled:
    typeof process === "undefined" ||
    process.env.GEETORUS_SPECULATIVE_EXECUTION_ENABLED !== "false",
  draftModel: "ollama/qwen2.5-coder:7b",
  verifierModel: "claude-3-5-sonnet",
  maxRefinements: 1,
  minDraftLength: 20,
  protectedFilePatterns: [
    ".env*",
    ".git/*",
    "*id_rsa*",
    "*.pem",
    "*token*",
    "packages/db/migrations/*",
  ],
  draftCostPer1kTokens: 0.0001,
  verifierCostPer1kTokens: 0.003,
  directCostPer1kTokens: 0.015,
};

export interface SpeculativeSuitability {
  eligible: boolean;
  reason: string;
  strategy: "speculative_draft" | "direct_frontier" | "deterministic";
}

export interface PatchValidationResult {
  valid: boolean;
  reason?: string;
  targetFiles: string[];
  syntaxValid: boolean;
}

export interface VerificationResult {
  approved: boolean;
  critique?: string;
  refinedPatch?: string;
  confidence?: number;
  tokensUsed?: { prompt: number; completion: number };
}

export interface SpeculativeExecutionMetrics {
  draftTokens: { prompt: number; completion: number; total: number };
  verifierTokens: { prompt: number; completion: number; total: number };
  fallbackTokens: { prompt: number; completion: number; total: number };
  totalTokensUsed: number;
  baselineFrontierTokensEstimate: number;
  tokensSaved: number;
  tokenSavingsPercent: number;
  estimatedCostUsd: number;
  estimatedSavingsUsd: number;
  durationMs: number;
}

export interface SpeculativeExecutionResult {
  success: boolean;
  strategyUsed: "speculative_draft" | "speculative_refined" | "direct_fallback" | "direct_frontier";
  finalOutput: string;
  refinementCount: number;
  verifiedBy?: string;
  metrics: SpeculativeExecutionMetrics;
  fallbackReason?: string;
}

export interface DraftModelInvocation {
  (prompt: string, model: string): Promise<{ text: string; promptTokens?: number; completionTokens?: number }>;
}

export interface VerifierModelInvocation {
  (prompt: string, model: string): Promise<{ text: string; promptTokens?: number; completionTokens?: number }>;
}

export interface DirectFrontierInvocation {
  (prompt: string, model: string): Promise<{ text: string; promptTokens?: number; completionTokens?: number }>;
}

export interface SpeculativeTurnParams {
  prompt: string;
  contextChunks?: string[];
  config?: Partial<SpeculativeExecutionConfig>;
  generateDraft: DraftModelInvocation;
  verifyPatch: VerifierModelInvocation;
  executeDirectFrontier: DirectFrontierInvocation;
}

function matchesProtectedPattern(file: string, pattern: string): boolean {
  if (excludePatternMatches(file, pattern)) {
    return true;
  }
  if (pattern.includes("*")) {
    const escaped = pattern
      .replace(/[.+?^${}()|[\]\\]/g, "\\$&")
      .replace(/\*/g, ".*");
    const regex = new RegExp(`^${escaped}$`, "i");
    const baseName = file.split(/[/\\]/).pop() || file;
    const baseRegex = new RegExp(`^${escaped}$`, "i");
    return regex.test(file) || baseRegex.test(baseName);
  }
  return false;
}

/**
 * Evaluates whether a prompt and context are suitable for speculative fast drafting.
 */
export function isSpeculativeExecutionEligible(
  prompt: string,
  contextChunks: string[] = [],
  customConfig?: Partial<SpeculativeExecutionConfig>,
): SpeculativeSuitability {
  const config = { ...DEFAULT_SPECULATIVE_CONFIG, ...customConfig };

  if (!config.enabled) {
    return {
      eligible: false,
      reason: "Speculative execution disabled via configuration (GEETORUS_SPECULATIVE_EXECUTION_ENABLED=false)",
      strategy: "direct_frontier",
    };
  }

  const analysis = analyzeTaskComplexity(prompt);

  if (analysis.isSecuritySensitive) {
    return {
      eligible: false,
      reason: "Security-sensitive operation requires direct frontier-model reasoning and strict gating",
      strategy: "direct_frontier",
    };
  }

  if (analysis.isSimple) {
    return {
      eligible: false,
      reason: "Simple query does not require speculative diff drafting or multi-stage verification",
      strategy: "deterministic",
    };
  }

  const suitableIntents = ["code_modification", "product_development", "testing_validation"];
  if (suitableIntents.includes(analysis.intent)) {
    return {
      eligible: true,
      reason: `Task intent '${analysis.intent}' is ideal for fast draft + smart verification`,
      strategy: "speculative_draft",
    };
  }

  return {
    eligible: false,
    reason: `Task intent '${analysis.intent}' prefers direct frontier execution`,
    strategy: "direct_frontier",
  };
}

/**
 * Performs deterministic pre-check on candidate patches without spending model tokens.
 */
export function validateCandidatePatch(
  diffOrCode: string,
  protectedPatterns: string[] = DEFAULT_SPECULATIVE_CONFIG.protectedFilePatterns,
  minDraftLength: number = DEFAULT_SPECULATIVE_CONFIG.minDraftLength,
): PatchValidationResult {
  if (!diffOrCode || diffOrCode.trim().length < minDraftLength) {
    return {
      valid: false,
      reason: "Patch content is empty or below minimum threshold length",
      targetFiles: [],
      syntaxValid: false,
    };
  }

  const targetFiles: string[] = [];
  const lines = diffOrCode.split(/\r?\n/);

  for (const line of lines) {
    const match = line.match(/^(\+\+\+|---)\s+[ab]\/(.*)$/);
    if (match && match[2] && match[2] !== "/dev/null") {
      const file = match[2].trim();
      if (!targetFiles.includes(file)) {
        targetFiles.push(file);
      }
    }
  }

  // Detect path traversal
  for (const file of targetFiles) {
    if (file.includes("..") || file.startsWith("/") || file.startsWith("\\")) {
      return {
        valid: false,
        reason: `Forbidden path traversal detected in patch: ${file}`,
        targetFiles,
        syntaxValid: false,
      };
    }

    // Check protected patterns
    for (const pattern of protectedPatterns) {
      if (matchesProtectedPattern(file, pattern)) {
        return {
          valid: false,
          reason: `Patch targets protected file matching '${pattern}': ${file}`,
          targetFiles,
          syntaxValid: false,
        };
      }
    }
  }

  // Basic structural syntax check (matching braces & parentheses)
  let openBraces = 0;
  let openParens = 0;
  for (const char of diffOrCode) {
    if (char === "{") openBraces++;
    else if (char === "}") openBraces = Math.max(0, openBraces - 1);
    else if (char === "(") openParens++;
    else if (char === ")") openParens = Math.max(0, openParens - 1);
  }

  // Large imbalances in closed code block indicates truncated response
  const syntaxValid = openBraces === 0 && openParens === 0;

  return {
    valid: true,
    targetFiles,
    syntaxValid,
  };
}

/**
 * Creates a focused verification prompt enforcing structured JSON evaluation.
 */
export function renderVerificationPrompt(
  taskPrompt: string,
  leanContext: string,
  draftPatch: string,
): string {
  return [
    "You are an independent senior verification model for GeetorusAI.",
    "Your objective: Validate the candidate solution proposed by a fast draft model against task requirements.",
    "",
    "### TASK REQUIREMENTS:",
    taskPrompt,
    "",
    "### CONTEXT SUMMARY:",
    leanContext || "(No extra context provided)",
    "",
    "### CANDIDATE PATCH / DRAFT:",
    "```",
    draftPatch,
    "```",
    "",
    "### EVALUATION CRITERIA:",
    "1. Correctness: Does it resolve the exact requirements without unintended regressions?",
    "2. Security: No secrets, injection, backdoors, or privilege escalations?",
    "3. Quality: Clean syntax, no dead code, follows project conventions?",
    "",
    "### OUTPUT FORMAT:",
    "You MUST respond ONLY with valid JSON conforming to this schema:",
    "{",
    '  "approved": boolean,',
    '  "confidence": number, // 0.0 to 1.0',
    '  "critique": string, // Explanation if rejected or approved with reservations',
    '  "refinedPatch": string | null // If minor fix needed, provide corrected code/patch, else null',
    "}",
  ].join("\n");
}

/**
 * Robustly parses structured verification output from model response.
 */
export function parseVerificationResponse(raw: string): VerificationResult {
  if (!raw) {
    return { approved: false, critique: "Empty verification response" };
  }

  try {
    // 1. Try finding JSON within markdown code blocks
    const jsonMatch = raw.match(/```(?:json)?\s*([\s\S]*?)\s*```/);
    const jsonCandidate = jsonMatch ? jsonMatch[1] : raw.trim();

    // 2. Locate first '{' and last '}'
    const firstBrace = jsonCandidate.indexOf("{");
    const lastBrace = jsonCandidate.lastIndexOf("}");

    if (firstBrace !== -1 && lastBrace !== -1 && lastBrace > firstBrace) {
      const parsed = JSON.parse(jsonCandidate.slice(firstBrace, lastBrace + 1));
      return {
        approved: Boolean(parsed.approved),
        critique: typeof parsed.critique === "string" ? parsed.critique : undefined,
        refinedPatch: typeof parsed.refinedPatch === "string" ? parsed.refinedPatch : undefined,
        confidence: typeof parsed.confidence === "number" ? parsed.confidence : 0.8,
      };
    }
  } catch {
    // Continue to heuristic fallbacks below
  }

  // Heuristic parsing if raw output was plain text approval
  const lower = raw.toLowerCase().trim();
  if (
    lower.includes('"approved": true') ||
    lower.includes('"approved":true') ||
    lower.startsWith("approved") ||
    lower.startsWith("lgtm") ||
    lower.includes("lgtm")
  ) {
    return { approved: true, confidence: 0.8 };
  }

  return {
    approved: false,
    critique: `Could not parse verification decision: ${raw.slice(0, 150)}...`,
  };
}

/**
 * Computes speculative execution metrics, token savings, and cost accounting.
 */
function calculateMetrics(
  draftTokens: { prompt: number; completion: number },
  verifierTokens: { prompt: number; completion: number },
  fallbackTokens: { prompt: number; completion: number },
  totalDurationMs: number,
  config: SpeculativeExecutionConfig,
): SpeculativeExecutionMetrics {
  const draftTotal = draftTokens.prompt + draftTokens.completion;
  const verifierTotal = verifierTokens.prompt + verifierTokens.completion;
  const fallbackTotal = fallbackTokens.prompt + fallbackTokens.completion;
  const totalTokens = draftTotal + verifierTotal + fallbackTotal;

  // Baseline estimate: if direct frontier was invoked for both prompt & completion
  const baselineFrontier = fallbackTotal > 0
    ? totalTokens
    : Math.max(draftTokens.prompt, 1) + Math.max(draftTokens.completion, 1);

  const baselineCostUsd = (baselineFrontier / 1000) * config.directCostPer1kTokens;

  const actualCostUsd =
    (draftTotal / 1000) * config.draftCostPer1kTokens +
    (verifierTotal / 1000) * config.verifierCostPer1kTokens +
    (fallbackTotal / 1000) * config.directCostPer1kTokens;

  const costSavingsUsd = Math.max(0, baselineCostUsd - actualCostUsd);
  const tokensSaved = fallbackTotal === 0 ? Math.max(0, baselineFrontier - verifierTotal) : 0;
  const tokenSavingsPercent = baselineFrontier > 0
    ? Math.round((tokensSaved / baselineFrontier) * 100)
    : 0;

  return {
    draftTokens: { ...draftTokens, total: draftTotal },
    verifierTokens: { ...verifierTokens, total: verifierTotal },
    fallbackTokens: { ...fallbackTokens, total: fallbackTotal },
    totalTokensUsed: totalTokens,
    baselineFrontierTokensEstimate: baselineFrontier,
    tokensSaved,
    tokenSavingsPercent,
    estimatedCostUsd: Number(actualCostUsd.toFixed(6)),
    estimatedSavingsUsd: Number(costSavingsUsd.toFixed(6)),
    durationMs: totalDurationMs,
  };
}

/**
 * Main execution pipeline:
 * Speculative Fast-Draft + Deterministic Pre-check + Smart Verification Engine
 */
export async function executeSpeculativeTurn(
  params: SpeculativeTurnParams,
): Promise<SpeculativeExecutionResult> {
  const startTime = Date.now();
  const config = { ...DEFAULT_SPECULATIVE_CONFIG, ...params.config };

  const draftTokens = { prompt: 0, completion: 0 };
  const verifierTokens = { prompt: 0, completion: 0 };
  const fallbackTokens = { prompt: 0, completion: 0 };

  // 1. Task classification & suitability check
  const suitability = isSpeculativeExecutionEligible(params.prompt, params.contextChunks, config);
  if (!suitability.eligible) {
    const directResult = await params.executeDirectFrontier(params.prompt, config.verifierModel);
    fallbackTokens.prompt += directResult?.promptTokens ?? 0;
    fallbackTokens.completion += directResult?.completionTokens ?? 0;

    const metrics = calculateMetrics(
      draftTokens,
      verifierTokens,
      fallbackTokens,
      Date.now() - startTime,
      config,
    );

    return {
      success: true,
      strategyUsed: "direct_frontier",
      finalOutput: directResult?.text ?? "",
      refinementCount: 0,
      metrics,
    };
  }

  // 2. Context optimization: deduplicate and compact
  const cleanChunks = deduplicateContextChunks(params.contextChunks ?? []);
  const ponytailMandate = renderPonytailOptimizationMandate();
  const leanContext = [
    ponytailMandate,
    ...cleanChunks,
  ].filter(Boolean).join("\n\n");

  const draftPrompt = [
    params.prompt,
    leanContext ? `\n\n### CONTEXT:\n${leanContext}` : "",
  ].join("");

  try {
    // 3. Draft generation with low-cost / local model
    const draftResponse = await params.generateDraft(draftPrompt, config.draftModel);
    draftTokens.prompt += draftResponse?.promptTokens ?? 0;
    draftTokens.completion += draftResponse?.completionTokens ?? 0;

    const candidateDraft = draftResponse?.text ?? "";

    // 4. Deterministic patch pre-check (0 frontier token spend)
    const patchCheck = validateCandidatePatch(
      candidateDraft,
      config.protectedFilePatterns,
      config.minDraftLength,
    );

    if (!patchCheck.valid) {
      // Deterministic validation failed -> fallback immediately
      const fallbackResult = await params.executeDirectFrontier(params.prompt, config.verifierModel);
      fallbackTokens.prompt += fallbackResult?.promptTokens ?? 0;
      fallbackTokens.completion += fallbackResult?.completionTokens ?? 0;

      const metrics = calculateMetrics(
        draftTokens,
        verifierTokens,
        fallbackTokens,
        Date.now() - startTime,
        config,
      );

      return {
        success: true,
        strategyUsed: "direct_fallback",
        finalOutput: fallbackResult?.text ?? "",
        refinementCount: 0,
        fallbackReason: patchCheck.reason,
        metrics,
      };
    }

    // 5. Smart Verification phase
    const verificationPrompt = renderVerificationPrompt(params.prompt, leanContext, candidateDraft);
    const verifierResponse = await params.verifyPatch(verificationPrompt, config.verifierModel);
    verifierTokens.prompt += verifierResponse?.promptTokens ?? 0;
    verifierTokens.completion += verifierResponse?.completionTokens ?? 0;

    const verification = parseVerificationResponse(verifierResponse?.text ?? "");

    // 6. Verification approved -> return immediately
    if (verification.approved) {
      const finalOutput = verification.refinedPatch || candidateDraft;
      const strategy = verification.refinedPatch ? "speculative_refined" : "speculative_draft";
      const metrics = calculateMetrics(
        draftTokens,
        verifierTokens,
        fallbackTokens,
        Date.now() - startTime,
        config,
      );

      return {
        success: true,
        strategyUsed: strategy,
        finalOutput,
        refinementCount: 0,
        verifiedBy: config.verifierModel,
        metrics,
      };
    }

    // 7. Verification rejected: controlled single-turn refinement if budget permits
    if (config.maxRefinements > 0 && verification.critique) {
      const refinementPrompt = [
        draftPrompt,
        "",
        "### PREVIOUS DRAFT CRITIQUE:",
        verification.critique,
        "",
        "Please provide the corrected patch addressing the critique precisely.",
      ].join("\n");

      const refinedDraftResponse = await params.generateDraft(refinementPrompt, config.draftModel);
      draftTokens.prompt += refinedDraftResponse?.promptTokens ?? 0;
      draftTokens.completion += refinedDraftResponse?.completionTokens ?? 0;

      const refinedText = refinedDraftResponse?.text ?? "";

      // Re-validate patch deterministically
      const secondCheck = validateCandidatePatch(refinedText, config.protectedFilePatterns);
      if (secondCheck.valid) {
        // Quick re-verification
        const reVerifyPrompt = renderVerificationPrompt(params.prompt, leanContext, refinedText);
        const reVerifyResponse = await params.verifyPatch(reVerifyPrompt, config.verifierModel);
        verifierTokens.prompt += reVerifyResponse?.promptTokens ?? 0;
        verifierTokens.completion += reVerifyResponse?.completionTokens ?? 0;

        const secondVerification = parseVerificationResponse(reVerifyResponse?.text ?? "");
        if (secondVerification.approved) {
          const finalOutput = secondVerification.refinedPatch || refinedText;
          const metrics = calculateMetrics(
            draftTokens,
            verifierTokens,
            fallbackTokens,
            Date.now() - startTime,
            config,
          );

          return {
            success: true,
            strategyUsed: "speculative_refined",
            finalOutput,
            refinementCount: 1,
            verifiedBy: config.verifierModel,
            metrics,
          };
        }
      }
    }

    // 8. Refinement failed or rejected -> fallback to direct frontier model
    const fallbackResult = await params.executeDirectFrontier(params.prompt, config.verifierModel);
    fallbackTokens.prompt += fallbackResult?.promptTokens ?? 0;
    fallbackTokens.completion += fallbackResult?.completionTokens ?? 0;

    const metrics = calculateMetrics(
      draftTokens,
      verifierTokens,
      fallbackTokens,
      Date.now() - startTime,
      config,
    );

    return {
      success: true,
      strategyUsed: "direct_fallback",
      finalOutput: fallbackResult?.text ?? "",
      refinementCount: 1,
      fallbackReason: verification.critique || "Verification rejected candidate draft",
      metrics,
    };
  } catch (err) {
    // Safe error boundary: Any network or inference failure falls back cleanly to direct frontier
    const fallbackResult = await params.executeDirectFrontier(params.prompt, config.verifierModel);
    fallbackTokens.prompt += fallbackResult?.promptTokens ?? 0;
    fallbackTokens.completion += fallbackResult?.completionTokens ?? 0;

    const metrics = calculateMetrics(
      draftTokens,
      verifierTokens,
      fallbackTokens,
      Date.now() - startTime,
      config,
    );

    return {
      success: true,
      strategyUsed: "direct_fallback",
      finalOutput: fallbackResult?.text ?? "",
      refinementCount: 0,
      fallbackReason: err instanceof Error ? err.message : String(err),
      metrics,
    };
  }
}
