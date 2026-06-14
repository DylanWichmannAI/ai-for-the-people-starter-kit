# Same-Day Safe Automation Workpack — 2026-05-13 Pattern

Use this reference when user asks coordinator to keep building on the local machine while he is busy for the rest of the day.

This is a variant of the staged cron work pack where the work is low-blast-radius, local, testable, and already inside a governed control repo. The goal is not just prompt preparation; it is safe local progress with verification and local commits, while preserving hard human gates.

## Trigger language

Examples:

- "make a game plan for today and keep building"
- "link it automate everything for the rest of today"
- "I need to know the work is being done on my local machine while I take on my work day"
- "keep going, I’m working"

## Required first moves

1. Load `coordinator-orchestration-kernel`, `coordinator-project-containment`, and `hermes-agent` before scheduling jobs.
2. Check current time with `/bin/date` or `date`; do not guess.
3. List existing cron jobs first so you do not duplicate monitors or collide with existing daily closeout jobs.
4. Check live repo status for the intended workdir.
5. Create a local day workpack artifact in the relevant control/project repo, usually:
   - `REPORTS/TODAY-GAMEPLAN-YYYY-MM-DD.md`
6. Encode starting state, red lines, job list, context chaining, validation gates, and human gates in that artifact.

## Job design

Use one-shot jobs, not recurring jobs, unless user explicitly approves a recurring monitor.

Recommended same-day chain:

1. Builder — owns the main implementation lane.
2. Reviewer/repair — reads builder output and fixes/validates.
3. Control repo closeout — classifies dirty files and commits safe slices locally.
4. Next safe build slice — either continues repair or prepares an approval packet for the next activation.
5. Workday closeout prep — writes and sends the end-of-day truth packet before the existing closeout.

Set `deliver: origin` for progress briefs user should see.

Set `workdir` to the project repo.

Give only minimal toolsets, usually:

```text
terminal
file
session_search
```

Do **not** give these jobs the `cronjob` toolset. A cron-changing-crons loop is a governance smell unless the job is explicitly a scheduler-maintenance lane approved by user.

## Context chaining

After creating jobs, update downstream jobs with `context_from` so they receive prior outputs:

- reviewer/repair gets builder;
- closeout gets builder + reviewer;
- next safe slice gets builder + reviewer + closeout;
- closeout prep gets all prior today jobs.

Then verify the persisted job store or cron list shows the links. Do not rely only on successful create calls.

## One-writer rule

Once a scheduled builder owns a lane, stop live-editing the same files in the main session unless you cancel/update the job first.

This avoids file conflicts and double-writes. coordinator can still verify scheduler state, write orchestration artifacts, or answer user.

## Job prompt guardrails

Every job prompt should include explicit red lines:

- no secrets, tokens, cookies, private keys, `.env`, browser profiles, auth DBs;
- no raw `hermes status --all` output;
- no service/gateway restarts;
- no `launchctl` unload/load/bootstrap/bootout/kickstart;
- no legacy agent reactivation;
- no GitHub push/settings/PR comments/visibility/branch delete/force push;
- no DNS/email/social/account/payment/provider mutations;
- no package installs/upgrades;
- no cron creation from inside the scheduled job;
- no `git add .`;
- exact-stage only;
- local commits allowed only after validation.

For YouTube/public-source lanes, also forbid cookies, login, browser profile use, and full transcript persistence unless explicitly approved.

## Verification after scheduling

Before telling user the day is automated, verify:

- each job exists;
- each job is enabled;
- `next_run_at` is correct;
- `repeat` is one-shot;
- delivery is correct (`origin` if user expects Telegram updates);
- workdir is correct;
- toolsets do not include `cronjob`;
- context chaining exists for downstream jobs;
- the workpack artifact has balanced Markdown fences;
- strict secret/key scan on the workpack returns zero hits.

If the first job time has already passed and the scheduler has not picked it up, force-run or queue that first job immediately instead of merely reporting that it is scheduled.

## Human gates to preserve

Even in an automated day, keep these as human-gated unless explicitly approved:

- GitHub push;
- recurring cron activation;
- gateway/service restart;
- provider/account/DNS/payment/social/email changes;
- package installs;
- destructive cleanup;
- public posting/sending;
- full credential-backed actions.

## Closeout brief shape

Tell user:

- gameplan file path;
- job schedule and IDs;
- what each job owns;
- what was verified;
- current repo dirty state;
- what is intentionally human-gated;
- exact next action: usually "go work; jobs will report back here."

## Pitfall captured

Scheduling is not proof of work. In the 2026-05-13 run, the first one-shot job had passed its scheduled time but was still pending. The correct move was to check its run state and force-run/queue it immediately so user could trust that work actually started.
