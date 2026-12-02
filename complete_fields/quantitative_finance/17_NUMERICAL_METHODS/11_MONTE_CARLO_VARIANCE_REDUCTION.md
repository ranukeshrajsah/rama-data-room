---
title: "11 — Monte Carlo Simulation: Methods, Variance Reduction, and Quasi-Monte Carlo"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/11_MONTE_CARLO_VARIANCE_REDUCTION.md
document_type: document
last_reviewed: 2026-11-30
central_limit_theorem: "$\\sqrt{N}(\\hat\\mu_N - \\mu) \\xrightarrow{d} N(0, \\sigma_f^2)$ — confidence intervals via $\\hat\\mu_N \\pm z_{\\alpha/2} S_N/\\sqrt{N}$ where $S_N^2$ is the sample variance."
---
# 11 — Monte Carlo Simulation: Methods, Variance Reduction, and Quasi-Monte Carlo

## 11.1 Monte Carlo integration

Monte Carlo (MC) estimates an expectation $\mathbb{E}[f(X)]$ by sampling:

$$
\hat\mu_N = \frac{1}{N}\sum_{i=1}^N f(X_i), \quad X_i \sim F_X.
$$

The estimator is unbiased with variance $\sigma_f^2/N$ and RMSE $O(N^{-1/2})$ — independent of dimension. This dimension-independence is MC's superpower: for integrals over $[0,1]^d$ with $d$ large (basket options, high-dimensional risk), deterministic quadrature is infeasible but MC works.

**Central Limit Theorem:** $\sqrt{N}(\hat\mu_N - \mu) \xrightarrow{d} N(0, \sigma_f^2)$ — confidence intervals via $\hat\mu_N \pm z_{\alpha/2} S_N/\sqrt{N}$ where $S_N^2$ is the sample variance.


## 11.2 Random number generation

### 11.2.1 Requirements

A good PRNG must: (i) have a long period (ideally $\gg N$); (ii) pass statistical tests (uniformity, independence, no serial correlation); (iii) be fast; (iv) be reproducible (same seed → same sequence) for debugging and parallelization.

### 11.2.2 Common generators

- **Linear congruential generators (LCG):** $x_{n+1} = (ax_n + c) \mod m$ — fast but poor quality (short periods, lattice structure). Never use for MC.
- **Mersenne Twister (MT19937):** period $2^{19937}-1$, passes most statistical tests, the default in NumPy (`np.random`) and many languages. Not cryptographically secure; some subtle correlations in high dimensions.
- **PCG (Permuted Congruential Generator):** better statistical quality than MT, smaller state, faster — `numpy.random.Generator(PCG64)`.
- **xoshiro/xoroshiro:** fast, high-quality generators for parallel streams — used in NumPy's `Philox`/`Threefry` counter-based generators for parallel reproducibility.
- **Cryptographic:** AES-CTR, ChaCha — overkill for MC but needed for security.

### 11.2.3 Parallel random number generation

For parallel MC (multiple cores/nodes), need independent streams that are reproducible. Strategies:
- **Leapfrog:** each processor uses every $P$-th number from a single sequence — requires $P$ to be coprime with the period.
- **Block assignment:** each processor gets a contiguous block — simple but requires knowing $N$ in advance.
- **Counter-based generators (Philox, Threefry):** each thread uses a different counter — perfectly parallel, reproducible, no communication needed. `numpy.random.Generator(np.random.Philox)`.

## 11.3 Variance reduction techniques

### 11.3.1 Antithetic variates

Pair each sample $U$ with $1-U$:

$$
\hat\mu_{AV} = \frac{1}{2N}\sum_{i=1}^N [f(U_i) + f(1-U_i)].
$$

For monotone $f$, antithetic variates guarantee variance reduction; for symmetric functions, the variance can be dramatically reduced. Cost: 2x function evaluations but often >2x variance reduction — net win. For Black–Scholes, antithetic variates on the normal deviates reduce variance by ~30–50%.

### 11.3.2 Control variates

