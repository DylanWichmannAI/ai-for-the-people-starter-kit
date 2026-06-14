# Digital Product Final Artifact Closeout — 2026-05-10

Session pattern from this public AI library v0.2 closeout after public storefront deploy.

## Trigger

Use when user says to finish everything outstanding after a digital product is already locally built and the storefront has been deployed, but final ZIPs / pilots / paid delivery gates remain.

## Key lesson

Separate **coordinator-executable leftovers** from **owner/buyer gates**:

- coordinator can rebuild template/founder-ready ZIPs, build current pilot ZIPs, validate exact artifacts, update validators, write closeout reports, commit source/report evidence, update handoffs/KB, and leave buyer-delivery gates closed.
- coordinator cannot complete human proof, receive payment, choose accounting/payment route, create real buyer metadata, obtain buyer acknowledgement, send public messages, or deliver a paid buyer ZIP without explicit user/buyer action.

## Proven closeout sequence

1. Re-audit current product repo state and scripts before touching artifacts.
2. Rebuild the founder-ready/template ZIP from current source.
3. Validate the exact ZIP with buyer/order expectations appropriate to a template release candidate.
4. If any human-pilot package predates current source, build a fresh current pilot ZIP rather than leaving a stale-pilot blocker.
5. Validate the pilot ZIP independently with its expected pilot buyer/order labels.
6. Run independent read-only release review after artifact validation.
7. If review finds referenced-but-missing buyer-facing files, add the files to source and update the validator to require them; then rebuild/revalidate.
8. Exact-stage source/docs/reports only. Do not stage `DIST/*.zip`, checksum sidecars, backup folders, local custody bundles, or `.bak` files unless user explicitly wants generated artifacts tracked.
9. Run staged path guard, `git diff --cached --check`, secret-shape scan, and exact-artifact validation again before commit.
10. Commit source/report evidence. If a later pilot ZIP/report is created after the main closeout commit, commit that report/evidence separately rather than mixing with generated ZIPs.
11. Update handoff and product KB with exact commit SHAs, ZIP paths, checksums, file counts, validation facts, and remaining owner/buyer gates.

## Evidence to record

For each ZIP:

- absolute ZIP path;
- sha256;
- file count;
- validator verdict;
- gitleaks result;
- broken link / forbidden entry / risky claim / secret-shape counts;
- whether the ZIP is template/founder-ready, pilot, or real paid-buyer delivery.

## Critical wording

Do not say “everything is done” without the qualifier. Say:

- “Product/source/website/package-prep side is closed.”
- “Remaining items are owner/buyer gates, not coordinator leftovers.”

## Gates that stay closed

- paid-buyer delivery ZIP until buyer metadata + payment + acknowledgement exist;
- payment/provider/DNS/accounting mutations;
- public email/DM/social sends;
- service/gateway restarts;
- unapproved generated artifact commits.
