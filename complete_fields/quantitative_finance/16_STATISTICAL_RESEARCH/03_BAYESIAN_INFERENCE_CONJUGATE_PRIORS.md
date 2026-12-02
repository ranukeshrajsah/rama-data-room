---
title: "03 — Bayesian Inference and Conjugate Priors"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/03_BAYESIAN_INFERENCE_CONJUGATE_PRIORS.md
document_type: document
last_reviewed: 2026-11-30
interpretation_of_hyperparameters: "$\\kappa_0$ acts as a prior sample size; $a_0, b_0$ encode prior beliefs about variance ($b_0/(a_0-1)$ is the prior mean of $\\sigma^2$ for $a_0>1$)."
---
# 03 — Bayesian Inference and Conjugate Priors

## 3.1 The Bayesian paradigm

Bayesian inference treats the parameter $\theta$ as a random variable with a prior distribution $\pi(\theta)$, and updates it with data via Bayes' theorem:

$$
\pi(\theta \mid x) = \frac{L(\theta; x)\,\pi(\theta)}{m(x)},
\qquad
m(x) = \int L(\theta;x)\,\pi(\theta)\,d\theta,
$$

where $m(x)$ is the **marginal likelihood** (evidence). The posterior $\pi(\theta\mid x)$ is the complete inferential object: point estimates (posterior mean, median, mode), interval estimates (credible intervals), and predictive distributions all derive from it. Unlike frequentist inference, Bayesian methods deliver finite-sample uncertainty quantification without asymptotic approximation, incorporate prior information coherently, and extend naturally to hierarchical and latent-variable models.

### 3.1.1 Why Bayesian methods matter in finance

- **Small samples:** many financial estimation problems have short effective samples (regime changes limit usable history); priors regularize.
- **Structured uncertainty:** posterior distributions over parameters feed directly into risk measures (posterior predictive distributions of losses).
- **Sequential updating:** new data updates posteriors without re-estimation; natural for online learning and regime tracking.
- **Regularization:** priors act as penalties — ridge regression is Bayesian linear regression with a Gaussian prior; LASSO corresponds to a Laplace prior.
- **Decision-theoretic foundation:** Bayes' theorem minimizes expected posterior loss, aligning inference with utility (e.g., portfolio choice under posterior uncertainty — see 11_PORTFOLIO_THEORY).

## 3.2 Conjugate priors

A prior $\pi(\theta)$ is **conjugate** for a likelihood family if the posterior belongs to the same parametric family. Conjugacy yields closed-form posteriors and interpretable hyperparameters.

### 3.2.1 Normal–normal (unknown mean, known variance)

Likelihood: $x_i \sim N(\mu, \sigma^2)$, $\sigma^2$ known. Prior: $\mu \sim N(m_0, s_0^2)$. Posterior:

$$
\mu \mid x \sim N(m_n, s_n^2),
\qquad
\frac{1}{s_n^2} = \frac{1}{s_0^2} + \frac{n}{\sigma^2},
\qquad
m_n = s_n^2\left(\frac{m_0}{s_0^2} + \frac{n\bar x}{\sigma^2}\right).
$$

Precision-weighted average of prior mean and sample mean. As $n\to\infty$, $s_n^2\to\sigma^2/n$ and the data dominate.

### 3.2.2 Normal–inverse-gamma (unknown mean and variance)

Likelihood: $x_i\sim N(\mu,\sigma^2)$, both unknown. Conjugate prior: $\sigma^2\sim \mathrm{InvGamma}(a_0,b_0)$ and $\mu\mid\sigma^2 \sim N(m_0, \sigma^2/\kappa_0)$ (normal-inverse-gamma, NIG). Posterior:

$$
\sigma^2 \mid x \sim \mathrm{InvGamma}(a_n, b_n), \quad
\mu \mid \sigma^2, x \sim N(m_n, \sigma^2/\kappa_n),
$$

with $\kappa_n = \kappa_0 + n$, $a_n = a_0 + n/2$, $b_n = b_0 + \frac12\sum(x_i-\bar x)^2 + \frac{\kappa_0 n}{2\kappa_n}(\bar x - m_0)^2$, and $m_n = (\kappa_0 m_0 + n\bar x)/\kappa_n$. This is the workhorse conjugate model for normal data with unknown variance — e.g., estimating a strategy's mean return and volatility simultaneously.

**Interpretation of hyperparameters:** $\kappa_0$ acts as a prior sample size; $a_0, b_0$ encode prior beliefs about variance ($b_0/(a_0-1)$ is the prior mean of $\sigma^2$ for $a_0>1$).

### 3.2.3 Beta–binomial

