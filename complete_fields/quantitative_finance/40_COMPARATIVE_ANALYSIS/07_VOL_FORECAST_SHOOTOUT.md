---
title: "Comparative Analysis — Volatility Forecasting Shootout: GARCH vs HAR vs Neural Volatility Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/40_COMPARATIVE_ANALYSIS/07_VOL_FORECAST_SHOOTOUT.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Head-to-head comparison of volatility forecasting models: GARCH family, HAR-RV, and machine-learning/neural approaches (LSTM, transformers, gradient boosting) for daily and intraday volatility prediction."
---
# Comparative Analysis — Volatility Forecasting Shootout: GARCH vs HAR vs Neural Volatility Models

**Status:** Deep (expanded)
**Scope:** Head-to-head comparison of volatility forecasting models: GARCH family, HAR-RV, and machine-learning/neural approaches (LSTM, transformers, gradient boosting) for daily and intraday volatility prediction.

---

## 1. Theoretical Foundations

| Dimension | GARCH(1,1) | HAR-RV (Corsi 2009) | Neural (LSTM/Transformer) | Gradient Boosting |
|-----------|------------|---------------------|---------------------------|-------------------|
| State | Conditional variance $\sigma_t^2$ | Realized variance components | Hidden state / attention | Ensemble of trees |
| Data | Daily returns | Intraday realized variance | High-frequency + daily | Daily + features |
| Parameters | 3–5 | 4 | 10^3–10^6 | 10^2–10^3 |
| Interpretability | High | High | Low | Medium |
| Long memory | Via persistence | Explicit (daily/weekly/monthly) | Learned | Learned |
| Nonlinearity | Limited (EGARCH/GJR) | Linear | High | High |
| Training | MLE, fast | OLS, instant | Backprop, slow | Boosting, medium |

**Key distinction:** GARCH models conditional variance parametrically; HAR-RV uses realized variance components linearly; neural models learn complex nonlinear mappings from features to volatility.

---

## 2. GARCH Family

### 2.1 GARCH(1,1)

$$\sigma_t^2 = \omega + \alpha\varepsilon_{t-1}^2 + \beta\sigma_{t-1}^2$$

- **Strengths:** simple, well-understood, fast estimation (MLE/QMLE), captures volatility clustering.
- **Weaknesses:** symmetric response to shocks (no leverage unless EGARCH/GJR); assumes conditional normality (fat tails in residuals); persistence near 1 (IGARCH-like); no intraday information.
- **Extensions:** EGARCH (asymmetry), GJR-GARCH (leverage), FIGARCH (long memory), GARCH-M (variance in mean), Markov-switching GARCH (regimes).

### 2.2 Empirical Performance

- GARCH(1,1) is the **baseline** — most volatility models are compared against it.
- EGARCH/GJR outperform for equity returns (leverage effect).
- FIGARCH captures long memory but is slow to estimate.
- GARCH is **not the best** for volatility *forecasting* when intraday data is available — HAR-RV and realized GARCH typically beat it.

---

## 3. HAR-RV (Heterogeneous Autoregressive Realized Volatility)

### 3.1 Model

Corsi (2009) proposed regressing next-period realized variance on daily, weekly, and monthly realized variance components:

$$RV_{t+1} = \beta_0 + \beta_d RV_t^{(d)} + \beta_w RV_t^{(w)} + \beta_m RV_t^{(m)} + \varepsilon_{t+1},$$

where $RV^{(d)}, RV^{(w)}, RV^{(m)}$ are 1-day, 5-day, and 22-day averages of realized variance.

### 3.2 Properties

- **Long memory:** the multi-scale structure approximates the long-memory behavior of volatility without fractional integration.
- **Simple:** OLS estimation, instant computation.
- **Data:** requires intraday data for realized variance.
- **Limitations:** linear model (no nonlinear effects); assumes RV is the right target; doesn't model the full return distribution.

### 3.3 Empirical Performance

HAR-RV **outperforms GARCH** for volatility forecasting when intraday data is available — it uses more information (realized variance) and captures long memory parsimoniously. Corsi (2009) shows HAR-RV beats GARCH, FIGARCH, and other long-memory models for S&P 500 and other indices.

---

## 4. Neural / Machine Learning Volatility Models

### 4.1 LSTM / RNN

