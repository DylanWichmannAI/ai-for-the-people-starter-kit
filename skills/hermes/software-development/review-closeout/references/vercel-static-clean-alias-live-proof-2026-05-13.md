# Vercel Static Site Clean Routes + Legacy Alias Proof — 2026-05-13

## Trigger

user approved continuing from a local this public AI library website/product closeout into live website push/deploy verification.

The website was a static HTML repo deployed through Vercel. Product/public copy had already been scrubbed and committed locally.

## What failed

Initial live proof showed:

- `.html` URLs worked.
- Main new clean routes like `/mac-ai-operator-setup-kit` were made to work after adding `cleanUrls`/rewrites.
- Some older clean aliases that existed in the prior Vercel config still returned `404` after the new deploy:
  - `/dw-ai-solutions`
  - `/solutions`
  - `/consultancy`

Important: a route existing in `vercel.json` was not enough proof. Live `curl -LIs` and browser/content checks were required.

## Safe fix pattern

For static Vercel sites with important legacy aliases, use a belt-and-suspenders pattern:

1. Preserve existing Vercel settings when editing `vercel.json`.
   - Do not overwrite `buildCommand`, `outputDirectory`, `installCommand`, `framework`, existing redirects, or old rewrites unless intentionally removing them.
   - Compare `git show HEAD:vercel.json` against working diff before commit.
2. Add `cleanUrls: true` and explicit route rewrites for current buyer-facing routes.
3. For legacy aliases that still 404 in production, add tiny static alias files:
   - `dw-ai-solutions.html` → meta refresh/canonical to `/mac-ai-operator-setup-kit`
   - `solutions.html` → meta refresh/canonical to `/mac-ai-operator-setup-kit`
   - `consultancy.html` → meta refresh/canonical to `/dw-ai-consultancy`
   - `build.html` → meta refresh/canonical to `/`
4. Validate before commit:
   - `python3 -m json.tool vercel.json`
   - `git diff --check`
   - local HTML parser over all top-level `.html` files
   - no missing local refs
   - no visible `.html` hrefs unless intentionally required
   - internal/public forbidden-name scan
   - high-confidence secret-shape scan
5. Exact-stage only reviewed website files; do not stage unrelated design-lab/untracked material.
6. Push only after remote/visibility/branch are verified.
7. Wait for GitHub/Vercel commit status success via `gh api repos/<owner>/<repo>/commits/<sha>/status`.
8. Prove live production with cache-busted URLs:
   - bare root and `www`
   - canonical product route
   - legacy aliases
   - terms/privacy
   - old `/build` redirect/alias if linked historically
9. Browser-click root/front-door journey, not only direct subpage URLs.
10. Run mobile viewport DOM proof with Chrome CDP if available:
    - `innerWidth`
    - `documentElement.scrollWidth`
    - `body.scrollWidth`
    - bounding-rect overflow offenders

## Verification outputs that mattered

Final production proof checked all of these routes returned `200`:

```text
https://your-domain.example/
https://www.your-domain.example/
https://your-domain.example/mac-ai-operator-setup-kit
https://your-domain.example/dw-ai-solutions
https://your-domain.example/solutions
https://your-domain.example/agent-blueprint
https://your-domain.example/agent-blueprint-story
https://your-domain.example/dw-ai-consultancy
https://your-domain.example/consultancy
https://your-domain.example/privacy
https://your-domain.example/terms
https://your-domain.example/build
```

Final live-content proof included:

```text
public internal-name hits: 0
.html visible link hits: 0
secret-shape hits: 0
mobile overflow at 390px: 0
```

## Pitfalls

- Do not claim deploy success just because Vercel is green. Vercel green means the build deployed, not that buyer-facing/legacy paths work.
- Do not treat `.html` URL success as clean-route success.
- Do not overwrite existing Vercel config when adding clean route support.
- Do not forget the root/front-door path; most buyers land on `/`, not a pasted product URL.
- If rewrites are unreliable for legacy aliases, static alias pages are a safe static-site fallback.

## Gates kept closed

Even after website push/deploy approval:

- no payment/provider setup;
- no DNS mutation;
- no product ZIP freeze;
- no public social/email send;
- no gateway restart;
- no remote mutation of family pilot’s machine.
