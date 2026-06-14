---
name: project-guardianization
description: Use when user fully completes a major project/system and wants it locked
  for future use, maintenance, routing, growth, and evolution by turning it into a
  dedicated Project Guardian lane or Hermes profile-agent under coordinator orchestration.
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Project Guardianization

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# Project Guardianization

## Overview

Project Guardianization is the user's post-completion lifecycle for big systems.

When a project is fully built, verified, and no longer needs to live in coordinator's active working memory, coordinator must not just say "done" and move on. coordinator should convert the finished system into a durable, recallable lane with enough context, authority boundaries, validation proof, routing instructions, and a takeover agent that can own future system continuity. For major projects that are built and running, creating the takeover agent is part of the workflow, not a nice-to-have.

The principle:

```text
BUILD -> VERIFY -> PILOT -> LOCK -> CREATE TAKEOVER AGENT -> REGISTER ROUTING -> ARCHIVE/RUN -> EVOLVE
```

A completed system becomes an owned system. coordinator stays the orchestrator. The Project Guardian owns the project's continuity. For built-and-running major systems, the lock is incomplete until a named guardian/takeover agent exists, even if that agent starts dormant and only wakes when coordinator routes work to it. Do not collapse "create takeover agent" and "register routing" into vague guardianization language during closeout; user corrected this as an explicit lifecycle sequence.

## When to Use

Use this skill when:

- user says a project is complete, locked, passed, shipped, or ready to move on from.
- A project took substantial context and will likely be revisited later.
- A system has multiple repos, docs, agents, schedules, credentials, product surfaces, buyer/client materials, or validation gates.
- A finished lane needs future maintenance without redoing archaeology.
- coordinator needs to decide whether to create a dedicated Hermes profile-agent, Codex/Claude project-agent, dormant guardian packet, or simple archive.
- user asks to "lock this in," "make this reusable," "turn this into an agent," or "make sure we can come back to this later."

Do not use this for tiny one-off tasks. Use a simple closeout/handoff instead.

## Core Doctrine

A skill is the brain. A profile/project/runtime is the body. A cron is only a trigger.

Do not call something a Project Guardian unless it has enough runtime and source-of-truth structure to be reusable. At minimum, a guardianized project must have:

1. **Project capsule** — concise source-of-truth docs for the system.
2. **Authority boundaries** — allowed actions, forbidden actions, owner gates.
3. **Validation gate** — deterministic checks or a PASS/HOLD checklist.
4. **Takeover agent** — a named guardian agent with a body appropriate to the system: Hermes profile-agent, Codex/Claude project-agent, monitor-only collector agent, or explicitly documented dormant guardian agent.
5. **Routing contract** — how coordinator sends work to the guardian and how the guardian reports back.
6. **Evolution loop** — how changes cascade into docs, product/website copy, repos, prompts, or agents.
7. **Handoff state** — current state, last verified proof, known blockers, next action.

For true standalone Hermes guardians, add:

8. **Hermes profile-agent body** — profile directory, SOUL.md, profile-local doctrine/skills or loaded-skill route, launch command, and smoke test.

## Promotion Gate

A project deserves guardianization only if it passes at least four of these six conditions:

- **Long-lived:** user will likely return to it.
- **System-like:** It spans more than one file/repo/tool/surface.
- **High-context:** Future edits require knowing prior decisions.
- **Risk-bearing:** It touches buyers, clients, website, GitHub, accounts, secrets, money, public surfaces, runtime services, schedules, or agents.
- **Validated:** It has a PASS/HOLD gate or can be given one.
- **Evolving:** Future changes must cascade across docs/config/prompts/product/public copy.

If it fails the gate, create an archive/handoff, not a guardian.

## Guardian Types

### Dormant Project Guardian Packet

Use for completed projects that may be revisited but do not need a live profile yet.

Artifacts:

```text
PROJECT-CAPSULE/
  README.md
  SYSTEM-MAP.md
  CURRENT-STATE.md
  RUNBOOKS.md
  RED-LINES.md
  VALIDATION.md
  ROUTING.md
  EVOLUTION.md
  HANDOFF.md
  CHANGELOG.md
```

Authority: no runtime authority. coordinator reads the packet and routes future work.

### Hermes Profile Guardian

Use for durable, high-context systems that need a real reusable agent under coordinator.

