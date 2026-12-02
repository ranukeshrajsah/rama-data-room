---
domain_id: STAT-26-101
title: Statistical Procedure Catalogue II — Causal Inference, Time Series, Survival, Spatial, Bayesian Computation, Robust and Nonparametric Methods, ML Evaluation, and Uncertainty Quantification
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p26
keywords: [propensity score, inverse probability weighting, difference-in-differences, regression discontinuity, instrumental variables, ARIMA, state-space, Cox model, Kaplan-Meier, kriging, MCMC, Metropolis-Hastings, robust regression, kernel density, cross-validation, conformal prediction, sensitivity analysis]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/26_METHOD_MODEL_ENCYclopedias/CH101_STATISTICAL_PROCEDURE_CATALOGUE_II_CAUSAL_TIMESERIES_SURVIVAL_SPATIAL_BAYESIAN_COMPUTATION_ROBUST_NONPARAMETRIC_ML_EVAL_UQ.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Statistical Procedure Catalogue II — Causal Inference, Time Series, Survival, Spatial, Bayesian Computation, Robust and Nonparametric Methods, ML Evaluation, and Uncertainty Quantification

## Abstract

This chapter continues the statistical procedure catalogue begun in Chapter 100, covering procedures for the data structures and inferential problems that classical i.i.d. procedures cannot handle: causal-inference procedures (propensity-score matching and weighting, inverse-probability weighting, outcome regression, doubly robust estimation, instrumental variables, regression discontinuity, difference-in-differences, synthetic control, mediation analysis); time-series procedures (decomposition, ARIMA/SARIMA, state-space/Kalman filtering, exponential smoothing, volatility models, forecast evaluation); survival procedures (Kaplan–Meier, Nelson–Aalen, log-rank, Cox proportional hazards, parametric survival, competing risks); spatial procedures (variogram estimation, kriging, spatial regression diagnostics); Bayesian computational procedures (grid and Laplace approximation, MCMC — Metropolis–Hastings, Gibbs, Hamiltonian Monte Carlo/NUTS, variational inference, importance sampling); robust and nonparametric procedures (M/S-estimators, rank tests, kernel estimation, local polynomial regression, spline smoothing); machine-learning evaluation procedures (train/validation/test splits, cross-validation for prediction, calibration assessment, proper scoring rules, conformal prediction); and uncertainty-quantification procedures (sensitivity analysis, propagation of uncertainty, global sensitivity indices). Each entry uses the compact template — purpose, data and assumptions, algorithm, justification, implementation, output and interpretation, diagnostics and failures, alternatives, limitations and misuse, worked example, references — consistent with Chapter 100. Deeper treatments appear in the domain chapters cited in each entry and in the model encyclopedia of Chapters 102–103.

## Keywords

Propensity score, inverse probability weighting, difference-in-differences, regression discontinuity, instrumental variables, ARIMA, state-space, Cox model, Kaplan–Meier, kriging, MCMC, Metropolis–Hastings, robust regression, kernel density, cross-validation, conformal prediction, sensitivity analysis.

## 1. Scope and Entry Template

The procedures below differ from Chapter 100's entries in that the *unit of analysis* is no longer a single i.i.d. draw: observations may be clustered, dependent in time or space, subject to censoring, or confounded by treatment assignment. Each entry still follows the same template (Purpose; Data and assumptions; Algorithm; Justification; Implementation; Output and interpretation; Diagnostics and failures; Alternatives; Limitations and misuse; Worked example; References). Notation follows Chapters 09, 10, 12, 13, 16, and 20: potential outcomes $Y(1), Y(0)$ with observed $Y = T Y(1) + (1-T)Y(0)$; survival data $(T_i, \delta_i)$ with event time and censoring indicator; spatial locations $s_i \in \mathbb{R}^2$; posterior $\pi(\theta \mid y) \propto L(\theta)\pi(\theta)$.

## 2. Causal-Inference Procedures

The estimand is usually the average treatment effect $\tau = E[Y(1) - Y(0)]$ or the conditional effect $\tau(x) = E[Y(1)-Y(0)\mid X=x]$; identification conditions — consistency, positivity, exchangeability — are treated in Chapter 35, and estimation theory in Chapters 36 and 80.

### 2.1 Propensity-score matching and subclassification

