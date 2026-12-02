---
title: "Glossary, Notation Guide, and Acronym Dictionary — Statistics & Probability Corpus"
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/33_GLOSSARIES_DICTIONARIES/glossary_notation_acronyms.md
document_type: document
last_reviewed: 2026-11-30
---
# Glossary, Notation Guide, and Acronym Dictionary — Statistics & Probability Corpus

Part 33 support collection. Three parts: (A) master glossary of core terms, (B) notation conventions, (C) acronym dictionary.

## A. Master Glossary (selection, organized by theme)

### Foundations
- **Parameter**: unknown constant indexing a statistical model; **estimand**: population quantity of interest (a functional of the true distribution); **parameter vs estimand** diverge under misspecification.
- **Statistic**: any measurable function of the data; **estimator**: a statistic used to estimate a parameter; **estimate**: the realized value.
- **Sufficient statistic**: T(X) such that conditional distribution of X|T does not depend on θ; **minimal sufficient**: coarsest sufficient statistic.
- **Ancillary statistic**: sampling distribution independent of θ; **complete statistic**: E_θ[g(T)]=0 ∀θ ⇒ g=0 a.s.
- **Pivot**: statistic whose distribution does not depend on the parameter — basis of CIs and permutation tests.
- **Likelihood**: L(θ;x)=Πf(xᵢ;θ); not a probability density in θ; **likelihood ratio** L(θ₁)/L(θ₂).
- **Exponential family**: f(x;θ)=h(x)exp(θᵀT(x)−A(θ)); natural statistics T(X) are sufficient; A(θ) is log-partition.

### Inference
- **p-value**: P(data at least as extreme | H₀ true); **Type I error** α=P(reject H₀|H₀); **Type II error** β=P(fail to reject|H₁); **power**=1−β.
- **Confidence interval**: procedure with coverage probability 1−α under repeated sampling; **credible interval**: posterior probability statement.
- **Consistent estimator**: θ̂ₙ→θ in probability; **unbiased**: E[θ̂]=θ; **MSE**=Var+bias²; **efficient**: achieves Cramér–Rao bound asymptotically.
- **BLUE**: best linear unbiased estimator (Gauss–Markov); **UMVUE**: uniformly minimum variance unbiased estimator (Lehmann–Scheffé).
- **Bootstrap**: resampling with replacement to approximate sampling distributions; **jackknife**: leave-one-out; **permutation test**: exact test via label shuffling.
- **Multiple testing**: FWER (familywise error rate), FDR (false discovery rate); Bonferroni, Holm, Hochberg, Benjamini–Hochberg procedures.

### Models
- **Fixed effect**: parameter constant across groups; **random effect**: parameter drawn from a distribution; **mixed model**: both.
- **GLM**: generalized linear model — exponential-family response, linear predictor η=Xβ, link function g(μ)=η.
- **Overdispersion**: Var(Y)>E(Y) (e.g., negative binomial vs Poisson); **underdispersion**: Var<E.
- **Heteroskedasticity**: non-constant error variance; **autocorrelation**: correlated errors over time/space.
- **Cox proportional hazards**: h(t|x)=h₀(t)exp(xᵀβ); **partial likelihood** estimates β without specifying h₀.
- **Latent variable**: unobserved construct; **measurement model**: links observed indicators to latent variables.

### Causal inference
- **Potential outcomes**: Y(1), Y(0) for treated/control; **ATE**: average treatment effect E[Y(1)−Y(0)]; **CATE**: conditional ATE.
- **Confounder**: variable affecting both treatment and outcome; **collider**: common effect; **mediator**: variable on causal pathway.
- **DAG**: directed acyclic graph representing causal structure; **do-calculus**: Pearl's rules for causal identification.
- **IV**: instrumental variable — affects treatment, affects outcome only through treatment; **RDD**: regression discontinuity; **DiD**: difference-in-differences; **PSM**: propensity score matching.

