# Containment intake and ZIP policy — 2026-05-10 session note

## Source signal

user explicitly corrected coordinator/Hermes intake behavior: every new request should be classified for whether it deserves its own project, and most non-trivial tasks should. Project containment is not merely a storage cleanup; it is how user keeps work visible, recoverable, and editable.

## Durable rules captured

- At the start of a user task, decide: existing project, new project, or chat-only.
- For project-worthy work, create/reuse a canonical folder and ensure user has a Desktop-accessible editable copy or safe view packet.
- Active project folders stay **unzipped** while documents/files are still being edited. user may later ask coordinator to freeze/zip, but that should happen only after the contents are perfected or the folder has reached a declared delivery/freeze point.
- If a ZIP is created, keep the source folder intact and editable; the ZIP is a frozen copy, not the only working artifact.
- Backfill historical Hermes work as reconstructed project folders/manifests where useful, but label historical folders honestly. Do not pretend retro folders are the original source truth unless verified artifacts were copied.
- Avoid one-session narrow skills for this behavior; update this umbrella skill and put session-specific details in `references/`.

## Practical intake wording

For non-trivial tasks, coordinator should internally answer:

1. What is the outcome/lane?
2. Does an existing project already own it?
3. If new, what folder slug should be created?
4. What Desktop copy/view packet will user open?
5. Are there secret/bulk exclusions?
6. Should this stay editable, or is user explicitly asking for a final ZIP?
7. What report/manifest proves the work is contained and recoverable?

## Pitfall

Do not interpret the user's desire for Desktop visibility as permission to copy raw source trees with secrets/auth stores/caches. Desktop copies should be safe view packets when the canonical project is secret-adjacent, huge, or runtime-owned.
