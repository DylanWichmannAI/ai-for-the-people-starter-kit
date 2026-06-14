# Daily Start / Close Autonomy Loop — 2026-05-11

## Trigger

user asked coordinator to make each day self-contained:

- 09:00 morning brief with every valuable thing to complete that day.
- 19:30 evening closeout that closes open tasks, sets tomorrow, and defines overnight work.
- Overnight autonomous work completed before the next 09:00 brief.

## Safe architecture used

Use a **stable recurring cron loop plus local state files**, not recursive/dynamic cron creation.

Project boundary used:

- Active: `/path/to/your/workspace
- Desktop view: `/path/to/your/workspace

State surface:

- `STATE/DAILY-OPS/TODAY.md`
- `STATE/DAILY-OPS/TOMORROW.md`
- `STATE/DAILY-OPS/OVERNIGHT-QUEUE.md`
- `STATE/DAILY-OPS/MORNING-PREP-CACHE.md`
- `STATE/DAILY-OPS/NIGHT-WORK-LOG.md`

Docs seeded:

- `RUNBOOKS/DAILY-START-CLOSE-AUTONOMY-RUNBOOK.md`
- `AGENT-SPECS/coordinator-DAILY-OPERATING-LOOP.md`
- `REPORTS/DAILY-START-CLOSE-SETUP-2026-05-11.md`

## Cron shape

Four-job pattern:

1. `coordinator-daystart-prep-local`
   - `45 8 * * *`
   - local delivery
   - prepares cache before the morning Telegram brief.

2. `coordinator-daystart-gameplan`
   - `0 9 * * *`
   - origin delivery
   - sends user the morning game plan.

3. `coordinator-dayclose-closeout`
   - `30 19 * * *`
   - origin delivery
   - closes day, seeds tomorrow, writes the overnight queue.

4. `coordinator-overnight-work-slices`
   - `20 23,1,5 * * *`
   - local delivery
   - bounded safe overnight slices.

All new jobs used only:

- `file`
- `terminal`
- `session_search`

Do **not** include `cronjob` in these jobs. Cron-run sessions must not create/update/pause/remove crons.

## Red lines encoded in every prompt

- No gateway/service restarts.
- No `launchctl load/unload/bootstrap/bootout/kickstart`.
- No `.env`, tokens, cookies, browser profiles, private keys, auth DBs, or raw secret stores.
- No GitHub/DNS/Cloudflare/provider/payment/account/OAuth mutation.
- No public sends/posts.
- No destructive cleanup/deletes.
- No OS updates, Homebrew upgrades, Hermes updates, package installs, or restarts from overnight jobs.
- Writes only under the contained project path.

## Morning output format

```markdown
## Morning Game Plan — YYYY-MM-DD
- overnight result:
- top 3:
  1.
  2.
  3.
- today list:
- approval gates:
- blocked / parked:
- first move:
```

## Evening output format

```markdown
## Evening Closeout — YYYY-MM-DD
- completed:
- still open:
- tomorrow seed:
- overnight queue:
- owner gates:
- risk notes:
```

## Implementation notes / pitfalls

- Check existing cron cluster before scheduling. On 2026-05-11 the system already had hourly self-healing at `:05`/`:10`, GitHub hygiene at `09:15`, and interop jobs near `:36`; 08:45 prep kept the 09:00 brief light.
- Prefer `local` delivery for prep/overnight jobs and `origin` delivery only for user-facing 09:00/19:30 messages.
- If a schedule uses comma-separated hours (`20 23,1,5 * * *`), verify Hermes accepts it by checking `next_run_at` after creation.
- Verify after creation with `cronjob list` and raw jobs data: job count, unique IDs, schedules, delivery mode, workdir, next-run times, and no `cronjob` toolset.
- Burn in 3–7 days read-only/draft-only before adding any write authority outside the contained project.

## Verification performed in session

- Created 4 jobs; cron list showed existing 9 + new 4 = 13 enabled jobs.
- Verified next-run times in SAST.
- Verified no new daily job had `cronjob` toolset.
- Verified all new jobs used the contained workdir.
- Seeded active and Desktop copies and compared SHA equality.
- Ran a secret-shape scan over newly seeded files.