For $x_i \in \{0,1\}$ with $P(x_i=1)=\theta$: prior $\theta\sim\mathrm{Beta}(\alpha_0,\beta_0)$ yields posterior $\theta\mid x \sim \mathrm{Beta}(\alpha_0 + s, \beta_0 + n - s)$ where $s=\sum x_i$. The posterior mean is $(\alpha_0+s)/(\alpha_0+\beta_0+n)$ — a shrinkage estimator pulling the raw frequency $s/n$ toward the prior mean $\alpha_0/(\alpha_0+\beta_0)$. Used for estimating default probabilities, hit rates, and binary event frequencies.

### 3.2.4 Gamma–Poisson and Dirichlet–multinomial

For counts $x_i\sim\mathrm{Poisson}(\lambda)$: prior $\lambda\sim\mathrm{Gamma}(a_0,b_0)$ (shape–rate) gives $\lambda\mid x\sim\mathrm{Gamma}(a_0+s, b_0+n)$. For categorical data with probabilities $\theta=(\theta_1,\dots,\theta_K)$: Dirichlet prior $\theta\sim\mathrm{Dirichlet}(\alpha_1,\dots,\alpha_K)$ gives posterior $\mathrm{Dirichlet}(\alpha_1+n_1,\dots,\alpha_K+n_K)$ where $n_k$ is the count in category $k$. The Dirichlet–multinomial is the basis of Bayesian nonparametrics (Dirichlet processes, file 04).

### 3.2.5 Normal–inverse-Wishart (multivariate)

For $x_i \sim N_p(\mu, \Sigma)$: prior $\Sigma \sim \mathrm{IW}(\Psi_0, \nu_0)$, $\mu\mid\Sigma\sim N_p(m_0, \Sigma/\kappa_0)$ yields the multivariate normal-inverse-Wishart posterior — the conjugate prior for multivariate normal mean and covariance, foundational in Bayesian portfolio theory (e.g., Bayesian Black–Litterman analysis).

## 3.3 Non-conjugate priors and computational consequences

When no conjugate prior exists — e.g., a Student-$t$ prior on regression coefficients, a hierarchical prior on volatilities, or a prior on a neural-network weight — the posterior has no closed form and requires numerical integration or sampling. Three routes:

1. **Grid/quadrature:** feasible in low dimensions ($\dim\theta \lesssim 4$); compute $\pi(\theta\mid x)$ on a grid and normalize. Fails in moderate/high dimensions (curse of dimensionality).
2. **Laplace approximation:** approximate the posterior by a Gaussian centered at the posterior mode with covariance from the observed Fisher information: $\pi(\theta\mid x) \approx N(\hat\theta_{\text{MAP}}, H^{-1})$ where $H = -\nabla^2 \log\pi(\theta\mid x)$. Fast and often adequate for large $n$; poor for skewed/multimodal posteriors.
3. **MCMC / variational inference:** the general solutions — files 05–07.

## 3.4 Prior elicitation and objective Bayes

Choosing a prior is both philosophical and practical. Approaches:

- **Subjective elicitation:** quantiles of the prior asked of domain experts. For a strategy Sharpe, ask "what Sharpe would you be 90% confident is below the true value?" and fit a prior to those quantiles.
- **Weakly informative priors:** broad distributions that regularize without dominating — e.g., $\mu\sim N(0, 10^2)$ for returns, $\sigma\sim\mathrm{HalfNormal}(0,1)$ for volatilities. Gelman et al. (2008) recommend weakly informative priors over flat priors for scale parameters (flat priors on scales are improper and can produce pathological posteriors).
- **Objective/reference priors:** priors derived from the likelihood alone — Jeffreys prior $\pi(\theta)\propto\sqrt{|I(\theta)|}$ (invariant under reparameterization for scalar parameters), reference priors (Bernardo, Berger), matching priors. The Jeffreys prior for a normal mean with unknown variance recovers the standard noninformative analysis.
- **Empirical Bayes:** estimate hyperparameters from the data itself (e.g., estimate the prior mean/variance of alphas across many strategies, then use it as prior for each) — see file 04 on hierarchical models.

### 3.4.1 Regularization as prior

The correspondence between priors and penalties is exact in the Gaussian case: MAP estimation with prior $\beta\sim N(0,\tau^2 I)$ is ridge regression with $\lambda = \sigma^2/\tau^2$; prior $\beta\sim\mathrm{Laplace}(0,b)$ is the LASSO with $\lambda = \sigma^2/b$. In finance, shrinkage priors on factor loadings or expected returns embody the belief that most anomalies have small true effects — a prior concentrated near zero that the data can overwhelm only with strong evidence.

## 3.5 Posterior predictive inference

The Bayesian predictive distribution for a new observation $x^*$ is

