---
title: 04. Structural Breaks in Financial Time Series
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/04_Structural_Breaks.md
document_type: document
last_reviewed: 2026-11-30
---
# 04. Structural Breaks in Financial Time Series

## 4.1 What Are Structural Breaks?

A **structural break** is a discrete change in the parameters of a time-series process at an unknown date. In finance, breaks arise from:

- **Regime changes:** monetary policy shifts, crises, market microstructure changes (decimalization 2001, Reg NMS 2005, flash crash 2010).
- **Corporate events:** earnings surprises, M&A, index reconstitution.
- **Macro shocks:** oil shocks, rate hikes, geopolitical events.
- **Volatility regime shifts:** from calm to crisis (2008, 2020 COVID).

Breaks invalidate stationarity assumptions: a series that is stationary within regimes but has different means/variances across regimes is **piecewise stationary** but globally nonstationary. Ignoring breaks biases unit-root tests toward finding spurious unit roots and biases parameter estimates.


## 4.2 Single-Break Models

### 4.2.1 The Chow Test (Known Break Date)

For a known break date $T_b$, the Chow test splits the sample and tests parameter equality:

$$
y_t = \alpha_1 + \beta_1 x_t + \varepsilon_t \ (t \le T_b), \qquad
y_t = \alpha_2 + \beta_2 x_t + \varepsilon_t \ (t > T_b).
$$

The test statistic is an $F$-test comparing restricted (pooled) vs. unrestricted (separate) regressions:

$$
F = \frac{(RSS_{pooled} - RSS_1 - RSS_2)/k}{(RSS_1 + RSS_2)/(T - 2k)} \sim F_{k, T-2k}
$$

for $k$ parameters. Reject equality if $F$ exceeds critical value. Chow requires known $T_b$ — rare in practice.

### 4.2.2 Quandt-Andrews SupF Test (Unknown Break Date)

For unknown break date, compute the Chow $F$ at every candidate date $T_b \in [\tau_0 T, (1-\tau_0)T]$ (typically $\tau_0 = 0.15$) and take the maximum:

$$
\text{Sup}F = \max_{T_b} F(T_b).
$$

The sup-$F$ statistic has nonstandard critical values (Andrews 1993) because the break date is estimated. Significant Sup$F$ indicates a break somewhere in the sample.

### Worked example: Detecting a break in volatility

Daily returns for a stock over 2008–2012. Fit GARCH(1,1) on full sample; residuals show volatility clustering concentrated in 2008. Sup-$F$ test on rolling 250-day windows identifies October 2008 as break date — the Lehman collapse. Pre-break $\alpha + \beta \approx 0.95$; post-break $\approx 0.99$ — volatility became more persistent.

## 4.3 Multiple Structural Breaks: Bai-Perron

The Bai-Perron (1998, 2003) framework tests for and estimates **multiple** breaks using dynamic programming:

$$
y_t = x_t'\beta_j + \varepsilon_t \quad \text{for } t \in (T_{j-1}, T_j], \ j = 1, \ldots, m+1,
$$

with $m$ breaks at dates $T_1 < \cdots < T_m$. The algorithm:

1. For each candidate partition, compute total SSR.
2. Use dynamic programming to find the partition minimizing SSR for each $m$.
3. Use information criteria (BIC) or sequential $F$-tests to select $m$.

Bai-Perron allows breaks in mean, variance, trend, and regression coefficients — and provides confidence intervals for break dates.

### Worked example: Multiple breaks in interest rates

10-year Treasury yields 1985–2023. Bai-Perron identifies breaks at: 1994 (Fed tightening), 2000 (dot-com), 2008 (GFC), 2020 (COVID), 2022 (inflation surge) — 5 breaks in mean level. Each regime has different persistence and volatility.

## 4.4 Breaks and Unit-Root Tests

Structural breaks interact with unit-root tests:

- **Spurious unit roots:** a stationary series with a level break can fail ADF/KPSS, appearing nonstationary.
- **Zivot-Andrews (1992):** allows one break in intercept/trend — covered in Chapter 3.
- **Lee-Strazicich:** allows breaks under both null and alternative.
- **Carrion-i-Silvestre et al.:** multiple breaks.

Best practice: test for breaks first (Sup-$F$, Bai-Perron), then test unit roots allowing for breaks.

## 4.5 Breaks in Volatility: Markov-Switching vs. Deterministic

Two approaches to volatility regime changes:

- **Deterministic breaks:** known/estimated break dates with different GARCH parameters per regime.
- **Markov-switching (Hamilton):** latent regime variable $s_t \in \{1,2\}$ evolving as a Markov chain; parameters switch stochastically — Chapter 9 develops this.

For the 2008 crisis, a Markov-switching GARCH captures the transition into and out of high-volatility regime without pre-specifying dates; deterministic breaks are better for known events (policy changes).

## 4.6 Breaks in Cointegration

Cointegrating relationships can break: e.g., a pairs-trading spread that was stationary becomes nonstationary after a structural change. Tests for breaks in cointegration (Gregory-Hansen 1996) allow the cointegrating vector and adjustment coefficients to shift at a break.

## 4.7 Practical Workflow

