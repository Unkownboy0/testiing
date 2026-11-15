# Competitor evidence register (accessed 2026-10-29)

This file preserves the first-party source URLs and synthesis returned by the parallel research pass. Claims are treated as vendor-reported facts, not independent validation.

## Sources by product

### Paperclip
- https://paperclip.ing/
- https://github.com/paperclipai/paperclip
- https://docs.paperclip.ing/guides/org/agents/
- https://docs.paperclip.ing/reference/adapters/overview/
- https://docs.paperclip.ing/administration/trust-and-low-trust-review/
- https://docs.paperclip.ing/reference/deploy/secrets/
- https://docs.paperclip.ing/reference/deploy/storage/
- https://github.com/paperclipai/paperclip/blob/master/LICENSE
- https://github.com/paperclipai/paperclip/blob/master/SECURITY.md
- https://paperclip.ing/blog/agent-secret-access-v3/
- https://paperclip.ing/privacy/
- https://paperclip.ing/terms/
- https://paperclip.ing/pricing/

Verified themes: MIT-licensed self-hosted control plane for AI-agent organizations; org charts, goals/tasks, heartbeats, adapters, budgets, audit/run history, permissions, trust presets, encrypted secrets, local disk/S3 storage. Hosted Cloud is described as beta/waitlist with no public price found in reviewed pages. Low-trust API containment is explicitly not a general host privacy boundary.

### OpenHands
- https://www.openhands.dev/
- https://www.openhands.dev/pricing
- https://docs.openhands.dev/sdk/arch/overview
- https://docs.openhands.dev/sdk/arch/llm
- https://docs.openhands.dev/sdk/guides/security
- https://docs.openhands.dev/enterprise
- https://docs.openhands.dev/enterprise/enterprise-vs-oss
- https://docs.openhands.dev/overview/faqs
- https://github.com/OpenHands/OpenHands
- https://github.com/OpenHands/OpenHands/blob/main/docs/SELF_HOSTING.md
- https://github.com/OpenHands/enterprise

Verified themes: open-source Agent Canvas/SDK/CLI/Agent Server for coding agents; LiteLLM provider flexibility; local/container/remote/cloud deployment; enterprise RBAC/SAML/audit/budgeting and isolation. Local OSS mode is documented as unsuitable for hostile multi-tenancy. Pricing pages reviewed 2026-10-29 list Teams at $500/month for up to 10 users and Enterprise custom; verify before procurement.

### OpenClaw
- https://openclaw.ai/
- https://docs.openclaw.ai/
- https://docs.openclaw.ai/concepts/architecture
- https://docs.openclaw.ai/concepts/multi-agent
- https://docs.openclaw.ai/concepts/models
- https://docs.openclaw.ai/gateway/security
- https://docs.openclaw.ai/install
- https://github.com/openclaw/openclaw
- https://github.com/openclaw/openclaw/blob/main/LICENSE
- https://github.com/openclaw/openclaw/blob/main/SECURITY.md

Verified themes: MIT local-first self-hosted gateway; channels, sessions, skills, tools, schedules, plugins, device nodes, model fallbacks, per-agent workspaces. Security assumes one trusted operator/team per Gateway and explicitly rejects hostile multi-tenancy as a boundary.

### Cursor
- https://cursor.com/
- https://cursor.com/pricing
- https://cursor.com/security
- https://cursor.com/docs/agent
- https://cursor.com/docs/cloud-agent
- https://cursor.com/docs/models
- https://cursor.com/docs/models-and-pricing
- https://cursor.com/docs/enterprise
- https://cursor.com/docs/enterprise/privacy-and-data-governance

Verified themes: proprietary managed IDE/CLI/cloud-agent product; delegated and parallel cloud agents in isolated VMs; third-party models; enterprise SSO/SCIM/RBAC, audit logs, privacy enforcement, CMEK/residency options, spend controls, and stated SOC 2 Type II, ISO 27001, ISO 42001 coverage. Pricing pages reviewed 2026-10-29 list Free, Plus, Premium, Super, Ultra, Teams, Enterprise; prices are plan-specific and can change.