**Purpose.** Balance observed covariates between treated and control groups by matching on the propensity score $e(x) = P(T=1\mid X=x)$. **Data and assumptions.** Requires all confounders observed (selection on observables); sufficient overlap ($0 < e(x) < 1$); matching estimators are consistent under unconfoundedness given $X$. **Algorithm.** (i) Estimate $e(x)$ by logistic regression or boosting (Chapter 36); (ii) match each treated unit to nearest control(s) on $\hat e(x)$ within a caliper; (iii) estimate $\tau$ as the mean within-pair difference (ATT) or via subclassification (stratify on score quintiles, compare means within strata, average). **Justification.** Rosenbaum & Rubin (1983) showed balancing on $e(x)$ suffices for bias reduction under unconfoundedness; subclassification bounds residual bias when the score is estimated. **Implementation.** Check balance on *all* covariates (standardized mean differences < 0.1 is conventional, not a theorem); caliper choice trades bias for variance; matching without replacement discards controls — document the effective sample. **Output and interpretation.** ATT or ATE estimate plus balance tables; the estimand is the effect on the matched treated population, not necessarily the whole sample. **Diagnostics and failures.** Poor overlap (no matches in tails), estimated-score overfitting (use cross-fitting), unmeasured confounding (invisible to diagnostics — run sensitivity analyses, §8.1). **Alternatives.** IPW, doubly robust estimation, full matching, coarsened exact matching. **Worked example.** Job-training program evaluation: match treated workers to controls on age, education, prior earnings; within-pair earnings difference estimates ATT = $1,840 (SE 512) after confirming covariate balance. **References.** Rosenbaum & Rubin (1983), *Biometrika* 70:41–55; Austin (2011), *Pharmacoepidemiology* 24:1140–1147; Chapter 36.

### 2.2 Inverse-probability weighting (IPW) and doubly robust estimation

**Purpose.** Estimate ATE by weighting each observation by the inverse of its probability of receiving its observed treatment: $\hat\tau_{IPW} = n^{-1}\sum_i [T_i Y_i/\hat e(X_i) - (1-T_i)Y_i/(1-\hat e(X_i))]$ (Hájek normalization preferred). **Data and assumptions.** Positivity and unconfoundedness; propensity estimated by a flexible classifier. **Justification.** IPW creates a pseudo-population where treatment is independent of $X$; consistency requires the propensity model correct. **Implementation.** Stabilized weights, trimming extreme weights (document the trimming rule), robust (sandwich) standard errors, and bootstrap that re-estimates $e(x)$ each replicate. **Output and interpretation.** ATE with weights' distribution reported (ESS of weights = $(\sum w_i)^2/\sum w_i^2$). **Failures.** Extreme weights inflate variance; misspecified propensity biases everything. **Alternatives.** Augmented IPW / AIPW: $\hat\tau_{AIPW} = n^{-1}\sum_i [\hat\mu_1(X_i) - \hat\mu_0(X_i) + T_i(Y_i-\hat\mu_1(X_i))/\hat e_i - (1-T_i)(Y_i-\hat\mu_0(X_i))/(1-\hat e_i)]$ is *doubly robust*: consistent if either the outcome models $\hat\mu_t$ or the propensity $\hat e$ is correct — the single most valuable property in applied causal work. **References.** Robins, Rotnitzky & Zhao (1994), *JASA* 89:846–866; Chernozhukov et al. (2018), *Econometrics Journal* 21:C1–C68 (double/debiased machine learning); Chapter 44.

### 2.3 Instrumental variables, regression discontinuity, difference-in-differences, synthetic control

- **IV / 2SLS.** Purpose: identify effects when treatment is confounded but a valid instrument $Z$ shifts treatment without affecting the outcome directly. Algorithm: first stage $T = \pi_0 + \pi_1 Z + v$; second stage $Y = \alpha + \tau T + u$ using $\hat T$; equivalently 2SLS formula. Justification: Wald estimand $\tau = \mathrm{Cov}(Y,Z)/\mathrm{Cov}(T,Z)$ under exclusion and relevance. Failures: weak instruments (first-stage $F < 10$ rule of thumb; use Anderson–Rubin confidence sets), invalid exclusion, heterogeneous effects give a weighted average (Angrist & Imbens 1994). References: Angrist, Imbens & Rubin (1996); Chapter 36.
- **Regression discontinuity (RDD).** Purpose: identify effects at a cutoff using units just above/below it. Algorithm: local polynomial regression of $Y$ on running variable $R$ separately on each side within bandwidth $h$; estimate jump $\tau = \lim_{r\downarrow c}E[Y|R=r] - \lim_{r\uparrow c}E[Y|R=r]$. Justification: continuity of potential outcomes at the cutoff makes the jump causal (Hahn, Todd & van der Klaauw 2001). Diagnostics: density discontinuity at cutoff (McCrary test), bandwidth sensitivity, covariate balance. Failures: manipulation of the running variable invalidates the design.
- **Difference-in-differences (DiD).** Purpose: identify effects from panel data using parallel-trends assumption: $\tau = (\bar Y_{T,post} - \bar Y_{T,pre}) - (\bar Y_{C,post} - \bar Y_{C,pre})$ (or regression equivalent). Diagnostics: pre-trend tests (with caution — they test a null that fails only with power), event-study plots. Failures: differential trends, anticipation, composition changes. Modern extensions: Callaway–Sant'Anna estimators for staggered adoption (2021), Sun–Abraham (2021), two-way fixed effects pitfalls (de Chaisemartin & D'Haultfœuille 2020). References: Chapter 36.
- **Synthetic control.** Purpose: estimate the effect on a treated unit by constructing a weighted average of donor units matching pre-treatment outcomes. Algorithm: minimize $\|X_1 - X_0 W\|$ over simplex weights $W$ (pre-treatment fit), then compare treated trajectory to synthetic. Justification: implicit factor model on untreated potential outcome (Abadie, Diamond & Hainmueller 2010). Diagnostics: placebo tests on donor units, ratio of post/pre RMSPE. Failures: few donors, poor pre-fit, spillovers. **Worked example.** California tobacco control program (Proposition 99): synthetic California from 38 states reduces per-capita cigarette sales by ~26 packs/year post-1988 — the canonical demonstration. References: Abadie, Diamond & Hainmueller (2010), *JASA* 105:493–505; Abadie (2021), *American Economic Review* 111:1810–1851.

