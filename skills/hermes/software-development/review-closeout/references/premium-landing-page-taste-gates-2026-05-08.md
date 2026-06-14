# Premium landing page taste gates — 2026-05-08

Use when user asks coordinator to review a landing page that is supposed to feel premium, human-designed, creator-grade, or "mind-blowing." Technical deployment proof is necessary but not sufficient.

## Failure pattern captured

A static landing-page polish passed technical checks and production marker checks (`theme-ink`, `200`, clean console), but user opened it and correctly judged it as unchanged/generic AI slop. The miss was treating implementation markers as design proof and saying "live on your-domain.example" without distinguishing root/homepage vs sales subpages.

Later, a stronger Lab 3 editorial direction was accepted visually, but push was held because a real desktop overflow existed: at 1280px, `scrollWidth=1347`, caused by the hero `.pack-doc` fan extending ~67px past the viewport. Saved full-page screenshots looked good, but live browser/DOM inspection exposed the bug.

A second false-positive appeared during review: full-page screenshots and static vision analysis suggested blank/placeholder sections, but the page used `.reveal` elements driven by `IntersectionObserver`. The content existed and became visible only after real scrolling to each section. Do not fail or pass based on a single capture; scroll through the page, then check `.reveal.is-visible` counts and section text at the actual viewport positions. Conversely, do not accept a builder's "all reveals fired" claim without DOM proof.

A reusable CDP audit script is packaged at `scripts/premium_landing_page_audit.mjs`. Use it when Chrome remote debugging is available to check widths, overflow, console errors, reveal completion, and final CTA/footer presence.

## Required taste gate

For premium visual work, return `PASS`, `HOLD`, or `FAIL` based on actual buyer-visible pages, not only diff markers.

Check these dimensions:

- **Art direction:** page should not look like a default Linear/Vercel/Cursor/Resend clone unless that is explicitly the chosen direction.
- **Product tangibility:** show the product artifacts (docs, ZIP, worksheets, sprint tracker, safety rules), not just descriptions.
- **Motion with narrative:** motion should explain or assemble the product; reveal fades and magnetic hovers alone do not count as premium motion.
- **Hierarchy variation:** avoid card soup where every section is the same card surface.
- **Human specificity:** founder voice, real constraints, and concrete mistakes beat generic SaaS proof blocks.
- **Conversion clarity:** price, refund, manual checkout/delivery, and no-outcome promise must remain visible and legible.
- **Anti-slop scan:** reject generic dark grid + blue glow + glass cards if it lacks a distinct reason to exist.

## Root/subpage verification rule

Never report "live on the website" without naming exact public URLs and page roles:

- root/homepage (`https://your-domain.example/`)
- sales subpage (`/agent-blueprint.html`)
- story/canonical sales subpage (`/agent-blueprint-story.html`)

If only subpages changed, say the homepage/root is unchanged. If a homepage connector is approved, exact-stage `index.html` only and then verify root HTML links plus browser click-through to the target story page.

## Visual + DOM verification recipe

Use both screenshot taste review and DOM checks:

```js
({
  url: location.href,
  title: document.title,
  themeInk: document.body.classList.contains('theme-ink'),
  h1: document.querySelector('h1')?.innerText,
  sw: document.documentElement.scrollWidth,
  cw: document.documentElement.clientWidth,
  iw: innerWidth,
  overflow: document.documentElement.scrollWidth > document.documentElement.clientWidth + 1,
  over: Array.from(document.querySelectorAll('body *')).map(el => {
    const r = el.getBoundingClientRect();
    return {
      tag: el.tagName,
      cls: String(el.className),
      text: (el.innerText || '').slice(0, 60),
      left: Math.round(r.left),
      right: Math.round(r.right),
      overR: Math.round(r.right - innerWidth),
      overL: Math.round(-r.left)
    };
  }).filter(x => x.overR > 1 || x.overL > 1).slice(0, 10)
})
```

Run overflow checks for both edited pages at:

- mobile: 320, 375, 390, 430
- desktop/tablet: 1024, 1280, 1366, 1440

If Chrome DevTools Protocol is available on `127.0.0.1:9222`, prefer the packaged script:

```bash
node /path/to/your/workspace \
  http://127.0.0.1:8000/agent-blueprint.html \
  http://127.0.0.1:8000/agent-blueprint-story.html
```

The script scrolls through each page to trigger `IntersectionObserver` reveals before measuring final CTA/footer presence. If it times out or CDP is unhealthy, fall back to targeted browser-console checks and label any missing evidence as unverified.

Do not rely on `overflow-x:hidden` as the primary fix; locate the source. For hero document-fan art, acceptable fixes include scaling the stage at medium desktop widths, reducing fan offsets/card widths, or clipping only the art region if the visual remains intentional.

## Common HOLD reasons

- Homepage/root still points to the old page while claiming the whole site changed.
- Page is a static reskin with generic dark SaaS cards and no product tangibility.
- Motion is decorative only.
- Saved screenshots look good but live DOM has horizontal overflow or right-edge gutters.
- Full-page screenshot implies blank sections; verify with scroll/DOM before deciding, but HOLD if the browser-visible page actually has empty placeholder sections.
- Reveal-on-scroll elements remain `opacity: 0` after being scrolled into view, or `.reveal.is-visible` counts do not reach the expected total after a full scroll pass.
- Saved mobile screenshot appears to cut off before final CTA/footer; verify by DOM at page bottom (`final-cta`, footer text, delivery steps) before calling it a blocker, because screenshots can be stale/cropped.
- Small contrast bugs on CTAs, especially price/buy buttons.
- Headline line breaks/hyphenation make key words look broken.

## Output style under user frustration

When user is angry about design/protocol failure:

- acknowledge the miss plainly;
- do not defend technical success;
- verify the exact buyer-visible route immediately;
- give the next safe approval phrase/prompt;
- avoid padded explanations.
