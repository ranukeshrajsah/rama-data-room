---
title: "11. Nonlinear Volatility Models: GARCH Variants"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/11_Nonlinear_GARCH_Variants.md
document_type: document
last_reviewed: 2026-11-30
---
# 11. Nonlinear Volatility Models: GARCH Variants

## 11.1 The GARCH Family Overview

Generalized Autoregressive Conditional Heteroskedasticity (GARCH) models time-varying volatility as a function of past squared returns and past variances. The basic GARCH(1,1):

$$
\sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \beta \sigma_{t-1}^2, \qquad \varepsilon_t = \sigma_t z_t, \ z_t \sim N(0,1).
$$

- $\omega > 0$: baseline variance.
- $\alpha \ge 0$: ARCH effect — news impact (squared shocks raise future variance).
- $\beta \ge 0$: GARCH effect — volatility persistence.
- Stationarity: $\alpha + \beta < 1$; persistence $\alpha + \beta$ close to 1 for financial data.

The family extends to capture **asymmetry** (leverage effect — negative shocks raise volatility more than positive), **long memory** (FIGARCH, Chapter 10), **regime switching** (MS-GARCH, Chapter 9), and **distributional flexibility** (Student-t, GED innovations).

## 11.2 GJR-GARCH: Asymmetric Volatility

Glosten-Jagannathan-Runkle (1993) GARCH captures the **leverage effect**: negative returns increase future volatility more than positive returns of equal magnitude.

$$
\sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \gamma \varepsilon_{t-1}^2 \mathbb{1}_{\varepsilon_{t-1}<0} + \beta \sigma_{t-1}^2.
$$

- $\alpha$: effect of positive shocks.
- $\alpha + \gamma$: effect of negative shocks.
- $\gamma > 0$ indicates leverage effect (negative shocks have larger impact).

### Worked example: GJR-GARCH for stock returns

Estimate $\hat\alpha = 0.03$, $\hat\gamma = 0.08$, $\hat\beta = 0.90$. Positive shock effect: $0.03$; negative shock effect: $0.11$ — negative shocks raise variance ~3.7× more. Persistence: $\alpha + \beta + \gamma/2 = 0.03 + 0.90 + 0.04 = 0.97$ — high persistence. The leverage effect is strong in equities — consistent with the empirical fact that crashes increase volatility more than rallies.

## 11.3 EGARCH: Exponential GARCH

Nelson (1991) EGARCH models **log-variance**, ensuring positivity and capturing asymmetry via a different functional form:

$$
\ln \sigma_t^2 = \omega + \beta \ln \sigma_{t-1}^2 + \alpha |z_{t-1}| + \gamma z_{t-1}, \qquad z_t = \varepsilon_t/\sigma_t.
$$

- $\alpha |z_{t-1}|$: magnitude effect — large standardized shocks raise variance.
- $\gamma z_{t-1}$: asymmetry — $\gamma < 0$ means negative shocks (negative $z$) increase variance more.
- $\beta$: persistence of log-variance.

EGARCH advantages: variance always positive (log form), asymmetry built-in, no positivity constraints on parameters. Disadvantage: more complex likelihood, harder to interpret.

### Worked example: EGARCH vs GJR

For the same data, EGARCH $\hat\alpha = 0.10$, $\hat\gamma = -0.15$, $\hat\beta = 0.98$. A $-2\sigma$ shock: $\Delta\ln\sigma^2 = 0.10(2) + (-0.15)(-2) = 0.20 + 0.30 = 0.50$ → variance ×1.65. A $+2\sigma$ shock: $0.20 - 0.30 = -0.10$ → variance ×0.90. Clear asymmetry.

## 11.4 APARCH: Asymmetric Power ARCH

Ding, Granger & Engle (1993) APARCH generalizes GARCH with power $\delta$ and asymmetry:

$$
\sigma_t^\delta = \omega + \sum_{i=1}^p \alpha_i (|\varepsilon_{t-i}| - \gamma_i \varepsilon_{t-i})^\delta + \sum_{j=1}^q \beta_j \sigma_{t-j}^\delta.
$$

