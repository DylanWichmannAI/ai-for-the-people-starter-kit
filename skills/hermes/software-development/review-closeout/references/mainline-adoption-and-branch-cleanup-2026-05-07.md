# Mainline Adoption + Branch Cleanup Closeout (2026-05-07)

Session pattern from the user's agent gateway split-stack closeout. Use as a reference when a broad held branch has been split into smaller PRs, merged to `main`, and the live checkout still points at the old held branch.

## When this applies

- A broad/HOLD branch has been superseded by merged split PRs.
- `origin/main` is now the desired source of truth.
- The local/live worktree is clean but still on the old branch.
- Merged PR source branches/worktrees may still exist because worktree pins blocked branch deletion.
- Runtime must not be restarted or mutated during source adoption.

## Key lessons

1. **Verify merger self-reports.** After `gh pr merge --delete-branch`, check all three surfaces:
   - PR state via `gh pr view`;
   - remote branch heads via `git ls-remote --heads origin <ref>`;
   - local worktree residue via `git worktree list --porcelain` and per-worktree status.
2. **Merged source branches may survive when local worktrees pin them.** This is cleanup residue, not a merge blocker, if PRs are merged and `origin/main` is correct.
3. **Before deleting worktrees/remote branches, prove every branch tip is reachable from `origin/main`.** Also prove each worktree is clean and `0 ahead / 0 behind` its remote.
4. **For live mainline adoption, avoid switching into stale local `main`.** If local `main` is behind `origin/main`, move the local ref first, then switch once.
5. **Do not delete the old held branch immediately after adoption if it is not an ancestor of main.** Keep rollback anchors until smoke/soak passes.
6. **Use `/usr/bin/git` on the user's local machine for exact git output** when RTK/proxy filtering may alter `git diff` or status output.

## Safe cleanup checklist

For each merged split worktree/branch:

```bash
/usr/bin/git -C /path/to/your/workspace worktree list --porcelain
/usr/bin/git -C <worktree-path> status --short --branch
/usr/bin/git -C /path/to/your/workspace rev-list --left-right --count <branch>...origin/<branch>
/usr/bin/git -C /path/to/your/workspace merge-base --is-ancestor origin/<branch> origin/main
/usr/bin/git -C /path/to/your/workspace ls-remote --heads origin refs/heads/<branch>
```

Proceed only if:

- worktree exists at the expected absolute path;
- worktree is clean;
- branch is `0 ahead / 0 behind` its remote;
- remote branch exists;
- remote branch tip is ancestor/reachable from `origin/main`.

Then remove with exact absolute paths and exact branch refs:

```bash
/usr/bin/git -C /path/to/your/workspace worktree remove /absolute/path/to/worktree
/usr/bin/git -C /path/to/your/workspace push origin --delete <branch-ref>
/usr/bin/git -C /path/to/your/workspace fetch origin --prune
```

Never use `rm -rf`, `git clean`, or broad branch deletion patterns.

## Mainline adoption sequence

Use when the live worktree is clean on a superseded branch and `origin/main` has the finalized merge stack.

```bash
cd /path/to/your/workspace

# Pre-flight
/usr/bin/git fetch origin --prune
test -z "$(/usr/bin/git status --porcelain)"
test "$(/usr/bin/git rev-parse origin/main)" = "<expected-origin-main-sha>"
test "$(/usr/bin/git rev-parse origin/main^{tree})" = "<expected-tree-sha>"
test "$(/usr/bin/git rev-list --left-right --count main...origin/main | awk '{print $1}')" = "0"

# Local rollback anchor
/usr/bin/git tag -a pre-main-adoption-YYYYMMDD <old-branch-sha> \
  -m "<old branch> tip before main adoption"

# Move local main ref first, then switch once
/usr/bin/git branch --force main origin/main
/usr/bin/git switch main

# Validate
test "$(/usr/bin/git rev-parse HEAD)" = "<expected-origin-main-sha>"
test "$(/usr/bin/git rev-parse HEAD^{tree})" = "<expected-tree-sha>"
test -z "$(/usr/bin/git status --porcelain)"
test "$(/usr/bin/git branch --show-current)" = "main"
```

Rollback while the old branch remains:

```bash
cd /path/to/your/workspace && /usr/bin/git switch <old-branch>
```

## Post-adoption smoke

Read-only first:

- `git status --short --branch` and ahead/behind checks;
- gateway process/listener check only, no restart;
- local health endpoints such as `/health` and `/ready`;
- legacy agent absence baseline (ports/paths absent);
- domain smoke (`200`/redirect checks);
- syntax and `--dry-run` for newly landed scripts;
- control/helper repo status and self-tests if the lane touched control-plane helpers;
- cron listing only, no enable/disable unless explicitly approved.

## Final old-branch closeout after smoke

After mainline adoption smoke passes and user approves cleanup, use a narrow final cleanup gate:

1. Re-verify current worktree is `main`, clean, and equal to `origin/main`.
2. Re-verify the old held branch still exists locally and remotely at the expected SHA.
3. Re-verify the rollback tag exists locally.
4. Close any stale pre-adoption PRs that should not be rebased, with a comment saying they are parked/stale and should be recreated from fresh `main` if needed.
5. Push the backup tag before deleting the remote rollback branch.
6. Delete only the old remote branch by exact ref.
7. `git fetch origin --prune` and verify remote plus remote-tracking branch are gone.
8. Keep the local old branch for one more soak window unless user explicitly approves local deletion.
9. Re-smoke health endpoints and legacy agent absence after cleanup.

Example shape:

```bash
cd /path/to/your/workspace
/usr/bin/git push origin refs/tags/pre-main-adoption-YYYYMMDD
/usr/bin/git push origin --delete <old-held-branch>
/usr/bin/git fetch origin --prune
/usr/bin/git ls-remote --heads origin refs/heads/<old-held-branch> # expect empty
/usr/bin/git branch -r --list origin/<old-held-branch>             # expect empty
```

Do not delete the local old branch with `-D` in the same gate unless user explicitly asks for full removal.

## What to park after adoption

- Pushing backup tags: skip while both local and remote old branch still exist; push only before deleting the remote rollback branch.
- Deleting old non-ancestor held branch: wait until smoke/soak passes and user explicitly approves.
- OAuth/app scope tightening: separate browser/security lane, not part of source adoption.
