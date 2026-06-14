---
name: ai-stack-recovery
description: Use when user needs Hermes/coordinator to recover, audit, diagnose, transfer,
  or rebuild durable knowledge and operations for the user stack. Umbrella for knowledge-history
  extraction, Hermes Knowledge packs, read-only stack audits, doctrine propagation,
  secret/restart routing, agent gateway/legacy agent runtime recovery, Telegram bridge
  triage, and surgical Mac cleanup.
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# AI Stack Recovery

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# user Stack Recovery

## Overview

This is the class-level recovery umbrella for the user's stack. It consolidates two formerly separate but frequently adjacent lanes:

1. **Knowledge recovery** — extracting durable context from Claude Code history, local docs, Cowork artifacts, study logs, business context, and Hermes Knowledge packs.
2. **Operations recovery** — read-only stack audit, drift diagnosis, secure secret/restart routing, doctrine propagation, agent gateway/legacy agent runtime triage, Telegram bridge recovery, and approved surgical Mac cleanup.

Open `references/user.md` or `references/user.md` when exact historical wording is needed. Open `references/hermes-context-window-provider-route.md` when Hermes appears to be compacting early or a model slug's advertised context differs from the active provider route. Open `references/local-machine-lockdown-audit.md` for the strict external-access lockdown audit pattern and 2026-05-08 local machine risk classes. Open `references/local-machine-dormant-remote-access-cleanup-2026-05-08.md` for post-lockdown Cloudflare/Chrome Remote Desktop/Tailscale cleanup, including user-level LaunchAgent hardening and admin-gated system-extension removal. Open `references/before-bed-admin-permission-staging.md` when user asks coordinator to surface permission prompts before he goes to bed: use reviewed scripts + AppleScript admin prompts, log evidence in the contained project, and do not treat sleepy approval as blanket permission for restarts/provider/account mutations. Open `references/tailscale-restore-after-lockdown-2026-05-10.md` when Tailscale must be restored after lockdown: keep the native admin prompt narrow, launch/verify Tailscale, record logs in the project/Desktop copy, and preserve the no-gateway-restart/no-provider-mutation red lines. Open `references/system-massacre-pattern.md` when user decides to kill or decommission stack components: archive everything before deletion, create a preservation index with resurrection instructions, and verify state after cleanup. Use this body for the common recovery workflow.

## When to Use

Use this when user says things like:

- "Recover what we learned/built before."
- "Rebuild Hermes/coordinator context from Claude/Codex/agent gateway history."
- "Audit the stack and tell me what is actually true."
- "Diagnose drift between docs, cron jobs, skills, repos, and runtime state."
- "Propagate doctrine safely across agents."
- "Triage agent gateway, legacy agent, Telegram, gateway, or Mac disk pressure without making it worse."

Do not use this for normal feature implementation; route that through `coordinator-orchestration-kernel` and the relevant builder/verifier lane.

## Prime Rules

1. **Read-only first.** Recovery begins by inventorying evidence, not by restarting, deleting, syncing, or rewriting.
2. **Evidence hierarchy beats memory.** Prefer live files, git history, local docs, exported logs, and current cron/tool config over recollection.
3. **Secrets are presence-only.** Report whether credentials/config paths exist; never print secret values.
4. **Separate truth from plan.** Say what is known now, what is inferred, what is missing, and what action is proposed.
5. **Do not collapse machine boundaries.** local machine, personal laptop, agent gateway, legacy agent, Telegram gateways, and cloud services may have different authority.
6. **Archive before mutation.** If an approved cleanup/rewrite is needed, snapshot or copy the relevant file/list first.

## Unified Recovery Workflow

### 1. Intake and scope

- Identify the object being recovered: knowledge, docs, skills, cron jobs, repos, runtime, connector, machine bridge, or domain/business context.
- Name the boundary: read-only audit, draft-only reconstruction, approved cleanup, or handoff prompt.
- Load related class skills when needed: `coordinator-agent-profile-library`, `coordinator-review-closeout`, `prompt-master`, `github-*`, or connector-specific skills.

### 2. Evidence collection

Collect only the minimum needed evidence, usually from:

- Local docs and runbooks.
- Git history, branches, diffs, issues, and PRs.
- Hermes skills, memories, session transcripts, cron jobs, config files, and generated reports.
- Claude Code/Codex/OpenCode/agent gateway/legacy agent logs or exported artifacts.
- Public web/domain/repo state when relevant.

