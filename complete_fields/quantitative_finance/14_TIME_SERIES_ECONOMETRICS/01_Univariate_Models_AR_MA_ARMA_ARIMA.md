---
title: "01. Univariate Time-Series Models: AR, MA, ARMA, and ARIMA"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/01_Univariate_Models_AR_MA_ARMA_ARIMA.md
document_type: document
last_reviewed: 2026-11-30
---
# 01. Univariate Time-Series Models: AR, MA, ARMA, and ARIMA

## 1.1 Overview

Univariate time-series models describe the dynamics of a single series $y_t$ — typically asset returns, prices, or volatility — as a function of its own past values and past shocks. They form the foundation of financial econometrics: every forecasting exercise, volatility model, and regime-switching extension builds on the ARMA/ARIMA framework. Canonical references: Box, Jenkins & Reinsel (2015); Hamilton (1994); Tsay (2010).

Throughout, $y_t$ denotes the series of interest (often log-returns or log-prices), $\varepsilon_t$ a white-noise innovation with $\mathbb{E}[\varepsilon_t]=0$, $\text{Var}(\varepsilon_t)=\sigma^2$, and $\varepsilon_t$ independent of $\mathcal{F}_{t-1}$ (the information set through $t-1$).

## 1.2 White Noise and Stationarity

A series $\{y_t\}$ is **covariance-stationary** (weakly stationary) if

$$
\mathbb{E}[y_t] = \mu,\quad \text{Var}(y_t) = \gamma_0,\quad \text{Cov}(y_t, y_{t-k}) = \gamma_k \ \ \forall\, k,
$$

with autocovariances $\gamma_k$ independent of $t$. White noise $\varepsilon_t$ is stationary with $\gamma_k = 0$ for $k \ge 1$. Stationarity is prerequisite for ARMA modeling: nonstationary series must be differenced (ARIMA) or modeled in levels with unit-root tests.

The autocorrelation function (ACF) $\rho_k = \gamma_k/\gamma_0$ and partial autocorrelation function (PACF) $\phi_{kk}$ are the diagnostic tools: ARMA models have characteristic ACF/PACF signatures used for order identification.

## 1.3 Autoregressive Models: AR(p)

An autoregressive model of order $p$ expresses $y_t$ as a linear function of its $p$ lags plus an innovation:

$$
y_t = c + \phi_1 y_{t-1} + \phi_2 y_{t-2} + \cdots + \phi_p y_{t-p} + \varepsilon_t.
$$

In backshift-operator notation, with $B y_t = y_{t-1}$:

$$
\phi(B) y_t = c + \varepsilon_t, \qquad \phi(B) = 1 - \phi_1 B - \cdots - \phi_p B^p.
$$

### 1.3.1 Stationarity Condition

The AR($p$) is stationary iff the roots of the characteristic equation $\phi(z) = 0$ lie **outside** the unit circle, equivalently all roots $|z_i| > 1$, or in terms of the polynomial $1 - \phi_1 z - \cdots - \phi_p z^p = 0$ having roots $|z_i| < 1$. For AR(1), stationarity requires $|\phi_1| < 1$; for AR(2), the conditions are $\phi_1 + \phi_2 < 1$, $\phi_2 - \phi_1 < 1$, $|\phi_2| < 1$.

### 1.3.2 Mean, Variance, and ACF

For AR(1) with $|\phi|<1$:

$$
\mu = \frac{c}{1-\phi}, \qquad \gamma_0 = \frac{\sigma^2}{1-\phi^2}, \qquad \gamma_k = \phi^k \gamma_0, \qquad \rho_k = \phi^k.
$$

The ACF decays geometrically; the PACF cuts off after lag $p$ — the signature used to identify AR order. For AR(2) with complex roots, the ACF exhibits damped sinusoidal decay.

### 1.3.3 Worked Example: Fitting an AR(1) to Returns

