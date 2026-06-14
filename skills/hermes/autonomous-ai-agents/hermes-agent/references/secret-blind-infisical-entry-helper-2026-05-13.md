# Secret-Blind Infisical Entry Helper Pattern — 2026-05-13

## Why this exists

For user buyer/operator setups, agents should automate safe setup work but must not see raw secrets. Documentation alone is not enough; provide a local helper pattern where the owner types the value into a hidden terminal prompt and the agent receives only status.

## Pattern

1. Agent prepares only non-secret metadata:
   - secret name
   - Infisical path
   - environment
   - purpose
2. Owner opens a local terminal.
3. Owner runs an approved helper script.
4. Helper reads the secret with `read -rs` so it is not echoed.
5. Helper writes the value to a private temp file with restrictive permissions.
6. Helper calls `infisical secrets set <NAME> --path <PATH> --env <ENV> --file <TEMPFILE>`.
7. Helper removes the temp file on exit.
8. Agent verifies by name/status only, never by printing or retrieving the raw value.

## Script safety requirements

A secret-blind setter helper should:

- use `set -euo pipefail`;
- require explicit `--name`, `--path`, and `--purpose` arguments;
- default environment to `dev` or a safe explicit value;
- reject names that look malformed;
- reject broad/root paths unless explicitly intended;
- prompt twice and compare values;
- never pass secret values through argv;
- never print the secret;
- use `mktemp`, `chmod 600`, and `trap cleanup EXIT`;
- run `infisical secrets set ... --file <tempfile>`;
- return status-only success/failure;
- support `--help` without touching Infisical.

## Validation

Before shipping such a helper in buyer/operator docs:

```bash
bash -n path/to/infisical-secret-set-blind.sh
path/to/infisical-secret-set-blind.sh --help >/tmp/helper-help.txt
```

Then run high-confidence secret-shape scans over docs/scripts and verify no dummy value was committed.

## Gates

Still require owner presence for:

- first raw secret entry when no blind capture exists;
- MFA/CAPTCHA/passkeys;
- payment/billing;
- legal identity/ToS consent;
- broad OAuth/provider approvals;
- public/destructive actions.

## Pitfall

Do not claim “Infisical-ready” as operational if the pack only tells users not to paste secrets. A buyer/operator setup should include an actual blind-entry route or clearly label the feature as manual/incomplete.