### 2.4 Mediation and longitudinal causal procedures

**Mediation analysis.** Decompose the total effect into direct and indirect paths through a mediator $M$: natural direct/indirect effects via the mediation formula under sequential ignorability (Imai, Keele & Tingley 2010); implementation via `mediation` package or g-computation; failures: exposure-induced confounding, post-treatment confounding. **G-computation / g-formula.** For longitudinal treatments, iteratively regress each time point on history and standardize over the target regime — the algorithmic core of marginal structural models (Robins 1986; Chapter 36). **Time-varying confounding** is handled by IPW of marginal structural models or g-computation, never by adjusting for post-treatment covariates in a single regression (which blocks causal paths).

## 3. Time-Series Procedures

### 3.1 Decomposition, differencing, and ACF diagnostics

**Purpose.** Separate trend, seasonality, and irregular components; induce stationarity. **Algorithm.** Classical decomposition: moving-average filters for trend/cycle, seasonal indices or seasonal differencing $(1-B^s)y_t$; unit-root testing via augmented Dickey–Fuller or KPSS (note they test different nulls — ADF tests unit root, KPSS tests stationarity); differencing order chosen by ACF/PACF inspection and information criteria. **Failures:** spurious regression of independent random walks (Granger–Newbold 1974); overdifferencing inflates variance; seasonality assumed constant fails with evolving seasonality. **References.** Chapter 37.

### 3.2 ARIMA/SARIMA and state-space estimation

**Purpose.** Model the autocorrelation structure of (possibly differenced) series. **Algorithm.** Identify $(p,d,q)$ from PACF/ACF and IC minimization; estimate by exact maximum likelihood (state-space/Kalman or CSS); diagnose via residual ACF, Ljung–Box test, and standardized residual plots; forecast with prediction intervals from the state covariance. SARIMA adds seasonal $(P,D,Q)_s$ operators; ARIMAX adds exogenous regressors. **State-space/Kalman.** Represent any ARIMA/structural model as $\alpha_{t+1} = T\alpha_t + R\eta_t$, $y_t = Z\alpha_t + \varepsilon_t$; the Kalman filter gives exact likelihood via prediction-error decomposition $\log L = -\frac{n}{2}\log 2\pi - \frac12\sum_t [\log|F_t| + v_t^2/F_t]$; handles missing data and irregular spacing naturally; the smoother ($\hat\alpha_{t|n}$) powers signal extraction and EM estimation of parameters (Harvey 1989; Durbin & Koopman 2012). **Failures:** Gaussian likelihoods for heavy-tailed innovations (use robust/Student-$t$ filters or GARCH); structural breaks invalidate fixed-parameter forecasts (Chapter 82, change-point detection); model selection uncertainty ignored. **Worked example.** Airline passengers: log-transform, seasonal difference $(1-B)(1-B^{12})$, fit ARIMA(0,1,1)(0,1,1)₁₂ — the Box–Jenkins airline model — residual diagnostics clean, 12-step forecast intervals widen appropriately. References: Box, Jenkins & Reinsel (2015); Chapters 37–39.

### 3.3 Exponential smoothing and volatility models

**ETS(A,Ad,A)** (Holt–Winters with damped trend) recursively updates level/ trend /seasonal components with smoothing parameters chosen by likelihood or grid search; strong for short horizons, weaker for long ones. **GARCH(p,q)**: $\sigma_t^2 = \omega + \sum \alpha_i \varepsilon_{t-i}^2 + \sum \beta_j \sigma_{t-j}^2$ models volatility clustering; estimation by Gaussian QMLE (consistent under correct mean/variance specification even with non-Gaussian errors); diagnostics: standardized residuals uncorrelated, ARCH-LM test on residuals. **Failures:** GARCH assumes symmetric shocks — use EGARCH/GJR for leverage effects; QMLE standard errors need sandwich corrections under non-normality; long-memory alternatives (FIGARCH) have weak identification. References: Hyndman et al. (2008), *Springer Series in Statistics*; Bollerslev (1986), *Journal of Econometrics* 31:307–327; Chapter 40.

### 3.4 Forecast evaluation

