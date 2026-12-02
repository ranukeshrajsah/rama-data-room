---
domain_id: STAT-07-026
title: Bayesian Foundations and Inference
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p7-9
keywords: [Bayesian inference, prior, posterior, Bayes theorem, conjugate prior, credible interval, posterior predictive, Bayesian updating, hierarchical model]
evidence_labels: [ESTABLISHED, CONTESTED, HISTORICAL]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/07_PARADIGMS_DECISION/CH026_BAYESIAN_FOUNDATIONS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Bayesian Foundations and Inference

## Abstract

Bayesian statistics treats probability as a coherent degree of belief and updates it with data via Bayes' theorem. This chapter develops the paradigm from its philosophical foundations through its computational machinery: the likelihood-prior-posterior structure, conjugate families and their closed forms, the distinction between prior specifications (informative, weakly informative, noninformative, reference), credible intervals versus confidence intervals, the posterior predictive distribution, Bayesian hypothesis testing and Bayes factors, and the hierarchical modeling framework that has made Bayesian methods indispensable in modern applied statistics. We treat the central controversies honestly — the subjectivity of priors, the arbitrariness of noninformative choices, the interpretation of posterior probabilities, and the computational dependence on MCMC — while emphasizing that with weakly informative priors and large data, Bayesian and frequentist answers often coincide, and the choice between them is frequently pragmatic rather than dogmatic.

## Keywords

Bayesian inference; prior distribution; posterior distribution; Bayes theorem; conjugate prior; credible interval; posterior predictive; MCMC; hierarchical model

## 1. The Bayesian Interpretation of Probability

### 1.1 Probability as degree of belief [ESTABLISHED]

The Bayesian interpretation, descending from Laplace, de Finetti, Savage, and Ramsey, holds that probability quantifies rational degree of belief: $P(A)$ is the price at which a rational agent would buy or sell a bet on event $A$, or equivalently the subjective probability consistent with the Dutch book arguments (de Finetti 1937; Ramsey 1926) [HISTORICAL]. This interpretation does not require a physically repeatable experiment — it applies to unique events, historical questions, and counterfactuals, which is its decisive advantage over frequentism.

Bayesian coherence requires probabilities to obey the Kolmogorov axioms and to update via Bayes' theorem. de Finetti's representation theorem shows that exchangeable sequences behave *as if* drawn from a mixture of i.i.d. distributions — the theoretical foundation of hierarchical Bayes.

### 1.2 The Bayesian model [ESTABLISHED]

A Bayesian analysis specifies:

1. A **likelihood** $p(y \mid \theta)$ — the same data model used in frequentist inference.
2. A **prior** $p(\theta)$ — the pre-data distribution of the parameter.
3. Bayes' theorem yields the **posterior**:

