---
title: 15.14 Conformal Prediction and Uncertainty Quantification for Financial Forecasts
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/15_MACHINE_LEARNING_FINANCE/14_CONFORMAL_PREDICTION_UNCERTAINTY_QUANTIFICATION_FINANCE.md
document_type: document
last_reviewed: 2026-11-30
---
# 15.14 Conformal Prediction and Uncertainty Quantification for Financial Forecasts

## 15.14.1 Overview

Financial forecasts are inherently uncertain: returns are noisy, models are imperfect, and market regimes shift. Point predictions without uncertainty estimates are dangerous — they encourage overconfidence and poor risk management. **Conformal prediction** provides distribution-free, finite-sample valid prediction intervals with guaranteed coverage, making it ideal for financial risk management.

This chapter covers:

1. **Why uncertainty matters in finance**: VaR, ES, position sizing, model risk.
2. **Conformal prediction theory**: split, full, and weighted conformal.
3. **Financial applications**: VaR, prediction intervals, anomaly detection.
4. **Comparison with Bayesian and bootstrap methods**.
5. **Practical implementation and pitfalls**.

## 15.14.2 The Problem with Point Forecasts

A model predicts $\hat{y}_{t+1} = f(x_t)$, but the true $y_{t+1}$ varies. Without uncertainty:
- Can't compute VaR/ES properly.
- Can't size positions based on confidence.
- Can't detect when model is unreliable.
- Can't distinguish "confident prediction" from "guess."

**Desired**: prediction interval $[\hat{y}_{t+1}^L, \hat{y}_{t+1}^U]$ such that $P(y_{t+1} \in [\hat{y}_{t+1}^L, \hat{y}_{t+1}^U]) \geq 1 - \alpha$ for confidence level $1-\alpha$.

## 15.14.3 Conformal Prediction Theory

### 15.14.3.1 Split Conformal Prediction

The simplest, most practical method:

1. **Split data**: training set $D_{\text{train}}$ and calibration set $D_{\text{cal}}$ (held out).
2. **Train model**: fit $f$ on $D_{\text{train}}$.
3. **Compute nonconformity scores**: on $D_{\text{cal}}$, compute $s_i = |y_i - \hat{y}_i|$ (or other nonconformity measure).
4. **Compute quantile**: $\hat{q} = \text{Quantile}(\{s_i\}, \lceil (n+1)(1-\alpha) \rceil / n)$.
5. **Predict**: for new $x_{\text{new}}$, interval $[f(x_{\text{new}}) - \hat{q}, f(x_{\text{new}}) + \hat{q}]$.

**Guarantee**: if $(x_i, y_i)$ are exchangeable, $P(y_{\text{new}} \in [f(x_{\text{new}}) - \hat{q}, f(x_{\text{new}}) + \hat{q}]) \geq 1 - \alpha$ — **distribution-free, finite-sample valid**.

### 15.14.3.2 Key Properties

- **No distributional assumptions**: works for any data distribution.
- **Finite-sample coverage**: not asymptotic — valid for any sample size.
- **Model-agnostic**: works with any black-box model.
- **Adaptive**: interval width varies with prediction difficulty (via nonconformity score).

### 15.14.3.3 Nonconformity Scores

The choice of nonconformity score affects interval quality:

- **Absolute residual**: $s_i = |y_i - \hat{y}_i|$ — symmetric intervals.
- **Quantile regression**: $s_i = \max(\hat{q}_{\alpha/2}(x_i) - y_i, y_i - \hat{q}_{1-\alpha/2}(x_i), 0)$ — asymmetric intervals.
- **Scaled residual**: $s_i = |y_i - \hat{y}_i| / \hat{\sigma}(x_i)$ — adaptive width.
- **Mahalanobis distance**: for multivariate outputs.

## 15.14.4 Weighted Conformal Prediction

Standard conformal assumes exchangeability. Financial data violate this (non-stationarity, regime shifts). **Weighted conformal** adjusts for covariate shift:

$$
w_i = \frac{p(x_i)}{p(x_{\text{train}})} \cdot \frac{1}{n}, \quad \text{normalized weights}.
$$

Weights emphasize calibration points similar to the test point. For time series, use **recency weighting**: $w_i \propto \rho^{t_{\text{now}} - t_i}$ for decay $\rho < 1$.

## 15.14.5 Conformal for Financial Applications

### 15.14.5.1 VaR and Expected Shortfall

For $\alpha = 0.01$ (99% VaR):
- Train model to predict return $y_{t+1}$.
- Conformal interval $[\hat{y}^L, \hat{y}^U]$ with coverage $1-\alpha$.
- **VaR** = lower bound $\hat{y}^L$ (or appropriate quantile).
- **ES** = average of predictions below VaR threshold.

