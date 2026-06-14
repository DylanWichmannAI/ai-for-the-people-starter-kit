---
name: github-repo-intake
description: Track, clone, and integrate GitHub repos user sends across sessions.
  Maintain a living master inventory. Ensure repos are cloned, analyzed, and queued
  for integration — never left as "research prompts" or SKILL.md wrappers only.
category: github
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Github Repo Intake

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# GitHub Repo Intake & Integration Tracking

## First Principle

When user references a GitHub repo, the **default action is to clone it immediately and drive it to a working contained implementation**, not spend days asking for approval gates.
Research prompts, SKILL.md wrappers, and "I'll look into this" are insufficient.
The code must land on disk before any analysis happens, and the next default is to run/install/smoke it in a safe contained lane until it either works or hits a real hard blocker.

the user's repo-drop approval counts as approval for normal contained implementation steps: clone, install dependencies, build, run local/loopback services, create sandbox files, run tests/smokes, patch repo-local code, and self-assess/self-approve the next step. Do **not** ask user to approve every phase. Return to user only when the repo is working, when a concise final verdict is ready, or when a true blocker appears.

Stop and ask only for hard boundaries: destructive actions, public deploy/push, payment/provider/account changes, credential exposure/secret handling uncertainty, production/live-system mutations, gateway/agent gateway/Hermes restarts, or a credible risk of complete system danger.

## Intake Workflow

### Step 1: Clone immediately
```bash
mkdir -p ~/github-repo-intake
cd ~/github-repo-intake
git clone --depth 1 <repo-url>
```

If the clone is large, use blobless/sparse clone:
```bash
GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 --filter=blob:none --sparse <repo-url>
```

### Step 2: Catalogue in master inventory

Append to `~/github-repo-intake/MASTER-INVENTORY-<YYYY-MM-DD>.md`:
- URL
- Clone path
- What it does (from README)
- Why user wants it (from session context)
- Status: `CLONED` / `ANALYZED` / `INTEGRATED` / `ARCHIVED`
- Date requested

### Step 3: Analyze for system fit

Read the README, scan the structure, identify:
- Language / runtime requirements
- What problem it solves
- How it maps to the user's stack (Hermes, agent gateway, Claude Code, Codex)
- Integration complexity
- Cloud/SaaS dependencies (red flag — needs user approval)

### Step 4: Produce integration plan or rejection note

If viable: write a one-page integration plan with stop conditions.
If not viable: document why and archive.

For privileged AI workspace/admin-console repos, use the status **ADOPT CANDIDATE / CONTAINED PILOT** until a loopback-only, auth-enabled smoke proves value. The plan must state what it will not replace, which live systems are out of scope, and the rollback path.

### Step 4a: Contained local pilot gate for AI apps/admin consoles

When user requests implementation/pilot writes for a repo that can run a web UI, agents, credentials, or automations:

1. Keep it in the intake directory or another named sandbox; do not wire it into agent gateway/Hermes/gateway/Cloudflare yet.
2. Bind to loopback only (`127.0.0.1:<port>`). Verify the port is listening locally and not publicly exposed.
3. Enable auth before UI use. Store generated admin credentials in a local `data/` or equivalent file with mode `0600`; do **not** paste secrets into chat.
4. Register provider endpoints through the app's own credential store when possible, then verify secrets are masked/encrypted at rest.
5. Probe provider setup in two layers:
   - `/models` or equivalent proves the key/base URL is accepted.
   - a tiny chat/completion proves billing/quota/generation actually works.
   Treat these as separate gates: model listing can pass while generation fails due to quota.
6. Verify UI + backend: login screen loads, `/health`/`/ready` or equivalent pass, authenticated status works, and a test session/job can be created.
7. Write a pilot status file in the repo with URL, process/session id, credentials location, configured endpoints/models, verification results, current blocker, and rollback/kill command.
8. For user closeout, write a concise repo verdict plus a Desktop packet under `/path/to/your/workspace>-<repo>-contained-pilot/` with: verdict, stack role, evidence, risks, next gates, and a secrets policy. Keep secrets and raw provider error bodies out of the packet; verify obvious key/token patterns before calling it done. For privileged AI workspaces, also run the artifact-policy gate in `references/privileged-ai-workspace-smoke-matrix.md`: local topology/task metadata can be unsafe even when no raw secret is present.
9. Leave live-system integration for a later explicit approval after the contained pilot is green.

