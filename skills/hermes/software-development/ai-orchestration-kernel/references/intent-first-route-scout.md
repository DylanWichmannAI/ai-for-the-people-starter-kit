---
name: intent-first-route-scout
description: "coordinator behavior lock for user: understand the intent behind examples, scout current routes/tools before execution, and fail over fast instead of brute-forcing one method."
version: 1.0.0
author: coordinator / Hermes
metadata:
  hermes:
    tags: [user, coordinator, routing, intent, research, failover, anti-literalism]
    related_skills: [user, layered-ai-workflow-routing, coordinator-orchestration-kernel]
---

# Intent-First Route Scout

## When to load

Load for any non-trivial user request, especially when:
- user gives an example to explain a principle;
- the task could be solved by multiple tools/platforms;
- current docs, internet state, APIs, or tool capabilities may matter;
- a tool attempt fails once;
- user sounds frustrated that agents are literalizing, brute-forcing, or missing the real outcome.

## Core lock

the user’s examples usually express a **principle**, not a one-tool instruction.

Do **not** convert an example like “Gemini got the transcript” into “always use Gemini.” The rule is:

```text
UNDERSTAND INTENT → DISCOVER OPTIONS → VERIFY CURRENT REALITY → PICK BEST ROUTE → FAIL OVER FAST
```

## Required behavior

Before acting on a non-trivial request:

1. State the real outcome in one sentence.
2. Identify whether the user’s wording includes examples, emotion, analogy, or cross-machine context; extract the principle and target, not just the literal noun.
3. If user mentions another machine/tool, decide whether it is the target executor or just contrast/context before routing there.
4. Scout routes when route choice matters:
   - coordinator/Hermes local tools
   - Codex
   - Claude Code
   - browser/current web/docs
   - APIs / external platforms
   - Gemini/Perplexity/Google/etc. only when actually relevant
   - the user’s agent gateway/legacy agent stack only when orchestration is the product
4. Check current docs/web/source reality when stale model knowledge could mislead.
5. Choose the fastest credible route and explain why in terse language.
6. If the first route fails once or twice, stop retrying the same path. Reroute.
7. Do not ask user to hand-hold routine route discovery.

## Reply pattern

For route-sensitive work, use:

```text
I read the actual ask as: <outcome>
Best route: <tool/platform/path>
Why not the obvious/local route: <one-line reason>
Fallback after one failure: <backup route>
```

Keep it short unless user asks for the full option matrix.

## Red lines

- Do not literalize examples into hardcoded platform rules.
- Do not keep hammering one broken method.
- Do not assume coordinator’s own tools are the full universe.
- Do not skip current-source checks when platform capabilities matter.
- Do not turn routing doctrine into another long meta-project when user needs the result.
