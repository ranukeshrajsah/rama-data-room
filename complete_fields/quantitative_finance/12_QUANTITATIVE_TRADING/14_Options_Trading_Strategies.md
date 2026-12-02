---
title: "14 — Options Trading Strategies and Volatility Surface Trading"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/14_Options_Trading_Strategies.md
document_type: document
last_reviewed: 2026-11-30
---
# 14 — Options Trading Strategies and Volatility Surface Trading

## 14.1 The Options Trading Landscape

Options trading is a major component of quantitative finance — both as
a source of alpha and as a risk management tool. Options provide
nonlinear payoffs that can profit from volatility, skewness, and term
structure, not just price direction.

### 14.1.1 The volatility surface

Implied volatility is not constant — it varies by strike (skew) and
maturity (term structure). The **volatility surface** maps implied vol
across strikes and maturities; its shape reveals market expectations
about crash risk, skew, and term structure.

- **Skew**: implied vol is higher for out-of-the-money puts than calls;
  reflects crash insurance demand.
- **Term structure**: implied vol varies by maturity; short-dated vol
  is typically higher than long-dated vol (volatility mean reversion).
- **Smirk**: the skew is steeper for equities than for indices; single-
  stock options have higher skew than index options.

### 14.1.2 Volatility surface trading

Volatility surface trading exploits mispricing between different parts
of the surface:

- **Calendar spreads**: trade the term structure — buy short-dated vol,
  sell long-dated vol (or vice versa) when the term structure is
  mispriced.
- **Skew trades**: trade the skew — buy out-of-the-money puts, sell
  out-of-the-money calls when the skew is mispriced.
- **Butterfly spreads**: trade the curvature — buy at-the-money options,
  sell out-of-the-money options when the curvature is mispriced.
- **Volatility arbitrage**: trade the difference between implied and
  realized volatility.

## 14.2 Options Strategies

### 14.2.1 Directional strategies

- **Long call/put**: profit from directional moves; limited downside
  (premium), unlimited upside (calls) or downside (puts).
- **Covered call**: sell calls against stock holdings; income but
  capped upside.
- **Protective put**: buy puts against stock holdings; insurance but
  costs premium.
- **Collar**: combine protective put and covered call; limited
  upside and downside.

### 14.2.2 Volatility strategies

- **Long straddle**: buy call and put at the same strike; profit from
  large moves in either direction.
- **Short straddle**: sell call and put at the same strike; profit
  from small moves; high risk of large losses.
- **Long strangle**: buy out-of-the-money call and put; profit from
  large moves; cheaper than straddle but requires larger move.
- **Iron condor**: sell out-of-the-money call spread and put spread;
  profit from small moves; defined risk.

### 14.2.3 Spread strategies

- **Vertical spreads**: buy and sell options at different strikes;
  profit from directional moves within a range.
- **Diagonal spreads**: buy and sell options at different strikes and
  maturities; profit from both directional and volatility changes.
- **Ratio spreads**: buy and sell different numbers of options; profit
  from specific price ranges.

## 14.3 Delta Hedging and Greeks

Options positions are typically delta-hedged to isolate volatility
exposure:

- **Delta**: sensitivity to underlying price; delta-hedging neutralizes
  directional risk.
- **Gamma**: sensitivity of delta to price; gamma-hedging neutralizes
  convexity risk.
- **Vega**: sensitivity to implied volatility; vega-hedging neutralizes
  vol risk.
- **Theta**: time decay; theta-hedging is impossible but must be
  accounted for.

### 14.3.1 Dynamic hedging

Dynamic hedging adjusts the hedge as the underlying price and implied
volatility change. The Black-Scholes model provides the theoretical
hedge ratios; in practice, hedging is imperfect due to transaction
costs, discrete rebalancing, and model risk.

## 14.4 References

- Hull, *Options, Futures, and Other Derivatives*, Pearson, 2018.
- Black & Scholes, "The pricing of options and corporate liabilities",
  *Journal of Political Economy* 81(3), 1973.
- Merton, "Theory of rational option pricing", *Bell Journal of
  Economics and Management Science* 4(1), 1973.
- Gatheral, *The Volatility Surface: A Practitioner's Guide*, Wiley, 2006.
