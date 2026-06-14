# Free-plus-paid site split: tool-cap HOLD pattern — 2026-06-11

## Trigger

A local website pivot implemented a two-door structure:

- free/public lane: **AI for the People** at `/aiforthepeople`;
- paid/studio lane: **DW AI Studio** at `/studio`;
- legacy redirects and alias routes preserved;
- no deploy/payment/provider/public mutation approved.

The session hit the maximum tool-call cap after a final small alias/readability patch. Build had passed after the patch, but final fresh HTTP smoke, independent post-build review, final git status/diff review, and preview-server cleanup recheck had not all completed.

## Durable lesson

Do **not** call the lane PASS when the final post-last-change verification loop is incomplete. Return:

- `LOCAL HOLD — verification interrupted` when source appears good but final checks are unfinished;
- `PUBLIC HOLD` for deploy/payment/provider/DNS/public-message gates unless explicitly approved.

This is especially important when the last change was small and obvious. A small alias/readability patch still invalidates earlier route/browser/reviewer evidence until the relevant checks are rerun.

## Minimum re-entry checklist after tool cap or context cut

1. Re-read the preserved active task list and latest source changes.
2. Kill only verified local preview listeners by checking PID command and cwd first.
3. Re-run `git diff --check` and the project build/typecheck.
4. Start a fresh preview server.
5. Re-smoke canonical and legacy routes, including aliases added after earlier smoke.
6. Re-run browser DOM/mobile overflow checks after the latest styling/copy patch.
7. Re-run copy-risk and secret-shape scans over launch-relevant files, excluding archives/backups or classifying them explicitly as historical.
8. Run independent post-build review over the final diff plus deterministic evidence.
9. Only then report `LOCAL PASS / PUBLIC HOLD`.

## Reporting rule

If tool calls are exhausted before steps 3–8 finish, send a compact closeout with:

- what was implemented;
- what was verified before the interruption;
- which final checks are still missing;
- the exact deploy/payment/provider gates still closed.

Do not soften the verdict to PASS because the work “looked done.”
