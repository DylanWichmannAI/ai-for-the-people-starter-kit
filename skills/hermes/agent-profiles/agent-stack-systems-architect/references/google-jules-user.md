# Google Jules routing notes — user stack — 2026-05-07

## Source/context

user surfaced The AI Surfer resource for Google Jules as a possible "last frontier" execution layer and said he is logged into Jules in Chrome with `admin@your-domain.example`.

The shared URL contained token-like query parameters. Safe handling used the clean canonical URL only and did not preserve the query string.

## Public docs confirmed

Official Jules docs confirmed:

- Jules is an experimental Google autonomous coding agent.
- It integrates with GitHub repos selected by the user.
- Each task runs in a fresh cloud VM that clones the repo, installs dependencies, and makes changes.
- Jules creates a plan before writing code; the user can approve or give feedback.
- Jules can publish branches or PRs.
- Repo-root `AGENTS.md` is read automatically and improves plans/completions.
- CLI exists as `@google/jules`; command is `jules` after npm install.
- REST API exists but is alpha and uses API keys from Jules settings.
- Scheduled tasks exist in Jules, but should be treated as separate high-risk unattended automation.
- Usage limits at time of check: free/public tier, plus Pro/Ultra via Google AI plans for personal Google accounts; limits and pricing can change.

## user local readiness found

Read-only check:

- local `jules` CLI was not installed.
- `/path/to/your/workspace has root `AGENTS.md`.
- `/path/to/your/workspace has root `AGENTS.md`.
- `/path/to/your/workspace had no root `AGENTS.md` at time of check.

## Routing decision

Use Jules as a cloud PR-builder/reviewer layer, not as coordinator source of truth and not as a runtime operator.

Safe first pilot:

1. GitHub app access: selected repos only.
2. Start with the control/hygiene repo or a documentation-only agent gateway safety bootstrap.
3. If using agent gateway, first Jules task should add a root `AGENTS.md` safety/workflow guide from `main`.
4. Use plan-first: user brings Jules' plan back to coordinator before approval.
5. No Jules scheduled tasks until core stack is green and user explicitly approves unattended work.

## Red lines for Jules tasks

- No secrets, `.env`, cookies, browser profiles, session DBs, OAuth stores, private keys, or token files.
- No broad home scans or credential searches.
- No gateway/service restarts.
- No LaunchAgent or cron mutation.
- No Cloudflare/tunnel changes.
- No legacy agent runtime/API/workforce calls; legacy agent is decommissioned/historical locally.
- No PR merges or GitHub visibility/settings changes.
- No edits to existing held/successor PR branches unless the task explicitly targets that PR branch.
- No scheduled Jules tasks by default during the user's "no crons / uninterrupted work" lanes.

## Prompt pattern

For Jules, write goal/outcome prompts rather than click-by-click prompts. Include:

- repo and base branch
- current PR/state constraints
- allowed files
- forbidden files/systems
- plan review requirement
- validation requirements
- stop conditions
- final report contract

Jules-specific pitfall: docs say if the user navigates away, plans may eventually auto-approve on a timer. For high-risk repos, tell user not to navigate away and to bring the plan back to coordinator before approval.
