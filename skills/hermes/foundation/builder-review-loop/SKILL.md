---
name: builder-review-loop
description: Run a builder-reviewer-fixer loop for small AI-assisted projects without
  handing over approval.
category: foundation
level: beginner
public: true
safety_status: starter-kit-original
---

# Builder Review Loop

## Use when

Use this when you are building a small artifact, doc, script, site, or workflow with AI help and need a clean review loop.

## Steps

1. Define 100% done in one paragraph.
2. Ask one AI pass to build the smallest useful version.
3. Ask a separate reviewer pass to find missing requirements, unsafe actions, broken links, vague copy, and test gaps.
4. Fix only the verified blockers.
5. Run deterministic checks.
6. Return PASS only if the artifact works and the owner gates are respected; otherwise return HOLD with the blocker.