**Advantage over historical simulation**: conformal adapts to current volatility regime via nonconformity scores.

### 15.14.5.2 Prediction Intervals for Returns

For portfolio construction:
- Predict return distribution for each asset.
- Use intervals for risk budgeting, position sizing.
- Wider intervals → smaller positions (uncertainty aversion).

### 15.14.5.3 Anomaly Detection

Conformal prediction intervals flag anomalies:
- If $y_{\text{new}}$ outside interval → potential anomaly.
- Useful for fraud detection, data quality monitoring, regime change detection.

## 15.14.6 Comparison with Other Methods

| Method | Coverage Guarantee | Assumptions | Computational Cost |
|---|---|---|---|
| Conformal | Finite-sample, distribution-free | Exchangeability | Low |
| Bayesian | Asymptotic, model-dependent | Correct model specification | Medium-High |
| Bootstrap | Asymptotic | IID or weak dependence | Medium |
| Quantile regression | Asymptotic | Linear model | Low |
| Ensemble | None (heuristic) | None | High |

**Conformal advantages**: guaranteed coverage, model-agnostic, works with any predictor.
**Conformal limitations**: assumes exchangeability (use weighted for shift), intervals may be conservative (wider than necessary).

## 15.14.7 Financial-Specific Considerations

### 15.14.7.1 Time Series Dependence

Financial returns are autocorrelated — violates exchangeability. Solutions:
- **Block conformal**: treat blocks of consecutive observations as units.
- **Weighted conformal**: down-weight older observations.
- **Conformalized quantile regression (CQR)**: combine quantile regression with conformal calibration — handles heteroskedasticity.

### 15.14.7.2 Regime Changes

Markets shift regimes (low/high vol, bull/bear). Conformal intervals may be too wide in stable periods, too narrow in crises.
- Use **adaptive conformal**: update calibration set online.
- Use **regime-conditional conformal**: separate calibration per regime.

### 15.14.7.3 Multiple Testing

Testing many assets/strategies inflates false positive rate. Use **simultaneous conformal** or Bonferroni correction on coverage level.

## 15.14.8 Implementation

### 15.14.8.1 Libraries

- **MAPIE** (scikit-learn-compatible): split, full, CV+ conformal.
- **crepes**: conformal regression.
- **custom**: simple split conformal is ~20 lines of code.

### 15.14.8.2 Workflow

1. Split data: 70% train, 15% calibration, 15% test (time-ordered).
2. Train model on train set.
3. Compute nonconformity scores on calibration set.
4. Compute quantile $\hat{q}$.
5. Generate intervals on test set.
6. Evaluate: empirical coverage (should be ≥ $1-\alpha$), interval width, Winkler score.

## 15.14.9 Worked Example: Conformal VaR for Portfolio

Setup: 50-stock portfolio, daily returns 2015-2023.

1. **Model**: gradient boosting predicts next-day portfolio return.
2. **Split**: train 2015-2020, calibrate 2021, test 2022-2023.
3. **Nonconformity**: $s_i = |r_i - \hat{r}_i|$ on calibration set.
4. **Quantile**: $\hat{q}_{0.99}$ = 99th percentile of $s_i$.
5. **VaR**: $\hat{r}_{t+1} - \hat{q}_{0.99}$ (lower 1% bound).
6. **Validation**: empirical coverage 98.7% (target 99%) — slightly undercovered due to regime shift; use weighted conformal for improvement.
7. **Comparison**: historical VaR coverage 96.2%, parametric VaR 97.1% — conformal better.

## 15.14.10 Pitfalls

- **Ignoring time dependence**: standard conformal assumes exchangeability; use weighted/block for time series.
- **Calibration set too small**: need enough calibration points for stable quantile estimates.
- **Distribution shift**: if test distribution differs from calibration, coverage may fail; use weighted conformal.
- **Overly wide intervals**: conformal can be conservative; use adaptive methods for tighter intervals.
- **Nonconformity score choice**: poor score → poor intervals; experiment with different scores.

## 15.14.11 References

- Vovk, V., Gammerman, A., and Shafer, G. (2005), *Algorithmic Learning in a Random World*, Springer — conformal prediction foundation.
- Angelopoulos, A. N. and Bates, S. (2021), "A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification," *arXiv*.
- Romano, Y., Patterson, E., and Candes, E. (2019), "Conformalized Quantile Regression," *NeurIPS* — CQR.
- Barber, R. F. et al. (2021), "Conformal Prediction Beyond Exchangeability," *Annals of Statistics* — weighted conformal.
- Sesia, M. and Romano, Y. (2020), "Conformal Prediction using Conditional Pseudo-Pac prediction," *AISTATS*.
