# Hermes Cron Profile-Agent Trigger Pattern — user Stack, 2026-05-13

## Why this exists

user corrected a bad scheduler shape: recurring Hermes cron jobs should not run broad coordinator/LLM scheduler prompts as the worker. Cron should trigger an already-scoped body, usually a standalone profile-agent, which reports back for coordinator/user decision.

## Recommended Hermes shape

Use Hermes cron `no_agent=true` script mode for scheduled profile-agent lanes:

```text
Hermes cron job (no_agent=true, script=<wrapper.sh>)
-> wrapper script in ~/.hermes/scripts/
-> hermes --profile <profile> chat --source coordinator-cron-worker:<lane> -Q -t <tools> -q "$(<prompt.txt)"
-> profile-agent report
```

The cron job should have:

```text
prompt: ""
skills: []
enabled_toolsets: []
no_agent: true
script: <wrapper.sh>
```

## Timeout-safe wrapper

Hermes cron script mode can fail if the underlying profile-agent exceeds the scheduler cap. Use a wrapper/runner that gives the profile body a shorter internal timeout and reports timeout as `STATUS: ESCALATE` with exit `0`.

Properties:

- launches `hermes --profile ... chat`,
- captures stdout/stderr,
- redacts secret-shaped strings,
- enforces a wall timeout below the scheduler hard cap,
- converts timeout/non-zero into a report instead of a cron failure,
- preserves `Mutation: none by wrapper`.

## Verification

After conversion:

1. List jobs and confirm every scheduled profile lane has `no_agent=true`.
2. Confirm recurring jobs have empty prompt/skills/toolsets at the scheduler layer.
3. Run `bash -n` for wrapper scripts and `python -m py_compile` for Python runners.
4. Smoke-test one job through the scheduler, not only direct shell.
5. Read the cron output file and verify `Mode: no_agent (script)` plus `[SILENT]` or a structured report.

## Pitfalls observed

- Direct shell success is not enough; scheduler timeout can still fail the job.
- `hermes cron run` / cron tool run can schedule a near-future tick rather than behave like a blocking function call; verify `last_status` and output files.
- Scheduled profile-agent bodies may need profile-local auth/model setup; default-profile auth is not proof.
- Do not grant scheduled workers the `cronjob` tool unless the mission is scheduler management.

## Red lines for user

No scheduled wrapper should restart gateways, mutate LaunchAgents/crontabs, read secrets, mutate DNS/provider/payment/account settings, deploy/push without scoped approval, or send public social/email actions.