**Purpose.** Compare forecasts honestly. **Metrics:** MAE, RMSE, MASE (scaled by naive benchmark), sMAPE; for probabilistic forecasts use proper scoring rules — log score, Brier score, CRPS (Chapter 81). **Procedure:** evaluate on a genuine holdout or rolling-origin backtest, never on data used for fitting; Diebold–Mariano test compares predictive accuracy of two forecasts accounting for autocorrelated loss differentials. **Failures:** in-sample fit is not forecast skill; choosing the metric after seeing results is researcher degrees of freedom; probabilistic forecasts judged only by point metrics miss calibration. References: Hyndman & Athanasopoulos (2021), *Forecasting: Principles and Practice*; Diebold & Mariano (1995), *Journal of Business & Economic Statistics* 13:253–263.

## 4. Survival and Reliability Procedures

Data: $(T_i, \delta_i, X_i)$ where $T_i$ is observed time, $\delta_i \in \{0,1\}$ event indicator (right-censoring shown; left/interval censoring needs Turnbull or specialized likelihoods — Chapter 45).

### 4.1 Nonparametric estimators

- **Kaplan–Meier** $\hat S(t) = \prod_{t_j \le t}(1 - d_j/n_j)$: product-limit estimator of survival; step function with jumps at event times; Greenwood's formula gives pointwise standard errors and log-log CIs. **Failures:** undefined beyond last event time if the largest observation is censored; median undefined if $\hat S$ never drops below 0.5.
- **Nelson–Aalen** $\hat H(t) = \sum_{t_j\le t} d_j/n_j$ for cumulative hazard; $\hat S = \exp(-\hat H)$; more stable than KM for small risk sets.
- **Log-rank test.** Compares survival curves under $H_0: S_1 = S_2$ by summing observed-minus-expected events across strata; $\chi^2$ with 1 df; weights events by risk-set size. **Failures:** tests any difference in hazard ordering, not proportional hazards; insensitive to late differences when early risk sets dominate. Peto–Peto modification is more robust.

### 4.2 Regression procedures

- **Cox proportional hazards.** $h(t\mid X) = h_0(t)\exp(X^\top\beta)$; partial likelihood $L(\beta) = \prod_j [\exp(X_j^\top\beta)/\sum_{k\in R_j}\exp(X_k^\top\beta)]^{d_j}$ eliminates the baseline hazard; estimated by Newton–Raphson on the partial score; baseline hazard recovered via Breslow or Efron estimator; hazard ratios $\exp(\hat\beta)$ with robust/sandwich SEs for clustering. **Diagnostics:** Schoenfeld residuals test time-varying effects (Grambsch–Therneau 1994); functional form via martingale residuals. **Failures:** non-PH effects need time-varying coefficients or stratification; ties handled by Breslow/Efron approximation (exact for small ties).
- **Parametric models.** Accelerated failure time (AFT): $\log T = X^\top\beta + \sigma\varepsilon$ with extreme-value/logistic/normal $\varepsilon$; Weibull AFT equals PH when shape is constant; log-logistic/ log-normal commonly fit; full likelihood handles censoring exactly. **Competing risks.** Cumulative incidence functions estimated by Aalen–Johansen; cause-specific Cox models or Fine–Gray subdistribution hazards (Fine & Gray 1999) for covariate effects on the cumulative incidence. **Recurrent events.** Andersen–Gill or Prentice–Williams–Peterson models (Chapter 45). **Worked example.** Two-arm oncology trial: KM curves + log-rank $p=0.003$; Cox HR = 0.62 (95% CI 0.46–0.83); Schoenfeld test $p=0.4$ supports PH; median survival gain reported with confidence intervals from the KM curve. References: Cox (1972), *JRSS-B* 34:187–220; Kaplan & Meier (1958), *JASA* 53:457–481; Chapter 45.

## 5. Spatial Procedures

### 5.1 Variogram estimation and kriging

**Purpose.** Model spatial dependence $\gamma(h) = \frac12 E[(Z(s) - Z(s+h))^2]$ and predict at unobserved locations. **Algorithm.** (i) Compute empirical semivariogram $\hat\gamma(h) = \frac{1}{2|N(h)|}\sum_{(i,j)\in N(h)}(z_i - z_j)^2$ over distance bins; (ii) fit a parametric model — spherical, exponential, Gaussian, Matérn — by weighted least squares or REML; (iii) ordinary kriging solves the kriging system $\begin{pmatrix}\Gamma & \mathbf{1}\\ \mathbf{1}^\top & 0\end{pmatrix}\begin{pmatrix}\lambda\\ \mu\end{pmatrix} = \begin{pmatrix}\gamma_0\\ 1\end{pmatrix}$ for weights $\lambda$ minimizing prediction variance subject to unbiasedness; universal kriging adds polynomial trend terms; the kriging variance is the model-based prediction variance, not a sampling variance. **Diagnostics.** Variogram fit quality (visual + weighted residuals), cross-validation RMSE, check for anisotropy and nonstationarity; multiple plausible variogram models → ensemble predictions or Bayesian model averaging. **Failures.** Kriging variance can be overconfident under variogram misspecification (use bootstrap or Bayesian kriging for honest UQ); clustered sampling inflates kriging variance deceptively. **References.** Cressie (1993), *Statistics for Spatial Data*; Diggle & Ribeiro (2007); Chapter 50.

