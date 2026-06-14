# Public starter-kit repo release gate — 2026-06-13

Use when user asks coordinator/Hermes to build or verify a public starter-kit / workbook / beginner AI resource repo that may become public GitHub.

## Pattern that passed

Separate the public surfaces:

1. **Website/book repo** — overview pages and downloadable public resources.
2. **Starter-kit repo** — cloneable hands-on workbook/toolbox: docs, tracks, templates, examples, optional public Hermes skills, installer scripts, and deterministic verification.

This keeps the website simple and stops beginners from needing Hermes/agent automation on day one.

## Required verdict split

Do not collapse into “ready”:

- `LOCAL/SOURCE PASS/HOLD`
- `PILOT PASS/HOLD`
- `GENERAL PUBLIC LAUNCH PASS/HOLD`
- `PUBLIC GITHUB PASS/HOLD`
- `PAID CONVERSION PASS/HOLD`

A public-safe repo can still be HOLD for owner-approved push/publication, website linking, social announcement, deploy, pilot recruitment, pricing, payment, or legal/privacy review.

## Deterministic checks

Run these before calling source ready:

```bash
scripts/verify.sh
git status --short --branch
gitleaks detect --source . --no-banner --redact --exit-code 1
```

Also verify a clean local clone, because a dirty working tree can mask CI/public failures:

```bash
repo="$PWD"
tmp_clone_parent="$(mktemp -d /tmp/dwai-starter-clean-clone.XXXXXX)"
trap 'rm -rf "$tmp_clone_parent"' EXIT
git clone --quiet "$repo" "$tmp_clone_parent/repo"
cd "$tmp_clone_parent/repo"
scripts/verify.sh
git status --short
```

If the repo ships a project generator, smoke test:

- normal create;
- overwrite refusal;
- invalid slug refusal;
- path traversal refusal (`../escaped`, `a/b`, `.hidden`, uppercase, underscore, empty string).

Use a strict slug policy such as:

```bash
^[a-z0-9][a-z0-9-]*$
```

## Public-copy scanner lessons

- Do not commit user/private stack names into public content.
- Avoid scanner regexes that contain private literal names and then skip themselves as a permanent workaround.
- Prefer generic public-safe terms in committed scanners: `/path/to/your/workspace `local-file URL: `, `auth file`, credential-shaped values, and optional local `.public-copy-extra-blocklist` for private local-only terms.
- For dry-runs, capture output in memory or use `mktemp` + cleanup; do not write fixed `/tmp` files containing absolute local paths.
- If resources include PDFs/HTML/Markdown, update all derived formats and manifest hashes after text fixes.
- Use `pdftotext` when available to scan generated PDFs for public-copy leaks.

## Curriculum/product readiness lessons

Starter-kit lessons should be literal enough for a novice:

- exact first action;
- copy/paste prompt;
- expected visible artifact filename;
- example input/output;
- PASS/HOLD/FIX review rubric;
- owner gates before risky actions;
- next file/path to open.

Thin track files with only headings are HOLD. Align docs, templates, examples, and scripts so a generated project contains the same required files the lesson names.

## Approval phrase pattern

When source is ready but publication is owner-gated, give user a precise approval phrase, scoped narrowly. Example:

```text
Approve public GitHub publication of /ABSOLUTE/REPO/PATH from commit <sha> as a new public repo named <repo-name>. No deploy, website linking, social posting, payment, pricing, or paid-conversion actions are approved.
```

Private-first variant:

```text
Approve private GitHub push of /ABSOLUTE/REPO/PATH from commit <sha> to a private repo named <repo-name>. No public visibility, deploy, website linking, social posting, payment, pricing, or paid-conversion actions are approved.
```
