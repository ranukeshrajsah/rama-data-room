---
title: "08 — Numerical Integration and Quadrature"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/08_NUMERICAL_INTEGRATION_QUADRATURE.md
document_type: document
last_reviewed: 2026-11-30
---
# 08 — Numerical Integration and Quadrature

## 8.1 Problem formulation

Numerical integration (quadrature) approximates

$$
I = \int_a^b f(x)\,dx
$$

by a weighted sum $\sum_i w_i f(x_i)$. In quantitative finance, quadrature appears in: option pricing (Black–Scholes integrals, Fourier inversion integrals), risk-neutral density extraction, expected-value calculations under models, yield-curve bootstrapping, and statistical moments. The methods divide into: (i) **Newton–Cotes** rules on equispaced grids (trapezoidal, Simpson); (ii) **Gaussian quadrature** (optimal nodes for polynomial exactness); (iii) **adaptive quadrature** (error-controlled refinement); (iv) **Monte Carlo and quasi-Monte Carlo** for high-dimensional or intractable integrals.

## 8.2 Newton–Cotes formulas

### 8.2.1 Trapezoidal rule

$$
\int_a^b f(x)dx \approx \frac{h}{2}\left[f(a) + 2\sum_{i=1}^{n-1} f(a+ih) + f(b)\right], \quad h = \frac{b-a}{n}.
$$

Error: $-\frac{(b-a)h^2}{12}f''(\xi)$ — **second-order** ($O(h^2)$). Remarkably, the trapezoidal rule has a hidden virtue: for periodic integrands, the **Euler–Maclaurin formula** shows the error expansion contains only *even* powers of $h$, giving spectral accuracy for smooth periodic functions — the basis of trapezoidal-rule FFT methods.

### 8.2.2 Simpson's rule

Composite Simpson (requires even $n$):

$$
\int_a^b f \approx \frac{h}{3}\left[f(a) + 4\sum_{i\text{ odd}} f(x_i) + 2\sum_{i\text{ even}, i\ne 0,n} f(x_i) + f(b)\right].
$$

Error: $-\frac{(b-a)h^4}{180}f^{(4)}(\xi)$ — **fourth-order**. Simpson's 1/3 rule is exact for cubics; Simpson's 3/8 rule handles the last interval when $n$ is odd.

### 8.2.3 Boole's and higher-order Newton–Cotes

Higher-order Newton–Cotes formulas (Boole's rule, 5-point) achieve $O(h^6)$ but suffer from Runge-type instability: weights become large and alternating, amplifying roundoff. For $n > 8$ or so, composite low-order rules are more stable than high-order Newton–Cotes. **Romberg integration** (below) sidesteps this by Richardson-extrapolating the trapezoidal rule.

## 8.3 Gaussian quadrature

### 8.3.1 Principle

An $n$-point Gaussian quadrature chooses nodes $x_i$ and weights $w_i$ to integrate polynomials of degree $\le 2n-1$ exactly — twice the degree possible with $n$ arbitrary nodes. The nodes are the roots of the degree-$n$ orthogonal polynomial for the weight function $w(x)$:

$$
\int_a^b f(x)w(x)dx \approx \sum_{i=1}^n w_i f(x_i).
$$

For $w(x) = 1$ on $[-1,1]$, nodes are Legendre polynomial roots; on $[0,\infty)$ with $w(x) = e^{-x}$, Laguerre; on $(-\infty,\infty)$ with $w(x) = e^{-x^2}$, Hermite; on $[0,1]$ with $w(x) = x^\alpha(1-x)^\beta$, Jacobi. Gauss–Legendre is the default for smooth bounded integrands.

### 8.3.2 Properties

- **Exactness:** degree $2n-1$ — e.g., 5-point Gauss–Legendre integrates degree-9 polynomials exactly.
- **Error:** $E_n = \frac{f^{(2n)}(\xi)}{(2n)!}\int_a^b \prod_i (x-x_i)^2 w(x)dx$ — spectral convergence for analytic integrands.
- **Efficiency:** for smooth functions, Gaussian quadrature converges exponentially fast — far superior to Newton–Cotes for the same number of evaluations.

### 8.3.3 Gauss–Hermite for expectations

For $\mathbb{E}[g(Z)]$ with $Z \sim N(0,1)$:

$$
\mathbb{E}[g(Z)] = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty} g(z) e^{-z^2/2} dz = \frac{1}{\sqrt\pi}\int_{-\infty}^{\infty} g(\sqrt{2}x) e^{-x^2} dx \approx \frac{1}{\sqrt\pi}\sum_{i=1}^n w_i g(\sqrt{2} x_i),
$$

where $(x_i, w_i)$ are Gauss–Hermite nodes/weights. This gives a deterministic alternative to Monte Carlo for low-dimensional Gaussian expectations — used in stochastic volatility models, option pricing under Gaussian factors, and Bayesian quadrature.

