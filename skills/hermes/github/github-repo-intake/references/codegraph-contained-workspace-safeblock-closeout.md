# CodeGraph contained workspace safeblock closeout pattern

Use when a contained CodeGraph workspace prep/index gate blocks before indexing because the sanitized target still has secret-shaped findings, disallowed paths, symlinks, or other pre-index hygiene failures.

Captured from the LightRAG contained workspace gate on 2026-06-08.

## Correct verdict

Report **HOLD — safe block**, not failure/noise.

The wrapper refusing to index before pre-index hygiene passes is the desired control. Do not work around it casually and do not add the workspace to the approval registry.

## Required closeout actions

1. Preserve sanitized evidence of the block.
2. Delete or quarantine the failed contained target if it may contain secret-shaped material.
3. Verify canonical source boundaries:
   - source `git status --short --untracked-files=all` before/after;
   - source `.codegraph/` absent;
   - source HEAD/branch recorded.
4. Verify registry boundaries:
   - current approved registry parsed;
   - new workspace ID absent;
   - no registry mutation performed.
5. Produce a proposed registry diff even when the right diff is no-op:
   - write a `.diff` file that explicitly says **NO-OP / HOLD**;
   - explain that current registry state equals proposed registry state;
   - state the blocked workspace must not be added until a clean contained target passes.
6. Update handoff/README/closeout with HOLD status and exact artifact paths.
7. Run a final secret-shape scan on newly written closeout/diff/report artifacts before user-facing delivery.

## Proposed diff shape for a safe block

```text
# Proposed registry diff for <repo> — NO-OP / HOLD
# Generated: <timestamp>
# Reason: contained <repo> workspace prep safeblocked before indexing due pre-index hygiene findings.
# Result: do not add <repo> to approved-workspaces.json yet. Registry mutation remains HOLD.
# Unified diff is intentionally empty because the proposed registry state equals current registry state.
```

## Pitfalls

- Do not omit the proposed diff just because no registry entry is safe. user asked for a proposed registry diff; a no-op diff is the correct artifact.
- Do not phrase a safeblock as a tool failure unless the wrapper itself malfunctioned. The safety control passed.
- Do not preserve raw secret-shaped values in chat, logs, closeouts, or registry proposals.
- Do not convert one successful approved workspace into permission to add another. Every new workspace needs its own clean contained prep evidence.