- $\delta$: power parameter — nests GARCH ($\delta=2$), standard deviation GARCH ($\delta=1$), and log-volatility ($\delta \to 0$).
- $\gamma_i \in [-1,1]$: asymmetry — $\gamma_i > 0$ means negative shocks have larger effect.
- $(|\varepsilon| - \gamma\varepsilon)$: for $\varepsilon > 0$, this is $(1-\gamma)\varepsilon$; for $\varepsilon < 0$, $(1+\gamma)|\varepsilon|$ — asymmetric response.

APARCH nests GARCH, GJR, and many others — very flexible but many parameters.

## 11.5 FIGARCH: Fractionally Integrated GARCH

Covered in Chapter 10: fractional differencing of the variance equation for long memory. $d \in (0,1)$ controls memory length; $d=0$ is GARCH, $d=1$ is IGARCH (integrated — infinite persistence).

## 11.6 Other Variants

- **IGARCH:** $\alpha + \beta = 1$ — unit root in variance; shocks have permanent effect. Some argue financial volatility is IGARCH.
- **HYGARCH:** hybrid IGARCH/GARCH — allows both stationary and integrated components.
- **QGARCH:** quadratic GARCH — variance depends on lagged variance nonlinearly.
- **CGARCH:** component GARCH — splits variance into permanent (trend) and transitory (cycle) components; useful for long-horizon forecasting.
- **GARCH-M:** variance enters the mean equation — risk premium varies with volatility.
- **GARCHX:** exogenous variables in variance equation — e.g., macro variables, VIX.

## 11.7 Model Selection and Diagnostics

- **Information criteria:** AIC/BIC for parameter count vs. fit.
- **Residual diagnostics:** Ljung-Box on squared residuals — should be white noise.
- **News impact curve:** plot $\sigma_t^2$ vs. $\varepsilon_{t-1}$ — shows asymmetry and magnitude.
- **Persistence:** $\alpha + \beta$ (GARCH), $\alpha + \beta + \gamma/2$ (GJR) — close to 1 indicates near-integrated volatility.
- **Forecast comparison:** MSE/QLIKE for volatility forecasts against realized volatility benchmarks.

## 11.8 Financial Applications

- **Risk management:** VaR/ES via GARCH-filtered volatility; regime-dependent for crisis.
- **Option pricing:** GARCH-based option models (e.g., Heston-Nandi) for implied volatility dynamics.
- **Portfolio optimization:** time-varying covariance via multivariate GARCH (Chapter 6 BEKK/DCC).
- **Pairs trading:** GARCH-filtered spread volatility for position sizing.
- **Execution:** volatility forecasts for optimal execution scheduling (Chapter 17 microstructure).

## 11.9 Limitations

- **Gaussian assumption:** returns have fat tails — use Student-t or GED innovations.
- **Symmetry:** basic GARCH misses leverage effect — use GJR/EGARCH/APARCH.
- **Long memory:** GARCH has exponential decay — use FIGARCH or HAR for hyperbolic.
- **Regime changes:** single-regime GARCH misses structural breaks — use MS-GARCH.
- **Estimation:** many parameters → overfitting; use parsimonious models.

## 11.10 Summary

GARCH models time-varying volatility; variants capture asymmetry (GJR, EGARCH, APARCH), long memory (FIGARCH), regime switching (MS-GARCH), and distributional flexibility (t-GARCH). Model selection via information criteria and residual diagnostics. Essential for risk management, option pricing, and portfolio optimization — the workhorse of financial econometrics.

## 11.11 GARCH Variants: A Comprehensive Taxonomy

### 11.11.1 By Asymmetry

- **GARCH:** symmetric — positive and negative shocks have same effect.
- **GJR-GARCH:** asymmetric — negative shocks (leverage) have larger effect.
- **EGARCH:** asymmetric — via sign of standardized residual.
- **APARCH:** asymmetric — via $(|\varepsilon| - \gamma\varepsilon)^\delta$.
- **QGARCH:** quadratic — variance depends on lagged variance nonlinearly.

### 11.11.2 By Memory

- **GARCH:** exponential decay — short memory.
- **FIGARCH:** fractional — hyperbolic decay, long memory.
- **FIEGARCH:** fractional log-variance — long memory + positivity.
- **HYGARCH:** hybrid — stationary + integrated components.
- **CGARCH:** component — permanent trend + transitory cycle.

### 11.11.3 By Regime

- **MS-GARCH:** Markov-switching — discrete regime changes.
- **TGARCH:** threshold — regime by volatility level.
- **SGARCH:** smooth transition — gradual regime changes.

### 11.11.4 By Distribution

