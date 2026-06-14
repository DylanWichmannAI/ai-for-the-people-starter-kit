# user platform news sweep

Use this reference when user asks for “latest updates/news on the platforms we use.” Favor official sources and operational implications over raw headlines.

## Source priority

1. Official RSS/Atom/changelog feeds.
2. GitHub releases API for open-source tools.
3. npm registry metadata for CLI package versions.
4. Official sitemaps/product pages when feeds fail.
5. Search only as a fallback to locate official pages; label third-party leads as unverified.

Never preserve token-bearing URLs. Redact OAuth/query values such as `code`, `state`, `client_id`, `redirect_uri`, `scope`, and `code_challenge`.

## Platforms to cover for the user’s current stack

- Anthropic / Claude / Claude Code
- OpenAI / Codex / ChatGPT
- Google Jules / Gemini / Google Labs
- Kimi / Moonshot / OpenRouter providers
- GitHub / Copilot / GitHub MCP
- VS Code
- Hermes Agent / coordinator
- Google Workspace
- Vercel
- Cloudflare / Wrangler / Tunnel
- Infisical
- PostgreSQL
- LightRAG
- Telegram
- Discord
- agent gateway / sandbox agent internal repos
- legacy agent only as historical/decommissioned-watch state

## Feed/page quirks found 2026-05-07

- Anthropic RSS guesses returned 404 (`/news/rss.xml`, `/rss.xml`, `/feed.xml`, `/news.xml`, `/news/rss`). Use `https://www.anthropic.com/sitemap.xml` and filter `/news/` URLs.
- OpenAI feeds worked: `https://openai.com/news/rss.xml`, `https://openai.com/blog/rss.xml`; OpenAI Developers feed also worked on 2026-05-12: `https://developers.openai.com/rss.xml`.
- Claude Code current-source anchors verified on 2026-05-12: npm `https://registry.npmjs.org/@anthropic-ai/claude-code/latest`, GitHub repo `https://api.github.com/repos/anthropics/claude-code`, raw changelog `https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md`, docs `https://docs.anthropic.com/en/docs/claude-code`.
- Google AI and Labs feeds worked: `https://blog.google/technology/ai/rss/`, `https://blog.google/technology/google-labs/rss/`.
- GitHub changelog feed worked: `https://github.blog/changelog/feed/`.
- VS Code feed worked: `https://code.visualstudio.com/feed.xml`; GitHub release API for VS Code also worked: `https://api.github.com/repos/microsoft/vscode/releases/latest`.
- Cloudflare changelog feed is `https://developers.cloudflare.com/changelog/rss.xml`; `https://developers.cloudflare.com/changelog/index.xml` returned 404. Also use `https://blog.cloudflare.com/rss/`, `cloudflare/cloudflared`, `cloudflare/workers-sdk`, and npm `wrangler`.
- Vercel RSS guess `https://vercel.com/changelog/rss` returned 404; scrape `https://vercel.com/changelog` if needed and use npm `https://registry.npmjs.org/vercel/latest` for CLI metadata.
- MCP canonical repo checks: `modelcontextprotocol/typescript-sdk`, `modelcontextprotocol/python-sdk`, and `modelcontextprotocol/servers` worked; `modelcontextprotocol/sdk/releases/latest` returned 404 and should not be used as the canonical SDK release endpoint.
- Infisical changelog path returned 404; homepage exposed `/feed.xml`, but GitHub releases are better for current product versions.
- PostgreSQL news feed is `https://www.postgresql.org/news.rss`; several `/about/news/...` guesses returned 404.
- Telegram `https://telegram.org/blog/rss` returned HTML, not RSS; scrape `https://telegram.org/blog`.
- OpenRouter `https://openrouter.ai/rss.xml` returned HTML; use `https://openrouter.ai/announcements/feed.xml`.
- Moonshot changelog guess failed; use official Kimi model pages and clearly label third-party search leads.

## Output shape user prefers

Keep it terse and operational:

1. Timestamp and source type.
2. Bottom-line routing implications first.
3. Platform-by-platform bullets.
4. Separate official updates from package/version metadata and third-party leads.
5. End with concrete routing decisions for Jules/Codex/Claude/Hermes/GitHub hygiene.

## Routing implications captured from the sweep

- Jules belongs as a cloud GitHub async PR/draft builder, not a trusted plan-only executor. Pull without apply, inspect, then apply through rollback-capable lanes.
- Codex remains primary local fixer/reviewer; avoid alpha CLI releases unless a blocker requires them.
- Claude Code remains high-context terminal power lane; coordinator/Hermes still must not restart gateways.
- GitHub MCP secret scanning and Copilot CLI plugin updates are relevant to hygiene/security lanes.
- OpenRouter response caching and price notices are cost-monitoring inputs.
- Infisical/Vercel release notes matter before relying on automated deploy secret sync.
- agent gateway/sandbox agent news comes from local/private git/handoff state, not public vendor feeds.
