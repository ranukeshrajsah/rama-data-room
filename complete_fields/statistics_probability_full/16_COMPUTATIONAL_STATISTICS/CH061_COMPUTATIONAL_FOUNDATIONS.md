---
domain_id: STAT-16-061
title: Computational Foundations of Statistics — Numerical Probability, Floating Point, and Stable Algorithms
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p16-18-v2
keywords: [numerical computation, floating point, numerical stability, special functions, likelihood computation, autodiff, matrix computation, reproducibility, parallel computing]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/16_COMPUTATIONAL_STATISTICS/CH061_COMPUTATIONAL_FOUNDATIONS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Computational Foundations of Statistics — Numerical Probability, Floating Point, and Stable Algorithms

## Abstract

Almost every modern statistical procedure is executed in floating-point arithmetic, where "probability" is a `double`-precision approximation rather than an abstract real number, and where closed-form formulas have given way to iterative algorithms. This chapter surveys the computational substrate on which statistical inference rests: IEEE-754 floating-point representation and its implications for tail probabilities, the numerical evaluation of special functions (log-gamma, incomplete beta/gamma, normal CDF), stable reformulations of likelihoods and log-densities, matrix computations and sparse linear algebra, automatic differentiation, memory and parallel/distributed computation, and the reproducibility infrastructure (random seeds, pinned software versions, deterministic builds) that makes a numerical result scientifically meaningful. The guiding principle is that a statistically correct estimator is worthless if the algorithm computing it is numerically unstable, non-deterministic, or irreproducible.

## Keywords
Numerical stability; floating point; special functions; log-likelihood; automatic differentiation; sparse matrices; reproducibility; parallel computing; conditioning; catastrophic cancellation.

## 1. Why Statistics Needs a Computational Foundations Chapter

The mathematical theory of statistics assumes exact real arithmetic. The practice of statistics runs on 64-bit IEEE-754 doubles, which have roughly 15.95 decimal digits of precision and a finite exponent range approximately $\pm 1024$ [ESTABLISHED]. Three consequences follow. First, quantities that are positive but extremely small — tail probabilities, likelihood ratios, posterior densities on large samples — must be manipulated on the logarithmic scale to avoid underflow to zero or overflow to infinity. Second, formulas that are algebraically correct can be numerically catastrophic: computing the variance of $\{1, 10^8+1, 10^8+2\}$ as $E[X^2] - (E[X])^2$ in double precision yields garbage, whereas the shifted algorithm yields the correct value (see §4). Third, almost every nontrivial inference is the output of an iterative solver — Newton–Raphson, EM, MCMC — whose termination criteria, step sizes, and edge cases must be specified, not assumed.

Historical context matters [HISTORICAL]. Before ~1980, statistical computation was the domain of specialized numerical routines (IMSL, NAG, LINPACK) and hand-written Fortran; statisticians routinely published algorithms with known failure modes (the "32" normalization constant of the normal distribution is a folk example of accumulated floating-point error, corrected in early BASIC implementations). The modern ecosystem — R, Python/SciPy/NumPy, Stan, Julia, TensorFlow — has made computation routine while also hiding its numerical details behind high-level APIs. This chapter is about understanding those details well enough to trust — or to diagnose the failure of — a computed statistic.

## 2. IEEE-754 Floating Point and Its Statistical Consequences

An IEEE-754 double stores a sign bit, an 11-bit exponent, and a 52-bit significand, giving 53 bits of effective precision ($2^{-53} \approx 1.1 \times 10^{-16}$ unit roundoff) and a largest finite value of about $1.8 \times 10^{308}$. The smallest positive *normalized* number is $\approx 2.2 \times 10^{-308}$, and subnormals extend this to $\approx 5 \times 10^{-324}$ at reduced precision. Arithmetic on such numbers is correctly rounded: each elementary operation returns the correctly rounded result of the exact operation, and errors accumulate predictably [ESTABLISHED].

Statistically relevant consequences:

- **Underflow.** Products of many densities — as in a naive evaluation of a $p$-dimensional likelihood with $n$ observations — can underflow to 0.0 long before overflow matters. For example, $10^{-300} \times 10^{-300} = 0.0$ in double precision, even though the exact product is $10^{-600}$. The universal fix is log-space arithmetic.
- **Catastrophic cancellation.** Subtracting nearly equal quantities amplifies relative error. The formula $1 - \cos(x)$ for small $x$ loses precision below $|x| \sim 10^{-8}$; the stable form $2\sin^2(x/2)$ does not.
- **Order of operations.** Summation error grows with the number of terms and the condition of the sum; compensated (Kahan) summation achieves error independent of $n$ for simple loops, and pairwise summation in NumPy achieves $O(\log n)$ error growth. For large $n$ sums — e.g., $\sum_i x_i^2$ in a regression with $n \sim 10^6$ — these details matter at the level of the last digits of reported standard errors.
- **Discrete representations.** Integers above $2^{53}$ are not exactly representable; factorials overflow double precision at $n = 171$ ($171! \approx 1.24 \times 10^{309}$). Log-gamma functions exist precisely because combinatorial quantities exceed the floating-point range.

The extended-precision alternatives — `long double` on x86 (80-bit, ~18–19 digits), quadruple precision (`__float128`, ~34 digits), and arbitrary-precision libraries (MPFR, mpmath) — are available but slower and poorly supported across platforms; portable statistical code should be designed to work in double precision with stable algorithms rather than rely on higher precision [ESTABLISHED].

## 3. Numerical Evaluation of Probability Functions

Statistical computation reduces, at its core, to evaluating distributions and their inverses. The building blocks:

