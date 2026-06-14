---
name: staged-cron-work-pack
description: When user is away for hours but wants major progress by a target time, convert the day into a staged one-shot cron pipeline that recovers context, synthesizes findings, generates prompt packs, and delivers an evening brief without performing risky live mutations unattended.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [cron, planning, orchestration, async-work, recovery, prompt-packs]
---

# Staged Cron Work Pack

Use when user says some version of:
- "I'm going out for the day"
- "Set everything up so it's ready tonight"
- "Have it all ready when I get back"
- "Use the whole day"
- "Make progress while I'm away"

## Core pattern

Do **not** promise unattended full-system mutation if the work touches live config, credentials, doctrine, gateway state, or other high-blast-radius surfaces.

Instead, convert the day into a **staged one-shot cron pipeline** that:
1. recovers and consolidates source material
2. extracts history and hidden architecture memory
3. merges findings into a backlog and execution pack
4. generates paste-ready prompts for Claude Code / agent gateway / legacy agent
5. produces a final evening brief and launch checklist

This gives user a full actionable pack by a target time without unsafe hidden mutations.

## When this is the right move

Choose this pattern when all are true:
- user will be away for hours
- he wants heavy forward motion by a deadline (for example, 19:00)
- the stack still has unresolved risk around gateway state, doctrine, auth, or readiness
- unattended repair/build actions would be dangerous

## When NOT to use it

Do not use this pattern if:
- the user explicitly wants only one simple reminder or summary
- the task is already safe, local, and fully automatable with low blast radius
- the user is present and can immediately run prompts interactively

If the task is safe, local, and fully automatable with low blast radius, do the automation directly instead of generating only a staged prompt pack. Example: a read-only stack pulse cron that checks service health, repo alignment, disk pressure, and existing routine state can be created immediately when user explicitly complains that monitoring/cron/routines should already be set up. For same-day local build work, use a linked one-shot workpack: write `REPORTS/TODAY-GAMEPLAN-YYYY-MM-DD.md`, schedule builder/reviewer/closeout/next-slice/closeout-prep jobs, set `deliver: origin` for user briefs, use minimal toolsets (`terminal`, `file`, `session_search`), withhold `cronjob`, chain downstream jobs with `context_from`, and verify the first job actually starts if its scheduled time has passed. Keep the cron self-contained, limited in toolsets, finite repeat count by default, and explicitly forbid restarts/config mutations/secret reads. See `references/same-day-safe-automation-workpack-2026-05-13.md` for the detailed pattern.

## Design rule

**While user is absent: read-only recovery, synthesis, prioritization, and prompt generation.**

**When user returns: run the exact prompts on the correct surface.**

This avoids fake completion and avoids invisible damage.

## Escalation when user asks for the next step now

If user becomes present/impatient and says some version of "do the next step right away", do **not** keep waiting for the next scheduled one-shot job. Collapse the next safe stage into an immediate manual run:

1. Identify the next scheduled artifact/stage.
2. If it is planning/read-only/prompt-generation and within current approval bounds, generate it immediately in the same output location.
3. Re-verify the live anchors needed for that stage (for example disk/health/repo state) before writing stale prompts.
4. If a scheduled cron would later duplicate or overwrite the manually generated artifact, remove or update that job after listing jobs and confirming its id.
5. Patch the mission-control/index artifact to record that the stage was generated early and why.
6. Hand user the exact next paste-ready prompt, including project folder, new-vs-same chat, and plan-vs-execution mode.

Do **not** escalate from prompt generation into destructive cleanup, restarts, legacy agent unpause, canaries, secret reads, or LaunchAgent mutations just because user is frustrated. Convert frustration into faster safe routing, not wider authority.

## Recommended pipeline structure

Use a tight sequence of one-shot cron jobs, each depending conceptually on earlier outputs.

### Stage 1 — Corpus recovery
Recover the missing research/work corpus.
Examples:
- IG/creator intel corpus
- Cowork artifacts
- Manus archive thread
- session handoff chain

Output:
- one comprehensive recovery document on Desktop

### Stage 2 — History extraction
Mine Claude/Cowork history and local artifacts to recover:
- reusable components
- schemas
- hidden architecture memory
- what is live vs superseded

Output:
- one history recovery document on Desktop

### Stage 3 — Synthesis
Merge current lock-in docs plus recovered material into:
- master backlog
- execution pack

Output:
- `...evening-master-backlog.md`
- `...evening-execution-pack.md`

