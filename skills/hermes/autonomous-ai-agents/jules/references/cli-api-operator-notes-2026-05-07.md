# Jules CLI/API operator notes — 2026-05-07

Condensed lessons from user local machine Jules setup.

## What worked

- Official CLI package: `@google/jules`.
- `npx -y @google/jules --help` exposes the usable command surface.
- CLI login can succeed after Google/MFA is completed in the browser:
  - `npx -y @google/jules login`
  - `npx -y @google/jules login --no-launch-browser` prints a manual auth URL/code flow.
- Repo listing after login:
  - `npx -y @google/jules remote list --repo`
- Session listing:
  - `npx -y @google/jules remote list --session`
- Correct session creation syntax:
  - `npx -y @google/jules remote new --repo your-org/agent gateway --session "<prompt>"`

## Pitfall: similar command failed

This failed with `INVALID_ARGUMENT` even though help text showed it:

```bash
npx -y @google/jules new --repo your-org/agent gateway "<prompt>"
```

Use `remote new --session` for reliable delegated tasks.

## Pulling results

- Inspect/download result:
  - `npx -y @google/jules remote pull --session <SESSION_ID>`
- Applying locally exists but is higher risk:
  - `npx -y @google/jules remote pull --session <SESSION_ID> --apply`
- For user stack, do not `--apply` until coordinator has reviewed scope and target repo state.

## Browser/MFA operator notes

- Headless/isolated browser flows can hit Google trust gates.
- Use headed Chrome for Google auth/MFA.
- If launching CLI auth through a specific Chrome profile, a custom `BROWSER` wrapper can open the OAuth URL in that profile, but verify it actually receives the URL; if not, open the printed URL manually in the profile and redact token-bearing query params in logs.
- Do not preserve OAuth URLs with query strings; redact `client_id`, `state`, `code`, `scope`, `redirect_uri`, and `code_challenge` in outputs.

## REST API facts from official docs

- REST API is alpha.
- API key is created in Jules Settings; pass via `X-Goog-Api-Key`.
- Sources are GitHub repos already connected through the Jules web app; the API currently reads sources, not creates them.
- List sources:
  - `GET https://jules.googleapis.com/v1alpha/sources`
- Create session:
  - `POST https://jules.googleapis.com/v1alpha/sessions`
  - fields include `prompt`, `title`, `sourceContext.source`, `sourceContext.githubRepoContext.startingBranch`, `requirePlanApproval`, `automationMode`.
- Critical safety: API-created sessions may auto-approve plans unless `requirePlanApproval: true` is set.
- `automationMode: AUTO_CREATE_PR` can auto-create a PR when code changes are ready; use only after coordinator explicitly chooses that lane.

## user defaults

- Prefer CLI for basic login/list/session operations.
- Prefer REST API for controlled production workflows only after secure API-key handling is in place, because REST exposes `requirePlanApproval`.
- Treat Jules connected repo list as a live permission surface. If `remote list --repo` shows more repos than intended, classify as permission broadening and recommend tightening the GitHub App installation scope.
- For first `agent gateway` task, use plan-only root `AGENTS.md` bootstrap; no writes/branches/PR until coordinator reviews the plan.
