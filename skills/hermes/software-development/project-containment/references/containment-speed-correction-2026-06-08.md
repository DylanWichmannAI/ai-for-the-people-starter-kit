# Containment speed correction — 2026-06-08

## Trigger

user pushed back hard that containment, governance, review, and approval gates were making single-repo/tool implementation slower than if he installed the repo himself.

## Durable lesson

Containment is supposed to make implementation safer and faster, not become a reason to delay. For repo/tool tasks, the contained lane should be the place where coordinator moves quickly:

1. Create or reuse the contained folder.
2. Do the routine safe steps autonomously.
3. Self-assess each step against hard boundaries.
4. Keep going until there is working proof or a true hard blocker.
5. Report concise proof, not running commentary.

## What counts as routine safe contained work

- local clone/update;
- contained copy/worktree creation;
- dependency install inside the contained environment;
- local/loopback run;
- tests and smoke checks;
- repo-local patches;
- deleting/sanitizing suspicious fixture/doc/example files from contained copies;
- writing evidence/closeout/proposed diffs.

## What still requires stopping

- destructive actions;
- public deploy/push/post;
- payment/provider/account mutation;
- credential exposure or unresolved secret uncertainty;
- production/live-system mutation;
- Hermes/agent gateway/gateway restart;
- credible complete-system danger.

## Anti-pattern

Do not turn every sanitation step, wrapper check, registry proposal, or local smoke into a separate user approval checkpoint. If the current user command already asks for implementation and the next step stays inside the safe contained lane, do it.
