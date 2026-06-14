# Public starter-kit containment pattern — 2026-06-13

Use when user asks for a public starter kit, workbook, curriculum repo, or AI-for-beginners tool pack.

## Containment architecture

Prefer two surfaces:

1. **Website/book repo** — public overview, pages, and downloadable resource library.
2. **Starter-kit repo** — cloneable hands-on workbook/toolbox with docs, tracks, templates, examples, optional public skills, and verification scripts.

This prevents the website repo from becoming a mixed curriculum/tooling monolith, and prevents day-one users from thinking Hermes/agent tooling is required.

## Project packet requirement

Leave a Desktop packet with:

- canonical repo path;
- Desktop path;
- architecture decision;
- current status;
- red lines;
- final readiness report path;
- exact owner approval phrase if publication is next.

## Closeout rule

For public starter-kit work, final status should explicitly separate:

- local/source readiness;
- pilot gate;
- public GitHub gate;
- website/deploy/linking gate;
- social/announcement gate;
- paid conversion/payment/pricing/legal/privacy gate.

Never treat local repo PASS as permission to push, publish, deploy, link from the site, or announce.
