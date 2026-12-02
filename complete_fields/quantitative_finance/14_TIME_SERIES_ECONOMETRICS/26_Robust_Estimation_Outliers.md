---
title: 26. Robust Estimation and Outlier Handling in Financial Time Series
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/26_Robust_Estimation_Outliers.md
document_type: document
last_reviewed: 2026-11-30
huber_loss: "$\\rho(u) = u^2/2$ for $|u| \\le c$, $c|u| - c^2/2$ for $|u| > c$ — balances efficiency and robustness."
---
# 26. Robust Estimation and Outlier Handling in Financial Time Series

## 26.1 Why Robustness Matters

Financial data contain outliers — crashes, flash events, fat tails. Standard estimators (OLS, ML) are sensitive to outliers; robust methods limit their influence.

### 26.1.1 Sources of Outliers

- **Market crashes:** 1987, 2008, 2020 COVID — extreme returns.
- **Flash events:** May 6, 2010; Aug 24, 2015 — intraday spikes.
- **Fat tails:** Student-t innovations — extreme observations more frequent than Gaussian.
- **Structural breaks:** regime changes — parameter shifts.
- **Data errors:** bad ticks, feed glitches — Chapter 14 cleaning.

## 26.2 Robust Estimators

### 26.2.1 M-Estimators

Generalization of ML with robust loss function:

$$
\hat\theta = \arg\min_\theta \sum_t \rho\left(\frac{y_t - f(x_t'\theta)}{\hat\sigma}\right),
$$

where $\rho$ is a robust loss: Huber (quadratic near zero, linear in tails), Tukey biweight (redescending), Cauchy.

**Huber loss:** $\rho(u) = u^2/2$ for $|u| \le c$, $c|u| - c^2/2$ for $|u| > c$ — balances efficiency and robustness.

### 26.2.2 Least Absolute Deviations (LAD)

$$
\hat\theta = \arg\min_\theta \sum_t |y_t - x_t'\theta|,
$$

median regression — robust to outliers but less efficient than OLS for Gaussian data.

### 26.2.3 Quantile Regression

Estimates conditional quantiles — robust to outliers in dependent variable. Used for VaR (1%/99% quantiles) and distributional forecasting.

## 26.3 Robust Volatility Estimation

### 26.3.1 GARCH with Robust Loss

Standard GARCH ML assumes Gaussian innovations — sensitive to outliers. Robust alternatives:

- **t-GARCH:** Student-t innovations — fat tails built-in.
- **GED-GARCH:** generalized error distribution.
- **Robust GARCH:** Huber loss on standardized residuals.

### 26.3.2 Realized Volatility Robustness

Realized volatility is sensitive to outliers (jumps, bad ticks). Robust estimators:

- **Median RV:** median of intraday squared returns.
- **Trimmed RV:** remove top/bottom 1% of returns.
- **Bipower variation:** robust to jumps — uses adjacent return products.

## 26.4 Outlier Detection and Treatment

### 26.4.1 Detection Methods

- **Standardized residuals:** $|r_t|/\hat\sigma_t > 3$ — flag outliers.
- **Cook's distance:** influence measure for regression.
- **DFBETA:** change in coefficients when observation removed.
- **Rolling window:** compare to local volatility.

### 26.4.2 Treatment Strategies

- **Remove:** delete outliers — risky if genuine market events.
- **Winsorize:** cap at threshold — preserves information, limits influence.
- **Robust estimators:** downweight outliers automatically.
- **Separate models:** model outliers separately (jump models).

### Worked example: Flash crash outlier

May 6, 2010: S&P dropped 9% intraday then recovered. Daily return ~-3.5% (not extreme daily) but intraday path extreme. For daily models, treat as large negative return (fat tail); for intraday, model as jump + recovery.

## 26.5 Robust Forecasting

- **Robust loss for forecast evaluation:** MAE, Huber loss — less sensitive to outliers than RMSE.
- **Quantile forecasts:** predict full distribution — robust to tail behavior.
- **Ensemble methods:** average of models with different outlier sensitivity.

## 26.6 Financial Applications

- **Risk management:** robust VaR — Student-t or EVT-based.
- **Pairs trading:** robust cointegration — outliers can break relationships.
- **Volatility forecasting:** t-GARCH or robust GARCH.
- **Anomaly detection:** fraud, manipulation, data errors.
- **Stress testing:** separate stress scenarios from normal models.

## 26.7 Summary

Financial data contain outliers — crashes, fat tails, breaks, data errors. Robust estimators (M-estimators, LAD, quantile regression, t-GARCH) limit outlier influence; robust volatility estimators (median RV, bipower) handle jumps. Outlier treatment requires judgment — genuine market events vs. data errors. Robust methods are essential for reliable inference in financial econometrics.

## References

- Huber, P. J. (1964). Robust estimation of a location parameter. *Annals of Mathematical Statistics*, 35(1).
- Koenker, R., & Bassett, G. (1978). Regression quantiles. *Econometrica*, 46(1).
- Bollerslev, T. (1987). A conditionally heteroskedastic time series model. *Journal of Econometrics*, 31(3).
- Barndorff-Nielsen, O. E., & Shephard, N. (2004). Power and bipower variation. *Journal of Financial Econometrics*, 2(1).
