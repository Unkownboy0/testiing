# 08 — Final System Architecture & Technical Design

**Document ID:** `GEETORUS-ARCH-08`  
**Classification:** Target System Architecture & Technical Blueprint  
**Baseline Codebase:** GeetorusAI Monorepo  
**Date:** October 30, 2026  
**Status:** Approved Target Architecture  

---

## 1. High-Level System Architecture Topology

GeetorusAI uses a centralized control-plane topology where the API Server coordinates turn-based agent execution, persistence, and external tool calls, while the Rust Runner Supervisor enforces durable execution and workspace isolation.

```mermaid
graph TD
    subgraph ClientTier [Client & Integration Layer]
        SPA[React 19 SPA :3100]
        CLI[geetorusai CLI]
        ChatSync[Chat Bridge: Discord / Slack / Teams / TG]
    end

    subgraph GatewayTier [API Gateway & Ingestion Layer]
        Router[Domain Express Routers :3100]
        AuthGuard[JWT Auth & RBAC Guard]
        RateLimiter[Connection & Quota Throttler]
    end

    subgraph ControlPlaneTier [Autonomous Control Plane Kernel]
        Heartbeat[Heartbeat Scheduling Daemon]
        Watchdog[Recovery Watchdog & Lock Reconciler]
        Approvals[HITL Approvals State Machine]
        BudgetEngine[Financial Hard-Stop Budget Engine]
    end

    subgraph IntelligenceTier [Speculative Intelligence & Routing]
        SpecEngine[Speculative Fast-Draft Engine]
        PonytailLadder[Ponytail Anti-Overengineering Ladder]
        ModelRouter[Hybrid Router & Circuit Breakers]
    end

    subgraph ExecutionTier [Execution Runtime & Isolation]
        RustSupervisor[Rust Runner Supervisor]
        OutboxACK[Mode 0600 Durable Outbox & ACKs]
        WorktreePool[Git Worktree Isolated Workspaces]
        MCPGateway[MCP Tool Gateway & Stdio Proxies]
    end

    subgraph PersistenceTier [Sovereign State & Storage]
        DrizzleORM[Drizzle ORM Engine]
        PostgresDB[(Embedded / External PostgreSQL - 137 Tables)]
        VectorIndex[(Hybrid BM25 + Vector Embeddings)]
        LocalBackup[(Gzip Hourly Database Dumps)]
    end

    subgraph ModelTier [External & Local Inference]
        LocalOllama[Local Ollama / vLLM Models]
        CloudFrontier[Frontier APIs: Claude / GPT-4o / Grok]
    end

    %% Wiring
    SPA <-->|REST & WebSockets| Router
    CLI <-->|REST API| Router
    ChatSync <-->|Webhooks & Events| Router

    Router --> AuthGuard --> RateLimiter
    RateLimiter --> ControlPlaneTier

    Heartbeat <--> DrizzleORM
    ControlPlaneTier --> IntelligenceTier

    SpecEngine --> PonytailLadder
    SpecEngine --> ModelRouter

    ModelRouter --> LocalOllama
    ModelRouter --> CloudFrontier

    IntelligenceTier --> ExecutionTier
    ExecutionTier --> RustSupervisor
    RustSupervisor --> OutboxACK
    RustSupervisor --> WorktreePool
    WorktreePool <--> MCPGateway

    DrizzleORM <--> PostgresDB
    PostgresDB <--> VectorIndex
    PostgresDB --> LocalBackup
```

---

## 2. Agent Execution Lifecycle & State Machine

Every task dispatched to an agent follows a deterministic state machine managed by `server/src/services/heartbeat.ts`:

```mermaid
stateDiagram-v2
    [*] --> Backlog: Task Created by Human or Parent Agent
    Backlog --> Queued: Assigned to Agent & Reporting Line Verified
    Queued --> Running: Heartbeat Scheduler Wakes Agent
    
    state Running {
        [*] --> ContextMinimization: Ponytail Deduplication
        ContextMinimization --> LocalDraft: Fast Draft via Ollama
        LocalDraft --> SyntaxCheck: Deterministic Regex & AST Gate
        
        SyntaxCheck --> DirectFallback: Syntax Error / Protected File Tamper
        SyntaxCheck --> FrontierVerify: Syntax Valid
        
        FrontierVerify --> ApprovedDiff: Frontier Model Approves
        FrontierVerify --> RefinementAttempt: Critique Provided (Budget > 0)
        RefinementAttempt --> FrontierVerify: Corrected Draft
        FrontierVerify --> DirectFallback: Rejection / Timeout
        
        DirectFallback --> ApprovedDiff: Frontier Direct Generation
        ApprovedDiff --> TestExecution: Run Narrow Vitest Suite
    }

    Running --> AwaitingApproval: Destructive Action / Final Code Sign-Off
    Running --> Failed: Budget Hard-Stop / Unrecoverable Error
    
    AwaitingApproval --> Approved: Human Operator Signs Off
    AwaitingApproval --> Rejected: Human Operator Rejects
    AwaitingApproval --> Expired: Approval Reaper Timeouts
    
    Approved --> Completed: Merge Worktree to Target Branch
    Rejected --> Queued: Agent Iterates with Feedback
    Expired --> Queued: Re-queue or Escalate
    
    Completed --> [*]
    Failed --> [*]
```

