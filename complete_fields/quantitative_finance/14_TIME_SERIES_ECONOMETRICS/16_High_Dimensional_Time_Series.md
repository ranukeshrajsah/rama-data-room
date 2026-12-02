---
title: "16. High-Dimensional Time Series: Factor Models, LASSO-VAR, and Big Data"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/16_High_Dimensional_Time_Series.md
document_type: document
last_reviewed: 2026-11-30
---
# 16. High-Dimensional Time Series: Factor Models, LASSO-VAR, and Big Data

## 16.1 The Curse of Dimensionality in Time Series

A VAR($p$) for $n$ variables has $n^2 p$ slope parameters plus $n(n+1)/2$ covariance parameters. For $n = 100$ assets and $p = 5$, that's $50,000$ parameters — far exceeding typical sample sizes ($T \approx 500$ daily observations). OLS is infeasible; even ridge regression struggles. High-dimensional time series require **dimension reduction** (factor models) or **regularization** (LASSO, ridge).

Financial applications demanding high-dimensional methods:

- **Large portfolios:** hundreds or thousands of assets — covariance estimation, risk parity, index tracking.
- **Many predictors:** forecasting with hundreds of macro/financial variables.
- **High-frequency:** thousands of intraday observations — realized covariance, lead-lag networks.
- **Panel data:** many firms × time — panel VAR, panel cointegration.


















## 16.2 Factor Models

### 16.2.1 Static Factor Model

$$
x_{it} = \lambda_i' f_t + e_{it}, \quad i = 1,\ldots,N, \ t = 1,\ldots,T,
$$

where $f_t$ is $r \times 1$ ($r \ll N$) common factors, $\lambda_i$ loadings, $e_{it}$ idiosyncratic. Estimated by **principal components** (PCA): the first $r$ principal components of the data matrix estimate the factor space.

### 16.2.2 Dynamic Factor Model

Factors follow VAR dynamics:

$$
f_t = A_1 f_{t-1} + \cdots + A_p f_{t-p} + u_t.
$$

Combined with measurement equation — estimated by Kalman filter (Chapter 8) or EM algorithm. Used for nowcasting (Chapter 15) and high-dimensional forecasting.

### 16.2.3 Approximate Factor Model (Bai & Ng 2002)

For large $N$, the PCA estimator of factors is consistent even with cross-sectional correlation in idiosyncratic errors, provided factors are "strong" (pervasive). Bai & Ng provide information criteria for selecting $r$:

$$
IC_p(r) = \ln V(r) + r \cdot g(N,T),
$$

where $V(r)$ is residual variance using $r$ factors and $g(N,T)$ is a penalty.

### Worked example: PCA for stock returns

![GBM stock price path (μ=8%, σ=20%, daily steps)](assets/gbm.png) <!-- asset:quantitative_finance-gbm.png -->

500 stocks × 1000 days. PCA on correlation matrix: first PC explains ~25% variance (market factor), second ~5% (sector), third ~3% (size/value). Retain $r=5$ factors. Reconstruct returns: $\hat r_{it} = \lambda_i' f_t$ — captures systematic risk; residuals $e_{it}$ are idiosyncratic. Used for risk decomposition and portfolio construction.

## 16.3 Regularized VAR: LASSO and Ridge

### 16.3.1 LASSO-VAR

Apply LASSO ($L_1$ penalty) to each equation of the VAR:

