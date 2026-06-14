---
name: system-health
description: 'Monitor the user''s local machine stack health. Focus on what matters:
  disk space, Hermes gateway, agent gateway gateway, LightRAG, and essential crons.
  Silent fixes when safe. Escalate when not. No generic noise. Green = silent.'
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# System Health

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# user System Health

## When to use

- Health pulse cron (every 6h)
- user asks "is everything ok?"
- Before and after any system change
- When coordinator detects an anomaly
- When a gateway or service seems slow

## Checklist

- [ ] Disk space >20% free
- [ ] Hermes gateway responding
- [ ] agent gateway gateway responding (if active)
- [ ] LightRAG server responding (if active)
- [ ] LightRAG/RAG ingestion smoke tests prove retrieval, not just successful insert/index calls
- [ ] LightRAG extraction failures are triaged by provider binding first: current `.env` LLM binding/model, real provider/API-key validity, and LightRAG logs. Do not assume ChatGPT Codex OAuth can be dropped into LightRAG's OpenAI binding; use a real provider key/OpenAI-compatible API key, local LLM, or an explicitly approved adapter/proxy.
- [ ] Local LaunchAgent-backed AI/memory services use `.hermes/service-runtimes`, bind loopback-only, have linted plists, executable wrappers, verified `launchctl print`, verified listener boundary, and verified `/health` or equivalent
- [ ] Memory/RAG live-stack checks classify separate dimensions: GBrain service health, RAG-Anything bridge ingestion, LightRAG retrieval vs extraction pipeline, and Nexus sandbox VFS roundtrip
- [ ] 6 essential crons running
- [ ] Essential cron last runs are OK, not just scheduled
- [ ] Long project watchdogs with detached workers have durable state, live lock PID/process, final PASS/HARD_BLOCK delivery path, and — when user asks to disengage — a one-shot ETA checkpoint near the conservative finish window
- [ ] Essential cron provider-auth state is valid per profile; group shared auth blockers instead of reporting duplicate cron failures
- [ ] When reauth is claimed complete, verify each affected profile separately with provider auth status and a no-tools smoke response before resuming that profile's cron. Resume only verified profiles; leave still-blocked profile jobs paused.
- [ ] Cron pause/resume scope matches the user's wording. Website/product work holds affect only website/product watchdogs or one-shots; the six essential system crons stay running unless user explicitly asks for system/coordinator cron pause.
- [ ] Cron scripts and daystart prompts point at current contained project paths (especially after Desktop ACTIVE/ARCHIVE moves)
- [ ] No runaway processes
- [ ] No credential exposure in logs
- [ ] No unexpected network listeners
- [ ] Desktop-control capability remains fail-closed: Hermes `computer_use` absent/disabled, no `cua-driver`/`CuaDriver` runtime, and no installer path can silently repair it unless user explicitly authorizes a temporary isolated exception.
- [ ] For aggressive "100% operational" pushes, distinguish verified PASS items from owner-gated HOLD items; never claim 100% while auth, macOS permissions, restarts, updates, or source/config ownership changes remain unresolved.
- [ ] If writing a closeout packet, record which artifacts were actually written vs merely planned before creating optional companion files.

## Response levels

| Level | Condition | Action |
|-------|-----------|--------|
| **Green** | All checks pass | Silent. No output. |
| **Yellow** | Non-critical issue | Fix silently if safe. Report in next update. |
| **Red** | Critical issue | Notify user immediately. Do not auto-fix. |

## Escalation triggers (RED)

- Disk <10% free
- Hermes gateway down >5 min
- 2+ cron failures in a row
- Unauthorized process using >50% CPU
- Credential leakage detected in any log
- Unexpected open port or network listener

## Red lines

- No gateway restarts by coordinator/Hermes
- No credential reads or prints in reports
- No broad home directory scans
- No service changes without user approval
- No silent fixes that could break something

## Output format (only on yellow/red)

```markdown
## System Health — YYYY-MM-DD HH:MM

**Status**: [GREEN / YELLOW / RED]

### Checks
- Disk: [N%] [✓ / ⚠ / ✗]
- Hermes: [✓ / ✗]
- agent gateway: [✓ / ✗ / n/a]
- LightRAG: [✓ / ✗ / n/a]
- Crons: [N/6 running]
- Processes: [ok / runaway detected]

### Action taken
[what coordinator did, or "none"]

### Needs user
[yes/no + what]
```

## References

- `references/desktop-active-path-drift.md` — Check for stale cron/prompt paths after Desktop `ACTIVE/ARCHIVE` containment moves.
- `references/lightrag-rag-smoke-verification.md` — LightRAG/RAG-Anything smoke tests: PASS requires query retrieval of a unique marker, not just successful insert/index status.
- `references/loopback-launchagent-service-smoke.md` — macOS LaunchAgent service pattern for local AI/memory helpers: `.hermes/service-runtimes`, loopback-only bind, plist/wrapper/launchctl/listener/health verification, and PASS vs HOLD wording.
- `references/hermes-computer-use-fail-closed.md` — Verify Hermes `computer_use` / CuaDriver remains disabled/fail-closed on the user's local machine; includes source guard expectations and no-gateway-restart reporting rule.
- `references/memory-rag-stack-live-service-smoke.md` — GBrain/RAG-Anything/Nexus/LightRAG live-stack smoke pattern, including sentinel retrieval, Nexus VFS roundtrip, and retrieval-vs-extraction degradation language.
- `references/operational-final-push-closeout.md` — Aggressive final-push pattern: maximize safe fixes, preserve canonical closeout early, and separate verified PASS from owner-gated HOLD.
- `references/project-watchdog-eta-checkpoints.md` — Pattern for long project watchdogs: inspect durable state/lock/process, give user a real ETA, and schedule a one-shot no-agent checkpoint so he can put the phone away without losing oversight.
- `references/project-watchdog-silent-pulse-triage.md` — Triage pulse-style `no_agent` watchdogs: silent ok cron runs, no worker/lock between pulses, durable state/log verification, and separation of watchdog health from local preview-port health.
- `references/cron-profile-auth-rerun.md` — Rerun/triage pattern for essential cron health when Hermes profile provider auth, e.g. Codex OAuth, blocks multiple crons at once.

## Essential crons (6)

1. `coordinatorhealth-local-machine-health-pulse` — every 6h
2. `coordinatorplanner-daystart-prep-local` — 08:45 daily
3. `coordinatorplanner-daystart-gameplan` — 09:00 daily
4. `coordinatoreod-dayclose-closeout` — 19:30 daily
5. `coordinatorplanner-overnight-work-slices` — 23:20, 01:20, 05:20
6. `coordinatorbiz-user` — 11:30 daily

If any are missing, flag RED.

## Safe silent fixes

- Clear tmp files >7 days old
- Remove old .bak files >30 days old
- Compress old logs
- Remove __pycache__ directories

## Unsafe (always escalate)

- Restarting any gateway
- Updating Hermes/agent gateway
- Changing firewall rules
- Modifying cron schedules
- Pausing/resuming system crons when user only asked to hold a product, website, or project-specific workflow
- Installing/uninstalling system packages
