# 07 — Final Feature Architecture & Specifications (Categories A–N)

**Document ID:** `GEETORUS-FEAT-07`  
**Classification:** Complete Product Feature Architecture & Functional Specifications  
**Scope:** Categories A through N  
**Date:** October 30, 2026  
**Status:** Approved Feature Baseline  

---

## Category A: Essential Foundation & System Core

### Feature A.1: Domain-Decomposed API Gateway
- **Why Needed:** `server/src/index.ts` is a >3,200-line monolithic router. Adding new features causes code merge conflicts and degrades maintainability.
- **Problem Solved:** Technical debt; slow developer iteration; lack of domain encapsulation.
- **Existing Status:** `PARTIALLY_IMPLEMENTED` (Sub-routers exist in `server/src/routes/`, but many routes remain inline in `index.ts`).
- **Proposed Behavior:** Refactor all routes into domain routers: `/api/v1/companies`, `/api/v1/agents`, `/api/v1/issues`, `/api/v1/governance`, `/api/v1/costs`. `server/src/index.ts` becomes a lean composition root under 200 lines.
- **Dependencies:** Express 4.x, TypeScript.
- **Complexity:** Medium | **Priority:** Critical (P0)
- **Security Implications:** Centralizes authentication and tenancy middleware at the router mount boundary.
- **Acceptance Criteria:** `server/src/index.ts` < 250 lines; 100% of API endpoints functional with zero route path breaks.
- **Test Plan:** Run full Vitest integration suite across all endpoint groups.

### Feature A.2: Zero-DevOps Embedded Database Lifecycle Manager
- **Why Needed:** Developers abandon evaluation if setting up PostgreSQL and running migrations requires 30 minutes of manual setup.
- **Problem Solved:** High onboarding friction; database connection dropouts on developer machines.
- **Existing Status:** `VERIFIED_WORKING` (`packages/db/src/migration-runtime.ts` + `embedded-postgres-error.ts`).
- **Proposed Behavior:** Auto-bootstrap embedded PostgreSQL on `pnpm dev`, execute pending migrations, and gracefully clear stale `postmaster.pid` locks on Windows.
- **Dependencies:** `@embedded-postgres/windows`, Drizzle ORM.
- **Complexity:** Easy | **Priority:** Critical (P0)
- **Security Implications:** Embedded database binds strictly to localhost (127.0.0.1) with randomized port and local unix/pipe authentication.
- **Acceptance Criteria:** `pnpm dev` boots DB and applies migrations with zero human intervention in under 5 seconds.
- **Test Plan:** Verify with automated clean checkout test run.

---

## Category B: Agent Orchestration & Lifecycle

### Feature B.1: Turn-Based Heartbeat Scheduling Daemon
- **Why Needed:** Agents running in uncontrolled while-loops consume infinite CPU/tokens and fail unpredictably when network blips occur.
- **Problem Solved:** Unreliable task execution, orphaned processes, and memory leaks.
- **Existing Status:** `VERIFIED_WORKING` (`server/src/services/heartbeat.ts`).
- **Proposed Behavior:** Deterministic turn-based scheduler waking agents based on triggers, executing tasks within bounded turn budgets, and recording state checkpoints.
- **Dependencies:** Node.js timers, Drizzle ORM, EventBus.
- **Complexity:** Hard | **Priority:** Critical (P0)
- **Security Implications:** Enforces maximum execution duration and kills uncooperative child processes.
- **Acceptance Criteria:** Stalled tasks detected and recovered within 30 seconds; zero orphaned child processes.
- **Test Plan:** `server/src/__tests__/heartbeat-process-recovery.test.ts`.

### Feature B.2: Rust Supervisor Durable Outbox & Transport
- **Why Needed:** In distributed or remote agent setups, temporary network partitions must not corrupt repository state or drop completed work.
- **Problem Solved:** Data loss during process crashes and connectivity loss.
- **Existing Status:** `VERIFIED_WORKING` (`packages/geetorus-runner`).
- **Proposed Behavior:** Mode `0600` private disk storage holding unacked envelopes; HMAC-SHA-256 authenticated ACK handshake; automatic redelivery upon reconnect.
- **Dependencies:** Rust, Tokio, SQLite/atomic file I/O.
- **Complexity:** Hard | **Priority:** Critical (P0)
- **Security Implications:** Restricts file permissions strictly to current OS user; verifies message integrity cryptographically.
- **Acceptance Criteria:** 100% of outbox events delivered following simulated kill -9 process failure.
- **Test Plan:** `tests/runner-acceptance/` chaos test suite.

