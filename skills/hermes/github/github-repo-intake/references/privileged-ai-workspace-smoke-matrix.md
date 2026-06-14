# Privileged AI Workspace Smoke Matrix

Use this reference when user sends an AI workspace/admin-console repo and wants it implemented immediately. The posture is: honor the implementation intent, but prove a contained pilot before live ecosystem wiring.

## Scope

Applies to repos that expose any of:

- Local web UI or admin console
- Auth/session/API-token management
- Model/provider credential storage
- Notes, memory, documents, files, tasks, scheduled jobs, webhooks, shell/action tools
- MCP/browser/email/calendar integrations

## Minimum evidence before promotion

### 1. Process and exposure

- Server starts from the repo-local environment.
- Bound to `127.0.0.1:<port>` only.
- PID/session id recorded.
- No gateway, Cloudflare tunnel, reverse proxy, cron, LaunchAgent, or agent gateway/Hermes routing change.
- Resource footprint checked: CPU, RSS memory, disk free/used.

### 2. Auth and API surface

- Auth is enabled before normal UI use.
- Unauthenticated sensitive routes redirect/deny.
- Authenticated `/openapi.json` or equivalent works if provided.
- Route count and high-risk route families recorded: chat, sessions, notes, memory, documents, tasks/jobs/webhooks, model/provider endpoints, API tokens, shell/actions, gallery/files.

### 3. UI shell

- Login page renders cleanly.
- Browser console has no JS errors on first load/login shell.
- Do not use UI success alone as proof; backend CRUD still needs evidence.

### 4. Real CRUD probes

Use synthetic test objects and clean them up:

- Notes: create/read/update/list/delete.
- Memory: add/list/search/update/read/delete.
- Documents/files: create/read/update/version/list/delete if the app supports versions.
- Tasks/jobs/webhooks: create/read/update/list-runs/delete with tokens redacted.
- API tokens/provider secrets: verify metadata/masking only; never print raw secrets.

### 5. Provider/model reality

Two separate gates:

- Model-list probe: proves base URL/key can enumerate models.
- Tiny completion/chat probe: proves generation, billing/quota, and model routing actually work.

If model listing passes but completion fails with quota/billing, record the app config as likely correct and the provider account as the blocker. Do not promote until generation passes or user explicitly accepts a no-generation pilot.

### 6. Targeted security/ops tests

Before ecosystem wiring, run selected tests around:

- Auth/session/token gates
- Owner isolation / anonymous access behavior
- Webhook security
- Provider/model endpoints
- Shell/action safety
- File/gallery/document access

If a test conflict reveals a policy ambiguity, treat it as a HOLD gate. Example class: `user=None` in owner filters. Single-user/auth-disabled mode may want `None = show all`; auth-enabled/multi-user mode should fail closed. Code and tests must explicitly distinguish those modes before promotion.

## Verdict language

Use precise promotion states:

- **ADOPT candidate / contained pilot green** — local sandbox works; integration plan can be proposed.
- **HOLD / provider gate** — app works but generation/quota/provider routing is not proven.
- **HOLD / security policy conflict** — app works but auth/owner/access semantics are ambiguous.
- **REJECT** — cannot run safely, incompatible license, destructive workflow, or unacceptable exposure.

## Status artifact

Write or update a repo-local pilot file with:

- Local URL, bind address, PID/session id
- Credential file location, not values
- Provider endpoint/model IDs and redacted secret-at-rest check
- CRUD/test results
- Current blockers
- Explicit non-changes
- Rollback/kill command

## Artifact-policy gate

Before calling the packet permanent or preparing any commit/PR/package, classify every pilot artifact:

- **Upstreamable:** code fixes, regression tests, and reusable smoke scripts only after user paths/IDs/credentials/topology are removed.
- **Local-only:** `coordinator_*.md`, smoke result JSON, Desktop packets, local admin SOPs, credential-file paths, absolute paths, process/session IDs, provider endpoint IDs, admin capability snapshots, and any report that includes non-smoke tasks/jobs/prompts.

Smoke matrix scripts must avoid over-collection: if they create a test task/job/document/memory, later list/read checks should filter by the run marker or return aggregate proof. Do not dump full local lists into durable reports. Secret scans catch tokens; they do not catch operational metadata leakage.
