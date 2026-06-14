# this public AI library Consultancy Live Deploy — 2026-05-10

## Trigger

user approved the narrow gate: `go deploy this public AI library consultancy`.

Scope was only the already-reviewed website commit:

- repo: `/path/to/your/workspace
- commit: `ab7be800c1c63094b17721cf509a8ff8bb991843`
- route: existing GitHub → Vercel production path

## Boundary kept

Closed gates:

- no payment/provider mutation
- no DNS mutation
- no product ZIP rebuild or paid-buyer delivery
- no public posts/DMs/emails
- no gateway/service restart
- no tunnel/database/cron mutation

## Preflight pattern

Before push:

1. Verify repo status and exact HEAD equals the approved commit.
2. Verify remote URL and private visibility.
3. Verify ahead/behind state.
4. Re-run deterministic checks: local links, secret-shape/secret-pattern scan, sitemap XML parse, `git diff --check`, JS syntax if relevant.
5. Verify the changed-file set matches the approved deploy allowlist.

Do not broaden `go` into other gates.

## Push/deploy pattern

1. `git push origin main` only after preflight passes.
2. Fetch `origin/main` and verify local/origin SHA equality plus ahead/behind `0 0`.
3. Check provider status for the exact commit, but do not trust provider status alone.
4. Prove production with cache-busted URLs and durable marker checks.

## Live verification markers

Cache-busted checks used URLs like:

- `https://your-domain.example/?v=ab7be80`
- `https://your-domain.example/index.html?v=ab7be80`
- `https://your-domain.example/dw-ai-consultancy.html?v=ab7be80`
- `https://your-domain.example/mac-ai-operator-setup-kit.html?v=ab7be80`
- `https://your-domain.example/terms.html?v=ab7be80`
- `https://your-domain.example/sitemap.xml?v=ab7be80`

Durable markers checked:

- homepage: `this public AI library Solutions`, `this public AI library Consultancy`, `organization-wide employee rollout`
- consultancy page: `Organization Blueprint rollout`, `each employee gets their own AI operator workspace`, `team/org scope`
- product page: `dw-ai-consultancy.html`, `Consultancy`, `Mac AI Operator Setup Kit`, `$297`
- terms: `organization-wide Blueprint/team rollout`, `single-buyer`, `written team/org scope`
- sitemap: `dw-ai-consultancy.html`

Pitfall: `www.your-domain.example` returned HTTP `308` in Python `urllib`; verify it separately with `curl -L` and confirm the effective canonical URL plus markers.

Pitfall: if a marker fails because of exact phrase/case (`this public AI library Consultancy` vs nav label `Consultancy`), inspect live/source text before treating it as deployment failure.

## Browser QA pattern

Use browser checks on the live site:

- root/homepage
- consultancy page
- product page
- terms

Verify:

- title expected
- required content markers present
- `documentElement.scrollWidth <= innerWidth`
- `body.scrollWidth <= innerWidth`
- no console/JS errors
- external scripts remain expected only, e.g. local `script.js`
- no unexpected payment/provider scripts such as Stripe/PayPal/Calendly

## True mobile viewport QA

Run Chrome DevTools Protocol emulation rather than relying on Chrome CLI screenshots when horizontal clipping is disputed.

Widths used:

- `390`
- `430`
- `1280`

Checks:

- `innerWidth` equals requested width
- `document.documentElement.scrollWidth == innerWidth`
- `document.body.scrollWidth == innerWidth`
- no risky provider resources

Pitfall: product-page desktop nav includes `Consultancy`, but narrow mobile CSS hides nav links by design. On mobile, a missing nav text marker on the product page is not a failure if the page loads and overflow checks pass.

## Closeout pattern

After live verification:

1. Kill test Chrome/CDP or preview processes.
2. Verify no tracked process leftovers.
3. Verify repo final state:
   - website `main...origin/main`, ahead/behind `0 0`
   - only known non-launch untracked files remain, if any
4. Update coordinator handoff/KB from `pending deploy` to `deployed/live`.
5. Update durable memory if the public-live commit changed.
6. Final report should be compact: deployed commit, URLs, checks passed, gates kept closed, current repo state.