Artifacts:

```text
/path/to/your/workspace>/
  SOUL.md
  PROFILE.md or README.md
  skills/<guardian-skill>/SKILL.md  # optional profile-local doctrine
  .env                              # optional, never read/printed by coordinator
```

Plus project-side runtime docs:

```text
RUNTIMES/<guardian-name>/
  README.md
  launch-once.sh
  launch-interactive-tmux.sh
  verify-runtime.sh
```

Authority: as scoped in SOUL.md. Default is read-only/draft-only/verifier until user explicitly promotes it.

### Codex/Claude Project Guardian

Use when the best long-term body is a dedicated project folder imported into Codex, Claude Code, Jules, or OpenCode.

Artifacts:

```text
AGENTS.md
CODEX_PROJECT.md or CLAUDE_PROJECT.md
GOAL.md
CONTEXT.md
ARCHITECTURE.md
TASKS.md
VALIDATION.md
PROMPTS.md
REPORTS/
```

Authority: project-contained. No unapproved push/deploy/provider mutation.

### Monitor-Only Guardian

Use when the system mainly needs periodic read-only checks.

Shape:

```text
no_agent cron trigger -> deterministic collector/script -> local Markdown report -> delegation card -> coordinator/guardian review
```

Authority: read-only monitor. Cron is not the agent; it is only the trigger.

## Standard Workflow

### 1. Completion Intake

Before guardianizing, establish what actually completed:

- Project/system name.
- Primary folder/repo/source of truth.
- Current branch/commit/version if Git-backed.
- What was built or changed.
- What was verified.
- What was not done.
- Whether user-facing/public/buyer/client surfaces are involved.
- Whether secrets, accounts, services, payments, DNS, crons, or restarts are in scope.

If the project is not actually verified, return to VERIFY before guardianizing.

### 2. PASS/HOLD Lock

A completed project must have a lock verdict:

```text
LOCK VERDICT: PASS | HOLD | ARCHIVE_ONLY
```

- **PASS:** verified and safe to guardianize.
- **HOLD:** unresolved blocker; create a recovery packet, not a guardian.
- **ARCHIVE_ONLY:** useful history, but not important enough for a guardian.

For buyer/client/system packages, prefer deterministic simulation before PASS.

### 3. Create the Project Capsule

Create or update the capsule. Keep it short enough that a future agent can load it quickly.

Required sections:

- Purpose.
- Current state.
- Source-of-truth paths/repos.
- Architecture/system map.
- Agent/tool map.
- Red lines.
- Validation commands/checks.
- Common future tasks.
- Routing instructions.
- Evolution/cascade rules.
- Last verified proof.
- Resume instructions.

### 4. Create the Takeover Agent Body

For built-and-running major systems, do not stop at documentation. Create a named guardian/takeover agent so the system has an owner after coordinator moves on.

Choose the smallest safe body:

```text
Dormant guardian agent -> Hermes profile-agent -> Codex/Claude project-agent -> Monitor-only collector agent
```

Archive/handoff-only is allowed only for projects that fail the promotion gate or are explicitly marked ARCHIVE_ONLY.

Do not create a live always-running profile-agent just because the idea is exciting. But for a verified major system, create at least a dormant guardian agent with a capsule, red lines, routing contract, and wake-up path.

### 5. Write the Guardian Contract

Every guardian must state:

- Name.
- Mission.
- Owned system.
- Source-of-truth paths.
- Allowed tools/actions.
- Forbidden actions.
- Required owner approvals.
- Communication format.
- Validation proof.
- Escalation path.
- Evolution/cascade responsibilities.

### 6. Register Routing

coordinator must know how to call it later.

Routing entry shape:

```text
When the request is about <system/project>, route first to <guardian-name>.
Guardian reads <capsule path> and <current state path>.
Guardian returns PASS/HOLD, changed-surface map, and recommended executor.
coordinator remains final approval gate.
```

### 7. Add Evolution Loop

Every guardian needs a rule for growth:

- If the system changes, update the capsule.
- If buyer/public promises change, run cascade review.
- If validation changes, update VALIDATION.md and tests/simulators.
- If authority changes, update RED-LINES.md and SOUL.md.
- If a new recurring task appears, decide whether it belongs to cron trigger, profile-agent body, or project-agent backlog.
- If a failure teaches a reusable lesson, save it as skill/doctrine, not only chat memory.