See `references/contained-ai-app-pilot.md` for the baseline pilot checklist and provider-quota pitfall.

For privileged AI workspace/admin-console repos with notes, memory, docs, tasks, webhooks, provider keys, API tokens, gallery/files, or shell/action routes, also use `references/privileged-ai-workspace-smoke-matrix.md`. Promotion needs more than a booting UI: prove loopback-only exposure, auth gates, UI shell, real CRUD with cleanup, provider generation, targeted security/ops tests, and explicit rollback. A policy conflict such as anonymous/`user=None` owner filtering is a HOLD gate until code and tests agree on single-user vs auth-enabled behavior.

For LLM-provider probes, use `references/llm-provider-reality-and-redaction-gate.md`: split endpoint listing from tiny generation and tool-call probes, classify upstream auth/quota/billing as provider blockers rather than app blockers, and redact provider error bodies before writing reports, tests, or chat summaries.

When user is strongly convicted about a repo and explicitly says to implement it, use `references/high-conviction-ai-repo-contained-pilot.md`: act first through a contained local pilot, avoid premise-debating, connect provider keys only through protected local/app credential paths, run full/targeted tests plus smoke matrix and secret scans, and separate `GO for local pilot` from `HOLD for ecosystem wiring`.

For code-intelligence, code graph, local CLI analyzer, or MCP-adjacent indexing repos, use `references/contained-code-intelligence-node22-smoke.md`: build from a disposable archive/copy, prove the intended Node runtime, index only a synthetic fixture first, capture CLI/API query evidence, and keep live repo indexing plus MCP/Hermes/agent gateway wiring held until a later promotion gate.

After the synthetic code-intelligence smoke passes and user approves one real-repo test, use `references/codegraph-one-repo-contained-pilot.md`: index only a sanitized contained copy, purge env/secret-shaped files before first index, prove real symbol/callgraph value, verify canonical-source mutation boundaries, secret-scan target/logs/closeout, and keep MCP/agent wiring on HOLD.

When user asks for a batch to be researched/tested over the next day or two and says to come back only when complete, use `references/multi-repo-deep-pilot-cron-chain.md`: create a Desktop workpack, split local-only lane jobs, chain review/gap-fill/final jobs with `context_from`, restrict toolsets, block recursive scheduling, secret-scan the workpack, and deliver only the final synthesis to user.

### Step 5: Implement in the contained lane

For a repo user sent to use/implement, do **not** stop at a queue or plan unless he explicitly asked for planning only.

Default execution loop:

1. Clone/update persistent repo copy.
2. Create a contained Desktop/worktree/sandbox lane when needed.
3. Install/build/run locally or loopback-only.
4. Run tests/smokes and patch repo-local issues until the smallest real working proof exists.
5. Self-assess each step against the safety boundaries above; self-approve routine contained steps.
6. Write the evidence/verdict after it is working or truly blocked.

Only ask user midstream for hard-boundary actions: public deploy/push, payments, provider/account changes, secrets, destructive mutations, production/live-system wiring, gateway/agent gateway/Hermes restarts, or complete-system-danger risks.

## Sources to Check During Rectification Audits

When user says "I sent you repos and you lost them" or asks for a "complete" inventory, **exhaust ALL sources before declaring done**. user expects comprehensive coverage, not "the ones I remembered."

Search order and methodology:

1. **Session transcripts** — `session_search(query="github.com OR \"github.com\"", limit=10, sort="oldest")` then scroll forward/backward. Hermes sessions are a primary source.

2. **IG DMs** — `/path/to/your/workspace — user sends himself repos via IG. Parse recursively; regex: `r'https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)'`

3. **Link archive** — `/path/to/your/workspace — 2,000+ URLs. Filter where `source` is `user_direct`, `manus_*`, or `ig_*`. Same regex.

4. **Manus transcripts** — `~/Downloads/manus-*.md` — 20+ chat transcripts. Bulk grep for `github.com/owner/repo`.

