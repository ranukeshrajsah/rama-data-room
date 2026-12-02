---
title: 14. Bootstrap Methods for Time Series
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/14_Bootstrap_Time_Series.md
document_type: document
last_reviewed: 2026-11-30
---
# 14. Bootstrap Methods for Time Series

## 14.1 Why Bootstrap for Time Series?

Standard bootstrap (Efron 1979) resamples observations i.i.d. — invalid for time series where observations are dependent. **Time-series bootstrap** methods preserve serial dependence while generating resamples for inference: confidence intervals, hypothesis tests, forecast distributions, and bias correction.

Key applications in finance:

- **Unit-root tests:** ADF/KPSS critical values depend on nuisance parameters — bootstrap provides accurate critical values.
- **Cointegration tests:** Johansen/Engle-Granger critical values via bootstrap.
- **Forecast intervals:** generate bootstrap forecast distributions accounting for parameter uncertainty and residual dependence.
- **Model selection:** bootstrap tests for residual autocorrelation, ARCH effects.
- **VaR backtesting:** bootstrap confidence intervals for coverage.

## 14.2 The IID Bootstrap (Baseline)

Resample observations $y_1,\ldots,y_T$ with replacement; recompute statistic. Valid only for i.i.d. data — destroys time-series dependence. For dependent data, use block or sieve bootstrap.

## 14.3 Block Bootstrap

**Künsch (1989)** and **Lahiri (1992)** block bootstrap: divide series into blocks of length $b$, resample blocks with replacement, concatenate.

- **Non-overlapping blocks:** partition into $\lfloor T/b \rfloor$ blocks; resample.
- **Moving blocks (Künsch):** all overlapping blocks of length $b$; resample.
- **Circular blocks:** wrap around to preserve stationarity at boundaries.

The block length $b$ controls bias-variance: larger $b$ preserves more dependence but fewer distinct blocks; smaller $b$ more blocks but breaks dependence. Optimal $b \sim T^{1/3}$ for smooth functionals.

### Worked example: Bootstrap CI for mean return

Daily returns $r_t$, $T=1000$, serially correlated. IID bootstrap CI for mean: too narrow (ignores dependence). Block bootstrap with $b=20$ (month): resample 50 blocks of 20 days; compute mean each time; 95% CI from percentiles. Wider and more accurate CI accounting for volatility clustering.

### 14.3.1 Choice of Block Length

- **Fixed:** $b = T^{1/3}$ or based on ACF decay.
- **Data-driven:** Politis & White (2004) automatic block-length selection — minimizes MSE of bootstrap variance.
- **Adaptive:** vary $b$ for different statistics.

## 14.4 Sieve Bootstrap

**Bühlmann (1997)** sieve bootstrap: fit a long AR($p$) model (the "sieve") to the series, resample the residuals, and recursively generate bootstrap series:

$$
y_t^* = \hat\phi_1 y_{t-1}^* + \cdots + \hat\phi_p y_{t-p}^* + \varepsilon_t^*,
$$

where $\varepsilon_t^*$ are resampled centered residuals. The AR approximation captures dependence; residual resampling captures the innovation distribution (including fat tails). $p$ grows with $T$ (e.g., $p \sim T^{1/3}$).

### Worked example: Sieve bootstrap for ADF test

Test unit root in $y_t$. Under $H_0$ (unit root), fit AR(1) with $\hat\phi = 1$ imposed; sieve bootstrap generates series under the null; compute ADF statistic for each; the bootstrap distribution gives accurate critical values accounting for serial correlation and nonnormality — more accurate than asymptotic DF tables.

## 14.5 Wild Bootstrap

**Wild bootstrap** (Wu 1986; Gonçalves & Kilian 2004) multiplies residuals by random weights (e.g., Rademacher $\pm 1$) rather than resampling — preserves heteroskedasticity and is robust to conditional variance changes. Useful for GARCH models where volatility clustering is the object of interest.

$$
y_t^* = \hat y_t + w_t \hat\varepsilon_t, \quad w_t \sim \text{Rademacher}.
$$

## 14.6 Bootstrap for GARCH and Volatility

Standard bootstrap fails for GARCH because resampling returns destroys volatility clustering. **GARCH bootstrap** (Ferreira & Taylor 2011):

1. Fit GARCH($p,q$); get standardized residuals $\hat z_t = \hat\varepsilon_t/\hat\sigma_t$.
2. Resample $\hat z_t$ (they should be i.i.d. if model correct).
3. Recursively generate $\varepsilon_t^* = \hat\sigma_t^* \hat z_t^*$ with $\hat\sigma_t^{*2} = \hat\omega + \sum \hat\alpha_i \varepsilon_{t-i}^{*2} + \sum \hat\beta_j \hat\sigma_{t-j}^{*2}$.

Preserves both the GARCH dynamics and the empirical innovation distribution (fat tails). Used for VaR backtesting and volatility forecast intervals.

### Worked example: Bootstrap VaR

Fit GARCH(1,1) to returns; bootstrap 10,000 paths of future returns; compute 1% VaR as 1st percentile of simulated P&L — accounts for parameter uncertainty and fat tails better than Gaussian VaR.

## 14.7 Bootstrap for Cointegration

Johansen/Engle-Granger critical values assume Gaussian errors and specific deterministic terms. **Bootstrap cointegration tests** (Li & Maddala 1997; MacKinnon 2010):