---

## Category C: Multi-Agent Collaboration & Organization

### Feature C.1: Virtual Company Organizational Hierarchy
- **Why Needed:** Software engineering is inherently hierarchical (Architecture -> Implementation -> Review -> Testing). Flat agent networks produce chaotic outputs.
- **Problem Solved:** Lack of clear delegation, accountability, and role specialization.
- **Existing Status:** `VERIFIED_WORKING` (`server/src/routes/org-chart-svg.ts`, `companies.ts`).
- **Proposed Behavior:** Support defined reporting lines: Board -> Executive (CEO/CTO) -> Lead Engineers -> Specialized Agents. Tasks flow down, completed work and approval requests flow up.
- **Dependencies:** Drizzle ORM company/agent schemas.
- **Complexity:** Medium | **Priority:** Critical (P0)
- **Security Implications:** Agents can only delegate tasks to agents directly reporting to them or lower in the tree.
- **Acceptance Criteria:** Interactive SVG org chart renders live agent hierarchy; issue assignment validates reporting lines.
- **Test Plan:** UI visual tests and company routing unit tests.

### Feature C.2: Turnkey 17-Company Template Library
- **Why Needed:** Starting with a blank canvas is intimidating and slow.
- **Problem Solved:** High time-to-value; complex prompt engineering required from end users.
- **Existing Status:** `VERIFIED_WORKING` (`geetorus-companies/`, `companies-tool`).
- **Proposed Behavior:** Ship 17 production-ready companies (`fullstack-forge`, `trail-of-bits-security`, `qa-sentinel`, `growth-engine`) importable via `companies-tool import <name>`.
- **Dependencies:** JSON/YAML schema definitions, CLI tool.
- **Complexity:** Easy | **Priority:** High (P1)
- **Security Implications:** Pre-vetted system prompts ensure agents have appropriate tool restrictions.
- **Acceptance Criteria:** 1-click company creation from template with pre-configured roles and tools.
- **Test Plan:** E2E test importing each of the 17 company configurations.

---

## Category D: Model Intelligence & Routing

### Feature D.1: Speculative Fast-Draft + Smart Verification Engine
- **Why Needed:** Direct frontier model calling burns hundreds of dollars per developer per month.
- **Problem Solved:** Extreme AI token costs and slow generation latencies.
- **Existing Status:** `VERIFIED_WORKING` (`packages/adapter-utils/src/speculative-engine.ts`, 16 unit tests passing).
- **Proposed Behavior:** Task classified -> candidate diff generated locally via Ollama (`qwen2.5-coder:7b`) -> deterministic syntax/path check -> verification via Claude 3.5 Sonnet -> bounded refinement on critique -> fallback to direct frontier if rejected.
- **Dependencies:** `@geetorusai/adapter-utils`, Ollama/local model, Anthropic/OpenAI SDK.
- **Complexity:** Hard | **Priority:** Critical (P0)
- **Security Implications:** Blocks edits to sensitive paths (`.env*`, `.git/*`, `*id_rsa*`) deterministically before any model call.
- **Acceptance Criteria:** Delivers 60–85% token cost reduction on eligible code tasks with 0 quality regression.
- **Test Plan:** `packages/adapter-utils/src/speculative-engine.test.ts`.

### Feature D.2: Hybrid Model Router with Circuit Breakers
- **Why Needed:** External model providers suffer outages, 429 rate limits, and 500 server errors.
- **Problem Solved:** Broken agent runs due to transient provider downtime.
- **Existing Status:** `VERIFIED_WORKING` (`server/src/services/self-healing/model-router.ts`).
- **Proposed Behavior:** Sliding-window error classification; automatic rollover from primary local models to secondary/cloud models; quota thresholding.
- **Dependencies:** Shared token tracker, error classifier.
- **Complexity:** Medium | **Priority:** Critical (P0)
- **Security Implications:** Logs all failover events to audit trail for billing transparency.
- **Acceptance Criteria:** 429 errors trigger automatic failover to backup model without task failure.
- **Test Plan:** `server/src/services/self-healing/model-router.test.ts` (10/10 passed).

