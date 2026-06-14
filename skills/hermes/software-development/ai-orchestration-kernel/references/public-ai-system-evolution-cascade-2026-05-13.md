# this public AI library System Evolution Cascade — 2026-05-13

## When this applies

Use this reference when user asks to “update everything,” recover after a credits cutoff, keep the website/product current with the real operator system, or when a material internal operator-system change affects the buyer/public promise.

## Reusable pattern

Material operator-system changes must trigger a cascade review, not just an internal report.

Check whether the change affects:

- buyer/product docs;
- public website copy;
- Hermes/operator profile or skill doctrine;
- workspace templates such as `REPORTS/` or `REVIEW-QUEUE/`;
- validation checklists;
- changelog/version ledger;
- morning/readiness reports;
- owner gates and red-line wording.

Use buyer-safe terms only:

- AI Operator
- local operator system
- operator layer
- Operator Core
- local reports
- owner review queue
- owner gates

Avoid buyer/public exposure of internal assistant names, private paths, raw logs, or internal stack names.

## Implementation shape that worked

1. Patch product docs in the existing update/evolution section rather than creating a random new folder.
2. Add or update buyer-local `REPORTS/` and `REVIEW-QUEUE/` workspace template folders when scheduled/manual checks need a visible quiet landing zone.
3. Update Hermes starter profile/skill so the operator actually reads reports, review queue, and cascade docs; do not only update README copy.
4. Update public website copy with buyer-safe language and verify production routes after push.
5. Add a control-repo registry/report/prompt so the rule becomes source-of-truth, not just chat memory.
6. Wire future platform-intel/currentness prompts to classify whether a product/website cascade is needed.
7. Keep recurring cron output local by default. If user asks for one user-facing morning report, schedule it once and avoid collisions with existing jobs.

## Verification pattern

Run both broad and changed-scope hygiene, but classify old external-repo noise correctly.

Minimum checks:

```text
git status --short --branch
git diff --stat
git diff --check
buyer/public internal-name scan
high-confidence secret-shape scan
changed-file gitleaks scan
production URL 200 + new-copy needle checks
forbidden public-name needle checks
repo status clean/aligned after push
```

If full control-repo `gitleaks --no-git` flags old mirrored external repository fixtures, classify by path/rule with redaction and do not confuse it with the changed-file result. Do not print secret values.

## One-shot morning report pitfall

Do not schedule a one-shot user-facing report at the exact same minute as an existing daily cron. Move it by 5–10 minutes to avoid scheduler collision/backlog. Keep recurring jobs `deliver: local`; use `deliver: origin` only for the explicitly requested one-shot user-facing report.

## Session proof points

2026-05-13 successful pattern:

- product commit `e5522e4`: local report queue and cascade updates;
- website commit `87e6f12`: local report/review queue public copy;
- control commit `ab3f247`: cascade governance and closeout report;
- buyer pack file count verified as `252`;
- changed-file gitleaks clean;
- live routes verified `200` with new copy and forbidden public names absent;
- one-shot family pilot pilot readiness report scheduled for `07:40` after avoiding `07:30` platform-intel collision.