### Bayesian
- **Prior**: π(θ) before data; **posterior**: π(θ|x)∝L(θ;x)π(θ); **likelihood**: p(x|θ).
- **Conjugate prior**: prior yielding closed-form posterior (e.g., beta–binomial, gamma–Poisson, normal–normal).
- **MCMC**: Markov chain Monte Carlo — Metropolis–Hastings, Gibbs, HMC, NUTS; **ESS**: effective sample size.
- **HPD**: highest posterior density interval; **BMA**: Bayesian model averaging; **Bayes factor**: posterior odds of models.
- **Empirical Bayes**: estimating hyperparameters from data (Robbins, Efron–Morris).

### Time series
- **Stationarity**: distribution invariant to time shifts (strict) or mean/variance/covariance invariant (weak/covariance).
- **ACF/PACF**: autocorrelation/partial autocorrelation functions; **white noise**: uncorrelated series with zero mean, constant variance.
- **AR/MA/ARMA/ARIMA**: autoregressive, moving average, combined, integrated models.
- **Unit root**: nonstationarity where shocks have permanent effects; **cointegration**: linear combination of nonstationary series is stationary.
- **ARCH/GARCH**: autoregressive conditional heteroskedasticity — volatility clustering.

### Machine learning
- **ERM/SRM**: empirical risk minimization / structural risk minimization.
- **Bias–variance trade-off**: decomposition of prediction error; **overfitting/underfitting**.
- **VC dimension**: measure of hypothesis class complexity; **Rademacher complexity**: empirical measure of complexity.
- **PAC learning**: probably approximately correct — sample complexity bounds.
- **Regularization**: penalty on model complexity (L1 lasso, L2 ridge, elastic net).
- **Ensemble**: combination of multiple models (bagging, boosting, random forests, stacking).

### Missing data
- **MCAR**: missing completely at random; **MAR**: missing at random (depends on observed); **MNAR**: missing not at random.
- **Ignorable**: missingness mechanism independent of missing values given observed data.
- **Multiple imputation**: generate m plausible datasets, analyze each, combine via Rubin's rules.

### Survival/reliability
- **Hazard function**: h(t)=f(t)/S(t) instantaneous failure rate; **survival function** S(t)=P(T>t); **cumulative hazard** H(t)=−log S(t).
- **Censoring**: observation ends before event; **truncation**: observation starts after event time.
- **Kaplan–Meier**: product-limit estimator of S(t); **Cox model**: semiparametric PH regression.

## B. Notation Conventions

| Symbol | Meaning |
|--------|---------|
| X, Y | random variables; x, y their realizations |
| θ | parameter; θ̂ estimator/estimate; θ₀ true value |
| P(·), E[·], Var(·), Cov(·), Corr(·) | probability, expectation, variance, covariance, correlation |
| f(x;θ) or p(x;θ) | density/mass function |
| F(x) | cumulative distribution function; F⁻¹(p) quantile function |
| Σᵢ, Πᵢ | summation, product over i |
| ~ | distributed as; ⇒ converges in distribution; →ᵖ in probability; → a.s. almost surely |
| i.i.d. | independent and identically distributed |
| N(μ,σ²) | normal distribution (mean μ, variance σ²) — note some texts use precision |
| χ², t, F | chi-square, Student-t, F distributions |
| ℝ, ℝᵈ | real numbers, d-dimensional Euclidean space |
| log, exp | natural logarithm, exponential |
| I(θ) | Fisher information matrix; I(θ)⁻¹ asymptotic variance |
| ℓ(θ) | log-likelihood |
| α | significance level; β | type II error / regression coefficient |
| H₀, H₁ | null and alternative hypotheses |
| β | regression coefficient; β̂ estimate |
| ε or e | error term/residual |
| X̄, s² | sample mean, sample variance |
| p, q | probability and 1−p (binomial) |
| λ | Poisson rate / exponential rate / eigenvalue |
| μ, σ | population mean, standard deviation; σ² variance |
| Σ | covariance matrix (multivariate normal) |
| Z | standard normal; z-score |
| t | time index (time series) or Student-t distribution |
| n | sample size; p | number of parameters |
| k | number of categories/classes |
| R | real numbers; ℝ⁺ positive reals |
| ∅ | empty set; Ω sample space |
| σ-algebra ℱ | collection of measurable events |
| ⇒, → | convergence in distribution, convergence in probability |

