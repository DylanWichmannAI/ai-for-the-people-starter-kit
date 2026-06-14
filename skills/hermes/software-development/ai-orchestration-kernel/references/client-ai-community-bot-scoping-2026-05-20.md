# Client AI Community Bot Scoping — WhatsApp-first risk pattern (2026-05-20)

## Trigger

Use when user brings a prospective client request for an AI community assistant/bot, especially for WhatsApp communities, branded culture groups, mental-health-adjacent support, community summaries, moderation, product recommendations, or member analytics.

## Source session pattern

A client PDF requested a Scarred Society AI community assistant to:

- curate wisdom and strengthen community culture;
- encourage meaningful discussion rather than noisy chat;
- post daily/weekly prompts;
- generate weekly wisdom summaries;
- detect themes such as discipline, fitness, burnout, business, creativity;
- support members during difficult periods;
- escalate repeated distress toward professional support;
- softly recommend brand products;
- moderate spam/self-promotion/toxicity;
- highlight valuable members;
- build a long-term knowledge archive.

## Key feasibility lesson

The concept is sellable, but the platform claim must be conservative.

Do **not** immediately sell “fully automated WhatsApp group bot” as the day-one promise. First verify current official WhatsApp/Meta constraints and client eligibility. In the 2026-05-20 check, Meta WhatsApp Groups API docs showed:

- Groups API requires/targets businesses with an Official Business Account (OBA).
- Max group participants displayed: 8.
- Groups not available for WhatsApp Business app phone numbers and Multi-solution Conversations phone numbers.
- Some actions/message types are unsupported, including interactive messages, edit/delete message, disappearing/view-once/auth/commerce/calling.
- Groups API uses per-message pricing.

This makes broad WhatsApp community automation a blocker unless current docs and client account eligibility prove otherwise. Unofficial WhatsApp Web automation should not be sold as a stable/compliant business product because number bans/session breakage are likely.

## Recommended commercial shape

Sell in phases:

1. **Paid blueprint / safety/spec first**
   - AI persona and tone system.
   - Community constitution/rules.
   - Moderation response library.
   - Distress-support and escalation policy.
   - Prompt library.
   - Weekly summary structure.
   - Product recommendation guardrails.
   - Technical build roadmap and platform decision.

2. **Human-in-loop WhatsApp admin co-pilot MVP**
   - Admin-only assistant, not autonomous public poster.
   - Draft prompts/summaries/replies.
   - Theme tagging and weekly digest drafting.
   - Distress-risk flagging for admin review.
   - Product recommendations only as drafts and never during distress/support threads.
   - Manual/admin approval gate before anything posts.

3. **Live automation after platform decision**
   - Telegram/Discord if full bot capability is required.
   - Official WhatsApp Groups API only if eligibility, limits, pricing, and group-size constraints pass.

## Pricing anchor used

For first-client/founder pricing in South Africa:

- Blueprint + safety/spec: R7,500–R12,500.
- Strong lead offer: R9,500, with R5,000 credited toward MVP if they proceed.
- MVP admin co-pilot: R25,000–R35,000.
- Ongoing support: R4,500–R9,500/month.

Standard post-proof pricing:

- Blueprint: R12,500–R20,000.
- MVP build: R35,000–R60,000.
- Full live Telegram/Discord bot: R55,000–R95,000.
- Official WhatsApp API project: R75,000–R150,000+ after eligibility confirmation.
- Retainer: R7,500–R18,000/month.

## Red lines for this class

- Do not promise autonomous WhatsApp group bot before official API eligibility check.
- Do not use or recommend unofficial WhatsApp session/cookie/browser scraping as a stable client deliverable.
- Do not build mental-health-adjacent automation without disclaimers, professional-support escalation, and human admin handoff.
- Suppress product recommendations during distress/support contexts.
- Add privacy/consent/data-retention rules before member analytics, archives, or searchable memory.
- If minors may be present, escalate risk and narrow the offer.

## Output pattern

For user, answer tersely:

- verdict: YES / NO / MAYBE;
- package: blueprint-only / build-required / hybrid;
- safe promise;
- forbidden promise;
- first paid offer and price;
- MVP estimate;
- client-facing message.

## External research-share mode

If user asks to send the research to a friend/prospect to show that the build is not simple, do **not** forward the internal pricing section or raw strategy. Create a sanitized evidence packet instead:

- short paste-ready message;
- scope breakdown by workstream;
- platform verdict;
- safety/privacy guardrails;
- scoping questions with financial questions removed;
- provenance/source list.

Remove rates, budgets, prices, quotes, fees, retainers, payment language, platform cost figures, and internal strategy about what user should charge. Verify the generated packet with a text scan before delivery. See `references/client-ai-community-bot-share-packet-2026-05-26.md`.