### 5.2 Spatial regression and areal data

**Spatial regression:** add spatially structured random effects — conditional autoregressive (CAR), simultaneous autoregressive (SAR), or Gaussian process latent effects — to a regression model; estimation by ML/REML/Bayesian MCMC; diagnostics via Moran's $I$ on residuals (significant $I$ means remaining spatial structure — Chapter 49). **Areal data:** counts or rates over polygons use Poisson-lognormal or BYM (Besag–York–Mollié) models; adjacency defined by shared borders or distance-based weights. **Network data:** ERGM and stochastic blockmodels estimate dependence parameters by MLE via MCMC or pseudolikelihood (Chapter 52). **Worked example.** County-level disease rates: BYM model separates structured (CAR) and unstructured spatial effects; posterior smoothed relative risks shrink unstable small-county estimates toward neighbors — the small-area estimation benefit. References: Chapters 49–52.

## 6. Bayesian Computational Procedures

### 6.1 Deterministic approximations

**Grid evaluation.** Feasible only for ≤ ~4 parameters; normalizes the posterior on a grid — exact up to discretization, useless in higher dimensions. **Laplace approximation.** Approximate posterior by a Gaussian centered at the mode with covariance $H^{-1}$ ($H$ = negative Hessian of log-posterior); good for large $n$ and mildly skewed posteriors; fails for multimodal or heavy-tailed posteriors. **INLA** (Integrated Nested Laplace Approximation, Rue et al. 2009) extends this to latent Gaussian models — GLMMs, spatial, survival — by integrating latent fields and approximating hyperparameters on a grid; orders of magnitude faster than MCMC for a restricted but important model class. References: Rue, Martino & Chopin (2009), *JRSS-B* 71:319–392.

### 6.2 MCMC procedures

**Metropolis–Hastings (MH).** Proposal $q(\theta'\mid\theta)$, accept with probability $\min(1, \pi(\theta')q(\theta\mid\theta')/\pi(\theta)q(\theta'\mid\theta))$; symmetric random-walk MH needs step-size tuning (target acceptance ~0.234 in high dimensions); independence MH uses an approximation as proposal. **Gibbs sampling.** Cycle through full conditional distributions $\pi(\theta_j\mid\theta_{-j}, y)$; exact when conditionals are available in closed form; suffers when parameters are strongly correlated (slow mixing). **Hamiltonian Monte Carlo / NUTS.** Introduce momentum $p$, Hamiltonian $H = -\log\pi(\theta) + p^\top M^{-1}p/2$; simulate Hamiltonian dynamics with leapfrog steps; accept/reject with $\exp(-\Delta H)$; NUTS (Hoffman & Gelman 2014) adaptively chooses trajectory length — the default engine in Stan, handling hundreds of parameters with gradients via automatic differentiation. **SMC / particle methods.** Sequential Monte Carlo and particle MCMC handle multimodal posteriors and intractable likelihoods where gradient methods struggle (Chapter 63). **Variational inference.** Approximate $\pi(\theta\mid y)$ by the closest member of a tractable family $q(\theta)$ minimizing $KL(q\|\pi)$ — equivalent to maximizing the evidence lower bound (ELBO); mean-field and structured families trade fidelity for speed; diagnostics are weak — always check posterior predictive and importance weights. **Implementation.** Software: Stan, PyMC, NumPyro, Turing.jl, JAGS, NIMBLE (Chapter 85). **Diagnostics.** Trace plots, $\hat R$ (rank-normalized split-$\hat R < 1.01$), effective sample size, divergent transitions in HMC, energy Bayesian fraction of missing information (E-BFMI). **Failures:** multimodality (chains stuck in modes), funnel geometries (non-centered parameterizations fix centered funnel in hierarchical models), label switching in mixture models (post-process or constrain). **References.** Metropolis et al. (1953), *JCP* 21:1087–1091; Hastings (1970), *Biometrika* 57:97–109; Geman & Geman (1984), *IEEE TPAMI* 6:721–741; Neal (2011), *Handbook of MCMC*; Gelman et al. (2013), *BDA3*; Chapter 79.

### 6.3 Prior sensitivity and posterior checking

**Purpose.** Verify conclusions are not artifacts of the prior. **Algorithm.** Refit with alternative priors (wider, different family, empirical-Bayes hyperparameters); report the range of posterior summaries; if conclusions flip, report the sensitivity explicitly. **Prior predictive checks** simulate data from the prior and compare to observed data for gross prior-data conflict; **posterior predictive checks** simulate $y^{rep}$ from the posterior predictive and compare test quantities $T(y^{rep})$ vs $T(y)$ — a $p$-value near 0 or 1 flags misfit (Gelman, Meng & Stern 1996). **Limitations.** Posterior predictive $p$-values are not uniform under the model (they are conservative); multiple test quantities invite selection. References: Gelman et al. (2013), ch. 6; McElreath (2020).

