# this public AI library v0.2 first-sales + website local-stage gate — 2026-05-10

## Context

user resumed the Mac AI Operator / AI Agent Starter Blueprint product lane and asked to finish the digital product, get the website ready for first sales, and include new packages.

Relevant roots:

- Product: `/path/to/your/workspace
- Website: `/path/to/your/workspace

## Project containment decision

This is the existing this public AI library product project lane, not a new project. Use the Desktop product root as the visible project folder.

## What made the route safe

coordinator did not jump straight to website edits. It first:

1. Loaded project-containment/orchestration/review/prompt/executor skills.
2. Read the this public AI library product KB and current business readiness packet.
3. Inspected product and website roots.
4. Delegated three read-only audits:
   - product/package readiness;
   - website/package integration;
   - first-sale gate/safety review.
5. Wrote readiness artifacts inside the product folder.
6. Verified no website/payment/push/deploy/provider/public-send gate was crossed.

## Current product evidence

family pilot pilot ZIP revalidation:

- ZIP: `DIST/AI-Operator-Setup-Kit-v0.2-PILOT-FAMILY-PILOT-001.zip`
- sha256: `f7797e47fcd017683024466ed025ce824a47e006d559762287abbad727ee1321`
- files: `228`
- verdict: `PASS`
- gitleaks: `PASS`
- risky claims: `0`
- secret-shape hits: `0`

This supports family pilot pilot and manual founder-sale prep. It does not clear public launch by itself.

## Website finding

The live/static website was still v0.1 / `$49` / AI Agent Starter Blueprint. It had no v0.2 / `$297` / Mac AI Operator public page yet.

Website had untracked `_design-lab/`; do not stage accidentally.

## Recommended package structure

1. Primary: **Mac AI Operator Setup Kit v0.2** — `$297 founder/manual launch`.
2. Optional lower/legacy tier: **AI Agent Starter Blueprint v0.1** — `$49`, only if clearly separated.
3. Future only: **Assisted Setup Clinic** — interest-only until support burden is proven.

## Approval phrases

Website local-only staging:

```text
APPROVE V0.2 WEBSITE LOCAL STAGE ONLY: update local website files for v0.2 review; do not push, deploy, change DNS, change payment, or send/post.
```

Stripe CTA:

```text
APPROVE STRIPE CTA UPDATE: here is the public payment link: https://buy.stripe.com/...
```

Pre-pilot warm sale exception:

```text
APPROVE PRE-PILOT WARM SALE RISK: sell one v0.2 founder copy manually before family pilot pilot; no website/public/payment-provider mutation; I will approve the payment route and send delivery manually.
```

## Artifacts created in product lane

- `REPORTS/PRODUCT-READINESS-WAR-ROOM-2026-05-10/FIRST-SALES-WEBSITE-READINESS-PACKET-2026-05-10.md`
- `WEBSITE-LAUNCH-PACKET-v0.2/06-PACKAGE-TIERING-2026-05-10.md`
- `PROMPTS/FIRST-SALES-WEBSITE-READY-2026-05-10/01-FAMILY-PILOT-PILOT-RUNBOOK-PROMPT.md`
- `PROMPTS/FIRST-SALES-WEBSITE-READY-2026-05-10/02-WEBSITE-LOCAL-STAGE-CODEX-PROMPT.md`
- `PROMPTS/FIRST-SALES-WEBSITE-READY-2026-05-10/03-POST-FAMILY-PILOT-FIX-PROMPT.md`
- `PROMPTS/FIRST-SALES-WEBSITE-READY-2026-05-10/04-MANUAL-FOUNDER-SALE-PROMPT.md`
- `PROMPTS/FIRST-SALES-WEBSITE-READY-2026-05-10/05-coordinator-WEBSITE-VERIFY-PROMPT.md`

## Reusable pattern

For this public AI library first-sales work:

- start from the product KB and exact ZIP validator output;
- separate local product readiness from public website/payment launch;
- use delegates for product, website, and safety gates when the task spans package/copy/legal/payment/public claims;
- create local packets/prompts first;
- require exact approval before website mutation, push/deploy, Stripe/payment, DNS/provider, public send/post, or buyer ZIP delivery.
