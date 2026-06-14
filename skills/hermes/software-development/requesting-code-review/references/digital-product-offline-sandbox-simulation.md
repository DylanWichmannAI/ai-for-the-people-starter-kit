# Digital Product Offline Sandbox Simulation

Use this when a ZIP/buyer bundle is technically validated but user wants proof that a buyer can unpack it into a usable local workspace before a real human pilot or sale.

## Trigger

- User asks for a "test", "simulation", "sandbox", or "set up the system from the ZIP".
- A founder-ready/template ZIP exists and normal validation already passes.
- The next risk is setup comprehension / workspace shape, not code syntax.

## Pattern

1. Keep the simulation inside the existing product/project lane. Do not create live accounts, remotes, payments, provider mutations, public sends/posts, or service restarts.
2. Use the exact frozen ZIP path and SHA as the source artifact. Never silently test a rebuilt or different ZIP.
3. Extract into an isolated fake buyer Desktop under a sandbox folder, with zip-slip/path traversal guards:
   - reject absolute paths;
   - reject `..` path parts;
   - reject embedded `.git` paths.
4. Verify required buyer setup docs and templates exist before copying.
5. Copy the buyer workspace template into a fake `AI-Operator-Workspace`.
6. Copy/install starter agent/profile materials only into a fake sandbox home, not the real user home.
7. Create deterministic proof artifacts rather than calling real tools:
   - plan-only setup artifact;
   - simulated reviewer output;
   - one draft-only output file.
8. Initialize local-only git only after all deterministic artifacts are created, so final status reflects the true final workspace state.
9. Sanitize git environment before `git init` / `git commit`:
   - set sandbox `HOME`;
   - set `GIT_CONFIG_NOSYSTEM=1`;
   - set `GIT_CONFIG_GLOBAL` to an empty sandbox config file;
   - set `core.hooksPath=/dev/null` for git commands;
   - use an empty sandbox git template;
   - verify no remote.
10. Scan extracted kit + sandbox workspace for blocked filenames and credential-value shapes. Report counts/paths only, never values.
11. Write both Markdown and JSON evidence reports.
12. Run an independent read-only review of the harness and result. If review returns HOLD, patch harness and rerun before claiming PASS.

## Verdict Language

Use `PASS_OFFLINE_SANDBOX` only for offline filesystem/workspace proof. Explicitly say what it does **not** prove.

Manual gates that usually remain:

- real GUI app launch;
- real Claude/Codex/Hermes auth and prompt behavior;
- real private GitHub repo creation/visibility;
- real NotebookLM/account setup;
- live refusal tests;
- post-build review on the buyer machine;
- human pilot comprehension/friction.

## Pitfalls from this public AI library v0.2

- Git can inherit the user's real global hooks/config inside a sandbox. This invalidates the isolation claim. Sanitize the environment and verify empty global hooksPath.
- If you commit before creating proof output, the final git status becomes stale after proof files are written. Create all deterministic artifacts first, then initialize/commit.
- A simulation pass is not a family pilot/human pilot pass. Keep the human comprehension gate closed.
- Do not commit sandbox directories or generated ZIPs unless that is the explicit artifact policy. Commit reusable harness + curated reports; ignore local sandbox output.

## Example evidence fields

- source ZIP path
- source ZIP sha256
- source file count
- sandbox root
- extracted kit path
- fake workspace path
- fake home path
- checks list
- failures list
- manual gates list
- report paths
