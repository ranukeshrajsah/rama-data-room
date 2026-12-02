---
title: "17 — Trend Following and Time-Series Momentum Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/17_Trend_Following_Time_Series_Momentum.md
document_type: document
last_reviewed: 2026-11-30
---
# 17 — Trend Following and Time-Series Momentum Strategies

## 17.1 The Trend-Following Paradigm

Trend following is a systematic strategy that buys assets that are
rising and sells assets that are falling, based on the assumption that
trends persist. It is one of the oldest and most robust anomalies in
finance — documented across asset classes, markets, and centuries.

### 17.1.1 Time-series momentum

Moskowitz, Ooi & Pedersen (2012) documented **time-series momentum**:
assets with positive past returns tend to have positive future returns,
and assets with negative past returns tend to have negative future
returns. The effect is strongest at 1–12 month horizons and is present
in equities, bonds, currencies, and commodities.

### 17.1.2 Trend-following implementation

The standard trend-following strategy:

1. **Signal**: compute past returns over a lookback period (e.g.,
   1, 3, 6, 12 months).
2. **Position**: go long if past return is positive, short if negative;
   position size proportional to signal strength and inversely
   proportional to volatility.
3. **Rebalancing**: rebalance periodically (monthly or quarterly) as
   signals change.
4. **Diversification**: apply across many assets (equities, bonds,
   currencies, commodities) to reduce idiosyncratic risk.

## 17.2 Trend-Following Performance

### 17.2.1 Historical returns

Trend following has delivered ~10% annualized returns with ~15%
volatility over long horizons (1985–2020), giving a Sharpe ratio of
~0.7 — competitive with equities but with lower drawdowns and low
correlation to equities.

### 17.2.2 Crisis alpha

Trend following tends to perform well in crises because it profits
from trends, which are often downward in crashes. In 2008, CTAs and
trend-following funds gained 10–20% while equities lost 37%. This
"crisis alpha" is a key attraction for institutional investors.

### 17.2.3 Drawdowns

Trend following is not immune to losses — it suffers in choppy,
mean-reverting markets where trends reverse frequently. The strategy
can lose 20–30% in sideways markets before recovering.

## 17.3 Trend-Following Variants

### 17.3.1 Moving average crossover

Buy when the short-term moving average crosses above the long-term
moving average; sell when it crosses below. Simple and transparent
but slow to react.

### 17.3.2 Breakout

Buy when price breaks above a recent high; sell when it breaks below
a recent low. Captures strong trends but is vulnerable to false
breakouts.

### 17.3.3 Donchian channels

Buy when price breaks above the upper Donchian channel (highest high
over N periods); sell when it breaks below the lower channel (lowest
low over N periods). The classic trend-following rule used by Turtle
traders.

### 17.3.4 Volatility-adjusted trend

Adjust position size by volatility: larger positions when volatility
is low, smaller when high. This maintains constant risk and improves
risk-adjusted returns.

## 17.4 Trend Following in Practice

### 17.4.1 CTAs and managed futures

CTAs (Commodity Trading Advisors) are the primary trend-following
vehicles. They manage $300B+ across hundreds of funds, providing
exposure to trend following across futures markets.

### 17.4.2 Trend-following ETFs

ETFs like the AQR Managed Futures Strategy ETF (QMOM) and the
Man AHL Trend Following ETF (DBMF) provide retail access to trend
following at lower cost.

### 17.4.3 Trend following in crypto

Crypto markets exhibit strong trends; trend-following strategies
have been profitable historically, especially in trending markets
(2017, 2021) and less so in choppy markets.

## 17.5 References

- Moskowitz, Ooi, Pedersen, "Time series momentum", *Journal of
  Financial Economics* 104(2), 2012.
- Hurst, Ooi, Pedersen, "A century of evidence on trend-following
  investing", *Journal of Portfolio Management* 40(5), 2017.
- Fung & Hsieh, "The risk in hedge fund strategies: theory and evidence
  from trend followers", *Review of Financial Studies* 14(2), 2001.
- AQR Capital Management, "A century of evidence on trend-following
  investing", 2013.
