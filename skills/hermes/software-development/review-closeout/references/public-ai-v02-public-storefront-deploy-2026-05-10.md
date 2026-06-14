# this public AI library v0.2 Public Storefront Deploy — 2026-05-10

## Context

user approved the exact gate:

```text
APPROVE V0.2 WEBSITE COMMIT/PUSH/DEPLOY: commit the reviewed local v0.2 website changes, push to the private/connected website repo remote, and deploy through the existing website route only. Do not change DNS, payment providers, product ZIPs, or send/post anything.
```

This was a storefront-only publish gate for `/path/to/your/workspace It did not authorize DNS, payment/provider setup, product ZIP rebuild/delivery, public sends/posts, family pilot second-Mac setup, or gateway/service restarts.

## Reusable Pattern

1. Load the product/closeout skills and the prior local-stage reference before acting.
2. Treat the approval text as a narrow scope contract.
3. Preflight the repo directly:
   - `git status --short --branch`
   - current branch and upstream
   - `git remote -v`
   - remote visibility via `gh repo view --json visibility`
   - ahead/behind with `git rev-list --left-right --count HEAD...origin/main`
4. Re-run local validation before staging:
   - `git diff --check`
   - HTML local link/id/mailto validation
   - product/copy boundary checks
   - risky claim/provider scans
   - syntax checks such as `node --check script.js` when applicable
   - gitleaks on reviewed files and again on the repo before push
5. Exact-stage only the reviewed allowlist. Do not use `git add .` or `git add -A`.
6. Guard the staged set by comparing sorted staged paths to the approved allowlist and requiring exact equality.
7. Commit with a conventional message.
8. Push only the intended branch to the connected private remote.
9. Verify post-push:
   - local HEAD equals origin HEAD
   - ahead/behind is `0 0`
   - no staged files remain
   - untracked non-launch folders remain untracked
10. Verify the production route with cache-busting and real content markers, not just HTTP 200.
11. Browser-check the root and product page for title, CTA, external scripts, console errors, and overflow.
12. Verify forbidden gates were not crossed.
13. Update closeout report, handoff, and product KB with commit SHA, URLs, validations, and gates still closed.

## Exact Staging Allowlist Used

```text
agent-blueprint-story.html
agent-blueprint.html
index.html
mac-ai-operator-setup-kit.html
privacy.html
sitemap.xml
terms.html
```

`_design-lab/` stayed untracked and unstaged.

## Production URL Checks Used

Use cache-busting with the short commit SHA:

```text
https://your-domain.example/?v=<short-sha>
https://your-domain.example/index.html?v=<short-sha>
https://your-domain.example/mac-ai-operator-setup-kit.html?v=<short-sha>
https://your-domain.example/agent-blueprint.html?v=<short-sha>
https://your-domain.example/agent-blueprint-story.html?v=<short-sha>
https://your-domain.example/terms.html?v=<short-sha>
https://your-domain.example/privacy.html?v=<short-sha>
https://your-domain.example/sitemap.xml?v=<short-sha>
https://www.your-domain.example/?v=<short-sha>
https://www.your-domain.example/mac-ai-operator-setup-kit.html?v=<short-sha>
```

Marker verification matters:

- homepage title and v0.2 / `$297` markers;
- product page title, `$297`, manual founder checkout subject, no-done-for-you, no embedded checkout;
- v0.1 pages still clearly legacy / `$49`;
- terms have v0.2, 7-day guarantee, single-buyer license;
- privacy has POPIA/manual-checkout/digital-product markers;
- sitemap includes v0.2 and legacy page URLs.

## Browser Checks

For the root and v0.2 page:

- `document.title`
- `h1` text
- count and subjects of `mailto:` CTAs
- `$297` marker
- `No embedded checkout`
- no done-for-you and no credential-handling boundary markers
- no resale and 7-day satisfaction markers
- external script count is `0`
- console/JS errors are `0`
- 1280px horizontal overflow is false

## Closeout Facts from This Session

- Commit: `f9ef63cb1aeed2f1a2b8259d3c511e5f17268670`
- Short SHA: `f9ef63c`
- Commit message: `feat: add Mac AI Operator v0.2 website`
- Remote: `git@github.com:your-org/your-domain.example.git`
- Visibility: `PRIVATE`
- Final repo state: `## main...origin/main` plus `?? _design-lab/`
- Ahead/behind: `0 0`
- Verdict: `PASS / PUBLIC STOREFRONT DEPLOYED / PAYMENT + PRODUCT ZIP + PUBLIC SEND STILL GATED`

## Pitfalls

- Do not call a production deploy complete from HTTP 200 alone; check live copy markers and browser state.
- Do not include non-launch design experiments like `_design-lab/` just because they are in the working tree.
- Do not let a storefront deploy implicitly authorize payment setup, product ZIP rebuild, public sends, or DNS changes.
- Do not let old closeout wording like `NOT PUBLIC` remain as the headline after a successful deploy; update the status while preserving the historical local-stage section.
- Do not skip the product ZIP non-mutation check when the approval explicitly says not to change product ZIPs.