---

## Category E: Cost & Budget Governance

### Feature E.1: Multi-Level Budget Hard-Stops
- **Why Needed:** Runaway agent loops can generate massive external API bills overnight.
- **Problem Solved:** Financial anxiety and unbounded cloud liabilities.
- **Existing Status:** `VERIFIED_WORKING` (`server/src/services/budgets.ts`).
- **Proposed Behavior:** Enforces financial caps (in cents) at Company, Agent, and Issue levels. Pauses agent runs automatically upon reaching budget.
- **Dependencies:** Drizzle ORM, `cost_events` ledger.
- **Complexity:** Medium | **Priority:** Critical (P0)
- **Security Implications:** Hard stop is enforced at database transaction level, cannot be bypassed by agent prompts.
- **Acceptance Criteria:** Agent execution halted immediately when budget threshold is exceeded.
- **Test Plan:** Unit tests in `server/src/__tests__/budgets.test.ts`.

### Feature E.2: CFO-Ready CSV Cost Export
- **Why Needed:** Finance teams need itemized CSV exports for monthly reconciliation.
- **Problem Solved:** Inability to audit and allocate AI spending across departments.
- **Existing Status:** `VERIFIED_WORKING` (`server/src/routes/costs.ts`).
- **Proposed Behavior:** `GET /api/companies/:companyId/costs/export` exports comprehensive CSV detailing timestamp, agent ID, model, prompt tokens, completion tokens, and dollar cost.
- **Dependencies:** Fast CSV streaming formatter.
- **Complexity:** Easy | **Priority:** High (P1)
- **Security Implications:** Requires company owner or admin permissions.
- **Acceptance Criteria:** Instant download of RFC 4180 compliant CSV.
- **Test Plan:** Integration test asserting CSV header structure and data row accuracy.

---

## Category F: Security & Permissions

### Feature F.1: Human-in-the-Loop (HITL) Approval Gates & Automatic Reaper
- **Why Needed:** Agents must not execute destructive terminal commands or push code to production without human consent.
- **Problem Solved:** Catastrophic production accidents and unvetted AI actions.
- **Existing Status:** `VERIFIED_WORKING` (`server/src/services/approvals.ts`, `server/src/routes/approvals.ts`).
- **Proposed Behavior:** High-risk actions enter `pending` state; operator approves or rejects via Web UI or Chat; stale approvals reaped after expiration window.
- **Dependencies:** WebSocket event bus, approvals service.
- **Complexity:** Medium | **Priority:** Critical (P0)
- **Security Implications:** Approval tokens are cryptographically validated and single-use (idempotent).
- **Acceptance Criteria:** Staged command cannot execute until explicit approval is recorded.
- **Test Plan:** `server/src/__tests__/approvals-service.test.ts` (6/6 passed).

### Feature F.2: Native PostgreSQL Row-Level Security (RLS)
- **Why Needed:** Defense-in-depth against SQL injection or application-level tenant leaking.
- **Problem Solved:** Vulnerability to cross-company data exposure.
- **Existing Status:** `DOCUMENTED_PLANNED` (Currently relies on ORM `.where(companyId)`).
- **Proposed Behavior:** Enable PostgreSQL RLS on all company-scoped tables: `ALTER TABLE issues ENABLE ROW LEVEL SECURITY;` with tenant session context `SET LOCAL app.current_company_id = '...'`.
- **Dependencies:** PostgreSQL engine, Drizzle migration DDL.
- **Complexity:** Hard | **Priority:** High (P1)
- **Security Implications:** Guarantees database engine drops queries attempting cross-tenant access.
- **Acceptance Criteria:** Direct raw SQL query cannot read records belonging to another company ID.
- **Test Plan:** Migration test asserting RLS policy enforcement.

---

