import { compactToolJson, compilePromptSections, readGoeOptions } from "@geetorusai/goe";

export class GoeBenchmarkProviderError extends Error {
  constructor(readonly status: number, readonly code: string | null) {
    super(`OpenAI returned HTTP ${status}${code ? ` (${code})` : ""}`);
  }
}

export async function runGoeLiveBenchmark(apiKey: string, model: string, signal: AbortSignal, maxOutputTokens?: number) {
  const rows = Array.from({ length: 40 }, (_, id) => ({ id, cents: 100 + id, settled: id % 2 === 0 }));
  const expected = rows.filter((row) => row.settled).reduce((sum, row) => sum + row.cents, 0);
  const instructions = "Sum the cents of only the settled rows. Return only the integer.";
  const source = JSON.stringify(rows, null, 2);

  async function run(enabled: boolean) {
    const options = readGoeOptions({ GEETORUS_GOE_ENABLED: String(enabled) });
    const preparationStart = performance.now();
    const prompt = compilePromptSections([instructions, instructions, compactToolJson(source, options)], "\n\n", options);
    const preparationMs = performance.now() - preparationStart;
    const requestedAt = new Date().toISOString();
    const requestStart = performance.now();
    const response = await fetch("https://api.openai.com/v1/chat/completions", {
      method: "POST",
      headers: { Authorization: `Bearer ${apiKey}`, "Content-Type": "application/json" },
      redirect: "error",
      signal: AbortSignal.any([signal, AbortSignal.timeout(120_000)]),
      body: JSON.stringify({
        model,
        messages: [{ role: "user", content: prompt }],
        ...(maxOutputTokens === undefined ? {} : { max_completion_tokens: maxOutputTokens }),
      }),
    });
    if (!response.ok) {
      // Surface only OpenAI's machine-readable error code (e.g. insufficient_quota,
      // invalid_api_key, model_not_found). Never echo the message body, which can
      // quote request details.
      const code = await response.json().then(
        (b: { error?: { code?: unknown; type?: unknown } }) => b?.error?.code ?? b?.error?.type,
        () => null,
      );
      throw new GoeBenchmarkProviderError(
        response.status,
        typeof code === "string" && /^[a-z0-9_.-]{1,64}$/iu.test(code) ? code : null,
      );
    }
    const body = await response.json();
    const count = (value: unknown) => typeof value === "number" && Number.isSafeInteger(value) && value >= 0 ? value : null;
    return {
      enabled,
      model: typeof body.model === "string" ? body.model : null,
      requestId: response.headers.get("x-request-id"),
      requestedAt,
      completedAt: new Date().toISOString(),
      preparationMs,
      latencyMs: performance.now() - requestStart,
      inputTokens: count(body.usage?.prompt_tokens),
      outputTokens: count(body.usage?.completion_tokens),
      cachedInputTokens: count(body.usage?.prompt_tokens_details?.cached_tokens),
      reasoningTokens: count(body.usage?.completion_tokens_details?.reasoning_tokens),
      totalTokens: count(body.usage?.total_tokens),
      exactAnswerPassed: body.choices?.[0]?.finish_reason === "stop" &&
        body.choices?.[0]?.message?.content?.trim() === String(expected),
    };
  }

  const baseline = await run(false);
  const optimized = await run(true);
  const comparable = Boolean(baseline.model && baseline.model === optimized.model);
  const savings = (before: number | null, after: number | null) =>
    comparable && before !== null && before > 0 && after !== null ? 100 * (before - after) / before : null;
  return {
    scenario: "settled-cents-v1",
    provider: "openai",
    requestedModel: model,
    maxOutputTokens: maxOutputTokens ?? null,
    baseline,
    optimized,
    savings: {
      inputPercent: savings(baseline.inputTokens, optimized.inputTokens),
      outputPercent: savings(baseline.outputTokens, optimized.outputTokens),
      totalUsagePercent: savings(baseline.totalTokens, optimized.totalTokens),
    },
  };
}
