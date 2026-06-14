# HTML View Packets for Agent Project Containers — 2026-05-24

## Source context

user asked coordinator to preserve WhatsApp/OpenWA community research in a Desktop folder and then asked whether `.html` files may be better than `.md` files for agent-tech applications.

Session output pattern that worked:

- canonical editable project folder stayed on Desktop;
- Markdown/plain structured files preserved the source of truth;
- a generated static HTML file served as a visual/browser-operable view packet;
- the parent `00-README.md` linked the packet;
- the live handoff recorded where the packet lives and the MD+HTML rule.

## Durable verdict

HTML is useful for agent-tech, but not as a universal Markdown replacement.

Recommended rule:

```text
Markdown/plain data = canonical source of truth.
Generated static HTML = view packet / dashboard / browser-operable artifact.
If they disagree, Markdown/plain source wins.
```

Short user wording:

```text
.md = brain
.html = dashboard
```

## Use Markdown/plain structured data for

- skills;
- memories;
- handoffs;
- prompts;
- canonical reports;
- source notes;
- audit logs;
- RAG/source chunks;
- git-reviewed project records;
- machine-readable data in `.json`, `.yaml`, or `.csv`.

## Generate static HTML view packets for

- client-facing dossiers;
- visual decision trees;
- dashboards/status pages;
- browser-agent workflows;
- interactive QA/review reports;
- citation/timeline browsers;
- packaged single-file artifacts user can open quickly;
- research packets where navigation, anchors, tables, or visual hierarchy matter.

## Recommended project packet shape

```text
PROJECT-FOLDER/
  00-README.md
  CONTEXT.md
  REPORTS/
    research-report.md
  RESEARCH/
    sources.md
    evidence.json
  DELIVERABLES/
    client-message.md
  VIEW-PACKETS/
    research-report.html
```

For smaller packets, the HTML file can live directly in the contained packet folder if `00-README.md` clearly labels it as a generated view artifact.

## HTML packet requirements

Default security posture:

1. Static HTML by default.
2. No JavaScript unless there is a real interaction need.
3. If JavaScript exists, no network calls by default.
4. No external CDN assets by default.
5. No credentials, secrets, cookies, tokens, raw private client data, or auth material.
6. Stable section IDs for major headings.
7. Semantic tags where practical: `<main>`, `<article>`, `<section>`, `<nav>`, `<aside>`, `<time>`, `<table>`, `<details>`.
8. Table of contents with anchor links.
9. Link back to canonical Markdown using `rel="alternate"` when practical.
10. JSON-LD metadata is allowed for title/date/project/source/provenance.
11. Validate or at least sanity-check client-facing HTML before final delivery.
12. Treat generated HTML as disposable/regeneratable.

## Verification checklist

When creating an HTML view packet, verify:

- expected files exist;
- canonical Markdown/plain data exists;
- JSON files parse if present;
- HTML starts with `<!doctype html>`;
- expected anchors/section IDs are present;
- no external `<script src=...>` exists unless explicitly approved;
- inline scripts are absent except optional JSON-LD metadata;
- parent `00-README.md` links the packet;
- handoff records the packet path and source-of-truth rule.

## Pitfalls

- Do not manually maintain two truths. If `.md` and `.html` are both hand-edited, they will drift.
- Do not use HTML as the default memory/skill/handoff format; raw HTML is noisier for LLM context and git review.
- Do not embed secrets or raw private data into view packets just because they are local files.
- Do not add JavaScript for aesthetics; static HTML is enough for most coordinator project packets.
- Do not ZIP active editable packets unless user explicitly asks for a frozen delivery artifact.
