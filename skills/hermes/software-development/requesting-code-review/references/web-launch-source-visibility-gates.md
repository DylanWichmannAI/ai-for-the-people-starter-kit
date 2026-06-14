# Web launch source visibility gates

Use this reference when verifying a website/landing-page repo before user publishes, pushes, deploys, or considers making the repo public.

## Separate the verdicts

Do not collapse these into one "ready" verdict:

- **Served-site readiness:** what a browser/user can reach on local preview or deployed routes.
- **Deploy-source readiness:** what Vercel/hosting will upload/build from the project, honoring `.vercelignore`/deployment config.
- **Private Git readiness:** what is safe enough to commit/push to a private repo.
- **Public GitHub readiness:** every tracked or candidate-public file is safe for strangers, search engines, and competitors.

A site can be locally/deploy-ready while public GitHub is still HOLD because archived docs contain old pricing, internal names, absolute paths, implementation notes, or stale offer copy.

## Required checks

1. Run build/type/lint/diff checks.
2. Scan the current diff with gitleaks.
3. Create a deploy-source snapshot that respects ignore/deploy packaging and scan that snapshot with a mode appropriate to the snapshot type. For plain copied directories, use `gitleaks dir`, not a git-history detect mode; require non-zero scan scope evidence before accepting PASS.
4. Scan that snapshot for:
   - absolute local paths/usernames
   - internal system/agent names
   - old pricing/offer markers
   - credential-shaped values
   - docs/patch/env/git/cache leakage
4. Scan the private/public Git candidate separately using tracked files plus unignored files.
5. Browser-check live routes, redirects, internal links, served HTML text, and mobile/layout.
6. If visual/mobile pass matters, verify overflow via DevTools Protocol metrics (`scrollWidth`, `innerWidth`, overflow offenders), not screenshots alone.

## Packaging rules that helped

- Add or verify `.vercelignore` excludes `docs/**`, patch files, env/git/cache dirs, and other non-deploy artifacts.
- Add or verify `.gitattributes` `export-ignore` for docs/patch/env/deployment-local files so GitHub source archives do not include private operational material.
- Ignore generated relaunch backup patches if they are recreated by local verification.

## Verdict language

Use explicit labels:

- `LOCAL/SERVED PASS`
- `DEPLOY-SOURCE PASS`
- `PRIVATE PUSH CANDIDATE PASS/HOLD`
- `PUBLIC REPO HOLD`

Never say `100% push/publish ready` if any of commit, push, deploy, payment/provider, DNS, gateway restart, or public repo visibility still needs user approval or cleanup.

## Common public-repo blocker

Archived copies of previous published sites often contain old pricing or stale offer language. Even when `docs/**` is excluded from deployment, those archives still block public GitHub visibility unless sanitized, removed, or kept private.

When remediation means deleting or moving tracked archive/docs material, do not do it as an implicit part of “fix everything.” Back up the material outside the repo, then require explicit user approval before `git rm`/removal. Until approved, report the split verdict: deploy-source can be PASS while public GitHub remains HOLD.
