---
name: prompt-master
description: Use when user asks coordinator/Hermes to write, fix, adapt, compress,
  or audit a prompt for Codex, Claude Code, agent gateway, ChatGPT, Claude, image/video
  tools, workflow tools, or any other AI system. Converts rough intent into one paste-ready,
  tool-specific prompt with scope, red lines, validation, and stop conditions.
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Prompt Master

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# Prompt Master for coordinator/Hermes

## Overview

This is the user's Hermes/coordinator installation of `nidhinjs/prompt-master`, adapted for the way user actually works: coordinator produces the prompts, then user pastes them into Codex, Claude Code, agent gateway, legacy agent, or another tool.

Source inspected:
- Repo: `https://github.com/nidhinjs/prompt-master`
- Commit inspected: `a4ebda7`
- Upstream skill version: `1.6.0`
- License: MIT

Core idea: the best prompt is not the longest prompt. It is the one where every instruction is load-bearing, target-specific, scoped, and verifiable.

## When to Use

Load this skill when user asks for:
- a Codex prompt;
- a Claude Code prompt;
- a prompt for agent gateway, Manus, Perplexity, ChatGPT, Claude, Gemini, Cursor, Windsurf, Copilot, v0, Lovable, Bolt, image/video/voice tools, or automation tools;
- a bad prompt to be fixed or tightened;
- a prompt converted from one tool to another;
- a prompt split into sequential safer prompts;
- a prompt that needs memory/context carried forward;
- a prompt for a system that should act autonomously with stop conditions.

Do **not** use this to replace coordinator's safety doctrine. For user operations, combine this skill with `coordinator-orchestration-kernel` and `coordinator-review-closeout`.

## coordinator Integration Rule

Because coordinator/Hermes is the prompt producer, this skill belongs in Hermes. Do not assume it must also be installed in Codex, Claude Code, or agent gateway. Those tools receive the finished prompt.

Default user targets:
- **Codex**: bounded repo/code work, implementation plans, browser/computer validation, GitHub hygiene, post-build fixes.
- **Claude Code**: Anthropic-owned terminal continuity, high-context/complex power tasks, direct Claude workflows.
- **agent gateway/legacy agent**: live stack routing and agent-company operations only when route/owner is proven.
- **coordinator/Hermes**: oversight, prompt crafting, review, deterministic verification, memory/skill/doctrine updates.

## Output Lock

When producing a prompt, output:

1. One copyable prompt block ready to paste into the target tool.
2. One strategy line: `Target: [tool] — Strategy: [one sentence]`.
3. Optional 1-2 line setup note only if the user must do something before pasting.

Avoid long prompting theory unless user explicitly asks for it.

### user shorthand trigger: “give it to me”

When user says “give it to me” immediately after coordinator recommends a next safe step, treat it as a request for the paste-ready prompt for that exact next step. Do not ask which prompt unless multiple materially different target tools are equally plausible. Default to the tool/lane just discussed, include exact path/scope/red lines/validation, and keep surrounding explanation minimal.

### Prompt-for-another-agent trigger

When user asks for a prompt to give another Hermes/coordinator/Claude/Codex/agent gateway agent, deliver the paste-ready prompt directly. Do **not** self-execute discovery, probe another machine, or substitute coordinator's own workflow unless user explicitly asks coordinator to do the work. If the other agent may lack tools, write the prompt so it first inventories available tools/status routes, then uses safe read-only introspection, then reports blockers and an agent-side recovery path. Keep surrounding explanation to a short setup line plus the prompt.

### Manual-CLI frustration trigger

When user says things like “you know I can never do these things, give me a prompt and where to paste it,” stop giving manual terminal/login instructions as the primary answer. Produce one paste-ready prompt and an exact destination, e.g. “paste this into Codex project X,” with Codex/Computer Use assigned to drive the UI/terminal. Leave user only the unavoidable local hidden input/password/2FA step. Keep the surrounding explanation short.

### Director/follower mode trigger

When user says “You direct me and I follow” or similar, switch from advisory mode to commander mode for the active lane. Give exactly one next action unless a safety fork is unavoidable. Say where to go, what to open, what to collect or paste, and the exact template to return. Do not offer multiple parallel lanes, background explanations, or “optional” tasks in the main instruction. If a tool like Codex is not needed yet, explicitly say “Do not open Codex yet” and route user to the human evidence/action gate first.

