import assert from "node:assert/strict";
import { performance } from "node:perf_hooks";
import { compactToolJson, compilePromptSections, readGoeOptions } from "../packages/goe/src/index.ts";

const model = process.env.GEETORUS_GOE_BENCHMARK_MODEL;
const apiKey = process.env.OPENAI_API_KEY;
if (!model || !apiKey) {
  console.error("Set GEETORUS_GOE_BENCHMARK_MODEL to a pinned OpenAI model and provide OPENAI_API_KEY.");
  process.exit(2);
}

// Send synthetic data only. The quality check uses the result of local computation.
const rows = Array.from({ length: 40 }, (_, id) => ({ id, cents: 100 + id, settled: id % 2 === 0 }));
const expected = rows.filter((row) => row.settled).reduce((sum, row) => sum + row.cents, 0);
const instructions = "Sum the cents of only the settled rows. Return only the integer.";

async function run(enabled) {
  const options = readGoeOptions({ GEETORUS_GOE_ENABLED: String(enabled) });
  const preparationStart = performance.now();
  const payload = compactToolJson(JSON.stringify(rows, null, 2), options);
  const prompt = compilePromptSections([instructions, instructions, payload], "\n\n", options);
  const preparationMs = performance.now() - preparationStart;
  const requestStart = performance.now();
  const response = await fetch("https://api.openai.com/v1/chat/completions", {
    method: "POST",
    headers: { authorization: `Bearer ${apiKey}`, "content-type": "application/json" },
    body: JSON.stringify({ model, messages: [{ role: "user", content: prompt }] }),
    signal: AbortSignal.timeout(120_000),
  });
  if (!response.ok) throw new Error(`Provider HTTP ${response.status}`);
  const body = await response.json();
  assert.equal(body.choices?.[0]?.finish_reason, "stop", "The response must finish normally");
  const answer = body.choices?.[0]?.message?.content?.trim();
  assert.equal(answer, String(expected), "The model must return the correct total");
  const usage = body.usage;
  for (const count of [usage?.prompt_tokens, usage?.completion_tokens, usage?.total_tokens]) {
    assert.ok(Number.isSafeInteger(count) && count >= 0, "Provider usage is required");
  }
  return {
    model: body.model,
    inputTokens: usage.prompt_tokens,
    outputTokens: usage.completion_tokens,
    cachedInputTokens: usage.prompt_tokens_details?.cached_tokens ?? null,
    reasoningTokens: usage.completion_tokens_details?.reasoning_tokens ?? null,
    totalTokens: usage.total_tokens,
    preparationMs,
    requestMs: performance.now() - requestStart,
    exactAnswerPassed: true,
  };
}

const baseline = await run(false);
const optimized = await run(true);
assert.ok(baseline.model && baseline.model === optimized.model, "Resolved models must match");
assert.ok(baseline.totalTokens > 0);
console.log(JSON.stringify({
  baseline,
  optimized,
  providerReportedSavingsPercent: 100 * (baseline.totalTokens - optimized.totalTokens) / baseline.totalTokens,
}, null, 2));
