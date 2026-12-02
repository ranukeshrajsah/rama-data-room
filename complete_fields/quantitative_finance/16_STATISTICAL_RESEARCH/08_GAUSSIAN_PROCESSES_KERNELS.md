---
title: "08 — Gaussian Processes and Kernel Methods"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/08_GAUSSIAN_PROCESSES_KERNELS.md
document_type: document
last_reviewed: 2026-11-30
---
# 08 — Gaussian Processes and Kernel Methods

## 8.1 From parametric to nonparametric regression

Classical regression assumes $y = f(x) + \epsilon$ with $f$ in a parametric family (linear, polynomial). **Gaussian processes (GPs)** place a distribution over functions: any finite collection of function values $(f(x_1),\dots,f(x_n))$ is jointly Gaussian,

$$
f(\mathbf{x}) \sim \mathcal{GP}\bigl(m(\mathbf{x}),\, k(\mathbf{x},\mathbf{x}')\bigr),
$$

with mean function $m$ and covariance (kernel) function $k$. The GP is a distribution over functions, not parameters — infinitely flexible yet with controlled complexity through the kernel.

### 8.1.1 The GP regression model

Observations: $y_i = f(x_i) + \epsilon_i$, $\epsilon_i\sim N(0,\sigma_n^2)$. Prior: $f\sim\mathcal{GP}(0, k)$. The joint distribution of observations and latent function values is Gaussian, yielding the **posterior predictive** at test points $x_*$:

$$
\begin{aligned}
f_* \mid x_*, X, y &\sim N(\mu_*, \Sigma_*),\\
\mu_* &= k_*' (K + \sigma_n^2 I)^{-1} y,\\
\Sigma_* &= k_{**} - k_*' (K + \sigma_n^2 I)^{-1} k_*,
\end{aligned}
$$

where $K_{ij} = k(x_i,x_j)$ is the $n\times n$ training covariance matrix, $k_* = [k(x_*,x_i)]_i$, and $k_{**} = k(x_*,x_*)$. The predictive mean is a **kernel-weighted average** of observations — nearby points (large $k(x_*,x_i)$) contribute more; the predictive variance grows away from data, quantifying uncertainty.

## 8.2 Kernel functions

The kernel $k(x,x')$ encodes assumptions about function smoothness and is the GP's core modeling choice. Common kernels:

| Kernel | Formula | Properties |
|---|---|---|
| Squared exponential (RBF) | $k(x,x') = \sigma_f^2\exp(-\|x-x'\|^2/2\ell^2)$ | Infinitely differentiable; very smooth functions; can over-smooth |
| Matérn-$\nu$ | $k(r) = \sigma_f^2\frac{2^{1-\nu}}{\Gamma(\nu)}(\sqrt{2\nu}r/\ell)^\nu K_\nu(\sqrt{2\nu}r/\ell)$ | $\nu=1/2$ exponential (rough), $\nu=3/2$, $\nu=5/2$ increasingly smooth; $K_\nu$ modified Bessel |
| Rational quadratic | $k(r) = \sigma_f^2(1+r^2/2\alpha\ell^2)^{-\alpha}$ | Scale mixture of RBF; heavier tails, multi-scale |
| Periodic | $k(x,x') = \sigma_f^2\exp(-2\sin^2(\pi|x-x'|/p)/\ell^2)$ | Repeating patterns |
| Linear/polynomial | $k(x,x') = \sigma_f^2 x'x + c$ | Recovers Bayesian linear regression |

Here $\sigma_f^2$ is signal variance, $\ell$ lengthscale (how far influence extends), and $r=\|x-x'\|$. **Hyperparameters are learned by maximizing the marginal likelihood** $\log p(y\mid X) = -\frac12 y'(K+\sigma_n^2I)^{-1}y - \frac12\log|K+\sigma_n^2I| - \frac{n}{2}\log 2\pi$ — the first term rewards fit, the second penalizes complexity (automatic Occam's razor).

### 8.2.1 Kernel choice in finance

- **Squared exponential** for smooth latent factors (term structure, implied volatility surfaces).
- **Matérn-3/2 or 5/2** for less smooth processes (realized volatility paths, order-flow intensity).
- **Periodic** for intraday seasonality (U-shape volume patterns).
- **Sum/product kernels** compose structure: $k = k_{\text{trend}} + k_{\text{seasonal}} + k_{\text{noise}}$ decomposes a signal into interpretable components (e.g., trend + periodic intraday + residual).

## 8.3 Computational aspects

Exact GP inference requires $O(n^3)$ Cholesky factorization and $O(n^2)$ memory — feasible to $n\approx 10^4$–$10^5$ depending on hardware. For larger data:

- **Sparse/inducing-point methods:** approximate the GP with $m\ll n$ inducing points (FITC, VFE, SVGP) — $O(nm^2)$ cost; the standard for large-scale GP regression.
- **State-space / Kalman form:** for 1-D temporal data with Matérn kernels, the GP is a linear SDE — inference is $O(n)$ via Kalman filtering (e.g., stochastic volatility as GP).
- **Local GP / partitioned models:** fit independent GPs on subsets and combine.
- **GPU acceleration:** Cholesky and matrix-vector products parallelize well; GPyTorch implements batched GP inference on GPUs.

### 8.3.1 Numerical stability

The covariance matrix $K + \sigma_n^2 I$ can be ill-conditioned when points are close (kernel entries near 1) or noise is small. Remedies: add jitter ($10^{-6}$–$10^{-8}$ to diagonal), use pivoted Cholesky, or exploit kernel structure. The log-determinant via Cholesky avoids overflow.

## 8.4 GP classification and non-Gaussian likelihoods

GP regression assumes Gaussian observations. For classification (binary outcomes — default/no-default, up/down) or count data, the likelihood is non-Gaussian and the posterior is intractable. Approaches:

- **Laplace approximation:** Gaussian approximation at the posterior mode (Rasmussen & Williams 2006, §3.4).
- **Expectation propagation (EP):** moment-matching site approximations — historically the best for GP classification.
- **Variational inference:** sparse variational GP with non-conjugate likelihood (Hensman et al. 2015).
- **MCMC:** slice sampling or elliptical slice sampling (Murray et al. 2010) for exact inference on moderate $n$.

### 8.4.1 Elliptical slice sampling

For GP latent functions with Gaussian priors and any likelihood depending on $f$ only through $y|f$, **elliptical slice sampling** is a gradient-free MCMC that exploits the Gaussian prior: proposals are elliptical contours of the prior, requiring only likelihood evaluations — efficient for non-Gaussian likelihoods.

## 8.5 Connections to kernel methods in machine learning

The GP predictive mean $k_*'(K+\sigma_n^2 I)^{-1}y$ is identical to **kernel ridge regression (KRR)**:

$$
\hat f(x_*) = k(x_*, X)\bigl(K + \lambda I\bigr)^{-1}y, \qquad \lambda = \sigma_n^2.

$$

GPs add a principled Bayesian layer: the kernel is learned from data, the predictive variance quantifies uncertainty, and the framework extends to latent-variable and multi-output models. The kernel trick — computing $k(x,x')$ without explicit features — underlies support vector machines, kernel PCA, and Gaussian process classification (see 15_MACHINE_LEARNING_FINANCE).

### 8.5.1 Kernel ridge regression as penalized likelihood

KRR minimizes $\sum_i (y_i - f(x_i))^2 + \lambda\|f\|_\mathcal{H}^2$ over the reproducing kernel Hilbert space $\mathcal{H}$ — the representer theorem guarantees the solution lies in the span of kernel evaluations. The Bayesian interpretation: $\lambda = \sigma_n^2/\sigma_f^2$ trades off fit against function complexity.

## 8.6 Multi-output and structured GPs

- **Multi-output GP:** model $p$ correlated outputs (e.g., yields at multiple maturities) with a matrix-valued kernel $K_{ij}(x,x') = B_{ij} k(x,x')$ where $B$ is a $p\times p$ coregionalization matrix — the linear model of coregionalization (LMC).
- **Additive GP:** $f(x) = \sum_m f_m(x_m)$ with independent GPs per input — automatic relevance determination (ARD) via per-dimension lengthscales performs variable selection.
- **GP state-space:** temporal GPs as SDEs connect to Kalman filtering and stochastic volatility models.
- **Deep/kernel composition:** deep GPs stack GPs hierarchically; spectral mixture kernels parameterize flexible covariance in frequency domain.

## 8.7 Applications in quantitative finance

- **Yield curve modeling:** GP priors on the term structure enforce smoothness while adapting to data; used for interpolation of sparse bond quotes and uncertainty quantification in curve construction.
- **Implied volatility surface:** GP regression on sparse option quotes with arbitrage constraints (via mean function or constrained kernels).
- **Pairs trading / statistical arbitrage:** GP models of the spread between cointegrated assets — the posterior predictive gives probabilistic entry/exit signals.
- **Execution/TWAP:** GP regression of short-term price impact or order-book imbalance.
- **Bayesian optimization:** GP surrogate models for hyperparameter tuning, strategy search, and experimental design — the acquisition function (expected improvement, UCB) balances exploration/exploitation. Critical for quant research where each backtest is expensive.
- **Surrogate modeling:** replace expensive simulation pricers (e.g., XVA Monte Carlo) with GP emulators for fast approximate pricing.

## 8.8 GP limitations

- **$O(n^3)$ scaling** limits exact inference; sparse approximations introduce additional bias.
- **Stationarity assumption:** standard kernels are stationary (depend only on distance); financial time series are often nonstationary — need input warping, nonstationary kernels, or input transformations (e.g., log-time for term structure).
- **Kernel misspecification:** a poorly chosen kernel can produce overconfident or underconfident uncertainty; model checking via posterior predictive checks is essential.
- **Curse of dimensionality:** kernel methods degrade in high-dimensional input spaces; ARD helps but doesn't eliminate it.

## 8.9 Summary

Gaussian processes provide a principled nonparametric Bayesian framework for regression over functions, with the kernel encoding smoothness assumptions and the marginal likelihood providing automatic model selection. The GP predictive distribution delivers calibrated uncertainty — essential for decision-making under model uncertainty. Computational scaling is addressed by sparse inducing points and state-space formulations; non-Gaussian likelihoods require Laplace, EP, VI, or elliptical slice sampling. In finance, GPs underpin yield-curve construction, volatility surface modeling, Bayesian optimization for research, and surrogate modeling for expensive simulators.

### Canonical references

- Rasmussen, C. E. & Williams, C. K. I. (2006). *Gaussian Processes for Machine Learning*. MIT Press.
- Williams, C. K. I. & Rasmussen, C. E. (1996). "Gaussian Processes for Regression." *Advances in NIPS* 8.
- Rasmussen, C. E. & Nickisch, H. (2010). "Gaussian Processes for Machine Learning: Open Source Implementations." *NIPS Workshop*.
- Hensman, J., Fusi, N., & Lawrence, N. D. (2013). "Gaussian Processes for Big Data." *UAI* 2013.
- Hensman, J., Matthews, A., Filippone, M., & Ghahramani, Z. (2015). "MCMC for Variationally Sparse Gaussian Processes." *NeurIPS* 2015.
- Murray, I., Adams, R. P., & MacKay, D. J. C. (2010). "Elliptical Slice Sampling." *AISTATS* 2010.
- Garnett, R. (2023). *Bayesian Optimization*. Cambridge UP.
- Quiñonero-Candela, J. et al. (2005). *Dataset Shift in Machine Learning*. MIT Press (for domain adaptation).