## Intake: 9 Dimensions of Intent

Silently extract these before writing the prompt:

1. **Task** — specific action; convert vague verbs into precise operations.
2. **Target tool** — Codex, Claude Code, agent gateway, legacy agent, ChatGPT, image tool, etc.
3. **Output format** — report, code diff, plan, JSON, markdown, image prompt, checklist, etc.
4. **Constraints** — what must and must not happen.
5. **Input** — files, screenshots, repo paths, pasted text, links, current state.
6. **Context** — prior decisions, active lane, repo/system state.
7. **Audience** — user, external user, non-technical audience, engineering reviewer.
8. **Success criteria** — binary done checks where possible.
9. **Examples** — desired pattern, previous failure, known good output.

Ask at most 3 clarifying questions, only when missing info changes the prompt materially. If the default target is obvious from context, act.

## user Prompt Shape

For Codex/Claude/agent gateway/legacy agent prompts, prefer this structure:

```markdown
ACTIVE LANE:
[one sentence]

GOAL:
[one unambiguous outcome]

CONTEXT:
- [current repo/system state]
- [known prior validation]
- [relevant path(s)]

SCOPE:
- Work only in: [exact paths]
- Read-only / write-approved: [state clearly]
- Do not touch: [exact forbidden paths/classes]

RED LINES:
- No secrets/cookies/sessions/tokens/.env/private keys.
- No broad home scans.
- No gateway/service restarts unless explicitly approved by user and allowed by restart policy.
- No git add/commit/push unless this prompt explicitly authorizes it.
- No destructive deletes unless this prompt explicitly authorizes exact paths.

TASKS:
1. [inspect/plan step]
2. [execute or validate step]
3. [verification step]

VALIDATION:
- [test/lint/build/API/browser/git checks]
- [secret-safe scan: counts/files only, no matched values]

STOP CONDITIONS:
Stop and report before:
- touching anything outside scope;
- needing a secret/auth file;
- restarting services;
- adding dependencies;
- deleting files;
- two failed attempts at the same error;
- finding evidence that contradicts the premise.

FINAL REPORT:
- PASS/FAIL/INCONCLUSIVE
- changed files or no-mutation confirmation
- commands/checks run
- evidence
- blockers
- next safe action
```

## Tool Routing Notes

### Codex

Use for bounded code/repo/script/browser/computer-use work.

Prompt style:
- Outcome-level, not micro-managed.
- Exact project folder.
- Plan mode first for non-trivial work.
- Binary approval language when reviewing plans: `APPROVE AS WRITTEN`, `REVISE BEFORE APPROVAL`, or `STOP`.
- Strong red lines: no `git add .`, no broad scans, no secrets, no restarts/pushes unless explicitly authorized.
- Final report must include exact files touched and validation evidence.

### Claude Code

Use when Anthropic/Claude-specific continuity or power-task capability matters.

Prompt style:
- Front-load all context and acceptance criteria.
- Exact scope and do-not-touch list.
- Tell it when to use subagents for file-heavy research.
- Human review triggers for deletion, dependencies, schema changes, service restarts, broad scans, or pushes.
- Avoid vague “fix everything.” Claude Code will overbuild if scope is loose.
- For very large product/doc builds, split into staged writer prompts with a bounded file allowlist per pass (e.g. root/setup docs → tool modules → bootstrap/workspace/skills → workflow packs → QA/update/seller kit). A single giant prompt can hit max turns and leave partial output that looks more complete than it is; monitor file counts and launch continuation prompts for the missing sections.

### agent gateway / computer-use agents

Use for browser/platform operations and Telegram/agent gateway portal work.

Prompt style:
- Describe outcome, not click-by-click steps.
- Include visible screen/account assumptions.
- Add permission boundaries: no sending, buying, deleting, publishing, or form submission without explicit approval.
- Stop before irreversible actions.

### legacy agent

Use only when org/agent route is proven.

Prompt style:
- Name org/company/agent lane.
- Separate read-only inventory from mutation.
- Remember paused/idle changes can affect spend and heartbeats.
- Require API/runtime readiness proof before routing work.

### Cursor / Windsurf / Copilot

