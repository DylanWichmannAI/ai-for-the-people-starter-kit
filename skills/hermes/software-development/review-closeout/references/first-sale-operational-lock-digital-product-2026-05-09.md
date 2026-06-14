# First-sale operational lock for digital products — 2026-05-09

## Trigger

Use this pattern when user asks to make a digital product “100% operational,” “locked in,” or ready for first paid buyers.

The key lesson: product content readiness is not the same as commercial operating readiness. Lock the sale loop without crossing owner-gated live surfaces.

## Boundary model

Allowed without extra approval when already in the local product lane:

- local product/source/docs edits;
- local buyer ZIP build scripts;
- local validation scripts;
- local order/refund/support templates;
- local custody bundle creation;
- local commits after exact-stage validation;
- staging-only website/legal/payment packets.

Still approval-gated:

- payment/provider mutation;
- live website deploy or CTA change;
- DNS/email/provider/account settings;
- public posts, DMs, email sends;
- pushes/remotes;
- service restarts;
- reading/printing secrets.

## Operational lock checklist

Before declaring first-sale readiness, require these artifacts or equivalents:

1. **Pre-payment acceptance**
   - Buyer-facing agreement before money changes hands.
   - Covers self-serve nature, no done-for-you setup, no outcome promises, no resale/redistribution/white-label, refund window, support scope, third-party account responsibility.

2. **Payment owner gate**
   - user chooses/approves actual payment route.
   - coordinator may prepare copy/checklists, but does not configure provider or publish payment links without explicit approval.

3. **Order/refund tracking**
   - Order tracker template with order ID, buyer, email, price, payment status, purchase date, refund deadline, delivery status, ZIP filename, checksum, validation report, prepayment ack, support minutes, setup/refund status, notes.
   - Refund tracker template or fields sufficient to enforce guarantee dates.
   - Local real-buyer ledger must be ignored by git.

4. **Personalized delivery only**
   - Paid buyers receive a personalized ZIP, not a generic paid ZIP.
   - Include buyer name, buyer email, order ID, refund deadline, support email, no-resale pointer, start-here pointer.
   - Record exact checksum and validation report per buyer.

5. **Release validator**
   - ZIP integrity (`testzip`).
   - Required buyer docs present.
   - Forbidden internal dirs absent: seller kit, product ops, reports, website launch packet, `.git`.
   - Unsafe ZIP entry names rejected: absolute paths, backslashes, drive letters, `..`, empty path components.
   - Secret-shape scan over extracted ZIP: provider keys, GitHub tokens, JWT-like strings, DB URIs with creds, private key blocks, AWS access keys.
   - `gitleaks --no-git` on extracted ZIP when available.
   - Risky-claim scan: guaranteed income/revenue/customers/sales/results, passive income, hands-off business/income/automation, replace staff, AI employee, team-of-10 claims.
   - Legacy/internal stack-name scan where relevant.
   - Markdown link check.
   - Line-number contamination check.
   - Expected buyer/order present in `LICENSEE.txt`.

6. **Negative-path tests**
   - Builder rejects output path traversal (`../bad.zip`).
   - Builder rejects filenames outside the required product/order naming pattern.
   - Validator rejects malicious ZIP entries before extraction.
   - Ledger append refuses old-schema ledgers instead of silently writing mismatched rows.

7. **Support and delivery macros**
   - Delivery email.
   - Support replies for install confusion, credential safety, refund request, unsupported done-for-you asks, resale/update boundaries.
   - First-sale release checklist.

8. **Custody**
   - Local source custody bundle may be created, but label it local-only.
   - Do not treat local custody as offsite backup.
   - Do not push generated buyer ZIPs to GitHub.

9. **Website/legal staging packet**
   - Prepare v0.2 sales copy, terms, privacy, CTA/payment gates, deploy validation checklist.
   - Keep packet staging-only until user approves website/payment lane.
   - Public site may remain older v0.1 while v0.2 is manually sold.

## Packaging pitfalls found

- Do not block all paths containing `auth`; that can remove legitimate buyer-facing Claude/Codex auth setup docs. Block actual credential-adjacent filenames or stores (`auth.db`, `.env`, cookies, sessions, keys) instead.
- Do not block every filename containing `secret`; a buyer-facing educational doc such as `ACTIONS-AND-SECRETS.md` may be legitimate. Use secret-value scans and block actual token/cookie/session/key file shapes.
- Risky-claim scanners can trigger on negative examples. Near launch, remove the exact risky phrase even from “do not promise X” lines so the release gate stays quiet.
- Required-file lists must match the actual pack structure; fix validator drift rather than weakening the buyer package.
- If a validator reduces ZIP entry count unexpectedly, compare source file count vs ZIP entries and identify the excluded file before accepting the change.

## Git hygiene pattern

Before commit:

1. `git status --short --branch`.
2. Classify untracked files.
3. Exact-stage source-safe files only.
4. Exclude generated paid-delivery validation reports, buyer ZIPs/checksums, and local buyer ledgers.
5. Run syntax checks for scripts.
6. Run `git diff --check` and `git diff --cached --check`.
7. Run source secret-shape and risky-claim scans over buyer pack, seller kit, product ops, and website launch packet, excluding local ledgers.
8. Rebuild/validate at least one synthetic buyer ZIP and the current pilot ZIP.
9. Commit locally only unless user explicitly approves push.

## Reporting shape

Closeout should say:

- family pilot/pilot ZIP path and checksum;
- synthetic dry-run ZIP checksum;
- validation verdict and counts;
- custody bundle path/checksum if created;
- what is ready now;
- what is still human/owner-gated;
- what was not touched;
- whether changes were committed or remain dirty.

Do not claim “forever done.” Use “operational release standard” and name external-change surfaces: Claude/Codex/Hermes/GitHub/macOS/payment providers can change later.
