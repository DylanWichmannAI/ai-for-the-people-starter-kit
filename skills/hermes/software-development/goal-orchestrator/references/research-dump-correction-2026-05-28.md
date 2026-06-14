# Research-Dump Correction Pattern — 2026-05-28

## Trigger

user said: "Bro, just tell me what needs to happen and do it. Stop researching. I don't need you to show me what you found."

## What coordinator did wrong

1. user said "complete overhaul."
2. coordinator started reading handoff files, listing skills, checking repo state, and dumping findings back into chat.
3. user had to explicitly stop the research loop and demand a plan instead.

## Correct pattern

When user drops a large goal:

1. **Minimal pulse** — Run just enough read-only checks to scope the work (usually <5 commands, <30 seconds). Example: `skills_list`, one `read_file` of the active handoff, one `search_files` for current project state.
2. **Synthesize immediately** — Turn the pulse into a concise plan: what you'll do, in what order, what he'll get.
3. **Present plan + get go/no-go** — One message. No raw dumps. If the findings affect scope, incorporate them into the plan narrative.
4. **Execute autonomously** — Do not ask for step-by-step approvals. Only stop for true blockers, red-line decisions, or scope changes.
5. **Report results** — When done, not mid-stream.

## Anti-patterns to avoid

- Pasting a `skills_list` output and asking "which of these do you want to keep?"
- Reading a handoff file and dumping its contents back as "here's what I found"
- Running `git status`, `ls`, or `find` and showing the raw output before presenting a plan
- Asking "Do you want me to proceed with Phase 1?" after every phase

## the user's exact words (paraphrased for skill context)

> "Tell me what you need to go do and then go and fucking do it. [...] This needs to be a complete overhaul."

> "Stop researching. Just tell me what needs to happen and do it. I don't need you to show me what you found."