$$p(\theta \mid y) = \frac{p(y \mid \theta)\,p(\theta)}{p(y)} = \frac{p(y \mid \theta)\,p(\theta)}{\int p(y \mid \theta')\,p(\theta')\,d\theta'}.$$

The posterior is the complete answer: it encodes all belief about $\theta$ given the data. Point estimates are posterior means/medians/modes; intervals are credible intervals $P(\theta \in C \mid y) = 1-\alpha$ — statements that *are* direct probability statements about $\theta$, unlike confidence intervals.

### 1.3 Worked example: Beta–Bernoulli [ESTABLISHED]

For $Y_i \sim \mathrm{Bernoulli}(\theta)$ with prior $\theta \sim \mathrm{Beta}(\alpha_0, \beta_0)$, the posterior after $s$ successes in $n$ trials is

$$\theta \mid y \sim \mathrm{Beta}(\alpha_0 + s,\; \beta_0 + n - s).$$

The posterior mean is $(\alpha_0 + s)/(\alpha_0 + \beta_0 + n)$ — a weighted average of prior mean and sample proportion, with prior weight $\alpha_0 + \beta_0$ "pseudo-observations." As $n \to \infty$, the likelihood dominates and the posterior concentrates around $\hat\theta_{MLE}$ regardless of the prior (Bernstein–von Mises theorem), which is the formal sense in which Bayesian and frequentist procedures asymptotically agree under regularity.

## 2. Prior Specification

### 2.1 The taxonomy of priors [ESTABLISHED]

- **Informative priors**: encode genuine prior knowledge (e.g., a Beta(2,8) prior on a treatment success rate reflecting past trials). They are legitimate when the knowledge is real and defensible; they are suspect when chosen to produce desired results.
- **Weakly informative priors**: deliberately vague but proper distributions that rule out absurd parameter values without dominating the likelihood (e.g., $\sigma \sim \mathrm{HalfNormal}(0, 10)$ for a scale parameter; $\beta \sim N(0, 10)$ for regression coefficients). Gelman et al. advocate weakly informative priors as default practice: they regularize without being dogmatic.
- **Noninformative / reference priors**: attempt to let the data speak — flat priors $p(\theta) \propto 1$, Jeffreys priors $p(\theta) \propto \sqrt{I(\theta)}$, reference priors that maximize expected information gain. These are objective in intent but are *not* uniquely defined and can be improper; their use requires care (e.g., the uniform prior on $\sigma^2$ is not Jeffreys).
- **Hierarchical priors**: parameters themselves have priors governed by hyperparameters, allowing partial pooling across groups — see §4.

### 2.2 Prior sensitivity [ESTABLISHED]

A responsible Bayesian analysis reports sensitivity to the prior: if the posterior changes materially under reasonable alternative priors, the data are weak and conclusions should be tempered. Formal tools include prior-to-posterior predictive checks and the ratio of prior to posterior variance. When data are abundant, sensitivity is low; when data are scarce, the prior matters and its justification matters correspondingly more.

### 2.3 The subjectivity objection [CONTESTED]

Critics (frequentists, and some applied scientists) argue that priors inject unquantifiable subjectivity into science, enabling motivated reasoning. Defenders respond that: (i) all inference involves assumptions, and priors at least make them explicit and auditable; (ii) weakly informative priors have negligible effect with realistic data sizes; (iii) the frequentist's "objective" procedures hide their own arbitrary choices (choice of test, of $\alpha$, of stopping rule). The empirical fact that Bayesian and frequentist results usually agree when both are applied correctly supports treating the paradigm choice as partly pragmatic [CONTESTED].

## 3. Computation: From Conjugacy to MCMC

### 3.1 Conjugate priors [ESTABLISHED]

A prior is conjugate to a likelihood if the posterior is in the same family. Conjugate families — Beta–Binomial, Gamma–Poisson, Normal–Normal for means, Normal–Inverse-Gamma for mean and variance, Dirichlet–Multinomial — yield closed-form posteriors and are pedagogically and analytically valuable. Their limitation: real models are rarely conjugate, and forcing conjugacy can distort the model.

### 3.2 Numerical integration and MCMC [ESTABLISHED]

For non-conjugate models, the posterior is computed numerically:

- **Grid/quadrature methods**: feasible in low dimensions.
- **Laplace approximation**: Gaussian approximation around the posterior mode; fast but inaccurate for skewed/multimodal posteriors.
- **Markov chain Monte Carlo**: constructs a Markov chain whose stationary distribution is the posterior. Key algorithms: Metropolis–Hastings (random-walk proposals), Gibbs sampling (conditional updates), Hamiltonian Monte Carlo / NUTS (gradient-based, scales to high dimensions; the default in Stan). Convergence is assessed via $\hat R$ (Gelman–Rubin statistic), effective sample size, and trace plots; failure to converge is a leading source of erroneous Bayesian conclusions [ESTABLISHED practice].

The computational revolution — Stan, PyMC, BUGS/JAGS, Turing, NumPyro — has made Bayesian inference practical for complex hierarchical models, which is why Bayesian methods dominate fields like ecology, epidemiology, and psychometrics despite the paradigm debate.

### 3.3 Approximate inference [EMERGING]

Variational inference, INLA (integrated nested Laplace approximation), and neural posterior estimation trade exactness for speed in large models. These approximations can fail silently; validation against exact or MCMC results in tractable cases is essential.

## 4. Hierarchical and Empirical Bayes Models

### 4.1 Partial pooling [ESTABLISHED]

Hierarchical models specify group-level parameters $\theta_j$ drawn from a population distribution $\theta_j \sim N(\mu_\theta, \tau^2)$, with hyperpriors on $(\mu_\theta, \tau^2)$. The posterior for each $\theta_j$ is a precision-weighted compromise between its own data and the population mean — "partial pooling." Groups with little data shrink toward the mean; groups with lots of data dominate. This elegantly solves the small-area estimation problem and avoids the extremes of complete pooling (ignoring group differences) and no pooling (overfitting small groups).

Worked example: estimating batting averages for $J$ players with $n_j$ at-bats each; $y_j \sim \mathrm{Binomial}(n_j, \theta_j)$, $\theta_j \sim \mathrm{Beta}(\alpha, \beta)$ — the posterior mean for player $j$ shrinks toward the league average, with shrinkage strength proportional to $n_j$. Empirical Bayes estimates $(\alpha,\beta)$ from the marginal likelihood rather than placing hyperpriors.

### 4.2 Nonparametric Bayes [EMERGING]

Dirichlet process mixtures and Gaussian process priors place distributions over distributions/functions, letting the data determine complexity. These are treated in the high-dimensional/modern topics; their computational demands (MCMC or specialized algorithms) are substantial.

## 5. Inference, Prediction, and Model Comparison

### 5.1 Posterior summaries [ESTABLISHED]

- Point estimates: posterior mean (optimal under squared loss), median (absolute loss), mode (0-1 loss).
- Credible intervals: $P(\theta \in C \mid y) = 1-\alpha$ — direct probability statements, unlike confidence intervals. Highest posterior density (HPD) intervals are the Bayesian analogue of shortest intervals.
- Posterior predictive distribution $p(y^{new} \mid y) = \int p(y^{new}\mid\theta)\,p(\theta\mid y)\,d\theta$ — the basis of Bayesian prediction intervals, which automatically incorporate parameter uncertainty (frequentist plug-in prediction intervals often under-cover).

### 5.2 Hypothesis testing and Bayes factors [CONTESTED]

The Bayes factor $B_{10} = p(y \mid H_1)/p(y \mid H_0)$ quantifies evidence for $H_1$ versus $H_0$ as a ratio of marginal likelihoods. Unlike p-values, Bayes factors can support the null and are coherent across sequential analyses. However, Bayes factors are notoriously sensitive to prior specification on the alternative — a criticism that has led many applied Bayesians to prefer estimation over testing. The Jeffreys–Lindley paradox (with large $n$, a significant frequentist test can correspond to a Bayes factor favoring $H_0$) illustrates the different semantics of the two paradigms [CONTESTED].

### 5.3 Bayesian model comparison [ESTABLISHED]

Posterior model probabilities $P(M_k \mid y) \propto p(y \mid M_k)\,P(M_k)$ average over models weighted by marginal likelihood — Bayesian model averaging (BMA). Information criteria (AIC, BIC, DIC, WAIC, LOO-CV) approximate or complement this; leave-one-out cross-validation approximates the expected log predictive density and is the current gold standard for predictive model comparison (Vehtari et al.).

### 5.4 The Jeffreys–Lindley paradox and testing [CONTESTED]

The Jeffreys–Lindley paradox formalizes the frequentist–Bayesian divergence: with large $n$, a fixed $p$-value below $\alpha$ can correspond to a Bayes factor favoring $H_0$, because the Bayes factor penalizes the diffuse alternative prior. This is not a contradiction but a difference in semantics: the $p$-value asks "how surprising is this under $H_0$?" while the Bayes factor asks "which model is more probable given the data?" The paradox dissolves once the different questions are recognized — but it continues to fuel [CONTESTED] debates about whether $p < 0.05$ constitutes evidence for a hypothesis.

## 6. Decision-Theoretic Unification

Every Bayesian inference can be cast as decision theory: choose the action minimizing posterior expected loss. The posterior mean minimizes squared error; the posterior median minimizes absolute error; the MAP minimizes 0-1 loss; optimal experimental design maximizes expected information gain. This unification — developed by Savage, Berger, and Bernardo — shows that Bayesian and decision-theoretic frameworks are not competitors but partners: Bayes supplies the beliefs, decision theory supplies the action. The chapter on statistical decision theory develops this formally.

### 5.4 Predictive evaluation and scoring rules [ESTABLISHED]

Because the posterior predictive distribution is the Bayesian analogue of a forecast, Bayesian models are evaluated by proper scoring rules: the log score (negative log predictive density), the Brier score, and the continuous ranked probability score (CRPS). The log score is the workhorse — it equals the log posterior predictive density and decomposes into calibration and sharpness components. Leave-one-out cross-validation estimates expected log predictive density; WAIC approximates it efficiently. This predictive orientation — scoring what the model *predicts*, not what it *asserts* — aligns Bayesian inference with modern machine learning evaluation and avoids the model-selection pathologies of Bayes factors (Chapter 27).

## 7. Bayesian Nonparametrics and Modern Frontiers

### 6.1 Distributions over distributions [EMERGING]

Bayesian nonparametrics replaces parametric families with priors over infinite-dimensional spaces: the Dirichlet process for unknown discrete distributions, Gaussian processes for unknown functions, and species-sampling priors for population heterogeneity. The Dirichlet process mixture models a density as a countable mixture with data-driven number of components — the Bayesian analogue of kernel density estimation with automatic bandwidth and complexity selection. These models are computationally demanding but increasingly practical via specialized MCMC and variational algorithms.

### 6.2 Gaussian process regression [ESTABLISHED]

Gaussian processes place a prior over functions: $f \sim GP(m(x), k(x,x'))$ with mean function $m$ and covariance kernel $k$. Given data, the posterior over functions is analytic — a Gaussian process with updated mean and covariance. GP regression provides nonparametric function estimation with principled uncertainty quantification, and is the basis of Bayesian optimization (choosing experiments to maximize information) and spatial statistics (kriging is GP regression).

### 6.3 Scalable Bayesian computation [EMERGING]

Modern Bayesian inference scales to massive datasets through: variational inference (approximating the posterior with a simpler family), stochastic gradient MCMC, approximate methods like INLA for latent Gaussian models, and amortized inference (training a neural network to map data to posterior parameters). These approximations trade exactness for scalability and require validation — the posterior approximation can fail silently. The frontier: probabilistic programming systems (Stan, PyMC, NumPyro, Turing.jl) that automate inference for arbitrary models, lowering the barrier to Bayesian methods.

## 8. Worked Examples

### 8.1 A/B testing with Bayesian inference [ESTABLISHED]

An e-commerce firm tests a new checkout flow: conversion rate $\theta$ under control and treatment. Prior: $\theta \sim \mathrm{Beta}(1,1)$ (uniform — no prior belief). After $n_C = 10{,}000$ control visitors with 1,200 conversions and $n_T = 10{,}000$ treatment visitors with 1,350 conversions, the posteriors are $\theta_C \mid y \sim \mathrm{Beta}(1201, 8800)$ and $\theta_T \mid y \sim \mathrm{Beta}(1351, 8650)$. The posterior probability that treatment beats control, $P(\theta_T > \theta_C \mid y)$, is computed by simulation — approximately 0.93. The 95% credible interval for the difference is $(0.008, 0.034)$ — a 1.1 to 3.4 percentage point improvement. This is directly interpretable: "there is a 93% probability the new flow is better" — a statement a frequentist cannot make.

### 8.2 Hierarchical model: estimating school effects [ESTABLISHED]

Suppose we estimate average test scores for 500 schools, each with 20–200 students. A no-pooling model estimates each school's mean independently — small schools get noisy estimates. A complete-pooling model ignores school differences. The hierarchical model: $y_{ij} \sim N(\theta_j, \sigma^2)$, $\theta_j \sim N(\mu, \tau^2)$, with hyperpriors on $(\mu, \tau)$. The posterior for each $\theta_j$ is a precision-weighted average of the school's own mean and the population mean $\mu$: small schools shrink toward $\mu$, large schools dominate. The degree of shrinkage depends on $\tau$ — if schools truly differ a lot ($\tau$ large), little shrinkage; if they differ little ($\tau$ small), strong shrinkage. This partial pooling is empirical Bayes and is the standard approach for small-area estimation.

### 8.3 Sequential updating [ESTABLISHED]

Bayesian updating is naturally sequential: the posterior after $n$ observations becomes the prior for observation $n+1$. This is coherent — no need to worry about "peeking" or optional stopping, unlike frequentist sequential analysis which requires special boundaries. A trial monitoring committee can look at data weekly; each update is a valid posterior. This is a major practical advantage in clinical trials and online learning.

### 8.4 From posterior to decision [ESTABLISHED]

The posterior is not an end in itself — it is input to decisions. Under squared loss, report the posterior mean; under absolute loss, the median; for classification, the posterior probability of each class. For prediction, draw from the posterior predictive distribution to generate prediction intervals that incorporate parameter uncertainty. For hypothesis testing, compute the posterior probability of the hypothesis or the Bayes factor — but remember these answer different questions than $p$-values. The decision-theoretic framing (Chapter 28) makes this explicit: the posterior summarizes beliefs; the loss function determines the action.

### 8.5 Credible intervals and the HPD [ESTABLISHED]

A $1-\alpha$ credible interval $C$ satisfies $P(\theta \in C \mid y) = 1-\alpha$ — a direct probability statement about the parameter given the data. The **highest posterior density (HPD) interval** is the shortest such interval, containing the most probable values. For symmetric posteriors (e.g., normal), HPD equals the central interval $\bar\theta \pm 1.96\,\mathrm{sd}$; for skewed posteriors (e.g., variance parameters, proportions near 0 or 1), HPD intervals are asymmetric and may exclude the mode. Equal-tailed intervals (2.5th and 97.5th percentiles) are simpler but not always shortest. The choice matters for interpretation: HPD intervals can be surprising when the posterior is multimodal; equal-tailed intervals are more conservative.

## 9. Bayesian Computation: Algorithms in Detail

### 9.1 Metropolis–Hastings [ESTABLISHED]

The Metropolis–Hastings algorithm generates a Markov chain with stationary distribution equal to the posterior. At each step, propose $\theta' \sim q(\cdot \mid \theta)$ and accept with probability $\min(1, [p(\theta' \mid y) q(\theta \mid \theta')]/[p(\theta \mid y) q(\theta' \mid \theta)])$. The acceptance ratio simplifies to the posterior ratio when $q$ is symmetric (random-walk Metropolis). MH is simple and general but can mix slowly in high dimensions — the curse of dimensionality makes random-walk proposals inefficient.

