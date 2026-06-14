# this public AI library AI Operator Buyer Pilot Readiness — 2026-05-13

## Why this reference exists

user clarified that the this public AI library product is not a static document/template pack. It is a buyer-run local AI Operator setup system:

- buyer installs VS Code, Claude Code, Codex, Hermes, Git/GitHub tooling, and optional Infisical;
- buyer drops the product folder/ZIP plus prompts into a project/Hermes flow;
- Hermes acts as coordinator/scheduler/router;
- Claude Code acts as primary builder;
- Codex acts as reviewer/fixer;
- agents take over every setup/config/review task that is safer or better for an agent;
- red lines prevent anything that compromises security, accounts, payment, public reputation, or system stability.

This reference captures the reusable pattern for future product/readiness work.

## Naming rule

Do not put the user's internal assistant name in public website copy, buyer docs, new-user docs, family pilot/tester install artifacts, public launch packets, or folder-form RC artifacts.

Use public/buyer language such as:

- AI Operator
- local operator system
- Hermes coordinator
- Claude Code builder
- Codex reviewer
- secret custody / Infisical-ready vault

Internal historical reports may preserve evidence, but buyer-facing artifacts must be scrubbed.

## Agent autonomy model

The correct model is not “humans do all sensitive setup.” It is:

1. Agents do every safe, repeatable, precise task.
2. Agents prepare account/provider checklists, local files, repo structure, workflows, validation, Hermes profiles/skills, and Infisical paths.
3. Agents can guide account creation and secret storage.
4. Secret values never enter model/chat/log/report context.
5. Humans appear only at red-line gates.

Owner/human gates remain mandatory for:

- Terms of Service/legal consent;
- payment/billing/card entry;
- MFA/passkeys/CAPTCHA/recovery codes/KYC;
- broad OAuth consent;
- first real secret entry unless using a secret-blind local/vault UI;
- public deploy/send/post/push/visibility mutation;
- destructive or high-blast-radius changes;
- recurring scheduler activation;
- provider/account/security-setting mutation.

### user proactive-mode correction

When user says “keep going,” “stop waiting for me,” “be proactive,” or similar, continue through obvious safe gates in the active lane instead of asking him to choose mechanics. In this class of work, safe proactive gates include:

- re-running validation;
- exact-staged commits;
- pushing already-reviewed website commits and verifying production;
- creating a private source backup repo after secret scans and visibility checks;
- creating Desktop folder-form transfer packets;
- recording closeout evidence;
- converting leftover same-day jobs to verify-only watchdogs.

Still stop for hard red lines: raw secrets, payment/provider/DNS/account-security mutation, public posting/sending, service restarts, destructive cleanup, native scheduler install, or paid-delivery ZIP freeze unless explicitly scoped.

## Infisical / secret custody pattern

Preferred doctrine:

```text
Agent prepares the vault path and command. Owner types the value locally. Agent verifies by name/status only.
```

Reusable steps:

1. Fake-secret gate first.
2. Use path-scoped secret names.
3. Never paste real values into chat.
4. If a CLI wrapper is used, retrieve/use the secret inside a subprocess only.
5. Print only status/count/name, never value.
6. Verify with dummy values before real provider secrets.
7. Stop at MFA/OAuth/payment/account-security gates.

Implementation lesson from this session: provide an actual helper script, not docs only. The helper should use a hidden local prompt, pass the value to Infisical/secret manager via a temp file or equivalent non-echoing mechanism, delete the temp file, and print only success/failure/name/path status.

## Safe external command-pack adaptation

When adapting external autonomous-loop/command packs:

- inspect, do not run raw installers;
- strip native scheduler mutation: no crontab, LaunchAgents, systemd, Task Scheduler, self-wakeup;
- strip account/provider/payment mutation;
- strip raw secret/env handling;
- strip broad home-directory scans;
- convert to bounded project-local commands;
- add explicit closeout and validation requirements;
- install into the user's local Claude Code commands only when approved;
- also copy safe commands into the buyer pack if the product needs them.

