# Direct Digest Rerun Pattern for Team Reviews

Use this when a full-packet council review stalls, times out, hits tool-call limits, or returns a non-verdict.

## Trigger

- A reviewer receives the full packet but starts planning/tool use instead of returning a verdict.
- A reviewer times out on a large packet.
- The parent session is near tool-call/context limits.
- The evidence has already been gathered by coordinator/Hermes and only a lens verdict is needed.

## Pattern

1. Preserve the full evidence packet path and reviewer attempt output.
2. Build a compact digest from the already-verified evidence:
   - goal;
   - pass/fail gates;
   - exact remaining blocker;
   - live-state amendment;
   - red lines;
   - required output shape.
3. Tell the reviewer explicitly:
   - "Do not inspect files or use tools.";
   - "Do not say 'I will check'. Return the verdict now from this complete digest.";
   - "This is read-only: no edits, stage, commit, push, deploy, restart, schedule, secret reads/prints, or messages."
4. Run the reviewer in a one-shot/no-tools shape where available.
5. Count participation only if the output contains an actual verdict, risks, and recommendation.
6. coordinator verifies material claims after the council against deterministic state: git status/staging, repo visibility, package/deploy excludes, process/port cleanup, and scan/report JSON.

## Codex read-only retry shape

For a Codex reviewer that timed out on a huge prompt, retry with a compact digest and conservative flags:

```bash
codex exec \
  --model gpt-5.5 \
  --sandbox read-only \
  --ephemeral \
  --ignore-rules \
  -c 'model_reasoning_effort="low"' \
  --output-last-message /absolute/path/to/codex-review-output.md \
  "$(cat /absolute/path/to/direct-digest-prompt.md)"
```

Do not claim the timed-out run participated. Mark it as a failed attempt, then count the compact retry only if it returns a verdict.

## Claude no-tools retry shape

```bash
claude -p "$(cat /absolute/path/to/direct-digest-prompt.md)" \
  --model opus \
  --effort max \
  --max-turns 1 \
  --max-budget-usd 1 \
  --tools "" \
  --disable-slash-commands
```

If Claude still answers with a plan like "I'll verify" instead of a verdict, rewrite the digest prompt to say: "Do not inspect files or use tools. Return the verdict now." Then retry once.

## Layered readiness wording

For website/repo launch reviews, separate verdicts by gate instead of saying blanket "ready":

- local controlled use;
- deploy-source publish readiness;
- private repo push readiness;
- public repo visibility.

A finding can block one layer without blocking the others. Example: archived docs with stale public pricing may block public GitHub visibility while not blocking deploy-source when `docs/**` is excluded from Vercel/source archives.
