# Repo-drop fast contained implementation correction — 2026-06-08

## Trigger

user became extremely frustrated after a repo/tool integration path turned into days of design gates, wrapper gates, registry gates, and repeated HOLDs/approval asks instead of a working contained implementation.

Core correction:

> When user sends a repo/tool to implement, the default is to get it working in a contained lane fast. Self-assess and self-approve routine local steps. Come back only when it works or when a true hard blocker appears.

## Durable rule

A repo drop is approval for normal contained implementation steps:

- clone/update the repo;
- create a contained Desktop/worktree/sandbox lane;
- install dependencies;
- build/run locally or loopback-only;
- run tests/smokes;
- patch repo-local issues;
- sanitize contained copies when fake fixture/doc secret-shapes appear;
- gather evidence;
- self-assess/self-approve the next safe step.

Do **not** ask user for approval at each phase.

## True midstream stop conditions only

Stop and ask only for real hard boundaries:

- destructive actions;
- public deploy/push/post;
- payment/provider/account changes;
- credential exposure or unresolved secret-handling uncertainty;
- production/live-system mutation;
- Hermes/agent gateway/gateway restart;
- credible complete-system danger.

## CodeGraph-specific lesson from this session

The first LightRAG CodeGraph contained prep stopped at pre-index secret-shaped findings and was reported as HOLD. That was too conservative because the findings were in fixture/doc/example-style files and could be handled safely inside a contained copy.

Correct retry pattern:

1. Create a fresh contained source from canonical source, preferably via `git archive HEAD`.
2. Remove only flagged fixture/doc/example paths from the contained copy; do not print raw values.
3. Commit the sanitized contained source so the wrapper can use git metadata safely.
4. Run the hardened wrapper against the sanitized contained source, not the canonical source.
5. Run wrapper-only read actions: `status`, `files`, `query`, and at least one `callers`/`impact` sample.
6. Produce evidence and a proposed registry diff only.
7. Keep registry/config/reload/restart mutation separate unless explicitly allowed by the user's current command.

## Outcome pattern to emulate

Bad:

- Stop at first fake/sample secret-shape finding.
- Report final HOLD.
- Ask user for another approval gate.

Good:

- Sanitize contained copy.
- Retry immediately.
- Verify source and registry stayed untouched.
- Return concise proof: indexed file/node/edge counts, symbol query proof, artifacts, and exact remaining boundary.

## Related skill sections

- `github-repo-intake` → First Principle, Step 5 implementation loop, CodeGraph one-repo contained pilot reference.
- `user` → Repo implementation approval-churn failure pitfall.
