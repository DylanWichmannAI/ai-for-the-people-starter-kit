---
name: coordinator-codex-review
description: >
  Direct Hermes/coordinator version of the user's Claude Code `/codex-review`: run Codex CLI from Hermes to adversarially review implementation plans before execution, without the slow Claude-mediated loop.
version: 1.0.0
author: coordinator / Hermes
metadata:
  hermes:
    tags: [codex-review, plan-review, claude-code, coordinator, user, control-surface]
    related_skills: [codex, requesting-code-review, writing-plans, layered-ai-workflow-routing]
---

# coordinator Codex Plan Review

Use this when user asks whether to run Codex Review, sends a Claude Code plan for review, or a plan is about to mutate the user's control surfaces.

This is the Hermes-native replacement for Claude Code's `/codex-review`. It runs `codex exec` directly from coordinator/Hermes, avoiding the extra latency of routing Codex through Claude Code.

## When to use

Run this before execution when a plan touches any high-risk control surface:

- `.agent gateway/doctrine/*`
- `.agent gateway/change-registry.json`
- `.agent gateway/handoff/*`
- agent gateway routing or gateway behavior
- restart authority
- cron behavior
- legacy agent workforce / company routing / agent state
- auth, sessions, tokens, `.env`, credentials, secret routing
- validators, sync scripts, rollout scripts, migration scripts
- multi-file rollback-sensitive changes
- public/private repo visibility

## When to skip

Skip for:

- read-only audits
- summaries
- prompt packs
- brainstorming
- simple Markdown planning docs that do not alter authority
- creator-intel triage
- single-file notes
- low-risk wording corrections with exact replacements and JSON validation

## Binary pasted-plan mode

When user pastes a Codex plan and asks for a **binary coordinator verdict only**, do not expand into the full Codex Review report format unless he asks for rationale. Review the pasted plan directly against the named red lines and answer with exactly one allowed verdict label, or the label plus one terse blocker line if the plan fails.

Use these labels when user specifies them:

- `APPROVE AS WRITTEN` — plan is bounded, has validation, and stays inside all stated write/read authority.
- `REVISE BEFORE APPROVAL` — plan is likely salvageable but has missing scope, validation, or red-line ambiguity.
- `STOP` — plan crosses a hard red line such as secrets/session/browser/env reads, live login/scraping, production mutation without approval, broad home scan, restarts/crons/LaunchAgents, commits/pushes, or unrelated OCC/OPE/legacy agent side quests.

For the user's AI Intel Finish Lane specifically, acceptable Codex plans should keep writes under `/path/to/your/workspace unless a later prompt explicitly approves another project-local fixture path, and should not read `.agent gateway` credentials/sessions/browser/env data or mutate production DBs.

For AI Intel production-promotion plans, explicitly review **internal consistency between safety requirements and command examples**. A plan can state fail-closed guardrails but still be unsafe if examples omit required flags/artifacts. Check that:

- any SQLite backup/integrity command checks existence and nonzero size before connect, then uses read-only URI `mode=ro` plus `PRAGMA query_only=ON`; never approve `sqlite3.connect(path)` on a production/backup path because it can create missing DBs.
- production writeback commands consume the reviewed dry-run manifest/report and fail closed on row IDs, selector hash, schema fingerprint, status/count fingerprint, and proposed-count drift.
- approved `.agent gateway` write sets include every mutation the lane needs (DB update, backup file, failure snapshot, directory creation if any) and forbid implicit `mkdir`; if a backup directory may not exist, require a separate user approval rather than silently expanding the write set.
- rollback proof is real validation on a temp fixture: backup, mutate, fail validation, preserve failure snapshot, restore, reopen read-only, integrity check, and compare table/status/count metadata. Reject placeholder `print(PASS)` proof.

## user default

For the user's stack, doctrine/registry/handoff edits are **not ordinary docs**. If they alter routing, restart control, gateway state, cron authority, legacy agent/agent gateway delegation, or audit trails, review them.

## Review-round policy

- Default: **1 Codex round**.
- If Codex finds real safety/logic issues: revise, then run **1 confirmation round**.
- Hard cap: **2 rounds normally**.
- Round 3 only for live infra, rollback, secrets, restart/gateway/cron, legacy agent unpause, or registry consistency.

