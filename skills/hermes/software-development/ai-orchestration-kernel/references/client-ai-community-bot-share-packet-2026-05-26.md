# Client AI community bot share packet mode — no commercial figures (2026-05-26)

## Trigger

Use when user asks to send prior AI community-bot research to a friend/prospect/client to show the work is bigger than a simple chatbot, especially when he says to remove rates, budgets, money, quotes, fees, retainers, or pricing.

## Core lesson

user may want the research to educate the prospect without turning the message into a quote. In this mode, the output is a shareable evidence packet, not a commercial proposal.

Default outcome:

- One short paste-ready message.
- One fuller scope breakdown.
- One platform verdict.
- One safety/privacy guardrails doc.
- One scoping-questions doc with financial questions removed.
- One provenance/source doc.
- Optionally one combined Markdown packet for easy sending.

## Retrieval pattern

Use both memory sources:

1. Session search for prior research lineage.
   - Query project/client name and generic terms: `Scarred Society`, `AI community bot`, `WhatsApp bot`, `OpenWA`, `community assistant`.
   - Capture session IDs, titles, dates, and message IDs only for provenance.
   - Do not forward raw transcript material to the prospect.

2. Local file search for project packets.
   - Look for Desktop project folders and report names.
   - Read canonical artifacts: product brief, first-pass assessment, deep platform research, platform source notes, follow-up research, digest/view packets.
   - Avoid secrets, caches, auth files, cookies, browser profiles, and raw private contact data.

## Sanitization rule

Before sharing externally, remove all commercial language unless user explicitly asks for a proposal:

- exact prices and ranges;
- currency symbols;
- pricing / budget / quote / rate / fee / retainer wording;
- platform monthly costs and per-user pricing unless needed as a non-commercial platform constraint and rewritten without figures;
- payment, invoice, founder-price, credit, or discount language;
- internal business strategy about what user should charge.

Keep the message focused on complexity, risk, and responsible sequencing.

## Recommended packet structure

### 1. Paste-to-friend message

Tone: direct, human, non-salesy.

Message should say:

- I looked into it properly.
- This is not a quick chatbot.
- It is an AI community operating layer.
- The complexity comes from platform risk, member consent, distress handling, moderation, data storage, admin workflow, and community voice.
- WhatsApp is the key blocker for full live automation.
- Safe first version is blueprint/admin co-pilot.
- True live bot should use Telegram/Discord, or Mighty/Circle for a proper community platform.

Avoid sounding like a quote, invoice, or sales deck.

### 2. Scope breakdown

Break the build into workstreams:

- voice and culture;
- prompts and rituals;
- summaries and wisdom capture;
- theme detection and archive;
- distress/vulnerable-member handling;
- moderation;
- product recommendation guardrails;
- platform engineering;
- admin approval workflow;
- operations/reliability.

### 3. Platform verdict

Summarize:

- WhatsApp: front door/admin co-pilot, not full large-community live bot by default.
- OpenWA/unofficial WhatsApp automation: useful for lab tests, not safe production core.
- Telegram: fastest WhatsApp-like live bot option.
- Discord: best structured bot community/archive/moderation option.
- Mighty/Circle: best owned community/product-home options when structure matters.
- Skool: simple community/course UX, weak if deep AI is central.
- Slack: technically strong, weaker culture fit for consumer/lifestyle community.

### 4. Safety/privacy guardrails

Include:

- human escalation;
- no therapist/doctor/crisis-service positioning;
- clear consent if AI processes member messages;
- no hidden surveillance;
- no product recommendations during distress;
- admin approval for sensitive actions;
- data minimisation;
- retention/deletion process;
- minors policy;
- audit log.

### 5. Scoping questions

Include platform, automation, voice/culture, prompts/summaries, safety, product guidance, data/archive, and launch-shape questions.

Remove all financial questions from this external version.

### 6. Provenance

List reviewed local files and session lineage, plus public source URLs. Keep it proof-oriented. Do not include raw rates, internal strategy, private contact info, or secret/cache material.

## Verification pattern

Before final delivery, run a text scan over the generated packet for:

- currency symbols and local currency forms;
- pricing, price, budget, rate, money, fee, retainer, quote, invoice, paid, payment, cost, monthly, per-user, billable;
- secrets/tokens/API keys/cookies/session IDs;
- phone numbers/emails unless intentionally included.

If the scan finds false positives such as “12 months,” rewrite them to avoid noise, then scan again.

## Closeout format

Tell user:

- exact folder path;
- best file to send;
- list of supporting docs;
- verification result: no rates/pricing/budget/payment language, no secrets, no contact data.

Keep the reply short. user can open the packet if he wants detail.
