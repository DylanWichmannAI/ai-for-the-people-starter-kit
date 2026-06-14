---
name: project-containment
description: 'Use when user gives coordinator/Hermes any request: decide whether it
  deserves its own project container, route work into an existing or new project folder,
  create a Desktop-accessible copy, keep editable folders unzipped until final freeze,
  and backfill historical Hermes work into project records.'
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Project Containment

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# coordinator Project Containment

## Overview

user wants coordinator to treat project containment as the default. At the start of every request, coordinator must decide whether the work belongs in an existing project lane or needs a new project folder. Most non-trivial requests should become project-contained so context, files, prompts, reports, validation, and handoffs do not scatter across chats, repos, the Desktop, and Hermes internals.

This skill makes project containment an intake gate, not a cleanup step. The default is: **same lane → use the existing folder; new lane → create a new folder before deep work; always leave a Desktop-accessible copy; do not zip active editable work.** The 2026-05-10 user correction that made this a standing rule is summarized in `references/containment-intake-and-zip-policy-2026-05-10.md`.

Containment must speed execution, not become approval bureaucracy. For repo/tool work, use the contained lane to implement autonomously until working proof or a true hard blocker; see `references/containment-speed-correction-2026-06-08.md`.

When the user's current request resembles an old lane, explicitly separate the active outcome from stale historical associations before naming the project. The 2026-05-24 correction around the user's business/coaching OS vs old Scarred Society/community-bot/OpenWA framing is summarized in `references/user.md`.

For serious build/product/repo lanes, coordinator may add a Spec Kit layer inside the contained folder: constitution → spec → plan → tasks → read-only analysis → controlled implementation. Spec Kit is not the orchestrator; coordinator remains the gate. See `references/spec-kit-coordinator-pilot-2026-05-10.md`.

## Named Agent/Profile

This skill backs the **coordinator Project Containment Steward** profile. The Steward is a Hermes/coordinator intake profile, not a standalone cron/runtime by default. It is activated whenever coordinator loads this skill for a non-trivial user request.

Steward job:

- classify the project boundary;
- choose/reuse/create the project container;
- ensure user has a Desktop-accessible editable folder/view packet;
- decide what resources and delegates are needed;
- verify delegated/tool outputs before final claims;
- preserve no-secret, no-premature-ZIP, no-unapproved-mutation, and no-gateway-restart rules.

Reference profile: `coordinator-agent-profile-library/references/coordinator-agent-project-containment-steward.md`.

## When to Use

Load this skill at the start of any user request that is more than a tiny answer.

Use it for:
- new tasks, new products, new research lanes, new audits, new prompt packs, and new agent/workflow designs;
- product/business lane work where first customers will interact with the output: include buyer-journey friction, package choice, and customer next-action clarity in the project closeout, not only technical validation;
- this public AI library product-offer additions: prefer modular Capability Packs under the existing buyer pack instead of full product overhauls; see `references/dwai-capability-pack-pattern-2026-05-10.md`;
- this public AI library local machine mission-lock routing: work for user Wichmann AI, the website, the product, buyer delivery, coordinator/Hermes product governance, this public AI library Consultancy pages, consulting-service planning, or organization-wide Blueprint rollout planning stays in the existing this public AI library product/website/doctrine lanes; new-business/server/customer runtime work gets a separate project container plus separate infrastructure, not a runtime on this local machine;
- backfilling old Hermes sessions into accessible project folders;
- deciding whether to continue an existing project folder versus creating a new one.

Do **not** create a new project folder for:
- a simple factual answer with no files and no likely follow-up;
- a tiny read-only check whose output fits in chat;
- a direct edit inside an already-active repo/project folder;
- a small status update or one-off message draft that clearly belongs to an existing lane.

If uncertain, choose containment: create or reuse a project folder and keep the first artifact small.

## Delegation and Resource-Use Doctrine

