---
title: "17 — Uncertainty Quantification and Polynomial Chaos"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/17_UNCERTAINTY_QUANTIFICATION_POLYNOMIAL_CHAOS.md
document_type: document
last_reviewed: 2026-11-30
limitations: "$O(N^3)$ for $N$ training points — use sparse GPs, FMM, or $\\mathcal{H}$-matrices for large $N$."
---
# 17 — Uncertainty Quantification and Polynomial Chaos

## 17.1 Uncertainty quantification in finance

Financial models contain uncertain parameters: volatilities, correlations, drift rates, jump intensities, and model-form uncertainty itself. **Uncertainty quantification (UQ)** propagates input uncertainty through a model to characterize output uncertainty — essential for risk management, model validation, and robust decision-making.

The UQ problem: given a model $Y = f(X)$ where $X = (X_1, \dots, X_d)$ are uncertain inputs with known distributions, characterize the distribution of $Y$ — its mean, variance, quantiles, and sensitivity to each $X_i$.

## 17.2 Monte Carlo UQ

The brute-force approach: sample $X_i \sim F_X$, evaluate $f(X_i)$, compute statistics of $Y$. Simple, general, but slow — $O(N^{-1/2})$ convergence and no sensitivity information.

**Improvements:**
- **Variance reduction:** antithetic variates, control variates, importance sampling (file 15).
- **Quasi-Monte Carlo:** Sobol sequences for faster convergence.
- **Multilevel Monte Carlo:** for models with discretization parameters.

## 17.3 Polynomial chaos expansion (PCE)

PCE represents the model output as a series in orthogonal polynomials of the input random variables:

$$
Y = f(X) \approx \sum_{\alpha} c_\alpha \Psi_\alpha(X),
$$

where $\Psi_\alpha$ are multivariate orthogonal polynomials (products of univariate orthogonal polynomials) and $c_\alpha$ are coefficients. The polynomials are orthogonal w.r.t. the input distribution:

- **Uniform $X_i \sim U[a,b]$:** Legendre polynomials.
- **Gaussian $X_i \sim N(\mu,\sigma^2)$:** Hermite polynomials.
- **Exponential:** Laguerre polynomials.
- **Beta:** Jacobi polynomials.

### 17.3.1 Properties

- **Spectral convergence:** for smooth $f$, PCE converges exponentially fast — far fewer terms than MC for the same accuracy.
- **Sobol indices:** the squared coefficients $c_\alpha^2$ give the variance contribution of each input — sensitivity analysis for free.
- **Surrogate model:** the PCE is a cheap surrogate for $f$ — enables fast uncertainty propagation, optimization under uncertainty, and real-time risk calculations.

### 17.3.2 Computation methods

- **Projection (Galerkin):** $c_\alpha = \mathbb{E}[f(X)\Psi_\alpha(X)]$ — computed by quadrature or MC. For $d$ dimensions and total degree $p$, the number of terms is $\binom{d+p}{p}$ — grows combinatorially (curse of dimensionality).
- **Regression (least squares):** sample $N$ points, fit $c_\alpha$ by least squares — more flexible, handles non-tensor-product designs.
- **Sparse PCE:** use only significant terms — compressive sensing or adaptive algorithms select the important basis functions.
- **Arbitrary polynomial chaos (aPC):** use data-driven orthogonal polynomials when the input distribution is unknown or non-standard.

## 17.4 Gaussian process regression as UQ

Gaussian process (GP) regression provides a Bayesian surrogate for $f$ with uncertainty estimates:

$$
f(x) \sim GP(m(x), k(x, x')),
$$

where $k$ is a covariance kernel (RBF, Matérn). Given training data $(X_i, Y_i)$, the GP predicts $f(x_*)$ with mean and variance — the variance quantifies uncertainty. GPs are widely used for: Bayesian optimization (file 04), surrogate modeling for expensive functions, and UQ with limited model evaluations.

**Limitations:** $O(N^3)$ for $N$ training points — use sparse GPs, FMM, or $\mathcal{H}$-matrices for large $N$.

## 17.5 Sensitivity analysis

### 17.5.1 Sobol indices

Sobol indices decompose the output variance into contributions from each input:

- **First-order index:** $S_i = \mathrm{Var}_{X_i}[\mathbb{E}(Y|X_i)] / \mathrm{Var}(Y)$ — the fraction of variance explained by $X_i$ alone.
- **Total-order index:** $S_{T_i} = 1 - \mathrm{Var}_{X_{-i}}[\mathbb{E}(Y|X_{-i})] / \mathrm{Var}(Y)$ — the fraction of variance involving $X_i$ (including interactions).

$S_i \le S_{T_i}$, and $\sum_i S_i \le 1$ (with interactions making up the difference). Sobol indices are computed via MC with specialized sampling schemes (Saltelli's method) or via PCE coefficients.

### 17.5.2 Morris screening

For high-dimensional problems ($d > 20$), Morris screening computes **elementary effects** — the change in output per unit change in input — to rank inputs by importance. Cheap ($O(d)$ model evaluations) but only qualitative.

### 17.5.3 Derivative-based sensitivity

When $f$ is differentiable, the gradient $\nabla f$ gives local sensitivity — compute via AD (file 12). For global sensitivity, integrate the squared gradient over the input distribution.

## 17.6 Worked example: option price uncertainty

Consider a European call priced under Black–Scholes with uncertain parameters $\theta = (\sigma, r, q)$ — each with a distribution (e.g., $\sigma \sim N(0.2, 0.05)$, $r \sim U[0.01, 0.09]$, $q \sim U[0, 0.03]$).

**Monte Carlo UQ:** sample $10^5$ parameter sets, price each, compute the distribution of prices — mean, std, 5th/95th percentiles. Cost: $10^5$ pricing evaluations (~seconds).

**PCE UQ:** fit a degree-3 PCE in 3 dimensions — $\binom{3+3}{3} = 20$ terms. Compute coefficients via quadrature — ~100 pricing evaluations. The PCE gives the full price distribution and Sobol indices showing that $\sigma$ contributes ~85% of the variance, $r$ ~10%, $q$ ~5%.

**Speedup:** PCE is ~1000x faster than MC for the same accuracy — enables real-time UQ for risk management.

## 17.7 UQ for model risk

Model risk — uncertainty about the model form itself — is a first-order concern. Approaches:

- **Ensemble methods:** average predictions from multiple models (Black–Scholes, Heston, local vol) — reduces model risk.
- **Bayesian model averaging:** weight models by posterior probability — see file 16.
- **Robust optimization:** optimize against worst-case model parameters — file 06.
- **PCE over model space:** represent model uncertainty as additional input dimensions.

## 17.8 References

- Xiu, D. & Karniadakis, G. E. (2002). "The Wiener–Askey polynomial chaos for stochastic differential equations." *SIAM J. Sci. Comput.* 24(2).
- Xiu, D. (2010). "Numerical methods for stochastic computations: a spectral method approach." *SIAM Rev.* 52(1).
- Blatman, G. & Sudret, B. (2011). "Adaptive sparse polynomial chaos expansion based on least angle regression." *J. Comput. Phys.* 230(6).
- Rasmussen, C. E. & Williams, C. K. I. (2006). *Gaussian Processes for Machine Learning*. MIT Press.
- Saltelli, A. et al. (2008). *Global Sensitivity Analysis: The Primer*. Wiley.
- Sobol', I. M. (2001). "Global sensitivity indices for nonlinear mathematical models and their Monte Carlo estimates." *Math. Comput. Simul.* 55(1).
- Morris, M. D. (1991). "Factorial sampling plans for preliminary computational experiments." *Technometrics* 33(2).
- Sudret, B. (2008). "Global sensitivity analysis using polynomial chaos expansions." *Reliab. Eng. Syst. Saf.* 93(7).
- Smith, R. C. (2014). *Uncertainty Quantification: Theory, Implementation, and Applications*. SIAM.
