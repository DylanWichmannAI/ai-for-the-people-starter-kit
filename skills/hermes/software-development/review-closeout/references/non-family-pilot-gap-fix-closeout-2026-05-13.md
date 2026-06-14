# Non-family pilot Gap Fix Closeout — 2026-05-13

## Trigger

user asked to zoom out, identify anything not 100%, then said to fix everything except the family pilot pilot he would run tomorrow.

## Reusable pattern

When user gives broad permission to fix outstanding items but excludes a human/owner gate:

1. Convert the zoom-out findings into a bounded task board.
2. Fix only source-safe/local-safe items.
3. Keep excluded owner gates explicitly open; do not simulate or mark them done.
4. For every fixed item, prove both direct behavior and final repo/deploy state.
5. Commit/push only reviewed source/report evidence, exact-staged by path.
6. End with a compact remaining-gate report.

## Specific lessons

### Interop/reporting cron hygiene

A recurring delta cron should not dirty a tracked control repo every run. Split runtime artifacts from closeout reports:

- recurring delta: runtime bus/state only;
- daily/bootstrap/closeout: tracked report is allowed;
- prove with a live delta and `git status --short --branch`.

### Slow scheduled profile fallback

If a scheduled profile-agent body times out under the Hermes cron cap, replace the scheduled path with a deterministic read-only collector first. Keep the collector small and fast, write compact JSON evidence, and optionally let a bounded profile-agent summarize later.

GitHub hygiene example:

- direct smoke completed in about 6 seconds;
- scheduler output showed `Mode: no_agent (script)` and `STATUS: green`;
- verified private/public counts and critical repo visibility;
- no GitHub writes, token/auth-file reads, visibility changes, or workflow triggers.

### Public/buyer wording cleanup

For buyer/public surfaces, scan for internal stack names and local path leakage separately from credential leakage:

- public/internal stack name scan: `agent gateway|sandbox agent|legacy agent|coordinator|SOUL.md|.agent gateway`;
- local path scan for transfer artifacts: `/path/to/your/workspace
- replace internal stack mentions with generic buyer-safe phrases like “legacy internal tools”.

### Folder-form validation before paid ZIP freeze

When family pilot pilot or buyer validation is still folder-form, regenerate validation using relative paths only and prove:

- no ZIP inside the transfer folder;
- no high-confidence secret hits;
- no internal-name/local-path hits;
- explicit status that family pilot/buyer pilot is not run yet.

Use a high-confidence secret scanner for real credential values, not warning examples. Safety docs may intentionally mention strings like `sk-`, `ghp_`, or `BEGIN PRIVATE KEY`; do not count those as secrets unless a real long token/key block appears.

### Health endpoint classification

Before escalating an endpoint like `/health -> 404`, inspect the app contract. If `/`, `/docs`, or `/openapi.json` are healthy and the app simply does not define `/health`, patch the monitoring prompt/docs to treat that route as expected.

## Verification bundle

Minimum final evidence:

- cron invariant: all recurring jobs `no_agent=true`, no prompts/skills, script present;
- direct smoke + scheduler smoke for any changed cron body;
- syntax checks for changed Python/shell;
- `git diff --check` in changed repos;
- gitleaks/secret scans with no raw values printed;
- website live route checks after push/deploy if website changed;
- final repo statuses, with unrelated untracked dirs named explicitly;
- remaining owner gates named as gates, not coordinator leftovers.

## Red lines preserved

No gateway restart, no provider/payment/DNS/account mutation, no raw secret printing, no family pilot pilot execution, no paid ZIP freeze, no old ZIP deletion unless explicitly approved.
