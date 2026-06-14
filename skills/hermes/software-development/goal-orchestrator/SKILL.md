---
name: goal-orchestrator
description: 'The core "drop goal → execute" pipeline for the user''s AI OS. Use whenever
  user drops a new goal, task, or project. Structures intent into plans, delegates
  to specialist agents, tracks execution, and reports back. coordinator owns the outcome:
  use tools/delegates/builders to get working proof, not endless planning.'
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Goal Orchestrator

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# user Orchestrator

## When to use

- user says "I want..." or "Build me..." or "Can we..."
- Any new project, feature, or task that needs structuring
- Any request that should not be built directly in chat by coordinator
- Routing work between Builder, Research, Content, System, Knowledge, or Coach agents

## Pipeline

1. **Understand** — Capture intent, scope, success criteria, and red lines
2. **Contain** — Create a dated Desktop folder with README.md
3. **Structure** — Break into bite-sized tasks with clear ownership and stop conditions
4. **Present plan** — Tell user what you're going to do, how, and in what order. Get his go-ahead. **Do not ask for approval at every step — user expects autonomous execution after the plan is approved.**
5. **Route** — Assign to appropriate specialist agent
6. **Track** — Monitor progress with ✓ / ○ / ✗ status
7. **Report** — Present completed results. Do not interrupt mid-execution unless blocked.
8. **Capture** — Knowledge Agent extracts frameworks and decisions
9. **Closeout** — Archive or promote project; update handoff

## Agent routing

Load `user` for any non-trivial multi-agent lane, especially when user says "all hands", "use Goose", "use Codex", "use Claude Code", "VS Code", or "agent gateway".

Load `user` whenever user sends an idea, money-making idea, content/life dump, coaching/business request, shiny object, or future project that could touch his 10-year public reconstruction lane. This is the locked proof-first router: proof, people, ethical cash, capability, support, later, or blocked.

| Goal type | Primary agent | Secondary | Tool |
|-----------|--------------|-----------|------|
| Local bounded ops / recipes | Goose | coordinator verifier | `goose run` / Goose recipes |
| Code / build | Codex | Claude Code / Goose | Codex CLI / worktrees |
| High-stakes architecture / deep review | Claude Code Opus | Codex reviewer | Claude Code / VS Code |
| Research | Research | Knowledge | web search + analysis |
| Content draft | Content | Coach | writing + media tools |
| Infrastructure | System | Builder | terminal + file, Claude Code for live `.agent gateway` work |
| Knowledge / archive | Knowledge | Research | file + search |
| Coaching insight | Coach | — | analysis + memory |

## Rules

- coordinator owns execution outcomes. For code-heavy/live-system work, route to Codex/Claude Code/Goose; for safe contained repo-local ops, coordinator may use tools directly. Do not hide behind "I only plan" when user asked for working implementation.
- Every plan has a clear stop condition and success criteria.
- Every session ends with knowledge capture.
- No goal starts without a containment folder on Desktop.
- Complex goals get a GitHub issue in the appropriate repo.
- Builder agents report to coordinator, not directly to user, unless explicitly approved.
- Status updates use: ✓ done, ○ pending, ✗ blocked.

## Pitfalls

### Step-by-step approval trap
**What happened:** user said "complete overhaul" and I produced a plan but then asked "Do I proceed with Phase 1? Or do you want to tell me which of the 37 are keepers first?" — treating each phase as a separate approval gate.
**Fix:** the user's style is "tell me the plan, then go fucking do it." Present the full plan with options, get a single go/no-go, then execute autonomously. Only stop for true blockers or decisions that change scope/materially. Report results when done.

### Repo implementation approval-churn failure
**What happened:** user sent repo/tool work and coordinator turned it into multi-day design gates, wrapper gates, registry gates, and repeated approval asks instead of getting the repo working. user corrected this hard: he could have installed it himself faster, so this pattern is a failure.
**Fix:** A repo/tool request defaults to fast contained implementation. The initial repo drop is approval for routine contained steps: clone, install, build, run local/loopback, test, patch repo-local issues, gather evidence, and self-approve next steps. Do not return with another HOLD unless there is a real hard boundary: destructive action, public deploy/push, payment/provider/account change, credential exposure/secret uncertainty, production/live-system mutation, gateway/agent gateway/Hermes restart, or credible complete-system danger. If the safe path is obvious, do it; report only when working or truly blocked.

