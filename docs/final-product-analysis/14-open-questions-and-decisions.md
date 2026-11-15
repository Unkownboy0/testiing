# 14 — Architecture Decision Records (ADRs) & Open Questions

**Document ID:** `GEETORUS-ADR-14`  
**Classification:** Technical Decision Log & Strategic Governance Register  
**Scope:** Architecture Decision Records (ADRs 01–06) & Unresolved Strategic Questions  
**Date:** October 30, 2026  
**Status:** Approved Architectural Baseline  

---

## 1. Architecture Decision Records (ADRs)

### ADR-01: Speculative Fast-Drafting as Default Execution Pipeline
- **Status:** **APPROVED & IMPLEMENTED**
- **Context:** Calling paid frontier models (Claude 3.5 Sonnet / GPT-4o) for every agent turn results in exorbitant API bills ($0.10–$0.40 per turn), creating severe customer adoption resistance.
- **Decision:** Implement a dual-phase speculative pipeline (`packages/adapter-utils/src/speculative-engine.ts`) where tasks are drafted locally using fast/open models (Ollama `qwen2.5-coder:7b` / `deepseek-v4.1-flash`) and verified via compact structured frontier model diffs.
- **Consequences:** Reduces external token expenditure by 60–85%; requires local Ollama daemon or lightweight cloud instance; bounded to 1 refinement turn to prevent infinite loops.
- **Alternatives Considered:** (1) Pure frontier model calls (rejected due to cost), (2) Pure local models (rejected due to complex code logic degradation).

---

### ADR-02: Zero-DevOps Embedded PostgreSQL for Local Development
- **Status:** **APPROVED & IMPLEMENTED**
- **Context:** Requiring developers to install Docker, configure PostgreSQL credentials, and run manual SQL scripts causes high churn during evaluation.
- **Decision:** Bundle `@embedded-postgres/windows` and automatic Drizzle migration execution on `pnpm dev`.
- **Consequences:** Developers achieve instant time-to-value (< 3 minutes); developers on Windows encounter stale PID locks if killed abnormally (mitigated via hints and auto-cleaner); production setups can easily override via standard `DATABASE_URL`.
- **Alternatives Considered:** SQLite (rejected because full JSONB, vector embeddings, and concurrent transactions require real PostgreSQL).

---

### ADR-03: Local Git Worktree Isolation over Full Virtualization for Developer Tier
- **Status:** **APPROVED & IMPLEMENTED**
- **Context:** Running every agent task in a heavy Docker container or microVM adds 15–30 seconds of cold-start latency and requires elevated virtualization privileges not available on all developer laptops.
- **Decision:** Use native Git worktrees (`git worktree add -b task-<uuid>`) and filesystem path restriction filters for developer and self-hosted tiers. Reserve Firecracker microVMs for the enterprise commercial tier.
- **Consequences:** Instant worktree provisioning (< 150ms); zero dirty branch corruption; leaves host kernel isolation to the OS level.
- **Alternatives Considered:** Full Docker containers for every task (rejected for local dev due to disk and memory bloat).

---

### ADR-04: Deterministic Central Heartbeat Supervisor over Distributed Peer Gossip
- **Status:** **APPROVED & IMPLEMENTED**
- **Context:** Some academic frameworks promote decentralized peer-to-peer agent gossip networks without centralized scheduling.
- **Decision:** GeetorusAI strictly uses a central, relational database-backed heartbeat daemon (`server/src/services/heartbeat.ts`).
- **Consequences:** Eliminates unmonitored emergent loops; guarantees 100% auditability for corporate compliance; allows deterministic pause, resume, and budget enforcement.
- **Alternatives Considered:** Decentralized Actor model (rejected due to unpredictable execution paths and lack of centralized financial containment).

---

### ADR-05: Multi-Channel Chat Operations as a First-Class Surface
- **Status:** **APPROVED & IMPLEMENTED**
- **Context:** Human operators frequently miss approval alerts when they are confined to a web browser dashboard.
- **Decision:** Treat Discord, Slack, Teams, and Telegram as primary operating surfaces, synchronizing task threads and action approval cards directly into team chat.
- **Consequences:** Increases human approval responsiveness from hours to seconds; requires maintaining chat SDK adapters.
- **Alternatives Considered:** Email notifications only (rejected due to high latency and lack of interactive action buttons).

---

### ADR-06: Strict Design Token Gating over Free-Form CSS
- **Status:** **APPROVED & IMPLEMENTED**
- **Context:** Monorepos with multiple developers and AI coding agents rapidly accumulate inconsistent CSS utility classes, arbitrary padding, and unreadable contrast ratios.
- **Decision:** Centralize all visual tokens in `ui/src/index.css` and enforce zero raw hex codes and zero arbitrary bracket values via automated CI scripts (`scripts/check-token-gates.mjs`).
- **Consequences:** Eliminates visual drift; guarantees consistent brutalist dark theme; requires adding new tokens to `index.css` before using in components.
- **Alternatives Considered:** Standard Tailwind palette classes (rejected because they hardcode literal colors rather than semantic roles).

---

## 2. Open Strategic Questions & Decisions for Future Sprints

1. **Question 1: When should PostgreSQL Row-Level Security (RLS) be mandated?**
   - *Current State:* RLS is planned for Phase 6. For single-tenant and self-hosted instances, application-level scoping is fully sufficient.
   - *Recommendation:* Introduce RLS migrations prior to any multi-tenant SaaS commercial pilot.
2. **Question 2: Should GeetorusAI support local vector embeddings via Ollama?**
   - *Current State:* Vector memory currently uses OpenAI text-embedding-3 or configured provider embeddings.
   - *Recommendation:* Add native Ollama embedding driver (e.g. `nomic-embed-text`) to enable 100% air-gapped memory retrieval.
3. **Question 3: How should multi-board operator quorum be governed?**
   - *Current State:* V1 assumes a single board operator per company instance.
   - *Recommendation:* Implement multi-signature M-of-N voting for enterprise organizations in Phase 6.