Suppose daily stock returns $r_t$ (in %) show sample ACF $\hat\rho_1 = 0.08$, $\hat\rho_2 = 0.02$, $\hat\rho_3 = -0.01$ — geometric decay suggesting AR(1). OLS regression of $r_t$ on $r_{t-1}$ gives $\hat\phi_1 = 0.075$, $\hat c = 0.002$. Stationarity check: $|0.075|<1$ ✓. Implied mean $\mu = 0.002/(1-0.075) = 0.00216\%$ per day; unconditional variance $\hat\gamma_0 = \hat\sigma^2/(1-0.075^2) \approx \hat\sigma^2 \times 1.0057$. The AR(1) captures weak return predictability — but note this is likely bid–ask bounce or nonsynchronous trading rather than genuine predictability (see Chapter on microstructure).

## 1.4 Moving-Average Models: MA(q)

A moving-average model of order $q$ expresses $y_t$ as a linear function of current and past innovations:

$$
y_t = \mu + \varepsilon_t + \theta_1 \varepsilon_{t-1} + \cdots + \theta_q \varepsilon_{t-q},
$$

or $y_t = \mu + \theta(B)\varepsilon_t$ with $\theta(B) = 1 + \theta_1 B + \cdots + \theta_q B^q$.

### 1.4.1 Invertibility

The MA($q$) is **invertible** iff the roots of $\theta(z)=0$ lie outside the unit circle — equivalently, $y_t$ can be written as an infinite AR. Invertibility ensures the MA representation is unique and forecasts are stable. For MA(1), invertibility requires $|\theta_1| < 1$.

### 1.4.2 ACF and PACF

For MA($q$), the ACF **cuts off** after lag $q$: $\rho_k = 0$ for $k > q$. Specifically for MA(1):

$$
\rho_1 = \frac{\theta_1}{1+\theta_1^2}, \qquad \rho_k = 0 \ (k\ge2), \qquad \gamma_0 = \sigma^2(1+\theta_1^2).
$$

The PACF decays gradually (tails off). This ACF cutoff is the diagnostic for MA order.

### 1.4.3 Worked Example: MA(1) for Bid–Ask Bounce

Roll's model implies transaction prices follow an MA(1)-like process: $p_t = m_t + s_t$ where $s_t$ is bid–ask bounce. Returns $r_t = \Delta m_t + \Delta s_t$ exhibit negative lag-1 autocorrelation $\rho_1 \approx -0.3$ for liquid stocks. An MA(1) fit gives $\hat\theta_1$ solving $\rho_1 = \theta_1/(1+\theta_1^2)$: for $\rho_1 = -0.3$, $\theta_1 \approx -0.39$ or $-2.56$; invertibility selects $\theta_1 = -0.39$. The MA(1) captures microstructure bounce — not genuine predictability.

## 1.5 ARMA(p,q): Combining AR and MA

The autoregressive moving-average model combines both:

$$
\phi(B) y_t = c + \theta(B) \varepsilon_t,
$$

$$
y_t = c + \sum_{i=1}^p \phi_i y_{t-i} + \varepsilon_t + \sum_{j=1}^q \theta_j \varepsilon_{t-j}.
$$

### 1.5.1 Stationarity and Invertibility

ARMA($p,q$) requires both stationarity (roots of $\phi(z)=0$ outside unit circle) and invertibility (roots of $\theta(z)=0$ outside unit circle). If either fails, the model is reparameterized or differenced.

### 1.5.2 ACF/PACF Signatures

- AR($p$): ACF tails off, PACF cuts off after $p$.
- MA($q$): ACF cuts off after $q$, PACF tails off.
- ARMA($p,q$): both ACF and PACF tail off; identification requires more than ACF/PACF (use AIC/BIC or extended Yule-Walker).

### 1.5.3 Worked Example: ARMA(1,1) for Returns

