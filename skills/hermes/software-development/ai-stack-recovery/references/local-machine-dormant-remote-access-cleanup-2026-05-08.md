# local machine Dormant Remote-Access Cleanup — 2026-05-08

## Trigger

Use after strict lockdown has already stopped public ingress and user wants the machine kept locked down from outside, but root-owned remote-access components may still be installed.

This reference captures the follow-up pattern from the user's local machine lockdown: Cloudflare tunnel stopped, firewall block-all active, VS Code tunnel/CRD/Tailscale user processes stopped, but dormant launchd/system-extension surfaces remained.

## Red lines

- No secrets printed.
- No Hermes/agent gateway gateway restarts.
- No DNS/provider/GitHub/account mutations.
- No broad deletes without admin/user-visible approval.
- Treat root/system-extension removal as operator/admin-gated unless `sudo -n` is available and scope is explicitly approved.

## Read-only inventory pattern

Collect presence/state only:

```bash
ps axww -o pid,ppid,user,comm,args | egrep -i '[c]loudflared|[c]ode-tunnel|[r]emoting_me2me|[c]hromoting|[t]ailscale|[t]ailscaled' || true

/usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate
/usr/libexec/ApplicationFirewall/socketfilterfw --getblockall
/usr/libexec/ApplicationFirewall/socketfilterfw --getstealthmode
/usr/libexec/ApplicationFirewall/socketfilterfw --getallowsigned

systemextensionsctl list 2>/dev/null | egrep -i 'tailscale|chrom|remote|cloudflare' || true
pkgutil --pkgs 2>/dev/null | egrep -i 'tailscale|chrom(e|ium).*remote|remoting|cloudflare|cloudflared' || true
```

For LaunchAgents/Daemons, parse only label/program/RunAtLoad/KeepAlive/mode. Do not print environment variables or arguments that may contain tokens.

Relevant paths seen on the user's local machine:

- User Cloudflare tunnel LaunchAgent: `/path/to/your/workspace
- Chrome Remote Desktop root LaunchAgent: `/Library/LaunchAgents/org.chromium.chromoting.plist`
- Chrome Remote Desktop root LaunchDaemon: `/Library/LaunchDaemons/org.chromium.chromoting.broker.plist`
- Tailscale app: `/Applications/Tailscale.app`
- Tailscale system extension: `io.tailscale.ipn.macsys.network-extension`
- VS Code tunnel binary: `/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code-tunnel` (binary presence alone is not a tunnel)

## User-level Cloudflare hardening

If Cloudflare tunnel is already intentionally disabled and its config is hard-404, also make the user LaunchAgent fail-closed against surprise restart:

```bash
plist=/path/to/your/workspace
TS="$(date +%Y%m%d-%H%M%S)"
cp "$plist" "$plist.bak-disable-autostart-$TS"
python3 - <<'PY'
from pathlib import Path
import plistlib
p=Path('/path/to/your/workspace')
data=plistlib.loads(p.read_bytes())
data['RunAtLoad']=False
data['KeepAlive']=False
p.write_bytes(plistlib.dumps(data, sort_keys=False))
p.chmod(0o600)
print(data.get('Label'), data.get('RunAtLoad'), data.get('KeepAlive'))
PY
launchctl disable gui/$(id -u)/com.cloudflare.agent gateway-tunnel 2>/dev/null || true
launchctl bootout gui/$(id -u) "$plist" 2>/dev/null || true
chmod 600 "$plist" "$plist.bak-disable-autostart-$TS"
```

Verification:

```bash
python3 - <<'PY'
from pathlib import Path
import plistlib, json
p=Path('/path/to/your/workspace')
data=plistlib.loads(p.read_bytes())
print(json.dumps({'mode':oct(p.stat().st_mode & 0o777),'RunAtLoad':data.get('RunAtLoad'),'KeepAlive':data.get('KeepAlive'),'Label':data.get('Label')}))
PY
```

Expected: mode `0o600`, `RunAtLoad=false`, `KeepAlive=false`.

## Admin-gated cleanup script shape

When root-owned CRD/Tailscale surfaces remain, create a reviewed script for user to run locally rather than improvising in chat. The script should:

1. Re-run itself through `sudo` if not root.
2. Stop/disable Chrome Remote Desktop launch surfaces:
   - `launchctl bootout gui/<uid> /Library/LaunchAgents/org.chromium.chromoting.plist`
   - `launchctl disable gui/<uid>/org.chromium.chromoting`
   - `launchctl bootout system /Library/LaunchDaemons/org.chromium.chromoting.broker.plist`
   - `launchctl disable system/org.chromium.chromoting.broker`
3. Run `tailscale down` if available.
4. Disable Tailscale sentinel if the app-provided plist exists:
   - `/Applications/Tailscale.app/Contents/Library/LaunchDaemons/io.tailscale.ipn.macsys.tssentineld.plist`
5. Request system-extension uninstall:
   - `systemextensionsctl uninstall W5364U7YZB io.tailscale.ipn.macsys.network-extension`
6. Reversibly move `/Applications/Tailscale.app` to `/Applications/Tailscale.app.disabled-<timestamp>` instead of deleting.
7. Re-assert firewall strict posture:
   - `--setblockall on`
   - `--setstealthmode on`
   - `--setallowsigned off`
   - `--setallowsignedapp off`
8. Print verification: firewall state, remote-control processes, Tailscale system-extension list.

Important pitfall: `systemextensionsctl uninstall` may leave an extension `waiting to uninstall on reboot`; report reboot as follow-up instead of calling cleanup failed.

## Verification after cleanup

```bash
ps axww -o pid,ppid,user,comm,args | egrep -i '[c]loudflared|[c]ode-tunnel|[r]emoting_me2me|[c]hromoting|[t]ailscale|[t]ailscaled' || true
systemextensionsctl list 2>/dev/null | egrep -i 'tailscale' || true
for u in https://manus-webhook.your-domain.example/health https://legacy agent.your-domain.example/; do curl -sS -o /dev/null -w "%{http_code}\n" --max-time 8 "$u" || true; done
for u in http://127.0.0.1:8642/health http://127.0.0.1:57419/health http://127.0.0.1:8081/health http://127.0.0.1:8100/api/v1/health; do curl -s -o /dev/null -w "%{http_code}\n" --max-time 3 "$u" || true; done
```

### Verification refinements from 2026-05-10 admin prompt run

- Match VS Code tunnel precisely as `code-tunnel ... tunnel ...`. Ordinary VS Code helper/plugin/crashpad processes are not remote tunnel findings and should not be treated as cleanup failures.
- If user says to run permission prompts before bed, use a macOS AppleScript `do shell script ... with administrator privileges` wrapper around a reviewed script. Keep the script narrow, log to the contained project, sync logs to the Desktop copy, and tell user exactly which prompt button to approve.
- Safe user-level preclean can stop only exact user processes (`code-tunnel ... tunnel ...` and the disabled Tailscale app process) before the admin prompt. Do not kill the VS Code app itself.
- On macOS 26.3.1, `systemextensionsctl uninstall W5364U7YZB io.tailscale.ipn.macsys.network-extension` can fail with `At this time, this tool cannot be used if System Integrity Protection is enabled.` Treat this as SIP-gated, not as operator error. Do not tell user to disable SIP casually; record it as a later owner/admin review gate.
- `kickstart -deactivate -stop` may print `Removed preference to start ARD after reboot` while `RemoteManagementAgent`/subscriber processes remain alive until reboot or deeper UI/admin action. Report this as partially improved, not fully cleared.
- Post-cleanup verification should save both the raw admin log and a compact JSON/sentinel summary, then patch the closeout report so stale “still alive” findings do not survive after cleanup.

Expected during strict lockdown:

- former Cloudflare tunnel hostnames return Cloudflare/origin failure such as `530`.
- local gateways/services remain healthy on loopback.
- no `cloudflared`, `code-tunnel`, CRD host, or Tailscale user app/backend process remains.
- any remaining Tailscale system extension is explicitly labeled admin/reboot-gated.

## Reporting shape

Return compactly:

- changed now: user-level hardened items
- root/admin remaining: exact components and script path
- verified: firewall/public-ingress/local-health
- next operator command: one command user can paste
