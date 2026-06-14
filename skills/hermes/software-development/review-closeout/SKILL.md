---
name: review-closeout
description: Use when user needs coordinator/Hermes to review plans or finished changes,
  coordinate Codex/Claude reviewer loops, classify dirty repo state, validate source
  safely, and close GitHub work without leaking secrets or pushing runtime junk.
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Review Closeout

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# coordinator Review and GitHub Closeout

## Overview

This is the umbrella skill for user review gates after a plan is written, after a build changes files, or before source is committed/pushed. It consolidates the former plan-review, post-build-review, dual-agent GitHub sync, and GitHub hygiene closeout procedures.

Use it as the class-level instruction set; session-specific examples and long historical checklists live in `references/`.

## When to Use

Use when user asks for any of these:

- Review a Codex/Claude/coordinator implementation plan before execution.
- Verify a completed build, script, config, doctrine, bridge, or runtime-related source diff.
- Decide whether source is safe to stage, commit, push, or PR.
- Clean up dirty repos after long AI-agent work.
- Coordinate Codex and Claude Code in parallel without two writers mutating the same repo.
- Preserve prompt/report artifacts in a private control repo.

Do not use this for pure route selection with no review or repo impact; use `coordinator-orchestration-kernel` instead.

## Operating Model

Choose the smallest gate that proves the next action is safe:

1. **Plan review gate** — before execution; review scope, red lines, rollback, validation, and authority boundaries.
2. **Post-build gate** — after execution; inspect actual diff plus deterministic checks.
3. **Repo hygiene gate** — classify dirty files into safe source, runtime/local, generated artifacts, secret-adjacent, and blocked unknown.
4. **Dual-agent gate** — allow parallel analysis, but one writer owns mutation/staging/commit at a time.
5. **Push/PR gate** — only after clean validation, secret-safe staging, and verified remote/private target.

## Plan Review Pattern

For high-risk plans, run a read-only Codex review from Hermes/coordinator when useful. Review for:

- scope creep and authority-boundary mistakes;
- secrets, sessions, browser profiles, `.env`, cookies, token files;
- restarts, crons, LaunchAgents, legacy agent unpause, gateway state;
- rollback/fail-closed proof;
- stale assumptions or missing validation;
- examples that contradict written safety requirements.

Verdicts should be binary when user asks for binary:

- `APPROVE AS WRITTEN`
- `REVISE BEFORE APPROVAL`
- `STOP`

Do not attach extra constraints to an approval if the target tool no longer has a real input box before execution.

## Post-Build Review Pattern

After changes exist, verify evidence rather than trusting self-reports:

1. Identify repo root, diff target, tracked/untracked files, and dirty state.
2. Run relevant deterministic checks: tests, lint, typecheck, build, JSON/shell/Python syntax.
3. For website/product pages, verify mobile/desktop viewport behavior with DOM metrics, not screenshots alone. If Chrome CLI screenshots crop unexpectedly or contradict DOM behavior, run true CDP emulation via `Emulation.setDeviceMetricsOverride` and compare `innerWidth`, `documentElement.scrollWidth`, `body.scrollWidth`, and bounding-rect offenders. Reusable probe: `scripts/chrome_cdp_viewport_check.py`; session lesson: `references/website-mobile-cdp-viewport-qa-2026-05-10.md`.
4. If the build was approved to create an exact artifact set, compare the actual file list to the approved list **case-sensitively** even on macOS; case-insensitive filesystems can hide portability bugs like `TEMPLATES/` vs `templates/`.
5. If the builder reports relative-path/apply_patch/cwd confusion, search by exact artifact filenames for stray duplicate writes outside the approved project and check any affected repo with `git status --short --branch`; do not read or delete stray content unless approved.
6. Run non-printing secret-pattern scans. Prefer **credential-value shape scans** (private key blocks, `gh*_*` tokens, `sk-*` provider keys, Google API keys, bearer/JWT-like values, credential-bearing DB URIs, AWS keys) over raw keyword counts; docs often intentionally contain words like token/secret/password. If keyword scans are used, label them noisy and do not treat them as credential evidence without value-shape matches. Report counts/files only, never matched values.
7. Review diff/artifacts for unsafe process, URL, DB, filesystem, prompt, and runtime-contract patterns.
8. For doctrine/control-plane projects, verify the next phase remains an approval packet or plan before any source ingestion, embeddings, model downloads, training, restarts, cleanup, or git mutation.
9. Use Codex/Claude reviewer-only passes only after sanitizing evidence and keeping them read-only.
10. Return `PASS`, `FAIL`, or `INCONCLUSIVE` with exact blockers and next safe action.

