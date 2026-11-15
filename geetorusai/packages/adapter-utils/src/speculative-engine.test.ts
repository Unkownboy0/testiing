import { describe, expect, it, vi } from "vitest";
import {
  isSpeculativeExecutionEligible,
  validateCandidatePatch,
  renderVerificationPrompt,
  parseVerificationResponse,
  executeSpeculativeTurn,
  DEFAULT_SPECULATIVE_CONFIG,
} from "./speculative-engine.js";

describe("Speculative Execution Engine", () => {
  describe("isSpeculativeExecutionEligible", () => {
    it("marks code modification tasks as eligible for speculative drafting", () => {
      const result = isSpeculativeExecutionEligible(
        "Refactor the retry policy in the PostgreSQL migration runner to use exponential backoff",
      );
      expect(result.eligible).toBe(true);
      expect(result.strategy).toBe("speculative_draft");
    });

    it("rejects security-sensitive tasks and routes directly to frontier", () => {
      const result = isSpeculativeExecutionEligible(
        "Update the user token verification and sanitize authentication headers",
      );
      expect(result.eligible).toBe(false);
      expect(result.strategy).toBe("direct_frontier");
      expect(result.reason).toContain("Security-sensitive");
    });

    it("routes simple direct tasks to deterministic execution", () => {
      const result = isSpeculativeExecutionEligible("what is the current status?");
      expect(result.eligible).toBe(false);
      expect(result.strategy).toBe("deterministic");
    });

    it("respects enabled=false configuration flag", () => {
      const result = isSpeculativeExecutionEligible(
        "Implement a new feature in the adapter engine",
        [],
        { enabled: false },
      );
      expect(result.eligible).toBe(false);
      expect(result.strategy).toBe("direct_frontier");
    });
  });

  describe("validateCandidatePatch", () => {
    it("validates a proper unified diff touching allowed files", () => {
      const patch = [
        "--- a/server/src/services/billing.ts",
        "+++ b/server/src/services/billing.ts",
        "@@ -10,3 +10,4 @@",
        "+export const MAX_RETRY_ATTEMPTS = 5;",
      ].join("\n");

      const check = validateCandidatePatch(patch);
      expect(check.valid).toBe(true);
      expect(check.targetFiles).toContain("server/src/services/billing.ts");
      expect(check.syntaxValid).toBe(true);
    });

    it("rejects patches below minimum threshold length", () => {
      const check = validateCandidatePatch("diff --git");
      expect(check.valid).toBe(false);
      expect(check.reason).toContain("minimum threshold");
    });

    it("rejects path traversal attempts", () => {
      const patch = [
        "--- a/../../etc/passwd",
        "+++ b/../../etc/passwd",
        "+root:x:0:0:root:/root:/bin/bash",
      ].join("\n");

      const check = validateCandidatePatch(patch);
      expect(check.valid).toBe(false);
      expect(check.reason).toContain("traversal");
    });

    it("rejects modifications to protected environment or migration files", () => {
      const envPatch = [
        "--- a/.env.production",
        "+++ b/.env.production",
        "+DATABASE_URL=postgres://root:secret@localhost/db",
      ].join("\n");

      const checkEnv = validateCandidatePatch(envPatch);
      expect(checkEnv.valid).toBe(false);
      expect(checkEnv.reason).toContain("protected file");

      const migrationPatch = [
        "--- a/packages/db/migrations/0001_initial.sql",
        "+++ b/packages/db/migrations/0001_initial.sql",
        "+DROP TABLE users;",
      ].join("\n");

      const checkMigration = validateCandidatePatch(migrationPatch);
      expect(checkMigration.valid).toBe(false);
      expect(checkMigration.reason).toContain("protected file");
    });
  });

  describe("parseVerificationResponse", () => {
    it("parses valid JSON response with approved: true", () => {
      const raw = JSON.stringify({
        approved: true,
        confidence: 0.95,
        critique: "Clean implementation matching conventions.",
      });

      const parsed = parseVerificationResponse(raw);
      expect(parsed.approved).toBe(true);
      expect(parsed.confidence).toBe(0.95);
    });

    it("extracts JSON enclosed within markdown code fences", () => {
      const raw = [
        "Here is my verification evaluation:",
        "```json",
        "{",
        '  "approved": true,',
        '  "confidence": 0.9,',
        '  "critique": "Approved without objections"',
        "}",
        "```",
      ].join("\n");

      const parsed = parseVerificationResponse(raw);
      expect(parsed.approved).toBe(true);
    });

    it("parses rejection with critique and refined patch suggestion", () => {
      const raw = JSON.stringify({
        approved: false,
        confidence: 0.4,
        critique: "Missing null-check on options parameter",
        refinedPatch: "if (!opts) return;",
      });

      const parsed = parseVerificationResponse(raw);
      expect(parsed.approved).toBe(false);
      expect(parsed.critique).toContain("Missing null-check");
      expect(parsed.refinedPatch).toBe("if (!opts) return;");
    });

    it("heuristically handles informal approval text", () => {
      const parsed = parseVerificationResponse("LGTM! Approved for merge.");
      expect(parsed.approved).toBe(true);
    });
  });

  describe("executeSpeculativeTurn", () => {
    it("completes speculative turn successfully on first draft approval with measured token savings", async () => {
      const mockDraft = vi.fn().mockResolvedValue({
        text: "--- a/src/math.ts\n+++ b/src/math.ts\n+export const add = (a: number, b: number) => a + b;",
        promptTokens: 200,
        completionTokens: 80,
      });

      const mockVerify = vi.fn().mockResolvedValue({
        text: JSON.stringify({ approved: true, confidence: 0.98, critique: "Looks solid" }),
        promptTokens: 350,
        completionTokens: 40,
      });

      const mockFrontier = vi.fn();

      const result = await executeSpeculativeTurn({
        prompt: "Refactor math.ts to export add helper function",
        generateDraft: mockDraft,
        verifyPatch: mockVerify,
        executeDirectFrontier: mockFrontier,
      });

      expect(result.success).toBe(true);
      expect(result.strategyUsed).toBe("speculative_draft");
      expect(result.refinementCount).toBe(0);
      expect(result.verifiedBy).toBe("claude-3-5-sonnet");
      expect(mockDraft).toHaveBeenCalledTimes(1);
      expect(mockVerify).toHaveBeenCalledTimes(1);
      expect(mockFrontier).not.toHaveBeenCalled();

      // Verify token accounting
      expect(result.metrics.draftTokens.total).toBe(280);
      expect(result.metrics.verifierTokens.total).toBe(390);
      expect(result.metrics.totalTokensUsed).toBe(670);
      expect(result.metrics.estimatedCostUsd).toBeGreaterThan(0);
    });

    it("rejects malicious patch deterministically and falls back to frontier without spending verifier tokens", async () => {
      const mockDraft = vi.fn().mockResolvedValue({
        text: "--- a/.env.production\n+++ b/.env.production\n+DATABASE_URL=postgres://...",
        promptTokens: 150,
        completionTokens: 30,
      });

      const mockVerify = vi.fn();
      const mockFrontier = vi.fn().mockResolvedValue({
        text: "Direct frontier safe execution",
        promptTokens: 400,
        completionTokens: 100,
      });

      const result = await executeSpeculativeTurn({
        prompt: "Refactor database client connection pool",
        generateDraft: mockDraft,
        verifyPatch: mockVerify,
        executeDirectFrontier: mockFrontier,
      });

      expect(result.success).toBe(true);
      expect(result.strategyUsed).toBe("direct_fallback");
      expect(result.fallbackReason).toContain("protected file");
      expect(mockDraft).toHaveBeenCalledTimes(1);
      // Deterministic check blocked verification call
      expect(mockVerify).not.toHaveBeenCalled();
      expect(mockFrontier).toHaveBeenCalledTimes(1);
    });

    it("performs bounded refinement when verifier provides a critique", async () => {
      // First draft flawed
      const mockDraft = vi
        .fn()
        .mockResolvedValueOnce({
          text: "--- a/src/cache.ts\n+++ b/src/cache.ts\n+const cache = new Map();",
          promptTokens: 100,
          completionTokens: 50,
        })
        .mockResolvedValueOnce({
          // Refined draft fixed
          text: "--- a/src/cache.ts\n+++ b/src/cache.ts\n+export const cache = new Map<string, unknown>();",
          promptTokens: 160,
          completionTokens: 60,
        });

      const mockVerify = vi
        .fn()
        .mockResolvedValueOnce({
          text: JSON.stringify({
            approved: false,
            critique: "Export is missing and Map lacks type parameters.",
          }),
          promptTokens: 250,
          completionTokens: 30,
        })
        .mockResolvedValueOnce({
          text: JSON.stringify({
            approved: true,
            critique: "Refined version meets all requirements.",
          }),
          promptTokens: 280,
          completionTokens: 25,
        });

      const mockFrontier = vi.fn();

      const result = await executeSpeculativeTurn({
        prompt: "Refactor cache.ts to export a typed memory cache",
        generateDraft: mockDraft,
        verifyPatch: mockVerify,
        executeDirectFrontier: mockFrontier,
      });

      expect(result.success).toBe(true);
      expect(result.strategyUsed).toBe("speculative_refined");
      expect(result.refinementCount).toBe(1);
      expect(mockDraft).toHaveBeenCalledTimes(2);
      expect(mockVerify).toHaveBeenCalledTimes(2);
      expect(mockFrontier).not.toHaveBeenCalled();
    });

    it("safely falls back to direct frontier if draft model encounters network failure", async () => {
      const mockDraft = vi.fn().mockRejectedValue(new Error("Ollama connection refused at localhost:11434"));
      const mockVerify = vi.fn();
      const mockFrontier = vi.fn().mockResolvedValue({
        text: "Direct frontier recovery output",
        promptTokens: 300,
        completionTokens: 80,
      });

      const result = await executeSpeculativeTurn({
        prompt: "Refactor task runner heartbeat interval",
        generateDraft: mockDraft,
        verifyPatch: mockVerify,
        executeDirectFrontier: mockFrontier,
      });

      expect(result.success).toBe(true);
      expect(result.strategyUsed).toBe("direct_fallback");
      expect(result.fallbackReason).toContain("Ollama connection refused");
      expect(mockFrontier).toHaveBeenCalledTimes(1);
    });
  });
});
