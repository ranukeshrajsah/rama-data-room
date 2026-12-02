---
domain_id: STAT-20-081
title: Uncertainty Quantification and Modern Predictive Inference — Propagation, Conformal Prediction, Scoring Rules, and Monitoring
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p20-21
keywords: [uncertainty quantification, aleatoric uncertainty, epistemic uncertainty, uncertainty propagation, polynomial chaos, conformal prediction, proper scoring rules, calibration, prediction intervals, distribution shift, forecast monitoring]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/20_HIGH_DIMENSIONAL_MODERN/CH081_UNCERTAINTY_QUANTIFICATION_PREDICTIVE_INFERENCE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Uncertainty Quantification and Modern Predictive Inference — Propagation, Conformal Prediction, Scoring Rules, and Monitoring

## Abstract

Every statistical answer is an answer *with uncertainty*. This chapter treats uncertainty quantification (UQ) as a first-class discipline: decomposing total uncertainty into aleatoric (irreducible noise), epistemic (reducible lack of knowledge), and model/structural uncertainty; propagating input uncertainties through models via Monte Carlo, Taylor/delta methods, and polynomial chaos expansions; calibrating predictive distributions; and evaluating forecasts with proper scoring rules (Brier, log score, CRPS, energy score). We then develop modern predictive inference: the distinction between prediction and explanation, predictive distributions vs. point predictions, conformal prediction as a distribution-free method for valid prediction sets under exchangeability, online conformal methods for drift, and forecast monitoring for detecting degradation in production. The chapter emphasizes that a prediction without a calibrated uncertainty statement is not a complete statistical product, and that calibration—not sharpness alone—is the operational criterion for useful uncertainty.

## Keywords

uncertainty quantification, aleatoric uncertainty, epistemic uncertainty, uncertainty propagation, polynomial chaos, conformal prediction, proper scoring rules, calibration, prediction intervals, distribution shift, forecast monitoring

## 1. The Taxonomy of Uncertainty

### 1.1 Sources of uncertainty

Following Der Kiureghian & Ditlevsen (2009) and Smith (2013), uncertainty in a computational prediction $y = f(x; \theta)$ arises from:

- **Aleatoric uncertainty** (statistical uncertainty): irreducible randomness in the data-generating process—measurement noise, stochastic outcomes, sampling variability. Cannot be reduced by more data or better models; only by averaging or risk management.
- **Epistemic uncertainty** (systematic uncertainty): reducible lack of knowledge—parameter uncertainty, model-form uncertainty, missing physics, extrapolation. Reduces with more/better data.
- **Model uncertainty** (model-form / structural): uncertainty about which model is correct—model selection, discretization error, surrogate-model error. Often dominates in complex simulations.

The decomposition is not unique: the boundary between aleatoric and epistemic depends on the modeling choices (e.g., whether measurement error is modeled explicitly or absorbed into residuals). For a predictive distribution $p(y_{\mathrm{new}} | x, \mathcal{D})$, the total uncertainty is the spread of that distribution; decomposing it requires counterfactual experiments (e.g., "what would the posterior look like with infinite data?").

### 1.2 Why the distinction matters

- **Decision-making:** aleatoric uncertainty argues for robust decisions (minimax, chance constraints); epistemic uncertainty argues for gathering more data or model improvement.
- **Communication:** "the model is uncertain because we haven't seen enough data" (epistemic) vs. "the outcome is inherently random" (aleatoric) imply different actions.
- **Diagnostics:** epistemic uncertainty should shrink as $n$ grows; if it doesn't, the model may be misspecified.

## 2. Uncertainty Propagation

### 2.1 The forward problem

Given uncertain inputs $X \sim p_X$ (measurement error, uncertain parameters, environmental variability) and a model $y = f(X)$, the **forward propagation** problem is to find the distribution of $Y = f(X)$. Methods:

