---
name: goose-cli-agent
description: Use Goose (block-goose-cli) as the user's local AI agent for code, workflows,
  research, and automation. Goose runs natively on local machine with CLI, TUI, and
  session support. Integrates with 15+ providers via ACP and 70+ MCP extensions.
category: autonomous-ai-agents
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Goose Cli Agent

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# Goose CLI for user

## What Goose Is

Goose is an open-source AI agent (v1.36.0) that runs locally on the user's local machine. It has:
- **CLI** for terminal workflows
- **TUI** for interactive sessions
- **MCP support** for 70+ extensions
- **ACP support** for 15+ providers (Anthropic, OpenAI, Google, Ollama, OpenRouter, etc.)
- **Recipes** for repeatable automation
- **Scheduling** for cron-like jobs
- **Sessions** that persist context

## Installation

Already installed via Homebrew:
```bash
goose --version  # 1.36.0
```

If reinstall needed:
```bash
brew install block-goose-cli
```

## First-Time Setup

Goose requires a provider configuration before use. There are two ways to set it up:

### Interactive (user runs directly)
```bash
goose configure
```
This opens a TUI prompt to choose provider, enter API key, and select model. user must run this himself — it cannot be automated.

### Non-Interactive (coordinator/Hermes can do this)
Write config files directly. Goose reads `~/.config/goose/config.yaml` and environment variables on every launch. See "Non-Interactive Configuration" below for exact file formats.

**When to use which:**
- Use interactive if user wants to explore providers or enter secrets manually
- Use non-interactive if coordinator needs to bootstrap Goose as part of a scripted setup

### Non-Interactive Configuration

**Option A: Config file + secrets file (persistent)**

Create `~/.config/goose/config.yaml`:
```yaml
active_provider: openai
providers:
  openai:
    enabled: true
    configured: true
    model: gpt-4o
```

Create `~/.config/goose/secrets.yaml` (mode 600):
```yaml
OPENAI_API_KEY: sk-...
```

**Option B: Environment variables (session-only)**
```bash
export GOOSE_PROVIDER=openai
export GOOSE_MODEL=gpt-4o
export OPENAI_API_KEY="sk-..."
```

### Option C: ChatGPT Codex OAuth — CURRENT LIVE CONFIG

Use this when user wants Goose to run through his Codex OAuth. This is the preferred path for "for Goose, use my Codex auth" because it avoids asking for a Kimi/OpenAI API key.

`~/.config/goose/config.yaml`:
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
CHATGPT_CODEX_REASONING_EFFORT: xhigh
```

Token cache:
```text
~/.config/goose/chatgpt_codex/tokens.json  # mode 600
```

If Codex CLI is already logged in, Goose can be bootstrapped from `~/.codex/auth file` without printing raw token values. See `references/chatgpt-codex-oauth-provider.md`.

### Option D: OpenAI-compatible provider (Kimi fallback)

`~/.config/goose/config.yaml` can keep this fallback provider:
```yaml
providers:
  openai:
    enabled: true
    configured: true
    model: kimi-k2.6
OPENAI_BASE_URL: https://api.moonshot.ai/v1
GOOSE_DISABLE_KEYRING: true
```

`~/.config/goose/secrets.yaml` (mode 600):
```yaml
OPENAI_API_KEY: sk-...
```

Key may be sourced from `~/.agent gateway/credentials/.env` (KIMI_API_KEY) or Infisical when needed. Do not use this path as the default if the ask is specifically Codex OAuth.

Goose resolution order for provider/model:
1. Env vars (`GOOSE_PROVIDER`, `GOOSE_MODEL`) — highest precedence
2. `active_provider` key in `config.yaml`
3. Legacy flat `GOOSE_PROVIDER` key in `config.yaml` — fallback

For model, it also checks `providers.{name}.model` in the structured block.

**Secret storage precedence:**
1. Environment variable (exact key match, e.g., `OPENAI_API_KEY`)
2. System keyring (unless `GOOSE_DISABLE_KEYRING` is set)
3. `~/.config/goose/secrets.yaml` (fallback when keyring disabled)

See `references/non-interactive-config.md` for full config examples and provider-specific setups.

## Core Commands

### Interactive session
```bash
goose session
# or
goose s
```

### Run from a file
```bash
# Current Goose CLI requires -i/--instructions for file input
goose run -i instructions.md

# Or via stdin
goose run -i - < instructions.md
```

Pitfall found 2026-06-10: plain `goose run < instructions.md` exits with `Error: Must provide either --instructions (-i), --text (-t), or --recipe. Use -i - for stdin.`

### TUI mode
```bash
goose tui
```

### Check setup
```bash
goose doctor
```

### List recent projects
```bash
goose projects
```

### Resume last project
```bash
goose project
```

## Recipes

Recipes are repeatable instruction files. user can create recipes for common workflows.

Example recipe structure:
```yaml
name: daily-content-review
description: Review yesterday's content and suggest improvements
instructions: |
  1. Check ~/Desktop/ACTIVE for latest content files
  2. Review structure, hook, CTA
  3. Suggest 3 title improvements
  4. Draft IG caption
