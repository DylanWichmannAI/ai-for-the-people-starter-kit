# Standalone underneath-coordinator agent runtime correction

Captured from the user's May 2026 correction: he does not want cron prompts or skills being marketed as "agents underneath coordinator." He wants durable agents with their own execution/runtime surface.

## Core distinction

- Skill/doctrine: reusable brain. coordinator or another worker loads it, but it does not run by itself.
- Cron job: schedule/trigger. It can invoke doctrine, but a one-off cron prompt is not a reusable standalone agent.
- Standalone Hermes profile-agent: separate Hermes profile with identity, state/config surface, launch path, and reporting contract.
- Project-agent: dedicated Codex/Claude/OpenCode project folder/config/prompt pack that acts as an isolated long-lived lane.

## Minimum criteria for a standalone Hermes profile-agent

A profile-agent should have:
1. Hermes profile directory under `.hermes/profiles/<profile-name>`.
2. `SOUL.md` or equivalent profile identity file.
3. Profile-local skills/doctrine, or a documented loaded-skill route.
4. Launch/entrypoint scripts or an equivalent runnable command.
5. Explicit authority boundaries and red lines.
6. Reporting/verification contract.
7. Credential surface handled safely, often `.env` not configured until user adds keys locally.
8. Verification script/checklist proving the files and entrypoints exist.

## Example pattern from `coordinatorverifier`

Build Verifier was first created as skill doctrine plus cron mappings, then corrected into an actual profile-agent:

- Profile: `coordinatorverifier`
- Profile path: `/path/to/your/workspace
- SOUL: `/path/to/your/workspace
- Profile-local skill: `/path/to/your/workspace
- Runtime docs: `RUNTIMES/coordinatorverifier/README.md`
- Launchers: `RUNTIMES/coordinatorverifier/launch-once.sh` and `launch-interactive-tmux.sh`
- Verifier: `RUNTIMES/coordinatorverifier/verify-runtime.sh`

Caveat: profile files existing is not the same as model/API lanes being configured. Missing provider keys are a blocked lane, not verifier failure.

## Response posture

When challenged, answer candidly:
- Acknowledge if work was only skill-backed or cron-backed.
- State exactly which surfaces are now standalone and which are not.
- Do not overclaim all agents are standalone.
- Update downstream plans/prompts to force honest classification.