- **Log-gamma and its derivatives.** $\log \Gamma(x)$ for $x > 0$ is computed by Lanczos-type approximations (e.g., the 9-term Lanczos approximation used in Cephes/`lgamma`, accurate to near machine precision over the whole positive real line) or by Stirling expansions with Bernoulli-number corrections for large $x$. The digamma/trigamma functions $\psi, \psi'$ follow by recurrence and series.
- **Incomplete gamma and beta.** The regularized functions $P(a,x)$ and $I_x(a,b)$ are computed by continued fractions (Lentz's algorithm) for the appropriate parameter regimes and by series expansion otherwise — the standard Numerical Recipes strategy, implemented in Cephes, Boost, and SciPy (`scipy.special.gammainc`, `betainc`). Choosing the wrong branch degrades accuracy or convergence.
- **Normal and Student-$t$ CDFs.** The error function $\mathrm{erf}$ is approximated by rational Chebyshev polynomials (Cephes `ndtr`); the $t$ CDF integrates the density or uses the incomplete beta relation $F_t(x;\nu) = I_{\nu/(\nu+x^2)}(\nu/2, 1/2)$ for $x<0$ with symmetry for $x>0$.
- **Quantile (inverse CDF) functions.** Inverse normal CDF uses rational approximations (Acklam's algorithm, ~1e-9 relative accuracy in double precision); inverse-$t$ and inverse-$\chi^2$ reduce to root-finding on the forward CDF or to beta quantiles.
- **Tail probabilities.** For extreme quantiles, direct evaluation of $1 - \Phi(x)$ suffers cancellation; algorithms return $\log \Phi(-|x|)$ directly via Mills-ratio asymptotics and continued fractions, which is essential for extreme-value p-values and large-deviation tail bounds.

Every one of these is a small numerical-analysis project; the statistical user needs to know that `pchisq(1e8, 1)` and `1 - pchisq(1e8, 1)` can differ in the last digits, and that high-quality libraries (Cephes, Boost, Apache Commons Math) are preferred over hand-rolled expansions [ESTABLISHED].

## 4. Stable Reformulations: A Worked Example

The principle of "compute what is stable, not what is written down" governs likelihood work. Consider the normal-theory log-likelihood for $n$ observations with unknown mean and variance:

$$\ell(\mu, \sigma^2) = -\frac{n}{2}\log(2\pi) - \frac{n}{2}\log \sigma^2 - \frac{1}{2\sigma^2}\sum_{i=1}^n (x_i - \mu)^2.$$

Two numerical issues arise. First, $\sum (x_i - \mu)^2$ can be computed stably by first centering on a provisional location $\bar x$: write $d_i = x_i - \bar x$, then $\sum (x_i - \mu)^2 = \sum (d_i - (\mu - \bar x))^2 = S_d - 2(\mu-\bar x)\sum d_i + n(\mu - \bar x)^2$, where $S_d = \sum d_i^2$. Since $\sum d_i = 0$ up to rounding, this reduces to $S_d + n(\mu - \bar x)^2$ — accurate even when $\mu$ differs from the data scale by many orders of magnitude. Second, profile likelihoods and likelihood-ratio statistics should accumulate $2\Delta\ell$ directly rather than exponentiating to likelihoods and dividing, because $\exp(-800) = 0$ while $\ell_1 - \ell_0 = -800$ is representable.

A second example: the binomial log-PMF $\log \binom{n}{k} + k\log p + (n-k)\log(1-p)$ is computed via `lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1)`; the naive factorial form overflows for $n \ge 171$ and loses precision far earlier. Similarly, the Poisson log-PMF $k\log\lambda - \lambda - \lgamma(k+1)$ handles $k = 10^6$ routinely. These are not pedantic points: entire fields (phylogenetics, genomics) rely on log-space likelihoods over sequences of length $10^5$.

## 5. Matrix Computations

Most estimators are matrix operations: $\hat\beta = (X'X)^{-1}X'y$, the hat matrix $H = X(X'X)^{-1}X'$, covariance $\hat\Sigma = \hat\beta' \hat\beta$, eigen-decompositions for PCA, Cholesky factorizations for Gaussian likelihoods.

- **Condition number.** The condition number $\kappa(A) = \|A\|\,\|A^{-1}\|$ bounds relative error amplification: $\mathrm{fl}(Ax)$ has relative error roughly $\kappa(A)\,u$ where $u \approx 1.1\times10^{-16}$. Centering and scaling predictors before forming $X'X$ reduces $\kappa$ dramatically — a regression with intercept and predictor centered at $10^6$ is numerically singular until recentered.
- **Cholesky vs. QR vs. SVD.** For least squares, QR decomposition of $X$ is backward stable and preferred to normal equations, which square the condition number ($\kappa(X'X) = \kappa(X)^2$). For covariance matrices that may be near-singular, eigendecomposition with eigenvalue truncation or the SVD are the stable choices; modern libraries (LAPACK/BLAS, Eigen, Armadillo) implement all of these with blocked algorithms.
- **Sparse and structured matrices.** Spatial statistics (GMRF precision matrices, Chapter 51), hierarchical models, and graph-structured data produce sparse precision matrices where $X'X$-style dense algebra is wasteful or impossible. Sparse Cholesky with fill-reducing orderings (AMD, METIS) is the workhorse of INLA and large Gaussian-Markov-model computation [ESTABLISHED].
- **Iterative solvers.** Conjugate gradient and Krylov methods solve $Ax=b$ for large sparse positive-definite systems without forming $A^{-1}$; they underpin gradient-based Gaussian-process and state-space computations.

## 6. Automatic Differentiation

Gradient-based inference — MLE via Newton–Raphson, MAP via L-BFGS, HMC/NUTS (Chapter 63), deep-learning-based models — requires derivatives of complicated log-densities. **Automatic differentiation (AD)** computes exact derivatives (to machine precision) by applying the chain rule to the elementary operations recorded in the computation graph, in either forward mode (one output, many inputs) or reverse mode (one output — e.g., a scalar loss — and many inputs, at cost $\sim$ a small multiple of the forward pass) [ESTABLISHED].

Frameworks: the Stan Math library, PyTorch/TensorFlow autograd, JAX (`jax.grad`, `jax.jacfwd`), and Julia's ForwardDiff/ReverseDiff. For statistical models the practical consequence is that hand-derived gradients are no longer the bottleneck; correctness of the *model specification* (including Jacobian terms for transformed parameters, Chapter 26) is. AD also enables **algorithmic differentiation** of the entire inference pipeline (implicit differentiation through optimization and MCMC), which underlies simulation-based calibration and certain sensitivity analyses [EMERGING].

## 7. Parallel, Distributed, and Out-of-Core Computation

Three scaling axes matter in practice:

- **Embarrassingly parallel.** Independent likelihood terms across observations allow trivial parallel accumulation of gradients and sufficient statistics; `foreach`/BLAS threading and message-passing (MPI, Spark) distribute this. Bootstrap resamples (Chapter 62) and cross-validation folds are canonical embarrassingly parallel workloads.
- **Memory-bound vs. compute-bound.** Iterative solvers over large sparse systems are memory-bandwidth-bound; GPU acceleration helps dense matrix algebra but is often ineffective for sparse, irregular workloads. Profiling before optimizing is the standing advice.
- **Streaming and out-of-core.** When data exceed RAM, single-pass algorithms (Welford's online variance, reservoir sampling for quantiles, stochastic gradient descent) or disk-backed columnar formats (Arrow/Parquet) are required. Online sufficient statistics matter for national-scale official statistics pipelines (Chapter 72).

Distributed systems introduce a statistical issue beyond engineering: **non-determinism**. Floating-point addition is non-associative, so summation order changes results in the last bits; parallel reductions must specify deterministic orderings when bitwise reproducibility is required [ESTABLISHED].

## 8. Reproducibility, Testing, and Software Engineering

A computed statistic is a scientific claim; its reproducibility requires:

1. **Recorded randomness.** Every RNG-based computation must log the seed and the RNG algorithm/version; seeds are meaningless across library versions because stream implementations change. Modern practice (R `set.seed`, NumPy `SeedSequence`/`PCG64`, Stan's `random_seed`) makes this explicit.
2. **Pinned environments.** `renv`/`packrat` (R), `requirements.txt`/`conda-lock`/Docker images (Python), `Project.toml` manifests (Julia) pin package versions; BLAS/LAPACK backend selection (OpenBLAS threading, MKL) affects numerics at the last-digit level.
3. **Validation against reference implementations.** Statistical functions should be tested against known analytic values, high-precision references (mpmath), or the NIST/StatLib datasets. Property-based tests — e.g., that `pnorm(qnorm(p)) == p` to machine precision, that MLE satisfies the score equation $\nabla\ell = 0$ — catch regressions that example-based tests miss.
4. **Numerical sanity checks in production.** Checks for NaN/Inf, non-finite gradients, negative variances, and Cholesky failures with informative errors are part of the statistical method, not incidental engineering.

The R Open Science / Turing Way reproducibility literature and the "Ten Simple Rules for Reproducible Computational Research" (Sandve et al. 2013, *PLOS Computational Biology*) codify these practices [ESTABLISHED]. The deeper point — that computational details can flip statistical conclusions at borderline significance levels — is increasingly recognized [CONTESTED in magnitude, ESTABLISHED in principle].

## 9. Additional Worked Examples of Numerical Instability

Three further cases illustrate the chapter's principles in statistical contexts beyond the variance example of §4.

**Example 1: the normal CDF at extreme arguments.** Computing $\Phi(-38)$ by evaluating $\frac{1}{2}\mathrm{erfc}(38/\sqrt{2})$ or $1 - \Phi(38)$ in double precision: the latter returns exactly 1.0 (since $\Phi(38)$ rounds to 1), giving $1-\Phi(38) = 0$ — a catastrophic error for tail-probability calculations. The stable approach uses the Mills-ratio asymptotic expansion $\Phi(-x) \approx \varphi(x)/x \cdot (1 - 1/x^2 + 3/x^4 - \cdots)$ for large $x$, or calls a library function that returns the log-CDF directly (`log_ndtr` in SciPy, `pnorm(..., lower.tail=FALSE, log.p=TRUE)` in R). For $x = 38$, $\Phi(-38) \approx 10^{-316}$ — representable only because subnormals extend the range; $\Phi(-40) \approx 10^{-348}$ underflows to 0.0 entirely, so log-space representation is mandatory for extreme-tail inference.

**Example 2: summing many small likelihood terms.** A $p$-dimensional Gaussian log-likelihood accumulates terms like $-\frac{1}{2}\log(2\pi\sigma_j^2) - \frac{(y_j - \mu_j)^2}{2\sigma_j^2}$ over $j=1,\dots,p$. For $p = 10^5$ and typical values, the sum is $O(10^6)$; accumulating in double precision loses about $\log_{10}(10^6) \approx 6$ digits relative to the largest term, leaving ~10 significant digits — usually adequate, but for likelihood-ratio comparisons where differences of $O(1)$ matter, the accumulated rounding error can exceed the signal. Compensated (Kahan) summation reduces error to $O(u)$ regardless of $n$; pairwise summation gives $O(\log n)$ error growth. For critical comparisons, compute the likelihood difference directly rather than differencing two large accumulated sums.

**Example 3: solving the normal equations vs. QR for least squares.** For a regression with $n = 10^4$ observations and a predictor scaled at $x_i \sim 10^6$, forming $X'X$ squares the condition number: if $X$ has $\kappa(X) \approx 10^8$, then $\kappa(X'X) \approx 10^{16}$ — at the edge of double precision, and the Cholesky factorization of $X'X$ may fail or produce garbage coefficients. QR decomposition of $X$ (or SVD) avoids squaring the condition number entirely and is the stable default. Centering and scaling predictors before forming $X'X$ reduces $\kappa$ dramatically, but even perfectly scaled data benefits from QR/SVD for ill-conditioned designs. The `numpy.linalg.lstsq` default (SVD-based) and R's `lm` (QR-based) both implement the stable approach; hand-rolled normal-equations code is a common source of numerical bugs.

## 10. Verification, Interval Arithmetic, and Software Testing

**Verification of numerical code.** Statistical software must be tested against known values, not just checked for plausibility. The standard approaches: (i) test special-function evaluations against high-precision references (mpmath, Mathematica, or published tables); (ii) verify distribution functions satisfy their defining properties (CDF monotonicity, $\Phi(-x) = 1-\Phi(x)$, PDF integrates to 1); (iii) check estimators against closed-form solutions on synthetic data where the truth is known; (iv) use simulation-based calibration (Talts et al. 2018) for Bayesian samplers — generate parameters from the prior, simulate data, run inference, and check that posterior ranks are uniform.

**Interval arithmetic.** For rigorous error bounds, interval arithmetic (e.g., the `interval` package in R, `mpmath.iv` in Python) propagates guaranteed bounds through computations: each operation returns an interval containing all possible results. This is slower but provides certainty that floating-point error cannot flip a conclusion. It is particularly valuable for borderline hypothesis tests, optimization convergence certificates, and verifying that a computed p-value is genuinely below α rather than within rounding error of it.

**Reproducibility infrastructure.** Numerical results depend on software versions: BLAS/LAPACK implementations differ across platforms, RNG streams change between library versions, and compiler optimizations (`-ffast-math`, `-Ofast`) can reorder floating-point operations. Reproducible statistical computing requires: pinned package versions (`renv`, `conda-lock`, `Project.toml`), recorded random seeds, containerized environments (Docker, Apptainer), and documented hardware/OS. The Turing Way and Sandve et al. (2013) codify these practices; journals increasingly require them.

**The deeper lesson.** Numerical analysis is not a software engineering afterthought—it is a statistical prerequisite. A statistically correct estimator computed with an unstable algorithm produces wrong answers with full confidence. The chapter's principles—work in log-space, respect condition numbers, use stable decompositions, verify against references, and record every seed and version—are the computational counterpart of the statistical assumptions that make inference meaningful.

## 11. Synthesis

Computational foundations supply the error budget inside which all later chapters operate. The numerical analyst's warnings — work in log-space, respect condition numbers, use QR not normal equations, prefer continued-fraction special functions over naive expansions, and record every seed and version — are not software trivia but statistical prerequisites. Chapter 62 takes up the generation of the random numbers on which Monte Carlo methods depend; Chapter 63 covers the iterative simulation engines themselves; Chapter 64 treats the optimization and approximate-inference algorithms whose gradients AD now makes cheap.

## Cross-References
- Chapter 2 (Mathematical Prerequisites I — Logic, Sets, Functions, Proof, and Numerical Foundations; STAT-01-002)
- Chapter 3 (Mathematical Prerequisites II — Analysis for Statistics; STAT-01-003)
- Chapter 21 (Statistical Inference Foundations; STAT-06-021)
- Chapter 22 (Point Estimation; STAT-06-022)
- Chapter 57 (Statistical Learning Foundations; STAT-15-057)
- Chapter 62 (Random Number Generation and Monte Carlo Variate Generation; STAT-16-062)
- Chapter 63 (Monte Carlo Integration and Markov Chain Monte Carlo; STAT-16-063)
- Chapter 64 (Computational Optimization and Inference; STAT-16-064)

## References / Further Reading
- Higham, N. J. (2002). *Accuracy and Stability of Numerical Algorithms* (2nd ed.). SIAM. — The standard reference for floating-point error analysis, cancellation, and stable algorithms.
- Press, W. H., Teukolsky, S. A., Vetterling, W. T., & Flannery, B. P. (2007). *Numerical Recipes: The Art of Scientific Computing* (3rd ed.). Cambridge University Press. — Continued fractions, root-finding, and special-function evaluation strategies.
- Cephes Math Library documentation. — Reference implementations of `ndtr`, `igam`, `incbi`, `lgam` used across R/SciPy/Boost.
- Bischof, C., et al. (Eds.) (2008). *Automatic Differentiation: Introduction, Theory, Implementation.* Lecture Notes in Computational Science and Engineering 50. Springer. — AD theory and practice.
- Sandve, G. K., et al. (2013). Ten simple rules for reproducible computational research. *PLOS Computational Biology* 9(10): e1003285.
- Moré, J. J., et al. (1981). Algorithm 699: Analysis of sparsity by row counts for sparse Cholesky factorization. *ACM TOMS* — sparse direct solvers underlying GMRF/INLA computation.
- NIST/SEMATECH e-Handbook of Statistical Methods — numerical accuracy chapters for statistical software validation.
