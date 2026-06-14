---
name: hermes-agent
description: Complete guide to using and extending Hermes Agent — CLI usage, setup,
  configuration, spawning additional agents, gateway platforms, skills, voice, tools,
  profiles, and a concise contributor reference. Load this skill when helping users
  configure Hermes, troubleshoot issues, spawn agent instances, or make code contributions.
category: autonomous-ai-agents
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Hermes Agent

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# Hermes Agent

Hermes Agent is an open-source AI agent framework by Nous Research that runs in your terminal, messaging platforms, and IDEs. It belongs to the same category as Claude Code (Anthropic), Codex (OpenAI), and agent gateway — autonomous coding and task-execution agents that use tool calling to interact with your system. Hermes works with any LLM provider (OpenRouter, Anthropic, OpenAI, DeepSeek, local models, and 15+ others) and runs on Linux, macOS, and WSL.

What makes Hermes different:

- **Self-improving through skills** — Hermes learns from experience by saving reusable procedures as skills. When it solves a complex problem, discovers a workflow, or gets corrected, it can persist that knowledge as a skill document that loads into future sessions. Skills accumulate over time, making the agent better at your specific tasks and environment.
- **Persistent memory across sessions** — remembers who you are, your preferences, environment details, and lessons learned. Pluggable memory backends (built-in, Honcho, Mem0, and more) let you choose how memory works.
- **Multi-platform gateway** — the same agent runs on Telegram, Discord, Slack, WhatsApp, Signal, Matrix, Email, and 10+ other platforms with full tool access, not just chat.
- **Provider-agnostic** — swap models and providers mid-workflow without changing anything else. Credential pools rotate across multiple API keys automatically.
- **Profiles** — run multiple independent Hermes instances with isolated configs, sessions, skills, and memory.
- **Extensible** — plugins, MCP servers, custom tools, webhook triggers, cron scheduling, and the full Python ecosystem.

People use Hermes for software development, research, system administration, data analysis, content creation, home automation, and anything else that benefits from an AI agent with persistent context and full system access.

**This skill helps you work with Hermes Agent effectively** — setting it up, configuring features, spawning additional agent instances, troubleshooting issues, finding the right commands and settings, and understanding how the system works when you need to extend or contribute to it.

**Docs:** https://hermes-agent.nousresearch.com/docs/

## Quick Start

```bash
# Install
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash

# Interactive chat (default)
hermes

# Single query
hermes chat -q "What is the capital of France?"

# Setup wizard
hermes setup

# Change model/provider
hermes model

# Check health
hermes doctor
```

## Hermes Workspace companion UI

Hermes Workspace (`https://hermes-workspace.com/`, repo `outsourc-e/hermes-workspace`) is a separate MIT web/PWA command-center UI for Hermes Agent. It does not replace Hermes Agent; it sits in front of a Hermes gateway (`:8642`) and dashboard API (`:9119`) or any OpenAI-compatible backend. Enhanced Hermes mode unlocks sessions, memory, skills, jobs/cron, config, files, terminal, Conductor, and Operations when both Hermes services are reachable.

Preferred install posture for user multi-machine setups:
1. Inspect the installer before running curl-pipe-bash. As of 2026-04-25, the website installer at `https://hermes-workspace.com/install.sh` lagged the GitHub raw installer and did not enable `API_SERVER_ENABLED=true`; prefer cloning/updating from GitHub or running the current raw GitHub installer.
2. On an existing Hermes install, do not reinstall/overwrite secrets. Clone/update workspace, `pnpm install`, set `.env` to `HERMES_API_URL=http://127.0.0.1:8642` and `HERMES_DASHBOARD_URL=http://127.0.0.1:9119`, then enable `API_SERVER_ENABLED=true` in the Hermes env file.
3. Start services manually for first validation: `hermes gateway run`, `hermes dashboard`, then `cd ~/hermes-workspace && pnpm dev`.
4. Verify with `curl http://127.0.0.1:8642/health` and `curl http://127.0.0.1:9119/api/status` before opening the UI.
5. Treat Workspace as privileged: it exposes browser terminal/file/agent control. Keep it loopback-only unless protected by `HERMES_PASSWORD`, strong API token, and trusted Tailscale/VPN; never expose it publicly without auth/TLS.

---

## CLI Reference

### Global Flags

```
hermes [flags] [command]

  --version, -V             Show version
  --resume, -r SESSION      Resume session by ID or title
  --continue, -c [NAME]     Resume by name, or most recent session
  --worktree, -w            Isolated git worktree mode (parallel agents)
  --skills, -s SKILL        Preload skills (comma-separate or repeat)
  --profile, -p NAME        Use a named profile
  --yolo                    Skip dangerous command approval
  --pass-session-id         Include session ID in system prompt
```

No subcommand defaults to `chat`.

### Chat

```
hermes chat [flags]
  -q, --query TEXT          Single query, non-interactive
  -m, --model MODEL         Model (e.g. anthropic/claude-sonnet-4)
  -t, --toolsets LIST       Comma-separated toolsets
  --provider PROVIDER       Force provider (openrouter, anthropic, nous, etc.)
  -v, --verbose             Verbose output
  -Q, --quiet               Suppress banner, spinner, tool previews
  --checkpoints             Enable filesystem checkpoints (/rollback)
  --source TAG              Session source tag (default: cli)
```

