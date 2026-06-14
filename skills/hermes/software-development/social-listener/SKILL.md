---
name: social-listener
description: Monitor the user's Instagram and YouTube presence. Generate daily social
  signal digests. Track follower growth, content performance, and trend alignment.
  No login required. No automated actions. Read-only business signal.
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Social Listener

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# user Social Listener

## When to use

- Daily 11:30am cron run
- user asks about his social stats
- Analyzing content lane alignment
- Identifying trends in the user's niche
- Checking competitor or peer signals

## Data sources

- **Instagram**: public profile endpoint (no login, no cookies)
- **YouTube**: RSS feed + transcript extraction
- **Manual inputs**: the user's observations, priority accounts

## Metrics tracked

- IG followers, posts, bio changes
- YT videos, latest title, transcript length
- Content themes and keyword frequency
- Lane alignment score (1-5: how on-brand is latest content)
- Posting streak consistency

## Output format

```markdown
## Social Signal Digest — YYYY-MM-DD

### Instagram (@user)
- Followers: [N] ([+/-] since last)
- Posts: [N]
- Bio: [current or "unchanged"]
- Latest theme: [tag]

### YouTube (@user)
- Latest video: [title]
- Transcript length: [N chars]
- Key themes: [tags]
- Content lane: [assessment]

### Signal
- Strongest pattern: [insight]
- Lane alignment: [1-5]
- Streak status: [on track / gap detected]

### Friends & Aligned Accounts
- [account]: [activity note]

### Recommendations
- [actionable, low-friction suggestion]
```

## Red lines

- No login. No cookies. No tokens.
- No automated likes / comments / replies / DMs.
- No WhatsApp.
- No posting on the user's behalf.
- No mental-health claims from social data.
- Read-only. Human-in-the-loop for all actions.

## Scripts

Use the validated collector:
```bash
python3 /path/to/your/workspace
```

Cron wrapper:
```bash
/path/to/your/workspace
```

Cron timeout pitfall (learned 2026-06-08): Hermes no-agent cron can time out the wrapper at 120s while a direct child collector keeps running and later writes logs. The wrapper should enforce its own collector timeout below 120s using a process-group kill, then render from the latest pre-existing normalized summary as a degraded-but-bounded path. Verify with:
```bash
bash -n /path/to/your/workspace
COLLECTOR_TIMEOUT_SECONDS=1 /path/to/your/workspace
pgrep -fl 'collect_instagram_youtube.py|fetch_transcript.py' || true
```
Do not mutate cron schedule/jobs while fixing this lane; patch the script only, preserve a backup first, and avoid printing raw stderr/secrets.

## Limitations

- Instagram public endpoint: may rate-limit or change
- YouTube RSS: reliable but limited metadata
- No view counts (requires API/auth)
- No engagement metrics (requires login)
- Instagrapi can be used as a read-only probe, but do not assume it unlocks full history: profile lookup may work while media pagination is still gated/throttled. See `references/instagram-instagrapi-full-archive-gate-2026-06-09.md`.

## Instagram full-archive escalation discipline

When user asks for more than the public first page:

1. Try safe public/read-only routes first.
2. If using Instagrapi, probe metadata first, then a tiny timeline page; record exact status.
3. If pagination hits throttling, stale/invalid GraphQL, login-required, or challenge-like behavior, stop. Do not retry-loop.
4. Do not use login, cookies, browser session reuse, challenge flows, Apify spend, official API tokens, DMs/comments/actions, or account mutations without the user's explicit approval.
5. Present route gates clearly: manual Instagram data export, approved login/session route, Apify/spend, or official Meta/Instagram API.

## Next gate

If user wants deeper analytics, the gate is:
"I approve Meta Graph API token for read-only use."

If user wants full Instagram history, acceptable gates are:
- "I approve manual Instagram data export ingestion."
- "I approve read-only Instagram login/session use."
- "I approve Apify/spend for Instagram archive extraction."
- "I approve Meta/Instagram API setup."
- `GO_META_GRAPH_READONLY_ARCHIVE` — use the existing agent gateway Meta Graph credential store for GET-only Instagram media pagination.

Known local Meta Graph route (discovered 2026-06-10):
- Credential key names live in `/path/to/your/workspace never print values.
- Existing agent gateway scripts include `/path/to/your/workspace and `ig_graph_engage.py`.
- Prepared archive runner: `/path/to/your/workspace
- First approved command must be probe-only: `python3 /path/to/your/workspace --probe-only`.
- Full run only after probe passes. Stop on permission/token/rate-limit/challenge/account-mismatch.
- If the live credential store has the Meta key names but blank values, treat the archive as HOLD. Do **not** auto-use old backup tokens, especially `*.bak-disconnect-*`, even for read-only probes. Require an explicit backup-use approval phrase first, e.g. `USE_OLD_META_BACKUP_READONLY_PROBE_ONLY`, and still run probe-only before any full archive.
- After a successful Meta Graph full archive, verify sanitized public artifacts and private raw artifacts separately. Public JSON/CSV row counts must match; raw private row count must match public count; API/script error count should be zero; secret-value scans should report no token values. If Meta `media_count` is larger than the clean pagination result, rerun with a smaller page size and compare any public fallback sample before reporting the shortfall as `not returned by Graph edge` rather than claiming full recovery. Session detail: `references/meta-graph-readonly-archive-recovery-2026-06-10.md`.

Until one of those gates is explicitly approved and has usable current credentials, public endpoints only.
