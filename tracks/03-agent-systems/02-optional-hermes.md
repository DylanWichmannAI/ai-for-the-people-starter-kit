# Optional Hermes Layer

Hermes can load reusable skills and run tools locally. Use it only after you understand the manual AI workflow, owner gates, context cards, and review loop.

## What this repo gives you

The optional public Hermes library lives in [`skills/hermes/`](../../skills/hermes/). It contains 118 categorized public skills plus a machine-readable manifest:

```text
skills/hermes/manifest.json
```

Start by reading these before installing anything:

- `foundation/day-one-ai-operator`
- `foundation/builder-review-loop`
- `software-development/systems-thinking-default`
- `software-development/team-review`
- `software-development/requesting-code-review`
- `software-development/ai-agent-routing`

## Safe install path

Dry-run first:

```bash
scripts/install-hermes-skills.sh --dry-run
```

Install only if you intentionally want the public skill pack copied into your own local Hermes profile:

```bash
scripts/install-hermes-skills.sh
```

The installer preserves categories under:

```text
${HERMES_HOME:-$HOME/.hermes}/skills/dwai/
```

## Safety boundary

The public skills do not include private memory, credentials, browser cookies, account tokens, provider config, gateway config, crons, or customer data.

Still use owner gates. Keep secrets, accounts, money, public posting, messages, deletes, deploys, code changes, customer/private data, and regulated claims draft-only until the owner approves.
