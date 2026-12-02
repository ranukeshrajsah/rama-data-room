---
domain_id: STAT-26-103
title: Statistical Model Encyclopedia II — Bayesian Models, Time-Series and Stochastic Models, Spatial and Network Models, Survival and Reliability Models, Causal Models, Latent-Variable Models, High-Dimensional Models, Machine-Learning Prediction Models, and Probabilistic Graphical Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p26
keywords: [Bayesian hierarchical models, Gaussian processes, state-space models, GARCH, Cox model, competing risks, propensity score, structural causal model, factor analysis, mixture models, graphical models, LASSO, random forests, gradient boosting, neural networks, probabilistic graphical models]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/26_METHOD_MODEL_ENCYclopedias/CH103_STATISTICAL_MODEL_ENCYCLOPEDIA_II_BAYESIAN_TIMESERIES_SPATIAL_NETWORK_SURVIVAL_CAUSAL_LATENT_HD_ML_GRAPHICAL.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Statistical Model Encyclopedia II — Bayesian Models, Time-Series and Stochastic Models, Spatial and Network Models, Survival and Reliability Models, Causal Models, Latent-Variable Models, High-Dimensional Models, Machine-Learning Prediction Models, and Probabilistic Graphical Models

## Abstract

This chapter completes the statistical model encyclopedia begun in Chapter 102, documenting the modern and specialized model classes of division 86: Bayesian models (hierarchical priors, Gaussian-process and Dirichlet-process priors, Bayesian additive regression trees, Bayesian model averaging, Bayesian neural networks, probabilistic programming); time-series and stochastic models (ARIMA/SARIMA, state-space and structural models, exponential smoothing, GARCH and stochastic volatility, regime-switching, long-memory, point-process and functional time series); spatial and network models (geostatistical Gaussian random fields, CAR/BYM areal models, spatial point processes, exponential random graph models, stochastic blockmodels, latent-space network models); survival and reliability models (Kaplan–Meier, Cox, parametric AFT/PH, competing risks, cure and frailty models); causal models (potential outcomes, structural causal models, directed acyclic graphs, instrumental-variable models); latent-variable models (factor analysis, item response theory, mixture models, hidden Markov models); high-dimensional models (lasso, elastic net, SCAD, sure independence screening, debiased estimators, restricted eigenvalue conditions); machine-learning prediction models (linear/logistic predictors, trees, random forests, gradient boosting, support vector machines, k-NN, naive Bayes, neural networks); and probabilistic graphical models (Bayesian networks, Markov random fields, conditional random fields, plate notation, message passing). Each entry records structure, likelihood or posterior, parameterization, assumptions, identifiability, estimation, inference, diagnostics, prediction, computation, and limitations, cross-referencing the deeper treatments in Parts IX–XX.

## Keywords

Bayesian hierarchical models, Gaussian processes, state-space models, GARCH, Cox model, competing risks, propensity score, structural causal model, factor analysis, mixture models, graphical models, LASSO, random forests, gradient boosting, neural networks, probabilistic graphical models.

## 1. Scope and Reading Guide

Chapter 102 documented the classical model families; this chapter documents models whose parameter spaces, dependence structures, or computational requirements go beyond the classical GLM/mixed-model frame. The same entry discipline applies: **structure** (what the model asserts about the data-generating process), **likelihood/posterior** (the inferential object), **parameterization** (how parameters are indexed — often non-identifiably, requiring constraints), **assumptions** (what must hold for the model to be meaningful), **identifiability** (when parameters can be learned from data), **estimation** (the algorithm), **inference** (what uncertainty statements are available), **diagnostics** (how the model is checked), **prediction** (what the model is for), **computation** (cost and tools), and **limitations** (where the model fails or misleads). When a model is a special case of a broader framework — e.g., state-space models subsume ARIMA — the entry emphasizes the *modeling* distinction, not the arithmetic.

## 2. Bayesian Models

