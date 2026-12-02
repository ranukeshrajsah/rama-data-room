---
title: "10. Long Memory: ARFIMA and FIGARCH"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/10_Long_Memory_ARFIMA_FIGARCH.md
document_type: document
last_reviewed: 2026-11-30
---
# 10. Long Memory: ARFIMA and FIGARCH

## 10.1 The Long-Memory Phenomenon

Many financial series exhibit **long memory**: autocorrelations decay as a power law rather than exponentially. For returns, absolute returns, squared returns, and volatility proxies, the ACF shows slow hyperbolic decay $\rho_k \sim k^{-d}$ persisting for hundreds or thousands of lags — evidence that shocks have lasting effects.

Two sources of long memory in finance:

1. **Fractional integration** in the conditional mean (ARFIMA for returns).
2. **Fractional integration** in the conditional variance (FIGARCH for volatility).

## 10.2 Fractional Differencing

The fractional difference operator $(1-B)^d$ for non-integer $d \in (-0.5, 0.5)$ is defined by the binomial expansion:

$$
(1-B)^d = \sum_{j=0}^{\infty} \binom{d}{j} (-B)^j = 1 - dB + \frac{d(d-1)}{2}B^2 - \cdots
$$

For $d = 0$: no differencing (stationary ARMA). For $d = 1$: first difference (unit root). For $0 < d < 0.5$: stationary long memory — autocorrelations decay as $k^{d-1}$ (hyperbolic). For $0.5 < d < 1$: nonstationary long memory — still mean-reverting but with infinite variance of partial sums.

### 10.2.1 The ARFIMA(p,d,q) Model

$$
\phi(B)(1-B)^d y_t = c + \theta(B)\varepsilon_t,
$$

combining fractional differencing with ARMA short-run dynamics. ARFIMA(0,d,0) is **fractional noise** — the simplest long-memory process.

### 10.2.2 Autocorrelation of Fractional Noise

For ARFIMA(0,d,0) with $|d| < 0.5$:

$$
\rho_k = \frac{\Gamma(k+d)\Gamma(1-d)}{\Gamma(k+1-d)\Gamma(d)} \sim \frac{\Gamma(1-d)}{\Gamma(d)} k^{2d-1} \quad \text{as } k \to \infty.
$$

For $d = 0.3$: $\rho_k \sim k^{-0.4}$ — slow decay. For $d = 0$: exponential decay (ARMA). The parameter $d$ controls memory length.

### Worked example: Estimating d for volatility

Absolute returns $|r_t|$ for a stock: ACF shows $\hat\rho_k \approx 0.15$ at $k=1$, $0.10$ at $k=10$, $0.06$ at $k=100$, $0.04$ at $k=500$ — slow decay consistent with $d \approx 0.35$–$0.45$. GPH or local Whittle estimates $\hat d = 0.4$ — strong long memory in volatility. This is the basis for FIGARCH.

## 10.3 Estimation of the Memory Parameter

### 10.3.1 Geweke-Porter-Hudak (GPH) Estimator

Regress the log periodogram on log frequency near zero:

$$
\ln I(\lambda_j) = c - d \ln\left|2\sin(\lambda_j/2)\right| + u_j, \quad j = 1, \ldots, m,
$$

where $I(\lambda_j)$ is the periodogram at Fourier frequency $\lambda_j = 2\pi j/T$ and $m = T^{0.5}$ or similar. The slope estimates $-d$... actually $-d$ with sign convention — the coefficient on $\ln|2\sin(\lambda/2)|$ estimates $-d$ (negative for long memory). GPH is simple but biased by short-run dynamics.

### 10.3.2 Local Whittle (Semiparametric)

Lobato & Robinson (1998) maximize a local Whittle likelihood over $d$ using only low frequencies — more robust to short-run contamination. The estimator is consistent and asymptotically normal for $d \in (-0.5, 0.5)$.

### 10.3.3 Exact ML / CSS

For ARFIMA specifically, exact ML via state-space or approximate CSS. Computationally intensive but efficient for small samples.

## 10.4 FIGARCH: Fractionally Integrated GARCH

The FIGARCH model (Baillie, Bollerslev & Mikkelsen 1996) applies fractional differencing to the GARCH variance equation:

$$
\sigma_t^2 = \omega + [1 - \beta(B)]^{-1} [1 - (1 - \beta(B))^{-1} \alpha(B)] \varepsilon_{t-1}^2 \cdot \text{fractional adjustment},
$$

