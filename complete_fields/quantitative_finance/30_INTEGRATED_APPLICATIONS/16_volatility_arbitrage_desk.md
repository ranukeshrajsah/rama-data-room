---
title: "16 — Volatility Arbitrage and Volatility Trading Desk: Case Study"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/16_volatility_arbitrage_desk.md
document_type: document
last_reviewed: 2026-11-30
capital: "$500M. **Target Sharpe:** 1.5+. **Strategies:** long/short vol, vol surface arbitrage, dispersion trading, gamma scalping."
---
# 16 — Volatility Arbitrage and Volatility Trading Desk: Case Study

## 16.1 Situation and Mandate

A volatility arbitrage desk at a hedge fund trades volatility across asset classes — equity index options, single-stock options, FX options, and commodity options. The desk exploits discrepancies between implied volatility (IV) and realized volatility (RV), and between IV and model-implied vol.

**Capital:** $500M. **Target Sharpe:** 1.5+. **Strategies:** long/short vol, vol surface arbitrage, dispersion trading, gamma scalping.

## 16.2 Volatility Trading Strategies

### 16.2.1 Long/short volatility

- **Long vol:** buy options when IV is low relative to expected RV; profit if RV exceeds IV.
- **Short vol:** sell options when IV is high relative to expected RV; profit if RV is below IV.
- **Timing:** enter when vol is cheap (low IV rank), exit when vol is rich (high IV rank).

### 16.2.2 Vol surface arbitrage

- **Calendar spreads:** trade term structure of IV — buy short-dated, sell long-dated when front-month vol is cheap.
- **Smile/skew arbitrage:** trade relative richness of OTM puts vs. ATM calls; exploit skew mispricing.
- **Butterfly arbitrage:** trade convexity — buy wings, sell body when butterfly is cheap.

### 16.2.3 Dispersion trading

- **Index vs. single-stock vol:** index vol is typically lower than weighted average of single-stock vol (diversification benefit). Trade the spread: long index vol, short single-stock vol (or vice versa).
- **Correlation trading:** index option prices imply correlation; trade when implied correlation differs from realized correlation.

### 16.2.4 Gamma scalping

- **Long gamma:** buy options, hedge delta dynamically, profit from realized vol exceeding implied vol (theta decay is the cost).
- **Short gamma:** sell options, hedge delta, profit from realized vol below implied vol (theta decay is the income).

## 16.3 Risk Management

### 16.3.1 Greeks exposure

- **Delta:** directional exposure; hedge with underlying or futures.
- **Gamma:** convexity exposure; gamma scalping relies on it.
- **Vega:** volatility exposure; the core of vol trading.
- **Theta:** time decay; the cost of long options, income of short options.
- **Vanna/volga:** second-order sensitivities to spot-vol correlation.

### 16.3.2 Scenario analysis

- **Vol shock:** +10 vol points across surface → compute P&L.
- **Spot shock:** ±10% spot move → compute gamma P&L.
- **Correlation shock:** correlation +20% → compute dispersion P&L.

### 16.3.3 Position limits

- **Vega limit:** max $5M per 1 vol point across portfolio.
- **Gamma limit:** max 10,000 gamma per symbol.
- **Theta limit:** max $500k daily theta decay.
- **Drawdown limit:** max 5% drawdown triggers de-risking.

## 16.4 Implementation

### 16.4.1 Pricing and hedging

- **Vol surface:** build and maintain a vol surface model (SABR, SVI, or neural net).
- **Greeks:** compute Greeks in real-time; hedge dynamically.
- **Execution:** use smart order routing, dark pools, and crossing networks to minimize impact.

### 16.4.2 Data requirements

- **Options chains:** real-time quotes for all options.
- **Underlying prices:** real-time underlying prices.
- **Rates/dividends:** yield curves, dividend forecasts.
- **Historical vol:** realized vol for RV forecasts.

### 16.4.3 Worked example: dispersion trade

**Setup:** SPX index vol = 18%, average single-stock vol = 32% (implied correlation ~0.45).

**Trade:** long SPX straddle (vega $1M), short 30 single-stock straddles (vega $1M total).

**Scenario A:** index vol rises to 22%, single-stock vol rises to 34% → dispersion narrows (correlation rises) → profit on short dispersion.

**Scenario B:** index vol falls to 15%, single-stock vol falls to 30% → dispersion widens (correlation falls) → profit on long dispersion.

**Hedge:** dynamically hedge delta and gamma; monitor correlation.

## 16.5 Economics and P&L

### 16.5.1 Revenue sources

- **Vol risk premium:** implied vol typically exceeds realized vol by ~2–4 vol points (variance risk premium).
- **Spread capture:** bid-ask spreads on options.
- **Theta decay:** income from short options.
- **Correlation trading:** dispersion and correlation arbitrage.

### 16.5.2 Worked example

- **Capital:** $500M.
- **Target vol:** 10% → target return 15% (Sharpe 1.5).
- **Expected P&L:** $75M/year.
- **Costs:** technology $10M, personnel $15M, financing $5M → net $45M/year.
- **ROE:** 9% — competitive for a vol arb strategy.

## 16.6 Lessons Learned

1. **Vol risk premium is real but unstable** — it compresses in calm markets, widens in crises.
2. **Correlation is the key risk** — dispersion trades are short correlation; correlation spikes in crises.
3. **Model risk is significant** — vol surface models are approximations; calibration is critical.
4. **Liquidity matters** — options markets are less liquid than equity markets; size matters.

## 16.7 References

- Gatheral, J. (2006), *The Volatility Surface*, Wiley.
- Hull, J. C. (2018), *Options, Futures, and Other Derivatives*, 10th ed.
- Carr, P. and Madan, D. (1998), "Towards a Theory of Volatility Trading," *Review of Financial Studies*.
- Derman, E. (1999), "Regimes of Volatility," *Risk*.
- AQR Capital, volatility risk premium research.
