# Project Watchdog Silent-Pulse Triage

Use when user asks whether a long-running product/website/project watchdog is working.

## Pattern

Some Hermes project watchdogs are `no_agent` cron jobs that intentionally stay silent between final states. A healthy run may show:

- cron job enabled and scheduled;
- last run status `ok`;
- output file says `silent (empty output)`;
- no active Hermes-tracked background process;
- no current worker process;
- no lock file between pulses;
- durable state still `ACTIVE` with a next stage;
- orchestrator/worker log shows recent stage completion.

Silence is not failure by itself. These jobs usually print only on final `PASS` or `HARD_BLOCK`.

## Verification order

1. Check cron job status:
   - enabled/state scheduled;
   - last_run_at recent;
   - last_status ok;
   - next_run_at plausible.
2. Check durable state file:
   - status (`ACTIVE`, `PASS`, `HARD_BLOCK`);
   - current stage;
   - last_event;
   - notified flag.
3. Check lock + PID:
   - no lock between pulses is normal;
   - lock with live PID means worker active;
   - stale lock should be handled by the watchdog if script has stale-lock logic.
4. Check orchestrator/worker log tail:
   - recent stage start/done lines;
   - repeated same-stage failures;
   - timeout/auth/model-limit patterns.
5. Separate adjacent services from watchdog health:
   - a local preview port can be down while the product watchdog is healthy;
   - do not report `website down` as `watchdog broken` unless the watchdog is supposed to own that server.
6. Report final truth split:
   - watchdog health;
   - product/readiness verdict;
   - local server/port state if relevant;
   - next scheduled pulse/checkpoint.

## user wording

Good:

```markdown
Watchdog: working.
Cron enabled, last run ok, next run HH:MM. State ACTIVE at stage X. No worker right now; that is normal between pulses. Product verdict remains HOLD/PASS separately.
```

Avoid:

```markdown
No process is running, so watchdog is dead.
```

That confuses pulse-style cron orchestration with a permanently running daemon.
