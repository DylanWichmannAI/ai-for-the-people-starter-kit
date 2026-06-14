# Operator Doctrine Cascade + family pilot Load Gate — 2026-05-15

## Trigger
user corrected the operator lifecycle: after a client/user establishes and validates a workflow, a named takeover/guardian agent must be created to own continuity. For built/running major systems: no takeover agent = project not fully locked.

Canonical lifecycle:

```text
BUILD -> VERIFY -> PILOT -> LOCK -> CREATE TAKEOVER AGENT -> REGISTER ROUTING -> ARCHIVE/RUN -> EVOLVE
```

Buyer-safe wording:

```text
choose one workflow -> document it -> run it draft-only -> validate PASS/HOLD -> owner approves promotion -> create a workflow guardian
```

## Cascade pattern
When a material operator-system doctrine changes, do not patch only the internal control repo. Run a cascade review across every buyer/public surface that inherits the promise:

1. Product/source buyer docs.
2. Buyer workspace templates and starter skills.
3. Public website copy.
4. Any active human-pilot transfer folder.
5. Validation metadata, manifest, and deterministic simulator expectations.

Use buyer-safe terms in public/product docs: `AI Operator`, `local operator system`, `operator layer`, `Operator Core`, `workflow guardian`, `takeover agent`, `owner-approved promotion`. Avoid internal assistant/system names.

## family pilot / human-pilot load gate
Before user loads the package onto a human target machine, return a split verdict:

- `Technical package load gate: PASS|HOLD`
- `Human pilot status: NOT RUN|PASS|HOLD`

Do not fake or execute the physical human pilot. A deterministic simulation PASS means the folder is technically safe to load, not that the human pilot passed.

Minimum evidence for technical PASS:

- canonical product buyer pack refreshed into transfer folder;
- buyer pack file count matches source;
- no ZIP created unless the approved gate is final ZIP freeze;
- secret-shape hits `0`;
- internal-name/local-path leak hits `0`;
- manifest listed vs actual mismatches `[]`;
- deterministic clean-machine simulation PASS;
- family pilot/human pilot remains explicitly `NOT RUN` until real session evidence exists.

## Closeout shape
Keep the final chat compact and binary:

```markdown
## Verdict
TECHNICAL PACKAGE LOAD: PASS|HOLD
Human pilot: NOT RUN|PASS|HOLD

## Commits pushed
- Product: <sha> <subject>
- Website: <sha> <subject>

## Validation
- Simulation: PASS|HOLD
- Buyer pack files:
- Transfer files excluding manifest:
- ZIP count:
- Secret/internal/local path hits:

## Live proof
- routes/statuses or `not applicable`

## Remaining gates
- physical human pilot
- buyer ZIP/payment/provider/DNS/public send/restart gates as applicable
```

## Pitfalls
- Do not treat `update everything` as approval for restarts, provider updates, DNS/payment changes, public sends, or buyer ZIP creation.
- Do not bundle generated transfer folders into source commits unless user explicitly approved exact staging.
- Product source push can include previously-local ahead commits; state that explicitly when it happens.
- If a validation metadata scanner checks too narrow a document set and misses a marker, fix scanner scope and regenerate validation/manifest before reporting PASS.