## Workflow

### 1. Capture the plan

If user pasted the plan in chat, write it to a temp file. If Claude Code saved a plan file, copy it to temp instead of editing `assistant-config-dir` directly.

```bash
REVIEW_ID=$(uuidgen | tr '[:upper:]' '[:lower:]' | head -c 8)
PLAN_FILE="/tmp/coordinator-plan-${REVIEW_ID}.md"
REVIEW_FILE="/tmp/coordinator-codex-review-${REVIEW_ID}-r1.md"
```

Rules:

- Do not include raw secrets in the plan file.
- If the source plan is under `/path/to/your/workspace treat it as Claude-owned; copy to `/tmp`, do not patch the source unless user explicitly approves.
- If the plan is about `.agent gateway` authority, preserve absolute paths.

### 2. Run Codex directly from Hermes

```bash
codex exec -m gpt-5.5 \
  --config 'model_reasoning_effort="xhigh"' \
  --sandbox read-only \
  --skip-git-repo-check \
  -o "$REVIEW_FILE" \
  "Review the implementation plan at $PLAN_FILE. Evaluate for: architectural blind spots, edge cases, security gaps, logic errors, missing error handling, rollback/fail-closed issues, stale assumptions, and incorrect authority boundaries. End your review with exactly one of: 'VERDICT: APPROVED' or 'VERDICT: REVISE'." 2>/tmp/coordinator-codex-review-${REVIEW_ID}.stderr
```

Notes:

- `codex exec` can be slow. Use foreground with a generous timeout, or `background=true` + `notify_on_complete=true` when running via Hermes terminal.
- Do not use `--yolo` for review.
- Read-only sandbox only.

### 3. Parse verdict

Read `$REVIEW_FILE`.

- `VERDICT: APPROVED` → plan can proceed if coordinator also agrees.
- `VERDICT: REVISE` → extract only material findings.
- Missing verdict or Codex infra failure → treat as review-inconclusive, not approval.

### 4. Revision handling

coordinator should not blindly accept Codex.

For each finding, classify:

- **Material:** rollback/fail-closed, secret exposure, runtime mutation, authority conflict, stale state, missing validation, legacy agent/gateway/cron/restart risk.
- **Cosmetic:** wording, style, preference, over-documentation.
- **Wrong:** contradicted by local evidence or current doctrine.

If material findings exist:

- If coordinator owns the plan artifact, patch the temp plan or propose exact changes.
- If Claude Code owns the plan, give user a ready-to-paste correction prompt for Claude Code.
- Then optionally run one confirmation round.

### 5. Confirmation round prompt

```bash
codex exec -m gpt-5.5 \
  --config 'model_reasoning_effort="xhigh"' \
  --sandbox read-only \
  --skip-git-repo-check \
  -o "/tmp/coordinator-codex-review-${REVIEW_ID}-r2.md" \
  "Round 2. The plan at $PLAN_FILE has been revised based on these material findings: [SUMMARIZE]. Re-review only whether those issues are resolved and whether any new critical risk remains. End with 'VERDICT: APPROVED' or 'VERDICT: REVISE'." 2>/tmp/coordinator-codex-review-${REVIEW_ID}-r2.stderr
```

### 6. Output to user

Use this format:

```text
# coordinator Codex Plan Review Verdict

## Should this plan run?
Yes / No / Revise first

## Material findings
- ...

## Cosmetic / non-blocking findings
- ...

## Codex misses or wrong calls
- ...

## Required changes before execution
- ...

## Codex rounds used
1 / 2 / 3

## Next action
Paste this into Claude Code / approve Phase 2 / stop
```

## Safety rules

- Do not restart gateway.
- Do not toggle crons.
- Do not unpause legacy agent.
- Do not read or print secret values.
- Do not edit `.env`.
- Do not patch `assistant-config-dir` plan files unless user explicitly authorizes it.
- Treat Codex as a peer reviewer, not an authority.

## Faster than Claude Code `/codex-review`

This avoids:

- Claude Code invoking Codex indirectly.
- Claude rewriting/re-reviewing automatically for 3 rounds when one round is enough.
- user waiting for terminal loop output.

coordinator can run the Codex command directly, classify findings, and give user a ready-to-paste correction prompt.