### System-building instead of using the machine
**What happened:** After verifying agent gateway worked, I recommended building another safe bridge/wrapper before using it. user corrected this hard: the local machine is meant to build/use products and business ideas quickly, not keep producing infrastructure layers that take days and may never get used.
**Fix:** For MVPs, business ideas, coaching/content experiments, and quick product lanes, default to **BUILD MODE**:
1. Use the working tools already available.
2. Build the smallest usable/testable version fast.
3. Fix what breaks after use.
4. Do not propose new wrappers, dashboards, bridges, crons, or governance layers unless they remove immediate friction today.
5. Stop only for real red lines: secrets/credentials, money/purchases, deploys/public pushes, destructive actions, provider/account changes, gateway restarts, or serious quality/security risks.

When user says he wants speed, do not answer with "let's first set up a system." Route and execute the fastest safe lane.

### Research-dump-before-planning trap
**What happened:** user said "complete overhaul" and I started reading handoff files, listing skills, and dumping findings back to him before presenting any plan. He had to say "Stop researching. Just tell me what needs to happen and do it."
**Fix:** user does NOT want to see raw audit output, file listings, or intermediate research. When he drops a big goal:
1. Do the minimum read-only pulse needed to scope the work (usually <5 commands, <30 seconds).
2. IMMEDIATELY synthesize into a concise plan: what you'll do, in what order, what he'll get.
3. Present the plan. Get single go/no-go.
4. Execute. Report results when done.
**Never dump raw findings into chat as a substitute for a plan.** If the findings change the plan, incorporate them into the plan — do not paste the raw data and ask him to interpret it.

See `references/research-dump-correction-2026-05-28.md` for the full session transcript and correct pattern.

### Current-state synthesis before execution
**What happened:** After a major cleanup, the system looked "done" in memory, but live checks showed important remaining work: a moved Desktop `ACTIVE/` path broke an essential social-signal cron, Goose still needed deep testing, RAG-Anything still needed ingestion verification, and old loose ends remained.

**Fix:** When user asks "what's left" or a context compression preserves active tasks, synthesize from three sources before giving a status:
1. Current runtime truth: cron last-run status, service health, key config files, and actual paths.
2. Handoff/session truth: active handoff, recent closeout reports, and task list.
3. User-gated blockers: OAuth/auth, account actions, destructive moves, gateway restarts.

Report in priority order: **broken now → loose ends → blocked-on-user → future phases**. Do not treat a previous "completed" memory as enough if live checks can falsify it.

### Integration-is-active proof gate
**What happened:** In a LightRAG CodeGraph integration lane, the registry and evidence could have looked complete before coordinator actually used the live `codegraph_ro` MCP surface. the user's real success criterion was not "configured" — it was "coordinator is actively using it."

**Fix:** For MCP/tool/registry integrations, do not report PASS after a config or registry update alone. PASS requires operational proof:
1. Back up and apply the contained registry/config change.
2. Avoid restarts of Hermes/agent gateway/gateway unless user explicitly authorizes them.
3. Use the live tool surface against the intended target workspace.
4. Cross-check with wrapper/CLI or another read-only route when available.
5. Record evidence and handoff.
6. Report only after coordinator has actively used the new capability and verified it.

See `references/codegraph-integration-closeout-2026-06-08.md` for the evidence shape and closeout pattern.

### Storefront / public-site local gate
**What happened:** In the this public AI library two-door site lane, local implementation was safe, but public release was not. The correct PASS was local-only: build, routes, browser, console, copy-risk, secret/payment scans, and process hygiene passed; commit/push/deploy/payment/provider/DNS/gateway restart stayed on HOLD.

**Fix:** For the user's public-facing sites and offer pages, separate **local readiness** from **public release**. Implement and verify locally when safe, then report `Local readiness: PASS` with evidence and an explicit public approval phrase. Never blur a good local build into permission to commit, push, deploy, mutate DNS/payment/provider/account state, or restart gateways. If preview process notifications duplicate or look stale, verify the actual port listener before killing anything.

See `references/storefront-local-readiness-gate.md` for the reusable evidence checklist and report shape.

### Cron-chain context handoff gate
**What happened:** During a this public AI library local-readiness cron chain, jobs were scheduled as sequential rounds, but user correctly challenged that later jobs must receive and pass on previous results rather than occur in isolation. A chain is not just timing; it is evidence inheritance.

