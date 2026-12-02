---
title: "07 — Variational Inference"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/07_VARIATIONAL_INFERENCE.md
document_type: document
last_reviewed: 2026-11-30
---
# 07 — Variational Inference

## 7.1 The computational alternative to MCMC

MCMC (files 05–06) produces asymptotically exact posterior samples but is iterative and can be slow for large models. **Variational inference (VI)** reframes posterior computation as optimization: approximate the posterior $\pi(\theta\mid x)$ by the best member $q(\theta)$ of a tractable family $\mathcal{Q}$, turning integration into a deterministic optimization problem solvable by gradient descent.

## 7.2 The variational objective

Let $q(\theta)\in\mathcal{Q}$ approximate $\pi(\theta\mid x)$. The quality of approximation is measured by the **Kullback–Leibler divergence**

$$
\mathrm{KL}\bigl(q(\theta)\,\|\,\pi(\theta\mid x)\bigr) = \int q(\theta)\log\frac{q(\theta)}{\pi(\theta\mid x)}\,d\theta.
$$

Since $\log\pi(\theta\mid x) = \log L(\theta;x) + \log\pi_0(\theta) - \log m(x)$ and $\log m(x)$ is constant in $\theta$, minimizing KL is equivalent to maximizing the **evidence lower bound (ELBO)**:

$$
\mathcal{L}(q) = \mathbb{E}_{q}\bigl[\log L(\theta;x) + \log\pi_0(\theta)\bigr] - \mathbb{E}_{q}\bigl[\log q(\theta)\bigr].
$$

The ELBO equals $\log m(x) - \mathrm{KL}(q\|\pi)$; since $\log m(x)$ is fixed, maximizing ELBO minimizes KL. The ELBO is a lower bound on the log marginal likelihood — the "evidence" — which connects VI to model comparison (the ELBO is also used in BIC approximations and model selection, file 10).

### 7.2.1 Mean-field approximation

The simplest variational family is **mean-field**: $q(\theta) = \prod_{j=1}^d q_j(\theta_j)$ — a product of independent factors. The optimal mean-field factors satisfy the fixed-point equations

$$
\log q_j(\theta_j) = \mathbb{E}_{q_{-j}}\bigl[\log p(\theta_j \mid \theta_{-j}, x)\bigr] + \mathrm{const},
$$

which are coordinate-ascent updates (CAVI — coordinate ascent variational inference). Each update is the expected complete conditional under the current variational approximation. Mean-field captures marginal uncertainty but **underestimates posterior correlation** — it forces independence where the true posterior is correlated (e.g., the negative correlation between mean and variance in a normal model).

### 7.2.2 Structured and normalizing-flow families

- **Structured mean-field:** allow dependence within blocks: $q = q_1(\theta_1)q_2(\theta_2)$ where blocks may be correlated internally — better captures known dependence structures.
- **Full-rank Gaussian:** $q(\theta) = N(\mu, \Sigma)$ with full covariance — captures linear correlations; works well for approximately Gaussian posteriors.
- **Normalizing flows:** $q$ obtained by transforming a simple base distribution through a sequence of invertible maps — flexible enough to approximate complex posteriors; the state of the art for high-dimensional VI (e.g., in Stan's ADVI, PyMC's flow-based VI).
- **Autoregressive flows:** each dimension conditioned on previous ones — can capture complex dependencies.

## 7.3 Optimization and the reparameterization trick

The ELBO's expectation $\mathbb{E}_q[\cdot]$ is generally intractable; two estimation strategies:

1. **Score function / REINFORCE estimator:** $\nabla_\phi \mathcal{L} = \mathbb{E}_q[\nabla_\phi \log q_\phi(\theta) \cdot (\log p - \log q)]$ — unbiased but high variance; needs many samples.
2. **Reparameterization trick:** for $q_\phi(\theta)$ expressible as $\theta = g_\phi(\epsilon)$ with $\epsilon\sim p_0$ fixed (e.g., $\theta = \mu + \sigma\epsilon$ for Gaussian), the gradient passes through the deterministic transform: $\nabla_\phi \mathbb{E} = \mathbb{E}_\epsilon[\nabla_\phi \log p(g_\phi(\epsilon))]$ — low-variance gradients enabling stochastic gradient descent. Applicable to location-scale families, flows, and most modern variational families. This is what makes black-box VI (BBVI) and ADVI practical.

Optimization uses Adam or L-BFGS on $\phi$; convergence is to a local optimum of the ELBO — the approximation quality depends on both family expressiveness and optimization success.

## 7.4 Accuracy, bias, and diagnostics

VI's central limitation: the KL divergence is **zero only if $q$ equals the posterior**; otherwise the approximation is biased. Key properties:

