# this public AI library Resource Library + NotebookLM Closeout (2026-06-13)

Use this as a concrete example for `web-resource-library-rebuild-readiness.md` when a public beginner site is rebuilt around downloadable resources and AI-guided learning.

## Durable lessons

- A generated resource library needs **source + generated-output parity**. Patch the generator, then regenerate, then check the rendered site, `public/resources/README.md`, and `public/resources/manifest.json` agree.
- Beginner order can be a product requirement, not mere presentation. For this public AI library/AI for the People, the first three beginner downloads should remain:
  1. 20-Minute AI Starter Workflow
  2. Full AI for the People Book
  3. Owner Approval Checklist
- NotebookLM guidance should be public-resource only:
  - upload PDFs/Markdown downloaded from the site or public resource URLs;
  - do not upload private notes, secrets, customer data, screenshots with account details, or filled-in workbook pages;
  - use Video Overview when available, otherwise Audio Overview, briefing docs, study guides, and Q&A.
- No ZIP by default for free public resources. Individual PDFs/HTML/MD/TXT downloads are easier to inspect, safer to share, and match the user's no-ZIP preference unless a paid-delivery/freeze gate explicitly asks for a ZIP.
- Public GitHub visibility is separate from deploy/source readiness. Even if generated public resources are clean, tracked `docs/` archives can contain old offer/payment/Big Blueprint draft language. Keep repo private unless a public-repo cleanup gate is explicitly run.

## Verification pattern used

- Regenerate resources.
- Typecheck/build/audit high severity.
- Check hrefs and resource existence.
- Check manifest/README/order parity.
- Scan generated docs for NotebookLM/privacy/video/audio guidance.
- Scan generated HTML for executable/script/event-handler surprises.
- Scan source and served output for local paths and internal agent names.
- Run high-confidence credential-shape scans plus gitleaks on current diff/source snapshot.
- Smoke routes/resources locally and verify redirect from stale routes to the current resource library.
- Run responsive checks at mobile/tablet/desktop widths and verify closed mobile-menu links are not focusable.
- Clean preview/CDP processes and verify actual listeners before reporting port/process state.

## Verdict wording

Use split verdicts:

- `Local/source rebuild: PASS`
- `Public launch/deploy: HOLD until explicit user approval`
- `Public GitHub visibility: HOLD unless tracked archives/docs are reviewed and cleaned`
