---
title: "16 — Pairs Trading and Statistical Arbitrage: Advanced Methods"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/16_Statistical_Arbitrage_Advanced.md
document_type: document
last_reviewed: 2026-11-30
---
# 16 — Pairs Trading and Statistical Arbitrage: Advanced Methods

## 16.1 Beyond Basic Pairs Trading

The basic pairs trading strategy (Gatev, Goetzmann & Rouwenhorst 2006)
is a starting point; modern stat-arb extends it with more sophisticated
methods for pair selection, spread modeling, and risk management.

### 16.1.1 Pair selection methods

- **Distance method**: rank pairs by historical correlation or
  distance; select the top N pairs.
- **Cointegration method**: test for cointegration using Engle-Granger
  or Johansen tests; select cointegrated pairs.
- **Machine learning**: use ML to predict which pairs will remain
  cointegrated; select pairs with high predicted stability.
- **Economic rationale**: select pairs with economic justification
  (same industry, similar business model, shared risk factors).

### 16.1.2 Spread modeling

The spread between two assets can be modeled as:

- **Mean-reverting**: the spread reverts to a long-run mean; the
  simplest model (Ornstein-Uhlenbeck process).
- **Trend-following**: the spread has momentum; the spread moves in
  one direction for extended periods.
- **Regime-switching**: the spread alternates between regimes with
  different means and volatilities.
- **Nonlinear**: the spread has nonlinear dynamics (e.g., threshold
  effects, asymmetry).

### 16.1.3 Position sizing and risk management

- **Kelly criterion**: size positions based on the edge and odds;
  fractional Kelly for robustness.
- **Volatility targeting**: size positions inversely to spread
  volatility; maintain constant risk.
- **Stop-loss**: exit when the spread widens beyond a threshold;
  limits losses from divergence.
- **Portfolio risk management**: account for correlations between
  pairs; diversify across uncorrelated pairs.

## 16.2 Statistical Arbitrage at Scale

Modern stat-arb operates at scale — hundreds or thousands of pairs
simultaneously — requiring sophisticated infrastructure:

- **Data**: real-time prices, volumes, and order book data for
  thousands of securities.
- **Computation**: parallel processing for pair selection, signal
  generation, and portfolio optimization.
- **Execution**: low-latency execution to minimize market impact
  and adverse selection.
- **Risk management**: real-time monitoring of positions, risk
  limits, and stress tests.

## 16.3 The 2007 Quant Quake

The August 2007 quant quake was a canonical stat-arb failure:

- **Trigger**: a large multi-strategy fund (likely Citadel) deleveraged
  its quant equity book, causing a cascade of selling in similar
  strategies.
- **Impact**: stat-arb funds lost 5–30% in days; many were forced to
  deleverage or close.
- **Lessons**: crowding is dangerous; leverage amplifies losses;
  diversification across strategies and managers is essential.

## 16.4 References

- Gatev, Goetzmann, Rouwenhorst, "Pairs trading: performance of a
  relative-value arbitrage rule", *Review of Financial Studies* 19(3),
  2006.
- Avellaneda & Lee, "Statistical arbitrage in the US equities market",
  *Quantitative Finance* 10(7), 2010.
- Khandani & Lo, "What happened to the quants in August 2007?",
  *Journal of Investment Management* 9(1), 2011.
- Do & Faff, "Does simple pairs trading still work?", *Financial
  Analysts Journal* 66(4), 2010.