### 2.1 Hierarchical and nonparametric-prior models

**Structure.** Bayesian models place priors $\pi(\theta)$ on parameters and update to posteriors $\pi(\theta\mid y) \propto L(\theta)\pi(\theta)$. Hierarchical priors model parameters as drawn from hyperpriors: $\theta_j \sim G$, $G \sim \pi(G)$ — partial pooling between complete pooling and no pooling; the prior itself is learned (empirical Bayes fixes $G$ from data; full Bayes integrates it). **Nonparametric priors** — Dirichlet process $DP(\alpha, G_0)$ for unknown distributions, Gaussian processes for unknown functions — place priors on infinite-dimensional objects; the DP is the Bayesian bootstrap/Chinese-restaurant-process limit; the GP is a distribution over functions with covariance kernel $k(x,x')$ (Chapter 79).

**Inference.** Posterior via MCMC (Chapter 101 §6.2), variational approximation, or Laplace/INLA for latent Gaussian models; posterior predictive distribution $p(y_{new}\mid y) = \int p(y_{new}\mid\theta)\pi(\theta\mid y)d\theta$ is the Bayesian prediction object; credible intervals are direct posterior quantiles — no frequentist coverage guarantee, but calibrated under the model and prior (Chapter 26).

**Identifiability and computation.** Posterior propriety requires the prior to be proper or the likelihood informative enough; label switching in mixtures needs post-hoc alignment or ordering constraints; MCMC diagnostics ($\hat R$, ESS, divergences) are mandatory (Chapter 85 software). **Limitations.** Sensitivity to prior choice is the price of subjectivity — report prior/posterior sensitivity analyses; Bayesian models are not automatically better — misspecified likelihoods give confident wrong posteriors; computation is heavier than point-estimate procedures (Chapter 79).

### 2.2 Bayesian additive regression trees (BART), BMA, and Bayesian neural networks

**BART.** Sum-of-trees model $f(x) = \sum_{m=1}^M g(x; T_m, \mu_m)$ with a prior favoring shallow trees and regularizing leaf values; Bayesian backfitting via MCMC produces a posterior over functions — strong default for tabular prediction with uncertainty (Chipman, George & McCulloch 2010). **Bayesian model averaging (BMA).** Average predictions over models weighted by posterior model probabilities $P(M_k\mid y) \propto P(y\mid M_k)\pi(M_k)$; principled alternative to selecting one model; computation via BIC approximations or reversible-jump MCMC (Hoeting et al. 1999). **Bayesian neural networks.** Place priors on weights; posterior over functions is a GP in the infinite-width limit (Neal 1996); computation via HMC or variational inference; UQ for deep models remains an open frontier (Chapter 30).

## 3. Time-Series and Stochastic Models

### 3.1 Discrete-time models

**ARIMA/SARIMA.** $\phi(B)(1-B)^d y_t = \theta(B)\varepsilon_t$ with seasonal extension $(1-B^s)^D\Phi(B^s)$; the model is a linear filter on white noise; stationarity/invertibility require roots outside the unit circle; estimation by exact ML via Kalman/state-space; diagnostics via residual ACF and Ljung–Box (Chapter 38). **Exponential smoothing (ETS).** State-space model with level/trend/seasonal states updated by smoothing recursions; equivalent to restricted ARIMA models; strong short-horizon forecasts, weaker long-horizon. **GARCH(p,q).** $\sigma_t^2 = \omega + \sum_{i=1}^p \alpha_i\varepsilon_{t-i}^2 + \sum_{j=1}^q \beta_j\sigma_{t-j}^2$ models volatility clustering; QMLE consistent under correct mean/variance; EGARCH/GJR for asymmetric leverage; stochastic volatility $\log\sigma_t^2 = \mu + \phi(\log\sigma_{t-1}^2 - \mu) + \eta_t$ is a latent-state model estimated by particle filters or Bayesian methods (Chapter 40). **Regime-switching.** Markov-switching models $y_t \sim f_{s_t}$ with $s_t$ a hidden Markov chain; Hamilton filter gives likelihood; captures structural breaks and business cycles. **Long memory.** ARFIMA$(p,d,q)$ with fractional $d \in (-0.5, 0.5)$ models hyperbolic ACF decay (Hosking 1981); FIGARCH for volatility.

**Assumptions and diagnostics.** Stationarity (or known differencing), correct lag structure, Gaussian or specified innovations; residual diagnostics (ACF, ARCH tests, normality of innovations); forecast intervals assume the model and parameters are correct — parameter uncertainty is often ignored in software.

### 3.2 State-space and continuous-time models

**State-space.** $\alpha_{t+1} = T\alpha_t + R\eta_t$, $y_t = Z\alpha_t + \varepsilon_t$ — a unifying frame: ARIMA, structural time series, dynamic linear models, and stochastic volatility are all state-space models; the Kalman filter computes the likelihood by prediction-error decomposition; the smoother gives $\hat\alpha_{t|n}$ for signal extraction; EM or direct ML estimates $(T,R,Q,Z,H)$ (Harvey 1989; Durbin & Koopman 2012). **Continuous-time.** Diffusion models $dX_t = \mu(X_t)dt + \sigma(X_t)dW_t$ underlie stochastic calculus (Part IV, Chapter 16); discretized via Euler or exact transitions for estimation (Aït-Sahalia 2002); used in finance and physics.

### 3.3 Point-process and functional time series

**Point processes.** Models for event times on continuous time: Poisson process (independent increments), Cox process (doubly stochastic — intensity is a random process), Hawkes process (self-exciting — each event raises future intensity, used for earthquakes and social-media cascades), renewal processes. Likelihood for point processes is the Janossy density / compensator; estimation by MLE or EM. **Functional time series.** Each observation is a function $X_i(t)$ (e.g., daily electricity-load curves, mortality-by-age curves); models via functional PCA, basis expansions, or FDA frameworks (Ramsay & Silverman 2005); prediction of entire curves rather than scalar series.

## 4. Spatial and Network Models

### 4.1 Geostatistical and areal spatial models

**Gaussian random field (GRF).** $Z(s) \sim GP(\mu(s), C(h))$ with stationary covariance $C(h)$ (spherical, exponential, Matérn — the Matérn's smoothness parameter $\nu$ controls differentiability); kriging is BLUP under the GRF (Chapter 50). **Areal models.** CAR: $u \sim N(0, (D - W)^{-1})$ precision-matrix form for lattice data; BYM adds unstructured noise for disease mapping; INLA makes these fast (Chapter 101 §5.2). **Spatial point processes.** Poisson process (complete spatial randomness — CSR), Cox process, Gibbs/SpatStat models with pairwise interaction potentials (Strauss, Geyer saturation); Ripley's $K$ and $L$ functions diagnose clustering/regularity; estimation by MLE or composite likelihood (Baddeley, Rubak & Turner 2015). **Spatiotemporal.** Extend with temporal covariance or dynamic spatial models; separable covariance $C(h, \Delta t) = C_s(h)C_t(\Delta t)$ is common but restrictive.

### 4.2 Network models

**Exponential random graph models (ERGM).** $P(G) \propto \exp\{\theta^\top s(G)\}$ for sufficient statistics $s(G)$ (edges, triangles, degree distribution, geometrically weighted terms); MLE via MCMC because the normalizing constant is intractable; MPLE (pseudolikelihood) is a fast approximation. **Stochastic blockmodel (SBM).** Nodes partitioned into blocks; edge probabilities depend on block membership; estimation by spectral methods, variational EM, or Bayesian MCMC; the canonical community-detection model. **Latent-space models.** Each node has a position $z_i \in \mathbb{R}^d$; edge probability decreases with distance $\|z_i - z_j\|$ (Hoff, Raftery & Handcock 2002); interpretable geometry, harder inference. **Relational event models** and **temporal networks** extend to event times and dynamics. Diagnostics: goodness-of-fit via simulated networks, degeneracy checks for ERGMs, posterior predictive for SBMs (Chapter 52).

## 5. Survival and Reliability Models

### 5.1 Survival analysis models

**Nonparametric.** Kaplan–Meier $\hat S(t) = \prod_{t_j\le t}(1 - d_j/n_j)$ and Nelson–Aalen $\hat H(t)$ estimate survival and cumulative hazard without distributional assumptions; log-rank tests compare groups (Chapter 101 §4.1).

**Semiparametric.** Cox PH: $h(t|X) = h_0(t)e^{X^\top\beta}$ — baseline hazard unspecified, regression coefficients from partial likelihood; the most widely used survival model; diagnostics via Schoenfeld residuals for PH assumption (Chapter 45).

**Parametric.** Weibull, log-normal, log-logistic, Gompertz, generalized gamma — full parametric likelihoods handle censoring exactly; AFT parameterization $\log T = X^\top\beta + \sigma\varepsilon$ gives direct time-ratio interpretation; model selection via AIC/BIC or likelihood-ratio tests against Cox.

**Extensions.** Competing risks: cause-specific hazards or Fine–Gray subdistribution hazards; multi-state models (illness-death); recurrent events (Andersen–Gill, PWP); frailty models (shared random effects for clustered survival — families share frailty); cure models (mixture: some never experience the event); interval-censored data (Turnbull estimator); Bayesian survival via MCMC or INLA. Diagnostics: martingale residuals, deviance residuals, cumulative hazard plots, Cox–Snell residuals for parametric fit. Limitations: PH assumption is strong; censoring must be non-informative (or modeled); left truncation and interval censoring need specialized likelihoods. References: Chapter 45; Therneau & Grambsch (2000), *Modeling Survival Data*.

### 5.2 Reliability models

**Structure.** Reliability theory formalizes survival analysis for engineered systems: failure-time distributions (Weibull for wear-out, exponential for constant hazard, lognormal for fatigue), system reliability via reliability block diagrams (series $R_{sys} = \prod R_i$, parallel $1 - \prod(1-R_i)$, k-out-of-n), redundancy and maintenance (availability = uptime/(uptime+downtime)), accelerated life testing (ALT — extrapolate from high-stress to use conditions via Arrhenius/Eyring models), degradation models (model the degradation path, failure when it crosses a threshold), and repairable systems (recurrent event / renewal processes). **Estimation** by MLE on failure-time data or Bayesian methods for small samples; **inference** on reliability, MTBF, and warranty metrics; **diagnostics** via probability plots and Anderson–Darling tests on transformed data. Limitations: independence assumptions fail for common-cause failures; ALT extrapolation is model-dependent; field vs test conditions differ (Chapter 12).

## 6. Causal Models

### 6.1 Potential-outcomes and graphical causal models

**Structure.** The potential-outcomes framework defines $Y(1), Y(0)$ for each unit; the observed outcome is $Y = TY(1) + (1-T)Y(0)$; causal effects are contrasts of potential outcomes. Identification requires consistency, positivity, and exchangeability (Chapter 35). **Structural causal models (SCMs)** specify each variable as a function of its parents plus noise: $V_i = f_i(PA_i, U_i)$; the SCM is a generative model that supports counterfactuals (what would have happened if $X$ had been different, holding noise fixed). **Directed acyclic graphs (DAGs)** encode the parent structure; d-separation gives graphical criteria for conditional independence and valid adjustment sets (backdoor, frontdoor, instrumental-variable criteria). **Estimation** via matching, IPW, outcome regression, doubly robust methods, IV, RDD, DiD, synthetic control, g-computation for longitudinal treatments (Chapter 36, 101 §2). **Diagnostics** via balance checks, placebo tests, sensitivity analyses for unmeasured confounding, and pre-trend tests for DiD. **Limitations:** unmeasured confounding is invisible to data diagnostics — sensitivity analysis is mandatory; transportability requires assumptions about how effects vary across populations (Chapter 80).

### 6.2 Causal machine-learning models

**Causal forests** (Wager & Athey 2018) adapt random forests to estimate heterogeneous treatment effects $\tau(x)$; **Bayesian causal forests** and **BART-based causal models** (Hill 2011) provide Bayesian uncertainty for CATEs; **meta-learners** (S-, T-, X-learners) combine any ML predictor with causal structure; **double/debiased machine learning** (Chernozhukov et al. 2018) uses cross-fitting and Neyman-orthogonal scores for valid inference with flexible nuisance estimators. These models are *estimators* of causal quantities rather than generative models — their "model" is the nuisance-function approximation plus the orthogonal estimating equation. Limitations: overlap violations, unmeasured confounding, and the fundamental problem that counterfactuals are never observed for the same unit. References: Chapters 36, 80.

## 7. Latent-Variable Models

### 7.1 Factor analysis and item response theory

**Factor analysis.** $X = \Lambda f + \varepsilon$ with latent factors $f \sim N(0,I)$ and loadings $\Lambda$; covariance structure $\Sigma = \Lambda\Lambda^\top + \Psi$; estimation by ML (EM algorithm) or principal factor; rotation (varimax, promax) for interpretability; identification requires constraints ($\Psi$ diagonal, factor covariance fixed or loadings constrained); the number of factors chosen by eigenvalue rules, scree plots, or parallel analysis (Chapter 32). **Item response theory (IRT).** For binary/polynomial test items: $P(Y_{ij}=1|\theta_i) = g(a_j\theta_i + b_j)$ with discrimination $a_j$ and difficulty $b_j$; Rasch model constrains $a_j=1$; estimation by marginal ML (integrating over the latent trait distribution) or Bayesian MCMC; used in psychometrics and computerized adaptive testing (Chapter 18).

### 7.2 Mixture models and hidden Markov models

**Finite mixtures.** $f(x) = \sum_{k=1}^K \pi_k f_k(x;\theta_k)$ — Gaussian mixtures for clustering, mixture regressions, latent-class models for categorical data; EM algorithm for ML estimation; label switching requires post-hoc alignment; number of components by BIC or ICL; diagnostics via posterior classification probabilities and component separation. **Hidden Markov models (HMMs).** Observations $y_t$ emitted from states $s_t$ following a Markov chain; forward-backward algorithm for likelihood and smoothing, Viterbi for decoding, Baum–Welch (EM) for parameter estimation; used in speech, bioinformatics, and regime detection; extensions to continuous emissions (Gaussian HMM) and explicit-duration models. Limitations: mixtures have non-regular likelihoods (boundary parameters, non-identifiability without constraints); HMMs assume the Markov property and time-homogeneity; both are sensitive to initialization (Chapter 59).

## 8. High-Dimensional Models

### 8.1 Penalized and sparse models

**Lasso.** Minimize $\|y - X\beta\|^2 + \lambda\|\beta\|_1$; solution is sparse (many exact zeros); $\lambda$ by CV or BIC; consistency requires the *restricted eigenvalue* condition on $X$ and an irrepresentable condition for support recovery (Zhao & Yu 2006); the lasso selects variables but its estimates are biased — debias via relaxed lasso, SCAD (Fan & Li 2001), MCP, or the desparsified/debiased lasso of Zhang & Zhang (2014) and van de Geer et al. (2014), which yields asymptotically normal estimates for valid inference in $p \gg n$ settings (Chapter 77–78). **Elastic net** mixes $\ell_1$ and $\ell_2$ for correlated predictors; **group lasso** for structured sparsity; **sparse additive models** and **COSSO** for nonparametric high-dimensional regression.

**Sure independence screening (SIS).** Fan & Lv (2008) reduce $p$ to manageable size by marginal correlation screening before penalized estimation; iterated SIS (ISIS) improves robustness. **Limitations:** sure screening can miss variables with weak marginal but strong joint effects; the irrepresentable condition fails for highly correlated designs; inference after selection requires debiasing or selective-inference corrections (Chapter 78). References: Chapters 77–78.

### 8.2 Other high-dimensional structures

**Sparse covariance estimation** via graphical lasso (Friedman, Hastie & Tibshirani 2008); **high-dimensional testing** via higher criticism, Berk–Jones, or FDR-controlling procedures (Benjamini–Hochberg 1995); **RMT-based** procedures for covariance eigenstructure when $p/n \to c$ (Chapter 78); **HD Bayesian** models with shrinkage priors (horseshoe — Carvalho, Polson & Scott 2010; spike-and-slab). Limitations: all require sparsity or low-rank structure; without it, $p > n$ is hopeless for consistent estimation.

## 9. Machine-Learning Prediction Models

**Structure.** Prediction models map $x \mapsto \hat y$ or $x \mapsto \hat p(y|x)$ minimizing expected loss; they are discriminative (model $P(Y|X)$ directly) rather than generative (model $P(X,Y)$). **Linear/logistic regression** is the simplest; **trees** partition the covariate space recursively (CART); **random forests** average decorrelated trees (bagging + random feature subsets — Breiman 2001); **gradient boosting** fits trees sequentially to residuals with shrinkage (Friedman 2001 — XGBoost, LightGBM, CatBoost); **support vector machines** maximize the margin with kernel-induced feature maps; **k-NN** is a local smoother; **naive Bayes** assumes conditional independence given the class; **neural networks** compose affine maps with nonlinearities, trained by backpropagation and stochastic gradient descent. **Ensembles** (stacking, blending) combine diverse models; **probabilistic** variants output predictive distributions (quantile regression forests, NGBoost, deep ensembles — Lakshminarayanan et al. 2017). **Evaluation** via the procedures in Chapter 101 §8: held-out data, proper scoring rules, calibration. **Limitations:** no free lunch — no model dominates all problems; overfitting controlled by regularization, early stopping, and ensembling; extrapolation is poor for tree/kernel methods; interpretability requires post-hoc methods (SHAP, permutation importance); distribution shift degrades all of them. References: Chapters 57–60, 81.

## 10. Probabilistic Graphical Models

**Structure.** A probabilistic graphical model represents a joint distribution via a graph whose nodes are random variables and whose edges encode conditional independencies. **Bayesian networks** (directed acyclic graphs) factorize $P(X_1,\dots,X_n) = \prod_i P(X_i \mid PA_i)$; inference via variable elimination, belief propagation (exact on trees, approximate on loopy graphs), or sampling; learning structure from data is combinatorial (constraint-based, score-based, or hybrid). **Markov random fields** (undirected graphs) define $P(X) \propto \prod_{c \in \mathcal{C}} \psi_c(X_c)$ over cliques; the partition function is intractable — inference via Gibbs sampling, mean-field variational inference, or loopy belief propagation; used for spatial (Ising/Potts models), image, and relational data. **Conditional random fields** model $P(Y|X)$ discriminatively for sequence labeling (NER, POS tagging). **Plate notation** compactly represents replicated structure (i.i.d. observations, hierarchical models). **Dynamic Bayesian networks** extend to time series; **factor graphs** unify directed and undirected models. **Applications:** expert systems, speech recognition (HMMs are DBNs), computational biology, robotics, probabilistic programming languages (Stan, PyMC, Turing.jl — Chapter 85). Limitations: structure learning is NP-hard in general; loopy graphs lack exact inference; model misspecification propagates through the graph. References: Koller & Friedman (2009), *Probabilistic Graphical Models*; Murphy (2012); Chapters 52, 79.

## 11. Cross-Cutting Themes and Conclusion

The models in this chapter share three tensions. First, **parametric parsimony vs nonparametric flexibility**: every model class trades bias for variance, and the "right" tradeoff depends on $n$, dimension, and the estimand — there is no universally best model. Second, **likelihood vs computation**: models with intractable likelihoods (mixtures, ERGMs, state-space with nonlinearities, Bayesian nonparametrics) are estimated by approximations whose accuracy is itself uncertain — diagnostics are mandatory. Third, **generative vs discriminative**: generative models (Bayesian networks, latent-variable models) model the joint and support counterfactuals; discriminative models (GLMs, SVMs, CRFs) model the conditional and excel at prediction — choosing between them is a modeling decision with consequences for inference and interpretation. The encyclopedia's practical lesson: a model is a set of assumptions made precise; the quality of inference depends on whether those assumptions survive contact with the data.

## Cross-References

- Chapter 7 (Random Variables; STAT-02-007)
- Chapter 16 (Advanced Stochastic Analysis; STAT-04-016)
- Chapter 26 (Bayesian Foundations; STAT-07-026)
- Chapter 27 (Priors and Model Comparison; STAT-07-027)
- Chapter 32 (Multivariate Analysis and ANOVA; STAT-08-032)
- Chapter 35 (Potential Outcomes and Identification; STAT-09-035)
- Chapter 36 (Causal Estimation Methods; STAT-09-036)
- Chapter 38 (Classical Univariate Models; STAT-10-038)
- Chapter 39 (State Space and Multivariate Models; STAT-10-039)
- Chapter 40 (Volatility and Advanced Forecasting; STAT-10-040)
- Chapter 43 (Semiparametric Models; STAT-11-043)
- Chapter 45 (Survival Foundations; STAT-12-045)
- Chapter 50 (Variance and Kriging; STAT-13-050)
- Chapter 52 (Network Statistics; STAT-13-052)
- Chapter 56 (Zero-Inflated and Advanced Count Models; STAT-14-056)
- Chapter 57 (Learning Foundations; STAT-15-057)
- Chapter 58 (Supervised Learning; STAT-15-058)
- Chapter 59 (Unsupervised Learning; STAT-15-059)
- Chapter 63 (Monte Carlo and MCMC; STAT-16-063)
- Chapter 77 (High-Dimensional Foundations and Sparse Estimation; STAT-20-077)
- Chapter 79 (Modern Bayesian Statistics; STAT-20-079)
- Chapter 80 (Causal Machine Learning; STAT-20-080)
- Chapter 81 (Uncertainty Quantification and Predictive Inference; STAT-20-081)
- Chapter 102 (Statistical Model Encyclopedia I; STAT-26-102)
- Chapter 109 (Encyclopedia: Distributions and Theorems; STAT-28-109)
- Chapter 111 (Encyclopedia: Models and Estimators; STAT-28-111)

## References / Further Reading

- Abadie, A. (2021). Using synthetic controls. *American Economic Review* 111(2):1810–1851.
- Aït-Sahalia, Y. (2002). Maximum likelihood estimation of discretely sampled diffusions. *Annals of Statistics* 30(2):223–262.
- Anderson, T. W. (2003). *An Introduction to Multivariate Statistical Analysis*, 3rd ed. Wiley.
- Baddeley, A., Rubak, E., and Turner, R. (2015). *Spatial Point Patterns: Methodology and Applications with R*. Chapman & Hall/CRC.
- Barber, D. (2012). *Bayesian Reasoning and Machine Learning*. Cambridge University Press.
- Benjamin, M. A., Rigby, R. A., and Stasinopoulos, D. M. (2003). Generalized additive models for location, scale and shape. *Applied Statistics* 52:557–598.
- Breiman, L. (2001). Random forests. *Machine Learning* 45(1):5–32.
- Carvalho, C. M., Polson, N. G., and Scott, J. G. (2010). The horseshoe estimator for sparse signals. *Biometrika* 97(2):465–480.
- Chipman, H. A., George, E. I., and McCulloch, R. E. (2010). BART: Bayesian additive regression trees. *Annals of Applied Statistics* 4(1):266–298.
- Cox, D. R. (1972). Regression models and life-tables. *JRSS-B* 34:187–220.
- Durbin, J. and Koopman, S. J. (2012). *Time Series Analysis by State Space Methods*, 2nd ed. Oxford University Press.
- Fan, J. and Li, R. (2001). Variable selection via nonconcave penalized likelihood. *JASA* 96(456):1348–1360.
- Fan, J. and Lv, J. (2008). Sure independence screening for ultrahigh dimensional feature space. *JASA* 103(484):1633–1642.
- Fine, J. P. and Gray, R. J. (1999). A proportional hazards model for the subdistribution of a competing risk. *JASA* 94:496–509.
- Friedman, J. H. (2001). Greedy function approximation. *Annals of Statistics* 29(5):1189–1232.
- Friedman, J., Hastie, T., and Tibshirani, R. (2008). Sparse inverse covariance estimation with the graphical lasso. *Biostatistics* 9(3):432–441.
- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., and Rubin, D. B. (2013). *Bayesian Data Analysis*, 3rd ed. CRC Press.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Harvey, A. C. (1989). *Forecasting, Structural Time Series Models and the Kalman Filter*. Cambridge University Press.
- Hill, J. L. (2011). Bayesian nonparametric modeling for causal inference. *JASA* 106(493):340–356.
- Hoeting, J. A., Madigan, D., Raftery, A. E., and Volinsky, C. T. (1999). Bayesian model averaging. *Statistical Science* 14(4):382–417.
- Hoff, P. D., Raftery, A. E., and Handcock, M. S. (2002). Latent space approaches to social network analysis. *JASA* 97(460):1090–1098.
- Hosking, J. R. M. (1981). Fractional differencing. *Biometrika* 68(1):165–176.
- Hyndman, R. J. and Athanasopoulos, G. (2021). *Forecasting: Principles and Practice*, 3rd ed. OTexts.
- Koller, D. and Friedman, N. (2009). *Probabilistic Graphical Models*. MIT Press.
- Lakshminarayanan, B., Pritzel, A., and Blundell, C. (2017). Simple and scalable predictive uncertainty estimation using deep ensembles. *NeurIPS* 30.
- McCullagh, P. and Nelder, J. A. (1989). *Generalized Linear Models*, 2nd ed. Chapman & Hall.
- Murphy, K. P. (2012). *Machine Learning: A Probabilistic Perspective*. MIT Press.
- Neal, R. M. (1996). *Bayesian Learning for Neural Networks*. Springer.
- Ramsay, J. O. and Silverman, B. W. (2005). *Functional Data Analysis*, 2nd ed. Springer.
- Rue, H., Martino, S., and Chopin, N. (2009). Approximate Bayesian inference for latent Gaussian models by using INLA. *JRSS-B* 71(2):319–392.
- Therneau, T. M. and Grambsch, P. M. (2000). *Modeling Survival Data: Extending the Cox Model*. Springer.
- van de Geer, S., Bühlmann, P., Ritov, Y., and Dezeure, R. (2014). On asymptotically optimal confidence regions and tests for high-dimensional models. *Annals of Statistics* 42(3):1166–1202.
- Wager, S. and Athey, S. (2018). Estimation and inference of heterogeneous treatment effects using random forests. *JASA* 113(523):1228–1242.
- Zhao, P. and Yu, B. (2006). On model selection consistency of Lasso. *JMLR* 7:2541–2563.
- Zhang, C.-H. and Zhang, S. S. (2014). Confidence intervals for low dimensional parameters in high dimensional linear models. *JRSS-B* 76(1):217–242.
