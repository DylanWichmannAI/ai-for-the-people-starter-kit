# Codex OAuth for Goose — User Correction

## Trigger

user may say something like:

> For goose you idiot

while replying to an answer that treated Codex OAuth as general API/auth context.

## Meaning

He is not asking whether Codex OAuth can be used for raw OpenAI API calls. He is asking whether Goose can use his existing Codex OAuth session.

## Correct handling

Use Goose's `chatgpt_codex` provider path:

- Provider: `chatgpt_codex`
- Model: `gpt-5.5`
- Reasoning: `CHATGPT_CODEX_REASONING_EFFORT=xhigh`
- Config: `~/.config/goose/config.yaml`
- Token cache: `~/.config/goose/chatgpt_codex/tokens.json` with mode `600`

Do not ask user to paste a Kimi/OpenAI key when Codex OAuth can satisfy the Goose route. Kimi is fallback only.

## Security

Never print raw OAuth token/cache contents. Verify presence, file mode, and config shape only.
