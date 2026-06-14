---
name: odysseus-local-workbench
description: 'Use when the user''s request is a good fit for Odysseus: local Kimi/Moonshot
  chat, prompt/model comparison, research drafts, documents, or agent dry-run plans.
  Generate a paste-ready Odysseus prompt for user and keep real execution routed through
  coordinator, Claude Code, Codex, or Goose.'
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Odysseus Local Workbench

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# Odysseus Local Workbench

## Purpose

Odysseus is the user's local-only Kimi/Moonshot workbench. It is an extra brain in the room, not the system captain and not a production executor.

Use this skill whenever a user request could benefit from Odysseus as a thinking/drafting/comparison lane, or when user asks how to use Odysseus.

## Current setup facts

- App URL on the local machine: `http://127.0.0.1:7860/login`
- Access boundary: loopback/local-only unless a separate security plan approves more.
- Username: `user`
- Local Desktop credential file: `/path/to/your/workspace
- Source credential file if needed: `/path/to/your/workspace
- Never quote or send the password in chat. If user needs it accessible, place a local-only `0600` copy on the Desktop and report only the path.
- First provider backend: Kimi/Moonshot endpoint `kimi001`.

## Route to Odysseus when

Send user a paste-ready Odysseus prompt when the request is about:

1. Brainstorming or shaping a messy idea.
2. Prompt testing, model comparison, or Kimi-specific exploration.
3. Research drafts, source synthesis, or visual report drafting.
4. Document drafting/editing, offers, scripts, plans, proposals, or briefs.
5. Agent dry-runs that should output a plan/checklist/report before any real execution.
6. Getting a second opinion before coordinator routes work to Claude Code, Codex, Goose, or agent gateway.

## Do not route to Odysseus for

Do **not** ask Odysseus to perform or authorize:

- agent gateway/Hermes runtime integration.
- Telegram/Discord routing.
- Cloudflare/tunnel/public/LAN exposure.
- Cron/LaunchAgent automation.
- Canonical memory or source-of-truth ops state.
- Shell/file/email/calendar/MCP/webhook/task automation.
- Provider/account/DNS/payment/social/email mutation.
- Secret reading, secret movement, or credential printing.

If the request needs real execution, Odysseus may produce a dry-run plan only. Execution returns to coordinator → Claude Code / Codex / Goose.

## coordinator output contract

When routing user to Odysseus, respond with:

1. **Why Odysseus fits** — one short sentence.
2. **Open path** — `http://127.0.0.1:7860/login` if needed.
3. **Paste-ready prompt** — exact prompt in a code block.
4. **Return instruction** — tell user to paste Odysseus' answer back to coordinator for routing/verification.
5. **Red line** — remind user not to let Odysseus execute system changes for this task.

Keep it short. user wants usable prompts, not theory.

## Generic Odysseus handoff prompt

```text
You are Odysseus running as the user's local Kimi-backed workbench.
You are not the executor and you must not ask for secrets or system access.
Your job is to think, compare, draft, and produce a handoff back to coordinator.

Task:
[PASTE TASK HERE]

Output exactly:
1. Clean goal in one sentence
2. Useful context or assumptions
3. Best answer / draft / analysis
4. Risks or blind spots
5. What should coordinator route to Claude Code, Codex, Goose, agent gateway, or keep manual
6. Exact next action user should take
```

## Work triage prompt

```text
You are Odysseus, the user's local Kimi-backed workbench.
Do not execute anything. Do not ask for secrets.

Help me triage these work requests for today:
[PASTE REQUESTS]

Output:
- Urgent and important
- Revenue/proof-building
- Waiting/blocked
- Can delegate
- One next action per item
- What should go back to coordinator for execution routing
```

## AI OS / repo idea prompt

```text
You are Odysseus, the user's local Kimi-backed workbench.
Assume coordinator is the gatekeeper, Claude Code builds, Codex reviews/tests, Goose handles local ops, and agent gateway is the user-facing gateway.
Do not execute system changes.

Evaluate this idea/repo for the user's AI OS:
[PASTE IDEA OR REPO NOTES]

Tell me:
1. Why this is useful
2. Where it fits in the user's stack
3. What could break
4. Safest implementation route
5. Exact handoff prompt for coordinator
```

## Document drafting prompt

```text
You are Odysseus, the user's local Kimi-backed writing workbench.
Do not execute anything.

Draft or improve this document in the user's voice:
[PASTE RAW MATERIAL]

Output:
1. Clean version
2. Shorter version
3. Strongest hook or opening
4. Claims that need verification
5. What coordinator should route next, if anything
```
