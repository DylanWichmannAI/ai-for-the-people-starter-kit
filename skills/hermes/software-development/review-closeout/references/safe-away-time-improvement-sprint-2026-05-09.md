# Safe Away-Time Improvement Sprint — 2026-05-09

## Trigger

user leaves or is unavailable and asks coordinator to “do whatever is necessary to make the system better.” Treat that as permission for bounded, safe improvement — not blanket authority.

## Boundaries used

Allowed without further approval:

- read-only runtime and scheduler checks;
- local product/docs/ops hardening;
- local-only commits in the relevant repo after exact staging and scans;
- reports and handoff updates;
- background read-only sentinel checks.

Not allowed without explicit approval:

- service restarts;
- launchctl/cron mutations;
- gateway/provider/payment/account changes;
- website pushes/deploys;
- GitHub pushes/PRs unless already approved;
- public email/DM/social sends;
- secret reads or secret printing.

## Reusable pattern

1. Load `coordinator-orchestration-kernel`, `user`, and `coordinator-review-closeout` if relevant.
2. Convert the broad ask into a bounded task list:
   - verify current blockers;
   - run read-only system/product pulse;
   - make local source/docs improvements only;
   - write closeout/handoff.
3. Read current handoff first.
4. Verify named blockers with direct evidence, not memory.
5. If a periodic job is involved, wait through one real cycle when practical.
6. For product repos:
   - exact-stage only;
   - run scans before commits;
   - add narrow `.gitignore` for generated artifacts/logs when status is noisy;
   - commit local checkpoints but do not push.
7. For buyer/product ZIPs:
   - rebuild personalized package;
   - unzip into temp dir;
   - check internal-folder leakage, required files, broken Markdown links, secret-shape patterns, hype claims, line-number contamination, and gitleaks.
8. Write a closeout report plus update durable handoff.

## Evidence from this session

- Verified morning after-action job `be506299394f` output existed.
- Verified self-healing signal stayed below 7800 bytes.
- Waited through 12:05 extractor and 12:10 action-router; both finished ok.
- Hardened v0.2 family pilot pilot and founder sales flow locally.
- Rebuilt family pilot ZIP and validated buyer-only package.
- Added repo hygiene `.gitignore` for generated launch artifacts.
- Preserved curated validation reports.
- Left live services untouched.

## User-preference lesson

user values proactive away-time improvements if coordinator stays inside hard red lines and returns evidence, paths, checksums, blockers, and exact next action. Do not respond with only “I can do X”; do safe work immediately and close the loop.