The 2026-05-13 conversion produced these safe command classes:

- `/operator-cycle` — one bounded work cycle;
- `/operator-depth-check` — read-only depth audit;
- `/operator-evolve` — local reusable capability proposal/build;
- `/operator-schedule-proposal` — proposal only, no active schedule.

## Website/public readiness pattern

For this public AI library website/product pages, final readiness requires production proof, not only local commits:

1. Pre-push: repo visibility, branch/ahead status, exact changed files, secret scan, internal-name scan, `git diff --check`.
2. Push reviewed website commit(s).
3. Wait for deployment provider status when available.
4. Verify production `.html` URLs and clean URLs.
5. Preserve old shared aliases with either provider rewrites or static alias pages if rewrites do not work.
6. Verify live content markers, zero internal-name hits, zero visible `.html` links, and zero high-confidence secret shapes.
7. Browser-check root journey and representative aliases.
8. Mobile-check at least 430/390/375/320 widths for root, product page, and consultancy/core funnel page.

Vercel/static-site pitfall from this session: `cleanUrls`/rewrites may not rescue all legacy aliases. If a legacy route still 404s, add tiny static alias/redirect pages (for example `dw-ai-solutions.html`, `solutions.html`, `consultancy.html`, `build.html`) and re-verify live routes.

Chrome CDP pitfall from this session: `/json/new` may require `PUT`. When connecting to `webSocketDebuggerUrl`, build the request path as `u.path + ('?' + u.query if u.query else '')`; appending a bare `?` can produce `No such target id`/500 handshakes.

## family pilot / real-buyer pilot pattern

For a non-dev pilot, do not aim to finish the full setup in one sitting. Prove the route first.

First hour:

1. Put kit on Desktop.
2. Open Start Here and Pilot Runbook.
3. Confirm red lines in plain English.
4. Install/check VS Code, Claude Code, Codex, Hermes.
5. Open Claude Code in the kit folder.
6. Run plan-only prompt.
7. Have Codex review the plan.
8. Stop at first owner gate.
9. Record friction log.

Day-one success is:

- buyer can find/open kit and workspace;
- Claude Code can plan;
- Codex can review;
- owner gates are clear;
- no secrets enter chat;
- Hermes has a profile/skills path or clear blocker;
- Infisical custody tested with dummy names/values only;
- one dummy/public-data workflow runs;
- PASS/HOLD evidence exists.

### Transfer folder shape

Prefer a Desktop folder-form transfer packet before any ZIP freeze:

```text
FAMILY-PILOT-local-machine-PILOT-TRANSFER-YYYYMMDD/
  00-READ-ME-FIRST-FAMILY-PILOT-PILOT.md
  01-FIRST-HOUR-CHECKLIST.md
  02-FAMILY-PILOT-PILOT-FRICTION-LOG.md
  03-FAMILY-PILOT-PILOT-PASS-HOLD-REPORT.md
  04-PASTE-INTO-CLAUDE-CODE-FIRST.md
  05-PASTE-INTO-CODEX-REVIEW.md
  AI-Operator-Setup-Kit-.../
  MANIFEST.sha256
  VALIDATION.json
  VALIDATION.md
```

Top-level paste prompts prevent a non-dev pilot from hunting inside the kit. Generate `MANIFEST.sha256` and validation files after adding prompts. Validation should record file count, byte count, internal-name hits, secret-shape hits, helper existence/executable, and `zip_created: false`.

## Private source backup pattern

If product source has no remote and user is in proactive mode, create a private GitHub backup after checks:

1. Confirm repo status and untracked artifacts.
2. Add/restore `.gitignore` protections so generated folders such as `DIST/`, logs, local orders, caches, and temp files do not get swept into source commits.
3. Run secret-shape scan and `gitleaks`.
4. Commit only source-safe closeout/protection files.
5. Create or select a **private** GitHub repo.
6. Add `origin`, push `main`, verify `gh repo view` visibility and `ls-remote` head.
7. Record the private source repo in closeout/memory.

