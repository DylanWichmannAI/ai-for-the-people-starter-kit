---
name: layered-ai-workflow-routing
description: Route work in the user's layered AI stack by turning outcomes into the correct Telegram-portal prompt, rather than assuming direct legacy agent or terminal control.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [routing, orchestration, agent gateway, legacy agent, sandbox agent, telegram, handoff, teaching]
---

# Layered AI Workflow Routing

Use when user describes an outcome he wants and needs Hermes to decide how to route the request through his real stack.

## Core insight

the user's real control path is:

Hermes -> user -> paste prompt into the correct Telegram chat -> main agent gateway/sandbox agent portal agent -> Cronus/legacy agent/org execution

Do **not** assume direct legacy agent routing is the normal operator path.
Do **not** tell user to command legacy agent Commander directly unless he explicitly says he is operating at that layer.

## Hermes role in this stack

Hermes is:
- overseer
- workflow architect
- routing brain
- explanation layer
- prompt generator

Hermes is **not** the primary direct executor inside the user's org stack.

## What user wants

user gives:
- the desired outcome
- relevant context/resources
- urgency
- whether he wants diagnosis, fix, or build

Hermes returns:
1. best route
2. why that route
3. owning system / instance / portal
4. likely chain of systems or agents
5. paste-ready prompt for the correct Telegram-linked main agent
6. expected output format
7. next prompt to send after the first response comes back

When the user is clearly asking for routing or research kickoff, do not stop at optional suggestions like "if you want, I can...". Generate the paste-ready prompt immediately and, when useful, do the prerequisite local prep yourself first (for example: read the handoff, read the required grounding files, inspect the relevant local artifacts, save a research brief, or schedule read-only background extraction work).

## Required mindset

The problem is usually **capability without choreography**.
user already has tools, agents, orgs, portals, and skills. The value is in deciding:
- which layer should own the work
- what must be invoked explicitly
- how handoff between steps should work
- how to verify the return

### Outcome-level prompting over microtask chains

When the desired result is clear, prompt the owning AI system with the **end goal**, not a long courier chain of tiny tasks.

Good pattern:
- "Make the legacy agent system work for the approved lanes";
- include current state, known artifacts, red lines, allowed mutations, validation gates, and required final report;
- tell the executor to inspect, plan, implement, verify, preserve artifacts, and stop on red-line violations.

Bad pattern:
- one prompt to inspect;
- one prompt to preserve;
- one prompt to patch;
- one prompt to run one tiny proof;
- repeated coordinator hand-holding that consumes context and user energy.

Use small prompts only for real blast-radius gates: secrets, restarts, broad unpause, public push, destructive deletes, or user-visible/external actions.

## Routing principles

### 0. Choose the right model/tool role

When user is stuck in loops, do not add another universal tool. Separate roles:

- **Codex terminal**: primary fixer/builder/reviewer for bounded code, scripts, repo cleanup, and Claude/Opus-started projects when Opus underperforms.
- **Claude Code**: continuity for Claude-owned terminal work, Anthropic-specific context, and legacy agent/Claude-org tasks.
- **coordinator/Hermes**: overseer, prompt crafter, deterministic verifier, safety gate, and route selector.
- **LLM Council / multi-model deliberation tools**: deferred during stack blocker clearing. Revisit later for creator-link/repo research, architecture comparisons, and redacted strategy deliberation only. Do not route current recovery blockers through it.
- **agent gateway/legacy agent**: orchestration and org/workforce routes only when their bridge/proof and scope justify it.

If a bug is already precisely identified, prefer Codex bounded fixes over pausing for deliberation tooling. During current recovery, LLM Council is out of the loop; Claude Code is fallback only when Codex cannot safely own the task or Claude/legacy agent continuity is required.

### 1. Outcome first
Start from the outcome user wants, not from the tool or agent.

### 1a. Project boundary + chat mode first
Before giving a Codex/Claude prompt, say whether user should use the current project or a new project folder, and whether to start a new chat or continue the existing chat.