more precisely, FIGARCH($p,d,q$):

$$
(1-B)^d \sigma_t^2 = \omega + [1 - \beta(B)]^{-1} \alpha(B) \varepsilon_{t-1}^2,
$$

or equivalently the variance follows an ARFIMA with ARCH-type innovations. The key property: **hyperbolic decay** of volatility autocorrelations — capturing the long memory in volatility that standard GARCH misses.

### 10.4.1 Why FIGARCH Matters

Standard GARCH(1,1) has exponential ACF decay for volatility — too fast for financial data. FIGARCH with $d \approx 0.4$–$0.5$ matches the observed hyperbolic decay. Empirically, FIGARCH fits volatility better than GARCH but is harder to estimate and forecast.

### Worked example: FIGARCH vs GARCH

GARCH(1,1): $\alpha + \beta = 0.98$ → volatility half-life $\ln(0.5)/\ln(0.98) \approx 34$ periods. FIGARCH with $d = 0.4$: volatility autocorrelations decay as $k^{-0.6}$ — at lag 100, still ~10% of initial — much longer memory. For daily data, this means volatility shocks persist for months, not weeks.

## 10.5 Long Memory in Returns vs. Volatility

- **Returns:** long memory in the *mean* is weak or absent — returns are close to martingale difference (efficient markets). ARFIMA for returns typically finds $d \approx 0$ or small.
- **Volatility:** strong long memory — $|r_t|$, $r_t^2$, realized volatility all show $d \approx 0.3$–$0.5$. This is the robust empirical fact.
- **Volume:** trading volume shows long memory ($d \approx 0.4$) — related to order-flow persistence (Chapter 12 microstructure).
- **Interest rates:** some evidence of long memory in levels, though unit-root models often preferred.

## 10.6 Alternatives to FIGARCH

- **FIGARCH:** direct fractional differencing of variance.
- **FIEGARCH:** fractional integration of log-variance — ensures positivity.
- **APARCH with long memory:** asymmetric power ARCH with fractional terms.
- **HAR (Heterogeneous Autoregressive):** Corsi (2009) — models volatility as sum of daily, weekly, monthly components; captures long memory without fractional integration. Simpler and more robust — widely used in practice.
- **FIGARCH vs HAR:** HAR is preferred for forecasting; FIGARCH for theoretical long-memory modeling.

## 10.7 Financial Applications

- **Volatility forecasting:** FIGARCH/HAR for long-horizon volatility forecasts (risk management, option pricing).
- **Pairs trading:** long memory in spreads — ARFIMA for mean-reversion dynamics.
- **Volume modeling:** ARFIMA for volume forecasting (execution algorithms).
- **Risk management:** long-memory volatility for VaR over long horizons.

## 10.8 Limitations

- **Estimation difficulty:** $d$ is hard to estimate precisely; GPH/local Whittle have wide confidence intervals.
- **Model complexity:** FIGARCH has many parameters; convergence issues common.
- **Interpretation:** long memory may be spurious — generated by structural breaks, regime switching, or aggregation of short-memory processes (Diebold & Inoue 2001). A Markov-switching model can mimic long memory.
- **Forecasting:** long-memory models offer modest gains over GARCH/HAR for short horizons; gains grow for long horizons.

## 10.9 Summary

Long memory — hyperbolic decay of autocorrelations — is a robust feature of financial volatility, volume, and some return series. ARFIMA models fractional integration in the mean; FIGARCH in the variance. Estimation via GPH or local Whittle; HAR offers a simpler alternative for volatility. Long memory may reflect true fractional dynamics or be an approximation to regime switching and structural breaks.

## 10.10 Long Memory in Financial Data: Empirical Regularities

### 10.10.1 Where Long Memory Appears

- **Volatility:** $|r_t|$, $r_t^2$, realized volatility — $d \approx 0.3$–$0.5$.
- **Volume:** trading volume — $d \approx 0.4$.
- **Absolute returns:** $|r_t|$ — strong long memory.
- **Interest rates:** some evidence in levels.
- **Returns:** weak or absent — near martingale difference.

### 10.10.2 Where It Doesn't

- **Stock returns:** close to white noise — market efficiency.
- **Exchange rates:** near random walk — PPP deviations stationary.
- **Inflation:** mixed evidence — some long memory, some breaks.

### 10.10.3 Long Memory vs. Structural Breaks

