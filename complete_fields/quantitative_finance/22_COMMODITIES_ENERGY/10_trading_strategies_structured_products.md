---
title: "22.10 — Commodity Trading Strategies and Structured Products"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/10_trading_strategies_structured_products.md
document_type: document
last_reviewed: 2026-11-30
mechanism: "Producer sells futures at $F$, receives spot $S_T$ at"
---
# 22.10 — Commodity Trading Strategies and Structured Products

## 1. The Commodity Trading Landscape

Commodity trading spans a spectrum from physical trading (buying/selling
physical commodities) to financial trading (futures, options, swaps) to
structured products (notes, certificates, ETFs). Traders range from
commercial hedgers (producers, consumers) to speculators (hedge funds,
banks, proprietary traders) to index investors (pension funds, ETFs).

This chapter covers the major commodity trading strategies, the role of
commercial hedgers vs speculators, structured commodity products, and the
economics of commodity trading firms.

## 2. Commercial Hedging

### 2.1 Producer hedging

Producers (farmers, miners, oil companies) hedge price risk by selling
futures:

- **Farmer:** Sells corn futures at planting to lock in price.
- **Oil producer:** Sells crude oil futures to hedge production.
- **Miner:** Sells copper futures to hedge output.

**Mechanism:** Producer sells futures at $F$, receives spot $S_T$ at
harvest/delivery. Net price = $F$ (locked in), regardless of spot movement.

### 2.2 Consumer hedging

Consumers (food processors, airlines, utilities) hedge input costs by
buying futures:

- **Airline:** Buys jet fuel futures to hedge fuel costs.
- **Food processor:** Buys corn/wheat futures to hedge input costs.
- **Utility:** Buys natural gas futures to hedge generation costs.

**Mechanism:** Consumer buys futures at $F$, pays spot $S_T$ at delivery.
Net cost = $F$ (locked in), regardless of spot movement.

### 2.3 Basis risk

Hedging is imperfect due to **basis risk** — the difference between the
hedged instrument and the actual exposure:

- **Location basis:** Futures price at delivery point vs local price.
- **Quality basis:** Futures grade vs actual grade.
- **Time basis:** Futures maturity vs actual delivery date.

**Example:** Farmer hedges corn with CBOT futures, but delivers to local
elevator at a discount due to transportation costs — basis risk.

## 3. Speculative Trading Strategies

### 3.1 Trend following

Buy commodities in uptrends, sell in downtrends:

- **Lookback:** 1–12 months.
- **Signal:** Moving average crossovers, breakout signals.
- **Performance:** Positive historically but with drawdowns.

**Example:** Buy crude oil futures when price breaks above 200-day
moving average; sell when below.

### 3.2 Mean reversion

Buy oversold commodities, sell overbought:

- **Signal:** Price deviation from moving average, RSI extremes.
- **Performance:** Works in range-bound markets, fails in trends.

**Example:** Buy gold when price falls 10% below 200-day MA; sell when
rises 10% above.

### 3.3 Carry trading

Long backwardated commodities, short contangoed:

- **Signal:** Term structure (backwardation → long, contango → short).
- **Performance:** Positive roll yield harvesting.

**Example:** Long crude oil futures (backwardated), short natural gas
futures (contangoed) — harvest roll yield differential.

### 3.4 Spread trading

Trade relative value between related commodities:

- **Calendar spreads:** Long near, short far (or vice versa).
- **Inter-commodity spreads:** Long crude oil, short heating oil.
- **Geographic spreads:** Long WTI, short Brent.

**Example:** Long WTI/short Brent spread when WTI is cheaper than Brent
(pipeline constraints).

### 3.5 Volatility trading

Trade commodity volatility using options:

- **Long volatility:** Buy options when volatility is low.
- **Short volatility:** Sell options when volatility is high.
- **Volatility spreads:** Trade volatility term structure or skew.

## 4. Structured Commodity Products

### 4.1 Commodity-linked notes

Structured notes with commodity payoffs:

- **Principal-protected notes:** Guarantee principal, upside linked to
  commodity.
- **Leveraged notes:** Amplified exposure to commodity returns.
- **Buffered notes:** Partial downside protection.

**Example:** Note paying 2× the return of gold, with 10% downside buffer.

### 4.2 Commodity certificates

Exchange-traded certificates tracking commodities:

- **Open-end certificates:** Track commodity price minus fees.
- **Closed-end certificates:** Fixed maturity, defined payoff.
- **Factor certificates:** Leveraged/inverse exposure.

### 4.3 Commodity ETFs and ETNs

- **Physical ETFs:** Hold physical commodity (gold, silver).
- **Futures ETFs:** Hold futures contracts (oil, gas, agriculture).
- **ETNs:** Unsecured debt notes tracking commodity index.

**Limitations:**

- **Roll yield drag:** Futures ETFs suffer in contango.
- **Tracking error:** May not perfectly track index.
- **Counterparty risk:** ETNs are unsecured debt.

## 5. Commodity Trading Firms

### 5.1 Business models

- **Physical trading:** Buy/sell physical commodities, logistics, storage.
- **Paper trading:** Trade derivatives without physical delivery.
- **Risk management:** Hedge price, credit, operational risk.
- **Market making:** Provide liquidity, earn bid-ask spread.

### 5.2 Major firms

- **Vitol:** Largest independent oil trader, ~$300B revenue.
- **Trafigura:** Second-largest, ~$250B revenue.
- **Glencore:** Diversified commodities, ~$200B revenue.
- **Mercuria:** Oil and power trading.
- **Gunvor:** Oil trading, Russia-focused.
- **Cargill:** Agricultural commodities, ~$135B revenue.

### 5.3 Competitive advantages

- **Scale:** Large balance sheets, global reach.
- **Information:** Proprietary data, market intelligence.
- **Logistics:** Control over physical infrastructure.
- **Risk management:** Sophisticated hedging strategies.
- **Relationships:** Long-term supplier/customer relationships.

## 6. Commodity Trading Risks

### 6.1 Price risk

- **Market risk:** Commodity price volatility.
- **Basis risk:** Hedge imperfect, basis moves.
- **Liquidity risk:** Illiquid markets, wide spreads.

### 6.2 Operational risk

- **Physical risk:** Storage, transportation, quality.
- **Counterparty risk:** Default by trading partners.
- **Regulatory risk:** Sanctions, export controls, taxes.

### 6.3 Financial risk

- **Credit risk:** Counterparty default.
- **Liquidity risk:** Inability to exit positions.
- **Margin risk:** Margin calls, collateral requirements.

## 7. Worked Example: Commodity Spread Trade

**Scenario:** WTI-Brent spread trading.

**Current prices:**

- WTI: $75/bbl
- Brent: $80/bbl
- Spread: $5/bbl (Brent premium)

**Analysis:**

- WTI at discount due to pipeline constraints to Cushing.
- New pipeline capacity coming online → WTI should rise toward Brent.
- Historical spread range: $0–10/bbl.

**Trade:** Long WTI, short Brent (expect spread to narrow).

**Position:** $10M notional, 1:1 ratio.

**Outcomes:**

- **Spread narrows to $2:** Profit = $(5 - 2) × 100,000 barrels = $300k.
- **Spread widens to $8:** Loss = $(5 - 8) × 100,000 barrels = -$300k.
- **Spread unchanged:** No gain/loss.

**Risk:** Spread can widen further if pipeline constraints persist.

## 8. Key References

- Gorton, G. and Rouwenhorst, K. G., "Facts and Fantasies about Commodity
  Futures," *Financial Analysts Journal* 62(2), 2006.
- Erb, C. B. and Harvey, C. R., "The Strategic and Tactical Value of
  Commodity Futures," *Financial Analysts Journal* 62(2), 2006.
- CME, ICE, Euronext market data and specifications.
- Vitol, Trafigura, Glencore annual reports.
- UNCTAD commodity trade statistics.
