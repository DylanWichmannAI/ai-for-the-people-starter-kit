# Cron chain context handoff pattern — 2026-06-11

## Trigger
user objected that chained Hermes cron jobs were "occurring in isolation" instead of receiving and passing results between each phase.

## Durable lesson
For bounded one-shot workday chains, every downstream job must explicitly inherit prior outputs and its prompt must state how to use them. Scheduling a set of jobs at different times is not enough.

## Correct pattern
1. Name phases with stable user-facing labels; preserve the user's round semantics if he names them.
2. Give each downstream job `context_from` pointing at all required upstream job IDs.
3. In each downstream prompt, include a "CHAIN CONTEXT CONTRACT":
   - list the upstream job IDs expected in injected context;
   - say which upstream output is authoritative for which gate;
   - say that missing/incomplete/still-running/failed/API-limited upstream output forces HOLD, not guessing;
   - say current deterministic checks override stale prior evidence.
4. After creating or relabeling jobs, verify the scheduler registry shows the expected `context_from` array and prompt wording.
5. If a job is manually triggered or rescheduled, re-check that downstream `context_from` still points at the actual executed job ID.
6. Report chain position as: `completed → running → queued`, with IDs, next run times, and whether each queued job has inherited context configured.

## HOLD conditions
- Upstream output file missing after expected completion.
- Upstream job still running when closeout starts.
- Upstream status failed, usage-limited, or API-limited.
- Downstream prompt references old round names that obscure the actual chain position.
- Final closeout lacks an explicit YES/HOLD output contract.

## Good closeout wording
Start final closeout with exactly one of:
- `YES — 100% LOCAL READY for client installs / first-client use`
- `NO — LOCAL HOLD`

Then include bullets for chain inputs consumed, final gates, blockers, files changed, and red-line confirmation.
