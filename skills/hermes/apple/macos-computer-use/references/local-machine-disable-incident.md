# local machine computer-use disable incident pattern

Context: user may ask for a computer-use smoke test, but visible desktop activity or unexpected GUI control is a safety incident on the local machine. the user's restart-control policy still applies: coordinator/Hermes must not restart the Telegram/Hermes gateway.

Durable lesson:

- A smoke test is allowed only while the capability is trusted and explicitly available.
- If the smoke produces visible/interactive behavior user did not expect, stop using `computer_use` immediately. Do not keep probing with clicks, typing, or additional captures.
- Treat the response as a fail-closed capability removal/guarding task, not a normal setup/troubleshooting task.
- Safe containment shape:
  1. Disable the toolset in Hermes config, if authorized.
  2. Stop any `cua-driver` / `CuaDriver` runtime process without restarting Hermes gateway.
  3. Remove/quarantine the local driver/app paths if user wants the capability gone.
  4. Guard Hermes registration/CLI setup paths so future sessions cannot silently re-expose or reinstall it.
  5. Verify absence from `hermes tools list`, absence from tool registry, missing driver binary/app paths, and no runtime process.
  6. If tests expected install/setup prompting, update those expectations: desired behavior after disable is fail-closed, not repair/reinstall.
- Report clearly that live Telegram process memory may retain old imports until user/Claude Code/Codex performs an approved restart. coordinator must not perform that restart.

Do not save one-off paths or commit/test details here; re-discover live state with tools during the actual incident.