### Configuration

```
hermes setup [section]      Interactive wizard (model|terminal|gateway|tools|agent)
hermes model                Interactive model/provider picker
hermes config               View current config
hermes config edit          Open config.yaml in $EDITOR
hermes config set KEY VAL   Set a config value
hermes config path          Print config.yaml path
hermes config env-path      Print .env path
hermes config check         Check for missing/outdated config
hermes config migrate       Update config with new options
hermes doctor [--fix]       Check dependencies and config
hermes status [--all]       Show component status
```

#### Authentication (v0.14+)

`hermes login` was removed in v0.14.0. Use `hermes auth` instead:

```bash
# Add OAuth credentials (opens browser/device-code flow)
hermes auth add <provider> --type oauth

# Add API key credentials
hermes auth add <provider> --type api-key --api-key <key>

# List stored credentials
hermes auth list [provider]

# Check provider auth status
hermes auth status <provider>

# Remove a credential
hermes auth remove <provider> <index>

# Reset exhaustion/lockout status
hermes auth reset <provider>
```

#### OAuth auth requires an interactive terminal

`hermes auth add <provider> --type oauth` (and `--no-browser` / `--manual-paste` variants) require a real interactive terminal with stdin. **They do NOT work through Telegram/gateway messages, background processes, or piped subprocesses.** The device-code flow blocks waiting for user input (browser open, manual paste, or callback URL). If you try to run it from a non-TTY, it hangs silently or times out.

**Workaround for gateway/Telegram users:**
1. Open a local Terminal/SSH session on the host machine
2. Run `hermes auth add <provider> --type oauth --no-browser`
3. Open the printed URL in a browser, complete login, and the local callback captures the token
4. Verify with `hermes auth status <provider>`
5. The auth is stored in `~/.hermes/auth file` and is available to all gateway sessions

**For profile-local auth:** repeat with `hermes -p <profile> auth add ...`

#### Secret-safe status pitfall

`hermes status --all` can print provider presence and masked API-key fragments (for example `sk-...`) along with auth file paths. For user security/audit reports, do not copy raw `hermes status --all` output into artifacts or chat. Prefer recording only capability presence such as `Kimi configured`, `OpenAI Codex OAuth logged in`, and `Gateway running`, and explicitly omit masked key fragments, auth paths when not needed, and any raw `.env`/`auth file` contents.

### Tools & Skills

```
hermes tools                Interactive tool enable/disable (curses UI)
hermes tools list           Show all tools and status
hermes tools enable NAME    Enable a toolset
hermes tools disable NAME   Disable a toolset

hermes skills list          List installed skills
hermes skills search QUERY  Search the skills hub
hermes skills install ID    Install a skill
hermes skills inspect ID    Preview without installing
hermes skills config        Enable/disable skills per platform
hermes skills check         Check for updates
hermes skills update        Update outdated skills
hermes skills uninstall N   Remove a hub skill
hermes skills publish PATH  Publish to registry
hermes skills browse        Browse all available skills
hermes skills tap add REPO  Add a GitHub repo as skill source
```

### MCP Servers

```
hermes mcp serve            Run Hermes as an MCP server
hermes mcp add NAME         Add an MCP server (--url or --command)
hermes mcp remove NAME      Remove an MCP server
hermes mcp list             List configured servers
hermes mcp test NAME        Test connection
hermes mcp configure NAME   Toggle tool selection
```

### Gateway (Messaging Platforms)

```
hermes gateway run          Start gateway foreground
hermes gateway install      Install as background service
hermes gateway start/stop   Control the service
hermes gateway restart      Restart the service
hermes gateway status       Check status
hermes gateway setup        Configure platforms
```

#### user/coordinator restart red line

For the user's local machine coordinator/Hermes gateway, do **not** run `hermes gateway restart`, `/restart`, LaunchAgent unload/load, or any equivalent gateway/service restart unless user explicitly authorizes it in that turn. If user asks for an update or setup and says no restarts, avoid the official updater path if it will restart the service; use a source-only fast-forward path when safe, then report that live gateway code still needs a user restart to load new code. Session detail: `references/user.md`.

Supported platforms: Telegram, Discord, Slack, WhatsApp, Signal, Email, SMS, Matrix, Mattermost, Home Assistant, DingTalk, Feishu, WeCom, BlueBubbles (iMessage), Weixin (WeChat), API Server, Webhooks. Open WebUI connects via the API Server adapter.

Platform docs: https://hermes-agent.nousresearch.com/docs/user-guide/messaging/

### Sessions

```
hermes sessions list        List recent sessions
hermes sessions browse      Interactive picker
hermes sessions export OUT  Export to JSONL
hermes sessions rename ID T Rename a session
hermes sessions delete ID   Delete a session
hermes sessions prune       Clean up old sessions (--older-than N days)
hermes sessions stats       Session store statistics
```

### Cron Jobs

```
hermes cron list            List jobs (--all for disabled)
hermes cron create SCHED    Create: '30m', 'every 2h', '0 9 * * *'
hermes cron edit ID         Edit schedule, prompt, delivery
hermes cron pause/resume ID Control job state
hermes cron run ID          Trigger on next tick
hermes cron remove ID       Delete a job
hermes cron status          Scheduler status
```

