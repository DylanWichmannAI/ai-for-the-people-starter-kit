# Spec Kit Capability Pack Public Deploy — 2026-05-10

## Context

user first approved a **commit-only** gate for the this public AI library Spec Kit / optional spec-driven Capability Pack update. After local commits were created, user said simply:

```text
go
```

Because the prior closeout named the next approval gate as **push/deploy**, coordinator interpreted `go` narrowly as storefront push/deploy approval only. It did **not** authorize product ZIP rebuild, product delivery, payment/provider/checkout changes, DNS/provider settings, public email/DM/social sends, or service/gateway restarts.

## Reusable Pattern

Use this when user approves a public website deploy after a previous commit-only closeout.

1. Reconstruct the prior gate from the immediately preceding closeout: if the next gate was `push/deploy`, interpret a short approval like `go` as that gate only.
2. Re-run pre-push validation even if the commit already exists:
   - `git status --short --branch`
   - local HEAD / origin HEAD / ahead-behind
   - remote URL and repo visibility
   - `git diff --check HEAD~1..HEAD`
   - relevant syntax checks, e.g. `node --check script.js`
   - risky-copy / forbidden-phrase scans
   - gitleaks / secret-shape scan
   - explicit non-mutation check for product ZIPs when ZIP rebuild is still closed.
3. Push only the reviewed website branch to the connected remote.
4. Verify deployment status through the commit status/check-runs, not just `git push` success.
5. Verify production with cache-busted URLs and copy markers.
6. Browser-check homepage and product page for:
   - expected titles/H1s;
   - visible new offer/capability markers;
   - checkout/manual-delivery boundaries;
   - console errors;
   - horizontal overflow;
   - external script surprises.
7. Write a public-deploy closeout report and update handoff/product KB.
8. Report gates still closed.

## Marker Pitfall

Production marker checks must be exact enough to prove the new copy but not brittle enough to fail on harmless case/style variants. In this session, an initial check waited unnecessarily because it searched for:

```text
Optional spec-driven build guidance
```

while the live page contained the same phrase lowercased in sentence context:

```text
optional spec-driven build guidance
```

For buyer-copy deploy checks:

- Prefer checking multiple durable markers per page.
- Use case-insensitive matching for prose markers unless exact capitalization is the requirement.
- Keep exact matching for legal/payment/CTA strings when wording itself is the compliance boundary.
- If a single marker fails but HTTP 200 and other markers pass, inspect the live text before concluding deploy lag/failure.

## Session Facts

Website repo:

- `/path/to/your/workspace
- Remote: `git@github.com:your-org/your-domain.example.git`
- `_design-lab/` remained untracked/non-launch.

Deployed commit:

- Full SHA: `a3bb582d82b222e880d82e88f8a02315a8e0d08a`
- Short SHA: `a3bb582`
- Message: `feat: add optional spec-driven offer guidance`
- Commit status: `success / Vercel / Deployment has completed`
- Final website state: `## main...origin/main`, ahead/behind `0 0`

Verified production URLs:

- `https://your-domain.example/?v=a3bb582`
- `https://your-domain.example/index.html?v=a3bb582`
- `https://your-domain.example/mac-ai-operator-setup-kit.html?v=a3bb582`
- `https://your-domain.example/terms.html?v=a3bb582`
- `https://www.your-domain.example/mac-ai-operator-setup-kit.html?v=a3bb582`

Verified live markers:

- optional spec-driven build guidance
- Optional spec-driven build workflow pack
- Optional Spec-Driven Build Pack
- Do I get Spec Kit software?
- Spec Kit/Specify CLI and related GitHub tooling remain third-party
- No embedded checkout
- third-party tools are not sold/sublicensed/endorsed/warranted/supported as this public AI library software

Product repo remained separate:

- Product commit: `3ea47b824f40b6e8da0a08a3adde6afd76803a24` (`feat: add spec-driven capability pack`)
- No buyer ZIP rebuilt.
- No product ZIP delivered.
- Active buyer-pack source folders remained editable and unzipped.

## Gates Preserved

Still require separate user approval:

- product ZIP rebuild/freeze;
- paid buyer delivery;
- payment/provider/checkout route changes;
- public/social/email/DM sends;
- DNS/provider settings changes;
- gateway/service restarts.