For low-risk Markdown/report artifacts, use a lightweight deterministic artifact review instead of a full model-review loop. When the artifact is an approval-gated prompt pack or update matrix, the lightweight gate should still include: re-read the exact files after patches; check Markdown fence balance; run a secret-value-shape scan and report counts/line numbers only; confirm risky commands appear only as prohibitions, draft-only content, or future approval phrases; add explicit red-line coverage for any project-specific forbidden action (for user work this often includes legacy agent unpause/canary/OCC/OPE/reactivation); and label future command sequences as `DRAFT ONLY — DO NOT RUN` when ambiguity could imply authorization.

For buyer-facing product-doc local stages, especially this public AI library Currency/currentness work, verify claim hygiene in addition to syntax: distinguish the user's internal daily operating system from what buyers receive, keep buyer defaults monthly/evidence-first/owner-gated, and scan for affirmative promises of revenue, customers, guaranteed currentness, fully autonomous business operation, human replacement, automatic installs/publishing/sends, credential handling, or background internet watching. Keyword hits that appear only inside negated safety boundaries (for example “No buyer doc now promises...") are acceptable after manual classification. If user later approves exact-stage + local commit for the reviewed product-doc set, use path-native Git plumbing (`git diff --cached --name-only`, `git diff --name-only`, `git ls-files --others`) and sorted allowlist equality instead of parsing `git status --short`; then run the normal pre-commit secret hook without `--no-verify`. Session pattern: `references/dwai-currency-product-docs-local-stage-2026-05-12.md`.

## GitHub Hygiene and Closeout Pattern

Never use `git add .` for user work.

Classify dirty paths first:

- `SAFE_COMMIT` — source/docs/scripts/config that should be versioned.
- `SAFE_COMMIT_AFTER_REVIEW` — source/config produced by an emergency or security operation; commit only after direct diff review and deterministic checks, and do not bundle unrelated generated artifacts.
- `LOCAL_SOURCE_PATCH_NEEDS_TRACKING_DECISION` — important source patch in a non-git folder; preserve by initializing a local checkpoint repo, adopting into a tracked repo, or explicitly documenting why backup/report-only is temporary.
- `LOCAL_RUNTIME` — handoff, memory, logs, active local state.
- `LOCAL_SECURITY_CONFIG_KEEP` — local machine security config such as tunnel/firewall-related files; keep local-only, harden permissions, and never stage credential/tunnel configs blindly.
- `GENERATED_ARTIFACT` — reports/snapshots/build outputs.
- `SECRET_ADJACENT` — `.env`, cookies, sessions, auth DBs, credential-like files.
- `BLOCKED_UNKNOWN` — anything ambiguous.

Exact-stage only reviewed source-safe files. Use `.git/info/exclude` for machine-specific local runtime; committed `.gitignore` only for general generated/runtime patterns.

For held broad PR splits, do not create orphan standalone PRs from `main` for generated/audit artifacts unless `main` already contains the relevant directory/policy precedent. If sibling reports or bridge files exist only on the held branch, route the artifact into a successor split PR: clean worktree from `origin/main`, exact import of the lane files, add the local artifact, staged-set equality guard, draft PR, and only then clean original dirty state with a guarded single-file stash if needed. See `references/interop-report-pr-split-2026-05-07.md` for the interop digest / PR-E pattern.\n
Before push/PR, verify:

- deterministic checks passed or skips are justified;
- staged diff is secret-safe;
- branch target and remote are correct;
- remote visibility is private/public as intended;
- branch is not unexpectedly behind/diverged;
- final status and ahead/behind are recorded.

For PR-stack closeout, do not trust a merger self-report that branches were deleted. Verify PR state via `gh pr view`, remote head deletion via `git ls-remote --heads origin <head>`, and local worktree/branch residue via `git worktree list --porcelain` plus `git status --short --branch` per worktree. Report remote branch/worktree residue as cleanup state, not as a source merge blocker when PRs are merged and main is correct.

