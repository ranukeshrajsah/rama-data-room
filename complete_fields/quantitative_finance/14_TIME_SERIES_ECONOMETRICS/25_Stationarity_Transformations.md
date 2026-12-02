---
title: 25. Financial Ratios and Stationarity Transformations
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/25_Stationarity_Transformations.md
document_type: document
last_reviewed: 2026-11-30
---
# 25. Financial Ratios and Stationarity Transformations

## 25.1 When to Transform Financial Data

Raw financial series are rarely stationary — prices are I(1), returns are stationary but heteroskedastic, volumes are skewed. Transformations stabilize variance and induce stationarity.

### 25.1.1 Log Transformation

$$
y_t = \ln(x_t),
$$

stabilizes variance for positive series (prices, volumes). Log returns $r_t = \ln(P_t/P_{t-1})$ are approximately stationary — standard for financial modeling.

### 25.1.2 Differencing

$$
\Delta y_t = y_t - y_{t-1}, \quad \Delta^2 y_t = y_t - 2y_{t-1} + y_{t-2}.
$$

First difference removes unit root (I(1) → I(0)); second difference removes trend + unit root. Over-differencing induces MA structure — test carefully.

### 25.1.3 Box-Cox Transformation

$$
y_t^{(\lambda)} = \begin{cases} (x_t^\lambda - 1)/\lambda, & \lambda \neq 0 \\ \ln x_t, & \lambda = 0 \end{cases}
$$

Family of transformations — choose $\lambda$ to stabilize variance and normalize. $\lambda = 0$ log, $\lambda = 1$ no transform, $\lambda = 0.5$ square root.

## 25.2 Stationarity Testing After Transformation

Always test stationarity after transformation:

1. Transform (log, difference).
2. Test ADF/KPSS for unit root.
3. If still nonstationary, difference again or check for breaks.
4. If stationary, proceed to ARIMA/GARCH.

### Worked example: Stock price to returns

Price $P_t$ is I(1) — ADF fails to reject. Log price $\ln P_t$ also I(1). Returns $r_t = \ln P_t - \ln P_{t-1}$ stationary — ADF rejects. GARCH on $r_t$ captures volatility clustering.

## 25.3 Variance Stabilization

### 25.3.1 For Heteroskedastic Series

- **Log transform:** for multiplicative variance ($\text{Var} \propto \mu^2$).
- **Square root:** for count data or Poisson-like variance.
- **Box-Cox:** general family — estimate $\lambda$ by ML.

### 25.3.2 For Financial Volatility

GARCH models handle heteroskedasticity directly — no need to transform returns. For realized volatility, log transform stabilizes variance.

## 25.4 Ratio Analysis in Finance

Financial ratios transform raw data into comparable units:

- **Returns:** $r_t = (P_t - P_{t-1})/P_{t-1}$ — percentage change.
- **Log returns:** $r_t = \ln(P_t/P_{t-1})$ — continuously compounded.
- **Volatility:** $\sigma_t = \sqrt{\text{Var}(r_t)}$ — standard deviation of returns.
- **Sharpe ratio:** $(\mu - r_f)/\sigma$ — risk-adjusted return.
- **Beta:** $\text{Cov}(r_i, r_m)/\text{Var}(r_m)$ — systematic risk.

## 25.5 Practical Workflow

1. **Plot the series** — identify trend, seasonality, outliers.
2. **Choose transformation** — log for prices/volumes, difference for unit roots.
3. **Test stationarity** — ADF + KPSS.
4. **Check residuals** — Ljung-Box for autocorrelation, ARCH-LM for volatility.
5. **Model** — ARIMA for mean, GARCH for variance.

## 25.6 Common Mistakes

- **Over-differencing:** induces MA structure, loses information.
- **Under-differencing:** spurious regression, invalid inference.
- **Log of negative values:** undefined — use signed log or shift.
- **Ignoring breaks:** transformation doesn't fix structural breaks.

## 25.7 Summary

Transformations (log, difference, Box-Cox) stabilize variance and induce stationarity — prerequisite for valid time-series modeling. Log returns are standard for finance; differencing removes unit roots; GARCH handles heteroskedasticity directly. Always test stationarity after transformation; avoid over/under-differencing. Essential preprocessing for all financial econometrics.

## References

- Box, G. E. P., Jenkins, G. M., Reinsel, G. C., & Ljung, G. M. (2015). *Time Series Analysis*. Wiley.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Tsay, R. S. (2010). *Analysis of Financial Time Series*. Wiley.