$$
p(x^*\mid x) = \int p(x^*\mid\theta)\,\pi(\theta\mid x)\,d\theta,
$$

which automatically integrates over parameter uncertainty — unlike the plug-in predictive $p(x^*\mid\hat\theta)$, it widens intervals to reflect estimation uncertainty. For a normal model with NIG posterior, $x^*\mid x$ follows a Student-$t$ distribution with $2a_n$ degrees of freedom, location $m_n$, and scale $b_n(1+1/\kappa_n)/a_n$ — wider than the plug-in normal predictive by a factor reflecting posterior uncertainty in $\sigma^2$. In risk management, posterior predictive distributions of portfolio losses are the correct basis for Bayesian Value-at-Risk and expected shortfall.

## 3.6 Bayesian hypothesis testing and Bayes factors

Bayesian hypothesis testing compares models via the **Bayes factor**

$$
B_{10} = \frac{m_1(x)}{m_0(x)} = \frac{\int L(\theta;x)\pi_1(\theta)d\theta}{\int L(\theta;x)\pi_0(\theta)d\theta},
$$

the ratio of marginal likelihoods — a measure of evidence that automatically penalizes model complexity (the "Occam's razor" effect: priors spread over larger parameter spaces yield smaller marginal likelihoods unless the data strongly support them). Posterior model probabilities follow via $P(M_k\mid x) \propto m_k(x)\pi(M_k)$. Bayes factors avoid the p-value pathologies (dependence on stopping rules, misinterpretation) but require priors over both models; in finance, Bayes factors are used for comparing stochastic volatility specifications, regime-switching models, and forecasting models where marginal likelihoods can be estimated by bridge sampling or thermodynamic integration.

## 3.7 Worked example: Bayesian estimation of a strategy's Sharpe ratio

Suppose monthly strategy returns $r_t$ are iid $N(\mu,\sigma^2)$ and we want the posterior of the Sharpe ratio $SR = \mu/\sigma$ (annualized: $\sqrt{12}\,\mu/\sigma$). Model: NIG prior on $(\mu,\sigma^2)$; after $n=60$ months with $\bar r = 0.008$, $s^2 = 0.04$, and weakly informative prior ($\kappa_0=1$, $m_0=0$, $a_0=3$, $b_0=0.06$), the posterior gives $(\mu,\sigma^2)$. Since $SR$ is a nonlinear function of $(\mu,\sigma^2)$, draw samples from the posterior and compute the induced posterior of $SR$ — Monte Carlo integration over a 2-dimensional posterior, trivial computationally. The result: a full posterior distribution for Sharpe, from which one can compute $P(SR>0\mid x)$ or credible intervals — directly answering "what is the probability this strategy has positive Sharpe?" in a way no frequentist test provides.

## 3.8 Limitations and criticisms

- **Prior sensitivity:** conclusions can depend on prior choice in small samples; sensitivity analysis is mandatory.
- **Computational cost:** general Bayesian inference requires MCMC/VI (files 05–07); historical obstacle now largely removed by probabilistic programming (Stan, PyMC, NumPyro).
- **Model specification:** Bayes' theorem conditions on the model; misspecified likelihoods yield confidently wrong posteriors (same as likelihood-based methods).
- **Subjectivity concerns:** priors encode judgment; in regulated settings, prior elicitation must be documented and justified.

## 3.9 Summary

Bayesian inference provides a coherent framework for updating beliefs with data, with conjugate priors yielding analytical posteriors for the core exponential-family models (normal, beta-binomial, gamma-Poisson, Dirichlet-multinomial, NIG, NIW). Non-conjugate and hierarchical models require computational methods (MCMC, VI). The posterior predictive distribution and Bayes factors extend the framework to prediction and model comparison. In finance, Bayesian methods are essential for small-sample problems, sequential updating, and decisions under parameter uncertainty.

### Canonical references

- Berger, J. O. (1985). *Statistical Decision Theory and Bayesian Analysis*, 2nd ed. Springer.
- Bernardo, J. M. & Smith, A. F. M. (1994). *Bayesian Theory*. Wiley.
- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., & Rubin, D. B. (2013). *Bayesian Data Analysis*, 3rd ed. CRC Press.
- Gelman, A. et al. (2008). "A Weakly Informative Default Prior Distribution for Logistic and Other Regression Models." *Ann. Appl. Statist.* 2, 1360–1383.
- Jeffreys, H. (1946). "An Invariant Form for the Prior Probability in Estimation Problems." *Proc. R. Soc. Lond. A* 186, 453–461.
- Robert, C. P. (2007). *The Bayesian Choice*, 2nd ed. Springer.
- Kass, R. E. & Raftery, A. E. (1995). "Bayes Factors." *J. Am. Statist. Assoc.* 90, 773–795.
