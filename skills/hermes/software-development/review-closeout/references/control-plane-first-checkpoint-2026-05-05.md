# Control-plane first checkpoint pattern — user local machine 2026-05-05

## Situation

A local control-plane project had no commits yet and many untracked directories. It also contained sensitive runtime metadata (`.infisical.json`) locally excluded via `.git/info/exclude`, and `EXTERNAL-REPOS/` with nested third-party checkouts. The safe task was a local checkpoint only: no remote, no push.

## Classification

Safe initial checkpoint candidates:
- top-level governance docs (`00-README.md`, `AGENTS.md`, roster/preflight docs);
- source/docs/config directories: `ARCHITECTURE/`, `AUTOMATIONS/`, `CONNECTORS/`, `MCP/`, `PROMPTS/`, `REGISTRY/`, `REPORTS/`, `RESEARCH/`, `RUNTIMES/`, `SCRIPTS/`;
- Beads project metadata only when scanned and intentionally accepted: `.beads/.gitignore`, `.beads/README.md`, `.beads/config.yaml`, `.beads/metadata.json`, `.beads/issues.jsonl`.

Exclude / do not read / do not stage:
- `.infisical.json`;
- `.env`, `.env.*`;
- auth/token/cookie/session files;
- private keys;
- SQL backups;
- `EXTERNAL-REPOS/` and nested `.git` checkouts.

## Exact staging pattern

Dry-run first, never `git add .`:

```bash
git add --dry-run -- .beads/.gitignore .beads/README.md .beads/config.yaml .beads/metadata.json .beads/issues.jsonl .gitignore 00-README.md AGENT-ROSTER-v0.md AGENTS.md HERMES-1M-CONTEXT-PREFLIGHT.md ARCHITECTURE/ AUTOMATIONS/ CONNECTORS/ MCP/ PROMPTS/ REGISTRY/ REPORTS/ RESEARCH/ RUNTIMES/ SCRIPTS/
```

If clean:

```bash
git add -- .beads/.gitignore .beads/README.md .beads/config.yaml .beads/metadata.json .beads/issues.jsonl .gitignore 00-README.md AGENT-ROSTER-v0.md AGENTS.md HERMES-1M-CONTEXT-PREFLIGHT.md ARCHITECTURE/ AUTOMATIONS/ CONNECTORS/ MCP/ PROMPTS/ REGISTRY/ REPORTS/ RESEARCH/ RUNTIMES/ SCRIPTS/
```

Staged-path guard:

```bash
python3 - <<'PY'
import subprocess, re, sys
names = subprocess.check_output(["git", "diff", "--cached", "--name-only"], text=True).splitlines()
bad = re.compile(r'(^\.infisical\.json$|^EXTERNAL-REPOS/|(^|/)\.env($|[./])|^\.beads/(embeddeddolt|interactions\.jsonl|export-state\.json|last-touched|\.local_version)|(^|/)\.git/)')
hits = [n for n in names if bad.search(n)]
if hits:
    print("FAIL forbidden staged paths:")
    for h in hits: print(h)
    sys.exit(1)
print(f"PASS staged path guard clean; staged_files={len(names)}")
PY
```

Commit locally only:

```bash
git commit -m "Initial control-plane governance checkpoint"
```

## Validation checklist

- `git check-ignore -v .infisical.json` reports ignored.
- Secret-shape scan runs on approved source/report dirs and reports counts only.
- `bash -n` checks shell scripts under `SCRIPTS/` and `RUNTIMES/`.
- `git diff --cached --name-only` contains no forbidden paths.
- No remote/push/GitHub creation in first checkpoint gate.

## Lesson

For secret-adjacent control-plane repos, first checkpoint is a repo-hygiene gate, not a source-control convenience step. Exact allowlist + dry-run + staged guard beats broad ignore rules or `git add .`.
