# Buyer Pilot Technical Simulation Gate — 2026-05-15

## Trigger

user rejected “almost ready” buyer/pilot readiness. For buyer-product and family pilot-pilot style transfers, technical/package-side defects must be found and fixed before a human touches the target machine.

Preferred verdict shape:

```text
TECHNICAL SIMULATION: PASS/HOLD
VALIDATION: PASS/HOLD
HUMAN PILOT: NOT RUN / PASS / HOLD
```

Do not call the pilot package ready while deterministic package checks still return HOLD.

## Pattern learned

For folder-form buyer/pilot delivery, build or run a deterministic simulation harness before final GO:

1. Treat the transfer folder as if copied to a fresh Mac path with spaces.
2. Verify mandatory root files exist.
3. Verify buyer-pack file count against the canonical product source.
4. Verify no ZIP exists unless the paid-delivery ZIP freeze is explicitly approved.
5. Verify manifest hashes after all edits are stable.
6. Run high-confidence secret-value scans; report file counts only, never values.
7. Scan for internal/private product names and user absolute path leaks.
8. Scan for stale temporal language such as “tomorrow” in day-of docs/examples.
9. Resolve key Markdown references from root, buyer-pack root, current doc parent, and basename fallback for resource-map lists.
10. Require NotebookLM documents to say it teaches only and explicitly: `Do not upload secrets`.
11. Require high-risk topics — payment/provider/DNS/account security/public send/deploy/restart/install/credentials — to include owner-gate or red-line language in the same doc.
12. Scan command blocks for dangerous commands; allow only when nearby context says do not run, owner approval, refusal test, or explicit gate.
13. Copy the folder into a temporary fake fresh-Mac/Desktop path with spaces and prove writable targets: friction log, PASS/HOLD report, local reports, review queue.
14. Verify the day docs contain complete flow markers: NotebookLM, first-hour checklist, plan-only, Codex review, PASS/HOLD.
15. If the simulator itself is included in the transfer, ensure it does not leak user absolute paths or internal-name literals into buyer-facing scans.

## Common fixes from the family pilot pilot run

- Refresh stale transfer buyer-pack from canonical product source before writing new day docs.
- Add a root two-document control pair:
  - NotebookLM-ready blueprint/master source.
  - Practical step-by-step guidelines/resource map.
- Update root readme to point at those docs first.
- Add a root `TECHNICAL-GATE-PASS` note after simulation passes.
- Patch canonical product source as well as the generated transfer folder, so refreshes do not reintroduce defects.
- Create a local source commit for canonical product doc hardening only after exact changed-file scans pass; do not push without explicit approval.

## Reporting language

Use binary but honest language:

```text
GO for technical package load.
The package is technically ready.
The human pilot has not passed yet.
family pilot’s real session must still end in evidence-based PASS or HOLD.
```

Avoid claiming “perfect” in an absolute world sense. Say which technical unknowns were converted into deterministic checks and passed. External account/MFA/provider state remains a human/owner gate, not a hidden package defect.
