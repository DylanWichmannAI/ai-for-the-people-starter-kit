# Context compaction + tool-cap closeout lesson — 2026-05-10

## Trigger

A long this public AI library v0.2 website local-staging session was compacted after the work was effectively complete. The compaction preserved an active task item as `review-closeout` still `in_progress`, while the closeout report, KB update, handoff update, validation, and final website status had already been created/verified. A later system/user message also stated the maximum tool-calling iterations had been reached and required a final response without more tools.

## Lesson

After compaction, treat preserved active task lists as state hints, not proof of unfinished work. Cross-check against the compacted evidence and, when tools are available, verify the closeout artifacts/status before marking or claiming completion. If tool calls are no longer allowed, do not invent fresh verification; summarize only the compacted/provided evidence and clearly keep gate boundaries intact.

## Durable procedure

1. Read the latest user message after the compaction first. Do not resume old pending asks if the latest message asks for something else.
2. If a preserved todo says `in_progress` but the evidence says the work completed, verify with tools when allowed:
   - closeout report exists/readable;
   - handoff/KB anchors exist;
   - repo/server/provider state still matches the report;
   - no forbidden gates were crossed.
3. If tools are capped/forbidden, produce a bounded closeout from provided evidence only. Use wording like `based on the preserved handoff/context` when needed.
4. Never convert local-only approval into commit/push/deploy/payment/social permission after compaction.
5. Include exact next owner gates, especially when a dirty working tree is intentionally left for review.

## Output shape under tool cap

- Done: what was completed from preserved evidence.
- Evidence: key validations and artifact paths already recorded.
- Not done / gates not crossed: push, deploy, payment, send/post, runtime setup.
- Next safe action: owner review or explicit next gate.

Keep it short. No new claims requiring live verification.