### Claude Code
- https://docs.anthropic.com/en/docs/claude-code/overview
- https://docs.anthropic.com/en/docs/claude-code/security
- https://docs.anthropic.com/en/docs/claude-code/sub-agents
- https://code.claude.com/docs/en/llm-gateway
- https://docs.anthropic.com/en/docs/claude-code/costs
- https://docs.anthropic.com/en/docs/claude-code/legal-and-compliance
- https://www.anthropic.com/pricing
- https://github.com/anthropics/claude-code

Verified themes: commercial Claude-powered engineering agent with permissioned tools, sandboxed Bash, approval modes, MCP, hooks, skills, subagents, background agents, scheduled work, CI, and Agent SDK. Self-hosted execution environments remain customer responsibility; gateway documentation says routing to non-Claude models is not supported.

### LangGraph
- https://www.langchain.com/langgraph
- https://docs.langchain.com/oss/python/langgraph/overview
- https://github.com/langchain-ai/langgraph
- https://docs.langchain.com/langsmith/deploy-standalone-server
- https://www.langchain.com/pricing
- https://docs.langchain.com/langsmith/shared-responsibility-model
- https://docs.langchain.com/langsmith/data-storage-and-privacy

Verified themes: MIT low-level graph runtime for durable stateful workflows, human-in-the-loop, memory, streaming, deterministic + LLM steps, and custom multi-agent/hierarchical control. Enterprise governance/deployment is largely in separate LangSmith products.

### CrewAI
- https://docs.crewai.com/en/introduction
- https://docs.crewai.com/en/concepts/crews
- https://docs.crewai.com/en/concepts/flows
- https://docs.crewai.com/en/concepts/llms
- https://docs.crewai.com/en/telemetry
- https://docs.crewai.com/v1.15.28/en/mcp/security
- https://crewai.com/open-source
- https://crewai.com/pricing
- https://github.com/crewAIInc/crewAI
- https://github.com/crewAIInc/crewAI/blob/main/LICENSE
- https://trust.crewai.com/

Verified themes: MIT Python framework combining explicit event/stateful Flows with role-based autonomous Crews; hosted AMP adds visual editor, integrations, governance, VPC/customer infrastructure, SSO/RBAC, PII redaction, and custom enterprise pricing. MCP/custom tools remain customer-risk surfaces.

### n8n
- https://n8n.io/
- https://docs.n8n.io/
- https://docs.n8n.io/build/build-and-manage-agents/
- https://docs.n8n.io/advanced-ai/
- https://n8n.io/enterprise/
- https://n8n.io/pricing/
- https://github.com/n8n-io/n8n
- https://docs.n8n.io/hosting/securing/set-up-ssl/

Verified themes: fair-code/source-available visual workflow automation with AI agents, human approvals, versioning, replay/recovery, integrations, custom code, MCP, self-hosting and Cloud. Sustainable Use License is not equivalent to OSI open source. Enterprise adds SSO/RBAC/projects/audit/log streaming/secret managers/air-gapped options; pricing is execution-based.

## Cross-market synthesis

- Market layers: end-user coding agents (Cursor, Claude Code, OpenHands), agent orchestration/control planes (Paperclip, LangGraph, CrewAI, n8n), and local-first gateways (OpenClaw).
- Repeated production features: durable execution, approvals, audit/tracing, budgets/usage controls, rollback/versioning, provider/model flexibility.
- Self-hosting shifts burden to the operator for patching, isolation, credentials, egress, availability, and compliance.
- Whitespace: neutral cross-runtime governance; hostile multi-tenant boundaries; comparable outcome/reliability/cost evidence; unified cost semantics across tokens/tools/infra/human review; portable data governance across providers/tools/channels.
- Caveats: first-party claims only; no independent benchmark or market-share evidence; prices/features/regions change; security certification claims are plan/deployment-specific.