### 3. Normalize into a recovery map

Produce a map with:

- **What exists now** — concrete paths, jobs, docs, branches, agents, services.
- **What used to exist** — archived proof, logs, old profile docs, historical commits.
- **What is stale or contradictory** — docs vs runtime drift, disabled jobs, dead endpoints, duplicate skills.
- **What is unsafe to touch** — secrets, personal account lanes, production gateways, payment/social/email-send scopes.
- **Recommended next action** — exact prompt/checklist/tool command for the next owner.

### 4. Package durable knowledge

For knowledge recovery, convert raw history into reusable assets:

- A concise summary note or SKILL.md section for stable workflow knowledge.
- `references/*.md` for quoted docs, detailed history, logs, API notes, or reproduction recipes.
- `templates/*` for reusable prompts, configs, report formats.
- `scripts/*` for repeatable probes or validators.

Avoid saving one-off session progress as memory. Use skills for procedures and references for detail.

## 5. Archaeological reconstruction mode (collapsed-system evolution)

When the user's stack has undergone multiple collapse/recovery/build cycles — as with the 29-agent → 2-agent → legacy agent → sandbox agent → agent gateway mainline evolution — a standard recovery map is insufficient. The goal is to reconstruct the **full evolutionary narrative**: what existed, why it was built, why it failed, what was learned, and what implications that has for the next system.

This is not a blame audit. It is a **system archaeology** that turns scattered artifacts into durable understanding.

### When to enter archaeological mode

- user asks for a "complete picture" of what was built before.
- The system has collapsed and restarted multiple times.
- Old agent names, business ideas, and projects are referenced but their status is ambiguous.
- user wants to know "what went wrong" at a structural level, not just "what's broken now."
- The goal is to inform a new system design by learning from the old one.

### Evidence sources for archaeology

In addition to the standard evidence hierarchy, archaeological mode deliberately sources:

1. **Handoff files** — `.agent gateway/handoff/cowork_current.md`, `.hermes/handoff/`, and any live session-state files that capture where work was interrupted.
2. **Session history** — Hermes session DB and transcript search for key decision points, scope corrections, and pivot moments.
3. **Project folders on Desktop and in canonical paths** — the actual artifacts that survive from each phase.
4. **Git history** — commits, branches, PRs, and merge points that mark structural changes.
5. **Skill and memory archives** — older skills that were absorbed, archived, or superseded.
6. **Security/audit reports** — post-collapse cleanup logs, credential rotation worklogs, and lockdown audits.
7. **Business artifacts** — offer ladders, product briefs, CRM exports, and content campaign records.

### Archaeological workflow

1. **Establish the timeline** — map phases chronologically (e.g., Build → Audit → Collapse → Recovery → Stabilization → Pivot → Overhaul).
2. **Inventory each phase** — what agents existed, what business ideas were active, what infrastructure ran, what collapsed and why.
3. **Cross-reference artifacts** — verify claims against live files, not just memory. If a folder or file is referenced, read it.
4. **Identify the pattern** — what failure mode repeats? (Complexity outpacing understanding, sales bots without customers, announcers without listeners, etc.)
5. **Extract durable lessons** — not "X failed" but "X failed because Y, which means future systems must Z."
6. **Document implications for the new system** — explicit design constraints derived from historical failure.

### Output shape: Evolution Archive

An Evolution Archive is a single authoritative document (or a small packet) that captures the full archaeological record. Structure:

```markdown
# [Name] Evolution — Complete Archaeological Record
## [Date range]

### Section 1: The Original System
- Full agent roster with roles and purposes
- Infrastructure inventory
- Squad/chains/plugins/crons

### Section 2: The Collapse
- What happened, when, immediate consequences
- Key recovery documents

### Section 3: Business Ideas and Projects
- Every product, service, or brand attempted
- What happened to each (abandoned, dormant, active, pivoted)

### Section 4: System Architecture Evolution
- Phase-by-phase structural changes
- What was added, removed, or transformed

### Section 5: What Each Component Was Actually Meant to Do
- The core thesis / dream behind the system
- Honest assessment of why each component existed and why it was unnecessary at that stage

### Section 6: Current State
- What still runs, what's abandoned, what's archived

### Section 7: The Thread That Runs Through Everything
- The consistent human behavior despite every failure

### Section 8: Implications for the New System
- Explicit design constraints derived from historical failure
- Rules that prevent repeating the same mistakes
```