If $Y = f(X) - c(g(X) - \mathbb{E}[g(X)])$ where $g$ is correlated with $f$ and $\mathbb{E}[g(X)]$ is known analytically, then $\mathbb{E}[Y] = \mathbb{E}[f(X)]$ and $\mathrm{Var}(Y) = \mathrm{Var}(f) - 2c\,\mathrm{Cov}(f,g) + c^2\mathrm{Var}(g)$. Optimal $c^* = \mathrm{Cov}(f,g)/\mathrm{Var}(g)$ gives variance reduction factor $1 - \rho^2$ where $\rho$ is the correlation. In finance: use geometric Brownian motion as control for stochastic volatility models; use Black–Scholes price as control for local vol.

### 11.3.3 Stratified sampling

Partition the sample space into strata $S_1, \dots, S_K$ with known probabilities $p_k = P(S_k)$, sample $N_k = Np_k$ points from each stratum:

$$
\hat\mu_{SS} = \sum_{k=1}^K p_k \hat\mu_k.
$$

Variance is reduced by eliminating between-strata variance. For integrating over $[0,1]^d$, stratify each dimension or use Latin hypercube sampling (LHS).

### 11.3.4 Importance sampling

When $f$ is large in a small region (rare events, deep out-of-the-money options), sample from a density $g$ concentrated there:

$$
I = \int f(x)dx = \int \frac{f(x)}{g(x)}g(x)dx \approx \frac{1}{N}\sum_{i=1}^N \frac{f(X_i)}{g(X_i)}, \quad X_i \sim g.
$$

Optimal $g^*(x) \propto |f(x)|$ — the zero-variance density. In practice, choose $g$ as a shifted/exponential-tilted version of the original distribution. For rare-event simulation (credit portfolio losses, operational risk), importance sampling is essential — see Glasserman (2004) for finance-specific techniques.

### 11.3.5 Conditional Monte Carlo

When part of the expectation can be computed analytically, condition on the remaining randomness:

$$
\mathbb{E}[f(X,Y)] = \mathbb{E}[\mathbb{E}[f(X,Y)|X]] = \mathbb{E}[g(X)],
$$

where $g(X) = \mathbb{E}[f(X,Y)|X]$ is computed analytically. This reduces variance by eliminating the $Y$-dimension. For option pricing: condition on the terminal stock price and integrate over the path analytically when possible.

## 11.4 Quasi-Monte Carlo

QMC replaces random points with **low-discrepancy sequences** — points that are more uniformly distributed than random. The Koksma–Hlawka inequality bounds the error:

$$
|I - \hat I_N| \le V(f) \cdot D_N^*,
$$

where $V(f)$ is the variation of $f$ and $D_N^*$ is the star-discrepancy of the point set. For low-discrepancy sequences, $D_N^* = O((\log N)^d / N)$ — nearly $O(N^{-1})$ convergence for smooth integrands.

### 11.4.1 Common sequences

- **Halton sequence:** first primes as bases (2, 3, 5, 7, ...) — simple but degrades in high dimensions.
- **Sobol sequence:** direction numbers from primitive polynomials — better uniformity, the standard for finance QMC.
- **Faure sequence:** similar to Sobol, based on prime bases.
- **Lattice rules:** $x_i = (i \cdot g \mod N)/N$ for a good lattice vector $g$ — excellent for periodic integrands.

### 11.4.2 Randomized QMC

Pure QMC points are deterministic — no error estimate. **Randomized QMC** (scrambled Sobol, digital shift, random shift) randomizes the sequence while preserving low discrepancy, enabling error estimation via multiple independent scrambles. `scipy.stats.qmc.Sobol` with `scramble=True` implements this.

### 11.4.3 QMC in finance

QMC is particularly effective for: (i) low-to-moderate dimensional integrals ($d < 50$) with smooth integrands; (ii) option pricing where the payoff kink is the main non-smoothness; (iii) risk calculations with many scenarios. For $d > 100$, QMC loses its advantage unless the integrand has special structure (e.g., low effective dimension via PCA).

## 11.5 Multilevel Monte Carlo

For SDEs with discretization error, MLMC (Giles 2008) couples fine and coarse paths:

$$
\mathbb{E}[P_L] = \mathbb{E}[P_0] + \sum_{\ell=1}^L \mathbb{E}[P_\ell - P_{\ell-1}],
$$

where $P_\ell$ is the payoff using $2^\ell$ time steps. The differences $P_\ell - P_{\ell-1}$ have small variance (they converge as $\ell \to \infty$), so few samples are needed at fine levels. MLMC reduces the cost of RMSE $\epsilon$ from $O(\epsilon^{-3})$ (standard MC) to $O(\epsilon^{-2})$ or better — transformative for path-dependent options.