## 7. Robust and Nonparametric Procedures

### 7.1 Robust estimation

**M-estimators** minimize $\sum_i \rho((y_i - x_i^\top\beta)/\hat\sigma)$ with Huber $\rho$ (efficient ~95% under normality, bounded influence) or Tukey bisquare (higher breakdown, redescending); S-estimators maximize a robust scale of residuals (breakdown ~50%); MM-estimators combine high breakdown with high efficiency. **Scale:** median absolute deviation $\mathrm{MAD} = 1.4826\,\mathrm{median}|x_i - \tilde x|$ (consistent for normal $\sigma$); Qn and Sn estimators for multivariate scale. **Diagnostics.** Weight plots, residual outlier tests (adjusted boxplot, Mahalanobis with robust covariance — MCD estimator), influence function values; breakdown point reported alongside efficiency. **Failures.** Redescending estimators have multiple local minima — need good starting values (e.g., least median of squares); masking and swamping in outlier detection. References: Huber (1981), *Robust Statistics*; Maronna, Martin & Yohai (2019), *Robust Statistics: Theory and Methods*; Chapter 42.

### 7.2 Nonparametric procedures

**Kernel density estimation.** $\hat f_h(x) = (nh)^{-1}\sum_i K((x - X_i)/h)$; bandwidth by Silverman's rule $h = 0.9\min(\hat\sigma, \mathrm{IQR}/1.34)n^{-1/5}$ or cross-validation; boundary bias corrected by reflection or boundary kernels; multivariate KDE suffers the curse of dimensionality — use only in $d \le 3$–4. **Local polynomial regression** (local linear/quadratic) estimates $m(x) = E[Y|X=x]$ without parametric form; bandwidth via plug-in or CV; boundary behavior far better than kernel regression. **Smoothing splines.** Minimize $\sum_i (y_i - f(x_i))^2 + \lambda\int f''(x)^2 dx$; solution is a natural cubic spline with knots at data points; $\lambda$ by GCV; equivalent to a mixed model (Chapter 41). **Rank-based tests.** Wilcoxon signed-rank (paired/single-sample location), Mann–Whitney (two-sample), Kruskal–Wallis (k-sample), Spearman correlation; distribution-free under exchangeability but test different hypotheses than means (stochastic ordering / distributional equality); efficiency ~95% of t-test under normality, much better under heavy tails. **Failures.** Bandwidth choice dominates KDE error; nonparametric tests lose power for specific alternatives; kernel methods fail in high dimensions. References: Wand & Jones (1995), *Kernel Smoothing*; Chapter 41.

## 8. Machine-Learning Evaluation Procedures

### 8.1 Prediction evaluation

**Purpose.** Estimate how a learning algorithm performs on unseen data. **Algorithm.** Split into train/validation/test (typical 60/20/20 or nested CV); tune hyperparameters on validation only; report test performance once; for small data use repeated CV; for dependent data use blocked or time-aware splits (Chapter 57). **Metrics:** classification — accuracy (misleading under imbalance), precision/recall, F1, AUC (rank-based, threshold-free), average precision; regression — RMSE/MAE/ $R^2$ on held-out data; probabilistic — proper scoring rules (log loss, Brier, CRPS) which are strictly proper: minimized only by the true predictive distribution (Gneiting & Raftery 2007). **Calibration.** Reliability diagrams (predicted vs observed frequencies), calibration slope/intercept, isotonic or Platt recalibration; a model can be discriminative yet miscalibrated — report both. **Failures.** Data leakage (preprocessing before split), adaptive analysis on the test set, comparing models without paired tests (Diebold–Mariano for forecasts; paired bootstrap for classifiers), distribution shift invalidating held-out estimates (Chapter 81). **References.** Chapter 57–60; Steyerberg (2019), *Clinical Prediction Models*.

### 8.2 Conformal prediction

**Purpose.** Distribution-free prediction sets with guaranteed marginal coverage. **Algorithm (split conformal).** (i) Train model on proper training set; compute conformity scores $s_i = |y_i - \hat\mu(x_i)|$ (or quantile-based scores); (ii) take the $\lceil (n+1)(1-\alpha)\rceil/n$ quantile $\hat q$ of calibration scores; (iii) prediction set $C(x) = \{y: s(x,y) \le \hat q\}$. **Guarantee.** $P(Y_{n+1} \in C(X_{n+1})) \ge 1-\alpha$ under exchangeability — no distributional assumptions. **Variants.** Full conformal (retrain per candidate — expensive), jackknife+ (leave-one-out, better for unstable models), weighted conformal (covariate shift via likelihood ratios — Tibshirani et al. 2019), conformalized quantile regression (Romano, Patterson & Candès 2019). **Failures/limits.** Marginal coverage only — conditional coverage fails where the model is bad; sets can be uninformatively large; exchangeability is required (time series need adaptive/weighted variants). **References.** Vovk, Gammerman & Shafer (2005); Angelopoulos & Bates (2023), *Foundations and Trends in ML*; Chapter 81.

