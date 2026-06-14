# Private-repo web deploy gameplan pattern

Use this when a website is locally verified and user asks what remains before final deployment.

## Durable lesson

Do not collapse deployment readiness, private Git readiness, and public GitHub readiness into one binary answer. A repo can be safe to deploy from a private repo while still unsafe to make public because tracked archives/docs contain old offers, internal names, implementation notes, or other source-visibility material.

## Recommended sequence

1. **Scope lock first**
   - Keep repo private by default.
   - Treat public GitHub cleanup as a separate lane unless user explicitly asks for public visibility.
   - Block scope creep: no checkout, payment, DNS/provider/account changes, or new automation during final deployment closeout.

2. **Freeze the exact candidate**
   - If the working tree is dirty, `origin/main` is not the tested candidate.
   - Before commit/push/deploy, rerun the final verification on the exact candidate that will be staged.

3. **Rerun deterministic gates**
   - Build/typecheck/diff check.
   - Current diff secret scan.
   - Deploy-source snapshot scan with the correct `gitleaks dir` mode for plain directories.
   - Deploy-source text scan for paths, usernames, old pricing, internal names, and credential-shaped values.
   - Route/redirect/internal-link/live served-output/browser layout checks.

4. **Handle lint honestly**
   - If `npm run lint --if-present` exits 0 because no lint script exists, report it as `no lint coverage`, not `lint passed`.
   - Do not add a new lint stack at the end of a launch unless it is tiny, clean, and does not create broad churn.

5. **Independent reviewer before final commit/deploy**
   - Ask the reviewer to answer separately: deploy-source safe, private push safe, public repo HOLD/PASS, and launch copy/payment/legal posture.

6. **Owner gates**
   - Commit, push, deploy, Vercel/provider/DNS/payment/account mutation, public repo visibility changes, and public announcements remain user.
   - If final cleanup requires deleting, moving, or `git rm`-ing tracked archive/docs material, treat that as a separate destructive repo cleanup gate. Back up first, but still ask user for explicit approval before the removal. Do not attempt to satisfy “fix everything” by silently deleting historical docs.
   - Separate deploy readiness from public-source cleanup: if stale tracked docs are excluded by `.vercelignore` and do not ship to hosting, they may block `PUBLIC GITHUB PASS` without blocking `DEPLOY-SOURCE PASS`.

## Output language

Use explicit labels:

- `LOCAL/SERVED PASS`
- `DEPLOY-SOURCE PASS`
- `PRIVATE PUSH PASS WITH CAVEAT`
- `PUBLIC GITHUB HOLD`

For user gameplans, lead with the call: deploy path, public GitHub HOLD, and the exact owner gate phrase (for example `GO FINAL DEPLOY`). Keep the plan actionable and avoid turning archive cleanup into a launch blocker when deployment excludes those docs.
