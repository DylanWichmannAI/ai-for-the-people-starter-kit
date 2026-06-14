# Contained AI App Pilot Checklist

Use this when a cloned repo is an AI workspace, agent console, local web UI, or credential-bearing automation app and user approves pilot writes.

## Goal

Prove the app can run safely and do one useful thing without touching live routing, gateways, public tunnels, or existing production agents.

## Minimum safe pilot shape

- Sandbox path: keep under the repo-intake/project directory.
- Network: bind to `127.0.0.1:<port>` only.
- Exposure: no Cloudflare tunnel, no reverse proxy, no gateway route.
- Auth: enabled before normal UI use.
- Credentials: local-only file or app secret store; mode `0600` for generated admin credentials.
- Live systems: agent gateway, Hermes, gateways, crons, and provider configs remain unchanged unless separately approved.

## Verification sequence

1. Install dependencies in a repo-local virtualenv or package environment.
2. Run app setup/init with generated local admin credentials.
3. If a provider API key is available, register it through the app's endpoint model store.
4. Verify provider key storage is masked/encrypted at rest when the app supports it.
5. Start the app on loopback only.
6. Check port listen state.
7. Check health/readiness endpoints.
8. Load the login page in a browser.
9. Login via API or UI and check authenticated status.
10. Create a tiny test session/job using the configured provider.
11. Make one tiny generation call if quota/billing allows.
12. Write a repo-local status file with results and rollback.

## Provider probe pitfall

Do not treat `/models` as proof that chat generation works.

Two separate gates:

- Model-list probe: proves base URL and key are accepted enough to enumerate models.
- Completion probe: proves generation is funded, permitted, and not quota-blocked.

Example observed during an Odysseus/Kimi pilot:

- Moonshot `/models`: HTTP 200, model list returned.
- Moonshot `/chat/completions`: HTTP 429 `exceeded_current_quota_error` due to insufficient balance.

Interpretation: app configuration was correct; provider billing/quota was the blocker.

## Pilot status file contents

Write a concise file such as `coordinator_PILOT_STATUS.md` in the repo. Include:

- Updated timestamp.
- Repo path.
- Local URL and bind address.
- Process/session id and PID if available.
- Explicit non-changes: no gateway, Hermes, Cloudflare, public exposure.
- Auth status and credential file location, but never the password.
- Provider endpoint ID/name/base URL/model defaults.
- Secret-at-rest verification result.
- Health/readiness/UI/login/test-session results.
- Current blocker, if any.
- Rollback/stop command.
- Next integration route.

## Rollback pattern

Prefer tracked process control first when started through Hermes:

```text
process(action="kill", session_id="<process-session-id>")
```

Fallback local stop:

```bash
kill <pid>
```

Data reset should be a separate explicit approval because it deletes local pilot state.
