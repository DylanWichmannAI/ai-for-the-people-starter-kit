# local machine real-project readiness pulse — 2026-05-08

## Why this exists

user asked what still needed to be done so the local machine could stop being a stabilization/documentation project and start building real-world projects. The useful pattern was not another broad recovery audit; it was a short, read-only build-readiness pulse followed by blocker classification and a concrete project-lane recommendation.

## Read-only checks that mattered

Use safe runtime evidence over stale reports:

- Hermes gateway running with active scheduler/jobs.
- Latest self-healing signal exists and stays below its size ceiling.
- agent gateway and gateway processes alive.
- legacy agent absence matches decommission baseline; do not treat as outage.
- Website public probes return 200 for apex/www/core pages.
- Website repo is clean and lock-free.
- CRM vault exists, even if business data is stale.
- Builder tools exist: git, gh, Codex, Claude Code, node/npm/pnpm, python/uv, gitleaks, rg.
- Local infra exists: Postgres accepting connections, Ollama responding.
- GitHub profile/auth blocker may be stale if a direct no-tools smoke succeeds.
- Repo dirties are classified: source, generated report, runtime, secret-adjacent, blocked.
- Wildcard listeners are recorded for owner review, not mutated.

## Classification used

Answer with four buckets:

1. **Ready now** — usable lanes user can start in immediately.
2. **Must-fix soon** — things that will cause friction or unsafe diffs during real work, but do not prevent the first MVP slice.
3. **Owner-gated / not required before first project** — updates, provider settings, GitHub settings, DNS/email/deploy, public sends, restarts.
4. **Parked/decommissioned** — legacy agent and other explicitly parked lanes.

## Key conclusion pattern

If website repo, build tools, Hermes/coordinator routing, Codex/Claude lanes, CRM source, and basic local infra are healthy, say plainly: **the local machine is ready to start building now**. Then name the real missing piece: a clean project lane/bootstrap, not more recovery.

## Recommended first build action

Ask user for one outcome sentence, then create/route a dedicated project lane with:

- `00-README.md`
- `GOAL.md`
- `CONTEXT.md`
- `ARCHITECTURE.md`
- `TASKS.md`
- `PROMPTS.md`
- `AGENTS.md`
- `VALIDATION.md`
- `REPORTS/`

Default route:

- coordinator: route/verify/closeout.
- Codex: normal app/repo build.
- Claude Code: `.agent gateway` or Anthropic/high-context lane.
- agent gateway/sandbox agent: conversational front door.
- legacy agent: parked unless explicitly revived.

## Pitfalls

- Do not answer a readiness request with another vague stack inventory.
- Do not make missing optional tools like OpenCode sound blocking when Codex and Claude Code are available.
- Do not perform restarts, cron edits, provider mutations, GitHub settings changes, deploys, or public sends during the readiness pulse.
- Do not treat stale cron outputs as truth when current direct checks supersede them.
- Do not let generated report dirties contaminate product/source-work diffs; classify them before building.
