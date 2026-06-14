---
name: agent-profile-library
description: Use when user asks coordinator/Hermes to design, route, activate, audit,
  or operate dedicated coordinator/Hermes specialist agents. Umbrella library for
  local machine governance agents, builder/verifier lanes, connector monitors, website/business
  agents, agent gateway adapters, and optional local-only profile patterns; preserve
  narrow profile details in references/ instead of one-skill-per-agent entries.
category: agent-profiles
level: intermediate
public: true
safety_status: public-safe-workflow
---

# Agent Profile Library

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# coordinator Agent Profile Library

## Overview

This is the umbrella skill for the user's dedicated coordinator/Hermes profile-agent doctrine. It replaces one-session-one-skill micro-profiles with a class-level library: load this skill when deciding which specialist agent lane should own work, when drafting or revising a profile, when converting a profile into a cron job, or when checking authority boundaries before a connector/account/code/runtime action.

The old narrow profile skills are preserved as `references/*.md` files under this umbrella. Use the body below for routing and common doctrine; open the matching reference only when you need the exact historical profile wording, output contract, or red-line list.

## When to Use

Use this for:

- Routing user requests to a named coordinator/Hermes specialist agent.
- Designing or consolidating dedicated profile agents.
- Reviewing whether an agent should be local machine read-only, Codex/OpenCode builder-controller, account-connected draft-only, secondary-machine-only dormant, or production runtime adapter.
- Creating/patching cron prompts for monitors and digest agents.
- Reconstructing original session-specific profile doctrine from `references/`.

Do not use this as permission to mutate production, deploy, post publicly, send email/outreach, move money, trade, restart gateways, or expose secrets. The profile library classifies authority; it does not expand authority.

## Source-of-Truth Order

1. the user's current explicit instruction in the active conversation.
2. Current repo/docs/runtime evidence gathered read-only.
3. Active broad stack skills: `coordinator-agent-stack-systems-architect`, `coordinator-orchestration-kernel`, `user`, `coordinator-review-closeout`.
4. This umbrella's class-level doctrine.
5. The matching archived/reference profile for exact wording.

If these conflict, stop and report the conflict instead of inventing authority.

## Authority Lanes

| Lane | Typical profiles | Allowed default actions | Hard stop |
| --- | --- | --- | --- |
| Governance / router | overseer-router, registry-doctrine, personal-boundary-gate, eod-governance, baseline-activation | Read docs/state, route owner, draft next prompt, write report | No mutation unless explicitly scoped |
| Read-only monitor | health-sentinel, domain-monitor, github-hygiene, cost-provider-monitor, platform-intel, backup-archive-verifier | Inspect public/local state, summarize risk, produce checklist | No repairs, deletes, purchases, or credential changes |
| Builder-controller | codebase-builder, github-remediator, email-automation-builder, agent gateway-relay | Prepare repo-scoped prompts, test plans, acceptance criteria, handoff to Codex/OpenCode/Claude | No unsupervised production changes or gateway restarts |
| Verifier / release | build-verifier, release-preflight, website-qa, security-watchtower | Deterministic checks, evidence bundle, pass/fail verdict, rollback notes | No deploys; no secret printing |
| Business / growth | business-product-planner, website-manager, market-opportunity, content-drafting, lead-routing, email-triage, crm-outreach-draft | Draft strategy, backlog, copy, triage, follow-ups for approval | No autonomous sending/posting or CRM mutation without explicit approval |
| Optional personal-account profile patterns | finance-digest, media-company-ops, social-media-company, crm-outreach-draft where account scopes are personal | Keep inactive until intentionally configured; draft activation requirements first | No personal account actions without explicit owner approval |
| Runtime adapter / archive | legacy agent-adapter, ecosystem-interop, cross-machine-bridge | Preserve proof, mirror doctrine, append-only sync summaries | No production source-of-truth claims from mirrors |

## Specialist Profile Index

### Governance and routing