1. Estimate VECM/EG under null (no cointegration); get residuals.
2. Resample residuals (sieve or block); generate bootstrap series under null.
3. Compute test statistic for each bootstrap sample; empirical critical values.

More accurate size and power than asymptotic tables, especially for small samples and nonnormal errors.

## 14.8 Practical Considerations

- **Replications:** $B = 1000$–$10,000$ typical; more for tail probabilities.
- **Block length:** critical — too short breaks dependence, too long few effective blocks.
- **Stationarity:** bootstrap assumes stationarity (or handles unit roots via specific methods like recursive bootstrap).
- **Bias:** bootstrap estimates have their own bias; bootstrap bias correction possible.
- **Computation:** parallelizable; GPU/cluster for large $B$.

## 14.9 Summary

Time-series bootstrap preserves serial dependence via blocking (Künsch/Lahiri), sieve AR approximation (Bühlmann), or wild residual weighting. Essential for unit-root and cointegration tests (accurate critical values), forecast intervals, GARCH simulation, and VaR. The block length and method choice are critical for validity.

## 14.10 Bootstrap for Unit-Root and Cointegration Tests: Detailed

### 14.10.1 ADF Bootstrap

Under $H_0$ (unit root), fit AR(1) with $\hat\phi = 1$ imposed; sieve bootstrap generates series under the null; compute ADF statistic for each; bootstrap distribution gives accurate critical values accounting for serial correlation and nonnormality — more accurate than asymptotic DF tables, especially for small samples.

### 14.10.2 Johansen Bootstrap

Estimate VECM under null (no cointegration); resample residuals; generate bootstrap series; compute trace/max-eigenvalue statistics; empirical critical values. More accurate size/power than asymptotic tables for small samples and nonnormal errors (Li & Maddala 1997; MacKinnon 2010).

### 14.10.3 Engle-Granger Bootstrap

Similar — resample under null of no cointegration; bootstrap EG-ADF critical values.

## 14.11 Bootstrap for GARCH: Detailed

### 14.11.1 GARCH Bootstrap Steps

1. Fit GARCH($p,q$); get standardized residuals $\hat z_t = \hat\varepsilon_t/\hat\sigma_t$.
2. Resample $\hat z_t$ (should be i.i.d. if model correct — preserves fat tails).
3. Recursively generate $\varepsilon_t^* = \hat\sigma_t^* \hat z_t^*$ with $\hat\sigma_t^{*2} = \hat\omega + \sum \hat\alpha_i \varepsilon_{t-i}^{*2} + \sum \hat\beta_j \hat\sigma_{t-j}^{*2}$.

Preserves both GARCH dynamics and empirical innovation distribution. Used for VaR backtesting and volatility forecast intervals.

### 14.11.2 Wild Bootstrap for GARCH

Gonçalves & Kilian (2004): multiply residuals by Rademacher weights instead of resampling — robust to conditional heteroskedasticity of unknown form. Alternative when residual resampling is problematic.

## 14.12 Bootstrap for Forecast Intervals

Generate bootstrap forecast distributions:

1. Fit model; get residuals.
2. Resample residuals (block/sieve for dependence).
3. Recursively forecast with resampled residuals.
4. Forecast distribution = empirical distribution of bootstrap forecasts.

Accounts for parameter uncertainty and residual dependence — better than analytical intervals assuming Gaussian errors.

## 14.13 Practical Considerations

- **Replications:** $B = 1000$–$10,000$ typical; more for tail probabilities.
- **Block length:** critical — too short breaks dependence, too long few effective blocks. Use Politis-White automatic selection.
- **Stationarity:** bootstrap assumes stationarity (or handles unit roots via recursive bootstrap).
- **Bias:** bootstrap estimates have own bias; bootstrap bias correction possible.
- **Computation:** parallelizable; GPU/cluster for large $B$.

## 14.14 Summary (Extended)

Time-series bootstrap preserves serial dependence via blocking (Künsch/Lahiri), sieve AR approximation (Bühlmann), or wild residual weighting. Essential for unit-root and cointegration tests (accurate critical values), forecast intervals, GARCH simulation, and VaR. The block length and method choice are critical for validity.

## References

- Efron, B. (1979). Bootstrap methods: another look at the jackknife. *Annals of Statistics*, 7(1), 1–26.
- Künsch, H. R. (1989). The jackknife and the bootstrap for general stationary observations. *Annals of Statistics*, 17(3), 1217–1241.
- Lahiri, S. N. (1999). Theoretical comparisons of block bootstrap methods. *Annals of Statistics*, 27(1), 386–404.
- Bühlmann, P. (1997). Sieve bootstrap for time series. *Bernoulli*, 3(2), 123–148.
- Gonçalves, S., & Kilian, L. (2004). Bootstrapping autoregressions with conditional heteroskedasticity of unknown form. *Journal of Econometrics*, 123(1), 89–120.
- Politis, D. N., & White, H. (2004). Automatic block-length selection for the dependent bootstrap. *Econometric Reviews*, 23(1), 53–70.
- Li, W. K., & Maddala, G. S. (1997). Bootstrap methods in econometrics. In *Handbook of Statistics*.
- MacKinnon, J. G. (2010). Critical values for cointegration tests. *Queen's Economics Department Working Paper*.
