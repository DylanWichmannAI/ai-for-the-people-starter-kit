# Hermes v0.14.0 — 1M Context Models & Update Findings

Session: 2026-05-24 — Hermes update v0.12.0 → v0.14.0 on the user's local machine

## Update Path (No-Restart)

From a clean checkout at `abe5a3c93` (v0.12.0), 1836 commits behind `origin/main`:

```bash
cd ~/.hermes/hermes-agent
git fetch origin main
git status --short --branch   # verify clean
git pull --ff-only origin main
python3 -m py_compile run_agent.py cli.py hermes_cli/main.py gateway/run.py
hermes --version              # should show v0.14.0
```

This updates code on disk without restarting the live gateway. A restart is still
required for the running gateway to load new code.

## 1M+ Context Models in v0.14.0

Hermes v0.14.0 ships with these 1M+ context models in `DEFAULT_CONTEXT_LENGTHS`:

| Model | Context | Provider | Auth |
|-------|---------|----------|------|
| grok-4-fast | 2,000,000 | xai | SuperGrok OAuth |
| grok-4.20 | 2,000,000 | xai | SuperGrok OAuth |
| gpt-5.5 | 1,050,000 | openai | Direct OpenAI API key |
| gpt-5.4 | 1,050,000 | openai | Direct OpenAI API key |
| gemini | 1,048,576 | gemini | Google API key |
| qwen3.6-plus | 1,048,576 | qwen-cloud | Qwen Cloud API key |
| mimo-v2-pro | 1,048,576 | xiaomi | Xiaomi API key |
| gpt-4.1 | 1,047,576 | openai | OpenAI API key |
| claude-opus-4-7 | 1,000,000 | anthropic | Anthropic API key |
| deepseek-v4-pro | 1,000,000 | deepseek | DeepSeek API key |
| deepseek-v4-flash | 1,000,000 | deepseek | DeepSeek API key |
| qwen3-coder-plus | 1,000,000 | qwen-cloud | Qwen Cloud API key |
| grok-4.3 | 1,000,000 | xai | SuperGrok OAuth |

**Important:** the ChatGPT Codex OAuth endpoint (`provider: openai-codex`, `base_url: https://chatgpt.com/backend-api/codex`) does **not** expose the direct OpenAI 1.05M window for these slugs. Hermes probes/caches Codex's own `context_window`, currently **272,000** for `gpt-5.5`/`gpt-5.4`. Do not force `model.context_length: 1050000` while using `openai-codex`; the backend will still reject oversized prompts.

## Auth Exhaustion → Context Reduction Pitfall

If your primary provider auth expires or is exhausted, Hermes falls back to the
next configured provider. On the user's stack, an exhausted OpenAI Codex OAuth
route previously caused fallback to `kimi-coding / kimi-k2.6` with only
**262,144** context. Note that this is only a small drop from Codex OAuth's
real **272,000** `gpt-5.5` window, but it is a major drop from the direct
OpenAI API's **1,050,000** window.

**Detection:**
```bash
hermes auth status <provider>
hermes config   # check "Model:" line
```

**Fix:** Re-auth the primary provider from an interactive terminal:
```bash
hermes auth add openai-codex --type oauth --no-browser
```
Then open the printed URL in a browser and complete login. The local callback
will capture the token automatically.

**Note:** OAuth auth commands require an interactive terminal with stdin.
They do NOT work through Telegram/gateway messages or background processes.
Run them from a local Terminal or SSH session on the host machine.

**Fallback provider context lengths:**
- kimi-k2.6: 262,144
- kimi-k1.6: 262,144
- kimi-k2: 131,072

## Verification Commands

```bash
# Check current Hermes version
hermes --version

# Check which model is actually active and its context
cd ~/.hermes/hermes-agent && source venv/bin/activate
python -c "from agent.model_metadata import get_model_context_length; print(get_model_context_length('gpt-5.5'))"

# List all 1M+ models
python -c "
from agent.model_metadata import DEFAULT_CONTEXT_LENGTHS
for model, length in sorted(DEFAULT_CONTEXT_LENGTHS.items(), key=lambda x: x[1], reverse=True):
    if length >= 500000:
        print(f'{model}: {length:,}')
"
```

## Config Notes

- Config version 23 is current for v0.14.0 — `hermes config check` reports "Config version: 23 ✓"
- `context_length` is a known config key under `model:` section
- `hermes update --check` timed out in this session; use `git status --short --branch` manually
- After a source-only update (`git pull --ff-only`), `hermes --version` may still show the old
  version until the Python package is reinstalled in the venv (`pip install -e .` from the
  source checkout, or a full `hermes update` which may restart services)
- `hermes doctor --fix` can auto-fix issues like large SQLite WAL files

## Session Detail

Full session notes and provider auth debugging paths are in:
- `references/user.md` — restart-control and update path
- `references/user.md` — profile-local Codex auth
- `references/secret-blind-infisical-entry-helper-2026-05-13.md` — blind secret entry patterns
