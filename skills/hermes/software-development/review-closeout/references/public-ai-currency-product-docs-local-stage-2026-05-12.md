# this public AI library Currency product-docs local stage — 2026-05-12

## Trigger
user approved a narrow product-docs local stage: update the Mac AI Operator buyer-pack documentation so it reflects the this public AI library Currency/currentness concept without turning the buyer kit into a live autonomous updater.

## Scope pattern
- Existing project/repo: `/path/to/your/workspace
- Mutate only explicitly allowed buyer-doc files.
- No ZIP rebuild/delivery, deploy, commit, push, provider/account/payment/DNS mutation, installs/upgrades, restarts, cron edits, public sends/posts, or secrets.

## Useful edit pattern
1. Inspect product governance/update docs before editing.
2. Keep the user's internal this public AI library daily currentness system separate from buyer-facing promises.
3. Buyer-safe framing:
   - monthly by default;
   - event-driven only for real breakage/security/auth/model-policy/deprecation changes;
   - evidence-first using official/public sources;
   - owner-gated for installs, doctrine edits, publication, account/provider/payment changes;
   - no background internet watcher.
4. Add prompts/checklists that draft findings and stop, instead of implying the agent can act live.
5. Update any packaged buyer skill/version when the docs change its behavior.

## Verification pattern
- Use path-native Git plumbing for file sets: `git diff --cached --name-only`, `git diff --name-only`, and `git ls-files --others --exclude-standard`.
- Do **not** parse `git status --short` prefixes to derive paths; staged/unstaged two-character prefixes are easy to slice wrong and produce bogus path names.
- Confirm changed files exactly match the approved allowlist.
- `git diff --check` and, after staging, `git diff --cached --check`.
- Markdown fence balance for changed Markdown files.
- Secret-value-shape scan only; do not print values.
- Risky-claim hygiene scan for revenue/customers/results, fully autonomous business, guaranteed currentness, human replacement, automatic installs/publishing/sends, credential handling, and background internet watching.
- Manually classify any risky phrase hits as negated safety boundaries vs actual claims.
- Use a read-only delegate reviewer when buyer-facing claims or product packaging are involved.

## Exact-stage + local commit pattern
When user approves exact-stage + local commit after preflight:

1. Re-check there are no pre-existing staged files.
2. Re-check the unstaged path set equals the approved allowlist exactly.
3. Re-check there are no untracked files.
4. Run `git diff --check` before staging.
5. Run `git add --dry-run -- <exact reviewed files>`.
6. Run real `git add -- <exact reviewed files>`.
7. Verify staged-set equality with sorted allowlist vs `git diff --cached --name-only`.
8. Verify no unstaged residue remains with `git diff --name-only`.
9. Run `git diff --cached --check`.
10. Run the repo's normal pre-commit secret gate; do not use `--no-verify`.
11. Commit once with a docs-scoped message.
12. Final check: `git status --short --branch`, `git diff --name-only`, `git diff --cached --name-only`, `git ls-files --others --exclude-standard`, and `git rev-parse HEAD`.

Session example: global `core.hooksPath` pointed to `/path/to/your/workspace whose pre-commit hook runs `gitleaks git --staged --redact`. Let it run normally; it is compatible with this exact-stage gate.

## Closeout language
Report compactly:
- files changed;
- what changed in plain English;
- validations run;
- no-live-mutation gates preserved;
- exact next safe gate.

## Pitfall
Naive scanner hits on phrases like “No buyer doc now promises fully autonomous…” are expected. Do not fail solely on keyword presence. Fail only if the phrase is an affirmative buyer promise rather than a negated safety boundary.
