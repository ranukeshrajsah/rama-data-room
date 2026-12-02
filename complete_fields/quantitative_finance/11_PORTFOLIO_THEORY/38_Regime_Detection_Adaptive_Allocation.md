---
title: "75 — Quantitative Strategies for Regime Detection and Adaptive Allocation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/38_Regime_Detection_Adaptive_Allocation.md
document_type: document
last_reviewed: 2026-11-30
---
# 75 — Quantitative Strategies for Regime Detection and Adaptive Allocation

## 75.1 Regime Detection

Market regimes — bull, bear, sideways, crisis — affect optimal
portfolio allocation. Regime detection identifies the current regime
and adjusts allocation accordingly.

### 75.1.1 Hidden Markov models

HMMs model regimes as latent states with transition probabilities;
the model estimates the probability of being in each regime and the
regime-specific return distributions.

### 75.1.2 Threshold models

Simple rules based on market indicators: e.g., "if the S&P 500 is
above its 200-day moving average, be 100% invested".

### 75.1.3 Machine learning

ML models can identify complex regime patterns from high-dimensional
data; the challenge is interpretability and overfitting.

### 75.1.4 Volatility-based regimes

Regimes can be defined by volatility: high-vol (crisis), medium-vol
(normal), low-vol (calm); volatility regimes are easier to detect
than return regimes.

## 75.2 Regime-Dependent Allocation

- **Risk-on/risk-off**: high equity allocation in risk-on, low in
  risk-off.
- **Factor rotation**: rotate between factors based on regime.
- **Dynamic hedging**: increase hedges in crisis regimes, decrease in
  calm regimes.

## 75.3 References

- Ang & Bekaert, "Regime switches in interest rates", *Journal of
  Business & Economic Statistics* 20(2), 2002.
- Guidolin & Timmermann, "Asset allocation under multivariate
  regime switching", *Journal of Economic Dynamics and Control* 31(11),
  2007.
- Hamilton, "A new approach to the economic analysis of nonstationary
  time series and the business cycle", *Econometrica* 57(2), 1989.
