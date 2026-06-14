# Optional Hermes Skills

These are optional public Hermes skills for people who want to move beyond the beginner AI-chat workflow into reusable local operating procedures.

Hermes is **not required** for day one. Start with the book, workbook, prompts, and owner gates first. Install skills later only if you already use Hermes or intentionally want a local coordinator that can load procedures.

## What is included

This library now contains **118 public skills**:

- 115 generalized skills adapted from the active local Hermes skill library.
- 3 beginner starter-kit skills created specifically for this public repo.
- 651 sanitized support files under `references/`, `templates/`, `scripts/`, or `assets/` where the source skill had public-useful material.

The skills are categorized so you can install the whole public pack or browse only the area you need.

## Category index

- `foundation/` — 3 beginner public starter skills.
- `software-development/` — 31 systems, review, debugging, planning, containment, and delivery skills.
- `creative/` — 20 design, diagram, media, and creative-generation skills.
- `github/` — 9 repo, PR, issue, review, and governance skills.
- `productivity/` — 9 docs, PDFs, project tools, maps, Notion/Linear/Airtable style workflows.
- `autonomous-ai-agents/` — 7 Claude Code, Codex, Goose, Jules, OpenCode, Hermes, and agent-lane skills.
- `apple/` — 5 macOS/iMessage/Notes/Reminders/FindMy skills.
- `media/` — 5 YouTube/GIF/audio/Spotify style skills.
- `research/` — 5 arXiv, blogwatcher, LLM wiki, Polymarket, paper-writing skills.
- `mlops/` and subfolders — model serving, training, eval, research, inference, and model-tool skills.
- `agent-profiles/` — generalized specialist-agent profile design skills.
- `devops/`, `mcp/`, `note-taking/`, `smart-home/`, `social-media/`, `data-science/`, `email/` — focused optional integrations.

Full machine-readable index: [`manifest.json`](manifest.json).

## Safety boundary

These public skills do **not** include private memory, auth files, API keys, browser cookies, customer data, local profile configs, crons, gateway configs, or credentials.

Some skills are marked:

- `direct-public-sanitized` — generic tool/workflow skill with public-safe wording.
- `generalized-from-private-workflow` — distilled from a private operating pattern and rewritten for a new user's own setup.
- `starter-kit-original` — beginner skill written directly for this public repo.

Before using any skill: read it, replace example paths/tools/channels with your own, and keep owner approval gates for money, accounts, public posting, messages, deletes, deploys, customer/private data, code changes, credentials, and regulated claims.

## Install dry-run

From the repo root:

```bash
scripts/install-hermes-skills.sh --dry-run
```

## Install

```bash
scripts/install-hermes-skills.sh
```

The installer copies the categorized public library into:

```text
${HERMES_HOME:-$HOME/.hermes}/skills/dwai/
```

It preserves categories, for example:

```text
$HOME/.hermes/skills/dwai/software-development/systems-thinking-default/SKILL.md
$HOME/.hermes/skills/dwai/software-development/team-review/SKILL.md
$HOME/.hermes/skills/dwai/github/github-pr-workflow/SKILL.md
```

It does **not** edit config, restart Hermes, add credentials, create crons, change providers, or connect accounts.

## Browse without installing

Open `manifest.json`, pick a category, then read the matching `SKILL.md` file. You can copy a single skill folder into your own Hermes profile manually if you do not want the full pack.
