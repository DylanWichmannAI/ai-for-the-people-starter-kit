# Codex exact-stage commit pitfalls — 2026-05-06

Session context: user used coordinator prompts to exact-stage and locally commit nine finish-push report/prompt artifacts in `/path/to/your/workspace

## Reusable lessons

1. Preflight generated execution blocks with `bash -n` before giving user a paste-ready commit/stage block. Visual inspection missed syntax/paste fragility.
2. Avoid compact Python after control-flow branches in heredocs. Keep `continue`, `raise`, and subsequent statements on separate physical lines. A compact line around `continue ... text = p.read_text(...)` became syntactically invalid after paste/normalization.
3. Do not pipe data into `python3 - <<'PY'` and expect the piped data to be available on stdin. The heredoc consumes stdin. Use shell sorted-set comparisons, temp files, argv, or have Python run `git` itself.
4. For exact staging, verify both count and sorted allowlist equality before commit.
5. If `git diff --cached --check` fails only on reviewed Markdown/report trailing whitespace, prefer a minimal whitespace-only fix guarded by exact line-number checks, then restage the one file and rerun `git diff --cached --check`. Do not bypass the whitespace gate unless user explicitly approves bypass.
6. After Codex reports PASS, coordinator should independently verify: `git status --short --branch`, `git rev-parse HEAD`, `git show --name-status --format='' HEAD`, no staged files, exact file set, `git show --check`, and a non-printing secret-shape scan over the exact committed files.
7. Shell-backed command tools can misinterpret unquoted git pretty formats. In one closeout, `/usr/bin/git log -1 --format=%H%n%s%n%an <%ae>%n%ad --date=iso-strict` ran after a successful commit, but `<%ae>` was treated as input redirection and returned `/bin/bash: line 2: %ae: No such file or directory`. Use a quoted format string or avoid shell metacharacters, e.g. `--format=%H%x09%s` or `--format='%H%n%s%n%an %x3c%ae%x3e%n%ad'`.

## Known-good pattern fragments

- Shell syntax preflight: `bash -n <<'BASH' ... BASH`
- Staged set check:

```bash
actual_count="$(git diff --cached --name-only | wc -l | tr -d ' ')"
test "$actual_count" = "9"
expected_sorted="$(printf '%s\n' "${files[@]}" | LC_ALL=C sort)"
actual_sorted="$(git diff --cached --name-only | LC_ALL=C sort)"
test "$actual_sorted" = "$expected_sorted"
```

- Whitespace-only repair should assert the exact changed line list before writing, e.g. `changed == [3, 4, 5]`.
