# First-sale website polish and Stripe Payment Link gate — 2026-05-08

Use as a concrete example for user product-launch review gates.

## Website visual polish review pattern

When Claude/Codex reports static landing-page polish complete, do not trust the handoff alone.

Read-only evidence to collect:

- `git status --short --branch`, `git diff --stat`, `git diff --name-status`.
- Confirm exact allowed files changed; call out untracked backups such as `*.bak` as commit-risk even if harmless.
- `git diff --check`.
- Syntax checks for changed JS/CSS/HTML where available, e.g. `node --check script.js` and a simple HTML parser.
- `gitleaks detect --no-git -v` plus secret-shape scans if sensitive paths are touched.
- Claim-preservation grep for price/refund/manual-delivery/no-outcome/founder-version facts.
- Forbidden-claim grep including hyphen variants: `fully autonomous|automate 80|zero downtime|passive[- ]income|AI employee|saved[- ]hours|staff[- ]replacement`.
- Scope scan: theme classes and new CSS must not bleed into index/legal pages unless approved.
- External script/tracking scan: no analytics/payment/provider scripts unless explicitly approved.
- Local browser console on edited pages and at least one unchanged page.

Visual review lessons:

- Use runtime/browser evidence, not only screenshots or builder claims.
- Full-page screenshots can falsely make reveal-on-scroll sections look empty. Scroll section-by-section and inspect DOM styles/classes (`opacity`, `is-visible`, `getBoundingClientRect`) before calling content missing.
- Headless Chrome mobile screenshots can ignore viewport/meta on the user's Mac; treat them as inconclusive and ask for real-device or DevTools Responsive Mode QA.
- A real phone cannot use `http://127.0.0.1:<port>` to reach the Mac preview; that points to the phone itself. For same-Wi-Fi QA, discover the Mac LAN IP read-only (`ipconfig getifaddr en0` / `en1`) and provide `http://<mac-lan-ip>:<port>/...`. If the phone cannot load it, do not mutate firewall/tunnels just for QA; fall back to Chrome DevTools Responsive Mode unless user explicitly approves network changes.
- First-viewport typography defects matter. In this session `hyphens:auto` + `overflow-wrap:break-word` caused the story hero word “rebuilding” to render as `re- / building`; hold deploy for small CSS fixes instead of accepting premium polish with visible line-break artifacts.
- Confirm git staging reality directly. Builders may say “staged” when files are only modified; compare `git diff --cached --name-only` vs `git diff --name-only` before approving commit/push.
- Local polish is not live production. If user asks whether it is “connected to the website,” distinguish domain/repo connection from deployment state: check live URLs for new markers, compare local `HEAD`/`origin/main`, then explain that production needs exact-stage → commit → push → deployment verification.
- Production wording must be exact. Never say “live on your-domain.example” when only subpages changed. Name each verified URL and state whether it is root/homepage or a subpage. Example: `https://your-domain.example/` unchanged, `https://your-domain.example/agent-blueprint-story.html` changed.
- Verify the buyer-facing route, not only raw HTML markers: after a homepage connector change, check root HTML link counts, then browser-click at least one visible CTA/nav link through to the intended destination and confirm the destination page marker (`theme-ink`, title, H1, or path).
- If a browser automation click behaves oddly, isolate tool artifact vs site bug: inspect hrefs, hit-test with `elementFromPoint`, try a different visible link, and use DOM `.click()` only as supplemental evidence. Report the distinction instead of overclaiming.
- For static premium polish, acceptable verdict can be `HOLD DEPLOY` with tiny local fixes: keep no-push/no-deploy boundary and return paste-ready fix prompt.

## Stripe Payment Link owner-only review pattern

For Stripe/financial-provider setup, approve only plans that keep user as the operator for private dashboard work.

Safe plan requirements:

- user handles login, passkey/2FA, payout bank, KYC, tax/business identity, card/self-test data, and dashboard-sensitive values directly.
- Codex/Claude may guide and verify only public/non-secret product setup details.
- Product should be one-time fixed price, no subscription, no quantity adjustment, no shipping, no phone collection, no promo codes initially unless approved.
- Collect buyer email.
- Terms/privacy URLs should be public and checked.
- Delivery remains manual until first real sale is fulfilled and route works.
- No website CTA update until user sends only the public live `https://buy.stripe.com/...` link with an exact approval phrase.
- Stop on private screens, wrong account, recurring/subscription setup, wrong price/currency/name, unconfirmed email collection, webhooks/API keys, third-party delivery, or requested website push before public link exists.

Report shape user likes:

- Binary verdict: `APPROVE AS WRITTEN`, `REVISE BEFORE APPROVAL`, `HOLD DEPLOY`, or `STOP`.
- Short evidence list.
- Paste-ready prompt for Claude/Codex containing the boundary and next action.
