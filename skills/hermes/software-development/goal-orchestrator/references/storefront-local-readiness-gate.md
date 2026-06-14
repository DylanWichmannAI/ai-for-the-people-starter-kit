# Storefront / Public Site Local Readiness Gate

Use for the user's public-facing website or offer-page changes when the work is safe to do locally but public release is gated.

## Pattern from this public AI library two-door site session

Goal shape:
- Implement the requested IA/copy/route change locally.
- Prove it in build + browser before reporting ready.
- Hold before commit, push, deploy, DNS, payment/provider/account mutation, or gateway restart.

## Local PASS evidence

Collect concise proof before saying PASS:

1. Build/type gate: `npm run build` or project equivalent.
2. Whitespace/diff gate: `git diff --check` when in a git repo.
3. Route gate: HTTP-check canonical pages and redirects/aliases.
4. Browser gate: open locally and inspect at desktop/tablet/mobile widths.
5. Console gate: verify no JS errors in browser console.
6. Copy/link gate: scan for stale names, stale anchors, wrong offer paths, payment/checkout links, and high-risk claims.
7. Visual legibility gate: check headline spacing and mobile menu, not only DOM text.
8. Process hygiene: if preview/background process notifications duplicate or look stale, verify the actual port listener with `lsof`/process inspection before killing anything. If `process(action='kill')` fails because the Hermes helper is missing `psutil`, use `lsof -tiTCP:<port> -sTCP:LISTEN` and kill only the exact verified preview PID.

## Public HOLD boundaries

Do not cross without explicit user approval:
- Commit/push/merge.
- Deploy or publish.
- DNS/domain changes.
- Payment, provider, account, or checkout mutation.
- Gateway/agent gateway/Hermes restarts.
- Credential changes.

## Reporting shape

Report as:
- `Local readiness: PASS` or `HOLD`.
- What changed.
- Evidence bullets.
- What was explicitly not done.
- Exact approval phrase if user wants to cross the public gate.

Keep it caveman-style: short, direct, no long implementation narrative.
