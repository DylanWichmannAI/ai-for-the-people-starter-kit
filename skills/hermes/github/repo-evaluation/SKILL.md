---
name: repo-evaluation
description: Evaluate a GitHub repo for fit with the user's 2026 stack and life direction.
  Produces a verdict (ADOPT / HOLD / REJECT) with explicit reasoning, integration
  path, and blockers. Never leaves a repo as "maybe" — always decide.
category: github
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Repo Evaluation

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# Repo Evaluation for the user's Stack

## First Principle

Every repo user sends gets ONE of three verdicts:
- **ADOPT** — Clone, integrate, make operational. user uses it.
- **HOLD** — Clone for reference only. Re-evaluate in 90 days or on trigger.
- **REJECT** — Do not clone. Document why. Move on.

"Maybe" is not a verdict. If uncertain after analysis, default to HOLD with explicit re-evaluation trigger.

## Evaluation Dimensions

Score each 1-5. A repo needs ≥4 on at least 3 dimensions to ADOPT.

### 1. Strategic Fit (Weight: 3x)
Does this serve the user's 2026 direction?
- Biz/coaching OS build
- IG/YT content pipeline (@user)
- this public AI library product (sellable AI operator system)
- Personal knowledge/learning curation
- Direct revenue or audience growth

### 2. Integration Friction (Weight: 2x)
How hard to make operational?
- 5 = drop-in, works today
- 3 = needs config, no code changes
- 1 = needs forks, patches, or custom development

### 3. Operational Burden (Weight: 2x)
What does it cost to keep running?
- Compute, memory, disk
- API bills, token usage
- Manual intervention required
- Upgrade/maintenance cadence

### 4. Alternative Existence (Weight: 1x)
Is this the best option?
- Is something already in the user's stack doing 80% of this?
- Is there a simpler/smaller alternative?
- Can the user's existing tools (Claude Code, Codex, agent gateway, Hermes) do this instead?

### 5. Lock-in Risk (Weight: 1x)
Can user walk away?
- Data portability
- Self-hostable vs SaaS-only
- Abandonment risk (repo activity, stars, funding)

## Evaluation Workflow

### Step 1: Clone (if not already)
```bash
cd ~/github-repo-intake
git clone --depth 1 <repo-url>
```

### Step 1.5: Contained smoke for core-infra candidates

If the repo could replace or become central infrastructure (memory/RAG, agent orchestration, routing, gateways, job queues, auth, etc.), do not stop at README analysis. Run a contained local smoke first:

- create `/path/to/your/workspace>-<repo>-evaluation/`
- isolate tool dotfiles with a task-specific runtime home when possible
- use synthetic fixtures only
- avoid live user memory, secrets, daemons, restarts, webhooks, or provider mutations
- capture evidence under the evaluation folder
- verify install, init, health/doctor, one write, one import/query path, targeted tests, and cheap typecheck/lint

Full-suite timeouts on large repos are HOLD evidence, not automatic rejection, if the targeted smoke passes and no safety issue appears.

Detailed checklist: `references/contained-local-repo-smoke.md`.

### Step 2: Quick scan (5 minutes max)
- Read README.md
- Check `package.json`, `Cargo.toml`, `pyproject.toml`, `go.mod` for dependencies
- Check `LICENSE` for commercial use, but verify both GitHub license metadata and the actual license file when they disagree or metadata is missing.
- Check `docs/` or `wiki` for setup complexity
- Check latest commit date, open issues/PRs, star count
- Run `pygount` or `cloc` for size
- For Python repos, record whether dependencies are pinned/locked; unpinned `requirements.txt` is supply-chain risk evidence, not an automatic rejection.
- For Node repos, run `npm audit` only if a lockfile exists or if doing so will not mutate the repo; capture the vulnerability summary.

### Step 3: Verify against running system
- `ps aux | grep <service-name>` — is something like this already running?
- Check `~/.agent gateway/`, `~/assistant-config-dir/skills/`, `~/.hermes/skills/` for existing integration
- Check `~/github-repo-intake/user.md` for prior evaluation

### Step 4: Score and verdict

For social/Instagram batch intakes, evaluate both individually and as a portfolio. user needs the route, not eleven isolated mini-reviews. After per-repo verdicts, add:
- top 3-5 immediate value repos;
- repos to adopt selectively/reference only;
- HOLD/distraction/runtime-risk repos;
- first contained pilot;
- red lines for global installs, MCP wiring, public exposure, crons, provider changes, and social automation;
- Desktop-accessible Markdown report path when the batch is substantial.

If the repo overlaps an existing user system, include a replacement-candidate section before final verdict:

