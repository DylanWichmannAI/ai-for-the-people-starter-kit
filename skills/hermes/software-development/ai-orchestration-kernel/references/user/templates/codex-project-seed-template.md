# Codex Project Seed Template

Use this whenever coordinator designates a lane as a new project/product/workstream.

## Folder naming

Use an absolute path, usually:

```text
/path/to/your/workspace>/
```

## Required files

### 00-README.md

```markdown
# <Project Name>

## What this is

## How user should use this folder in Codex

- Codex project: new
- First chat: new chat
- First mode: plan-only
- First prompt: see `PROMPTS.md`

## Source of truth

## Red lines
```

### GOAL.md

```markdown
# Goal

## Outcome

## Success criteria

## Non-goals

## Deadline / urgency
```

### CONTEXT.md

```markdown
# Context

## Background

## Current state

## Relevant paths/repos

## Constraints

## Assumptions to verify
```

### ARCHITECTURE.md

```markdown
# Architecture

## Components

## Data flow

## Ownership boundaries

## Security boundaries

## Future automation points
```

### TASKS.md

```markdown
# Tasks

## P0
- [ ] task — done when:

## P1
- [ ] task — done when:

## P2
- [ ] task — done when:
```

### PROMPTS.md

```markdown
# Codex Prompts

## Prompt 1 — plan only

Project folder: `<absolute path>`
Chat: new Codex chat
Mode: plan-only

<Paste-ready prompt>

## Prompt 2 — execute approved plan

Project folder: `<absolute path>`
Chat: continue same Codex chat
Mode: execution after coordinator approval

<Paste-ready prompt>
```

### AGENTS.md

```markdown
# Agent Rules

## Role

## Allowed actions

## Forbidden actions

## Validation required

## Git rules

## Handoff/report format
```

### AUTOMATIONS.md

```markdown
# Automations

## Candidate automations

| Name | Trigger/schedule | Allowed writes | Validation | Stop conditions |
|---|---|---|---|---|

## Do not automate
```

### REPORTS/

Create the folder and keep execution reports there.
