# Codex Post-Build Review Footer

Paste this at the end of high-risk Codex build prompts when user will approve a binary plan and coordinator will verify afterward.

```markdown
## Post-build review handoff — REQUIRED

At the end of execution, write a compact report to the project `REPORTS/` folder before stopping.

The report must include:

1. Scope actually executed.
2. Files changed, created, deleted, or intentionally left untouched.
3. Commands/tests/checks run and their results.
4. Current git state (`git status --short --branch`, ahead/behind if available).
5. Any errors, warnings, skipped checks, or assumptions.
6. Exact next action for coordinator.
7. A section named exactly: `coordinator_REVIEW_REQUEST`.

Do not print or preserve raw secrets, `.env` values, cookies, browser/session DB contents, private keys, auth headers, or token values. Use `[REDACTED]` for any secret-shaped material.

Do not call Claude, coordinator, Hermes, agent gateway, or legacy agent directly from inside this Codex run unless the prompt explicitly authorizes a separate reviewer-only command. Finish by writing the report and stopping.
```

coordinator handling rule: after user sends the report, run deterministic verification and `coordinator-post-build-review` if there is a meaningful diff. For high-risk changes, coordinator may run Claude CLI externally as reviewer-only with sanitized evidence; Codex should not spawn nested reviewers during mutation by default.