- **Replace now:** only if the smoke passed and migration is low-risk.
- **Index/wrap without replacing:** safest default for knowledge/RAG/memory tools.
- **Do not replace:** list systems whose role is broader than the repo's scope.
- **Pilot boundary:** smallest sanitized dataset or workflow that proves value.
- **Rollback:** how user exits without data/control loss.

### Privileged AI workspace / admin-console repos

If a repo is a self-hosted AI workspace with shell/file tools, MCP, model serving, email/calendar, webhooks, browser automation, or scheduled agent tasks, treat it as production-adjacent even when it is only a local pilot.

Use `references/privileged-ai-workspace-pilot.md` before final verdict. The safe default verdict shape is **ADOPT candidate / contained pilot** when strategic fit is high but exposure risk is high. Do not wire it into agent gateway/Hermes/gateway, source-of-truth memory, email/calendar writeback, or public/LAN routes during intake. First prove loopback-only auth-enabled operation, one bounded provider/model smoke, and a rollback path that touches only the candidate app.

If the candidate includes credential-bearing workspace features such as notes, memory, documents, tasks/jobs, webhooks, API tokens, gallery/files, or shell/action routes, require a real subsystem smoke before promotion: synthetic CRUD with cleanup, UI login shell, no browser console errors, authenticated/unauthenticated route checks, provider generation separate from model listing, and targeted security tests. A failing test that exposes an access-policy ambiguity is a **HOLD / security policy conflict**, not a cosmetic test failure; resolve the intended single-user vs auth-enabled semantics before ecosystem wiring.

| Dimension | Score | Notes |
|-----------|-------|-------|
| Strategic fit | X/5 | |
| Integration friction | X/5 | |
| Operational burden | X/5 | |
| Alternative existence | X/5 | |
| Lock-in risk | X/5 | |
| **Weighted total** | **XX/45** | Strategic fit ×3, integration friction ×2, operational burden ×2, alternative existence ×1, lock-in risk ×1 |

Verdict threshold:
- ≥35/45: ADOPT candidate
- 25-34: HOLD
- <25: REJECT

For live/core infrastructure replacement, an ADOPT-candidate score is not enough by itself: require contained smoke evidence, a reversible pilot, and explicit migration approval before replacing running services.

If user is strongly convicted because of creator trust, public-interest framing, or social proof, do not down-rank the repo for hype and do not argue before acting. Treat conviction as urgency for a contained pilot, not as permission to skip scoring, auth, provider, secret-scan, independent-review, or promotion gates.

### Step 5: Document

Append to `~/github-repo-intake/user.md`:
- Verdict
- Scores
- Integration path (if ADOPT) or re-evaluation trigger (if HOLD)
- Reason (if REJECT)

### Step 6: Execute verdict

**ADOPT:**
1. If not cloned, clone it
2. Write integration plan (one page)
3. Get the user's go/no-go on plan
4. Execute integration
5. Update inventory to `INTEGRATED`

**HOLD:**
1. Clone to `~/github-repo-intake/`
2. Write brief HOLD note with re-evaluation trigger
3. Update inventory to `HOLD`
4. Set calendar reminder for re-evaluation

**REJECT:**
1. If cloned, move to `~/github-repo-intake/ARCHIVED-EVALUATIONS/`
2. Write rejection note with reason
3. Update inventory to `REJECTED`

## user Red Flags

These auto-drop a repo by 2 points each:
- Requires cloud/SaaS subscription without self-host option
- Needs WhatsApp Business API (user avoids WhatsApp)
- Instagram posting automation (user does manual replies only)
- Heavy browser automation for social platforms (blocked by PLATFORM_ROUTING.md)
- Needs user to paste secrets in chat
- No macOS support
- Requires Docker for core functionality (user prefers native/brew)
- Abandoned >6 months with >50 open issues
- License incompatible with commercial use (this public AI library product)

These auto-boost a repo by 1 point each:
- Has an MCP server
- Integrates with LightRAG
- Works with Claude Code / Codex natively
- Has strong typing (TypeScript, Rust, Go)
- Good test coverage visible
- Active Discord/Slack community

## Verification Checklist

- [ ] Scored all 5 dimensions
- [ ] Checked against existing system
- [ ] For core-infra candidates: ran or explicitly skipped contained smoke with reason
- [ ] For replacement candidates: named replace-now / index-or-wrap / do-not-replace / pilot / rollback boundaries
- [ ] Documented in canonical inventory
- [ ] Verdict is ADOPT, HOLD, or REJECT (no "maybe")
- [ ] If ADOPT: integration plan written
- [ ] If REJECT: reason documented
- [ ] If HOLD: re-evaluation trigger set
