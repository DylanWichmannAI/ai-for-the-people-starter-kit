# NotebookLM buyer learning pack pattern — 2026-05-09

## Context

user identified a buyer-success upgrade for the Mac AI Operator Setup Kit v0.2: include safe setup documents that the purchaser can upload to Google NotebookLM so it teaches them the system before they touch Terminal, Claude Code, Codex, Hermes, or GitHub.

This is a reusable first-sale/onboarding pattern for beginner-facing digital products: ship a small, safe, explicitly scoped learning corpus for NotebookLM or a similar document tutor.

## When to use

Use this pattern when a buyer-facing kit/product has:

- a large document set;
- non-developer buyers;
- multi-tool setup steps;
- safety/owner-gate concepts that must be understood before execution;
- a need to reduce support burden without adding live automation.

## Artifact shape

Create a buyer-facing folder inside the shipped buyer pack, e.g.:

`BUYER-PACK-vX/13-NOTEBOOKLM-LEARNING-PACK/`

Recommended files:

- `00-README-UPLOAD-THIS-FIRST.md` — exact upload instructions and boundaries.
- `NOTEBOOKLM-MASTER-SOURCE.md` — compact full-system source for the tutor.
- `01-SYSTEM-OVERVIEW-FOR-NOTEBOOKLM.md` — plain-English architecture.
- `02-TOOL-ROLES-AND-WORKFLOW.md` — what each tool does and the default workflow.
- `03-SAFETY-BOUNDARIES-AND-OWNER-GATES.md` — red lines and approval gates.
- `04-SETUP-SEQUENCE-AND-CHECKPOINTS.md` — phase-by-phase install/use path.
- `05-FIRST-USEFUL-AGENT-TUTOR.md` — first safe draft-only workflow.
- `06-QUESTIONS-TO-ASK-NOTEBOOKLM.md` — buyer prompts for tutoring, quizzes, troubleshooting.
- `07-NOTEBOOKLM-READY-TO-LEARN-CHECKLIST.md` — upload/readiness checklist.

## Required safety language

The pack must explicitly say NotebookLM is a tutor only. It must not execute, approve, publish, pay, mutate accounts, replace QA, or override the kit.

Tell buyers not to upload:

- passwords;
- API keys/tokens/cookies;
- `.env` files;
- private keys;
- browser sessions/profiles;
- real operator workspace after private info is added;
- customer/client documents;
- private business docs;
- screenshots with account details;
- payment/account records;
- KYC/bank/card data.

Use a simple role sentence:

`NotebookLM teaches. Claude Code builds. Codex reviews. Hermes/QA verifies. GitHub preserves. You approve.`

## Wiring requirements

Do not just add the folder. Wire it into the product so it cannot silently disappear:

1. Add a path from the buyer start file (`00-START-HERE.md`).
2. Add a path from top-level `READ-FIRST.txt` if the ZIP builder generates one.
3. Add required entries to the ZIP validator for at least the NotebookLM README and master source.
4. Rebuild the buyer/family pilot/founder ZIP.
5. Validate the exact ZIP and confirm the NotebookLM entries are included.
6. Keep generated ZIP/checksum/report artifacts ignored unless intentionally committed as source reports.

## Verification gates

Minimum gates before commit:

- script syntax for changed builder/validator scripts;
- `git diff --check` or staged equivalent;
- staged-file allowlist equality, no `git add .`;
- staged secret-shape scan;
- staged risky-claim scan;
- exact buyer ZIP validator PASS;
- independent read-only review when the pack changes buyer safety or public claims;
- post-commit clean tracked worktree.

## Pitfalls

- Broad source scans can hit old historical reports with risky-claim phrases. Prefer staged-only scans for judging the current addition, while still validating the rebuilt buyer ZIP.
- NotebookLM upload guidance is third-party data-transfer guidance; be stricter than normal docs about secrets/private data.
- Do not imply NotebookLM can replace QA or owner approval.
- Do not include live-service, payment-provider, website-deploy, or account-mutation instructions in the learning pack.
- If a buyer pack has a validator, add the learning-pack start docs to required entries so a future packaging regression fails loudly.

## Session evidence

For the v0.2 session, the addition produced:

- 9 NotebookLM learning files in the buyer pack;
- updated start path and generated `READ-FIRST.txt` path;
- updated validator required entries;
- rebuilt family pilot ZIP with 228 files and 9 NotebookLM entries;
- exact ZIP validation PASS, gitleaks PASS, 0 broken links, 0 secret-shape hits, 0 risky-claim hits;
- independent read-only review PASS;
- local commit `446b5e3 feat: add NotebookLM learning pack`.