## 9. Uncertainty Quantification Procedures

**Purpose.** Propagate input uncertainties to outputs with quantified reliability. **Algorithmic families.** (i) *Analytic propagation* — first-order Taylor (delta method) or second-order; fails for nonlinear/threshold models; (ii) *Monte Carlo propagation* — sample inputs from their distributions, push through the model, summarize output distribution; $O(n^{-1/2})$ regardless of dimension; use variance reduction (antithetic, control variates, Latin hypercube — Chapter 62); (iii) *Polynomial chaos / sparse-grid quadrature* — spectral expansions for smooth low-dimensional problems; (iv) *Sensitivity analysis* — Sobol' indices $S_i = V[E(Y|X_i)]/V(Y)$ and total-effect indices decompose output variance by input; Saltelli sampling scheme estimates them; Morris screening for many inputs. **Verification and validation.** UQ is only as good as the input distributions and model fidelity — separate *aleatoric* (inherent) from *epistemic* (model/data) uncertainty (Chapter 81); calibration of predictive distributions checked via PIT histograms and coverage plots. **Failures.** Correlated inputs treated as independent; MC error confused with physical uncertainty; model-form uncertainty rarely quantified. References: Saltelli et al. (2008), *Global Sensitivity Analysis*; Chapter 81.

## 10. Cross-Cutting Diagnostics and a Unified Workflow

Every entry above reduces to: state the estimand; verify identification/consistency conditions; choose an estimator whose assumptions survive contact with the data structure (dependence, censoring, confounding, nonlinearity); quantify uncertainty with methods that respect the same structure (cluster-robust, design-based, posterior, conformal); then stress-test with sensitivity analyses, placebo tests, or alternative specifications. The recurring failure is applying a procedure outside its assumptions — OLS standard errors to clustered data, KM to left-truncated data, IID bootstrap to time series, parametric likelihoods to heavy tails — each of which produces confident, precise, and wrong answers.

## 11. Conclusion / Synthesis

Catalogue II extends the procedure catalog to the settings where data are not i.i.d.: causal procedures recover counterfactual contrasts under stated identification assumptions; time-series procedures model dependence and produce honest forecast intervals; survival procedures handle censoring; spatial procedures interpolate with quantified kriging variance; Bayesian computational procedures turn posteriors into numbers; robust and nonparametric procedures relax distributional assumptions; ML evaluation procedures estimate generalization honestly; and UQ procedures propagate uncertainty with calibration checks. The same discipline applies throughout: the procedure is a means, the assumptions are the price of admission, and the diagnostics reveal whether the price was paid.

## Cross-References

- Chapter 23 (Interval Estimation; STAT-06-023)
- Chapter 35 (Potential Outcomes and Identification; STAT-09-035)
- Chapter 36 (Causal Estimation Methods; STAT-09-036)
- Chapter 37 (Time Series Foundations; STAT-10-037)
- Chapter 38 (Classical Univariate Models; STAT-10-038)
- Chapter 39 (State Space and Multivariate Models; STAT-10-039)
- Chapter 40 (Volatility and Advanced Forecasting; STAT-10-040)
- Chapter 41 (Nonparametric Inference; STAT-11-041)
- Chapter 42 (Robust Estimation; STAT-11-042)
- Chapter 45 (Survival Foundations; STAT-12-045)
- Chapter 49 (Spatial Data and Autocorrelation; STAT-13-049)
- Chapter 50 (Variance and Kriging; STAT-13-050)
- Chapter 52 (Network Statistics; STAT-13-052)
- Chapter 57 (Learning Foundations; STAT-15-057)
- Chapter 63 (Monte Carlo and MCMC; STAT-16-063)
- Chapter 79 (Modern Bayesian Statistics; STAT-20-079)
- Chapter 80 (Causal Machine Learning; STAT-20-080)
- Chapter 81 (Uncertainty Quantification and Predictive Inference; STAT-20-081)
- Chapter 100 (Statistical Procedure Catalogue I; STAT-26-100)

## References / Further Reading

