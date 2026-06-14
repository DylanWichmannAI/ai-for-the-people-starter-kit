# Contained Local Repo Smoke Pattern

Use this reference when evaluating a repo that could replace or become core infrastructure in the user's stack (memory/RAG, agent routing, ops, job queues, gateways, auth, etc.).

## Why this exists

Some repo evaluations cannot be answered by README inspection alone. If the repo is credible and strategically central, do a contained smoke install before giving an adoption verdict. The smoke should prove installability and core behavior without touching the user's live services, live memory, secrets, or production configs.

## Containment rules

- Clone under `/path/to/your/workspace>`.
- Create a task-specific evaluation folder under `/path/to/your/workspace>-<repo>-evaluation/`.
- Use an isolated runtime home when the tool writes dotfiles/configs, e.g. `HOME=<evaluation>/runtime-home`.
- Capture evidence under `<evaluation>/evidence/`.
- Do not import the user's live brain/memory/secrets during smoke.
- Do not enable daemons, autopilot jobs, remote servers, webhooks, or restart behavior during smoke.
- If the tool has optional API providers, start in no-embedding/no-network/local-only mode when possible.

## Minimum smoke checklist

1. Verify CLI version/help after install.
2. Initialize in isolated runtime.
3. Run built-in doctor/health command if present.
4. Write one synthetic item through the normal user path.
5. Import one tiny sample fixture if import is a core feature.
6. Query/search/retrieve the synthetic content.
7. Run targeted tests that map to the evaluated risk surface.
8. Run typecheck/lint when cheap.
9. Treat full-suite timeout as HOLD evidence, not automatic failure, if targeted tests and core smoke pass.
10. Kill any leftover test/process workers before closing the evaluation.

## Verdict language

For central infra repos, prefer:

- `ADOPT`: only after contained smoke plus clear integration plan and no live-system red flags.
- `HOLD → PILOT`: when smoke passes but replacement risk is high, full suite is heavy, or ecosystem comparison is incomplete.
- `REJECT`: when smoke fails on core path, licensing/security is incompatible, or operational burden is clearly wrong.

## Replacement-candidate analysis

When a repo overlaps the user's current stack, explicitly answer:

- What could this replace immediately?
- What could it index/wrap without replacing?
- What must it not replace?
- What is the safest pilot boundary?
- What migration would be reversible?

For memory/RAG tools specifically, default to indexing typed-markdown source-of-truth rather than replacing it. the user's established Claude/Hermes/agent gateway memory files remain the canonical source unless a separate approved migration plan says otherwise.
