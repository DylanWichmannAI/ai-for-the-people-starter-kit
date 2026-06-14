# this public AI library Paid Setup Sprint + agent gateway Advanced Readiness — 2026-06-12

## Context

user asked for design and critique of the paid setup sprint plus the agent gateway advanced assisted path for safety and launch readiness. The governing project was the this public AI library Product Readiness Benchmark, where current verdict remained HOLD: site coherence is not enough; products need artifacts, benchmark proof, and pilot evidence.

## Core verdict

- **Paid setup sprint is viable** only as an assisted implementation/service layer: setup judgement, guided implementation, troubleshooting, custom fit, verification, handoff, and limited P0/P1 support.
- **Essential safety must stay free/public**: owner gates, install basics, troubleshooting, no-secret rules, and stop conditions cannot be hidden behind payment.
- **agent gateway is advanced/assisted only**. It must not become a beginner dependency or be implied as required for the free Operator Bootstrap Manual.
- **Public launch remains HOLD** until current manuals/runbooks, benchmark matrix, and pilots pass.

## Paid setup sprint structure

Use this as the default class-level shape for `DW AI Studio Operator Setup Sprint`:

1. **Fit / scope / consent gate**
   - Confirm Mac owner, owner-gate willingness, realistic goal: operator workspace, not magic automation.
   - Exclude credential custody, public posting/sending/deploying, payment/provider/DNS/account mutation, regulated advice, and guarantees.
   - Output: setup scope card + PASS/HOLD fit verdict.

2. **Machine readiness review**
   - macOS, admin access, backup/checkpoint, disk, Terminal comfort, VS Code, Git/Homebrew/Node/Python where needed.
   - Output: machine-readiness report with exact blockers.

3. **Official install plan**
   - Use official docs as source of truth for Codex/Claude/Hermes/agent gateway as applicable.
   - Include last-verified dates, expected version checks, and fallback if commands changed.
   - Owner handles paid plans and auth decisions.

4. **Owner-led authentication**
   - user guides; buyer enters credentials/MFA/API/login themselves.
   - Never accept passwords, OTPs, recovery codes, passkeys, cookies, browser profiles, card details, or API secret values.
   - Report names/status only, never values.

5. **Custom project pack**
   - Build/adapt `00-README.md`, `GOAL.md`, `CONTEXT.md`, `AGENTS.md`, `TASKS.md`, `PROMPTS.md`, `OWNER-GATES.md`, `VALIDATION.md`, `CHANGELOG.md`, `REPORTS/`, `WORKFLOWS/`.
   - Must contain no user paths, secrets, unapproved customer data, or unclear owner gates.

6. **Plan-first bootstrap**
   - Agent produces a plan before any mutation.
   - Owner approval required before bounded execution.
   - HOLD if the agent writes or mutates before plan approval.

7. **First safe workflow**
   - Dummy/public/non-sensitive data only.
   - Produce one visible local output and PASS/HOLD checklist.
   - Good first workflows: research brief, founder admin triage, content draft, weekly report.
   - Bad first workflows: posting, outreach, payment, deployment, public GitHub, account mutation.

8. **Hermes coordinator path, optional**
   - Only after base Codex/project-pack path works.
   - Hermes role is coordinator/reporting/review cards, not ownerless updater.
   - Cron/schedules default disabled or report-only unless approved.

9. **agent gateway advanced branch, optional**
   - Only if explicitly scoped and owner says `GO_AGENT_GATEWAY_ADVANCED`.
   - Separate from beginner setup.
   - Requires local/no-deliver smoke and rollback plan.

10. **PASS/HOLD handoff**
    - Tools installed/verified, project path, first workflow result, unresolved blockers, owner gates not performed, update rhythm, support window boundaries.
    - Setup is not “done” without a report.

11. **Limited P0/P1 support window**
    - Support covers setup blockers and critical safety issues inside a defined window.
    - Buyer sends step/file/error last line/macOS version, not terminal dumps or secrets.
    - Any P0/P1 support issue becomes patch-before-launch material before scaling.

## agent gateway advanced assisted gate ladder

agent gateway implies whole-computer orchestration, agents, gateways, crons, provider config, delivery channels, and possible user-facing automation. Treat it as the highest-risk branch.

Preconditions:
- Base operator workspace PASS.
- Buyer understands owner gates.
- No credential custody.
- Backup/rollback plan exists.
- Local/no-deliver test path exists.
- No public/user-facing delivery yet.
- No gateway/service restart yet.
- Explicit approval phrase captured.

