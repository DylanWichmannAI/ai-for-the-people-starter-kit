# Public social archive + local Whisper recovery

Use when a public/read-only YouTube or creator archive hits transcript API/IP blocking and the task needs usable transcript artifacts, not just a summary.

## Durable pattern

1. Keep the archive contained under the approved project directory.
2. Preserve red lines explicitly: no login, cookies, DMs, comments, posting, account mutation, paid actor runs, or provider changes unless separately approved.
3. Index public video metadata first. Store per-video transcript paths and analysis paths even when the first transcript route fails.
4. Treat YouTube transcript API failures as recoverable when public audio is downloadable:
   - download public audio with `yt-dlp --ignore-config --no-playlist -f 'ba[ext=m4a]/ba/bestaudio'`;
   - transcribe locally with Whisper;
   - convert `.vtt` into timestamped text;
   - overwrite only the failed transcript artifact;
   - regenerate that video's analysis from the recovered transcript.
5. Make recovery resumable. If audio or Whisper `.vtt` already exists, reuse it instead of redownloading/retranscribing.
6. Verify actual transcript file contents, not stale status fields. A row may still say `failed_rc_1` after a recovery crash even though the transcript file has been replaced with valid Whisper text.
7. After a background process is killed, exits 143, or fails at the report-writing tail, re-scan artifacts directly before reporting final counts.

## CSV/report pitfall

If recovery adds row keys such as `audio_path` or `whisper_vtt_path`, `csv.DictWriter(fieldnames=list(rows[0].keys()))` can crash when later rows contain new fields:

```text
ValueError: dict contains fields not in fieldnames: 'audio_path', 'whisper_vtt_path'
```

Use a stable allowlist or union fieldnames across all rows before writing CSV:

```python
fieldnames = []
for row in rows:
    for key in row.keys():
        if key not in fieldnames:
            fieldnames.append(key)
writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
```

Write durable state in the safest order:

1. per-video transcript;
2. per-video analysis;
3. JSON index;
4. CSV index;
5. final summary/report.

If step 4 or 5 fails, the recovered transcript artifacts may still be valid. Verify by reading transcript files and checking for non-error content.

## Instagram adjacent note

For public Instagram reels, recent ephemeral media may be recoverable for a small window and transcribed locally, but full historical feed pagination is often blocked without an approved stronger route: Meta/Instagram API, owner export, approved login/session route, or paid actor spend. Keep this as `HOLD`, not a failure, when red lines prohibit those routes.
