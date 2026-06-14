# agent gateway bridge smoke pattern

Use this when coordinator/Hermes needs a bounded, no-delivery check that agent gateway is callable as a teammate. This is **agent-routing / agent gateway integration**, not a computer-use smoke.

## Safe command shape

```bash
agent gateway agent \
  --agent main \
  --session-id coordinator-bridge-smoke-YYYYMMDD \
  --message "Bridge isolation smoke. Return exactly: agent gateway_BRIDGE_SESSION_OK. Do not run tools. Do not deliver anywhere." \
  --json \
  --timeout 120
```

For `daily`, change `--agent daily` and expected marker.

## Verification

Parse the JSON and verify all of:

- top-level status is `ok`;
- returned text exactly matches the requested marker;
- `result.meta.agentMeta.sessionId` exists;
- no `--deliver` was used;
- model and input-token metadata are captured when present.

## Red lines

- No gateway restart from coordinator/Hermes.
- No `--deliver` unless user explicitly asks for external delivery.
- No secrets in the prompt or output.
- No provider/auth/config mutation.
- Treat high input-token counts as a cost signal; use agent gateway deliberately, not for every tiny check.

## Reporting shape

Report it as an agent gateway bridge/integration smoke, separate from desktop/computer-use status. If the user asked specifically for computer-use, do not substitute this result as the answer.