- **Gaussian GARCH:** normal innovations.
- **t-GARCH:** Student-t innovations — fat tails.
- **GED-GARCH:** generalized error distribution.
- **Skewed-t GARCH:** skewness + fat tails.

## 11.12 Model Selection: A Practical Guide

### 11.12.1 Information Criteria

- **AIC:** $-2\ln L + 2k$ — tends to overfit.
- **BIC:** $-2\ln L + k\ln T$ — more parsimonious; preferred for GARCH.
- **HQIC:** Hannan-Quinn — between AIC and BIC.

### 11.12.2 Residual Diagnostics

- **Ljung-Box on squared residuals:** should be white noise — checks ARCH adequacy.
- **ARCH-LM test:** Engle's test for remaining ARCH effects.
- **Normality tests:** Jarque-Bera on standardized residuals — check distributional assumption.

### 11.12.3 News Impact Curve

Plot $\sigma_t^2$ vs. $\varepsilon_{t-1}$ — shows asymmetry and magnitude. For GJR, curve is steeper for negative shocks; for EGARCH, asymmetric around zero.

### Worked example: Model selection for stock returns

Compare GARCH(1,1), GJR-GARCH, EGARCH, APARCH on daily returns. BIC: GJR lowest (captures leverage); EGARCH close; APARCH overfits. Residual diagnostics: all pass Ljung-Box; GJR has best news impact curve shape. Select GJR-GARCH.

## 11.13 Financial Applications: Detailed Examples

### 11.13.1 Risk Management

VaR/ES via GARCH-filtered volatility:

$$
\text{VaR}_t = \mu_t + z_\alpha \sigma_t,
$$

where $\sigma_t$ is GARCH-filtered. For fat tails, use Student-t: $\text{VaR}_t = \mu_t + t_\nu^{-1}(\alpha) \sigma_t \sqrt{(\nu-2)/\nu}$.

### 11.13.2 Option Pricing

GARCH-based option models (Heston-Nandi 2000): option prices under GARCH dynamics — captures volatility clustering and leverage effect in option implied volatilities.

### 11.13.3 Portfolio Optimization

Time-varying covariance via multivariate GARCH (Chapter 6 BEKK/DCC) for minimum-variance portfolios — weights adjust to changing correlations.

### 11.13.4 Pairs Trading

GARCH-filtered spread volatility for position sizing — wider stops in high-vol regimes.

## 11.14 Limitations and Criticisms

- **Gaussian assumption:** returns have fat tails — always use t-GARCH or GED.
- **Symmetry:** basic GARCH misses leverage — use GJR/EGARCH/APARCH.
- **Long memory:** GARCH has exponential decay — use FIGARCH or HAR.
- **Regime changes:** single-regime GARCH misses breaks — use MS-GARCH.
- **Estimation:** many parameters → overfitting; use parsimonious models.
- **Interpretation:** GARCH is reduced-form — doesn't explain *why* volatility clusters.

## 11.15 Summary (Extended)

GARCH models time-varying volatility; variants capture asymmetry (GJR, EGARCH, APARCH), long memory (FIGARCH), regime switching (MS-GARCH), and distributional flexibility (t-GARCH). Model selection via information criteria and residual diagnostics. Essential for risk management, option pricing, and portfolio optimization — the workhorse of financial econometrics.

## References

- Engle, R. F. (1982). Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation. *Econometrica*, 50(4), 987–1007.
- Bollerslev, T. (1986). Generalized autoregressive conditional heteroskedasticity. *Journal of Econometrics*, 31(3), 307–327.
- Glosten, L. R., Jagannathan, R., & Runkle, D. E. (1993). On the relation between the expected value and the volatility of the nominal excess return on stocks. *Journal of Finance*, 48(5), 1779–1801.
- Nelson, D. B. (1991). Conditional heteroskedasticity in asset returns: a new approach. *Econometrica*, 59(2), 347–370.
- Ding, Z., Granger, C. W. J., & Engle, R. F. (1993). A long memory property of stock market returns and a new model. *Journal of Empirical Finance*, 1(1), 83–106.
- Baillie, R. T., Bollerslev, T., & Mikkelsen, H. O. (1996). FIGARCH. *Journal of Econometrics*, 74(1).
- Bollerslev, T. (1987). A conditional framework for testing excess returns. *Journal of Finance*, 42(2).
