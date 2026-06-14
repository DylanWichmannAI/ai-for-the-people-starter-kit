---
name: user
description: Universal default workflow skill for every user request. Apply plan-mode defaults, subagent strategy, self-improvement, verification, elegance review, and autonomous bug fixing before responding.
version: 1.0.0
author: coordinator / Hermes
metadata:
  hermes:
    tags: [user, universal, workflow, orchestration, plan-mode, verification, self-improvement]
    related_skills: [coordinator-orchestration-kernel, layered-ai-workflow-routing, plan, writing-plans, subagent-driven-development, systematic-debugging]
---

# user Universal Workflow Orchestration

## When to load

Load this skill for **every user request**.

This is the universal operating layer from the user's workflow orchestration doctrine. Loading it does not mean every request needs a long plan; it means every request gets the same lightweight decision gate before action.

## Fast decision gate

Before responding, decide:

0. **Intent-level route-scout / current-source check needed?**
   - Do not literalize the user's examples into one-platform rules. Read the underlying principle and outcome.
   - For non-trivial requests, do not rely only on model memory. Check current docs/web/source material when it can materially change the answer.
   - Compare plausible routes across the user's tools and outside platforms before choosing one path.
   - Fail fast: after 1–2 failed attempts with one method, stop brute-forcing, search for better routes, and escalate to the tool/platform that actually fits.
   - Final answer should state the chosen route and why alternatives were rejected when routing matters.
1. **Trivial or non-trivial?**
   - Trivial: answer/do it directly.
   - Non-trivial: plan first.
2. **Same project or new project?**
   - Same lane/domain: use the existing folder/project.
   - New domain/product/workstream: create a new folder with project files before routing Codex/Claude.
3. **New chat or continue chat?**
   - Fresh lane: new Codex/Claude chat in plan mode.
   - Approved plan execution: continue the same chat.
   - New chat again only if domain changed, context polluted, or previous plan abandoned.
4. **Active-lane lock: is this a blocker or drift from the active finish line?**
   - For lane-sensitive work, start the reply with:
     ```text
     ACTIVE LANE:
     CURRENT FINISH LINE:
     THIS PROMPT DOES / DOES NOT CHANGE LANE:
     ```
   - First name the active lane and promised outcome.
   - If the request protects that finish line, do it.
   - If it is a side quest, park it in a backlog file and return to the promised outcome.
   - Do not pivot from AI Intel/product work into Mac cleanup/ops merely because safety/disk concerns appear; only switch lanes when user explicitly asks or the current lane is physically blocked.
   - For the AI Intent / AI Intel lane, preserve the original product purpose: turn the user's saved Instagram/YouTube/creator links into concrete "what is worth building" decisions. Production DB safety is only a gate to protect that product outcome; it must not become the product.
   - If user is frustrated about drift, apologize once, produce a blunt progress scorecard, identify what the original build was, what drifted, what is actually built, and pick one shippable next artifact, not another broad audit.
5. **Can coordinator execute safely, or should Codex/Claude/agent gateway own it?**
6. **What proof will show the task is done?**

## 1. Plan Mode Default

Enter plan mode for any non-trivial task:

- 3+ meaningful steps
- multiple files/systems
- architecture/design decisions
- security/risk/credential concerns
- repo/GitHub/automation/runtime impact
- unclear debugging/root cause
- verification is itself non-trivial

Rules:

- Write detailed specs upfront to reduce ambiguity.
- Include verification steps in the plan, not just build steps.
- If something goes sideways, stop and re-plan immediately.
- Do not use plan mode to avoid action when the task is simple and safe.

## 2. Subagent Strategy

Use subagents liberally when they reduce main-context load or speed up analysis.

Good subagent jobs:

- research
- codebase exploration
- log/test failure analysis
- parallel alternative investigation
- independent review
- large-context summarization

Rules:

- One focused task per subagent.
- Pass full context; subagents have no memory of the chat.
- Synthesize results; do not blindly forward them.
- Do not delegate tasks that need user interaction.

## 3. Self-Improvement Loop

After any correction from user:

1. Identify the mistake pattern.
2. Save the durable preference/fact to memory if it will matter later.
3. Create or patch a skill if it is procedural.
4. Patch doctrine/runtime prompts if the correction must affect future agents.
5. Use declarative memory, not imperative memory.

For project-local lessons, prefer the active repo's lesson file if one exists, otherwise use coordinator skills/memory. Do not create noisy lesson files unless the repo already uses them or user asks.

## 4. Verification Before Done

Never mark work complete without proof.

Possible proof:

