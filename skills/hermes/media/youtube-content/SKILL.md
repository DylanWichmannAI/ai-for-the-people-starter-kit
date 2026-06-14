---
name: youtube-content
description: Fetch YouTube video transcripts and transform them into structured content
  (chapters, summaries, threads, blog posts). Use when the user shares a YouTube URL
  or video link, asks to summarize a video, requests a transcript, or wants to extract
  and reformat content from any YouTube video.
category: media
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Youtube Content

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# YouTube Content Tool

Extract transcripts from YouTube videos and convert them into useful formats.

## Setup

Preferred (isolated, avoids Homebrew/PEP 668 issues on macOS):

```bash
python3 -m venv /tmp/yt-transcript-env
/tmp/yt-transcript-env/bin/pip install youtube-transcript-api
```

Simple case if your environment allows direct installs:

```bash
pip install youtube-transcript-api
```

If `pip install` fails with an `externally-managed-environment` / PEP 668 error, do **not** force-install into the system Python. Use the temporary venv approach above and run the helper script with `/tmp/yt-transcript-env/bin/python`.

## Helper Script

`SKILL_DIR` is the directory containing this SKILL.md file. The script accepts any standard YouTube URL format, short links (youtu.be), shorts, embeds, live links, or a raw 11-character video ID.

```bash
# JSON output with metadata
python3 SKILL_DIR/scripts/fetch_transcript.py "https://youtube.com/watch?v=VIDEO_ID"

# Plain text (good for piping into further processing)
python3 SKILL_DIR/scripts/fetch_transcript.py "URL" --text-only

# With timestamps
python3 SKILL_DIR/scripts/fetch_transcript.py "URL" --timestamps

# Specific language with fallback chain
python3 SKILL_DIR/scripts/fetch_transcript.py "URL" --language tr,en
```

## Output Formats

After fetching the transcript, format it based on what the user asks for:

- **Chapters**: Group by topic shifts, output timestamped chapter list
- **Summary**: Concise 5-10 sentence overview of the entire video
- **Chapter summaries**: Chapters with a short paragraph summary for each
- **Thread**: Twitter/X thread format — numbered posts, each under 280 chars
- **Blog post**: Full article with title, sections, and key takeaways
- **Quotes**: Notable quotes with timestamps

### Example — Chapters Output

```
00:00 Introduction — host opens with the problem statement
03:45 Background — prior work and why existing solutions fall short
12:20 Core method — walkthrough of the proposed approach
24:10 Results — benchmark comparisons and key takeaways
31:55 Q&A — audience questions on scalability and next steps
```

## Workflow

1. **Route-scout first**: if the user needs a public YouTube transcript/summary and local transcript extraction is likely to fail or has failed once, compare alternative routes instead of hammering `youtube-transcript-api`.
   - Current Google docs state Gemini API can accept public YouTube URLs directly for video understanding, with limits/preview caveats; this is one possible route, not a universal rule.
   - Use local transcript APIs when they work cleanly and produce raw transcript text.
   - Use an external platform/API when the goal is summary/understanding, captions are blocked, or speed matters more than exact raw subtitle extraction.
2. **Fetch** the transcript using the helper script with `--text-only --timestamps`.
3. **Validate**: confirm the output is non-empty and in the expected language. If empty, retry without `--language` to get any available transcript. If still empty, do not retry-loop; switch route or report the blocker.
4. **Chunk if needed**: if the transcript exceeds ~50K characters, split into overlapping chunks (~40K with 2K overlap) and summarize each chunk before merging.
5. **Transform** into the requested output format. If the user did not specify a format, default to a summary.
6. **Verify**: re-read the transformed output to check for coherence, correct timestamps, and completeness before presenting.

## Governed Creator Monitoring / Dry-Run Pollers

For user always-on creator monitoring, do **not** treat transcript extraction as a one-off `pip install` task. If no install is approved, build around existing public tooling only:

- discover videos through public YouTube RSS feeds;
- use existing `yt-dlp` only if present, with `--ignore-config --skip-download --dump-single-json --no-playlist`;
- never use cookies, browser profiles, login-gated pages, YouTube account actions, or signed caption URLs as persisted artifacts;
- dry-run mode must not create state directories or write baseline JSON; it may write an explicitly requested report;
- store transcript digests/counts/snippets and official-verification queues, not raw signed caption URLs.

Reference: `references/public-youtube-transcript-poller-dry-run.md`.

## Public archive + local Whisper recovery

When building a public/read-only creator archive and `youtube-transcript-api` is blocked or returns disabled/missing transcripts, do not stop at the API error if public audio is downloadable and local transcription is within scope. Use a resumable recovery lane: download public audio with `yt-dlp --ignore-config --no-playlist`, transcribe with local Whisper, convert `.vtt` to timestamped text, regenerate per-video analysis, then verify transcript file contents directly. If a recovery process is killed or fails at the report-writing tail, artifact recovery may still have succeeded; re-scan transcript files rather than trusting stale status fields. When writing CSV rows after adding recovery metadata, use union fieldnames or `extrasaction` so fields like `audio_path` / `whisper_vtt_path` do not crash `csv.DictWriter`. Reference: `references/public-social-archive-whisper-recovery.md`.

## Error Handling

- **Transcript disabled**: tell the user; suggest they check if subtitles are available on the video page.
- **Private/unavailable video**: relay the error and ask the user to verify the URL.
- **No matching language**: retry without `--language` to fetch any available transcript, then note the actual language to the user.
- **Dependency missing**: if package installs are approved, run `pip install youtube-transcript-api` and retry; if installs are not approved, use the governed public RSS/`yt-dlp` dry-run pattern instead of force-installing.
- **Strict scan false positives**: defensive regexes and fixtures containing sensitive query-key literals can block commits. Split sentinel strings in code/tests while preserving runtime checks.
