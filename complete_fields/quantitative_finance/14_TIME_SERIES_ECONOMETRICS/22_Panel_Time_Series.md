---
title: 22. Panel Time Series and Large Cross-Sections
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/22_Panel_Time_Series.md
document_type: document
last_reviewed: 2026-11-30
---
# 22. Panel Time Series and Large Cross-Sections

## 22.1 Panel Data Structure

Panel data combines time series and cross-section: $N$ units × $T$ periods. For finance: many stocks × daily returns; many countries × macro variables; many funds × returns.

### 22.1.1 Panel vs. Time Series vs. Cross-Section

- **Time series:** one unit over time — ARIMA, GARCH.
- **Cross-section:** many units at one time — factor models, portfolio sorts.
- **Panel:** many units over time — combines both; more data, more structure.

## 22.2 Panel Unit Root and Cointegration

Covered in Chapter 3 (panel unit roots: IPS, LLC) and Chapter 5 (panel cointegration: Pedroni, Westerlund). Key advantage: more power than individual tests.

## 22.3 Panel VAR

VAR for panel data:

$$
Y_{it} = c_i + A_1 Y_{i,t-1} + \cdots + A_p Y_{i,t-p} + \varepsilon_{it},
$$

with unit-specific intercepts $c_i$. Estimates common dynamics while allowing heterogeneity in means. For large $N$, use fixed effects or random effects; for dynamic panels, use Arellano-Bond GMM to handle Nickell bias.

### Worked example: Panel VAR for stock returns

500 stocks × 5 years daily returns. Panel VAR(1): $r_{it} = \alpha_i + \beta r_{i,t-1} + \gamma r_{m,t-1} + \varepsilon_{it}$. Common $\beta, \gamma$ across stocks; stock-specific $\alpha_i$. Captures own-stock and market predictability.

## 22.4 Factor Models for Large Cross-Sections

### 22.4.1 Static Factor Model

$$
r_{it} = \alpha_i + \beta_i' f_t + \varepsilon_{it},
$$

where $f_t$ is $K \times 1$ common factors (market, size, value, momentum). Estimated by PCA or ML. CAPM is $K=1$; Fama-French is $K=3$–$5$.

### 22.4.2 Time-Varying Betas

Rolling or state-space estimation of $\beta_{it}$ — captures changing factor exposure. Used for dynamic hedging and risk management.

## 22.5 Large Cross-Sectional Regressions

Fama-MacBeth (1973): run cross-sectional regression each period, average coefficients over time:

$$
r_{it} = \gamma_t' x_{i,t-1} + \varepsilon_{it}, \quad \bar\gamma = \frac{1}{T}\sum_t \hat\gamma_t.
$$

Tests whether characteristics predict returns — foundation of empirical asset pricing.

## 22.6 Panel GARCH

Multivariate GARCH for panels — factor GARCH or scalar BEKK for large portfolios. Time-varying covariance for risk management.

## 22.7 High-Dimensional Panels

For $N$ large relative to $T$: regularization (LASSO, ridge), factor models, or Bayesian methods. Covered in Chapter 16.

## 22.8 Financial Applications

- **Asset pricing:** Fama-MacBeth tests for factor premia.
- **Portfolio construction:** panel factor models for risk decomposition.
- **Pairs trading:** panel cointegration for many pairs.
- **Fund performance:** panel models for alpha/beta estimation.
- **International finance:** panel VAR for global spillovers.

## 22.9 Summary

Panel data combines time series and cross-section — more data, more structure. Panel unit roots and cointegration have more power; panel VAR estimates common dynamics with heterogeneity; factor models reduce dimension for large cross-sections. Fama-MacBeth is the foundation of empirical asset pricing. Essential for modern finance with large datasets.

## References

- Arellano, M., & Bond, S. (1991). Some tests of specification for panel data. *Review of Economic Studies*, 58(2).
- Fama, E. F., & MacBeth, J. D. (1973). Risk, return, and equilibrium. *Journal of Political Economy*, 81(3).
- Pedroni, P. (1999). Critical values for cointegration tests. *Oxford Bulletin of Economics and Statistics*, 61.
- Stock, J. H., & Watson, M. W. (2002). Forecasting using principal components. *Journal of the American Statistical Association*.
