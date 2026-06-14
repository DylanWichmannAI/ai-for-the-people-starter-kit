# Before-Bed Admin Permission Staging

## Trigger

Use when user says he is going to bed and asks coordinator/Hermes to run any permission requests now so he can approve them before stepping away.

This is not blanket approval for unattended high-risk mutation. Treat it as approval to surface bounded, user-visible prompts for already-scoped gates, then continue only inside the approved scope.

## Pattern

1. Re-read the relevant project gates/runbook first. Confirm the action is already in the allowed/gated next-step list.
2. Prefer a reviewed script plus macOS AppleScript admin prompt over ad-hoc `sudo` in chat.
3. Put the script inside the contained project, mirror it to the Desktop view copy, and log output under `EVIDENCE/ADMIN-RUNS/`.
4. The AppleScript prompt must explain plain-English scope and red lines before asking for the admin password.
5. Do safe user-level cleanup first when possible, before admin approval, e.g. kill a user-owned tunnel process. Save evidence.
6. Open relevant System Settings panes if user may need visible buttons, but do not click restart/update/provider/account controls for him unless explicitly approved.
7. Poll the background permission process and verify afterward with read-only checks.
8. Preserve no-gateway-restart and no-secret rules.

## Good scope for this pattern

- Remote-access cleanup after a prior audit identified surfaces such as VS Code tunnel, broken Tailscale app/system extension, Chrome Remote Desktop, Apple Remote Management/Screen Sharing.
- Firewall posture re-assertion.
- Admin-only uninstall/disable requests that are reversible or normal to finish on next reboot.

## Bad scope for this pattern

Do not use a sleepy-before-bed approval as permission to perform:

- Hermes/agent gateway/legacy agent gateway restart.
- DNS/provider mutation.
- payment, bank, bookkeeping, or account connector setup.
- public posts/sends.
- GitHub visibility/settings mutation.
- unattended macOS restart/update unless user explicitly approves the restart timing.
- broad package upgrades without a risk-ranked maintenance plan.

## AppleScript launcher shape

```applescript
set scriptPath to "/absolute/path/to/admin_cleanup.sh"
display dialog "coordinator is about to run the approved admin cleanup: <plain English scope>. No Hermes/agent gateway/legacy agent gateway restart. Logs go to: <log dir>" buttons {"Cancel", "Run cleanup"} default button "Run cleanup" with icon caution
if button returned of result is "Run cleanup" then
    do shell script "/bin/bash " & quoted form of scriptPath with administrator privileges
    display dialog "coordinator admin cleanup finished. coordinator will verify from Telegram next." buttons {"OK"} default button "OK"
end if
```

## Verification notes

- Save pre-state and post-state evidence under the active project.
- If `systemextensionsctl uninstall` reports waiting for reboot, report that as normal follow-up, not failure.
- If a project `AGENTS.md` says no `launchctl`, treat that as no silent/unapproved launchctl; an explicit user admin cleanup may use bounded launchctl commands only when the script scope and red lines are displayed before approval.