- **Overseer Router** — entrypoint for choosing agent owner, platform lane, next prompt, and verification owner. Keep outputs short: bottom line, route, boundary, next action.
- **Project Containment Steward** — coordinator intake profile for classifying every non-trivial user request as existing project, new project, or no project; ensures Desktop-accessible editable folders/view packets, no premature ZIPs, resource use, delegation, and verified closeout. Reference: `references/coordinator-agent-project-containment-steward.md`.
- **Registry Doctrine** — updates or audits agent identities, authority ladders, promotion gates, red lines, and connector blockers.
- **Baseline Activation** — first-day read-only inventory and readiness report before promoting monitors or cron jobs.
- **EOD Governance** — same-day synthesis of cron outputs, generated specs, connector blockers, verification results, and next actions.
- **Personal Boundary Gate** — blocks secondary machine/personal/media/accounting/social/CRM work from leaking into local machine website/business-agent lanes.
- **Cross-Machine Bridge** — reconciles local machine and secondary machine status exports without SSH mutation, sync deletes, or remote commands.
- **Connector Governance** — classifies Gmail, Cloudflare, GitHub, YouTube, Instagram, Telegram, provider, deployment, and legacy agent connector risk.

### Monitoring and intelligence

- **Health Sentinel** — read-only disk/memory/service-pulse/local-risk report.
- **Domain Monitor** — public DNS/HTTPS/email-deliverability checks for your-domain.example.
- **GitHub Hygiene Monitor** — read-only repo visibility/workflow/PR/issue hygiene report.
- **Cost / Provider Monitor** — checks model route, context-window reality, cron count, usage surfaces, and runaway-agent risk.
- **Platform Intel** — daily public-source AI/platform intelligence relevant to the stack and business-agent opportunities.
- **Source Collector** — governs RSS/docs/GitHub/public source lists, collector prompts, and provenance hygiene.
- **Backup / Archive Verifier** — verifies existence, manifests, restore checklists, and backup evidence for important local machine artifacts.

### Build, verification, release, and security

- **Codebase Builder / Test Runner** — controller for Codex-first codebase build and test lanes; prepares scoped prompts and validation commands.
- **Build Verifier** — deterministic verification of anything built by Hermes, Codex, Claude Code, OpenCode, agent gateway, or scheduled jobs.
- **Release Preflight** — assembles build/test/diff/dependency/env/rollback/approval checks before release; never deploys by itself.
- **GitHub Hygiene Remediator** — Codex-lane controller for approved repo hygiene fixes, branches, docs, CI fixes, dependency cleanup.
- **Security Watchtower** — read-only posture checks, secret-exposure prevention, connector permission review, and remediation prompt drafting.
- **Docs / Runbook Maintainer** — creates, reconciles, and reviews architecture docs, registry entries, prompts, verification checklists, and handoffs.

### Website, business, and content growth

- **Website Manager** — routes website strategy, backlog, Codex project prompts, implementation plans, QA handoffs, and release gates.
- **Website QA** — public read-only uptime, HTTPS, broken-link, robots/sitemap, SEO, accessibility, form-surface, and smoke checks.
- **Business Product Planner** — turns ideas into backlog, acceptance criteria, build packages, and roadmap choices.
- **Market Opportunity Analyst** — ranks opportunities from public platform intel, source outputs, website goals, and customer signals.
- **Content Drafting** — drafts posts, pages, briefs, explainers, changelog reactions, and publication-ready copy with approval gate.
- **Lead Routing** — categorizes inbound leads, scores fit, drafts follow-ups, and routes opportunities once read-only connectors exist.
- **Email Triage** — summarizes inbound mail, detects leads, drafts replies, and reports risk after secure read-only OAuth exists.
- **Email Automation Builder** — builder-controller for filters, digest generators, draft templates, and CRM hook tooling.
- **CRM / Outreach Draft** — dormant or draft-only profile; never sends outreach autonomously.

### Personal / media / finance boundaries

- **Finance Digest** — blocked secondary-machine-only finance digest; no payments, transfers, trades, tax filings, or account changes.
- **Media Company Ops** — blocked secondary-machine-only media/client ops; no local machine activation unless explicitly opened.
- **Social Media / Media Company** — blocked secondary-machine-only drafting/analytics; never posts publicly without approval.

### agent gateway, legacy agent, and sandbox lanes

- **agent gateway Relay** — controller for future lightweight agent gateway relay setup prompts and doctrine mirroring; never restarts gateways.
- **sandbox agent Sandbox** — sandbox-controller for agent gateway/sandbox agent experiments; never grants production source-of-truth authority.
- **legacy agent Adapter** — decommissioned legacy agent archive/controller lane; preserves sanitized proof/history and rebuild prompts, performs no runtime action.
- **Ecosystem Interop** — append-only interop bus between Hermes, agent gateway, Claude Code, Codex, OpenCode, and future legacy agent lanes.

