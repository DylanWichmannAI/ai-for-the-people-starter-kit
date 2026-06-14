# Business Product Launch to First Sale — 2026-05-08

## Context

user turned lived AI-agent stack pain into a first digital product: AI Agent Starter Blueprint. coordinator built the local product bundle, website landing pages, launch ops, then pushed only a Stage 1 public website deploy after explicit approval.

This reference captures the reusable pattern for future business/product lanes.

## Pattern: local product before public launch

For a new sellable digital product, keep these as separate gates:

1. **Local product build** — buyer pack, seller kit, delivery assets, terms/refund language.
2. **Local verification** — gitleaks, risky-claim scan, internal-path/stack scan, ZIP/PDF integrity, mobile/static checks.
3. **Launch ops layer** — first-sale checklist, fulfillment SOP, payment setup copy, customer tracker, support/refund macros, launch scripts, post-launch retro.
4. **Public Stage 1** — push/deploy website only; verify public URLs and mobile; no payment/social/email yet.
5. **Public Stage 2** — create or confirm payment/manual invoice route; update CTA only after approval.
6. **Public Stage 3** — publish/send first CTA only after separate approval; fulfill manually.
7. **Automation later** — automate delivery/CRM only after at least one real buyer completes the manual loop.

## Launch ops files that made the product operational

A product is not first-sale-ready until it has an operating layer, not only a PDF/ZIP. Useful files:

- `LAUNCH-OPS/00-FIRST-SALE-CHECKLIST.md`
- `LAUNCH-OPS/01-ORDER-FULFILLMENT-SOP.md`
- `LAUNCH-OPS/02-MANUAL-PAYMENT-LINK-SETUP.md`
- `LAUNCH-OPS/03-FIRST-10-CUSTOMER-TRACKER.csv`
- `LAUNCH-OPS/04-LAUNCH-DAY-SCRIPT.md`
- `LAUNCH-OPS/05-SUPPORT-AND-REFUND-MACROS.md`
- `LAUNCH-OPS/06-PUBLIC-LAUNCH-GATE.md`
- `LAUNCH-OPS/07-POST-LAUNCH-RETRO.md`
- `LAUNCH-OPS/08-AB-TEST-LEDGER.csv`
- `LAUNCH-OPS/09-FIRST-UPSELL-OFFER.md`
- `LAUNCH-OPS/10-TODAY-ONLY-LAUNCH-RUNBOOK.md`

## Verification checks

Before committing or launching:

- `git diff --check`
- gitleaks redacted scan: report count only, never raw values
- risky phrase scan for unsupported claims: guaranteed earnings, passive income, fully autonomous, replace staff, team-of-10 claims, internal A/B text
- buyer-facing internal path/stack scan: `/path/to/your/workspace `/sessions/`, private stack names, `.hermes`, `.agent gateway`, local infra labels
- `unzip -t` on delivery ZIPs
- PDF metadata/sanity when possible
- website link/anchor check
- production HTTP 200 checks after deploy
- public copy scan after deploy, not only local scan

## Mobile verification workaround

Chrome CLI screenshots can hang or reuse stale profile/viewport state on the user's local machine. If isolated headless screenshots time out, use Chrome DevTools Protocol directly:

1. Launch temporary headless Chrome with `--remote-debugging-port=<port>` and a temp profile.
2. Use an existing `/json` page target if `/json/new?...` returns HTTP 405.
3. Apply `Emulation.setDeviceMetricsOverride` for 390, 375, and 320 widths.
4. Navigate to the production/local URL with a cache-busting query.
5. Evaluate:
   - `window.innerWidth`
   - `document.documentElement.scrollWidth`
   - `document.body.scrollWidth`
   - offenders whose bounding rect crosses viewport edges
   - absence of internal A/B text
6. Kill the temporary Chrome process and verify the debug port is no longer listening.

Passing signal:

- `scrollWidth == viewport width`
- `bodyScroll == viewport width`
- `offenderCount == 0`

## Approval language used

Stage 1 approval phrase:

```text
APPROVE PUBLIC LAUNCH STAGE 1: push website and verify deploy only. No payment/social/email yet.
```

Stage 2 approval phrase:

```text
APPROVE PUBLIC LAUNCH STAGE 2: create or confirm manual payment route and update CTA if needed. No social/email send yet.
```

Full public launch phrase:

```text
APPROVE PUBLIC LAUNCH: push website, deploy, set payment link, and prepare first post. Ask before any social/email send.
```

## Pitfalls

- Do not treat “go” as blanket approval if the prior message framed a narrower stage; inherit the latest explicit gate scope.
- Do not automate delivery before one real manual sale.
- Do not include seller-kit files inside buyer ZIPs.
- Do not expose internal A/B test labels or validation language on public pages.
- Do not let a product ship without terms/refund/no-outcome language.
- Do not report public readiness from local-only verification; verify production URLs after deploy.
