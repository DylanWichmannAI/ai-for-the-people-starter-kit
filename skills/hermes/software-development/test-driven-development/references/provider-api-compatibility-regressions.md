# Provider/API Compatibility Regression Notes

Use this reference when a bug comes from an upstream provider accepting an OpenAI-compatible shape but rejecting one field, or when a route-level smoke test fails before reaching the code path it was supposed to test.

## Pattern: provider accepts OpenAI-compatible API but rejects temperature

Observed class:
- OpenAI reasoning models (`o1`, `o3`, `o4`, `gpt-5`) reject explicit non-default `temperature`.
- Kimi/Moonshot `kimi-k2.6` also rejected `temperature: 0.0` with: `invalid temperature: only 1 is allowed for this model`.

Regression test shape:
1. Add model-name classification tests for the restriction helper, including case variants.
2. Capture the outbound JSON payload with a monkeypatched HTTP client.
3. Assert `temperature` is omitted, not merely set to `1`, unless upstream docs explicitly require `1`.
4. Assert token parameter choice still survives (`max_tokens` or `max_completion_tokens`, depending on model).
5. Add endpoint-probe coverage too; smoke/probe code often builds payloads separately from normal chat code.

Security requirement:
- Reproduce provider failures with fake keys or sanitized labels.
- Never print raw API keys, auth headers, `.env`, DB rows, or provider account identifiers while debugging.

## Pattern: chat/session smoke fails before intended path

Observed class:
- A chat route called an ownership helper without passing the captured `session_manager`.
- The helper only had an in-memory fallback when the manager was passed.
- Result: a just-created/in-memory owned session could surface as `Session ... not found` before `session_manager.get_session()` ran.

Regression test shape:
1. Prefer behavior-level route tests when dependencies are manageable.
2. If the route module is heavy and the bug is a wiring regression, an AST test can cheaply assert the critical call contract, e.g. `_verify_session_owner(request, session, session_manager)` appears in both streaming and non-streaming handlers.
3. Keep AST tests narrow: check only the safety-critical call shape, not broad implementation structure.
4. After patching, run both the targeted unit tests and the live smoke matrix that originally exposed the failure.

## Completion gate

Do not report PASS after only adding tests. PASS requires:
- RED observed for the new regression tests.
- Minimal production patch applied.
- GREEN targeted tests.
- Original smoke/probe rerun.
- Secret-output check confirms no credentials or raw auth headers were printed/staged.
