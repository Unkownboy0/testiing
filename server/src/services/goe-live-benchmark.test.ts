import { afterEach, expect, it, vi } from "vitest";
import { runGoeLiveBenchmark } from "./goe-live-benchmark.js";

afterEach(() => vi.unstubAllGlobals());

it("compares identical model settings and leaves unavailable token fields null", async () => {
  const provider = vi.fn<typeof fetch>()
    .mockResolvedValueOnce(Response.json({
      model: "pinned-model",
      choices: [{ finish_reason: "stop", message: { content: "2380" } }],
      usage: { prompt_tokens: 120, completion_tokens: 2, total_tokens: 122 },
    }, { headers: { "x-request-id": "baseline-id" } }))
    .mockResolvedValueOnce(Response.json({
      model: "pinned-model",
      choices: [{ finish_reason: "stop", message: { content: "2380" } }],
      usage: { prompt_tokens: 80, completion_tokens: 2, total_tokens: 82 },
    }));
  vi.stubGlobal("fetch", provider);

  const result = await runGoeLiveBenchmark("test-only-key", "pinned-model", new AbortController().signal, 512);
  const [baseline, optimized] = provider.mock.calls.map(([, init]) => JSON.parse(String(init?.body)));
  expect(baseline.model).toBe(optimized.model);
  expect(baseline.max_completion_tokens).toBe(512);
  expect(optimized.max_completion_tokens).toBe(512);
  expect(baseline.messages[0].content.length).toBeGreaterThan(optimized.messages[0].content.length);
  expect(result.baseline).toMatchObject({ requestId: "baseline-id", exactAnswerPassed: true, cachedInputTokens: null });
  expect(result.optimized.exactAnswerPassed).toBe(true);
  expect(result.savings.totalUsagePercent).toBeCloseTo(100 * 40 / 122);
});
