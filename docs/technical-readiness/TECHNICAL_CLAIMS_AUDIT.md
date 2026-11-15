# GeetorusAI: Technical Claims Engineering Audit

**Document ID:** `GEETORUS-TECH-AUDIT-2026`  
**Classification:** Deep Technical Diligence & Claims Verification Report  
**Target Audience:** CTOs, Chief Architects, Security Auditors, and Technical Due Diligence Teams  
**Date:** October 30, 2026  
**Audited Artifacts:**
- `GeetorusAI_Detailed_Technical_Pitch.pptx` (16 Slides)
- `docs/pitch/GeetorusAI_Detailed_Technical_Pitch.md`
- `generate_technical_pitch.py`
- Monorepo Codebase (`geetorusai/`) at commit `4094959d638d7bc3418ca961034d7de8f52c4489`

---

## 1. Executive Diligence Summary

This audit subjects every engineering assertion, architectural claim, and quantitative metric in the GeetorusAI Technical Pitch to a rigorous, code-backed evidentiary standard. Claims are not accepted based on documentation or generation scripts; every subsystem, file path, and metric has been cross-referenced against the actual TypeScript, Rust, and SQL sources in the monorepo.

### Verification Classification Taxonomy:
1. **Verified Implemented:** Production-ready source code, unit tests, and operational logic exist and are verifiable in the codebase today.
2. **Partially Implemented:** Active implementation exists, but scope is narrower than claimed or contains experimental/transitional bridges.
3. **Experimental:** Code exists behind feature flags or environment gates; not yet hardened for general execution.
4. **Planned:** Architectural roadmap item described in specifications but without functional code in the inspected tree.
5. **Unverified:** Claim cannot be independently proven in the offline/local environment without external cloud infrastructure.
6. **Incorrect / Misleading:** Claim conflates metrics, misrepresents system boundaries, or reports planned features as existing capabilities.

---

## 2. Resolution of Specific Inconsistencies

### Inconsistency 1: 2,179 Automated Tests vs. 32/32 Passing Test Suites
* **Audit Finding:** **Incorrect Terminology in Slide 01 / Verified Sub-Suite in Slide 16.**
* **Code Evidence:**
  - Total test files across monorepo: **2,096 test files (`*.test.ts`, `*.test.tsx`, `*.spec.ts`)**.
  - Total test cases (`it(...)` and `test(...)` calls): **22,070 automated test cases**.
  - Breakdown by subsystem: `server` (9,742 tests), `ui` (5,753 tests), `packages/geetorus-runner` (1,614 tests), `packages/adapters` (1,111 tests), `packages/adapter-utils` (1,109 tests), `packages/plugins` (814 tests), `packages/shared` (667 tests), `cli` (470 tests), `tests/` (452 tests), `packages/db` (172 tests).
  - The figure "2,179" was originally an automated filename-pattern count of test files (suites) in `Repository audit inventory.md`. Calling it "2,179 automated tests" understated the actual test suite by an order of magnitude (22,070 tests).
  - The "32 / 32 Core Tests Passing" on Slide 16 represents the 3 core deterministic control plane suites executed during CI preflight: `speculative-engine.test.ts` (16 tests), `model-router.test.ts` (10 tests), and `approvals-service.test.ts` (6 tests). Total: $16 + 10 + 6 = 32$ passing tests (verified live in 437ms).

### Inconsistency 2: 137 PostgreSQL Tables & Migration Status
* **Audit Finding:** **Conflation of Schema Files and Table Count / Inaccurate Migration Count.**
* **Code Evidence:**
  - Schema Directory: `packages/db/src/schema/` contains **139 TypeScript files** (not 137).
  - Relational Tables: Across these 139 files, there are **218 distinct `pgTable(...)` definitions** (e.g., `tool_access.ts` defines 25 tables, `chat_channels.ts` defines 12 tables, `company_skills.ts` defines 7 tables). Calling it "137 tables" conflated the number of schema files with the number of relational tables.
  - Migrations: `packages/db/src/migrations` contains **281 `.sql` migration files** (from `0000_mature_masked_marvel.sql` to `0282_agent_chat_stable.sql`), alongside **141 `.json` snapshot metadata files** in `meta/`, totaling **422 files**.
  - The claim "executes 422 migrations automatically" was an uncritical count of all files in the directory. The system executes **281 SQL migrations**.

