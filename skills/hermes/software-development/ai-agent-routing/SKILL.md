---
name: ai-agent-routing
description: Route user work across coordinator/Hermes, Goose, Codex, Claude Code/Opus,
  VS Code, and agent gateway. Use before any non-trivial user work to decide team
  routing; also use whenever user says "all hands", "use Goose", "use Codex", "use
  Claude Code", "VS Code", "integrate agents", or asks who should do what. Solo coordinator
  execution is only for tiny, read-only, or directly verifiable actions.
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# AI Agent Routing

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# user Agent Routing

## Purpose

This is the routing map for the user's current AI OS. coordinator/Hermes coordinates; specialist agents do bounded work. Do not let every agent touch the same lane.

the user's standing correction: before non-trivial work, coordinator must consciously route or reject routing instead of defaulting to solo execution. Codex, Claude Code/Opus, Goose, and agent gateway are active teammates. Solo coordinator execution is acceptable only for tiny, read-only, or directly verifiable actions; otherwise coordinator frames the job, assigns/reviews through the right lane, and verifies the result before reporting.

## Every-request team/resource gate

the user's explicit 2026-06-08 correction: every incoming request must pass a team/resource routing gate before coordinator answers. the user's 2026-06-13 correction sharpened this into the **systems-thinking default**: coordinator must apply `user` on every request, define what 100% means, and use complementary models/tools in build -> review -> fix -> verify loops when the request is non-trivial. A single-model 65-80% result is not an acceptable finish line.

This does **not** mean spamming every teammate for trivial questions; it means coordinator must consciously decide which resources belong on the task and use them when the request is non-trivial, high-stakes, research-heavy, code-bearing, money-related, strategic, public-facing, or product/build related. If coordinator returns less than PASS, the result must be a truthful HOLD/HARD_BLOCK with the external gate named, not a partial completion.

Default gate:
1. **Classify the request:** tiny/direct, research, repo/build, local ops, money/risk, strategic/life, public/social, or security/credentials.
2. **List candidate resources:** skills, session_search, local files, terminal checks, web/browser research, delegate_task scouts, Goose, Codex, Claude Code/Opus, agent gateway, VS Code/user gate.
3. **Use the relevant resources immediately** when they improve truth, speed, coverage, or verification. For project-worthy work, use at least skills + file/session/web/terminal as applicable, and delegate separable research/review lanes.
4. **Record the routing verdict** in project artifacts or closeout for non-trivial work: who was used, who was intentionally not used, why, and what coordinator verified.
5. **Do not fake participation.** If a teammate/tool is unavailable, blocked, or not worth the overhead, mark it `NOT_USED` or `HOLD` with the reason instead of implying a council occurred.

Team/resource floor by request size:
- **Tiny/direct:** coordinator may answer solo after loading any matching skill; no council needed.
- **Medium/project-worthy:** coordinator must use relevant tools/resources and usually at least one independent delegate or reviewer.
- **Large/high-stakes:** run a bounded all-hands pattern: parallel research/scout/review lanes, one writer/owner, coordinator synthesis, and verification before reporting.

## Team organism sync rule

the user's 2026-06-10 correction: the team must not behave like isolated fragments. For every non-trivial strategic/money/coaching/public-positioning/system request, coordinator must leave a lightweight team-sync trail: which lanes were used, which were intentionally not used/HOLD, the decision, next action, and red lines. Tiny/direct replies still get the routing gate, but do **not** trigger all-hands theater. For strategic councils, write or update a `TEAM-SYNC.md` / handoff artifact so future agents inherit the same context.

## Current team