## Profile Design Pattern

Every dedicated profile should specify:

1. Runtime identity: what the agent is and which machine/account lane it belongs to.
2. Mission: the durable class of work, not a one-off session.
3. Default authority: read-only, draft-only, builder-controller, verifier, or explicitly approved mutator.
4. Runtime surface: allowed tools, repos, public sources, local paths, connectors, cron delivery target.
5. Red lines: sends/posts/deploys/restarts/deletes/secrets/account actions it must not perform.
6. Output contract: fixed sections suitable for Telegram or handoff.
7. Promotion gate: what must be true before cron/account-connected/autonomous use.

## Cron Trigger Pattern

the user's corrected architecture: a cron is a trigger, not the worker and not coordinator thinking in the background. For scheduled profile agents, prefer `no_agent=true` cron jobs that run a small local script under `~/.hermes/scripts/`. That script launches the real standalone profile-agent body, and the profile-agent reports back for coordinator/user to decide action.

Required shape:

```text
cron job -> no_agent script -> hermes --profile <profile> chat --source coordinator-cron-worker:<lane> -Q -t <narrow_toolsets> -q "$(<prompt_file)"
```

Prompt files may live under `~/.hermes/scripts/prompts/` and must say:

```text
Cron is only the trigger.
You are the agent body.
coordinator/user are the decision layer after your report.
Scope: <paths/domains/repos/connectors>.
Produce: status, evidence, blockers, recommended owner/action.
Do not mutate files outside scope, restart services, send externally except scheduled delivery, change crons, or reveal secrets.
```

Use narrow toolsets in the profile launch command: `terminal` for local checks, `file` for contained reports/state, `web`/`search` for public intel/domain checks, and account/tool connectors only when credentials and read-only scope are confirmed. If the body is deterministic rather than LLM-backed, the script itself is the body and should still be `no_agent=true`.

If a scheduled profile-agent body times out or exceeds the cron cap, do not keep retrying the full LLM profile. Replace or front-load it with a deterministic read-only collector that produces compact JSON/Markdown evidence under the cron runtime directory, then route the resulting signal into the local cron delegation queue (`/path/to/your/workspace) so fixer agents get a card and exact `latest_output` path without Telegram noise. Prove the collector with a direct runtime smoke and a scheduler-triggered smoke. Example: GitHub hygiene shifted from a 90s timing-out profile to a read-only `gh` collector that completed in ~6s, verified all critical repos private, and performed no token reads or write actions.

For endpoint health monitors, classify the service contract before escalating. A listening app with `/`, `/docs`, or `/openapi.json` healthy but `/health` 404 may simply not implement a health route; document the expected endpoint in the profile prompt instead of repeatedly alerting.

Session-specific implementation notes, timeout runner pattern, deterministic collector fallback, and verification checklist: `references/cron-profile-agent-trigger-architecture-2026-05-13.md`.

## Output Contract

When acting as the umbrella router, respond with:

```text
Bottom line: <one sentence>
Selected lane/profile: <name or new profile class>
Authority: <read-only/draft-only/builder-controller/verifier/etc.>
Evidence checked: <docs/state/tools used>
Next action: <prompt/checklist/owner>
Red lines: <what must not happen>
Reference opened: <references/<profile>.md or none>
```

## Common Pitfalls

1. Treating profile names as separate skills forever. If the logic is the same class with a different surface, keep the class here and move exact detail to `references/`.
2. Confusing draft authority with send/post/deploy authority. Drafting is safe only when the output is left for human approval.
3. Letting secondary-machine-only personal/accounting/media scopes run on the local machine stack.
4. Treating mirrors, interop buses, or archived legacy agent proof as production source of truth.
5. Skipping deterministic verification because a specialist profile sounds authoritative.
6. Printing secrets while doing connector, security, provider, or email checks.

## Verification Checklist

- [ ] Chosen profile lane matches the user's requested outcome and current machine/account boundary.
- [ ] Authority is stated explicitly.
- [ ] Red lines are carried into the prompt or report.
- [ ] If exact historical wording matters, the matching `references/*.md` file was opened.
- [ ] Any build/deploy/security recommendation names a verifier and a rollback or closeout step.
- [ ] No archived narrow profile remains as the only discoverable source for a class of work.
