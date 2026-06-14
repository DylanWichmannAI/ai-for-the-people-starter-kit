# Hard-deadline readiness pulse

Use when user says the stack must be usable within an hour / by a fixed deadline and wants coordinator to stop drifting.

## Goal

Produce current truth fast, without mutating live systems, then route exact next owner gates.

## Read-only pulse checklist

- Current time/date: `date '+%Y-%m-%d %H:%M:%S %Z (%z)'`
- Host/OS: `hostname`, `uname -a`, `sw_vers`
- Uptime/load: `uptime`
- Disk: `df -h / /path/to/your/workspace
- Memory: `memory_pressure -Q`, `vm_stat` summary
- Top processes: `ps -axo pid,ppid,pcpu,pmem,comm | sort -k3,3nr | head`
- Listeners: `lsof -nP -iTCP -sTCP:LISTEN` filtered to approved/baseline ports
- Hermes: `hermes --version`, `hermes status --all`, `hermes cron list`
- legacy agent decommission baseline: paths absent, ports `3100`/`54329` closed, health unreachable = expected
- agent gateway: process/listeners only; no restart
- Infisical: CLI version and expected secret **names only**; no values
- GitHub: open PR list and draft/do-not-merge labels
- Repos: `git status --short --branch`, index lock presence, no staging

## Classification

Return four buckets:

- **usable now** — working surfaces user can use immediately;
- **can fix safely now** — source/docs/report changes with no restart/merge/push/secret risk;
- **approval-gated** — merge, push, restart, OAuth scope, DNS, cron expansion, destructive cleanup;
- **parked** — non-core lanes such as AI Intel while core stack is below 100%.

## Output shape

```markdown
## Current truth
- ...

## PASS
- ...

## Blockers to 100%
- ...

## Next-hour route
1. Gate: <owner/path/prompt>
2. Gate: <owner/path/prompt>

## Definition of 100% for this hour
- operational usability + verified gates, not unapproved merges/restarts
```

## Pitfalls

- Do not let deadline pressure become permission for restarts, merges, broad crons, or cleanup.
- Do not over-index on old memory when live checks are available.
- If a previous blocker may have been resolved already, verify the current PR/file state before repeating stale guidance.
- Keep the answer short and executable; user is usually in commander mode during this lane.