For post-merge mainline adoption, prove the live worktree is clean, compare the old branch to `origin/main`, check for tracked deletes/collisions, create a rollback anchor, then move the local `main` ref to `origin/main` before switching. Do not briefly switch into stale local `main`. On the user's local machine, prefer `/usr/bin/git` for exact output when proxy/filtering may alter normal `git` output. See `references/mainline-adoption-and-branch-cleanup-2026-05-07.md` for the full pattern.

### Codex execution-block approval guard

When approving a Codex execution block that stages/commits or performs any irreversible-ish repo action, do a quick syntax/reality review of the block itself before saying approve:

- require fail-fast shell mode (`set -euo pipefail`) for multi-command commit/stage blocks;
- ensure gate checks cannot fail and then continue into staging/commit;
- verify embedded Python is compatible with the machine's available Python version (for the user's local machine, avoid assuming Python 3.11 `tomllib`; use Python 3.9-compatible line parsing or a checked fallback unless version is proven);
- scan for indentation/copy-paste syntax errors in heredocs before approval;
- **actually preflight pasted shell blocks with `bash -n` when a terminal is available**, especially when the block contains heredocs or nested Python; do not rely on visual inspection alone;
- for Python heredocs, keep statements on separate physical lines after `continue`/`raise` branches; avoid compact semicolon forms that can become invalid or unreadable after Telegram/Codex paste normalization;
- avoid staged-file verification patterns that pipe into a heredoc-backed Python command (`git diff ... | python3 - <<'PY'`), because the heredoc consumes stdin and the pipe data will not reach the Python script; prefer shell sorted-set comparisons or pass data via temp files/argv;
- prefer exact staged-file tests like sorted allowlist equality plus exact count before commit;
- if `git diff --cached --check` fails only on reviewed Markdown/report trailing whitespace, prefer a minimal whitespace-only fix guarded by exact line-number checks, then restage and rerun `git diff --cached --check`; do not bypass the whitespace gate unless user explicitly approves bypass;
- when running `git log --format` or any command containing `<`, `>`, `|`, `&`, or parentheses through shell-backed tools, quote the whole format argument or avoid shell metacharacters (`%x09`, `%x3c`, `%x3e` are safer); an unquoted `%an <%ae>` can be interpreted as redirection and make a successful commit verification look failed;
- if the plan is conceptually right but the command block is broken, return `REVISE BEFORE APPROVAL`, not approval with caveats.

### Secret-adjacent control-plane first checkpoint

When a repo has no commits yet and contains local runtime metadata, treat the first commit as a hygiene gate. Make a local commit before any remote/push, but only after exact allowlist staging. For the user's Infisical/Hermes control-plane pattern:

- keep `.infisical.json` local-only and verify with `git check-ignore -v`;
- never stage `.env`, auth/token/cookie/session files, SQL backups, or `EXTERNAL-REPOS/` nested checkouts;
- run secret-shape scans on approved source/report directories and `bash -n` on scripts;
- use `git add --dry-run -- <explicit allowlist>` before real staging;
- run a staged-path guard before `git commit`;
- no remote creation or push in the first checkpoint gate.

Session detail and reusable command shape: `references/control-plane-first-checkpoint-2026-05-05.md`.

### Local lockdown source preservation

When a strict-lockdown/security operation changes live-adjacent local source, preserve reviewed source changes without broad staging or pushing:

- exact-stage only the reviewed source patch;
- keep generated reports/digests separate;
- keep tunnel/firewall/security config local-only and permission-hardened;
- for important source patches in non-git folders, initialize a local-only checkpoint repo with a protective `.gitignore`, exact-stage source/requirements only, and configure no remote;
- verify py-compile/secret scan/staged path equality/health checks without gateway restarts.

Session detail and command shapes: `references/local-lockdown-preservation-2026-05-08.md`.

## Safe Away-Time Improvement Sprint

When user is unavailable and asks coordinator to “do whatever is necessary to make the system better,” treat it as permission for bounded proactive improvement, not blanket authority. Use a safe sprint pattern: read the current handoff, verify named blockers with direct evidence, run read-only system/product pulses, make local source/docs/ops hardening only, exact-stage and scan before local commits, rebuild/validate buyer artifacts when relevant, update handoff, and write a closeout. Do not restart services, mutate live providers/payment/accounts/website, push, send public messages, or read/print secrets without explicit approval.

