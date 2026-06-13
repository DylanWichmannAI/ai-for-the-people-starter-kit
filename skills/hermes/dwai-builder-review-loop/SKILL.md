---
name: dwai-builder-review-loop
description: Use when a learner is building with AI and needs a safe builder-reviewer-fixer-tester loop. Defines done, separates builders from reviewers, fixes findings, and verifies before calling PASS.
version: 1.0.0
author: DWAI / AI for the People
license: MIT
metadata:
  hermes:
    tags: [dwai, ai-for-the-people, developer, review, verification]
    related_skills: []
---

# DWAI Builder Review Loop

## Overview

Use this skill when AI is helping build a project, workflow, script, page, or professional artifact. One AI should not mark its own homework.

## When to Use

- The user has a project spec.
- AI is writing or changing something important.
- The output affects code, public copy, client work, business process, or reusable systems.
- The user needs independent review before trust.

## Workflow

1. Define 100% done.
2. Builder creates the smallest useful artifact.
3. Reviewer checks for gaps, unsafe assumptions, overclaims, broken links, missing tests, and missing owner gates.
4. Fixer repairs the findings.
5. Tester runs deterministic checks or manual smoke tests.
6. Final verifier says PASS or HOLD.

## Reviewer Prompt

```text
Act as an independent reviewer. Do not praise. Find blockers, contradictions,
missing verification, unsafe assumptions, broken steps, unsupported claims, and
unclear owner gates. Return PASS only if the artifact is safe and complete for
its stated use.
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