### Stage 4 — Prompt generation
Generate exact prompt packs for the surfaces user may need tonight:
- Claude Code prompts
- agent gateway routing prompts
- legacy agent routing prompts

Output:
- Desktop prompt-pack folder
- routing prompt docs

### Stage 5 — Final launch layer
Generate:
- final launch checklist
- concise executive brief delivered back to chat

Output:
- `...1900-final-launch-checklist.md`
- `...1845-executive-brief.md`
- chat delivery near the target time

## Scheduling pattern

Use one-shot jobs spaced close enough that the day stays dense, but with enough dependency slack that earlier files can land first.

Good example cadence for a same-day pack:
- 11:50 corpus recovery
- 13:30 history extraction
- 14:45 targeted side analysis (optional)
- 15:30 synthesis
- 16:15 prompt-pack generation
- 16:45 agent gateway routing prompts
- 17:15 legacy agent routing prompts
- 17:45 future-system design (optional)
- 18:15 final launch checklist
- 18:45 executive brief

Do not leave giant dead gaps without reason.

## Safety wording for cron prompts

Each cron prompt should explicitly say:
- do not modify live system config
- do not restart services
- do not edit doctrine directly unless the job is specifically for prompt generation only
- do not create or modify cron jobs
- do not mutate tracked project files except the named output file(s)

For risky environments, require **read-only / planning-only / synthesis-only** language.

## LaunchAgent / routine activation safety gate

When converting existing routines into user LaunchAgents, require a separate approval boundary and fail-closed checks before execution:

- Inspect only `run.sh`, README, `.disabled` presence, plist metadata, and structured last-log metadata. Do not read env files, credentials, browser/session state, or raw logs.
- Scope template-mismatch checks to the candidate routines being newly enabled or changed. Existing already-approved routines that are only being observed (for example `legacy agent-health`) may be grandfathered as `verify-only`; do not rewrite them just because the newer template is stricter.
- If a same-label candidate plist already exists, inspect its non-secret metadata and block if `ProgramArguments`, schedule, environment, `KeepAlive`, paths, or working directory do not exactly match the approved template.
- Create candidate plists via temp file, run `plutil -lint`, then atomically move into place. If placement/bootstrap/first-run verification fails or execution is interrupted after placement, remove or bootout the newly-created plist before continuing so unverified `RunAtLoad=true` jobs cannot remain orphaned.
- Pin/sanitize environment explicitly in the plist command. For offline routines, set/clear flags explicitly (for example `CHECK_ONLINE=0`) rather than relying on an inherited unset state.
- For Git-scanning routines, use `GIT_OPTIONAL_LOCKS=0` or prove the command cannot refresh/write index state; otherwise keep the routine manual/YELLOW.
- After bootstrap/load, verify first-run behavior and scan routine-owned artifacts/log surfaces (`run.log`, `stdout.log`, `stderr.log`, `log.jsonl`, generated markdown/json artifacts) with count-only secret-pattern checks.
- Record and test the undo path conceptually: exact `launchctl bootout gui/$(id -u)/<label>` plus plist removal/disable marker. If first run fails, emits secret-shaped output, or has unknown mutation behavior, boot it out/disable it and report BLOCKED.
- Never bootstrap non-routine LaunchAgents, restart services, or widen sandbox/authority without explicit user/coordinator approval.

## Output naming pattern

Prefer deterministic Desktop outputs so user can open them easily at night:
- `/path/to/your/workspace>.md`
- `/path/to/your/workspace
- `/path/to/your/workspace
- `/path/to/your/workspace

## What to tell user

Be blunt:
- unattended jobs are doing the recovery, synthesis, ranking, and prompt prep
- the live mutating work still happens when he returns
- by the target time there should be no ambiguity about what goes to Claude Code vs agent gateway vs legacy agent

Good phrasing:
- "When you get home, send: Show me the brief."
- "Best check-in time is 19:00 SAST if the executive brief is scheduled for 18:45."

## Required final deliverables

By the end of the pipeline user should have:
1. recovered research/history docs
2. a master backlog
3. an execution pack
4. a Claude Code prompt pack
5. agent gateway routing prompts
6. legacy agent routing prompts
7. a final launch checklist
8. a concise executive brief

## Key lesson from use

When user says "use the whole day" he may emotionally mean "I want tonight to feel finished," not literally "perform unsafe unattended repairs." The correct response is to maximize **night-time finishability** by front-loading all thinking, recovery, classification, and prompt preparation into cron jobs.

That preserves momentum without violating blast-radius discipline.