- **Monte Carlo propagation:** draw $X^{(s)} \sim p_X$, compute $y^{(s)} = f(X^{(s)})$, use the empirical distribution of $\{y^{(s)}\}$. Simple, general, converges at $O(S^{-1/2})$; expensive for expensive $f$.
- **Taylor/delta method:** linearize $f$ at $\mathbb{E}[X]$: $Y \approx f(\mathbb{E}X) + \nabla f(\mathbb{E}X)^\top (X - \mathbb{E}X)$. Fast but poor for nonlinear $f$ or non-Gaussian $X$.
- **Unscented Kalman filter / unscented transform:** deterministic sigma points capture mean and covariance through $f$ to second order.
- **Polynomial chaos expansion (PCE):** expand $f(X)$ in orthogonal polynomials of $X$ (Wiener–Hermite for Gaussian, Legendre for uniform, etc.):
  $$f(X) \approx \sum_{\alpha} c_\alpha \Psi_\alpha(X),$$
  where $\Psi_\alpha$ are multivariate orthogonal polynomials. Coefficients $c_\alpha$ are computed by projection or regression; the PCE gives moments, Sobol indices (global sensitivity), and surrogate models. PCE is the standard in uncertainty quantification for computational physics (Xiu & Karniadakis 2002).

### 2.2 Inverse problems and data assimilation

The **inverse problem**—inferring $X$ from noisy observations $y = f(X) + \varepsilon$—is central to UQ. Bayesian inversion gives $p(X | y) \propto p(y | X) p(X)$; computational approaches include MCMC, ensemble Kalman inversion, and likelihood-free methods (approximate Bayesian computation, neural posterior estimation — see Chapter 079). Data assimilation (Chapter on data assimilation, Part XVIII) is the dynamical-systems version.

### 2.3 Bayesian UQ

In the Bayesian framework, **all** uncertainty is represented in the posterior: parameter uncertainty from the posterior $p(\theta | y)$, predictive uncertainty from $p(y_{\mathrm{new}} | x, y) = \int p(y_{\mathrm{new}} | x, \theta) p(\theta | y) d\theta$. This automatically propagates parameter uncertainty into predictions. The cost is prior sensitivity and computation; the benefit is coherent uncertainty quantification without ad-hoc combinations of error sources.

### 2.4 Global sensitivity analysis

**Sobol indices** decompose the variance of $Y = f(X)$ into contributions from each input and their interactions:

$$S_i = \frac{\mathrm{Var}(\mathbb{E}[Y | X_i])}{\mathrm{Var}(Y)}, \qquad S_{ij} = \frac{\mathrm{Var}(\mathbb{E}[Y | X_i, X_j]) - \mathrm{Var}(\mathbb{E}[Y | X_i]) - \mathrm{Var}(\mathbb{E}[Y | X_j])}{\mathrm{Var}(Y)}.$$

PCE provides a fast route to Sobol indices; Monte Carlo estimators (Saltelli et al. 2010) are the alternative. Global sensitivity analysis answers "which inputs matter most?" — crucial for model simplification and experimental design.

## 3. Calibration and Scoring Rules

### 3.1 Calibration

A probabilistic forecast is **calibrated** if, among events predicted with probability $q$, the observed frequency is $q$. For regression, **calibration** of predictive intervals means that a nominal 90% interval covers the true value 90% of the time. Calibration is necessary but not sufficient: a useless forecaster can be calibrated by always predicting the climatology.

### 3.2 Proper scoring rules

A **scoring rule** $S(p, y)$ assigns a loss to predictive distribution $p$ when outcome $y$ is realized. It is **proper** if $\mathbb{E}_q[S(p, Y)]$ is minimized at $p = q$—i.e., truthful reporting is optimal. Key rules:

- **Log score:** $S(p, y) = -\log p(y)$; strictly proper, sensitive to tails.
- **Brier score:** $S(p, y) = \sum_k (p_k - \mathbb{1}[y = k])^2$ for categorical outcomes.
- **CRPS** (continuous ranked probability score): $\mathrm{CRPS}(F, y) = \int_{-\infty}^{\infty} (F(z) - \mathbb{1}[z \ge y])^2 dz$; for real-valued outcomes, equals the integral of squared CDF error; has a closed form for Gaussians and is the standard for probabilistic forecasting of continuous variables (Gneiting & Raftery 2007).
- **Energy score** for multivariate outcomes (Gneiting & Raftery 2007).

Proper scoring rules reward calibration *and* sharpness; the CRPS decomposes into reliability, resolution, and uncertainty components.

### 3.3 Forecast evaluation