## Category G: Memory & Long-Term Context

### Feature G.1: Hybrid Vector & Keyword Memory Retrieval
- **Why Needed:** Pure vector search misses exact identifier matches; pure keyword search misses semantic concepts.
- **Problem Solved:** Context retrieval hallucination and missed historical decisions.
- **Existing Status:** `VERIFIED_WORKING` (`server/src/services/memory/hybrid-retriever.ts`).
- **Proposed Behavior:** Merges BM25-lite keyword score (45%) with vector cosine similarity (55%), applying title boosts (+0.2) and agent/issue scope weights.
- **Dependencies:** Vector embeddings, PostgreSQL pgvector or in-memory cosine index.
- **Complexity:** Medium | **Priority:** High (P1)
- **Security Implications:** Memory injection service sanitizes raw XML to prevent prompt breakout attacks.
- **Acceptance Criteria:** Returns top-K relevant memories with confidence scores > 0.7.
- **Test Plan:** `server/src/services/memory/hybrid-retriever.test.ts`.

### Feature G.2: Interactive Memory Librarian UI
- **Why Needed:** Operators have no visual interface to view, edit, or delete what agents have learned.
- **Problem Solved:** Agent knowledge opacity and outdated memory drift.
- **Existing Status:** `DOCUMENTED_PLANNED` (DB schema exists; UI pending).
- **Proposed Behavior:** Dedicated "Company Memory" dashboard tab where operators can search memories, inspect confidence scores, edit inaccurate facts, and delete obsolete entries.
- **Dependencies:** React UI components, `/api/companies/:id/memories` endpoints.
- **Complexity:** Medium | **Priority:** High (P1)
- **Security Implications:** Memory deletion permanently removes sensitive data from future context windows.
- **Acceptance Criteria:** Operator can view, search, edit, and delete memories in real time.
- **Test Plan:** Playwright E2E test for memory management.

---

## Category H: Development & Execution Workflows

### Feature H.1: Isolated Git Worktree Workspaces
- **Why Needed:** Multiple agents working on the same repository branch collide and overwrite each other's work.
- **Problem Solved:** Git merge conflicts and dirty working tree corruption.
- **Existing Status:** `VERIFIED_WORKING` (`server/src/services/execution-workspaces.ts`).
- **Proposed Behavior:** Automatically provisions isolated git worktrees per task (`git worktree add -b task-XYZ`); merges back only upon approved completion.
- **Dependencies:** Local git binary, filesystem workspace manager.
- **Complexity:** Medium | **Priority:** Critical (P0)
- **Security Implications:** Worktrees are provisioned in sandboxed subdirectories with path traversal restrictions.
- **Acceptance Criteria:** Parallel agents execute independently without touching the main checkout.
- **Test Plan:** Workspace concurrency unit tests.

---

## Category I: Verification & Quality Assurance

### Feature I.1: Narrowest Automated Test Verification
- **Why Needed:** Running full monorepo test suites on every task turn takes 10+ minutes and slows agent iteration.
- **Problem Solved:** Excessive latency during agent execution.
- **Existing Status:** `VERIFIED_WORKING` (Ponytail test directives + narrow Vitest execution).
- **Proposed Behavior:** Agent automatically identifies and executes only the narrowest applicable test file covering the modified symbol before submitting diff.
- **Dependencies:** Test runner wrapper, AST change detector.
- **Complexity:** Easy | **Priority:** High (P1)
- **Security Implications:** Validates code correctness before code reaches human review.
- **Acceptance Criteria:** Target test completes in < 2 seconds.
- **Test Plan:** Unit test verifying narrow test selection logic.

---

## Category J: Integrations & Multi-Channel Chat