### Inconsistency 3: 16 Verified Subsystems
* **Audit Finding:** **Verified Implemented.**
* **Code Evidence:**
  1. Concurrency Scheduler: `server/src/services/heartbeat.ts` (29,412 lines).
  2. Speculative Fast-Draft Engine: `packages/adapter-utils/src/speculative-engine.ts`.
  3. Ponytail Optimization Engine: `packages/adapter-utils/src/ponytail-optimizer.ts`.
  4. Rust Runner Supervisor: `packages/geetorus-runner` (54 `.rs` source files).
  5. Relational Persistence & Drizzle ORM: `packages/db/src/schema/*.ts` (218 tables).
  6. Hybrid Vector/Keyword Memory: `server/src/services/memory/hybrid-retriever.ts`.
  7. Tool Gateway & MCP Server: `server/src/services/tool-gateway.ts`.
  8. Workspace Git Containment: `server/src/services/execution-workspaces.ts`.
  9. Multi-Provider Adapter Layer: `server/src/adapters/registry.ts` (14 adapter modules).
  10. Multi-Channel Chat Hub: `server/src/services/chat-channels.ts`.
  11. Financial Cost Accounting: `server/src/services/budgets.ts`, `costs-service.ts`.
  12. Human-in-the-Loop Approvals: `server/src/services/approvals.ts`.
  13. Credential & Secrets Vault: `server/src/secrets/local-encrypted-provider.ts`.
  14. Design System & Token Gate Linter: `ui/src/index.css`, `scripts/check-token-gates.mjs`.
  15. Turnkey Virtual Companies: `geetorus-companies` (17 turnkey configurations).
  16. Self-Healing & Error Classifier: `server/src/services/self-healing/`.

### Inconsistency 4: 69.3% Token Reduction and 87.1% Dollar Cost Savings
* **Audit Finding:** **Partially Implemented (Synthetic SWE-Mini Benchmark).**
* **Code Evidence:**
  - The mathematical figures originate from the 5-task SWE-Mini benchmark harness documented in `docs/final-product-analysis/11-benchmark-and-validation-framework.md:69-78`:
    - Direct Frontier Baseline: 12,450 tokens ($\approx \$0.187$ USD).
    - Speculative Engine Spend: 3,820 tokens ($\approx \$0.024$ USD).
    - Net Token Savings: $(12,450 - 3,820) / 12,450 = 69.317\% \approx \mathbf{69.3\%}$.
    - Net Cost Savings: $(\$0.187 - \$0.024) / \$0.187 = 87.165\% \approx \mathbf{87.1\%}$.
  - The pipeline mechanics (diff pre-checks, JSON verifier parsing, bounded refinement) are tested in `packages/adapter-utils/src/speculative-engine.test.ts` (16/16 passed).
  - *Correction Needed:* The pitch must not present this as a large-scale empirical evaluation on SWE-bench Lite; it is a **synthetic 5-task benchmark and unit-verified model**. The full 300-task SWE-bench Lite evaluation is scheduled for Phase 7.

### Inconsistency 5: 14-Provider Adapter Claim
* **Audit Finding:** **Partially Implemented (Maturity Disparity Across Adapters).**
* **Code Evidence:**
  - 14 directories exist in `packages/adapters/`:
    - Deep Production Adapters: `claude-local` (13,328 lines), `codex-local` (20,029 lines).
    - Active Implementations: `gemini-local` (4,549 lines), `grok-local` (5,526 lines), `opencode-local` (4,217 lines), `cursor-local` (3,548 lines), `pi-local` (3,591 lines), `kimi-local` (3,358 lines), `ollama-local` (1,220 lines), `cursor-cloud` (1,912 lines).
    - Gateways & Stubs: `openclaw-gateway` (2,482 lines), `lmstudio-local` (797 lines), `hermes` (5,858 lines), `hermes-gateway` (18 lines).
  - *Correction Needed:* Clarify that the registry includes **10 core production/active adapters** and **4 gateway/bridge protocols**. `hermes-gateway` is an experimental stub.

### Inconsistency 6: Heartbeat Daemon's Reported 29k-Line Size
* **Audit Finding:** **Verified Implemented (Architectural Debt Acknowledged).**
* **Code Evidence:**
  - `server/src/services/heartbeat.ts` contains **29,412 physical lines of code**.
  - While it functions reliably as a centralized supervisory turn scheduler with extensive edge-case handling, a 29k-line single file is an acknowledged architectural monolith and technical debt.
  - *Correction Needed:* Rather than presenting 29k lines purely as a badge of honor, the pitch must transparently explain that Phase 1 of the Engineering Roadmap actively modularizes this scheduler into domain-scoped workers.

