# Spec Kit as coordinator-Contained Planning Layer — 2026-05-10

## Session signal

user asked coordinator to evaluate `https://github.com/github/spec-kit` as a potentially revolutionary build-system upgrade. The evaluation became a contained project:

- Canonical: `/path/to/your/workspace
- Desktop: `/path/to/your/workspace

## Verdict

Adopt Spec Kit as a **pilot doctrine**, not as an autonomous top-level orchestrator.

Winning pattern:

> user idea → coordinator containment → Spec Kit constitution/spec/plan/tasks → coordinator/Codex review → controlled implementation → verified closeout.

coordinator remains the gatekeeper. Spec Kit is a project-local artifact engine.

## Evidence captured

- GitHub repo: `github/spec-kit`
- Observed stars: ~94k
- License: MIT
- Security policy present
- Local full test suite: `2862 passed, 34 skipped`
- `gitleaks`: no leaks found
- `pip-audit`: no known vulnerabilities in local env mode
- Codex integration smoke generated `.agents/skills/speckit-*` and `AGENTS.md`

## Safe role in the user's stack

Use Spec Kit for:

- `.specify/memory/constitution.md`
- `specs/<feature>/spec.md`
- `specs/<feature>/plan.md`
- `specs/<feature>/tasks.md`
- read-only artifact consistency analysis

Do **not** use it yet for:

- GitHub issue/PR/comment creation
- community extensions/presets
- workflow runner automation
- VS Code terminal auto-approve settings
- global Hermes/agent gateway/Codex/Claude mutation
- deploy/payment/provider/DNS/product-ZIP actions

## Safe init command for first pilot

Run only inside an coordinator-contained project folder:

```bash
uvx --from git+https://github.com/github/spec-kit.git@v0.1.10 specify init --here --integration codex --no-git --ignore-agent-tools
```

If using the reviewed local clone for testing only:

```bash
/path/to/your/workspace init --here --integration codex --no-git --ignore-agent-tools
```

## Guardrails learned

1. Spec Kit default init can initialize Git or install Git workflow pieces; use `--no-git` for pilots unless approved.
2. Feature scripts can `git fetch --all --prune` and create branches; treat as mutation.
3. `taskstoissues.md` uses GitHub MCP `issue_write`; block until user explicitly approves GitHub writes.
4. Workflow shell steps use `shell=True`; only run reviewed workflows.
5. VS Code template includes terminal auto-approve for `.specify/scripts`; do not merge into the user's settings by default.
6. README says community extensions are third-party and not audited/endorsed; review separately.

## First recommended pilot

Use a low-risk this public AI library/product lane: buyer-ready delivery checklist/workflow for the `$297` Mac AI Operator Setup Kit. Purpose: map website promises to ZIP contents, support boundary, refund guarantee, family pilot-pilot validation, and manual checkout delivery without changing payment/DNS/deploy/product ZIP.
