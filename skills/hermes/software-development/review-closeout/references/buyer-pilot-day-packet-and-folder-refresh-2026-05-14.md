# Buyer Pilot Day Packet and Folder Refresh — 2026-05-14

## Context

user asked for a family pilot local machine pilot day packet: whole game plan, step-by-step guide, NotebookLM source, resource map, and exact guidance for using the purchased blueprint package.

The family pilot transfer folder already existed, but it had been created before the latest product-package cascade update. Direct inspection showed the transfer copy had `247` buyer files while the current product source had `252`, missing the newer `REPORTS/`, `REVIEW-QUEUE/`, and system-evolution cascade docs.

## Reusable pattern

When preparing a buyer/pilot transfer folder after the product source has evolved:

1. Inspect both the canonical product source and the transfer copy before writing new docs.
2. Compare buyer pack file counts and check for known recent mandatory files.
3. If stale, refresh only the folder-form buyer pack from the canonical product source.
4. Do not create a ZIP unless the paid-delivery freeze gate is explicitly open.
5. Create two day-control docs at the transfer root:
   - NotebookLM-ready blueprint/master source.
   - Practical step-by-step guidelines/resource map.
6. Patch the root `00-READ-ME-FIRST...` file so the new two-doc flow is visible immediately.
7. Validate the transfer folder for:
   - buyer pack file count;
   - ZIP count `0`;
   - high-confidence secret shapes `0`;
   - forbidden internal-name/local-path hits `0`;
   - required reference files present;
   - family pilot/pilot not run by the assistant.
8. Regenerate validation and manifest after all file edits are finished, not before.
9. Re-run the manifest/hash verification after validation files are final.

## Pitfalls caught

- A stale folder-form transfer can look valid while missing newly added buyer-package files.
- Manifest generation before validation files are rewritten creates stale hashes.
- Validation copy itself can introduce buyer-unsafe internal terms; scan validation/report files too, not only buyer docs.
- NotebookLM docs should describe it as a tutor only: it teaches, but does not execute, approve, store secrets, or replace PASS/HOLD.

## Recommended buyer-pilot day-control pair

Use root-level files with clear names:

```text
06-...-BLUEPRINT-NOTEBOOKLM.md
07-...-GUIDELINES-AND-RESOURCE-MAP.md
```

The blueprint should be safe to upload to NotebookLM and include:

- goal for the pilot;
- red lines;
- folder map;
- first-hour mission;
- full-day mission;
- exact file sequence;
- how to use Claude Code plan-only;
- how to use Codex review;
- resource list;
- PASS/HOLD rules;
- NotebookLM questions.

The guidelines doc should be the live execution guide and include:

- phase-by-phase day plan;
- exact package sections to open;
- tool order;
- optional smallest safe build scope;
- friction-log examples;
- stop conditions;
- end-of-day report template.

## Validation summary from session

Final validated state:

- buyer pack file count: `252`;
- transfer files excluding manifest: `264`;
- ZIP count: `0`;
- high-confidence secret hit files: `0`;
- internal/local-path hit files: `0`;
- manifest hash mismatches: `0`;
- family pilot pilot run by assistant: no.
