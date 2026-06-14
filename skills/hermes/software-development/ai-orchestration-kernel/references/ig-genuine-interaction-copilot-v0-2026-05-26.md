# IG Genuine Interaction Co-Pilot v0 — 2026-05-26

## Trigger

user asks for a "genuine Instagram interaction bot" or pushes back after coordinator rejects mass auto-liking.

## Session lesson

Do not just re-argue the platform-risk point. Reframe the goal into the safe version that can be accomplished immediately:

- Relationship support, not fake engagement.
- user remains the human actor for likes/comments/replies.
- Agents rank people, explain why they matter today, and prepare a manual queue.
- No Instagram login, browser/cookie automation, private API, or platform action by default.

## Safe v0 architecture

Use a local interaction co-pilot:

1. `data/priority_accounts.json`
   - user handles.
   - Relationship tier.
   - Why the person matters.
   - Preferred touch: like/comment/story-reply/skip.
   - Last manual touch date.
2. `data/manual_posts.jsonl`
   - Optional user post URLs/captions/notes.
   - Manual intake only.
3. `data/following_review.example.jsonl` or equivalent following-review input
   - Manual/contextual list of accounts user follows.
   - Produces review candidates only; never follows/unfollows from the platform.
4. `scripts/generate_ig_interaction_queue.py`
   - No network calls.
   - No Instagram imports.
   - No login/cookies/session access.
   - Generates Markdown queue.
5. `outputs/LATEST-ig-interaction-queue.md`
   - Daily manual action list.
   - Each item includes why, ranking reasons, and suggested manual action.

## Content-alignment and following-hygiene correction

If user refines the goal from "like everyone" to "support friends and same-content people," encode that directly in the co-pilot instead of treating all followed accounts equally.

Preferred routing:

- **Friends / must-support people:** always eligible and ranked high.
- **Same-content accounts:** eligible when profile/post signals match the user's active lanes, e.g. ocean/surf/foil/waterman, your local timezone, performance, creator/YouTube/studio, AI/business/coaching, consistency/mindset/routine/health/resilience.
- **Low-alignment/random accounts:** drop out of the interaction queue unless user explicitly marks them as friends/must-keep.
- **Unfollow hygiene:** generate a manual review queue only. Do not perform unfollows, mass-unfollows, follower/following mutations, or platform scraping by default.

Recommended generator modes:

- `--mode aligned` as the default: friends + same-content only.
- `--mode friends`: must-support people only.
- `--mode balanced`: broader queue if user explicitly wants more exploration.

User-facing intake should ask for three rough lists, not a perfect export:

```text
Friends / must keep:
1. @handle — name — why they matter — tier 1/2/3 — preferred touch like/comment/story-reply

Same-content accounts:
1. @handle — name — category ocean_creator/business_peer/creator — keywords surf, foil, creator — alignment high/medium

Possible unfollow review:
1. @handle — why I might not need this in my feed anymore
```

## Validation checklist

Before reporting PASS:

- Run the queue generator with seed data.
- Run the default aligned mode when content-alignment/following-hygiene is in scope, e.g. `--mode aligned`.
- Re-read the latest output.
- Verify the output prioritizes friends/must-support and aligned content accounts while excluding low-alignment accounts from the default queue.
- Verify any unfollow output is explicitly labeled manual review only and contains no mutation path.
- Parse Python syntax/AST.
- Parse JSON and JSONL input files.
- Verify output includes manual-action and red-line language.
- Check script source for blocked automation imports, at minimum:
  - `requests`
  - `selenium`
  - `playwright`
  - `instagrapi`
  - `browser_cookie3`
- Run a secret-value shape scan over the packet and report counts only.
- Remove generated `__pycache__` from the packet.
- Update the project README, approval gates, closeout report, and handoff.

## User-facing next gate

Ask user for the real account list in this format:

```text
Here are my first priority IG accounts for the interaction co-pilot. Use them for local queue generation only. No automated Instagram actions.

1. @handle — name — why they matter — tier 1/2/3 — preferred touch: like/comment/story-reply
2. @handle — name — why they matter — tier 1/2/3 — preferred touch: like/comment/story-reply
...
```

Start with 20–50 accounts.

## Pitfall

If user says "this needs to be accomplished," do not interpret that as approval to cross Instagram automation red lines. Treat it as pressure to ship the safe co-pilot scaffold now, then ask for the human-owned account list.
