# Goose ChatGPT Codex OAuth Provider

Session capture: 2026-05-29.

## Durable finding

Goose has a native ChatGPT Codex OAuth provider named `chatgpt_codex`. For the user's local machine this is the preferred Goose route when the goal is to use his Codex OAuth. Do not force the Kimi/Infisical path just because Goose setup is usually provider/API-key based.

## Provider facts

- Provider: `chatgpt_codex`
- Default model observed in Goose source: `gpt-5.5`
- Known model family observed: `gpt-5.5`, `gpt-5.4`, `gpt-5.3-codex`
- Reasoning effort config key: `CHATGPT_CODEX_REASONING_EFFORT`
- Valid efforts observed: `low`, `medium`, `high`, `xhigh`
- Token cache path: `~/.config/goose/chatgpt_codex/tokens.json`
- Token cache file shape:
  - `access_token`
  - `refresh_token`
  - `id_token`
  - `expires_at`
  - `account_id`

## Safe bootstrap from Codex CLI OAuth

If Codex CLI is already logged in through ChatGPT OAuth, its auth file may contain the same token material Goose needs.

Source:
- `~/.codex/auth file`

Target:
- `~/.config/goose/chatgpt_codex/tokens.json`

Safe rules:
1. Never print raw token values.
2. Read only structure/metadata when reporting.
3. Write Goose token cache mode `0600`.
4. Prefer deriving `expires_at` from the JWT `exp` claim in the access token.
5. Derive `account_id` from existing Codex token metadata or JWT auth claims if present.
6. Back up an existing Goose token cache before replacing it.

Verification command shape:

```bash
GOOSE_PROVIDER=chatgpt_codex \
GOOSE_MODEL=gpt-5.5 \
CHATGPT_CODEX_REASONING_EFFORT=low \
goose run --no-session --quiet --provider chatgpt_codex --model gpt-5.5 --max-turns 1 -t "Return exactly: GOOSE_CHATGPT_CODEX_OK"
```

Expected output:

```text
GOOSE_CHATGPT_CODEX_OK
```

## Recommended config shape

```yaml
active_provider: chatgpt_codex
providers:
  chatgpt_codex:
    enabled: true
    configured: true
    model: gpt-5.5
  openai:
    enabled: true
    configured: true
    model: kimi-k2.6
OPENAI_BASE_URL: https://api.moonshot.ai/v1
GOOSE_DISABLE_KEYRING: true
CHATGPT_CODEX_REASONING_EFFORT: low
```

Kimi can remain as fallback via OpenAI-compatible config, but it is not required for Codex OAuth usage.

## Pitfalls

- Do not ask user to paste a Kimi API key when his ask is "for Goose use Codex OAuth." Route to `chatgpt_codex` first.
- `goose configure` is interactive; direct file config is the reliable coordinator/Hermes path.
- ACP via `codex-acp` is a different route. In this session it hung, while native `chatgpt_codex` worked. Prefer the native Goose provider unless a future task specifically requires ACP behavior.
- Infisical remains useful for API-key providers, but it is not the shortest path for ChatGPT Codex OAuth.
