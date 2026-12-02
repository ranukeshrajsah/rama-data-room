---
domain_id: STAT-10-039
title: State-Space Models, Exponential Smoothing, and Multivariate Time Series
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p10-12
keywords: [state-space model, Kalman filter, exponential smoothing, structural time series, VAR, VECM, cointegration, dynamic factor, missing data]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/10_TIME_SERIES/CH039_STATE_SPACE_MULTIVARIATE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# State-Space Models, Exponential Smoothing, and Multivariate Time Series

## Abstract

This chapter generalizes the univariate ARMA framework of Chapter 038 along two axes: the *representation* axis, which unifies classical models, exponential smoothing, and structural models inside a single state-space form estimated by the Kalman filter; and the *dimension* axis, which extends univariate models to vector autoregressions (VAR), error-correction models (VECM) for cointegrated systems, and dynamic factor models. We develop the state-space equations, the Kalman recursions for filtering and forecasting, the treatment of missing and irregular observations, the connection between exponential smoothing and local-level models, the VAR/VECM distinction and Granger's representation theorem, cointegration testing, and dynamic factor structure. Worked examples illustrate a local-level model with the Kalman filter and a bivariate cointegrated system. The chapter closes with practical issues in multivariate forecasting and pointers to the volatility and regime-switching extensions of Chapter 040.

## Keywords

state-space model, Kalman filter, exponential smoothing, structural time series, vector autoregression, VECM, cointegration, dynamic factor model, missing observations, multivariate forecasting

## 1. Why State-Space?

Chapter 038's ARMA models are powerful but rigid: they require equally spaced observations, struggle with missing data and structural change, and make it awkward to incorporate level/trend/seasonal components with separate stochastic behavior. The **state-space framework** resolves these issues by separating what is *observed* from what is *latent*:

- An unobserved **state vector** $\alpha_t$ evolves by a Markov transition equation.
- Observations $y_t$ are generated from the state plus measurement noise.

Every ARMA model, every exponential smoothing method, and most structural time-series models are special cases of this form. Estimation and inference proceed through the **Kalman filter**, which computes the conditional distribution of the state given data up to time $t$ recursively. This chapter develops the framework, then extends to multiple series.

## 2. The State-Space Form

A linear Gaussian state-space model consists of:

$$\text{Transition: } \alpha_{t+1} = T \alpha_t + R \eta_t, \qquad \eta_t \sim N(0, Q),$$
$$\text{Measurement: } y_t = Z \alpha_t + \varepsilon_t, \qquad \varepsilon_t \sim N(0, H),$$

where $\alpha_t$ is the $m$-dimensional state, $y_t$ the $k$-dimensional observation, $T$ the transition matrix, $Z$ the measurement (loading) matrix, $R$ the selection matrix, and $\eta_t, \varepsilon_t$ independent Gaussian disturbances. The initial state $\alpha_1 \sim N(a_1, P_1)$.

Two canonical examples:

- **Local level model** (random walk plus noise): $\alpha_t = \mu_t$ (level), $\mu_{t+1} = \mu_t + \eta_t$ with $\eta_t \sim N(0,\sigma_\eta^2)$; $y_t = \mu_t + \varepsilon_t$ with $\varepsilon_t \sim N(0,\sigma_\varepsilon^2)$. Here $T=1$, $Z=1$, $Q=\sigma_\eta^2$, $H=\sigma_\varepsilon^2$. This single model nests white noise ($\sigma_\eta^2=0$), a random walk ($\sigma_\varepsilon^2=0$), and smooth series between the extremes.
- **Local linear trend**: $\alpha_t = (\mu_t, \beta_t)'$ with $\mu_{t+1} = \mu_t + \beta_t + \eta_{\mu,t}$, $\beta_{t+1} = \beta_t + \eta_{\beta,t}$; $y_t = \mu_t + \varepsilon_t$. This is Holt's method made stochastic.

Adding a seasonal component, a cycle, or regression effects extends $\alpha_t$ and $Z$ accordingly; structural time-series models (Harvey; Durbin–Koopman) build entire forecasting systems this way.

## 3. The Kalman Filter

The Kalman filter computes $a_t = E[\alpha_t \mid y_{1:t-1}]$ and $P_t = \mathrm{Var}(\alpha_t \mid y_{1:t-1})$ recursively:

1. **Prediction**: $a_{t+1} = T a_t$, $P_{t+1} = T P_t T' + R Q R'$.
2. **Update** (when $y_t$ observed): innovation $v_t = y_t - Z a_t$, innovation variance $F_t = Z P_t Z' + H$; gain $K_t = T P_t Z' F_t^{-1}$; $a_{t+1} = T a_t + K_t v_t$, $P_{t+1} = T P_t T' + RQR' - K_t F_t K_t'$ (Joseph form for stability).

The **log-likelihood** is $\sum_t [-\tfrac12(\log|F_t| + v_t' F_t^{-1} v_t + k\log 2\pi)]$, so unknown variance parameters are estimated by numerical maximization—exact Gaussian likelihood without approximations. Forecasts are $E[y_{t+h}|y_{1:t}] = Z T^h a_t$ with variance accumulating through $P$ and $Q$.

### 3.1 Missing and irregular data

If $y_t$ is missing, skip the update step (or treat $H \to \infty$): prediction proceeds but no information is added. Irregularly spaced observations require a continuous-time or time-varying $T_t$ (e.g., $T = \exp(\Delta_t A)$ for interval $\Delta_t$). This flexibility—unavailable to fixed-form ARIMA—makes state-space models the standard for economic nowcasting, environmental monitoring, and tracking problems.

### 3.2 Worked example: local-level filtering

Suppose $\sigma_\eta^2 = 1$, $\sigma_\varepsilon^2 = 4$, $a_1 = 0$, $P_1 = 10$, observations $y_1 = 3, y_2 = 5$. Then $F_1 = 10 + 4 = 14$, $v_1 = 3$, $K_1 = 10/14 \approx 0.71$; $a_2 = 0 + 0.71 \times 3 \approx 2.14$, $P_2 = 1 + 10 - (10^2/14) \approx 3.86$. Next, $F_2 = 3.86 + 4 = 7.86$, $v_2 = 5 - 2.14 = 2.86$, $K_2 = 3.86/7.86 \approx 0.49$; $a_3 = 2.14 + 0.49(2.86) \approx 3.54$. The filtered level adapts to data while the steady-state gain balances signal ($\sigma_\eta^2$) against noise ($\sigma_\varepsilon^2$): when noise dominates, the filter smooths heavily; when the level moves fast, it tracks closely.

## 4. Exponential Smoothing as State-Space

The connection between Chapter 038's smoothing methods and state-space models is exact for the error-corrective (single-source-of-error) forms:

- **SES** = local level model with $\alpha = \sigma_\eta^2/(\sigma_\eta^2+\sigma_\varepsilon^2)$ in steady state.
- **Holt's linear trend** = local linear trend model.
- **Holt–Winters additive/multiplicative** = local level + trend + seasonal state models (the multiplicative version is nonlinear state-space, estimated by approximate filters).
- **ETS taxonomy** (Hyndman et al.): the 15 exponential smoothing methods correspond to 15 state-space specifications distinguished by error, trend, and seasonality components; each has a likelihood, enabling model selection by AIC and principled prediction intervals.

This unification matters practically: smoothing parameters estimated by minimizing SSE are equivalent to MLE only under the correct error structure; the state-space view exposes assumptions (e.g., SES assumes the level follows a random walk, so its long-run forecast is flat but its intervals widen), and gives exact finite-sample likelihoods rather than heuristics.

## 5. Multivariate Time Series: VAR

When $k$ series are observed jointly, $y_t = (y_{1t}, \dots, y_{kt})'$, dependence may run across series. The **vector autoregression of order $p$** extends AR($p$):

$$y_t = c + A_1 y_{t-1} + \dots + A_p y_{t-p} + u_t, \qquad u_t \sim (0, \Sigma_u),$$

with $k\times k$ coefficient matrices $A_j$ and a full covariance matrix $\Sigma_u$ capturing contemporaneous correlation. Each equation can be estimated by OLS (equation-by-equation), which is efficient under Gaussianity.

Key issues:

- **Stationarity**: all eigenvalues of the companion matrix must lie inside the unit circle; equivalently, $\det(I - A_1 z - \dots - A_p z^p) \neq 0$ for $|z|\le1$.
- **Granger causality**: $y_i$ Granger-causes $y_j$ if lags of $y_i$ improve forecasts of $y_j$ beyond lags of $y_j$ itself; tested by Wald tests on excluded coefficients. Note this is predictive causality, not structural causation (see Part IX on causal inference).
- **Impulse responses**: orthogonalized (via Cholesky of $\Sigma_u$) or generalized responses trace the effect of a shock through the system; ordering matters for Cholesky, motivating structural VARs with economic restrictions.
- **Forecasting**: VAR forecasts iterate the matrix recursion; forecast error variance grows through the companion matrix powers.

Worked example: a bivariate VAR(1) for $(\text{inflation}_t, \text{unemployment}_t)$ might yield $A_1 = \begin{pmatrix} 0.5 & -0.1 \\ 0.05 & 0.8 \end{pmatrix}$; eigenvalues $\approx 0.5, 0.8$ inside the unit circle → stationary. The cross-coefficients encode whether inflation predicts unemployment changes and vice versa.

## 6. Cointegration and VECM

Two or more $I(1)$ series may share stochastic trends. **Cointegration** means a linear combination $\beta' y_t$ is stationary even though each $y_{it}$ is not: e.g., log consumption and log income both trend, but their difference (the saving rate) is stationary. This is precisely the resolution of the spurious-regression problem of Chapter 037: regressing one $I(1)$ series on another without accounting for cointegration yields nonsense coefficients; with cointegration, the regression is meaningful (superconsistent estimation of $\beta$).

The **error-correction model (VECM)** reparameterizes the VAR in terms of the stationary combination:

$$\Delta y_t = \Pi y_{t-1} + \Gamma_1 \Delta y_{t-1} + \dots + \Gamma_{p-1}\Delta y_{t-p+1} + u_t,$$

where $\Pi = \alpha \beta'$ has rank $r < k$ (the cointegrating rank). $\alpha$ is the $k\times r$ **adjustment matrix** (how each series corrects toward equilibrium) and $\beta$ is the $k\times r$ **cointegrating matrix** (the long-run relationships). If $r=0$ the series are independent random walks; if $r=k$ the system is already stationary (no cointegration needed).

**Granger's representation theorem**: cointegrated $I(1)$ systems have VECM representations, and VECM systems have cointegrated $I(1)$ solutions—estimation proceeds by reduced-rank regression or Johansen's maximum-likelihood procedure, with tests (trace, max-eigenvalue) for the cointegrating rank.

Worked example: two series $y_{1t}, y_{2t}$ each random walks but with $y_{1t} - y_{2t}$ stationary: $\Delta y_{1t} = -\alpha(y_{1,t-1}-y_{2,t-1}) + u_{1t}$, $\Delta y_{2t} = +\alpha(y_{1,t-1}-y_{2,t-1}) + u_{2t}$. When $y_1$ exceeds $y_2$, both adjust back; the common stochastic trend drives both levels. This error-correction dynamics is the workhorse of applied macroeconometrics.

## 7. Dynamic Factor Models

When many series share common drivers, the **dynamic factor model** writes

$$y_t = \Lambda f_t + e_t, \qquad f_t = A_1 f_{t-1} + \dots + A_p f_{t-p} + \eta_t,$$

where $f_t$ is a low-dimensional latent factor process, $\Lambda$ the loading matrix, and $e_t$ idiosyncratic noise. Factors summarize comovement; estimation uses principal components for the static part followed by time-series modeling of the factors, or state-space/EM estimation for the dynamic version. Applications: yield curves (level/slope/curvature factors), nowcasting GDP from many indicators, and dimensionality reduction in large panels (relates to Part XX high-dimensional methods).

## 8. Practical Pitfalls

- **VAR instability**: including too many lags or nonstationary series without cointegration produces explosive forecasts; always check eigenvalues and difference/integrate appropriately.
- **Ordering sensitivity**: Cholesky-orthogonalized impulse responses depend on variable ordering; report generalized responses or estimate structural restrictions.
- **Overparameterization**: a $k$-variate VAR($p$) has $k^2 p + k$ parameters; with $k=20$, $p=4$ that is over 1,600 parameters—use information criteria, Bayesian shrinkage (Chapter 040 notes Bayesian TS), or factor structure.
- **Kalman initialization**: diffuse initial states need exact diffuse initialization or large-$P_1$ approximations; wrong initialization distorts early likelihood contributions.
- **Non-Gaussianity**: the standard filter assumes Gaussian disturbances; heavy tails require robust or particle filters (Chapter 040).
- **Cointegration rank uncertainty**: trace-test results can be borderline; sensitivity analysis across ranks is prudent.

## 9. Further Extensions within the State-SSpace Framework

The linear Gaussian state-space model is the template; many advanced models are variations on it.

- **Regression with time-varying coefficients**: put the regression coefficients into $\alpha_t$ with a transition equation; this is the Kalman-filter approach to rolling regressions and yields time-varying parameter estimates with standard errors (used in finance for time-varying betas).
- **Non-Gaussian and nonlinear filters**: heavy-tailed or discrete observations call for the extended Kalman filter (linearize), unscented filter (sigma points), or particle filter (sequential Monte Carlo); the latter handles genuinely nonlinear/non-Gaussian models such as stochastic volatility (Chapter 040).
- **Structural models with cycles**: the Harvey structural model adds a stochastic cycle $\gamma_t = \rho\gamma_{t-1} + \kappa_{t-1}\sin\lambda + \kappa_t\cos\lambda + \omega_t$ with frequency $\lambda$, capturing business-cycle-type oscillations that ARMA approximates only with many lags.
- **Bayesian state-space**: placing priors on system matrices and running MCMC or particle MCMC gives full posterior predictive distributions, useful for small samples and for propagating parameter uncertainty into forecast intervals (Bayesian time series is treated further in Chapter 040).
- **Point-process and high-frequency extensions**: when observations arrive at irregular event times (transactions, earthquakes), continuous-time state-space models or point-process state-space hybrids replace the discrete-time recursions.

## 10. Multivariate Diagnostics and Forecast Combination

For VAR systems, standard diagnostics mirror univariate practice: residual whiteness per equation (Ljung–Box on each residual series), normality of $u_t$ (Mahalanobis-distance checks, Mardia's test), stability (companion eigenvalues inside unit circle), and forecast-error cross-correlation. For state-space models, the standardized innovations $v_t / \sqrt{F_t}$ should be iid $N(0,1)$; autocorrelation or changing variance in innovations signals misspecification.

Forecast combination deserves a final note: when several models (VAR, factor, univariate benchmarks) are plausible, simple averages of their forecasts frequently outperform any single model—a robust empirical regularity documented in the forecasting literature. Combination also mitigates the risk of committing to a wrong model class, at the cost of interpretability.

## 11. Estimation, Diagnostics, and Software in Practice

The state-space framework's practical advantage over ARIMA is that estimation and diagnostics are unified: any linear Gaussian model has an exact likelihood (via the Kalman innovations) that can be maximized numerically, and residual diagnostics reduce to checking that standardized innovations $v_t/\sqrt{F_t}$ are iid $N(0,1)$.

**Estimating unknown system matrices.** Parameters can appear in $T$, $Z$, $Q$, $H$, and the initial state distribution. For the local-level model the unknowns are $(\sigma_\eta^2, \sigma_\varepsilon^2)$; MLE optimizes the Gaussian log-likelihood. A practical issue is that variance components can hit the boundary ($\hat\sigma_\eta^2 = 0$ implies no signal—just noise, or $\hat\sigma_\varepsilon^2 = 0$ implies a deterministic trend); constrained optimization or the profile likelihood (concentrating out scale) helps. For seasonal and multivariate models the number of free parameters grows quickly; restricted maximum likelihood (REML) or Bayesian priors on system matrices mitigate overfitting.

**Diffuse initialization.** When the initial state is unknown with large variance (e.g., the level at $t=1$ for a nonstationary series), exact diffuse initialization treats the first $d$ observations separately and starts the filter with an infinite-variance state; approximate methods use $P_1 = \kappa I$ with $\kappa = 10^7$–$10^{10}$. Using a stationary initialization for a nonstationary model distorts early likelihood values and can bias parameter estimates—an important subtlety documented in Durbin & Koopman (2012).

**Non-Gaussian extensions.** The standard filter assumes Gaussian disturbances. For heavy-tailed or discrete observations (counts, binary outcomes, returns with outliers), the filter must be replaced: the **extended Kalman filter** linearizes nonlinear measurement equations; the **unscented Kalman filter** propagates sigma points through the nonlinearity; the **particle filter** (sequential Monte Carlo, Chapter 63) handles arbitrary nonlinear/non-Gaussian dynamics at higher computational cost. Stochastic volatility models (§9) typically require one of these approximate filters or full Bayesian MCMC.

**Software.** The dominant implementations are **R** (`StructTS`, `KFAS`, `bssm`, `dlm`, `marss` for multivariate), **Python** (`statsmodels.tsa.statespace`, `pykalman`), **Julia** (`StateSpaceModels.jl`), and **MATLAB** (`ssm` via the Econometrics toolbox). `statsmodels.tsa.statespace` exposes a flexible `MLEModel`/`SARIMAX`-style interface where custom state-space models are built by specifying system matrices as functions of parameters; `SARIMAX` itself is a state-space model, so ARIMA estimation flows through the same Kalman machinery. For applied work the key choice is whether the model's structure is easier expressed in ARMA form or state-space form—equivalent models give identical likelihoods.

**Forecasting in practice.** State-space forecasts produce full predictive distributions, not just point forecasts: the $h$-step ahead predictive mean is $Z T^h a_{t+1}$ and its variance accumulates $P$ and disturbance covariances. For models with time-varying parameters, forecast intervals can *narrow* when the state is well-estimated—an advantage over ARIMA intervals that assume fixed parameters. Prediction intervals should always be validated by empirical coverage on holdout data, since Gaussian intervals undercover for heavy-tailed innovations.

## 12. Model Selection: State-Space vs. ARIMA vs. Structural

A recurring practical question is which framework to use. The answer is that they are nested, not competing:

- **ARIMA(p,d,q) is a state-space model** with a specific (stationary-after-differencing) structure; `statsmodels` fits it via the state-space form internally.
- **Exponential smoothing is a state-space model** with a specific error-correction structure (ETS taxonomy); the same likelihood-based selection applies.
- **Structural time-series models** (level + trend + seasonal + cycle) are state-series models chosen by interpretability rather than parsimony; they use more parameters but each has a clear meaning.

Model selection therefore reduces to comparing models on the *same* likelihood: AIC/BIC on the exact Gaussian likelihood, or cross-validation/rolling-origin evaluation for predictive accuracy. The state-space framework's advantage is that *any* of these can be compared on equal footing, including models with regression effects, time-varying coefficients, and missing data that ARIMA cannot handle natively. When in doubt, start with a structural model for interpretability, check whether simpler ARIMA/ETS forms suffice via likelihood-ratio or information criteria, and always validate forecasts on holdout data rather than trusting in-sample fit.

## 13. Conclusion / Synthesis

State-space models subsume ARIMA, exponential smoothing, and structural models under one estimation and forecasting framework, handle missing and irregular data naturally, and yield exact likelihoods via the Kalman filter. On the multivariate side, VAR models capture cross-series dependence, VECM/cointegration resolves the spurious-regression problem for integrated systems, and dynamic factor models compress high-dimensional comovement. Together with Chapter 038's univariate toolkit and Chapter 040's extensions to volatility, nonlinearity, and Bayesian computation, this completes the classical forecasting stack before the advanced models.

## Cross-References

- Chapter 038 (Classical Univariate Models; STAT-10-038)
- Chapter 037 (Time Series Foundations; STAT-10-037)
- Chapter 040 (Volatility Models and Advanced Forecasting; STAT-10-040)
- Part IX DOE/Causal: Granger causality vs. structural causation distinction
- Part XX High-Dimensional: large-panel and factor-model extensions

## References / Further Reading

- Durbin, J., & Koopman, S. J. (2012). *Time Series Analysis by State Space Methods* (2nd ed.). Oxford University Press.
- Harvey, A. C. (1990). *Forecasting, Structural Time Series Models and the Kalman Filter*. Cambridge University Press.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Hyndman, R. J., Koehler, A. B., Ord, J. K., & Snyder, R. D. (2008). *Forecasting with Exponential Smoothing: The State Space Approach*. Springer.
- Shumway, R. H., & Stoffer, D. S. (2017). *Time Series Analysis and Its Applications* (4th ed.). Springer.
- Lutkepohl, H. (2005). *New Introduction to Multiple Time Series Analysis*. Springer.
- Johansen, S. (1995). *Likelihood-Based Inference in Cointegrated Vector Autoregressive Models*. Oxford University Press.
- Stock, J. H., & Watson, M. W. (2011). Dynamic factor models. In *Oxford Handbook of Economic Forecasting*.
