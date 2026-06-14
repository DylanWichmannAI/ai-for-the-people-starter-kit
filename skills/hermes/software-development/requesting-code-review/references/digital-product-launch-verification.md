# Digital Product + Landing Page Launch Verification

Use this reference when verifying a paid digital product bundle, lead magnet, or local landing-page draft before user commits, publishes, or accepts payment.

## Session learning

A product can pass ordinary static scans while still being unsafe to sell. In the AI Agent Starter Blueprint session, security scans and mobile checks passed, but final independent audits correctly BLOCKED sale because buyer packaging and public-facing trust/copy were not clean.

## Required checks before sale/commit

### Buyer package hygiene

- The buyer ZIP must be buyer-only. Do not include `SELLER-KIT`, internal notes, checkout scripts, A/B notes, validation plans, audit logs, or owner-only files.
- Start-here instructions must match the actual ZIP paths.
- Promised deliverables must exist as standalone files/templates, not just be described in prose.
- Refund/support/license terms must be final buyer-facing language, not “seller suggestion” language.
- Regenerate PDF/HTML/ZIP after every content fix; do not trust stale DIST artifacts.
- For premium setup kits, include a buyer Golden Path that is executable from the ZIP: install/setup order, plan-only prompt, independent review prompt, buyer approval gate, build prompt, post-build/readiness review, and PASS/HOLD criteria.
- Validate from the built ZIP only, not the source tree. Unzip to a temp directory and verify root files, buyer-pack counts, required entry files, and absence of seller/internal folders.
- Use `scripts/verify_buyer_zip.py` for a deterministic first pass, then run gitleaks separately.

### Commercial readiness for premium digital products

When user is increasing price or positioning a product as premium, verify the product is commercially complete, not just technically packaged:

- Include a seller kit / owner-only layer with offer positioning, pricing recommendation, value justification, FAQ/objections, demo script, checkout/delivery sequence, support/refund policy, and launch checklist.
- Include a product-ops layer with fulfillment runbook, buyer ZIP build rules, license/watermarking process, support/refund runbooks, feedback intake, piracy/takedown response, versioning/changelog policy, and price-test log.
- Price ladder should separate low-ticket starter, premium self-serve ZIP, and assisted/done-with-you setup. Do not price a full setup system like a prompt pack; do not price a ZIP-only product like custom consulting unless there is proof/support.
- Guarantee wording should be satisfaction-based and bounded: useful for understanding/beginning setup within a fixed window. Avoid promises of earnings, hands-off operation, specific time savings, third-party platform availability, or unlimited support.
- Anti-resale controls should be practical and buyer-friendly: single-buyer license, no resale/redistribution/white-labeling/public upload, buyer-specific license file/order ID/checksum, verified-buyer updates/support, takedown process. Avoid phone-home DRM, hidden tracking, or credential collection.

### Public copy hygiene

- Remove internal testing language from public pages: “A/B validation plan,” “Variant A/B,” “validation target,” “checkout automation target,” or similar.
- Avoid even negative mentions of risky claims when scanners/auditors flag them; rewrite to safer phrasing.
- Use truth-in-advertising language: no promised earnings, no passive-income implication, no unsupervised-agent promise, no guaranteed revenue/time-saved claims.
- Make the purchase path concrete: price, payment/request step, delivery timeline, refund window, support boundary, and contact email.

### Website verification

- Run local link/anchor/asset checks across all edited HTML pages.
- Run `git diff --check` and gitleaks with redaction.
- Check mobile widths explicitly. If Chrome CLI screenshots appear clipped but DevTools Protocol metrics show clean layout, verify with CDP:
  - set device metrics (`width`, `height`, `deviceScaleFactor`, `mobile=true`)
  - compare `document.documentElement.scrollWidth` to `window.innerWidth`
  - collect overflow offenders with `getBoundingClientRect()`
  - capture screenshot through CDP, not only Chrome CLI
- Pass condition for mobile: `scrollWidth == innerWidth` and zero elements with `rect.right > innerWidth + 1` or `rect.left < -1`, plus visual screenshot review.

### Independent audit prompts

Run at least three read-only reviewers before approving sale:

1. Conversion audit: offer clarity, CTA, packaging, price, objections.
2. Buyer-success audit: can a beginner use it without user present?
3. Website/trust audit: links, mobile, public copy, terms, legal/trust basics.

Treat any `BLOCK` from these reviewers as real until fixed and regenerated.

For commit-only product/website changes, a smaller read-only cached-diff review is acceptable after deterministic checks pass. Give reviewers the cached diff files, changed file list, known gates, and forbidden actions. If reviewers return low-risk non-blocking polish that improves buyer clarity, apply it before committing, then re-stage and re-run the deterministic checks and a final sanity review.

## Common blockers found

- Buyer ZIP contains seller/internal files.
- Buyer ZIP was validated from source tree instead of unzipping the actual artifact.
- Start-here file got polluted by tool line-number prefixes (`1|`, `45|`) after copying from read output; scan for `^[[:space:]]+[0-9]+\|` before release.
- Public page exposes internal A/B testing or validation strategy.
- Sales page variant says “same deliverables as Variant A” instead of being standalone.
- A promised template is only described, not included.
- Refund terms are written as seller advice instead of buyer policy.
- Manual checkout lacks terms: what happens after email/payment, delivery timing, support boundary, refund window, license/usage.
- `git diff --check` can fail after all content audits because generated Markdown/DIST files preserve trailing whitespace; strip/regenerate before committing, then rerun the gate.

## user commit and cleanup notes

- Exact-stage reviewed files and directories only. Avoid `git add .` / `git add -A`; user treats broad staging as a safety risk.
- Interpret bare “approved” after a recommendation like “commit only first” as approval for that narrow gate only. Do not infer push, deploy, buyer ZIP rebuild/delivery, payment/provider/DNS mutation, or public sends.
- If separate website and product repos/folders are touched, commit them separately and report both full SHAs plus post-commit status.
- For modular product additions, update validators to require every promised buyer-facing module file, not only an index/readme. This catches incomplete future ZIP rebuilds.
- When a local preview server is started for browser checks, close it before final response. If the tool process registry is empty, check OS-level listeners by port.
- Verify PID command and current working directory before killing a listener. In the AI Agent Starter Blueprint session, port `55101` was the temporary website preview and was killed; port `8765` looked like a preview candidate but was actually `.agent gateway` `usage_tracker.py`, so it was left running.
