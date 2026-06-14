# Cash-Recovery Bank/Email Access Gate — 2026-06-08

Use this when user wants coordinator/Hermes to access banking/email so cash-recovery work can be done for him.

## Durable lesson

Tax readiness does not authorize credential custody or financial account control. For cash-recovery lanes, the safe automation boundary is:

- email: read/search is acceptable if already OAuth-authenticated with narrow scopes or explicitly gated by user;
- banking: prefer owner-exported statements, not shared logins;
- outward actions: draft only unless user approves a specific send/call/account action.

## Safe email pattern

1. Check whether Gmail/Workspace is already authenticated without reading token files.
2. Prefer read-only scopes for receipt/subscription/refund discovery.
3. If current token lacks send/modify scopes, call that out as a positive safety feature.
4. Gate phrase can be specific, e.g. `GO_EMAIL_READONLY_CASH_RECOVERY`.
5. After gate, search/read only billing-related evidence:
   - receipts, invoices, subscriptions, renewals;
   - refunds, rebates, warranties, recalls;
   - free trials, cancellations, support/billing disputes.
6. Extract merchant/date/amount/order/reference/deadline/evidence into local trackers.
7. Draft emails/scripts locally only.

Stop on:

- MFA/passkey/CAPTCHA/security challenge;
- OAuth scope expansion request;
- request to send/modify/delete/archive/unsubscribe without explicit approval;
- unrelated sensitive personal/legal/medical thread not clearly billing-related.

## Safe banking pattern

Default route: user logs into bank himself and exports CSV/PDF statements to a local dropzone. coordinator never receives bank passwords, OTPs, cookies, passkeys, recovery codes, or full card details.

Preferred exports:

- 12–24 months bank/card CSV;
- PDF only if CSV unavailable;
- fields: transaction date, merchant/description, amount, debit/credit, account/card nickname.

Acceptable future automation only if strongly scoped:

- read-only delegate/accountant access if bank supports it;
- credible read-only aggregator/export tool;
- no payment initiation, transfer authority, account opening, card controls, loan/credit applications, or MFA custody.

## User-facing default answer

Be blunt and practical:

- “Yes, but safe version.”
- “No bank passwords in Telegram. No OTPs. No full banking login custody.”
- Give the exact gate for email read-only work.
- Give the local path/dropzone for bank exports.
- State what coordinator will and will not do.

## Red lines

- no bank credentials in chat;
- no OTP/passkey/cookie/token handling;
- no money movement;
- no payment/provider/account mutation;
- no email send/delete/archive/modify without specific approval;
- no crons/daemons for financial inbox/banking sweeps by default;
- no public upload.
