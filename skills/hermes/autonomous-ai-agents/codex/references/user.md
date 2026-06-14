# user Desktop Handoff Folder Pattern — 2026-05-06

Use when user asks to "save the folder" for a new Codex project or says he wants a prompt/folder on Desktop/Downloads to add to Codex.

## Lesson

user may ask for a Desktop/Downloads folder because it is easier for him to find/import/copy from. Do not confuse the handoff folder with the actual codebase root.

For repo work, create a small **handoff/prompt folder** on Desktop/Downloads, but make the prompt and README clearly state the real Codex project root where edits must happen.

## Minimum folder shape

Example:

```text
/path/to/your/workspace>-codex-project/
  00-README.md
  CODEX_PROJECT.md
  coordinator_CONTEXT.md
  PROMPT_TO_PASTE.md
  NEXT_PROMPT_<NEXT_GATE>.md       # optional, after first gate succeeds
```

## Required README wording

The README must distinguish:

- Handoff folder: where user can find/copy the prompt.
- Actual project root: the repo Codex/Claude must open/edit.

For example:

```text
This folder is a prompt/reference handoff only.
The actual code project/root to open in Codex is:
/path/to/your/workspace>
The real edits must happen in that repo, not this handoff folder.
```

## Prompt requirements

The paste prompt should include:

- exact repo root;
- plan-first mode;
- approved files/paths;
- red lines: no secrets, no provider/dashboard mutation, no git add ., no unapproved commit/push;
- stale lock handling if relevant;
- validation commands;
- final closeout format.

## Verification after writing folder

Run/check:

1. List the folder files.
2. Read the first lines of `PROMPT_TO_PASTE.md` to prove it exists.
3. Secret-shape scan over `*.md` in the handoff folder; report count only.

## Follow-on gates

After a builder returns a PASS closeout, coordinator should verify the diff directly before producing the commit/push gate. If the repo remote is private and the diff is approved, create a separate `NEXT_PROMPT_COMMIT_PUSH.md` that exact-stages only reviewed paths and validates before push.

Keep manual provider work (Vercel/Cloudflare/DNS/OAuth) in a separate `NEXT_PROMPT_*_MANUAL.md` requiring user dashboard actions.
