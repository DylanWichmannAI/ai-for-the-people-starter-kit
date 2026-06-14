# Passive Income Trading Reality Gate — 2026-06-08

## Session signal

user clarified that any side income can be added to his current income for tax purposes. This removes the tax/admin blocker, but it does **not** authorize live trading, broker setup, deposits, API keys, copy-trading, leverage, or trading daemons.

## Durable lesson

For trading-as-income ideas, the first useful output is not a bot. It is a reality gate:

- Did the verified example actually make money, or only lose less than a benchmark?
- Are fees, spreads, slippage, drawdown, liquidity, geographic restrictions, and tax/admin handled?
- Is the proposed next step fake-money/paper-only, bounded, and killable?
- Are all live-financial/provider actions still owner-gated?

## Verified example pattern from this session

A claimed AI trading example beat a bad S&P month but still lost money:

- S&P baseline: `$10,000 → $9,153` = `-8.47%`
- Sam/agent gateway: `$10,000 → $9,624` = `-3.76%`
- Nate/agent gateway: `$10,000 → $9,980` = `-0.20%`

Correct conclusion: "beat the benchmark" is not the same as "income." If the result is negative P&L, the live-income verdict remains `HOLD`.

## Better-than-trading default: local AI Money Lab

When user asks for passive/low-input income and tax is already covered, prefer a no-capital-at-risk ladder before any market-risk lane:

1. **Recoverer** — refunds, credits, warranty claims, rebates, billing corrections, subscription leakage.
2. **Protector** — cancellation scripts, bill negotiation prep, duplicate-charge checks, renewal reminders.
3. **Builder** — reusable templates, trackers, prompt packs, redaction checklists.
4. **Simulator** — fake-money research only, explicit kill criteria, no live accounts or funds.
5. **Reviewer** — independent pass/fail verification before user sees it as usable.

This works because AI's real edge is reading, sorting, drafting, scoring, and tracking paperwork. It does not require predicting markets or risking capital.

## Local-only skeleton pattern

For a safe first implementation, create a local lab only:

- `policy/` — local-only rules, approval gates, financial safety boundaries.
- `opportunities/` — CSV tracker and ranked snapshots.
- `prompts/` — cash-recovery audit, source-check, follow-up organizer prompts.
- `templates/` — refund/credit email, cancellation/retention call script, report templates.
- `scripts/` — deterministic verification/scoring helpers only; no network, no live trading.
- `reports/` — closeout and daily/weekly summaries.

Starter tracker rows should default to:

- `live_money_allowed_now = NO`
- `public_upload_allowed_now = NO`
- `personalized_financial_advice = NO`

Verification should check required files, starter rows, secret-assignment leaks, forbidden side-effect phrases, and script compilation.

## Recommended executive shortlist shape

Use this compact shape for user:

```markdown
## Blunt verdict
[GO / HOLD / PAPER-ONLY / LOCAL-ONLY]

## Why
- [plain evidence]
- [risk]
- [what tax readiness does/does not solve]

## Best safe next step
- Cash-recovery local lab, or paper-only simulator/watchlist/manual spreadsheet experiment
- Fake money only for market lanes
- No broker keys, deposits, live trades, crons, daemons, copy-trading, leverage, CFDs, perps

## Kill criteria
- negative fake P&L after N trades/days
- drawdown above X%
- manual maintenance exceeds X min/day
- edge disappears after fees/slippage
- cash-recovery paperwork takes more time than expected value justifies

## Approval phrases
`GO_AI_MONEY_LAB_LOCAL`
`GO_PAPER_ONLY`
```

## Guardrail language

Use clear language:

- "Tax covered. Risk not covered."
- "Lost less is not income."
- "Paper-only is allowed; live trading is not."
- "Local cash recovery is safer than market prediction."
- "Stop-losses reduce some loss paths; they do not make a strategy no-loss."
