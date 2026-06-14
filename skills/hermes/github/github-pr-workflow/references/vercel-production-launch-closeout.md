# Vercel Production Launch Closeout

Use this reference when a GitHub push deploys a production site through Vercel and user wants a real launch PASS, not just a local/build PASS.

## Durable lesson

A Vercel/GitHub green status is not enough. The PASS target is the real public custom domain and the exact route set user cares about. Preview URLs, project aliases, and local `next start` output are supporting evidence only.

## Exact-candidate pattern

1. **Freeze the launch candidate**
   - Confirm branch, dirty state, and intended commit.
   - Re-run the required local gates on the exact files that will be committed/pushed.
   - Do not commit/push from a partially re-tested state.

2. **Commit and push with approved scope only**
   - Preserve private repo visibility unless user explicitly approves public visibility.
   - Avoid unrelated account/provider/social/DNS/payment changes.

3. **Verify deployment status**
   - Check the GitHub/Vercel status for the pushed SHA.
   - Capture whether Vercel says success, blocked, queued, or failed.
   - If status is blocked by commit author identity, fix author with a GitHub-verified/noreply email and recommit/amend as documented in the main SKILL.md.

4. **Probe the production custom domain, not only preview**
   - Test root plus required routes.
   - Test redirects such as `www` → apex and old routes such as `/blueprint` when relevant.
   - Fetch with no-cache headers where possible.
   - Confirm page titles/key copy/route bodies are the new candidate, not stale content.

5. **Browser smoke the live site**
   - Open the real production URL.
   - Check console for JavaScript errors.
   - Check desktop and a mobile width for overflow, stuck loaders, nav/CTA overlap, or broken layout.

6. **Close local process loop**
   - Stop or confirm absence of local preview/start processes and listeners.
   - If a background watch notification says `Local: http://localhost:<port>` but `lsof` shows no listener later, treat the notification as historical process output, not proof of a currently running server.

7. **Return a split verdict if needed**
   - `Local PASS / Deploy HOLD` if local checks pass but production is unverified.
   - `Vercel PASS / Custom domain HOLD` if preview/project URL is green but the public domain is stale or inaccessible.
   - `Production PASS / Preview protected` if the real custom domain passes but a Vercel preview URL returns `401 Unauthorized` due deployment protection.

## Minimal final report

- Commit/SHA pushed
- Repo visibility: private/public
- Vercel status
- Production domain route list: PASS/HOLD per route
- Browser console: PASS/HOLD
- Desktop/mobile visual: PASS/HOLD
- Local port/process state
- Explicit non-actions: no DNS/provider/payment/social changes unless approved

## Anti-patterns

- Calling launch done from `npm run start` alone.
- Calling launch done from a Vercel preview URL alone.
- Treating a protected preview `401` as a launch blocker when the actual production domain passes.
- Forgetting repo visibility after push.
- Reporting a big technical recap when user needs the public/status answer.
