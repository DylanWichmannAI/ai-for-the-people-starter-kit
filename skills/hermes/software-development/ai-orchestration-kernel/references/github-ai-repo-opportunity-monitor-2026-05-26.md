# GitHub AI Repo Opportunity Monitor — 2026-05-26

## Trigger

user wants coordinator to draw on every resource, notice useful AI-agent/tooling repos early, and turn GitHub discovery into calm, decision-ready recommendations without installing random code or spamming Telegram.

## Durable pattern

Use a contained, read-only discovery lane before any clone/install/run:

1. Create or reuse a Desktop/control-plane project boundary for repo intelligence artifacts.
2. Define query families for AI agents, code agents, security scanners, local-first tools, sandbox/filesystem layers, and workflow automation.
3. Run a read-only scout that uses GitHub metadata/search only.
4. Write snapshot reports and state locally.
5. Classify candidates as `IGNORE`, `WATCH`, `SPIKE`, or `URGENT_REVIEW`.
6. For anything surfaced, recommend synthetic/local review first; no dependency install or candidate repo execution until a separate approval gate.
7. If recurring automation is desired, use a local-only `no_agent` Hermes cron after explicit approval. Keep recurring output local by default.

## Scoring signals

Prefer high-signal repos with:

- fast recent star/fork growth;
- strong maintainer credibility;
- security/supply-chain relevance;
- direct usefulness for the user's local machine / Codex / Claude Code / Hermes / operator-system workflows;
- clear licensing and active maintenance;
- low blast radius for first synthetic review.

Penalize or hold:

- repos requiring broad OAuth, browser-profile access, credentials, system services, kernel extensions, or paid-provider mutation;
- hype-only social claims with no current code/docs;
- unclear license or suspicious supply-chain posture;
- tools that duplicate existing stable stack components without a concrete improvement.

## Red lines

The scout/monitor must not:

- clone candidate repos by default;
- install candidate packages;
- execute candidate code;
- mutate GitHub/account/provider/DNS/payment/social/email settings;
- read secrets, cookies, auth DBs, browser profiles, SSH keys, or `.env` files;
- restart gateways/services;
- create recurring crons without the user's explicit approval;
- deliver recurring noise into Telegram unless user asked for that alert lane.

When user explicitly includes "no secrets/cookies/auth-file reads" in the approval, the scheduled wrapper must call the scout with `--public-only` so it does not use `gh api` or GitHub CLI auth state. Public unauthenticated GitHub API is preferred for the recurring scout; authenticated `gh` use needs separate approval.

Compatibility pitfall: the user's Mac may run a Python where `datetime.UTC` is unavailable. Use `datetime.timezone.utc` in scripts intended for cron/profile wrappers.

## Output contract

A useful report should include:

- query count and unique candidate count;
- errors, if any;
- surfaced candidates with repo, decision, reason, stars/forks/recency, and next safe action;
- explicit safety statement: no clone/install/run/mutation/secrets/restarts;
- whether automation is inactive, local-only, or approved-recurring;
- the exact approval text needed for cron activation if not yet approved.

## First snapshot shape from 2026-05-26

The initial scaffold used `/path/to/your/workspace and produced:

- `SCRIPTS/github_opportunity_scout.py`
- `SOURCES/GITHUB-AI-REPO-OPPORTUNITY-QUERIES-v1.md`
- `AUTOMATIONS/GITHUB-AI-REPO-OPPORTUNITY-MONITOR-v1.md`
- report/state files under `REPORTS/` and `STATE/source-watch/github-opportunity-watch/`

First scan characteristics:

- 21 GitHub query families;
- 143 unique candidate repos;
- 0 errors;
- 3 surfaced candidates;
- no cron activated.

Example candidate decisions:

- `perplexityai/bumblebee` → `SPIKE`: fast-growing security/supply-chain scanner; first synthetic review target.
- `nexu-io/open-design` → `WATCH`: local-first design/prototype agent tool; watch only unless it replaces an existing workflow.
- `strukto-ai/mirage` → `WATCH`: agent virtual filesystem/sandbox layer; review only if relevant to Claude/Codex workflow.

## Activation gate wording

If user wants the monitor live, ask for explicit approval equivalent to:

```text
Approved: activate the GitHub AI repo opportunity scout as a local no_agent Hermes cron. Delivery local only. No Telegram spam unless urgent/high-confidence. No installs, no candidate repo clones/runs, no GitHub mutations, no provider/account/DNS/payment/social/email changes, no restarts, no secrets/cookies/auth-file reads.
```