Forecasts are compared by mean score on held-out data, ideally with block bootstrap for time series. **Diebold–Mariano tests** compare predictive accuracy of competing forecasts; **MCS** (model confidence set; Hansen, Lunde & Nason 2011) identifies the set of models not significantly worse than the best. For probabilistic forecasts, proper scores + calibration plots + PIT histograms are standard diagnostics.

## 4. Predictive Distributions and Prediction Intervals

### 4.1 From point predictions to distributions

Classical regression gives point predictions $\hat y = x^\top\hat\beta$ and, under Gaussian assumptions, prediction intervals $\hat y \pm t_{n-p, 1-\alpha/2} \hat\sigma \sqrt{1 + x^\top(X^\top X)^{-1}x}$. Modern ML gives point predictions without uncertainty; the modern view is that the *predictive distribution* $p(y_{\mathrm{new}} | x, \mathcal{D})$ is the object of interest, from which intervals, quantiles, and decision-relevant summaries are derived.

### 4.2 Prediction intervals vs. confidence intervals

- **Confidence interval:** uncertainty about a parameter $\theta$ (e.g., $\beta_j$).
- **Prediction interval:** uncertainty about a future observation $y_{\mathrm{new}}$; always wider than the confidence interval for the mean because it includes aleatoric noise.

Conflating them is a common error; the prediction interval for $y_{\mathrm{new}}$ at $x$ includes both parameter uncertainty and residual variance.

### 4.3 Quantile regression and distributional regression

**Quantile regression** (Koenker & Bassett 1978) estimates conditional quantiles $Q_\tau(Y|X=x)$ directly, giving prediction intervals without distributional assumptions. **Distributional regression** (Kneib et al. 2011; Rigby & Stasinopoulos 2005) models the full conditional distribution $p(Y|X)$ via GAMLSS or distributional random forests, enabling any functional of the predictive distribution.

## 5. Conformal Prediction

### 5.1 The idea

**Conformal prediction** (Vovk, Gammerman & Shafer 2005; Lei et al. 2018; Angelopoulos & Bates 2021) wraps any point predictor $\hat f$ (ML model, regression, classifier) into a prediction set $\hat C(x)$ with *finite-sample* coverage guarantee under exchangeability:

$$\Pr(Y_{\mathrm{new}} \in \hat C(X_{\mathrm{new}})) \ge 1 - \alpha,$$

for any $\alpha \in (0,1)$, regardless of the underlying model's correctness. The construction: compute nonconformity scores $s_i = V((X_i, Y_i), \hat f)$ on calibration data, take the $\lceil (n+1)(1-\alpha) \rceil / n$ quantile $\hat q$ of scores, and predict $\hat C(x) = \{y : s(x, y) \le \hat q\}$.

### 5.2 Properties and limitations

- **Model-agnostic:** works with any black-box predictor; no distributional assumptions.
- **Finite-sample, distribution-free:** coverage is guaranteed under exchangeability of calibration and test points.
- **Marginal, not conditional:** coverage holds on average over $X$, not necessarily for each $x$; conditional coverage requires stronger assumptions or larger sets.
- **Requires exchangeability:** breaks under distribution shift; online conformal (Section 6) handles drift.
- **Set size reflects difficulty:** adaptive prediction sets (Sesia & Candès 2020; Gibbs & Candes 2021) vary with local uncertainty.

### 5.3 Variants

- **Split conformal:** train on one half, calibrate on the other; simplest and most common.
- **Full conformal:** retrain for each test point; exact but expensive.
- **Conformalized quantile regression (CQR):** combines quantile regression with conformal to get adaptive intervals (Romano, Patterson & Candès 2019).
- **Mondrian conformal:** stratified coverage within groups (e.g., by treatment arm or demographic).
- **Weighted conformal:** handles covariate shift via importance weighting (Tibshirani et al. 2019).

## 6. Online Conformal and Drift Adaptation

When the data-generating distribution drifts, exchangeability fails and conformal coverage degrades. **Online conformal prediction** (Gibbs & Candes 2021; Bhatnagar et al. 2023) updates the quantile estimate sequentially using gradient descent on the pinball loss, maintaining long-run coverage under mild conditions. **Adaptive conformal inference (ACI)** (Gibbs & Candes 2021) is the simplest version: adjust $\alpha_t$ based on past coverage errors. These methods connect conformal prediction to the sequential-analysis framework of Chapter 082.

