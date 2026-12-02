---
title: "09 — Bootstrap and Resampling Theory"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/09_BOOTSTRAP_RESAMPLING.md
document_type: document
last_reviewed: 2026-11-30
---
# 09 — Bootstrap and Resampling Theory

## 9.1 The resampling principle

The bootstrap, introduced by Efron (1979), estimates the sampling distribution of a statistic by **resampling from the observed data** — treating the empirical distribution as a stand-in for the true distribution. If $\hat\theta = T(X_1,\dots,X_n)$ is a statistic, its bootstrap distribution is approximated by

$$
\hat F_{\hat\theta}(t) \approx P^*\bigl(T(X_1^*,\dots,X_n^*) \le t\bigr),
$$

where $X_i^*$ are drawn with replacement from the observed sample and $P^*$ denotes probability under the empirical distribution. Confidence intervals, standard errors, and bias estimates all derive from this resampled distribution.

## 9.2 Why it works: the plug-in principle

The bootstrap's theoretical foundation is the **plug-in principle**: the empirical distribution $\hat F_n$ converges to the true $F$, and smooth functionals of $\hat F_n$ converge to the corresponding functionals of $F$. For the sample mean, $\mathbb{E}^*[\bar X^*] = \bar X$ and $\mathrm{Var}^*(\bar X^*) = s^2/n$ — the bootstrap correctly recovers the sampling variance without distributional assumptions. For nonlinear statistics (medians, ratios, quantiles, M-estimators), the bootstrap captures the sampling distribution's shape, skewness, and bias that asymptotic formulas miss — particularly valuable for heavy-tailed financial returns where CLT approximations are poor.

### 9.2.1 Consistency conditions

Bootstrap consistency requires the statistic to be sufficiently smooth (Hadamard differentiable) as a functional of the distribution. This holds for means, quantiles, M-estimators, L-estimators, and U-statistics under mild conditions. It fails or requires modification for: non-smooth functionals (e.g., the maximum, extreme order statistics), statistics depending on estimated nuisance parameters incorrectly, and dependent data (handled by block bootstrap, §9.5).

## 9.3 Bootstrap confidence intervals

### 9.3.1 Percentile interval

The simplest: take the $\alpha/2$ and $1-\alpha/2$ quantiles of the bootstrap distribution of $\hat\theta^*$:

$$
\mathrm{CI}_{1-\alpha} = \bigl[\hat\theta^*_{(\alpha/2)},\; \hat\theta^*_{(1-\alpha/2)}\bigr].
$$

Fast but only first-order accurate — it assumes the bootstrap distribution is symmetric and centered correctly, which fails for skewed statistics.

### 9.3.2 Basic (reverse percentile) interval

$$
\mathrm{CI}_{1-\alpha} = \bigl[2\hat\theta - \hat\theta^*_{(1-\alpha/2)},\; 2\hat\theta - \hat\theta^*_{(\alpha/2)}\bigr].
$$

Corrects for bias by reflecting the bootstrap distribution around the point estimate.

### 9.3.3 Studentized (bootstrap-t) interval

Studentize the statistic: compute $T^* = (\hat\theta^* - \hat\theta)/\widehat{\mathrm{se}}^*$ for each bootstrap replicate, where $\widehat{\mathrm{se}}^*$ is the bootstrap standard error within the replicate (requires a nested bootstrap or analytic SE). The interval:

$$
\mathrm{CI}_{1-\alpha} = \bigl[\hat\theta - t^*_{1-\alpha/2}\widehat{\mathrm{se}},\; \hat\theta - t^*_{\alpha/2}\widehat{\mathrm{se}}\bigr].
$$

Second-order accurate — converges at rate $O(n^{-1})$ vs $O(n^{-1/2})$ for percentile — but computationally expensive (nested bootstrap) and can be unstable for small samples.

### 9.3.4 BCa interval (bias-corrected and accelerated)

The **BCa** interval (Efron 1987) adjusts percentiles for bias and skewness without nested resampling:

$$
z_0 = \Phi^{-1}\bigl(\hat P(\hat\theta^* < \hat\theta)\bigr), \qquad
\hat a = \frac{\sum_i (\bar\theta_{(\cdot)} - \theta_{(i)})^3}{6\bigl[\sum_i(\bar\theta_{(\cdot)}-\theta_{(i)})^2\bigr]^{3/2}},
$$

with adjusted percentiles $\alpha_1 = \Phi\bigl(z_0 + (z_0+z_\alpha)/(1-\hat a(z_0+z_\alpha))\bigr)$. The acceleration $\hat a$ estimates skewness via jackknife; $z_0$ corrects median bias. BCa is second-order accurate and the recommended default in practice.

## 9.4 Bootstrap hypothesis testing and p-values

For testing $H_0:\theta=\theta_0$, bootstrap the **centered** statistic: resample residuals or recentered data so the bootstrap world satisfies $H_0$, compute $T^* = T(X^*) - T(X)$, and the bootstrap p-value is $P^*(T^* \ge T_{\text{obs}})$. For two-sample tests, resample within groups (permutation) or pool and recenter. Bootstrap p-values inherit the same consistency properties as intervals.

### 9.4.1 Bootstrap vs. permutation tests

**Permutation tests** require exchangeability under $H_0$ and are exact for the sharp null (no effect on any unit); they resample labels, not data. **Bootstrap tests** approximate the sampling distribution under an estimated null; they handle composite nulls and non-exchangeable settings but are approximate. In finance, permutation tests suit randomized experiments (A/B strategy tests); bootstrap suits observational data with estimated nulls (parameter uncertainty in risk models).

## 9.5 Dependent data: block bootstrap

Financial time series are autocorrelated and heteroskedastic — iid bootstrap is invalid. Solutions:

- **Moving block bootstrap (MBB, Künsch 1989):** resample contiguous blocks of length $b$; preserves within-block dependence. Block length must grow with $n$ but slowly ($b = o(n^{1/2})$); too short misses dependence, too long reduces effective sample size.
- **Circular block bootstrap (Politis & Romano 1992):** wrap around the series end to start — uses all data, slightly better for short series.
- **Stationary bootstrap (Politis & Romano 1994):** random block lengths with geometric distribution — data-adaptive, no fixed $b$ needed.
- **Wild bootstrap:** multiply residuals by Rademacher weights — heteroskedasticity-robust for regression.
- **Pairs bootstrap for time series:** resample $(y_t, x_t)$ pairs — valid only if dependence is weak; block bootstrap preferred for strongly autocorrelated data.

### 9.5.1 Block length selection

Optimal $b$ balances bias (missed dependence → too small) and variance (too few blocks → noisy). Politis & White (2004) propose data-driven selection; common heuristic $b \approx n^{1/3}$ for MBB. For daily returns with weak autocorrelation, $b=5$–$20$ days; for volatility-clustered data, longer blocks.

## 9.6 Bootstrap in finance: applications

- **Backtest evaluation:** bootstrap the strategy's return series to get confidence intervals on Sharpe, drawdown, and VaR — captures return distribution shape without normality assumptions. The stationary bootstrap is standard (Politis & Romano).
- **VaR backtesting:** bootstrap the P&L distribution to estimate VaR exceedance probabilities under dependence.
- **Model risk:** bootstrap parameter estimates to propagate estimation uncertainty into risk measures — e.g., bootstrap the covariance matrix, recompute portfolio variance, get the distribution of risk estimates.
- **Multiple testing:** bootstrap the joint distribution of test statistics to implement Westfall–Young maxT procedures (file 02).
- **Forecast evaluation:** bootstrap forecast errors to calibrate prediction intervals for volatility, returns.
- **Stress testing:** bootstrap historical scenarios to generate synthetic but realistic stress paths.

### 9.6.1 Example: bootstrap Sharpe ratio CI

Given $T=252$ daily returns of a strategy with $ar r = 0.0004$, $s = 0.01$. Naive Sharpe CI assumes normality: $SR = 0.0004/0.01 = 0.04$ daily → annualized $0.63$; standard error via delta method $	ext{se}(SR)\approx\sqrt{(1+SR^2/2)/T} \approx 0.063$ annualized... Bootstrap alternative: resample daily returns with block length $b=10$ (accounting for volatility clustering), recompute annualized Sharpe each replicate, take BCa 95% interval. The bootstrap captures skewness/kurtosis of returns — Sharpe CIs are wider and asymmetric vs. the normal approximation, which understates uncertainty for heavy-tailed returns.

## 9.7 Limitations and pitfalls

- **Small samples:** bootstrap requires $n$ large enough for $\hat F_n \approx F$; for $n<30$ results are unreliable.
- **Extreme order statistics:** bootstrap fails for maxima/minima — the bootstrap world cannot produce values more extreme than observed.
- **Model-dependent bootstrap:** parametric bootstrap (resampling from fitted model) is more efficient but assumes the model is correct; nonparametric bootstrap is safer.
- **Nested bootstrap cost:** studentized intervals and bootstrap-after-bootstrap procedures are $O(B^2)$ — expensive for large models.
- **Dependence misspecification:** wrong block length or ignoring long-range dependence biases intervals.
- **The bootstrap is not magic:** it estimates sampling distributions, not bias in the statistic itself; biased statistics remain biased under bootstrap (though bootstrap bias estimates can correct).

## 9.8 Other resampling methods

- **Jackknife:** leave-one-out resampling — the precursor to bootstrap; useful for bias estimation and variance of smooth statistics; less accurate than bootstrap for non-smooth functionals.
- **Subsampling:** resample without replacement smaller subsets — valid under weaker conditions than bootstrap, useful for heavy-tailed data where bootstrap fails (e.g., infinite-variance returns).
- **Permutation/bootstrap hybrid:** for testing, combine permutation's exactness under exchangeability with bootstrap's flexibility.

## 9.9 Summary

The bootstrap replaces analytical sampling distributions with resampled empirical distributions, handling non-normal statistics and complex estimators that asymptotic theory cannot. Confidence intervals range from simple percentile to second-order-accurate BCa; hypothesis tests use centered recentered resampling; dependent data requires block variants. In finance, bootstrap is the standard tool for backtest uncertainty quantification, VaR estimation, and multiple-testing control — provided block structure and sample size are adequate.

### Canonical references

- Efron, B. (1979). "Bootstrap Methods: Another Look at the Jackknife." *Ann. Statist.* 7, 1–26.
- Efron, B. (1987). "Better Bootstrap Confidence Intervals." *J. Am. Statist. Assoc.* 82, 171–185.
- Efron, B. & Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*. Chapman & Hall.
- Davison, A. C. & Hinkley, D. V. (1997). *Bootstrap Methods and their Application*. Cambridge UP.
- Künsch, H. R. (1989). "The Jackknife and the Bootstrap for General Stationary Observations." *Ann. Statist.* 17, 1217–1241.
- Politis, D. N. & Romano, J. P. (1992). "A Circular Block-Resampling Procedure for Stationary Data." *Exploring the Limits of Bootstrap*, Wiley.
- Politis, D. N. & Romano, J. P. (1994). "The Stationary Bootstrap." *J. Am. Statist. Assoc.* 89, 1303–1313.
- Politis, D. N. & White, H. (2004). "Automatic Block-Length Selection for the Dependent Bootstrap." *Econometric Rev.* 23, 53–70.
- Hall, P. (1992). *The Bootstrap and Edgeworth Expansion*. Springer.
