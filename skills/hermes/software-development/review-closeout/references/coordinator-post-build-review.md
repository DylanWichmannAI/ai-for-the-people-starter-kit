---
name: coordinator-post-build-review
description: >
  Direct Hermes/coordinator version of the user's Claude Code `/post-build-review`: run deterministic build/lint/test/security checks plus direct Codex diff review after implementation, without routing through Claude Code unless fixes are needed.
version: 1.0.0
author: coordinator / Hermes
metadata:
  hermes:
    tags: [post-build-review, codex-review, verification, tests, security, user]
    related_skills: [coordinator-codex-review, requesting-code-review, codex, systematic-debugging]
---

# coordinator Post-Build Review

Use this after actual implementation/change work, when user asks to verify a build, review code/config/scripts, or decide whether a change is safe to ship/commit/use.

This is the Hermes-native replacement for Claude Code's `/post-build-review`. coordinator runs deterministic checks and Codex diff review directly from Hermes, then tells user whether to approve, fix, or stop.

## When to use

Run after changes to:

- code
- scripts
- configs
- validators
- sync tools
- auth/session logic
- gateway components
- cron/self-heal components
- legacy agent/agent gateway routing behavior
- doctrine overlays, handoff overlays, change registries, restart-control rules, or other live-stack authority docs
- anything that will be committed, shipped, or relied on operationally

Also use after multi-file operational mutations when a diff exists and deterministic checks matter.

For user doctrine/registry overlays, treat the review as material even if the files are Markdown/JSON rather than executable code: validate authority boundaries, stale status language, registry counters, rollback clarity, and secret redaction before commit/push.

For agent gateway relay/doctrine/source-lane commits, explicitly check these recurring failure modes before any push/PR alignment:

- Relay `TOOLS.md` / tool allowlists must not grant broad host `exec`, shell, or write powers just because `gateway` restart is denied. Telegram-facing relay agents should have narrow read/message/session/handoff primitives and audited bridge-wake request packets only.
- Restart-control doctrine must not say chat/agent-platform layers may directly patch host config. They may inspect, propose, validate, and prepare patch packets; user, Claude Code, or Codex terminal-grade paths own actual host config mutation and restarts.
- Link-intake prompts must not interpolate user-supplied URLs into shell command strings. Require argv/stdin-safe wrappers, scheme validation, and rejection of quotes/control chars/newlines.
- Scripts that call helper tools with credentials must build minimal per-command environments and redact captured stdout/stderr/error text before surfacing it in notes, reports, or chat.
- README/status tables must not overclaim rollout completion; distinguish active local foundation from propagation pending.

For legacy agent → agent gateway bridge/wake repairs, do not let green unit tests alone authorize live reload or canaries. Review the actual diff for these bridge-contract failure modes first:

