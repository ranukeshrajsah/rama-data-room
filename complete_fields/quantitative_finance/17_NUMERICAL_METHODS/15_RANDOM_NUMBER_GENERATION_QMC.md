---
title: "15 — Random Number Generation, Quasi-Random Sequences, and Variance Reduction"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/15_RANDOM_NUMBER_GENERATION_QMC.md
document_type: document
last_reviewed: 2026-11-30
pcg_permuted_congruential_generator: "small state (128 bits), excellent statistical quality, fast — `numpy.random.Generator(PCG64)` is the modern NumPy default."
---
# 15 — Random Number Generation, Quasi-Random Sequences, and Variance Reduction

## 15.1 Pseudo-random number generators

A PRNG produces a deterministic sequence that passes statistical tests for randomness. The quality of the PRNG directly affects the accuracy of Monte Carlo estimates — a poor PRNG can introduce subtle correlations that bias results.

### 15.1.1 Linear congruential generators (LCG)

$$
x_{n+1} = (a x_n + c) \mod m, \qquad u_n = x_n / m.
$$

Simple and fast but suffers from: (i) short periods (at most $m$); (ii) lattice structure — points in high dimensions lie on hyperplanes; (iii) poor statistical properties. **Never use LCG for Monte Carlo** — the classic `rand()` in C is an LCG.

### 15.1.2 Mersenne Twister (MT19937)

The most widely used PRNG — period $2^{19937} - 1 \approx 10^{6000}$, passes most statistical tests (Diehard, TestU01). Used in NumPy (`np.random.RandomState`), MATLAB, R, and many languages. Weaknesses: (i) not cryptographically secure; (ii) some subtle correlations in very high dimensions; (iii) large state (624 words = 2.5 KB) — expensive to initialize for many parallel streams.

### 15.1.3 PCG and xoshiro

**PCG (Permuted Congruential Generator):** small state (128 bits), excellent statistical quality, fast — `numpy.random.Generator(PCG64)` is the modern NumPy default.

**xoshiro256** / **xoroshiro128:** extremely fast (few operations per number), good quality — used in NumPy's `Philox`/`Threefry` counter-based generators for parallel reproducibility.

### 15.1.4 Counter-based generators

**Philox** and **Threefry** (Random123 library): each random number is a function of a counter and a key — $u_i = F(i, \text{key})$. Perfect for parallel computing: each thread uses a different counter, no communication needed, perfectly reproducible. `numpy.random.Generator(np.random.Philox)`.

## 15.2 Quasi-random sequences

QMC replaces pseudo-random points with **low-discrepancy sequences** — deterministic points that are more uniformly distributed than random. The key property: for any axis-aligned box $B \subset [0,1]^d$, the fraction of points in $B$ is close to its volume — quantified by the **star-discrepancy** $D_N^*$.

### 15.2.1 Halton sequence

Uses the first $d$ primes as bases: for dimension $i$, the $n$-th point's $i$-th coordinate is the radical inverse of $n$ in base $p_i$. Simple but degrades in high dimensions — correlations between coordinates when bases are large.

### 15.2.2 Sobol sequence

Based on primitive polynomials over GF(2) — better uniformity than Halton, the standard for finance QMC. `scipy.stats.qmc.Sobol` implements it with scrambling.

### 15.2.3 Faure and lattice sequences

**Faure:** based on prime bases like Halton but with better theoretical properties. **Lattice rules:** $x_i = (i \cdot g \mod N)/N$ for a good lattice vector $g$ — excellent for periodic integrands.

### 15.2.4 Randomized QMC

Pure QMC points are deterministic — no error estimate. **Scrambled Sobol** (Owen scrambling) or **random shift** randomizes the sequence while preserving low discrepancy, enabling error estimation via multiple independent scrambles. This is the recommended approach for production QMC.

## 15.3 Variance reduction: detailed methods

### 15.3.1 Antithetic variates

Pair each sample $U$ with $1-U$:

$$
\hat\mu_{AV} = \frac{1}{2N}\sum_{i=1}^N [f(U_i) + f(1-U_i)].
$$

For monotone $f$, antithetic variates guarantee variance reduction; for symmetric functions, the variance can be dramatically reduced. Cost: 2x function evaluations but often >2x variance reduction — net win. For Black–Scholes, antithetic variates on the normal deviates reduce variance by ~30–50%.

### 15.3.2 Control variates

If $Y = f(X) - c(g(X) - \mathbb{E}[g(X)])$ where $g$ is correlated with $f$ and $\mathbb{E}[g(X)]$ is known analytically:

