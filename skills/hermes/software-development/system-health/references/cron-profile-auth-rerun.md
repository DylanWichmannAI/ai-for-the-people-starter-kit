# Cron profile auth rerun pattern

Use when rerunning the user's six essential crons or interpreting health-pulse failures.

## Durable lesson

A cron can be correctly scheduled and still be operationally blocked because its Hermes profile lacks provider auth. Treat profile-auth state as a first-class cron health dimension, separate from schedule presence and script correctness.

## Triage sequence

1. List/rerun the relevant cron jobs.
2. Classify each result as:
   - `PASS`: explicit OK output or intentionally silent no-agent watchdog output.
   - `BLOCKED_AUTH`: provider auth missing/expired for that cron's profile.
   - `BLOCKED_OWNER`: requires user action, restart, approval, macOS permission, or external login.
   - `FAIL`: script/tool logic failed after prerequisites were present.
3. If multiple planning/eod/health crons fail with the same provider-auth message, group them under one auth block instead of reporting six independent failures.
4. Give user one paste-ready fix command when available, then ask for a rerun trigger after he completes it.
5. After user says reauth is done, verify each affected profile individually with secret-safe status plus a no-tools smoke test before resuming its cron:

   ```bash
   hermes -p <profile> auth status openai-codex
   hermes -p <profile> chat -Q -q 'Return exactly: PROFILE_SMOKE_OK. Do not use tools. Do not include anything else.'
   ```

6. Resume only cron jobs whose owning profile passed both checks. If one profile passes and another is still logged out, resume the passing profile's cron and leave the blocked profile's cron paused.
7. Do not restart gateways, deploy, or mutate social/provider state while resolving cron auth.

## Known profile-auth pattern

When `coordinatorplanner`, `coordinatoreod`, or `coordinatorhealth` cron runs report OpenAI Codex OAuth errors such as missing `access_token`, the likely owner action is:

```bash
/path/to/your/workspace
```

After user runs it, rerun the blocked crons and report only PASS/HOLD/FAIL.

## Reporting shape

Keep it terse:

```markdown
## Result

PASS
- <cron> → <evidence>

BLOCKED
- <cron group> → <shared blocker>

Needed
<single paste-ready command or owner action>
```

## Pitfalls

- Do not equate a scheduled cron with a healthy cron; last-run result matters.
- Do not call an intentionally silent watchdog a failure if silence is the designed success output.
- Scope pause/resume actions narrowly. If user asks to delay website/product work, pause only the website/product watchdog or one-shot jobs; do not pause the six essential system-health/planner/social crons unless he explicitly says system/coordinator crons.
- Do not assume one successful profile reauth fixed all profiles. `coordinatorplanner`, `coordinatorhealth`, and `coordinatoreod` have separate profile-local auth state; verify and resume them independently.
- Keep intentionally paused project/product jobs paused while restoring essential system crons. Reauthing coordinator profiles is not permission to resume this public AI library/product watchdogs.
- When fixing local macOS Bash helpers that use `set -u`, avoid expanding an empty array directly as `"${array[@]}"`; Bash 3.2 can throw `unbound variable`. Guard with a length check before adding optional args.
- Do not preserve one-off session artifacts, PR numbers, or timestamps in the main skill body.
