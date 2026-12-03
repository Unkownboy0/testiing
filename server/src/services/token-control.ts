/**
 * Universal, model-agnostic token-control middleware.
 *
 * Compresses verbose context payloads (logs, repeated lines, large JSON/text
 * fields, and redundant whitespace) and attaches a concise-output directive
 * before any adapter (`claude-local`, `codex-local`, `gemini-local`,
 * `ollama-local`, `lmstudio-local`, `openclaw-gateway`, etc.) is invoked.
 */

export interface TokenControlStats {
  enabled: boolean;
  originalChars: number;
  compressedChars: number;
  savedPercent: number;
}

export interface TokenControlOptions {
  enabled?: boolean;
  maxStringChars?: number;
  maxArrayItems?: number;
}

const DEFAULT_MAX_STRING_CHARS = 4000;
const DEFAULT_MAX_ARRAY_ITEMS = 25;

export const CONCISE_OUTPUT_DIRECTIVE =
  "Be concise. Omit conversational filler. Preserve exact code, file paths, and error details.";

/**
 * Collapse repeated consecutive lines (common in build/test/CLI logs) and
 * trim excessive blank lines while keeping stack traces and code intact.
 */
export function compressTextPayload(
  input: string,
  maxChars: number = DEFAULT_MAX_STRING_CHARS,
): string {
  if (!input || input.length <= 200) return input;

  const lines = input.split(/\r?\n/);
  const deduped: string[] = [];
  let prevLine: string | null = null;
  let repeatCount = 0;

  for (const rawLine of lines) {
    const line = rawLine.trimEnd();
    if (line === "" && prevLine === "") {
      continue;
    }
    if (line === prevLine && line.length > 0) {
      repeatCount += 1;
      continue;
    }
    if (repeatCount > 0) {
      deduped.push(`... (repeated ${repeatCount} more time${repeatCount === 1 ? "" : "s"})`);
      repeatCount = 0;
    }
    deduped.push(line);
    prevLine = line;
  }

  if (repeatCount > 0) {
    deduped.push(`... (repeated ${repeatCount} more time${repeatCount === 1 ? "" : "s"})`);
  }

  let result = deduped.join("\n").trim();

  if (result.length > maxChars) {
    const headChars = Math.floor(maxChars * 0.65);
    const tailChars = Math.floor(maxChars * 0.30);
    const omitted = result.length - headChars - tailChars;
    result = `${result.slice(0, headChars)}\n\n... [${omitted} chars omitted for token budget] ...\n\n${result.slice(-tailChars)}`;
  }

  return result;
}

function compressValue(
  value: unknown,
  maxStringChars: number,
  maxArrayItems: number,
  depth: number = 0,
): unknown {
  if (depth > 8 || value === null || value === undefined) return value;

  if (typeof value === "string") {
    return compressTextPayload(value, maxStringChars);
  }

  if (Array.isArray(value)) {
    const sliced =
      value.length > maxArrayItems
        ? [
            ...value.slice(0, Math.floor(maxArrayItems * 0.4)),
            `... [${value.length - maxArrayItems} items omitted for token budget] ...`,
            ...value.slice(-Math.ceil(maxArrayItems * 0.6)),
          ]
        : value;
    return sliced.map((item) =>
      compressValue(item, maxStringChars, maxArrayItems, depth + 1),
    );
  }

  if (typeof value === "object") {
    const out: Record<string, unknown> = {};
    for (const [k, v] of Object.entries(value as Record<string, unknown>)) {
      out[k] = compressValue(v, maxStringChars, maxArrayItems, depth + 1);
    }
    return out;
  }

  return value;
}

function estimateChars(value: unknown): number {
  try {
    return JSON.stringify(value)?.length ?? 0;
  } catch {
    return 0;
  }
}

/**
 * Apply universal token control to an adapter's `context` object.
 * Mutates a shallow copy and returns both the compressed context and stats.
 */
export function applyUniversalTokenControl(
  context: Record<string, unknown>,
  options: TokenControlOptions = {},
): { context: Record<string, unknown>; stats: TokenControlStats } {
  const envEnabled = process.env.GEETORUS_TOKEN_CONTROL_ENABLED;
  const enabled =
    options.enabled ?? (envEnabled ? envEnabled !== "false" && envEnabled !== "0" : true);

  if (!enabled) {
    const size = estimateChars(context);
    return {
      context,
      stats: { enabled: false, originalChars: size, compressedChars: size, savedPercent: 0 },
    };
  }

  const maxStringChars = options.maxStringChars ?? DEFAULT_MAX_STRING_CHARS;
  const maxArrayItems = options.maxArrayItems ?? DEFAULT_MAX_ARRAY_ITEMS;

  const originalChars = estimateChars(context);
  const compressed = compressValue(context, maxStringChars, maxArrayItems) as Record<
    string,
    unknown
  >;

  if (!compressed.geetorusTokenControlDirective) {
    compressed.geetorusTokenControlDirective = CONCISE_OUTPUT_DIRECTIVE;
  }

  const compressedChars = estimateChars(compressed);
  const savedPercent =
    originalChars > 0
      ? Math.max(0, Math.round(((originalChars - compressedChars) / originalChars) * 100))
      : 0;

  return {
    context: compressed,
    stats: {
      enabled: true,
      originalChars,
      compressedChars,
      savedPercent,
    },
  };
}
