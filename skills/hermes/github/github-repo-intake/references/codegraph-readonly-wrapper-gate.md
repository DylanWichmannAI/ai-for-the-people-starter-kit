# CodeGraph read-only wrapper gate

Use this after two clean contained CodeGraph pilots pass and user approves wrapper design.

## Trigger

user wants to make CodeGraph usable by coordinator/Claude/Codex/Hermes without live MCP wiring or direct source indexing.

## Proven gate from 2026-06-06 pilots

- Pilot 1 on a contained Odysseus copy: PASS WITH CONDITIONS because final state was clean, but `.env` / `.env.example` initially entered the target before purge/reindex.
- Pilot 2 on a contained CodeGraph source copy: CLEAN PASS.
- Independent review approved wrapper design, but kept live MCP/agent wiring on HOLD.
- Hardened wrapper gate passed with tests, hard caps, symlink handling, pinned CodeGraph binary validation, Node 22 validation, and output bounding.
- Additional wrapper smoke on RAG-Anything passed on a sanitized contained Python/YAML copy: 47 files, 917 nodes, 2,302 edges; `status/files/query/callers/callees/impact` succeeded; redlines blocked.
- Attempted GBrain smoke safely blocked before indexing because test fixtures contained secret-shaped strings; failed contained target was deleted after preserving sanitized evidence. Treat safe blocks as positive signals, not wrapper failures.
- MCP design gate passed review on 2026-06-06, contained implementation of a disabled-by-default local stdio MCP bridge passed with tests/direct stdio/temp `HERMES_HOME` smoke/independent implementation review, user default-profile config staging passed on 2026-06-07, live tool-surface review passed with independent read-only review, the first bounded enable/reload attempt timed out/reverted, and final user `/reload-mcp` verification passed on 2026-06-08. Live read-only MCP is now PASS for approved contained workspaces only; expansion remains HOLD.

## Wrapper requirements

- Pin a Node 22 executable for CodeGraph. Do not rely on ambient `node`; observed system Node v26 was refused by CodeGraph 0.9.9.
- Operate only on sanitized contained copies, never canonical/live source roots.
- Create contained targets with `git archive HEAD | tar -x` where possible so `.git/` and untracked files do not enter the target.
- Run pre-index disallowed-path and secret-shape scans before first index.
- Deny direct indexing of live roots such as agent gateway, Hermes, gateway, canonical repo-intake sources, or any config/credential directories.
- Allowlist read-only post-index commands only: `status`, `files`, `query`, `callers`, `callees`, `impact`.
- Block `codegraph install`, `codegraph serve`, MCP config writes, daemon/watcher modes, public/LAN exposure, cron wiring, gateway/agent gateway/Hermes restarts, and provider/account mutations.
- Bound and redact outputs before returning to agents or user-facing reports. Enforce hard caps, not only defaults: observed hardened wrapper gate used `MAX_LIMIT=50`, `MAX_TIMEOUT=300`, and `MAX_OUTPUT_BYTES=262144`.
- Refuse or remove symlinks before indexing contained copies; `git archive` can preserve symlinks, so prove a pre-index symlink scan.
- Pin executable trust: CodeGraph binary path should be pinned, Node must validate as v22, and wrapper manifests must store/check the CodeGraph binary hash for any MCP-facing path. Missing/blank/mismatched binary hash is HOLD.
- Log commands, target path, source HEAD, pre/post source status, pre/post scans, and index/query summaries.
- Treat graph results as navigation evidence, not authority; verify with normal file reads/search before code changes.

## Useful proof fields

Capture at minimum:

- Source repo path and HEAD.
- Source `git status --short --untracked-files=all` before/after.
- Source `.codegraph/` absence before/after.
- Target creation method.
- Target `.git/` absence.
- Target `.codegraph/` presence after index only.
- Pre-index disallowed-path hit count.
- Pre-index secret-shape finding count.
- Indexed `.env` detection result.
- CodeGraph version and Node version/path.
- `status --json` file/node/edge counts, languages, pending changes, worktree mismatch.
- Query/callgraph sample results and timings.
- Independent review verdict.

## Promotion ladder

