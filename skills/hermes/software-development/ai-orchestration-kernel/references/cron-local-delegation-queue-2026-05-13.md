# Cron Local Reports + Delegation Queue — 2026-05-13

## Session signal

user corrected the cron architecture after recurring cron notifications appeared in the active Telegram work chat:

> Cron notifications should not come in here. There needs to be a folder where all crons save `.md` files, and the agent that needs to fix issues from the reports knows where to find the documents. Chat can stay clean with no distracting cron noise.

This is a durable workflow and UX correction, not just a one-off config change.

## Correct architecture

```text
Hermes cron jobs
-> deliver: local
-> raw Markdown under ~/.hermes/cron/output/<job-id>/*.md
-> extractor writes ~/.hermes/cron/reports/INDEX.md + latest_signals.json
-> router writes ~/.hermes/cron/delegation/OPEN.md + latest_queue.json + active/*.md cards
-> fixer agents start from the queue/cards, not Telegram
```

Default recurring cron delivery for the user's coordinator/Hermes stack is `local`. Use `origin`/Telegram only for an explicitly requested user-facing alert lane.

## Canonical live paths

```text
jobs file:          /path/to/your/workspace
raw output root:    /path/to/your/workspace
report inbox:       /path/to/your/workspace
report index:       /path/to/your/workspace
compact signals:    /path/to/your/workspace
router report:      /path/to/your/workspace
delegation queue:   /path/to/your/workspace
delegation JSON:    /path/to/your/workspace
active cards:       /path/to/your/workspace
```

## Fixer-agent protocol

1. Open `/path/to/your/workspace
2. Open `/path/to/your/workspace if machine-readable routing is needed.
3. Open `/path/to/your/workspace
4. Open the exact `latest_output` path listed in the active card.
5. Fix only local/report/control-plane issues unless the card clearly marks an owner-gated action.
6. Close with evidence: files changed, validation, remaining risk, whether the card can close.

## Implementation pattern

- Audit current cron delivery via live cron tool and `/path/to/your/workspace
- Flip recurring jobs with noisy chat delivery to `deliver: local`.
- Keep `no_agent=true` for scheduled jobs; cron triggers scripts, scripts/profile bodies do work.
- Make the extractor discover live jobs from `jobs.json`; avoid hardcoded partial job lists.
- Suppress self-referential false positives from the extractor/router jobs themselves.
- Make the router write local queue/card files every run.
- Directly smoke scripts, then verify a scheduler-triggered output file.
- Back up runtime script changes into the private control repo and commit evidence reports.

## Verification snapshot from session

```text
active cron jobs: 13
delivery values: local only
origin/chat delivery jobs: 0
report index exists: true
delegation queue exists: true
active card count after initial router: 5
cost-monitor timeout card after deterministic fix: removed
control repo commit for queue: edfdaf0
control repo commit for cost collector: 54b6107
```

## Pitfalls

- Chat delivery is not harmless noise for user; it interrupts focus and should be treated as a system design bug.
- A report index alone is not enough. The system also needs a delegation queue/cards so a fixer agent knows what to open and what authority it has.
- Router reports can recursively look like new red/HOLD signals if the extractor naively scans words like `RED` in the router's red-line section. Suppress downstream router self-reports unless the upstream signal itself is bad.
- Extractor JSON output can classify as `UNKNOWN` if it has no human `STATUS:` line. Suppress valid extractor self-output and treat `latest_signals.json` as authoritative.
- If a monitor card points to an LLM profile timeout, fix the body by using a deterministic read-only collector first, not by raising timeout and continuing noisy failures.

## Red lines preserved

- No gateway/service restarts.
- No launchctl/native scheduler mutation.
- No GitHub/DNS/provider/payment/account mutation.
- No secret/auth/cookie/browser-profile/raw-log reads.
- No destructive cleanup.
- No public send/post/deploy.
- Do not restore `deliver: origin` unless user explicitly asks for a notification lane.
