# First-install friction gate — 2026-05-15

## Trigger
Use when a this public AI library buyer/pilot install is being prepared or reviewed and user wants the first real install to harden the product before the first client.

## Doctrine captured
- Treat the first real install/pilot as an issue-capture hardening pass, not just a setup attempt.
- Track every point of friction: confusing copy, missing steps, tool/account/provider failures, safety ambiguity, validation misses, and user hesitation.
- P0/P1 first-install issues keep the first-client gate at HOLD until source is patched and the fix is verified.
- P0/P1 must not be deferred, externalized, or waved through. If a provider/account limitation blocks verification, gate stays HOLD until a safe verified route exists.
- P2/P3 can be queued only with owner approval.
- Patch source docs/templates/prompts/validators, then refresh generated transfer/package folders from source. Do not patch only the copied pilot folder.
- Keep buyer/public terms generic: "first-install issue tracker", "patch-before-first-client gate", "delivery/pilot folder". Avoid private pilot labels like "family pilot/pilot" in buyer docs.

## Implementation pattern
1. Inspect existing friction/failure surfaces before adding new ones.
2. Add/verify product source docs:
   - `10-TESTING-QA/14-FIRST-INSTALL-ISSUE-TRACKER.md`
   - `10-TESTING-QA/15-PATCH-BEFORE-FIRST-CLIENT-GATE.md`
   - workspace `FIRST-INSTALL-ISSUES/README.md` and `OPEN.md`
   - a starter skill/profile that is explicitly `draft_only` and `owner_gated`.
3. Cascade into public copy with no outcome guarantees or automatic-install promises.
4. Refresh active folder-form transfer from product source.
5. Regenerate validation + manifest after the final simulator/report write, not before.
6. Rerun deterministic simulator, static internal/local/secret scans, `git diff --check`, redacted gitleaks scans, live route marker checks, and browser proof when website copy changed.
7. Run independent read-only reviewer passes; if review returns HOLD, fix the exact blockers and run focused re-review before commit.
8. Exact-stage only reviewed source files; do not stage generated transfer folders unless separately approved.

## Review blockers seen
- Buyer docs saying `family pilot/pilot` leaked private pilot context; use `delivery/pilot` or generic terms.
- Allowing P0/P1 exception paths contradicted the first-client gate doctrine.
- A starter skill that says to update source/delivery files without explicit owner approval implies unsafe write authority. Mark it draft-only/owner-gated and say edits require owner approval.

## Final closeout wording
Report two separate verdicts:
- family pilot/technical package load: PASS/HOLD from deterministic validation.
- First-client gate: HOLD until physical first install evidence has no open/unverified P0/P1 issues.
