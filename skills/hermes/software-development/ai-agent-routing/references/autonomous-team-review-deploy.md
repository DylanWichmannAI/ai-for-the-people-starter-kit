# Autonomous team review + deploy pattern

Session lesson: a production static-site deploy was initially handled too solo. user corrected that non-trivial work should use Claude, Codex, Goose, and other team members without asking him for further input.

## When to use

Use this reference for repo/app deploys, public-site launches, rollback-sensitive changes, or any task where a bad commit could affect the user's public surface.

## Pattern

1. **coordinator frames scope and red lines**
   - Target repo/domain.
   - Desired production posture.
   - Forbidden content/actions.
   - Rollback branch or backup state.

2. **Dispatch bounded independent reviewers**
   - Codex: staged/current diff, routing/config blockers, secrets/public-risk, commit readiness.
   - Claude/Opus: high-stakes architecture/static routing/content posture review when available.
   - Goose: local ops/static artifact review when useful.
   - If one reviewer hits max-turns or tool limits, salvage useful output and continue with another lane; do not bounce back to user unless a true approval gate is reached.

3. **Fix blockers directly when within scope**
   - For routine repo files and deploy config, self-approve contained fixes.
   - Example from session: restored `vercel.json` with `cleanUrls`, `trailingSlash`, and legacy redirects; restored `robots.txt`; regenerated free-only `sitemap.xml`.
   - Do not ask user to approve non-destructive fixes needed to satisfy the already-given goal.

4. **Re-review after fixes**
   - Run at least one independent final reviewer on the staged diff.
   - Provide reviewer with exact evidence already collected: tests, scans, required files, content checks, and red lines.

5. **Verify before PASS**
   - `git status` clean/synced after commit/push.
   - GitHub/Vercel deployment state success.
   - Live routes return 200.
   - Legacy redirects follow to expected final URLs, not just first-hop locations.
   - Content posture checks prove forbidden CTAs/secrets are absent.
   - Rollback branch/ref/commit is recorded.

## Pitfalls

### Vercel cleanUrls redirect chains

Vercel `cleanUrls` may create first-hop `.html -> clean URL` redirects before custom redirects. Verify the **final redirect chain** lands correctly before calling it a blocker.

### Full deploy approval must be explicit enough for provider mutation

When user says a broad command like “do the full deploy” after a prior HOLD, treat it as intent to proceed, but still separate the gates before any irreversible/public/provider step:

- safe to run immediately: local repo discovery, git status, build/typecheck, secret scans, local preview/smoke, public URL probes, and read-only GitHub/Vercel status checks;
- explicit approval needed: commit, push, Vercel deploy trigger, production alias/domain/provider mutation, DNS changes, payment/checkout changes, public/social/email posts, gateway/Hermes/agent gateway restarts;
- if the runtime/tool guard blocks because approval was not explicit enough, stop once, do not retry through another command shape, and give user one exact approval phrase scoped to the remaining public/provider actions.

Avoid bundling read-only discovery and provider/deploy actions in one shell command after a HOLD. Run deterministic local/read-only gates first, then cross the mutation boundary only after the approval phrase is clear.

## Output style

For user: terse PASS/HOLD with commit, deploy status, routes checked, rollback ref, and any real blockers. Do not narrate every intermediate attempt unless it changes the verdict.
