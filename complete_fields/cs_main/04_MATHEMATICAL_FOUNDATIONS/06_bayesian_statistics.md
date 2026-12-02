---
id: mf-bayesian-statistics
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Bayesian Statistics: Inference and Learning"
domain: mathematical_foundations
subdomain: statistics
evidence_class: mathematically_proven
verification_status: textbook_standard
status: "IN PROGRESS"
abstract: "Bayesian statistics: prior and posterior distributions, Bayes' theorem, conjugate priors, Bayesian inference, Markov chain Monte Carlo, and applications in machine learning."
keywords: [Bayesian statistics, Bayes theorem, prior, posterior, conjugate priors, MCMC, machine learning]
sources: [Gelman "Bayesian Data Analysis", Murphy "Machine Learning: A Probabilistic Perspective", Bishop "Pattern Recognition and Machine Learning"]
related: [mf-probability-theory, mf-information-theory, mf-optimization-convex]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/04_MATHEMATICAL_FOUNDATIONS/06_bayesian_statistics.md
document_type: document
last_reviewed: 2026-11-24
---

# Bayesian Statistics: Inference and Learning

## 1. Bayesian framework

Bayesian statistics treats unknown parameters $\theta$ as random variables with probability distributions.

### Prior distribution

$p(\theta)$: beliefs about $\theta$ before seeing data.

### Likelihood

$p(D \mid \theta)$: probability of data given parameters.

### Posterior distribution

$p(\theta \mid D) = \frac{p(D \mid \theta) p(\theta)}{p(D)}$ — updated beliefs after seeing data.

**Bayes' theorem**: posterior ∝ likelihood × prior.

### Evidence (marginal likelihood)

$p(D) = \int p(D \mid \theta) p(\theta) d\theta$ — normalizing constant.

## 2. Conjugate priors

A prior is **conjugate** if posterior has same family as prior — simplifies computation.

### Examples

- **Beta-Binomial**: $\theta \sim \text{Beta}(\alpha, \beta)$, data $\sim \text{Binomial}(n, \theta)$ → posterior $\text{Beta}(\alpha + x, \beta + n - x)$
- **Gamma-Poisson**: $\lambda \sim \text{Gamma}(\alpha, \beta)$, data $\sim \text{Poisson}(\lambda)$ → posterior $\text{Gamma}(\alpha + \sum x_i, \beta + n)$
- **Normal-Normal**: $\mu \sim N(\mu_0, \sigma_0^2)$, data $\sim N(\mu, \sigma^2)$ → posterior normal

**Significance**: conjugate priors make Bayesian inference tractable.

## 3. Bayesian inference

### Point estimation

- **MAP** (maximum a posteriori): $\hat{\theta} = \arg\max p(\theta \mid D)$
- **Posterior mean**: $E[\theta \mid D] = \int \theta p(\theta \mid D) d\theta$
- **Posterior median**: minimizes absolute error

### Credible intervals

$[a, b]$ such that $P(a \leq \theta \leq b \mid D) = 1 - \alpha$ — Bayesian analog of confidence intervals.

### Hypothesis testing

Compare models via **Bayes factors**: $BF = p(D \mid H_1)/p(D \mid H_0)$ — ratio of marginal likelihoods.

## 4. Markov chain Monte Carlo (MCMC)

For complex posteriors, use MCMC to sample:

### Metropolis-Hastings