5. **Research docs** — `~/Documents/AI-Repo-Research-*.md`, `~/Downloads/DREAM_TEAM.md`, `~/Downloads/FULL_INVENTORY.md` — the user's own research compendiums.

6. **Evaluation projects** — `~/Desktop/ARCHIVE/` dated folders — contain CONTEXT.md, REPORTS/, and EVIDENCE/ from repo evaluations user commissioned.

7. **Prompts and handoffs** — `~/.agent gateway/prompts/` and `~/.agent gateway/handoff/` — pending tasks and session state.

8. **Claude Code history** — `~/assistant-config-dir/projects/`, `~/assistant-config-dir/plans/`, `~/assistant-config-dir/file-history/` — CC terminal research and plans.

9. **Physical clone directory** — `~/github-repo-intake/` — verify what's actually cloned vs what's referenced.

10. **VS Code / Git logs** — `~/Library/Application Support/Code/logs/` git output, `~/Library/Application Support/gk/repoMapping.json` for Graphite mappings.

**Verification step:** After compiling the list, normalize URLs (strip `.git`, trailing dots) and deduplicate. Then check clone status with `git remote -v` in each candidate directory.

## Canonical Inventory

The living master inventory lives at:
- `~/github-repo-intake/user.md`

This file tracks:
- All 37 repos user explicitly sent/requested
- Clone status (cloned / archived / pending / not cloned)
- Integration status (RUNNING / INSTALLED / NOT INTEGRATED / ARCHIVED)
- Category, source, and relevance to 2026 direction
- the user's own repos (separate list)

Update this file after EVERY repo-related action: clone, archive, integration, or evaluation.

## Audit Methodology

When user asks for a "complete" inventory, never rely on memory. Exhaust ALL sources:

1. **Session transcripts** — `session_search(query="github.com OR \"github.com\"", limit=10, sort="oldest")`
2. **IG DMs** — `~/ig_self_dms_raw.json` (regex: `r'https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)'`)
3. **Link archive** — `~/link_archive_merged.json` (filter by `user_direct`, `manus_*`, `ig_*`)
4. **Manus transcripts** — `~/Downloads/manus-*.md`
5. **Research docs** — `~/Documents/AI-Repo-Research-*.md`, `~/Downloads/DREAM_TEAM.md`, `~/Downloads/FULL_INVENTORY.md`
6. **Evaluation projects** — `~/Desktop/ARCHIVE/` dated folders
7. **Prompts and handoffs** — `~/.agent gateway/prompts/`, `~/.agent gateway/handoff/`
8. **Claude Code history** — `~/assistant-config-dir/projects/`, `~/assistant-config-dir/plans/`, `~/assistant-config-dir/file-history/`
9. **Physical clones** — `~/github-repo-intake/`, `~/repos/`, `~/.agent gateway/workspace/`
10. **Running processes** — `ps aux` for services like LightRAG, Goose, Nexus
11. **Config references** — `~/.agent gateway/lightrag/`, `~/assistant-config-dir/skills/`, `~/.hermes/skills/`
12. **VS Code logs** — `~/Library/Application Support/Code/logs/`, `~/Library/Application Support/gk/repoMapping.json`

**Verification:** After compiling, normalize URLs (strip `.git`, trailing dots), deduplicate, then check clone status with `git remote -v` in each candidate directory. Also check `ps aux` for running services.

## Pitfalls (learned from failures)

### Pitfall 0: Arguing the repo premise / stalling after user decides
**What happened:** user sent a repo he strongly wanted implemented and explicitly said not to talk him out of it. Repeating caveats before acting reads as stalling.
**Fix:** Move immediately into contained intake: clone/check the repo, run safe local gates, and separate enthusiasm from promotion. You can still enforce security and hold gates, but phrase them as execution gates, not as reasons to avoid trying.

### Pitfall 1: "Research only" trap
**What happened:** user asked for Graphify, Nexus, Spec-kit. I created research prompts, evaluated them, wrote SKILL.md wrappers. Never cloned the actual code.
**Fix:** Clone FIRST. Analysis happens on the cloned code, not on the GitHub web page.

