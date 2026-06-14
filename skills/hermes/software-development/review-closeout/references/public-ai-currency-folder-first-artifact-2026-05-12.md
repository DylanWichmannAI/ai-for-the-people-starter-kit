# this public AI library Currency folder-first artifact gate — 2026-05-12

## Trigger

user approved a product package rebuild/validation but corrected the delivery workflow: keep the buyer package in editable folder form and create a ZIP only once it is ready to be purchased/delivered.

Use this reference for this public AI library/digital-product artifact gates where the source has been committed, but the paid-buyer delivery ZIP is not yet authorized.

## Operating lesson

Do **not** equate “rebuild ZIP” language with permission to create a ZIP when user adds folder-first guidance. Treat the approved action as:

- rebuild a buyer-ready folder artifact from committed source;
- validate that exact folder artifact;
- prove no new ZIP was created and no ZIP inventory changed;
- leave paid-buyer metadata and final ZIP freeze as later gates.

## Safe folder artifact shape

The reviewed folder artifact used this shape:

```text
DIST/AI-Operator-Setup-Kit-v0.2-this public AI library-CURRENCY-FOLDER-RC-YYYYMMDD/
  BUYER-PACK-v0.2/
  LICENSEE.txt
  READ-FIRST.txt
```

`LICENSEE.txt` / `READ-FIRST.txt` should say the artifact is pre-purchase / review-folder / editable folder form, not paid-buyer delivery. Buyer fields stay placeholders until payment/delivery gate.

## Validation checklist

Run deterministic checks against the exact folder, not a ZIP:

- folder exists and no matching current-run `.zip` exists;
- root entries are only `BUYER-PACK-v0.2/`, `LICENSEE.txt`, `READ-FIRST.txt`;
- no `SELLER-KIT`, `PRODUCT-OPS`, `REPORTS`, `.git`, `LAUNCH-OPS`, website launch packet, symlinks, secret-adjacent filenames, or credential-shaped values;
- required buyer entries present;
- markdown links resolve inside the folder or are intentional external links;
- line-number prefix scan is clean;
- risky claim scan is clean or hits only negated disclaimers;
- legacy/internal stack names are absent unless intentionally buyer-facing;
- `gitleaks detect --no-git --source <artifact> --redact --verbose=false` passes;
- manifest records every file with path, bytes, and sha256;
- folder manifest digest is computed from the manifest text;
- compare ZIP inventory before/after and report `zip_file_list_changed: false`.

## Independent review prompt essentials

Ask the reviewer to confirm:

1. Artifact is folder-form and no current-run ZIP was created.
2. Folder is buyer-only and excludes internal repos/reports/ops.
3. LICENSEE/READ-FIRST wording does not present this as paid-buyer delivery.
4. Validation evidence covers manifest/hash, required entries, broken links, gitleaks/secrets, risky claims, and line-prefix scan.
5. Remaining gates are explicit: paid-buyer metadata, final ZIP freeze, website/payment/provider/DNS/account/email/social/public send/push gates.

## Report wording

Close out compactly:

- `Folder artifact: <absolute path>`
- `Validation: PASS/HOLD`
- `ZIP created: no`
- `ZIP file list changed: false`
- `Source commit: <hash>`
- `Manifest sha256: <digest>`
- `Files: <count>`
- `Remaining gates: paid-buyer metadata, ZIP freeze, public/payment/deploy gates`

Do not stage/commit the generated folder or validation reports unless user gives a separate exact-stage approval.