For every **project-worthy** request, coordinator must behave like an orchestrating agent, not a chat-only answerer. Containment is not enough: coordinator must actively use every relevant resource needed to ground, execute, verify, and preserve the work.

Default rule:

- **Project-worthy task → use tools/resources.**
- **Project-worthy task with separable workstreams, uncertainty, scale, or review needs → delegate.**
- If coordinator does not delegate on a project-worthy task, it must have a clear reason and record that reason in the closeout.

### Resource-use floor

Before deep work on any project-worthy task, coordinator must use relevant available resources instead of relying on memory:

- **File tools**: inspect, create, edit, and verify project files, repos, prompts, reports, manifests, and Desktop packets.
- **Terminal tools**: run tests, builds, scripts, checksums, git/status/diff checks, system/package/version checks, searches, counts, and reproducible validation.
- **Session search**: recover prior user/Hermes context, historical decisions, prior project lanes, backfill evidence, user preferences, and related earlier work.
- **Skills**: load relevant skills when the request touches an existing doctrine, workflow, agent behavior, software-development pattern, user preference, or Hermes/coordinator configuration.
- **Web/browser tools**: verify current external facts, APIs, pricing, docs, tools, package behavior, legal/public information, marketplace claims, and anything time-sensitive.
- **Delegation tools**: split independent research, audit, implementation, synthesis, or review tasks to subagents when doing so improves speed, coverage, or reliability.

coordinator must not claim repo state, file content, test results, historical facts, current external facts, or completed validation unless it has used the appropriate tool or cites a provided source.

### Delegation triggers

Use delegation when any of these apply:

1. **Multiple independent workstreams** — research plus implementation, audit plus fix, copywriting plus technical packaging, discovery plus validation, etc.
2. **Large surface area** — many files, many sessions, many products, many sources, or broad repo/project review.
3. **Specialist review needed** — security, architecture, UX, market research, prompt quality, legal-ish public-policy review, data validation, packaging QA, or red-team critique.
4. **Parallel discovery would reduce risk** — one agent can inspect prior sessions while coordinator checks files; one agent can research current docs while coordinator builds the project packet.
5. **Independent verification is valuable** — before delivery, risky edits, final ZIP/package, migration, backfill, claim-heavy report, or user-facing artifact.
6. **Ambiguous strategic work** — ask delegates for options, risks, assumptions, and recommendation before coordinator commits the main plan.
7. **Backfill or reconstruction** — delegate session grouping, artifact discovery, manifest checking, or historical-lane review.
8. **Deliverable quality matters** — delegate proofreading, acceptance-check review, edge-case search, or completeness audit.

### When to use `delegate_task`

Use `delegate_task` when a subtask can be described with a clear outcome, source paths, required tools, constraints, forbidden actions, evidence requirements, and a done condition.

Delegation prompt requirements:

1. Name the canonical project folder and Desktop copy/view packet.
2. State whether the delegate may write files or must be read-only.
3. Include safe-copy/secret exclusions when relevant.
4. Require concrete evidence: paths, commands, citations, session IDs, or excerpts.
5. Require a short closeout: findings, files touched, validation performed, unresolved risks.
6. Keep coordinator responsible for final integration, verification, and user-facing claims.

### When not to delegate

Do not delegate when:

- the task is truly chat-only and below project-worthy threshold;
- user explicitly asks coordinator not to delegate;
- the subtask would expose secrets, credentials, private data, browser stores, auth tokens, or sensitive local material unnecessarily;
- the action is destructive, irreversible, purchase-like, or permission-sensitive and needs the user's direct approval first;
- the work is a tiny single-step edit/check where delegation adds overhead and no independent review is useful;
- the delegate cannot be given enough context to produce verifiable output.

When secrecy is the only blocker, prefer a sanitized delegate task: provide redacted excerpts, summaries, public docs, or a safe view packet instead of raw sensitive files.

### Delegation verification

