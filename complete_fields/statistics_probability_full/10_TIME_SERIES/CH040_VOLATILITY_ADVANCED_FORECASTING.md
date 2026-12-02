---
title: "Volatility Models and Advanced Forecasting: GARCH, Regime Switching, Long Memory, and Evaluation"
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/10_TIME_SERIES/CH040_VOLATILITY_ADVANCED_FORECASTING.md
document_type: chapter
last_reviewed: 2026-11-29
domain_id: STAT-10-040
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p10-12
keywords: "[GARCH, ARCH, stochastic volatility, volatility clustering, long memory, FIGARCH, regime switching, Markov switching, nonlinear time series, forecast evaluation, prediction intervals, ensemble forecasting]"
evidence_labels: "[ESTABLISHED, EMERGING]"
---

# Volatility Models and Advanced Forecasting: GARCH, Regime Switching, Long Memory, and Evaluation

## Abstract

This chapter relaxes the constant-variance and linearity assumptions of Chapters 037–039. We develop the ARCH family of conditional heteroskedasticity models, with GARCH($p,q$) as the workhorse for financial and economic volatility; multivariate extensions (VECH, DCC, BEKK); stochastic volatility and its estimation; long-memory volatility (FIGARCH, fractionally integrated models); nonlinear and regime-switching models (TAR, SETAR, Markov-switching); and the evaluation of forecasts—point accuracy measures, proper scoring rules for probabilistic forecasts, prediction interval calibration, and forecast combination/ensembling. Worked examples cover GARCH(1,1) parameter interpretation and a two-state Markov-switching illustration. The chapter closes the classical-to-advanced arc of Parts X by situating these models within modern probabilistic forecasting practice.

## Keywords

GARCH, ARCH, stochastic volatility, volatility clustering, conditional heteroskedasticity, long memory, FIGARCH, Markov switching, regime switching, nonlinear time series, forecast evaluation, proper scoring rules, forecast combination

## 1. Why Constant Variance Fails

Chapters 037–039 assumed innovations $\varepsilon_t$ with constant variance $\sigma^2$. Financial returns, energy prices, and many economic series violate this dramatically: large moves cluster in time (volatility clustering), and the unconditional distribution has heavy tails. The key empirical fact—documented since Mandelbrot (1963) on cotton prices—is that *squared* returns or absolute returns are strongly autocorrelated even when returns themselves are nearly uncorrelated. This means the process is weak white noise in levels but strongly dependent in squares: dependence lives in the second moment, invisible to the ACF of $Y_t$.

The ARCH (autoregressive conditional heteroskedasticity) family, introduced by Engle (1982), models the conditional variance as a function of past squared innovations. GARCH (generalized ARCH, Bollerslev 1986) adds lags of the conditional variance itself, dramatically improving parsimony.

## 2. ARCH and GARCH Models

### 2.1 ARCH($q$)

$$Y_t = \sigma_t z_t, \qquad z_t \stackrel{\text{iid}}{\sim} (0,1), \qquad \sigma_t^2 = \omega + \sum_{j=1}^{q} \alpha_j Y_{t-j}^2,$$

with $\omega>0$, $\alpha_j \ge 0$, and stationarity requiring $\sum_j \alpha_j < 1$ (so that $E[\sigma_t^2] = \omega/(1-\sum\alpha_j)$ is finite). The conditional variance reacts to recent squared shocks: a large $|Y_{t-1}|$ raises $\sigma_t^2$, producing volatility clustering.

### 2.2 GARCH($p,q$)

$$\sigma_t^2 = \omega + \sum_{i=1}^{p} \beta_i \sigma_{t-i}^2 + \sum_{j=1}^{q} \alpha_j Y_{t-j}^2,$$

with $\omega>0$, $\alpha_j,\beta_i \ge 0$, and $\sum \alpha_j + \sum \beta_i < 1$ for covariance stationarity. GARCH(1,1) is the canonical model:

$$\sigma_t^2 = \omega + \alpha_1 Y_{t-1}^2 + \beta_1 \sigma_{t-1}^2, \qquad \alpha_1 + \beta_1 < 1.$$