#### Scheduled profile-agent trigger pattern

For user recurring scheduled work, cron should be a trigger, not the worker. Prefer `no_agent=true` script jobs that launch a standalone profile-agent body and let that body report back for coordinator/user decision:

```text
cron job -> no_agent script -> hermes --profile <profile> chat --source coordinator-cron-worker:<lane> -Q -t <narrow_toolsets> -q "$(<prompt_file>)" -> report
```

Scheduler-layer jobs should have empty prompt/skills/toolsets; the wrapper script owns launch mechanics, and the profile-agent prompt owns lane scope/red lines/output contract. If the profile body can run near the scheduler timeout, use a timeout-safe runner that converts slow/non-zero profile runs into `STATUS: ESCALATE` reports with exit `0`, rather than leaving the cron in `script failed`. Verify with the output file showing `Mode: no_agent (script)`. Details: `references/hermes-cron-profile-agent-trigger-pattern-2026-05-13.md`.

**Long-running no_agent script pitfall:** Hermes no-agent script cron runs can be killed by the scheduler timeout (observed as `Script timed out after 120s`) before a child agent such as Codex/Claude/Goose finishes. Do not run long agent CLI calls directly in the no-agent script foreground. Use a short trigger script that: (1) checks a state file and lock PID, (2) removes stale locks when the PID is dead, (3) spawns a detached background worker with `start_new_session=True` / equivalent, (4) exits with empty stdout while work is active, and (5) prints only final PASS/HARD_BLOCK on a later tick. This avoids false “script failed” noise and prevents a killed scheduler wrapper from killing the real worker. If the worker is a staged state machine, advance to the next stage only when the current child exits successfully; on non-zero/limit/auth failures, keep the same stage, write `last_event`, and let the next cron tick retry instead of silently skipping a failed repair/review stage.

#### One-shot workday automation pattern

For the user's "work while I am away today" requests, prefer a bounded chain of one-shot Hermes jobs over broad recurring autonomy:

1. Create a dated workpack/report first with mission, red lines, validation gates, and job IDs.
2. Schedule small one-shot jobs by lane: builder, reviewer/repair, closeout, next safe slice, end-of-day summary.
3. Restrict toolsets to the minimum (`terminal`, `file`, `session_search` when enough). Do not give these jobs `cronjob` unless their mission is scheduler management; this prevents recursive job creation.
4. Link later jobs to earlier outputs with `context_from` so they inherit evidence instead of guessing.
5. If the first one-shot misses its pickup window, run it explicitly or take over live, then leave later reviewer/closeout jobs as backup.
6. Never use this pattern to bypass human gates: pushes, restarts, provider/account changes, DNS/payment/social/email changes, installs, native crontab/LaunchAgent creation, and credential reads stay approval-gated.

#### user/coordinator bootstrap pause pattern

When user says to “delay”, “pause”, or “hold” Hermes/coordinator crons until the stack is ready, act immediately but stay inside Hermes-owned scheduler scope:

1. Load/list current jobs with `hermes cron list` or the cron tool.
2. Pause every in-scope Hermes/coordinator job with `hermes cron pause <JOB_ID>` or the cron tool `pause` action.
3. Re-list jobs and verify each target shows `enabled: false` and `state: paused`.
4. Report the exact job names paused and explicitly say whether non-Hermes schedulers were untouched.
5. Do **not** mutate agent gateway/legacy agent/native external crons from Hermes. If those need pausing, prepare a native-owner prompt instead.

This is especially important after standalone profile-agent scaffolding when scheduled wrappers are returning `BLOCKED-PROFILE-AUTH`; pause the noise/spend risk until profile auth/model setup is complete.

### Webhooks

```
hermes webhook subscribe N  Create route at /webhooks/<name>
hermes webhook list         List subscriptions
hermes webhook remove NAME  Remove a subscription
hermes webhook test NAME    Send a test POST
```

### Profiles

```
hermes profile list         List all profiles
hermes profile create NAME  Create (--clone, --clone-all, --clone-from)
hermes profile use NAME     Set sticky default
hermes profile delete NAME  Delete a profile
hermes profile show NAME    Show details
hermes profile alias NAME   Manage wrapper scripts
hermes profile rename A B   Rename a profile
hermes profile export NAME  Export to tar.gz
hermes profile import FILE  Import from archive
```

### Credential Pools

```
hermes auth add             Interactive credential wizard
hermes auth list [PROVIDER] List pooled credentials
hermes auth remove P INDEX  Remove by provider + index
hermes auth reset PROVIDER  Clear exhaustion status
```

### Other

```
hermes insights [--days N]  Usage analytics
hermes update               Update to latest version
hermes pairing list/approve/revoke  DM authorization
hermes plugins list/install/remove  Plugin management
hermes honcho setup/status  Honcho memory integration (requires honcho plugin)
hermes memory setup/status/off  Memory provider config
hermes completion bash|zsh  Shell completions
hermes acp                  ACP server (IDE integration)
hermes claw migrate         Migrate from agent gateway
hermes uninstall            Uninstall Hermes
```

#### Update behavior pitfall

