# this public AI library Capability Pack Pattern — 2026-05-10

Use this reference when user asks to add a new idea/tool/workflow to the this public AI library Mac AI Operator / AI Starter product without overhauling the whole offer.

## Core lesson

Do not rewrite the whole product every time a new useful tool appears. Keep the main offer stable and add bounded optional modules.

Core product stays:

- `Mac AI Operator Setup Kit v0.2`

Module home:

- `/path/to/your/workspace

First example module:

- `spec-driven-build-pack/`

## Add-new-module contract

Every future capability/module must define:

- buyer-facing name
- folder path
- status: planned, pilot, included, or deprecated
- buyer outcome
- prerequisites
- core vs optional
- safety boundary
- support boundary
- validation checklist
- website one-liner
- pricing/version impact

If those are unclear, keep the idea internal until scoped.

## Safe website posture

When adding new product capabilities to the website:

- prefer “optional guidance” or “workflow pack” over implying bundled software;
- name third-party tools as buyer-installed and governed by their own terms;
- avoid affiliation/endorsement language unless verified;
- avoid outcome promises: revenue, customers, saved time, automation success, platform approval;
- do not change payment/provider/checkout/DNS/public send without explicit user approval;
- keep buyer journey low-friction and clear.

## Product file pattern

For a new capability pack, create:

```text
BUYER-PACK-v0.2/14-CAPABILITY-PACKS/<module-slug>/00-README.md
BUYER-PACK-v0.2/14-CAPABILITY-PACKS/<module-slug>/01-WHEN-TO-USE.md
BUYER-PACK-v0.2/14-CAPABILITY-PACKS/<module-slug>/02-SAFE-SETUP-AND-INIT.md
BUYER-PACK-v0.2/14-CAPABILITY-PACKS/<module-slug>/03-WORKFLOW.md
BUYER-PACK-v0.2/14-CAPABILITY-PACKS/<module-slug>/06-VALIDATION-CHECKLIST.md
BUYER-PACK-v0.2/14-CAPABILITY-PACKS/<module-slug>/07-ROLLBACK-AND-SUPPORT-BOUNDARY.md
```

Also update:

- `BUYER-PACK-v0.2/00-START-HERE.md`
- `PRODUCT-OPS/scripts/validate_v02_buyer_zip.py`
- `PRODUCT-OPS/scripts/build_v02_buyer_zip.py` delivery manifest/readme text as needed
- website product inventory/copy
- `terms.html` if third-party/support boundary changes

## Validation pattern

Before closeout, verify:

- required module files exist;
- product ops scripts compile;
- validator references **all promised module files**, not just the module README/checklist;
- website marker checks pass;
- local HTTP smoke passes for changed pages;
- browser check confirms key copy visible, no horizontal overflow, no external surprise scripts;
- secret-pattern scan passes;
- `git diff --check` passes;
- no ZIP was rebuilt unless user explicitly approved.

If final ZIP was not approved, do not run ZIP validation against a new artifact; state that it requires a ZIP argument and was intentionally skipped.

## Commit-only approval pattern

When user approves after a local draft closeout that recommended “commit only first,” treat the approval as **commit-only** unless he explicitly says push/deploy/rebuild/deliver too.

Commit-only flow:

1. Exact-stage only reviewed website/product files. Never stage `_design-lab/`, backup folders, generated ZIPs, broad repo state, or unrelated untracked files.
2. Re-run cached-diff checks after staging: `git diff --cached --check`, secret/risky-copy scan, product script compile, website syntax/smoke checks where relevant, and gitleaks.
3. Send independent read-only reviewers the cached diffs, not the whole repo, with forbidden actions stated clearly.
4. Apply useful non-blocking polish before commit when it is low-risk and improves buyer clarity, then re-stage and re-run checks/review.
5. Commit website and product repos separately when they are separate repos/folders.
6. Report full and short SHAs, post-commit status, untouched untracked paths, and remaining gates.

## Follow-up public deploy pattern

If the next closeout gate after commit-only is push/deploy and user replies with a short approval like `go`, treat it as **storefront push/deploy only**. Do not rebuild the buyer ZIP, deliver the product, alter payment/provider/checkout/DNS, send public messages, or restart services.

Before and after push:

1. Re-run pre-push checks against the committed website diff and product non-mutation checks.
2. Verify private/connected remote, local-vs-origin HEAD, and ahead/behind state.
3. Push only the website repo/branch; do not push product repo source unless that was separately approved.
4. Verify Vercel/GitHub commit status and cache-busted public URLs.
5. Use durable live markers for module copy and third-party boundaries. For ordinary prose, use case-insensitive marker checks or inspect the live text before treating a case-only mismatch as deploy failure.
6. Browser-check homepage/product page for console errors, visible markers, manual checkout CTA, and horizontal overflow.
7. Write a public deploy closeout and update handoff/product KB, while recording all remaining gates.

## Gates preserved

user approval is required before each separate gate:

- commit if he asked for review first;
- push;
- deploy;
- product ZIP rebuild;
- product delivery;
- payment/provider/checkout changes;
- DNS changes;
- public email/DM/post/social send.