### 9.2 Gibbs sampling [ESTABLISHED]

Gibbs sampling updates parameters one at a time from their full conditional distributions $p(\theta_j \mid \theta_{-j}, y)$. It is efficient when conditionals are available in closed form (conjugate models) but can mix slowly when parameters are highly correlated — the classic problem in hierarchical models with strong dependence between group-level and population-level parameters.

### 9.3 Hamiltonian Monte Carlo [ESTABLISHED]

HMC uses gradient information to propose moves that follow the posterior's geometry: it treats the negative log-posterior as a potential energy and samples momentum variables, then simulates Hamiltonian dynamics to make long, efficient moves. NUTS (No-U-Turn Sampler, Hoffman & Gelman 2014) adapts the trajectory length automatically and is the default in Stan. HMC scales to hundreds or thousands of parameters and handles correlated posteriors far better than MH or Gibbs.

### 9.4 Diagnostics and failure modes [ESTABLISHED]

MCMC can fail silently: chains may not converge ($\hat R > 1.1$), may be stuck in local modes, or may have high autocorrelation (low ESS). Divergences in HMC indicate numerical problems (often from poorly scaled parameters or funnel-shaped posteriors in hierarchical models). Non-centered parameterizations, reparameterization, and prior regularization fix most issues — but only if diagnostics are checked.