Session-specific command shape and evidence: `references/safe-away-time-improvement-sprint-2026-05-09.md`.

## Dual-Agent Coordination

Parallel review is useful; parallel mutation is dangerous.

Use this loop:

```text
READ PHASE: Claude + Codex may inspect in parallel.
PLAN PHASE: coordinator merges outputs.
WRITE PHASE: exactly one writer owns the repo lock.
REVIEW PHASE: the other agent reviews the diff/commit plan.
COMMIT PHASE: only after local commit gate passes.
PUSH PHASE: only after explicit push gate passes.
CI/PR PHASE: monitor and feed results back into the ledger.
```

Hard stops for both agents unless explicitly unlocked: restarts, crons, legacy agent unpause, raw secret output, `.env` reads, staging, commits, pushes, `--no-verify`.

## Income / Opportunity Research Closeout Pattern

When closing out passive-income, low-input-income, trading, arbitrage, creator-product, or Tim Ferriss-style muse research, keep the review gate separate from launch/execution. A user saying tax/admin is handled means the tax blocker is addressed; it does **not** clear capital loss, platform, regulatory, product, claims, payment, public-posting, or operational risk. Use source/audience proof to choose one smallest private experiment, red-team no-loss/live-trading shortcuts separately, and return a compact `killed / best first lane / next safe gate` report. For the social-corpus rerun pattern, see `references/income-opportunity-social-corpus-closeout-2026-06-10.md`.

## Public Launch / First-Sale Gate Pattern

When user moves a product, landing page, or funnel from local build toward public launch, split approval into named stages instead of treating "go" as blanket permission. For premium/human-designed landing-page work, also use the taste-gate/DOM-overflow pattern in `references/premium-landing-page-taste-gates-2026-05-08.md` and the reusable CDP probe `scripts/premium_landing_page_audit.mjs` when Chrome remote debugging is available:

1. **Stage 1: storefront deploy only** — push/deploy reviewed website source, verify production URLs/browser/mobile, then stop. No payment, social, email, DM, or provider mutation.
2. **Stage 2: manual checkout route** — clarify buyer CTA and manual sequence: request checkout → user sends payment link/invoice → payment verified → ZIP/digital product delivered. Prefer manual first sale before automation. Verify email/MX if email is the CTA.
3. **Stage 3: distribution copy for review** — prepare platform-ready posts/DM replies, but add review-only warnings and require exact final-text approval before posting/sending/scheduling/boosting/pasting.

For launch copy, scan for risky claims and AI-slop phrases; remove even negative-example scanner triggers near launch. Include privacy language when asking for email in DMs. For beginner-facing free resources or mass-download/client-download artifacts that include copyable AI prompts, require paste-risk warnings before the prompt, repeated red lines inside each copyable prompt, and support/revision wording that matches the active approved offer. After any blocker fix, rerun the full post-fix verification loop; if tool cap/context interruption prevents that final loop, close as `LOCAL HOLD — post-fix verification incomplete`, not PASS. Record exactly which public gates were *not* crossed. Session-specific detail: `references/public-launch-gates-digital-product-2026-05-08.md` and `references/free-resource-client-download-prelaunch-qa-2026-06-11.md`.

For “100% operational / locked in” digital-product first-sale work, do not stop at product content or a generic ZIP. Build the commercial operating layer: pre-payment agreement, payment owner gate, order/refund tracker schema, personalized buyer ZIP only, exact ZIP validator, negative-path tests, delivery/support macros, custody bundle, and staging-only website/legal packet. Treat payment/provider changes, website deploys, pushes, public messages, and live service mutations as separate owner gates. See `references/first-sale-operational-lock-digital-product-2026-05-09.md`.

