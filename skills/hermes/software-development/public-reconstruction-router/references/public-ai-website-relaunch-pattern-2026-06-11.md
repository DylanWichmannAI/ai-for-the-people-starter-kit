# this public AI library Website Relaunch Pattern — 2026-06-11

Use when user asks to update, relaunch, or publish this public AI library/public-reconstruction offer pages.

## Durable lesson

The this public AI library site should sell the current simple ladder, not the old operator/automation fantasy:

1. **Free AI Operator Blueprint** — complete public manual, self-serve first.
2. **Personal AI Thought Partner Setup** — paid beta/help to tailor it.
3. **Practical AI Setup / Teaching Sessions** — scoped help for creators/operators.

Core differentiator: **every setup includes a self-update loop** so the user can refresh context, prune stale goals, and keep the system current without user becoming support.

## Implementation sequence

1. Archive current/published copy before rewriting.
   - Prefer a public-site snapshot plus zip and checksum, saved outside the repo in the user's ACTIVE archive area.
   - Report the archive path in the final deploy summary so rollback/reference is concrete.
2. Build/update the document pack first so website copy has a source of truth:
   - public blueprint/manual;
   - offer docs;
   - intake;
   - client profile card;
   - master prompt;
   - prompt menu;
   - 7-day routine;
   - weekly self-update loop;
   - owner approval gates;
   - delivery SOP;
   - QA checklist;
   - email templates;
   - terms/privacy/boundaries addendum.
3. Rewrite public site around the simple ladder above.
4. Preserve non-clinical/non-guarantee boundaries.
5. Add practical launch hygiene before deploy:
   - redirects from old/known offer URLs to the current free blueprint or home;
   - `/privacy` and `/terms` pages if the footer/contact/lead-gen flow needs them;
   - footer/nav links for those pages;
   - no active checkout/pricing/buy-now/beta-spots/payment CTA when the user's free-only pause is active;
   - a `.vercelignore` when using Vercel CLI deploys, excluding `.next`, `node_modules`, `.env*`, `.vercel`, `.git`, debug logs, and other local build/cache/runtime artifacts so generated cache data is not uploaded as source.
6. Verify build, routes, browser console, desktop and mobile layouts before launch.
7. HOLD deploy if independent review, mobile QA, external-link checks, provider auth, or repo writeability is incomplete.

## Copy guardrails

Avoid/reject old risky language:

- takeover agent;
- agent army;
- full-time AI team;
- Mac AI Operator as the live mainstream offer;
- local machine dependency for normal buyers;
- automation as the primary promise;
- guaranteed income/productivity/outcomes.

Prefer:

- thought partner;
- setup you understand;
- free first, paid help if useful;
- owner approval gates;
- weekly self-update loop;
- practical AI setup and teaching;
- clearer thinking, notes, research, decisions, drafts, and weekly review.

## Verification checklist

Before saying PASS:

- build passes;
- `/`, `/blueprint`, `/privacy`, and `/terms` return 200 locally when those routes exist;
- legacy/old offer URLs redirect cleanly to `/blueprint` or `/`;
- browser console has no JS errors;
- desktop visual QA passes;
- mobile 320px/375px QA passes;
- public copy scan confirms old risky phrases are gone;
- all external/public links visible in nav/footer/CTA areas resolve successfully; remove or HOLD on any 404 rather than shipping a vanity link;
- no secrets or dangerous eval/shell patterns in new public diff;
- run secret checks in two scopes before deploy:
  - `git diff --binary | gitleaks stdin --redact --verbose` for the current change;
  - a temporary source snapshot made from `git ls-files --cached --others --exclude-standard` for tracked + untracked non-ignored source files;
  - do not treat ignored `.next`/dev-cache hits as source leaks, but do treat them as a deploy-packaging warning and add/update `.vercelignore` before Vercel CLI deploy;
- git status is understood: committed vs uncommitted changes are named explicitly;
- deploy route is proven before attempting public mutation:
  - GitHub route: repo is not archived/read-only and push succeeds or is already unnecessary;
  - Vercel CLI route: authenticated account/token is present and project linkage is correct;
- no deploy/push/provider/DNS change without user approval.

Use precise verdicts:

- **Local implementation PASS** is allowed only when build/routes/console/desktop/copy/security checks pass and no public mutation happened.
- **Public deploy HOLD** remains mandatory if mobile QA, independent review, external-link checks, provider auth, repo writeability, or approval-gated steps are incomplete.
- Do not collapse these into a single green PASS when launch readiness is not fully proven.

## Deploy-route pitfall

A clean local Next build is not proof that production can be updated. Before spending time on final deploy, check both likely mutation paths:

1. **GitHub/Vercel Git integration path** — confirm the repo accepts pushes. Archived GitHub repos fail as read-only, so the correct result is `Public deploy HOLD` until user unarchives or chooses another deploy path.
2. **Vercel CLI path** — confirm Vercel auth/project linkage first. If the CLI lacks a usable account/token, stop and report the exact required owner action rather than retry-looping.
3. **Vercel source packaging** — Vercel CLI deploys from the local working tree, not only git-tracked files. If `.next` contains dev/build cache, secret scanners may flag framework preview keys or cached environment fragments. Source can still be clean, but deployment hygiene requires `.vercelignore` to exclude local cache/runtime directories before any CLI deploy.

When both mutation paths are blocked but the local site is verified, report the split state: archive done, local build verified, deploy blocked by repo/provider gate, and the exact next owner action.