Recurrent neural networks learn temporal dependencies in returns/volatility:

$$h_t = f(h_{t-1}, x_t), \quad \hat\sigma_t^2 = g(h_t)$$

- **Strengths:** captures nonlinear dynamics, long-range dependencies, regime switching.
- **Weaknesses:** requires large datasets; prone to overfitting; slow training; lacks interpretability; doesn't naturally enforce positivity (need softplus/exp output).

### 4.2 Transformers / Temporal Convolutional Networks

Attention-based models for volatility:

$$\hat\sigma_t^2 = \mathrm{Transformer}(x_{t-k:t})$$

- **Strengths:** parallel training, long-range dependencies, state-of-the-art performance on some benchmarks.
- **Weaknesses:** even more data-hungry; computationally expensive; same interpretability issues.

### 4.3 Gradient Boosting (XGBoost, LightGBM)

Ensemble of decision trees for volatility prediction:

$$\hat\sigma_t^2 = \sum_{m=1}^M f_m(x_t)$$

- **Strengths:** handles nonlinear interactions, robust to outliers, fast inference, good for tabular features.
- **Weaknesses:** requires feature engineering; doesn't naturally model time series (need lag features); limited extrapolation.

### 4.4 Empirical Performance

- **Neural models** can beat GARCH/HAR when enough data is available and features are well-engineered — but results are mixed and depend heavily on hyperparameters and data quality.
- **Gradient boosting** often performs competitively with neural models on tabular volatility features.
- **Key issue:** ML models predict *point forecasts* of volatility but don't provide a full stochastic process for pricing derivatives — they complement, not replace, GARCH-type models for risk management.

---

## 5. Empirical Evidence Summary

| Finding | Evidence | Source |
|---------|----------|--------|
| HAR-RV beats GARCH for volatility forecasting | Out-of-sample RMSE improvement ~10–20% | Corsi (2009), Patton (2011) |
| Realized GARCH combines best of both | Outperforms HAR-RV and GARCH | Hansen, Huang, Shek (2012) |
| Neural models competitive but inconsistent | Mixed results across datasets | Various ML finance papers |
| GARCH still baseline for risk management | Widely used in industry | Practitioner surveys |
| Long memory important | FIGARCH/HAR capture it | Ding, Granger, Engle (1993) |

---

## 6. Regime Dependence

| Regime | Best performer | Why |
|--------|---------------|-----|
| Daily returns, no intraday data | GARCH(1,1) or EGARCH | Only option, fast |
| Daily returns, intraday data | HAR-RV or Realized GARCH | Uses realized variance |
| High-frequency (intraday) | Realized GARCH, HEAVY | Models RV dynamics |
| Large dataset, ML infrastructure | Neural / gradient boosting | Can capture nonlinearities |
| Risk management (need distribution) | GARCH-family | Provides full conditional distribution |
| Research / forecasting competition | ML models | State-of-the-art point forecasts |

---

## 7. Recommendation Matrix

| Use case | Primary choice | Fallback | Avoid |
|----------|---------------|----------|-------|
| Volatility forecasting (daily, no intraday) | GARCH(1,1) / EGARCH | FIGARCH | — |
| Volatility forecasting (daily, intraday data) | HAR-RV | Realized GARCH | Pure GARCH |
| High-frequency volatility | Realized GARCH / HEAVY | HAR-RV | — |
| Option pricing (need process) | GARCH-family / SV models | — | ML point forecasts |
| Risk management (VaR/ES) | GARCH-family + FHS | GARCH + EVT | Pure ML |
| Research / forecasting competition | Neural / gradient boosting | HAR-RV | — |
| Interpretability required | GARCH / HAR-RV | — | Neural (black box) |

**Bottom line:** HAR-RV or Realized GARCH is the best practical choice when intraday data is available; GARCH-family remains the standard for risk management and option pricing; neural models are promising for point forecasting but don't replace stochastic volatility models for derivatives pricing.

**Canonical references:** Engle (1982) ARCH; Bollerslev (1986) GARCH; Corsi (2009) HAR-RV; Hansen, Huang, Shek (2012) Realized GARCH; Patton (2011) "Volatility Forecast Comparison Using Imperfect Volatility Proxies"; Gu, Kelly, Xiu (2020) for ML asset pricing.
