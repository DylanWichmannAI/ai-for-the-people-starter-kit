# Paper-only prediction-market watchlist

Use when user asks about Polymarket / prediction markets as low-input income, arbitrage, "no-loss" trading, or a passive-income experiment.

## Core lesson

Tax/admin readiness is only one gate. It does not approve live financial activity.

Use the phrase:

> Tax covered. Risk not covered.

Continue with research if useful, but keep the lane read-only / paper-only unless user separately approves a stronger boundary.

## Allowed experiment shape

Only after an explicit `GO_PAPER_ONLY` gate:

1. Build a watchlist from public Polymarket markets.
2. Record fake entries/exits in a local ledger.
3. Track:
   - market question and URL;
   - Yes/No price;
   - volume and liquidity;
   - spread;
   - resolution criteria ambiguity;
   - hypothetical entry/exit;
   - assumed fees/slippage;
   - final resolved outcome;
   - comparison against doing nothing / cash yield.
4. Label every output **hypothetical / paper-only**.
5. Define kill criteria before the first simulated trade.

## Hard blocks

Do not:

- create or connect wallets;
- request funds or deposits;
- place trades;
- sign transactions;
- use private keys, browser cookies, auth stores, or API keys;
- call order endpoints;
- create trading daemons/crons;
- market-make or arbitrage against live markets;
- provide buy/sell/hold advice;
- treat prices as guaranteed edge.

## Reality-check framing

When reviewing a "no-loss" or arbitrage claim, verify whether the example actually makes money after fees, slippage, drawdown, spreads, liquidity, and resolution risk. If it only "lost less" or beat a benchmark while still losing money, say that plainly and keep the income verdict at `HOLD`.

## Good final output

- **Best candidate**: one market type or research angle worth observing.
- **Why not live now**: exact risk gates.
- **Experiment**: paper-only ledger and watchlist.
- **Kill criteria**: what proves the lane is not worth the user's time.
- **Next gate**: `GO_PAPER_ONLY` if user wants fake-money simulation.
