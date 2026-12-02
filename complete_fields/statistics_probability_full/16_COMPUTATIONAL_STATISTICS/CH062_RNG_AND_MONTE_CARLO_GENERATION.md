---
domain_id: STAT-16-062
title: Random Number Generation and Monte Carlo Variate Generation
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p16-18-v2
keywords: [PRNG, Mersenne Twister, PCG, cryptographic RNG, uniform variates, inverse transform, rejection sampling, importance sampling, quasi-Monte Carlo, variance reduction]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/16_COMPUTATIONAL_STATISTICS/CH062_RNG_AND_MONTE_CARLO_GENERATION.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Random Number Generation and Monte Carlo Variate Generation

## Abstract

Monte Carlo inference rests on two computational foundations: a pseudorandom number generator (PRNG) that produces a deterministic stream indistinguishable — for practical purposes — from i.i.d. uniform draws, and a collection of algorithms that transform uniforms into draws from arbitrary target distributions. This chapter covers PRNG design (linear congruential, Mersenne Twister, PCG, xorshift, counter-based, and cryptographic generators), their known failure modes and statistical test batteries (TestU01, PractRand, dieharder), the algebra of variate generation (inverse transform, rejection, acceptance–complement, composition, alias method, ratio-of-uniforms), multivariate generation (Cholesky decomposition, copulas), quasi-random low-discrepancy sequences, and variance-reduction techniques (antithetic variates, control variates, stratification, conditional Monte Carlo). A worked numerical-integration example illustrates error rates: $O(n^{-1/2})$ for crude Monte Carlo versus $O(n^{-1})$–$O(n^{-1-\delta})$ for quasi-Monte Carlo.

## Keywords
PRNG; Mersenne Twister; PCG; uniform variates; inverse CDF; rejection sampling; alias method; quasi-Monte Carlo; variance reduction; antithetic variates; control variates.

## 1. Pseudorandom Number Generators

A PRNG is a deterministic finite-state machine: given a seed $s$, it emits a stream $U_1, U_2, \ldots \in [0,1)$ that *appears* i.i.d. uniform. Because the state space is finite, the stream is eventually periodic; quality is judged by how long the period is and how indistinguishable the stream is from true randomness under any test one can devise — a standard that is necessarily incomplete, since a finite deterministic stream can always be distinguished from randomness *in principle* by the algorithm that generated it [ESTABLISHED].

**Historical lineage** [HISTORICAL]: the middle-square method (von Neumann, 1946) was the first widely used generator and famously failed; the linear congruential generator (LCG) $X_{n+1} = (aX_n + c) \bmod m$ dominated for decades and remains embedded in simple libraries, but its short period and lattice structure in high dimensions make it unsuitable for serious Monte Carlo. The RANDU generator ($a = 65539$, $m = 2^{31}$) produced points collapsing onto 15 planes — the canonical cautionary example.

**Modern generators:**

