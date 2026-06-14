---
name: dual-agent-github-sync
description: Use Claude Code and Codex in parallel tmux windows for GitHub cleanup/sync without creating repo conflicts — Codex proposes/fixes, Claude reviews, coordinator owns routing and a one-writer lock.
version: 1.0.0
author: coordinator/Hermes
license: MIT
metadata:
  hermes:
    tags: [github, git, codex, claude-code, tmux, one-writer-lock, repo-cleanup]
    related_skills: [codex, claude-code, github-pr-workflow, github-code-review, github-repo-management, requesting-code-review, layered-ai-workflow-routing]
---

# Dual-Agent GitHub Sync

Use when the user's repos have accumulated many uncommitted/unpushed changes and he wants Claude Code + Codex coordinated through tmux so GitHub cleanup actually happens without another pile-up.

## Core lesson

Two AI windows are useful, but only if their roles are separated.

- Parallel analysis/review is good.
- Parallel mutation of the same repo is bad.
- coordinator/Hermes owns the routing, status ledger, and one-writer lock.
- Codex is the primary fixer / staging-map / commit-plan worker.
- Claude Code is the independent reviewer / GitHub workflow checker / skill-loaded second opinion.

Never let Claude and Codex both edit/stage/commit the same repo at the same time.

## Control loop

Use this loop:

```text
READ PHASE: Claude + Codex can run in parallel.
PLAN PHASE: coordinator merges both outputs.
WRITE PHASE: exactly one writer owns the repo lock.
REVIEW PHASE: the other agent reviews the diff/commit plan.
COMMIT PHASE: only after local commit gate passes.
PUSH PHASE: only after explicit push gate passes.
CI/PR PHASE: monitor GitHub feedback and feed results back into the ledger.
```

## Gates

Every GitHub sync lane should define and update these gates:

```text
GIT_DIRTY_MAP_GATE
SECRET_SAFE_STAGING_GATE
ONE_WRITER_LOCK_GATE
PRE_COMMIT_REVIEW_GATE
LOCAL_COMMIT_GATE
PUSH_GATE
PR_CI_GATE
SYNC_BACK_GATE
```

For each gate record:

- state owner
- feedback signal
- blast radius
- deletion test
- allowed actions
- forbidden actions
- validation
- gate changed

If `gate changed` is blank, do not run the lane.

## Recommended tmux layout

Use three roles, whether implemented as separate tmux sessions or panes:

```text
coordinator-controller       owns queue, lock, status files, merged decision
coordinator-codex-worker     primary fixer/staging-map/commit-plan builder
coordinator-claude-reviewer  independent reviewer/GitHub workflow checker
```

## Claude reviewer instructions

Claude Code reviewer prompts should explicitly load/use these skills where available:

```text
github-pr-workflow
github-code-review
github-repo-management
requesting-code-review
secure-secret-routing
layered-ai-workflow-routing
```

Claude's job:

1. Review Codex's staging map and commit boundaries.
2. Check GitHub workflow correctness.
3. Identify unsafe files, secret risk, bad commit grouping, and push blockers.
4. Do not stage/commit/push unless explicitly assigned the one-writer lock.

## Codex worker instructions

Codex may not load Hermes skills automatically, so embed the GitHub rules directly in the Codex prompt.

Codex's job:

1. Produce dirty repo maps.
2. Propose secret-safe `git add -- <paths>` groups.
3. Propose commit boundaries and messages.
4. Perform bounded fixes when assigned the one-writer lock.
5. Never stage/commit/push during read-only planning lanes.

## Hard stops by default

Do not allow either agent to perform these unless the current gate explicitly permits it:

- gateway restart
- `launchctl bootstrap`, `bootout`, `kickstart`, `load`, `unload`
- crontab writes
- plist enablement
- legacy agent unpause
- raw secret output
- reading `.env` or credentials files
- `git add`
- `git commit`
- `git push`
- `--no-verify`

During pilot/planning mode, `git add`, `git commit`, and `git push` are always forbidden.

## Safe first lane

Before any mutation, run a read-only staging map lane:

```text
1. Map dirty repos and remote/ahead/behind status.
2. Count possible secret/high-risk paths without printing matching lines.
3. Produce SAFE_TO_STAGE groups.
4. Produce DO_NOT_STAGE groups.
5. Produce proposed commit boundaries.
6. Stop for review.
```

Then route the map to Claude reviewer.

## Commit workflow once approved

Only after user/coordinator unlocks the relevant gates:

```text
1. Acquire ONE_WRITER_LOCK_GATE for one repo.
2. Stage only approved path group.
3. Run local validation.
4. Commit with conventional commit message.
5. Release lock.
6. Other agent reviews commit/diff.
7. Push/PR only after PUSH_GATE passes.
8. Monitor CI/PR and feed result into PR_CI_GATE.
```

## Output artifacts

Prefer deterministic Desktop/day-pack artifacts:

```text
dual-agent-github-sync-pilot/
  README.md
  github-sync-control-loop.md
  repo-lock-policy.md
  dual-window-tmux-layout.sh
  codex-worker-prompt-template.md
  claude-reviewer-prompt-template.md
  commit-gate-checklist.md
  push-gate-checklist.md
  sample-status-ledger.json
  sample-queue.json
```

## Success condition

The workflow succeeds when user has:

- one current dirty-state map,
- exact safe staging groups,
- exact do-not-stage list,
- reviewed commit boundaries,
- one writer at a time,
- local commits made before work piles up,
- pushes/PRs gated by security and CI feedback,
- no hidden parallel repo mutations.
