# GitHub App Scope Tightening — user/Jules 2026-05-07

## Trigger

Use this when Jules already works but repository access is broader than the safe selected-repo allowlist.

## Observed state

Jules CLI was authenticated and could operate repositories via:

```bash
npx -y @google/jules remote list --repo
npx -y @google/jules remote list --session
npx -y @google/jules remote new --repo your-org/agent gateway --session "<prompt>"
```

`your-org/agent gateway` was connected and usable, but Jules listed many repos including historical/decommissioned or higher-risk repos. Treat this as a security hygiene issue: Jules works, but app scope should be reduced before broad use.

## API route pitfall

Attempting to inspect GitHub App installations with the normal `gh` token failed:

```bash
gh api /user/installations?per_page=100
```

Observed result:

```text
HTTP 403: You must authenticate with an access token authorized to a GitHub App in order to list installations
```

Do not keep hammering GitHub API after this. Switch to the GitHub App browser UI.

## Browser UI route

Open the Google Labs Jules GitHub App install/settings flow in the same Chrome profile used for the Jules/Google auth lane:

```bash
open -na "Google Chrome" --args \
  --user-data-dir=/tmp/hermes-jules-admin-live-headed-1778161704907 \
  --profile-directory=Default \
  --no-first-run \
  --no-default-browser-check \
  https://github.com/apps/google-labs-jules/installations/select_target
```

Then activate Chrome:

```bash
osascript -e 'tell application "Google Chrome" to activate'
```

If GitHub shows login/passkey/MFA, stop for user. coordinator should not ask user to choose repos manually unless the UI forces it; user handles only human auth/security gates, then coordinator resumes repo selection.

Mac automation pitfall: clicking the GitHub Mobile confirmation button from AppleScript/System Events can trigger macOS Accessibility permission prompts (for `python3.11`/`osascript`) or fail with `not allowed assistive access (-25211)`. Do not bypass or retry-loop. If assistive access is unavailable, park the lane and ask user to manually click the visible GitHub button / approve on phone next time he is present; continue only with non-interactive safe work.

## Safe default allowlist

For the current agent gateway pilot, reduce Jules to selected repositories only:

- keep: `your-org/agent gateway`
- keep: `your-org/codex-github-hygiene-project`
- park unless explicitly needed: `your-org/hermes`
- remove/park: `legacy agent`, website repos, config repos, test repos, broad workspace repos

## Verification after tightening

Run:

```bash
npx -y @google/jules remote list --repo
```

Expected: only the safe allowlist appears. If broad repos still appear, do not launch more Jules work except tiny plan-only tests; return to the GitHub App settings gate.

## Operator doctrine

user is non-dev and should not be the Jules operator. coordinator operates Jules through CLI/API/browser after auth gates. user only handles Google/GitHub MFA, passkeys, CAPTCHA/security prompts, and explicit repo-scope authorization when required.
