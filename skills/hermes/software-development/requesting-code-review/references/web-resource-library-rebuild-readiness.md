# Web Resource Library Rebuild Readiness

Use this when user asks to rebuild a public-facing website into an overview/resource hub with downloadable books, workbooks, prompt packs, checklists, maps, or similar free/lead-magnet materials.

## Verdict split

Session example: `references/dwai-resource-library-notebooklm-closeout-2026-06-13.md` captures the this public AI library resource-library + NotebookLM/video-learning closeout pattern.

Do not collapse everything into one PASS.

- **Local/source PASS** — source builds locally, resource files exist, links resolve, security scan passes, no stale copy remains.
- **Pilot PASS/HOLD** — beginner/user can download/read/use the materials and complete the intended first workflow.
- **Public launch PASS/HOLD** — production/custom domain, redirects, SEO, accessibility, mobile, and actual served downloads are verified.
- **Paid conversion PASS/HOLD** — paid enquiry/sales path is transparent, bounded, and backed by pilot evidence.

If final checks could not be rerun after fixes, return **HOLD**, not “basically done.”

## Required resource checks

- Generate individual downloadable files; do not create a ZIP unless user explicitly asks for one.
- Validate every referenced `/resources/...` href maps to an existing file.
- Confirm a manifest/readme matches generated files, sizes, and checksums if present.
- Check PDFs/HTML/MD/TXT all exist for the intended resource types.
- For generated book/library sites, verify the generator source and generated outputs agree on the current framing, title, section names, resource slugs, and route anchors. Search both `scripts/` and `public/resources/` for stale language, not only app components.
- If the beginner-first order matters, check it in every surface, not only the homepage. For this public AI library/AI for the People beginner resources, verify the homepage cards, resource-page grid, first-download section, manifest, and resource README all agree on the first three downloads: 20-Minute AI Starter Workflow → Full AI for the People Book → Owner Approval Checklist.
- If an offer is reframed from a small workflow/resource pack into a full beginner-to-builder curriculum, explicitly verify the deliverable depth: chapter count/outline, runnable beginner-safe examples, path-map/checklist/workbook coverage, and paid-help copy positioned after the free value.
- For document-tutor learning flows, include a buyer-safe NotebookLM section: upload only public/site downloads or copied public resource URLs; do not upload private notes, secrets, customer data, screenshots with account/accounting details, or filled-in workbook pages; use Video Overview when available, otherwise Audio Overview, briefing docs, study guides, and Q&A.
- Scan generated PDFs/HTML/MD/TXT for local absolute paths, repo internals, `.hermes`, `local-file URL: `, credentials, tokens, and stale offer language.
- Generated HTML must not contain script/event-handler surprises (`<script>`, `javascript:`, `onload=`, `onerror=`) unless deliberately required and reviewed.

## Website-specific blockers

- **JS loader hides content** — marketing/resource pages must be visible by default. A loader may be an overlay, but main content must not be `opacity:0` until client JS/animation completes.
- **Mobile menu hidden only visually** — if a closed overlay uses `opacity-0 pointer-events-none`, also make links inaccessible with `aria-hidden`, `tabIndex={-1}`, and appropriate `aria-expanded`/`aria-controls` on the button.
- **Tablet nav cram** — if desktop nav has many links + CTA, keep hamburger until `lg` or prove no clipping at 768–900px.
- **Stale routes/anchors** — remove or redirect old product/offering names (`/blueprint`, `/big-blueprint`, old anchors) to current sections so old copy does not leak through route maps.
- **Small-screen CTA overflow** — long email CTAs should be shortened or made `w-full justify-center` on mobile.

## Copy and safety gates

- Public site = overview/shop window; downloads = actual value.
- Free resources first; paid Studio/help second.
- Paid enquiry copy must say what happens after email, what user needs, what the user receives, and what is not included.
- Do not imply checkout, credential custody, ownerless automation, or unattended risky actions.
- Put sensitive-info warnings near copyable prompts, not only in legal/privacy pages.
- Owner gates must cover money, credentials, public posting, deleting, account changes, deployments, medical/legal/financial/regulated claims, and customer/private data.

## Deterministic checks to run

```bash
python3 scripts/generate_dwai_resources.py
npm run typecheck
npm run build
npm audit --audit-level=high
git diff --check
```

Then run or script:

- href/resource existence check for all app/component/resource links;
- local server smoke for `/`, main resource page, Studio page, legal pages, and representative downloads;
- verify preview-server readiness with the actual listener/PID (`lsof -nP -iTCP:<port> -sTCP:LISTEN`) before and after smoke; duplicate `Local:` watch notifications are hints, not proof of multiple live servers;
- responsive check at mobile/tablet/desktop widths for overflow and hidden-content issues;
- secret scan over the current diff and a source snapshot that excludes ignored caches;
- stale-copy scan for old offer names and internal-only language.

## Deployment boundary

A local/source PASS is not permission to push, deploy, or mutate a provider. For the user's sites, keep the final verdict explicit: `Local rebuild: PASS`; `Public launch: HOLD until user approves deploy/push/provider mutation`. Website “push” means publish/deploy to user, but the agent must still avoid Git/GitHub/provider mutation unless user explicitly asks for that step.

Separate these verdicts in final reports:

- **Served/local site** — local browser/routes/resources/mobile pass.
- **Deploy-source candidate** — source tree can be built/deployed privately without ignored caches or local junk.
- **Private repo/push** — repo remains private; exact-stage only reviewed source/generated public assets.
- **Public GitHub visibility** — separate HOLD unless tracked archives/docs have been reviewed for stale offers, payment language, private/internal process, and old product drafts. A clean generated `public/resources/` set does not make the whole repo public-safe if tracked `docs/` archives still carry historical launch/payment/copy drafts.

## Dependency audit rule

If `npm audit --audit-level=high` fails on the framework itself (for example Next.js), update to the patched version, update lockfile, then rerun audit/typecheck/build. Do not call it a build problem unless build still fails after the dependency update.
