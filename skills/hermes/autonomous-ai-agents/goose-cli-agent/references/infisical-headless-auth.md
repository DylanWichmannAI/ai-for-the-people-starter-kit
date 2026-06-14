# Infisical CLI — Headless Auth & Secret Retrieval

Infisical CLI v0.43.x supports non-interactive authentication when machine identity or service tokens are pre-configured. The standard `infisical login` TUI session expires and its cached token is encrypted with a vault passphrase.

## Quick Diagnosis

```bash
# Check current session state
infisical secrets --env=dev --projectId="<project-id>" 2>&1 | head -5
# → "No valid login session found, triggering login flow" = session expired
```

## Vault Passphrase Location

The passphrase for decrypting the cached login token is stored in:

```bash
cat ~/.infisical/infisical-config.json
# {"vaultBackendPassphrase": "UkhYb0ltVllzeA==", ...}
```

Decode: `echo "UkhYb0ltVllzeA==" | base64 -d` → plaintext passphrase.

The passphrase alone does **not** decrypt the backup files — those use AES-GCM with a key derived from the passphrase. The CLI handles this internally; manual decryption requires the Infisical key-derivation logic.

## Non-Interactive Auth Flags

`infisical login` supports headless methods (requires prior web-UI setup):

```bash
# Universal auth (machine identity)
infisical login \
  --method=universal-auth \
  --client-id="<client-id>" \
  --client-secret="<client-secret>"

# JWT / OIDC auth
infisical login \
  --method=oidc-auth \
  --jwt="<jwt-token>"

# Service token (legacy, still works)
infisical secrets get KIMI_API_KEY \
  --token="<service-token>" \
  --env=dev \
  --projectId="<project-id>"
```

## Encrypted Backup Files

Infisical caches secret backups under `~/.infisical/secrets-backup/` as JSON files with this structure:

```json
{
  "CipherText": "base64...",
  "Nonce": "base64...",
  "AuthTag": "base64..."
}
```

These are encrypted with the vault passphrase and readable **only** by the Infisical CLI when the session is active.

## Infisical Agent (Daemon Mode)

For CI/CD or long-running processes, the agent streams secrets to files/env:

```bash
infisical agent --config=agent-config.yaml
```

Agent config template:
```yaml
infisical:
  address: https://app.infisical.com/api
auth:
  type: universal-auth
  config:
    client-id: <client-id>
    client-secret: <client-secret>
sinks:
  - type: file
    config:
      path: /tmp/secrets.env
      format: dotenv
```

## Project ID

Most secret commands require `--projectId` if the project was never initialized with `infisical init`:

```bash
infisical secrets --env=dev --projectId="b5d75250-d63a-4515-a59d-c102018482e2"
```

## Recovery Workflow When Session Expires

1. Check `~/.infisical/infisical-config.json` for vault passphrase
2. Try `INFISICAL_VAULT_FILE_PASSPHRASE="<passphrase>" infisical secrets ...`
3. If still expired, the cached token is dead — user must run `infisical login` once in a local terminal
4. After login, non-interactive `infisical secrets` commands work again

## Pitfalls

- **No `--non-interactive` flag** in `infisical secrets` — the command itself is non-interactive, but auth may trigger a TUI if the session is missing.
- **Machine identity must be created in the Infisical web UI first** — the CLI cannot create identities; it only consumes them.
- **Service tokens are project-scoped** — a token for project A cannot read project B secrets.
- **EU vs US region** — use `--domain=https://eu.infisical.com/api` or `INFISICAL_API_URL` for EU-hosted projects.
