# 09 — Master Implementation Plan (Phases 1–7)

**Document ID:** `GEETORUS-PLAN-09`  
**Classification:** Engineering Roadmap & Execution Plan  
**Target Duration:** 12 Months (7 Distinct Delivery Phases)  
**Date:** October 30, 2026  
**Status:** Approved Engineering Master Plan  

---

## 1. Phased Implementation Roadmap Overview

```mermaid
gantt
    title GeetorusAI 12-Month Engineering Master Plan
    dateFormat  YYYY-MM-DD
    section Phase 1: Critical Fixes
    Router Decomp & Stale PID Fix       :active, p1_1, 2026-11-01, 30d
    Speculative Engine Integration      :p1_2, 2026-11-01, 20d
    section Phase 2: Core Reliability
    WSS Runner Bridge Hardening         :p2_1, 2026-12-01, 45d
    Chaos Testing & Reconciler          :p2_2, 2026-12-15, 30d
    section Phase 3: Essential Features
    Memory Librarian UI                 :p3_1, 2027-01-15, 30d
    Turnkey Company Wizard UX           :p3_2, 2027-02-01, 30d
    section Phase 4: Differentiators
    AST Multi-Turn Auto-Repair Loop     :p4_1, 2027-03-01, 45d
    Model Discovery Cache As-A-Service  :p4_2, 2027-03-15, 30d
    section Phase 5: Ecosystem
    Multi-Channel Chat Buttons          :p5_1, 2027-04-15, 45d
    Universal MCP Server Hub            :p5_2, 2027-05-01, 45d
    section Phase 6: Hardening
    PostgreSQL Row-Level Security       :p6_1, 2027-06-15, 45d
    Firecracker / gVisor MicroVM Driver :p6_2, 2027-07-01, 60d
    section Phase 7: Launch
    Public RC-1 Documentation & Telemetry:p7_1, 2027-09-01, 45d
```

---

## 2. Phase-by-Phase Technical Work Breakdown

### Phase 1: Critical Fixes & Stability (Months 0–1 / Weeks 1–4)
*Objective: Eliminate blocking technical debt, clean up monolithic routers, and ensure 100% reliable local development.*

- **Task P1-01 (Critical): Decompose `server/src/index.ts` Monolith**
  - *Files:* `server/src/index.ts`, `server/src/routes/*.ts`
  - *Action:* Extract all remaining inline route handlers into domain router modules (`/routes/v1/agents.ts`, `/routes/v1/tasks.ts`, `/routes/v1/governance.ts`). Reduce `index.ts` to < 250 lines.
  - *Dependencies:* None | *Risk:* Low (Straightforward refactoring).
- **Task P1-02 (Critical): Automated Windows Embedded Postgres PID Cleaner**
  - *Files:* `packages/db/src/migration-runtime.ts`, `embedded-postgres-error.ts`
  - *Action:* Add bootstrap check to test if `postmaster.pid` exists without an active postgres process; automatically remove stale PID file before invoking binary.
  - *Dependencies:* None | *Risk:* Low.
- **Task P1-03 (High): Split Monolithic Test File**
  - *Files:* `server/src/__tests__/chat-channels.integration.test.ts` (67k lines)
  - *Action:* Split into discrete test suites: `chat-discord.test.ts`, `chat-slack.test.ts`, `chat-telegram.test.ts`.
  - *Dependencies:* P1-01 | *Risk:* Low.

---

### Phase 2: Core Architecture & Reliability (Months 1–3 / Weeks 5–12)
*Objective: Harden runner recovery protocol and formalize the chaos testing suite.*

- **Task P2-01 (Critical): WSS Production Runner Bridge & Mutual TLS**
  - *Files:* `packages/geetorus-runner/src/transport/`, `packages/adapter-utils/src/http2-bridge-server.ts`
  - *Action:* Implement encrypted WebSocket bridge with mTLS client certificates for remote runner connections across public WAN.
  - *Dependencies:* P1-01 | *Risk:* Medium (TLS certificate handling).
- **Task P2-02 (High): Formalize Runner Chaos & Fault-Injection Suite**
  - *Files:* `tests/runner-acceptance/`, `.github/workflows/runner-chaos.yml`
  - *Action:* Automated CI workflow simulating random network drops, SIGKILL terminations, and disk latency to verify zero outbox message loss.
  - *Dependencies:* P2-01 | *Risk:* Low.

---

### Phase 3: Essential Product Features & Trust UX (Months 3–5 / Weeks 13–20)
*Objective: Give operators full visibility into agent memory, costs, and turnkey company deployment.*

- **Task P3-01 (High): Interactive Memory Librarian UI**
  - *Files:* `ui/src/pages/MemoryLibrarian.tsx`, `server/src/routes/memory.ts`
  - *Action:* Build dedicated UI view allowing operators to search, inspect confidence scores, edit, and delete agent memories.
  - *Dependencies:* P1-01 | *Risk:* Low.