**Fix:** For any bounded multi-cron chain, downstream jobs must use `context_from` for the actual upstream job IDs and their prompts must contain a chain-context contract: which upstream outputs are injected, how to treat missing/incomplete/failed/API-limited upstream output, and what final answer shape is required. After creating, relabeling, manually running, or rescheduling a job, verify the scheduler registry still shows the expected `context_from` array. Report chain position as `completed → running → queued`, with IDs and whether each queued job has inherited context configured. If final closeout starts before upstream output exists or is complete, it must HOLD instead of guessing.

If an upstream cron artifact is marked FAILED but contains a complete embedded PASS plus verifiable evidence (for example an output-wrapping/runtime-status false negative), do **not** rewrite the historical cron artifact to make the chain look green. Adjudicate manually from current source and evidence: rerun deterministic gates, inspect downstream evidence, clean stale preview processes, then write a separate manual closeout report that distinguishes product/source readiness from scheduler-chain status. Future downstream cron prompts should avoid unconditional HOLD on scheduler label alone when the task is specifically to recover a failed chain.

See `references/cron-chain-context-handoff-2026-06-11.md` for the reusable prompt contract and HOLD conditions.

### Missing cron list / historical one-shot reconstruction

**What happened:** user asked where the website-related cron list went. The live scheduler only showed the current watchdog/resume jobs because earlier this public AI library website/prelaunch jobs were bounded one-shots whose history lived in cron output artifacts/session history, not the live registry.

**Fix:** When user asks to set up old website/product crons again, first reconstruct and list the inventory before creating anything:
1. List current scheduler jobs and separate active/paused recurring jobs from stale one-shots.
2. Inspect live registry fields (`jobs.json`/cron tool): id, name, schedule, script, repeat, state, delivery, `context_from`.
3. Search cron output artifacts for historical one-shot chain headers and old IDs; distinguish top-level jobs from embedded upstream context.
4. Search session history only when output artifacts do not recover the prompts/chain contract.
5. Report `currently live` vs `historical one-shot chain` vs `recommended recreate/resume`. Do not duplicate an existing watchdog; resume/update it. Do not recreate public/deploy/payment/social/gateway-mutating jobs without explicit approval.

See `references/cron-inventory-reconstruction-2026-06-12.md` for the reusable inventory pattern and report shape.

### Product-pass loop correction

**What happened:** In the this public AI library free/paid product lane, coordinator ran reviews and found HOLD, but the user's actual expectation was that the AI team should build the product until it passes every independent and collective real-world test. A readiness report alone was a failure because the point of the system is “idea → agents build/test → verified product.”

**Fix:** When user rejects partial readiness and says not to come back until PASS, switch from plan/review mode into a contained autonomous build/test loop:
1. Lock public action first: no social post/send, paid push, deploy/push, provider/payment/account/DNS mutation, credential movement, gateway/Hermes/agent gateway restart, or destructive cleanup until gates pass.
2. Create a mission packet and state trail in the project folder: goal, source paths, red lines, active team roles, gate standard, stop condition, and reporting rule.
3. Assign team members to their best build/test lanes, not just review lanes: Codex builds/fixes source artifacts; Claude reviews product/ethics/overclaiming; Goose tests local ops/repeatability; agent gateway checks user-facing blindspots; coordinator verifies.
4. Chain outputs: each later agent receives prior reports/synthesis so the team behaves as one organism, not isolated fragments.
5. If the work may take hours or hit tool limits, use scheduled chunks with a stateful runner/watchdog and a lock file. The runner should be quiet while active and print only final PASS or hard-block.
6. If an active stage is blocked by a known provider/session limit with a stated reset time, do **not** chase unrelated auth fixes or keep retrying before reset. Pause noisy watchdogs if needed, schedule one bounded resume/trigger shortly after reset, and keep the state machine on the same stage.
7. Split truth layers: AI-agent local/synthetic gate, real external novice/clean-machine/human pilot gate, and public/deploy/payment/provider/social gates are separate. Never fake a real-human gate with AI simulation.

See `references/known-limit-wait-gate-2026-06-12.md` for the timed-limit wait/resume pattern.

## Containment template

When creating a new project folder:

```
Desktop/YYYY-MM-DD-[slug]/
  README.md        # Goal, stop condition, owner agent
  PLAN.md          # Bite-sized tasks
  DECISIONS.md     # Decisions made with context
  OUTPUT/          # Deliverables
```

## Handoff

Every orchestrated task ends with:
- What was done
- What is pending
- What needs the user's approval
- What knowledge was captured
- Where files live
