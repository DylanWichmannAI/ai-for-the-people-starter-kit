# Project watchdog ETA checkpoints

Use when user asks whether he can put his phone away while a long autonomous project loop is running.

## Pattern

1. Inspect the loop's durable state file, lock file, active worker PID, and current stage before answering.
2. Estimate completion from:
   - current stage elapsed time;
   - per-stage timeouts or observed stage durations;
   - cron trigger cadence for subsequent stages;
   - final notification cadence.
3. Give user a practical answer, not a vague plan:
   - "Yes, put the phone away" if the worker/watchdog is active and no user input is needed.
   - Give likely and conservative finish windows in local time.
   - Repeat hard locks/red lines only if relevant to reassure him.
4. If the conservative window is more than ~1 hour away, create a one-shot no-agent checkpoint cron near the conservative ETA.
5. The checkpoint script should print only if useful:
   - stay silent if the main watchdog already delivered PASS/HARD_BLOCK;
   - report PASS if final state is present but not yet delivered;
   - report HARD_BLOCK with stage/last_event/run folder;
   - report still-running with stage/last_event/lock PID.

## Why

the user's ADHD workflow benefits from permission to disengage. A checkpoint cron converts "keep checking your phone" into a bounded promise: coordinator will ping only if the loop finishes, blocks, or overruns the ETA.

## Safety boundaries

- Do not restart gateways/services to speed up a project loop.
- Do not mutate social/deploy/payment/provider/account/DNS state.
- Do not claim real-human or clean-machine proof if the loop only produced AI-agent evidence.
- Do not spam recurring ETA pings; use one checkpoint unless the user asks for tighter updates.

## Minimal checkpoint script shape

```python
#!/usr/bin/env python3
import json
from pathlib import Path

STATE = Path("/absolute/path/to/state.json")
LOCK = Path("/absolute/path/to/.runner.lock")
FINAL = Path("/absolute/path/to/final-report.md")

state = json.loads(STATE.read_text())
status = state.get("status", "UNKNOWN")
stage = state.get("stage", "UNKNOWN")
last_event = state.get("last_event", "")
notified = bool(state.get("notified"))
lock_pid = LOCK.read_text().strip() if LOCK.exists() else "none"

if status in {"PASS", "HARD_BLOCK"} and notified:
    raise SystemExit(0)
if status == "PASS":
    print(f"Loop reached PASS. Final report: {FINAL}")
elif status == "HARD_BLOCK":
    print(f"Loop hit HARD_BLOCK. Stage: {stage}\nLast event: {last_event}")
else:
    print(f"Loop still running. Stage: {stage}\nLast event: {last_event}\nLock PID: {lock_pid}")
```
