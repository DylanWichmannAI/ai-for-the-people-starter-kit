# No-selling / low-input income research correction — 2026-06-08

## Trigger

user corrected coordinator after coordinator routed a “passive income / use every resource” request into a service-selling AI content sprint.

the user’s actual intent was:

- no selling services to people;
- explore low-input / passive-ish income;
- include capital-led ideas such as allocating a fixed bankroll;
- research trading/market examples, AI creator/operator examples, and many alternatives;
- produce hundreds of ranked options and a shortlist;
- keep the user’s input minimal.

## Durable lesson

Do **not** collapse every money request into “sell a service manually.” Manual ethical cash is often the active proof loop, but when user explicitly asks for no-selling/passive/capital-led research, route it as a research taxonomy and risk map first.

## Required sequence

1. **Clarify the money mode silently from the wording**
   - `ACTIVE_SERVICE_CASH`: selling/delivering to people.
   - `NO_SELLING_LOW_INPUT`: assets, yield, marketplaces, automation, acquired assets, royalties, AI asset factories.
   - `CAPITAL_LED`: savings/yield/investing/trading/capital allocation.
   - `MARKET_RISK_RESEARCH`: trading, arbitrage, prediction markets, crypto, leverage, bots — research/paper only unless explicitly approved.

2. **State the no-loss truth early**
   - No-loss AI trading does not exist.
   - Stop-losses are not physical guarantees; gaps, slippage, liquidity, outages, partial fills, counterparty risk, model error, tax/fee drag, and fraud can still lose money.
   - Any “AI bot can’t lose” or guaranteed-return claim is a fraud/red-flag candidate.

3. **Default live-money gate**
   - No account opening.
   - No broker/API connection.
   - No money movement.
   - No live trade.
   - No public upload/product launch.
   - Research/paper simulation only until user explicitly approves a separate live-money sandbox and maximum loss.

4. **Build a ranked coordinator, not a pitch**
   For broad no-selling income requests, produce a database with hundreds of rows when feasible. Useful columns:
   - lane/category/bucket;
   - option name;
   - money-source truth;
   - expected input burden;
   - capital required;
   - capital-loss possibility;
   - regulatory/provider gate;
   - custody/platform risk;
   - time-to-first-signal;
   - durability;
   - user;
   - weighted score;
   - next gate;
   - live_money_allowed_now = NO;
   - public_upload_allowed_now = NO;
   - personalized_financial_advice = NO - research taxonomy only.

5. **Separate lanes clearly**
   - Capital safety / cash / government yield.
   - Cash-like but not deposit-insured watchlist.
   - Long-term compounding, not income.
   - AI asset factory / marketplace assets.
   - Real/acquired assets.
   - Market-risk / paper-only research.
   - Speculative/crypto/kill list.

6. **Use official-source grounding for financial safety**
   Prefer regulator/official/provider pages for capital-safety claims. For South Africa examples, verify CODI, SARS TFSA limits, FSCA/FSP status, and RSA Retail Savings Bond rates/status from current official pages before treating any row as decision-ready.

7. **Final answer format**
   Compact closeout:
   - what was built;
   - number of ranked options;
   - no-loss trading verdict;
   - top safe lanes;
   - kill lanes;
   - exact next safe action.

## South Africa capital-safety map pattern

When user asks to continue from the no-selling/capital-led lane, the next safe action is a **capital-safety map**, not live trading. For South Africa, start with source-verified rows such as:

- RSA Retail Savings Bonds fixed-rate ladder;
- RSA Retail Savings Bonds inflation-linked ladder;
- RSA Top-Up Bond candidate;
- bank fixed-deposit / notice-deposit ladders;
- high-interest savings / goalsave accounts;
- broker cash sweeps and money-market funds only as `NOT_CODI_WATCHLIST` until custody/legal structure is verified.

Each row should record:

- current nominal/effective yield;
- minimum amount;
- term/notice/liquidity;
- early-withdrawal rules;
- CODI or issuer status;
- FSCA/FSP/legal entity/regulator check;
- custody/withdrawal path;
- fees;
- tax/admin note;
- capital-loss truth;
- source URL and source status;
- decision gate such as `SHORTLIST_FOR_SOURCE_RECHECK_ONLY`, `SOURCE_RECHECK_REQUIRED`, `HOLD_SOURCE_BLOCKED`, or `WATCHLIST_NOT_FIRST_MOVE`.

If official provider pages are blocked by Cloudflare/bot-manager/403, do **not** use aggregator rates as decision evidence. Mark the row as manual source-check required.

## Tax owner-gate note

If user says he will handle tax by adding income to his current income/tax flow, log that as an owner-side boundary only. It does **not** unlock money movement, account opening, trading, broker/API setup, public upload, personalized tax advice, or personalized financial advice.

## Pitfall

“Service proof beats passive-product fantasy” is true for many cash-pressure situations, but it is **not** the correct answer when user explicitly says he is not trying to sell anything. In that case, respect the no-selling constraint and explore passive/low-input options while naming risks bluntly.