Many return series show weak AR and MA components. Fit ARMA(1,1): $y_t = c + \phi y_{t-1} + \varepsilon_t + \theta \varepsilon_{t-1}$. ACF shows $\rho_1$ elevated, $\rho_k$ small but nonzero — consistent with ARMA(1,1). Estimates $\hat\phi = 0.10$, $\hat\theta = -0.15$ suggest slight mean-reversion (negative $\theta$) partially offset by positive AR — net near-random-walk. The ARMA(1,1) is the workhorse for returns: it nests white noise ($\phi=\theta=0$), AR(1) ($\theta=0$), and MA(1) ($\phi=0$).

## 1.6 ARIMA(p,d,q): Modeling Nonstationarity

When $y_t$ is nonstationary (e.g., log-prices with unit root), difference it $d$ times:

$$
\phi(B)(1-B)^d y_t = c + \theta(B)\varepsilon_t,
$$

or ARIMA($p,d,q$). The differencing operator $(1-B)^d$ removes polynomial trends and unit roots.

### 1.6.1 The ARIMA Family

- **ARIMA(0,1,0):** random walk — $y_t = y_{t-1} + \varepsilon_t$.
- **ARIMA(1,1,0):** ARIMA with AR on differences — $\Delta y_t = \phi \Delta y_{t-1} + \varepsilon_t$; captures momentum/mean-reversion in returns.
- **ARIMA(0,1,1):** exponential smoothing / EWMA — $\Delta y_t = \varepsilon_t + \theta\varepsilon_{t-1}$; the basis of RiskMetrics volatility.
- **ARIMA(p,d,q):** general — ARMA on $d$-th differences.

### 1.6.2 Worked Example: ARIMA(0,1,1) for Prices

Log-prices $p_t$ are I(1). Fit ARIMA(0,1,1): $\Delta p_t = \varepsilon_t + \theta \varepsilon_{t-1}$. For $\theta = -0.1$, the model implies returns are slightly negatively autocorrelated (bid–ask bounce). The ARIMA(0,1,1) is equivalent to exponential smoothing of prices — the simplest forecast is a weighted average of recent prices. For daily equity prices, ARIMA(0,1,1) typically fits as well as more complex models — evidence of near-random-walk efficiency.

## 1.7 Estimation

### 1.7.1 Conditional Least Squares (CLS)

Minimize sum of squared one-step-ahead forecast errors:

$$
\hat\theta = \arg\min \sum_{t} \left(y_t - \hat y_{t|t-1}\right)^2.
$$

Simple, consistent, but ignores the exact likelihood for MA terms.

### 1.7.2 Maximum Likelihood (ML)

For ARMA, the exact likelihood uses the Kalman filter or innovations algorithm to compute $y_t | \mathcal{F}_{t-1}$ recursively. ML is asymptotically efficient and preferred for MA-heavy models.

### 1.7.3 Hannan-Rissanen / Two-Stage

For high-order ARMA: (1) fit long AR to get residuals; (2) regress $y_t$ on lagged $y$'s and lagged residuals to estimate ARMA coefficients. Fast and consistent for model selection.

## 1.8 Model Selection: AIC, BIC, and Diagnostics

- **AIC:** $-2\ln L + 2k$ — penalizes parameters lightly; tends to overfit.
- **BIC:** $-2\ln L + k\ln T$ — penalizes more heavily; consistent for true order.
- **Ljung-Box test:** checks residual autocorrelation; $Q = T(T+2)\sum_{k=1}^m \hat\rho_k^2/(T-k) \sim \chi^2_{m-p-q}$.

For financial returns, BIC typically selects low-order models (ARMA(1,1) or white noise) — consistent with market efficiency.

## 1.9 Financial Applications

- **Return forecasting:** ARIMA captures weak predictability; mostly confirms near-efficiency.
- **Volatility proxy:** ARIMA on squared returns or absolute returns captures volatility clustering (but GARCH, Chapter 11, is superior).
- **Cointegration foundation:** ARIMA models are the univariate building blocks; Engle-Granger cointegration tests whether two I(1) series share a common stochastic trend (Chapter 5).
- **Nowcasting:** univariate ARIMA is the benchmark against which multivariate/DFM methods are compared.

## 1.10 Summary