- **Task P3-02 (High): Turnkey Virtual Company Onboarding Wizard**
  - *Files:* `ui/src/components/OnboardingWizard.tsx`, `geetorus-companies/`
  - *Action:* Interactive visual wizard enabling 1-click provisioning of the 17 pre-packaged virtual companies.
  - *Dependencies:* P1-01 | *Risk:* Low.
- **Task P3-03 (Medium): CFO Trust & Cost Analytics Dashboard**
  - *Files:* `ui/src/pages/CostAnalytics.tsx`, `server/src/routes/costs.ts`
  - *Action:* Visual breakdown of billed cents, tokens saved via speculative drafting, and 1-click CSV download.
  - *Dependencies:* P1-01 | *Risk:* Low.

---

### Phase 4: Strategic Differentiators (Months 5–7 / Weeks 21–28)
*Objective: Maximize competitive moat against Paperclip AI in code quality and token efficiency.*

- **Task P4-01 (Critical): AST-Level Automated Code Repair Loop**
  - *Files:* `packages/adapter-utils/src/speculative-engine.ts`, `server/src/services/self-healing/`
  - *Action:* Parse TypeScript compiler diagnostic errors into AST node locations; feed targeted error context into draft model for bounded 2-turn auto-repair.
  - *Dependencies:* P1-02 | *Risk:* Medium.
- **Task P4-02 (High): Dynamic Semantic Prompt Caching Adapter**
  - *Files:* `packages/adapters/claude-local/`, `packages/adapters/openai-local/`
  - *Action:* Add native `anthropic-beta: prompt-caching-2024-07-31` headers on system prompts and conversation history to reduce repetitive token ingestion by 90%.
  - *Dependencies:* P1-01 | *Risk:* Low.

---

### Phase 5: Integrations & Ecosystem (Months 7–9 / Weeks 29–36)
*Objective: Unify chat platforms and third-party tools into a frictionless operational fabric.*

- **Task P5-01 (High): Actionable Multi-Channel Chat Approvals**
  - *Files:* `server/src/services/chat-channels.ts`
  - *Action:* Support interactive inline buttons in Discord and Slack allowing operators to approve or reject actions directly from chat.
  - *Dependencies:* P1-01 | *Risk:* Medium.
- **Task P5-02 (High): Universal MCP Server Connector & Registry**
  - *Files:* `packages/mcp-server/`, `server/src/services/tool-gateway.ts`
  - *Action:* 1-click addition of third-party Model Context Protocol (MCP) servers via stdio or SSE endpoints.
  - *Dependencies:* P1-01 | *Risk:* Medium.

---

### Phase 6: Security & Production Hardening (Months 9–11 / Weeks 37–44)
*Objective: Establish enterprise-grade multi-tenancy and hardware-isolated execution.*

- **Task P6-01 (Critical): PostgreSQL Native Row-Level Security (RLS)**
  - *Files:* `packages/db/src/migrations/`, `packages/db/src/schema/*.ts`
  - *Action:* Add DDL migration enabling RLS across all company-scoped tables with session context variables.
  - *Dependencies:* P1-01 | *Risk:* Medium (Requires careful query verification).
- **Task P6-02 (High): Ephemeral Firecracker / gVisor MicroVM Sandbox Fabric**
  - *Files:* `packages/adapter-utils/src/execution-target-sandbox.ts`
  - *Action:* Implement Linux KVM / Firecracker microVM driver providing hardware virtualization boundaries for untrusted agent code execution.
  - *Dependencies:* Linux host runtime | *Risk:* Hard.

---

### Phase 7: Launch Readiness & Adoption (Months 11–12 / Weeks 45–48)
*Objective: Public release, benchmark defense, and developer community scaling.*

- **Task P7-01 (Critical): Public Open-Source Release Candidate (RC-1)**
  - *Action:* Comprehensive documentation, public quick-start guide, video walkthroughs, and audited release binaries.
- **Task P7-02 (High): Empirical SWE-bench Lite Public Benchmark**
  - *Action:* Publish reproducible benchmark results proving task completion accuracy and token savings vs Paperclip AI and OpenHands.

---

## 3. Critical Path vs Parallel Workstreams

```
CRITICAL PATH (Sequential):
P1-01 (Decompose Router) ──► P2-01 (WSS Bridge) ──► P4-01 (AST Repair) ──► P6-01 (PostgreSQL RLS) ──► P7-01 (Release RC-1)

PARALLEL STREAM A (UI & UX):
P1-03 (Split Tests) ──► P3-01 (Memory Librarian) ──► P3-02 (Wizard) ──► P3-03 (Cost Analytics)

PARALLEL STREAM B (Integrations & Ecosystem):
P4-02 (Prompt Caching) ──► P5-01 (Chat Buttons) ──► P5-02 (Universal MCP)
```