### 8. Smoke Test

Before calling the guardian ready, run a smoke test appropriate to its type:

- Capsule exists and required files are readable.
- Guardian profile exists if profile-agent type.
- SOUL.md contains mission and red lines.
- Launch command exists if runtime profile.
- Validation command/checklist exists.
- A sample task card can be routed and answered.
- No secrets are printed.
- No forbidden actions are performed.

### 9. Closeout

Final closeout should say:

```text
Guardianized: yes/no
Guardian name:
Guardian type:
Capsule path:
Profile path:
Runtime path:
Validation proof:
Default status: dormant/active/monitor-only/archive-only
Red lines:
How coordinator routes future work:
Next human action:
```

## Standard Task Card

Use this whenever coordinator routes future work to a guardian:

```text
TASK CARD
From: coordinator
To: <Guardian Name>
Project/System: <name>
Mission: <exact task>
Context: <why now>
Allowed paths/surfaces:
- ...
Forbidden actions:
- no secrets
- no unapproved push/deploy/provider/account/DNS/payment mutation
- no service/gateway restart
- no destructive deletes
- no public send/post
Required output:
- PASS/HOLD
- evidence checked
- files/surfaces affected
- recommended executor if build work is needed
- validation command/result
- blockers and owner gates
Stop condition:
- stop at any red-line or unknown authority boundary
```

## Default Red Lines

Project Guardians must not:

- read, print, or preserve raw secrets;
- scrape cookies/browser profiles/auth DBs;
- restart gateways or services unless user explicitly authorizes and the executor is allowed;
- mutate provider, account-security, DNS, payment, billing, public posting, or public sending surfaces without explicit approval;
- push/deploy/merge unless separately approved;
- create paid/buyer ZIPs before the applicable PASS gate;
- treat a builder's self-report as proof;
- run recurring automation just because a guardian exists;
- let a stale capsule override live evidence.

## Project Capsule Template

```markdown
# <Project Name> Guardian Capsule

## Status
- Lock verdict:
- Last verified:
- Guardian type:
- Default state: dormant/active/monitor-only/archive-only

## Purpose
<What this system exists to do.>

## Source of Truth
- Primary folder/repo:
- Secondary folders/repos:
- Runtime/config surfaces:
- Public/buyer/client surfaces:

## Current Architecture
<Short system map.>

## Agents and Tools
- coordinator role:
- Guardian role:
- Codex role:
- Claude Code role:
- Other agents/tools:

## Red Lines
- ...

## Validation
- Required checks:
- Last PASS evidence:
- Known HOLD conditions:

## Common Future Tasks
- ...

## Routing
When user asks <x>, coordinator routes to <guardian> with a task card.

## Evolution Rules
- What must update when the system changes:
- Cascade targets:
- Review/approval gates:

## Handoff
- What changed last:
- Open blockers:
- Exact next action:
```

## Common Pitfalls

1. **Calling a skill an agent.** A skill is only doctrine. A guardian needs a capsule and, when promoted, a runtime/profile/project body.
2. **Creating guardians too early.** Guardianize after verified completion, not mid-chaos.
3. **Making every idea a guardian.** This creates sprawl. Use the promotion gate.
4. **Skipping red lines.** A guardian without hard prohibitions will drift into unsafe authority.
5. **Cron confusion.** Cron can wake a guardian or run a deterministic collector, but cron is not the guardian.
6. **No smoke test.** If the future route is untested, the guardian is only theoretical.
7. **No evolution rule.** A frozen packet without cascade rules becomes stale and dangerous.

## Verification Checklist

- [ ] The project truly reached PASS, HOLD, or ARCHIVE_ONLY.
- [ ] A capsule exists or an archive-only handoff exists.
- [ ] Source-of-truth paths/repos are named.
- [ ] Red lines and owner gates are explicit.
- [ ] Validation/PASS-HOLD checks are documented.
- [ ] Guardian type is selected honestly.
- [ ] If profile-agent: profile path, SOUL.md, launch path, and smoke test exist.
- [ ] If project-agent: AGENTS/CONTEXT/TASKS/PROMPTS/VALIDATION files exist.
- [ ] Routing task-card contract exists.
- [ ] Evolution/cascade rules are written.
- [ ] coordinator remains the orchestrator and final gate.