Parameter interpretation for daily equity returns typically gives $\hat\alpha_1 \approx 0.05$–$0.15$ and $\hat\beta_1 \approx 0.85$–$0.93$, so $\alpha_1 + \beta_1 \approx 0.97$–$0.99$: shocks decay slowly, and volatility is highly persistent. The **persistence** $\alpha_1+\beta_1$ near 1 implies that a volatility spike takes hundreds of days to halve—consistent with the long memory of volatility documented empirically.

Unconditional moments: if $z_t$ is Gaussian, $Y_t$ is unconditionally heavy-tailed with excess kurtosis $6(\alpha_1+\beta_1)/(1-\alpha_1-\beta_1-2\alpha_1^2)$-type expressions (exact formula depends on parameterization); for typical equity parameters this implies kurtosis far above 3, matching the empirical "fat tails" without assuming a heavy-tailed innovation distribution directly. If $z_t$ itself is Student-$t$, tails are even heavier.

### 2.3 Worked example: GARCH(1,1) on returns

Take daily log returns $r_t$ modeled as $r_t = \sigma_t z_t$ with the GARCH(1,1) variance above. Estimation proceeds by exact Gaussian likelihood: given parameters, recurse $\hat\sigma_t^2$ from presample values, compute $-\tfrac12\sum_t(\log \hat\sigma_t^2 + r_t^2/\hat\sigma_t^2)$, and maximize numerically. Suppose estimates are $\hat\omega = 0.00002$, $\hat\alpha_1 = 0.08$, $\hat\beta_1 = 0.90$ (variances in daily-return units, $\sigma \approx 0.01$). Then unconditional variance $= 0.00002/(1-0.98) = 0.001$ → daily volatility $\approx 3.2\%$, annualized $\approx 50\%$—plausible for an emerging-market index. A one-day-ahead forecast of $\sigma_{T+1}^2$ uses the last observed $r_T^2$ and $\hat\sigma_T^2$; multi-step forecasts converge geometrically to the unconditional variance at rate $\alpha_1+\beta_1$.

### 2.4 Diagnostics and pitfalls

- Standardized residuals $\hat z_t = r_t/\hat\sigma_t$ should be iid; check their ACF and squared ACF (Ljung–Box on $\hat z_t^2$).
- The covariance-stationarity condition $\alpha_1+\beta_1<1$ often fails empirically (IGARCH boundary, $\sum=1$); IGARCH has no finite unconditional variance and forecasts of volatility are non-mean-reverting.
- GARCH captures *magnitude* clustering but not *sign* asymmetry: bad news raises volatility more than good news of equal size (leverage effect). EGARCH and GJR-GARCH fix this by modeling $\log\sigma_t^2$ or adding an asymmetry term $\gamma Y_{t-1}^2 I(Y_{t-1}<0)$.

## 3. Multivariate Volatility

For a $k$-vector of returns $r_t$, three families dominate:

- **VECH/BEKK**: model the full conditional covariance matrix $H_t$ directly; BEKK $H_t = \Omega + \sum A_i r_{t-i}r_{t-i}'A_i' + \sum B_j H_{t-j}B_j'$ guarantees positive definiteness but has $O(k^2)$ parameters.
- **DCC (dynamic conditional correlation)**: two-step—first univariate GARCH for each series' variance, then a parsimonious model for the correlation matrix evolving over time. Scales to large $k$ and is the practical standard for portfolio risk.
- **Factor GARCH / orthogonal GARCH**: impose factor structure on $H_t$ for dimension reduction.

