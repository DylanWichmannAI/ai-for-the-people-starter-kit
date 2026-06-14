# Buyer-friction website audit pattern — this public AI library v0.2, 2026-05-10

Use this when user asks coordinator to navigate a public/product website as a prospective buyer and fix friction before first customers.

## Trigger

user said the site had too much buyer friction and he could not find how to choose between packages. The right move was not only visual QA: it required a buyer-journey audit, local source fixes, deterministic validation, independent review, and a hard stop before commit/push/deploy.

## What worked

1. Treat the request as an existing product/project lane, not a new repo or chat-only answer.
2. Navigate the live site like a buyer first:
   - homepage: package choice clarity;
   - product page: first-screen price/product/CTA clarity;
   - legacy/lower-tier pages: whether they confuse or clarify the offer ladder;
   - terms/privacy: refund, delivery, support, license, and payment expectations.
3. Delegate read-only specialist audits before mutating:
   - conversion/package-choice audit;
   - buyer-success/trust audit;
   - UX/visual friction audit.
4. Fix only clear blockers locally unless user explicitly approves publication.
5. For package-choice friction, add a homepage chooser that states the simple rule:
   - low-tier/no-install product for clarity and workflow understanding;
   - higher-tier/setup kit for actual workspace setup;
   - future/assisted offers as register-interest/custom-scope only, not live checkout.
6. For manual checkout friction, put the sequence above/before objections:
   - request manual checkout;
   - receive payment route/invoice and terms before paying;
   - receive ZIP/delivery after confirmed payment.
7. Align CTA wording with the actual flow. If checkout is email/manual, prefer `Email checkout`, `Request manual checkout`, or `Request checkout` over a generic `Checkout` label.
8. Remove stale tier names after positioning changes. If public copy de-emphasizes `legacy`, also update mailto subjects/bodies and terms language.
9. Verify locally with both deterministic and browser checks:
   - HTML local-link/anchor/duplicate-id validation;
   - required buyer-copy markers;
   - risky claim/payment-provider phrase scan;
   - `git diff --check`;
   - static secret-shape scan and gitleaks if available;
   - external script scan;
   - local HTTP smoke markers;
   - browser console and overflow checks;
   - independent read-only post-fix review.
10. Stop at local readiness unless user gives an exact commit/push/deploy approval. Preserve gates: DNS, payment provider, product ZIP, public send/post, and service restarts.
11. If user later gives exact buyer-friction commit/push/deploy approval, treat it as a narrow storefront-only gate:
    - re-run local validation first;
    - exact-stage only the reviewed buyer-friction files;
    - verify remote URL and private visibility before push;
    - push to the connected route only;
    - poll production with cache-busted URLs for the new commit markers;
    - browser-check homepage and product page for package chooser, checkout clarity, console errors, overflow, external scripts, and stale tier wording;
    - stop/verify any loopback preview server cleanup;
    - update closeout/handoff/product KB.

## Pitfalls

- Do not call a page buyer-ready because the code validates. First-time buyers need package choice, price, delivery, support, refund, prerequisites, and next action visible before commitment.
- Do not leave old `legacy checkout` labels inside mailto URLs or terms after changing visible package language.
- Do not introduce a payment provider, checkout embed, analytics, or external JS while clarifying checkout copy.
- Do not use noisy forbidden-word scans naively. Negative safety copy may contain words like passwords/tokens; scan for credential-value shapes and risky promise phrases separately.
- Do not deploy the friction fixes just because they pass locally; storefront publication remains a separate owner gate.
- After approval, avoid scanning the whole staged diff for banned phrases because removed lines can contain the old bad copy; scan added lines for risky introductions and separately scan final file contents for stale public markers.
- Production marker checks should use stable buyer-facing strings already present on the live page. If a marker is too exact and fails, inspect the live text and adjust the verifier; do not assume deployment failed when all other markers pass.
- Clean up loopback preview servers after QA; verify PID/cwd before killing so unrelated local services are not stopped.

## Closeout evidence to preserve

Record:

- exact changed files;
- buyer blockers found and local fixes made;
- delegate verdicts;
- validation commands/results;
- browser console/overflow result;
- repo status including untracked non-launch folders;
- whether preview server remains running;
- next exact approval phrase for commit/push/deploy.
