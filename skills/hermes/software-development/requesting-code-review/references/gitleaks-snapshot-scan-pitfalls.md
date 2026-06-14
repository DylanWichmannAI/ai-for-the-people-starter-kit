# Gitleaks snapshot scan pitfalls

Use this reference when verification copies a repo/source tree into a temporary snapshot and scans that snapshot before deploy, private push, or public visibility decisions.

## Durable lesson

`gitleaks detect --source <path>` can be misleading on plain snapshot directories that are not real git repositories. In the this public AI library website rerun, snapshot scans reported success but scanned 0 bytes/commits because the copied directories were not git repos. Independent review correctly treated those passes as invalid.

## Safer pattern

Use scan modes that match the target:

- Current git diff: `git diff --binary | gitleaks detect --pipe --redact=100`
- Git repository history/working tree: `gitleaks detect --source <repo> --redact=100`
- Plain deploy/source snapshot directory: `gitleaks dir <snapshot_dir> --redact=100`

## Required evidence

Do not accept a secret-scan PASS unless the report/log proves non-zero scope, for example:

- bytes scanned
- files scanned
- commits scanned
- findings count
- command/mode used

If the output says 0 bytes, 0 commits, or otherwise proves no effective scan, mark the gate invalid and rerun with the correct mode.

## Website launch use

For website source-visibility gates, keep the verdicts separate:

- served-site/browser checks
- deploy-source snapshot scan
- private Git candidate scan
- public GitHub visibility scan

A deploy-source `gitleaks dir` pass does not clean tracked archive docs for public GitHub. Public repo remains HOLD until archived old-pricing/internal-name material is sanitized/removed or repo visibility remains private.
