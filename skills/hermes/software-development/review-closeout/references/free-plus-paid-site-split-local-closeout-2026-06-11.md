# Free + Paid Site Split Local Closeout Pattern — 2026-06-11

Use when a local website/product lane changes from a single-position site into a two-door structure: free public resources plus a paid/studio path, while public deploy/payment gates remain closed.

## Pattern

1. **Name the two doors explicitly**
   - Free side should be legible as free/public/resources.
   - Paid side should be legible as paid/studio/offer path.
   - Product names should not blur the boundary.

2. **Verify deterministic app health**
   - Run the project build.
   - Probe expected local routes with HTTP status and title checks.
   - Run `git diff --check` before closeout.

3. **Browser-check both buyer journeys**
   - Homepage/front door: nav, hero, free door, paid/studio door, CTA labels.
   - Free guide/product route: free label, paid-upgrade boundary, beginner setup path, owner gates.
   - Use DOM text checks and console error checks; include overflow metrics when visual layout matters.

4. **Run red-line copy scans over source, not only browser text**
   Scan app/components for:
   - stale free-only/no-paid markers;
   - old pricing/restored offers;
   - checkout/payment/provider words that imply a live payment flow;
   - credential custody/sharing ambiguity;
   - medical/legal/financial/tax/crisis/therapy/guarantee claims;
   - stale wording from reviewer concerns.

5. **Use independent review for non-trivial copy/site pivots**
   Give the reviewer the red lines and deterministic evidence. Ask for JSON with `security_concerns`, `logic_errors`, `copy_concerns`, and `suggestions`.

6. **Treat soft copy concerns as worth fixing before final PASS**
   If the reviewer flags non-blocking copy ambiguity that touches a red line, patch it before closeout. Examples from this session:
   - Change “No credential sharing, X without owner approval” to an absolute credential boundary: “No credential sharing or custody.”
   - Avoid “books or buys” if there is no booking/checkout flow; use “commits.”
   - Remove stray “pricing page” examples when no pricing/checkout is live.
   - Fix harmless-but-real class typos caught during review, then rerun build/browser checks.

7. **Separate local PASS from public HOLD**
   A local build/browser/copy PASS is not deploy permission. Keep push, deploy, payment, DNS/provider, public posting, and gateway/restart gates closed unless explicitly approved.

8. **Preview cleanup**
   If a local preview server was started, verify the exact listener PID/cwd before killing it. Do not kill unrelated services. If a background-process manager fails, fall back to targeted port/PID/cwd verification and then clean up.

## Closeout language

Use a compact report:

- Final names.
- What was changed.
- Evidence: build, routes, browser, scans, secret scan, independent review.
- Cleanup: preview server state.
- Verdict: `Local PASS / Public HOLD`.
- Next user test: “Can you tell what is free, what is paid, and what you would click first?”

## Why this matters

Two-door positioning can pass build/tests while still confusing buyers or implying an unapproved commercial/payment flow. The closeout must prove the distinction in code, browser, docs, and source scans before saying PASS.
