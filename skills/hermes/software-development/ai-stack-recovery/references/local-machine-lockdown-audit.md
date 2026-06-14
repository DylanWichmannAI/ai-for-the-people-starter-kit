# local machine Lockdown Audit Pattern

Session-derived reference for the user's local machine when the goal is "locked down from anything outside the system".

## Trigger

Use during `user` read-only ops audits when user asks to clean/security-lock the local machine, close external access, or classify public/LAN/local exposure.

## Read-only probe set

Run without printing secrets and without mutating launchd, firewall, tunnels, or gateways:

```bash
date +%Y-%m-%dT%H:%M:%S%z_%Z
hostname
/usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate
/usr/libexec/ApplicationFirewall/socketfilterfw --getblockall
/usr/libexec/ApplicationFirewall/socketfilterfw --getstealthmode
/usr/libexec/ApplicationFirewall/socketfilterfw --getallowsigned
/usr/libexec/ApplicationFirewall/socketfilterfw --listapps
lsof -nP -iTCP -sTCP:LISTEN
ps axww -o pid,ppid,user,comm,args | egrep -i '[c]loudflared|[c]hromoting|[r]emoting_me2me|[t]ailscale|[c]ode-tunnel|[s]shd|[s]creensharingd|[s]mbd|[n]grok|[z]erotier|[r]ustdesk|[a]nydesk'
cloudflared tunnel info agent gateway-tunnel 2>&1 | head -60
```

Inspect LaunchAgents/Daemons with `plistlib` and report only labels, paths, modes, run-at-load/keepalive, program args with secret-shaped fragments redacted.

## Findings from 2026-05-08 audit

Do not assume still true; re-probe first. These are known risk classes and paths.

- Cloudflare tunnel process existed: `cloudflared tunnel run agent gateway-tunnel`.
- Sanitized tunnel ingress exposed:
  - `legacy agent.your-domain.example` -> `localhost:3100` (local port closed at audit time)
  - `manus-webhook.your-domain.example` -> `localhost:8081` (local service alive)