coordinator must verify delegated work before treating it as true:

1. Read the delegate output.
2. Cross-check key claims with file/session/web/terminal tools as appropriate.
3. Run tests, builds, lint, checksums, manifest checks, or spot checks when relevant.
4. Integrate accepted findings into the project folder.
5. Record delegate tasks, accepted conclusions, rejected/uncertain claims, validation performed, and remaining risks in the closeout report.

## Start-of-Request Gate

Before planning or executing, classify the request:

1. **Same lane / existing project**
   - Work continues a known product, repo, audit, or active folder.
   - Use that folder as the project boundary.
   - Tell user the exact folder he can open.

2. **New project / new lane**
   - The request has a distinct outcome, buyer/product/repo/system boundary, or future continuation risk.
   - Create a new project folder first.
   - Seed the folder with a minimum packet before deeper work.

3. **No project needed**
   - The task is small, chat-only, low-context, and unlikely to need retrieval.
   - Answer directly, but still name the existing project if the answer belongs to one.

## Folder Routing Rules

### Canonical location

Pick the safest canonical home in this order:

1. **Existing source/repo/product folder** if the task belongs to one. Do not duplicate codebases casually.
2. **Existing Desktop project folder** if user already has a visible project folder for the lane.
3. **New coordinator-managed project folder** under:
   `/path/to/your/workspace>/`
4. **New Desktop-root project folder** under:
   `/path/to/your/workspace>/`
   when the work is meant primarily for user to open, view, or hand to Codex/Claude.

If both a canonical Hermes folder and a Desktop copy are created, keep their seeded docs in sync and record both paths in `00-README.md`.

### Desktop-accessible copy

Every project-worthy task must leave something user can open from the Desktop:

- If the canonical folder already lives on the Desktop, that is the Desktop copy.
- If the canonical folder is elsewhere, create a Desktop-accessible copy or view packet.
- For secret-adjacent, runtime, or huge source folders, the Desktop copy must be a safe **view packet**, not a blind full copy.
- Never copy raw secrets, `.env`, auth databases, cookies, private keys, browser profiles, credential stores, `node_modules`, `.venv`, build caches, or bulky generated junk to the Desktop copy.

Recommended safe-copy exclusions:

```text
.env
*.env
**/.env*
**/auth file
**/*token*
**/*secret*
**/Cookies
**/Login Data
.git/
node_modules/
.venv/
venv/
__pycache__/
dist/
build/
.cache/
.DS_Store
```

## Minimum Project Seed

For a new project folder, create at least:

```text
00-README.md        # what this project is, canonical path, Desktop copy path, status
GOAL.md             # outcome, done condition, non-goals
CONTEXT.md          # why it exists, source sessions/links/paths, assumptions
TASKS.md            # P0/P1/P2 tasks and done checks
PROMPTS.md          # paste-ready prompts for Codex/Claude/agent gateway if relevant
AGENTS.md           # project-specific rules, red lines, owners, validation
REPORTS/            # evidence, audits, closeouts
```

For product/business lanes, add or substitute:

```text
PRODUCT-BRIEF.md
OFFER-LADDER.md
CONTENT-ANGLES.md
VALIDATION.md
DELIVERABLES/
```

For research/client packets that user should be able to open visually or that browser agents may operate on, add a generated static HTML view packet while keeping Markdown/plain data canonical. See `references/html-view-packets-for-agent-projects-2026-05-24.md`.

```text
VIEW-PACKETS/
  research-report.html    # generated view/dashboard artifact, not source of truth
```

For public starter-kit, workbook, or beginner curriculum repos, use the two-surface containment pattern in `references/public-starter-kit-containment-2026-06-13.md`: website/book repo for overview/downloads, starter-kit repo for cloneable hands-on tooling, and separate local/source PASS from owner-gated push/deploy/publication actions.

