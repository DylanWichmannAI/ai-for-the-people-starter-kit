# Cutoff Recovery + Land-the-Plane Pattern — 2026-05-12

## Trigger

Use this when user asks to recover after a credits/context cutoff, says variants of:

- “go back to where we were yesterday before the credits cutoff”
- “update everything” after a prior advisory/report
- provides a compacted active task list with recovery/pulse/delegate/synthesize/report steps

This is a recovery/closeout pattern, not blanket approval for live mutation.

## What worked

1. Treat compaction summaries as background, then re-verify volatile state directly.
2. Rebuild the active board in order:
   - recover transcript/context;
   - run read-only pulse;
   - delegate read-only scouts;
   - synthesize done/missed/blockers/today-actions/approval-gates;
   - write a local landing report;
   - deliver a compact next approval phrase.
3. If a transcript scout times out, do not wait or abandon. Use a direct local session DB fallback:
   - inspect `~/.hermes/state.db` schema first;
   - query recent Telegram sessions/messages by time and keywords;
   - redact credential-shaped strings before printing;
   - summarize only timeline/gates, not raw transcripts.
4. Keep `hermes status --all` out of reports; it can expose provider/auth details. Use sanitized capability/health summaries only.
5. Write the report into the governing project’s `REPORTS/` folder and verify:
   - file exists;
   - Markdown fences balanced;
   - secret-shape scan zero;
   - current git status after the report write.

## Safe direct session DB fallback shape

```python
import sqlite3, re, datetime
DB='/path/to/your/workspace'
conn=sqlite3.connect(DB); conn.row_factory=sqlite3.Row
cur=conn.cursor()
# PRAGMA table_info(sessions/messages) first, then query source='telegram'
# Redact sk-*, gh*_*, AIza*, xox* before printing.
```

Do not print raw auth/provider output, token files, `.env`, cookies, browser profiles, or private keys.

## Report shape

Recommended headings:

- Scope
- Bottom line
- Done / recovered
- Read-only pulse results
- Repo state board
- Blockers and gates
- Today actions — safest order
- Compact command plan for user
- Verification notes

## Pitfalls

- A timed-out delegate scout is not a blocker if the parent can recover from local session DB safely.
- Do not confuse “update everything” with permission to update Hermes, restart gateways, deploy, push, edit crons, or mutate providers.
- Generated product folders can be intentionally untracked; classify them instead of trying to clean them.
- Stale daily ops docs/signals should be reported as stale/noisy, not silently treated as current truth.
- Dashboard down on `:9119` is a separate recovery approval gate, not permission to start/restart services.