A key critique (Diebold & Inoue 2001): apparent long memory may be spurious — generated by structural breaks, regime switching, or aggregation of short-memory processes. A Markov-switching model with rare regime changes mimics long memory. Testing for breaks before modeling long memory is essential.

## 10.11 FIGARCH: Detailed Specification

### 10.11.1 FIGARCH(1,d,1)

$$
(1-B)^d \sigma_t^2 = \omega + [1 - \beta(B)]^{-1} \alpha(B) \varepsilon_{t-1}^2,
$$

or more precisely:

$$
\sigma_t^2 = \omega + \beta \sigma_{t-1}^2 + \left[1 - (1-B)^d\right] \varepsilon_{t-1}^2 \cdot \text{fractional adjustment}.

$$

The exact form varies; the key is fractional differencing of the variance equation.

### 10.11.2 FIEGARCH

Fractional integration of **log-variance** — ensures positivity:

$$
(1-B)^d \ln \sigma_t^2 = \omega + \alpha |z_{t-1}| + \gamma z_{t-1} + \beta \ln \sigma_{t-1}^2.
$$

Combines long memory with asymmetry (EGARCH-style).

## 10.12 HAR: The Practical Alternative

The **Heterogeneous Autoregressive (HAR)** model (Corsi 2009) captures long memory without fractional integration:

$$
RV_t^{(d)} = \beta_0 + \beta_d RV_{t-1}^{(d)} + \beta_w RV_{t-1}^{(w)} + \beta_m RV_{t-1}^{(m)} + \varepsilon_t,
$$

where $RV^{(d)}, RV^{(w)}, RV^{(m)}$ are daily, weekly, monthly realized volatilities. The multi-scale structure mimics long memory — daily volatility depends on recent daily, weekly, and monthly averages.

### Worked example: HAR for volatility forecasting

Daily realized volatility for a stock. HAR(1) regression: $RV_t = 0.3 + 0.4 RV_{t-1} + 0.3 RV_{t-1}^{(5)} + 0.2 RV_{t-1}^{(22)} + \varepsilon_t$. The weekly and monthly components capture long memory — outperforms GARCH for daily volatility forecasting.

## 10.13 Estimation Challenges

- **$d$ estimation:** GPH/local Whittle have wide confidence intervals; exact ML better but computationally intensive.
- **Model complexity:** FIGARCH has many parameters; convergence issues common.
- **Forecasting:** long-memory models offer modest gains over GARCH/HAR for short horizons; gains grow for long horizons.
- **Interpretation:** long memory may be spurious — check for breaks and regime switching first.

## 10.14 Financial Applications

- **Volatility forecasting:** FIGARCH/HAR for long-horizon forecasts (risk management, options).
- **Pairs trading:** long memory in spreads — ARFIMA for mean-reversion dynamics.
- **Volume modeling:** ARFIMA for volume forecasting (execution algorithms).
- **Risk management:** long-memory volatility for VaR over long horizons.

## 10.15 Summary (Extended)

Long memory — hyperbolic decay of autocorrelations — is a robust feature of financial volatility, volume, and some return series. ARFIMA models fractional integration in the mean; FIGARCH in the variance. Estimation via GPH or local Whittle; HAR offers a simpler alternative. Long memory may reflect true fractional dynamics or be an approximation to regime switching and structural breaks.

## References

- Granger, C. W. J., & Joyeux, R. (1980). An introduction to long-memory time series models and fractional differencing. *Journal of Time Series Analysis*, 1(1), 15–29.
- Hosking, J. R. M. (1981). Fractional differencing. *Biometrika*, 68(1), 165–176.
- Baillie, R. T., Bollerslev, T., & Mikkelsen, H. O. (1996). Fractionally integrated generalized autoregressive conditional heteroskedasticity. *Journal of Econometrics*, 74(1), 3–30.
- Geweke, J., & Porter-Hudak, S. (1983). The estimation and application of long memory time series models. *Journal of Time Series Analysis*, 4(4), 221–238.
- Lobato, I. N., & Robinson, P. M. (1998). A minimum distance approach to the estimation of fractional cointegration. *Econometrica*, 66(4), 847–872.
- Corsi, F. (2009). A simple approximate long-memory model of realized volatility. *Journal of Financial Econometrics*, 7(2), 174–196.
- Diebold, F. X., & Inoue, A. (2001). Long memory and regime switching. *Journal of Econometrics*, 105(1), 131–159.
