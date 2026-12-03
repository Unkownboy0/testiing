# GOE live provider benchmark

Status: **Incomplete. No live provider evidence recorded.**

An approved live attempt through Geetorus used the saved OpenAI API connection, the requested model `gpt-5.6-sol`, and a 512-token output cap. OpenAI returned HTTP 401 (`token_invalidated`) on the baseline request. The optimized request did not run, and no token usage or quality result was returned. Reconnect the API credential before attempting another comparison.

The benchmark endpoint accepts optional `maxOutputTokens` (1–32768). When present, it forwards the same `max_completion_tokens` to both requests. This is a per-request output cap, and the exact-answer check still determines whether the task completed successfully. LM Studio supports an optional positive integer `maxOutputTokens` in its adapter configuration, sent as `max_tokens`. Ollama uses its existing `numPredict` setting. These controls do not cover model calls made internally by external CLI or gateway runtimes.

The task cost summary aggregates recorded cost events across the issue tree, including retry and subagent runs when their events are linked to an issue in that tree. It separately reports the number of started runs with no linked cost event in scope. This count does not establish complete provider telemetry for runs that have at least one recorded event.

The Geetorus backend exposes `POST /api/companies/:companyId/ai-connections/goe-benchmark` with JSON `{ "agentId": "<company agent UUID>", "model": "<pinned OpenAI model>" }`. Use an authenticated company session. Save an OpenAI API key through Geetorus's existing AI Connections flow, set it as the caller's personal OpenAI default, and grant its use to the selected agent or company. The route resolves the key through the existing connection and secrets services. ChatGPT subscription credentials are rejected before key resolution.

The endpoint sends two independent requests to OpenAI Chat Completions for scenario `settled-cents-v1`. Both use the same requested model and settings. The task is to sum the cents of settled rows among 40 synthetic records. The local reference answer is 2380. The baseline sends formatted JSON and repeated instructions. The optimized prompt uses the shared GOE compiler and JSON compactor. The response returns timestamps, request IDs, provider token counts (or null), and an exact-answer check. Percentages require matching resolved models and the relevant counts. Cached tokens remain in provider totals, and these totals are usage rather than an invoice.

The new endpoint has not been executed against a configured provider in this session. No usable API credential was confirmed. Provider access, authorization end to end, streaming, tools, persistence, pricing, dashboard, additional scenarios, and export files remain unverified or unimplemented.

Run the test-only transport check with `pnpm exec vitest run server/src/services/goe-live-benchmark.test.ts`. Mock usage in that test is not benchmark evidence.
