# Active session skill-library maintenance

Captured from the user's 2026-05-10 correction/request.

## Rule

When asked to review a session and update skills, do not default to “nothing to save.” Be active. Most meaningful user sessions produce at least one small skill update: a pitfall, a workflow correction, a support reference, a template, or a script.

## Target library shape

- Prefer **class-level umbrella skills**.
- Do not create one narrow skill per session, PR, bug, or product codename.
- Put session-specific detail in `references/` under the relevant umbrella skill.
- Keep `SKILL.md` as the reusable doctrine and add only a short pointer to new reference files.

## Preference order

1. Patch a skill loaded/used in the session if it covers the new learning.
2. Patch an existing umbrella skill if no loaded skill fits.
3. Add `references/`, `templates/`, or `scripts/` under an umbrella and patch `SKILL.md` with a pointer.
4. Create a new skill only if no existing class-level umbrella exists.

## First-class update signals

Update a skill when any of these happened:

- user corrected style, tone, legibility, verbosity, or format.
- user corrected workflow/order of operations.
- A non-trivial technique, workaround, validation path, delegation pattern, or tool route emerged.
- A loaded skill was missing a step, stale, too vague, or had no pointer to the session-specific detail needed next time.

## User-preference embedding

Memory captures stable facts about user. Skills capture how to perform a class of task for user. If user complains about how a task was handled, patch the skill governing that task, not only memory.

## Verification

After updating:

- load/read the patched skill or new reference;
- verify the pointer exists;
- mention any overlapping skills so the curator can consolidate later;
- if truly no update was warranted, say only `Nothing to save.`