## C. Acronym Dictionary (selection)

| Acronym | Expansion |
|---------|-----------|
| ACF | Autocorrelation function |
| ADF | Augmented Dickey–Fuller (test) |
| AIC | Akaike information criterion |
| ANCOVA | Analysis of covariance |
| ANOVA | Analysis of variance |
| AR | Autoregressive (model) |
| ARIMA | Autoregressive integrated moving average |
| ARMA | Autoregressive moving average |
| ATE | Average treatment effect |
| BART | Bayesian additive regression trees |
| BCa | Bias-corrected accelerated (bootstrap) |
| BIC | Bayesian information criterion |
| BLUE | Best linear unbiased estimator |
| BMA | Bayesian model averaging |
| CAR | Conditional autoregressive |
| CATE | Conditional average treatment effect |
| CI | Confidence interval |
| CLT | Central limit theorem |
| CMC | Conway–Maxwell–Poisson (distribution) |
| CV | Cross-validation |
| DAG | Directed acyclic graph |
| DEFF | Design effect |
| DF | Degrees of freedom |
| DGP | Data-generating process |
| DiD | Difference-in-differences |
| DML | Double/debiased machine learning |
| DP | Dirichlet process / differential privacy (context-dependent) |
| EDF | Empirical distribution function |
| EM | Expectation–maximization |
| ERGM | Exponential random graph model |
| ESS | Effective sample size |
| EVT | Extreme value theory |
| FDR | False discovery rate |
| FWER | Familywise error rate |
| FWL | Frisch–Waugh–Lovell theorem |
| GARCH | Generalized autoregressive conditional heteroskedasticity |
| GEE | Generalized estimating equations |
| GLM | Generalized linear model |
| GMM | Generalized method of moments |
| GP | Gaussian process / generalized linear model context |
| HAC | Heteroskedasticity and autocorrelation consistent |
| HMC | Hamiltonian Monte Carlo |
| HPD | Highest posterior density |
| IQR | Interquartile range |
| IRLS | Iteratively reweighted least squares |
| IV | Instrumental variable |
| KDE | Kernel density estimation |
| KM | Kaplan–Meier (estimator) |
| KNN | k-nearest neighbors |
| KS | Kolmogorov–Smirnov (test) |
| LASSO | Least absolute shrinkage and selection operator |
| LME | Linear mixed effects |
| LLN | Law of large numbers |
| LRT | Likelihood-ratio test |
| MA | Moving average (model) |
| MANOVA | Multivariate analysis of variance |
| MAR | Missing at random |
| MCAR | Missing completely at random |
| MCMC | Markov chain Monte Carlo |
| MCD | Minimum covariance determinant |
| MDL | Minimum description length |
| MLE | Maximum likelihood estimator |
| MNAR | Missing not at random |
| MVN | Multivariate normal |
| NUTS | No-U-turn sampler |
| OLS | Ordinary least squares |
| PAC | Probably approximately correct |
| PACF | Partial autocorrelation function |
| PDF/PMF | Probability density/mass function |
| PH | Proportional hazards |
| PLS | Partial least squares |
| PQL | Penalized quasi-likelihood |
| PP | Probabilistic programming / propensity score |
| PSIS | Pareto-smoothed importance sampling |
| QQ | Quantile–quantile (plot) |
| RCT | Randomized controlled trial |
| REML | Restricted maximum likelihood |
| RDD | Regression discontinuity design |
| RF | Random forest / risk factor |
| RMSE | Root mean squared error |
| ROC | Receiver operating characteristic |
| SDE | Stochastic differential equation |
| SEM | Structural equation model / standard error of mean |
| SIR | Sampling-importance-resampling |
| SMC | Sequential Monte Carlo |
| SPDE | Stochastic partial differential equation |
| SPRT | Sequential probability ratio test |
| SVD | Singular value decomposition |
| SVM | Support vector machine |
| TOST | Two one-sided tests |
| UQ | Uncertainty quantification |
| VAR | Vector autoregression / variance |
| VECM | Vector error-correction model |
| VI | Variational inference |
| VIF | Variance inflation factor |
| WLS | Weighted least squares |