$$
\mathrm{Var}(Y) = \mathrm{Var}(f) - 2c\,\mathrm{Cov}(f,g) + c^2\mathrm{Var}(g),
$$

optimal $c^* = \mathrm{Cov}(f,g)/\mathrm{Var}(g)$ gives variance reduction factor $1 - \rho^2$ where $\rho$ is the correlation. In finance: use geometric Brownian motion as control for stochastic volatility models; use Black–Scholes price as control for local vol.

### 15.3.3 Stratified sampling

Partition the sample space into strata $S_1, \dots, S_K$ with known probabilities $p_k$, sample $N_k = Np_k$ points from each stratum:

$$
\hat\mu_{SS} = \sum_{k=1}^K p_k \hat\mu_k.
$$

Variance is reduced by eliminating between-strata variance. For integrating over $[0,1]^d$, stratify each dimension or use Latin hypercube sampling (LHS) — each dimension is stratified independently.

### 15.3.4 Importance sampling

When $f$ is large in a small region (rare events, deep out-of-the-money options), sample from a density $g$ concentrated there:

$$
I = \int f(x)dx = \int \frac{f(x)}{g(x)}g(x)dx \approx \frac{1}{N}\sum_{i=1}^N \frac{f(X_i)}{g(X_i)}, \quad X_i \sim g.
$$

Optimal $g^*(x) \propto |f(x)|$ — the zero-variance density. In practice, choose $g$ as a shifted/exponential-tilted version of the original distribution. For rare-event simulation (credit portfolio losses, operational risk), importance sampling is essential.

### 15.3.5 Conditional Monte Carlo

When part of the expectation can be computed analytically:

$$
\mathbb{E}[f(X,Y)] = \mathbb{E}[\mathbb{E}[f(X,Y)|X]] = \mathbb{E}[g(X)],
$$

where $g(X) = \mathbb{E}[f(X,Y)|X]$ is computed analytically. This reduces variance by eliminating the $Y$-dimension. For option pricing: condition on the terminal stock price and integrate over the path analytically when possible.

### 15.3.6 Multilevel splitting

For rare events with probability $p \ll 1$, standard MC needs $N \sim 1/p$ samples. **Multilevel splitting** (subset simulation, RESTART) decomposes the rare event into a sequence of less-rare intermediate events, sampling each level conditional on the previous — reducing the cost from $O(1/p)$ to $O(\log(1/p))$. Used for credit portfolio tail risk, operational risk, and extreme market scenarios.

## 15.4 Worked example: variance reduction comparison

Price a European call $C = e^{-rT}\mathbb{E}[(S_T - K)^+]$ with $S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.2$, $T = 1$.

**Standard MC:** $N = 10^6$ paths, standard error $\approx 0.01$.

**Antithetic:** $N = 5 \times 10^5$ pairs (same cost), standard error $\approx 0.007$ — ~30% reduction.

**Control variate (stock price):** use $S_T$ as control — $\mathbb{E}[S_T] = S_0 e^{rT}$ known. Variance reduction ~80% — standard error $\approx 0.004$.

**QMC (Sobol):** $N = 2^{16} = 65{,}536$ points, error ~$10^{-4}$ — comparable to MC with $N = 10^8$.

**Combined (QMC + antithetic + control):** error ~$10^{-5}$ — the gold standard for production pricing.

## 15.5 References

- Glasserman, P. (2004). *Monte Carlo Methods in Financial Engineering*. Springer. — the finance MC bible.
- L'Ecuyer, P. (2012). "Random number generation." In *Handbook of Computational Statistics*. — comprehensive RNG survey.
- Niederreiter, H. (1992). *Random Number Generation and Quasi-Monte Carlo Methods*. SIAM.
- Owen, A. B. (2003). "The quasi-Monte Carlo method." — variance and error analysis.
- L'Ecuyer, P. & Lemieux, C. (2015). "Recent advances in randomized quasi-Monte Carlo methods." *Acta Numerica*.
- Caflisch, R. E. (1998). "Monte Carlo and quasi-Monte Carlo methods." *Acta Numerica* 7.
- Bratley, P., Fox, B. L. & Niederreiter, H. (1992). *Implementation and Tests of Low-Discrepancy Sequences*. ACM.
- Gentle, J. E. (2003). *Random Number Generation and Monte Carlo Methods*, 2nd ed. Springer.
- NumPy documentation: `numpy.random.Generator`, `numpy.random.PCG64`, `numpy.random.Philox`.
- scipy.stats.qmc: `Sobol`, `Halton`, `LatinHypercube`, `MultivariateNormalQMC`.
