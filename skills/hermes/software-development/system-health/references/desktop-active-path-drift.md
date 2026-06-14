# Desktop ACTIVE Path Drift Check

## Why this exists

During user OS cleanup, active project folders moved from Desktop root into:

`/path/to/your/workspace

A cron can remain scheduled and appear healthy while its script still points at the old Desktop root path. The health check must verify **last-run status and script path correctness**, not just that the cron exists.

## Pattern to check

Look for hard-coded references to old active project roots in:

- Hermes cron scripts under `/path/to/your/workspace
- Daystart/gameplan prompt files under `/path/to/your/workspace
- Handoff files under `/path/to/your/workspace
- Local project reports that future agents may follow

Common stale shape:

`/path/to/your/workspace

Current contained shape:

`/path/to/your/workspace

## Verification rule

For every essential cron:

1. Confirm it is active.
2. Confirm most recent run status is OK.
3. If failed, inspect the failing script path and resolve moved-folder path drift before treating it as a service problem.
4. After patching a path, run the script manually once and confirm expected output.

## Reporting

Report this as a Yellow operational drift unless it blocks daystart or daily planning for more than one cycle. Do not restart gateways to fix path drift.
