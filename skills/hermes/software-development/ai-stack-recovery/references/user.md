# Archived recovery doctrine: user

Original path: `/path/to/your/workspace
Archived into: `/path/to/your/workspace
Consolidated under: `user`

---

---
name: user
description: "Use when user needs Hermes/coordinator to recover, synthesize, or transfer durable knowledge from Claude Code history, local docs, Cowork artifacts, study logs, business context, or multi-machine Hermes Knowledge packs."
version: 1.0.0
author: coordinator / Hermes
license: MIT
metadata:
  hermes:
    tags: [knowledge, recovery, claude-code, history, hermes, transfer, synthesis, study]
    related_skills: [coordinator-orchestration-kernel, ocr-and-documents, obsidian]
---

# user Stack Knowledge Recovery

## Overview

This is the umbrella skill for turning the user's scattered local history and context into durable, usable knowledge: Claude Code transcripts, Cowork artifacts, agent gateway/legacy agent/Hermes docs, business/media context, overnight study logs, and cross-machine Hermes Knowledge transfer packs.

Use it when the goal is understanding, synthesis, migration, or future planning — not immediate runtime mutation. Former narrow skills are preserved in `references/`.

## When to Use

Use when user asks to:

- recover what Claude Code or Cowork already built;
- extract architecture decisions, schemas, app inventories, or hidden build history;
- rebuild or seed Hermes Knowledge;
- transfer context to another Hermes machine;
- run a read-only overnight study/synthesis pass;
- compare external product/creator docs against the user's actual local stack;
- package a curated first-prompt / SOUL / MEMORY / knowledge folder for another machine.

Do not use this as a license for raw transcript dumping or whole-home scans.

## Core Principle

Recover broadly, distill narrowly.

The deliverable should be a durable mental model, knowledge page, transfer pack, or study synthesis — not a pile of raw logs.

## Evidence Priority

Inspect in this order when available:

1. Current framing docs, manifests, handoffs, synthesis files, and existing prep artifacts.
2. Local project/source files that prove what exists now.
3. Claude Code transcripts under `~/assistant-config-dir/projects/` for decisions and artifact paths.
4. `~/assistant-config-dir/history.jsonl` as an index/table of contents, not the primary evidence.
5. Cowork/local-agent session artifacts and scheduled-task registries when the target thread depends on them.
6. External docs, websites, GitHub READMEs, transcripts, or public framing for comparison.
7. Live runtime/API checks when the claim is about what is active now.

## Extraction Pattern

For each significant claim:

- cite exact file paths or API/runtime evidence;
- label inferences explicitly;
- distinguish planned, implemented-on-disk, configured, and currently live;
- separate user architecture from third-party cloned repos;
- avoid trusting old agent summaries or counts without re-counting from current evidence.

Focus on reusable patterns:

- entity models and status/stage conventions;
- company/org prefixes and naming rules;
- memory and handoff schemas;
- control-plane vs system-of-record splits;
- dashboards/internal apps and whether they are live;
- graph/search/indexing enrichment layers;
- source-of-truth rules and drift patterns.

## Agent training / context-memory control plane pattern

Use `references/agent-training-memory-control-plane.md` when user asks how agents should learn from the context on his computer, whether to train/fine-tune agents, or how to turn local history into agent improvement.

Key rule: raw local context is evidence, not training data. Prefer the ladder: doctrine/prompt → per-agent typed markdown memory → sanitized retrieval → eval harness → synthetic redacted examples → optional LoRA/QLoRA → separate quantization/pruning/sparsity footprint track. Do not start with broad home scans, transcript dumps, or raw fine-tuning.

For this class of work, create a standalone Codex project seed before routing execution. The first Codex chat should be plan-mode only, reading only the project seed and public research unless coordinator approves exact source paths.

## Hermes Knowledge / Transfer Pack Pattern

When rebuilding Knowledge or moving context between machines:

1. Create a dated workspace or transfer folder.
2. Produce safe census reports, not raw dumps.
3. Distill into concise Knowledge pages with current state, source pointers, assumptions not to make, and next safe action.
4. Build a transfer pack only from curated content: `SOUL.md`, compact `MEMORY.md`, `01-FIRST-PROMPT.md`, `knowledge/`, and sanitized references.
5. Secret-scan the package and remove/redact anything sensitive.
6. Verify file existence and, when applicable, Hermes Knowledge API/UI visibility.

Never package raw secrets, cookie jars, private keys, broad transcript archives, or whole repos.

## Overnight / Recurring Study Pattern

For autonomous study runs:

1. Read the current study log/synthesis first.
2. Pick one high-value unfinished focus area.
3. Ground in local files/runtime before external interpretation.
4. Pull only external claims that matter for comparison.
5. Compare theory vs user reality.
6. Append durable insights to the study log and update cumulative synthesis.

Study runs are read-only with respect to live config and services. They should deepen the mental model, not mutate runtime.

## Output Structures

### Architecture/history recovery

```markdown
1. Executive summary
2. Sources inspected
3. Project/workspace inventory
4. Major build themes
5. Reusable components and schemas
6. Current vs superseded surfaces
7. Hidden architecture memory
8. Planning implications
9. Remaining blockers / unknowns
```

### Knowledge transfer pack

```markdown
- created:
- excluded as sensitive:
- secret scan result:
- API/UI visibility:
- zip/path:
- target-machine first step:
```

### Study synthesis

```markdown
- focus area
- external source says
- local user system says
- alignments
- mismatches
- operational meaning
- durable rule
- next study target
```

## Common Pitfalls

1. Starting from raw transcripts before reading current framing docs.
2. Confusing a planned app with a live service.
3. Treating third-party cloned repos as user architecture without evidence.
4. Moving raw context into Hermes Knowledge instead of distilling it.
5. Trusting stale docs or runtime snapshots over current local checks.
6. Over-transferring local machine operational assumptions to a secondary machine/other-machine role.
7. Writing study logs from `read_file()` line-numbered output without stripping prefixes.

## Verification Checklist

- [ ] Claims cite file/API/runtime evidence or are labeled inference.
- [ ] Sensitive material is excluded or redacted.
- [ ] Output is distilled and useful, not a raw dump.
- [ ] Planned/configured/live states are separated.
- [ ] Transfer/Knowledge artifacts are verified after writing.