- If inline sanitized issue context/nonce is added to a wake payload, the agent gateway gateway adapter must not still emit the old legacy agent HTTP/API workflow before the inline ACK/proof path; otherwise relays may still attempt forbidden localhost/private fetches.
- ACK-only eligibility must fail closed through a strict raw helper, not only `mode` + `fallbackFetchNeeded`: require assignment reason/mode, explicit empty raw `commentIds`, absent-or-explicit-empty raw `comments`, absent/null/empty raw `latestCommentId`, explicit raw booleans (`fallbackFetchNeeded === false`, `truncated === false`, `issue.descriptionTruncated === false`), absent-or-zero well-formed raw `commentWindow`, non-empty non-truncated inline proof context, and visible concrete nonce + route proof; malformed/mixed/empty-context cases should route through normal workflow/fallback instead of ACK-only.
- Proof marker checks must require concrete values, not labels: accept actual bridge nonce tokens such as `RR-...` / `rr-...` plus route evidence containing `agent gateway_gateway` and the expected relay/route segment; do not accept the bare words `nonce` or `expected route` as proof.
- Any structured wake renderer/prompt text and machine-readable wake JSON must be gated by the same strict raw ACK-only eligibility semantics (or a helper proven behaviorally equivalent). It is not enough for `execute()` to choose the normal workflow if appended structured prompt text says not to fetch legacy agent API, or if outbound/normalized JSON still preserves a raw `ackOnlyEligible: true` from an ineligible payload.
- Sanitize/redact all user-controlled issue fields that enter relay prompts or JSON, including titles as well as descriptions/bodies; for inline wake context, cover structured/quoted credential-like fields, bearer/JWT-like strings, DSNs, provider token forms, and private-key markers without printing raw fixtures.
- If description/body context is truncated, explicitly mark fallback/proof-needed state so nonce absence cannot silently pass when the nonce was beyond the excerpt.
- Keep `source` / `wakeSource` fallback semantics stable across heartbeat, coalesced context snapshots, and assignment wake payloads.
- Runtime reloads, legacy agent unpause, permission changes, and DWS/DWA canaries stay blocked until deterministic checks and diff review both pass.
- After a bridge wake or ACK-only duplicate-run diff finally passes deterministic checks + read-only Codex review, do not jump directly to canaries. Next gate is source closeout only: exact-stage the reviewed legacy agent source/test files and create a source commit if validation still passes. If legacy agent private remote hygiene is already verified (`origin` = user private `your-org/legacy agent`, public `upstream` push URL disabled), pushing that reviewed commit to private `origin` is allowed in the source-closeout lane; never push to public upstream. Live reload/restart/runtime activation and DWS/DWA canaries remain separate explicit approvals.
- During legacy agent source closeout, treat runtime health as insufficient proof of activation. A `200` health response and local listener on port `3100` only prove an old/new legacy agent process is alive; they do not prove the reviewed commit is loaded. If no registered owner service path is found, do not kill/restart the PID, do not use broad `launchctl`, and do not run canaries. Stop with a user/manual owner-process restart gate, then run DWS/DWA canaries only after user confirms the reload happened after the exact commit.
- After DWS/DWA ACK-only bridge canaries pass, inspect duplicate-run behavior before always-on production promotion. Use legacy agent API metadata and marker/count-only log checks, not raw logs/env/argv. A known failure mode is: the first strict ACK-only agent gateway gateway assignment run succeeds but has result JSON containing only lifecycle fields (`endedAt`, `runId`, `startedAt`, `status`), so `buildHeartbeatRunIssueComment(...)` returns null; legacy agent's issue-comment backstop then queues exactly one `missing_issue_comment` automation retry that also succeeds and becomes `retry_exhausted`. Fix direction: preserve the generic comment-required backstop, but for successful strict ACK-only bridge assignments synthesize a safe generic summary/comment (no title/body/comments/secrets/raw logs) so the first run is `satisfied` and no duplicate retry is queued. Regression tests should prove ACK-only creates one run/comment and normal no-comment issue runs still retry once then stop.
- When reviewing an ACK-only duplicate-run fix, reject any implementation that passes a generic `adapterResult.summary` into legacy agent issue-comment creation for all successful issue-bound runs, or injects broad assistant/event/payload text into `resultJson.summary` merely to satisfy the policy. The issue-comment-safe path must be explicitly ACK-only and constant/trusted; generic non-ACK issue-bound successes with no safe result JSON comment must still queue the `missing_issue_comment` retry.
- For ACK-only duplicate-run fixes after the assistant/event summary gap, allow the adapter's top-level `summary` to preserve gateway assistant/event ACK text for display/reporting while `resultJson.summary` receives only the safe constant `agent gateway bridge ACK completed for the assigned issue.` when strict ACK-only eligibility is true and the result JSON itself has no top-level or nested result text. Still reject implementations that copy assistant/event/payload text into `resultJson.summary`, or inject the constant over explicit gateway result text in `latestResultPayload.result.summary`, `latestResultPayload.result.result`, `latestResultPayload.result.message`, top-level payload text, or nested `payloads[].text`. `resultJsonWithSummary(...)` should refuse constant injection when the result JSON contains top-level or nested result text.

## When to skip

Skip the full Codex diff-review path for:

- pure read-only audits
- plan-only reviews before execution; use `coordinator-codex-review` instead
- exact small wording corrections already validated by grep/JSON checks
- prompt packs and summaries
- creator-intel triage with no executable changes, unless user asks coordinator to approve the produced artifact

### Lightweight report-artifact verification

When user asks coordinator to approve a low-risk Markdown/report artifact after Codex execution, especially a creator-intel triage report, do not run the full Codex reviewer loop by default. Run a fast deterministic artifact review instead:

1. Read the produced report path directly.
2. Verify required sections from the prompt are present.
3. Verify allowed action/status vocabulary if the prompt constrained labels.
4. Run a non-printing secret-pattern scan on the report content and report counts only.
5. Check `git status --short` and confirm dirty state matches the claimed changed file(s).
6. Run `git diff --check -- <changed-file>` for whitespace/patch hygiene.
7. Confirm red-line scope from the artifact and repo state: no unexpected files, no `.agent gateway` writes, no commits/pushes/restarts/crons implied.
8. If clean, give a short APPROVED-style verdict and the next paste-ready plan prompt. If any scope/secret/dirty-state mismatch appears, require revision before proceeding.

This avoids over-review drag while still grounding the user's approval in actual file evidence rather than Codex's self-report.

## user posture

Default mode is **review/report**, not auto-fix, for live-stack files. coordinator can recommend fixes or give user a Claude Code prompt. Auto-fix only if user explicitly asks and the scope is safe.

Never use this to restart gateway, toggle crons, unpause legacy agent, edit secrets, or mutate live data.

## Workflow

### 1. Scope detection

From the repo/workdir being reviewed:

```bash
git status --short
git rev-parse --show-toplevel
```

Detect diff target without mutating the index:

```bash
UNTRACKED_LIST=$(mktemp /tmp/coordinator-post-build-untracked-XXXXXX.txt)
git ls-files -z --others --exclude-standard > "$UNTRACKED_LIST"

IS_MERGE=$(git rev-list --parents -n 1 HEAD 2>/dev/null | awk '{print NF}')
if ! git diff --quiet HEAD 2>/dev/null; then
  DIFF_REF="HEAD"
elif [ "$IS_MERGE" -gt 2 ] 2>/dev/null; then
  FIRST_PARENT=$(git rev-parse HEAD^1)
  DIFF_REF="$FIRST_PARENT..HEAD"
elif git rev-parse HEAD~1 >/dev/null 2>&1; then
  DIFF_REF="HEAD~1..HEAD"
else
  DIFF_REF="$(git hash-object -t tree /dev/null)..HEAD"
fi
```

If not in a git repo, ask user which files to review; do not guess.

### 2. Project detection

Check marker files:

- Node: `package.json`, `pnpm-lock.yaml`, `yarn.lock`, `bun.lockb`
- Python: `pyproject.toml`, `setup.py`, `requirements.txt`
- Rust: `Cargo.toml`
- Go: `go.mod`

Monorepos: run checks only for affected packages where practical.

### 3. Deterministic checks

Run available checks. Missing tools are SKIP, not FAIL.

Node:

```bash
# choose runner: pnpm if pnpm-lock.yaml, yarn if yarn.lock, bun if bun.lockb, else npm
pnpm test
pnpm lint
pnpm typecheck || pnpm exec tsc --noEmit
pnpm build
```

Python:

```bash
python -m pytest
ruff check .
pyright . || mypy .
```

Rust:

```bash
cargo test
cargo clippy -- -D warnings
cargo build
```

Go:

```bash
go test ./...
go vet ./...
go build ./...
```

Collect all results. Do not stop at first failure.

### 4. Static security scan on diff

Do **not** use plain `grep` that prints matching lines for secret-like patterns. That can re-leak the exact value during the review. Use a non-printing scanner for secrets: report counts, filenames, and line numbers only, never matched text.

For user shell/ops routine packs, explicitly review scanner logic at two levels:

- discovery filter: which repos/files are selected for scanning
- inner traversal filter: what the scanner does after a repo/source is selected

A safe discovery filter is not enough if the called scanner later traverses forbidden trees such as `sessions/`, `.jsonl`, `assistant-config-dir/projects/*/`, or transcript/cache archives. Check both the shell wrapper and the scanner command flags/config.

If a routine promises not to traverse forbidden directories, post-filtering with `grep -v` after `find` is not enough: `find` may already have walked those directories. Require prune-first discovery with `find ... -prune` (or equivalent), then still validate the inner scanner uses a sanitized source or exclude config.

Also inspect path-matching regexes for file-vs-directory edge cases. Patterns like `/(credentials|secrets)(/|$)` can miss relative paths such as `credentials/foo` or `secrets/foo` if they require a leading slash. Include tests or review examples for both root-level and nested paths.

When reviewing health/status parsers, separate true failure tokens from explanatory text. Do not let phrases like `(never exited)` or historical annotations count as RED/FAIL unless the parser is intentionally classifying that condition as unsafe.