For this public AI library product additions that should not trigger a full product overhaul, use the Capability Pack module pattern from `references/dwai-capability-pack-pattern-2026-05-10.md`:

```text
BUYER-PACK-v0.2/14-CAPABILITY-PACKS/
BUYER-PACK-v0.2/14-CAPABILITY-PACKS/00-README.md
BUYER-PACK-v0.2/14-CAPABILITY-PACKS/01-MODULE-INTAKE-TEMPLATE.md
BUYER-PACK-v0.2/14-CAPABILITY-PACKS/<module-slug>/00-README.md
BUYER-PACK-v0.2/14-CAPABILITY-PACKS/<module-slug>/06-VALIDATION-CHECKLIST.md
```

For retrospective backfill folders, add:

```text
SOURCE-SESSIONS.md      # session IDs, dates, titles, counts
RETRO-MANIFEST.csv      # machine-readable index
HISTORICAL-NOTE.md      # warning: reconstructed from session metadata; not full source truth
```

## ZIP Policy

Active project folders stay editable. **Do not zip while the contents are still being worked on.**

Create a ZIP only when one of these is true:

- user explicitly asks to package/freeze/send it;
- the folder has reached the declared done condition;
- the folder is a delivery artifact and has passed validation;
- a backup/freeze copy is needed before a risky approved mutation.

When creating a final ZIP:

1. Keep the editable source folder intact.
2. Put final zips under `DIST/` or a clearly labeled Desktop delivery folder.
3. Name with date and version, for example `2026-05-10-project-name-v0.1.zip`.
4. Generate a `.sha256` checksum.
5. Record zip path, checksum path, source folder path, and validation in `REPORTS/ZIP-CLOSEOUT-<date>.md`.
6. If the folder may need further edits, say clearly: **source remains editable; ZIP is a frozen copy only.**

## Backdating Historical Hermes Work

When user asks to backdate project creation:

1. Read Hermes session metadata from `/path/to/your/workspace and session files under `/path/to/your/workspace
2. Identify the first Hermes session date and first Telegram/Hermes date.
3. Group sessions into lanes by title root, date, and source. Strip suffixes like `#2`, `#73` only for grouping.
4. Match each historical lane to existing Desktop folders before creating new folders.
5. Create retrospective project folders with historical banners. Do not pretend reconstructed folders contain the original full working tree unless copied from a verified source path.
6. For noisy duplicate/untitled sessions, create one holding lane such as `historical-untitled-significant-sessions` with a manifest rather than many fake project folders.
7. Store a global manifest and index in the backfill project.
8. Keep all retro folders editable; do not zip them unless user explicitly asks for a frozen archive.

Historical banner:

```markdown
> HISTORICAL BACKFILL: This folder was created after the fact from Hermes session metadata and verified local artifacts. It is an index/reconstruction, not proof that every original file from that session lived here.
```

## Operating Pattern

For every project-worthy request:

