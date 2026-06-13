# Builder → Reviewer → Fixer → Tester Loop

## Goal

Use AI agents without letting one model mark its own homework.

## Loop

1. Define done in `SPEC.md`.
2. Builder creates the smallest artifact.
3. Reviewer looks for gaps, risks, and overclaims.
4. Fixer repairs issues.
5. Tester runs checks in `VERIFY.md`.
6. Owner gates risky action.

## Reviewer prompt

```text
Act as an independent reviewer. Do not praise. Find blockers, contradictions,
missing verification, unsafe assumptions, and unclear owner gates. Return PASS
only if this is safe and complete for the stated use.
```

## Artifact

A short review note with `PASS`, `HOLD`, or `FIX`.
