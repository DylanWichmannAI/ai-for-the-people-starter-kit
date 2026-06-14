# Gmail Read-Only OAuth Lane — user 2026-05-29

## Trigger

Use this when user approves the Gmail calm-inbox/read-only digest lane or says to start Gmail read-only OAuth.

## Durable lesson

The Google Workspace skill claimed `--services` support, but the setup script did not originally implement it. The script now supports:

```bash
python /path/to/your/workspace \
  --auth-url --services gmail-readonly
```

This should request only:

```text
https://www.googleapis.com/auth/gmail.readonly
```

Do **not** use the default full Workspace OAuth scope set when the requested lane is Gmail read-only.

## Safe flow

1. Run `--check` first.
2. If no token exists, reuse the stored Desktop OAuth client if present at:
   `/path/to/your/workspace
3. Run `--client-secret` against that file if needed.
4. Generate the read-only URL:
   ```bash
   python /path/to/your/workspace \
     --auth-url --services gmail-readonly
   ```
5. Save the final Google URL only to:
   `/path/to/your/workspace
6. `chmod 600` both:
   - `/path/to/your/workspace
   - `/path/to/your/workspace
7. Send user the link and tell him:
   - approve it;
   - `localhost:1` failing is expected;
   - paste the entire browser address bar URL back.
8. Exchange the returned URL/code with `--auth-code`.
9. Immediately tighten token permissions if the token was created/refreshed:
   ```bash
   chmod 600 /path/to/your/workspace
   ```
   The setup script may leave the token at `0644`; treat the refresh token as credential material.
10. Verify with `--check` before first Gmail read.

## Pitfalls

- The setup script can print dependency-install warnings before the auth URL. Extract the actual `https://accounts.google.com/...` URL before saving/sending. Do not send warning noise as the OAuth URL.
- If the OAuth URL contains more than `gmail.readonly` scope for this lane, stop and regenerate with `--services gmail-readonly`.
- Never ask user to paste raw Google credentials or tokens into chat. The returned localhost redirect URL/code is expected OAuth flow material; raw client secrets/API keys are not.
- Never send email or modify labels from this lane. Read-only digest means read/search/get only.
