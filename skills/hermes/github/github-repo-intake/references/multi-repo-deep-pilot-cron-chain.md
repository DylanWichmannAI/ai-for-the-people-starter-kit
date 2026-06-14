# Multi-repo deep pilot cron chain

Use when user asks coordinator/Hermes to evaluate a batch of repos over 1-2 days, "call all resources", "use the team", or "come back only when complete".

## Pattern

1. Create a Desktop workpack first:
   - `/path/to/your/workspace>-<topic>-deep-pilot/`
   - `README.md` with mission, repo list, preflight facts, PASS/HOLD/REJECT definitions, red lines, lane routing, final report contract.
   - `JOBS.md` with job IDs, schedules, delivery target, context links, and expected reports.
   - `prompts/` with one self-contained prompt per lane and final synthesis.

2. Run prerequisite preflight before scheduling:
   - current timestamp/timezone;
   - repo paths present/missing;
   - disk free;
   - required commands present/missing;
   - running overlap systems (LightRAG, Odysseus, Graphify, gateways) without mutating them.

3. Split into bounded lanes:
   - lane jobs deliver `local` only;
   - final synthesis delivers to `origin` only;
   - reviewer/gap-fill jobs use `context_from` previous lane job IDs;
   - no job gets the `cronjob` toolset, so recursive scheduling is blocked.

4. Use minimum toolsets:
   - lane jobs: usually `terminal`, `file`, and optionally `delegation`;
   - review/final jobs: usually `terminal`, `file` only.

5. Red-line every prompt:
   - no gateway/Hermes/agent gateway restarts;
   - no LaunchAgent/crontab/native scheduler changes;
   - no global installs or MCP/provider/live config wiring;
   - no public/LAN/Cloudflare exposure;
   - no provider/account/social/email/DNS/payment mutations;
   - no secret reads/prints/copies;
   - synthetic fixtures only;
   - writes only under workpack or repo-local disposable dependency dirs.

6. Verification before going quiet:
   - list cron jobs and verify all expected one-shots are scheduled;
   - verify only final job has `deliver=origin`;
   - verify lane/review jobs are `deliver=local`;
   - verify no created job has `cronjob` in `enabled_toolsets`;
   - run high-confidence secret-shape scan plus `gitleaks detect --no-git --source <workpack> --redact` on the workpack;
   - report only setup completion, not premature repo verdicts.

## Failure handling

If live subagents time out while planning, do not stall. Convert the partially learned structure into written lane prompts, schedule autonomous one-shot jobs, and verify the schedule. The durable workpack + cron chain becomes the handoff.

## Final synthesis contract

The final job should write a full Markdown report and then send user a terse Telegram closeout with:

- verdict;
- what can be used now;
- what cannot be used;
- next 3 pilots;
- blockers;
- `MEDIA:<absolute path to final report>`.

Do not deliver lane noise unless there is a safety blocker that needs user before continuing.