- `manus_webhook_receiver.py` listened on `*:8081` via `uvicorn.run(app, host="0.0.0.0", port=8081)`.
- In `ig_webhook_handler.py`, `/ig-webhook` had Meta HMAC signature verification, but `/manus-webhook` in `manus_webhook_receiver.py` accepted POST payloads without auth.
- `brain_cli.py` listened on `*:8100` via `host="0.0.0.0"`, had CORS `*`, and exposed store/recall/search/forget endpoints without auth seen in the audit.
- Active remote-control/external-entry surfaces included Chrome Remote Desktop, Tailscale, VS Code `code-tunnel`, and Cloudflare tunnel.
- Firewall was enabled and stealth mode on, but block-all incoming was off and signed software auto-allow was on.
- Firewall allowed-list included broad/external-capable items such as cloudflared, Chrome Remote Desktop, Tailscale extension, generic Python, smbd, ssh wrapper, sharing services.
- Secret-shaped LaunchAgent hardening issue: `/path/to/your/workspace mode `0644` and contained secret-shaped environment variable keys. Values must never be printed.

## Classification rule

Separate risks into:

1. **Externally reachable** — cloud tunnels, remote desktop, VPN/mesh, VS Code tunnel, public DNS ingress to local service.
2. **LAN/wildcard reachable** — listeners bound to `*` or `0.0.0.0`, especially unauthenticated APIs.
3. **Loopback-only acceptable** — Hermes gateway, agent gateway gateway, Postgres, Ollama, LightRAG if bound to `127.0.0.1`/`::1`.
4. **Local hardening** — plist modes, secret-bearing env vars, stale credential backups, browser/session caches.
5. **Owner/gateway gated** — anything requiring restarts, launchctl unload/load, firewall mutation, DNS/Cloudflare changes, or gateway restarts.

## Lockdown change-set template

Present as approval-gated, not silently executed:

1. Cut outside access: disable Cloudflare tunnel, Chrome Remote Desktop, Tailscale, and VS Code tunnel if user wants strict no-outside-access mode.
2. Bind unsafe APIs to localhost: change `manus_webhook_receiver.py` and `brain_cli.py` from `0.0.0.0` to `127.0.0.1`; add auth or disable unauthenticated webhook routes.
3. Harden firewall: block-all incoming on, stealth on, both signed-software auto-allow classes off (`--setallowsigned off` for built-in signed software and `--setallowsignedapp off` for downloaded signed apps), remove/block stale exceptions after owner approval.
4. Harden local secret surfaces: chmod secret-bearing LaunchAgents to `0600`, especially `ai.agent gateway.gateway.plist`; later migrate secrets out of plists into protected env/keychain/Infisical route.
5. Cleanup credential sprawl only after active-vs-stale classification and backups/rollback plan.

## Approved strict-lockdown execution pattern

When user explicitly approves strict lockdown (for example `APPROVE STRICT LOCKDOWN` / `Approve strict lockdown`), execute only the approved, bounded surface closure. Preserve the gateway restart red line.

1. **Backup before mutation**
   - Timestamp-copy edited code/config first.
   - Known files from 2026-05-08: `manus_webhook_receiver.py`, `brain_cli.py`, `.cloudflared/config.yml`.
2. **Disable public ingress first**
   - User LaunchAgent: `launchctl bootout gui/$(id -u) .../com.cloudflare.agent gateway-tunnel.plist || true`
   - Persist disable: `launchctl disable gui/$(id -u)/com.cloudflare.agent gateway-tunnel || true`
   - Stop process: `pkill -TERM -x cloudflared || true`
   - Rewrite Cloudflare config ingress to a hard local-safe default, preserving tunnel metadata/credential path but never printing values:
     ```yaml
     ingress:
       - service: http_status:404
     ```
3. **Stop remote user-entry surfaces**
   - VS Code tunnel: terminate active `code-tunnel tunnel` process by PID; avoid broad `pkill -f` patterns that can match the wrapper command.
   - Tailscale: run `tailscale down`; then quit the GUI app if strict no-outside-access is desired. A root system-extension process may remain loaded while backend is `Stopped` and `SelfOnline=false`.
   - Chrome Remote Desktop: disable/bootout the user LaunchAgent and terminate `remoting_me2me*` user processes. Root broker cleanup is separate admin-gated work.
4. **Rebind unsafe LAN APIs to loopback**
   - Change `uvicorn.run(... host="0.0.0.0" ...)` to `host="127.0.0.1"` for `manus_webhook_receiver.py` and `brain_cli.py`.
   - Restart only those non-gateway app services if needed to apply bind changes. Do **not** restart Hermes/agent gateway gateways.
5. **Harden local plist modes**
   - Set secret-bearing/user LaunchAgents to `0600`, especially gateway/tunnel/webhook/brain/Lightrag plists.
6. **Verify and report**
   - `lsof -nP -iTCP -sTCP:LISTEN` should show formerly unsafe app services as `127.0.0.1`, not `*`.
   - Public Cloudflare host smoke may return `530` when no origin tunnel is connected; interpret as origin no longer reachable, not necessarily DNS deletion.
   - Check health for local loopback services that should remain alive.
   - Save a report under `.hermes/security/` and append handoff state.

## Post-lockdown verification examples

```bash
lsof -nP -iTCP -sTCP:LISTEN
ps axww -o pid,ppid,user,comm,args | egrep -i '[c]loudflared|[c]ode-tunnel|[r]emoting_me2me|[c]hromoting|[t]ailscale'
if command -v tailscale >/dev/null 2>&1; then tailscale status --json; fi
for u in \
  http://127.0.0.1:8081/health \
  http://127.0.0.1:8100/api/v1/health \
  http://127.0.0.1:8642/health; do
  curl -s -o /dev/null -w "$u %{http_code}\n" --max-time 3 "$u"