---

## 3. Sandboxing & Isolation Architecture

To ensure code execution safety without breaking developer usability:

### Level 1: Local Git Worktree Isolation (Default / Self-Hosted)
- Each task run executes in an ephemeral Git worktree created via `git worktree add -b task-<uuid>`.
- The main branch checkout is never touched directly during agent execution.
- If an agent fails or corrupts a file, the worktree is cleanly pruned (`git worktree remove --force`), leaving the user's primary working directory pristine.

### Level 2: Local Process & File System Sandbox (`local-process-sandbox.ts`)
- Restricts agent child processes from accessing paths outside the designated workspace.
- Deterministically denies access to sensitive configuration files: `.env*`, `.git/*`, `*id_rsa*`, `*.pem`, `packages/db/migrations/*`.
- Binds network sockets strictly to loopback proxies with allowed domain filters.

### Level 3: MicroVM / Container Isolation (Target Commercial Tier)
- For multi-tenant hosting, tasks are dispatched into ephemeral Linux Firecracker microVMs or gVisor sandbox containers with strict memory (1GB) and vCPU (1 core) cgroups.

---

## 4. Speculative Routing & Token Efficiency Flow

```
+-----------------------------------------------------------------------------------+
|                        SPECULATIVE EXECUTION LIFECYCLE                            |
+-----------------------------------------------------------------------------------+
| 1. TASK SUITABILITY GATING                                                        |
|    • Analyze intent via 'analyzeTaskComplexity(prompt)'                           |
|    • Simple queries -> Deterministic / Light model                                |
|    • Security-sensitive -> Direct Frontier execution                             |
|    • Code tasks -> Speculative Fast-Draft Pipeline                                |
+-----------------------------------------+-----------------------------------------+
                                          │
                                          ▼
+-----------------------------------------------------------------------------------+
| 2. LOCAL DRAFT GENERATION ($0 Token Cost)                                         |
|    • Apply Ponytail Context Deduplication                                         |
|    • Invoke Local Ollama Model (e.g. qwen2.5-coder:7b or deepseek-v4.1-flash)      |
|    • Generates candidate unified diff patch (200-400 tokens)                      |
+-----------------------------------------+-----------------------------------------+
                                          │
                                          ▼
+-----------------------------------------------------------------------------------+
| 3. ZERO-COST DETERMINISTIC PRE-VALIDATION                                         |
|    • Check minimal diff length (>20 characters)                                   |
|    • Check structural syntax (balanced braces {} and parens ())                   |
|    • Check path traversal (reject ../) and protected files (.env, .git, keys)     |
|    • IF INVALID -> Fall back directly to Frontier (save verifier tokens)         |
+-----------------------------------------+-----------------------------------------+
                                          │
                                          ▼
+-----------------------------------------------------------------------------------+
| 4. SMART VERIFICATION (Compact Frontier Call)                                     |
|    • Send task prompt + lean context + candidate diff to Claude 3.5 Sonnet        |
|    • Structured JSON Schema response: { approved, confidence, critique, refined } |
|    • Token spend: ~350 prompt tokens + 40 completion tokens (80% smaller)         |
+-----------------------------------------+-----------------------------------------+
                                          │
             ┌────────────────────────────┴────────────────────────────┐
             ▼                                                         ▼
+--------------------------+                             +--------------------------+
| 5A. APPROVED             |                             | 5B. REJECTED             |
| • Apply candidate patch  |                             | • Single refinement turn |
| • Record 70%+ savings    |                             | • Else clean fallback    |
+--------------------------+                             +--------------------------+
```

---

## 5. Persistence, State & Database Architecture

- **PostgreSQL Database:** Single source of truth containing 137 relational tables.
- **Embedded Bootstrap:** `@embedded-postgres/windows` extracts pre-compiled binary into local directory and manages postmaster daemon.
- **Drizzle ORM:** Schema-first TypeScript mapping with fully typed queries and zero raw SQL strings.
- **Transaction Safety:** Multi-table mutations (Issue State + Run Event + Token Accounting + Approval Gate) execute within serializable PostgreSQL transactions.
- **Hybrid Memory Index:** Embeddings stored alongside BM25 searchable text fields, supporting fast hybrid retrieval with metadata filtering.
- **Disaster Recovery:** Automated hourly gzip dumps retained for 26 hours locally.