## 7. Prediction vs. Explanation

Modern statistics must distinguish three goals often conflated:

- **Prediction:** forecasting $Y$ given $X$; success measured by predictive accuracy and calibrated uncertainty.
- **Explanation:** understanding the mechanism generating $Y$; requires causal identification (Chapter 080), not just predictive fit.
- **Description:** summarizing the data; the province of descriptive statistics (Part V).

A model can predict well but explain poorly (e.g., using proxies for protected attributes); it can explain well but predict poorly (causal effects are often small relative to noise). The choice of goal determines the appropriate loss, validation strategy, and inferential target. This distinction is the statistical counterpart of the "Rashomon effect" in ML (Breiman 2001).

## 8. Forecast Monitoring in Production

Deployed predictive systems degrade silently. Monitoring includes:

- **Performance monitoring:** rolling CRPS/Brier/log score vs. baseline; alert on degradation.
- **Calibration monitoring:** reliability diagrams, PIT histograms, coverage of prediction intervals over time.
- **Input monitoring:** distribution of $X$ features vs. training; PSI (population stability index), MMD, classifier-based drift detection.
- **Concept drift:** change in $P(Y|X)$ vs. covariate shift $P(X)$; methods from Chapter 082.
- **Champion–challenger:** A/B testing of model versions; sequential testing for early stopping.

## 9. Structured and Multivariate Prediction

### 9.1 Beyond scalar outcomes

Most applied prediction problems are not scalar: a forecast may be a trajectory, an image, a graph, a set, or a text. The uncertainty quantification machinery extends, but with caveats:

- **Multivariate predictive distributions:** the energy score (Gneiting & Raftery 2007) generalizes CRPS to $\mathbb{R}^d$; the variogram score handles non-Euclidean dependence. Proper scores exist for any outcome space, but their geometry matters: the energy score is sensitive to the chosen norm.
- **Trajectory forecasting:** functional prediction intervals require simultaneous coverage over time; conformal methods for functional data (Diquigiovanni et al. 2021) provide bands with finite-sample coverage under exchangeability.
- **Set-valued and structured outputs:** conformal prediction extends to multi-label classification (CDF-based, Romano et al. 2020), object detection, and structured outputs where the label space has combinatorial structure.
- **Generative outputs:** for LLMs and diffusion models, uncertainty is implicit in the sampling distribution; extracting calibrated uncertainty requires either ensemble sampling, token-level probability calibration, or conformal wrappers on downstream tasks. This is an active frontier (Chapter on frontier topics; Part XXX).

### 9.2 Decision-theoretic UQ

UQ is not an end in itself: it serves decisions. A predictive distribution is useful insofar as it changes the optimal action. For a decision problem with action space $\mathcal{A}$ and loss $L(a, y)$, the Bayes-optimal action is $a^* = \arg\min_a \mathbb{E}_{p(y|x,\mathcal{D})}[L(a, y)]$. Sharper predictive distributions change $a^*$ only when they change the relevant risk ordering; overconfident but well-placed predictions can be decision-optimal even if poorly calibrated in the scoring-rule sense. This connects UQ to statistical decision theory (Part VII): calibration is a means to good decisions, not the goal itself.

### 9.3 Communicating uncertainty

Finally, UQ must be communicated: prediction intervals are routinely misread as confidence intervals; credible intervals are routinely misread as "probability the parameter is in this interval" under frequentist conditioning; and visualizations of uncertainty are routinely over-interpreted. Guidelines: always state the nominal level, the conditioning event, and whether the interval is for a parameter or a future observation; prefer central intervals or highest-density regions with stated coverage; and report the scoring rule alongside the interval so that sharpness is visible (Chapter on communication standards, Part XXIV).

## 10. Limitations and Open Problems

- **Conditional coverage** remains largely unsolved: conformal gives marginal coverage; achieving $\Pr(Y \in \hat C(x) | X = x) \ge 1-\alpha$ for all $x$ requires assumptions that are rarely verifiable.
- **Sharpness–coverage trade-off:** conformal sets can be large in high dimensions; adaptivity helps but does not eliminate the curse.
- **Uncertainty in the uncertainty:** Bayesian predictive intervals assume the model is correct; misspecification propagates into overconfident intervals.
- **Distribution shift** invalidates exchangeability; robust and adaptive methods are active research areas.
- **Foundation models and UQ:** LLMs and generative models produce outputs without calibrated uncertainty; conformal and scoring-rule methods for text/structured outputs are emerging (Chapter 030).

