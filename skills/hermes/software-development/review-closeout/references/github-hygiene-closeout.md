---
name: github-hygiene-closeout
description: "End-of-task GitHub hygiene workflow for the user's repos: bounded inventory, dirty-file classification, local-runtime quarantine, deterministic validation, iterative Codex review, exact staging, commit, push/PR, and final state report."
version: 1.0.0
author: coordinator / Hermes
metadata:
  hermes:
    tags: [github-hygiene, git-cleanup, closeout, codex-review, user]
    related_skills: [github-pr-workflow, coordinator-post-build-review, codex, secure-secret-routing]
---

# GitHub Hygiene Closeout

Use when user asks to clean up GitHub/local repos, finish a build, or prevent repo debt after a long task. Goal: no hundreds of unclassified changes; every GitHub-applicable task ends with a clean, explainable repo state.

## Core rule

Do not treat `git status` noise as one bucket. Classify first, then act:

1. Source-safe changes → validate, exact-stage, commit, push/PR if appropriate.
2. Runtime/local state → ignore locally or leave untracked; do not push.
3. Generated reports/artifacts → ignore/quarantine unless intentionally published.
4. Secret-adjacent/unknown → block and inspect metadata only; never print values.
5. Live config/runtime authority files → special handling; do not assume source lane.

Never use `git add .`, blind reset, broad home-directory walks, or blind pushes.

## Bounded inventory

Start with known roots and short timeouts. Avoid recursive whole-home scans.

For each repo collect safe metadata only:

```bash
git status --short --branch
git rev-list --left-right --count '@{u}...HEAD' 2>/dev/null || true
git remote -v | sed -E 's#https://[^/@:]+:[^/@]+@#https://[REDACTED]@#g'
git diff --name-only
git ls-files --others --exclude-standard
```

For GitHub visibility, prefer `gh repo view OWNER/REPO --json visibility,isPrivate,pushedAt` and report only visibility/private/pushedAt.

## Classification pass

Create a report with lanes:

- `SAFE_COMMIT`: source/docs/scripts/config that should be versioned.
- `LOCAL_RUNTIME`: memory, handoff, incidents, logs, LaunchAgent-generated runtime, live machine state.
- `GENERATED_ARTIFACT`: reports, snapshots, build output, date-stamped routine output.
- `SECRET_ADJACENT`: `.env`, cookies, sessions, tokens, auth DBs, credential-like files, raw service dumps.
- `BLOCKED_UNKNOWN`: anything ambiguous.

For user `.agent gateway`, common local-only paths include `handoff/`, `intel/reports/`, `agent gateway.json`, active routine logs/reports, and live memory/handoff files. Confirm current reality each time.

## Local runtime hygiene

Prefer local excludes for machine-specific state:

```bash
printf '%s\n' 'path/to/local-runtime' >> .git/info/exclude
```

Use committed `.gitignore` only for general generated/runtime patterns that should apply everywhere, e.g. routine logs, date-stamped reports, snapshots, tmp dirs.

If a tracked file is actually active runtime, remove it from the index while preserving the local file:

```bash
git rm --cached -- path/to/runtime-file
test -f path/to/runtime-file
printf '%s\n' 'path/to/runtime-file' >> .git/info/exclude
git commit -m 'chore(repo): keep active runtime local'
```

## Validation gate before commit/push

Run deterministic checks appropriate to the repo. At minimum:

```bash
git diff --check '@{u}..HEAD'
# non-printing secret-pattern scan on branch diff; report counts/files only
# parse changed JSON
# bash -n changed/tracked shell scripts
# python -m py_compile changed Python files
```

Secret scan must never print matched values, prefixes, suffixes, or token-like strings.

For operational repos, also check that branch diff excludes blocked runtime/config paths and that live local config safety claims are separately validated without committing secrets.

## Codex review loop

For high-risk/source-lane pushes, run Codex read-only review after deterministic checks:

```bash
git diff '@{u}..HEAD' > /tmp/branch.diff
codex exec --sandbox read-only --skip-git-repo-check -o /tmp/codex-review.md \
  'Review the context and diff for secret exposure, runtime files, restart/cron/service side effects, unsafe shell/URL handling, and push safety. End with VERDICT: PASS or VERDICT: FAIL.'
```

If Codex finds a real blocker:

1. Fix only that blocker.
2. Commit the fix if it belongs in source.
3. Re-run deterministic validation.
4. Re-run Codex.
5. Repeat until PASS or stop with a clear blocked report.

Important pattern learned: Codex review may uncover hidden operational risks not visible in basic tests, such as active scheduled runtime files, under-broad `.gitignore`, raw `launchctl print` evidence leakage, or docs claiming a permission was denied while ignored live config still allows it.

## Source closeout lane after a reviewed high-risk fix

Use this lane when a high-risk source diff has already passed deterministic checks and read-only Codex/coordinator post-build review, but runtime activation or canary testing is still a separate gate.

Do not blur source closeout with runtime proof:

1. Re-read the result/review report and identify the exact reviewed source/test files.
2. Re-verify repo status, remote target, ahead/behind, and private/public visibility before staging.
3. Exact-stage only the reviewed files. Never `git add .`.
4. Run `git diff --cached --check`, status, and a non-printing secret-shape scan on the staged diff.
5. Commit with a source-scoped message.
6. Push only to the verified private `origin` when that is the intended lane; never push to public `upstream`.
7. Verify final state: clean branch, ahead/behind `0 0`, HEAD commit, private visibility, and upstream push-disabled if relevant.
8. Preserve reports/prompts in the canonical control repo as a separate exact-staged docs commit.

