# Product Build/Test Loop After HOLD

Use when a product, manual, offer, or public resource fails readiness and user says the team must build until it passes, not merely review.

## Trigger

- Review found HOLD/P0/P1 blockers.
- user rejects partial social/product readiness.
- Artifact includes free + paid product layers, prompt packs, manuals, runbooks, setup guides, or public launch claims.
- The task may take hours and should not spam user with progress.

## Pattern

1. **Public lock first**
   - Create a project artifact such as `SOCIAL-MEDIA-HOLD-LOCK.md`.
   - State forbidden actions: social post/send, paid push, deploy/push, provider/account/payment/DNS mutation, credential movement/printing, gateway/Hermes/agent gateway restart, destructive cleanup.
   - State reporting rule: return only on final PASS or hard-block.

2. **Mission packet**
   - Save a self-contained packet with: goal, source paths, reports, red lines, product layers, gate standard, and stop condition.
   - Include exact distinction between AI-agent synthetic gates and real external human/clean-machine gates.

3. **Chained team loop**
   - Codex builds local files.
   - Claude reviews strategy/ethics/overclaiming.
   - Codex fixes Claude blockers.
   - Goose tests local ops/repeatability/novice scenarios.
   - Codex fixes Goose blockers.
   - agent gateway reviews blindspots/user-facing friction/no-deliver boundaries.
   - Codex fixes agent gateway blockers.
   - Final Codex collective review receives all prior reports.
   - coordinator deterministic QA verifies reports, manifest, depth, required markers, secret scan, risky-claim scan, and final layer split.

4. **Silent scheduled execution**
   - For long jobs, write a stateful runner script under the allowed scheduler scripts directory.
   - Store state in the project run folder.
   - Use a lock file so cron ticks do not overlap.
   - Print nothing while active; print only final PASS or hard-block.
   - Add one kickoff job and one recurring watchdog job.

5. **Truth split**
   - `AI-agent independent + chained local gate: PASS/HOLD`.
   - `External real-human/clean-machine public-social gate: PASS/HOLD`.
   - `Commit/push/deploy/payment/provider/social/gateway restart: owner-gated`.

## Pitfalls

- Do not call a product ready because reviewers agreed it is coherent.
- Do not treat synthetic AI tests as real novice/clean-machine proof.
- Do not make every agent only review; the best-fit builders must patch safe local artifacts.
- Do not report mid-loop unless blocked by a real red line.
- Do not allow final PASS if a later reviewer did not receive inherited context from earlier outputs.