## Validation checklist for same-day readiness

Before saying ready:

- [ ] Website public surfaces contain zero internal assistant-name hits.
- [ ] Buyer pack contains zero internal assistant-name hits.
- [ ] Website launch packet contains zero internal assistant-name hits.
- [ ] Folder-form RC/DIST artifact contains zero internal assistant-name hits if it will be handed to family pilot/testers.
- [ ] family pilot transfer folder contains zero internal assistant-name hits if created.
- [ ] High-confidence secret-shape scan is zero on public/buyer/tester surfaces.
- [ ] Safe command files exist in source buyer pack, local Claude Code commands, and any tester artifact.
- [ ] Command scan has zero unsafe activation hits for raw installer, crontab, LaunchAgent, register-task, self-wakeup, or next-wakeup scheduling.
- [ ] Pilot runbook exists in source and tester artifact.
- [ ] family pilot/internal readiness packet exists if user is testing with family/non-dev pilot.
- [ ] Product and website `git diff --check` pass.
- [ ] `gitleaks` passes on product, website, and control repos before/after push.
- [ ] Production routes return 200 and include expected content markers.
- [ ] Clean routes and legacy aliases return 200.
- [ ] Visible `.html` links on public pages are zero.
- [ ] Mobile overflow at 430/390/375/320 is zero on key funnel pages.
- [ ] Exact-stage only; do not `git add .`.
- [ ] No restart/payment/DNS/provider/account/public-send/native-scheduler mutation.
- [ ] No buyer ZIP freeze until pilot PASS.

## Same-day job update pattern

When user has a same-day deadline and safe scheduled jobs already exist, update only the relevant one-shot jobs. Do not alter recurring monitors unless necessary.

Good one-shot closeout jobs:

- website/product readiness closeout;
- family pilot pilot safe slice;
- end-of-day buyer readiness PASS/HOLD.

Child jobs should have limited toolsets (`terminal`, `file`, `session_search`) and no `cronjob` tool unless their purpose is scheduler maintenance.

If live work completes before one-shot jobs run, convert remaining one-shots to verify-only watchdogs. Their job becomes: re-check known-good state, report PASS/HOLD, and avoid duplicate build/push/deploy/ZIP/scheduler work.

## Session evidence from 2026-05-13

Final state from the full readiness session:

- Website deployed and live at `https://your-domain.example/`.
- Website commits deployed:
  - `634b591 copy: align AI operator product positioning`
  - `3cc8eb9 fix: enable clean buyer routes`
  - `d6c2fe4 fix: preserve legacy clean aliases`
- Live route set returned 200: `/`, `/mac-ai-operator-setup-kit`, `/dw-ai-solutions`, `/solutions`, `/agent-blueprint`, `/agent-blueprint-story`, `/dw-ai-consultancy`, `/consultancy`, `/privacy`, `/terms`, `/build`.
- Public/live internal-name hits: 0.
- Visible `.html` link hits: 0.
- Mobile CDP checks: 12 checks across 320/375/390/430 widths, max overflow 0.
- Product source private repo: `your-org/dwai-ai-operator-setup-kit-product`.
- Product source head after prompt-transfer evidence: `2946fbdc9eb9c544dd1f1761502555beb7c6f4ca`.
- family pilot transfer folder: `/path/to/your/workspace
- family pilot validation: internal-name hits 0, secret-shape hits 0, Infisical helper exists/executable, ZIP not created.
- Control closeout pushed at `98b7b46 docs: record verify-only follow-up jobs`.
- Remaining one-shot jobs converted to verify-only:
  - `8b0562f4f44c`
  - `3c68c6eff661`
  - `3c8ed6e56a45`
- `gitleaks`: no leaks on product, website, and control.

Keep this as a pattern, not as permission to repeat exact commits/paths without checking current state.