**MLMC for optimization:** when calibrating a model by matching MC prices to market prices, MLMC can be applied at both levels — inner MC for pricing, outer MC for scenario averaging.

## 11.6 American options via Monte Carlo

American options require optimal stopping — the exercise decision depends on the continuation value, which is itself an expectation. Methods:

- **Least-squares Monte Carlo (LSM, Longstaff–Schwartz 2001):** simulate paths, at each exercise date regress the continuation value on basis functions of the state, exercise if immediate payoff exceeds estimated continuation. The regression is the key approximation.
- **Dual methods (Rogers, Haugh–Kogan):** compute an upper bound on the option price via a martingale approximation — useful for error estimation.
- **Policy iteration / Q-learning:** treat exercise as a Markov decision process and learn the optimal policy via simulation.

## 11.7 Quasi-random sequences for financial engineering

The effective dimension of financial integrals is often much lower than the nominal dimension — a few factors (equity level, volatility, interest rate) dominate the payoff. QMC exploits this: low-discrepancy sequences cover the important dimensions uniformly while the unimportant dimensions are effectively randomized. **Dimension reduction techniques** (PCA on the covariance matrix, Brownian bridge construction) further reduce effective dimension — see Glasserman (2004) for finance-specific QMC guidance.

## 11.8 Worked example: European option pricing

Price a European call $C = e^{-rT}\mathbb{E}[(S_T - K)^+]$ under GBM $dS/S = (r-q)dt + \sigma dW$.

**Exact (Black–Scholes):** $C = S_0 e^{-qT}\Phi(d_1) - Ke^{-rT}\Phi(d_2)$.

**Monte Carlo:** simulate $N$ paths $S_T = S_0 \exp((r - q - \sigma^2/2)T + \sigma\sqrt{T}Z)$, $Z \sim N(0,1)$, average the payoff. With $N = 10^6$, standard error $\approx \sigma_{payoff}/1000 \approx 0.01$ — adequate but not precise.

**Antithetic variates:** pair $Z$ and $-Z$ — variance reduced by ~40% for ATM options.

**Control variate:** use the geometric Asian option or the stock price itself as control — $S_T$ has known expectation $S_0 e^{(r-q)T}$ and is correlated with the call payoff. Variance reduction ~80%.

**QMC:** Sobol sequence with $N = 2^{16} = 65{,}536$ points achieves error ~$10^{-4}$ — comparable to MC with $N = 10^8$.

## 11.9 Error estimation and confidence intervals

- **MC:** standard error $S_N/\sqrt{N}$; confidence interval $\hat\mu_N \pm z_{\alpha/2} S_N/\sqrt{N}$.
- **QMC:** no simple error formula; use randomized QMC (multiple scrambles) and compute the standard deviation across scrambles.
- **MLMC:** error estimate from the finest level's variance plus the bias estimate from the level differences.
- **Bias:** MC estimators of nonlinear functions (e.g., option prices via regression) can be biased — use independent samples for estimation and evaluation, or correct for bias analytically.

## 11.10 References

- Glasserman, P. (2004). *Monte Carlo Methods in Financial Engineering*. Springer. — the finance MC bible.
- Fishman, G. (1996). *Monte Carlo: Concepts, Algorithms, and Applications*. Springer.
- Caflisch, R. E. (1998). "Monte Carlo and quasi-Monte Carlo methods." *Acta Numerica* 7.
- Owen, A. B. (2003). "The quasi-Monte Carlo method." — variance and error analysis.
- L'Ecuyer, P. & Lemieux, C. (2015). "Recent advances in randomized quasi-Monte Carlo methods." *Acta Numerica*.
- Giles, M. B. (2008). "Multilevel Monte Carlo path simulation." *Oper. Res.* 56(3).
- Longstaff, F. A. & Schwartz, E. S. (2001). "Valuing American options by simulation: a simple least-squares approach." *Rev. Financ. Stud.* 14(1).
- Glasserman, P. & Yu, B. (2004). "Nomads: a simple introduction to simulation." — variance reduction techniques.
- Bratley, P., Fox, B. L. & Niederreiter, H. (1992). *Implementation and Tests of Low-Discrepancy Sequences*. ACM.
- Owen, A. B. (2019). "Monte Carlo theory, methods and examples." — online textbook.
