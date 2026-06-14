# Hermes computer_use / CuaDriver fail-closed check

Use when user reports visible desktop activity, asks for computer-use smoke, or any local machine health/security review touches desktop-control capability.

## Durable lesson

Hermes `computer_use` is not a harmless inspection-only tool on the user's local machine. If exposed in a live gateway session while `cua-driver` / `CuaDriver.app` is installed, it can drive visible macOS desktop activity through Accessibility / Screen Recording.

For the user's local machine default Hermes profile, desired posture is fail-closed unless user explicitly authorizes a temporary isolated route in that same turn.

## Verification pattern

Run targeted checks only; do not restart the gateway from coordinator/Hermes.

```bash
hermes computer-use status || true
hermes tools list | grep -Ei 'computer_use|computer-use|computer use' || true
command -v cua-driver || true
pgrep -afil '[c]ua-driver|[C]uaDriver' || true
[ -e /path/to/your/workspace ] && echo local_bin_exists || echo local_bin_absent
[ -e /Applications/CuaDriver.app ] && echo app_exists || echo app_absent
```

Expected safe state:
- `computer_use` absent from `hermes tools list`.
- `hermes computer-use status` reports disabled/fail-closed if the compatibility command exists.
- `command -v cua-driver` empty.
- no real `cua-driver` / `CuaDriver` process.
- local binary and app absent unless user has explicitly authorized a temporary isolated exception.

## Source guard expectations

For source-level review, check that:
- profile config disables `computer_use`;
- core toolset resolution does not expose `computer_use`;
- any legacy `tools/computer_use_tool.py` shim fails closed and does not register the tool;
- installer/status/update paths cannot repair or reinstall `cua-driver` silently;
- tests encode fail-closed behavior rather than missing-binary => prompt/install behavior.

## Reporting rule

If live Telegram still has stale tool exposure after source/config changes, report that a user/Claude Code/Codex-approved new session or gateway reset is needed. coordinator/Hermes must not restart the gateway itself.
