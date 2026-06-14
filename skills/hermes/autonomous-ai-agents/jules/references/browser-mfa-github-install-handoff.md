# Jules browser MFA + GitHub app install handoff

Session-derived notes from the user's local machine Jules setup lane (2026-05-07). Use when Jules auth or GitHub connection is being completed through a real browser/profile.

## What worked

- Google/Jules auth was successful only after using a headed real Chrome profile and leaving it open for the user's MFA/manual control.
- Working profile pattern:
  - launch Chrome with an isolated user data dir such as `/tmp/hermes-jules-admin-live-headed-<id>`;
  - navigate to `https://jules.google.com/session`;
  - stop at Google MFA/passkey/security prompt;
  - user completes MFA in the visible Chrome window;
  - preserve the profile/window instead of letting Playwright close it.
- A hold-open Playwright script can classify the page and then wait forever so Chrome stays available. It should print redacted state only, e.g. `JULES_WINDOW_OPEN_AUTH_SESSION_PRESENT`, `has_configure_repo`, `has_recent_sessions`.
- If Playwright/browser automation closes too soon, reopen real Chrome manually with the same profile:

```bash
open -na "Google Chrome" --args \
  --user-data-dir=/tmp/hermes-jules-admin-live-headed-<id> \
  --profile-directory=Default \
  --no-first-run \
  --no-default-browser-check \
  https://jules.google.com/session
```

## Current GitHub app fact

- Jules GitHub app slug observed: `google-labs-jules`.
- Install/select-target URL pattern:
  - `https://github.com/apps/google-labs-jules/installations/select_target`
- Use this only as a navigation aid. Do not approve broad permissions automatically.

## Safe verification signals

Authenticated Jules page signals:

- `jules.google.com/session`
- `Recent sessions`
- `Configure repo`
- `has_sign_in_google:false`
- repos/org names visible in the Jules UI

GitHub app install gate signals:

- `Sign in to GitHub` tab after opening `google-labs-jules` install/select-target URL;
- after GitHub login, user must choose account/org, then **Only select repositories**.

## user safe install rule

For first agent gateway pilot:

1. Choose `your-org`.
2. Choose **Only select repositories**.
3. Select only `agent gateway`.
4. Save/install.
5. Do not choose all repositories.

If later `jules remote list --repo` shows many user repos, treat that as broader-than-intended GitHub App scope. Jules may still function, but coordinator should recommend tightening the app installation before broad delegation.

## First safe pilot after install

- Repo: `your-org/agent gateway`.
- Base: `main`.
- Confirmed during session: repo is private and root `AGENTS.md` was missing on `main`.
- First Jules task should be docs/guardrails only:
  - add root `AGENTS.md`;
  - optionally add `docs/JULES-SAFETY-PILOT.md`;
  - draft PR only;
  - no secrets, runtime config, crons, LaunchAgents, services, gateway changes, PR merges, visibility/settings changes.

## GitHub Confirm Access / macOS automation gate

When opening `https://github.com/apps/google-labs-jules/installations/select_target`, GitHub may redirect to an existing installation settings page such as:

```text
https://github.com/settings/installations/<id>
```

A page titled **Confirm access** with **Use GitHub Mobile** is a GitHub security/MFA gate, not a normal app-permission confirmation. Stop for user if it requires phone approval.

If coordinator tries to click the page via AppleScript/System Events, macOS may show:

```text
"python3.11" wants access to control "System Events"
```

This is also a human security gate. Do not keep retry-clicking. Ask user either to click **Allow** and then approve GitHub Mobile, or to deny automation and manually click **Use GitHub Mobile**. Resume only after user says done.

## Pitfalls

- Do not close the browser after user completes MFA; keeping the visible Chrome window/profile alive is part of the task.
- Do not run cleanup/terminate-profile scripts or spawn throwaway auth profiles after user has logged in. Reuse the existing visible Chrome window/tab or the same persistent user-data-dir.
- Do not retry credential update/compare loops once password has passed and the blocker is MFA.
- Do not attach broad GitHub app access. Selected repo only unless user explicitly authorizes broader scope.
- Do not preserve token-bearing auth URLs or query strings in reports/logs; redact them.
- AppleScript/Chrome UI probes can hang; use timeouts and sanitize URLs before printing.
- AppleScript UI clicks may trigger macOS Accessibility/System Events prompts; classify them as human gates, not automation failures.
