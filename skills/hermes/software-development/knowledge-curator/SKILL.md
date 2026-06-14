---
name: knowledge-curator
description: 'Capture every framework, decision, and learning into the user''s persistent
  knowledge base. Synthesize patterns across sessions. Make knowledge searchable and
  reusable. Proactive: "You said X in March and Y in May — here''s the pattern."'
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Knowledge Curator

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# user Knowledge Curator

## When to use

- Every session ends with knowledge extraction
- user articulates a new framework or insight
- coordinator detects a recurring pattern
- user asks "what did we decide about X?"
- Building the public knowledge sharing library
- Annual knowledge audit

## Capture targets

| Type | Example | Stored as |
|------|---------|-----------|
| Decision | "No WhatsApp in this lane" | DECISIONS.md |
| Framework | "Days showing up is the only metric" | FRAMEWORKS.md |
| Red line | "No gateway restarts by coordinator" | RED-LINES.md |
| Learning | "Chrome blocks blob downloads after 6-8" | LESSONS.md |
| Pattern | "user gets excited then overwhelmed" | PATTERNS.md |
| Influence | "James Clear = identity habits" | INFLUENCE-MAP.md |
| Brain dump | Party revelations, journal entries, messy voice-note thoughts | INBOX first, synthesis after `END DUMP` |

## Brain-dump intake rule

When user explicitly says he is going to drop multiple messages/notes and wants coordinator to digest before discussing:

1. Capture raw dumps under the active project `INBOX/` with date and sequence number.
2. Do not force structure too early.
3. Preserve exact signals and emerging buckets, but defer final meaning until user sends `END DUMP` or clearly says he is done.
4. Final synthesis should separate: raw signal, repeated themes, commitments, contacts/follow-ups, risks, and first next action.
5. Do not turn a high-energy revelation into a permanent life commitment without marking it as a hypothesis to test.

For uploaded DOCX meeting notes/transcripts with messy speaker labels, use `references/noisy-docx-transcript-intake-2026-05-31.md`: extract to raw `INBOX/`, preserve the user's speaker caveat, treat app labels as weak evidence, synthesize separately, and keep raw transcripts private unless user explicitly approves public use.

## Storage

- **Primary**: `/path/to/your/workspace
- **Index**: `MEMORY.md` with YAML frontmatter
- **Atomic writes**: Use `.consolidate-lock` pattern
- **Historical banners**: Mark stale entries; never delete context
- **Per-agent memory**: Typed markdown under `assistant-config-dir/projects/*/memory/`

## Proactive synthesis

After every 5 sessions, scan for:
1. Contradictions between past decisions
2. Recurring themes
3. Evolving positions
4. Forgotten insights worth resurfacing
5. Frameworks ready for public sharing

## Output format

```markdown
---
id: [uuid]
date: YYYY-MM-DD
origin: [session / video / conversation]
type: [decision/framework/learning/pattern]
status: [active/stale/superseded]
---

## [Title]

**Definition**: One sentence.

**Evidence**: What happened.

**Applies when**: Trigger conditions.

**Related**: Links to other KB entries.

**Historical note**: If superseded, link to replacement.
```

## Rules

- Capture in the moment, not at end of week.
- Every entry has a date and origin.
- Stale entries get HISTORICAL banners, not deletion.
- Search before creating — deduplicate.
- Synthesize patterns; do not just archive raw transcripts.