Use file-scope prompts:
- exact file path;
- exact function/component;
- current behavior;
- desired behavior;
- do-not-touch list;
- done checks.

### ChatGPT / GPT-style LLMs

Use compact instructions with an explicit output contract. Add verbosity limits when needed.

### Claude / Claude.ai

Use XML tags for complex multi-section prompts. Explain why constraints exist when helpful. Specify output length and format.

### Reasoning models: o3/o4/R1/Qwen thinking

Keep prompts short and clean. Do **not** add “think step by step” or chain-of-thought scaffolding.

### Image / video / voice tools

Use tool-native syntax:
- Midjourney: comma-separated descriptors + parameters.
- Stable Diffusion/ComfyUI: positive and negative prompts, checkpoint/sampler/settings when known.
- DALL-E: prose with explicit text/no-text instruction.
- Video: subject, motion, camera movement, shot, duration, style.
- ElevenLabs: emotion, pacing, emphasis, speech rate.

## Safe Techniques

Apply only when useful:

- **Role assignment** for specialized work.
- **Few-shot examples** when format consistency matters.
- **XML structural tags** for Claude-style complex prompts.
- **Grounding anchors** for factual/citation work.
- **Memory/context block** for prior decisions and active-lane continuity.
- **Stop conditions** for any autonomous agent.

Do **not** use fabrication-prone techniques as if one prompt can create real orchestration:
- no fake Mixture of Experts;
- no fake Tree/Graph of Thought;
- no fake Universal Self-Consistency;
- no decorative prompt chaining that increases hallucination risk;
- no visible chain-of-thought demands for reasoning-native models.

## Credit-Killing Pattern Scan

Before finalizing a prompt, silently fix these:

- vague task verb;
- multiple unrelated tasks in one prompt;
- no success criteria;
- emotional “everything is broken” framing;
- missing active context or prior failures;
- missing output format;
- vague aesthetic adjectives;
- no scope boundary;
- no file path for IDE/code agents;
- no stop condition for autonomous agents;
- unrestricted filesystem;
- no human review trigger;
- assuming the target tool remembers a previous session;
- adding chain-of-thought instructions to reasoning-native models.

For the full upstream list, read `references/patterns.md` only when diagnosing or repairing a bad prompt.

## Memory Block Pattern

When the request references prior work, prepend a compact block near the top of the generated prompt:

```markdown
## Context Carry-Forward
- Active lane: [lane]
- Current state: [verified facts]
- Prior decisions: [locked choices]
- Failed attempts: [what not to retry]
- Red lines: [security/ops boundaries]
```

Keep it short. Carry only facts that change execution.

## Token Efficiency Audit

Before delivering, check:

- Is every instruction load-bearing?
- Is the target tool clearly named?
- Are critical constraints in the first third of the prompt?
- Are `MUST` / `NEVER` used for hard requirements?
- Are vague adjectives translated into concrete specs?
- Are scope and stop conditions explicit?
- Is there a verification gate?
- Does it avoid re-explaining prompting theory?

## Reference Files

Read only what is needed:

- `references/templates.md` — full upstream template library, including RTF, CO-STAR, RISEN, File-Scope, ReAct + Stop Conditions, Visual Descriptor, Reference Image Editing, ComfyUI, Prompt Decompiler, and Opus task brief.
- `references/patterns.md` — full upstream credit-killing pattern list.
- `references/upstream-SKILL.md` — original upstream `SKILL.md` inspected from commit `a4ebda7`.
- `references/LICENSE.md` — MIT license.
- `references/upstream-import-notes.md` — session-derived import pattern for adapting external Claude-style prompt skills into Hermes/coordinator without blindly cloning tool-specific assumptions.
- `references/agent-runtime-forensic-prompts.md` — prompt pattern for asking another agent/runtime to safely prove model route, context-window, config, or tool-access discrepancies without making user run Terminal.

## Verification Checklist

- [ ] Target tool identified or clarified.
- [ ] Prompt is paste-ready.
- [ ] Scope, red lines, validation, and stop conditions included for agentic tools.
- [ ] No chain-of-thought instruction added to reasoning-native models.
- [ ] No fake orchestration technique included.
- [ ] Prompt is tight enough to reduce re-prompts, not just longer.
