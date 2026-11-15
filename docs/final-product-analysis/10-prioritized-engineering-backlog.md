# 10 — Prioritized Engineering Backlog

**Document ID:** `GEETORUS-BKLG-10`  
**Classification:** Actionable Engineering Task Backlog  
**Target:** Sprint Planning & Issue Tracking  
**Date:** October 30, 2026  
**Status:** Ready for Execution  

---

## 1. Backlog Summary Metrics

- **Total Actionable Tasks:** 20
- **Priority P0 (Blockers / Critical Foundations):** 6 Tasks
- **Priority P1 (High-Value Features & Differentiators):** 9 Tasks
- **Priority P2 (Medium Polish & Staged Hardening):** 5 Tasks
- **Total Estimated Effort:** ~145 Engineering Days (across 2–3 full-time engineers)

---

## 2. Actionable Task Register

| Task ID | Pri | Module / Path | Title & Description | Deps | Effort | Verification Method |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **ENG-01** | **P0** | `server/src/index.ts` | **Decompose Monolithic API Router**<br>Extract inline routes from `server/src/index.ts` (>3,200 lines) into modular files under `server/src/routes/v1/`. | None | 4d | Vitest full route integration suite passes. |
| **ENG-02** | **P0** | `packages/db/` | **Windows Embedded Postgres Stale PID Self-Healer**<br>Add auto-removal of orphaned `postmaster.pid` in `migration-runtime.ts` before binary spawn if process is dead. | None | 1d | Simulate abnormal process termination; verify clean restart. |
| **ENG-03** | **P0** | `packages/adapter-utils/` | **Default Wire Speculative Fast-Draft Engine**<br>Ensure `executeSpeculativeTurn` is invoked by default on all task runs with feature flag override. | None | 2d | Run `speculative-engine.test.ts` (16 passed); assert token savings in run ledger. |
| **ENG-04** | **P0** | `server/src/__tests__/` | **Decompose 67k-Line Test File**<br>Split `chat-channels.integration.test.ts` into individual per-channel test files to eliminate Vitest memory exhaustion. | ENG-01 | 3d | Individual test suites run under 500MB RAM each. |
| **ENG-05** | **P0** | `packages/geetorus-runner/` | **WSS Runner Production Bridge Hardening**<br>Implement mutual TLS (mTLS) handshake and authenticated token renewal for remote runners over public WAN. | None | 8d | Chaos runner acceptance test over remote simulated network delay. |
| **ENG-06** | **P0** | `packages/db/` | **PostgreSQL Native Row-Level Security (RLS)**<br>Write migration enabling RLS on all tables with `company_id`; set session context in Drizzle transaction wrapper. | ENG-01 | 7d | Raw SQL injection test failing to read cross-tenant records. |
| **ENG-07** | **P1** | `ui/src/pages/` | **Interactive Memory Librarian View**<br>Build React page allowing operators to view, search, edit, and delete agent memories with confidence score badges. | ENG-01 | 5d | Playwright E2E test verifying memory deletion and edit. |
| **ENG-08** | **P1** | `ui/src/components/` | **Turnkey Virtual Company Onboarding Wizard**<br>Interactive multi-step wizard in UI enabling 1-click provisioning of any of the 17 pre-packaged virtual companies. | None | 4d | User flow test creating company from template in < 60 seconds. |
| **ENG-09** | **P1** | `server/src/services/` | **Multi-Turn AST Compiler Auto-Repair Loop**<br>Capture TypeScript compiler diagnostics (`tsc --noEmit`), extract exact error AST node, and prompt draft model for surgical fix. | ENG-03 | 6d | Synthetic test repairing syntax/type errors automatically. |
| **ENG-10** | **P1** | `packages/adapters/` | **Anthropic & OpenAI Prompt Caching Integration**<br>Add prompt caching headers (`anthropic-beta: prompt-caching`) to Claude and OpenAI adapters for repetitive history. | None | 2d | Verify cached token count in usage headers > 0. |
| **ENG-11** | **P1** | `server/src/services/` | **Interactive Chat Approval Buttons (Slack/Discord)**<br>Implement interactive callback webhooks in chat bridges allowing one-click "Approve / Reject" on HITL requests. | ENG-01 | 5d | Simulate Discord interaction payload and verify approval state transition. |
| **ENG-12** | **P1** | `server/src/services/` | **Automated Approval Reaper Daemon**<br>Wire `reapExpiredApprovals` into the 30-second heartbeat loop to automatically expire stale approvals. | None | 1d | Approval service test asserting auto-reaping after TTL. |
| **ENG-13** | **P1** | `server/src/services/` | **Automated Remote S3 Database Backup Streamer**<br>Add optional S3/R2 upload hook to the hourly gzip backup engine when `S3_BACKUP_BUCKET` is configured. | None | 3d | Mock S3 test asserting successful gzip archive upload. |
| **ENG-14** | **P1** | `ui/src/pages/` | **CFO Cost & Token Savings Analytics Dashboard**<br>Build visual dashboard displaying cumulative dollars saved via speculative execution vs direct frontier baseline. | ENG-03 | 4d | UI visual check asserting metrics match `/api/companies/:id/costs`. |
| **ENG-15** | **P1** | `packages/mcp-server/` | **Universal MCP Server Connector Hub**<br>Add configuration UI and stdio/SSE runner to dynamically connect external Model Context Protocol servers. | None | 6d | Connect external GitHub MCP server and execute tool call. |
| **ENG-16** | **P2** | `server/src/services/` | **OpenTelemetry Tracing & Prometheus `/metrics`**<br>Expose Prometheus-compliant scraping endpoint exporting active agent count, queue depth, and failover counters. | ENG-01 | 4d | Curl `/metrics` asserting Prometheus exposition format. |
| **ENG-17** | **P2** | `packages/adapter-utils/` | **Firecracker / gVisor Linux MicroVM Sandbox Driver**<br>Implement hypervisor-isolated container driver for untrusted code execution on Linux hosts. | None | 15d | Run fork-bomb in sandbox; verify host system remains unaffected. |
| **ENG-18** | **P2** | `cli/` | **Geetorus CLI Benchmark Runner (`geetorusai bench`)**<br>CLI command executing automated SWE-bench lite coding challenges to measure agent accuracy and token spend. | ENG-03 | 5d | Run benchmark command and generate markdown scorecard. |
| **ENG-19** | **P2** | `ui/src/components/` | **Task Thread Monaco Diff Editor Integration**<br>Embed Monaco side-by-side diff viewer directly inside the task approval card for clean visual review. | None | 3d | Visual inspection of unified git diff in UI. |
| **ENG-20** | **P2** | `server/src/services/` | **Multi-Board Operator Tenancy**<br>Support multiple distinct board entities per company instance with custom voting quorum policies. | ENG-06 | 8d | Unit test verifying 2-of-3 board quorum approval. |

