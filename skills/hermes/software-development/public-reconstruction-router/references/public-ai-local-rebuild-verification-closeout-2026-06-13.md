# this public AI library local rebuild verification closeout — 2026-06-13

Use this as the verification pattern when user asks for a this public AI library/public-site local rebuild, resource-library expansion, or pre-deploy closeout.

## Durable lessons

- Treat background server readiness alerts as hints only. Verify real listeners/processes before trusting them, especially if duplicate `npm run start -- -p 3050` alerts arrive.
- After local smoke, clean up the preview server and confirm the port is free before finalizing.
- Split verdicts explicitly:
  - `Local/source rebuild: PASS` when source, build, local routes, downloads, security, and mobile checks pass.
  - `Public deploy/launch: HOLD` until user explicitly approves push/deploy/provider mutation.
  - `General public / paid conversion: HOLD` until real pilot or owner launch gate evidence exists.
- Include mobile width `320px` in layout verification. A desktop/tablet pass can still hide tiny horizontal overflow.
- Watch for fixed 3-column statistic/card grids at 320px. Safer pattern: `grid-cols-1 sm:grid-cols-3` unless content has been proven to fit.
- For downloadable/generated public resources, verify actual file existence and smoke download URLs, not just manifest generation.
- Scan rendered/generated public content for private stack/persona leaks. Keep real public platform names when useful, but translate user roles into public language.
- Run secret scans on both current diff and clean/generated source snapshot when public resources are generated.

## Closeout checklist

1. Confirm no unapproved mutation happened: no commit, no push, no deploy, no provider/account/DNS changes.
2. Verify generator syntax and deterministic output.
3. Run typecheck and production build.
4. Run package audit at high severity or above.
5. Run whitespace/diff hygiene.
6. Run secret scan on diff and relevant source/generated snapshot.
7. Verify manifest/download paths exist.
8. Start a local preview server on loopback only.
9. Smoke key routes and redirect routes.
10. Smoke downloadable resources.
11. Run Chrome/CDP or equivalent layout checks at `320`, `375`, `768`, and `1024` widths for key pages.
12. Confirm no horizontal overflow, main content visible, and closed mobile menu links are not focusable.
13. Stop the preview server and verify the port is free.
14. Return terse PASS/HOLD with exact remaining approval gates.

## Example final verdict shape

```markdown
## PASS / HOLD

Local/source rebuild: PASS.
Local served-site smoke: PASS.
Private commit candidate: PASS pending user approval.
Public deploy/launch: HOLD until user approves deploy/push/provider mutation.
General public / paid conversion: HOLD until pilot/owner launch gate.

Verified:
- typecheck/build/audit
- secret scans
- route/download smoke
- mobile widths 320/375/768/1024
- preview server stopped and port free
```