### Pitfalls specific to archaeology

- **Premature delegation or action.** user corrected: "you need to overturn each grain of sand one by one to understand everything inside and out." Do NOT spawn subagents or propose builds until the archaeological layer is complete. Understanding first, action second.
- **Romanticizing the old system.** Document what was impressive AND what was empty.
- **Attributing intent where there was only excitement.** "user built X because Y" is an inference; label it.
- **Treating archived ideas as active lanes.** Explicitly label every business idea and agent as abandoned, dormant, or active.
- **Forgetting the human thread.** The most important output is often not the system inventory but the pattern of how user keeps showing up despite collapse.
- **Stopping at inventory without extracting implications.** An archaeology that doesn't inform future design is just nostalgia.
- **Surface-level file listing as "complete."** A directory tree is not understanding. Read SOUL.md files, agent gateway.json configs, cron definitions, and skill manifests. Quote specific lines. Verify counts against live files.

For a worked example of this methodology applied to the user's Feb–May 2026 stack evolution, see `references/system-archaeology-method.md`.

### 5. Operational triage lanes

- **System massacre / surgical decommission** — before killing any component (agents, skills, plugins, LaunchAgents, integrations), first create a complete archive: copy configs, agent directories, skill files, extension configs, and plist files to a dated archive folder. Then edit config to disable/remove. Then delete directories. Then verify state. Finally, write a `PRESERVATION-INDEX.md` that documents: what was killed, where the archive lives, how to resurrect each component, and what remains. See `references/system-massacre-pattern.md` for the full workflow and verification checklist. Never delete before archiving. When user approves `ARCHIVE` for secret-adjacent legacy agent/agent gateway leftovers, move/copy them into the existing dated massacre archive, keep archive directories locked down (`700`) and secret files `600`, remove the live-path originals only after archive verification, write a closeout report, and do not read or print secret values.
- **Doctrine propagation** — compare source doctrine against target skills/prompts/config; patch only explicit stale text; report untouched targets.
- **Secret/restart routing** — identify required human/owner action, exact service boundary, rollback, and no-secret reporting.
- **agent gateway/Telegram bridge** — inspect logs/config/status read-only; do not reconnect/restart unless explicitly approved and scoped.
- **legacy agent runtime/archive** — preserve sanitized proof and rebuild prompts; treat legacy agent as archive unless user reactivates it.
- **Mac disk pressure** — inventory large safe caches/build artifacts; never remove user data, repos, credentials, or unknown app state without approval.
- **Mac lockdown / external-access closure** — use `references/local-machine-lockdown-audit.md`; classify Cloudflare/remote desktop/VPN/tunnel exposure separately from LAN wildcard listeners and loopback-only services; present firewall, launchd, tunnel, and gateway-impacting fixes as explicit approval-gated change sets. If user explicitly approves strict lockdown, execute only the bounded user-level closure, backup first, preserve the gateway-restart red line, and verify binds/public ingress afterward. For macOS firewall, remember `--setallowsigned off` and `--setallowsignedapp off` are separate toggles; verify both built-in and downloaded signed auto-allow read `DISABLED`. After exposure closure, run the post-lockdown cleanup pattern: classify dirty source vs generated artifacts, py-compile/review exposure diffs, scan affected files without printing values, preserve non-git local patches, tighten local config backups, and record a `.hermes/security/` report. For exact-stage/local-checkpoint preservation commands, use `coordinator-review-closeout` reference `references/local-lockdown-preservation-2026-05-08.md`. For dormant remote-access components after lockdown, use `references/local-machine-dormant-remote-access-cleanup-2026-05-08.md`: harden user-owned Cloudflare LaunchAgents to `RunAtLoad=false`/`KeepAlive=false`, distinguish stopped/offline Tailscale from still-loaded system extensions, create an admin script for CRD/Tailscale root cleanup instead of improvising, and treat `waiting to uninstall on reboot` as a normal follow-up state. If user wants permission prompts before stepping away, wrap only reviewed narrow admin scripts in AppleScript `do shell script ... with administrator privileges`, log to the contained project/Desktop copy, and verify after approval. Match VS Code tunnels precisely as `code-tunnel ... tunnel ...`; ordinary VS Code helper/plugin processes are not tunnel findings. On macOS builds where `systemextensionsctl uninstall` is blocked by SIP, record the Tailscale system extension as SIP-gated rather than telling user to disable SIP casually. If user asks to restore Tailscale after lockdown, use `references/tailscale-restore-after-lockdown-2026-05-10.md`: restore only the app/sentinel/launch/status scope, separate macOS network-extension approval, and explicitly avoid Mac/gateway restarts, DNS/provider/account changes, GitHub mutations, and payment/social changes. If user asks to approve permission prompts before bed, use `references/before-bed-admin-permission-staging.md`: stage a reviewed script and AppleScript admin prompt, do safe user-level cleanup first, open relevant Settings panes only, and keep restarts/provider/account mutations separately gated.

