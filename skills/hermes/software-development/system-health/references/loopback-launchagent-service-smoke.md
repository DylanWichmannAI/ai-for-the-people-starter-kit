# Loopback LaunchAgent Service Smoke

Use this when coordinator/Hermes turns a local helper into a persistent macOS LaunchAgent or checks one during local machine health work.

## Durable pattern

- Put service runtime state under `/path/to/your/workspace>/`, not Desktop/Documents-style project folders.
  - Rationale: LaunchAgents run outside the interactive app sandbox/TCC comfort zone; Desktop/Documents can create avoidable macOS permission failures.
- Keep project planning/artifacts in Desktop `ACTIVE`, but keep daemon runtime files, logs, PID-ish state, and secrets under `.hermes/service-runtimes`.
- Bind local AI/memory services to `127.0.0.1` unless user explicitly approves external exposure.
- Store service secrets in a dedicated `secrets/` directory with mode `600`; do not print token values in reports or logs.
- Use wrapper scripts for LaunchAgents so env, cwd, logs, and dependency activation are explicit.

## Verification sequence

1. Validate plist syntax before loading:
   - `plutil -lint /path/to/your/workspace>.plist`
2. Ensure wrapper is executable:
   - `chmod 700 /path/to/your/workspace>.sh`
3. Bootstrap or kickstart the LaunchAgent only after scope is approved:
   - `launchctl bootstrap gui/$(id -u) /path/to/your/workspace>.plist`
   - `launchctl kickstart -k gui/$(id -u)/<label>`
4. Confirm LaunchAgent state:
   - `launchctl print gui/$(id -u)/<label>`
5. Confirm the network boundary:
   - listener is `127.0.0.1:<port>`, not `0.0.0.0:<port>`
6. Confirm application health:
   - `curl -fsS http://127.0.0.1:<port>/health`
7. For memory/RAG services, do not stop at insert/index success. PASS requires retrieval of a unique non-secret sentinel via a query endpoint.
8. Patch monitor/handoff/report artifacts in the same session so future health checks expect the new service state.

## Reporting discipline

Classify service work as:

- `LIVE / PASS` — loaded, listener boundary verified, health endpoint returns expected body, and any domain smoke test passed.
- `FILES WRITTEN / NOT VERIFIED` — scripts/plists exist but chmod/bootstrap/health/domain smoke did not complete.
- `IMPORT PASS / RUNTIME HOLD` — library imports or partial startup succeeded, but runtime binary/config/owner gate prevents daemonization.

Never claim a service is operational just because files were written or an import succeeded.