For beginner-facing digital products with dense setup docs, add a safe document-tutor onboarding pack when it reduces support burden: create a buyer-facing NotebookLM learning pack, wire it into `START-HERE`/`READ-FIRST`, require its key files in the ZIP/folder validator, and verify the rebuilt buyer ZIP or folder-form transfer contains the pack. The pack must say NotebookLM teaches only and must warn against uploading secrets, private workspace files, customer data, screenshots with account details, and payment/account records. For live buyer-pilot days, create a two-document control pair at the transfer root: a NotebookLM-ready blueprint/master source plus a practical step-by-step guidelines/resource map; update the root readme to point at both. Before telling user to load the package onto a human target machine, run a deterministic technical simulation gate over the folder-form transfer and return `PASS`/`HOLD`; fix package-side blockers until PASS, while keeping the real human pilot as `NOT RUN` until it actually happens. If the change is material operator doctrine (for example validated workflow -> owner-approved promotion -> workflow guardian / takeover agent), cascade it through product source, buyer templates/skills, public website copy, active transfer folder, validators, manifests, and simulator expectations before reporting load PASS. When the first real install is also intended to harden the product before first client delivery, add a first-install issue tracker and patch-before-first-client gate: P0/P1 issues keep the first-client gate at `HOLD` until source is patched and verified; P2/P3 can be queued only with owner approval; avoid private pilot labels in buyer docs; ensure any starter skill/profile is `draft_only` and `owner_gated`. See `references/notebooklm-buyer-learning-pack-2026-05-09.md`, `references/buyer-pilot-day-packet-and-folder-refresh-2026-05-14.md`, `references/buyer-pilot-technical-simulation-gate-2026-05-15.md`, `references/operator-doctrine-cascade-and-family-pilot-load-gate-2026-05-15.md`, and `references/first-install-friction-gate-2026-05-15.md`.

For first-sale website polish and Stripe Payment Link gates, keep visual/source review separate from financial-provider setup: verify actual diffs/browser state, catch reveal-on-scroll and hero-hyphenation defects, treat headless mobile screenshots as inconclusive when viewport behavior is suspect, use the Mac LAN IP rather than `127.0.0.1` for phone QA, distinguish local polish from live production until exact-stage commit/push/deploy verification, and in production reports name the exact verified URLs while distinguishing root/homepage behavior from subpage behavior. Keep Stripe private data owner-only and require the user's exact public-link approval phrase before website CTA mutation. When the user’s target is premium/human-designed/creator-grade visual quality, do not treat technical markers, theme classes, or screenshot existence as a visual pass. Run a brutal taste gate against the exact public or local URL: product tangibility, art direction, hierarchy variation, specificity, motion intent, CTA clarity, and AI-slop signals. If the result is only a static reskin or generic SaaS dark-mode polish, return FAIL/HOLD instead of shipping or calling it premium. Also run DOM overflow audits at buyer-relevant widths; a page can look good in a saved screenshot while a live 1280px viewport has a right-edge gutter from an overflowing hero art element. For free-plus-paid site pivots, verify the two-door distinction in source and browser: free/public/resources language, paid/studio/offer language, no stale free-only/no-paid markers, no old pricing restored, no checkout/payment implication unless approved, and absolute credential-custody boundaries. Treat independent-review soft copy concerns that touch red lines as fix-before-PASS, then rerun build/routes/browser/scans after the *last* source change, including tiny alias/readability patches. If tool caps, context cuts, or interruptions happen before final fresh route smoke, browser/mobile checks, secret/copy scan, independent review, and preview cleanup complete, report `LOCAL HOLD — verification interrupted`, not PASS. When user explicitly points out repeated tool-cap failures on a launch/readiness lane, split the remaining verification into bounded one-shot Hermes cron jobs rather than continuing to solo inside the capped live turn. Use one job per phase (deterministic rebuild/buyer simulation, independent multi-agent review, repair/reverify, final closeout), attach the relevant review skills, restrict toolsets per phase, keep public/provider/payment/restart gates closed, and use `context_from` to pass completed evidence forward. Important limitation: `context_from` injects prior completed output but does not wait for upstream completion or trigger the next job; if true finish-triggering is required, use a single controller/no-agent wrapper instead, otherwise use conservative time buffers and instruct downstream jobs to HOLD when upstream evidence is missing. If restarting after old rounds already partially ran, preserve the original round numbering and name/status restart jobs by the phase they resume; do not label a leftover-gate run as a fresh `R1` unless it truly repeats round 1. Give user concrete start/check-back times and chain-position status (`old R1`, `restart phase now`, `where R4/final closeout is`) and only allow the final job to say `YES — 100% LOCAL READY` after every final gate passes. Keep the verdict split as `Local PASS / Public HOLD` only after final checks finish; deploy/payment/provider gates remain explicitly approved-only. Session-specific detail: `references/first-sale-website-stripe-gates-2026-05-08.md`, `references/premium-landing-page-taste-gates-2026-05-08.md`, `references/free-plus-paid-site-split-local-closeout-2026-06-11.md`, `references/free-plus-paid-site-split-tool-cap-hold-2026-06-11.md`, and `references/tool-cap-cron-chain-public-launch-2026-06-11.md`.