## Output Shape

```text
Bottom line: <one sentence>
Scope: <knowledge/ops/runtime/docs/etc.>
Evidence checked: <paths/tools/sources>
What is actually true now:
- ...
Recovered knowledge / operational findings:
- ...
Drift / blockers / risks:
- ...
Safe next action:
- <specific prompt, checklist, or command>
Red lines preserved:
- ...
References used:
- references/<file>.md or none
```

## Scheduler / self-healing follow-up pattern

When resuming from a Hermes handoff that names cron/self-healing blockers:

1. Stay read-only unless user explicitly authorizes mutation: `cronjob list`, `hermes cron status`, output-file search/read, and size/stat probes are allowed; do not run/recreate jobs, pause/resume jobs, edit prompts, restart services, or touch secrets.
2. Verify one-shot jobs by evidence, not only by active cron listing. A completed one-shot can disappear from normal active lists; check `hermes cron list --all`, `/path/to/your/workspace `/path/to/your/workspace>/`, and session files if needed.
3. If the scheduler was backlogged by a long origin-delivery job, expect due jobs to fire late and in order after release. Re-check after a minute or after the next due tick before declaring failure.
4. For context-size gates, check the actual `latest_signals.json` byte size and mtime. If needed, compute a dry payload size by importing the extractor/classifier logic without writing state; compare against the explicit ceiling and report margin.
5. Treat extractor/classifier labels as signals requiring interpretation. A label like `ALERT` from a broad morning report may reflect known generated-report dirtiness or gated owner action, not a restart-worthy runtime failure; read the compact final response before escalating.
6. If a self-healing action-router/profile-agent output reaches a max-iteration/tool-loop cap before reading `latest_signals.json`, close the loose thread deterministically instead of leaving `HOLD`: parse `/path/to/your/workspace classify PASS/GREEN/SILENT vs material non-green, write/update `latest_action_router_report.md`, and for no_agent cron emit **empty stdout** when all-clear so the run is truly silent. Verify direct forced output plus scheduler `last_run_at/status` after the next run; do not restart services or mutate cron topology.

## Common Pitfalls

1. Turning a recovery audit into an unapproved repair.
2. Saving temporary task progress into memory instead of a transcript/session artifact.
3. Treating old legacy agent/agent gateway/Claude logs as current truth without checking runtime state.
4. Printing secrets while proving connector existence.
5. Keeping two narrow recovery skills when one umbrella plus references is more discoverable.
6. Skipping archive/reference preservation before moving old profile or doctrine files.
7. Declaring a scheduled one-shot failed from `cronjob list` alone while the scheduler is backlogged or while active-list output hides completed one-shots.
8. Assuming advertised model context from the slug alone. For Hermes, always check the active provider route/cache; e.g. a direct API `gpt-5.5` window and an `openai-codex`/ChatGPT Codex OAuth `gpt-5.5` window can differ sharply.
9. **Rate-limit fallback preference.** When the primary model provider (e.g. openai-codex) rate-limits, user prefers `kimi/kimi-k2.5` as the fallback. Do not silently wait or guess alternatives; switch to Kimi and continue.

## Verification Checklist

- [ ] Evidence sources are named and distinguish current state from historical state.
- [ ] Secrets are redacted or presence-only.
- [ ] Machine/account boundaries are explicit.
- [ ] Any proposed mutation is separated as a next action requiring scope/approval.
- [ ] Durable lessons are routed to a skill/reference/template/script, not bloated memory.
- [ ] Original narrow recovery doctrines are preserved in references when absorbed.
