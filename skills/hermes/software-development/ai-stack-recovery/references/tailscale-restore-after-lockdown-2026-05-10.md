# Tailscale Restore After Lockdown — 2026-05-10

## Context

the user's local machine strict lockdown disabled/renamed the Tailscale app bundle while leaving the system extension in a SIP-gated state. Later, user needed a user-visible restore path that could be approved with the Mac admin password without changing unrelated runtime state.

## Reusable Pattern

When restoring Tailscale after a security lockdown:

1. Keep the work inside a contained project folder and Desktop copy/view packet.
2. Stage a narrow reviewed shell script plus AppleScript wrapper using `do shell script ... with administrator privileges` so user sees a native admin prompt.
3. Limit the restore to Tailscale scope:
   - move `/Applications/Tailscale.app.disabled-*` back to `/Applications/Tailscale.app` when present;
   - remove or update the local disabled sentinel only if it belongs to this Tailscale disable action;
   - launch Tailscale;
   - run status/version/path checks;
   - write logs into the contained project/Desktop copy.
4. Do **not** bundle unrelated changes into the admin prompt:
   - no Mac restart;
   - no Hermes/agent gateway/gateway restart;
   - no DNS/provider/account mutation;
   - no GitHub mutation;
   - no payment/account/social changes.
5. If macOS requests network-extension or login-item approval after launch, ask user to approve that separately in the UI.

## Verification Checks

After user approves the prompt, verify and record:

- `/Applications/Tailscale.app` exists and is no longer the `.disabled-*` path;
- Tailscale launches or has a clear macOS permission blocker;
- `tailscale status` / CLI health if available;
- whether the CLI is present/broken separately from the GUI app;
- whether any Tailscale system extension remains SIP-gated or waiting on reboot;
- `/usr/bin/systemextensionsctl list` contains `io.tailscale.ipn.macsys.network-extension` and `[activated enabled]` when checking the extension on the user's macOS build;
- `launchctl print-disabled system` shows the `io.tailscale.ipn.macsys.tssentineld` disabled-state, and `launchctl print system/io.tailscale.ipn.macsys.tssentineld` is checked separately; treat "disabled-state enabled" plus "service not loaded" as a maintenance follow-up, not a failed restore, if the app/status/extension are connected;
- firewall posture remains strict if strict lockdown is still desired: State `2`, block-all on, stealth on, signed auto-allow disabled;
- VS Code tunnel, `cloudflared`, and Chrome Remote Desktop did not accidentally return;
- no gateway/agent gateway/Hermes restart occurred as part of the restore.

## Pitfalls

- On the user's macOS build, `systemextensionsctl` is at `/usr/bin/systemextensionsctl`, not `/usr/sbin/systemextensionsctl`; using the wrong path produces a false `127`/missing-extension result even when Tailscale is active.
- `tailscale status` success plus the GUI process plus the active network extension is the core restore proof; a missing `tssentineld` LaunchDaemon service can be recorded for tomorrow's maintenance window instead of blocking bedtime.
- Admin-owned logs under `EVIDENCE/ADMIN-RUNS/` may cause `rsync` permission/utime failures when syncing the whole evidence tree to the Desktop copy. For closeout, write/copy the redacted verification report and evidence file directly, and do not let an admin-log metadata copy failure downgrade the restore verdict.
- Redact Tailscale IPs/status output in reports and evidence; preserve node names and status markers when useful.
- Do not tell user to disable SIP casually just to remove a Tailscale system extension; record it as SIP-gated unless a separate owner-approved maintenance window exists.
- Do not confuse Tailscale app restore with external exposure opening. Restoring the app may require separate ACL/DNS/route review before declaring remote access safe.
- Do not treat sleepy/admin approval as blanket consent for restarts or provider/account mutations.