1. Staged CLI on sanitized contained copies: allowed after clean pilot evidence.
2. Read-only allowlisted wrapper: allowed after second clean pilot + independent review.
3. MCP design gate: allowed to draft/review a local stdio MCP bridge only; no live config mutation.
4. Contained MCP implementation: PASS WITH CONDITIONS after explicit user approval; implementation lives under the design workpack, exposes only `status/files/query/callers/callees/impact`, uses workspace IDs only, duplicates wrapper boundary checks, disables resources/prompts/sampling/parallel, and passed unit/direct-stdio/temp-`HERMES_HOME` smokes.
5. Disabled default-profile config staging: PASS after separate user approval; `mcp_servers.codegraph_ro` is staged with `enabled: false`, `supports_parallel_tool_calls: false`, `sampling.enabled: false`, tools include exactly `status/files/query/callers/callees/impact`, and `hermes mcp list` shows disabled.
6. Live tool-surface review: PASS after isolated disabled-config probes, native FastMCP surface inspection, isolated simulated enabled registry probe, and independent read-only review. Evidence showed exactly six tools, no resources/prompts utilities, no sampling, no parallel-safe flag, no unsafe params, and no lingering probe process.
7. Live MCP/agent wiring: PASS after user `/reload-mcp` on 2026-06-08. Verification showed exactly six `mcp_codegraph_ro_*` tools, no extra surface, and bounded `status`/`query` calls succeeded on approved contained workspace `rag-anything-20260606`. This is not approval for broader wiring: new workspace prep/indexing, live source roots, HTTP/SSE/listener mode, `serve`, `install`, daemon/watchers, and restarts remain HOLD.

## Live enable/reload verification rules

Status: this gate passed once on 2026-06-08 for `codegraph_ro` after user originated `/reload-mcp`; keep these rules for future reloads, regressions, or adding additional workspaces.

When user says to proceed with a bounded enable/reload gate, do not treat config staging or `hermes mcp list` as live proof:

- `hermes mcp list` proves only the configured surface (for example enabled/disabled and selected tool count). It does not prove the running gateway has reloaded the MCP registry.
- When auditing `config.yaml` directly, `mcp_servers.<name>.tools` may be a dict like `{include: [...], resources: false, prompts: false}`. Count `tools.include`, not `len(tools)`, or you will falsely report 3 selected tools instead of the intended six.
- API server health (`/health`) and OpenAI-compatible API turns prove the API server is alive, not that gateway slash commands were executed. The API path creates fresh `AIAgent` turns and does not route `/reload-mcp` through the gateway slash-command handler.
- The approved no-restart live path is the running gateway's `/reload-mcp` command, with one-time approval if the prompt-cache warning appears. This is an in-process MCP reconnect, not a gateway/agent gateway/Hermes restart.
- Treat a reload transcript that says `No MCP tools available` as an explicit live-surface failure, even if `hermes mcp list` says the server is enabled/configured. Do not proceed to a bounded read-only call unless the live turn exposes the expected `mcp_codegraph_ro_*` tools.
- Before enabling, prepare a pre-approved revert path or get explicit user approval for the revert write in the same turn. Tool approval guards may block automatic config writes after a failed reload; if that happens, stop and ask for explicit revert approval rather than trying alternate write routes.
- After reload, PASS requires live evidence of exactly the intended tool surface plus one bounded read-only call (`status` or small `files` first) against an approved workspace ID.
- If any extra tool/resource/prompt/sampling/parallel surface appears, no MCP tools appear, or a bounded read-only call drifts outside the approved workspace, immediately HOLD and revert to the pre-enable config backup.
- Never close this gate as PASS while the actual reload or bounded live call is still pending; record it as HOLD with the specific missing proof.

## Caveats

- Broad symbol queries can still return constants, scripts, tests, docs, or changelog hits after the best match.
- Class-level callees may be sparse; method-specific callgraph queries are more useful.
- Conservative filename sanitization can remove legitimate source files whose names include words like `token`; record sanitize actions and treat resulting graph coverage as partial.
- Shape-based secret scans can flag public fake keys/test fixtures. Do not let this become a multi-day HOLD by default: classify the finding without printing raw values, remove/exclude clearly fake fixture/docs/example files from the contained target, record the sanitize action, rerun pre-index scan, and continue. HOLD only when the finding looks like a real credential, cannot be safely classified, or sanitizing would destroy the repo's core value.
- When a new contained workspace prep safeblocks before indexing, still produce the requested proposed registry diff as an explicit **NO-OP / HOLD** artifact, verify source and registry boundaries, and update handoff/closeout. See `references/codegraph-contained-workspace-safeblock-closeout.md`.
- CodeGraph is a speed/navigation tool, not a security boundary by itself.