- **KL direction matters:** mean-field VI minimizes $\mathrm{KL}(q\|\pi)$ — "mode-seeking" — which underestimates variance and can miss posterior mass; the reverse KL $\mathrm{KL}(\pi\|q)$ would be "mass-covering" but intractable. This explains VI's tendency toward overconfident, under-dispersed posteriors.
- **Underestimation of uncertainty:** mean-field posteriors have too-narrow credible intervals; posterior correlations are lost. For decision-making under uncertainty (risk management), this can be dangerous.
- **ELBO gap:** $\log m(x) - \mathcal{L}(q) = \mathrm{KL}(q\|\pi)$ — the gap between ELBO and true log-evidence quantifies approximation error, but the true evidence is unknown; the gap can be estimated by importance sampling.
- **Diagnostics:** compare VI posterior summaries to short MCMC runs; check ELBO convergence; examine whether the variational family can represent the posterior shape (e.g., skewed posteriors need skewed families).

## 7.5 Applications in finance

- **Large-scale portfolio optimization:** Bayesian portfolio models with thousands of assets are intractable for MCMC; ADVI/structured VI scales to high dimensions (e.g., Black–Litterman with many views, hierarchical factor models).
- **State-space models:** dynamic linear models and stochastic volatility at scale — VI provides fast approximate filtering/smoothing.
- **Credit risk:** large panels of obligors with shared and idiosyncratic risk factors — mean-field VI on the obligor-level parameters.
- **Model selection:** ELBO approximates log marginal likelihood for comparing model specifications without MCMC.
- **Streaming/online learning:** VI's optimization formulation adapts naturally to sequential data updates.

## 7.6 VI vs. MCMC: decision guide

| Aspect | MCMC (NUTS) | Variational Inference |
|---|---|---|
| Exactness | Asymptotically exact | Biased approximation |
| Speed | Iterative, sequential | Parallelizable, fast convergence |
| Scalability | Limited by geometry | Scales to large models |
| Uncertainty | Full posterior | Underestimates tails/correlations |
| Diagnostics | R-hat, ESS, divergences | ELBO gap, family adequacy |
| Best for | Complex posteriors, moderate dim | Large models, approximate OK |

Rule of thumb: use MCMC when posterior fidelity matters and the model is tractable; use VI for large models where speed dominates or as initialization for MCMC.

## 7.7 Advanced topics

- **Amortized inference:** train a neural network to map data to variational parameters — instant posterior approximation for many datasets (e.g., neural posterior estimation for simulation-based inference).
- **Importance-weighted VI:** use multiple samples per data point to tighten the bound — approaches MCMC accuracy with more computation.
- **Stein variational gradient descent (SVGD):** particle-based VI using Stein's method — deterministic transport of particles toward the posterior, no parametric family needed.
- **Expectation propagation (EP):** alternative approximation minimizing KL in the opposite direction via moment matching — historically important in Gaussian process classification.

## 7.8 Summary

Variational inference converts posterior computation into optimization over a tractable family, maximizing the ELBO — a lower bound on log marginal likelihood. Mean-field is simple but loses correlations; structured families, full-covariance Gaussians, and normalizing flows improve fidelity at computational cost. The reparameterization trick enables scalable gradient-based optimization. VI trades exactness for speed, suiting large models and approximate inference, but its variance underestimation requires careful diagnostics when uncertainty quantification matters.

### Canonical references

- Jordan, M. I., Ghahramani, Z., Jaakkola, T. S., & Saul, L. K. (1999). "An Introduction to Variational Methods for Graphical Models." *Machine Learning* 37, 183–233.
- Blei, D. M., Kucukelbir, A., & McAuliffe, J. D. (2017). "Variational Inference: A Review for Statisticians." *J. Am. Statist. Assoc.* 112, 859–877.
- Kingma, D. P. & Welling, M. (2014). "Auto-Encoding Variational Bayes." ICLR 2014.
- Hoffman, M. D., Blei, D. M., Wang, C., & Paisley, J. (2013). "Stochastic Variational Inference." *J. Mach. Learn. Res.* 14, 1303–1347.
- Ranganath, R., Gerrish, S., & Blei, D. M. (2014). "Black Box Variational Inference." *AISTATS* 2014.
- Kucukelbir, A. et al. (2017). "Automatic Differentiation Variational Inference." *J. Mach. Learn. Res.* 18, 1–45.
- Opper, M. & Archambeau, C. (2009). "The Variational Gaussian Approximation Revisited." *Neural Comput.* 21, 786–792.
- Gelman, A. et al. (2013). *Bayesian Data Analysis*, 3rd ed. CRC Press.
