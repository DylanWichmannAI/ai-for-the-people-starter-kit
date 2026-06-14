# Cron inventory reconstruction for website/product lanes

Use when user asks where a previous cron list went, asks to recreate website/product crons, or the live scheduler list looks smaller than expected.

## Lesson

Hermes `cron list` shows the current scheduler registry, not the full history of one-shot chains. Bounded website/product launch work often used one-shot jobs; after they complete/fail, only outputs may remain. Treat missing jobs as an inventory problem first, not as permission to recreate from memory.

## Reconstruction pattern

1. List live jobs first.
   - Separate active, paused, and stale one-shots.
   - Identify recurring watchdogs versus one-shot resume helpers.

2. Inspect scheduler registry if available.
   - `~/.hermes/cron/jobs.json` is the live registry source of truth.
   - Record job id, name, schedule, script, repeat/completed, enabled/state, delivery, and context_from.

3. Search cron output history for old chain members.
   - Look under `~/.hermes/cron/output/<job_id>/*.md` for `# Cron Job: ...` headers.
   - For each historical job, capture name, old id, run time, schedule, status, and output path.
   - Distinguish top-level job headers from embedded upstream context inside another job's prompt/output.

4. Search session history if needed.
   - Use exact phrases from old job names (`this public AI library prelaunch`, `restart R1`, `build-test loop`, repo path) to recover prompts and chain contracts.

5. Report before recreating.
   - user explicitly prefers "list them here first" for missing cron sets.
   - Do not recreate a long chain until the live/historical split is clear.

## Report shape

- `Currently live website/product crons`
  - id, name, active/paused/stale, schedule, script, purpose, next run
- `Historical one-shot chain found in outputs`
  - old id, name, status, purpose, output path
- `Recommended setup`
  - resume existing recurring watchdogs instead of duplicating them
  - recreate only the bounded one-shot chain needed now
  - skip stale reset/resume helpers unless a fresh provider reset wait is required

## Pitfalls

- Do not treat a vanished one-shot as data loss if its output artifact exists.
- Do not duplicate an existing watchdog; resume/update it when appropriate.
- Do not let old failed scheduler labels alone decide product truth. If recovering a chain, rerun/verifiably inspect current source and evidence, then write a separate closeout that distinguishes scheduler-chain status from product/source readiness.
- Do not revive public/deploy/payment/social/gateway actions in recreated website crons. Keep red lines explicit.