For this public AI library v0.2 first-sales website readiness, do not jump from a passing product ZIP to public website/payment launch. Start from the this public AI library product KB and exact ZIP validator output, verify the website still/currently reflects the intended package structure, delegate product/website/safety audits when package copy and public gates are involved, create local readiness prompts/packets inside the product lane, and require exact approval before local website mutation, push/deploy, Stripe/payment, DNS/provider, public send/post, or paid buyer ZIP delivery. If the Codex/background local-stage writer is later killed or reports an ambiguous termination, reverify the repo directly before finalizing; a killed process is a volatility signal, not proof of failure. When user later gives the exact storefront commit/push/deploy approval, treat it as a narrow storefront-only gate: re-run validation, exact-stage only the reviewed allowlist, verify private remote visibility and ahead/behind state, push to the connected route, then prove production with cache-busted marker checks and browser checks. Still preserve the payment/provider, DNS, product ZIP, public send/post, family pilot setup, and restart gates. If user says a buyer cannot choose between packages or the site has too much friction, run a buyer-journey audit before more launch automation: inspect homepage/package chooser, product-page manual checkout sequence, lower-tier/legacy pages, terms/privacy, and CTA wording; fix only clear blockers locally, align mailto/terms labels with visible tier names, run deterministic + browser + independent-review checks, and stop before commit/push/deploy unless explicitly approved. After user approves the buyer-friction publish gate, exact-stage only those reviewed files, verify private remote/ahead-behind, push via the existing route, prove production with cache-busted package-choice and checkout markers, then update closeout/handoff/product KB; scan added diff lines for new risky phrases and final file contents for stale public markers rather than failing on removed bad-copy lines. For a follow-up one-word approval like `go`/`keep going` after a prior closeout named push/deploy as the next gate, interpret it narrowly as that gate only, re-run pre-push validation, verify Vercel/GitHub commit status, prove production with cache-busted URLs and browser checks, and keep ZIP/payment/DNS/public-send/restart gates closed. If user approves a named website lane deploy such as this public AI library Consultancy, deploy only the already-reviewed commit, verify `www` redirect/canonical behavior with `curl -L` if Python URL tooling stops at `308`, and treat hidden mobile nav markers as CSS behavior rather than failure when DOM overflow/page markers pass. For static `.html` sites, verify both the file URL and the clean buyer-facing route (`/page.html` and `/page`, plus trailing slash if likely); if the clean route 404s, add/verify host rewrites before claiming the page is usable. When editing Vercel static-site routing, preserve existing `vercel.json` build/output/redirect/rewrite settings: compare `git show HEAD:vercel.json` to the working diff before committing. Vercel green is not enough; live-test current clean routes, old aliases, root, `www`, terms/privacy, and any historical `/build`/solution aliases. If Vercel rewrites or `cleanUrls` do not make legacy aliases work in production, add tiny static alias pages with canonical/meta-refresh fallbacks and re-prove all aliases return `200`. Also verify the **root/front-door buyer journey**: users usually land on the bare domain, not on a pasted subpage path, so the homepage must visibly route them into the new lane and browser click-through from root must prove the deeper service routes work. If user names a different domain than the deployed one (for example `.ai` vs `.com`), test both and report unresolved DNS as a separate provider gate, not as a successful website deploy. Session detail: `references/dwai-static-clean-route-404-2026-05-10.md`, `references/website-front-door-route-verification-2026-05-10.md`, and `references/vercel-static-clean-alias-live-proof-2026-05-13.md`. If user later says to finish everything outstanding, separate coordinator-executable leftovers from owner/buyer gates: rebuild and validate current founder-ready/template and current pilot ZIPs only when the freeze/delivery gate explicitly calls for a ZIP; otherwise keep product artifacts in folder form, validate the exact folder, and prove no new ZIP was created. Update validators and release ledgers, commit only source/report evidence, and explicitly label human/payment/buyer actions as remaining gates rather than coordinator leftovers. Production marker checks should use durable copy markers and be case-insensitive for ordinary prose unless exact capitalization is itself required; inspect live text before treating a single case-variant marker miss as deploy failure. For website/mobile QA, do not treat Chrome CLI screenshots as final proof of horizontal clipping; if screenshots and DOM behavior conflict, run true Chrome DevTools Protocol emulation with `Emulation.setDeviceMetricsOverride` and compare `innerWidth`, `documentElement.scrollWidth`, and `body.scrollWidth`. Use `scripts/chrome_cdp_viewport_check.py` when Chrome remote debugging is available, and see `references/website-mobile-cdp-viewport-qa-2026-05-10.md`. Session-specific detail: `references/dwai-v02-first-sales-website-local-stage-2026-05-10.md`, `references/background-process-termination-reverify-2026-05-10.md`, `references/dwai-v02-public-storefront-deploy-2026-05-10.md`, `references/buyer-friction-website-audit-2026-05-10.md`, `references/spec-kit-capability-pack-public-deploy-2026-05-10.md`, `references/dwai-consultancy-live-deploy-2026-05-10.md`, and `references/digital-product-final-artifact-closeout-2026-05-10.md`.

