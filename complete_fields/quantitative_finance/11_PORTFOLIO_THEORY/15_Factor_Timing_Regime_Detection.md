---
title: "15 — Factor Timing, Regime Detection, and Adaptive Allocation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/15_Factor_Timing_Regime_Detection.md
document_type: document
last_reviewed: 2026-11-30
---
# 15 — Factor Timing, Regime Detection, and Adaptive Allocation

## 15.1 The Case for Factor Timing

Static factor allocations assume factor premia are constant; in reality,
factors perform cyclically — value outperforms in inflationary regimes,
momentum in trending markets, low-vol in crises. Factor timing seeks to
exploit these cycles by adjusting factor exposures based on market
conditions.

### 15.1.1 The evidence

Factor timing is difficult because:

- **Factor premia are noisy**: even strong factors have Sharpe ratios
  of only 0.3–0.8; timing signals must be very strong to add value.
- **Timing signals are weak**: valuation spreads, momentum, and
  macro indicators have low predictive power for factor returns.
- **Transaction costs**: frequent rebalancing erodes returns.

The evidence on factor timing is mixed: some studies find modest
improvements from simple timing rules, others find no benefit or
negative results after costs.

## 15.2 Factor Timing Signals

### 15.2.1 Valuation signals

- **Value spread**: the spread between value and growth valuations;
  when wide, value is cheap and likely to outperform.
- **Momentum spread**: the spread between winners and losers; when
  wide, momentum is crowded and likely to underperform.
- **Quality spread**: the spread between high-quality and low-quality;
  when wide, quality is expensive.

### 15.2.2 Momentum signals

Factor momentum — the tendency for factors that have performed well
to continue performing well — is one of the more robust timing signals.
A simple rule: overweight factors with positive trailing returns,
underweight factors with negative trailing returns.

### 15.2.3 Volatility signals

Factor volatility predicts factor returns: high-volatility factors
tend to underperform (low-vol anomaly), and factor volatility spikes
precede factor crashes. Reducing exposure to high-vol factors can
improve risk-adjusted returns.

### 15.2.4 Macro signals

Macroeconomic conditions affect factor performance:

- **Growth**: value and cyclicals outperform in rising growth;
  defensives and low-vol outperform in falling growth.
- **Inflation**: value and commodities outperform in high inflation;
  bonds and low-vol outperform in low inflation.
- **Interest rates**: duration-sensitive factors (bonds, utilities,
  REITs) underperform when rates rise.
- **Credit conditions**: credit-sensitive factors (high-yield, small
  caps) underperform when credit spreads widen.

## 15.3 Regime Detection

Regime detection identifies market regimes (bull, bear, sideways,
crisis) and adjusts allocation accordingly. Common approaches:

### 15.3.1 Hidden Markov models

HMMs model regimes as latent states with transition probabilities.
The model estimates the probability of being in each regime and the
regime-specific return distributions. Regime probabilities are used
to adjust allocation.

### 15.3.2 Threshold models

Simple rules based on market indicators: e.g., "if the S&P 500 is
above its 200-day moving average, be 100% invested; if below, be
50% invested". These are transparent but rigid.

### 15.3.3 Machine learning

ML models (random forests, neural networks) can identify complex
regime patterns from high-dimensional data. The challenge is
interpretability and overfitting.

## 15.4 Adaptive Allocation

Adaptive allocation adjusts portfolio weights continuously based on
market conditions. Unlike discrete regime switching, adaptive
allocation uses continuous signals (volatility, momentum, valuation)
to modulate exposure. This is the approach of risk parity, volatility
targeting, and trend-following strategies.

## 15.5 References

- Asness, Moskowitz, Pedersen, "Value and momentum everywhere",
  *Journal of Finance* 68(3), 2013.
- Hurst, Ooi, Pedersen, "A century of evidence on trend-following
  investing", *Journal of Portfolio Management* 40(5), 2017.
- Ang & Bekaert, "Regime switches in interest rates", *Journal of
  Business & Economic Statistics* 20(2), 2002.
- Guidolin & Timmermann, "Asset allocation under multivariate
  regime switching", *Journal of Economic Dynamics and Control* 31(11),
  2007.
