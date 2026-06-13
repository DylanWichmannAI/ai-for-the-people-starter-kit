---
name: dwai-day-one-ai-operator
description: Use when helping a beginner use AI safely for the first time. Start with one low-risk task, a context card, owner gates, PASS/HOLD/FIX review, and a weekly self-update loop.
version: 1.0.0
author: DWAI / AI for the People
license: MIT
metadata:
  hermes:
    tags: [dwai, ai-for-the-people, beginner, operator, safety]
    related_skills: []
---

# DWAI Day-One AI Operator

## Overview

Use this skill to help a new user start with AI safely. The goal is not to install tools. The goal is to complete one useful low-risk workflow and understand what must stay owner-gated.

## When to Use

- The user is new to AI.
- The user wants a safe first workflow.
- The user is overwhelmed by tools, prompts, or agents.
- The user needs a context card and owner gates.

## Workflow

1. Pick one non-sensitive task.
2. Create a short context card.
3. List owner gates.
4. Ask for a draft/checklist.
5. Review using PASS / HOLD / FIX.
6. Save one improvement for next time.
7. Add the weekly self-update loop.

## Starter Prompt

```text
I am learning to use AI safely. Do not ask me for secrets or private data.
My task is: [TASK]
My context is: [SAFE CONTEXT]
Please produce a short checklist I can review.
Flag anything involving money, accounts, public posts, deletes, deploys,
customer/private data, code changes, or regulated claims as HOLD.
```

## Common Pitfalls

1. **Skipping the manual loop.** Do the beginner workflow before adding tools.
2. **Pasting secrets.** Use placeholders and safe summaries.
3. **Treating AI output as final.** Review and verify first.
4. **Automating risky action.** Keep owner gates.
5. **Calling a draft a system.** A system has context, repeatable steps, checks, and updates.

## Verification Checklist

- [ ] Context is safe and sufficient.
- [ ] Risky actions are marked HOLD.
- [ ] Output produces an artifact.
- [ ] Human owner can explain the result.
- [ ] There is a next update loop.
