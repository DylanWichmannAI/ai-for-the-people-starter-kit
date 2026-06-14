# Infisical-backed browser auth delegation

Session lesson: user expects coordinator/Hermes to use credentials that he has deliberately stored in Infisical when the active outcome requires logging into a service on his behalf. Do not stop at “please log in manually” until credential availability has been checked and a safe automated attempt has been made.

## Safe sequence

1. Confirm the user explicitly intends agent-side login or the active task clearly requires it and the user says credentials are in Infisical.
2. Locate the linked Infisical project without dumping values:
   - `command -v infisical && infisical --version`
   - inspect `.infisical.json` only for project linkage if needed.
   - list secret names with `infisical secrets --recursive --env <env> --output json --silent` through a small script that prints keys/names only, never values.
3. Retrieve candidate secret values only inside the subprocess that will use them. Do not print, persist, echo, log, or write them to files.
4. Browser-login attempt rules:
   - use an isolated browser profile unless the user explicitly authorizes a real desktop profile;
   - do not scrape cookies, token stores, password managers, Chrome auth DBs, passkeys, or MFA state;
   - submit each stored credential at most once per account unless the user explicitly authorizes retry;
   - stop at MFA, passkey, CAPTCHA, security challenge, app trust warning, wrong-password result, or broad OAuth permission page.
5. If OAuth/GitHub app authorization appears, inspect the page first and prefer selected-repo access. Do not approve all-repo/broad access unless user explicitly authorizes that scope.
6. Report only redacted account identifiers (`ad***@domain`, `dg***@domain`) and sanitized states (`WRONG_PASSWORD`, `MFA_OR_SECURITY_GATE`, `READY_CONNECTED`).

## Infisical command patterns

List names only:

```bash
infisical secrets --recursive --env dev --output json --silent
```

Retrieve value in-process only:

```python
import subprocess, json
raw = subprocess.run([
  'infisical', 'secrets', 'get', secret_name,
  '--env', 'dev', '--output', 'json', '--silent'
], cwd=project_dir, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=45, check=True).stdout
value = json.loads(raw)[0]['secretValue']
```

Safe operator update pattern when a stored password is stale:

```bash
cd /path/to/your/workspace
read -s GOOGLE_PASS
infisical secrets set 'Google_ID_admin@your-domain.example='"$GOOGLE_PASS" --env dev --silent
unset GOOGLE_PASS
```

## Pitfall from 2026-05-07

Jules/Google login via Hermes browser worked mechanically, and Infisical retrieval worked. The first stored Google secrets were rejected by Google as wrong/stale after one safe attempt per account. The correct gate was not “agent cannot use logins”; it was “Infisical credential values may be stale, and Google may still require passkey/MFA after password acceptance.”

If user says the password is correct, do not argue or retry-loop. Run a local hidden compare that prints only `MATCH`/`MISMATCH` and never prints values. If it returns `MISMATCH`, root cause is stale Infisical state or a setter/update path problem. Use a synthetic non-secret Infisical setter smoke before blaming user again.

After the hidden setter was validated with synthetic non-secret values, the current admin value reached Google `2-Step Verification` with prompt to approve in Gmail on Apple iPhone 16 Pro Max. That means the password/Infisical lane was good enough and the blocker became `MFA_GATE`, not password failure.

Operator rule for this class: password accepted → MFA gate → park the lane unless user is ready to approve the prompt immediately. Do not keep the chat stuck in compare/update/retry circles while other backlog accumulates.\n\n### Manual MFA browser handoff lesson\n\nFor Google/Jules-style MFA, a successful automation run can still be lost if the controlled browser closes immediately after MFA. When user asks to complete MFA manually, leave a visible **native Chrome** window open with the same isolated user-data-dir/profile and stop controlling it. Prefer `open -na \"Google Chrome\" --args --user-data-dir=<isolated-profile> --profile-directory=Default --no-first-run --no-default-browser-check <target-url>` on macOS, then activate Chrome. Do not use a Playwright “hold open” controller as the handoff surface if user wants manual sign-in/MFA; automation-controlled windows may close with the script or hit trust warnings. After user says he is done, verify state without extracting cookies/tokens and continue only to the next explicit OAuth/GitHub/repo-scope gate.\n\nIf headless browser login hits Google’s “browser doesn’t support JavaScript / JavaScript turned off” trust rejection, classify it as `BROWSER_TRUST_GATE` and switch to headed real Chrome/native handoff instead of retrying headless.\n\nFor the user's local machine governance project, the current helper/docs live at:
- `/path/to/your/workspace
- `/path/to/your/workspace
- `/path/to/your/workspace
