# 03 — Investor Diligence Binder: Required Evidence Checklist

**Document ID:** `GEETORUS-IR-EVID-03`  
**Classification:** Pre-Meeting Due Diligence Binder & Evidence Register  
**Audience:** Founders, Legal Counsel, and Venture Due Diligence Analysts  
**Date:** October 30, 2026  
**Status:** Mandatory Diligence Checklist  

---

## 1. Executive Diligence Objective

Before presenting the GeetorusAI business pitch deck to institutional venture capital investors, angel syndicates, or enterprise strategic funds, the founding team must assemble and verify the following diligence artifacts. This checklist prevents due-diligence disqualification and substantiates every material claim made in the pitch.

---

## 2. Comprehensive Evidence Checklist by Diligence Domain

### Domain 1: Corporate, Legal & Intellectual Property
| Item ID | Required Evidence Document | Description & Specific Requirement | Status | Location / Owner |
| :---: | :--- | :--- | :---: | :--- |
| **CORP-01** | **Certificate of Incorporation** | Legal entity registration papers (India / Delaware C-Corp flip if applicable). | `MANDATORY` | Legal Counsel |
| **CORP-02** | **Cap Table Spreadsheet** | Fully-diluted cap table showing founder equity, option pool, and SAFEs. | `MANDATORY` | Founder / CFO |
| **CORP-03** | **Proprietary Information & Inventions Agreements (PIIA)** | Signed IP assignment agreements from all core contributors assigning code to entity. | `CRITICAL` | Founder / Legal |
| **CORP-04** | **Open Source License Audit (FOSSA / Snyk)** | Automated scan proving zero GPL-3 / copyleft contamination in published packages. | `VERIFIED` | Monorepo uses MIT / Apache 2.0 |

---

### Domain 2: Technical Architecture & Codebase Verifiability
| Item ID | Required Evidence Document | Description & Specific Requirement | Status | Location / Owner |
| :---: | :--- | :--- | :---: | :--- |
| **TECH-01** | **Live Repository Access & Commit History** | Read access to `geetorusai/` monorepo showing verified git commit tree and author logs. | `VERIFIED` | GitHub Repository |
| **TECH-02** | **Test Execution Logs (CI / CD)** | Clean GitHub Action run logs asserting all 2,179 unit, integration, and E2E tests pass. | `VERIFIED` | `.github/workflows/` |
| **TECH-03** | **Design Token Verification Log** | Terminal output of `pnpm check:token-gates` showing 0 violations across 1,043 files. | `VERIFIED` | `scripts/check-token-gates.mjs` |
| **TECH-04** | **TypeScript Compiler Output** | Clean execution log of `pnpm --filter @geetorusai/ui exec tsc --noEmit` exiting with code 0. | `VERIFIED` | `ui/` Package Manifest |
| **TECH-05** | **Database Migration Verification** | Live verification that embedded PostgreSQL boots and applies all 422 migrations on `pnpm dev`. | `VERIFIED` | `packages/db/` |

---

### Domain 3: Benchmark & Performance Proof
| Item ID | Required Evidence Document | Description & Specific Requirement | Status | Location / Owner |
| :---: | :--- | :--- | :---: | :--- |
| **BENCH-01** | **Speculative Token Savings Log** | Benchmark log of `speculative-engine.test.ts` showing prompt, completion, and dollars saved. | `VERIFIED` | `packages/adapter-utils/` |
| **BENCH-02** | **Runner Crash Chaos Test Video** | Recorded screen capture showing supervisor process killed with `kill -9` and cleanly recovering. | `RECOMMENDED` | Engineering Lead |
| **BENCH-03** | **Zero-DevOps 3-Minute Demo Video** | Unedited video recording of `git clone` ➔ `pnpm dev` ➔ Live Virtual Company running on port 3100. | `RECOMMENDED` | Product Lead |

---

### Domain 4: Commercial, Financial & Pipeline Evidence
| Item ID | Required Evidence Document | Description & Specific Requirement | Status | Location / Owner |
| :---: | :--- | :--- | :---: | :--- |
| **FIN-01** | **3-Year Pro-Forma Financial Model** | Excel / Google Sheets model with bottom-up headcount, CAC, LTV, and burn rate tabs. | `MANDATORY` | Finance / Founder |
| **FIN-02** | **Design Partner Letters of Intent (LOIs)** | Executed non-binding LOIs or pilot agreements from initial enterprise trial users. | `HIGH VALUE` | GTM Lead |
| **FIN-03** | **Community / Download Analytics** | Exported analytics from npm, Docker Hub, and GitHub repository traffic dashboard. | `MANDATORY` | DevRel Lead |
| **FIN-04** | **Pricing & Packaging Schedule** | 1-page document detailing feature gates between Community, Pro, Teams, and Enterprise. | `VERIFIED` | `docs/investor-readiness/` |

---

### Domain 5: Cybersecurity, Threat Model & Compliance
| Item ID | Required Evidence Document | Description & Specific Requirement | Status | Location / Owner |
| :---: | :--- | :--- | :---: | :--- |
| **SEC-01** | **STRIDE Threat Model Specification** | Documented analysis of AI agent attack surfaces and code boundary mitigations. | `VERIFIED` | `docs/final-product-analysis/12-security-and-reliability-plan.md` |
| **SEC-02** | **Vulnerability Disclosure Policy** | Public security advisory reporting process published in repository `SECURITY.md`. | `VERIFIED` | `SECURITY.md` |
| **SEC-03** | **SOC2 Type II Readiness Roadmap** | Gap assessment and milestone plan for achieving enterprise SOC2 certification. | `PLANNED` | Phase 6 Roadmap |

---

## 3. Recommended Diligence Virtual Data Room (VDR) Structure

When granting investors access to the confidential Data Room under mutual NDA, organize documents into the following directory layout:
```
VDR_GEETORUSAI_SEED/
├── 01_Executive_Summary_and_Pitch/
│   ├── GeetorusAI_Investor_Ready_Pitch.pptx
│   └── Executive_Brief_2026.pdf
├── 02_Corporate_and_Legal/
│   ├── Certificate_of_Incorporation.pdf
│   ├── Cap_Table_Fully_Diluted.xlsx
│   └── Standard_PIIA_Agreements.pdf
├── 03_Financials_and_Model/
│   ├── Pro_Forma_3Year_Model.xlsx
│   └── Use_of_Funds_Schedule.pdf
├── 04_Technology_and_Architecture/
│   ├── GeetorusAI_Detailed_Technical_Pitch.pptx
│   ├── Master_System_Architecture_Spec.pdf
│   └── Benchmark_Reproducibility_Guide.md
├── 05_Security_and_Compliance/
│   ├── STRIDE_Threat_Model_and_Controls.pdf
│   └── Dependency_Vulnerability_Scan.pdf
└── 06_Demonstration_and_Media/
    ├── 3Minute_Zero_DevOps_Setup.mp4
    └── Speculative_Execution_Proof.mp4
```

