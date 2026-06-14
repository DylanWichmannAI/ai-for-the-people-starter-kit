# High-conviction AI repo contained pilot

Use when user sends a GitHub repo with strong conviction/social proof and explicitly says variants of: "we are implementing this", "don't tell me otherwise", "for the people", or wants it connected to a provider key such as Kimi/Moonshot.

## Operating posture

- Do not debate the premise first. Treat the repo as a high-priority intake and prove it safely.
- Containment is not pushback. Phrase safety as execution gates: clone, run, test, smoke, review, then decide promotion.
- Do not wire to agent gateway, Hermes, crons, public routes, Cloudflare, canonical memory, or gateway until user explicitly approves promotion after the contained pilot is green.
- Prefer a local loopback app/workbench role first: `127.0.0.1`, auth enabled, provider key stored inside the app's credential store or a protected local env file, no secrets in chat/reports.

## Minimum pilot evidence

1. Clone into `/path/to/your/workspace or a named sandbox.
2. Inspect README, license, dependency files, auth model, provider config, routes, storage, and shell/action/webhook surfaces.
3. Run targeted tests around auth, provider setup, workspace CRUD, file/gallery ownership, webhook/task behavior, and any modified paths.
4. Run the full local suite when feasible; if it is huge, record targeted pass plus full-suite timeout/baseline separately.
5. Provider probe must split:
   - model/list endpoint success;
   - tiny generation success;
   - streaming/SSE path if the app uses it;
   - tool-call path if relevant.
6. If Kimi/Moonshot rejects fixed temperature or a provider-specific parameter, patch compatibility narrowly and add regression coverage.
7. Run a smoke matrix covering UI shell, health/readiness, auth gate, CRUD + cleanup, provider generation, secret redaction, and loopback-only exposure.
8. Run a secret scan on diffs/reports and `gitleaks` before declaring clean.
9. Use an independent reviewer lane before final PASS on non-trivial code changes.

## Report shape

Keep user closeout terse:

- verdict: GO for contained local pilot / HOLD for ecosystem wiring;
- tests: exact pass counts and blockers;
- provider: model list vs generation status;
- security: auth, loopback, secret scan, public exposure;
- changed files: broad categories, not every minor line;
- next approval gate: what promotion would touch.

## Trackable vs local-only artifacts

Trackable candidates:
- production code fixes;
- regression tests;
- reusable smoke scripts after removing user paths/secrets/runtime IDs.

Usually local-only unless sanitized:
- `coordinator_*.md` reports containing local topology, absolute paths, credential file locations, process IDs, or volatile provider/runtime metadata;
- smoke result JSON with local URLs, session IDs, paths, or environment-specific fields;
- Desktop packets unless explicitly prepared for repo inclusion.

## Smoke/report artifact hygiene

High-conviction pilots often generate local proof files. Treat those files as risk-bearing artifacts even when raw secrets are redacted.

- A gitleaks PASS is not enough for shareability. Smoke JSON/Markdown can still disclose absolute paths, local usernames, credential-file locations, endpoint IDs, admin capability flags, task/job metadata, session IDs, process IDs, and provider topology.
- Keep `coordinator_*.md`, smoke result JSON, and local smoke scripts **local-only by default** unless a separate artifact-policy gate explicitly selects and sanitizes them.
- If a smoke script lists tasks/jobs/documents/memory, filter to the current `RUN_ID` or emit only counts/statuses. Never serialize the full local task list into a report.
- Redact beyond classic tokens: `account_id`, `tenant_id`, `org_id`, `organization_id`, `project_id`, `username`, `email`, `endpoint_url`, path-like fields, and non-smoke prompts/task content.
- Split upstreamable code/tests from local coordinator pilot artifacts before commit/PR/package. Exact-stage only the reviewed files.

## Promotion gate

A green contained pilot means the repo can be used locally. It does **not** mean it becomes part of the user's canonical AI OS. Promotion requires a separate approval covering exact integrations, rollback, costs, credential custody, and which incumbent systems it may or may not replace.
