# this public AI library Resource Library + NotebookLM QA Pattern

Use when updating the user's this public AI library / AI for the People resource pages, download library, or generated PDFs/Markdown/TXT/HTML resources.

## Durable lesson

A resource-library launch is not complete just because files download. Beginners need a guided first path and a safe study loop.

The minimum public-facing pattern is:

1. **First-three order is consistent everywhere**
   - 20-Minute Starter Workflow
   - Full AI for the People Book
   - Owner Approval Checklist
2. **How to use downloads** is visible on the page, not buried in generated files.
3. **NotebookLM study flow** is explicit and beginner-safe.
4. **Privacy gate** appears before any instruction to upload material to NotebookLM or another AI tool.
5. **Video Overview language is caveated**: say "Video Overview if available"; otherwise use Audio Overview, briefing docs, study guides, and Q&A.
6. **Generated resources carry their own usage instructions**, because files may be shared away from the site.

## NotebookLM wording rules

Safe pattern:

- Upload public this public AI library PDFs, Markdown, TXT files, or the public resource URLs.
- Ask NotebookLM to create a beginner study plan, explain the material in simple language, generate review questions, or produce an Audio Overview / study guide.
- If Video Overview is available, use it. Do not promise it exists for every account or source set.
- Do not upload private client data, medical details, passwords, financial records, DMs, or anything that would hurt if it became public.

Avoid:

- "Upload your business/client files" without a privacy screen.
- "Create a Video Overview" as a guaranteed feature.
- Treating NotebookLM as the source of truth. It is a study companion for public materials; users still review outputs.

## Implementation checkpoints

When a generator creates the resource library, verify both source page and generated artifact coverage:

- Main `/aiforthepeople` page contains anchors for resource library, how-to-use downloads, and NotebookLM/study flow.
- Homepage/service cards point to the same first-three beginner order and link to the how-to-use section.
- Manifest/resource index includes all generated artifacts and expected formats.
- Each generated PDF/HTML/Markdown/TXT resource includes:
  - How to use this download
  - Optional NotebookLM/study companion instructions
  - Privacy warning
  - PASS/HOLD or review-gate language where appropriate
- Resource cards expose all intended formats: PDF, read-online HTML, Markdown, and TXT where available.

## Verification checklist

Run the normal site build checks plus content-specific checks:

- Generator rerun succeeds and is deterministic enough to review.
- Typecheck/build pass.
- Resource links resolve locally.
- Manifest file count and hash/file existence checks pass.
- Generated docs contain NotebookLM/privacy coverage.
- Stale/internal copy scan passes.
- Secret scan is scoped to source or excludes build caches such as `.next`; if full-repo scan flags build cache only, do a clean source snapshot scan before declaring source clean.
- Local smoke covers `/`, `/aiforthepeople`, resource file downloads, and responsive sizes around mobile/tablet/desktop.

## Team review pattern

Use complementary lanes, not one self-review:

- Strategy/content reviewer: positioning, beginner path, claims, privacy.
- Implementation/QA reviewer: links, generated files, build, scans.
- Beginner reviewer: "would a non-dev know what to click first and what to do next?"

If any lane returns HOLD, patch the issue and rerun the narrow review/check. Final status is PASS only after the beginner path, safety language, and verification all pass.
