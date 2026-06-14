# user profile-local Codex auth activation — 2026-05-05

## Situation

the user's local machine Agent Control Plane had Hermes standalone profiles such as `coordinatorverifier` with `config.yaml`, `SOUL.md`, and skills present, but verifier runs failed with:

```text
No Codex credentials stored. Run `hermes auth` to authenticate. Run `hermes model` to re-authenticate.
```

Root cause: Hermes profiles are isolated by `HERMES_HOME`. The default profile's Codex OAuth state does not automatically apply to `/path/to/your/workspace>/auth file`.

## Safe diagnosis

Use status-only commands; do not read auth files:

```bash
cd /path/to/your/workspace
hermes -p coordinatorverifier auth status openai-codex
hermes -p coordinatorverifier profile show coordinatorverifier  # or `hermes profile show coordinatorverifier` if outside profile scope
```

Safe metadata: profile exists, model/provider, `.env` present/missing, auth status logged in/out. Do not inspect `auth file` contents.

## Safe unblock

Run the profile-local model/auth flow:

```bash
cd /path/to/your/workspace
hermes -p coordinatorverifier model
```

In the interactive flow:
- select/keep OpenAI Codex;
- select/keep `gpt-5.5` if offered;
- complete official OpenAI Codex OAuth/device login in the browser;
- user handles password/2FA in the official browser only;
- do not paste tokens in chat or manually copy/read auth/session files.

Then verify:

```bash
hermes -p coordinatorverifier auth status openai-codex
hermes -p coordinatorverifier chat -q 'Return exactly: coordinatorVERIFIER_PROFILE_SMOKE_OK. Do not use tools. Do not include anything else.' -Q
```

Expected:

```text
openai-codex: logged in
coordinatorVERIFIER_PROFILE_SMOKE_OK
```

## Stop conditions

Stop if:
- OAuth/device login loops twice;
- the browser route is not official OpenAI/Codex login;
- any command asks to print/read/copy tokens, `auth file`, `.env`, cookies, browser DBs, or session files;
- smoke returns anything other than the exact marker;
- the proposed fix requires gateway/service/crons restart (not needed for profile auth).

## Lesson

When a named Hermes profile reports missing Codex credentials, do not assume global/default Hermes auth or GitHub auth applies. Re-auth the named profile via `hermes -p <profile> model` and verify with `auth status` plus a no-tool exact-marker smoke.
