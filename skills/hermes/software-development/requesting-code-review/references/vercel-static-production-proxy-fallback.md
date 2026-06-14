# Vercel static production repo proxy fallback

Use this when the intended Next/Vercel project is green on its `*.vercel.app` alias, but the real custom domain is still served by an older static GitHub/Vercel repo and Vercel dashboard/domain mutation is unavailable or too risky.

## When this applies

- The new project alias serves the intended release and passes route/link/blocker checks.
- The custom domain is still Vercel-hosted but shows old content.
- DNS already points to Vercel; this is not a DNS propagation issue.
- A separate static production repo is proven to feed the custom domain, e.g. live HTML/CSS/JS matches that repo.
- user has approved getting the website online/updated, but direct Vercel domain reassignment is blocked by missing dashboard/CLI credentials.

## Safe fallback pattern

1. Identify the actual production repo serving the custom domain.
2. Clone it into a contained temp/work directory, not over the main source repo.
3. Capture rollback before any production mutation:
   - previous production SHA
   - previous tree SHA
   - fresh backup branch such as `backup/pre-v2-proxy-YYYYMMDD-HHMMSS`
4. Push the backup branch before changing `main`.
5. Replace the static site with a minimal Vercel routing layer:
   - remove old HTML/CSS/JS files that would preempt catch-all rewrites via filesystem precedence
   - keep/update `robots.txt` and `sitemap.xml` for the production domain
   - add temporary legacy redirects
   - add external rewrites to the verified new project alias
6. Run independent review before commit/push.
7. Commit and push only the production-routing repo.
8. Wait for Vercel deployment success on the production repo commit.
9. Probe the actual custom domain, not just the project alias.

## Vercel config shape

Use explicit redirects for both extensionless and `.html` legacy URLs before the catch-all rewrite.

Important: catch-all `/:path*` may not cover `/` in every Vercel static-config situation. Add an explicit root rewrite too.

```json
{
  "buildCommand": null,
  "outputDirectory": ".",
  "installCommand": null,
  "framework": null,
  "cleanUrls": true,
  "trailingSlash": false,
  "redirects": [
    { "source": "/index.html", "destination": "/", "permanent": false },
    { "source": "/agent-blueprint", "destination": "/aiforthepeople", "permanent": false },
    { "source": "/agent-blueprint.html", "destination": "/aiforthepeople", "permanent": false },
    { "source": "/mac-ai-operator-setup-kit", "destination": "/aiforthepeople", "permanent": false },
    { "source": "/mac-ai-operator-setup-kit.html", "destination": "/aiforthepeople", "permanent": false },
    { "source": "/dw-ai-solutions", "destination": "/studio", "permanent": false },
    { "source": "/dw-ai-solutions.html", "destination": "/studio", "permanent": false },
    { "source": "/privacy.html", "destination": "/privacy", "permanent": false },
    { "source": "/terms.html", "destination": "/terms", "permanent": false }
  ],
  "rewrites": [
    { "source": "/", "destination": "https://NEW-PROJECT.vercel.app/" },
    { "source": "/:path*", "destination": "https://NEW-PROJECT.vercel.app/:path*" }
  ]
}
```

## Review pitfalls

- Do not leave old `index.html`, route HTML, CSS, or JS if they would continue serving stale pages before rewrites.
- Do not delete the old static files without staging the new `vercel.json` in the same commit; check `git diff --cached --name-status` before commit.
- Do not rely only on extensionless redirects. Add `.html` redirects for deleted public files; otherwise old indexed URLs can become 404 through the proxy.
- Keep redirect `permanent: false` during a reversible cutover.
- Keep the repo private if launch policy says private.
- Do not make DNS, billing, team ownership, domain transfer, or credential/token changes as part of this fallback.

## Required verification after push

- Vercel commit status for the production repo: success.
- Actual custom domain:
  - `/`
  - `/aiforthepeople`
  - `/studio`
  - `/privacy`
  - `/terms`
  - `www` root if configured
- Original redirect set and added `.html` legacy redirects.
- Internal links from served pages.
- Served-output blocker scan for old prices, local paths, credential-shaped strings, and internal agent/project names.
- `robots.txt` and `sitemap.xml` are served from production domain and do not leak the `*.vercel.app` alias unless intentionally accepted.
- Both source and production-routing repos remain private.

## Rollback

Prefer production-routing rollback first:

```bash
git checkout main
git reset --hard <old-production-sha>
git push origin main --force-with-lease
```

Only revert the new source repo if the source release itself is bad. If the custom domain is merely misrouted, source rollback is usually unnecessary.
