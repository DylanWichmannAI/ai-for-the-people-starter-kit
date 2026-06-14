# Public launch gates for first-sale digital products — 2026-05-08

## Context

user moved a local AI Agent Starter Blueprint from product build to public storefront in staged gates. The reusable lesson is the launch sequence and validation pattern, not the specific product.

## Pattern

Use explicit approval stages instead of one broad "launch it" action.

1. **Stage 1 — Storefront deploy only**
   - Preflight repo status, remote, branch, visibility/deploy config, link checks, and gitleaks.
   - Push only the reviewed website commit.
   - Verify production URLs return 200.
   - Browser-check product page and terms page.
   - Mobile-check key landing page widths, ideally via CDP metrics when screenshot CLI is unreliable.
   - Stop. No payment/social/email/provider actions.

2. **Stage 2 — Manual checkout route**
   - Prefer manual email checkout for first sale before automating delivery.
   - Clarify CTA: buyer requests checkout, user manually replies with payment link/invoice, verifies payment, then delivers ZIP.
   - Verify domain email/MX when using email CTA.
   - Scan for provider names/links if no provider mutation was approved.
   - Push only CTA/copy changes after checks.
   - Stop. No social/email sends.

3. **Stage 3 — Distribution copy for review**
   - Prepare first public post, shorter variant, story/status frames, comment, DM replies, and objection replies.
   - Put review-only language at top and before every platform-ready block.
   - Require exact final-text approval before posting, sending, scheduling, boosting, or pasting into platforms.
   - Include privacy language when asking for email in DMs.
   - Keep checkout manual; do not include public payment links unless specifically approved.
   - Run deterministic scans for risky claims and AI-slop phrases, plus gitleaks.
   - Use read-only reviewer passes; apply safety reviewer revisions, then re-scan.

## Copy safety checks

Avoid or soften:
- income/revenue/passive-income promises;
- fully autonomous/AI employee claims;
- "safe workflow in 7 days" as a guaranteed outcome;
- done-for-you implication;
- auto-DM/bot implication;
- provider/payment links before approval;
- vague refund copy that conflicts with terms.

Safer phrasing:
- "designed to help you plan and manually test one safer AI-assisted workflow over 7 days";
- "manual follow-up";
- "No bots or auto-DMs";
- "No revenue promises, no done-for-you setup, and no unsupervised automation".

## Verification evidence to record

- Commit SHA(s) and repo clean/ahead state.
- Production URL status codes.
- Browser checks for page title, CTA, terms, scroll width.
- Mobile widths checked and overflow result.
- gitleaks findings count only, never raw values.
- Risky-claim scan hits count.
- Whether any temp local/Chrome verifier was killed and port cleared.
- What public gates were *not* crossed.

## Approval phrases used

- `APPROVE PUBLIC LAUNCH STAGE 1: push website and verify deploy only. No payment/social/email yet.`
- `APPROVE PUBLIC LAUNCH STAGE 2: create or confirm manual payment route and update CTA if needed. No social/email send yet.`
- `APPROVE PUBLIC LAUNCH STAGE 3: prepare first public post and DM scripts for user review. Do not send/post until I approve the exact final text.`
- `APPROVE STAGE 3 POST: use the recommended first public post exactly as written.`

## Pitfalls

- Interpreting a broad "go" as permission for all launch actions. Instead, map it to the current named stage and state the boundary before acting.
- Treating a manual checkout CTA as sufficient when buyers do not know the sequence. Spell out request → manual payment link/invoice → payment verification → ZIP delivery.
- Leaving platform-ready copy without review-only warnings; future agents may mistake drafts as send-approved.
- Letting negative examples trip scanners (e.g. "passive income" in an anti-hype sentence). Remove scanner-trigger phrases anyway when public launch is near.
- Trusting screenshot CLI on the user's Mac when Chrome hangs. Prefer CDP metrics for mobile overflow if screenshots are unreliable.
