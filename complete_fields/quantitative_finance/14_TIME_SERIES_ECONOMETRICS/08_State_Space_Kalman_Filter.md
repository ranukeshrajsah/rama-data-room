---
title: 08. State-Space Models and the Kalman Filter
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/08_State_Space_Kalman_Filter.md
document_type: document
last_reviewed: 2026-11-30
---
# 08. State-Space Models and the Kalman Filter

## 8.1 The State-Space Framework

State-space models separate a series into an unobserved **state** $\alpha_t$ (level, trend, seasonal, regression coefficients) and an observed **measurement** $y_t$:

$$
\begin{aligned}
\text{State equation:} \quad & \alpha_{t+1} = T \alpha_t + R \eta_t, \quad \eta_t \sim N(0, Q) \\
\text{Measurement equation:} \quad & y_t = Z \alpha_t + \varepsilon_t, \quad \varepsilon_t \sim N(0, H)
\end{aligned}
$$

where $\alpha_t$ is $m \times 1$, $y_t$ is $p \times 1$ (can be multivariate), $T$ is the transition matrix, $Z$ the measurement matrix, $R$ the state-noise loading, and $\eta_t, \varepsilon_t$ independent.

The **Kalman filter** recursively computes the optimal estimate of $\alpha_t$ given data through time $t$, and the likelihood for parameter estimation.

## 8.2 The Kalman Filter Recursion

Given prior $\alpha_t | Y_{t-1} \sim N(a_t, P_t)$:

1. **Prediction:**
$$
a_{t+1} = T a_t, \qquad P_{t+1} = T P_t T' + R Q R'.
$$

2. **Update (when $y_t$ observed):**
$$
v_t = y_t - Z a_t, \qquad F_t = Z P_t Z' + H,
$$
$$
K_t = T P_t Z' F_t^{-1}, \qquad
a_{t|t} = a_t + K_t v_t, \qquad P_{t|t} = P_t - K_t Z P_t.
$$