```

Run a recipe:
```bash
goose run --recipe daily-content-review
```

## MCP Extensions

Goose supports MCP servers. user can connect:
- Filesystem MCP for project access
- GitHub MCP for repo operations
- LightRAG MCP for knowledge retrieval
- Any custom MCP server

List bundled MCP servers:
```bash
goose mcp list
```

## Scheduling

Goose has built-in scheduling (cron-like):
```bash
goose schedule add --name "daily-health-check" --recipe health-check.yaml --cron "0 9 * * *"
```

**Note:** the user's policy is crons stay OFF until stress test passes. Use with approval.

## Gateway

Goose can run as a gateway for external integrations:
```bash
goose gateway start
```

**Red line:** No gateway restarts by coordinator/Hermes. Only user, Claude Code, or Codex.

## user Use Cases

1. **Local code agent** — When Codex/Claude Code are slow or unavailable, Goose runs locally
2. **Content pipeline** — Recipes for YT script review, IG caption drafting, framework extraction
3. **Knowledge work** — Connect Goose to LightRAG MCP for persistent memory
4. **this public AI library product** — Goose is the local agent buyers install alongside VS Code/Claude Code/Codex/Hermes
5. **Offline work** — With Ollama local models, Goose works without internet

## Integration with the user's Stack

| System | Role | Integration |
|--------|------|-------------|
| Hermes/coordinator | Overseer, router, prompt crafter | Goose receives prompts from coordinator via `goose-do` |
| Claude Code | High-context Anthropic terminal | Claude builds; Goose can review/explain |
| Codex | Primary repo fixer/reviewer | Codex builds; Goose can validate |
| agent gateway | Telegram gateway | user chats; Goose executes locally |
| **Goose** | **Local agent (ChatGPT Codex OAuth by default; Kimi fallback)** | Executes bounded tasks, recipes, sessions |
| LightRAG | Knowledge graph | MCP connection for persistent memory |
| Infisical | Secrets | Key sourced to `~/.agent gateway/credentials/.env` |

## Shell Aliases (in `.zshrc`)

```bash
alias gg='goose run -t'          # Quick prompt
alias ggi='goose run -i'          # From file
alias ggs='goose session'         # Interactive session
alias ggd='/path/to/your/workspace'
```

## Wrapper: `goose-do`

`~/.local/bin/goose-do` — the user's custom wrapper for non-interactive Goose use.

```bash
# Quick prompt
goose-do "Explain this function"

# Quiet mode (stdout only, for scripts)
goose-do -q "Summarize this"

# From instruction file
goose-do -f instructions.md

# Explain a code file
goose-do --explain file.py

# Code review recipe
goose-do --review

# Override provider/model
goose-do --provider openai --model kimi-k2.6 "prompt"
```

## Red Lines

- Goose gateway restarts only by user, Claude Code, or Codex
- No scheduling without user approval
- No MCP server setup that reads secrets without Infisical
- No recipes that post to social platforms automatically

## Pitfalls

### Codex-auth routing correction
**User correction:** If user says "for Goose" while discussing Codex OAuth/auth, do **not** answer as if he asked for general API usage or ask for a Kimi/OpenAI key. He means: configure or use Goose with his existing Codex OAuth.

**Correct response pattern:**
1. Briefly acknowledge the correction; do not over-explain.
2. Confirm Goose can use the user's Codex OAuth via the `chatgpt_codex` provider.
3. Check or point to `~/.config/goose/config.yaml` and `~/.config/goose/chatgpt_codex/tokens.json` without printing tokens.
4. Verify with a one-turn Goose probe when tools are available:
   `CHATGPT_CODEX_REASONING_EFFORT=xhigh goose run --no-session --quiet --provider chatgpt_codex --model gpt-5.5 --max-turns 1 -t "Return exactly: GOOSE_CHATGPT_CODEX_OK"`
5. Use `gpt-5.5` with `CHATGPT_CODEX_REASONING_EFFORT=xhigh` by default.
6. Only discuss Kimi as fallback, not as the primary route.

**Frustration handling:** If user is irritated because coordinator routed this wrong, switch to caveman mode immediately: name exactly what is needed from him in a numbered list, then act on approvals. No defensive explanation.

## Credential Security — Hard Rule

**NEVER ask user to paste API keys, tokens, passwords, or any secrets into Telegram/chat.** This is a credential-exposure redline. If a secret is needed to configure Goose, use one of these safe paths:

1. **Infisical (preferred)** — Use `infisical secrets get` with machine-identity auth. See `references/infisical-headless-auth.md` for non-interactive patterns.
2. **Local template** — Write a config template to the Mac filesystem (e.g., `~/.config/goose/secrets.yaml`), tell user to edit it locally with his key, then verify the file is mode `600`.
3. **Env script** — Write a shell script user sources himself: `export OPENAI_API_KEY="..."`.
4. **If Infisical session expired** — Ask user to run `infisical login` in a local terminal once, then pull secrets. Do NOT fall back to "just paste it here."

If none of the above paths work, the correct response is: "I need your Kimi/OpenAI/Anthropic key to proceed. I'll write a template to your Mac — you fill it in locally." Never the raw key in chat.

## Operational Status (2026-05-29)

Goose is **live and operational** on the user's local machine:
- **Default provider:** ChatGPT Codex OAuth (`chatgpt_codex`)
- **Default model:** `gpt-5.5`
- **Reasoning effort:** `xhigh` by default; user prefers highest available model + maximum/extra-high reasoning, not cost-saving downshifts
- **Config:** `~/.config/goose/config.yaml`
- **Codex token cache:** `~/.config/goose/chatgpt_codex/tokens.json` (mode 600)
- **Fallback provider:** Kimi via OpenAI-compatible endpoint (`api.moonshot.ai/v1`) when Moonshot balance/secret is valid
- **Kimi secrets:** `~/.config/goose/secrets.yaml` (mode 600)
- **Keyring:** Disabled (avoids TUI prompts)
- **Wrapper:** `~/.local/bin/goose-do`

### Quick verification
```bash
goose info
GOOSE_PROVIDER=chatgpt_codex GOOSE_MODEL=gpt-5.5 CHATGPT_CODEX_REASONING_EFFORT=xhigh \
  goose run --no-session --quiet --provider chatgpt_codex --model gpt-5.5 --max-turns 1 \
  -t "Return exactly: GOOSE_CHATGPT_CODEX_OK"
