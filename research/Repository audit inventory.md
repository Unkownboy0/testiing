# Repository audit inventory

Audit target: https://github.com/Unkownboy0/testiing.git
Audit commit: 4094959d638d7bc3418ca961034d7de8f52c4489 (2026-10-28 07:35:44+05:30)
Audit date: 2026-10-29

## Access and integrity
- Public clone succeeded with `git clone --depth 1`; checkout is clean.
- Root README is only two lines (`README.md:1-2`) and does not describe the product.
- The product code is under `geetorusai/`; the repository also contains generated audit artifacts and a pre-existing `GeetorusAI_Complete_Product_Audit.pptx`. Those artifacts were not treated as evidence.
- No source files were modified. Dependencies were not installed because `geetorusai/node_modules` is absent and the requested task was research-only.
- Runtime available in audit environment: Node v22.23.4 and pnpm 11.25.0, while `geetorusai/package.json:99-102` requires Node >=24.11.0 and pnpm 9.15.4. Therefore runtime tests/builds were not executed; CI configuration was inspected statically.

## Scale snapshot (repository facts, not performance claims)
- `geetorusai/server/src`: 1,541 files; `server/src/__tests__`: 627 files.
- `geetorusai/ui/src`: 1,705 files; `ui/src/pages`: 319 files.
- `geetorusai/packages/adapters`: 384 files across 14 adapter directories.
- `geetorusai/packages/db/src/migrations`: 422 files.
- `geetorusai/packages/geetorus-runner`: 846 files.
- 2,179 test/spec files under `geetorusai` by filename convention.

## Evidence classification
- Verified implemented: source/test/manifest evidence exists in the inspected checkout.
- Partially implemented: source exists but docs/tests describe limits, future phases, or runtime-dependent support.
- Planned/documented only: claim appears in docs/specs without matching implementation evidence found in the inspected paths.
- Not found: targeted search found no relevant implementation in accessible files.
- Unable to verify: runtime execution or external/private systems were not available.

## Key verified implementation evidence
- App wiring and broad API surface: `geetorusai/server/src/app.ts:1-183`, routes include approvals, secrets, memory, costs, adapters, model discovery, tools, environments, execution workspaces.
- Heartbeat orchestration and persistence imports: `geetorusai/server/src/services/heartbeat.ts:1-260`; imports heartbeat runs/events, approvals, cost events, workspaces, native runtime and recovery modules.
- Budgets: `geetorusai/server/src/services/budgets.ts:38-75,143-165,213-258`; scope types company/agent/project, billed-cents observation, warning/hard-stop states, pause and cancel hooks.
- Approval workflow: `geetorusai/server/src/services/approvals.ts:11-18,44-86,117-210`; pending/revision_requested state machine, idempotent resolution, hire-agent activation, budget policy creation.
- Approval authorization and recovery boundary: `geetorusai/server/src/routes/approvals.ts:155-203`.
- Memory: `geetorusai/server/src/services/memory/hybrid-retriever.ts:13-107` and `injection-service.ts:16-115`; hybrid keyword/vector retrieval, scope filters, confidence weighting, token budget, untrusted-data tags and XML breakout sanitization.
- Memory schema/policies: `geetorusai/packages/db/src/schema/memory.ts:16-90`; company/project/agent/issue scopes, embeddings, usage accounting, `auto_save|require_approval|off`, token budget and similarity/dedup thresholds.
- Adapter/model flexibility: `geetorusai/server/src/adapters/registry.ts:12-170`; Claude, Codex, Cursor local/cloud, Gemini, Grok, Kimi, Hermes, OpenCode, OpenClaw gateway, Pi, Ollama, LM Studio, process and HTTP adapters; `model-discovery-service.ts:26-237` tests providers and caches discovered models.
- Local process sandbox: `geetorusai/packages/adapter-utils/src/local-process-sandbox.ts:7-32,121-165,230-260`; filesystem scope, read/write managed paths, deny/allowlist network, exact-host parsing, proxy enforcement.
- Runner protocol/recovery: `geetorusai/packages/geetorus-runner/docs/architecture.md:39-74,155-215` and `docs/durable-recovery.md:3-13,60-103,118-230`; contract boundaries, Rust supervisor, durable outbox/ACKs, authenticated encrypted transport, atomic private state, restart/reconciliation. Docs explicitly say production bridge over wss remains a separately reviewed deployment phase.
- Tests/CI: `geetorusai/package.json:23-89` declares Vitest, Playwright, Promptfoo, typecheck, visual tests, E2E, release smoke, chaos/recovery evals; docs claim a multi-tier matrix in `docs/product-complete/14-testing-and-verification.md:1-64`. CI workflows under `geetorusai/.github/workflows/` include PR, release, release-smoke, runner chaos, full-stack E2E, live eval, visual regression, Storybook deploy, and lockfile refresh.
- Security/secrets: `geetorusai/server/src/config.ts` has secret-provider configuration and strict mode; `geetorusai/server/src/services/workspace-file-resources.ts:317-324` denies common secret files; `geetorusai/server/src/auth/agent-auth-jwt.ts` implements per-company key derivation and legacy fallback; `geetorusai/SECURITY.md:1-9` is a vulnerability-reporting policy only.

## Verification limitations
- No dependency installation, build, unit test, E2E test, live provider call, browser run, database migration run, or deployment smoke test was executed in this environment.
- The repository is a shallow clone; historical branches/commits beyond the fetched commit were not audited.
- Private evaluator repositories and production infrastructure referenced by CI were not accessible.
- Some documentation claims are intentionally aspirational or describe future/experimental boundaries; they are classified separately from executable source evidence.