- Abadie, A., Diamond, A., and Hainmueller, J. (2010). Synthetic control methods for comparative case studies. *JASA* 105(490):493–505.
- Abadie, A. (2021). Using synthetic controls. *American Economic Review* 111(2):1810–1851.
- Angelopoulos, A. N. and Bates, S. (2023). Conformal prediction: a gentle introduction. *Foundations and Trends in Machine Learning* 16(4):494–591.
- Angrist, J. D., Imbens, G. W., and Rubin, D. B. (1996). Identification of causal effects using instrumental variables. *JASA* 91(434):444–455.
- Austin, P. C. (2011). An introduction to propensity score methods for reducing the effects of confounding. *Multivariate Behavioral Research* 46(3):399–424.
- Bollerslev, T. (1986). Generalized autoregressive conditional heteroskedasticity. *Journal of Econometrics* 31(3):307–327.
- Box, G. E. P., Jenkins, G. M., and Reinsel, G. C. (2015). *Time Series Analysis*, 5th ed. Wiley.
- Callaway, B. and Sant'Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. *Journal of Econometrics* 225(2):200–230.
- Chernozhukov, V., Chetverikov, D., Demirer, M., Duflo, E., Hansen, C., Newey, W., and Robins, J. (2018). Double/debiased machine learning for treatment and structural parameters. *Econometrics Journal* 21(1):C1–C68.
- Cox, D. R. (1972). Regression models and life-tables. *JRSS-B* 34(2):187–220.
- Cressie, N. (1993). *Statistics for Spatial Data*, rev. ed. Wiley.
- de Chaisemartin, C. and D'Haultfœuille, X. (2020). Two-way fixed effects estimators with heterogeneous treatment effects. *American Economic Review* 110(9):2964–2996.
- Diebold, F. X. and Mariano, R. S. (1995). Comparing predictive accuracy. *Journal of Business & Economic Statistics* 13(3):253–263.
- Diggle, P. J. and Ribeiro, P. J. (2007). *Model-based Geostatistics*. Springer.
- Durbin, J. and Koopman, S. J. (2012). *Time Series Analysis by State Space Methods*, 2nd ed. Oxford University Press.
- Fine, J. P. and Gray, R. J. (1999). A proportional hazards model for the subdistribution of a competing risk. *JASA* 94(446):496–509.
- Gelman, A., Meng, X.-L., and Stern, H. (1996). Posterior predictive assessment of model fitness via realized discrepancies. *Statistica Sinica* 6:733–760.
- Geman, S. and Geman, D. (1984). Stochastic relaxation, Gibbs distributions, and the Bayesian restoration of images. *IEEE TPAMI* 6(6):721–741.
- Gneiting, T. and Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. *JASA* 102(477):359–378.
- Grambsch, P. M. and Therneau, T. M. (1994). Proportional hazards tests and diagnostics based on weighted residuals. *Biometrika* 81(3):515–526.
- Hahn, J., Todd, P., and van der Klaauw, W. (2001). Identification and estimation of treatment effects with a regression-discontinuity design. *Econometrica* 69(1):201–209.
- Harvey, A. C. (1989). *Forecasting, Structural Time Series Models and the Kalman Filter*. Cambridge University Press.
- Hoffman, M. D. and Gelman, A. (2014). The No-U-Turn Sampler. *JMLR* 15:1593–1623.
- Huber, P. J. (1981). *Robust Statistics*. Wiley.
- Hyndman, R. J. and Athanasopoulos, G. (2021). *Forecasting: Principles and Practice*, 3rd ed. OTexts.
- Hyndman, R. J., Koehler, A. B., Ord, J. K., and Snyder, R. D. (2008). *Forecasting with Exponential Smoothing*. Springer.
- Imai, K., Keele, L., and Tingley, D. (2010). A general approach to causal mediation analysis. *Psychological Methods* 15(4):309–334.
- Kaplan, E. L. and Meier, P. (1958). Nonparametric estimation from incomplete observations. *JASA* 53(282):457–481.
- Maronna, R. A., Martin, R. D., and Yohai, V. J. (2019). *Robust Statistics: Theory and Methods*, 2nd ed. Wiley.
- McElreath, R. (2020). *Statistical Rethinking*, 2nd ed. CRC Press.
- Neal, R. M. (2011). MCMC using Hamiltonian dynamics. In *Handbook of Markov Chain Monte Carlo*. Chapman & Hall/CRC.
- Robins, J. M. (1986). A new approach to causal inference in mortality studies with a sustained exposure period. *Mathematical Modelling* 7:1393–1512.
- Robins, J. M., Rotnitzky, A., and Zhao, L. P. (1994). Estimation of regression coefficients when some regressors are not always observed. *JASA* 89(427):846–866.
- Romberg, D., Patterson, E., and Candès, E. (2019). Conformalized quantile regression. *NeurIPS* 32.
- Rosenbaum, P. R. and Rubin, D. B. (1983). The central role of the propensity score in observational studies for causal effects. *Biometrika* 70(1):41–55.
- Rue, H., Martino, S., and Chopin, N. (2009). Approximate Bayesian inference for latent Gaussian models by using integrated nested Laplace approximations. *JRSS-B* 71(2):319–392.
- Saltelli, A., Ratto, M., Anders, T., et al. (2008). *Global Sensitivity Analysis: The Primer*. Wiley.
- Steyerberg, E. W. (2019). *Clinical Prediction Models*, 2nd ed. Springer.
- Sun, L. and Abraham, S. (2021). Estimating dynamic treatment effects in event studies with heterogeneous treatment effects. *Journal of Econometrics* 225(2):175–199.
- Tibshirani, R. J., Barber, R. F., Candès, E., and Ramdas, A. (2019). Conformal prediction under covariate shift. *NeurIPS* 32.
- Vovk, V., Gammerman, A., and Shafer, G. (2005). *Algorithmic Learning in a Random World*. Springer.
- Wand, M. P. and Jones, M. C. (1995). *Kernel Smoothing*. Chapman & Hall.