Applications: portfolio variance forecasting, VaR and expected shortfall (see Part XVIII econometrics/finance and Part XX UQ), and systemic-risk measurement (Chapter 048's extreme-value tools apply to joint tail risk).

## 4. Stochastic Volatility

An alternative to GARCH's deterministic variance recursion is the **stochastic volatility (SV)** model:

$$Y_t = \sigma_t z_t, \qquad \log \sigma_t^2 = \mu + \phi(\log\sigma_{t-1}^2 - \mu) + \eta_t, \qquad \eta_t \sim N(0,\sigma_\eta^2).$$

Here volatility is itself a latent AR(1) process in logs—more realistic dynamics (volatility of volatility, leverage via correlated $z_t,\eta_t$) but harder estimation because $\sigma_t$ is unobserved. Estimation uses the Kalman filter on the log-squared-observation approximation, particle filters, or Bayesian MCMC. SV nests GARCH-like behavior as a limiting case but with smoother, more persistent volatility paths; the two are hard to distinguish empirically, a known identification difficulty.

## 5. Long Memory in Volatility

Empirical volatility autocorrelations decay hyperbolically (power law), not geometrically—volatility has **long memory** even when returns do not. Models:

- **FIGARCH($p,d,q$)**: replace $(1-B)$ in GARCH with fractional differencing $(1-B)^d$, $0<d<0.5$, giving hyperbolic decay of volatility autocorrelations while preserving positivity under conditions.
- **ARFIMA-type volatility**: model $\log \sigma_t^2$ or $Y_t^2$ as fractionally integrated.
- **HAR (heterogeneous autoregressive) models**: approximate long memory parsimoniously with daily, weekly, and monthly volatility components—widely used in practice.

Long memory implies the Wold weights decay slowly and forecast intervals remain wide far ahead; it also connects to the fractional-integration discussion of Chapter 037 §8.

## 6. Nonlinear and Regime-Switching Models

### 6.1 Threshold AR (TAR/SETAR)

$$Y_t = \phi_0^{(j)} + \sum_{i=1}^p \phi_i^{(j)} Y_{t-i} + \varepsilon_t, \quad \text{when } Y_{t-d} \in R_j,$$

where regimes $R_j$ are defined by thresholds on a lagged value (SETAR) or exogenous variable. TAR captures asymmetric adjustment: e.g., interest rates rise quickly but fall slowly. Estimation is complicated by the threshold parameter (grid search or bootstrap) and inference is nonstandard (Davies' problem: the threshold is unidentified under the null of linearity).

### 6.2 Markov-switching models

Let $S_t \in \{1,\dots,K\}$ be a latent Markov chain with transition matrix $P = (p_{ij})$, $p_{ij} = P(S_t=j|S_{t-1}=i)$. The observation equation depends on the regime:

$$Y_t \mid S_t = s \sim F_s(\cdot \mid Y_{t-1}, \dots),$$

with regime-specific means, variances, or AR coefficients. For a Gaussian AR(1) with switching mean: $Y_t = \mu_{S_t} + \phi(Y_{t-1}-\mu_{S_t-1}) + \sigma_{S_t}\varepsilon_t$. The Hamilton (1989) filter computes filtered regime probabilities $P(S_t=s|y_{1:t})$ recursively via the Markov prediction and Bayes update; smoothed probabilities use the full-sample backward pass. Likelihood is a sum over $K^n$ paths made tractable by the filter—exact likelihood is computable.

Worked example: a two-state model for GDP growth with $\mu_1 = 0.8\%$ (expansion, $p_{11}=0.95$) and $\mu_2 = -0.5\%$ (recession, $p_{22}=0.75$). Expected expansion duration $1/(1-0.95)=20$ quarters, recession $1/(1-0.75)=4$ quarters. Filtered probabilities identify recessions in real time (a classic application: detecting the 2008 downturn before official announcements). Forecasts are probability-weighted averages across regimes; prediction intervals widen because regime uncertainty adds variance—a key advantage over single-regime models that understate uncertainty at turning points.

### 6.3 Other nonlinearities

- **Bilinear and threshold GARCH**: interactions between level and volatility.
- **Neural/ML time-series models**: deep forecasting models (deepAR, temporal fusion transformers) learn nonlinear dynamics; treated in Part XV (statistical learning) and Part XX (frontiers), with the caveat that they rarely beat well-tuned statistical benchmarks on tabular series.
- **Functional and high-frequency data**: intraday curves, order-book data, and realized-volatility estimators require dedicated machinery (realized kernels, HAR-RV); see frontier topics.

## 7. Forecast Evaluation and Intervals

Forecasts are evaluated on three distinct dimensions:

1. **Point accuracy**: MAE, RMSE, MAPE, and scale-free measures (MASE, sMAPE). RMSE penalizes large errors; for intermittent series use MAE or specialized measures.
2. **Probabilistic accuracy**: the whole predictive distribution matters. **Proper scoring rules**—rules minimized in expectation by the true predictive distribution—include the log score (log predictive density), the Brier score (for events), and the continuous ranked probability score (CRPS, for continuous outcomes). CRPS generalizes MAE to distributions and is the standard for comparing probabilistic forecasts.
3. **Calibration and sharpness**: prediction intervals should achieve nominal coverage (e.g., 95% intervals contain 95% of outcomes) while being as narrow as possible. Calibration plots of PIT (probability integral transform) values diagnose under/over-dispersion; empirical coverage on rolling-origin backtests is the practical test.

### 7.1 Forecast combination

The most reliable accuracy gain in applied forecasting comes not from a better model but from **combining** forecasts: simple averages of diverse models (ARIMA, ETS, GARCH-based, regression) consistently beat individual models in the M-competitions and subsequent literature. Shrinkage combinations (weights estimated on validation data, or Bayesian model averaging) refine this. Combination also averages away model risk—the possibility that the "true" model is none of the candidates.

### 7.2 Prediction intervals under GARCH

For GARCH models, conditional intervals are $ar r_{t+h|t} \pm z_{\alpha/2}\sqrt{\widehat{\mathrm{Var}}_{t+h|t}}$ where the conditional variance forecast comes from the GARCH recursion—intervals widen after volatility spikes and narrow in calm periods, matching the empirically observed heteroskedastic forecast error. This is a major improvement over constant-width ARIMA intervals for financial risk.

## 8. Practical Pitfalls

- **Volatility persistence near 1**: $\hat\alpha+\hat\beta \approx 0.99$ is common and makes long-horizon volatility forecasts nearly flat at the unconditional level; interpret accordingly.
- **GARCH does not forecast the sign**: it models magnitude only; directional forecasts need separate models.
- **Regime-switching overfitting**: many regimes and free parameters can fit noise; use BIC and require regimes to be interpretable and persistent ($p_{ii}$ high).
- **Backtest leakage**: re-estimating on data that includes the forecast origin biases results; rolling-origin evaluation is essential.
- **Interval coverage illusions**: nominal 95% intervals undercover in practice for heavy-tailed series; use empirical calibration or conformal-style adjustments (see Part XX conformal prediction).
- **Ignoring transaction costs and timing**: forecast accuracy does not equal trading value; evaluation should match the decision context.

## 9. A Second Worked Example: EGARCH, GJR-GARCH, and Diagnostic Checking

The GARCH(1,1) of §2.3 is symmetric: a shock of size $+2\sigma$ and $-2\sigma$ raise next-period variance identically. Equity markets systematically violate this—the **leverage effect** (Black 1976) says negative returns increase future volatility more than positive returns of equal magnitude, plausibly because falling prices raise leverage ratios and default risk. Two standard asymmetric specifications:

**GJR-GARCH(1,1)** (Glosten, Jagannathan & Runkle 1993) adds an indicator term:

$$\sigma_t^2 = \omega + \alpha_1 Y_{t-1}^2 + \gamma_1 Y_{t-1}^2 \mathbf{1}\{Y_{t-1}<0\} + \beta_1 \sigma_{t-1}^2.$$

The total news impact of a negative shock is $(\alpha_1+\gamma_1)Y_{t-1}^2$ versus $\alpha_1 Y_{t-1}^2$ for a positive shock; persistence becomes $\alpha_1 + \gamma_1/2 + \beta_1$ under symmetric innovations. Typical equity estimates give $\hat\gamma_1 \approx 0.05$–$0.12$, economically meaningful asymmetry.

**EGARCH** (Nelson 1991) models the *log* conditional variance, which guarantees positivity for any parameter values and nests multiplicative error structure:

$$\log \sigma_t^2 = \omega + \sum_{j=1}^{q}\alpha_j\left(|z_{t-j}| - E|z_{t-j}|\right) + \sum_{j=1}^{q}\gamma_j z_{t-j} + \sum_{i=1}^{p}\beta_i \log\sigma_{t-i}^2,$$

where $z_t = Y_t/\sigma_t$. Because $\log\sigma_t^2$ is modeled, no nonnegativity constraints are needed on $\alpha_j,\gamma_j$; the $|z| - E|z|$ term captures magnitude clustering while $\gamma_j z_{t-j}$ captures signed asymmetry. EGARCH handles the IGARCH boundary gracefully—persistence is governed by $\sum\beta_i$ on the log scale—and is often preferred for series where $\alpha+\beta$ hits 1.

**Diagnostic workflow in practice.** After fitting any GARCH variant:

1. Extract standardized residuals $\hat z_t = \hat\sigma_t^{-1}Y_t$ and squared residuals $\hat z_t^2$. Under correct specification, $\hat z_t$ is iid with the assumed innovation distribution (Gaussian or Student-$t$).
2. Ljung–Box on $\hat z_t$ tests remaining serial correlation; Ljung–Box on $\hat z_t^2$ tests remaining ARCH effects. Both should be insignificant.
3. Check standardized residual kurtosis against the assumed innovation: Gaussian GARCH should produce $\hat z_t$ with kurtosis ≈ 3; persistent excess kurtosis suggests Student-$t$ innovations.
4. Plot the news-impact curve $\sigma_{t+1}^2$ as a function of $Y_t$ holding other terms fixed—it should be approximately flat for GARCH(1,1), asymmetric for GJR/EGARCH.
5. Verify that multi-step variance forecasts converge toward the unconditional level at the rate implied by the fitted persistence; for $\alpha_1+\beta_1 = 0.98$, the half-life of a volatility shock is $\log(0.5)/\log(0.98) \approx 34$ days.

**Parameter uncertainty.** GARCH parameters are typically estimated by quasi-maximum likelihood (Gaussian likelihood even when innovations are $t$-distributed) because the true innovation density is unknown; QMLE remains consistent under correct conditional-variance specification and mild moment conditions, but standard errors should be robust (Bollerslev–Wooldridge). A bootstrap over parameter draws is the practical way to propagate parameter uncertainty into VaR forecasts—an often-neglected source of risk underestimation.

## 10. Software Implementation and Numerical Issues

Standard implementations: **R** (`rugarch`, `tseries::garch`, `fGarch`, `rmgarch` for multivariate); **Python** (`arch` by Kevin Sheppard—the de facto standard, supporting GARCH, EGARCH, GJR, APARCH, FIGARCH, and DCC/BEKK multivariate models); **Julia** (`GARCH.jl`, `TimeSeries.jl`); **OxMetrics** and **EViews** for econometric work; **MATLAB** (`econometrics` toolbox, `arima` with variance models); **Stata** (`arch`).

Practical numerical issues that routinely trip up users:

- **Starting values.** The likelihood is often multimodal in $(\omega, \alpha, \beta)$; default optimizers can converge to the IGARCH boundary $\alpha+\beta=1$ even when the interior optimum is better. Multi-start optimization or method-of-moments initialization (match the ACF of $Y_t^2$) improves reliability. `rugarch`'s `ugarchfit` exposes solver choice (`solnp`, `nlminb`, `gosolnp`); `arch` uses SLSQP with numerical gradients by default.
- **Scale of the data.** Fitting returns in percentage units (1.5 rather than 0.015) changes $\hat\omega$ by a factor of $10^4$ but leaves $\alpha,\beta$ invariant; standardizing or not affects optimizer conditioning but not the fitted dynamics.
- **Distribution choice.** Gaussian QMLE vs. Student-$t$ innovations: the $t$-likelihood adds a degrees-of-freedom parameter $\nu$ estimated jointly; for financial returns $\hat\nu \approx 5$–$8$ is typical. AIC comparisons between distributions are meaningful only within the same model class.
- **Long-memory alternatives.** For very persistent volatility, consider FIGARCH or HAR-RV (using realized measures from intraday data); the `arch` package supports FIGARCH via `figarch` model class, and HAR models are straightforward regressions on daily/weekly/monthly realized volatilities.
- **Forecast horizon and simulation.** Multi-step variance forecasts are analytic for GARCH; to get *density* forecasts (for VaR/ES) simulate paths: draw $z_{T+h} \sim t_\nu$ or $N(0,1)$, propagate $\sigma_{T+h}^2$ through the recursion, and compute quantiles of the simulated returns. 10,000 paths is typically enough for stable 1% tail estimates.

## 11. Open Questions and Frontiers in Volatility Modeling

Several open problems define the current research frontier:

- **Volatility of volatility and joint dynamics.** GARCH models the variance path but treats the innovation distribution and variance dynamics as separate; a growing literature models the *volatility of volatility* explicitly (e.g., lognormal SV with stochastic volatility-of-volatility), motivated by the observation that uncertainty about future volatility is itself time-varying and priced in options markets.
- **Realized measures and high-frequency data.** Intraday returns yield realized variance, bipower variation, and realized kernels—far more accurate volatility measures than daily GARCH implies. Models combining daily GARCH dynamics with intraday realized measures (HEAVY models, MIDAS regressions, HAR-RV) dominate empirical volatility forecasting; the econometric literature (Andersen, Bollerslev & Diebold) shows realized-volatility-based forecasts substantially outperform daily-data GARCH for horizons up to a month.
- **Machine learning for volatility.** Gradient boosting and neural networks applied to volatility forecasting can beat GARCH on some assets, but gains are modest and model-risk considerations argue for ensembles combining statistical and ML forecasts.
- **Cryptocurrency and 24/7 markets.** Continuous trading, weekend gaps, and exchange-specific microstructure break the daily-close assumptions of classical GARCH; realized measures computed on irregular grids and multivariate exchange-level models are active areas.
- **Uncertainty quantification of volatility forecasts.** Parameter uncertainty, model uncertainty (GARCH vs. SV vs. realized-measure hybrids), and regime uncertainty all widen predictive intervals beyond what the fitted model reports; Bayesian model averaging over volatility models is the principled response and an area of active development.

These frontiers share a theme: volatility is a latent, time-varying, high-frequency phenomenon that daily-close parametric models only approximate. The chapter's toolkit—GARCH family, SV, long memory, regime switching—remains the backbone; the frontier extends it with better data (realized measures), better computation (Bayesian and ML hybrids), and better uncertainty accounting.

## 12. Conclusion / Synthesis

The classical models of Chapters 037–039 assumed constant innovation variance and linear dynamics. Reality—especially in finance and economics—features volatility clustering, heavy tails, asymmetric responses, regime changes, and long memory. The ARCH/GARCH family models conditional heteroskedasticity parsimoniously; multivariate GARCH extends to covariance risk; stochastic volatility offers a latent-state alternative; FIGARCH/HAR capture long memory; TAR and Markov-switching models capture nonlinearity and regime dependence. Forecasting practice is completed by rigorous evaluation—point measures, proper scoring rules, calibration—and by forecast combination, which empirically dominates single-model selection. Together these tools form the modern applied forecasting stack, with Bayesian and deep-learning extensions developed in later parts.

## Cross-References

- Chapter 037 (Time Series Foundations; STAT-10-037)
- Chapter 038 (Classical Univariate Models; STAT-10-038)
- Chapter 039 (State-Space Models and Multivariate Time Series; STAT-10-039)
- Part XVIII Domain Sciences: econometrics/finance applications (VaR, systemic risk)
- Part XX High-Dimensional/Modern: conformal prediction, Bayesian time series, deep forecasting
- Part XVII Information Theory: proper scoring rules and information-theoretic forecast evaluation

## References / Further Reading

- Engle, R. F. (1982). Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation. *Econometrica*, 50(4), 987–1007.
- Bollerslev, T. (1986). Generalized autoregressive conditional heteroskedasticity. *Journal of Econometrics*, 31(3), 307–327.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press (Markov switching, ch. 22).
- Andersen, T. G., Bollerslev, T., Diebold, F. X., & Labys, P. (2003). *Modeling and Forecasting Economic Volatility*. Oxford University Press.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice*. OTexts.
- Bauwens, L., Laurent, S., & Rombouts, J. V. K. (2006). Multivariate GARCH models: A survey. *Journal of Applied Econometrics*, 21(1), 79–109.
- Taylor, S. J. (2007). *Asset Price Dynamics, Volatility, and Prediction*. Princeton University Press.
- Mandelbrot, B. (1963). The variation of certain speculative prices. *Journal of Business*, 36(4), 394–419.