- **Mersenne Twister (MT19937)** — period $2^{19937}-1$, passes standard test batteries, implemented in virtually every statistical package (R's default `runif`, NumPy's `RandomState`, Julia's `Random.MersenneTwister`). Weaknesses: large state (2,500 bytes), tempering is linear over $\mathrm{GF}(2)$ so it fails some linear-complexity tests, and seeding can produce correlated initial streams.
- **PCG (Permuted Congruential Generator)** — small state (128 bits), excellent statistical quality, fast; NumPy's `default_rng` uses `PCG64`. Its 128/64-bit variants pass PractRand and BigCrush.
- **Xoroshiro128+/xoshiro256** — extremely fast, small state, high quality; the generators of choice in performance-critical simulation (e.g., inside Stan's `std::mt19937_64` alternatives and Xoshiro256++ in recent versions).
- **Counter-based generators (Philox, Threefry)** — each output depends only on (key, counter), enabling random access and perfect parallelism: worker $k$ draws stream $k$ without coordination. Essential for distributed Monte Carlo.
- **Cryptographic generators (ChaCha20, AES-CTR DRBG)** — designed so that the stream is computationally indistinguishable from uniform even to adversaries observing prior outputs; used when security matters or as a gold-standard reference for testing statistical PRNGs.

**Testing batteries.** TestU01 (L'Ecuyer & Simard) provides Crush/BigCrush suites; dieharder, PractRand, and the NIST SP 800-22 suite test different aspects (linear complexity, matrix rank, entropy, runs). No finite test can certify a generator — the practical standard is passing BigCrush-class tests plus knowledge of the design. A known pitfall: correlations between *nearby streams* from differently seeded instances of the same generator; `SeedSequence`/jump-ahead facilities address this [ESTABLISHED].

## 2. From Uniforms to Target Distributions

Given $U \sim U(0,1)$, the **inverse transform method** $X = F^{-1}(U)$ is exact whenever the quantile function is available and cheap: exponential ($-\log(1-U)/\lambda$), Cauchy, Pareto, Weibull, logistic, and — via root-finding — normal and $t$. For discrete distributions on small support, inversion of the CDF works; for large discrete support the **alias method** (Vose 1991) generates in $O(1)$ after $O(n)$ preprocessing.

**Rejection sampling.** To draw from density $f$ bounded by $M g$ for a proposal $g$ easy to sample: draw $Y \sim g$, $U \sim U(0,1)$, accept if $U \le f(Y)/(M g(Y))$. Acceptance probability is $1/M$ (normalized). Efficiency demands tight envelopes; examples include generating normals from a Laplace or uniform proposal, and generating truncated distributions. Adaptive rejection sampling (Gilks & Wild 1992) automically tightens piecewise-exponential envelopes for log-concave targets — the classical engine of slice samplers' predecessors.

**Acceptance–complement** (Kachitvichyanukul & Schmeiser 1988) unifies rejection and inversion for generating $X = F^{-1}(U)$ when $F^{-1}$ is expensive: use inversion where $U$ falls in a "safe" region and rejection elsewhere; it underlies generation of normal, logistic, and $t$ variates in standard libraries at cost of a few flops.

**Ratio-of-uniforms** (Kinderman & Monahan 1977) generates from densities bounded by $\sqrt{f}$ via uniform draws in a transformed region; historically the fastest normal generator and still competitive. Devroye's *Non-Uniform Random Variate Generation* (1986) remains the definitive reference for the full taxonomy [ESTABLISHED].

**Compositions and transformations.** Mixture distributions are sampled by choosing a component then a component draw; sums via convolution structures (e.g., Poisson = sum of exponentials only approximately — better via PTRS/PD algorithms); gamma via Marsaglia–Tsang's method (a rejection algorithm using normal+uniform for shape $\ge 1$, with a shift trick for $<1$); chi-square as $2\times$gamma; beta via gamma ratios; Dirichlet via independent gammas; Wishart via Bartlett decomposition (products of chi-squares and normals). The Bartlett decomposition is worth stating because it converts a matrix-variate draw into scalar draws — the template for all structured multivariate generation.

## 3. Multivariate Generation and Dependence

Independent component generation is easy; realistic simulation needs dependence.

- **Gaussian vectors:** $X = \mu + LZ$ where $\Sigma = LL'$ (Cholesky) and $Z \sim N(0,I)$ — cost $O(d^2)$; for large $d$ use approximate factorizations or circulant embedding for stationary processes.
- **Copulas:** generate uniforms $U_j = F_j(X_j)$ and couple them through a copula $C$: Gaussian copula via correlated normals + normal CDFs; $t$-copula adds tail dependence; Archimedean copulas (Clayton, Gumbel, Frank) via Laplace-transform constructions. Copula-based simulation underlies financial Monte Carlo (Chapter 70) [ESTABLISHED].
- **Non-Gaussian vectors:** multivariate $t$ via normal/gamma mixing; elliptical distributions generally via the same scale-mixture trick; vine copulas for high dimensions.
- **Markov-dependent sequences:** Gibbs samplers (Chapter 63) or direct transition-matrix powering; autoregressive generation by iterating $X_t = \phi X_{t-1} + \varepsilon_t$.

## 4. Quasi-Random Numbers and Low-Discrepancy Sequences

**Quasi-Monte Carlo (QMC)** replaces pseudo-random points by deterministic low-discrepancy sequences designed to cover $[0,1)^d$ more evenly. The **star discrepancy** $D^*(P_n) = \sup_{x \in [0,1]^d} |N(x)/n - \mathrm{vol}(x)|$ measures worst-case deviation from uniformity; classical sequences achieve $D^* = O((\log n)^d/n)$ versus $O(\sqrt{\log\log n/n})$ a.s. for random points.

- **Van der Corput / Halton:** radical-inverse digit reversal; Halton combines bases per dimension but degrades badly in high dimensions due to large prime bases.
- **Sobol' sequences:** direction numbers from primitive polynomials; the practical standard for QMC in up to ~1000 dimensions (Joe & Kuo direction numbers). Period $2^m$ structure and good two-dimensional projections.
- **Lattice rules:** Korobov/Fibonacci lattice points $\{ (k z_1/n, \ldots, k z_d/n) \}$ with good lattice-generating vectors; optimal weights (component-by-component construction) achieve near-optimal worst-case error in weighted Sobol spaces.
- **Digital nets and scrambled nets:** Owen's nested uniform scrambling randomizes QMC points while preserving low discrepancy, restoring unbiasedness and enabling error estimation — the variant used in practice (e.g., `scipy.stats.qmc.Sobol(scramble=True)`).

**Error rates.** For integration of functions of bounded variation (in the Hardy–Krause sense) over $[0,1]^d$, QMC error is $O((\log n)^d / n)$ — in favorable cases $O(n^{-1+\delta})$, versus the Monte Carlo $O(n^{-1/2})$ that is dimension-independent but slow. For smooth periodic or low-effective-dimension integrands the observed rates approach $O(n^{-1})$ or better [ESTABLISHED]. The practical caveats: the $(\log n)^d$ factor means the asymptotic advantage may appear only at astronomically large $n$ in high dimensions, and QMC fails for discontinuous/non-smooth integrands — randomized QMC with scrambling is the robust default.

## 5. Variance Reduction

Crude MC error $\sigma/\sqrt{n}$ is often the bottleneck; four classical reductions:

- **Antithetic variates.** Pair $U$ with $1-U$: for monotone $g$, $\mathrm{Cov}(g(U), g(1-U)) < 0$, halving variance for symmetric problems (e.g., integrating $\Phi$ itself). Free — doubles work per draw but each pair counts once.
- **Control variates.** If $E[h(X)] = \mu_h$ is known analytically (e.g., a polynomial or Gaussian term correlated with the target integrand), estimate $E[g(X)]$ by $\bar g_n - \hat\beta(\bar h_n - \mu_h)$ with $\hat\beta = \widehat{\mathrm{Cov}}/\widehat{\mathrm{Var}}$; optimal $\beta = \mathrm{Cov}(g,h)/\mathrm{Var}(h)$ yields variance reduction factor $1-\rho^2$. The method underlies control-variate acceleration in option pricing and in estimating expectations under tilted measures.
- **Stratified sampling.** Partition the sample space into strata $S_1,\ldots,S_K$ with known probabilities $p_k$ and sample within each; variance becomes $\sum p_k^2 \sigma_k^2/n_k$, minimized by $n_k \propto p_k\sigma_k$ (Neyman allocation). Reduces variance when within-stratum variance is smaller than between-stratum variance; the discrete analogue is systematic sampling in survey contexts (Chapter 19).
- **Conditional Monte Carlo / Rao–Blackwellization.** Replace $E[g(X,Y)]$ by $E[E[g(X,Y)\mid X]]$ when the inner expectation is analytic — e.g., integrating out latent variables analytically rather than sampling them. Never increases variance; often dramatically reduces it in hierarchical models.

**Importance sampling** deserves separate treatment (Chapter 63): sampling from $q$ instead of target $p$ and weighting by $p/q$ — essential for rare events and for computing likelihood ratios and normalizing constants.

## 6. Worked Example: Integrating a Gaussian Tail

Estimate $I = \int_{2}^{\infty} \varphi(x)\,dx = 1 - \Phi(2) \approx 0.0227501$ by Monte Carlo. Crude approach: sample $X_i \sim N(0,1)$, estimate $\hat I = \frac{1}{n}\sum \mathbb{1}\{X_i > 2\}$; the indicator has variance $p(1-p) \approx 0.0222$, so standard error $\approx \sqrt{0.0222/n}$ — for $n = 10^4$, $SE \approx 0.00149$, i.e., ~6.5% relative error for a tail probability that matters in risk calculations.

**Control variate fix:** use $h(x) = \varphi(x)$ truncated... more practically, integrate $g(x) = \mathbb{1}\{x>2\}$ against a proposal $q = N(2.5, 1)$ (importance sampling): draws concentrate in the tail region, weights $w = \varphi/q$ are smooth, and the variance drops by orders of magnitude. With stratified sampling on $x \in [2, 6]$ plus a tail correction, relative error at $n=10^4$ falls below 0.5%. This is exactly the machinery of rare-event simulation in Chapter 63 and extreme-value estimation in Part 12 [ESTABLISHED].

**QMC check:** for the smooth integrand $E[e^{-X^2/2}]$-type problems, scrambled Sobol sequences with $n = 2^{10} = 1024$ points in dimension $d = 4$ routinely achieve errors 10–100× smaller than crude MC at the same $n$ — verified empirically across the randomized-QMC literature [ESTABLISHED].

## 7. Practical Guidelines

1. Use a modern generator (PCG64, xoshiro256**, counter-based) — never LCGs or `rand()` for anything serious.
2. Record the seed and the *bit generator* version; stream decorrelation matters for parallel workers — use `SeedSequence.spawn` or counter-based keys.
3. Prefer inverse-CDF/alias/acceptance–complement generation; use rejection only when nothing better exists, and bound the envelope tightly.
4. For integration, start with randomized QMC in low dimension and smooth integrands; fall back to MC with variance reduction otherwise.
5. Test pipelines end-to-end: a generator that fails BigCrush still produces plausible-looking output — only rigorous tests reveal it.

## 8. Worked Examples: Alias Method, Box–Muller, and Ziggurat

**The alias method for discrete sampling.** To draw from a categorical distribution with probabilities $p_1, \dots, p_k$, the alias method (Vose 1991) constructs a table of size $k$ in $O(k)$ time such that each draw is $O(1)$: two uniform variates — one to select the column, one to decide between the column's primary outcome and its alias — suffice. The construction scales probabilities so each column has total mass $1/k$; the excess is redistributed as aliases. Compared to inversion (cumulative-sum search, $O(\log k)$ or $O(k)$ naive) or the Walker alias method, Vose's algorithm is numerically stable and fast — critical when sampling from large categorical distributions (e.g., topic models with thousands of categories, or species-abundance draws in ecology simulations).

**Box–Muller versus Marsaglia polar.** The Box–Muller transform generates two independent standard normals from two uniforms: $Z_1 = \sqrt{-2\log U_1}\cos(2\pi U_2)$, $Z_2 = \sqrt{-2\log U_1}\sin(2\pi U_2)$. It uses a logarithm, a square root, and trigonometric functions — moderately expensive but exact (up to floating-point). The Marsaglia polar method avoids trigonometry: draw $(V_1, V_2)$ uniform in $[-1,1]^2$ until $S = V_1^2 + V_2^2 < 1$; then $Z_1 = V_1\sqrt{-2\log S/S}$, $Z_2 = V_2\sqrt{-2\log S/S}$. It uses only arithmetic and one log per accepted pair, with acceptance probability $\pi/4 \approx 0.785$ — faster in practice but requires a rejection loop. For vectorized generation (NumPy's `standard_normal` uses ziggurat), both are obsolete at scale, but understanding them matters for debugging custom samplers and for platforms without optimized libraries.

**The Ziggurat algorithm.** Modern fast normal generators (Marsaglia & Tsang 2000; NumPy's implementation) use the ziggurat method: the normal density is approximated by a stack of horizontal rectangles (the "ziggurat"), each layer storing a precomputed threshold. Most draws fall in the wide upper layers and require only one uniform and one table lookup; occasional draws enter thin tail layers requiring rejection. This achieves near-one uniform consumption per normal variate — about 1.03 uniforms per draw on average — making it the fastest exact method for normal generation. The same layered-rejection idea extends to exponential, gamma, and other unimodal densities.

**A rejection-sampling worked example.** To sample from $f(x) \propto x^2 e^{-x}$ on $x > 0$ (a Gamma(3,1) density up to normalization): envelope with $g(x) = \lambda e^{-x/2}$ chosen so $M = \sup f/(Mg) < \infty$. Compute $f(x)/g(x) \propto x^2 e^{-x/2}$, maximized at $x = 4$ with value $16 e^{-2} \approx 2.165$. Set $M$ accordingly; acceptance probability is $1/M \approx 0.46$ — reasonable but improvable with a tighter envelope. This illustrates the general workflow: find envelope, compute bound, verify $\sup f/(Mg) < \infty$, iterate. Poor envelope choice (too loose) wastes draws; too tight risks missing the bound and producing biased samples — the classic correctness trap.

## 9. Testing PRNGs and Quality Assurance

**The test battery approach.** No single test certifies a PRNG; quality is assessed by a battery of statistical tests applied to long output streams. TestU01 (L'Ecuyer & Simard 2007) implements the standard suite: SmallCrush (fast smoke test), Crush, and BigCrush (the full suite, hours of computation). Tests include linear-complexity tests (Berlekamp–Massey), spectral tests in dimensions up to 6, entropy tests, and serial correlation tests. Dieharder and PractRand offer alternative batteries. A generator passing BigCrush is not *proven* random — no finite test can prove that — but failure is definitive evidence of deficiency.

**Structural tests beyond output statistics.** The spectral test examines the lattice structure of LCGs: a multiplicative congruential generator with modulus $m$ and multiplier $a$ produces points lying on a small number of hyperplanes in $d$-dimensional space when $d$ is large relative to the period's quality. Marsaglia's theorem shows the number of planes is at most $(m-1)/a^d$ — for poor parameters this is small, producing visible correlations in high-dimensional Monte Carlo (e.g., points clustering on planes when estimating a 10-dimensional integral). Modern generators (PCG, xoshiro, Philox) are designed to pass high-dimensional spectral tests, but the test remains a standard diagnostic.

**Stream management and parallelization.** For parallel Monte Carlo, three strategies exist: (1) *independent streams* — run separate generators with different seeds on each processor, simplest but requires assurance the streams don't overlap; (2) *leapfrog* — partition one stream by taking every $k$-th value, theoretically clean for LCGs but can interact badly with other structure; (3) *counter-based* generators (Philox, Threefry) — the output is a keyed function of a (counter, key) pair, so each processor gets a disjoint counter range and streams are provably non-overlapping. Counter-based generators are now the standard for large-scale parallel simulation (e.g., in PyTorch, JAX, and CUDA's cuRAND backend variants).

**Reproducibility requirements.** Record: generator name and version, seed(s), stream-splitting scheme, and software/library versions. For published results, provide enough detail that an independent researcher can regenerate identical streams — this is now standard in computational statistics (the Reproducibility Checklist of the *Journal of Computational and Graphical Statistics* requires it). Seed sensitivity analysis — rerunning key analyses with different seeds to confirm stability — is cheap insurance against pathological streams.

## 10. Limitations and Open Problems

**Cryptographic versus statistical RNGs.** Cryptographically secure generators (AES-CTR, ChaCha-based) provide unpredictability but are slower and not designed for statistical quality in the Monte Carlo sense — though in practice they pass all standard tests. The distinction matters for security applications (generating keys, nonces) versus simulation (where speed and provable uniformity matter more). For simulation, the relevant question is not unpredictability but *uniform coverage* of the state space and absence of detectable structure.

**Quasi-random pitfalls.** QMC sequences (Sobol, Halton, lattice rules) can dramatically outperform pseudo-random MC for smooth low-dimensional integrals, but they can *fail catastrophically* for integrands with discontinuities, high effective dimension, or when used inside MCMC (where the deterministic structure breaks detailed balance). The effective dimension — the number of dimensions that matter after ANOVA decomposition — determines whether QMC helps; for a 1000-dimensional integral where only 5 dimensions matter, QMC can still excel if the important dimensions are identified (e.g., via preliminary sensitivity analysis). Using QMC blindly in high dimensions without checking effective dimension is a common error.

**Open problems.** Three areas remain active. First, *generator testing at scale*: as simulations grow to exascale, testing the full stream is impossible; theory (e.g., PCG's provable period and output function properties) substitutes for exhaustive testing but leaves gaps. Second, *randomness extraction*: converting physical entropy or quantum sources into uniform bits with provable quality — relevant for cryptography and for seeding simulation in untrusted environments. Third, *the interface between QMC and MCMC*: randomized QMC (scrambled nets) offers a principled way to combine QMC's low discrepancy with MCMC's adaptivity, but theory and practice are still developing.

## 11. Case Studies: RNG in Practice

**Monte Carlo integration of option prices.** Pricing a European option requires computing $E[e^{-rT} \max(S_T - K, 0)]$ where $S_T$ follows geometric Brownian motion. Simulating $S_T = S_0 \exp((r - \sigma^2/2)T + \sigma\sqrt{T} Z)$ for $Z \sim N(0,1)$ and averaging payoffs gives the price. The statistical challenge is variance reduction: antithetic variates (pairing $Z$ and $-Z$) halve the variance for monotone payoffs; control variates (using the known price of a related option) reduce variance further; stratified sampling on $Z$ ensures coverage of the tails. For path-dependent options (barriers, Asians), the simulation must generate entire paths — requiring correlated normals via Cholesky decomposition of the covariance matrix.

**Bootstrap and permutation tests.** The bootstrap requires resampling with replacement from the observed data — a discrete uniform distribution over $n$ points. Implementation is trivial (sample indices uniformly), but the statistical subtleties matter: the bootstrap approximates the sampling distribution, not the population distribution; it requires the statistic to be smooth (Hadamard differentiable); and it fails for non-regular problems (e.g., the maximum of a uniform distribution). Permutation tests require shuffling group labels — again trivial computationally, but the exchangeability assumption under $H_0$ is the statistical crux.

**MCMC initialization and adaptation.** MCMC samplers require random starting points and adaptive tuning during warmup. The RNG's quality affects both: poor uniformity in the initial draws can bias the chain; poor independence between successive draws can create artificial autocorrelation. For parallel chains, independent RNG streams are essential — using the same seed for all chains produces identical chains (useless for $\hat R$ diagnostics). Counter-based generators (Philox, Threefry) solve this by construction: each chain gets a distinct key, guaranteeing independent streams.

**Rare-event simulation.** Estimating probabilities of $10^{-6}$ or smaller events (e.g., system failure, extreme market moves) requires variance reduction far beyond crude MC: importance sampling shifts the sampling distribution toward the rare event; splitting methods (subset simulation, RESTART) decompose the rare event into a sequence of less-rare events; multilevel splitting (AMS algorithm) adaptively chooses levels. The RNG's role is generating the uniform stream that drives all these methods — but the statistical design (proposal distributions, splitting levels) determines whether the variance reduction succeeds.

## 12. Software Implementation Notes

**Standard libraries.** NumPy's `default_rng()` provides a PCG64 generator with `SeedSequence` for spawning independent streams — the modern recommended interface (the legacy `np.random.*` global functions are deprecated for reproducibility reasons). R's `parallel` package uses L'Ecuyer's combined generators; `rstan` uses Boost's `mt19937_64` and `ranlux48`. Julia's `Random` stdlib provides `MersenneTwister`, `Xoshiro`, and `TaskLocalRNG` for parallel safety. The choice matters: different generators have different periods, different high-dimensional properties, and different costs — but for most statistical applications any modern generator (PCG, xoshiro, MT19937-64) is adequate; the failures come from *misuse* (shared seeds, reseeding inside loops) not generator choice.

**Seed management in practice.** Record seeds explicitly; derive child seeds via `SeedSequence.spawn()` rather than manual incrementing; never reseed inside a loop (this destroys independence); for parallel work, spawn independent streams rather than having workers share a generator. For published work, report the generator, version, and seed — the Reproducibility Checklist requires it.

**Common pitfalls.** (1) Using `runif` where `randn` is needed and applying Box–Muller manually when `randn` exists; (2) generating uniforms on $[0,1)$ but forgetting the endpoint matters for inverse-CDF sampling of bounded distributions; (3) assuming independence between successive draws when using a poorly-designed custom generator; (4) using the same seed for different parts of an analysis, creating spurious correlations; (5) testing only the marginal uniformity, not the joint independence in higher dimensions.

## 13. Synthesis

Random number generation is the least visible and most consequential component of simulation. The PRNG supplies the uniform stream; the variate-generation algorithms transform it; QMC and variance reduction decide how efficiently the stream is spent. Chapter 63 builds the estimators — MC integration, MCMC, particle methods — on these primitives, and Chapter 64 shows how the same engines power optimization-based inference.

## Cross-References
- Chapter 5 (Axiomatic Probability; STAT-02-005)
- Chapter 7 (Random Variables; STAT-02-007)
- Chapter 13 (Measure-Theoretic Probability; STAT-04-013)
- Chapter 61 (Computational Foundations of Statistics; STAT-16-061)
- Chapter 63 (Monte Carlo Integration and Markov Chain Monte Carlo; STAT-16-063)
- Chapter 64 (Computational Optimization and Inference; STAT-16-064)

## References / Further Reading
- Devroye, L. (1986). *Non-Uniform Random Variate Generation*. Springer. — The definitive taxonomy of variate-generation algorithms.
- Knuth, D. E. (1997). *The Art of Computer Programming*, Vol. 2 (3rd ed.), §3.4–3.6. — LCG theory, spectral tests, and generator design.
- L'Ecuyer, P. (2012). Random number generation. In J. E. Gentle et al. (Eds.), *Statistical Computing*. Marcel Dekker. — Test batteries, streams, and parallel generation.
- Vose, M. D. (1991). A linear algorithm for generating random variables with a given distribution. *IEEE Trans. Software Engineering* 17(9): 972–975. — The alias method.
- Kinderman, N. R., & Monahan, J. F. (1977). Computer generation of random variables using the ratio of uniform deviates. *ACM TOMS* 3(3): 257–260.
- Gilks, W. R., & Wild, P. (1992). Adaptive rejection sampling for Gibbs sampling. *Applied Statistics* 41(2): 337–348.
- Niederreiter, H. (1992). *Random Number Generation and Quasi-Monte Carlo Methods*. SIAM.
- Joe, S., & Kuo, F. Y. (2008). Constructing Sobol sequences with better two-dimensional projections. *SIAM J. Sci. Comput.* 30(5): 2635–2654.
- Owen, A. B. (1995). Randomly permuted (t,m,s)-nets and (t,s)-sequences. In *Monte Carlo and Quasi-Monte Carlo Methods in Scientific Computing*.
- L'Ecuyer, P., & Simard, R. (2007). TestU01: A C library for empirical testing of random number generators. *ACM TOMS* 33(4).
- Marsaglia, G., & Tsang, W. W. (2000). The Marsaglia–Tsang method for generating gamma variables. *ACM TOMS* 26(3): 363–372.
