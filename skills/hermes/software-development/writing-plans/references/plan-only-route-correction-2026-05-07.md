# Plan-only route correction — 2026-05-07

## Trigger

user supplied a Claude Code/coordinator correction and explicitly said: do not execute anything; return revised plan only.

## Lesson

When a reviewer identifies a commit-strategy blocker, do not continue the active execution lane or ask user implementation questions. Produce the revised plan only, incorporating the correction exactly.

## Concrete pattern

A generated audit/report artifact was correctly classified as:

- generated runtime artifact promoted to source-safe audit trail
- no secrets
- no `EXTERNAL-REPOS`
- not ignore-worthy

But the proposed action was wrong because `origin/main` had zero tracked files under the relevant report directory. Sibling reports existed only on the held PR feature branch. A standalone branch from `origin/main` containing only the new report would create an orphan report PR before the interop bridge/report policy landed.

Correct revised verdict:

- `HOLD / ROUTE TO PR-E`
- do not add to held PR #5
- do not ignore
- do not create standalone PR off `main`
- preserve locally for the future PR-E split
- include it with the full interop/export/import/report-policy lane when PR-E is split

Temporary local hygiene options:

1. Leave the file untracked and explicitly classify it as known-safe dirty state.
2. Or use a reversible named stash containing only that file before starting split branches.

## Reusable pitfall

Do not infer “standalone source PR” from sibling files unless those siblings are tracked on the intended base branch. In held-PR decomposition, branch ancestry matters as much as artifact safety.
