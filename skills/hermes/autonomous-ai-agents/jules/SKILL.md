---
name: jules
description: Use when delegating repo work to Google Jules, Google's autonomous coding
  agent. Covers GitHub access, plan-first browser/CLI/API workflows, AGENTS.md guardrails,
  safe user routing, and red lines for cloud VM coding agents.
category: autonomous-ai-agents
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Jules

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# Google Jules

## Overview

Jules is Google's autonomous coding agent for GitHub repositories. It runs tasks in a fresh Google-hosted cloud VM, clones the selected repo, installs dependencies, generates a plan, then can modify code and publish a branch or PR after user approval.

For the user's stack, Jules is a useful additional execution frontier, but it is **not** coordinator, not a source of truth, and not a runtime operator. Treat it like a cloud PR-builder/reviewer similar in class to Codex/Claude Code, with stronger emphasis on GitHub app permissions, repo-root `AGENTS.md`, and plan approval.

## When to Use

Use this skill when user asks to:
- use Google Jules;
- connect Jules to GitHub;
- write a Jules prompt;
- decide whether Jules should work on agent gateway, control repos, website repos, or build agents;
- evaluate Jules plans;
- create repo `AGENTS.md` guardrails for Jules;
- compare Jules with Codex/Claude Code;
- use Jules CLI/API/browser workflows.

Do not use Jules for:
- local Mac runtime operations;
- secrets or credential setup;
- gateway/service restarts;
- LaunchAgent/cron changes;
- Cloudflare/tunnel mutation;
- PR merges or GitHub visibility/settings changes;
- legacy agent runtime/API/workforce operations.

## user Routing
## user Routing

Recommended role:

- **coordinator/Hermes:** operator of Jules CLI/API/browser flows, scope control, safety gates, plan review, verification, closeout.
- **user:** handles only unavoidable human gates: Google/GitHub MFA, passkeys, CAPTCHA/security prompts, and explicit repo-scope approval when required.
- **Jules:** cloud VM-backed branch/PR builder or reviewer for selected GitHub repos.
- **Codex/Claude Code:** local or high-context fallback/peer builders/reviewers.
- **agent gateway runtime:** not touched by Jules unless a future explicitly approved source-only PR changes docs/config and the runtime restart remains operator-gated.
- **legacy agent:** historical/decommissioned locally; never reactivated by Jules.

Do not make user operate Jules day-to-day. If Jules needs repo selection or task launching and the auth gate is already satisfied, coordinator should do it.

First-safe pilot order:

1. Grant Jules GitHub access to selected repos only, never all repos by default. If the connected repo list is already broader than intended, classify that as a GitHub App scope issue before normal delegation.
2. Start with a low-risk repo such as the control/hygiene repo, or a documentation-only agent gateway safety bootstrap.
3. For agent gateway, first Jules task should add/maintain root `AGENTS.md` guardrails from `main`; no source/runtime edits.
4. coordinator, not user, should operate the Jules CLI/API once auth gates are passed; user should only be pulled in for MFA, GitHub scope approval, or API-key creation gates.
5. user brings Jules' generated plan back to coordinator before approval.
6. coordinator verifies the resulting branch/PR before any merge decision.

## GitHub Access Rules

- Use selected-repository access, not all-repository access.
- Prefer private your-org repos only when needed.
- Do not grant Jules access to repos containing committed secrets or untriaged private data.
- Do not let Jules change repository visibility, branch protection, permissions, secrets, environments, webhooks, deploy keys, Actions secrets, or GitHub app settings.
- Do not let Jules merge PRs.
- Jules GitHub app slug observed during user setup: `google-labs-jules`. The install/select-target URL pattern is `https://github.com/apps/google-labs-jules/installations/select_target`. Use this as a navigation aid only; stop for user at GitHub login/MFA and selected-repo approval.
- If Jules already has broad repo visibility, treat it as a scope-hygiene gate before normal use. A normal `gh` token may not be allowed to list GitHub App installations (`HTTP 403: access token authorized to a GitHub App required`); switch to the GitHub App browser UI instead of retrying the API. See `references/github-app-scope-tightening-2026-05-07.md`.

### user first-install default

For the first agent gateway pilot, the safe default is:

1. Sign in to GitHub in the visible browser.
2. Choose `your-org`.
3. Choose **Only select repositories**.
4. Select only `agent gateway`.
5. Save/install.

Never choose all repositories unless user explicitly approves that broader scope.

## AGENTS.md as Control Surface

Jules reads root `AGENTS.md`. For repos Jules may touch, ensure `AGENTS.md` includes:

- repo mission and ownership;
- allowed file classes;
- forbidden files/systems;
- secret handling;
- exact-stage-only Git rules;
- no broad scans;
- no crons/LaunchAgents/services/gateways;
- legacy agent decommissioned/historical status when relevant;
- PR #5 or other held-PR instructions when relevant;
- validation commands;
- final report format;
- stop conditions.

If `AGENTS.md` is absent in a high-risk repo, the first Jules task should usually be a tiny docs-only PR to add it.

## Prompt Shape

Use outcome-level prompts. Jules is goal-based; do not over-click-script it.

```text
ACTIVE LANE:
[one sentence]

GOAL:
[one outcome]

CONTEXT:
- Repo: [owner/repo]
- Base branch: [branch]
- Current PR/state constraints: [...]
- Safety context: [...]

SCOPE:
Allowed:
- [exact files/classes]

Forbidden:
- secrets, .env, cookies, browser profiles, OAuth/session stores, private keys
- runtime config, crons, LaunchAgents, services, gateways
- Cloudflare/tunnels
- PR merges / GitHub visibility/settings
- broad scans

TASKS:
1. Inspect only in-scope files.
2. Produce a plan.
3. Wait for approval before writing.
4. Make the smallest useful diff.
5. Validate and report.

VALIDATION:
- changed files list
- exact allowed file check
- syntax/tests/lint if applicable
- secret-shaped scan on diff only; counts only, no values

STOP CONDITIONS:
Stop before any out-of-scope file, secret, runtime action, dependency, delete, merge, or repeated failure.

FINAL REPORT:
PASS/FAIL/INCONCLUSIVE, branch/PR, changed files, checks, blockers, next action.
```

## Plan Review Gate

When Jules returns a plan, coordinator should judge it as:

- **APPROVE AS WRITTEN** — safe exactly as shown.
- **REVISE BEFORE APPROVAL** — scope, red lines, or validation missing.
- **STOP** — touches secrets/runtime/merges/visibility/destructive actions or contradicts the lane.

Do not tell user to approve while adding hidden extra constraints unless Jules still has a real feedback box before execution. Ask Jules to revise the plan if material guardrails are missing.

Important pitfall: Jules docs state that if the user navigates away, plans may eventually auto-approve on a timer. For high-risk repos, user should stay on the plan screen and bring the plan back to coordinator before approval.

## Review-before-apply protocol

Jules is valuable because it can generate async cloud GitHub changes that local Codex/Claude cannot produce in the same way, but its CLI “plan-only” behavior is not reliable. Treat every Jules session as a potential patch producer even when the prompt asks for planning only.

Safe user handling:

1. Prompt Jules for a small reversible draft/change-set, not broad autonomous execution.
2. Pull output without applying: `jules remote pull --session <SESSION_ID>` and never add `--apply` on first pull.
3. Inspect the returned diff/new files and classify scope, secrets, runtime risk, and repo-policy fit.
4. Verify changed-file allowlist and run secret-shaped scans on the diff only, with counts/files only.
5. Apply only through a local rollback-capable lane or route to PR after coordinator review.
6. If the patch violates scope, discard it or ask Jules for a narrower revision; do not repair unsafe Jules output by blind-applying first.

## Browser Auth / MFA Handoff

When Google/Jules auth reaches MFA/passkey/security challenge, the task is not just “tell user to tap.” The visible browser/profile must stay open long enough for user to complete the gate.

Safe pattern:

1. Use headed real Chrome for Google auth when headless or isolated browser tools trigger browser-trust errors.
2. Stop at MFA/passkey/CAPTCHA/security prompt.
3. Tell user exactly which visible window to use.
4. Keep the Chrome profile/window alive; do not let Playwright auto-close immediately after MFA.
5. After user says done, verify Jules page state with redacted output only.

Reference: `references/browser-mfa-github-install-handoff.md` captures the proven user/local machine flow, current Jules GitHub app slug, selected-repo install gate, verification signals, and pitfalls.

## CLI/API Notes

Official docs and user setup observations from 2026-05-07:

- CLI package: `@google/jules`
- Install: `npm install -g @google/jules` or use `npx -y @google/jules ...`
- Observed install path on the user's local machine: `/opt/homebrew/bin/jules`.
- Version command is `jules version`; `jules --version` can return `unknown flag`.
- Login: `jules login`; manual URL/code fallback: `jules login --no-launch-browser`
- Remote listing examples: `jules remote list --repo`, `jules remote list --session`
- Correct reliable task creation syntax: `jules remote new --repo OWNER/REPO --session "<prompt>"`
- Pitfall: `jules new --repo OWNER/REPO "<prompt>"` can return `INVALID_ARGUMENT`; use `remote new --session` instead.
- Pull result: `jules remote pull --session <SESSION_ID>`; do not use `--apply` on user repos until coordinator reviews scope and local repo state.
- Treat CLI “plan-only” as advisory, not guaranteed: an agent gateway prompt that said PLAN ONLY still returned a `.draft` patch. Pull without apply, inspect the diff, and classify output as review-before-apply.
- `jules remote list --session` can show a blank Status column after `In Progress`; if last-active stops changing, pull read-only output without `--apply`.
- REST API exists and is alpha; API keys are generated in Jules settings and sent via `X-Goog-Api-Key`.
- REST session creation supports `requirePlanApproval`; set it to `true` for controlled workflows because API-created sessions may otherwise auto-approve plans.
- REST `automationMode: AUTO_CREATE_PR` can auto-create PRs; use only after coordinator explicitly chooses that lane.

Do not ask user to paste Jules API keys in chat. Use secure local input if API use becomes necessary.

Reference: `references/cli-api-operator-notes-2026-05-07.md` captures command syntax, failed syntax, REST fields, OAuth redaction, and user defaults.
Reference: `references/cli-connection-planonly-caveats-2026-05-07.md` captures the working local machine CLI install/auth/use path, the `jules version` command, blank status-column behavior, and the plan-only-not-guaranteed caveat.

## Common Pitfalls

1. **Treating Jules like a local operator.** Jules runs in a cloud VM against GitHub repos; it should not manage the user's local Mac services or runtime state.
2. **Granting all repos.** Start selected-repo only. For the user's first agent gateway setup, select only `your-org/agent gateway` unless he explicitly approves broader access. If `jules remote list --repo` later shows broad access, classify it as a permission-scope issue and recommend tightening the GitHub App installation before normal use.
3. **Missing `AGENTS.md`.** Without root guardrails Jules may make unsafe assumptions.
4. **Approving broad plans.** High-risk plans need coordinator review before approval.
5. **Using scheduled tasks during no-cron lanes.** Jules scheduled tasks are unattended automation and require explicit approval.
6. **Preserving token-bearing URLs.** Strip query/fragment before fetching or saving Jules/marketing/OAuth URLs with token-like parameters. Redact `client_id`, `state`, `code`, `scope`, `redirect_uri`, and `code_challenge`.
7. **Closing the MFA browser too early.** When user is completing Google/GitHub MFA manually, leave the visible Chrome window/profile open and verify after he says done. Do not let automation end the browser before the human gate is finished.
8. **Spawning new login windows after user authenticated.** Reuse the existing visible Chrome/Jules session or same persistent profile. Repeated login prompts are a workflow failure.
9. **Using the wrong CLI creation command.** If `jules new --repo ...` returns `INVALID_ARGUMENT`, switch to `jules remote new --repo ... --session ...`.
10. **Assuming CLI exposes every safety knob.** CLI session creation may not expose `requirePlanApproval`; for high-risk repos prefer plan-only prompts or REST API with `requirePlanApproval: true` once API-key handling is secure.
11. **Assuming “plan-only” prevents patches.** CLI sessions may still produce a diff; never use `--apply` first on user repos, even when the prompt requested a plan only.
12. **Treating GitHub Confirm Access as a normal app-settings page.** `Confirm access` + `Use GitHub Mobile` is a human MFA/security gate; if AppleScript clicks trigger a macOS `System Events` permission popup, stop for user rather than retrying automation.

## Verification Checklist

- [ ] Repo access is selected-only, or any broad access is explicitly classified and queued for tightening.
- [ ] `jules remote list --repo` confirms the target repo is connected before task creation.
- [ ] Target repo has or is getting root `AGENTS.md`.
- [ ] Prompt names base branch and allowed files.
- [ ] Prompt forbids secrets/runtime/cron/LaunchAgent/service/gateway/Cloudflare/legacy agent/merge/visibility changes.
- [ ] For CLI tasks, use `jules remote new --repo OWNER/REPO --session "..."` and record the session ID.
- [ ] On first pull, use `jules remote pull --session <ID>` without `--apply`; inspect diff before applying anything.
- [ ] If the user asks to connect/use the CLI, check/install/auth/list/create directly first, then summarize tersely.
- [ ] For REST tasks, set `requirePlanApproval: true` unless user/coordinator explicitly chooses automation.
- [ ] user brings plan back to coordinator before high-risk approval.
- [ ] Resulting branch/PR is verified by coordinator before merge.
