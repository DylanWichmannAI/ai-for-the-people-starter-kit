---
name: codex
description: Delegate coding tasks to OpenAI Codex CLI agent. Use for building features,
  refactoring, PR reviews, and batch issue fixing. Requires the codex CLI and a git
  repository.
category: autonomous-ai-agents
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Codex

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# Codex CLI

Delegate coding tasks to [Codex](https://github.com/openai/codex) via the Hermes terminal. Codex is OpenAI's autonomous coding agent CLI.

## user routing note

For the user's stack, Codex/GPT-5.5 is not only a reviewer. Use it as the primary fixer/builder when Claude/Opus is slow, circular, or missing bugs, including on Claude/Opus-started projects. Point Codex at the exact project path and give it a bounded prompt with allowed files, red lines, validation commands, and required output format.

the user's default Codex workflow is **plan first, execute second**: start a fresh Codex chat in plan mode with the Superpowers plan-mode plugin, have Codex inspect and propose the plan only, bring that plan back to coordinator for a binary approval verdict.

Important Codex UI constraint: Codex does **not** offer Claude-Code-style "approved, but add these changes" at the approval gate. user typically has only two useful paths: approve the visible plan as written, or go back for a revised plan. Therefore coordinator verdicts must be binary:

- **APPROVE AS WRITTEN** — the plan is safe enough exactly as displayed; minor/likely errors can be fixed after Codex builds.
- **REVISE BEFORE APPROVAL** — material safety/scope/validation changes are required before user clicks approve.
- **STOP** — the plan crosses a red line.

Do not tell user to approve while also adding extra constraints unless Codex still provides an actual chat input before execution. If the plan is acceptable with only post-execution cleanup needed, tell user to approve it, then coordinator verifies/fixes afterward. coordinator must also state whether the prompt belongs in a new chat or continuing chat.

Default split:

- Codex: primary path for bounded code/script/config fixes, repo cleanup, diff review, implementation, post-fix review, and Claude/Opus-started projects that are looping.
- Claude Code: fallback/limited-use for Claude-owned terminal continuity and Anthropic/legacy agent-specific work.
- coordinator/Hermes: scope, safety gates, deterministic checks, prompt creation, and direct Codex review execution.
- LLM Council or multi-model tools: deferred during blocker clearing; revisit later for creator-link/repo research and redacted strategic deliberation only.

user operating preference learned 2026-04-25: do not make user manually courier every Codex review prompt when coordinator has terminal access. coordinator should run Codex read-only reviews directly by default. For mutation/build prompts in secret-bearing or high-risk repos, keep one writer at a time; run mutation Codex directly only when user explicitly asks (for example, “coordinator, run Codex mutation prompt 57”) or when no other Codex/Claude writer is active and the scope is bounded.

## Current Codex app/project workflow — researched 2026-04-27

Use Codex as a **project-scoped agent workspace**, not just a CLI. Current OpenAI docs emphasize:

- **Projects are folder roots.** Add one Codex app project per isolated codebase/product/workstream. If one repo contains multiple apps/packages, split them into separate Codex app projects so the sandbox contains only the relevant files.
- **GPT-5.5 is the default choice when available** for complex implementation, refactors, debugging, testing, validation, computer use, and research workflows. Switch with `codex --model gpt-5.5`, `/model`, or the Codex app model selector. If unavailable, stay on GPT-5.4 during rollout.
- **Plan first for difficult tasks.** Use Plan mode (`/plan` or Shift+Tab) for ambiguous/multi-step work, then continue the same thread for execution after coordinator approves the plan.
- **Automations are project-scoped.** For project automations the Codex app must be running and the selected project must exist on disk. Automations can run standalone fresh tasks or thread wake-ups. Skills define method; automations define schedule.
- **Prefer worktrees for background/multi-agent work in Git repos.** Local mode edits the foreground checkout; Worktree isolates changes. Codex-managed worktrees live under `$CODEX_HOME/worktrees`; default cleanup keeps recent worktrees, but pinned/in-progress/permanent worktrees are preserved and can consume disk.
- **Use thread automations when context must persist.** Use standalone/project automations when each run should be independent or run across projects.
- **Test automation prompts manually before scheduling.** Review first outputs and tune cadence/scope before trusting recurring unattended runs.
- **Keep sandbox tight.** For unattended automations, prefer read-only or workspace-write with explicit command/rule allowlists. Full access background automations are elevated risk.
- **Use Codex app browser/computer-use narrowly.** Browser use can verify local dev servers and file-backed pages; it does not use the user's normal signed-in browser profile. Computer use can affect system/app state, so keep tasks small and permission prompts reviewed.
- **Use AGENTS.md for durable repo rules and skills for repeatable workflows.** Do not paste durable rules into every prompt.
- **Use /review and diff panel before accepting changes.** Ask Codex to test/lint/review its own diff; use coordinator post-build review for high-risk user diffs.

user project provisioning rule: when coordinator declares a lane a new project, coordinator creates an importable local folder first. Minimum seed: `00-README.md`, `GOAL.md`, `CONTEXT.md`, `ARCHITECTURE.md`, `TASKS.md`, `PROMPTS.md`, `AGENTS.md`, `AUTOMATIONS.md`, `REPORTS/`. For high-value Codex app projects, use the enhanced project-as-agent pack: `CODEX_PROJECT.md` (where/how to import), `DATA_SOURCES.md` (green/yellow/red inputs), `VALIDATION.md`, `REVIEW.md`, `PLANS.md`, `CODEX_RESEARCH_NOTES.md`, `.codex/config.toml` (conservative trusted-project defaults), `.agents/skills/<lane>/SKILL.md` (repo-scoped repeatable workflow), `templates/coordinator_REVIEW_REQUEST.md`, `.gitignore`, and initialize a local git repo with an initial commit but no remote unless user asks. user imports that folder into Codex as the dedicated project/agent. Only then attach project automations.

For user setup-pack handoffs where Codex must perform local Mac work (credential setup, MCP/Hermes profile wiring, local CLI orchestration), make the pack explicitly **local-only**: place the folder under an absolute local path such as `/path/to/your/workspace>`, zip that folder for import/backup, include the initialized `.git` repo in the zip, and state “run locally, not remote/cloud sandbox” in `00-README.md`, `CODEX_PROJECT.md`, `AGENTS.md`, and the paste prompt. Before approving Codex’s plan, verify it uses the same canonical project root everywhere. If macOS/Codex creates a duplicate import folder like `<pack-name> 2`, require Codex to revise the plan to either use the canonical folder or consistently switch every allowed path and scan-script path to the duplicate; never approve mixed paths. For secret/credential packs, include a local secret-shape scan script with all required imports and run it before zipping; keep scans limited to generated docs/scripts/reports, never `.env`, auth, session, browser, or credential stores.

Latest local state checked 2026-05-30: local Codex CLI `/opt/homebrew/bin/codex` is `codex-cli 0.135.0` via npm, with Homebrew Node `v26.0.0`. If Codex/Node aborts with `Library not loaded: /opt/homebrew/opt/llhttp/lib/libllhttp.9.x.dylib`, root cause is usually a Homebrew Node bottle linked against an older `llhttp` keg while `/opt/homebrew/opt/llhttp` points at a newer keg. Safe repair pattern: reproduce with `codex --help` and `node --version`, confirm with `otool -L $(command -v node) | grep llhttp` plus `brew linkage --test node`, then run the smallest scoped repair (`HOMEBREW_NO_AUTO_UPDATE=1 brew upgrade node` or reinstall node), turn off accidental Homebrew developer mode if `brew linkage` enabled it (`brew developer off`), and verify `codex --version`, `codex doctor`, and a read-only/ephemeral `codex exec` smoke. Do not use manual dylib symlink hacks unless the clean Homebrew repair is impossible.

Reference: `references/user.md` captures the local-only Codex setup-pack pattern, duplicate `... 2` folder pitfall, secret-scan script pitfall, Infisical fake-secret gate, and disk gate.

Reference: `references/user.md` captures the lightweight Desktop/Downloads handoff-folder pattern: create a small prompt/reference folder for user to find or import, but clearly distinguish it from the real repo root where Codex must edit. Use this when user asks to save a folder to Desktop/Downloads and paste the prompt.

Reference: `references/financial-provider-codex-handoff.md` captures the safe Codex handoff pattern for Stripe/payment/provider setup: create the local prompt pack and public-field workflow, but keep bank, login, payout, KYC, private dashboard, developer credential, webhook, and provider-setting mutations owner-gated.

Recent updates that affect the user's workflow:

- **2026-04-24 / CLI 0.125.0:** `codex exec --json` reports reasoning-token usage; app-server plugin management supports remote plugins/marketplace upgrades; permission profiles round-trip more reliably; app-server transport/session/environment APIs improved; WebSocket reliability improved.
- **2026-04-23 / GPT-5.5 + Codex app:** GPT-5.5 became available/recommended in Codex; browser use in the Codex app can operate local dev/file-backed pages; automatic approval reviews can route eligible approval prompts through a reviewer agent.
- **2026-04-23 / CLI 0.124.0:** quick reasoning controls; multi-environment app-server targeting; stable hooks configurable in `config.toml`/`requirements.toml`; Amazon Bedrock provider; Fast service tier defaults for eligible plans.
- **2026-04-20 / CLI 0.122.0:** Plan Mode can start implementation in a fresh context after showing context usage; deny-read glob policies and isolated `codex exec` runs were added; tool discovery and image generation defaulted on.

## Codex workspace agents / custom agents — practical path

OpenAI/Codex docs call these **custom agents** and **subagents**, not “workspace agents.” Use this pattern when user wants Codex Projects to do recurring or parallel lane work.

Where to create agents:

- Global personal agents: `/path/to/your/workspace
- Project-scoped agents: `<PROJECT>/.codex/agents/*.toml`
- Repo-scoped skills: `<PROJECT>/.agents/skills/<skill-name>/SKILL.md`

Prefer **project-scoped agents** for user lanes. They keep behavior tied to one project and avoid polluting every Codex session.

Minimum custom agent TOML fields:

```toml
name = "corpus_mapper"
description = "Read-only agent that maps creator corpus files and reports exact paths/data shape."
sandbox_mode = "read-only"
developer_instructions = """
Stay read-only. Map evidence. Cite files and commands. Do not edit code or live state.
"""
```

Project config pitfall (verified 2026-04-28): do **not** register project agent files in `.codex/config.toml` as string paths under `[agents]`, e.g. `corpus_mapper = ".codex/agents/corpus-mapper.toml"`. Current Codex app rejects that with `invalid configuration: invalid type: string ..., expected struct AgentRoleToml in agents` and can make project chats fail to start. Keep `.codex/agents/*.toml` as standalone agent files, or only use an `[agents]` schema after verifying the installed Codex version's exact `AgentRoleToml` structure.

Safe minimal project config:

```toml
# <PROJECT>/.codex/config.toml
model = "gpt-5.5"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
```

Useful user agent split:

- `lane_keeper` — read-only; rejects drift from active finish line.
- `corpus_mapper` — read-only; maps recovered data, reports, fixtures, schemas.
- `builder` / `researcher_builder` — workspace-write; implements the smallest useful artifact.
- `reviewer` — read-only; checks correctness, safety, tests, and usefulness.

Important worktree trap: Codex app Worktree mode depends on Git-tracked state. Untracked project files may not reliably appear in generated worktrees. If a lane has lots of untracked files, use Local mode first or make a local checkpoint commit before spawning Worktree threads/subagents. No push is required for a local checkpoint.

Use Local mode when untracked files are still being stabilized. Use Worktree mode after the project has a clean tracked checkpoint and user wants background/parallel work isolated from the foreground checkout.

Paste prompt pattern for spawning subagents:

```text
Use subagents explicitly. Spawn lane_keeper, corpus_mapper, builder, and reviewer.
Goal: <one shippable artifact>.
Constraints: no production mutation, no secrets, no commits/pushes unless approved, no live services.
Wait for all subagents. Return files changed, commands run, tests, report path, and whether the artifact actually serves the user's original outcome.
```

## Prerequisites

- Codex installed: `npm install -g @openai/codex`
- OpenAI API key configured or ChatGPT sign-in available
- **Must run inside a git repository** for most build/edit tasks — Codex may refuse outside one
- Use `pty=true` in terminal calls for interactive/TUI Codex sessions; foreground non-PTY is cleaner for non-interactive `codex exec`

## One-Shot Tasks

```
terminal(command="codex exec 'Add dark mode toggle to settings'", workdir="~/project", pty=true)
```

For scratch work (Codex needs a git repo):
```
terminal(command="cd $(mktemp -d) && git init && codex exec 'Build a snake game in Python'", pty=true)
```

## Background Mode (Long Tasks)

```
# Start in background with PTY
terminal(command="codex exec --full-auto 'Refactor the auth module'", workdir="~/project", background=true, pty=true)
# Returns session_id

# Monitor progress
process(action="poll", session_id="<id>")
process(action="log", session_id="<id>")

# Send input if Codex asks a question
process(action="submit", session_id="<id>", data="yes")

# Kill if needed
process(action="kill", session_id="<id>")
```

## Key Flags

| Flag | Effect |
|------|--------|
| `exec "prompt"` | One-shot execution, exits when done. Put the whole prompt in the quoted argument/stdin; do **not** pass a prompt file path as an extra positional argument unless Codex docs for the installed version explicitly support it. |
| `--skip-git-repo-check` | Allows read-only reviews/planning from outside a git repository; useful for the user's Desktop prompt packs. |
| `--sandbox read-only` | Safe review mode; do not use `--yolo` for plan/security reviews. |
| `-o <file>` / `--output-last-message <file>` | Writes the final Codex message to a file, depending on installed CLI version. Pair with `2> stderr.log` and, when using `--json`, redirect event JSONL separately. |
| `--full-auto` | Sandboxed but auto-approves file changes in workspace |
| `--yolo` | No sandbox, no approvals (fastest, most dangerous) |

## PR Reviews

Clone to a temp directory for safe review:

```
terminal(command="REVIEW=$(mktemp -d) && git clone https://github.com/user/repo.git $REVIEW && cd $REVIEW && gh pr checkout 42 && codex review --base origin/main", pty=true)
```

## Parallel Issue Fixing with Worktrees

```
# Create worktrees
terminal(command="git worktree add -b fix/issue-78 /tmp/issue-78 main", workdir="~/project")
terminal(command="git worktree add -b fix/issue-99 /tmp/issue-99 main", workdir="~/project")

# Launch Codex in each
terminal(command="codex --yolo exec 'Fix issue #78: <description>. Commit when done.'", workdir="/tmp/issue-78", background=true, pty=true)
terminal(command="codex --yolo exec 'Fix issue #99: <description>. Commit when done.'", workdir="/tmp/issue-99", background=true, pty=true)

# Monitor
process(action="list")

# After completion, push and create PRs
terminal(command="cd /tmp/issue-78 && git push -u origin fix/issue-78")
terminal(command="gh pr create --repo user/repo --head fix/issue-78 --title 'fix: ...' --body '...'")

# Cleanup
terminal(command="git worktree remove /tmp/issue-78", workdir="~/project")
```

## Batch PR Reviews

```
# Fetch all PR refs
terminal(command="git fetch origin '+refs/pull/*/head:refs/remotes/origin/pr/*'", workdir="~/project")

# Review multiple PRs in parallel
terminal(command="codex exec 'Review PR #86. git diff origin/main...origin/pr/86'", workdir="~/project", background=true, pty=true)
terminal(command="codex exec 'Review PR #87. git diff origin/main...origin/pr/87'", workdir="~/project", background=true, pty=true)

# Post results
terminal(command="gh pr comment 86 --body '<review>'", workdir="~/project")
```

## Rules

1. **PTY only for interactive Codex** — use `pty=true` for interactive/TUI Codex sessions. For non-interactive `codex exec` in Hermes `terminal()`, foreground non-PTY mode works and gives cleaner captured output.
2. **Git repo normally required** — Codex often refuses to run outside a git directory for build/edit tasks. For read-only plan reviews from the user's Desktop prompt packs, use `--skip-git-repo-check`.
3. **Use `exec` for one-shots** — `codex exec "prompt"` runs and exits cleanly. If the prompt lives in a Markdown file that contains a shell block, run the shell block; do not pass the Markdown file path as an extra `codex exec` positional argument.
4. **Verify flags against installed CLI for automation scripts** — current user local machine Codex CLI accepts `--sandbox read-only`, `--ephemeral`, `--skip-git-repo-check`, `-C/--cd`, `--json`, and `--output-last-message`; it does **not** accept older `--ask-for-approval never` in `codex exec`. If a generated council/review script fails before model work with “unexpected argument,” remove the obsolete flag, rerun once, and record the corrected command rather than preserving the failed attempt as evidence.
5. **Desktop prompt packs need consistent write scope** — if a prompt says "write only under X/" but asks for a result file outside X, Codex may correctly refuse the result path. Either make the result path inside the allowed area or explicitly allow the parent result file.
6. **Expect noisy local skill warnings** — on the user's local machine, Codex may log missing YAML-frontmatter errors for `.agent gateway/skills/*/SKILL.md`; these warnings do not necessarily fail the run.
6. **Use `--sandbox read-only` for reviews** — especially for gateway/cron/secret/repo-security plans.
7. **`--full-auto` for bounded building** — auto-approves changes within the sandbox; pair with an explicit allowed write area and hard stops.
8. **Budget/token risk is real** — Codex full-auto plan/build runs can exceed 100k tokens. Put required output paths, validation commands, and stop conditions in the prompt so it exits instead of iterating.
9. **Timeout recovery pattern** — if a broad `codex exec --full-auto` run times out but appears to have partially completed work, do not blindly rerun the same broad prompt. Inspect changed files/result artifacts, identify the narrow unfinished slice, write a smaller completion prompt with exact allowed files and required output, then rerun Codex on only that slice. This avoids circular rebuilds and preserves useful partial progress.
10. **Background for long tasks** — use `background=true` and monitor with `process` tool
11. **Don't interfere** — monitor with `poll`/`log`, be patient with long-running tasks
12. **Parallel is fine** — run multiple Codex processes at once for batch work, but never give two workers mutation authority over the same repo.
