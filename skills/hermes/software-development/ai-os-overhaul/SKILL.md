---
name: ai-os-overhaul
description: Execute a complete system overhaul for the user's AI OS. Used when user
  says "complete overhaul," "tailor to my future," or wants to reorient the entire
  stack around a new life direction. Produces a plan, executes cleanup, creates new
  skills, and archives obsolete systems.
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# AI Os Overhaul

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# user OS Overhaul

## First Principle

An overhaul is not destruction. It is **selective preservation + directional rebuild**. Keep what serves the new direction. Archive what doesn't. Build what's missing.

## Overhaul Phases

### Phase 1: Audit Current State (Read-Only)

Before changing anything, establish truth:

1. **Repo inventory** — Run `github-repo-intake` full audit
2. **Skill inventory** — `skills_list` — what's active, what's dead
3. **Cron inventory** — `cronjob list` — what's running, what's paused
4. **Process inventory** — `ps aux` — what's actually running
5. **Disk inventory** — `du -sh ~/` — where is space going
6. **Config inventory** — `~/.agent gateway/`, `~/.hermes/`, `~/assistant-config-dir/` — what's configured
7. **Project inventory** — `~/Desktop/`, `~/repos/`, `~/github-repo-intake/` — what's active

Produce: `OVERHAUL-AUDIT-<DATE>.md` with "Exists / Stale / Unknown" for each component.

### Phase 2: Define New Direction

user states where he's going. Convert to constraints:

- **Primary focus** (e.g., biz/coaching OS, content, product)
- **Audience** (e.g., IG/YT followers, coaching clients, this public AI library buyers)
- **Revenue model** (e.g., coaching, product sales, content)
- **Tech philosophy** (e.g., local-first, simple, cost-transparent)
- **Non-negotiables** (e.g., no WhatsApp, manual IG, calm inbox)

Produce: `DIRECTION-<DATE>.md` — one page, no fluff.

### Phase 3: Classify Everything

For every component from Phase 1, classify:

| Classification | Action |
|----------------|--------|
| **KEEP** | Active, aligned, operational. Update skills/docs if needed. |
| **ARCHIVE** | Not aligned but has value. Move to dated archive folder. Write preservation index. |
| **DELETE** | Obsolete, broken, or duplicated. Get user approval. Delete. |
| **BUILD** | Missing for new direction. Add to build queue. |
| **INTEGRATE** | Exists but not connected. Write integration plan. |

### Phase 4: Execute Cleanup

Order matters:

1. **Pause non-essential crons** (never delete first)
2. **Archive repos** (move, don't delete yet)
3. **Archive skills** (move to dated backup, update skills_list)
4. **Clean Desktop** (move to ACTIVE/ARCHIVE/INBOX)
5. **Delete approved items** (only after archive + user approval)
6. **Update canonical inventory** (inventory files, config references)

### Phase 5: Build What's Missing

For each BUILD/INTEGRATE item:

1. Write plan (use `writing-plans` skill)
2. Get the user's go/no-go
3. Execute with one writer per lane
4. Verify at destination
5. Document in skills/references

### Phase 6: New Skills Creation

After the overhaul, create/update skills to encode the new system:

- Any workflow that required 5+ steps or 3+ corrections becomes a skill
- Any pitfall discovered becomes a skill reference
- Any recurring task becomes a skill + cron if appropriate

Skills to create/update after overhaul:
- `github-repo-intake` — updated inventory methodology
- `repo-evaluation` — new evaluation criteria for direction
- `clone-governance` — updated disk budget and rules
- `user` — updated health checks
- `user` — aligned to new content strategy
- `user` — aligned to new platforms
- `user` — updated knowledge architecture
- Any new domain-specific skills

### Phase 7: Handoff

Write `OVERHAUL-HANDOFF-<DATE>.md`:
- What was kept, archived, deleted, built
- New skills created
- New crons configured
- Disk space before/after
- Current running processes
- Blockers or follow-ups
- Next recommended action

## Overhaul Red Lines

- Never delete before archiving
- Never restart gateways/services during overhaul
- Never drop a running system without verifying replacement
- Never create new crons before testing them manually
- Never say "done" without a working handoff file

## Verification Checklist

- [ ] Phase 1 audit complete and documented
- [ ] Phase 2 direction confirmed by user
- [ ] Phase 3 classification reviewed by user
- [ ] Phase 4 archive-before-delete enforced
- [ ] Phase 5 builds verified at destination
- [ ] Phase 6 skills created and tested
- [ ] Phase 7 handoff written and readable
