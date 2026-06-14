# Founder Pilot Freeze for Premium Digital Products

Use this reference after a premium digital product is locally launch-ready but before public sales. The goal is to freeze the exact artifact, generate one controlled pilot package, and test with a real non-developer without mutating live sales/payment systems.

## Trigger

- The user wants to get a premium product ready for first sales.
- A buyer package exists and passes basic scans, but no real buyer has tested the Golden Path.
- The user wants to use a trusted pilot/test subject before public launch.

## Freeze sequence

1. Rebuild the preview buyer package from source using the product's build script.
2. Validate the built package, not just the source tree:
   - archive integrity if packaged as ZIP;
   - required buyer files present;
   - blocked internal folders absent (`SELLER-KIT`, `PRODUCT-OPS`, `REPORTS`, `.git`, raw logs/prompts);
   - Markdown links resolve inside the extracted package;
   - risky promise/hype terms absent;
   - legacy/internal stack names absent from buyer materials;
   - strict token/private-key shape scan clean;
   - `gitleaks --no-git --redact` against the extracted package passes.
3. Write a concise freeze validation note under the product reports folder.
4. Exact-stage only source/ops/customer-facing product files and curated closeout reports.
5. Do not stage generated archives, checksums, raw agent logs, raw prompts, or intermediate reviews unless the user explicitly asks.
6. Run staged guards before commit:
   - `git diff --cached --check`;
   - staged file allowlist check;
   - staged strict secret-shape scan;
   - staged `gitleaks --no-git --redact` on a temp copy.
7. Create a local checkpoint commit only if the owner approves commit. Do not push unless the owner explicitly approves.

## Pilot package sequence

1. Generate a personalized buyer-style package with a non-sensitive buyer label, order ID, and either the real owner-approved email or a placeholder like `pilot-local-only@example.invalid`.
2. Validate that exact pilot package from extraction:
   - buyer file counts;
   - internal folder leakage count = 0;
   - license contains buyer label and order ID;
   - required files present;
   - links/scans/gitleaks pass.
3. Preserve checksum next to the package.
4. Write a handoff with:
   - checkpoint commit if one exists;
   - package path;
   - checksum;
   - validation results;
   - pilot start files;
   - step-in rules;
   - pass/hold gate.

## Pilot test rules

Treat the pilot person as a real buyer, not as personal support:

- The pilot opens `READ-FIRST.txt`, then `BUYER-PACK-v0.2/00-START-HERE.md`, then the Golden Path README.
- The owner observes and notes confusion; they should not over-explain.
- Step in only after 5-10 minutes of real blockage.
- Every confusion point becomes a product fix.
- The pilot owns their own account setup, passwords, 2FA, billing, GitHub visibility choices, and credentials.
- No tokens, passwords, card data, cookies, or 2FA codes go into agent chat.
- Keep GitHub private by default.
- Use draft-only first workflows; no sending, posting, calendar mutation, financial action, account changes, or provider setting changes.

## Pass/hold gate for first manual sales

Move to first manual sales only if the pilot can:

- open the package and know where to start;
- follow the Golden Path with light help;
- understand the private workspace at a basic level;
- understand the role split: builder, reviewer, and release gate;
- run the post-build review and interpret PASS/HOLD;
- produce one useful draft-only workflow output;
- avoid credential/secrets confusion.

Hold and fix if the pilot:

- cannot understand where to start;
- cannot tell what they are approving;
- needs the owner to do most of the setup;
- hits repeated prompt/tool failures;
- encounters any unsafe credential/account instruction.

## Pricing/useful-sale note

For a premium setup kit, first pilot passing can support a small founder batch at a bounded owner-approved founder price. Do not automate checkout or rewrite public pages until the pilot confirms the buyer route and support burden.