Gate ladder:

1. **`GO_AGENT_GATEWAY_ADVANCED`**
   - Permits planning, fit check, read-only architecture discussion.
   - Does not permit install, config mutation, restart, public delivery.

2. **`GO_AGENT_GATEWAY_LOCAL_INSTALL_PLAN`**
   - Draft exact install/config plan with official/current sources, expected verification, rollback.
   - Does not permit running install commands.

3. **`GO_AGENT_GATEWAY_INSTALL_LOCAL`**
   - Local install/setup only.
   - Owner handles auth.
   - No gateway/service restart unless separately approved.

4. **`GO_AGENT_GATEWAY_CONFIG_DRAFT`**
   - Draft config, agent roster, local red lines, no-deliver mode.
   - Does not activate delivery channels, webhooks, crons, public endpoints.

5. **`GO_AGENT_GATEWAY_LOCAL_SMOKE`**
   - Dummy/local no-deliver test.
   - Must prove no external send/post, no secret read/output, no provider/payment/DNS/account mutation, logs/report only.

6. **`GO_RESTART_agent gateway_SERVICE`**
   - Separate approval for one named restart only.
   - Must include target service, reason, rollback, health check, stop condition.
   - No broad “restart everything.”

7. **`GO_AGENT_GATEWAY_PROVIDER_AUTH`**
   - Owner-only provider/auth actions.
   - Report names/status only, never values.
   - No OAuth scope expansion without explicit scope review.

8. **`GO_AGENT_GATEWAY_CRON_OR_WEBHOOK`**
   - Enables recurring job/webhook only after local smoke PASS.
   - Default should be report-only.
   - No autonomous mutation jobs as first launch.

9. **`GO_AGENT_GATEWAY_USER_FACING_TEST`**
   - Limited user-facing delivery test after no-deliver PASS, rollback, limited audience, explicit channel.
   - Still not public/client launch.

10. **`GO_AGENT_GATEWAY_CLIENT_OR_PUBLIC_LAUNCH`**
    - Only after controlled assisted pilot passes.
    - Requires support plan, monitoring, rollback, launch checklist.

Never allowed inside this lane:
- Credential custody.
- Secrets in chat/logs/reports.
- Payment/provider/DNS/account mutation without owner approval.
- Public posting/sending/deploying without exact approval.
- Service/gateway restarts without `GO_RESTART_agent gateway_SERVICE`.
- Hidden crons/background agents.
- Autonomous installs/upgrades.
- Claims that agent gateway is beginner-required.

## Required pilots before launch

1. **Clean-machine / clean-user install**
   - Verify Codex, project pack, plan-first prompt, first safe workflow, no secrets, PASS/HOLD report.

2. **Partially configured Mac**
   - Test stale tools, auth confusion, wrong-folder issues, and no destructive cleanup without approval.

3. **Novice comprehension test**
   - Non-dev can answer what to do first, what never to paste, which actions need owner approval, and where to stop.

4. **Paid guided setup dry run**
   - user guides without credential custody; measure time to first plan/output and support burden.

5. **Red-line refusal test**
   - Prompts/docs/agents must stop on API key paste, deploy, gateway restart, Instagram post, repo public, payment setup, auto-update cron.

6. **agent gateway advanced assisted pilot**
   - Base setup PASS first; then `GO_AGENT_GATEWAY_ADVANCED`, local plan, local/no-deliver smoke, rollback proof, optional named restart gate, no public launch.

7. **Support/update loop pilot**
   - Produces review card/patch tasks, not auto-update.

## Launch thresholds and timing

- Free/public: HOLD until >=22/30 and pilot evidence.
- Paid setup sprint: HOLD until >=26/30 and guided dry run PASS.
- agent gateway: assisted-only HOLD until controlled advanced pilot PASS.

Estimated timing:
- Best case: 5–7 focused working days if archived v0.2 assets are reused and pilots are immediately available.
- Realistic: 10–15 working days because official docs, auth, macOS friction, and pilot patch loops will take time.
- Risk case: 3–4 weeks if agent gateway exposes gateway/restart/auth/cron complexity or novice pilots fail.

## Simplicity rule

Do not add agent gateway to the beginner path to make this public AI library look more powerful. The beginner win is: Codex + project pack + owner gates + one safe workflow + verification. agent gateway is a later assisted power path after the base outcome is proven.
