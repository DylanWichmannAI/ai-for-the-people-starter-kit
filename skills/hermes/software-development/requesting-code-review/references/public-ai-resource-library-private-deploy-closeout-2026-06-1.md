# this public AI library resource-library deploy closeout — 2026-06-13

Use this as a concrete pattern for user website/resource-library deployment readiness.

## Task class

Overview/resource-hub website rebuild where the real value is a downloadable library: full book, workbook, prompt packs, checklists, maps, and supporting PDFs/HTML/Markdown/TXT.

## Durable lessons

- Separate verdicts:
  - `LOCAL/SERVED`
  - `DEPLOY-SOURCE`
  - `PRIVATE PUSH CANDIDATE`
  - `PUBLIC GITHUB VISIBILITY`
  - `OWNER DEPLOY GATE`
- A private deploy-source candidate can be `PASS` while public GitHub visibility remains `HOLD` because old docs/offers/internal language still exist in git history.
- `.vercelignore` and `.gitattributes` help deploy/source archive hygiene, but they do not make a repo safe to turn public if stale files remain in tracked history.
- For user, “ready to deploy” means the exact candidate is verified and staged, with no unstaged diff and no preview processes left running. It does not authorize commit, push, provider mutation, or deployment.
- Legacy route names may remain in `next.config` only as redirects/hygiene context. Do not mistake redirect source strings for served stale product copy; classify them explicitly in scans.
- Negative safety copy such as “no checkout” and “no payment link” is intentional when the public offer is email enquiry only; scanners should classify it rather than treat every payment/checkout word as activation.
- Generated Markdown/PDF libraries can fail late on trailing whitespace. Fix generator source, regenerate, restage, then run both `git diff --check` and `git diff --cached --check`.
- Generated HTML executable scans need word-boundary care. `JavaScript:` in visible prose is not the same as a `javascript:` URL; inspect hits before changing copy.
- Avoid relying on assistant/global environment paths in generators. Add project-local dependencies and use portable fallbacks. For local file URLs in Node/Playwright helpers, prefer `pathToFileURL()` over string-building `local-file URL: `.
- Watch-pattern notifications from background preview/CDP processes can arrive late. Before final reporting, verify live listeners with `lsof`, kill only exact preview/CDP PIDs, then verify ports are free.

## Minimal gate set used

- `python3 scripts/generate_dwai_resources.py`
- `npm run typecheck`
- `npm run build`
- `npm audit --audit-level=moderate`
- `git diff --check`
- exact-stage reviewed files
- `git diff --cached --check`
- deploy-source snapshot from `git checkout-index --all --prefix=<tmp>/`
- `gitleaks stdin` over staged added/modified diff
- `gitleaks dir <snapshot>` over non-git deploy-source snapshot
- custom source scan for internal names, local paths, credential shapes, generated-resource executable markers, manifest order, missing hrefs, and NotebookLM/privacy wording
- local route/resource smoke on a preview server
- CDP responsive check at mobile/tablet/desktop widths
- independent adversarial review after fixes
- cleanup preview/CDP processes and verify ports free

## NotebookLM/public-resource wording gate

Public resource flows should say users may upload only public this public AI library PDFs/Markdown/public resource URLs. They should explicitly forbid private notes, secrets, customer data, account screenshots, and completed workbook pages. If Video Overview is unavailable, suggest Audio Overview, briefing docs, study guides, or Q&A instead.