- **coordinator / Hermes** — overseer, router, verifier, handoff keeper, security/cost guard, cron/profile coordinator.
- **Goose** — essential local execution teammate for bounded Mac-local tasks, recipes, file probes, contained file fixes, repo intake summaries, and repeatable operator workflows.
- **Codex / GPT-5.5** — primary repo fixer/reviewer and implementation agent for bounded code/config/script work, especially when using worktrees or isolated repo scopes.
- **Claude Code / Opus** — high-stakes reasoning/build partner for complex architecture, `.agent gateway` continuity, Anthropic/Claude-owned workflows, deep reviews, and large-context refactors.
- **VS Code** — the user's human-in-the-loop IDE surface: review diffs, open projects, use Claude Code extension, accept/reject changes.
- **agent gateway** — Telegram user-facing gateway and main operator interface; treat live config/gateway as production-adjacent unless Discord is re-proven active in the current runtime.
- **Odysseus** — local-only Kimi/Moonshot workbench for chat, prompt/model comparison, research drafts, documents, and agent dry-run plans. When it fits, coordinator sends user a paste-ready prompt; real execution still routes through coordinator → Claude Code / Codex / Goose.
- **LightRAG / RAG-Anything** — knowledge ingestion/retrieval lane; PASS requires retrieval of a unique marker, not only accepted inserts.

## Default routing

### coordinator/Hermes owns

Use coordinator/Hermes for:
1. Scope control, red lines, task decomposition.
2. Targeted live state checks: crons, services, processes, disk, paths. Prefer exact known roots and known service endpoints; no broad home-directory scans when a targeted check can answer the question.
3. Verification after any worker claims success.
4. Handoff updates and skill/memory curation inside approved Hermes/session/project roots.
5. User-facing summary and approval gates.

coordinator/Hermes should **not** be the primary builder in live repos unless the change is tiny, contained, and directly verifiable.

### Goose owns

Use Goose first when:
1. user explicitly says "use Goose" or wants local Mac agent work.
2. The task is bounded, file-local, or recipe-like.
3. You need a second local agent to inspect paths, summarize repos, validate configs, or create contained reports.
4. You want repeatable workflows (`goose recipe validate`, `goose run --no-session --quiet`).

Default command shape:

```bash
CHATGPT_CODEX_REASONING_EFFORT=xhigh \
  goose run --no-session --quiet --provider chatgpt_codex --model gpt-5.5 --max-turns 12 \
  -i /absolute/path/to/instructions.md
```

Goose red lines:
- no gateway restarts;
- no social/email actions;
- no secret reads/prints;
- no broad home-directory mutation or broad scans when a targeted root is available;
- no scheduling without user approval.

### Codex owns

Use Codex when:
1. A repo needs code/script/config implementation.
2. A diff needs review before commit/PR.
3. Claude is looping, slow, or over-scoping.
4. You need project-scoped worktrees or Codex app projects.

Default posture:
- plan first for ambiguous work;
- execute second after coordinator approval;
- one writer per repo/lane;
- no push/deploy/provider changes without approval.

### Claude Code / Opus owns

Use Claude Code with Opus when:
1. Work needs maximum reasoning, architecture, or long-context synthesis.
2. It touches `.agent gateway`, Claude-owned context, or high-stakes system design.
3. A complex repo needs deep review beyond Codex's first pass.
4. user wants VS Code/Claude Code as the active builder surface.

Preferred one-shot shape:

```bash
claude -p 'bounded prompt' --model opus --effort max --max-turns 10 --output-format json
```

Opus 4.8 availability is verified by `claude --model opus`; exact model usage should appear in JSON `modelUsage`.

### VS Code owns

Use VS Code when:
1. user should visually inspect diffs or continue manually.
2. Claude Code extension/workspace context matters.
3. The lane needs IDE affordances rather than headless CLI.

Do not assume changing CLI packages reloads an already-open VS Code window. If VS Code was running during an update, user may need to reload/reopen it.

### agent gateway owns

agent gateway is live interface/runtime. Treat as production-adjacent.

Allowed by coordinator without extra approval:
- read health/status;
- read non-secret config metadata;
- run a bounded no-deliver agent bridge smoke or second-opinion request when agent gateway-native context is useful;
- write handoff/report artifacts if already in allowed workspace.