`hermes update` may perform service restarts and stop dashboard processes after code/UI changes. For operators with restart-control rules, first run `hermes update --check` and inspect `git status --short --branch`. If the checkout is clean and only needs source updates, a conservative no-service-restart path is `git pull --ff-only origin main` from the Hermes source checkout plus targeted compile/verification. This updates files on disk; it does **not** make the running gateway load new code until the authorized owner restarts it. See `references/user.md`.

#### Dashboard-only recovery without gateway restart

If the Hermes gateway is healthy but the web dashboard on `:9119` is down, recover the dashboard separately instead of restarting the gateway:

```bash
hermes dashboard --status
hermes dashboard --host 127.0.0.1 --port 9119 --no-open
curl -fsS --max-time 5 http://127.0.0.1:9119/api/status
lsof -nP -iTCP:9119 -sTCP:LISTEN
```

Keep it loopback-only unless user explicitly approves exposure and auth. Starting `hermes dashboard` may spawn multiple related PIDs even when one listener owns `127.0.0.1:9119`; verify by endpoint + listener, not process count alone. This path does **not** reload gateway code, Telegram state, LaunchAgents, or `.env`. Use it when the user’s restart-control red line forbids gateway/service restarts.

---

## Slash Commands (In-Session)

Type these during an interactive chat session.

### Session Control
```
/new (/reset)        Fresh session
/clear               Clear screen + new session (CLI)
/retry               Resend last message
/undo                Remove last exchange
/title [name]        Name the session
/compress            Manually compress context
/stop                Kill background processes
/rollback [N]        Restore filesystem checkpoint
/background <prompt> Run prompt in background
/queue <prompt>      Queue for next turn
/resume [name]       Resume a named session
```

### Configuration
```
/config              Show config (CLI)
/model [name]        Show or change model
/personality [name]  Set personality
/reasoning [level]   Set reasoning (none|minimal|low|medium|high|xhigh|show|hide)
/verbose             Cycle: off → new → all → verbose
/voice [on|off|tts]  Voice mode
/yolo                Toggle approval bypass
/skin [name]         Change theme (CLI)
/statusbar           Toggle status bar (CLI)
```

### Tools & Skills
```
/tools               Manage tools (CLI)
/toolsets            List toolsets (CLI)
/skills              Search/install skills (CLI)
/skill <name>        Load a skill into session
/cron                Manage cron jobs (CLI)
/reload-mcp          Reload MCP servers
/plugins             List plugins (CLI)
```

### Gateway
```
/approve             Approve a pending command (gateway)
/deny                Deny a pending command (gateway)
/restart             Restart gateway (gateway)
/sethome             Set current chat as home channel (gateway)
/update              Update Hermes to latest (gateway)
/platforms (/gateway) Show platform connection status (gateway)
```

### Utility
```
/branch (/fork)      Branch the current session
/btw                 Ephemeral side question (doesn't interrupt main task)
/fast                Toggle priority/fast processing
/browser             Open CDP browser connection
/history             Show conversation history (CLI)
/save                Save conversation to file (CLI)
/paste               Attach clipboard image (CLI)
/image               Attach local image file (CLI)
```

### Goals
```
/goal <text>         Set a persistent cross-turn goal for this session
/goal status         Show current goal state
/goal pause          Pause the goal loop
/goal resume         Resume the goal loop
/goal clear          Clear/stop the goal
```

Goals persist in SessionDB `state_meta` as `goal:<session_id>`. Do not assume there is a top-level `hermes goals` CLI subcommand; on 2026-05-07 it was not registered even though `/goal` and `hermes_cli.goals.GoalManager` existed. For direct setup, find the active session with `hermes sessions list --source telegram --limit N`, then use `GoalManager(session_id=...).set(goal)` from the Hermes venv and verify with SQLite JSON extraction. Keep the user's standing goals bounded and safety-aware: outcome-first progress, security first, no secrets, no crons, no PR merges, no legacy agent reactivation, and no unauthorized gateway/service restarts. Session detail: `references/user.md`.

### Info
```
/help                Show commands
/commands [page]     Browse all commands (gateway)
/usage               Token usage
/insights [days]     Usage analytics
/status              Session info (gateway)
/profile             Active profile info
```

### Exit
```
/quit (/exit, /q)    Exit CLI
```

---

## Key Paths & Config

```
~/.hermes/config.yaml       Main configuration
~/.hermes/.env              API keys and secrets
$HERMES_HOME/skills/        Installed skills
~/.hermes/sessions/         Session transcripts
~/.hermes/logs/             Gateway and error logs
~/.hermes/auth file         OAuth tokens and credential pools
~/.hermes/hermes-agent/     Source code (if git-installed)
```

Profiles use `~/.hermes/profiles/<name>/` with the same layout.

#### Profile-local Codex auth pitfall

Named profiles have isolated auth state. If `hermes -p <profile> chat ...` fails with `No Codex credentials stored`, do **not** assume default-profile Hermes auth, GitHub auth, or Codex CLI auth applies. Diagnose without reading token files:

```bash
hermes -p <profile> auth status openai-codex
hermes profile show <profile>
```

Safe unblock is usually the profile-local interactive model/auth flow:

```bash
hermes -p <profile> model
hermes -p <profile> auth status openai-codex
hermes -p <profile> chat -q 'Return exactly: PROFILE_SMOKE_OK. Do not use tools. Do not include anything else.' -Q
```

