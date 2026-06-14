# Self-healing cron chain reference

Captured from the 2026-05-08 coordinator morning cron repair session.

## Core lesson

Report-only analysis crons are an orchestration failure for user. Any cron that analyzes system state must feed a downstream action surface that either:

- applies an allowlisted safe fix;
- suppresses a verified false positive at the source;
- routes an exact owner prompt for gated work;
- records a red-line blocker with proof.

A vague recommendation is not a self-healing action.

## Proven shape

1. Upstream analysis crons write normal Hermes cron output.
2. A no-agent signal extractor cron reads only Hermes cron output markdown and writes compact state:
   - `/path/to/your/workspace
   - `/path/to/your/workspace
3. A downstream action router cron consumes the extractor via `context_from` and/or reads `latest_signals.json`.
4. The router updates the state ledger with one of:
   - `SAFE_FIX_APPLIED`
   - `FALSE_POSITIVE_SUPPRESSED`
   - `ROUTED_TO_OWNER`
   - `BLOCKED_BY_RED_LINE`
5. If no non-green finding produces one of those outcomes, the chain is incomplete.

## Safety gates

The action router may read policy/state/latest signal files and Hermes cron metadata. It may update Hermes-owned self-healing state/report files. It may patch Hermes-owned scripts or skills only for verified false positives, stale doctrine, or reporting/extractor bugs.

It must not:

- restart Hermes/agent gateway/legacy agent gateways or services;
- run `launchctl unload/load/bootstrap/bootout/kickstart`;
- read `.env`, auth DBs, cookies, browser profiles, token files, private keys, session DBs, or credential-bearing logs;
- mutate GitHub/DNS/Cloudflare/email/social/account/provider settings;
- reactivate legacy agent;
- write `.agent gateway` runtime/source/config from coordinator;
- commit, push, merge, close PRs, delete branches, or change repo visibility;
- recursively create new crons from inside a scheduled fixer.

## Verification pattern

- Use `hermes cron list --all` or the cronjob tool to verify live scheduler state.
- When reading `/path/to/your/workspace directly, use key `id`, not `job_id`. Tool/list output may show `job_id`, but raw persisted metadata uses `id`.
- Verify both jobs exist, are enabled, and are scheduled:
  - signal extractor: `deliver: local`, no-agent script, schedule such as `5 * * * *`;
  - action router: `deliver: origin`, schedule after extractor, `context_from` includes the signal extractor id.
- Verify no-agent extractor actually produced scheduler output under `/path/to/your/workspace>/`; do not rely only on create/run success.
- Keep extractor stdout compact, preferably under ~7.8 KB, to reduce risk of context truncation in downstream `context_from`.
- For watchdog-style no-agent jobs, a silent/empty output can be healthy and should be classified as `SILENT`, not `UNKNOWN`.

## Pitfalls from the session

- `cronjob run` can return success before `last_run_at`/output is visible; re-check after the scheduler writes output. Agentic cron runs may take several minutes: watch the session file under `/path/to/your/workspace>_*.json` for progress, then re-check `jobs.json` and `/cron/output/<job-id>/` after the final assistant message appears.
- During an active cron run, session JSON may contain many empty assistant messages between tool calls; do not treat that as failure. Look for a non-empty final assistant message and then verify `last_status: ok` plus output file creation.
- One-shot/other due jobs can remain pending while a long manual router run occupies scheduler attention; verify them after scheduler release before routing manual reruns.
- False positives should be fixed at the source script or stale skill doctrine, not hidden in the final report.
- Classifiers should prefer explicit `STATUS:` lines and avoid matching validation text like `BLOCKED-PROFILE-AUTH: not triggered` as an actual blocker.
- Profile-local Hermes cron counts can report `0`; verify default/root scheduler count before presenting global cron inventory.
- Keep `context_from` payload well below the ceiling, not barely below it. A payload at ~7772 bytes under a 7800-byte target is fragile once another upstream report lands; compact JSON around ~6.5 KB is safer.
- If tool limits interrupt final verification, state the exact unverified check plainly instead of implying completion.