When reviewing offline SQLite/DB tooling that claims dry-run, sanitized-fixture, or fixture-only safety, explicitly check fail-closed DB open behavior and path/sanitization edge cases:

- `sqlite3.connect(path)` defaults to read-write-create and can create a new DB file even in dry-run before later failing. Dry-run modes should require the DB to already exist and use a read-only SQLite URI such as `file:<path>?mode=ro`.
- A path guard that only blocks production directories (for example `.agent gateway`) is not enough if `--write` can mutate any arbitrary non-production SQLite DB with the expected table shape. Require an explicit fixture/temp allowlist or fixture sentinel marker before write mode.
- For sanitized URL fixtures, stripping query strings/fragments is not enough: `urlsplit(...).netloc` preserves URL userinfo such as `user:pass@example.com`. Rebuild netloc from `hostname` plus optional `port`, or reject credential-bearing URLs, and add a regression test for `https://user:pass@example.com/path?x=1#frag`.
- URL sanitizer fail-closed paths must not echo raw malformed URLs into exceptions, stderr, logs, reports, or `coordinator_REVIEW_REQUEST` output. If parsing fails (for example netloc exists but hostname is absent), raise a generic structural error or sanitized hint only, and test that raw userinfo/query/fragment text is absent from the error.
- URL sanitizers must handle non-absolute and malformed URL-ish values, not return them unchanged with query/fragment/userinfo-like text. Test `example.com/path?x=1#frag`, `//example.com/path?x=1#frag`, and `user:pass@example.com/path?x=1#frag`. Either strip query/fragment safely for all parse shapes or fail closed with a generic error.
- Accessing parsed URL properties can itself raise raw-input exceptions, especially `parsed.port` on invalid ports. Wrap `urlsplit()` and property access (`hostname`, `port`) and re-raise a generic sanitizer error; test invalid port and malformed netloc stderr omit raw input.
- For fixture/report output guards, test equality and parent-boundary cases, not only outside-directory paths. `Path.relative_to(parent)` succeeds when `path == parent`; if the target is a directory path like `fixtures/` or `REPORTS/`, writers may create temp files in the project root via `target.parent`. Reject output/manifest paths equal to the allowed directory, require target parents under the allowed directory, and clean up temp files on failure.
- For atomic report/fixture writers, reject predictable temp paths that can be pre-created as symlinks/hardlinks. `Path.write_text()` on a fixed `.output.tmp` path follows symlinks before `replace()`, which can write outside the allowed directory and then move the symlink into place. Require unique exclusive temp-file creation in the resolved allowed directory (`tempfile.NamedTemporaryFile(delete=False, dir=allowed_dir, prefix=...)` or `os.open(..., O_CREAT|O_EXCL|O_NOFOLLOW)`), close/fsync if needed, then replace and unlink that exact temp file on failure. Add a symlink-preexisting-temp regression test for high-risk report writers.
- Add regression tests for: missing dry-run DB path returns nonzero and creates no file; production path is rejected before connect; arbitrary non-production DB write target is rejected unless fixture/temp/sentinel-approved; fixture/temp DB write still works; URL userinfo cannot survive sanitization; output/manifest paths set to the allowed directory are rejected; pre-existing temp symlink cannot redirect atomic writes.
- For production DB promotion/writeback code, reject implementations that add backup/rollback helpers but do not gate the actual production write path on verified backup proof before opening a writable production connection. A reviewed dry-run manifest is necessary but not sufficient. Probe by monkeypatching/stubbing the production DB path to a temp DB and confirming simulated production writeback fails closed without a backup/proof argument, then succeeds only after read-only integrity + metadata/count comparison against the backup proof.
- Backup-proof JSON must not be trusted as self-authenticating. During production write preflight, the code must resolve the proof's `backup_path`, require approved `.bak` basename shape, verify the actual backup file exists and is nonzero, open that `.bak` read-only, run integrity/metadata/count comparison against the current read-only source proof, and fail before opening a writable connection if the file is missing, stale, mismatched, or unreadable. Add a regression probe where a valid-looking proof JSON points at a nonexistent `.bak`; simulated production writeback must fail closed and write zero rows.

