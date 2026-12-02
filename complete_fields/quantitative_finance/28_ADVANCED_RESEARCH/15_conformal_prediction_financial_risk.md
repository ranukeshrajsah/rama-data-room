---
title: "15 — Conformal Prediction for Financial Risk"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/15_conformal_prediction_financial_risk.md
document_type: document
last_reviewed: 2026-11-30
example: "predict 1-day ahead 5% VaR for SPX using GARCH mean + conformal residuals. Calibration on rolling 500-day window; weighted by volatility similarity."
---
# 15 — Conformal Prediction for Financial Risk

## 15.1 The Problem: Distribution-Free Risk Forecasts

Classical risk measures (VaR, expected shortfall) rely on distributional assumptions — normality, GARCH dynamics, copula structures. When these assumptions fail, risk forecasts are wrong. **Conformal prediction** offers a **distribution-free, finite-sample-valid** alternative: it produces prediction intervals with guaranteed coverage regardless of the underlying model.

The key guarantee: if the calibration data are exchangeable with the test point, a conformal interval at level $1-\alpha$ contains the true value with probability at least $1-\alpha$ — **no assumptions about the data-generating process**.

## 15.2 The Conformal Framework

### 15.2.1 Split conformal prediction

1. **Train** a point predictor $\hat f$ on data $D_{train}$.
2. **Calibrate** on held-out data $D_{cal}$: compute nonconformity scores

$$s_i = |y_i - \hat f(x_i)|.$$

3. **Predict** on new point $x_{n+1}$: the conformal interval is

$$C(x_{n+1}) = \hat f(x_{n+1}) \pm q_{1-\alpha}(s),$$

where $q_{1-\alpha}(s)$ is the $\lceil (n+1)(1-\alpha) \rceil / n$ quantile of the calibration scores.

### 15.2.2 Weighted conformal prediction

Under **distribution shift** (e.g., volatility regimes), weight calibration points by similarity to the test point:

$$w_i = \frac{p(x_i)}{p(x_{n+1})}, \qquad \text{weights normalized to sum to 1},$$

where $p$ is a density ratio estimate. This gives **valid coverage under covariate shift**.

## 15.3 Financial Applications

### 15.3.1 VaR and expected shortfall

Conformal prediction gives **direct VaR intervals**: for returns $r_t$, fit a predictor $\hat f(x_t)$ for the conditional mean (or quantile), then conformal intervals give distribution-free VaR bounds. Unlike historical simulation, conformal adapts to changing volatility via weighted conformal.

**Example:** predict 1-day ahead 5% VaR for SPX using GARCH mean + conformal residuals. Calibration on rolling 500-day window; weighted by volatility similarity.

### 15.3.2 Prediction intervals for returns

Standard ML returns forecasts have no uncertainty quantification. Conformal gives calibrated intervals:

$$P\left(y_{t+1} \in \hat f(x_t) \pm q\right) \geq 1 - \alpha.$$

For portfolio construction, wider intervals → reduce position size; narrower → increase. This is **adaptive position sizing** driven by conformal width.

### 15.3.3 Anomaly detection

Conformal scores detect anomalies: if a new observation's score exceeds the calibration quantile, flag it as anomalous. Used for:

- **Flash crash detection:** real-time scoring of returns vs. conformal threshold.
- **Model drift:** monitoring score distributions for regime changes.
- **Fraud detection:** unusual trading patterns flagged by conformal scores.

### 15.3.4 Multi-step forecasting

**Multi-step conformal** handles forecast horizons: recursively apply conformal at each step, inflating intervals for accumulated uncertainty. For 10-day VaR, intervals widen appropriately.

## 15.4 Advanced Variants

### 15.4.1 Conformalized quantile regression (CQR)

Instead of symmetric intervals, fit conditional quantiles $\hat q_{\alpha/2}, \hat q_{1-\alpha/2}$ and conformalize:

$$C(x) = [\hat q_{\alpha/2}(x) - E, \hat q_{1-\alpha/2}(x) + E],$$

where $E$ is the conformal adjustment. CQR gives **asymmetric intervals** — essential for skewed return distributions.

### 15.4.2 Adaptive conformal inference (ACI)

Standard conformal assumes exchangeability — violated by volatility clustering. **ACI** (Gibbs–Candès 2021) adapts the miscoverage level online:

$$\alpha_{t+1} = \alpha_t + \gamma(\alpha - \text{err}_t),$$

where $\text{err}_t = 1$ if the interval misses. This maintains coverage under distribution shift — critical for financial time series.

### 15.4.3 Conformal risk control

**Conformal risk control** (Angelopoulos et al. 2024) extends conformal to control **any monotone risk measure** — directly controlling expected shortfall or drawdown, not just coverage.

## 15.5 Worked Example: ACI-VaR for SPX

Setup: predict daily SPX returns; target 5% VaR (95% coverage on downside).

1. **Base model:** GARCH(1,1) for conditional mean/vol; predict return distribution.
2. **Conformal calibration:** rolling 250-day window of nonconformity scores $s_t = |r_t - \hat\mu_t| / \hat\sigma_t$.
3. **ACI update:** $\alpha_t$ adapts daily; if intervals miss too often, $\alpha$ decreases (wider intervals).
4. **VaR estimate:** $\hat\mu_t - q_{0.95}(s) \cdot \hat\sigma_t$.

**Result:** coverage stays near 95% even through the 2020 COVID crash and 2022 rate shock — where static historical VaR failed badly.

## 15.6 Limitations

1. **Exchangeability assumption:** breaks under strong autocorrelation; ACI mitigates but doesn't eliminate.
2. **Conservatism:** conformal intervals are often wider than parametric — cost of robustness.
3. **High dimensions:** curse of dimensionality in covariate shift weights.
4. **No economic structure:** conformal is model-agnostic — doesn't exploit known market structure.

## 15.7 References

- Vovk, V., Gammerman, A., and Shafer, G. (2005), *Algorithmic Learning in a Random World*, Springer.
- Lei, J., G'Sell, M., Rinaldo, A., Tibshirani, R. J., and Wasserman, L. (2018), "Distribution-Free Predictive Inference for Regression," *JASA*.
- Gibbs, I. and Candès, E. (2021), "Adaptive Conformal Inference Under Distribution Shift," *NeurIPS*.
- Romano, Y., Patterson, E., and Candes, E. (2019), "Conformalized Quantile Regression," *NeurIPS*.
- Chernozhukov, V. et al. (2021), "Conformalized Quantile Regression," *Annals of Statistics*.
