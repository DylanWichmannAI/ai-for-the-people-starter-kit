# Web Production Launch Verification Closeout — 2026-06-14

Use this as the concrete evidence shape for a verified public web launch after a local candidate has already passed source/build/security gates.

## Trigger

user asks to publish/deploy a website or resource hub, especially a Vercel/GitHub-backed site with custom domains, private source, downloadable resources, and separate public starter-kit repos.

## Durable pattern

A launch is not PASS because the deploy command succeeded. PASS requires all four layers to be checked and separately labeled:

1. **Source/repo layer**
   - Working tree clean or exact candidate frozen before deploy.
   - `origin/main` or deployment branch matches the deployed SHA.
   - Repo visibility confirmed; user defaults to private source unless explicitly public.
   - Secrets/deploy-source scans passed with correct scan mode for the object being scanned (`gitleaks dir` for plain snapshots, git-aware scans for repos/diffs).

2. **Deployment layer**
   - Provider/GitHub deployment status is success.
   - Deployment ID/URL/SHA captured.
   - If commit author email blocks deployment, fix author/committer email rather than treating the app as broken.

3. **Production-domain layer**
   - Probe the real production domain, not only the provider preview URL.
   - Check apex and `www` redirect behavior.
   - Verify required routes render intended release content, not stale repo/project output.
   - Check legacy redirects if they are part of the release.

4. **User-value/artifact layer**
   - Download/resource links resolve from production.
   - Public starter-kit or linked public repo is reachable unauthenticated if advertised.
   - Browser smoke covers mobile/tablet/desktop and console errors.
   - Confirm no checkout/payment/social mutation happened unless separately approved.

## Report shape

Use a terse PASS/HOLD report:

```markdown
## PASS — <site/app> is live

Production URL: <custom domain>
Key resource URL: <route>
Starter kit / public repo: <URL if applicable>

## Deploy proof
- Repo: <owner/repo>
- Repo visibility: PRIVATE/PUBLIC
- Deployed commit: <sha>
- Provider/GitHub status: success/HOLD
- Deployment id: <id if available>
- origin/main matches local SHA: PASS/HOLD
- Working tree: clean/dirty with reason

## Production verification
- /: PASS
- /important-route: PASS
- legacy redirects: PASS/HOLD/not applicable
- downloads/resources: PASS
- browser smoke: PASS
- console errors: none/list
- www→apex or apex→www: PASS/HOLD

## Safety gates
- Secrets scan: PASS
- Deploy-source scan: PASS
- No payment/social/provider/DNS mutation unless approved.
- Preview server stopped; port free.

Remaining owner gates:
- <only true remaining gates, e.g. social announcement, checkout enablement, public repo visibility>
```

## Pitfalls

- Do not conflate private deploy success with approval to make the source repo public.
- Do not report a provider preview URL as production unless user explicitly asked for preview-only.
- Do not treat a linked public starter-kit repo as verified until an unauthenticated probe works.
- Do not leave preview/dev servers running after closeout; verify the exact port listener is gone/free.
- If production custom domain is stale while provider preview is correct, report split verdict instead of PASS.
