# The Geetorus Story

> **Cheapest & safest AI agent company. Runs free on your own PC, works on Windows too.**

This document is the source of truth for who Geetorus is, why it exists, and what every
part of the product means. Product copy, the README, the website and pitch material should
all read consistently with it. `GOAL.md` holds the long-range vision; this file holds the
identity and the words we use.

---

## 1. What Geetorus is, in one breath

Geetorus lets anyone run a whole company of AI agents — a CEO, engineers, marketers,
reviewers — from one screen, on their own computer, for close to nothing, without letting
those agents touch anything they should not.

## 2. Why Geetorus exists

AI agents got good enough to do real work. Three things still stopped ordinary people and
small teams from using them as a workforce:

1. **Cost.** Agents burn tokens. A busy agent team on paid models can cost more than the
   people it was meant to help. Most tools assume you have a big cloud budget.
2. **Trust.** An agent that can run commands can also delete files, commit to the wrong
   repository or leak secrets. Most tools trust the agent and hope.
3. **Access.** Serious agent tooling assumes a Mac or a Linux server. Most of the world's
   computers run Windows.

Geetorus exists to remove all three. Our test for every feature: *does this make an AI
company cheaper to run, safer to run, or possible to run on the computer people already
have?*

## 3. The name

**Geetorus** = **Gee** + **torus**.

- A **torus** is a ring: a loop with no end. That is how a Geetorus company works — every
  agent wakes, works, reports, gets reviewed and wakes again, in a continuous loop that the
  humans on the board can see and steer at any point.
- **Gee** is the spark — the moment an agent wakes up with a task and gets moving.

The ring is also the logo idea: a closed loop means nothing leaks out — no runaway spend,
no agent escaping its workspace.

> Founder's note: replace or extend this section with the personal origin of the name if
> it has one. The meaning above is the brand meaning we use in product copy.

## 4. Our three promises

### Cheapest
- Runs **free on local models** (Ollama, LM Studio) — no API bill, no rate limit.
- When paid models are used, the **Lean Engine** cuts the tokens every run sends.
- **Budgets with hard stops** per company, agent and project. No surprise invoices.

### Safest
- **Geetorus Shield** confines each agent to its own workspace — on Windows, macOS and Linux.
- **Approvals** gate hires and governed actions; the board can pause, reassign or stop any agent.
- **Self-heal** recovers from crashes and stuck databases without a human restarting anything.

### Runs anywhere
- Works on **Windows** as a first-class platform, not an afterthought — plus macOS and Linux.
- One command to start: `pnpm dev`. The database sets itself up.
- Same product on a laptop, a server, or in Docker.

## 5. What every part means

| Geetorus word | What it is | Why it matters |
|---|---|---|
| **Company** | The top-level unit: a goal, a team of agents, a budget | One Geetorus runs many companies, each sealed off from the others |
| **Board** | The humans in charge | People set goals, approve hires and can stop anything — AI works, humans govern |
| **Agent** | An AI employee with a role, a manager and a job description | Any AI tool can be an employee if it can be woken up and can report back |
| **Pulse** (heartbeat) | One wake-up of an agent: check work, do it, report | The loop of the torus — the company's rhythm, visible in real time |
| **Org chart** | Who reports to whom | Agents delegate and escalate like a real team |
| **Goal chain** | Every task traces up to the company goal | An agent can always answer "why am I doing this?" |
| **Budget** | Token salary per agent, project and company, with hard stops | Cost is a first-class control, not a report after the fact |
| **Approvals** | Review gates for hires and governed actions | Speed where safe, a human where it matters |
| **Skills** | Shared know-how any agent in the company can use and improve | The company gets smarter over time, not just each agent |
| **Routines** | Scheduled or triggered work (cron, webhook, API) | The company runs while you sleep |
| **Lean Engine** | Built-in token savers on every agent run | Same work, fewer tokens — see section 6 |
| **Shield** | Per-agent workspace confinement | An agent can only write where it was assigned |
| **Free Mode** | Agents on local models | Unlimited use at zero model cost |
| **Self-heal** | Automatic recovery of crashed runs and the database | Stays up without babysitting |

## 6. The Lean Engine

The Lean Engine is how Geetorus keeps the "cheapest" promise on paid models. It works in
the background on every agent run; there is nothing to configure.

- **Lean rules** — every new agent session starts with working rules that push the agent
  to write only the code a task needs and to report what it skipped.
- **Lean output** — when installed, command output is condensed before the model reads it.
- **Lean context** — a local compression proxy shrinks prompts for API-key agents.

The Lean Engine is built on open-source components (Ponytail, RTK and Headroom); they are
credited in `packages/goe/THIRD_PARTY_NOTICES.md`. Each part can be switched off on its own
(`GEETORUS_PONYTAIL=off`, `GEETORUS_RTK=off`, `GEETORUS_HEADROOM=off`).

## 7. Geetorus Shield

Shield is how Geetorus keeps the "safest" promise. Turn it on for an agent with
`filesystemScope: "workspace"`.

| Platform | How Shield works | Blocks writes outside | Blocks reads outside |
|---|---|---|---|
| Windows | Low-integrity process (built into Windows) | Yes | Not yet |
| macOS | Seatbelt (built into macOS) | Yes | Configurable |
| Linux | Bubblewrap | Yes | Yes |

If Shield cannot be enforced on a machine, the run refuses to start instead of silently
running unprotected.

## 8. Who Geetorus is for

- **Solo builders and small teams** who want an AI workforce without a cloud budget.
- **Windows users** — students, freelancers and companies whose machines run Windows.
- **Cost-sensitive markets** where every dollar of API spend matters.
- **Teams that need control** — who want agents to move fast but stay inside the lines.

## 9. What Geetorus is not

- **Not a chatbot.** Geetorus runs a team, not a conversation.
- **Not an agent.** Geetorus does not replace Claude Code, Codex, OpenCode or any other
  tool — it employs them, coordinates them and keeps them in check.
- **Not cloud-only.** Your company can live entirely on your own machine.

## 10. How we sound

- **Plain and direct.** Say what it does and what it costs. No hype words.
- **Honest about limits.** If something works on Linux but not yet on Windows, say so.
- **Builder to builder.** We write for people who will actually run this.

**Taglines**

- Cheapest & safest AI agent company. Runs free on your own PC, works on Windows too.
- Your AI company, on your computer.
- Run a team of AI agents for free — safely.
- The loop that runs your AI company.
