# Gmail Label-Only Staging for user

## Trigger

Use this when user wants coordinator/Hermes to organize Gmail without sending, archiving, deleting, unsubscribing, marking read, or reading full bodies/attachments.

Typical lane names:
- calm-inbox digest
- engagement inbox ops
- Gmail label staging
- label-only triage

## Scope posture

Start with `gmail.readonly` for discovery and digest work. Escalate to `gmail.modify` only when user explicitly wants labels applied.

Even though Google displays `gmail.modify` as broad mailbox modification access, keep the actual operation narrow:
- create missing labels;
- add labels to selected messages;
- do not remove labels unless explicitly approved;
- do not send, reply, archive, delete, trash, unsubscribe, or mark read;
- do not read full bodies or attachments for label-only staging unless user explicitly asks.

## Safe workflow

1. Run a read-only query/digest first and build a dry-run plan.
2. Emit counts, label names, and redacted examples. Avoid raw message dumps.
3. If token only has `gmail.readonly`, request a fresh OAuth URL for `https://www.googleapis.com/auth/gmail.modify`.
4. Tell user Google may show a broad mailbox-modification warning, but the local script is constrained to label creation/add-label only.
5. Use the `localhost:1` redirect pattern. Browser failure after approval is expected.
6. Ask user to paste the entire browser address-bar URL after the redirect failure.
7. Exchange the code, verify auth, then apply only the dry-run plan unless user changed scope.
8. Report labels applied, messages touched, and anything skipped. No body dumps.

## Reporting shape

Keep it short:

- `Dry-run: N matched, M labels planned.`
- `Apply status: labels only; no send/archive/delete/mark-read.`
- `Needs user: paste full redirected URL after localhost failure.`

## Redaction

Redact OTP/account-shaped values and avoid exposing message bodies in Telegram. Subject/from/snippet can be enough for triage unless user asks for deeper review.
