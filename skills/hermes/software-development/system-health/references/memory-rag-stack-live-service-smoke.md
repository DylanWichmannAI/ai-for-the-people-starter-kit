# Memory/RAG Stack Live Service Smoke

Use this when user asks coordinator to make or verify the local memory/RAG stack as live local machine services. This is a class-level pattern for GBrain, RAG-Anything bridges/workers, Nexus sandbox services, and LightRAG-backed retrieval.

## Service roles

- **GBrain**: live local memory helper. Verify LaunchAgent, loopback listener, and health/help smoke with the intended runtime home.
- **RAG-Anything**: live bounded bridge/worker is acceptable when it exposes a health endpoint and forwards ingestion into the canonical LightRAG instance.
- **Nexus**: can be classified `LIVE / PASS` for sandbox VFS/context-plane work when the daemon is healthy and CLI write/read smoke passes, even if optional higher-level workspace services warn or stay unwired. Known sandbox-profile non-blocker: the optional agent-eviction task may log `_AgentRegistryProxy` / `count_by_state` errors while HTTP health and VFS read/write still pass; report it as `YELLOW` unless it affects the verified VFS role.
- **LightRAG**: retrieval PASS requires querying back a unique non-secret marker. Document processing/graph extraction is a separate health dimension.

## Verification sequence

1. Confirm each LaunchAgent plist exists, lints, and is loaded under `gui/$(id -u)`.
2. Confirm each service binds loopback-only (`127.0.0.1:<port>`), never broad `0.0.0.0`, unless user explicitly approves exposure.
3. Hit each service `/health` or equivalent endpoint.
4. For RAG ingestion, write a unique non-secret sentinel through the bridge/worker and query it back from LightRAG.
5. For Nexus, run a CLI VFS write/read roundtrip and require exact sentinel readback.
6. Check logs for new tracebacks after cleanup/relaunch; distinguish old archived data-dir errors from current runtime errors.
7. Update monitor/report/handoff in the same session so future health pulses know the intended live services and do not flag them as unexpected.

## LightRAG degradation rule

Do not collapse all LightRAG state into one PASS/FAIL.

- `retrieval: PASS` means a query returns the sentinel or known context.
- `processing/extraction: DEGRADED` means background document status failed because the configured LLM/provider key or graph-extraction path is unhealthy.
- If retrieval works but extraction fails, report both plainly. Do **not** claim the whole stack is 100% operational.

## Secrets and auth

- If a bridge forwards into LightRAG and LightRAG requires auth, pass only the needed header/token via protected runtime secret files or environment.
- Never print token values.
- Report the presence/permission of secret files, not contents.

## Classification language

Use these labels in closeouts:

- `LIVE / PASS`: LaunchAgent running, listener boundary verified, health OK, and domain smoke passed.
- `RETRIEVAL PASS / PIPELINE DEGRADED`: query path works, but ingestion processing/LLM extraction is unhealthy.
- `LIVE / PASS for sandbox VFS`: Nexus daemon and CLI VFS roundtrip pass; optional workspace-manager warnings are non-blocking if they do not affect the verified role.
- `MONITOR PARTIAL / NOT VERIFIED`: runtime changed but monitor/report/handoff was not patched and executed.

## Common pitfall

A successful insert/index request is not proof of memory usefulness. Always prove retrieval with a fresh marker, then check background status separately for extraction/indexing failures.