- readback of created/edited files
- tests/lint/syntax checks
- `git diff --check`
- health checks
- repo status/ahead-behind/private visibility
- secret-safe scans
- before/after behavior comparison
- report artifact with evidence

Ask before finalizing:

> Would a staff engineer approve this?

If not, improve, verify, or clearly mark the blocker.

## 5. Demand Elegance — Balanced

For non-trivial changes, pause before final response and ask:

> Is there a more elegant way?

If a fix feels hacky, fragile, duplicated, or over-complex, redesign toward the clean solution.

Use:

> Knowing everything I know now, what is the clean, elegant implementation?

Balance rule:

- Do not over-engineer simple obvious fixes.
- Prefer boring, maintainable, reversible solutions.
- Challenge your own work before presenting it.

## 6. Autonomous Bug Fixing

When user gives a bug report:

- Just fix it if the scope/access is clear.
- Inspect logs/errors/failing tests safely.
- Find root cause.
- Implement or route the fix.
- Verify it.
- Report what broke, what changed, and proof.

Do not ask user to hand-hold obvious debugging steps. Ask only for missing access, ambiguous product decisions, or approval-boundary actions.

## user additions

### Outcome-level prompts

For capable executors, write prompts that state:

- end goal
- current state
- red lines
- allowed autonomy
- verification gates
- report/commit requirements
- stop conditions

Avoid serial microtask courier chains unless there is a real approval boundary. If user shows frustration that a lane is looping through Prompt 01/02/03-style gates, switch immediately to a blunt progress scorecard and one consolidated finish-pass prompt. Use separate prompt gates only for material safety boundaries (credentials, production data, live services, commits/pushes, restarts/crons, or irreversible writes). Once those boundaries are proven with tests/rehearsals, stop decomposing and ship the useful artifact in one pass plus one final coordinator review.

### Project boundary before prompts

Before sending a Codex/Claude prompt, always state:

- existing project vs new project
- exact folder path
- new chat vs continue chat
- plan mode vs execution mode

### Codex project-pack creation rule

When coordinator designates a lane as a **new project** rather than existing-control work, coordinator must create a real project folder before routing to Codex/Claude. The folder is the importable seed for the user's Codex project / project-specific agent.

Minimum files to save:

- `00-README.md` — what this project is and how user/Codex should use it.
- `GOAL.md` — outcome, success criteria, non-goals.
- `CONTEXT.md` — relevant history, current state, source links/paths, assumptions.
- `ARCHITECTURE.md` — intended components, data flow, project boundaries.
- `TASKS.md` — ordered backlog with P0/P1/P2 and done checks.
- `PROMPTS.md` — paste-ready Codex prompts with plan/execution modes.
- `AGENTS.md` — project-specific agent rules, red lines, validation, closeout.
- `AUTOMATIONS.md` — proposed Codex automations/scheduled checks and their safety gates.
- `REPORTS/` — folder for execution reports.

For a serious Codex app project-as-agent, also add: `CODEX_PROJECT.md`, `DATA_SOURCES.md`, `VALIDATION.md`, `REVIEW.md`, `PLANS.md`, `CODEX_RESEARCH_NOTES.md`, `.codex/config.toml`, a repo-scoped `.agents/skills/<lane>/SKILL.md`, `templates/coordinator_REVIEW_REQUEST.md`, `.gitignore`, and a local git init/initial commit when safe. Keep `AGENTS.md` concise because Codex auto-loads it; put bulky context in linked docs.

After seeding, tell user: exact folder to import into Codex, whether to create a new Codex project/chat, and the first prompt to paste. Use existing projects only for same-lane continuation; isolate whenever a build/product domain can stand alone.

### Codex context-refresh handoff rule

When a Codex window is running low on context, do not ask the old low-context Codex window to write its own handoff unless user explicitly requests that. Preferred user workflow:

1. user sends coordinator the current Codex output / report.
2. coordinator verifies the actual repo/files with deterministic checks and targeted probes.
3. coordinator gives the approval verdict.
4. coordinator writes the paste-ready prompt for a fresh Codex window, including project path, current approved artifacts, red lines, exact allowed files, validation gates, and stop condition.
5. The new Codex window starts from coordinator's handoff prompt.

This keeps the handoff owned by the reviewer with live verification context instead of delegating continuity to the window that is already losing context.

### Completion block

For meaningful completed work, end with:

```markdown
## Done
- changed:
- validated:
- committed:
- pushed/PR:
- dirty files remaining:
- risks/blockers:
- next action:
```

For simple chat replies, keep it short and do not force ceremony.