Never read or copy `auth file`, `.env`, browser cookies/session DBs, or token files. Session detail: `references/user.md`.

### Config Sections

Edit with `hermes config edit` or `hermes config set section.key value`.

| Section | Key options |
|---------|-------------|
| `model` | `default`, `provider`, `base_url`, `api_key`, `context_length` |
| `agent` | `max_turns` (90), `tool_use_enforcement` |
| `terminal` | `backend` (local/docker/ssh/modal), `cwd`, `timeout` (180) |
| `compression` | `enabled`, `threshold` (0.50), `target_ratio` (0.20) |
| `display` | `skin`, `tool_progress`, `show_reasoning`, `show_cost` |
| `stt` | `enabled`, `provider` (local/groq/openai/mistral) |
| `tts` | `provider` (edge/elevenlabs/openai/minimax/mistral/neutts) |
| `memory` | `memory_enabled`, `user_profile_enabled`, `provider` |
| `security` | `tirith_enabled`, `website_blocklist` |
| `delegation` | `model`, `provider`, `base_url`, `api_key`, `max_iterations` (50), `reasoning_effort` |
| `checkpoints` | `enabled`, `max_snapshots` (50) |

Full config reference: https://hermes-agent.nousresearch.com/docs/user-guide/configuration

### Providers

20+ providers supported. Set via `hermes model` or `hermes setup`.

| Provider | Auth | Key env var |
|----------|------|-------------|
| OpenRouter | API key | `OPENROUTER_API_KEY` |
| Anthropic | API key | `ANTHROPIC_API_KEY` |
| Nous Portal | OAuth | `hermes auth add nous --type oauth` |
| OpenAI Codex | OAuth | `hermes auth add openai-codex --type oauth` |
| GitHub Copilot | Token | `COPILOT_GITHUB_TOKEN` |
| Google Gemini | API key | `GOOGLE_API_KEY` or `GEMINI_API_KEY` |
| DeepSeek | API key | `DEEPSEEK_API_KEY` |
| xAI / Grok | API key **or** SuperGrok OAuth | `XAI_API_KEY` (API key) or `hermes auth add xai --type oauth` (SuperGrok) |
| Hugging Face | Token | `HF_TOKEN` |
| Z.AI / GLM | API key | `GLM_API_KEY` |
| MiniMax | API key | `MINIMAX_API_KEY` |
| MiniMax CN | API key | `MINIMAX_CN_API_KEY` |
| Kimi / Moonshot | API key | `KIMI_API_KEY` |
| Qwen Cloud | API key | `DASHSCOPE_API_KEY` |
| Xiaomi MiMo | API key | `XIAOMI_API_KEY` |
| Kilo Code | API key | `KILOCODE_API_KEY` |
| NovitaAI | API key | `NOVITA_API_KEY` |
| AI Gateway (Vercel) | API key | `AI_GATEWAY_API_KEY` |
| OpenCode Zen | API key | `OPENCODE_ZEN_API_KEY` |
| OpenCode Go | API key | `OPENCODE_GO_API_KEY` |
| Qwen OAuth | OAuth | `hermes auth add qwen-oauth --type oauth` |
| Custom endpoint | Config | `model.base_url` + `model.api_key` in config.yaml |
| GitHub Copilot ACP | External | `COPILOT_CLI_PATH` or Copilot CLI |

Full provider docs: https://hermes-agent.nousresearch.com/docs/integrations/providers

### Toolsets

Enable/disable via `hermes tools` (interactive) or `hermes tools enable/disable NAME`.

| Toolset | What it provides |
|---------|-----------------|
| `web` | Web search and content extraction |
| `browser` | Browser automation (Browserbase, Camofox, or local Chromium) |
| `terminal` | Shell commands and process management |
| `file` | File read/write/search/patch |
| `code_execution` | Sandboxed Python execution |
| `vision` | Image analysis |
| `image_gen` | AI image generation |
| `tts` | Text-to-speech |
| `skills` | Skill browsing and management |
| `memory` | Persistent cross-session memory |
| `session_search` | Search past conversations |
| `delegation` | Subagent task delegation |
| `cronjob` | Scheduled task management |
| `clarify` | Ask user clarifying questions |
| `messaging` | Cross-platform message sending |
| `search` | Web search only (subset of `web`) |
| `todo` | In-session task planning and tracking |
| `rl` | Reinforcement learning tools (off by default) |
| `moa` | Mixture of Agents (off by default) |
| `homeassistant` | Smart home control (off by default) |

Tool changes take effect on `/reset` (new session). They do NOT apply mid-conversation to preserve prompt caching. However, if the current platform/session already has the browser toolset exposed, verify with a harmless public smoke test (`browser_navigate` to `https://example.com`) before touching authenticated sites.

#### user local machine computer_use/CuaDriver barred by default

On the user's local machine, Hermes default profile must keep `computer_use`/CuaDriver desktop control disabled and fail-closed. Prior incident: visible screen activity occurred because Hermes exposed the `computer_use` toolset in a live gateway session while `cua-driver`/CuaDriver.app existed and was callable.

Do **not** reinstall, repair, upgrade, prompt for, or smoke-test desktop control from coordinator unless user explicitly authorizes a temporary isolated route in that turn.

Safe verification:

