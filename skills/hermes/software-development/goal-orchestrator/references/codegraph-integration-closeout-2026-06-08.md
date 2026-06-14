# CodeGraph integration closeout pattern — 2026-06-08

## Class of work

Read-only tool/MCP integration where user asks coordinator to make a capability active, not merely proposed.

## Durable lesson

A registry/config write is not a PASS. PASS requires coordinator to actively use the newly registered capability through the live interface and cross-check it with an independent path.

## Correct sequence

1. Treat the initial integration request as approval for contained, read-only routine work.
2. Back up the registry/config before editing shared state.
3. Apply the integration without restarting Hermes/agent gateway/gateway unless user explicitly authorizes restart.
4. Verify active use through the live MCP/tool surface, not just file presence.
5. Cross-check with a wrapper/CLI or second read-only path when available.
6. Run independent reviewer/sanity lanes for non-trivial integrations.
7. Update evidence and handoff.
8. Report only after the capability is demonstrably active.

## PASS evidence shape

- Live status output from the integrated tool/server.
- At least one real query/caller/callee/impact-style operation against the target workspace.
- Wrapper/CLI cross-check when available.
- Reviewer/sanity pass for non-trivial work.
- Safety list: no restart, no destructive mutation, no secret preservation, no cron/provider mutation unless explicitly in scope.
- Paths to final closeout/evidence artifacts.

## Pitfall

Do not tell user "integrated" after only updating registry text. That is a proposal/config state, not active operational proof. The standard is: coordinator used it live and verified the result.
