# Operational final-push closeout pattern

Use when user asks for an aggressive "finish this now / get to 100% operational" pass on the local machine / coordinator / Hermes / agent gateway stack.

## Durable lesson

Do the maximum safe work, but report operational truth precisely. A system with live core services can be **usable** while still **HOLD** for owner-gated capabilities. Do not call it 100% if the remaining work requires user, Claude Code, Codex auth, macOS privacy permissions, service restarts, provider/account changes, or live `.agent gateway` mutation.

## Closeout sequence

1. Run the low-blast-radius health/readiness checks first.
2. Apply only safe local fixes that do not require restarts, secrets, provider/account mutation, or live config ownership changes.
3. Validate each fix immediately with a syntax/check command or a rerun of the affected probe.
4. Write the canonical closeout report early, before optional companion artifacts, so a tool/session cap still leaves durable state.
5. In the report, separate:
   - **Done / verified**
   - **Files actually written**
   - **Companion files still pending**
   - **Owner-gated HOLD items**
6. If tool/session budget is nearly exhausted, stop creating new companion artifacts and preserve an accurate final packet rather than claiming future files exist.

## PASS/HOLD framing

- **PASS**: verified now, with evidence or successful probe.
- **HOLD**: blocked by permission, auth, restart/update, source review, service ownership, or user approval.
- **Not a blocker**: inactive optional plugin surfaces when the active provider/path is healthy.

## Typical owner-gated HOLD categories

- macOS Accessibility / Screen Recording permissions for computer-use drivers.
- Codex/Claude/provider authentication recovery.
- Dashboard or launch service start/restart decisions.
- Gateway restarts or Hermes/agent gateway updates.
- `.agent gateway` structural/source changes.
- Anything involving secrets, public sends/posts, GitHub/provider/account/DNS/payment mutation.

## Reporting pitfall

Do not list intended companion files as completed. If a report names a Desktop mirror or Claude/Codex prompt that was not actually written before cap/interrupt, explicitly mark it **not yet written** in the final response.