The log-likelihood accumulates $-\frac{1}{2}\sum_t (\ln|F_t| + v_t' F_t^{-1} v_t)$ for ML estimation.

### 8.2.1 Worked Example: Local Level Model

The simplest state-space model — local level (random walk plus noise):

$$
\begin{aligned}
\mu_{t+1} &= \mu_t + \eta_t, \quad \eta_t \sim N(0, \sigma_\eta^2) \\
y_t &= \mu_t + \varepsilon_t, \quad \varepsilon_t \sim N(0, \sigma_\varepsilon^2)
\end{aligned}
$$

Here $\alpha_t = \mu_t$, $T=1$, $Z=1$, $R=1$, $Q=\sigma_\eta^2$, $H=\sigma_\varepsilon^2$. The Kalman filter smooths noisy observations into an estimate of the underlying level. For stock prices observed with bid–ask bounce, this separates the efficient price (state) from microstructure noise (measurement).

### 8.2.2 Likelihood and Smoothing

ML estimates $(\sigma_\eta^2, \sigma_\varepsilon^2)$ by maximizing the Kalman likelihood. The **Kalman smoother** (backward pass) computes $\alpha_t | Y_T$ for all $t$ — used for parameter estimation and historical revision.

## 8.3 Canonical Models

### 8.3.1 Local Level (Random Walk + Noise)

$$
\mu_{t+1} = \mu_t + \eta_t, \qquad y_t = \mu_t + \varepsilon_t.
$$

Best for series with slowly-varying mean and noise — e.g., interest rates, exchange rates.

### 8.3.2 Local Linear Trend

$$
\begin{aligned}
\mu_{t+1} &= \mu_t + \beta_t + \eta_{1t} \\
\beta_{t+1} &= \beta_t + \eta_{2t} \\
y_t &= \mu_t + \varepsilon_t
\end{aligned}
$$

Level plus slope; $\beta_t$ is the time-varying trend. Equivalent to Holt's linear exponential smoothing (Chapter 2).

### 8.3.3 Basic Structural Model (BSM)

$$
\begin{aligned}
y_t &= \mu_t + \gamma_t + \varepsilon_t \\
\mu_{t+1} &= \mu_t + \beta_t + \eta_{1t} \\
\beta_{t+1} &= \beta_t + \eta_{2t} \\
\gamma_{t+1} &= -\sum_{j=1}^{s-1} \gamma_{t+1-j} + \eta_{3t}
\end{aligned}
$$

Level + slope + seasonal (period $s$). The seasonal component uses a sum-to-zero constraint over the seasonal cycle. BSM underlies STL decomposition and structural time-series forecasting.

### 8.3.4 Dynamic Regression

Regression coefficients vary over time:

$$
\begin{aligned}
\beta_{t+1} &= \beta_t + \eta_t \\
y_t &= x_t' \beta_t + \varepsilon_t
\end{aligned}
$$

Used for **time-varying beta** in asset pricing (CAPM beta drifting over time) and rolling regressions.

### 8.3.5 ARIMA as State-Space

Any ARIMA($p,d,q$) has a state-space representation (the **innovations form**): the state is the vector of forecasts/errors, $T$ is companion-like, and the Kalman filter recovers ARIMA forecasts. This unifies ARIMA and exponential smoothing — ETS models are state-space with specific $T, Z$.

## 8.4 Missing Data and Irregular Sampling

A key advantage of state-space models: **missing observations are handled naturally** — skip the update step for missing $y_t$, only predict. This is essential for:

- **Financial data:** halted trading, illiquid stocks with missing ticks, macro releases at different frequencies.
- **Mixed-frequency:** daily and monthly data — the state evolves daily, measurement only when observed (Chapter 15, nowcasting).
- **Nowcasting:** Kalman filter interpolates between releases.

## 8.5 Time-Varying Parameters

State-space models accommodate **time-varying parameters**: let regression coefficients $\beta_t$ be a random walk (as in dynamic regression). The Kalman filter then produces **rolling estimates** — e.g., time-varying market beta:

$$
\begin{aligned}
\beta_{t+1} &= \beta_t + \eta_t \\
r_{it} &= \alpha_i + \beta_{it} r_{mt} + \varepsilon_{it}
\end{aligned}
$$

The filtered $\beta_t$ traces how a stock's beta evolves — capturing changing market sensitivity without arbitrary window choices.

### Worked example: Time-varying beta

Stock vs. market returns; $\beta_t$ random walk with $\sigma_\eta = 0.02$. Kalman filter estimates $\beta_t$ daily: beta drifts from 0.8 to 1.2 during a crisis, back to 1.0 after — capturing regime change in market sensitivity.

## 8.6 Multivariate State-Space

For $n$ series, $y_t$ is $n \times 1$; the state can include common factors:

$$
\begin{aligned}
\alpha_{t+1} &= T \alpha_t + \eta_t \\
y_t &= Z \alpha_t + \varepsilon_t
\end{aligned}
$$

This nests **dynamic factor models** (Chapter 16): $\alpha_t$ is the factor vector, $Z$ the loadings. The Kalman filter estimates factors and loadings jointly — the basis for nowcasting (Chapter 15) and high-dimensional forecasting.

## 8.7 Financial Applications

- **Volatility:** stochastic volatility models are state-space (log-volatility is a state).
- **Nowcasting:** GDP nowcasting via mixed-frequency state-space (Chapter 15).
- **Pairs trading:** state-space cointegration — the spread is a stationary state.
- **Time-varying beta:** dynamic CAPM.
- **Missing data:** unbalanced panels, illiquid assets.
- **Structural decomposition:** trend-cycle-seasonal for macro series.

## 8.8 Advantages Over ARIMA

- **Missing data:** handled naturally.
- **Irregular sampling:** continuous-time extensions.
- **Time-varying parameters:** random-walk coefficients.
- **Multivariate:** factors, common trends.
- **Interpretability:** states have economic meaning (level, trend, seasonal).
- **Forecasting:** Kalman filter gives optimal forecasts and prediction intervals.

## 8.9 Summary

State-space models decompose series into latent states (level, trend, seasonal, factors) observed through noisy measurements. The Kalman filter recursively estimates states and provides the likelihood for ML. They handle missing data, time-varying parameters, and mixed frequencies — essential for nowcasting, stochastic volatility, and dynamic factor models. ARIMA and exponential smoothing are special cases.

## 8.8 The Kalman Filter: Detailed Recursion

For the linear Gaussian state-space model:

$$
\begin{aligned}
\alpha_{t+1} &= T \alpha_t + R \eta_t, \quad \eta_t \sim N(0, Q) \\
y_t &= Z \alpha_t + \varepsilon_t, \quad \varepsilon_t \sim N(0, H)
\end{aligned}
$$

The Kalman filter recursion:

1. **Prediction:** $a_{t+1} = T a_t$, $P_{t+1} = T P_t T' + RQR'$.
2. **Update:** $v_t = y_t - Za_t$, $F_t = ZP_tZ' + H$, $K_t = TP_tZ'F_t^{-1}$, $a_{t|t} = a_t + K_tv_t$, $P_{t|t} = P_t - K_tZP_t$.

The **Kalman gain** $K_t$ determines how much weight to give new observations vs. prior — high $K$ when observation noise $H$ is low or state uncertainty $P$ is high.

### Worked example: Local level model

$\mu_{t+1} = \mu_t + \eta_t$, $y_t = \mu_t + \varepsilon_t$. Kalman filter smooths noisy observations into level estimate. For stock prices with bid-ask bounce, separates efficient price (state) from microstructure noise (measurement).

## 8.9 Canonical Models: Detailed Specifications

### 8.9.1 Local Level (Random Walk + Noise)

$$
\mu_{t+1} = \mu_t + \eta_t, \quad y_t = \mu_t + \varepsilon_t.
$$

Best for series with slowly-varying mean and noise — interest rates, exchange rates.

### 8.9.2 Local Linear Trend

$$
\begin{aligned}
\mu_{t+1} &= \mu_t + \beta_t + \eta_{1t} \\
\beta_{t+1} &= \beta_t + \eta_{2t} \\
y_t &= \mu_t + \varepsilon_t
\end{aligned}
$$

Level plus slope; $\beta_t$ is time-varying trend. Equivalent to Holt's linear exponential smoothing.

### 8.9.3 Basic Structural Model (BSM)

$$
\begin{aligned}
y_t &= \mu_t + \gamma_t + \varepsilon_t \\
\mu_{t+1} &= \mu_t + \beta_t + \eta_{1t} \\
\beta_{t+1} &= \beta_t + \eta_{2t} \\
\gamma_{t+1} &= -\sum_{j=1}^{s-1} \gamma_{t+1-j} + \eta_{3t}
\end{aligned}
$$

Level + slope + seasonal. Underlies STL decomposition and structural time-series forecasting.

### 8.9.4 Dynamic Regression

$$
\begin{aligned}
\beta_{t+1} &= \beta_t + \eta_t \\
y_t &= x_t'\beta_t + \varepsilon_t
\end{aligned}
$$

Time-varying coefficients — used for time-varying beta in asset pricing and rolling regressions.

## 8.10 Stochastic Volatility Models

Log-volatility as a state:

$$
\begin{aligned}
\ln \sigma_t^2 &= \ln \sigma_{t-1}^2 + \eta_t, \quad \eta_t \sim N(0, \sigma_\eta^2) \\
r_t &= \sigma_t z_t, \quad z_t \sim N(0,1) \quad \text{or} \ t_\nu
\end{aligned}
$$

The Kalman filter doesn't apply directly (nonlinear observation) — use particle filter or approximation. Stochastic volatility captures volatility clustering without GARCH's deterministic variance.

### Worked example: SV vs GARCH

SV model: volatility is a latent state evolving stochastically — more flexible than GARCH's deterministic function of past returns. GARCH is computationally simpler; SV is more realistic for options pricing.

## 8.11 Missing Data and Irregular Sampling

State-space models handle missing data naturally — skip update step for missing $y_t$, only predict. Essential for:

- **Financial data:** halted trading, illiquid stocks, macro releases at different frequencies.
- **Mixed-frequency:** daily and monthly data — state evolves daily, measurement only when observed.
- **Nowcasting:** Kalman filter interpolates between releases (Chapter 15).

## 8.12 Time-Varying Parameters: Applications

- **Time-varying beta:** CAPM beta drifting over time — captures changing market sensitivity.
- **Rolling regressions:** Kalman filter provides optimal rolling estimates without arbitrary window.
- **Regime-dependent parameters:** combine with Markov-switching for regime-specific dynamics.

### Worked example: Time-varying beta

Stock vs. market returns; $\beta_t$ random walk with $\sigma_\eta = 0.02$. Kalman filter estimates $\beta_t$ daily: beta drifts from 0.8 to 1.2 during crisis, back to 1.0 after — capturing regime change in market sensitivity.

## 8.13 Summary (Extended)

State-space models decompose series into latent states (level, trend, seasonal, factors) observed through noisy measurements. The Kalman filter recursively estimates states and provides the likelihood for ML. They handle missing data, time-varying parameters, and mixed frequencies — essential for nowcasting, stochastic volatility, and dynamic factor models. ARIMA and exponential smoothing are special cases.

## References

- Harvey, A. C. (1989). *Forecasting, Structural Time Series Models and the Kalman Filter*. Cambridge University Press.
- Durbin, J., & Koopman, S. J. (2012). *Time Series Analysis by State Space Methods* (2nd ed.). Oxford University Press.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Harvey, A. C. (1990). *Forecasting, Structural Time Series Models and the Kalman Filter*. Cambridge.
- Hyndman, R. J., et al. (2008). Forecasting with exponential smoothing: the state space approach. *Springer*.