```bash
python3 - <<'PY'
import re, subprocess, sys
from collections import defaultdict

diff_ref = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
diff = subprocess.run(['git', 'diff', diff_ref], text=True, capture_output=True, check=False).stdout
patterns = {
    'literal_secret_assignment': re.compile(r'(api_key|secret|password|token|passwd)\s*=\s*["\'][^"\']{6,}["\']', re.I),
    'generic_token_shape': re.compile(r'(sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|xoxb-[A-Za-z0-9-]+|eyJ[A-Za-z0-9_-]{30,})'),
}
counts = defaultdict(int)
files = set()
current_file = None
for line in diff.splitlines():
    if line.startswith('+++ b/'):
        current_file = line[6:]
    if not line.startswith('+') or line.startswith('+++'):
        continue
    for name, pat in patterns.items():
        if pat.search(line):
            counts[name] += 1
            if current_file:
                files.add(current_file)
print('secret_pattern_counts=', dict(counts))
for f in sorted(files):
    print('secret_pattern_file=', f)
PY "$DIFF_REF"
```

For unsafe-code patterns that do not contain secrets, line-printing is acceptable but still keep output concise:

```bash
git diff "$DIFF_REF" | grep '^+' | grep -E 'os\.system\(|subprocess.*shell=True|eval\(|exec\(|pickle\.loads?\(' || true
git diff "$DIFF_REF" | grep '^+' | grep -E 'execute\(f"|\.format\(.*SELECT|\.format\(.*INSERT|innerHTML\s*=' || true
```

Any real secret-pattern hit is material. Reports must say only the class, count, file path, and remediation. Never quote the matched value, prefix, suffix, or full hash.

### 5. Prepare diff/context for Codex

```bash
REVIEW_ID=$(uuidgen | tr '[:upper:]' '[:lower:]' | head -c 8)
DIFF_FILE="/tmp/coordinator-post-build-diff-${REVIEW_ID}.patch"
CONTEXT_FILE="/tmp/coordinator-post-build-context-${REVIEW_ID}.md"
REVIEW_FILE="/tmp/coordinator-post-build-codex-${REVIEW_ID}.md"
STDERR_FILE="/tmp/coordinator-post-build-codex-${REVIEW_ID}.stderr"

git diff "$DIFF_REF" > "$DIFF_FILE"

if [ -s "$UNTRACKED_LIST" ]; then
  echo "" >> "$DIFF_FILE"
  echo "# === UNTRACKED NEW FILES ===" >> "$DIFF_FILE"
  while IFS= read -r -d '' f; do
    echo "" >> "$DIFF_FILE"
    echo "--- /dev/null" >> "$DIFF_FILE"
    echo "+++ b/$f" >> "$DIFF_FILE"
    sed 's/^/+/' "$f" >> "$DIFF_FILE"
  done < "$UNTRACKED_LIST"
fi
```

For operational overlays where each changed file has a timestamped backup, generate a backup-to-current diff instead of relying only on repo diff. Sanitize before sending to Codex: redact token-like values, API keys, passwords, connection strings, and any partial secret prefixes. Include in the context:

- backup path → current path pairs
- exact files in scope
- deterministic checks already run, e.g. JSON parse/count validation and grep checks
- user red lines
- known expected invariants, e.g. change-registry stats must match counted `completion_status` values

Do not include raw secret material in either `$DIFF_FILE` or `$CONTEXT_FILE`.

Write context to `$CONTEXT_FILE`:

- repo path
- changed files
- purpose of change
- deterministic check results
- static scan results
- user red lines if relevant

### 6. Codex diff review

```bash
codex exec -m gpt-5.5 \
  --config 'model_reasoning_effort="xhigh"' \
  --sandbox read-only \
  --skip-git-repo-check \
  -o "$REVIEW_FILE" \
  "You are a senior code reviewer performing post-build verification.

Read context at $CONTEXT_FILE and diff at $DIFF_FILE.

Evaluate each changed file for:
1. Logic correctness
2. Edge cases and boundary conditions
3. Error handling
4. Regressions
5. Security: injection, XSS, auth bypass, secret exposure, unsafe filesystem/process/network behavior
6. Rollback/fail-closed behavior for operational changes

For each finding, use exactly:
FINDING: <CRITICAL|IMPORTANT|MINOR> | <file>:<line> | <description>
FIX: <suggested fix>

End with exactly one of:
VERDICT: PASS
VERDICT: FAIL

PASS = zero CRITICAL or IMPORTANT findings.
FAIL = any CRITICAL or IMPORTANT finding exists." 2>"$STDERR_FILE"
```

