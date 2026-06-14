# Client AI Community Bot Scoping — WhatsApp vs Telegram vs Community Platforms (2026-05-20)

## Trigger
Use when user asks whether a client-facing AI community assistant/bot can be sold, scoped, priced, or routed across WhatsApp, Telegram, Discord, Skool, Circle, Mighty Networks, Slack, or similar platforms.

## Core commercial verdict
- Sell the system as an **AI-assisted community operating system**, not as a guaranteed WhatsApp bot.
- First sale should normally be a **paid blueprint / platform decision / safety system**, then a scoped MVP.
- Do not host a client's live business runtime on the user's local machine. Use client-owned cloud/provider accounts; local machine is for design/build/testing/coordination only.

## Platform decisions
### WhatsApp
- Treat as **not viable for a normal large live AI group/community bot via official APIs** unless current Meta docs prove otherwise.
- Official Cloud API is strongest for 1:1 business messaging, opt-in flows, template messages outside the 24-hour customer-service window, and admin-assisted workflows.
- WhatsApp app group/community capacity does not equal bot/API viability.
- Unofficial WhatsApp Web/session automation is not stable enough to sell as a client deliverable because of ban/breakage risk.
- Safe WhatsApp sell: admin co-pilot, onboarding/front door, human-reviewed drafts, summaries from forwarded/exported data, opt-in reminders/templates, small premium workflows.

### Telegram
- Best fast route for a true live chat bot if the audience will accept moving from WhatsApp-like chat to Telegram.
- Bots can operate in groups via webhooks/long polling and can read group messages when configured correctly (privacy mode/admin rights); they can moderate with admin rights.
- Telegram groups/channels scale far beyond typical early-client needs.
- Limitation: do not imply the bot can retroactively read arbitrary old group history; design from point-of-install forward and disclose consent.

### Discord
- Best structured-community route: channels, roles, threads, archives, moderation, dashboards, cohorts.
- Strong technically, but adoption/vibe may be worse for WhatsApp-native audiences.
- Message-content access has privileged-intent constraints at scale; verify current Discord requirements before promising full message ingestion.

### Skool
- Good for simple creator community/course/membership monetization.
- Weak for deep live AI ingestion/moderation/summarization; official automation paths are more member/course/CRM oriented.
- Recommend only when community/course simplicity is more important than AI-native automation.

### Circle / Mighty Networks
- Better paid-community/product hubs than Skool when API/integration depth matters.
- Circle developer platform/API access depends on higher plans; Mighty has admin API/webhook/product-community shape. Verify current plan/API limits before quoting.
- Best for paid membership, courses, events, challenges, branded community, and long-term productization.

### Slack
- Technically strong for bots/events/workflows, but usually wrong culture for consumer/support communities unless the audience already lives in Slack.

## Staged offer pattern
1. **Blueprint + Platform Decision + Safety System**
   - Suggested range: R9,500–R15,000 for first client / early product.
   - Deliverables: platform recommendation, AI personality/tone, rules, moderation policy, support escalation, consent/privacy wording, prompt library, weekly summary format, product recommendation guardrails, data-retention plan, MVP scope and quote.
2. **MVP build**
   - WhatsApp admin co-pilot: R25,000–R45,000.
   - Telegram live bot: R35,000–R65,000; with dashboard R55,000–R95,000.
   - Discord structured bot/community: R45,000–R85,000; fuller server+dashboard R75,000–R140,000.
   - Circle/Mighty community system: R60,000–R120,000+; larger productized systems R120,000–R250,000+.
3. **Monthly support**
   - Basic: R5,000–R7,500/month.
   - Active optimization: R10,000–R15,000/month.
   - Full community AI ops: R20,000–R30,000/month.

## Safety / legal guardrails
For mental-health-adjacent, support, recovery, scar/community, trauma, or wellbeing contexts:
- Require human escalation and admin approval for sensitive situations.
- Do not claim diagnosis, therapy, crisis handling, or clinical support.
- Suppress product recommendations during distress/support moments.
- Use clear consent/privacy notice for message processing and summarization.
- Define data retention, admin access, deletion, and export rules.
- Avoid member scoring/flagging language in client-facing copy; use “admin attention flags” or “support signals.”

## Client-facing framing
Say: “We can build an AI-assisted community operating system. WhatsApp can remain the front door/admin-assisted layer, but a true live bot is safer on Telegram/Discord or inside an API-enabled community platform.”

Do not say: “We can definitely build a fully automated WhatsApp group bot.”

## Verification reminders
- Before final quotes, verify current official docs for each chosen platform, especially WhatsApp/Meta group APIs, Discord privileged intents, and Circle/Mighty plan/API access.
- Capture sources in a local packet if this is a client proposal.
- Never include client contacts, secrets, API keys, tokens, or connection strings in saved references.