## Generated Product Folder Before ZIP Freeze

For this public AI library/digital-product artifacts, user prefers active/generated product folders to stay unzipped until the paid-delivery ZIP freeze. If a request says “rebuild the ZIP” but user adds folder-first language, narrow the gate to a folder artifact: copy only buyer-safe package contents, write placeholder `LICENSEE.txt` / `READ-FIRST.txt` that clearly mark the artifact as pre-purchase/review-folder, validate the exact folder, prove no new ZIP exists for the run, and stop. When preparing an existing pilot/transfer folder after product-source changes, first compare the transfer buyer-pack file count and mandatory recently added files against the canonical product source; refresh the folder-form copy if stale, then regenerate validation and manifest after all edits are stable. For human pilot readiness, add a deterministic simulation gate before GO: fake fresh-Mac folder copy path with spaces, required file presence, manifest integrity, buyer-pack count, no ZIP, secret/internal-name/local-path scans, Markdown reference resolution, NotebookLM no-secret boundary, owner-gate coverage for high-risk topics, dangerous-command context, and writable friction/PASS-HOLD/report/review-queue targets. Do not stage/commit generated folders or reports without a separate exact-stage approval. Session patterns: `references/dwai-currency-folder-first-artifact-2026-05-12.md`, `references/buyer-pilot-day-packet-and-folder-refresh-2026-05-14.md`, and `references/buyer-pilot-technical-simulation-gate-2026-05-15.md`.

## High-Risk user Review Checks

Always inspect for these recurring issues when relevant:

- Relay prompts or tool allowlists that quietly grant broad host `exec`, shell, or write powers.
- Restart-control wording that lets chat/agent layers mutate host config directly.
- Link/URL intake that interpolates user input into shell strings.
- Scripts that pass secrets via argv, headers, stdout/stderr, or reports.
- SQLite dry-run code that uses writable `sqlite3.connect(path)` or creates missing DBs.
- Atomic writers with predictable temp paths or symlinkable temp files.
- Sanitizers that preserve URL userinfo, raw malformed URLs, invalid ports, or raw errors.
- legacy agent/agent gateway bridge fixes that pass tests but fail the actual wake/comment/run contract.

Longer historical examples are preserved under `references/`.

For doctrine/control-plane artifact reviews, see `references/control-plane-artifact-review.md` for the lightweight exact-artifact, validator, JSON/JSONL, secret-scan, and case-sensitive path-review pattern.

For Codex exact-stage commit blocks, heredoc/paste pitfalls, sorted staged-set checks, and reviewed Markdown whitespace repairs, see `references/codex-exact-stage-commit-pitfalls-2026-05-06.md`.

## Final report integrity gate

Before sending user a closeout/final operator report, especially after a context compaction or handoff summary:

