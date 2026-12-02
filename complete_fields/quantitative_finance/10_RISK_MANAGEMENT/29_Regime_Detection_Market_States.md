---
title: "35 — Regime Detection and Market State Classification"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/29_Regime_Detection_Market_States.md
document_type: document
last_reviewed: 2026-11-30
---
# 35 — Regime Detection and Market State Classification

## 35.1 Regime Detection Methods

Market regimes — bull, bear, sideways, crisis — affect optimal
portfolio allocation. Regime detection identifies the current regime
and adjusts allocation accordingly.

### 35.1.1 Hidden Markov models

HMMs model regimes as latent states with transition probabilities.
The model estimates the probability of being in each regime and the
regime-specific return distributions. Regime probabilities are used
to adjust allocation.

### 35.1.2 Threshold models

Simple rules based on market indicators: e.g., "if the S&P 500 is
above its 200-day moving average, be 100% invested; if below, be
50% invested". These are transparent but rigid.

### 35.1.3 Machine learning

ML models (random forests, neural networks) can identify complex
regime patterns from high-dimensional data. The challenge is
interpretability and overfitting.

### 35.1.4 Volatility-based regimes

Regimes can be defined by volatility: high-vol regimes (crisis),
medium-vol regimes (normal), low-vol regimes (calm). Volatility
regimes are easier to detect than return regimes.


## 35.2 Regime-Dependent Allocation

### 35.2.1 Risk-on/risk-off

Risk-on: high equity allocation, low bond allocation, high leverage.
Risk-off: low equity allocation, high bond allocation, low leverage.
Regime detection determines the allocation.

### 35.2.2 Factor rotation

Rotate between factors based on regime: value in inflationary regimes,
momentum in trending markets, low-vol in crises, quality in downturns.

### 35.2.3 Dynamic hedging

Adjust hedges based on regime: increase hedges in crisis regimes,
decrease in calm regimes.

## 35.3 Regime Detection Challenges

### 35.3.1 Regime identification lag

Regimes are identified with a lag — by the time the regime is
confirmed, it may have already changed. This reduces the benefit of
regime-based allocation.

### 35.3.2 Regime transitions

Regime transitions are unpredictable; the model may be wrong about
the timing of transitions. This is the main risk of regime-based
allocation.

### 35.3.3 Overfitting

Regime models can overfit historical regimes; the challenge is to
identify robust regime patterns that generalize to future data.

## 35.4 References

- Ang & Bekaert, "Regime switches in interest rates", *Journal of
  Business & Economic Statistics* 20(2), 2002.
- Guidolin & Timmermann, "Asset allocation under multivariate
  regime switching", *Journal of Economic Dynamics and Control* 31(11),
  2007.
- Nystrup, Madsen, Lindström, "Stylized facts of financial time
  series and hidden semi-Markov models", *Quantitative Finance* 15(9),
  2015.
- Hamilton, "A new approach to the economic analysis of nonstationary
  time series and the business cycle", *Econometrica* 57(2), 1989.
