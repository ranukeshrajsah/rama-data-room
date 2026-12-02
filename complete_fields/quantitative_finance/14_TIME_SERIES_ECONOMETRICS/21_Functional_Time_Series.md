---
title: 21. Functional Time Series and Distributional Forecasting
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/21_Functional_Time_Series.md
document_type: document
last_reviewed: 2026-11-30
---
# 21. Functional Time Series and Distributional Forecasting

## 21.1 From Scalar to Functional Data

Traditional time series models treat each observation as a scalar. **Functional time series** treats each period's observation as a function — e.g., the entire intraday return curve, the volatility surface, or the yield curve.

### 21.1.1 Functional Data Examples

- **Intraday returns:** $r_t(\tau)$ for $	au \in [0,1]$ — the daily return trajectory.
- **Yield curve:** $y_t(\tau)$ for maturity $\tau$ — the term structure.
- **Volatility surface:** $\sigma_t(K,T)$ for strike $K$, expiry $T$.
- **Order book shape:** depth as function of price distance.

## 21.2 Functional Principal Components (FPCA)

Decompose functional data into orthogonal components:

$$
x_t(\tau) = \mu(\tau) + \sum_{k=1}^K \xi_{tk} \phi_k(\tau) + e_t(\tau),
$$

where $\mu(\tau)$ is mean function, $\phi_k$ are eigenfunctions, $\xi_{tk}$ are scores. FPCA reduces infinite-dimensional functions to finite-dimensional scores — enabling standard time-series methods on scores.

### Worked example: Yield curve FPCA

Daily yield curves for 10 maturities → treat as functions of maturity. FPCA: first component (level) explains ~80% variance, second (slope) ~15%, third (curvature) ~5%. Scores $\xi_{tk}$ follow AR/ARIMA — forecast scores, reconstruct curve.

## 21.3 Functional AR (FAR)

Functional autoregression:

$$
x_{t+1}(\tau) = c(\tau) + \int_0^1 A(\tau, s) x_t(s) ds + e_{t+1}(\tau),
$$

where $A(\tau,s)$ is the autoregressive operator — how the curve at time $s$ affects future curve at time $\tau$. Estimated via FPCA: project onto eigenfunctions, estimate VAR on scores.

## 21.4 Distributional Forecasting

Instead of point forecasts, predict the **entire distribution** of future values. Methods:

- **Quantile regression:** forecast specific quantiles $q_\tau(y_{t+1})$ — flexible, no distributional assumption.
- **Density forecasting:** predict $f(y_{t+1} | \mathcal{F}_t)$ — full predictive distribution.
- **Conformal prediction:** distribution-free prediction intervals with coverage guarantees.
- **GARCH with t innovations:** parametric density forecast — standard for returns.

### Worked example: VaR via quantile regression

Forecast 1% and 99% quantiles of returns using quantile regression on lagged volatility, volume, VIX. Prediction intervals for returns — used for VaR without distributional assumption.

## 21.5 Functional Time Series for Finance

- **Intraday volatility:** model entire volatility curve as function of time-of-day.
- **Yield curve forecasting:** FPCA + FAR for term structure dynamics.
- **Order book dynamics:** functional representation of book shape.
- **High-frequency curves:** realized volatility as function of sampling frequency.

## 21.6 Practical Considerations

- **Smoothing:** functional data needs smoothing — basis functions (B-splines, Fourier) or kernel.
- **Dimension reduction:** FPCA reduces to manageable dimension.
- **Computation:** functional methods are computationally intensive but feasible for moderate data.
- **Interpretation:** eigenfunctions have economic meaning (level, slope, curvature for yield curves).

## 21.7 Summary

Functional time series treats each observation as a function — intraday curves, yield curves, volatility surfaces. FPCA reduces to finite-dimensional scores; FAR models dynamics; distributional forecasting predicts full predictive distributions. Applications: yield curve forecasting, intraday volatility modeling, high-frequency curve analysis. Bridges scalar time series and functional data analysis.

## References

- Ramsay, J. O., & Silverman, B. W. (2005). *Functional Data Analysis* (2nd ed.). Springer.
- Horváth, L., & Kokoszka, P. (2012). *Inference for Functional Data with Applications*. Springer.
- Kokoszka, P., & Reimherr, M. (2013). Asymptotic normality of the principal components of functional time series. *Stochastic Processes and their Applications*, 123(6).