done
```

## Admin-gated firewall caveat

`socketfilterfw` firewall mutations require root. If you wrap commands in `|| true`, the command can print `Must be root to change settings` while returning an overall shell success. Treat the message, not the exit code, as authoritative. Leave user exact sudo commands for local Terminal when coordinator lacks privilege:

```bash
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setblockall on
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setstealthmode on
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setallowsigned off       # built-in signed software
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setallowsignedapp off    # downloaded signed apps
```

Verify with:

```bash
/usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate
/usr/libexec/ApplicationFirewall/socketfilterfw --getblockall
/usr/libexec/ApplicationFirewall/socketfilterfw --getstealthmode
/usr/libexec/ApplicationFirewall/socketfilterfw --getallowsigned
```

Target output:

- `State = 2` / blocking all non-essential incoming connections.
- Block all incoming enabled.
- Stealth mode on.
- `Automatically allow built-in signed software DISABLED.`
- `Automatically allow downloaded signed software DISABLED.`

2026-05-08 pitfall: `--setallowsigned off` disabled only the built-in signed software auto-allow on the user's macOS; downloaded signed apps remained enabled until `--setallowsignedapp off` was run separately.

## Post-lockdown cleanup and preservation pattern

After the emergency closure is verified, run a second, non-emergency hygiene pass so the lockdown does not become untracked drift.

1. **Classify dirty state before staging**
   - Use `git status --short --branch` on affected repos.
   - Classify each path as `SAFE_COMMIT_AFTER_REVIEW`, `LOCAL_SECURITY_CONFIG_KEEP`, `LOCAL_RUNTIME_HANDOFF_KEEP`, `GENERATED_ARTIFACT`, `ROLLBACK_BACKUP_KEEP_SHORT_TERM`, or `LOCAL_SOURCE_PATCH_NEEDS_TRACKING_DECISION`.
   - Never bundle generated interop/report artifacts with source lockdown patches.
2. **Review diffs directly**
   - Show only the source/config delta, not secret values.
   - For Python bind changes, run `python3 -m py_compile` on edited files.
   - Use an independent read-only reviewer if the change affects exposure or webhook/API reachability.
3. **Run non-printing secret checks**
   - Scan affected files with value-shape regexes and `gitleaks --redact` on a temp copy.
   - Scan active public/business repos separately; report counts/rules/files only, never matched values.
   - Treat large secret-adjacent filename inventories in `.agent gateway`, `.hermes`, and external repo mirrors as follow-up cleanup, not as proof the lockdown patch leaked secrets.
4. **Track non-git local source patches**
   - If a changed service folder is not a git repo, name a preservation decision: initialize a local checkpoint repo, adopt into a tracked repo, or keep backup/report only as a weaker temporary state.
   - 2026-05-08 example: `/path/to/your/workspace was not a git repo, so its loopback patch needed explicit tracking after verification.
5. **Harden local config backups too**
   - If a local-only security config is mode `0644`, tighten current file and backup to `0600` when safe.
   - 2026-05-08 example: `.cloudflared/config.yml` and its strict-lockdown backup were changed to `0600` after the cleanup pass.
6. **Persist operator evidence**
   - Save reports under `.hermes/security/` and append the current handoff.
   - Recommended final verdict shape: `PASS-WITH-FOLLOWUP` when exposure is closed but preservation/admin/software-uninstall work remains.

## Red lines

- No raw secrets, tokens, cookies, private keys, auth DBs, or credential values.
- coordinator/Hermes must not restart gateways; user/Claude Code/Codex only.
- Do not `launchctl unload/bootout`, edit firewall, stop tunnels, or mutate Cloudflare/DNS without explicit approval.
- If strict lockdown is approved, execute only the scoped closure and verify; keep gateway restarts, provider/DNS mutations, and root/admin changes separately gated.