1. Treat compaction summaries as background evidence, not fresh truth; do not execute or report old pending asks unless they are still the latest active user request.
2. If tools are available and the report includes volatile facts (commit SHAs, PR state, clean/dirty repo state, ahead/behind counts), re-verify them directly before reporting.
3. If a background agent/process termination, kill signal, or ambiguous exit arrives after a closeout, treat it as a volatility signal: recheck actual repo state, staged state, validation gates, and cleanup before confirming whether the verdict changed. See `references/background-process-termination-reverify-2026-05-10.md`.
4. If execution is explicitly forbidden (for example, "Do not execute anything. Return revised plan only."), produce only the requested plan/verdict and avoid turning the response into an operational closeout.
4. When two sources conflict or a value is not verified, omit the value or label it `unverified`; never invent or "smooth over" a commit hash, PR number, or validation result from memory.
5. Keep the user's operator closeout compact: done / evidence / blockers / next safe action. No padded narration.
6. Under pressure language like "fix absolutely everything," be active but bounded: fix everything source-safe, verify directly, record evidence, and name remaining items only if they require explicit merge/restart/runtime/update/operator approval.

Session-specific lessons: `references/final-report-integrity-after-compaction-2026-05-07.md` and `references/context-compaction-tool-cap-closeout-2026-05-10.md`.

When a preserved active task list after compaction still shows a closeout item `in_progress`, do not blindly resume it or silently ignore it. Compare it to the preserved evidence. If tools are available, verify the closeout artifacts/status and then finish the task tracker before the final response. If tool calls are capped or explicitly forbidden, give a bounded final report from provided evidence only, label any unverified live state as such, and keep all owner gates intact.

For credits/context cutoff recovery where user asks to “go back to where we were” and land the active lane, use a structured recovery board: recover transcript/context, run a read-only pulse, delegate scouts, synthesize done/missed/blockers/today-actions/approval-gates, write a local landing report, verify the report, then give one compact next approval phrase. If a transcript scout times out, safely fall back to local Hermes SessionDB queries of recent Telegram sessions/messages, with schema inspection and credential-shape redaction before printing. Do not treat “update everything” as permission for updates/restarts/deploys/provider mutations. Session detail: `references/cutoff-recovery-land-the-plane-2026-05-12.md`.

For remaining-gates closeout after user grants broad control, actively close what coordinator can prove and mutate safely, but split owner/provider gates out explicitly. Safe closable gates include private repo creation/push after clean-status + gitleaks/secret-shape scans, loopback-only Hermes dashboard start without gateway restart, profile-local auth smoke tests without secret reads, product folder validation without ZIP creation, and exact-stage closeout report commits. Keep DNS/provider/payment/social sends/buyer ZIP delivery/gateway restarts owner-gated unless separately approved. Session detail: `references/remaining-gates-closeout-after-cutoff-2026-05-12.md`.

For a follow-up “fix everything except X” instruction after a zoom-out gap audit, convert the gap list into a bounded task board and close only coordinator-safe/source-safe items. Keep the excluded owner/human gate open and explicitly marked not run. Watch for these non-obvious closeout fixes: recurring delta jobs that dirty tracked reports, profile-agent cron bodies that need deterministic collector fallbacks, buyer/public internal-name leakage, folder-form transfer validation with relative paths only, and false health alerts from endpoints that simply do not implement `/health`. Use strict high-confidence secret-value scans so warning examples like `sk-` or `BEGIN PRIVATE KEY` do not become false blockers. Session detail: `references/non-family-pilot-gap-fix-closeout-2026-05-13.md`.

## Output Format

Use a compact report:

```markdown
# coordinator Review / Closeout Verdict

## Scope
- repo/path:
- files/artifacts:
- gate:

## Evidence
- deterministic checks:
- secret scan:
- reviewer pass:
- git/remote state:

## Verdict
PASS / FAIL / REVISE / INCONCLUSIVE

## Material Findings
- ...

## Required Fixes or Next Safe Action
- ...
```

## Common Pitfalls

1. Treating Markdown doctrine as low-risk when it changes live authority.
2. Letting Codex/Claude self-reports substitute for direct file and git verification.
3. Running a full review loop for tiny low-risk artifacts and creating review drag.
4. Allowing two agents to stage or commit in the same repo.
5. Pushing source closeout and runtime activation in the same gate.

## Verification Checklist

- [ ] Correct gate chosen: plan, post-build, repo hygiene, dual-agent, or push/PR.
- [ ] Diff/artifact inspected directly, not only summarized by the builder.
- [ ] Secret scan reports no raw values.
- [ ] Runtime/local/generated/secret-adjacent files are not staged accidentally.
- [ ] Remote and visibility are verified before push/PR.
- [ ] Final verdict names the next safe action.