goose-do -q "Hello"
ggs
```

### Known limitation: ChatGPT Codex OAuth concurrency / fallback billing
When Goose uses `chatgpt_codex`, it may fail with `Another OAuth flow is already in progress` if Codex/another OAuth-backed process is running or recently started. Do not loop or print raw auth/provider identifiers. Wait for other Codex/OAuth work to finish, then retry once. If Kimi fallback returns an insufficient-balance/account issue, mark Goose as HOLD and route via coordinator/Codex/Claude/agent gateway instead of exposing provider/account IDs in reports.

### Known limitation: Kimi reasoning_content bug
Kimi K2.6 returns `reasoning_content` in API responses. Goose doesn't handle this during multi-turn tool use, causing 400 errors after the first tool call.

**Workarounds:**
- Embed file content in prompt text: `goose-do -q "Given this:\n$(cat file.py)\nExplain it."`
- Single-turn operations work fine (file writes complete before error)
- Use `kimi-k2.5` if tool-heavy workflows needed

See `~/.config/goose/GOOSE-ECOSYSTEM.md` for full operational documentation.

## Deep Test Harness

Use this after changing Goose providers/config or when user asks to prove Goose works before using it for stack tasks.

1. Create a contained test directory inside the active project, not in a live config folder.
2. Write an instruction file that explicitly says:
   - use `chatgpt_codex` / `gpt-5.5` / `CHATGPT_CODEX_REASONING_EFFORT=xhigh`;
   - work only inside the test directory;
   - do not read/print secrets, configs, crons, LaunchAgents, social/email accounts, or service state unless explicitly needed;
   - create one Markdown file and one JSON file;
   - run one safe shell command like `python3 -c "print('GOOSE_DEEP_TEST_SHELL_OK')"`;
   - read back and validate the files.
3. Run:

```bash
CHATGPT_CODEX_REASONING_EFFORT=xhigh \
  goose run --no-session --quiet --provider chatgpt_codex --model gpt-5.5 --max-turns 12 \
  -i /absolute/path/to/goose_deep_test_instructions.md
```

4. Verify from coordinator/Hermes, not just Goose self-report:
   - read the created Markdown file;
   - parse the JSON file;
   - confirm no files were created outside the allowed directory;
   - summarize Goose output instead of pasting raw tool logs.

### Recipe validation pattern

For reusable Goose recipes, use recipe YAML with `version`, `title`, `description`, `activities`, `parameters`, `instructions`, `extensions`, and `prompt`, then validate:

```bash
goose recipe validate /absolute/path/to/recipe.yaml
```

Good user recipe classes:
- ACTIVE path drift audit — read-only stale absolute-path scan.
- Contained file fix — approved target files only, backup first, verify after.
- GitHub repo intake analysis — already-cloned repos only, no install/integration.

## References

- `references/non-interactive-config.md` — Full Goose config examples and provider-specific setups
- `references/infisical-headless-auth.md` — Infisical CLI non-interactive auth, vault passphrase, encrypted backups
- `references/chatgpt-codex-oauth-provider.md` — Native Goose `chatgpt_codex` provider, Codex CLI OAuth token-cache bootstrap, verification, and pitfalls
- `references/codex-auth-for-goose-correction.md` — user correction: when he says Codex auth "for Goose," use Goose `chatgpt_codex`, not Kimi/API-key routes
- `~/github-repo-intake/goose/` — Cloned source for reference
- `https://goose-docs.ai/docs/quickstart` — Official docs
- `https://github.com/aaif-goose/goose` — Source (moved to Linux Foundation)
