# this public AI library Clean Deploy Source + Hermes Starter Boundary (2026-06-13)

## Durable lesson

For this public AI library public launch work, separate three lanes:

1. **Website deploy-source repo** — public-safe website source and generated public resources.
2. **Existing/private GitHub history** — may remain unsafe even when the current working tree is clean, because old docs/internal names/secrets/private-stack details can survive in commit history.
3. **Hermes starter/operator kit** — a deliberately packaged, sanitized skill/install repo if user wants users to install AI-operator/Hermes capabilities.

Do not treat a green build or clean current tree as proof that the existing GitHub repo is public-safe. Public source safety requires either history scrubbing/replacement or a clean history-free source repo.

## Clean deploy-source pattern

When the website is locally green but the old repo history contains stale/internal material:

- create a new local clean-history deploy-source directory from the verified staged candidate;
- include only intended website/resource source files;
- exclude docs/internal blueprint experiments/private stack notes unless deliberately public-facing;
- exclude `.env`, `.next`, `node_modules`, auth files, caches, and local-only artifacts;
- initialize a fresh git repo with one clean commit;
- verify tracked file count and absence of excluded paths;
- verify git history has no commits touching removed internal paths;
- run secret scan such as Gitleaks;
- run install/build/typecheck/audit/smoke gates in the clean repo;
- confirm generator determinism if generated resources are committed;
- leave push/deploy/public visibility owner-gated.

## Deterministic public-resource generation

If public PDFs/HTML/Markdown/resources are committed, rerun the generator after install/build. The repo should remain clean after generation. If regenerated files dirty the tree, fix timestamp/order/metadata nondeterminism before calling the candidate ready.

## Hermes/GitHub boundary

A website repo does not automatically install another user's Hermes/coordinator setup. Hermes state normally lives outside the website repo:

- `~/.hermes/skills/`
- `~/.hermes/profiles/<name>/skills/`
- `~/.hermes/config.yaml`
- `~/.hermes/.env`
- auth/OAuth files, tools, MCP servers, plugins, crons, memory, gateway config

If user wants users to get operator skills from GitHub, make a separate **this public AI library Hermes Starter Kit** or operator-kit repo/package. It may include sanitized public skills, templates, prompts, docs, and installer instructions. It must not include the user's private memory, credentials, auth, crons, gateway config, private coordinator skills, private local paths, or local machine ops.

## Closeout language

Use split verdicts:

- **Clean local deploy-source PASS** — if the clean repo passes source/build/security/smoke checks.
- **Existing GitHub public visibility HOLD** — if old history still contains stale/internal material.
- **Push/deploy HOLD** — until user explicitly approves mutation.

Good exact phrasing:

> Clean repo candidate is ready for deploy/public-safe source lane. Existing GitHub repo history is still not public-safe unless replaced by this clean-history repo or scrubbed. No push. No deploy.
