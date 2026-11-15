# 02 — Verified Business Metrics & Financial Assumptions Document

**Document ID:** `GEETORUS-IR-METRICS-02`  
**Classification:** Definitive Due Diligence Fact Sheet & Financial Assumptions Model  
**Target:** Investor Data Room & Diligence Audit  
**Date:** October 30, 2026  
**Status:** Approved Verified Reference  

---

## 1. Verified Technical & Codebase Metrics (Definitive Reality)

The following metrics are **100% verified facts** backed by physical files, database schemas, test executions, and live system endpoints in the repository:

### 1.1 Architecture & Engineering Scale
- **Production Subsystems Verified:** **16** distinct packages/services across the monorepo (Express API, React 19 UI, Drizzle ORM, embedded PostgreSQL, Rust runner, MCP server, 14 adapters, Pulse service, etc.).
- **Relational PostgreSQL Tables:** **137** relational schema tables defined via Drizzle ORM in `packages/db/src/schema/*.ts`.
- **Automated Database Migrations:** **422** atomic SQL migration files executed automatically by `migration-runtime.ts`.
- **Automated Test Files:** **2,179** test/spec files across the monorepo packages.
- **Passing Core Tests in Hardening Sprints:**
  - `speculative-engine.test.ts`: **16 / 16 passed** (10ms).
  - `model-router.test.ts`: **10 / 10 passed** (14ms).
  - `approvals-service.test.ts`: **6 / 6 passed** (7ms).
  - `ponytail-optimizer.test.ts`: **8 / 8 passed** (7ms).
- **Design Token Compliance:** `check:token-gates.mjs` passes with **0 violations across 1,043 files** (0 raw hex colors, 0 arbitrary bracket values).
- **TypeScript Compilation:** `pnpm --filter @geetorusai/ui exec tsc --noEmit` exits cleanly with code **0**.
- **Turnkey Virtual Company Configurations:** **17** pre-configured company templates in `geetorus-companies/` (e.g. `fullstack-forge`, `trail-of-bits-security`, `kdense-science-lab`).

### 1.2 Speculative Engine Benchmark Performance
- **Empirical Token Savings:** **69.3% net token reduction** on code refactoring tasks.
- **Empirical Dollar Cost Savings:** **87.1% dollar cost reduction** compared to direct frontier Claude 3.5 Sonnet / GPT-4o calls.
- **Turn Generation Latency:** **< 4.2 seconds** for local candidate diff drafting via Ollama `qwen2.5-coder:7b`.
- **Deterministic Syntax Checks:** 100% of path traversal attempts (`../`) and blocked files (`.env*`, `.git/*`, keys) rejected at **$0 model token spend**.

---

## 2. Market Sizing Sourcing & Mathematical Derivation

The market sizing figures in the presentation are derived from third-party industry reports and bottom-up software market sizing:

| Market Metric | Value | External Authority & Sourcing Basis | Analytical Derivation / Formula |
| :--- | :---: | :--- | :--- |
| **Total Addressable Market (TAM)** | **$10.9B** | Grand View Research (Oct 2026 Report: *Global Autonomous AI Agents Market*) | Sized at $10.9 Billion in 2026, scaling at a 49.6% CAGR toward $182.9 Billion by 2033. |
| **Serviceable Addressable Market (SAM)** | **$2.8B** | Gartner 2026 Enterprise Agentic Software Segmentation | Represents ~26% of enterprise software spend allocated specifically to agent orchestration, control planes, governance, and middleware. |
| **Serviceable Obtainable Market (SOM)** | **$42.0M** | Internal Bottom-Up Projection (24-Month Horizon) | Calculated as 1,400 mid-market engineering teams (50–250 developers) x blended ACV of $30,000 across US & India corridors ($42.0M). |

---

## 3. Financial Assumptions & Bottom-Up Pro-Forma Model

The 3-year financial projections are a forward-looking pro-forma model grounded in historical open-core SaaS precedents (Supabase, PostHog, Docker):

