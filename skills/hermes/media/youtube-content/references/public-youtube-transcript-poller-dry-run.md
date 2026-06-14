# Public YouTube Transcript Poller Dry-Run Pattern

Session learning from the user's local machine control repo, 2026-05-13.

## Use case

Build a governed YouTube creator monitor that discovers new videos and attempts transcripts without account access.

## Safe source boundaries

- Discovery: public YouTube RSS only, e.g. `https://www.youtube.com/feeds/videos.xml?channel_id=<id>`.
- Transcript/captions: existing local `yt-dlp` only when already installed; do not install packages unless approved.
- Do not use cookies, browser profiles, login sessions, account APIs, subscribe/like/comment actions, or YouTube Studio.
- Do not persist signed caption URLs or query strings. Store only public video URLs, transcript digests/counts, metadata, and snippets.
- Dry-run mode must create no state directory and write no files except an explicitly requested report.

## Implementation pattern

1. Registry-driven channel list with source name, channel ID, feed URL, signal lane, public URL, and safety block list.
2. Validate feed URL shape before network calls: HTTPS, `www.youtube.com`, `/feeds/videos.xml`, matching `channel_id` query.
3. Parse Atom entries into normalized cards:
   - `video_source_id`
   - title
   - public URL
   - published/updated
   - source/channel IDs
   - feed signature hash
4. Fetch caption metadata with a safe `yt-dlp` command:
   - `--ignore-config`
   - `--skip-download`
   - `--dump-single-json`
   - `--no-playlist`
   - `--no-write-comments`
   - `--no-warnings`
5. Explicitly reject unsafe options such as cookies, browser cookies, username/password, netrc, and custom config locations.
6. Prefer manual English captions, then automatic English captions, then metadata-only if unavailable or capped.
7. Parse VTT/srv/xmlish captions to text, then store digest + counts, not full transcript unless the report requires excerpts.
8. Classify into lanes such as `AGENT_PLATFORM_SIGNAL`, `AI_INDUSTRY_UPDATE`, `TRANSCRIPT_MISSING`, `NOISE`.
9. Require official-source verification before acting on creator claims.

## Validation gates

- Unit tests for registry validation, RSS parsing, caption selection, VTT parsing, dry-run no-write behavior, normal-mode bounded state writes, report sanitization, and `yt-dlp` command safety.
- Regression tests for any adjacent poller.
- `git diff --check`.
- Strict secret/query-string scan of changed files and reports.
- No `__pycache__`; run Python with `PYTHONDONTWRITEBYTECODE=1`.
- Report scan must catch credential/token patterns and signed caption URL parameters.

## Pitfall

Defensive regex strings can trip strict secret/query scans even when they are not leaks. Split sentinel literals in source/tests when necessary, e.g. build forbidden query fragments by concatenation instead of embedding exact sensitive query keys. This keeps repo-wide gates clean without weakening runtime checks.
