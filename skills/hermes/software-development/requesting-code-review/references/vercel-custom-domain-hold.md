# Vercel custom-domain HOLD after green deployment

Use this when a GitHub/Vercel deploy reports success but the public custom domain still serves old content.

## Trigger

- GitHub commit status says `Vercel: success` / `Deployment has completed`.
- The Vercel project URL or alias, for example `https://<project>.vercel.app`, serves the new build.
- The real production domain, for example `https://example.com`, still serves an older site, old title/copy, missing new routes, or stale redirects.

## Correct verdict

Do **not** report final launch PASS.

Label separately:

- local candidate: `GO` if checks passed;
- deploy source: `GO` if scans passed;
- private Git push: `GO/DONE` if repo stayed private and push succeeded;
- Vercel project URL: `GO` if the new build passes smoke there;
- production custom domain: `HOLD` until the real domain serves the new build;
- public GitHub visibility: keep its independent `GO/HOLD` label.

## Verification pattern

1. Check GitHub/Vercel status for the pushed SHA.
2. Probe the Vercel project URL/alias for required new markers and routes.
3. Probe the actual custom domain separately with cache-busting headers.
4. Compare titles/copy/routes, not only HTTP 200.
5. Verify legacy redirects on the custom domain, not only on the project alias.
6. Run blocker scans against served custom-domain HTML: old prices, local paths, credential shapes, internal agent names.

## Evidence to save

Save separate summaries for:

- `vercel_project_alias-final-summary.json`
- `production_custom_domain-final-summary.json`
- final GitHub commit status
- repo visibility after push
- rollback SHA/command

## Stop condition

If the custom domain is stale and fixing it requires Vercel domain/project/DNS/account mutation, stop and report HOLD unless user explicitly approves that provider/account mutation and credentials are already available.

If Vercel CLI has no credentials, do not attempt workaround mutation. Report the likely cause: the domain is attached to another Vercel project/deployment or old production surface.

## Rollback note

Rollback may be unnecessary when the production domain never moved. Still record source rollback:

```bash
git revert <new_sha>
git push origin main
```

Keep the previous SHA in the final packet.
