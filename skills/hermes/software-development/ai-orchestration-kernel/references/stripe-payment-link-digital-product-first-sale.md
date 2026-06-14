# Stripe Payment Link + Manual Delivery for First Digital-Product Sale

Captured from the user's AI Agent Starter Blueprint launch flow.

## Trigger

Use this reference when user has a sale-ready digital product and asks how buyer payment, bank routing, Stripe, and delivery should work.

## Current best first-sale pattern

Use **Stripe Payment Link + manual ZIP delivery** before building checkout/delivery automation.

Flow:

1. Buyer requests checkout from the live product page or the user's post/DM.
2. user sends/uses a Stripe Payment Link or Stripe invoice.
3. Buyer pays.
4. Stripe records the payment and sends receipt depending on settings.
5. user verifies payment in Stripe dashboard.
6. user manually emails the buyer-only ZIP.
7. user logs buyer in the first-customer tracker.

Do not automate file delivery, CRM sync, or fulfillment before at least one real manual sale proves the loop.

## Bank/payout truth

A Payment Link usually does **not** choose the destination bank account. Money flows:

`buyer payment → Stripe balance → Stripe account payout bank`

The bank account is selected/verified in Stripe account payout settings. If user says proceeds must land in a particular account:

- user must enter bank details directly in Stripe; agents must not receive or paste bank details.
- Confirm the correct payout account/currency/schedule inside Stripe before sharing the link.
- Do not ask user to paste account numbers, routing numbers, IBANs, cards, screenshots with bank details, or Stripe secrets into chat.

## Stripe Payment Link fields for this product class

Product name:

```text
AI Agent Starter Blueprint Founder v0.1
```

Price:

```text
$49 USD
```

Description:

```text
A beginner-safe blueprint and template pack for planning and manually testing one useful AI-assisted workflow. Includes PDF, editable templates, prompt pack, source-of-truth folder template, 7-day tracker, and troubleshooting guide.
```

Delivery note:

```text
Digital ZIP delivered by email after payment during founder launch.
```

Refund note:

```text
7-day refund window for the digital product if it is not useful or you bought it expecting something else. Duplicate or accidental purchases are refunded.
```

Disclaimer:

```text
Educational digital product. No revenue, customer, saved-hours, automation, or business-result promises. Buyer is responsible for reviewing outputs and protecting private data.
```

## Website CTA update gate

Only after user provides the **public** Stripe Payment Link, update product CTAs from email checkout to direct checkout. Never use or request Stripe API keys for this simple case.

Exact safe approval pattern:

```text
APPROVE STRIPE CTA UPDATE: here is the public payment link: [LINK]
```

Then:

1. Verify link opens and shows correct product/price/trust copy.
2. Patch website CTA only.
3. Run gitleaks, link/risk scans, diff check.
4. Commit exact files.
5. Push/deploy only if that gate is approved.
6. Verify production page and mobile overflow.

## Delivery file rules

Send only the buyer ZIP/PDF package, not seller/internal directories.

Good:

- `DIST/<product-name>.zip`
- optional buyer PDF

Never send:

- `SELLER-KIT/`
- `LAUNCH-OPS/`
- source repo
- internal review packets
- social/DM scripts
- manifests unless intentionally included

## Posting owner split

If user says he will handle posting, coordinator should treat posting/DM/email sending as user. coordinator may prepare/review copy only if asked, but should focus on payment/delivery readiness unless user explicitly reopens the send/post gate.

## Verification checklist

- [ ] Stripe account payout bank/currency/schedule confirmed by user inside Stripe.
- [ ] Payment Link product name and price match site.
- [ ] Delivery/refund/no-outcome copy present.
- [ ] Payment Link is public link only; no API keys or bank details handled by coordinator.
- [ ] Buyer ZIP integrity and seller/internal scan pass.
- [ ] Live product page CTA matches current checkout route.
- [ ] After first sale, payment verified before ZIP delivery.