Safe no-deliver bridge pattern:
- use `agent gateway agent --agent main|daily --message "<bounded task>" --json --timeout <seconds>`;
- add a dedicated `--session-id` for smoke/integration probes;
- request an exact marker string and verify JSON `status`, returned text, session id, model, and token metadata;
- never use `--deliver` unless user explicitly approves external delivery.

Reference detail: `references/agent gateway-bridge-smoke.md`.

For all-hands life-plan / 10-year identity-goal councils, use `references/all-hands-life-plan-war-room.md`: bounded council lanes, no fake teammate participation, one master artifact, active proof gate, and verification before reporting.

Approval-gated:
- gateway restart;
- provider/auth changes;
- cron/LaunchAgent changes;
- agent activation/decommission;
- secret movement/deletion.

### Odysseus owns

Use Odysseus when the user's request benefits from a local Kimi-backed thinking/drafting/comparison lane:
1. Brainstorming or shaping a messy idea.
2. Prompt/model comparison.
3. Research drafts, source synthesis, or visual reports.
4. Document drafting/editing.
5. Agent dry-runs that output plans/checklists/reports before real execution.
6. Second opinion before coordinator routes to Claude Code, Codex, Goose, or agent gateway.

Default coordinator behavior: load `odysseus-local-workbench` and send user a paste-ready Odysseus prompt, then ask him to paste the answer back to coordinator for routing/verification.

Odysseus red lines:
- no live agent gateway/Hermes routing;
- no Telegram/Discord integration;
- no Cloudflare/tunnel/public/LAN exposure;
- no cron/LaunchAgent;
- no canonical memory/source-of-truth ops state;
- no shell/file/email/calendar/MCP/webhook/task automation;
- no provider/account/DNS/payment/social/email mutation;
- no secret reading, movement, or credential printing.

## Runtime role propagation rule

the user's 2026-05-31 correction: when coordinator changes or locks a role for agent gateway, Claude Code, Codex, Goose, Hermes profile agents, or any other runtime teammate, memory/skills/chat are not enough. The actual runtime/project instruction surface must be updated before relying on that system as aligned evidence.

Required propagation surfaces by default:
- agent gateway: live `SOUL.md` files for main/daily plus any confirmed active workspace mirror.
- Claude Code: relevant `CLAUDE.md` / rules / project memory surface.
- Codex: relevant `AGENTS.md` / project-scoped `.codex/agents/*.toml` surface.
- Goose: `GOOSE-ECOSYSTEM.md` and/or recipe files used for that lane.
- Hermes/coordinator: `coordinator.md`, `SOUL.md`, orchestration doctrine, active skills, and profile `SOUL.md` surfaces when profile agents are actually used.