```bash
hermes tools list                       # should not show computer_use
hermes computer-use status              # should report disabled if command exists
which cua-driver                        # should be empty
pgrep -afil 'cua-driver|CuaDriver'      # should be empty
```

Source/config guard expectations:
- `agent.disabled_toolsets` includes `computer_use`.
- `computer_use` is absent from core toolset resolution.
- `tools.computer_use_tool` fails closed and does not import/start the Cua backend.
- `hermes computer-use install/status` cannot silently repair/reinstall it.

If live Telegram still has stale tool exposure after source/config changes, report that a user/Claude Code/Codex-approved gateway reset/new session is needed. coordinator/Hermes does not restart the gateway.

Browser auth pitfall for Google/Jules and similar services: Hermes browser automation may use an isolated/headless Chrome profile, not the user's logged-in desktop Chrome. Never scrape cookies, tokens, passwords, Chrome profile databases, passkeys, or MFA state. If user says the needed credentials are in Infisical, safely check Infisical and attempt the login/action before giving a manual-login gate: list secret names only, retrieve values only inside the subprocess that uses them, submit each credential at most once, and stop at MFA/passkey/CAPTCHA/security challenges, wrong-password results, or broad OAuth permission pages. If no valid credential is available, report the exact sanitized gate (for Jules: update stale Infisical Google password or complete passkey/MFA, then connect GitHub with selected repos only). Session detail: `references/user.md`; broader doctrine: `coordinator-orchestration-kernel` reference `references/infisical-browser-auth-delegation.md`.

Secret-blind setup helper pattern: when building Hermes/operator setup packs that need Infisical-ready secret custody, provide a local blind-entry route rather than only saying “do not paste secrets.” The agent prepares secret name/path/environment/purpose; the owner types the value into a hidden local terminal prompt; the helper uses a restrictive temp file and `infisical secrets set ... --file <tempfile>`; the temp file is removed; the agent verifies status/name only. Never pass secrets through argv, chat, logs, reports, or model context. Validate helper scripts with `bash -n`, `--help`, and high-confidence secret-shape scans before shipping. Session pattern: `references/secret-blind-infisical-entry-helper-2026-05-13.md`.

---

## Voice & Transcription

### STT (Voice → Text)

Voice messages from messaging platforms are auto-transcribed.

Provider priority (auto-detected):
1. **Local faster-whisper** — free, no API key: `pip install faster-whisper`
2. **Groq Whisper** — free tier: set `GROQ_API_KEY`
3. **OpenAI Whisper** — paid: set `VOICE_TOOLS_OPENAI_KEY`
4. **Mistral Voxtral** — set `MISTRAL_API_KEY`

Config:
```yaml
stt:
  enabled: true
  provider: local        # local, groq, openai, mistral
  local:
    model: base          # tiny, base, small, medium, large-v3
```

### TTS (Text → Voice)

| Provider | Env var | Free? |
|----------|---------|-------|
| Edge TTS | None | Yes (default) |
| ElevenLabs | `ELEVENLABS_API_KEY` | Free tier |
| OpenAI | `VOICE_TOOLS_OPENAI_KEY` | Paid |
| MiniMax | `MINIMAX_API_KEY` | Paid |
| Mistral (Voxtral) | `MISTRAL_API_KEY` | Paid |
| NeuTTS (local) | None (`pip install neutts[all]` + `espeak-ng`) | Free |

Voice commands: `/voice on` (voice-to-voice), `/voice tts` (always voice), `/voice off`.

---

## Spawning Additional Hermes Instances

Run additional Hermes processes as fully independent subprocesses — separate sessions, tools, and environments.

### When to Use This vs delegate_task

| | `delegate_task` | Spawning `hermes` process |
|-|-----------------|--------------------------|
| Isolation | Separate conversation, shared process | Fully independent process |
| Duration | Minutes (bounded by parent loop) | Hours/days |
| Tool access | Subset of parent's tools | Full tool access |
| Interactive | No | Yes (PTY mode) |
| Use case | Quick parallel subtasks | Long autonomous missions |

### One-Shot Mode

```
terminal(command="hermes chat -q 'Research GRPO papers and write summary to ~/research/grpo.md'", timeout=300)

# Background for long tasks:
terminal(command="hermes chat -q 'Set up CI/CD for ~/myapp'", background=true)
```

### Interactive PTY Mode (via tmux)

Hermes uses prompt_toolkit, which requires a real terminal. Use tmux for interactive spawning:

```
# Start
terminal(command="tmux new-session -d -s agent1 -x 120 -y 40 'hermes'", timeout=10)

# Wait for startup, then send a message
terminal(command="sleep 8 && tmux send-keys -t agent1 'Build a FastAPI auth service' Enter", timeout=15)

# Read output
terminal(command="sleep 20 && tmux capture-pane -t agent1 -p", timeout=5)

# Send follow-up
terminal(command="tmux send-keys -t agent1 'Add rate limiting middleware' Enter", timeout=5)

# Exit
terminal(command="tmux send-keys -t agent1 '/exit' Enter && sleep 2 && tmux kill-session -t agent1", timeout=10)
```

### Multi-Agent Coordination

