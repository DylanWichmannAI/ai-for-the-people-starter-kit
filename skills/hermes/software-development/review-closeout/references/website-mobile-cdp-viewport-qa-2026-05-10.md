# Website mobile CDP viewport QA — 2026-05-10

## Why this exists

During the this public AI library Consultancy website lane build, Chrome CLI screenshots at `--window-size=390,...` appeared horizontally clipped. A direct viewport probe showed Chrome's screenshot path could render at a practical minimum width around 500px and crop the image down to the requested 390px, creating a false visual failure.

True mobile verification used Chrome DevTools Protocol (CDP) with `Emulation.setDeviceMetricsOverride` and direct DOM metrics instead of trusting the saved screenshot alone.

## Reusable lesson

When mobile screenshots show clipping but the cause is unclear:

1. Treat the screenshot as a visual clue, not proof.
2. Run DOM-level viewport checks under true CDP mobile emulation.
3. Require these metrics for each checked page/width:
   - `innerWidth == requested width`
   - `document.documentElement.scrollWidth <= innerWidth + 1`
   - `document.body.scrollWidth <= innerWidth + 1`
4. Check buyer-relevant widths, at least `390`, `430`, and desktop `1280`; for stricter launch gates also check `375` and `320` when design supports them.
5. If CDP metrics are clean but screenshot still looks cropped, report the screenshot path as inconclusive/false-positive-prone and rely on CDP DOM metrics plus browser visual inspection.
6. If CDP metrics fail, identify offscreen bounding rect offenders and patch CSS/markup before commit/deploy.

## this public AI library session evidence shape

The this public AI library Consultancy closeout used:

- local static server on `127.0.0.1:8026`
- headless Chrome CDP on `127.0.0.1:9230`
- pages: `index.html`, `dw-ai-consultancy.html`, `mac-ai-operator-setup-kit.html`, `terms.html`
- widths: `390`, `430`, `1280`
- result: all checked pages had `scrollWidth == innerWidth` and `bodyScrollWidth == innerWidth`; no horizontal overflow.

## Pitfalls

- Do not retry a hanging CDP script blindly; simplify the probe or switch implementation language.
- Kill local preview/CDP processes after QA.
- Do not push/deploy from QA success unless the push/deploy gate was explicitly approved.
- Keep screenshot-based vision QA useful for hierarchy/readability, but do not let screenshot cropping override DOM viewport evidence.
