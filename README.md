# AI for the People Starter Kit

A public, practical path from **day one** to **AI operator, developer, entrepreneur, and professional**.

This repo is the hands-on companion to the AI for the People website/book. It is built for people who do not want a magic prompt pack. It teaches the loop:

1. understand the problem;
2. give the AI safe context;
3. create a small artifact;
4. review it with owner gates;
5. improve the system;
6. repeat until you can build, ship, and work professionally without handing over your keys.

## What I would want as a new user

I would want **one obvious starting repo** with optional advanced paths — not five repos and a maze.

So the public architecture is:

- **Website / book repo**: the public site, free book, PDFs, and resource pages.
- **This starter-kit repo**: the practical workspace, templates, example projects, and optional Hermes skill pack.

That split keeps the website clean and lets this repo become the workbook/toolbox people actually clone.

## Start here

### If you are brand new and do not want Terminal yet

1. Open [the 20-minute starter workflow](resources/20-minute-ai-starter-workflow.md).
2. Open ChatGPT, Claude, Gemini, or any similar AI chat.
3. Copy the exact prompt from that file.
4. Use the safe example task: **turn a messy weekly-planning note into a checklist**.
5. Save the output in your notes as `my-first-ai-checklist.md`.
6. Mark it `PASS`, `HOLD`, or `FIX` using [owner gates](templates/owner-gates.md).
7. Copy one thing you learned into [your context card](templates/context-card.md).

No Terminal path: click **Code → Download ZIP** on GitHub, unzip it, then open the Markdown files in `resources/`, `docs/`, `tracks/`, and `templates/`. You can still use the book, workbook, prompts, and owner gates without installing anything.

If you are on your phone, use GitHub’s file viewer and open these three first:

- [`resources/20-minute-ai-starter-workflow.md`](resources/20-minute-ai-starter-workflow.md)
- [`templates/owner-gates.md`](templates/owner-gates.md)
- [`resources/ai-for-the-people-full-book.md`](resources/ai-for-the-people-full-book.md)

Ignore `skills/hermes/` until you already understand the manual workflow and want optional local coordinator procedures.

### If you cloned this repo

Prerequisites: Git, a Bash-compatible shell, and `python3`. Windows users should use WSL or Git Bash.

```bash
git clone https://github.com/DylanWichmannAI/ai-for-the-people-starter-kit.git
cd ai-for-the-people-starter-kit
scripts/verify.sh
scripts/new-project.sh my-first-ai-system
```

By default, `new-project.sh` creates:

```text
$HOME/ai-for-the-people-workspace/<project-slug>
```

You can choose a workspace:

```bash
scripts/new-project.sh my-first-ai-system /path/to/workspace
```

Then follow [developer foundations](tracks/02-developer/01-local-project.md) and [agent review loops](tracks/03-agent-systems/01-builder-reviewer-loop.md).

### If you already run Hermes

1. Browse [the optional Hermes skills](skills/hermes/) or the machine-readable [skill manifest](skills/hermes/manifest.json).
2. Pick one category first. Start with `foundation/`, `software-development/systems-thinking-default`, `software-development/team-review`, or `software-development/requesting-code-review` before installing broad tool integrations.
3. Dry-run the installer: `scripts/install-hermes-skills.sh --dry-run`.
4. Install only if you want the categorized public skill library copied into your own local Hermes profile.

The public Hermes pack currently contains 118 skills. It is optional and does not install private setup, credentials, crons, provider config, gateway config, or account connections.

Hermes is not required for day one.

## What this repo includes

- `docs/` — the plain-English map, glossary, safety boundaries, tool map, and learning path.
- `tracks/` — day-one, operator, developer, agent-systems, entrepreneur/professional, and capstone tracks.
- `templates/` — copyable context cards, project specs, owner gates, offer pages, weekly update loops, and delivery checklists.
- `examples/` — small practice projects that grow from manual AI use into code and review loops.
- `skills/hermes/` — optional public Hermes skills. No private setup. No credentials. No gateway setup.
- `scripts/` — local helpers for verification, project creation, and optional skill installation.
- `resources/` — public AI for the People downloads copied from the website package when available.

## Safety promise

This repo does **not** ask for or store:

- passwords;
- API keys;
- 2FA codes;
- recovery codes;
- browser cookies;
- customer data;
- private medical/legal/financial files requiring professional advice.

AI drafts. The owner approves risky action.

## Optional Hermes support

Hermes is optional. You can learn the whole method with ChatGPT, Claude, Gemini, VS Code, GitHub, and your own notes.

Hermes becomes useful later when you want a local coordinator that remembers procedures, loads skills, runs tools, and helps verify work. This repo includes public skills for that later stage, but it does not install any private setup.

## License

- Code and scripts: MIT License — see [`LICENSE-CODE-MIT`](LICENSE-CODE-MIT).
- Written curriculum, templates, examples, worksheets, and resources: CC BY 4.0 — see [`LICENSE-CONTENT-CC-BY-4.0`](LICENSE-CONTENT-CC-BY-4.0).

Reuse, adapt, and teach from it. Attribute **AI for the People / DWAI** when reusing substantial parts.

## Done condition

You are not "done" when you read the repo. You are done when you can show artifacts:

- a safe personal context card;
- a weekly self-update loop;
- a small project spec;
- one working code or no-code system;
- one owner-gated review checklist;
- one portfolio/case-study page;
- one simple professional offer or operating workflow you can explain without hype.


## Navigation rule

- `resources/` mirrors the public website/book downloads.
- `tracks/` is the cloneable workbook path.
- `templates/` are the files you copy into your own work.
- `examples/` show what a small finished artifact can look like.
