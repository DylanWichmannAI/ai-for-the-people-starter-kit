# CodeGraph / code-intelligence one-repo contained pilot

Use after a synthetic code-intelligence smoke has passed and user approves testing the tool on one real repo copy. This is the promotion step between `synthetic fixture works` and any MCP/Hermes/agent gateway wiring.

Session pattern captured from the Odysseus CodeGraph one-repo pilot on 2026-06-06.

## Goal

Prove the code-intelligence tool adds value on one real repo while preserving mutation boundaries and secret hygiene. The correct default verdict is:

- `PASS` for staged, on-demand CLI use on contained repo copies.
- `HOLD` for live MCP/agent wiring until another clean pilot plus wrapper design passes.

## Workpack shape

Use a Desktop implementation-pilot folder with explicit source and target paths:

```text
/path/to/your/workspace>-repo-deep-pilot/IMPLEMENTATION-PILOTS/<tool>-one-repo-<target>-pilot-<timestamp>/
  target-repo/
  logs/
  CODEGRAPH-ONE-REPO-PILOT-CLOSEOUT.md
```

Source repo remains canonical under:

```text
/path/to/your/workspace>
```

Never index the canonical source directly during this gate. Copy or archive it into `target-repo/` first.

## Pre-index guardrails

Before the first index, not after:

1. Capture source status before copy/index.
2. Create the contained target copy.
3. Remove/exclude `.env`, `.env.*`, credential stores, caches, logs, node_modules, virtualenvs, `.git`, prior indexes, and obvious generated data directories from the target copy.
4. Run a secret-shape scan on the target copy. If findings are clearly fake fixtures/docs/examples, remove or exclude those files from the contained target without printing raw values, record the sanitize action, rerun the scan, and continue. Stop only if a finding looks like a real credential, cannot be safely classified, or cannot be removed without invalidating the pilot.
5. Capture target file counts and skipped paths.
6. Confirm no agent config, MCP config, gateway config, crons, Cloudflare routes, or provider settings are touched.

- If `.env` or real secrets enter the first index, treat it as a hygiene miss: purge the target, delete/rebuild the index, document it, and add a stricter pre-index guard for the next run. If only fake fixture/docs/example secret-shapes are found before first index, sanitize/exclude them and proceed instead of converting the whole repo pilot into a final HOLD.

## Minimum evidence

Capture logs for:

1. Runtime versions: Node/tool version and exact binary path.
2. Sanitized snapshot size: total files and language counts.
3. Pre-index purge proof: target file/path scan proving `.env`, `.env.*`, credential stores, caches, logs, node_modules, virtualenvs, `.git`, prior indexes, and obvious generated data directories were excluded before first index.
4. Index status: initialized, file count, node count, edge count, backend, DB size, pending changes/worktree mismatch.
5. Query proof: at least 3-4 real symbols/classes/functions from the target repo.
6. Call graph proof: callers/callees or impact output for at least one meaningful symbol.
7. Baseline comparison: plain file search for the same symbols, with timing if cheap.
8. Mutation boundary: source repo status before/after, target repo status, and proof `.codegraph/` did not land in canonical source.
9. Secret hygiene: scan target copy, logs, and closeout for common key/token/private-key shapes.
10. Independent review: give the reviewer evidence paths and ask for PASS / PASS WITH CONDITIONS / HOLD plus missed risks.

Independent review should be persisted as a log artifact, not only summarized in chat, so future sessions can verify the verdict without transcript search.

## Verdict rules

Use three staged/on-demand verdict levels:

- `PASS`: clean sequence and clean final state.
- `PASS WITH CONDITIONS`: final state is safe/useful, but evidence sequence had non-blocking gaps that must be fixed next time.
- `HOLD`: final state or evidence has a safety/value blocker.

`PASS for staged/on-demand CLI` requires:

- Real repo queries return symbol paths/line ranges or useful graph context.
- Source `git status --short` is captured before and after the pilot, with line counts or a diff summary.
- Canonical source has explicit logged proof that `.codegraph/` is absent after the run.
- Env/secret purge happens before the first index, not after.
- Logs prove `.env` / secret-shaped files are absent from the target and, where possible, from the indexed file list.
- No canonical source mutation attributable to the tool.
- No live-system wiring.
- No exposed server or public/LAN bind.
- No secrets in target/logs/closeout.
- Independent reviewer does not find a blocker.

Use `PASS WITH CONDITIONS`, not clean `PASS`, when final state is clean but any of these occurred:

- `.env` / `.env.example` or secret-shaped files entered the target before initial index and were only purged/reindexed later.
- Canonical source was already dirty and the pilot lacks reliable before/after source-status comparison.
- Reviewer finds query output useful but notes graph precision/noisy callees that require mandatory normal file-read/search fallback.

Keep `HOLD for ecosystem wiring` until:

- At least one more clean one-repo pilot starts with pre-index secret purge already in place.
- A read-only allowlisted wrapper exists.
- The wrapper has path allowlists, no write commands, no `serve`/network exposure by default, bounded output, and secret-scan/report hygiene.
- user explicitly approves exact integrations.

## user closeout shape

Keep it terse and operational:

- verdict: `PASS staged/on-demand`, `HOLD live wiring`;
- paths: pilot folder, source repo, target copy, binary used;
- numbers: runtime, indexed files, nodes, edges, query timings if available;
- query proof: symbol → file/line examples;
- containment: what was not touched;
- hygiene: secret scan result and any miss/fix;
- next gate: one more clean pilot, then wrapper design.

## Related support files

- `references/codegraph-readonly-wrapper-gate.md` — wrapper-design guardrails after the second clean CodeGraph pilot; includes Node 22 pinning, command allowlist, containment proofs, promotion ladder, and live MCP HOLD rules.

## Pitfalls

- Pin Node 22 for CodeGraph pilots/wrappers. the user's system `node` can be newer than CodeGraph accepts (observed Node v26.0.0 refusal on 2026-06-06); resolve a Node 22 executable with `npx -y -p node@22 -c 'node -p "process.execPath"'` and run CodeGraph through that path.
- Do not let success on one repo become implicit permission to install MCP or wire agents.
- Do not index canonical source directly; hidden indexes and WAL files are still mutations.
- A gitleaks/regex PASS on the closeout is not enough if the index DB was built before secret purge. Sequence matters.
- If final state is clean but sequence/evidence was imperfect, report `PASS WITH CONDITIONS`; do not smooth it into a clean `PASS` for user.
- Dirty canonical source does not automatically block contained-copy CLI use, but it does block a clean PASS unless before/after source status proves the tool caused no additional source mutation.
- Graph callers/callees can include generic/noisy matches; treat CodeGraph as navigation assistance and verify important conclusions with normal file reads/search.
- If tool-call caps interrupt task-list updates, final reports must distinguish operationally completed work from unupdated task-list state.