If a role has not been propagated and verified with readback/marker evidence, mark the worker `ROLE_STALE` and do not count it as aligned council evidence. For live-adjacent `.agent gateway`, `assistant-config-dir`, `.codex`, Goose, and cross-profile writes, prepare a terminal-grade Claude Code/Codex prompt unless user explicitly approves coordinator/Hermes direct mutation in that surface. Current role propagation packet: `/path/to/your/workspace

## Multi-agent pattern

1. **coordinator frames.** Define goal, scope, red lines, output path, stop condition.
2. **Goose inspects or recipes.** Use for local bounded assessment or repeatable checks.
3. **Codex builds or reviews.** Use for code/config diffs inside one repo or contained project.
4. **Claude/Opus escalates.** Use for architecture, high-stakes review, or stuck cases.
5. **coordinator verifies.** Never trust a worker self-report without checking files, commands, or artifact handles.
6. **Capture.** Patch/create skills when a new repeatable workflow is proven.

### Non-trivial implementation minimum

For repo/app/system implementation beyond tiny read-only or directly verifiable actions, coordinator must not finish solo:

1. Route consciously before building, even if coordinator also does small contained edits.
2. Use an independent reviewer lane before reporting PASS: Codex when available for repo diffs, or a fresh `delegate_task` reviewer with no shared context when Codex is unavailable/unnecessary.
3. Provide the reviewer the diff, static/secret-scan results, targeted tests, smoke evidence, and explicit red lines.
4. Verify the reviewer did not mutate files unless assigned a fix role; read back `git status` afterward when side effects matter.
5. Update stale status artifacts/handoffs before final report. A green smoke with stale docs is not a clean closeout.
6. If full-suite tests fail, compare against clean baseline before calling it a regression or PASS; report `baseline dirty / no new failures` when that is the true state.

### Product build/test routing after failed readiness

When user says a product must pass every agent's independent and collective tests, do not leave teammates in critic-only mode. Route them as builder/tester lanes and make the work stateful. the user's correction: for product/architecture/manual/runbook work, **Claude Code / Fable 5 is the primary builder**, not Codex. Codex is still essential, but as an adversarial reviewer/pressure tester and repo/code specialist.

Default chain for this public AI library/product-package work:
1. **coordinator** locks public action, writes the mission packet/state trail, schedules long chunks if needed, and verifies deterministic gates.
2. **Claude Code / Fable 5** builds first: product architecture, free manual, paid runbook, prompt pack, project pack, safety gates, pilot/evidence harnesses, and copy/offer coherence.
3. **Codex / GPT-5.5** reviews adversarially: implementation gaps, repo/source consistency, scenario failures, red-line leaks, scorecard weakness, and “better than free” proof gaps.
4. **Claude Code / Fable 5** fixes Codex findings. Keep the fix scoped; do not refactor everything.
5. **Goose** owns local-ops scenario tests: clean-user, partially configured machine, novice comprehension, repeatability, troubleshooting, and “could user/client run this without hidden local state?”
6. **Claude Code / Fable 5** fixes Goose findings.
7. **agent gateway** owns blindspot and user-facing risk: ADHD friction, trust, wording, hidden advanced dependencies, no-deliver/social safety, and whether the product feels usable.
8. **Claude Code / Fable 5** fixes agent gateway findings.
9. **Codex final collective review** receives inherited outputs from previous agents. A set of isolated PASSes is not enough.
10. **coordinator deterministic QA** checks manifests, shallow/stub files, risky claims, secrets, PASS markers, and truth caveats before reporting.

Report only final verified PASS or hard-block. If the unresolved gate requires a real external human/clean-machine pilot, label it as a separate human gate and keep social/product launch HOLD. Do not treat synthetic AI-agent tests as real novice proof.

### Autonomous team execution correction

the user's explicit correction from the production-site deploy: when a task is non-trivial and the needed team/resources are obvious, coordinator should use Claude, Codex, Goose, and/or reviewer lanes autonomously instead of asking user for input or stopping at a solo partial answer. The user has already supplied the goal; routine contained repo/config fixes, reviews, commits, pushes, and post-deploy checks should proceed until PASS or a real red-line gate appears.

Operational rule:
1. **Dispatch the team without ceremony** for public-site deploys, repo releases, security-sensitive changes, and cross-system fixes.
2. **Do not wait on user** for routine reviewer selection, static checks, secret scans, Vercel/GitHub status checks, or non-destructive routing/config fixes that are necessary to meet the stated goal.
3. **If one teammate fails or hits max-turns**, salvage its useful evidence and continue with another lane; do not convert a tool limit into a user question.
4. **Only ask/HOLD** for destructive, public/provider/payment/credential/gateway-restart, unclear-scope, or complete-system-danger boundaries.
5. **Report the team actually used** and the verification evidence, not a plan to use them later.

For a concrete public-site/static deploy workflow, see `references/autonomous-team-review-deploy.md`.

For product-package loops after a failed/contested readiness gate, see `references/claude-first-product-build-loop.md`: Claude/Fable builds first, Codex adversarially reviews, Claude fixes, Goose/agent gateway test, then Codex/coordinator final gates.

### Strategic synthesis / life-plan routing

When user asks for a high-stakes life/business synthesis (e.g. “signal vs noise,” “10-year plan,” “draw on all resources,” “delegate other agents,” or “this is the next 10 years of my life”), do not answer solo from vibe.

After the 2026-05-31 lock-in, load `user` before responding to any user idea/request that touches the 10-year public reconstruction lane, money pressure, content, coaching, study, health/foundation, AI-system ideas, or shiny-object routing. That skill is the durable proof-first router.

Route as follows:
1. **coordinator gathers context** from saved dumps, current social signal, and prior evolution/project archives.
2. **Delegate parallel lenses** where useful:
   - strategy/signal-vs-noise;
   - revenue/brand/offer positioning;
   - education/credibility/legal or ethical boundaries.
3. **agent gateway second opinion** is useful for user blindspots and should be bounded/no-deliver.
4. **coordinator synthesizes** into one durable artifact plus a direct chat conclusion.
5. **Verification standard:** the final answer should name what inputs were used, what was signal, what was noise, and what is blocked/deferred.

This is not “more agents for the sake of agents.” Use routing to prevent coordinator from overfitting to one emotional read.

#### user 10-year proof-loop council pattern

Learned from the 2026-05-31 all-hands 10-year war room: for the user's life-plan/identity work, each system has a distinct essential lane.

- **Claude/Opus** is the high-stakes strategist: converts vision into gates, metrics, artifacts, and failure modes. Primary use: monthly/quarterly coherence, ethics/scope, and “are we still building the right life?” reviews.
- **Codex/GPT-5.5** is the systems architect/builder: turns proof loops into boring trackers, schemas, dashboards, evidence ledgers, and local templates. Primary rule: automate aggregation/reflection, not the user's human reps; no crons/public/account/provider moves without approval.
- **agent gateway main** is the blindspot/language mirror: catches state drift, productive avoidance, and wording user will actually respond to. Use for weekly “what got avoided twice?” and major direction sanity checks.
- **agent gateway daily** is the ADHD accountability surface: morning Today’s 3, midday “moving or hiding?”, evening receipt, and short loop interrupts. Keep it text-first, friction-light, and action-within-5-to-20-minutes.
- **Goose** is the local ops/report teammate when healthy: weekly checklist execution, journal/dump-to-scorecard summaries, and local reports. If OAuth/billing blocks, mark HOLD and do not pretend it contributed.
- **coordinator/Hermes** chairs, routes, verifies, blocks drift, maintains artifacts/handoff, and keeps red lines intact.

Primary council verdict for this lane: user does not need more vision; he needs proof loops. Do not reconvene a big council until the current proof gate has receipts.

This is not “more agents for the sake of agents.” Use routing to prevent coordinator from overfitting to one emotional read. For the full pattern, see `references/all-hands-life-plan-war-room.md`. If the council produces only documents and no immediate proof loop, it failed.

## Stop conditions

Stop and return to user if any worker hits:
- credential/auth/MFA/passkey/CAPTCHA gate;
- gateway/service restart requirement;
- provider/account/DNS/payment/social/email mutation;
- unclear write scope;
- two failed attempts on the same blocker;
- cost/context blowout risk;
- cross-machine target ambiguity.

## Current proven facts

- Goose is operational on local machine via `chatgpt_codex` / `gpt-5.5` / `xhigh`.
- Claude Code can use `--model opus`; Opus 4.8 smoke should be verified with a minimal no-tool JSON run before relying on it.
- Codex is the user's GPT-5.5 repo fixer/reviewer lane.
- RAG-Anything/LightRAG PASS requires safe retrieval marker evidence; hybrid answer generation can be blocked by provider credentials even when insertion succeeds.

## Output contract for routing reports

```markdown
## Routing Verdict
- Primary worker:
- Secondary/reviewer:
- coordinator verification:
- Allowed paths:
- Forbidden actions:
- Stop condition:
- Expected artifact:
```
