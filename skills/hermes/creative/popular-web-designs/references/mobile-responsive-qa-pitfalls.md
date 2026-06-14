# Mobile Responsive QA Pitfalls

Use this reference when designing or modifying landing pages with long editorial copy, pill CTAs, dense nav labels, or split product/service positioning.

## Session-derived lessons

- **Vision QA is valuable, but screenshot method matters.** A raw Chrome CLI screenshot at a small `--window-size` can visually crop a page in ways that look like mobile clipping. Verify with a real browser/mobile-emulation check before treating the screenshot as final truth.
- **Do not ignore vision failures.** If vision review reports clipped text/buttons, either prove it is a screenshot artifact with DevTools/mobile metrics or fix the CSS before delivery.
- **Long consultancy/product language breaks mobile first.** Eyebrow labels, large serif headlines, fine print, and pill CTAs need explicit wrapping rules.
- **Use CSS hardening for marketing pages with long copy:**
  - constrain containers with `max-width: 100%` and `min-width: 0`;
  - wrap hero eyebrow rows with `flex-wrap: wrap`;
  - remove decorative flex divider lines on narrow mobile if they compete with text;
  - set long text to `overflow-wrap: anywhere` only within the themed page scope;
  - make mobile CTA groups single-column and buttons `width: 100%; white-space: normal`;
  - avoid relying only on `overflow-x: hidden`; find and constrain the child causing overflow.
- **QA both routes after adding site structure.** If a homepage gets split into product/service paths, test the homepage, the new service page, the existing product page, terms/legal page, and sitemap/link graph.
- **Local-only preview is the safe default.** For the user’s locked-down local machine/site work, use a loopback local server for QA. Do not open Cloudflare tunnels, deploy, push, or expose public preview links without explicit approval.

## Minimum verification pattern

1. Serve locally on loopback.
2. Run static checks: missing local links, sitemap XML parse, `git diff --check`, and secret-shaped string scan.
3. Browser-check desktop pages for title, key text, console errors, and horizontal overflow.
4. Browser-check mobile using actual mobile emulation/viewport metrics, not only a cropped screenshot.
5. Use vision QA screenshots as a design/layout review layer.
6. If vision and metric checks disagree, record the disagreement and resolve it before declaring mobile PASS.
7. Keep preview/test processes cleaned up during closeout.