1. **Visual inspection:** plot series, rolling mean/variance — breaks often visible.
2. **Sup-$F$ / Bai-Perron:** test for breaks; estimate dates.
3. **Zivot-Andrews / Lee-Strazicich:** unit-root tests allowing breaks.
4. **Model per regime:** fit separate models to each regime if breaks are significant.
5. **Sensitivity:** check if conclusions (cointegration, causality) are robust to break specification.

## 4.8 Summary

Structural breaks are discrete parameter changes that invalidate global stationarity. Single-break tests (Chow, Sup-$F$, Zivot-Andrews) and multiple-break methods (Bai-Perron) detect and estimate them. Breaks cause spurious unit roots, bias cointegration tests, and require regime-specific modeling. Chapters 3 (unit roots) and 9 (Markov-switching) provide complementary tools.

## 4.9 Breaks in Volatility: GARCH vs. Regime Switching

Two approaches to volatility regime changes:

### 4.9.1 Deterministic Breaks

Known/estimated break dates with different GARCH parameters per regime:

$$
\sigma_t^2 = \begin{cases} \omega_1 + \alpha_1 \varepsilon_{t-1}^2 + \beta_1 \sigma_{t-1}^2, & t \le T_b \\ \omega_2 + \alpha_2 \varepsilon_{t-1}^2 + \beta_2 \sigma_{t-1}^2, & t > T_b \end{cases}
$$

Estimate break date via Sup-$F$ or Bai-Perron; fit separate GARCH per regime. Works for known events (policy changes, crises).

### 4.9.2 Markov-Switching GARCH

Latent regime variable $s_t \in \{1,2\}$ evolving as Markov chain; parameters switch stochastically (Chapter 9). Better for unknown/gradual transitions; more complex estimation.

### Worked example: 2008 Crisis

Daily returns 2006–2010. Sup-$F$ identifies October 2008 as break. Pre-break $\alpha+\beta = 0.95$; post-break $0.99$ — volatility became more persistent. Markov-switching GARCH would estimate similar but with probabilistic transition — crisis regime probability spikes in Sept-Oct 2008.

## 4.10 Breaks in Cointegration

Cointegrating relationships can break: a pairs-trading spread that was stationary becomes nonstationary after structural change. Tests for breaks in cointegration:

- **Gregory-Hansen (1996):** allows cointegrating vector and adjustment coefficients to shift at a break — tests cointegration with regime shifts.
- **Hansen (1992):** tests parameter constancy in cointegrating regressions.
- **Vogelsang (1999):** sup-$F$ tests for breaks in cointegrating relationships.

### Worked example: Pairs trading break

Two stocks cointegrated 2015–2019; merger announcement 2020 breaks the relationship — spread becomes nonstationary. Gregory-Hansen test detects the break; post-break, pairs trade fails — the "cointegration" was spurious or regime-dependent.

## 4.11 Breaks and Forecasting

Structural breaks degrade forecast accuracy:

- **Pre-break parameters** applied post-break → biased forecasts.
- **Post-break parameters** applied pre-break → look-ahead bias.
- **Real-time break detection:** CUSUM tests, sequential monitoring — detect breaks as they happen.
- **Robust forecasting:** use rolling windows, regime-switching models, or break-robust estimators.

### Worked example: Interest rate forecasting

Fed policy shift 2022 → interest rates trend up. ARIMA fitted on 2010–2021 data underpredicts 2022 rates. Rolling-window ARIMA adapts faster; Markov-switching captures regime change.

## 4.12 Practical Workflow: A Checklist

1. **Visual inspection:** plot series, rolling mean/variance — breaks often visible.
2. **Sup-$F$ / Bai-Perron:** test for breaks; estimate dates.
3. **Zivot-Andrews / Lee-Strazicich:** unit-root tests allowing breaks.
4. **Model per regime:** fit separate models if breaks significant.
5. **Sensitivity:** check if conclusions (cointegration, causality) robust to break specification.
6. **Real-time monitoring:** CUSUM for ongoing break detection.

## 4.13 Summary (Extended)

Structural breaks are discrete parameter changes that invalidate global stationarity. Single-break tests (Chow, Sup-$F$, Zivot-Andrews) and multiple-break methods (Bai-Perron) detect and estimate them. Breaks cause spurious unit roots, bias cointegration tests, and require regime-specific modeling. Chapters 3 (unit roots) and 9 (Markov-switching) provide complementary tools.

## References

- Bai, J., & Perron, P. (1998). Estimating and testing linear models with multiple structural changes. *Econometrica*, 66(1), 47–78.
- Bai, J., & Perron, P. (2003). Computation and analysis of multiple structural change models. *Journal of Applied Econometrics*, 18(1), 1–22.
- Andrews, D. W. K. (1993). Tests for parameter instability and structural change with unknown change point. *Econometrica*, 61(4), 821–856.
- Zivot, E., & Andrews, D. W. K. (1992). Further evidence on the great crash. *JBES*, 10(3).
- Gregory, A. W., & Hansen, B. E. (1996). Residual-based tests for cointegration in models with regime shifts. *Journal of Econometrics*, 70(1), 99–126.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