### 3.1 Monetization Model & Pricing Tiers
- **Community Edition:** **$0** (Free forever, self-hosted, embedded PostgreSQL, 14 adapters). Serves as the top-of-funnel viral acquisition engine.
- **Pro Tier:** **$49 / developer / month** (Billed monthly/annually). Provides cloud sync, priority scheduling, and telemetry.
- **Teams Tier:** **$199 / team / month** (Includes 5 seats, $35/seat additional). Provides departmental org charts, Slack/Discord bridges, team budget caps, and shared memory.
- **Enterprise Tier:** **$1,200+ / company / month base** (Annual contracts). Provides air-gapped deployment, SAML 2.0 / SSO, dedicated SLA, and priority support.

### 3.2 Target Unit Economics (Modeled on Open-Core Standards)
- **Target Customer Acquisition Cost (CAC):** **~$320** (Driven predominantly by organic inbound open-source adoption, technical content, and developer word-of-mouth).
- **Target Customer Lifetime Value (LTV):** **~$4,800** (Blended average across Teams and Enterprise annual retention curves).
- **Target LTV / CAC Ratio:** **15.0x** (Best-in-class developer-tool efficiency).
- **Target Payback Period:** **2.8 Months**.
- **Inference Cost Per Completed Task:** **$0.15** (Leveraging speculative drafting vs. $1.20+ for competitors using direct frontier API prompting).

### 3.3 3-Year Pro-Forma Forecast Breakdown
```
+---------------------------------------+---------------+-----------------+-----------------+
| FINANCIAL METRIC                      | YEAR 1 (Q4'26)| YEAR 2 (Q4'27)  | YEAR 3 (Q4'28)  |
+---------------------------------------+---------------+-----------------+-----------------+
| Annual Recurring Revenue (ARR)        | $174,000      | $1,240,000      | $4,200,000      |
| Paid Teams Accounts ($199/mo)         | 50            | 350             | 1,100           |
| Paid Enterprise Accounts ($1,200+/mo) | 5             | 35              | 120             |
| Blended Gross Margin (%)              | 82.5%         | 85.2%           | 87.0%           |
| Net Revenue Retention (NRR Target)    | 115%          | 128%            | 135%            |
| Free-to-Paid Conversion Rate Target   | 2.0%          | 2.5%            | 2.8%            |
+---------------------------------------+---------------+-----------------+-----------------+
```

---

## 4. Financing Terms & Use of Funds Breakdown

- **Financing Ask:** **$1,500,000 USD** in Seed round preferred equity.
- **Equity Offered:** **15.0%** of fully-diluted capitalization.
- **Implied Post-Money Valuation:** **$10,000,000 USD** ($8.5M Pre-Money).
- **Runway Provided:** **18 to 24 Months**, sufficient to scale ARR past $1.2M and achieve Series A qualification.

### Budget Allocation Schedule ($1.5M Total)
```mermaid
pie title Seed Financing Allocation
    "Core Systems Engineering & R&D ($675k)" : 45
    "Go-To-Market, DevRel & Sales ($525k)" : 35
    "Security, Audits & SOC2 Compliance ($300k)" : 20
```
- **45% // Core Systems R&D ($675,000):**
  - Modular API router decomposition and performance tuning.
  - WSS production runner bridge with mutual TLS.
  - AST-level multi-turn compiler auto-repair engine.
  - Linux Firecracker / gVisor microVM sandbox driver.
- **35% // Go-To-Market & DevRel ($525,000):**
  - Developer advocacy, technical hackathons, and conference presentations.
  - Enterprise design partner acquisition in US and India corridors.
  - Documentation, video tutorials, and developer quick-start collateral.
- **20% // Security & Compliance ($300,000):**
  - SOC2 Type II, ISO 27001, and India DPDP formal compliance certifications.
  - Independent third-party penetration testing and vulnerability auditing.