```
# Agent A: backend
terminal(command="tmux new-session -d -s backend -x 120 -y 40 'hermes -w'", timeout=10)
terminal(command="sleep 8 && tmux send-keys -t backend 'Build REST API for user management' Enter", timeout=15)

# Agent B: frontend
terminal(command="tmux new-session -d -s frontend -x 120 -y 40 'hermes -w'", timeout=10)
terminal(command="sleep 8 && tmux send-keys -t frontend 'Build React dashboard for user management' Enter", timeout=15)

# Check progress, relay context between them
terminal(command="tmux capture-pane -t backend -p | tail -30", timeout=5)
terminal(command="tmux send-keys -t frontend 'Here is the API schema from the backend agent: ...' Enter", timeout=5)
```

### Session Resume

```
# Resume most recent session
terminal(command="tmux new-session -d -s resumed 'hermes --continue'", timeout=10)

# Resume specific session
terminal(command="tmux new-session -d -s resumed 'hermes --resume 20260225_143052_a1b2c3'", timeout=10)
```

### Tips

- **Prefer `delegate_task` for quick subtasks** — less overhead than spawning a full process
- **Use `-w` (worktree mode)** when spawning agents that edit code — prevents git conflicts
- **Set timeouts** for one-shot mode — complex tasks can take 5-10 minutes
- **Use `hermes chat -q` for fire-and-forget** — no PTY needed
- **Use tmux for interactive sessions** — raw PTY mode has `\r` vs `\n` issues with prompt_toolkit
- **For scheduled tasks**, use the `cronjob` tool instead of spawning — handles delivery and retry

---

## Troubleshooting

### Voice not working
1. Check `stt.enabled: true` in config.yaml
2. Verify provider: `pip install faster-whisper` or set API key
3. In gateway: `/restart`. In CLI: exit and relaunch.

### Tool not available
1. `hermes tools` — check if toolset is enabled for your platform
2. Some tools need env vars (check `.env`)
3. `/reset` after enabling tools

### Model/provider issues
1. `hermes doctor` — check config and dependencies
2. `hermes auth status <provider>` — check if auth is valid
3. `hermes auth add <provider>` — re-authenticate if needed
4. Check `.env` has the right API key
5. **Copilot 403**: `gh auth login` tokens do NOT work for Copilot API. You must use the Copilot-specific OAuth device code flow via `hermes model` → GitHub Copilot.
6. **Context window lower than model marketing page** — Provider route matters. `gpt-5.5` is 1.05M on the direct OpenAI API, but `provider: openai-codex` routes through ChatGPT Codex OAuth (`https://chatgpt.com/backend-api/codex`) and Codex currently enforces ~272K for the same slug. Check the effective route with `hermes config` and the resolved limit with `get_model_context_length(..., provider='openai-codex')`. Do not override `model.context_length` above the provider-enforced limit unless you are changing providers.
7. **Auth exhaustion silently reduces context window** — When primary provider auth expires or is exhausted, Hermes falls back to the next configured provider. This can drop you from 1M context (direct API gpt-5.5/grok/deepseek/gemini paths) to 256K (kimi-k2.6) or lower with no warning. Check with `hermes auth status <provider>` and `hermes config` to see the active model.
7. **`hermes --version` shows old version after `git pull`** — A source-only update (`git pull --ff-only`) updates files on disk but does not reinstall the Python package in the venv. Run `pip install -e .` from the source checkout, or use the full `hermes update` path (which may restart services).

### Changes not taking effect
- **Tools/skills:** `/reset` starts a new session with updated toolset
- **Config changes:** In gateway: `/restart`. In CLI: exit and relaunch.
- **Code changes:** Restart the CLI or gateway process

### Skills not showing
1. `hermes skills list` — verify installed
2. `hermes skills config` — check platform enablement
3. Load explicitly: `/skill name` or `hermes -s name`

### Gateway issues
Check logs first:
```bash
grep -i "failed to send\|error" ~/.hermes/logs/gateway.log | tail -20
```

Common gateway problems:
- **Gateway dies on SSH logout**: Enable linger: `sudo loginctl enable-linger $USER`
- **Gateway dies on WSL2 close**: WSL2 requires `systemd=true` in `/etc/wsl.conf` for systemd services to work. Without it, gateway falls back to `nohup` (dies when session closes).
- **Gateway crash loop**: Reset the failed state: `systemctl --user reset-failed hermes-gateway`

### Platform-specific issues
- **Discord bot silent**: Must enable **Message Content Intent** in Bot → Privileged Gateway Intents.
- **Slack bot only works in DMs**: Must subscribe to `message.channels` event. Without it, the bot ignores public channels.
- **Windows HTTP 400 "No models provided"**: Config file encoding issue (BOM). Ensure `config.yaml` is saved as UTF-8 without BOM.

### Auxiliary models not working
If `auxiliary` tasks (vision, compression, session_search) fail silently, the `auto` provider can't find a backend. Either set `OPENROUTER_API_KEY` or `GOOGLE_API_KEY`, or explicitly configure each auxiliary task's provider:
```bash
hermes config set auxiliary.vision.provider <your_provider>
hermes config set auxiliary.vision.model <model_name>
```

---

## Where to Find Things

