# Digital product first-sale operational lock

Use this reference when reviewing or committing a paid digital product bundle, buyer ZIP, launch packet, or first-sale operating layer.

## Trigger

Apply when the work includes any of:

- buyer ZIP/package generation
- paid delivery flow
- order/refund/support trackers
- pre-payment agreement or license/no-resale terms
- website/legal/payment staging packet
- first founder sale or pilot package

## Required release gates

1. **Personalized paid ZIP only**
   - Paid buyers must not receive a generic preview ZIP.
   - The ZIP should include buyer name, buyer email, order ID, refund deadline, support email, and checksum/license metadata.

2. **Exact artifact validation**
   - Validate the exact ZIP to be delivered, not just source files.
   - Check ZIP integrity, buyer-only contents, required files, forbidden internal folders, unsafe ZIP paths, broken Markdown links, line-number contamination, risky claims, secret-shaped strings, and gitleaks on extracted contents.

3. **Builder/validator parity**
   - If the builder blocks filenames or paths, verify it does not exclude legitimate buyer education docs.
   - Example pitfall: blocking any path containing `auth` removed legitimate Claude/Codex auth setup instructions. Prefer blocking actual secret-adjacent file shapes such as `.env`, cookies, session/auth DBs, private keys, SSH keys, `.pem`, `.key`, and token/cookie/session filenames.

4. **Ledger/schema consistency**
   - The delivery script, order tracker template, release checklist, and seller docs must use the same fields.
   - If a command writes a ledger row, ensure required compliance fields are not silently defaulted to unsafe values.
   - Example pitfall: a first-sale command with `--append-ledger` omitted `--prepayment-ack-received YES`, so the sale would be logged as missing buyer acknowledgement despite docs requiring it.

5. **Payment and public launch gates stay separate**
   - Do not deploy website/payment/legal changes during local first-sale lock unless explicitly approved.
   - A website/legal launch packet can be staged locally, but public CTA/payment changes require separate owner approval.

6. **Generated artifacts classification**
   - Commit source docs/scripts/reports.
   - Keep generated ZIPs, checksums, local ledgers, validation outputs, pycache, and raw model logs ignored unless the user explicitly wants those artifacts tracked.

## Independent reviewer prompt focus

Ask the reviewer to check staged diff for:

- generic paid ZIP path still allowed
- missing pre-payment acknowledgement in commands
- mismatch between tracker schema and script fields
- risky claims or outcome guarantees
- secret leakage or secret-shaped placeholders
- accidental generated artifact staging
- unapproved website/payment/provider mutation
- broken path validation or unsafe ZIP entries

## Closeout evidence

A complete closeout should name:

- commit hash
- exact staged file count
- validation commands passed
- exact buyer/family pilot ZIP path and checksum
- gitleaks verdict
- whether public website/payment/provider/push/restart was untouched
- remaining human/approval gates