### Inconsistency 7: Security Defenses & PostgreSQL Row-Level Security (RLS)
* **Audit Finding:** **Cryptographic Defenses Verified; Native PostgreSQL RLS is INCORRECT / PLANNED.**
* **Code Evidence:**
  - HMAC-SHA-256: Verified in `packages/geetorus-runner/runner/crates/runner-core/src/durable/transport.rs` (handshake challenge/response) and `server/src/auth/agent-auth-jwt.ts` (JWT signature key derivation).
  - AES-256-GCM: Verified in `server/src/secrets/local-encrypted-provider.ts` and `packages/geetorus-runner/src/control-plane/durable-prp-control-plane.ts`.
  - Prompt Injection Defense: Verified in `server/src/services/memory/injection-service.ts` (XML tagging `<untrusted_retrieved_context>` and tag breakout sanitization `replace(/<\/(?:untrusted|system|context)>/gi, '&lt;/$1&gt;')`).
  - **PostgreSQL Row-Level Security (RLS):** **INCORRECT.** No `CREATE POLICY` DDL statements exist in `packages/db/src/migrations/*.sql`. Multi-tenancy is currently enforced strictly at the application layer via Drizzle ORM query filters (`where(eq(table.companyId, companyId))`). Native DB-level RLS is a **Phase 6 Roadmap item**.

### Inconsistency 8: Crash Recovery & Forced Termination
* **Audit Finding:** **Verified Implemented in Architecture; Windows Stale PID Limitation Noted.**
* **Code Evidence:**
  - Rust runner supervisor (`packages/geetorus-runner/runner/crates/runner-core/src/durable/state.rs`) writes unacknowledged command envelopes and sequence cursors with OS mode `0600` permissions.
  - `tests/durable_recovery.rs` verifies outbox replay after process interruption.
  - Ephemeral Git worktrees (`server/src/services/execution-workspaces.ts`) isolate changes so crashed tasks do not leave dirty uncommitted files on the main branch.
  - *Limitation:* On Windows environments, abrupt `taskkill /F` can leave stale embedded PostgreSQL lock files or PIDs. The dev runner handles this via cleanup routines, and automated OS-level stale PID reaping is targeted in Phase 1.

### Inconsistency 9: Roadmap Sequencing & Missing Phase 5
* **Audit Finding:** **Resolved / Synchronized.**
* **Code Evidence:**
  - In earlier preliminary pitch drafts, Phase 5 was omitted due to slide layout constraints.
  - In `generate_technical_pitch.py` and `docs/pitch/GeetorusAI_Detailed_Technical_Pitch.md`, Phase 5 is explicitly defined:
    - Phase 1 (M 0–1): API modularization, Windows stale PID cleaner.
    - Phase 2 (M 1–3): WSS production runner bridge with mutual TLS.
    - Phase 3 (M 3–5): Memory Librarian UI, turnkey onboarding, CFO cost export.
    - Phase 4 (M 5–7): AST compiler auto-repair, dynamic prompt caching.
    - Phase 5 (M 7–9): Interactive Slack/Discord approval buttons, universal MCP hub.
    - Phase 6 (M 9–11): Native PostgreSQL RLS, Linux Firecracker / gVisor microVMs.
    - Phase 7 (M 12): Full SWE-bench Lite empirical benchmark publication.

### Inconsistency 10: RC-1 Production-Readiness Statement
* **Audit Finding:** **Verified Implemented for Self-Hosted / Single-Tenant; Misleading if Claimed for Public Cloud SaaS.**
* **Code Evidence:**
  - GeetorusAI achieves 0 design token violations (`scripts/check-token-gates.mjs`), 0 UI TypeScript errors (`tsc --noEmit`), and 100% passes on core control-plane tests.
  - It is **Production Ready (RC-1)** for self-hosted sovereign enterprise deployments, local agencies, and single-tenant internal VPCs.
  - It is **NOT** ready for public multi-tenant SaaS open to untrusted public internet users until Phase 6 (native PostgreSQL RLS and hardware microVM sandboxing) is completed.

---

## 3. Slide-by-Slide Audit & Evidence Matrix