## 11. Synthesis

Uncertainty quantification is the discipline of representing, propagating, and evaluating uncertainty in computational predictions. The taxonomy—aleatoric, epistemic, model—guides both computation and communication. Propagation methods range from Monte Carlo to polynomial chaos; Bayesian UQ provides coherent propagation through posteriors. Calibration and proper scoring rules (CRPS, log score, Brier) are the operational criteria for predictive quality. Conformal prediction offers distribution-free, finite-sample-valid prediction sets under exchangeability, with online variants handling drift. The prediction–explanation distinction is essential: a predictive model is not a causal model, and uncertainty about a prediction is not uncertainty about a mechanism. Forecast monitoring closes the loop in production. The frontier challenges are conditional coverage, sharpness in high dimensions, robust UQ under shift, and calibrated uncertainty for foundation models.

## Cross-References

- Chapter 077 (High-Dimensional Statistics; STAT-20-077) and Chapter 078 (High-Dimensional Inference; STAT-20-078) — uncertainty in HD estimation and inference.
- Chapter 079 (Modern Bayesian Statistics; STAT-20-079) — Bayesian UQ, posterior predictive checking.
- Chapter 082 (Sequential, Adaptive, and Online Inference; STAT-20-082) — anytime-valid inference, confidence sequences, e-processes.
- Part VI (Statistical Inference) — confidence intervals, hypothesis testing foundations.
- Part XV (Statistical Learning) — prediction vs. explanation, model evaluation.
- Part XXX (Research Frontiers) — UQ for foundation models and generative AI.

## References / Further Reading

- Angelopoulos, A. N., & Bates, S. (2021). A gentle introduction to conformal prediction and distribution-free uncertainty quantification. *arXiv:2107.07511*.
- Bhatnagar, A., et al. (2023). Practical adversarial multivalid conformal prediction. *NeurIPS*.
- Breiman, L. (2001). Statistical modeling: the two cultures. *Statistical Science*, 16(3), 199–231.
- Der Kiureghian, A., & Ditlevsen, O. (2009). Aleatory or epistemic? Does it matter? *Structural Safety*, 31(2), 105–112.
- Gneiting, T., & Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. *Journal of the American Statistical Association*, 102(477), 359–378.
- Gibbs, I., & Candès, E. (2021). Adaptive conformal inference under distribution shift. *NeurIPS*.
- Hansen, P. R., Lunde, A., & Nason, J. M. (2011). The model confidence set. *Econometrica*, 79(2), 453–497.
- Kneib, T., et al. (2011). Geoadditive structural equation models. *Journal of the Royal Statistical Society, Series B*, 73(1), 1–33.
- Koenker, R., & Bassett, G. (1978). Regression quantiles. *Econometrica*, 46(1), 33–50.
- Lei, J., G'Sell, M., Rinaldo, A., Tibshirani, R. J., & Wasserman, L. (2018). Distribution-free predictive inference for regression. *Journal of the American Statistical Association*, 113(523), 1094–1111.
- Romano, Y., Patterson, E., & Candès, E. (2019). Conformalized quantile regression. *NeurIPS*.
- Saltelli, A., et al. (2010). Variance based sensitivity analysis of model output: design and estimator for the total sensitivity index. *Computer Physics Communications*, 181(2), 259–270.
- Sesia, M., & Candès, E. (2020). Conformal inference of counterfactuals and individual treatment effects. *Journal of the Royal Statistical Society, Series B*, 82(5), 1745–1764.
- Smith, R. C. (2013). *Uncertainty Quantification: Theory, Implementation, and Applications*. SIAM.
- Tibshirani, R. J., et al. (2019). Conformal prediction under covariate shift. *NeurIPS*.
- Vovk, V., Gammerman, A., & Shafer, G. (2005). *Algorithmic Learning in a Random World*. Springer.
- Xiu, D., & Karniadakis, G. E. (2002). The Wiener–Askey polynomial chaos for stochastic differential equations. *SIAM Journal on Scientific Computing*, 24(2), 619–644.