Hard boundary: a successful source closeout means “fixed source is committed/pushed.” It does not mean the live runtime loaded the commit. Health `200`, a listening port, or an old process being alive is not activation proof. Runtime reload/restart, service ownership, unpause, DB/config mutation, and DWS/DWA canaries require the explicit next runtime/canary prompt or owner-terminal action.

## Push/PR gate

Push only after:

- working tree is clean except intentional local ignored paths,
- branch is not behind or divergence is understood,
- deterministic checks PASS,
- Codex review PASS for high-risk repos,
- remote visibility is verified private/public as intended,
- exact branch/remote target is known.

Use feature branch push for authority-stack repos unless user explicitly approves merge/main push:

```bash
git push origin HEAD
```

Then verify:

```bash
git status --short --branch
gh repo view OWNER/REPO --json visibility,isPrivate,pushedAt
```

## Preserving a local control-room project as a private GitHub repo

Use this pattern when user says to preserve/sync a local hygiene/control project, prompt pack, or reusable workflow repo.

1. Verify the local project first; do not create/push until it is safe:

```bash
git status --short --branch
git ls-files
git diff --check
# run a tracked-file secret-shape scan that reports counts/files only, never values
# run gitleaks or equivalent against the local repo/history when available
```

2. Check whether the intended remote already exists, without treating missing/inaccessible as fatal:

```bash
gh repo view OWNER/REPO --json nameWithOwner,isPrivate,visibility,defaultBranchRef,pushedAt,url 2>/dev/null || echo repo_missing_or_inaccessible
```

3. If the repo does not exist, create it as private from the existing local directory and push in one bounded command:

```bash
gh repo create OWNER/REPO --private --description "short purpose" --source . --remote origin --push
```

If the repo exists, add/fix `origin` only after confirming the target, then push the current branch explicitly. Never use `git add .`; exact-stage any pending files before this step.

4. Post-push verification must include all of:

```bash
git status --short --branch
git rev-list --left-right --count '@{u}...HEAD'
git remote -v | sed -E 's#https://[^/@:]+:[^/@]+@#https://[REDACTED]@#g'
gh repo view OWNER/REPO --json nameWithOwner,isPrivate,visibility,defaultBranchRef,pushedAt,url
```

5. For user canonical control repos, record the local path + private remote in the local handoff and durable memory if space allows. Keep handoff/runtime overlays local unless explicitly reviewed for commit.

## Private-vendor remote hygiene for upstream-cloned repos

Use this pattern when an upstream public repo has become part of the user's private stack and local commits must never default-push to the public source. Goal:

```text
origin   = user private repo / mirror
upstream = public source repo, fetch-only / push-disabled
```

Procedure:

1. Inspect only safe git metadata first:

```bash
git status --short --branch
git rev-list --left-right --count '@{u}...HEAD' 2>/dev/null || true
git remote -v | sed -E 's#https://[^/@:]+:[^/@]+@#https://[REDACTED]@#g'
git log -1 --oneline
```

2. Create or confirm the user's private GitHub repo before changing remotes:

```bash
gh repo view OWNER/PRIVATE_REPO --json nameWithOwner,isPrivate,visibility,defaultBranchRef,url 2>/dev/null || \
  gh repo create OWNER/PRIVATE_REPO --private --description "Private vendor mirror for user stack"
```

3. Preserve the public source as `upstream`, not `origin`. If `origin` currently points at the public source, rename it:

```bash
git remote rename origin upstream
```

If `upstream` already exists, confirm it points to the public source before changing anything.

4. Disable accidental public pushes:

```bash
git remote set-url --push upstream no_push://OWNER/REPO
```

5. Add user private repo as `origin` and push only there:

```bash
git remote add origin git@github.com:OWNER/PRIVATE_REPO.git
# or if origin exists after inspection:
# git remote set-url origin git@github.com:OWNER/PRIVATE_REPO.git
git push -u origin CURRENT_BRANCH
```

6. Verify all of the following before reporting done:

```bash
git status --short --branch
git rev-list --left-right --count '@{u}...HEAD'
git remote -v | sed -E 's#https://[^/@:]+:[^/@]+@#https://[REDACTED]@#g'
git config --get remote.upstream.pushurl || true
gh repo view OWNER/PRIVATE_REPO --json nameWithOwner,isPrivate,visibility,defaultBranchRef,url,pushedAt
```

Expected final state:

- private `origin` is `PRIVATE`, clean/aligned, ahead/behind `0 0` after push,
- public `upstream` fetch URL is preserved,
- public `upstream` push URL is `no_push://...`,
- no source files changed,
- no PR/merge/public push occurred,
- any report/prompt artifacts are exact-staged and preserved in the control repo.

Hard stop: if the private repo is not private, if remote names are ambiguous, if branch divergence is unexplained, or if a command would push to the public source, stop and report instead of improvising.

## Final report

Always leave user with:

- repos scanned,
- repos pushed/aligned,
- repos intentionally left blocked/frozen,
- local-only ignored runtime paths,
- commits pushed,
- validation evidence,
- GitHub visibility result,
- next exact blocker if not done.

## Hard stops

- Do not read or print `.env`, cookies, private keys, session DBs, OAuth files, browser profiles, raw credentials, or raw service env dumps.
- Do not run `launchctl print` and persist raw output; use sanitized artifacts/patterns.
- Do not push live runtime memory/handoff/incident/report files.
- Do not push ignored live config just to satisfy review unless explicitly planned.
- Do not restart gateways/services, toggle crons, unpause legacy agent, delete branches, merge PRs, or change repo visibility without explicit approval.
