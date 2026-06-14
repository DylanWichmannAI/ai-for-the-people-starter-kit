# Local Lockdown Preservation Pattern — 2026-05-08

## Trigger

Use when a security/lockdown operation changes live-adjacent local source/config and user wants the change preserved without broad staging, pushing, or exposing secrets.

Session source: local machine strict lockdown follow-up. coordinator had already cut public ingress and loopback-bound services, then needed to preserve the source changes safely.

## Pattern

### 1. Classify dirty state before staging

Separate:

- reviewed lockdown source patch;
- generated reports/digests;
- local security config (`.cloudflared/config.yml`, firewall/tunnel files);
- handoff/security reports;
- secret/session/runtime files;
- source patches in non-git folders.

Do not use `git add .`.

### 2. Preserve tracked repo source with exact staging

For a tracked repo like `.agent gateway`:

```bash
git status --short --branch
git diff -- <exact-path>
python3 -m py_compile <exact-python-path>
gitleaks detect --no-git --redact --source <exact-file> --exit-code 0 --report-format json --report-path /tmp/<name>.json >/dev/null 2>&1 || true

git add -- <exact-path>
staged="$(git diff --cached --name-only)"
[ "$staged" = "<exact-path>" ] || exit 1
git diff --cached --check
git commit -m "<security-focused subject>"
```

Verify after commit:

```bash
git status --short --branch
git log -1 --oneline --decorate --stat
git diff --cached --name-only
```

No push unless separately approved.

### 3. Preserve non-git local source with a local checkpoint repo

When an important local source patch is in a non-git folder, do not leave it as backup/report-only if user says to keep steering. Create a local-only checkpoint repo with a protective `.gitignore`.

Recommended `.gitignore` classes:

```gitignore
__pycache__/
*.py[cod]
logs/
*.log
*.bak
*.bak-*
*.backup
*.backup-*
*.orig
.env
.env.*
*.env
*.db
*.sqlite
*.sqlite3
*.pem
*.key
*credential*
*credentials*
*secret*
*token*
*cookie*
*session*
*auth*
```

Then exact-stage only reviewed source/requirements:

```bash
git init -b main
python3 -m py_compile brain_cli.py
gitleaks detect --no-git --redact --source "$tmp" --exit-code 1 --report-format json --report-path /tmp/gitleaks-brain-cli-checkpoint.json >/dev/null

git add -- .gitignore brain_cli.py requirements.txt
staged="$(git diff --cached --name-only | sort)"
expected="$(printf '%s\n' .gitignore brain_cli.py requirements.txt | sort)"
[ "$staged" = "$expected" ] || exit 1
git diff --cached --check
git commit -m "Checkpoint brain CLI loopback lockdown"
```

Verify:

```bash
git status --short --branch
git remote -v
git log -1 --oneline --decorate --stat
git status --short --ignored | sed -n '1,80p'
```

The desired remote state is empty unless user explicitly asks for a remote.

### 4. Harden local security config but do not commit it

For tunnel/security config files with credential paths or account state:

```bash
chmod 600 <config> <backup>
stat -f '%OLp %Su:%Sg %N' <config> <backup>
```

Keep these local-only unless a separate sanitized template is intentionally created.

### 5. Runtime verification after preservation

Preservation should not restart gateways. Use health/listener checks only:

```bash
lsof -nP -iTCP:<port> -sTCP:LISTEN 2>/dev/null || true
curl -s -o /dev/null -w '%{http_code}\n' --max-time 3 http://127.0.0.1:<port>/health
```

For the user's gateway red line, do not restart Hermes/agent gateway gateways. Health checks are allowed.

## Session example outputs

- `.agent gateway` commit: `3a85c0da669aea4f4cbccab9b04f51e48549e925` — `Lock down Manus webhook listener to loopback`.
- `brain-cli` local-only repo commit: `b7933bf131b9c10b7fd164d53b391182714582a4` — `Checkpoint brain CLI loopback lockdown`.
- Generated interop report was preserved separately, not bundled with the source patch: `.agent gateway` commit `9bf44be` — `Record Hermes interop digest import`.
- Control-plane generated sync reports were preserved in a separate report-only commit: `e6f7f04` — `Record interop sync reports`.
- Cloudflare user LaunchAgent was later hardened with `RunAtLoad=false`, `KeepAlive=false`, mode `0600`; root-gated CRD/Tailscale cleanup was separated into an admin script rather than run without sudo.

## Pitfalls

- `--setallowsigned off` and `--setallowsignedapp off` are separate macOS firewall toggles; preservation reports should not claim firewall is fully strict until both built-in and downloaded signed auto-allow are disabled.
- Generated reports are often useful but should not be bundled into security-source commits.
- Backups made during emergency cleanup are rollback evidence, not commit candidates.
- A non-git source patch is still drift risk; preserve it locally with no remote if there is no repo lane yet.
- Once source/security diffs are preserved, keep steering through adjacent hygiene gates if user asks coordinator to steer: generated reports get their own report-only commits after secret scans; dormant remote-access software gets inventory/user-level hardening/admin-gated scripts, not silent root cleanup.
- Tailscale `BackendState: Stopped` is not the same as no Tailscale kernel/system-extension surface; verify `systemextensionsctl list` and label remaining extensions admin/reboot-gated.