ARMA/ARIMA provide the linear Gaussian framework for univariate time series. AR captures persistence, MA captures shock decay, ARIMA handles nonstationarity via differencing. Financial returns are typically near-ARIMA(0,1,1) or white noise — evidence of weak predictability. Extensions (SARIMA for seasonality, ARIMAX for exogenous variables, GARCH for volatility) build on this foundation.

## 1.11 ARIMAX and Dynamic Regression

ARIMAX extends ARIMA with exogenous variables $x_t$:

$$
\phi(B)(1-B)^d y_t = c + \beta' x_t + \theta(B)\varepsilon_t.
$$

The exogenous variables can be contemporaneous, lagged, or leading. For financial applications:

- **Returns on macro factors:** $r_t = \alpha + \beta' F_t + \varepsilon_t$ where $F_t$ are Fama-French factors — but this is static regression, not time-series.
- **Volatility on VIX:** $\sigma_t^2 = \alpha + \beta \text{VIX}_t + \varepsilon_t$ — exogenous volatility predictor.
- **Returns on interest rates:** $r_t = \alpha + \beta r_{f,t} + \varepsilon_t$ — CAPM as time-series regression.

### 1.11.1 Dynamic Regression with Time-Varying Coefficients

When coefficients vary over time, use state-space (Chapter 8):

$$
\begin{aligned}
\beta_{t+1} &= \beta_t + \eta_t \\
y_t &= x_t'\beta_t + \varepsilon_t
\end{aligned}
$$

The Kalman filter estimates $\beta_t$ recursively — time-varying beta for CAPM, rolling regressions.

## 1.12 Model Diagnostics: Beyond AIC/BIC

### 1.12.1 Residual Diagnostics

- **Ljung-Box test:** checks residual autocorrelation; $Q = T(T+2)\sum_{k=1}^m \hat\rho_k^2/(T-k) \sim \chi^2_{m-p-q}$.
- **ARCH-LM test:** checks residual ARCH effects — if significant, need GARCH.
- **Normality tests:** Jarque-Bera, Shapiro-Wilk — financial residuals are fat-tailed.
- **CUSUM tests:** parameter stability over time — detect structural breaks.

### 1.12.2 Forecast Evaluation

- **RMSE/MAE:** point forecast accuracy.
- **Diebold-Mariano:** compare forecast accuracy across models.
- **MCS:** model confidence set for multiple comparisons.
- **Density forecasts:** log-score, CRPS for probabilistic forecasts.

## 1.13 The ARIMA Family Tree: A Map

```
ARIMA(p,d,q)
├── AR(1) — simple persistence
├── MA(1) — bid-ask bounce, EWMA
├── ARMA(1,1) — workhorse for returns
├── ARIMA(0,1,1) — random walk + MA — exponential smoothing
├── ARIMA(1,1,0) — ARIMA with AR on differences — momentum/mean-reversion
├── SARIMA — seasonal extension
├── ARIMAX — exogenous variables
└── ARFIMA — fractional differencing (Chapter 10)
```

For financial returns, the typical finding is ARIMA(0,1,1) or white noise — consistent with market efficiency. More complex models rarely outperform out-of-sample.

## 1.14 Summary (Extended)

ARMA/ARIMA provide the linear Gaussian framework for univariate time series. AR captures persistence, MA captures shock decay, ARIMA handles nonstationarity via differencing. Financial returns are typically near-ARIMA(0,1,1) or white noise — evidence of weak predictability. Extensions (SARIMA, ARIMAX, GARCH, state-space) build on this foundation.

## References

- Box, G. E. P., Jenkins, G. M., Reinsel, G. C., & Ljung, G. M. (2015). *Time Series Analysis: Forecasting and Control* (5th ed.). Wiley.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Tsay, R. S. (2010). *Analysis of Financial Time Series* (3rd ed.). Wiley.
- Brockwell, P. J., & Davis, R. A. (1991). *Time Series: Theory and Methods* (2nd ed.). Springer.