### 8.3.4 Gauss–Laguerre and generalized Gauss–Hermite

For expectations over exponential or gamma distributions, Gauss–Laguerre quadrature applies. **Generalized Gauss–Hermite** handles $N(\mu, \sigma^2)$ directly. For non-Gaussian distributions, transform to a standard weight function or use **Gauss–Christoffel** quadrature with custom orthogonal polynomials.

### 8.3.5 Sparse grids and Smolyak quadrature

For $d$-dimensional integrals, tensor-product Gauss rules cost $n^d$ points — infeasible for $d > 5$. **Sparse grids** (Smolyak 1963) combine lower-dimensional rules to achieve accuracy $O(n (\log n)^{d-1})$ — the standard for moderate-dimensional integrals in finance (basket options, high-dimensional expectations under factor models).

## 8.4 Adaptive quadrature

When the integrand's smoothness varies (singularities, sharp peaks, oscillations), **adaptive quadrature** concentrates evaluations where needed. The algorithm:

1. Compute integral estimate $I_{[a,b]}$ over interval $[a,b]$.
2. Bisect into $[a,c]$, $[c,b]$; compute estimates $I_L$, $I_R$.
3. If $|I_L + I_R - I_{[a,b]}| > \text{tol}$, recurse on both halves; else accept.

**Local error estimate:** $|I_L + I_R - I_{[a,b]}|$ is a reliable error indicator for Simpson's rule (the difference between $n$ and $2n$ panels estimates the error). `scipy.integrate.quad` implements QUADPACK's QAGS (adaptive Gauss–Kronrod) — the industry standard for 1D integrals, with Gauss–Kronrod pairs giving embedded error estimates.

**Key applications in finance:**
- Fourier inversion integrals for option pricing (Heston, Bates, VG models) — integrands oscillate and decay slowly; adaptive quadrature with careful truncation of the infinite domain is essential.
- Implied density extraction from option prices (Breeden–Litzenberger second derivative).
- Expected shortfall and tail integrals.

## 8.5 Romberg integration

Romberg extrapolates the trapezoidal rule to high order. Since the trapezoidal error expansion for smooth functions contains only even powers of $h$:

$$
T(h) = I + c_2 h^2 + c_4 h^4 + c_6 h^6 + \cdots,
$$

Richardson extrapolation eliminates successive terms:

$$
R_{k,0} = T(h/2^k), \qquad R_{k,j} = R_{k,j-1} + \frac{R_{k,j-1} - R_{k-1,j-1}}{4^j - 1}.
$$

The diagonal entries $R_{k,k}$ achieve $O(h^{2k})$ accuracy — comparable to high-order Gaussian quadrature but using only equally-spaced evaluations (FFT-friendly for periodic integrands). Romberg is efficient when function evaluations are expensive and the integrand is smooth; it can be unstable for non-smooth integrands.

## 8.6 Monte Carlo integration

For high-dimensional integrals ($d > 10$) or integrands without exploitable smoothness, **Monte Carlo** is the only feasible method:

$$
I = \int_{[0,1]^d} f(x)dx \approx \frac{1}{N}\sum_{i=1}^N f(U_i), \quad U_i \sim \text{Uniform}[0,1]^d.
$$

**Error:** $O(N^{-1/2})$ regardless of dimension — the curse of dimensionality is *beaten* but convergence is slow. For $d = 1$, MC is strictly worse than quadrature; for $d \ge 10$, MC dominates.

**Variance reduction** is essential (detailed in file 07):
- **Antithetic variates:** pair $U$ and $1-U$ — halves variance for monotone functions.
- **Control variates:** subtract a known-expectation function correlated with $f$.
- **Stratified sampling:** partition $[0,1]^d$ into strata, sample each.
- **Importance sampling:** sample from a density $g$ concentrated where $f$ is large: $I = \int f(x)dx = \int \frac{f(x)}{g(x)}g(x)dx \approx \frac{1}{N}\sum \frac{f(X_i)}{g(X_i)}$.
- **Quasi-Monte Carlo (QMC):** replace random points with low-discrepancy sequences (Sobol, Halton, lattice) — see file 15.

## 8.7 Tanh-sinh and double-exponential quadrature

**Tanh-sinh quadrature** (also called double-exponential) transforms the integral to $(-\infty, \infty)$ via $x = \tanh(\pi/2 \sinh t)$, where the integrand decays double-exponentially — achieving near-machine precision with few evaluations for smooth integrands with endpoint singularities. Excellent for integrals with algebraic singularities at endpoints (common in option pricing near expiry).

## 8.8 Worked examples

### 8.8.1 Black–Scholes call price

$C = S_0 \Phi(d_1) - K e^{-rT} \Phi(d_2)$ — no quadrature needed (closed form). But for models without closed form (Heston, local vol), the price is an integral:

$$
C = \frac{e^{-rT}}{\pi}\int_0^\infty \mathrm{Re}\left[e^{-iuk}\frac{\phi(u - i/2)}{u^2 + 1/4}\right]du,
$$

where $\phi$ is the characteristic function and $k = \log(K/S_0)$. This oscillatory integral on $[0,\infty)$ is evaluated by adaptive quadrature (truncating at $u_{max}$ where the integrand is negligible) or by FFT (Carr–Madan method, file 16). For Heston, $\phi$ is known analytically; the integral typically requires $u_{max} \sim 100$–$200$ and adaptive refinement near $u = 0$.

### 8.8.2 Expected shortfall integral

$\mathrm{ES}_\alpha = \frac{1}{1-\alpha}\int_\alpha^1 \mathrm{VaR}_u du$ — for a portfolio loss distribution, this is a 1D integral over quantiles. If the loss distribution is available analytically (Gaussian, Student-t), Gauss–Legendre on $[\alpha, 1]$ with 32–64 points gives machine precision. For empirical distributions, use the Rockafellar–Uryasev LP formulation (file 06) instead.

### 8.8.3 Basket option pricing

A basket option on $d$ assets requires $d$-dimensional integration over the joint distribution. For $d = 5$–$20$, sparse-grid Gauss quadrature or QMC is feasible; for $d > 50$, Monte Carlo with variance reduction is standard. The integrand (payoff) is non-smooth (kink at strike) — QMC handles this better than deterministic quadrature because the kink doesn't destroy the low-discrepancy advantage as severely.

## 8.9 Error analysis

- **Deterministic rules:** error bounds depend on derivatives of $f$ — for functions with large high-order derivatives (oscillatory, sharply peaked), low-order rules converge slowly; Gaussian quadrature's spectral convergence requires analyticity in a neighborhood of the interval.
- **Adaptive quadrature:** the error estimate $|I_L + I_R - I_{[a,b]}|$ can underestimate the true error when the integrand has narrow spikes missed by both panels — mitigated by initial subdivision and sanity checks.
- **Monte Carlo:** RMSE $= \sigma_f / \sqrt{N}$ — to halve the error, quadruple $N$. For $\epsilon = 10^{-4}$ relative accuracy and $\sigma_f / |I| \sim 1$, need $N \sim 10^8$ — infeasible without variance reduction.
- **QMC:** for smooth integrands, QMC achieves $O(N^{-1} (\log N)^d)$ — nearly $O(N^{-1})$ — but for non-smooth integrands (kinks, discontinuities) the advantage degrades to $O(N^{-1/2})$.

## 8.10 Selection guide

| Integrand | Dimension | Method |
|---|---|---|
| Smooth, 1D, bounded | 1 | Gauss–Legendre or adaptive Simpson |
| Smooth, periodic | 1 | Trapezoidal (spectral) or Romberg |
| Endpoint singularities | 1 | Tanh-sinh or adaptive Gauss–Kronrod |
| Oscillatory (Fourier) | 1 | Adaptive quadrature or FFT |
| Gaussian expectation | 1–3 | Gauss–Hermite |
| Smooth, moderate $d$ | 2–10 | Sparse-grid Gauss or tensor Gauss |
| Non-smooth, high $d$ | $>10$ | Monte Carlo with variance reduction |
| Path-dependent SDE | $\infty$ | Monte Carlo / QMC / MLMC |
| Kinked payoff | any | QMC or MC (smoothness not required) |

## 8.11 References

- Davis, P. J. & Rabinowitz, P. (2007). *Methods of Numerical Integration*, 2nd ed. Dover.
- Press, W. H. et al. (2007). *Numerical Recipes*, 3rd ed. — adaptive quadrature, Romberg.
- Trefethen, L. N. (2008). "Is Gauss quadrature better than Clenshaw–Curtis?" *SIAM Review* 50(1).
- Lyness, J. N. (1976). "Gaussian quadrature nodes for the evaluation of the principal value of certain Cauchy principal value integrals." — singular integrals.
- Gil, A., Segura, J. & Temme, N. M. (2007). *Numerical Methods for Special Functions*. SIAM.
- Takahasi, H. & Mori, M. (1978). "Double exponential formulas for numerical integration." *Publ. RIMS* 9(3). — tanh-sinh.
- Xiu, D. & Karniadakis, G. E. (2002). "The Wiener–Askey polynomial chaos for stochastic differential equations." *SIAM J. Sci. Comput.* 24(2). — generalized Gaussian quadrature.
- Smolyak, S. A. (1963). "Quadrature and interpolation formulas for tensor products of certain classes of functions." — sparse grids.
- Caflisch, R. E. (1998). "Monte Carlo and quasi-Monte Carlo methods." *Acta Numerica* 7. — variance reduction survey.
- Glasserman, P. (2004). *Monte Carlo Methods in Financial Engineering*. Springer. — finance-specific MC.
