# Contained code-intelligence Node 22 smoke pattern

Use when user wants a code-intelligence repo, MCP-adjacent code graph, local CLI analyzer, or repo-indexing tool moved from evaluation into a safe local pilot without wiring it into Hermes/agent gateway yet.

Session pattern captured from the CodeGraph pilot on 2026-06-05.

## Goal

Prove the repo can build and perform one synthetic indexing/query/context loop on a disposable fixture, under the intended Node runtime, with no live repo indexing, no MCP install, no provider keys, and no agent config mutation.

## Safe lane shape

Create a workpack like:

```text
/path/to/your/workspace>-<repo>-deep-pilot/IMPLEMENTATION-PILOTS/<repo>-node22-smoke-vN/
  synthetic-fixture/
  scratch/<repo-src>/
  logs/
  cache/npm/
  cache/bun/
```

Use a persistent clone as the source, but build from a disposable archive/copy:

```bash
git -C /path/to/your/workspace> archive HEAD | tar -x -C <scratch>/<repo-src>
```

## Runtime proof

Prefer proving Node 22 in the command logs before any repo-specific command:

```bash
export npm_config_cache="<workpack>/cache/npm"
/usr/bin/env npx -y -p node@22 -c 'node --version; which node; npm --version; which npm'
```

If subsequent package-manager commands need that Node, prepend the npx-installed `node` bin path to `PATH`, and log `node --version` inside the build/smoke command.

## Install/build fallback

If `npm ci` hangs or is slow in a disposable scratch copy, do not turn the blocker into a repo rejection. Kill the stuck child process, then try a contained install/build fallback such as:

```bash
export BUN_INSTALL_CACHE_DIR="<workpack>/cache/bun"
cd <scratch>/<repo-src>
bun install --ignore-scripts
```

Then build deterministically with local dependencies. For TypeScript repos where `npm run build` only wraps `tsc` plus asset copies, a safe fallback is:

```bash
node node_modules/typescript/bin/tsc
# copy package-required static assets exactly as the build script would
```

Record the fallback in logs and the closeout. Do not edit upstream source just to make the smoke pass.

## Synthetic fixture

Create a tiny project with unique markers and symbols:

```js
export const user = 'verified-marker';

export function builduser(input) {
  return `user:${input}`;
}

export class user {
  constructor(name = 'coordinator') { this.name = name; }
  run(task) { return builduser(`${this.name}:${task}`); }
}
```

Only index/query this fixture during the first smoke. Do not point the tool at the user's real repos until this synthetic gate is green and a later promotion gate approves it.

## Smoke matrix

Minimum pass evidence:

1. Runtime: Node 22 version logged.
2. Build: package builds in scratch copy.
3. CLI shell: `--help` or equivalent works from built artifact.
4. API/index: init/index synthetic fixture succeeds.
5. Query: search for fixture function/class returns results.
6. Context: context-building or equivalent retrieval command produces a file containing relevant fixture context.
7. CLI query/status: status and query commands work against the synthetic fixture DB/index.
8. Hygiene: no MCP install, no agent config edit, no gateway restart, no provider key, no live repo indexing.

## Pitfalls

- A package-manager hang is a volatility signal; kill child processes and preserve logs. The durable lesson is the contained fallback path, not that the package manager or repo is permanently broken.
- For WASM/tree-sitter-heavy Node tools, use runtime flags recommended by the repo (for CodeGraph, `--liftoff-only` under Node 22+) before indexing.
- Do not report `GO for ecosystem wiring` from a synthetic smoke. The correct verdict is usually `GO for local contained pilot`, with live MCP/Hermes/agent gateway wiring still held.
- If tool-call caps interrupt tracker updates, final reports must distinguish operationally completed work from unupdated task-list state.