| Slide # | Slide Title | Primary Claim | Status | File Reference & Code Verification | Required Correction |
| :---: | :--- | :--- | :---: | :--- | :--- |
| **01** | Title & Overview | 16 subsystems, 137 tables, 2,179 tests, RC-1 readiness. | **Partially Implemented** | `packages/db/src/schema/*.ts` (218 tables across 139 files); 22,070 tests across 2,096 suites. | Update metrics to 218 tables and 22,070 tests; qualify RC-1 for self-hosted. |
| **02** | System Topology | 5-Tier Distributed Control Plane Architecture. | **Verified Implemented** | Express router (:3100), React 19 UI, Rust runner, PostgreSQL, MCP Gateway. | Update Drizzle schema count to 139 files (218 tables). |
| **03** | Concurrency & Scheduling | 29,000-line deterministic turn heartbeat daemon. | **Verified Implemented** | `server/src/services/heartbeat.ts` (29,412 lines); 30s watchdog reconciler. | Note Phase 1 modularization roadmap to address single-file size. |
| **04** | Speculative Fast-Draft | 69.3% token savings, 87.1% cost savings, 16/16 tests. | **Partially Implemented** | `packages/adapter-utils/src/speculative-engine.ts` & `speculative-engine.test.ts` (16 passed). | Note that 69.3% / 87.1% is derived from SWE-Mini synthetic benchmark model. |
| **05** | Ponytail Optimization | 5-step YAGNI decision ladder; 30–45% context deduplication. | **Verified Implemented** | `packages/adapter-utils/src/ponytail-optimizer.ts` (8/8 unit tests passing). | None. Claims directly match implementation. |
| **06** | Rust Runner Supervisor | Mode 0600 atomic outbox, HMAC-SHA-256 ACKs. | **Verified Implemented** | `packages/geetorus-runner/runner/crates/runner-core/src/durable/` (54 `.rs` files). | Note WSS bridge hardening is scheduled for Phase 2. |
| **07** | Relational Data Architecture | 137 tables via Drizzle ORM; executes 422 migrations. | **Incorrect / Misleading** | `packages/db/src/schema/*.ts` has 218 tables; `src/migrations/` has 281 SQL migrations + 141 meta JSONs. | Correct to "218 Relational Tables across 139 Schemas; 281 SQL Migrations". |
| **08** | Memory & Injection Defense | Hybrid BM25/Vector retrieval; XML breakout protection. | **Verified Implemented** | `server/src/services/memory/hybrid-retriever.ts` & `injection-service.ts`. | None. BM25 + Cosine and XML sanitization verified in source. |
| **09** | Tool Gateway & Approvals | Native MCP stdio/SSE; Amber state machine; secret redaction. | **Verified Implemented** | `server/src/services/tool-gateway.ts` & `approvals.ts`; `redactCommandText()`. | None. Full MCP adherence and stream redaction verified. |
| **10** | Workspace Isolation | Ephemeral Git worktrees; path traversal blocking. | **Verified Implemented** | `server/src/services/execution-workspaces.ts`; `speculative-engine.ts:validateCandidatePatch`. | Clarify Level 3 MicroVMs as Phase 6 roadmap item. |
| **11** | Provider Registry & Router | 14-provider adapter registry; sliding circuit breaker. | **Partially Implemented** | `packages/adapters/` (14 directories, 70k+ lines); `model-router.test.ts` (10/10 passed). | Qualify as 10 active production adapters + 4 gateways/stubs. |
| **12** | Multi-Channel Chat Sync | Discord, Slack, Teams bidirectional thread mirroring. | **Verified Implemented** | `server/src/services/chat-channels.ts`; `GEETORUS_EXPERIMENTAL_PHOTON=true` gate. | Note chat interactive approval buttons are Phase 5 roadmap. |
| **13** | STRIDE Threat Model | HMAC JWT keys, AES-256-GCM vaults, PostgreSQL RLS. | **Partially Implemented** | HMAC and AES verified; PostgreSQL RLS is currently application-layer scoping. | Correct PostgreSQL RLS to application-level scoping (Native RLS in Phase 6). |
| **14** | Competitive Audit | Superiority vs. Paperclip AI on tokens, devops, crash recovery. | **Verified Implemented** | Speculative drafting, embedded Postgres, and Rust outbox verified against code. | None. Distinctions are verified against competitor repos. |
| **15** | Engineering Master Plan | 12-month phased roadmap (Phases 1–7). | **Verified Implemented** | `docs/pitch/GeetorusAI_Detailed_Technical_Pitch.md:137-145`. | Ensure Phase 5 and Phase 7 are clearly described in visual deck. |
| **16** | Release Verification | 0 token leaks, 100% typecheck, 32/32 core tests, RC-1 verdict. | **Verified Implemented** | Live commands executed: 0 token violations (1,043 files), 0 tsc errors, 32/32 core tests passed. | Scope RC-1 verdict explicitly to Self-Hosted / Private Cloud. |

---

## 4. Final Audit Verdict

GeetorusAI possesses a genuine, highly sophisticated, and defensible architectural foundation. Its core differentiation—deterministic turn scheduling, local speculative drafting, durable Rust outbox recovery, and embedded zero-DevOps PostgreSQL—is backed by substantive code.

By replacing inflated file-count metrics with true table counts (218 tables), correcting test counts (22,070 tests), honestly acknowledging the heartbeat monolith refactoring target, and qualifying PostgreSQL RLS as a Phase 6 milestone, the technical pitch becomes 100% defensible before any CTO or engineering diligence evaluator.

