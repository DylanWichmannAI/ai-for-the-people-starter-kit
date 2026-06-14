# Cron/Profile-Agent Trigger Architecture — 2026-05-13

## Session signal

user corrected the scheduled-agent architecture:

> Cron jobs should not be coordinator/the scheduler doing the work. Agents created for the lane should execute scheduled work, report back, and coordinator/user decide what action is actually taken.

This is a durable doctrine correction for all user scheduled work.

## Correct architecture

```text
cron trigger
-> no_agent local script
-> standalone profile-agent or deterministic body
-> report/evidence
-> coordinator/user decision layer
```

Cron is only a trigger. It should not be a free-standing scheduler prompt pretending to be coordinator.

## Required shape

For LLM-backed scheduled work:

```bash
hermes --profile <profile> chat \
  --source coordinator-cron-worker:<lane> \
  -Q \
  -t <narrow_toolsets> \
  -q "$(<prompt_file)"
```

Wrap that in a `no_agent=true` cron script. Keep prompt files separate and auditable under a scripts/prompts directory.

For deterministic work, the script itself can be the body and should still run under `no_agent=true`.

## Deterministic collector fallback

If a scheduled profile-agent body times out, do not keep increasing cron timeouts by default. Prefer a deterministic collector-first design:

```text
no_agent cron -> fast read-only collector -> compact JSON/Markdown evidence -> optional bounded profile synthesis
```

Collector rules:

- read-only commands only;
- no token/auth-file reads;
- no provider/account mutation;
- no workflow/deploy/restart triggers;
- write evidence under runtime/output paths, not tracked reports on every run;
- finish comfortably under the cron cap, ideally under 30 seconds;
- smoke both directly and through the scheduler output file.

GitHub hygiene example from 2026-05-13: a full `coordinatorgithub` profile timed out at 90s, so the cron body was replaced with a `gh` read-only collector. It completed in about 6 seconds, reported `STATUS: green`, verified all critical repos private and public repo count `0`, and preserved red lines: no GitHub writes, no visibility changes, no token/auth-file reads, no workflow runs triggered.

Cost/provider monitor example from 2026-05-13: the `coordinatorcost-provider-monitor` profile-agent body timed out after 90s and produced a P0 delegation card. The fix was a deterministic local collector that read only `jobs.json`, the cron delegation queue, and report index paths, then emitted `STATUS: PASS` with chat/origin delivery count, no-agent violations, and owner-gated provider/billing reminder. It was direct-smoked, scheduler-run, then the extractor/router were refreshed; the cost card disappeared from `active/`. This is the preferred pattern for any scheduled profile that only needs local posture facts.

When a timeout fix is part of the local cron-monitoring loop, refresh both sides after the scheduler run: run the extractor, run the router, and verify the queue/card count changed. See `coordinator-orchestration-kernel` reference `references/cron-local-delegation-queue-2026-05-13.md` for the queue/card paths.

## Runtime report hygiene

Recurring delta jobs should not dirty tracked repos. Keep runtime bus/state in runtime folders; reserve tracked `REPORTS/` files for daily/bootstrap/closeout reports. Prove this with a live delta plus clean `git status --short --branch`.

## Endpoint contract classification

Before escalating `/health -> 404`, inspect the service contract. If `/`, `/docs`, or `/openapi.json` are healthy and the app simply lacks `/health`, document the expected endpoint in the health prompt rather than escalating repeated false alerts.

## Prompt contract for scheduled profile-agent bodies

Every scheduled prompt should explicitly say:

```text
Cron is only the trigger.
You are the agent body.
coordinator/user are the decision layer after your report.
Scope: <paths/domains/repos/connectors>.
Produce: status, evidence, blockers, recommended owner/action.
Do not mutate files outside scope, restart services, send externally except scheduled delivery, change crons, or reveal secrets.
```

## Timeout-safe runner pattern

Hermes cron script mode can hard-timeout. If a profile-agent run may approach the scheduler cap, use a runner that:

1. launches `hermes --profile ... chat`,
2. enforces a shorter internal timeout,
3. redacts secret-shaped output,
4. returns exit `0` with `STATUS: ESCALATE` when the profile body times out or exits non-zero.

This prevents the cron scheduler from being the decision layer and avoids noisy `script failed` states when the correct outcome is a reportable blocker.

Example expected timeout report:

```text
STATUS: ESCALATE
Issue: profile-agent `<profile>` timed out after 90s
Source: coordinator-cron-worker:<lane>
Partial output tail:
[redacted tail or none]
Mutation: none by wrapper
```

## Verification checklist

- `hermes cron list` / cron tool shows every scheduled profile lane has `no_agent: true`.
- No recurring job has scheduler prompt text or loaded skills.
- Wrapper scripts pass `bash -n`; Python runners pass `py_compile`.
- At least one converted job is smoke-tested through the scheduler, not just direct shell.
- Output file shows `Mode: no_agent (script)` and either `[SILENT]` or a structured report.
- Wrapper assets are backed up in the private control repo or equivalent recoverable source.

## Pitfalls found

- A direct shell smoke test can pass while the cron scheduler still fails because scheduler script timeout is shorter than manual terminal timeout.
- `cronjob run` may schedule the next tick rather than synchronously running to completion; verify with the output file and `last_status`.
- Do not use `cronjob` tool access inside scheduled workers unless the explicit mission is scheduler management; otherwise agents can recursively mutate the scheduler.
- If the scheduled worker is a profile-agent, profile-local auth/model state can block it even when the default Hermes profile works. Report this as a profile blocker; do not copy tokens.

## user red lines

No scheduled lane may autonomously:

- restart Hermes/agent gateway/gateways,
- mutate DNS/provider/payment/account security,
- read or print raw secrets/auth files,
- send public social/email/outreach,
- deploy/push without explicit scoped approval,
- create native crontab/LaunchAgent jobs as a workaround.
