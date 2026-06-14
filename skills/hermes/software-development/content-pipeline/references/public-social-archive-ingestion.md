# Public Social Archive Ingestion

Use this reference when user asks to archive, analyze, or mine his own public YouTube/Instagram content for scripts, frameworks, income ideas, or proof assets.

## Default posture

- Stay public/read-only unless user explicitly approves a stronger route.
- Do not post, comment, DM, like, follow, mutate account settings, restart gateways, or spend paid actor/API credits without approval.
- Separate PASS/HOLD clearly: a working scaffold and partial public harvest is PASS; platform-gated full history is HOLD, not failure.
- Keep artifacts in a contained Desktop/ACTIVE project folder with scripts, metadata, transcripts, analyses, reports.

## YouTube pattern

1. Resolve public channel handle/channel ID.
2. Index all public videos into JSON/CSV.
3. Try direct transcript extraction first.
4. Expect transcript API/IP throttling or unavailable captions on some videos.
5. For blocked videos, use a local media fallback:
   - download public audio with `yt-dlp`/`uvx yt-dlp` or equivalent;
   - transcribe locally with Whisper;
   - write timestamped transcript text back into `youtube/transcripts/`;
   - run the same per-video analysis path used for direct captions.
6. If Whisper outputs VTT/SRT-like content, parse timestamps robustly before treating output as plain transcript text.

## Instagram pattern

1. Start with public metadata only: profile, recent posts, captions, shortcodes, media URLs where available.
2. Public routes often expose recent profile data but not full historical pagination.
3. Treat these as expected platform gates, not reasons to retry-loop:
   - public pagination returns 401;
   - GraphQL/Instaloader returns 403;
   - media fetch returns 429/500.
4. For recent public reels/videos, attempt public media download + local Whisper transcription where media URLs are available.
5. Whisper may produce zero transcript chars for music-only, silent, or unclear reels; record this explicitly instead of pretending content was captured.
6. Full historical Instagram archive needs one approved stronger route:
   - user export/source files;
   - approved login/cookie/session route;
   - approved Meta/Instagram API route;
   - approved paid actor/API spend such as Apify.

## Reporting format

Report in user terse labels:

- Found: accounts, IDs, item counts.
- Captured: transcripts/metadata/analyses created.
- Recovered: fallback successes.
- Blocked: exact platform gate and affected count.
- Not touched: posting, DMs, comments, cookies, spend, account mutation, gateway restarts.
- Verdict: PASS for contained scaffold/partial archive; HOLD for full history if platform-gated.

## Pitfalls

- Do not call a partial scrape “done” when full historical data is blocked.
- Do not frame platform gates as tool failure; name the gate and next approved route.
- Do not use paid actors or login/session routes just because the task is obvious; user must approve those boundaries.
- Do not turn an archive task into content strategy until ingestion/reporting is verified.
