# Computer-use smoke discipline

Session-derived note for future maintainers.

## Trigger

User asks for a "computer-use smoke" or similar short validation of the macOS background desktop driver.

## Durable lesson

Treat this as a narrow tool-reachability check, not a general Mac/system health audit. The correct proof is that the `computer_use` tool can list apps and capture a scoped native app without raising windows, moving the user's cursor, or changing state.

## Good evidence shape

- `list_apps` succeeds and returns running apps/window counts.
- Scoped `capture` succeeds against a low-risk app, usually Finder.
- Report capture mode (`ax`, `som`, or `vision`) and a compact signal such as AX/element count if available.
- State that no clicks/typing/permission dialogs/secrets were touched.

## Anti-patterns

- Substituting browser tools or shell checks and calling that a computer-use smoke.
- Expanding into unrelated stack monitoring, repo checks, memory/RAG audits, or service health unless the user explicitly asked for those too.
- Clicking or typing during a smoke without explicit permission.