### Feature J.1: 4-Platform Real-Time Chat Sync (Discord, Slack, Teams, TG)
- **Why Needed:** Engineers and managers do not want to keep another dashboard tab open all day.
- **Problem Solved:** Delayed approval response times and fragmented team communication.
- **Existing Status:** `VERIFIED_WORKING` (`server/src/services/chat-channels.ts`).
- **Proposed Behavior:** Bidirectional sync: agent tasks post progress updates to chat channels; users can approve actions or send feedback directly from chat buttons.
- **Dependencies:** Discord.js, Slack Bolt SDK, Telegraf, Teams bot framework.
- **Complexity:** Hard | **Priority:** High (P1)
- **Security Implications:** Validates incoming webhook signatures and maps chat user IDs to company RBAC roles.
- **Acceptance Criteria:** Clicking "Approve" in Slack updates the Geetorus task state within 500ms.
- **Test Plan:** `chat-channels.integration.test.ts`.

---

## Category K: Monitoring & Observability

### Feature K.1: PulseService Health Diagnostics
- **Why Needed:** Production systems require continuous monitoring of database connectivity, model provider latencies, and runner liveness.
- **Problem Solved:** Silent system failures and degraded agent responsiveness.
- **Existing Status:** `VERIFIED_WORKING` (`server/src/services/pulse/pulse-service.ts`).
- **Proposed Behavior:** 30-second background diagnostic sweep reporting subsystem health, memory usage, and active agent run counts via `GET /api/health`.
- **Dependencies:** Health check registry.
- **Complexity:** Easy | **Priority:** High (P1)
- **Security Implications:** Sensitive diagnostic details redacted from public endpoints.
- **Acceptance Criteria:** `GET /api/health` returns status `ok` with subsystem breakdowns.
- **Test Plan:** Live endpoint assertions in integration tests.

---

## Category L: User Experience & Design Tokens

### Feature L.1: Strict Tokenized Design System (Zero Hex Leak)
- **Why Needed:** UI quality degrades rapidly when arbitrary CSS hex values and custom margins proliferate.
- **Problem Solved:** Visual styling drift, inconsistent dark mode contrast, broken mobile layouts.
- **Existing Status:** `VERIFIED_WORKING` (`ui/src/index.css`, `scripts/check-token-gates.mjs`).
- **Proposed Behavior:** All visual styling routes through CSS custom properties defined in `ui/src/index.css`. CI script enforces 0 raw hex values and 0 arbitrary bracket values across 1,000+ files.
- **Dependencies:** Tailwind v4 `@theme`, Node.js check script.
- **Complexity:** Medium | **Priority:** High (P1)
- **Security Implications:** None.
- **Acceptance Criteria:** `pnpm check:token-gates` exits with code 0 and 0 violations.
- **Test Plan:** Automated gate verification in CI.

---

## Category M: Enterprise & Team Capabilities

### Feature M.1: Role-Based Access Control (RBAC) & Actor Scoping
- **Why Needed:** Different team members require different permission levels (Owners, Admins, Developers, Contractors).
- **Problem Solved:** Unauthorized budget adjustments or destructive company settings changes.
- **Existing Status:** `VERIFIED_WORKING` (`server/src/services/authorization.ts`).
- **Proposed Behavior:** Granular permission matrix governing who can create agents, approve destructive tools, export cost ledgers, or modify secrets.
- **Dependencies:** JWT auth tokens, authorization middleware.
- **Complexity:** Medium | **Priority:** High (P1)
- **Security Implications:** Prevents privilege escalation attacks.
- **Acceptance Criteria:** Contractor role blocked from accessing company secret vault or approving budget increases.
- **Test Plan:** Auth unit test suite.

---

## Category N: Experimental Future Capabilities

### Feature N.1: AST-Level Multi-Turn Auto-Repair Loop
- **Why Needed:** When tests fail, models often get stuck in repetitive failure loops.
- **Problem Solved:** Agent task abandonment due to syntax or import errors.
- **Existing Status:** `DOCUMENTED_PLANNED` (Phase 4 of Enterprise Roadmap).
- **Proposed Behavior:** Feed compiler/linter AST error diagnostic directly into the fast-draft model with exact line-number context for bounded 2-turn automated repair.
- **Dependencies:** TypeScript compiler API, Speculative Engine.
- **Complexity:** Hard | **Priority:** Medium (P2)
- **Security Implications:** Sandboxed to current task worktree.
- **Acceptance Criteria:** Automated repair resolves 60%+ of TypeScript compilation errors without human intervention.
- **Test Plan:** AST auto-repair synthetic test suite.

