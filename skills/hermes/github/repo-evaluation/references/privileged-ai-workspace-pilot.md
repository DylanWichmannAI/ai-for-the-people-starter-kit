# Privileged AI Workspace Pilot Pattern

Use this reference when evaluating repos that are self-hosted AI workspaces/admin consoles with agent tools, shell/file access, MCP, model serving, email/calendar, webhooks, or browser automation.

## Why this exists

A repo can be strategically valuable and still unsafe to wire into the user's live stack immediately. For this class, the right verdict is often **ADOPT candidate / contained pilot**, not a binary yes/no.

## Required pilot boundary

- Run loopback-only first (`127.0.0.1`), or private VPN/Tailscale only after local pilot passes.
- Keep authentication enabled.
- Disable localhost/dev bypass outside single-user local dev.
- Do not expose directly to public internet.
- Do not restart or rewire agent gateway/Hermes/gateway services as part of intake.
- Do not connect live email/calendar/social writeback during first pilot.
- Do not enable shell/file-write/MCP/browser tools for broad tasks until the app proves safe.
- Keep the app's memory/vector store/data directory isolated from the user's source-of-truth memory stack.
- Export useful artifacts manually after review; do not live-sync memories by default.
- Never ask user to paste provider keys into chat; keys go into the app UI/local config only.
- Treat first-run `data/`, DB, `auth file`, local admin credential files, and provider-key storage as approval-gated writes even when user has approved the overall repo implementation. Say exactly what will be created/stored and wait for explicit approval before running setup.
- If the app wants Chroma/vector memory, do not point it at the user's existing LightRAG/RAG Chroma ports during intake. Use an isolated app-specific port/data dir or leave vector features disabled until separately approved.

## OpenAI-compatible provider path

For providers such as Kimi/Moonshot that expose OpenAI-compatible APIs, first look for a generic model endpoint flow before writing adapter code:

- endpoint/base URL storage
- bearer `Authorization` header construction
- `/v1/models` discovery
- `/v1/chat/completions` dispatch
- per-model context/capability handling

If unknown providers default to OpenAI-compatible behavior, use that path for a first smoke. Treat native provider adapters as a later polish task.

Kimi/Moonshot pilot defaults:

- Base URL: `https://api.moonshot.ai/v1`
- Key env commonly appears as `MOONSHOT_API_KEY` or `KIMI_API_KEY`; check presence only, never print it.
- Smoke order: probe `/v1/models` with bearer auth, cache model IDs if returned, then run one tiny chat completion from inside the app.
- If the app stores endpoint keys in SQLite, verify storage is encrypted-at-rest by checking for an encryption prefix/absence of plaintext without printing ciphertext.
- Prefer adding the key through the app UI. Only pre-seed from an existing environment variable when user explicitly approves provider-key storage in that app.

## Security readout checklist

Capture these in the final verdict:

- admin-console capabilities present: shell, file tools, MCP, model serving, SSH, email/calendar, webhooks, scheduled tasks
- default bind/exposure posture
- auth/default bypass posture
- secret storage/masking behavior
- unauthenticated webhook/API-token surfaces
- SSRF/private-network hardening
- dependency pinning/lockfile status
- license and optional dependency license traps
- rollback path that touches only the candidate app

## Verdict language

Use this shape when the repo is good but dangerous if rushed:

> GO — contained pilot. Use it as an isolated sidecar/workbench. Do not replace existing core systems yet. Expand only after loopback smoke, auth hardening, bounded provider test, and explicit integration approval.
