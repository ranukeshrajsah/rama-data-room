---
title: "03. Stationarity, Unit Roots, and the Battery of Tests"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/03_Stationarity_Unit_Root_Tests.md
document_type: document
last_reviewed: 2026-11-30
---
# 03. Stationarity, Unit Roots, and the Battery of Tests

## 3.1 Why Stationarity Matters

Stationary series have constant mean, variance, and autocovariance structure over time — the foundation for ergodic theorems, consistent estimation, and valid inference. Nonstationary series (trends, unit roots, structural breaks) violate these properties: sample moments don't converge to population moments, regression coefficients are spurious (Granger & Newbold 1974), and standard $t$-statistics are invalid.

Financial series are notoriously nonstationary: log-prices are I(1) (integrated of order 1) with unit roots; returns are typically stationary but with time-varying volatility (GARCH effects); some series exhibit structural breaks in mean or variance.

## 3.2 The Unit-Root Framework

A series $y_t$ is **integrated of order $d$**, written $y_t \sim I(d)$, if $(1-B)^d y_t$ is stationary but $(1-B)^{d-1}y_t$ is not. For log-prices, $d=1$: first differences (returns) are stationary. The key question: is the persistence due to a **unit root** ($\rho = 1$) or **trend-stationarity** ($\rho < 1$ with deterministic trend)?

## 3.3 Dickey-Fuller Family of Tests

### 3.3.1 The Basic ADF Test

The Augmented Dickey-Fuller test regresses the differenced series on lagged levels and lagged differences:

$$
\Delta y_t = \alpha + \beta t + \rho y_{t-1} + \sum_{i=1}^{p} \gamma_i \Delta y_{t-i} + \varepsilon_t.

$$

The null hypothesis is $H_0: \rho = 0$ (unit root, nonstationary); alternative $H_1: \rho < 0$ (stationary). The test statistic is the $t$-statistic on $\hat\rho$, compared to Dickey-Fuller critical values (which are nonstandard — shifted left of the normal distribution because under the null the series is a random walk).

The augmentation terms $\Delta y_{t-i}$ handle serial correlation in $\varepsilon_t$ (making it a valid test under general error dynamics — the "augmented" part). Lag length $p$ is chosen by AIC/BIC or sequential testing.

### 3.3.2 Variants

- **DF (no constant):** $\Delta y_t = \rho y_{t-1} + \varepsilon_t$ — for zero-mean series.
- **ADF with constant:** includes $\alpha$ — for nonzero-mean stationary alternative.
- **ADF with trend:** includes $\beta t$ — for trend-stationary alternative.

### 3.3.3 Worked Example: Testing Stock Prices

Daily log-prices $p_t$ for 5 years. ADF regression: $\Delta p_t = \alpha + \rho p_{t-1} + \gamma_1 \Delta p_{t-1} + \varepsilon_t$. Estimate $\hat\rho = -0.02$, $t(\hat\rho) = -2.1$. DF critical values: 1% = -3.43, 5% = -2.86, 10% = -2.57. Since $-2.1 > -2.57$, fail to reject unit root at 10% — consistent with I(1) prices. Now test returns $r_t = \Delta p_t$: ADF on $r_t$ gives $\hat\rho = -0.15$, $t = -8.2$ → strongly reject unit root — returns are stationary. ✓ Consistent with efficient markets.

## 3.4 Phillips-Perron (PP) Test

The Phillips-Perron test uses the same regression as ADF but corrects the $t$-statistic for serial correlation and heteroskedasticity using a Newey-West HAC estimator, rather than augmenting with lagged differences. More robust to general error dynamics; similar power to ADF.

$$
Z_\rho = \frac{T\hat\rho}{\sqrt{\hat\omega^2/\hat\sigma^2}}, \qquad
Z_t = \frac{\hat\rho}{\text{SE}_{HAC}(\hat\rho)}
$$

where $\hat\omega^2$ is the long-run variance estimate. PP is preferred when the error process has complex dynamics.

## 3.5 KPSS Test: The Stationarity Null

The Kwiatkowski-Phillips-Schmidt-Shin test reverses the null: $H_0$: series is (trend-)stationary; $H_1$: unit root. Regression:

$$
y_t = \alpha + \beta t + u_t, \qquad u_t = u_{t-1} + \eta_t.
$$

The test statistic is the sum of squared deviations of partial sums of residuals from their mean:

$$
LM = \frac{1}{T^2}\sum_{t=1}^T \frac{S_t^2}{\hat\sigma^2}, \qquad S_t = \sum_{i=1}^t \hat u_i.
$$

Reject stationarity for large $LM$. **Using ADF and KPSS together** is best practice: if ADF rejects unit root AND KPSS fails to reject stationarity → stationary; if ADF fails to reject AND KPSS rejects → unit root; if both reject → structural break or fractionally integrated.

### Worked example: ADF + KPSS on returns

Returns $r_t$: ADF $t = -8.2$ (reject unit root); KPSS $LM = 0.15$ (below 0.46 critical value at 5%, fail to reject stationarity). Conclusion: returns are stationary. ✓

## 3.6 Elliott-Rothenberg-Stock (ERS) Test

The ERS test (1996) improves power for near-unit-root alternatives by using **detrended** data and a point-optimal test. The DF-GLS test first detrends $y_t$ using GLS with $\bar\rho = 1 + c/T$ (local-to-unity), then applies ADF to the detrended series. More powerful than ADF when the true $\rho$ is close to 1 — common in financial data.

## 3.7 Structural Breaks and the Zivot-Andrews Test

Standard unit-root tests assume no structural breaks — but breaks can make stationary series look nonstationary (spurious unit root). The **Zivot-Andrews (1992)** test allows a single endogenous break in the intercept, trend, or both:

$$
\Delta y_t = \alpha + \beta t + \gamma D_t + \rho y_{t-1} + \sum \delta_i \Delta y_{t-i} + \varepsilon_t,
$$

where $D_t = 1$ if $t > T_b$ (break date) and $T_b$ is chosen to minimize the ADF $t$-statistic. The null remains unit root; the test has correct size under a break.

### Worked example: Structural break in returns

A stock's returns show a mean shift after an earnings surprise. ADF without break fails to reject unit root (spurious); Zivot-Andrews finds break at the earnings date, rejects unit root — the series is stationary with a break, not a random walk.

## 3.8 Financial Implications

- **Prices vs. returns:** prices I(1), returns I(0) — the basis of cointegration (Chapter 5): two I(1) series may share a common stochastic trend, making their difference I(0).
- **Volatility:** returns stationary but squared returns have long memory (FIGARCH, Chapter 10).
- **Spurious regression:** regressing two independent I(1) series yields significant $t$-stats — must test for cointegration first.
- **Forecasting:** unit-root series need differencing; over-differencing induces MA structure and loses information.

## 3.9 Practical Guidance

1. Always plot the series and ACF — visual inspection reveals trends, breaks, seasonality.
2. Use ADF + KPSS together for robustness.
3. Use DF-GLS/ERS for near-unit-root alternatives.
4. Use Zivot-Andrews when a break is suspected.
5. Check residual diagnostics (Ljung-Box) after modeling.
6. For financial data, expect prices I(1), returns I(0) with GARCH volatility.

## 3.10 Summary

Stationarity underpins valid inference. The Dickey-Fuller family tests the unit-root null; KPSS reverses it; ERS improves power; Zivot-Andrews handles breaks. Financial prices are I(1), returns I(0) — the foundation for cointegration and VAR/VECM modeling. Chapter 4 covers structural breaks in detail; Chapter 5 covers cointegration.

## 3.10 Panel Unit-Root Tests

For multiple series (e.g., many stocks, countries), panel unit-root tests have more power than individual tests:

### 3.10.1 Im-Pesaran-Shin (IPS) Test

Runs ADF on each series individually, then averages the $t$-statistics:

$$
\bar t = \frac{1}{N}\sum_{i=1}^N t_i,
$$

with standard normal critical values under the null of unit root for all series. Allows heterogeneous coefficients across series.

### 3.10.2 Levin-Lin-Chu (LLC) Test

Pooled ADF regression with common coefficient:

$$
\Delta y_{it} = \alpha_i + \rho y_{i,t-1} + \sum_j \gamma_j \Delta y_{i,t-j} + \varepsilon_{it},
$$

Tests $H_0: \rho = 0$ for all $i$. More powerful than IPS under homogeneous alternative but assumes common $\rho$.

### 3.10.3 Hadri Test

Panel KPSS — tests stationarity null for all series. Complementary to IPS/LLC.

### Worked example: Panel unit root for interest rates

10-year yields for 20 countries, 1990–2023. IPS test: average ADF $t = -2.1$; critical value at 5% ≈ -1.97 → reject unit root for some series. LLC: pooled $t = -8.5$ → strongly reject. Conclusion: interest rates are stationary around common trends (cointegrated) — consistent with covered interest parity.

## 3.11 Fractional Integration: Between I(0) and I(1)

Standard unit-root tests assume integer integration order. **Fractional integration** allows $d \in (0,1)$ — between stationary and unit root:

- $d = 0$: stationary ARMA.
- $d = 0.5$: boundary — variance of partial sums grows like $T$.
- $d \in (0, 0.5)$: stationary long memory.
- $d \in (0.5, 1)$: nonstationary long memory — still mean-reverting but infinite variance.
- $d = 1$: unit root.

Tests for fractional integration: **GPH estimator**, **local Whittle**, **exact ML** — covered in Chapter 10.

Financial relevance: volatility and volume show fractional integration with $d \approx 0.3$–$0.5$ — explaining long memory without full unit root.

## 3.12 The Phillips-Perron Test: Detailed Mechanics

PP test uses the same regression as ADF but corrects the $t$-statistic for serial correlation and heteroskedasticity using Newey-West HAC:

$$
Z_t = \frac{\hat\rho}{\text{SE}_{HAC}(\hat\rho)},
$$

where $\text{SE}_{HAC}$ uses a Bartlett kernel with bandwidth $b \sim T^{1/3}$. PP is more robust to general error dynamics than ADF — preferred when the error process has complex autocorrelation.

### Worked example: ADF vs PP

For a series with strong residual autocorrelation, ADF with too few lags gives biased $t$-stat; PP corrects via HAC. If ADF $t = -2.8$ (borderline) and PP $t = -3.2$ (reject), PP is more reliable.

## 3.13 Practical Guidance: A Decision Tree

```
Is the series trending?
├── Yes → test with trend: ADF with trend, ERS, Zivot-Andrews
└── No → test without trend: ADF, PP, KPSS

Is there a suspected break?
├── Yes → Zivot-Andrews, Lee-Strazicich, Bai-Perron
└── No → standard ADF + KPSS

Is the series near-unit-root?
├── Yes → DF-GLS, ERS (more powerful)
└── No → standard ADF

Are there multiple series?
└── Yes → IPS, LLC, Hadri panel tests
```

Always plot first — visual inspection reveals trends, breaks, seasonality that tests may miss.

## 3.14 Summary (Extended)

Stationarity underpins valid inference. The Dickey-Fuller family tests the unit-root null; KPSS reverses it; ERS improves power; Zivot-Andrews handles breaks; panel tests (IPS, LLC) extend to multiple series. Financial prices are I(1), returns I(0) — the foundation for cointegration and VAR/VECM modeling.

## References

- Dickey, D. A., & Fuller, W. A. (1979). Distribution of the estimators for autoregressive time series with a unit root. *Journal of the American Statistical Association*, 74(366), 427–431.
- Phillips, P. C. B., & Perron, P. (1988). Testing for a unit root in time series regression. *Biometrika*, 75(2), 335–346.
- Kwiatkowski, D., Phillips, P. C. B., Schmidt, P., & Shin, Y. (1992). Testing the null hypothesis of stationarity against the alternative of a unit root. *Journal of Econometrics*, 54(1–3), 159–178.
- Elliott, G., Rothenberg, T. J., & Stock, J. H. (1996). Efficient tests for an autoregressive unit root. *Econometrica*, 64(4), 813–836.
- Zivot, E., & Andrews, D. W. K. (1992). Further evidence on the great crash, the oil-price shock, and the unit-root hypothesis. *Journal of Business & Economic Statistics*, 10(3), 251–270.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
