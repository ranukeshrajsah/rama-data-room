---
title: "14 — GARCH Models, Volatility Forecasting, and Time-Series Risk"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/14_GARCH_Volatility_Forecasting.md
document_type: document
last_reviewed: 2026-11-30
---
# 14 — GARCH Models, Volatility Forecasting, and Time-Series Risk

## 14.1 Volatility Clustering and GARCH

Financial returns exhibit **volatility clustering**: periods of high
volatility are followed by periods of high volatility, and periods of
low volatility are followed by periods of low volatility. This
phenomenon, first documented by Mandelbrot (1963) and formalized by
Engle (1982, ARCH) and Bollerslev (1986, GARCH), is the foundation of
modern volatility modeling.

### 14.1.1 The GARCH(1,1) model

The standard GARCH(1,1) model for returns $r_t$:

$$r_t = \mu + \epsilon_t, \quad \epsilon_t = \sigma_t z_t, \quad
z_t \sim \text{iid}(0,1),$$

$$\sigma_t^2 = \omega + \alpha \epsilon_{t-1}^2 + \beta \sigma_{t-1}^2,$$

where $\omega > 0$, $\alpha \ge 0$, $\beta \ge 0$, and $\alpha + \beta < 1$
for stationarity. The parameters have intuitive interpretations:

- $\alpha$: the impact of recent shocks (news) on volatility.
- $\beta$: the persistence of volatility (how long shocks last).
- $\alpha + \beta$: the persistence of volatility; typical values are
  0.95–0.99 for daily financial data.

### 14.1.2 GARCH estimation

GARCH parameters are estimated by maximum likelihood. The likelihood
function assumes $z_t$ is normally distributed (Gaussian GARCH) or
Student-$t$ distributed (t-GARCH, which captures fat tails). The
estimation requires numerical optimization; standard software
(R's `rugarch`, Python's `arch`) implements this efficiently.

## 14.2 Volatility Forecasting

The primary use of GARCH is volatility forecasting. The $h$-step ahead
forecast is:

$$\mathbb{E}[\sigma_{t+h}^2 | \mathcal{F}_t] = \bar\sigma^2 +
(\alpha + \beta)^{h-1}(\sigma_{t+1}^2 - \bar\sigma^2),$$

where $\bar\sigma^2 = \omega/(1-\alpha-\beta)$ is the unconditional
variance. The forecast mean-reverts to the unconditional variance at
a rate determined by $\alpha + \beta$ — high persistence means slow
mean reversion.

### 14.2.1 GARCH vs. EWMA vs. historical

- **GARCH**: models volatility as a function of past shocks and past
  volatility; captures clustering and mean reversion.
- **EWMA** (RiskMetrics): $\sigma_t^2 = \lambda\sigma_{t-1}^2 +
  (1-\lambda)r_{t-1}^2$; a special case of GARCH with $\alpha = 1-\lambda$,
  $\beta = \lambda$, $\omega = 0$; simpler but less flexible.
- **Historical**: rolling-window standard deviation; simple but slow
  to react to regime changes.

GARCH is generally preferred because it balances responsiveness and
stability; EWMA is simpler and was the industry standard before GARCH.

## 14.3 GARCH Extensions

### 14.3.1 EGARCH

The Exponential GARCH (Nelson 1991) models log-variance:

$$\log\sigma_t^2 = \omega + \beta\log\sigma_{t-1}^2 +
\alpha(|z_{t-1}| - \mathbb{E}|z_{t-1}|) + \gamma z_{t-1}.$$

EGARCH captures asymmetry — negative shocks (bad news) increase
volatility more than positive shocks (good news) of the same magnitude.
This is the **leverage effect**: stocks fall more than they rise, and
volatility increases more after declines.

### 14.3.2 GJR-GARCH

The Glosten-Jagannathan-Runkle GARCH adds an asymmetry term:

$$\sigma_t^2 = \omega + \alpha\epsilon_{t-1}^2 + \gamma\epsilon_{t-1}^2
\mathbf{1}_{\epsilon_{t-1}<0} + \beta\sigma_{t-1}^2.$$

The indicator function captures the leverage effect: negative shocks
have a larger impact on volatility than positive shocks.

### 14.3.3 FIGARCH

Fractionally Integrated GARCH (Baillie, Bollerslev, Mikkelsen 1996)
allows for long memory in volatility — volatility shocks decay very
slowly, over months or years. This is appropriate for some financial
series where volatility is highly persistent.

### 14.3.4 Multivariate GARCH

Multivariate GARCH models (e.g., DCC-GARCH, BEKK) model the covariance
matrix of multiple assets, capturing time-varying correlations. The
DCC (Dynamic Conditional Correlation) model is the most popular:
it models correlations as a function of past correlations and past
standardized residuals.

## 14.4 GARCH in Risk Management

GARCH is the workhorse of market-risk modeling:

- **VaR/ES**: GARCH-filtered returns provide the time-varying volatility
  needed for accurate VaR/ES (see 01 and 09).
- **Stress testing**: GARCH forecasts provide the volatility scenarios
  for stress tests.
- **Portfolio optimization**: GARCH covariance forecasts improve
  portfolio weights (see 05).
- **Option pricing**: GARCH volatility forecasts inform option pricing
  and hedging.

## 14.5 References

- Engle, "Autoregressive conditional heteroscedasticity with estimates
  of the variance of United Kingdom inflation", *Econometrica* 50(4),
  1982.
- Bollerslev, "Generalized autoregressive conditional heteroskedasticity",
  *Journal of Econometrics* 31(3), 1986.
- Nelson, "Conditional heteroskedasticity in asset returns: a new
  approach", *Econometric Theory* 7(2), 1991.
- Baillie, Bollerslev, Mikkelsen, "Fractionally integrated generalized
  autoregressive conditional heteroskedasticity", *Journal of
  Econometrics* 74(1), 1996.
- Engle, "Dynamic conditional correlation", *Journal of Business &
  Economic Statistics* 20(3), 2002.