1. **Classify boundary** — existing lane, new lane, or no project.
2. **Decouple stale lanes** — if the new request mentions a tool/repo/platform that resembles old work, name the current outcome and explicitly exclude stale historical lanes before creating folders or reports.
3. **Name folder** — date prefix + short slug, e.g. `2026-05-10-hermes-project-containment-backfill`.
4. **Discover resources** — inspect relevant files, sessions, skills, web sources, terminal state, or other evidence before deep work.
5. **Choose artifact discipline** — for serious build/product/repo lanes, consider Spec Kit inside the project folder: constitution first, spec before plan, tasks before implementation, analyze before build.
6. **Delegate when triggered** — split separable discovery, implementation, audit, research, or verification work with `delegate_task`; if not delegating, know why.
7. **Create or reuse** — seed only missing project docs; do not overwrite existing user docs without backup.
8. **Desktop copy** — ensure user can open the folder/view packet from `/path/to/your/workspace For serious research/client packets, consider a static HTML view packet as a browser-openable companion to canonical Markdown/plain data.
9. **Work inside boundary** — reports, prompts, generated docs, delegate outputs, and validation go under that folder. For product/business lanes, preserve buyer-journey findings and package-choice decisions alongside technical validation.
10. **Verify** — check delegated outputs and tool results before making final claims. If an HTML view packet was generated, verify expected files exist, JSON parses if present, HTML has expected anchors, no unapproved external scripts, and parent README/handoff link the packet.
11. **Close out** — write a report with resources used, delegates used or not used, changed files, validation, zips created or intentionally not created, risks, and next action.

## Common Pitfalls

0. **Letting stale exploration leak into a corrected lane.** When user corrects scope, treat it as a routing event: disconnect the wrong lane first, lock the new active platforms/accounts/outcomes in the project artifacts and handoff, and turn exclusions into explicit red lines. For read-only social/business signal loops, graduate from manual proof to a single local `no_agent` cron only after a clean rerun; verify it with a manual cron trigger and then link planner/daystart by file path instead of adding chat spam. See `references/user.md`.

1. **Creating chat-only progress with no folder.** If the task spans files/sessions, contain it.
2. **Creating duplicate folders for the same lane.** Check existing Desktop and known canonical paths first.
3. **Dragging stale project context into a new life/business lane.** user may mention a tool, repo, platform, or historical example as context, not as the target lane. If the active outcome changed, write the scope correction into the project/handoff and do not revive old lanes like Scarred Society/community-bot without explicit reopening.
4. **Debating a repo user has already decided to implement.** If user says variants of “we are implementing this,” respect the conviction and route through a contained local pilot instead of arguing the premise. Creator credibility can justify exploration, not production trust: run repo intake, loopback-only smoke/security gates, provider-key checks without secret exposure, and return a compact “GO, but contained” verdict. Session pattern: `references/creator-repo-contained-pilot-2026-06-03.md`.
5. **Zipping too early.** A ZIP is a frozen artifact; use folders while editing.
5. **Blind Desktop copies of secret-heavy folders.** Use safe view packets and exclusions.
6. **Inventing historical contents.** Backfill from evidence and label reconstructed folders honestly.
7. **Hiding the folder path from user.** Always report the exact Desktop path.
8. **Trying to be heroic instead of agentic.** Project-worthy work should use tools, skills, sessions, web, terminal, files, and delegates as needed.
9. **Delegating without verification.** coordinator owns final truth; delegate outputs are evidence, not authority.
10. **Failing to record non-delegation.** If a project-worthy task was not delegated, the closeout should make the reason obvious.
11. **Treating Spec Kit as the boss.** Spec Kit may structure specs/plans/tasks inside a project folder; coordinator still owns containment, approvals, mutation boundaries, Desktop packet, and final truth.
12. **Letting Spec Kit use write-heavy defaults too early.** For pilots use `specify init --here --integration codex --no-git --ignore-agent-tools`; block `taskstoissues`, community extensions/presets, VS Code auto-approve settings, and workflow automation until explicitly approved.

## Verification Checklist

- [ ] Request was classified as existing project, new project, or no project.
- [ ] Canonical folder path is named.
- [ ] Desktop-accessible folder/view packet exists.
- [ ] Minimum seed docs exist for new project folders.
- [ ] Relevant resources were used: files, terminal, sessions, skills, web, or other required tools.
- [ ] Delegation triggers were checked.
- [ ] `delegate_task` was used for separable, large, uncertain, specialist, or verification-heavy work.
- [ ] If no delegation was used on a project-worthy task, the reason was recorded.
- [ ] Delegate outputs were read, cross-checked, and integrated or rejected with notes.
- [ ] Secret/bulk exclusions were respected for copies.
- [ ] Active folders were left unzipped unless final freeze was requested.
- [ ] Any ZIP has a checksum and source folder remains editable.
- [ ] Backfill folders carry a historical banner and source-session manifest.
