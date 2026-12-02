---
domain_id: STAT-26-102
title: Statistical Model Encyclopedia I — Probability Models, Parametric, Nonparametric and Semiparametric Families, Linear and Generalized Linear Models, and Hierarchical Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p26
keywords: [probability models, exponential family, parametric models, nonparametric models, semiparametric models, linear regression, generalized linear models, mixed effects, multilevel models, hierarchical models, likelihood, identifiability]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/26_METHOD_MODEL_ENCYclopedias/CH102_STATISTICAL_MODEL_ENCYCLOPEDIA_I_PROBABILITY_MODELS_PARAMETRIC_NONPARAMETRIC_SEMIPARAMETRIC_LINEAR_GLM_HIERARCHICAL.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Statistical Model Encyclopedia I — Probability Models, Parametric, Nonparametric and Semiparametric Families, Linear and Generalized Linear Models, and Hierarchical Models

## Abstract

This chapter opens the corpus-wide encyclopedia of statistical *models*: mathematical descriptions of data-generating processes from which procedures (Chapters 100–101) and theorems (Chapter 99) operate. It documents the major model classes of division 85 — probability models (the named univariate and multivariate distributions and their relationships), parametric families (exponential-family structure and its consequences), nonparametric models (distribution functions, densities, and regression surfaces without finite-dimensional parameters), semiparametric models (part parametric, part infinite-dimensional, including Cox's proportional hazards and single-index models), classical regression models (linear, weighted, generalized linear models for binary, count, and categorical responses), and hierarchical / multilevel models (random-effects structures for clustered, longitudinal, and nested data). For each model the entry records: structure, likelihood (or estimating equations), parameterization, assumptions, identifiability, estimation procedure, inference, diagnostics, prediction, computation, and limitations. Distribution-level detail — densities, moments, estimation formulas — lives in Part II and Part XXVIII's distribution encyclopedia; this chapter emphasizes the *modeling* layer: how structure, likelihood, and inference interlock.

## Keywords

Probability models, exponential family, parametric models, nonparametric models, semiparametric models, linear regression, generalized linear models, mixed effects, multilevel models, hierarchical models, likelihood, identifiability.

## 1. What a Statistical Model Is — and Is Not

A statistical model is a set of probability distributions indexed by a parameter $\theta \in \Theta$, together with an assumed dependence structure across observations. Three distinctions matter throughout this encyclopedia. (i) *Probability model vs statistical model*: a probability model specifies $P_\theta$ for one observation or a joint vector; a statistical model adds the sampling/design structure (i.i.d., clustered, longitudinal, censored) that determines the likelihood. (ii) *Parametric vs nonparametric*: parametric models have finite-dimensional $\theta$; nonparametric models let the parameter space be infinite-dimensional (the whole distribution function, the whole regression curve); semiparametric models combine both. (iii) *Model vs procedure*: the model is the object; the procedure (MLE, REML, MCMC) is the algorithm applied to it (Chapters 100–101). The log-likelihood $\ell(\theta) = \log p_\theta(y)$ is the common currency; when it does not exist in closed form — marginal, latent-variable, or intractable models — the model still exists, and estimation proceeds via EM, Monte Carlo likelihood, or Bayesian computation (Chapter 64, 79).

## 2. Probability Models as Statistical Building Blocks

Every statistical model is built from probability models for the data-generating mechanism. The core univariate families — Bernoulli, binomial, geometric, negative binomial, Poisson, uniform, normal, Student-$t$, exponential, gamma, beta, chi-square, Weibull, lognormal, Pareto, Cauchy, Laplace, logistic, Gumbel — are documented with densities, moments, and estimation formulas in Part II (Chapters 7–8) and in the distribution encyclopedia (Chapter 109). The modeling-relevant taxonomy is by *shape role*: location-scale families ($X = \mu + \sigma Z$, normal, logistic, Laplace, $t$), exponential families (Bernoulli, Poisson, binomial, normal, gamma — characterized by $f(x;\theta) = h(x)\exp\{\eta(\theta)T(x) - A(\theta)\}$), and heavy-tailed/stable families (Cauchy, Pareto, stable laws). Multivariate workhorses: the multivariate normal $N_p(\mu, \Sigma)$ — characterized by linear conditional expectations and quadratic log-likelihood, closed under marginalization and conditioning — the Wishart (sample covariance distribution), Dirichlet (simplex-valued compositions), multivariate $t$ (robust heavy tails), and elliptical families generally. Mixture models (finite mixtures of normals, zero-inflated counts, latent-class models) extend parametric families to multimodal and excess-zero data; their likelihoods are non-concave and identifiability is delicate (§8).

**Model-level facts.** Exponential-family models have the regularity properties that make MLE theory clean (Chapter 99): sufficiency of the natural statistic, Fisher information $A''(\theta)$, and conjugate priors. Location-scale families admit robust alternatives (Student-$t$ instead of normal for heavy tails). The choice among families is a *modeling* decision with diagnostic consequences — normality diagnostics via QQ plots and skew/kurtosis; Poisson vs negative binomial via overdispersion tests; zero-inflation via hurdle/ZIP likelihood comparison (Chapter 56). *Misuse*: choosing a family because software defaults to it rather than because diagnostics support it — the family choice is the single most consequential parametric decision.

## 3. Parametric Models and the Exponential Family

**Structure.** A parametric model asserts $p_\theta$ lies in a finite-dimensional family indexed by $\theta \in \Theta \subseteq \mathbb{R}^p$. The *regular exponential family* form $f(x;\theta) = h(x)\exp\{\theta^\top T(x) - A(\theta)\}$ subsumes most classical models; natural parameter $\theta$, sufficient statistic $T(x)$, log-partition $A(\theta)$ with $E_\theta[T(X)] = \nabla A(\theta)$, $\mathrm{Var}_\theta[T(X)] = \nabla^2 A(\theta)$.

**Likelihood and identifiability.** $\ell(\theta) = \sum_i \{\theta^\top T(x_i) - A(\theta)\} + \text{const}$ is concave in canonical parameters — a global maximum exists under mild conditions and is unique when the model is identifiable (no two parameter values induce the same distribution). Identifiability fails for mixture components (label switching), overparameterized multinomial logit with redundant contrasts, and variance components at boundaries (§8).

**Estimation and inference.** MLE via score equations $\sum_i T(x_i) = n\nabla A(\theta)$; Fisher information $n\nabla^2 A(\theta)$; asymptotic normality $\sqrt n(\hat\theta - \theta) \Rightarrow N(0, I^{-1})$; uniform minimum-variance unbiased estimation for complete sufficient statistics (Chapter 99). Bayesian inference uses conjugate priors when available (normal-normal, gamma-Poisson, Dirichlet-multinomial) or generic priors with MCMC.

**Diagnostics.** Goodness-of-fit: deviance and Pearson chi-square for grouped/exponential-family data, QQ plots and moment checks for continuous data, posterior predictive checks for Bayesian fits, randomized quantile residuals for discrete GLMs (Dunn & Smyth 1996). **Prediction.** Plug-in predictive distribution $p(y_{new} \mid \hat\theta)$ or posterior predictive integrating over $\theta$ uncertainty — the latter is the correct Bayesian object.

**Limitations and misuse.** Parametric models are efficient only when correctly specified; misspecification produces precise but biased inference (the sandwich estimator fixes standard errors, not the estimand's meaning); the parametric assumption is strongest exactly where data are thinnest. Alternatives: nonparametric/semiparametric relaxations (§4–5), robust parametric families (Student-$t$, skew-$t$), model averaging.

## 4. Nonparametric Models

**Structure.** The parameter space is infinite-dimensional: the unknown object is a whole distribution function $F$, a density $f$, a regression function $m(x) = E[Y|X=x]$, or a conditional distribution. Nothing about shape is assumed beyond smoothness or monotonicity.

**Key models and estimation.** (i) *Empirical distribution function* $\hat F_n(x) = n^{-1}\sum_i \mathbf{1}_{X_i \le x}$ — nonparametric MLE of $F$, Glivenko–Cantelli consistent, Donsker-convergent to a Brownian bridge (Chapter 98); basis of EDF tests (KS, Anderson–Darling, Cramér–von Mises — Chapter 41). (ii) *Kernel density estimation* — smooth $\hat f$ with bandwidth governing the bias–variance tradeoff (§7.2 of Chapter 101). (iii) *Nonparametric regression* — Nadaraya–Watson, local polynomial, smoothing splines, k-NN; the estimand is the whole curve $m(\cdot)$, not a finite parameter. (iv) *Isotonic regression* — monotone $m$ under order constraints, fitted by pool-adjacent-violators; finite-sample risk bounds via shape constraints rather than smoothness.

**Inference.** Pointwise and uniform confidence bands via bootstrap, subsampling, or Gaussian-process approximations of the empirical process; rates are slower than parametric ($n^{-2/5}$ for density at interior points, $n^{-1/3}$ for monotone regression — Chapter 41).

**Assumptions and identifiability.** Only structural assumptions (smoothness order, monotonicity, support); identifiability is automatic for the distribution itself but conditional quantities need support conditions ($P(X=x)>0$ or smoothing).

**Limitations and misuse.** The curse of dimensionality caps nonparametric methods at low dimension; boundary bias; choice of smoothing parameter is itself an inference problem; nonparametric CIs can be very wide — honest coverage requires undersmoothing or explicit bias estimation. Misuse: reporting a wiggly KDE as "the density" without bandwidth sensitivity; applying NP methods in $d > 5$ where they silently interpolate noise.

## 5. Semiparametric Models

**Structure.** Parameter $=(\beta, \eta)$ where $\beta \in \mathbb{R}^p$ is finite-dimensional and $\eta$ is infinite-dimensional. Canonical examples: Cox's proportional hazards $h(t|X) = h_0(t)e^{X^\top\beta}$ (baseline hazard $h_0$ unspecified — Chapter 45); the Cox model's partial likelihood eliminates $h_0$; single-index models $E[Y|X] = g(X^\top\beta)$ with unknown link $g$; varying-coefficient models; single-index and projection-pursuit structures.

**Estimation.** Profile likelihood (maximize over $\eta$ for each $\beta$), partial likelihood (Cox), or estimating equations; semiparametric efficiency bounds via tangent-space projections (Bickel et al. 1993); influence-function-based inference and the efficient score (Chapters 11, 43–44).

**Assumptions and identifiability.** Cox requires proportional hazards (diagnosed via Schoenfeld residuals); single-index needs an identifiability condition (e.g., $E[X]=0$, $\mathrm{Var}(X)=I$, $\|\beta\|=1$). Misspecified parametric components of a semiparametric model bias only the parametric part if the nonparametric part is flexible — this is the semiparametric robustness property.

**Limitations and misuse.** Efficiency bounds are asymptotic; finite-sample behavior of profile estimators can be poor; "semiparametric" does not mean "assumption-free" — PH and index structure are strong constraints. Computation is heavier than parametric (Chapter 43).

## 6. Linear Models

### 6.1 Linear regression

**Structure.** $Y = X\beta + \varepsilon$, $E[\varepsilon|X]=0$, $\mathrm{Var}(\varepsilon|X) = \sigma^2 I$ (OLS); $\varepsilon \sim N(0,\sigma^2 I)$ for exact inference. **Likelihood.** Gaussian: $\ell(\beta,\sigma^2) = -\frac{n}{2}\log(2\pi\sigma^2) - \frac{1}{2\sigma^2}\|y - X\beta\|^2$ — least squares is MLE under normality and BLUE under Gauss–Markov conditions alone. **Identifiability.** Requires $\mathrm{rank}(X) = p$; collinearity makes $\beta$ unidentified (infinite OLS solutions — ridge regularizes). **Estimation.** $\hat\beta = (X^\top X)^{-1}X^\top y$ via QR/SVD; REML for variance components. **Inference.** $t$-tests and $F$-tests exact under normality; sandwich/HAC covariance for heteroskedasticity and autocorrelation; prediction intervals include the $\sqrt{1 + x_0^\top(X^\top X)^{-1}x_0}$ factor. **Diagnostics.** Residual vs fitted plots, QQ plots, leverage ($h_{ii}$), Cook's distance, variance inflation factors, RESET test for functional form, Breusch–Pagan/Durbin–Watson for heteroskedasticity/autocorrelation (Chapter 29). **Prediction.** $\hat y_0 = x_0^\top\hat\beta$ with interval; the model predicts conditional means — quantiles need quantile regression. **Limitations.** Linear-in-parameters is restrictive; Gaussian errors are needed only for exact small-sample inference, not for consistency; influential points can dominate — robust variants (Chapter 42, procedure §7.1). Misuse: interpreting $R^2$ as causal or predictive adequacy; extrapolating outside the covariate range.

### 6.2 Extensions within the linear family

Weighted least squares (known variances), feasible GLS (estimated covariance — panel data, Chapter 68), mixed models (§7 below), and linear models for transformed responses ($\log Y$) — each preserves the linear core while relaxing one assumption. The *generalized* family (§6.3) relaxes the response distribution and link.

## 7. Generalized Linear Models

### 7.1 Structure

**GLM.** $Y_i \sim$ exponential-family distribution with mean $\mu_i = E[Y_i|x_i]$; $g(\mu_i) = x_i^\top\beta$ for a link function $g$; variance $\mathrm{Var}(Y_i) = \phi V(\mu_i)$ with dispersion $\phi$ (=$1$ for binomial/Poisson, estimated otherwise). Three canonical cases: Gaussian (identity link — reduces to OLS), binomial (logit/probit/cloglog — binary and grouped proportions), Poisson (log link — counts). Extensions: negative binomial (overdispersion), gamma (positive continuous), multinomial and ordinal logistic (categorical responses — Chapters 53–56).

**Likelihood and estimation.** $\ell(\beta,\phi) = \sum_i [y_i\theta_i - b(\theta_i)]/a(\phi) + c(y_i,\phi)$ with $\theta_i = \theta(\mu_i)$; estimation by IRLS (equivalent to Newton for canonical links); score $\sum_i (y_i - \mu_i)x_i/(\phi V(\mu_i)) \cdot d\mu_i/d\eta_i$; observed information for Wald tests.

**Identifiability.** Same rank condition on $X$; link choice is part of the model, not the data — canonical links give concave likelihoods; noncanonical links need care but are valid.

**Inference and diagnostics.** Wald/LRT/score tests as in Chapter 100 §3; deviance $D = 2[\ell_{sat} - \ell_{model}]$ compared to $\chi^2_{n-p}$ for goodness of fit; Pearson residuals $(y_i - \hat\mu_i)/\sqrt{V(\hat\mu_i)}$; dispersion $\hat\phi = D/(n-p)$ flags over/underdispersion (Poisson $\hat\phi \gg 1$ → negative binomial); leverage from the IRLS hat matrix; separation in binary GLMs makes MLE diverge — use Firth's penalized likelihood (Firth 1993) or exact methods (Chapter 54).

**Prediction.** $\hat\mu_i = g^{-1}(x_i^\top\hat\beta)$ on the response scale — report on both link and response scales; intervals via delta method or bootstrap; for counts, the predictive distribution is negative-binomial when overdispersed.

**Limitations and misuse.** GLMs assume the mean–variance relationship $V(\mu)$ — violated under complex clustering (use GEE or mixed models); the link is a modeling choice whose misspecification biases coefficients; "logistic regression" is not automatically causal — confounding is an identification issue (§9, Chapter 35). Misuse: interpreting odds ratios as risk ratios (they diverge as outcome prevalence grows); ignoring offset terms for rates/exposures.

## 8. Hierarchical and Multilevel Models

### 8.1 Structure

**Model.** Data nested in groups: $y_{ij} = x_{ij}^\top\beta + z_{ij}^\top u_j + \varepsilon_{ij}$ with group-level random effects $u_j \sim N(0, G)$ (or other distributions) and errors $\varepsilon_{ij} \sim N(0, \sigma^2)$ or GLM-appropriate. Three-level and crossed random effects extend the nesting; longitudinal models add within-unit correlation via random intercepts/slopes or residual covariance structures (AR(1), unstructured). The Bayesian view is identical: hyperpriors on $\beta$, variance components $G,\sigma^2$, and possibly on the distribution of $u_j$ itself (nonparametric random effects — Chapter 79).

**Likelihood.** Marginalizing $u_j$ gives a likelihood in $(\beta, G, \sigma^2)$ that is typically intractable in closed form for nonlinear links (GLMMs) but Gaussian for LMMs: $y \sim N(X\beta, V)$ with $V = ZGZ^\top + \sigma^2 I$ block-diagonal by group.

**Identifiability.** Variance components are identified only through replication within groups — with one observation per group, $\sigma_u^2$ and $\sigma^2$ are not separately identified; crossed vs nested effects can be confused; fixed-effect variances (BLUPs shrink toward group means) require care in interpretation.

**Estimation.** LMMs: ML or REML (REML preferred for variance components — unbiased under normality); GLMMs: Laplace approximation (glmer default), adaptive Gauss–Hermite quadrature (more accurate, exponential in random-effect dimension), or Bayesian MCMC. **Inference.** Fixed effects via Wald tests with Kenward–Roger or Satterthwaite df corrections for small samples; variance components via LRT (with boundary-corrected null distributions — Self & Liang 1987) or profile likelihood CIs; random effects via BLUPs/EBLUPs (empirical Bayes shrinkage — Chapter 22).

**Diagnostics.** Residual checks at both levels; ICC $= \sigma_u^2/(\sigma_u^2 + \sigma^2)$ quantifies clustering; normality of random effects via QQ plots of BLUPs (shrinkage makes this check weak); convergence of quadrature/MCMC; sensitivity to variance-component estimates.

**Prediction.** Two distinct targets: *conditional* prediction (for a new observation in an existing group — includes the BLUP of $u_j$) vs *marginal* prediction (for a new group — integrates over $u_j$); confusing them underestimates uncertainty. Cluster-level predictions inform group-specific decisions; population-level predictions average them.

**Computation.** `lme4` (R), `statsmodels` MixedLM, `brms`/`rstanarm`/`PyMC` for Bayesian; large data need specialized algorithms (Chapter 16).

**Limitations and misuse.** Random-effects normality is an assumption, not a fact — heavy-tailed group effects need $t$ random effects; ML vs REML choice matters at small group counts; treating group fixed effects as random when groups are few (<5–10) gives unreliable variance estimates; ecological inference fallacies arise when group-level and individual-level relationships differ (Chapter 13).

## 9. Model Choice, Comparison, and the Model–Data Feedback Loop

No model is "true"; the question is fitness for the estimand and robustness to misspecification. Practical hierarchy: start parsimonious (OLS/logistic/Poisson), diagnose, extend only when residuals or subject knowledge demand it; compare nested models by LRT and non-nested by AIC/BIC/CV/Bayes factors (Chapter 100 §6); check sensitivity of conclusions to model choice; and remember that *all* parametric inference is conditional on the model — robust standard errors fix precision claims, not the estimand's meaning under misspecification. For causal questions, the model serves identification (Chapter 35); for prediction, only predictive accuracy matters and complex models (Chapter 103) often win.

## 10. Conclusion / Synthesis

The model classes documented here form a spectrum of assumption strength: probability models supply the atoms; parametric families trade robustness for efficiency; exponential-family structure delivers clean likelihood theory; nonparametric models relax shape at the cost of slower rates and wider intervals; semiparametric models isolate the parametric component of interest; linear models are the Gaussian special case; GLMs extend to non-Gaussian responses through the mean–variance–link triple; and hierarchical models add levels of dependence that mirror how data are actually collected. Model selection among them is itself a statistical procedure with its own uncertainty — reported honestly, it is part of the answer, not a footnote.

## Cross-References

- Chapter 7 (Random Variables; STAT-02-007)
- Chapter 8 (Expectation and Moments; STAT-03-008)
- Chapter 21 (Inference Foundations; STAT-06-021)
- Chapter 22 (Point Estimation; STAT-06-022)
- Chapter 29 (Linear Regression; STAT-08-029)
- Chapter 30 (Generalized Linear Models; STAT-08-030)
- Chapter 31 (Regularized, Mixed, and Bayesian Regression; STAT-08-031)
- Chapter 41 (Nonparametric Inference; STAT-11-041)
- Chapter 43 (Semiparametric Models; STAT-11-043)
- Chapter 45 (Survival Foundations; STAT-12-045)
- Chapter 53 (Contingency Tables; STAT-14-053)
- Chapter 56 (Zero-Inflated and Advanced Count Models; STAT-14-056)
- Chapter 79 (Modern Bayesian Statistics; STAT-20-079)
- Chapter 99 (Statistical Theorems: Sufficiency, Information, Optimality; STAT-25-099)
- Chapter 100 (Statistical Procedure Catalogue I; STAT-26-100)
- Chapter 103 (Statistical Model Encyclopedia II; STAT-26-103)
- Chapter 109 (Encyclopedia: Distributions and Theorems; STAT-28-109)
- Chapter 111 (Encyclopedia: Models and Estimators; STAT-28-111)

## References / Further Reading

- Agresti, A. (2013). *Categorical Data Analysis*, 3rd ed. Wiley.
- Bickel, P. J., Klaassen, C. A. J., Ritov, Y., and Wellner, J. A. (1993). *Efficient and Adaptive Estimation for Semiparametric Models*. Johns Hopkins University Press.
- Burnham, K. P. and Anderson, D. R. (2002). *Model Selection and Multimodel Inference*. Springer.
- Cameron, A. C. and Trivedi, P. K. (2005). *Microeconometrics*, 2nd ed. Cambridge University Press.
- Christensen, R. (2015). *Plane Answers to Complex Questions*. Springer.
- Cox, D. R. (1972). Regression models and life-tables. *JRSS-B* 34:187–220.
- Demidenko, E. (2013). *Mixed Models: Theory and Applications*. Wiley.
- Dunn, P. K. and Smyth, G. K. (1996). Randomized quantile residuals. *Journal of Computational and Graphical Statistics* 5(3):236–244.
- Fahrmeir, L. and Tutz, G. (2001). *Multivariate Statistical Modelling Based on Generalized Linear Models*. Springer.
- Firth, D. (1993). Bias reduction of maximum likelihood estimates. *Biometrika* 80(1):27–38.
- Fahrmeir, L., Kneib, T., Lang, S., and Marx, B. (2013). *Regression*. Springer.
- Gelman, A. and Hill, J. (2007). *Data Analysis Using Regression and Multilevel/Hierarchical Models*. Cambridge University Press.
- McCullagh, P. and Nelder, J. A. (1989). *Generalized Linear Models*, 2nd ed. Chapman & Hall.
- McCulloch, C. E., Searle, S. R., and Neuhaus, J. M. (2008). *Generalized, Linear, and Mixed Models*. Wiley.
- McCullagh, P. (1983). Quasi-likelihood functions. *Annals of Statistics* 11(1):59–67.
- Nelder, J. A. and Wedderburn, R. W. M. (1972). Generalized linear models. *JRSS-A* 135:370–384.
- Pinheiro, J. C. and Bates, D. M. (2000). *Mixed-Effects Models in S and S-PLUS*. Springer.
- Ruppert, D., Wand, M. P., and Carroll, R. J. (2003). *Semiparametric Regression*. Cambridge University Press.
- Self, S. G. and Liang, K.-Y. (1987). Asymptotic properties of maximum likelihood estimators and likelihood ratio tests under nonstandard conditions. *JASA* 82:605–610.
- Stram, D. O. and Lee, J. W. (1994). Variance components testing in the longitudinal mixed effects model. *Biometrics* 50:1171–1177.
- Wood, S. N. (2017). *Generalized Additive Models*, 2nd ed. Chapman & Hall/CRC.
- Hastie, T. J. and Tibshirani, R. J. (1990). *Generalized Additive Models*. Chapman & Hall.