### Pitfall 2: Skill wrapper without repo
**What happened:** `supermemoryai/agent gateway-supermemory` had a SKILL.md in `.agents/skills/supermemory` but the actual repo was never cloned.
**Fix:** SKILL.md wrappers must point to a cloned directory or be deleted.

### Pitfall 3: Temp inspection only
**What happened:** `KeygraphHQ/shannon` was inspected in `/tmp/shannon-inspect.XXXXXX` and discarded.
**Fix:** All inspections must happen in `~/github-repo-intake/` or a persistent project directory.

### Pitfall 4: Archiving without tracking
**What happened:** `RightNow-AI/openfang` was cloned into `coordinator-repo-intake` but later moved to ARCHIVE without integration tracking.
**Fix:** Any repo moved to ARCHIVE gets a note in the master inventory with reason and recovery path.

### Pitfall 5: Confusing the user's own repos with sent repos
**What happened:** I reported "21 repos" thinking that was the full picture. user meant repos he SENT me, not repos he OWNS.
**Fix:** Keep two lists: the user's own repos vs. repos user sent for integration.

### Pitfall 6: Partial inventory trap
**What happened:** user asked for "every GitHub repo I've ever sent." I produced 21 repos from memory and declared it complete. user replied: "there are still many other GitHub repos that I've sent in the past that will be available somewhere in transcripts that you need to find. This is not the full list."
**Fix:** Before declaring ANY inventory "complete," run the exhaustive 12-source audit above. Say "I've found N repos so far; here's the list and the sources checked. Continuing to search remaining sources..." Never say "here's the full list" until all sources are exhausted.

### Pitfall 7: Clone status without runtime check
**What happened:** Reported LightRAG as "not cloned" because it wasn't in `~/github-repo-intake/`. It was actually RUNNING in `~/.agent gateway/lightrag/` since April 2026.
**Fix:** Always check `ps aux` and `~/.agent gateway/`, `~/assistant-config-dir/skills/`, and other integration locations before reporting "not integrated."

### Pitfall 8: Social carousel repo batches need extraction + batch reporting, not one-off repo handling
**What happened:** user sent Instagram carousel links with multiple repo screenshots. Treating only the explicit URL or first visible image misses repo names and loses the batch-level priority picture.
**Fix:** Use `references/instagram-carousel-repo-batch-intake.md`: inspect requested and adjacent `img_index` items, use browser vision for screenshot text, resolve repo owners with GitHub search/metadata, clone persistent copies, update the canonical inventory, and write a Desktop-accessible verdict report with first-pilot routing and red lines.

- No cloud/SaaS dependency integration without user approval
- No repo integration that breaks existing daily workflow
- No "I'll look into this" — clone or explicitly reject with reason
- Gateway restarts only by user, Claude Code, or Codex

## references/

- `references/2026-05-28-rectification-log.md` — Full transcript of the rectification audit that revealed these gaps
- `references/link-archive-breakdown.md` — How to parse `link_archive_merged.json` for GitHub URLs
- `references/exhaustive-repo-inventory-methodology.md` — Complete 10-source search methodology, regex patterns, and canonical inventory format
- `references/instagram-carousel-repo-batch-intake.md` — How to extract, clone, batch-evaluate, inventory, and report GitHub repos user sends via Instagram carousel screenshots
- `references/contained-code-intelligence-node22-smoke.md` — Contained Node 22 smoke for code-intelligence/code graph/MCP-adjacent repos: disposable build copy, synthetic fixture indexing/query/context proof, no live repo indexing or MCP wiring
- `references/codegraph-one-repo-contained-pilot.md` — Follow-on one-real-repo contained pilot: sanitized target copy, pre-index secret purge, real symbol/callgraph proof, source mutation boundaries, secret scans, and HOLD for MCP/agent wiring
- `references/repo-drop-fast-contained-implementation-correction-2026-06-08.md` — user correction: repo/tool drops must become fast contained implementations with self-assessed routine steps; sanitize contained fake fixture/doc secret-shapes and retry instead of approval-churn HOLDs
- `references/codegraph-contained-workspace-safeblock-closeout.md` — Closeout pattern when a contained CodeGraph workspace prep safely blocks before indexing; includes no-op proposed registry diffs plus source/registry boundary verification