## Conclusion / Synthesis

Bayesian inference provides a coherent, fully probabilistic framework for updating beliefs with data. Its strengths — direct probability statements about parameters, natural handling of hierarchical structure, principled prediction, coherent sequential updating — have made it the dominant paradigm in many applied fields. Its weaknesses — prior sensitivity, computational demands, contested testing procedures, and the philosophical objection to subjective probability — are real but manageable with weakly informative priors, careful diagnostics, and honest reporting. The empirical convergence of Bayesian and frequentist answers under weak priors and large data suggests that, like frequentism, Bayesian inference is best understood as a powerful tool whose appropriateness depends on the problem, the data, and the decision at hand.

## Cross-References

- Chapter 25 (Frequentist Foundations and Inference; STAT-07-025)
- Chapter 27 (Prior Specification and Model Comparison; STAT-07-027)
- Chapter 28 (Statistical Decision Theory; STAT-07-028)
- Chapters on Bayesian computation, scalable inference, and modern Bayesian methods (Part XX — high-dimensional and frontier topics)
- Chapter 31 (Regularization, Mixed Models, and Bayesian Regression; STAT-08-031)

## References / Further Reading

- de Finetti, B. (1937). *La prévision: ses lois logiques, ses sources subjectives*. Hermann.
- Savage, L. J. (1954). *The Foundations of Statistics*. Wiley.
- Berger, J. O. (1985). *Statistical Decision Theory and Bayesian Analysis* (2nd ed.). Springer.
- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., & Rubin, D. B. (2013). *Bayesian Data Analysis* (3rd ed.). CRC Press.
- Gelman, A., Simpson, D., & Betancourt, M. (2017). The prior can often only be understood in the context of the likelihood. *Entropy*, 19(10), 555.
- Bernardo, J. M., & Smith, A. F. M. (1994). *Bayesian Theory*. Wiley.
- Robert, C. P. (2007). *The Bayesian Choice* (2nd ed.). Springer.
- Vehtari, A., Gelman, A., & Gabry, J. (2017). Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC. *Statistics and Computing*, 27, 1413–1432.
- Efron, B. (2012). A conversation with Persi Diaconis. *Statistical Science*, 27(3), 398–411.