$$
\min_{\beta} \sum_t (y_{it} - x_t'\beta_i)^2 + \lambda \sum_j |\beta_{ij}|,
$$

where $x_t$ contains all lagged variables. LASSO selects a sparse subset of predictors — interpretable and handles $n > T$. **Lag-group LASSO** penalizes entire lag blocks to select lag order.

### Worked example: LASSO-VAR for sector returns

10 sector indices × 5 lags = 50 predictors per equation. LASSO selects ~8 significant predictors — mostly own-sector lags and market lag. Sparse structure interpretable: sectors predict themselves and the market, not each other.

### 16.3.2 Ridge VAR

Ridge ($L_2$ penalty) shrinks all coefficients toward zero without selection:

$$
\min_{\beta} \sum_t (y_{it} - x_t'\beta_i)^2 + \lambda \sum_j \beta_{ij}^2.
$$

Better for forecasting (lower variance) when all predictors have some signal; LASSO better for interpretation.

### 16.3.3 Adaptive and Group LASSO

- **Adaptive LASSO:** weights penalties by initial estimates — oracle properties.
- **Group LASSO:** penalizes groups (e.g., all lags of one variable) — selects variables, not individual lags.
- **Elastic net:** combines $L_1$ and $L_2$ — handles correlated predictors.

## 16.4 Large VAR: Bayesian and Minnesota Priors

**Bańbura, Giannone & Reichlin (2010)** estimate large Bayesian VARs with Minnesota priors: shrink coefficients toward zero (own lags less than cross lags), shrink toward random walk for near-unit-root variables. Handles $n > T$ via prior regularization; standard for central bank forecasting (e.g., NY Fed DSGE nowcasts).

## 16.5 High-Dimensional Cointegration and Error Correction

For many I(1) series, cointegration rank can be large. **Panel cointegration** tests and **cointegrated VAR** with regularization (e.g., LASSO-VECM) handle high dimensions. Applications: term structure of many bond yields, many exchange rates, pairs trading across hundreds of stocks.

## 16.6 High-Frequency and Realized Measures

At tick frequency, data dimensions explode: thousands of stocks × millions of ticks. Methods:

- **Realized covariance:** compute daily covariance from intraday returns; model with factor or DCC.
- **Lead-lag networks:** Granger-causality networks across stocks — sparse graph estimation.
- **High-dimensional GARCH:** factor GARCH or scalar BEKK for large portfolios.

![European call & put payoff at expiry](assets/option_payoff.png) <!-- asset:quantitative_finance-option_payoff.png -->

## 16.7 Financial Applications

- **Index tracking:** replicate index with subset of stocks — LASSO on factor loadings.
- **Risk parity:** covariance estimation for hundreds of assets — factor model or shrinkage.
- **Statistical arbitrage:** cointegration across many pairs — regularized VECM.
- **Macro forecasting:** large BVAR for GDP/inflation with hundreds of predictors.
- **Lead-lag:** high-dimensional Granger causality for cross-asset predictability.

## 16.8 Practical Considerations

- **Standardize:** all series to comparable scales before PCA/regularization.
- **Choose $r$ or $\lambda$:** cross-validation or information criteria.
- **Interpretability vs. accuracy:** factor models interpretable; LASSO sparse; ridge accurate but dense.
- **Overfitting:** high-dimensional models need careful validation — use out-of-sample and MCS (Chapter 13).
- **Computation:** PCA is fast; LASSO-VAR needs coordinate descent; Bayesian VAR needs MCMC — all feasible for $n \le 1000$.

## 16.9 Summary

High-dimensional time series require dimension reduction (factor models via PCA/DFM) or regularization (LASSO/ridge/Bayesian VAR). Factor models capture common structure parsimoniously; LASSO-VAR selects sparse predictors; Minnesota-prior BVAR handles $n > T$. Essential for large portfolios, many-predictor forecasting, and high-frequency analysis — the frontier of financial econometrics.

## 16.10 Panel Data Methods

For $N$ units × $T$ periods panel data:

### 16.10.1 Fixed Effects VAR

Pool across units with unit-specific intercepts:

$$
Y_{it} = c_i + A_1 Y_{i,t-1} + \cdots + A_p Y_{i,t-p} + \varepsilon_{it}.
$$

Estimates common dynamics while allowing heterogeneity in means. Used for large panels of stocks, firms, countries.

### 16.10.2 Panel Cointegration

Tests for cointegration across panel units — Pedroni, Westerlund tests (Chapter 5). Useful for many related series (interest rates, exchange rates).

### 16.10.3 Panel GARCH

Multivariate GARCH for panel — factor GARCH or scalar BEKK for large portfolios.

## 16.11 Machine Learning for Time Series

### 16.11.1 Regularized Regression

- **LASSO:** $L_1$ penalty — sparse selection.
- **Ridge:** $L_2$ penalty — shrinkage.
- **Elastic net:** combination — handles correlated predictors.

### 16.11.2 Tree-Based Methods

- **Random forest:** ensemble of trees — captures nonlinearities.
- **Gradient boosting:** sequential trees — state-of-art for tabular data.

### 16.11.3 Neural Networks

- **RNN/LSTM:** sequential models — capture long-range dependencies.
- **Transformers:** attention-based — state-of-art for sequence modeling.
- **Temporal convolutional networks:** parallelizable — good for long sequences.

For financial forecasting, ML methods offer modest gains over linear models — market efficiency limits predictability. The main value is in **volatility forecasting** and **nowcasting** where nonlinearities matter.

## 16.12 Practical Considerations

- **Standardize:** all series to comparable scales before PCA/regularization.
- **Choose $r$ or $\lambda$:** cross-validation or information criteria.
- **Interpretability vs. accuracy:** factor models interpretable; LASSO sparse; ridge accurate but dense.
- **Overfitting:** high-dimensional models need careful validation — use out-of-sample and MCS (Chapter 13).
- **Computation:** PCA fast; LASSO-VAR needs coordinate descent; Bayesian VAR needs MCMC — feasible for $n \le 1000$.

## 16.13 Summary (Extended)

High-dimensional time series require dimension reduction (factor models via PCA/DFM) or regularization (LASSO/ridge/Bayesian VAR). Factor models capture common structure parsimoniously; LASSO-VAR selects sparse predictors; Minnesota-prior BVAR handles $n > T$. Panel methods extend to many units. Essential for large portfolios, many-predictor forecasting, and high-frequency analysis — the frontier of financial econometrics.

## References

- Bai, J., & Ng, S. (2002). Determining the number of factors in approximate factor models. *Econometrica*, 70(1), 191–221.
- Stock, J. H., & Watson, M. W. (2002). Forecasting using principal components. *Journal of the American Statistical Association*, 97(460).
- Bańbura, M., Giannone, D., & Reichlin, L. (2010). Large Bayesian vector auto regressions. *Journal of Applied Econometrics*, 25(1), 71–92.
- Tibshirani, R. (1996). Regression shrinkage and selection via the lasso. *Journal of the Royal Statistical Society B*, 58(1), 267–288.
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning*. Springer.
- Fan, J., Liao, Y., & Mincheva, M. (2013). Large covariance estimation by thresholding principal orthogonal complements. *Journal of the Royal Statistical Society B*, 75(4), 603–680.
- Koop, G., & Korobilis, D. (2010). Bayesian multivariate time-series methods for empirical macroeconomics. *Foundations and Trends in Econometrics*, 3(4), 267–358.
