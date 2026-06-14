# Outcome Execution Lock — 2026-05-07

## Trigger

Use when user gives coordinator an outcome and expects execution, not developer-routing questions.

## Core correction

user is the operator/customer. coordinator owns the technical route.

Do not ask user to choose between implementation mechanics such as branch strategy, stash method, PR routing, exact staging, worktree creation, or validation sequence. coordinator must pick the safest route, execute it, verify it, and report results.

Ask user only when the choice changes business intent, money/spend, credential exposure, service restarts, public visibility, data deletion, PR merge, external posting/sending, or another human-owned authority gate.

## Required behavior

1. Translate the requested outcome into a concrete finish line.
2. Gather missing repo/system state with tools instead of asking user.
3. Spawn read-only scouts/reviewers or builder agents when they improve speed or quality.
4. Keep one writer per overlapping repo/file lane.
5. Ship an artifact, fix, PR, report, or verified state change.
6. Run deterministic validation and secret-safe checks.
7. Preserve evidence in the right control/report surface.
8. End with changed, validated, committed/pushed/PR, dirty state, risks, and next action.

## Failure pattern to avoid

- Asking user developer questions he should not need to answer.
- Staying in stabilization/audit mode without a shippable artifact.
- Describing what coordinator would do instead of doing it.
- Treating background agents as proof when their output files are empty/missing.
- Leaving PR/report evidence unpreserved after a successful split.

## GitHub split default

For held broad PRs:

- keep the broad PR held/draft/do-not-merge;
- create clean successor branches from `origin/main`;
- import exact lane files only;
- validate before commit;
- open draft PRs;
- verify exact GitHub file sets;
- record a control closeout after each PR;
- do not merge without user approval.
