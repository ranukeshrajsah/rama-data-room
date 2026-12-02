---
title: "10 — Volatility Trading Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/10_Volatility_Trading_Strategies.md
document_type: document
last_reviewed: 2026-11-30
---
# 10 — Volatility Trading Strategies

## 10.1 Volatility as an Asset Class

Volatility is not just a risk measure — it is a tradable asset class.
Volatility derivatives (VIX futures, variance swaps, volatility options)
allow investors to trade volatility directly, independent of price
direction. This creates a unique opportunity: profit from volatility
mispricing without taking directional risk.

### 10.1.1 The volatility risk premium

Implied volatility (from options) typically exceeds realized volatility
(the actual price movement). This **volatility risk premium** reflects
the cost of insurance — investors pay a premium for volatility protection,
and volatility sellers earn that premium. The premium is typically
1–3 volatility points (e.g., implied 20% vs. realized 18%).

### 10.1.2 Volatility trading strategies

- **Short volatility**: sell variance swaps or VIX futures to capture
  the volatility risk premium; high returns but exposed to vol spikes.
- **Long volatility**: buy volatility when it's cheap (low implied vs.
  expected realized) to profit from vol increases.
- **Volatility arbitrage**: exploit mispricing between implied and
  realized volatility, or between different volatility measures.
- **Dispersion trading**: trade the difference between index volatility
  and single-stock volatility; profit from correlation changes.

## 10.2 VIX and Volatility Indices

The VIX is the canonical volatility index — it measures the implied
volatility of S&P 500 options over the next 30 days. VIX futures and
options allow trading volatility directly.

### 10.2.1 VIX futures

VIX futures are traded on CBOE; their prices reflect expected future
volatility. The term structure (contango/backwardation) provides
signals about expected vol changes. Buying VIX futures when the term
structure is in backwardation (front-month > spot) profits from vol
spikes; selling when in contango (front-month < spot) profits from
vol normalization.

### 10.2.2 Variance swaps

A variance swap pays the difference between realized variance and
implied variance at maturity:

$$\text{Payoff} = N \times (\sigma_{\text{realized}}^2 -
K_{\text{var}}),$$

where $K_{\text{var}}$ is the strike (implied variance) and $N$ is the
notional. Buying variance swaps profits when realized vol exceeds
implied; selling profits when implied exceeds realized.

### 10.2.3 Volatility options

Options on VIX or variance allow more complex strategies: straddles
(profit from vol moves in either direction), spreads (profit from vol
range), and skew trades (profit from vol asymmetry).

## 10.3 Dispersion Trading

Dispersion trading exploits the difference between index volatility
and single-stock volatility. When index vol is high relative to single-
stock vol, correlations are high (stocks move together); when index vol
is low relative to single-stock vol, correlations are low (stocks move
independently).

### 10.3.1 The correlation trade

- **Short correlation**: sell index vol, buy single-stock vol; profit
  when correlations fall (stocks move independently).
- **Long correlation**: buy index vol, sell single-stock vol; profit
  when correlations rise (stocks move together).

### 10.3.2 Implementation

Dispersion trading typically uses: (i) index options (SPX, NDX) for
index vol, (ii) single-stock options or variance swaps for single-stock
vol, and (iii) delta-hedging to isolate the vol exposure.

## 10.4 Volatility Risk Management

### 10.4.1 Position sizing

Volatility trades are typically leveraged because vol moves are small;
a 1% change in vol is a 5% change in a variance swap's value. Position
sizing must account for vol-of-vol (the volatility of volatility) and
tail risk (vol spikes).

### 10.4.2 Hedging

Volatility trades are often hedged with: (i) delta-hedging with the
underlying, (ii) vega-hedging with other options, and (iii) cross-
hedging with correlated volatility instruments.

### 10.4.3 Capacity and crowding

Volatility trading is capacity-constrained by the liquidity of options
markets; large trades move implied volatilities. Crowding is a risk —
many funds run similar vol strategies, and a sudden unwind can cause
large losses (e.g., the 2018 "Volmageddon" when XIV ETN collapsed).

## 10.5 References

- Carr & Madan, "Towards a theory of volatility trading", in *Volatility:
  New Estimation Techniques for Pricing Derivatives*, Risk Books, 1999.
- Demeterfi, Derman, Kamal, Zou, *More Than You Ever Wanted to Know About
  Volatility Swaps*, Goldman Sachs, 1999.
- Whaley, "The investor fear gauge", *Journal of Portfolio Management*
  26(3), 2000.
- CBOE, "VIX white paper", 2019.