| Looking for... | Location |
|----------------|----------|
| Config options | `hermes config edit` or [Configuration docs](https://hermes-agent.nousresearch.com/docs/user-guide/configuration) |
| Available tools | `hermes tools list` or [Tools reference](https://hermes-agent.nousresearch.com/docs/reference/tools-reference) |
| Slash commands | `/help` in session or [Slash commands reference](https://hermes-agent.nousresearch.com/docs/reference/slash-commands) |
| Skills catalog | `hermes skills browse` or [Skills catalog](https://hermes-agent.nousresearch.com/docs/reference/skills-catalog) |
| Provider setup | `hermes model` or [Providers guide](https://hermes-agent.nousresearch.com/docs/integrations/providers) |
| Platform setup | `hermes gateway setup` or [Messaging docs](https://hermes-agent.nousresearch.com/docs/user-guide/messaging/) |
| MCP servers | `hermes mcp list` or [MCP guide](https://hermes-agent.nousresearch.com/docs/user-guide/features/mcp) |
| Profiles | `hermes profile list` or [Profiles docs](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) |
| Cron jobs | `hermes cron list` or [Cron docs](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron) |
| Memory | `hermes memory status` or [Memory docs](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory) |
| Env variables | `hermes config env-path` or [Env vars reference](https://hermes-agent.nousresearch.com/docs/reference/environment-variables) |
| CLI commands | `hermes --help` or [CLI reference](https://hermes-agent.nousresearch.com/docs/reference/cli-commands) |
| 1M+ context models | `references/v014-1m-context-models.md` in this skill |
| Gateway logs | `~/.hermes/logs/gateway.log` |
| Session files | `~/.hermes/sessions/` or `hermes sessions browse` |
| Source code | `~/.hermes/hermes-agent/` |

---

## Contributor Quick Reference

For occasional contributors and PR authors. Full developer docs: https://hermes-agent.nousresearch.com/docs/developer-guide/

### Project Layout

```
hermes-agent/
├── run_agent.py          # AIAgent — core conversation loop
├── model_tools.py        # Tool discovery and dispatch
├── toolsets.py           # Toolset definitions
├── cli.py                # Interactive CLI (HermesCLI)
├── hermes_state.py       # SQLite session store
├── agent/                # Prompt builder, context compression, memory, model routing, credential pooling, skill dispatch
├── hermes_cli/           # CLI subcommands, config, setup, commands
│   ├── commands.py       # Slash command registry (CommandDef)
│   ├── config.py         # DEFAULT_CONFIG, env var definitions
│   └── main.py           # CLI entry point and argparse
├── tools/                # One file per tool
│   └── registry.py       # Central tool registry
├── gateway/              # Messaging gateway
│   └── platforms/        # Platform adapters (telegram, discord, etc.)
├── cron/                 # Job scheduler
├── tests/                # ~3000 pytest tests
└── website/              # Docusaurus docs site
```

Config: `~/.hermes/config.yaml` (settings), `~/.hermes/.env` (API keys).

### Adding a Tool (3 files)

**1. Create `tools/your_tool.py`:**
```python
import json, os
from tools.registry import registry

def check_requirements() -> bool:
    return bool(os.getenv("EXAMPLE_API_KEY"))

def example_tool(param: str, task_id: str = None) -> str:
    return json.dumps({"success": True, "data": "..."})

registry.register(
    name="example_tool",
    toolset="example",
    schema={"name": "example_tool", "description": "...", "parameters": {...}},
    handler=lambda args, **kw: example_tool(
        param=args.get("param", ""), task_id=kw.get("task_id")),
    check_fn=check_requirements,
    requires_env=["EXAMPLE_API_KEY"],
)
```

**2. Add to `toolsets.py`** → `_HERMES_CORE_TOOLS` list.

Auto-discovery: any `tools/*.py` file with a top-level `registry.register()` call is imported automatically — no manual list needed.

All handlers must return JSON strings. Use `get_hermes_home()` for paths, never hardcode `~/.hermes`.

### Adding a Slash Command

1. Add `CommandDef` to `COMMAND_REGISTRY` in `hermes_cli/commands.py`
2. Add handler in `cli.py` → `process_command()`
3. (Optional) Add gateway handler in `gateway/run.py`

All consumers (help text, autocomplete, Telegram menu, Slack mapping) derive from the central registry automatically.

### Agent Loop (High Level)

```
run_conversation():
  1. Build system prompt
  2. Loop while iterations < max:
     a. Call LLM (OpenAI-format messages + tool schemas)
     b. If tool_calls → dispatch each via handle_function_call() → append results → continue
     c. If text response → return
  3. Context compression triggers automatically near token limit
```

### Testing

```bash
python -m pytest tests/ -o 'addopts=' -q   # Full suite
python -m pytest tests/tools/ -q            # Specific area
```

- Tests auto-redirect `HERMES_HOME` to temp dirs — never touch real `~/.hermes/`
- Run full suite before pushing any change
- Use `-o 'addopts='` to clear any baked-in pytest flags

### Commit Conventions

```
type: concise subject line

Optional body.
```

Types: `fix:`, `feat:`, `refactor:`, `docs:`, `chore:`

### Key Rules

- **Never break prompt caching** — don't change context, tools, or system prompt mid-conversation
- **Message role alternation** — never two assistant or two user messages in a row
- Use `get_hermes_home()` from `hermes_constants` for all paths (profile-safe)
- Config values go in `config.yaml`, secrets go in `.env`
- New tools need a `check_fn` so they only appear when requirements are met
