---
title: "19 — Bayesian Deep Learning for Financial Forecasting"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/26_bayesian_deep_learning_finance.md
document_type: document
last_reviewed: 2026-11-30
implementation: "train a standard neural net with dropout; at inference, run $T = 50$–$100$ forward passes with dropout enabled; use mean as prediction, variance as uncertainty."
---
# 19 — Bayesian Deep Learning for Financial Forecasting

## 19.1 Why Bayesian?

Standard deep learning produces **point predictions** — a single number with no uncertainty. In finance, uncertainty quantification is essential: a point forecast of 5% return is meaningless without knowing whether it's ±1% or ±10%.

**Bayesian deep learning** treats network weights as random variables, producing a **posterior distribution** over predictions. This gives:

- **Predictive uncertainty:** aleatoric (data noise) + epistemic (model uncertainty).
- **Calibration:** predicted probabilities match observed frequencies.
- **Regularization:** priors prevent overfitting.
- **Model averaging:** ensemble over weight samples improves robustness.

## 19.2 Bayesian Neural Networks (BNNs)

### 19.2.1 Variational inference

Exact Bayesian inference over millions of weights is intractable. **Variational inference** approximates the posterior $p(w|D)$ with a simpler distribution $q_\phi(w)$ — typically Gaussian — by minimizing KL divergence:

$$\mathcal{L} = -\mathbb{E}_{q_\phi(w)}[\log p(D|w)] + \text{KL}(q_\phi(w) \| p(w)).$$

The first term is the data likelihood; the second is the prior regularizer. This is the **ELBO** (evidence lower bound).

### 19.2.2 Monte Carlo dropout

**MC dropout** (Gal & Ghahramani 2016) approximates Bayesian inference by keeping dropout active at test time. Each forward pass with different dropout masks gives a different prediction — the variance across passes estimates epistemic uncertainty.

**Implementation:** train a standard neural net with dropout; at inference, run $T = 50$–$100$ forward passes with dropout enabled; use mean as prediction, variance as uncertainty.

### 19.2.3 Deep ensembles

Train $M = 5$–$10$ networks with different random initializations and data subsets. The ensemble mean is the prediction; the ensemble variance is the uncertainty. Simple, robust, and often better than BNNs.

## 19.3 Financial Applications

### 19.3.1 Return forecasting with uncertainty

A BNN predicts return distribution: $\hat\mu \pm \hat\sigma$. Use $\hat\sigma$ for position sizing — high uncertainty → smaller positions.

### 19.3.2 Anomaly detection

High predictive uncertainty flags unusual inputs — potential regime changes, data errors, or model failures. Used for surveillance and risk monitoring.

### 19.3.3 Risk management

Predictive uncertainty feeds into VaR and stress testing — wider uncertainty → higher risk estimates → more conservative positioning.

## 19.4 Worked Example: MC Dropout for Volatility Forecasting

**Setup:** predict next-day realized vol for SPX using a 3-layer MLP with dropout (p=0.2).

**Training:** 10 years of daily data; minimize negative log-likelihood (heteroscedastic output: predict mean and log-variance).

**Inference:** 100 MC dropout passes; compute mean and variance of predictions.

**Results:**
- RMSE: 0.012 (vs. 0.014 for GARCH).
- Calibration: 90% prediction intervals contain realized vol 89% of time — well-calibrated.
- Uncertainty spikes before vol events (COVID crash, 2022 rate shock) — useful early warning.

## 19.5 Limitations

1. **Computational cost:** MC dropout and ensembles multiply inference cost by $T$ or $M$.
2. **Calibration:** BNNs can be overconfident; need temperature scaling or recalibration.
3. **Interpretability:** uncertainty estimates are hard to explain.
4. **Prior sensitivity:** results depend on prior choice; weak priors may not regularize enough.

## 19.6 References

- Gal, Y. and Ghahramani, Z. (2016), "Dropout as a Bayesian Approximation," *ICML*.
- Lakshminarayanan, B. et al. (2017), "Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles," *NeurIPS*.
- Kendall, A. and Gal, Y. (2017), "What Uncertainties Do We Need in Bayesian Deep Learning for Computer Vision?" *NeurIPS*.
- Blundell, C. et al. (2015), "Weight Uncertainty in Neural Networks," *ICML*.
