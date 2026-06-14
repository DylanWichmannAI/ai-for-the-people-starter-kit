# <Project Name> Guardian Capsule

## Status
- Lock verdict: PASS | HOLD | ARCHIVE_ONLY
- Last verified:
- Guardian type: dormant-packet | hermes-profile-agent | codex-project-agent | claude-project-agent | monitor-only | archive-only
- Default state: dormant | active | monitor-only | archive-only

## Purpose
<What this system exists to do and why user should care later.>

## Source of Truth
- Primary folder/repo:
- Secondary folders/repos:
- Runtime/config surfaces:
- Public/buyer/client surfaces:
- Report/handoff surfaces:

## Current Architecture
<Short map of components, data flow, agents/tools, and owner gates.>

## Agents and Tools
- coordinator role:
- Guardian role:
- Codex role:
- Claude Code role:
- Other agents/tools:

## Red Lines
- No raw secrets in chat/reports/logs.
- No unapproved push/deploy/merge.
- No provider/account-security/DNS/payment mutation without explicit owner approval.
- No gateway/service restart unless explicitly approved and routed to an allowed executor.
- No destructive delete/cleanup without approval.
- No public send/post without approval.

## Validation
- Required checks:
- Last PASS evidence:
- Known HOLD conditions:

## Common Future Tasks
- ...

## Routing
When user asks about this system, coordinator routes to <guardian-name> using a task card. The guardian returns PASS/HOLD, evidence checked, changed surfaces, recommended executor, and owner gates.

## Evolution Rules
- If architecture changes, update this capsule.
- If buyer/public promises change, run cascade review.
- If validation changes, update validation scripts/checklists.
- If authority changes, update RED-LINES/SOUL/profile docs.
- If a recurring task appears, decide whether it is a cron trigger, deterministic collector, profile-agent body, or project backlog.

## Handoff
- What changed last:
- Open blockers:
- Exact next action:
