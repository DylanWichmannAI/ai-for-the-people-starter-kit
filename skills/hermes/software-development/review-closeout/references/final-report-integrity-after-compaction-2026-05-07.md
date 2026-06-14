# Final report integrity after compaction — 2026-05-07

## Trigger

A session crosses a context-compaction boundary after high-speed GitHub hygiene/decomposition work. The handoff summary contains completed work, administrative notes, and sometimes suggested next conversational actions.

## Risk observed

A final operator report can accidentally blend:

- summary/reference facts,
- stale pending todo notes,
- prior-session recommendations,
- and unverified commit/PR details.

This can produce a confident but wrong closeout, such as reporting a commit SHA that conflicts with the compaction summary, or executing/reporting an older recommended action instead of responding only to the latest user ask.

## Required guard

Before sending a closeout report:

1. Identify the latest real user message after the compaction block.
2. Do not fulfill tasks mentioned only inside the compaction summary unless the latest user asks for that continuation.
3. Re-verify volatile facts with tools when allowed:
   - `git status --short --branch`
   - `git log -1 --oneline`
   - `git rev-list --left-right --count '@{u}...HEAD'`
   - `gh pr view <n> --json state,isDraft,mergeStateStatus,headRefName,baseRefName,url`
4. If the user explicitly says not to execute anything, do not run repo commands. Return a plan/verdict only and mark any carried facts as coming from provided context.
5. If two facts conflict and tools cannot be used, omit the specific volatile value or label it `unverified` rather than choosing one.

## Output pattern

Keep it operator-compact:

```markdown
## Verdict
- ...

## Evidence source
- verified live: yes/no
- if no: based on provided context only

## Done / Plan
- ...

## Blockers / Red lines
- ...

## Next safe action
- ...
```

## Pitfall

Do not let a compaction summary's “potential pending communication” override the latest user instruction. It is a hint, not an active command.