Verdict parsing:

- Last `VERDICT: PASS` / `VERDICT: FAIL` wins.
- Missing verdict = FAIL-closed.
- Codex non-zero exit = infrastructure failure; report separately.

### 7. Consolidated verdict

Use this format:

```text
# coordinator Post-Build Review Report

## Scope
- repo:
- diff ref:
- files changed:

## Deterministic Checks
- Build: PASS/FAIL/SKIP
- Types: PASS/FAIL/SKIP
- Lint: PASS/FAIL/SKIP
- Tests: PASS/FAIL/SKIP
- Security scan: PASS/FAIL

## Codex Review
- Verdict: PASS/FAIL/INFRA ERROR
- Critical:
- Important:
- Minor:

## Overall Verdict
PASS / FAIL / INCONCLUSIVE

## Required Fixes
- ...

## Safe Next Action
Approve / send fix prompt to Claude Code / stop / run narrower test
```

## Auto-fix policy

Default: do **not** auto-fix live-stack changes from coordinator unless user explicitly approves.

For `.agent gateway` / `assistant-config-dir` structural overlays, prefer a Claude Code fix prompt over coordinator patching directly, unless user explicitly authorizes coordinator to edit those files. The prompt must name the exact files allowed and repeat red lines: no gateway restart, no launchctl/crontab/schedule enablement, no push, no `--no-verify`, no raw secrets, no legacy agent unpause, no broad cleanup.

If user approves auto-fix:

1. Create non-destructive snapshot:
   - tracked: `git stash create`
   - untracked: copy to temp backup with manifest
2. Fix only CRITICAL/IMPORTANT findings.
3. Re-run deterministic checks and Codex review.
4. Max 2 fix cycles normally, 3 only for build-critical work.

Never use `git add`, `git commit`, `git stash push`, or destructive reset unless user explicitly asks.

## Safety rules

- No gateway restart.
- No cron toggle.
- No legacy agent unpause.
- No `.env` edits.
- No secret printing.
- No DB/storage deletion.
- No migrations unless separately planned and approved.
- No broad cleanup.
- Do not confuse Codex infra failure with code failure.

## Codex post-build callout model

Codex app cannot reliably call coordinator/Hermes directly from its approval/build flow unless a separate local watcher/webhook/inbox is deliberately built. Even when `claude` CLI is installed, do not default to Codex spawning Claude as a nested reviewer during mutation: it creates token waste, unclear authority, context leakage risk, and two-agent coordination failure. Preferred pattern: Codex writes a compact result/review-request artifact, user or a watcher hands that artifact to coordinator, and coordinator runs deterministic checks plus optional Claude/Codex reviewer-only passes externally.

Every high-risk Codex build prompt should require a post-build report with: scope, files changed, commands run, validation results, errors/blockers, exact dirty state, and an `coordinator_REVIEW_REQUEST` section. coordinator then runs this skill on the actual diff/report. If user wants a second-opinion Claude pass, coordinator invokes Claude CLI reviewer-only from outside Codex with sanitized evidence, no tools, no mutation.

## Claude Code finishing-review lane

For high-risk user autonomy packs, GitHub cleanup pilots, or when user explicitly wants both Codex and Claude input, use Claude Code only after coordinator has gathered deterministic evidence and Codex has completed the primary build/review.

Safe pattern:

```bash
claude -p "$(cat /path/to/compact-evidence-review-prompt.txt)" \
  --tools "" \
  --disable-slash-commands \
  --max-turns 1 \
  --max-budget-usd 1 \
  > /path/to/claude-finishing-review.md
```

The prompt should include file list, validation results, relevant excerpts, safety red lines, and exact verdict schema. Claude is reviewer only in this lane: no tools, no mutation, no gateway/service actions, no repo staging/commit/push.

If Codex timed out but partially completed work, first recover with a narrower Codex completion prompt and rerun deterministic checks before asking Claude for the finishing verdict.

## Relationship to `coordinator-codex-review`

- `coordinator-codex-review` = before execution, reviews plans.
- `coordinator-post-build-review` = after execution, reviews actual diff and checks.

Use both only for high-risk work. For low-risk work, avoid review drag.
