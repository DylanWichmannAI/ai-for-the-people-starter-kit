# Goose Non-Interactive Configuration Reference

Goose v1.36.0 reads configuration from files and environment variables. The `goose configure` TUI is strictly optional — everything it writes can be created directly.

## Config File Structure

**Path:** `~/.config/goose/config.yaml`

```yaml
active_provider: openai
providers:
  openai:
    enabled: true
    configured: true
    model: gpt-4o
```

### Key semantics
- `active_provider`: string name of the provider to use (matches the provider's registered name)
- `providers.{name}`: structured block with `enabled`, `configured`, `model` booleans/string
- If `active_provider` is missing, Goose falls back to env var `GOOSE_PROVIDER`, then legacy flat key `GOOSE_PROVIDER` in config.yaml

## Secrets File Structure

**Path:** `~/.config/goose/secrets.yaml`

```yaml
OPENAI_API_KEY: [REDACTED]
```

- File is created with mode `600` (user-read-only) by Goose
- If `GOOSE_DISABLE_KEYRING` is set (or config key `GOOSE_DISABLE_KEYRING: true`), secrets fall back to this file instead of the macOS keychain
- Each provider reads its own env-var-named key (see provider table below)

## Environment Variable Overrides

Env vars take **highest precedence** over config files:

| Var | Purpose |
|-----|---------|
| `GOOSE_PROVIDER` | Active provider name (e.g., `openai`, `anthropic`, `ollama`) |
| `GOOSE_MODEL` | Model name (e.g., `gpt-4o`, `claude-sonnet-4`, `kimi-k2.6`) |
| `OPENAI_API_KEY` | API key for OpenAI and OpenAI-compatible providers |
| `OPENAI_BASE_URL` | Custom base URL for OpenAI-compatible endpoints |
| `ANTHROPIC_API_KEY` | API key for Anthropic provider |
| `GOOSE_DISABLE_KEYRING` | Force file-based secrets instead of system keyring |

## Provider Quick-Reference

### OpenAI (native)
```yaml
# config.yaml
active_provider: openai
providers:
  openai:
    enabled: true
    configured: true
    model: gpt-4o
```
```bash
export OPENAI_API_KEY="sk-..."
```

### Anthropic
```yaml
active_provider: anthropic
providers:
  anthropic:
    enabled: true
    configured: true
    model: claude-sonnet-4
```
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

### Kimi (OpenAI-compatible)
Uses the `openai` provider with custom base URL:
```yaml
active_provider: openai
providers:
  openai:
    enabled: true
    configured: true
    model: kimi-k2.6
```
```bash
export OPENAI_API_KEY="your-kimi-key"
export OPENAI_BASE_URL="https://api.moonshot.cn/v1"
```

### OpenRouter
```yaml
active_provider: openrouter
providers:
  openrouter:
    enabled: true
    configured: true
    model: openai/gpt-4o
```
```bash
export OPENROUTER_API_KEY="sk-or-..."
```

### Ollama (local)
```yaml
active_provider: ollama
providers:
  ollama:
    enabled: true
    configured: true
    model: llama3.2
```
No API key needed for local Ollama.

### Google (Gemini)
```yaml
active_provider: google
providers:
  google:
    enabled: true
    configured: true
    model: gemini-2.5-pro
```
```bash
export GOOGLE_API_KEY="..."
```

## Verifying Configuration

After writing files or setting env vars:
```bash
goose doctor        # Check provider connectivity
goose info          # Show config paths and status
goose run < /dev/null  # Quick smoke test (non-interactive)
```

## Common Pitfalls

1. **Wrong provider name** — Use the exact registered name. `openai` works; `OpenAI` does not. Check `goose info` or source for valid names.

2. **Secrets file permissions** — If you create `secrets.yaml` manually, ensure it's mode 600: `chmod 600 ~/.config/goose/secrets.yaml`

3. **Keyring interference** — If Goose previously stored a secret in the macOS keychain, a manually-written `secrets.yaml` may be ignored unless `GOOSE_DISABLE_KEYRING=1` is set.

4. **Base URL trailing slash** — `OPENAI_BASE_URL` should end with `/v1` for OpenAI-compatible endpoints. Goose parses this and constructs paths like `{base}/chat/completions`.

5. **Model name validation** — Some providers fetch the model catalog at runtime. If the model name is unrecognized, the request may fail with a 404 or provider-specific error.

## Source References

- Provider registry: `crates/goose/src/providers/init.rs` (lines 56-89)
- Config loader: `crates/goose/src/config/base.rs`
- Provider resolution: `crates/goose/src/config/providers.rs`
- OpenAI provider: `crates/goose/src/providers/openai.rs`
- Kimi provider: `crates/goose/src/providers/kimicode.rs` (OAuth device flow, not OpenAI-compat)