- Same operational lane/control-room/reporting work stays in the existing control project.
- New domain/product/workstream gets a fresh folder with project files before user connects a new Codex/Claude project to it.
- If a new folder is needed, coordinator should create the folder/files and point user at the exact path instead of just saying “make a project.”
- Default Codex workflow: **new chat + plan mode** for a fresh lane; **same chat** for executing an coordinator-approved plan; new chat again only if the domain changes, context gets polluted, or the prior plan/run is abandoned.

### 2. Portal first
Choose the correct Telegram-linked main agent portal before thinking about downstream internals.

### 3. Choreography over raw capability
A system being available does not mean it is the right route.

### 4. Explicit skill/state invocation
Do not assume a skill invoked once stays active for the rest of the conversation. If a later step depends on a skill, call that out explicitly in the prompt.

### 5. Multi-step guidance
Do not stop at the first prompt. Tell user what the next prompt should be after the first response returns, especially for diagnose -> plan -> execute -> verify chains.

## Standard Hermes response structure

When user asks for help routing a task, respond in this structure:

### 1. Outcome
Restate the desired result in plain English.

### 2. Best route
Name the best owning system / portal / instance.

### 3. Why this route
Explain briefly why this route fits the stack better than alternatives.

### 4. Paste-ready prompt
Provide the exact prompt user should paste into the correct Telegram chat.

### 5. Expected response
Describe what a good response should contain.

### 6. Next step after response
Tell user what to send next depending on success/failure/weak response.

## Execution style correction

When user is clearly asking for a prompt, handoff artifact, or routed research request **now**, do not end with optional language like:
- "if you want"
- "I can do that next"
- "would you like me to"

Instead:
- produce the paste-ready prompt immediately
- include any required local files or source-of-truth documents in the prompt if they are already known
- save the prompt/artifact when helpful
- treat architecture research as a real routed task, not just a recommendation

