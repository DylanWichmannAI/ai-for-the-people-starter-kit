# Jules CLI connection + plan-only caveats (2026-05-07)

Session-specific details worth reusing for future Jules work on the user's local machine.

## Working CLI connection path

- Package: `@google/jules`
- Install command that worked: `npm install -g @google/jules`
- Installed binary path observed: `/opt/homebrew/bin/jules`
- Version command: `jules version` (not `jules --version`)
- Version observed: `v0.1.42`
- Repo listing command: `jules remote list --repo`
- Session listing command: `jules remote list --session`
- Reliable session creation command:

```bash
jules remote new --repo your-org/agent gateway --session "<prompt>"
```

## user workflow correction

When user asks to connect Jules CLI, do the CLI work directly and tersely:

1. Check `command -v jules`.
2. Install if missing.
3. Verify with `jules version`.
4. Verify auth with `jules remote list --repo`.
5. Create/use the session if that is the active goal.
6. Only then summarize.

Do not reopen login flows or create throwaway browser profiles if the existing Jules/Google session is already logged in.

## Plan-only caveat

A CLI-created session with a prompt that repeatedly said “PLAN ONLY / do not write files” still returned a patch from `jules remote pull --session` instead of only a plan. In the observed agent gateway docs-only pilot, the patch created `.draft` files:

- `AGENTS.md.draft`
- `docs/JULES-SAFETY-PILOT.md.draft`

Because of this, treat CLI “plan-only” as advisory, not guaranteed. For user repos:

- Never use `--apply` on first pull.
- Pull without apply and inspect the diff.
- Verify no local files were created or modified.
- Classify any generated patch as `review-before-apply`, even when the prompt asked for a plan.
- Use browser/API plan approval controls where available for high-risk repos.

## Status-column caveat

`jules remote list --session` may show a blank Status column after a session was `In Progress`, rather than `Completed` or `Failed`. If status goes blank and last-active stops updating, pull read-only output without `--apply` to inspect what happened.

## Scope caveat

CLI auth can work while GitHub App scope is still too broad. `jules remote list --repo` is the quick verifier. If broad repos appear, keep using exact `--repo OWNER/REPO` for any necessary controlled work, but continue treating app-scope tightening as a separate security task.
