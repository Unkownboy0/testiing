# 06 — Recommended Product Vision & North Star Architecture

**Document ID:** `GEETORUS-VIS-06`  
**Classification:** Product Definition & North Star Guide  
**Target Horizon:** 2026–2028  
**Date:** October 30, 2026  
**Status:** Approved Product Direction  

---

## 1. The North Star Statement

> **"To provide the world's most reliable, cost-efficient, and sovereign control plane for autonomous AI agent organizations—enabling engineering teams to deploy governed fleets of virtual workers that execute complex software projects with guaranteed safety, transparent costs, and zero vendor lock-in."**

---

## 2. Core Product Identity: The Virtual Company Operating System

GeetorusAI redefines the relationship between human engineers and artificial intelligence. Rather than treating an LLM as a conversational chatbot or a single code autocomplete plugin, GeetorusAI structures AI agents as a **fully functioning, governed engineering organization**.

```
+-----------------------------------------------------------------------------------+
|                        THE VIRTUAL COMPANY PARADIGM                               |
+-----------------------------------------------------------------------------------+
|  HUMAN FOUNDER / BOARD OF DIRECTORS                                               |
|  Sets strategic goals, defines budget caps, and approves critical production diffs|
|                                     │                                             |
|                                     ▼                                             |
|  VIRTUAL TECH LEAD / ARCHITECT AGENT                                              |
|  Decomposes goals into structured tasks, assigns issues, and enforces standards   |
|                  │                                     │                          |
|                  ▼                                     ▼                          |
|  SPECIALIZED DEVELOPER AGENT                 SECURITY AUDITOR AGENT               |
|  Writes code, drafts diffs via Ollama        Scans dependencies, audits RBAC      |
|                  │                                     │                          |
|                  ▼                                     ▼                          |
|  SMART VERIFIER & QA AGENT (Frontier Model) ◄──────────┘                          |
|  Runs tests, verifies diff correctness, checks Ponytail YAGNI ladder              |
|                  │                                                                |
|                  ▼                                                                |
|  GOVERNED MERGE & DEPLOYMENT                                                      |
|  Submits verified patch for human board sign-off before committing to master      |
+-----------------------------------------------------------------------------------+
```

---

## 3. The 4 Product Tenets

### Tenet 1: Minimum Code, Maximum Correctness (The Ponytail Doctrine)
- **Principle:** AI agents should write the absolute minimum amount of code necessary to solve the issue. Bloated abstractions, premature generic frameworks, and duplicated helper functions are treated as critical defects.
- **Enforcement:** Every agent diff is evaluated against the 5-step decision ladder (YAGNI -> Audit Existing -> Native First -> Direct Expression -> Minimal Code). If an existing utility covers the requirement, the diff is rejected.

### Tenet 2: Radical Cost Containment (The Speculative Engine)
- **Principle:** Enterprise adoption is blocked by unpredictable LLM token bills. GeetorusAI guarantees that 70%+ of code drafting happens on local or inexpensive models (Ollama / vLLM), reserving paid frontier models exclusively for targeted verification diffs.
- **Enforcement:** Speculative execution is active by default. The system continuously tracks and visualizes tokens saved and dollars retained on every single task run.

### Tenet 3: Sovereign Autonomy (Local-First & Neutral)
- **Principle:** Intellectual property must remain under the customer's exclusive control. GeetorusAI can run completely air-gapped on local hardware with zero external cloud dependencies.
- **Enforcement:** 14 pluggable adapters support on-premise inference engines. Secrets are encrypted locally via AES-GCM. Database, vector memory, and backups are self-contained.

### Tenet 4: Absolute Operational Auditability
- **Principle:** No agent ever performs a destructive action invisibly. Every command, tool invocation, token spend, and file modification is permanently recorded in an immutable ledger.
- **Enforcement:** High-risk actions require cryptographic human sign-off. Expired or unmonitored requests are safely reaped.

---

## 4. End-to-End User Experience Journey (The Target Flow)

```mermaid
sequenceDiagram
    autonumber
    actor Founder as Human Founder / Operator
    participant UI as Geetorus Web Dashboard
    participant API as Control Plane API Server
    participant HB as Heartbeat Orchestrator
    participant SpecEngine as Speculative Engine
    participant Ollama as Local Draft Model (Ollama)
    participant Frontier as Smart Verifier (Claude / GPT-4o)
    participant Worktree as Git Workspace Worktree

    Founder->>UI: Create Goal: "Implement Redis Cache TTL Eviction"
    UI->>API: POST /api/companies/:id/issues
    API->>HB: Enqueue Task in Active Turn Schedule
    HB->>Worktree: Provision Isolated Git Worktree
    HB->>SpecEngine: Execute Speculative Task Turn
    SpecEngine->>Ollama: Generate Candidate Diff (Local, Fast, $0)
    Ollama-->>SpecEngine: Candidate Diff (35 lines)
    SpecEngine->>SpecEngine: Deterministic Syntax & Protected-File Check
    SpecEngine->>Frontier: Verify Diff Correctness & Test Alignment
    Frontier-->>SpecEngine: {"approved": true, "confidence": 0.98}
    SpecEngine->>Worktree: Apply Diff & Run Narrow Vitest Suite
    Worktree-->>HB: Tests Passed (6/6)
    HB->>UI: Present Approval Request with Diffs & Token Metrics
    UI->>Founder: Slack/Discord Alert: "Task Ready for Sign-Off ($0.001 spend, 82% saved)"
    Founder->>UI: Click "Approve & Merge"
    UI->>API: POST /api/companies/:id/approvals/:id/approve
    API->>Worktree: Commit to Branch and Trigger Deployment
```

---

## 5. North Star Metrics

To ensure the product team stays focused on genuine user value rather than vanity metrics, GeetorusAI measures success against 5 quantitative North Star metrics:

1. **Token Cost per Completed Task:** Dollar cost of external LLM inference per successfully verified and merged task (Target: `< $0.15` per resolved issue).
2. **Task First-Turn Pass Rate:** Percentage of autonomous agent tasks completed and verified without requiring human code rework (Target: `> 85%`).
3. **Recovery SLA:** Time taken for an interrupted agent run to cleanly recover after process termination or network partition (Target: `< 30 seconds`).
4. **Time-to-First-Agent (TTFA):** Elapsed time from downloading the repository to having a running agent completing a task (Target: `< 3 minutes`).
5. **Zero Token Gate Violations:** Number of raw hex codes or un-tokenized styling rules across all frontend components (Target: `0 violations`).