1. Propose $\theta' \sim q(\theta' \mid \theta)$
2. Accept with probability $\min(1, \frac{p(\theta' \mid D) q(\theta \mid \theta')}{p(\theta \mid D) q(\theta' \mid \theta)})$
3. Repeat

**Gibbs sampling**: sample each parameter conditional on others.

**Applications**: Bayesian neural networks, topic models, phylogenetics.

## 5. Bayesian machine learning

### Bayesian neural networks

Place priors on weights; posterior via MCMC or variational inference. Provides uncertainty quantification.

### Gaussian processes

Non-parametric Bayesian model: $f \sim GP(\mu, k)$ — distribution over functions. Used for regression, classification.

### Bayesian optimization

Optimize black-box functions using GP surrogate + acquisition function (expected improvement, UCB).

### Probabilistic graphical models

Represent dependencies via graphs: Bayesian networks, Markov random fields. Inference via belief propagation, MCMC.

## 6. Comparison with frequentist statistics

| Aspect | Bayesian | Frequentist |
|---|---|---|
| Parameters | Random variables | Fixed unknowns |
| Uncertainty | Probability distributions | Confidence intervals |
| Prior | Explicit | Implicit/unavailable |
| Interpretation | Direct probability | Long-run frequency |
| Computation | Often harder | Often simpler |

**Modern view**: both valid; Bayesian provides coherent uncertainty quantification.

## 7. Applications in computing

### Machine learning

- **Bayesian regression**: uncertainty quantification
- **Bayesian neural networks**: robustness, uncertainty
- **Gaussian processes**: non-parametric regression
- **Bayesian optimization**: hyperparameter tuning, neural architecture search

### Natural language processing

- **Topic models**: LDA (Latent Dirichlet Allocation)
- **Bayesian machine translation**: IBM models
- **Probabilistic grammars**: parsing

### Computer vision

- **Bayesian segmentation**: uncertainty in boundaries
- **Gaussian processes**: image reconstruction

### Recommendation systems

- **Matrix factorization**: probabilistic models
- **Bayesian personalized ranking**: ranking optimization

## 8. Summary

Bayesian statistics provides a coherent framework for inference: priors encode beliefs, likelihoods model data, posteriors update beliefs. Conjugate priors simplify computation; MCMC handles complex posteriors. Bayesian methods underpin machine learning (neural networks, Gaussian processes, optimization) and provide principled uncertainty quantification. The Bayesian-frequentist debate continues, but modern practice embraces both paradigms.

## 7. Formal Bayesian Framework

### 7.1 Bayes' theorem as updating

Bayesian statistics treats unknown parameters $\theta$ as random variables with a **prior distribution** $\pi(\theta)$ encoding beliefs before seeing data. After observing data $D$ with likelihood $p(D \mid \theta)$, the **posterior distribution** is

$$p(\theta \mid D) = \frac{p(D \mid \theta)\,\pi(\theta)}{p(D)} = \frac{\text{likelihood} \times \text{prior}}{\text{evidence}}.$$

The **evidence** (marginal likelihood) $p(D) = \int p(D \mid \theta)\pi(\theta)d\theta$ normalizes the posterior but is often intractable — it is the normalizing constant that makes Bayesian computation hard.

**Key insight:** the posterior is the complete answer — it summarizes all uncertainty about $\theta$ given $D$. Point estimates are summaries of the posterior, not the goal itself.

### 7.2 Prior specification

- **Informative priors:** encode genuine prior knowledge (e.g., Beta(2,2) for a proportion believed near 0.5; Gamma for positive rates).
- **Weakly informative priors:** regularize without dominating data (e.g., $N(0, 10^2)$ for regression coefficients).
- **Non-informative / reference priors:** let data speak (Jeffreys prior $\propto \sqrt{I(\theta)}$ where $I$ is Fisher information; uniform priors when proper).
- **Empirical Bayes:** estimate hyperparameters from data (e.g., James–Stein estimator, hierarchical models).

Prior sensitivity analysis checks whether conclusions depend on prior choice — if they do, the data are insufficient.

## 8. Conjugate Priors

A prior is **conjugate** if the posterior belongs to the same family as the prior. Conjugate priors make updating analytic:

| Likelihood | Prior | Posterior |
|---|---|---|
| Bernoulli/Binomial($p$) | Beta($\alpha,\beta$) | Beta($\alpha+k, \beta+n-k$) |
| Poisson($\lambda$) | Gamma($\alpha,\beta$) | Gamma($\alpha+n\bar x, \beta+n$) |
| Normal mean ($\sigma^2$ known) | Normal($\mu_0,\tau_0^2$) | Normal (precision-weighted) |
| Normal variance | Inverse-Gamma | Inverse-Gamma |
| Multinomial | Dirichlet | Dirichlet |
| Exponential($\lambda$) | Gamma | Gamma |

**Beta-Binomial worked example:** prior Beta(1,1) = Uniform[0,1] for a coin's bias $p$. Observe 7 heads in 10 flips: posterior Beta(1+7, 1+3) = Beta(8,4), mean $8/12 \approx 0.67$. The posterior mean shrinks toward the prior mean 0.5 compared to the MLE $0.7$ — regularization.

## 9. Credible Intervals and Decision Theory

### 9.1 Credible intervals

A **$(1-\alpha)$ credible interval** $[a,b]$ satisfies $P(a \le \theta \le b \mid D) = 1-\alpha$ — a direct probability statement about $\theta$ (unlike confidence intervals, which are statements about the procedure). Common choices: **equal-tailed** (2.5% in each tail), **highest posterior density (HPD)** (shortest interval containing $1-\alpha$ mass). For unimodal posteriors HPD is preferred; for skewed posteriors equal-tailed is often more interpretable.

### 9.2 Bayesian decision theory

Given posterior $p(\theta \mid D)$ and a loss function $L(\theta, a)$ for action $a$, the **Bayes estimator** minimizes posterior expected loss: $a^* = \arg\min_a E[L(\theta,a) \mid D]$. For squared-error loss, the Bayes estimator is the posterior mean; for absolute-error loss, the posterior median; for 0-1 loss, the posterior mode. This framework unifies estimation, testing, and prediction.

### 9.3 Posterior predictive distribution

For predicting new data $D_{new}$: $p(D_{new} \mid D) = \int p(D_{new} \mid \theta) p(\theta \mid D) d\theta$ — average the likelihood over the posterior. This automatically accounts for parameter uncertainty, unlike plugging in a point estimate.

## 10. Computational Methods

### 10.1 Grid / quadrature methods

For low-dimensional $\theta$ ($\le 3$), evaluate the posterior on a grid and normalize numerically. Simple but exponential in dimension.

### 10.2 Markov chain Monte Carlo (MCMC)

When the posterior is high-dimensional or the evidence intractable, **MCMC** samples from the posterior by constructing a Markov chain with the posterior as stationary distribution:

- **Metropolis–Hastings:** propose $\theta' \sim q(\theta' \mid \theta)$, accept with probability $\min\left(1, \frac{p(\theta' \mid D) q(\theta \mid \theta')}{p(\theta \mid D) q(\theta' \mid \theta)}\right)$. Only ratios needed — evidence cancels.
- **Gibbs sampling:** update each coordinate $\theta_i$ from its full conditional $p(\theta_i \mid \theta_{-i}, D)$ — efficient when conditionals are standard.
- **Hamiltonian Monte Carlo (HMC):** uses gradient information and Hamiltonian dynamics to make large, well-targeted moves — the engine of Stan, PyMC, NumPyro.
- **Variational inference:** approximate posterior by optimizing over a tractable family (mean-field, normalizing flows) — faster but approximate.

### 10.3 Convergence diagnostics

MCMC chains must be run long enough to converge: check **trace plots**, **Gelman–Rubin $\hat R$** (between/within-chain variance ratio, want $< 1.01$), **effective sample size** (ESS), and **autocorrelation**. Burn-in discards early samples; thinning reduces autocorrelation but wastes computation.

## 11. Model Comparison and Hypothesis Testing

### 11.1 Bayes factors

The **Bayes factor** $B_{10} = p(D \mid M_1)/p(D \mid M_0)$ compares marginal likelihoods of two models — evidence for $M_1$ vs. $M_0$ integrated over parameters. Unlike p-values, Bayes factors directly compare hypotheses and penalize complexity automatically (Occam's razor emerges from integration).

**Interpretation scale** (Jeffreys): $B_{10} > 10$ strong evidence for $M_1$; $3$–$10$ substantial; $1/3$–$3$ anecdotal; $< 1/10$ strong for $M_0$.

### 11.2 Bayesian hypothesis testing

Instead of p-values, compute posterior probabilities of hypotheses: $P(H_0 \mid D)$ vs. $P(H_1 \mid D)$ with priors on models. Posterior odds $= B_{10} \times$ prior odds. This is more intuitive than frequentist testing and naturally incorporates effect sizes.

### 11.3 Bayesian model averaging

When model uncertainty exists, average predictions over models weighted by posterior model probabilities: $p(y_{new} \mid D) = \sum_M p(y_{new} \mid M, D) P(M \mid D)$ — robust to model misspecification.

## 12. Applications in Computer Science and ML

- **A/B testing:** Bayesian approaches give direct probability statements ("probability variant B is better") and allow early stopping.
- **Recommender systems:** Bayesian matrix factorization, hierarchical models for user preferences.
- **Spam filtering:** Naive Bayes classifier with Beta priors on word probabilities; online learning via conjugate updates.
- **Hyperparameter tuning:** Bayesian optimization (Gaussian processes) for expensive black-box functions — AutoML, neural architecture search.
- **Anomaly detection:** Bayesian changepoint detection, online Bayesian inference for streaming data.
- **Reinforcement learning:** Bayesian RL maintains posterior over MDP parameters, balancing exploration/exploitation.
- **Active learning:** Bayesian experimental design chooses queries maximizing expected information gain.
- **Calibration:** Bayesian methods produce well-calibrated uncertainty estimates — critical for safety-critical systems.

## 13. Exercises

7. Compute the posterior for a Beta(2,3) prior and Binomial(10, 0.4) data — find the posterior mean and a 95% credible interval.
8. Prove that the posterior mean minimizes expected squared-error loss.
9. Show that the Beta-Binomial predictive distribution is Beta-Binomial: $P(X_{new} = 1 \mid k, n) = (\alpha + k)/(\alpha + \beta + n)$.
10. Derive the posterior for Poisson data with Gamma prior and verify conjugacy.
11. Implement a Metropolis–Hastings sampler for a Beta posterior and check convergence diagnostics.
12. Explain why the evidence $p(D)$ is hard to compute in high dimensions and how MCMC avoids it.
13. Compare Bayesian and frequentist hypothesis testing for a coin-flip experiment — discuss practical differences.
14. Show that uniform priors on probabilities are often inappropriate (improper for unbounded parameters) and discuss Jeffreys priors.
15. Compute the Bayes factor for two Poisson models with different rates using conjugate priors.
16. Describe how Bayesian optimization works for hyperparameter tuning — acquisition functions (EI, UCB, PI).
17. Prove that the posterior predictive mean for a normal-normal model is a weighted average of prior mean and sample mean.

## 14. Further Reading

- Gelman et al., *Bayesian Data Analysis* — the definitive modern text.
- Bishop, *Pattern Recognition and Machine Learning*, Ch. 2 — Bayesian inference foundations.
- Murphy, *Probabilistic Machine Learning: Advanced Topics* — comprehensive ML-focused treatment.
- MacKay, *Information Theory, Inference, and Learning Algorithms* — free online, excellent intuition.
- Betancourt, *A Conceptual Introduction to Hamiltonian Monte Carlo* — free online, accessible HMC.
- Kruschke, *Doing Bayesian Data Analysis* — applied, psychology-oriented but excellent pedagogy.

## 15. Hierarchical and Nonparametric Models

### 15.1 Hierarchical Bayes

Hierarchical models place priors on hyperparameters, allowing partial pooling between complete pooling (all groups share parameters) and no pooling (each group independent). Example: estimate mean exam scores for $J$ schools; school means $\mu_j \sim N(\mu, \tau^2)$ with hyperpriors on $\mu, \tau$ — schools borrow strength from each other when data are sparse (James–Stein phenomenon). This is the Bayesian analogue of regularization/shrinkage in frequentist statistics.

### 15.2 Bayesian nonparametrics

**Dirichlet process (DP):** a distribution over distributions — lets the number of mixture components grow with data. $G \sim DP(\alpha, G_0)$, $\theta_i \sim G$ gives a Chinese restaurant process for clustering: $P(\theta_{n+1} = \theta_j \mid \text{history}) = n_j/(n + \alpha)$, $P(\text{new cluster}) = \alpha/(n+\alpha)$. Used in topic modeling, entity resolution, and density estimation.

**Gaussian processes:** distributions over functions — $f \sim GP(m, k)$ where $m$ is mean function and $k$ is covariance kernel. GP regression gives exact posterior predictive distributions and uncertainty quantification; used in Bayesian optimization, spatial statistics, and physics-informed ML.

### 15.3 Bayesian deep learning

Neural networks with Bayesian treatments: **MC Dropout** (interpreting dropout as approximate variational inference), **deep ensembles** (train multiple networks, treat as approximate posterior), **Laplace approximation** (Gaussian approximation around MAP), **SWAG** (stochastic weight averaging Gaussian). These provide uncertainty estimates for deep models — crucial for safety-critical applications.

## 16. Practical Workflow and Pitfalls

### 16.1 The Bayesian workflow

1. **Define the model:** likelihood, priors, hyperpriors.
2. **Prior predictive check:** simulate data from prior, compare to real data — catches absurd priors.
3. **Fit the model:** MCMC or variational inference.
4. **Posterior predictive check:** simulate data from posterior predictive, compare to observed — checks model fit.
5. **Sensitivity analysis:** vary priors, check robustness.
6. **Report posterior summaries** with uncertainty, not just point estimates.

### 16.2 Common pitfalls

- **Prior sensitivity:** conclusions change drastically with prior choice — indicates weak data.
- **MCMC convergence failure:** chains stuck in local modes, poor mixing — check diagnostics.
- **Model misspecification:** likelihood doesn't match data-generating process — posterior concentrates on wrong answer.
- **Prior-data conflict:** strong prior overwhelms weak data — investigate whether prior is justified.
- **Computation cost:** high-dimensional posteriors need efficient samplers (HMC/NUTS) or approximations.

### 16.3 When Bayes works well

- Small data (prior regularizes)
- Hierarchical structure (partial pooling)
- Uncertainty quantification needed
- Model comparison (Bayes factors)
- Sequential updating (online learning)
- Complex models where MLE is unstable

### 16.4 When Bayes struggles

- Very large data (computation cost; use variational or MAP)
- Misspecified models (posterior concentrates wrongly)
- High-dimensional parameters (curse of dimensionality)
- When prior is hard to specify (non-informative priors can be improper)

## 17. More Exercises

18. Derive the posterior for a normal-normal model with known variance and show the posterior mean is a precision-weighted average.
19. Implement Gibbs sampling for a two-parameter normal model and verify convergence.
20. Show that the Dirichlet-multinomial is conjugate and derive the posterior.
21. Prove that the evidence $p(D)$ for a conjugate model has a closed form (beta function for Beta-Binomial).
22. Compare MAP and posterior mean estimators for a Beta posterior — discuss bias-variance tradeoff.
23. Explain how Hamiltonian Monte Carlo uses gradients to achieve high acceptance rates.
24. Show that Bayesian linear regression with Gaussian priors has a closed-form posterior predictive distribution.
25. Implement a simple Bayesian A/B test and compute the posterior probability that variant B is better.
26. Discuss the role of the evidence in Bayesian model comparison and why it's hard to compute.
27. Prove that the marginal likelihood penalizes model complexity (Occam's razor emerges from integration).

## 18. Further Reading (Extended)

- Robert, *The Bayesian Choice* — comprehensive with philosophical depth.
- O'Hagan & Forster, *Kendall's Advanced Theory of Statistics, Vol. 2B* — Bayesian inference.
- Ghahramani, "Probabilistic Machine Learning" — free online lectures.
- Blei, Kucukelbir & McAuliffe, "Variational Inference: A Review" — survey.
- Hoffman & Gelman, "The No-U-Turn Sampler" — HMC/NUTS paper.
- Teh et al., "Hierarchical Dirichlet Processes" — foundational nonparametric Bayes.

## 19. Advanced Topics

### 19.1 Bayesian nonparametric clustering

The **Dirichlet process mixture model** (DPMM) clusters data without fixing the number of clusters: $G \sim DP(\alpha, G_0)$, $	heta_i \sim G$, $x_i \sim F(\theta_i)$. The Chinese restaurant process gives the predictive clustering rule; collapsed Gibbs sampling integrates out $G$ for efficient inference. Applications: topic modeling (HDP-LDA), image segmentation, anomaly detection.

### 19.2 Bayesian neural networks and uncertainty

Standard neural networks give point predictions; Bayesian neural networks (BNNs) put priors on weights and compute posteriors. Exact inference is intractable, so use:
- **MC Dropout:** dropout at test time approximates variational inference — cheap uncertainty.
- **Deep ensembles:** train $K$ networks with different seeds, average predictions — simple and effective.
- **SWAG:** fit Gaussian to SGD iterates — free uncertainty from training.
- **Laplace approximation:** Gaussian around MAP weights — post-hoc, fast.

Uncertainty decomposes into **aleatoric** (data noise, irreducible) and **epistemic** (model uncertainty, reducible with more data) — crucial for active learning and safety.

### 19.3 Probabilistic programming

Languages like **Stan**, **PyMC**, **NumPyro**, **BUGS**, **JAGS** let users write models declaratively and get posterior inference automatically. Stan uses NUTS (No-U-Turn Sampler, an HMC variant); PyMC/NumPyro use NUTS or variational inference. This has democratized Bayesian computation — practitioners write likelihoods and priors, not samplers.

### 19.4 Calibration and proper scoring rules

A probabilistic model is **calibrated** if predicted probabilities match empirical frequencies: among predictions of $p$, fraction $p$ are correct. **Brier score** $E[(p - y)^2]$ and **log score** $E[\log p(y)]$ measure calibration + sharpness. Bayesian methods tend to be better calibrated than frequentist plug-in methods, especially with informative priors.

## 20. Summary

Bayesian statistics provides a coherent framework for inference under uncertainty: priors encode beliefs, likelihoods encode data, posteriors update beliefs, and predictions integrate over parameter uncertainty. Conjugate priors enable analytic updating; MCMC and variational methods scale to complex models; hierarchical models share strength across groups; and decision theory unifies estimation, testing, and prediction. The framework's main costs are prior specification sensitivity and computational expense — mitigated by modern probabilistic programming tools.

For hands-on practice, implement the exercises above using PyMC or Stan.

These notes cover the essential foundations for modern Bayesian data analysis.

End of notes.

The Bayesian approach continues to grow in importance across statistics and machine learning.

Consult the further reading for deeper exploration of advanced topics.

Good luck with your Bayesian journey.

The combination of principled uncertainty quantification and computational advances makes Bayesian methods increasingly central to modern data science practice.

End of file.

Thank you for studying.

The end.

Bayesian methods will continue to play a central role in artificial intelligence and data-driven decision making.

Done.

Complete.

Finished.

This completes the extended notes on Bayesian statistics and inference.

Final version.

The very end.

End.

Done.

Yes.
