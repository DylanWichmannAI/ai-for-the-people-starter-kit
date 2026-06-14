# Staged Public Launch for Digital Products

Use this when user has a locally built digital product/landing page and asks to keep going toward launch.

## Core principle

Do not jump from local product build to full public launch automation. Move through explicit gates:

1. **Stage 1 — storefront live only**
   - Push/deploy the website commit.
   - Verify public URLs, links, mobile layout, and truth-safe copy.
   - Do not create/edit payment provider products.
   - Do not post/send/email/DM.

2. **Stage 2 — manual checkout route**
   - Prefer manual founder checkout before automated delivery.
   - CTA can be `Request founder checkout` or `Email BLUEPRINT for checkout`.
   - Mailto route should make buyer intent explicit: price, manual payment link/invoice, ZIP delivery after payment, no outcome promises.
   - Verify domain email DNS/MX when email is the checkout path.
   - Still do not post/send/email/DM.

3. **Stage 3 — distribution prep**
   - Prepare first post, DM scripts, reply macros, and fulfillment SOP for user review.
   - Do not send/post until user approves exact final text.

4. **Stage 4 — first sale manually**
   - user confirms payment manually.
   - Deliver ZIP manually.
   - Track first buyer and 48-hour feedback.
   - Automate only after manual sale path is proven.

## Verification bundle

Before/after each public website push:

- `git status --short --branch`
- verify upstream and remote owner/visibility when relevant
- `git diff --check`
- gitleaks scan with redaction
- local link/anchor scan
- public HTTP 200 for target pages after deploy
- browser sanity: title, CTA, legal link, no internal validation copy
- risk phrase scan: no guaranteed earnings, passive income, fully autonomous, replace staff, team of 10, internal A/B text, incomplete seller placeholders
- production mobile metrics at 390/375/320 widths: `scrollWidth == viewport`, `offenderCount == 0`
- cleanup any temporary headless Chrome/CDP verifier process and confirm the port is closed

## CDP mobile fallback

If Chrome screenshot CLI hangs or cached profile screenshots lie, use a temporary headless Chrome with DevTools Protocol on a local debugging port and query DOM layout metrics directly.

Expected pass evidence:

```text
width=390 scrollWidth=390 bodyScroll=390 offenderCount=0
width=375 scrollWidth=375 bodyScroll=375 offenderCount=0
width=320 scrollWidth=320 bodyScroll=320 offenderCount=0
```

Also assert the current CTA/copy is present and internal A/B text is absent.

## Manual checkout copy pattern

Buyer-facing CTA copy should be clear but low-risk:

```text
Request founder checkout
```

Mailto body pattern:

```text
Please send the manual payment link or invoice for the $49 AI Agent Starter Blueprint Founder Version. I understand this is a digital product with manual ZIP delivery after payment and no outcome promises.
```

Page explanation pattern:

```text
Manual email checkout: request access, receive payment link or invoice, then get the ZIP after payment.
```

## Red lines

Without explicit stage approval, do not:

- create or edit payment-provider products/links
- upload buyer ZIP to a third-party checkout/delivery platform
- send email or DM
- publish social posts
- imply instant checkout or automatic delivery before it exists
- add revenue/passive-income/result promises

## Handoff content

Record:

- approval phrase and interpretation
- commit hash pushed
- repo clean/remote head verification
- live URLs checked
- mobile metrics
- risk/secret/link scan results
- what was not crossed
- exact next approval gate
