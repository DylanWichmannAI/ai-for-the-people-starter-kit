# Hermes context window provider-route diagnosis

Use this reference when user asks why a Hermes session is compacting early, why the advertised model context is not active, or why a model slug shows different context sizes in different clients.

## Durable lesson

Model name alone is not enough. Context length must be checked for the **active provider route** and transport.

For Hermes on the user's stack, `gpt-5.5` can mean two different effective windows:

- Direct/bare OpenAI route: `gpt-5.5` may advertise about `1,050,000` tokens.
- ChatGPT Codex OAuth / `openai-codex` route: `gpt-5.5` may be detected/capped around `272,000` tokens.

So if Hermes config says provider `openai-codex`, do not promise or assume a 1M window just because the model name is `gpt-5.5`.

## Diagnostic pattern

1. Load `hermes-agent` first because this is Hermes Agent behavior.
2. Inspect active config without printing secrets:
   - `/path/to/your/workspace
   - `/path/to/your/workspace
3. Confirm:
   - `model.provider`
   - `model.default`
   - `model.base_url` or custom provider route
   - compression settings: `compression.threshold`, `target_ratio`, `protect_last_n`
4. Verify with Hermes' own environment/venv when importing Hermes internals. System Python may not have the repo dependencies.
5. Explain compaction against the detected active context, not the theoretical model max.

## Communication shape for user

Be blunt and short:

- "Same model slug, different backend cap."
- "Active route is X tokens; direct route is Y tokens."
- "Compression threshold applies to the active route, so threshold 0.5 on 272k starts around 136k."
- "Do not force `model.context_length: 1050000` on a backend that is really capped lower; it risks hard failures."

## Safe fix ladder

1. For true long-context work, route Hermes through a provider that actually exposes the target window.
2. If staying on the lower-cap route, tune compression threshold only after stating that this increases usable room but does not create 1M context.
3. Avoid mutating provider/API config without the user's explicit approval.
4. Keep credential values as `[REDACTED]` in all reports.
