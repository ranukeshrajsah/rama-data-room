---
title: "16.18 Multivariate Time Series: State-Space Models, VAR Extensions, and Cointegration"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/18_MULTIVARIATE_TIME_SERIES_STATE_SPACE_VAR_COINTEGRATION.md
document_type: document
last_reviewed: 2026-11-30
---
# 16.18 Multivariate Time Series: State-Space Models, VAR Extensions, and Cointegration

## 1. Introduction

This file covers advanced multivariate time series methods for financial applications: (i) **state-space models** (Kalman filter/smoother) for dynamic systems with latent states; (ii) **VAR extensions** — structural VAR, factor-augmented VAR, and Bayesian VAR; and (iii) **cointegration** — long-run equilibrium relationships among nonstationary series. Canonical references: Hamilton (Time Series Analysis); Lütkepohl (New Introduction to Multiple Time Series); Harvey (Forecasting, Structural Time Series).

## 2. State-Space Models

### 2.1 Formulation

$$y_t = Z_t \alpha_t + \epsilon_t, \qquad \alpha_{t+1} = T_t \alpha_t + R_t \eta_t$$

where $y_t$ is observed, $\alpha_t$ is latent state, $\epsilon_t \sim N(0, H_t)$, $\eta_t \sim N(0, Q_t)$. The **Kalman filter** recursively computes $\hat{\alpha}_{t|t}$ and $P_{t|t}$:

$$\hat{\alpha}_{t|t-1} = T_t \hat{\alpha}_{t-1|t-1}, \quad P_{t|t-1} = T_t P_{t-1|t-1} T_t' + R_t Q_t R_t'$$

$$K_t = P_{t|t-1} Z_t' (Z_t P_{t|t-1} Z_t' + H_t)^{-1}$$

$$\hat{\alpha}_{t|t} = \hat{\alpha}_{t|t-1} + K_t (y_t - Z_t \hat{\alpha}_{t|t-1})$$

### 2.2 Financial applications

- **Dynamic factor models**: extract common factors from many series (e.g., yield curve level/slope/curvature).
- **Time-varying parameters**: regressions with stochastic coefficients (e.g., time-varying beta).
- **Nowcasting**: Kalman filter for real-time GDP/inflation nowcasts.
- **Stochastic volatility**: latent vol state in returns.

### 2.3 Structural time series

Local level model: $y_t = \mu_t + \epsilon_t$, $\mu_{t+1} = \mu_t + \eta_t$ — random walk plus noise. Extensions: local linear trend (adds slope), seasonal, regression with time-varying coefficients.

**Worked example 2.1.** 10-year Treasury yield modeled as local linear trend. Kalman filter estimates level and slope; smoothed estimates reveal turning points faster than moving averages.

## 3. VAR Extensions

### 3.1 Structural VAR (SVAR)

Identifies structural shocks via short-run or long-run restrictions:

$$A_0 y_t = A_1 y_{t-1} + \dots + A_p y_{t-p} + B \varepsilon_t$$

where $\varepsilon_t$ are orthogonal structural shocks. Identification schemes: Cholesky (recursive), sign restrictions, narrative restrictions.

### 3.2 Factor-Augmented VAR (FAVAR)

Combines VAR with factor model: extract principal components from large dataset, then VAR on factors + key variables. Used for monetary policy analysis with many macro indicators.

### 3.3 Bayesian VAR (BVAR)

Minnesota prior shrinks coefficients toward random walk or white noise:

$$\beta_{ij} \sim N(0, \sigma_i^2 / \sigma_j^2), \quad \Sigma \sim IW(S, d)$$

BVAR handles high-dimensional systems (many variables, short samples) better than OLS VAR — crucial for macro forecasting.

### 3.4 VAR in finance

- **Return predictability**: VAR for cross-asset return forecasting.
- **Risk spillovers**: Diebold-Yilmaz spillover index from VAR forecast errors.
- **Monetary policy transmission**: SVAR for rate shock effects.

## 4. Cointegration

### 4.1 Definition

Series $y_t$ are **cointegrated** if each is $I(1)$ (nonstationary) but a linear combination $\beta' y_t$ is $I(0)$ (stationary) — a long-run equilibrium relationship.

### 4.2 Error correction model (ECM)

$$\Delta y_t = \alpha (\beta' y_{t-1} - \mu) + \Gamma_1 \Delta y_{t-1} + \dots + \varepsilon_t$$

where $\alpha$ is the **adjustment coefficient** — speed at which deviations from equilibrium are corrected. $\alpha < 0$ for stable equilibrium.

### 4.3 Testing

- **Engle-Granger**: two-step — estimate cointegrating regression, test residuals for unit root.
- **Johansen**: system approach — trace/max-eigenvalue tests for cointegrating rank.

### 4.4 Financial applications

- **Pairs trading**: cointegrated asset pairs for mean-reversion strategies.
- **Term structure**: cointegration among yields of different maturities.
- **Purchasing power parity**: cointegration of exchange rates and price levels.
- **Stock-bond correlation**: cointegration between equity and bond returns.

**Worked example 4.1.** Two stocks with prices $P_1, P_2$. Test cointegration: regress $\log P_1$ on $\log P_2$, test residuals for stationarity. If cointegrated with $\beta = 0.8$, spread $S_t = \log P_1 - 0.8 \log P_2$ is stationary → trade spread deviations.

## 5. Canonical References

- Hamilton, J. (1994). *Time Series Analysis*, Princeton.
- Lütkepohl, H. (2005). *New Introduction to Multiple Time Series Analysis*, Springer.
- Harvey, A. (1989). *Forecasting, Structural Time Series Models and the Kalman Filter*, Cambridge.
- Engle, R., Granger, C. (1987). *Co-integration and error correction*, Econometrica.
- Johansen, S. (1995). *Likelihood-Based Inference in Cointegrated Vector Autoregressive Models*, Oxford.
- Diebold, F., Yilmaz, K. (2012). *Better to give than to receive*, AER.

## 6. Exercises

1. For a local level model with $\sigma_\epsilon^2 = 1$, $\sigma_\eta^2 = 0.1$, compute steady-state Kalman gain.
2. Estimate a 3-variable VAR(2) for stock returns, bond returns, and credit spreads. Test for cointegration using Johansen.
3. For a cointegrated pair with $\alpha = -0.3$, compute half-life of mean reversion.
4. Design a FAVAR for monetary policy analysis: specify factors, variables, and identification strategy.
