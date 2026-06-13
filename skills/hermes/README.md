# Optional Hermes Skills

These are public DWAI skills for Hermes users.

They are optional. They do not include any private setup, memory, auth, crons, gateway config, or credentials.

Install dry-run:

```bash
scripts/install-hermes-skills.sh --dry-run
```

Install:

```bash
scripts/install-hermes-skills.sh
```

The installer copies skills into:

```text
${HERMES_HOME:-$HOME/.hermes}/skills/dwai/
```

It does not edit config, restart Hermes, or add credentials.