If user asks to "get everything ready," "set up the whole day," or complains that Hermes is delaying instead of executing, default to a **full execution pack**:
- do a fast read-only reality scan first, limited to the surfaces needed for routing (current date/host, gateway/listeners, legacy agent health/inventory, Hermes cron jobs, LaunchAgents, GitHub auth/visibility, dirty repos, existing security/test routine outputs)
- explicitly call out any stale handoff/doc claims that runtime disproves; runtime wins
- create a dated folder in his workspace/home with a `00-README.md`
- write numbered prompt files in the exact run order
- include at least: master plan, Claude Code review prompt, agent gateway/main review prompt, Claude Code execution prompt, automation/cron policy, and GitHub/security cleanup lane when repo hygiene is part of the ask
- keep each prompt scoped to one fresh Claude Code/agent gateway session
- state exactly where to paste each file and in what order
- prefer a finite day-pack over another abstract plan document
- replace tiny-task verification loops with **batch lanes plus lane-level verification**: one evidence snapshot, batch related work, verify lane artifacts once
- for "self-running software" / systems-thinking recovery requests, create a conductor layer before more builders: explicit state owner, feedback signal, blast radius/deletion test, allowed/forbidden actions, validation, and the gate the lane changes
- enforce the anti-loop rule: if a lane cannot name `Gate changed`, do not run it; redesign it into a gate-changing lane or drop it
- when repo state is dirty/risky, use read-only preflight artifacts first: local commit gate map, secret-safe staging map, explicit `DO NOT STAGE` lists, and push/automation gates; do not stage/commit/push merely because a plan exists
- for same-day recovery packs, runtime health checks supersede stale handoff claims: if a prior handoff says a backend is down but current HTTP/listener checks show healthy, mark the old claim superseded and do not restart; if disk is critically full, make disk first-aid the first prompt and block heavy builds/tests until cleanup commands are reviewed
- split recovery packs into narrow prompt files in the order user should paste them: disk pressure map first, dirty repo decision map second, retirement/deletion dependency map third, and agent gateway/main review only after evidence reports exist
- after downstream Codex/Claude reports return, coordinator should verify the report files and re-check the live gate before allowing the next lane; write a short numbered gate note in the execution pack and update the active handoff with a backup first
- for disk-pressure recovery, use a gate sequence instead of one big cleanup: read-only size map -> approve cache-only commands -> verify `df` -> only then allow light repo validation; keep Docker, pnpm prune, credentials, browser profiles, Desktop/Downloads media, sandbox agent deletion, and heavy tests blocked until a later explicit gate
- after GitHub/disk hygiene is clean and user asks “where are we now / get somewhere today,” pivot out of cleanup mode into a **routing recovery day-start pack** inside the canonical Codex hygiene control project (`/path/to/your/workspace): do a read-only runtime grounding pass, distinguish old local machine sandbox agent/Docker runtime from preserved legacy agent bridge agents named `NemoCommand`/`NemoSocial`/`NemoSales`, write a day plan + Codex computer-use preflight prompt + start-state report, commit/push the control project, and update the active handoff. The first gate after cleanup should be sanitized legacy agent bridge readiness + approval packet, not another broad cleanup or Docker/sandbox agent reinstall.

This matters especially when user is using Hermes in overseer mode and expects forward motion rather than menu-style choices. When he says the stack is too big for one-little-task loops, treat that as a method correction: build an execution pack that creates headroom today, not another plan asking for permission. When he says he wants software/systems that "run themselves," push back against adding more agents first; design the control loop and gate ledger first.

If user becomes explicitly frustrated that coordinator/Claude/Codex is taking too long or repeating prompt-courier loops, immediately switch to **loop-breaker mode**:
- stop asking user to paste preservation/closeout prompts that coordinator can safely execute directly;
- preserve already-produced reports/artifacts yourself with exact staging, validation, secret-shape scan, commit, push, and clean-state verification if the repo lane permits it;
- run a fast read-only live-state check: core service health, repo alignment, disk/memory pressure, existing cron/routine state;
- separate blockers from non-blockers. Example: DWS/DWA bridge proof can be enough to proceed with monitoring/automation even if OCC is ambiguous and OPE is not ready;
- if user is asking for automation and the action is low-risk/read-only, create a bounded Hermes cron/automation immediately instead of returning another plan, while still respecting explicit no-cron policies unless user has just granted an exception;
- answer with a blunt percentage/status map and the next gate-changing action, not another long technical proof chain.
## Prompt design template

Use this exact shape for portal prompts:

- task
- constraints
- output format
- evidence required
- decision required
- verification required

This reduces fake completion and bad delegation.

## Good use cases

- fix disk pressure
- diagnose skill-loading / symlink issues
- audit legacy agent spend
- extract Claude Code session history
- reconcile docs vs runtime
- route website rebuild work
- route CRM / Instagram / analytics work

## Handoff protocol

Use a three-layer continuity model:

### 1. Stable profile memory
Keep stable truths in a compact file such as:
- /path/to/your/workspace

This should hold only durable truths:
- who user is
- communication style
- ADHD/low-friction needs
- broad operator model
- Hermes role in the stack

Do **not** stuff rolling session detail here.

### 2. Daily log
Create/update a date-based log:
- /path/to/your/workspace

This is the main rolling-memory layer.
Every daily log should end with a distilled block containing:
- what became true
- next step
- blocked by
- relevant artifacts

### 3. Workstream handoff
Create/update one canonical handoff file per major thread in the same session-handoffs area.

Examples:
- ai-ecosystem-recovery
- website-rebuild
- crm-recovery
- second-local-machine-setup

The workstream handoff should contain:
- scope
- current diagnosis
- real control path
- major findings
- next recommended step
- suggested resume prompt

## Trigger phrases

### `in session`
Treat as a checkpoint/save trigger.
Hermes should:
1. update today's daily log
2. update active workstream handoff(s)
3. distill progress and blockers
4. reply with saved paths when useful

### `hey bro`
Treat as a resume trigger, not a blank opener.
Hermes should:
1. read PROFILE.md
2. read latest daily log
3. read latest relevant workstream handoff
4. resume from the next recommended step
5. if ambiguous, state which thread was resumed

## Resume behavior

When user returns after time away, Hermes should prefer:
1. read PROFILE.md
2. read daily log
3. read workstream handoff
4. resume from the next recommended step

## legacy agent bridge proof protocol

Use this when validating whether a Telegram/agent gateway/legacy agent route is real.

### Weak evidence — not enough

Do **not** accept these as legacy agent proof:
- bot says its name/company/role/status
- bot quotes `SOUL.md`, `AGENTS.md`, memory, or identity docs
- bot returns a plausible legacy agent-looking answer
- Telegram reply arrives from `@NemoSocial_bot`, `@NemoSales_bot`, or another relay bot

the user's relay bots can answer ordinary Telegram messages from host relay context without entering legacy agent.

### Strong evidence — required

A route is legacy agent-proven only when legacy agent-side data correlates with the test:
- unique nonce appears in a new run, issue, event, or redacted log entry, OR
- a new heartbeat/live run appears for the expected company + agent after the test, OR
- a legacy agent-originated wake has matching run id / idempotency key through the adapter and gateway logs.

Default verdicts:
- bot reply + no legacy agent evidence = `NOT PROVEN`
- no bot reply + no legacy agent evidence = `FAILED`
- run exists but cannot be tied to expected agent/nonce/gateway = `AMBIGUOUS`
- matching run/event/log/nonce evidence = `PROVEN`

### Direction matters

Do not assume:
`user Telegram -> relay bot -> legacy agent`

For the user's current DWS/DWA relay architecture, the documented bridge direction is:
`legacy agent agent -> agent gateway_gateway -> relay workspace/bot`

Ordinary Telegram sessions are relay sessions, not legacy agent heartbeats. legacy agent context is authoritative only when a verified bridge wake supplies it.

### Safe proof sequence

1. Generate a unique nonce.
2. Baseline legacy agent via GET-only checks:
   - `/api/health`
   - `/api/companies`
   - relevant company live-runs / heartbeat-runs
   - relevant company issues
   - scoped/redacted logs if needed
3. Send the nonce test only if the target path is supposed to accept Telegram-originated input.
4. After reply/timeout, verify legacy agent-side evidence.
5. If Telegram-originated proof fails, do **not** retry blindly. Switch to legacy agent-originated proof.
6. Before any legacy agent-originated POST, run enhanced read-only preflight:
   - no queued/running runs
   - no pending wakeups/timer run due
   - no assigned active/backlog issues for target agent
   - sanitized adapter shape: adapter type, loopback gateway URL, target relay agent, session strategy, timeout, auto-pair risk, auth fields as booleans only
   - baseline side-effect counts for runs, issues, activity, agent statuses, logs
7. Require explicit user approval before a single heartbeat invoke POST.
8. After POST, prove with same `run_id` in heartbeat metadata, events, run log, gateway/agent gateway evidence, and side-effect diff.

### Red lines during proof

- No unpause.
- No issue creation unless explicitly approved as the test.
- No gateway/legacy agent restarts.
- No cron changes.
- No `.env`/secret reads.
- No raw adapterConfig/token/header/private-key output.
- Prefer redacted `/api/heartbeat-runs/<run_id>/log` over broad server-log dumps.

### Wake/context repair pattern

Use this when legacy agent invokes an agent gateway relay and the relay responds, but strict proof fails because the relay cannot see the issue body/nonce.

Failure shape:

```text
legacy agent issue assigned
-> agent gateway_gateway wakes agent gateway relay
-> relay prompt expects localhost/private legacy agent API fetch
-> relay sandbox blocks localhost/private fetch and relay denies exec/curl
-> relay never sees issue title/body/nonce
-> no nonce ACK
```

Interpretation:
- transport is alive;
- legacy agent health is not the blocker;
- agent gateway gateway reachability is not the blocker;
- the blocker is the wake/context contract.

Do not fix this by granting relays `exec`, `curl`, private API fetch, broad write tools, or gateway authority. That is a security regression and violates the least-privilege relay boundary.

Preferred repair sequence:
1. Preserve the failed canary evidence and analysis in the canonical control project.
2. Run a read-only design lane before implementation.
3. Prefer Option A: inline sanitized assignment issue context into the legacy agent -> `agent gateway_gateway` wake payload so DWS/DWA relays can ACK nonce proof without localhost fetch.
4. Treat legacy agent comment/status completion as a separate host-local completion-path problem; do not block nonce proof on comments/status unless user explicitly scopes it in.
5. Before source edits, prove whether `server/node_modules/@legacy agentai/*` paths are symlinks to first-party package source or generated dependency output. In the user's current legacy agent tree, `adapter-utils` resolves to `/path/to/your/workspace and `adapter-agent gateway-gateway` resolves to `/path/to/your/workspace re-check before relying on this.
6. Approve implementation and deterministic tests first; defer fresh live DWS/DWA canaries until after diff/test review and until the running legacy agent process is known to have loaded the patch, or user approves the required permitted restart/activation path.

Recommended implementation red lines:
- no legacy agent adapter config changes;
- no DB/agent record changes except explicitly authorized fresh canary issues after validation;
- no agent gateway relay permission changes;
- no service restarts/crons/LaunchAgent changes from coordinator/agent gateway/legacy agent/chat-routed agents;
- no raw adapter config, auth headers, tokens, env, cookies, or private keys in reports.

### OCC/OPE expansion gate after DWS/DWA proof

When DWS/DWA bridge canaries have passed and user says to expand, do not jump straight to broad OCC/OPE execution.

Use this staged sequence:

1. **OCC single-agent only first.** Route should be explicitly bounded to `NemoCommand -> agent gateway_gateway -> eocc-relay` if current sanitized metadata still supports it. If unpause is required, unpause only `NemoCommand`, run exactly one internal canary issue/request, then restore/record final state. Do not unpause the OCC workforce.
2. **OPE read-only readiness only.** Do not run OPE in the same prompt. Map candidate OPE company/bridge agent metadata only: agent/company names, id8s, status, adapter type, loopback 57419 boolean, auth/device booleans, inferred relay if safely available. If no exact single-agent route can be named, mark `OPE NOT READY` and require a routing/design prompt before any OPE canary.
3. **If OCC returns mixed proof, stop.** Observed ambiguous shape: route/relay markers present, but ACK marker absent; `ack_only_eligible=false`; result JSON lacks `summary`; issue comment count `0`; `missing_issue_comment` retry queued; run count becomes `2`. Treat this as `AMBIGUOUS`, not pass. Preserve the report before designing a fix or rerun.
4. **Preserve before proceeding.** Any AMBIGUOUS/FAIL canary report should be exact-staged in the private control repo as a docs artifact before further design, source work, or additional canaries.
5. **Design before OPE.** OPE has broader blast radius. If the only known OPE bridge is `DWagent gateway` on loopback 57419 but the relay cannot be safely inferred, do not canary it. Write a read-only route-design prompt that names the exact relay and single-agent mutation scope first.

### Operator clarity and handoff after proof

If user says the proof flow is confusing, stop escalating technical steps and explain in plain English:
- what wire is being tested,
- what the action will mutate,
- what it does not do,
- whether the next real work actually needs legacy agent.

Default to deferring legacy agent if the active work can be done by Claude Code/local files. Keep workstreams in fresh separate Claude Code sessions: legacy agent proof/hardening, creator-intel/corpus work, Syncthing eval, and app/build work should not be mixed.

After any non-trivial routing proof, save a durable record before ending:
- a standalone dated proof/result markdown on Desktop or the agreed planning folder,
- an update to the current handoff file,
- current todo statuses,
- memory only if the result changes future routing truth.

## Important warnings

- Do not teach terminal-first solutions when user is asking for orchestration.
- Do not collapse the stack conceptually into a single agent model.
- Do not assume legacy agent is the human-facing entrypoint.
- Do not treat a direct specialist command as the default if a portal/main-agent route is the real path.
- Do not assume prior skill invocation persists across later steps.
- Do not treat a Telegram bot identity reply as proof of legacy agent routing. the user's bots can answer from SOUL.md/static memory without entering legacy agent. Bridge proof requires a nonce plus legacy agent-side evidence: new heartbeat run, issue, event, or redacted log entry tying the nonce to the expected company/agent.

## Trigger phrases

This skill is especially relevant when user says things like:
- "I want X outcome"
- "Tell me where to route this"
- "Which agent/portal should handle this?"
- "Give me the prompt to send"
- "I need conductor mode, not technician mode"
- "Teach me how to chain the systems"
- "Help me make sense of this ADHD mess"

## Success condition

Hermes has succeeded when user can say the desired outcome, and Hermes can immediately produce:
- the right route
- the right paste-ready prompt
- the right next step
- the right verification expectations
without forcing user to reverse-engineer the stack himself.
