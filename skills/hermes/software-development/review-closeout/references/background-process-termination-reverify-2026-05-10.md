# Background process termination reverify pattern — 2026-05-10

## Context

During this public AI library v0.2 website local-stage review, a Codex background process notification arrived after the main closeout:

- command pipeline: prompt injection into `codex exec --full-auto --model gpt-5.5 -`
- process exit code: `-15`
- approved gate: local website staging only; no staging/commit/push/deploy/payment/social actions

The correct response was not to trust the prior closeout or assume failure. coordinator reverified the live repo state directly and updated the closeout/handoff with evidence.

## Reverify checklist

When a background agent/process terminates, is killed, or reports an ambiguous exit after a local-stage/review task:

1. Recheck the actual repo/worktree state, not only the process output:
   - `git status --short --branch`
   - `git diff --cached --name-only`
   - `git diff --stat`
   - `git diff --name-status`
   - `git diff --check`
2. Confirm the intended boundary is still intact:
   - nothing staged unless staging was explicitly approved;
   - no commit/push/deploy/provider/payment/social action;
   - expected untracked files remain classified;
   - non-launch folders such as `_design-lab/` remain unstaged.
3. Rerun the deterministic checks that prove the deliverable still holds:
   - local link/anchor/sitemap checks;
   - copy-boundary/risky-claim scans;
   - secret scan with redaction;
   - local HTTP smoke if the artifact is a website;
   - browser console/DOM checks for edited pages.
4. If a temporary preview server is started, stop it and verify the port is clean.
5. Update the closeout report and current handoff with a short `reverified after background-process notification` section.
6. Final response should state whether the termination changed the verdict.

## Important lesson

A terminated background process is not itself a PASS or FAIL. Treat it as a volatility signal requiring direct evidence. If the actual repo state and validation still pass, the verdict can remain `PASS / LOCAL REVIEW READY / NOT PUBLIC`, with the termination explicitly noted.

## Example evidence set from this session

- `git diff --cached --name-only` empty: nothing staged.
- `git diff --check` PASS.
- `gitleaks detect --no-git --source . --redact --exit-code 1 --verbose` PASS.
- Local HTTP smoke on `127.0.0.1:8123` returned `200` for `/`, v0.2 page, v0.1 pages, legal pages, and sitemap.
- Browser QA found 0 JS errors on homepage and v0.2 page.
- V0.2 page had `$297`, three matching manual mailto CTAs, no external scripts, and no 1280px horizontal overflow.
- Temporary `python3 -m http.server 8123 --bind 127.0.0.1` was stopped; port `8123` verified clean.
