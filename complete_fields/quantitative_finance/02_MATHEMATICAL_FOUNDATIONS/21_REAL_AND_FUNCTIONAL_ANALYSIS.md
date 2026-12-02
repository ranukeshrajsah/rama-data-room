---
title: Real Analysis and Functional Analysis for Quantitative Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/02_MATHEMATICAL_FOUNDATIONS/21_REAL_AND_FUNCTIONAL_ANALYSIS.md
document_type: document
last_reviewed: 2026-11-30
---
# Real Analysis and Functional Analysis for Quantitative Finance

## 1. Introduction

Real analysis provides the rigorous substrate on which all of mathematical finance rests: limits justify the continuous-time idealization of markets; completeness of metric spaces guarantees that numerical algorithms converge; compactness arguments underpin existence of optima in portfolio problems; and the Lebesgue integral gives meaning to expectations of unbounded payoffs. Functional analysis extends these ideas to infinite-dimensional spaces — the natural habitat of stochastic processes, random fields, and curve-valued models. This document covers the parts of real and functional analysis that a quantitative researcher actually uses: metric and normed spaces, completeness and compactness, modes of convergence of functions and measures, the Lebesgue integral and its convergence theorems, Lp spaces and Hilbert space methods, operators and spectral theory, weak convergence of measures and the portmanteau theorem, and the specific infinite-dimensional constructions (cylindrical Wiener processes, reproducing kernel Hilbert spaces, Sobolev spaces) that appear in term-structure and volatility-surface models.

## 2. Metric Spaces, Norms, and Completeness

### 2.1 Metric Spaces

A **metric space** $(X, d)$ is a set equipped with a distance $d : X \times X \to [0,\infty)$ satisfying positivity ($d(x,y) = 0 \iff x = y$), symmetry, and the triangle inequality $d(x,z) \le d(x,y) + d(y,z)$. Convergence, Cauchy sequences, open/closed sets, continuity, compactness, and connectedness are all defined metrically. The spaces encountered in finance include $\mathbb{R}^n$ with Euclidean or sup norm, $C([0,T])$ of continuous paths with uniform norm $\|f\|_\infty = \sup_t |f(t)|$, $D([0,T])$ of càdlàg paths with the Skorokhod metric, $L^p$ spaces of integrable functions, and spaces of measures with the Wasserstein or Prokhorov metrics.

A sequence $(x_n)$ is **Cauchy** if $d(x_n, x_m) \to 0$ as $n,m \to \infty$; a space is **complete** if every Cauchy sequence converges. Completeness is what makes iterative algorithms well-defined: gradient descent, fixed-point iteration, and Picard iteration for ODEs/SDEs all produce Cauchy sequences whose limits exist only in complete spaces.

### 2.2 Normed Spaces

A **normed space** $(V, \|\cdot\|)$ is a vector space with a norm $\|x\| \ge 0$ satisfying $\|\alpha x\| = |\alpha|\|x\|$ and the triangle inequality. The induced metric is $d(x,y) = \|x - y\|$. Key examples: $\mathbb{R}^n$ with $\|x\|_p = (\sum |x_i|^p)^{1/p}$ for $p \in [1,\infty]$; $C(K)$ with sup norm (Banach space by Weierstrass); $L^p(\mu)$ with $\|f\|_p = (\int |f|^p d\mu)^{1/p}$; $\ell^p$ sequence spaces. A **Banach space** is a complete normed space; a **Hilbert space** is a complete inner-product space.

Equivalence of norms in finite dimensions (all norms on $\mathbb{R}^n$ are equivalent) fails in infinite dimensions — a fact exploited constantly in PDE theory and in the study of ill-posed inverse problems (option calibration from sparse option quotes is severely ill-posed because the forward map is compact).

### 2.3 Compactness

A set $K$ in a metric space is **compact** if every open cover has a finite subcover, equivalently (in metric spaces) every sequence has a convergent subsequence. In $\mathbb{R}^n$ compactness equals closed and bounded (**Heine–Borel**); in infinite dimensions this fails — the unit ball of an infinite-dimensional normed space is never compact (Riesz's theorem). Compactness is nevertheless obtained via additional structure: **Arzelà–Ascoli** gives compactness in $C(K)$ for uniformly bounded, equicontinuous families; **Rellich–Kondrachov** gives compact embeddings of Sobolev spaces into lower-order spaces. In probability, **Prokhorov's theorem** says tightness of a family of measures is equivalent to relative compactness in the weak topology — the foundation of weak-convergence arguments for empirical measures, Monte Carlo estimators, and discretized models.

### 2.4 Completeness Constructions

The completion of a metric space fills in Cauchy sequences that have no limit: $\mathbb{Q}$ completes to $\mathbb{R}$, continuous functions complete to $L^p$, simple functions complete to measurable functions. The Lebesgue integral is defined precisely by completing the integral on simple functions — the same pattern used to construct stochastic integrals (Itô integral as $L^2$-limit of simple predictable integrands) and rough-path integrals.

## 3. Sequences, Series, and Modes of Convergence

### 3.1 Pointwise, Uniform, and Dominated Convergence

Let $f_n : E \to \mathbb{R}$ be measurable functions. Convergence notions:

- **Pointwise**: $f_n(x) \to f(x)$ for each $x$.
- **Uniform**: $\sup_x |f_n(x) - f(x)| \to 0$ — the strongest mode; preserves continuity, allows termwise differentiation under conditions, and is the mode in which the Weierstrass approximation theorem and Fourier series partial sums are studied.
- **$L^p$ convergence**: $\int |f_n - f|^p d\mu \to 0$.
- **Almost everywhere (a.e.)**: convergence except on a null set.

The **monotone convergence theorem** (MCT): if $0 \le f_n \uparrow f$ a.e., then $\int f_n \to \int f$ — no integrability hypothesis needed. The **dominated convergence theorem** (DCT): if $f_n \to f$ a.e., $|f_n| \le g$ with $g$ integrable, then $\int f_n \to \int f$. The **Fatou lemma**: $\int \liminf f_n \le \liminf \int f_n$ for nonnegative $f_n$. These three theorems are the workhorses of every interchange of limit and expectation in finance: pricing as $\mathbb{E}[\text{payoff}]$ under approximation, passage to continuous-time limits, and stability of risk measures all rely on them. A classic failure mode — convergence in probability without domination — is exactly what goes wrong when approximating unbounded payoffs (e.g., digital options approximated by call spreads) without uniform integrability.

### 3.2 Uniform Convergence and Series

The **Weierstrass M-test**: if $|f_n(x)| \le M_n$ with $\sum M_n < \infty$, then $\sum f_n$ converges uniformly and absolutely. This justifies termwise integration/differentiation of power series, Fourier series, and characteristic-function expansions (Gil-Pelaez inversion). **Abel's and Dirichlet's tests** govern conditional convergence of series like $\sum (-1)^n/n$ (conditionally convergent — order matters, a cautionary analogy for conditionally convergent integrals and for the non-uniqueness of Fourier expansions at discontinuities, the **Gibbs phenomenon**).

### 3.3 Equicontinuity and Arzelà–Ascoli

A family $\mathcal{F} \subset C(K)$ is **equicontinuous** at $x$ if for every $\epsilon$ there is $\delta$ such that $|f(x) - f(y)| < \epsilon$ for all $f \in \mathcal{F}$ and $d(x,y) < \delta$; uniformly equicontinuous on compact $K$. **Arzelà–Ascoli**: a subset of $C(K)$ is relatively compact iff it is uniformly bounded and equicontinuous. This is the analytic engine behind: existence of optimal trading strategies in the space of continuous paths, compactness of sets of martingale measures, and the proof that the space of probability measures on path space with bounded modulus of continuity is tight — the same modulus-of-continuity estimate used in Kolmogorov–Čentsov.

## 4. The Lebesgue Integral and Measure-Theoretic Probability

### 4.1 From Riemann to Lebesgue

The Riemann integral partitions the domain; the Lebesgue integral partitions the range. For a nonnegative measurable $f$, define simple approximations $\sum a_i \mathbf{1}_{A_i}$ and set $\int f\,d\mu = \sup \int s\,d\mu$ over simple $s \le f$. The Lebesgue integral handles functions with singularities (e.g., $x^{-1/2}$ on $[0,1]$), unbounded domains, and limits of functions far more robustly than Riemann. Expectation $\mathbb{E}[X] = \int_\Omega X\,d\mathbb{P}$ is a Lebesgue integral; $L^p$ spaces $L^p(\Omega, \mathcal{F}, \mathbb{P})$ are Banach spaces (Hilbert for $p=2$) that contain the random variables with finite $p$-th moments — the natural habitat of payoffs and portfolios.

### 4.2 $L^p$ Spaces and Inequalities

$L^p(\mu)$ with norm $\|f\|_p = (\int |f|^p d\mu)^{1/p}$ is complete for $1 \le p \le \infty$ (with $\|f\|_\infty = \operatorname{ess\,sup}|f|$). $L^2$ is a Hilbert space with inner product $\langle f,g\rangle = \int f\bar g\,d\mu$; the Riesz representation theorem identifies its dual with itself, and orthogonal projection onto closed subspaces exists — the basis of $L^2$ hedging theory (projection of the payoff onto the space of attainable claims gives the variance-optimal hedge). Key inequalities:

- **Hölder**: $\int |fg| \le \|f\|_p \|g\|_q$ for $1/p + 1/q = 1$.
- **Minkowski**: $\|f+g\|_p \le \|f\|_p + \|g\|_p$ (triangle inequality for $L^p$).
- **Jensen**: for convex $\phi$, $\phi(\int f) \le \int \phi(f)$ when $\mu$ is a probability — the basis of every convexity argument in risk measures, utility theory, and no-arbitrage (a convex combination of payoffs is worth less than... precisely: $\mathbb{E}\phi(X) \ge \phi(\mathbb{E}X)$).
- **Cauchy–Schwarz**: $|\langle f,g\rangle| \le \|f\|_2\|g\|_2$ — the $L^2$ case of Hölder, used in covariance bounds and variance estimates.

The **layer-cake representation** $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > t)\,dt$ for nonnegative $X$, and more generally $\mathbb{E}[\phi(X)] = \phi(0) + \int_0^\infty \phi'(t)\mathbb{P}(X > t)dt$, converts expectations into integrals of tail probabilities — the computational basis of expected-shortfall calculations and of the **stop-loss transform** in actuarial and option pricing (Carr–Madan spanning: any twice-differentiable payoff is a portfolio of calls/puts plus a linear position).

## 5. Hilbert Spaces and Spectral Theory

### 5.1 Inner Product Spaces

An **inner product space** is a vector space with $\langle \cdot, \cdot \rangle$ linear in the first argument, conjugate-symmetric, and positive definite. Completeness makes it a **Hilbert space** $H$. Examples: $\mathbb{R}^n$ and $\mathbb{C}^n$ with the dot product; $L^2(\mu)$; $\ell^2$; Sobolev spaces $H^s$; the Cameron–Martin space of Brownian motion. The **Cauchy–Schwarz** and **parallelogram** identities, orthogonal complements $H = V \oplus V^\perp$, and the **projection theorem** ($P_V x$ exists uniquely, characterized by $x - P_V x \perp V$) are the elementary but indispensable tools.

### 5.2 Orthonormal Bases and Fourier Analysis in Hilbert Space

Every separable Hilbert space has a countable orthonormal basis $(e_k)$, giving the Parseval identity $\|x\|^2 = \sum_k |\langle x, e_k\rangle|^2$ and the expansion $x = \sum_k \langle x,e_k\rangle e_k$. In $L^2([0,2\pi])$ the basis $\{e^{ikx}\}$ gives Fourier series; in $L^2(\mathbb{R})$ the Fourier transform is unitary (Plancherel). In the space of square-integrable random variables $L^2(\Omega)$, orthogonality is uncorrelatedness — the Hilbert-space structure of $L^2(\Omega)$ is exactly the covariance geometry of finance: the space of zero-mean square-integrable claims is a Hilbert space, and mean-variance portfolio theory is orthogonal projection onto the span of asset payoffs (the **mutual fund theorem** of Hansen–Jagannathan is a projection theorem). The **Karhunen–Loève expansion** of a Gaussian process is the spectral decomposition of its covariance operator — an eigenfunction expansion in the RKHS associated with the covariance kernel.

### 5.3 Bounded Linear Operators and the Spectral Theorem

A **bounded linear operator** $T : H \to H$ has norm $\|T\| = \sup_{\|x\|=1}\|Tx\| < \infty$. The **adjoint** $T^*$ is defined by $\langle Tx, y\rangle = \langle x, T^*y\rangle$; $T$ is **self-adjoint** if $T = T^*$, **unitary** if $T^*T = I$, **positive** if $\langle Tx,x\rangle \ge 0$. The **spectral theorem** for compact self-adjoint operators: $T$ has an orthonormal basis of eigenvectors with real eigenvalues $\lambda_k \to 0$. For bounded self-adjoint operators the spectral theorem gives a projection-valued measure — functional calculus $f(T)$ defined for Borel $f$ — which is how covariance operators, covariance kernels of Gaussian processes, and infinitesimal generators of Markov semigroups are analyzed. Compactness of the covariance operator of a continuous Gaussian process on a compact interval is what makes Karhunen–Loève truncation converge.

The **trace** of a positive operator $\mathrm{tr}(T) = \sum_k \langle Te_k, e_k\rangle$ is basis-independent when finite; trace-class operators have $\sum |\lambda_k| < \infty$. The covariance operator of Brownian motion on $[0,T]$ has eigenvalues $\sim k^{-2}$ (trace finite — Brownian paths are $L^2$); the covariance of white noise has infinite trace (not an $L^2$ process — it lives in distribution space, motivating the **cylindrical Wiener process** formalism). **Hilbert–Schmidt operators** satisfy $\sum \|Te_k\|^2 < \infty$ and form the Hilbert space on which stochastic integration of operator-valued processes is built.

## 6. Weak Convergence of Measures and Probability

### 6.1 Weak (Narrow) Convergence

A sequence of probability measures $\mu_n$ on a metric space $E$ converges **weakly** (or narrowly) to $\mu$, written $\mu_n \Rightarrow \mu$, if $\int f\,d\mu_n \to \int f\,d\mu$ for all bounded continuous $f$. This is convergence of expectations of bounded continuous observables — the right notion for convergence of estimators, Monte Carlo averages, and models. The **portmanteau theorem** gives equivalent formulations: convergence on all bounded Lipschitz $f$; convergence of $\limsup \mu_n(F) \le \mu(F)$ for all closed $F$ (and $\liminf$ for open sets); convergence of distribution functions at continuity points (on $\mathbb{R}$); convergence of characteristic functions.

### 6.2 Prokhorov's Theorem and Tightness

$\{\mu_n\}$ is **tight** if for every $\epsilon > 0$ there is a compact $K$ with $\inf_n \mu_n(K) \ge 1 - \epsilon$. **Prokhorov's theorem**: on a Polish space (complete separable metric space — $\mathbb{R}^n$, $C(K)$, $D([0,T])$ with Skorokhod topology are Polish), a family is relatively compact in the weak topology iff it is tight, and weak limits of tight sequences are probability measures (tightness prevents mass escaping to infinity). The **Skorokhod representation theorem**: weak convergence $\mu_n \Rightarrow \mu$ on a Polish space implies existence of random variables $X_n \sim \mu_n$, $X \sim \mu$ on a common probability space with $X_n \to X$ a.s. This upgrades distributional convergence to pathwise convergence — the justification for "convergence in distribution implies convergence of expectations of bounded continuous functions" used throughout Monte Carlo theory.

### 6.3 Applications in Finance

- **Monte Carlo**: the law of large numbers in the form $\frac{1}{N}\sum f(X_i) \to \mathbb{E}f(X)$ a.s. is weak convergence of empirical measures to the true law; the CLT gives $\sqrt{N}$-rate normal errors; tightness of discretization-error measures justifies strong convergence of Euler schemes.
- **Model limits**: binomial trees $\Rightarrow$ geometric Brownian motion; GARCH discretizations $\Rightarrow$ diffusions; high-frequency returns $\Rightarrow$ Brownian motion under Donsker.
- **Calibration stability**: weak convergence of implied-volatility surfaces under perturbation of model parameters; stability of martingale measures under weak convergence of the underlying (the set of equivalent martingale measures is weakly compact under NFLVR — the Delbaen–Schachermayer theorem).
- **Wasserstein distance**: $W_p(\mu,\nu) = \inf_{\pi \in \Pi(\mu,\nu)} (\int d(x,y)^p d\pi)^{1/p}$ metrizes weak convergence plus convergence of $p$-th moments; it is the natural metric for model risk (distance between physical and risk-neutral measures) and for distributional robustness (Wasserstein balls in distributionally robust optimization).

## 7. Banach Space Theory and Fixed Points

### 7.1 The Banach Fixed-Point Theorem

If $(X,d)$ is complete and $T : X \to X$ is a contraction ($d(Tx,Ty) \le q\,d(x,y)$, $q < 1$), then $T$ has a unique fixed point $x^* = Tx^*$, and iterates $x_{n+1} = Tx_n$ converge geometrically: $d(x_n, x^*) \le q^n d(x_0, x^*)/(1-q)$. Applications: Picard iteration for ODEs (existence/uniqueness of SDE solutions via the Banach fixed point in the space of adapted processes with the $L^2$ norm weighted by $e^{-Kt}$); the Black–Scholes PDE solution as a fixed point of the pricing semigroup; value iteration in dynamic programming (contraction in sup norm when the Bellman operator has discount $< 1$); the contraction mapping proof of existence of solutions to backward SDEs (Pardoux–Peng).

### 7.2 Compact and Continuous Operators

An operator $T : X \to Y$ is **compact** if it maps bounded sets to relatively compact sets. Compact operators on infinite-dimensional spaces have discrete spectra accumulating only at zero — this is why calibration inverse problems are ill-posed: the map from model parameters to observed prices is typically compact, so its inverse is unbounded and small price errors produce large parameter errors. Tikhonov regularization, truncated SVD, and early stopping are the numerical remedies.

### 7.3 Schauder and Leray–Schauder Fixed Points

When contraction fails, the **Schauder fixed-point theorem** gives existence of a fixed point for a continuous map of a compact convex set into itself; the **Leray–Schauder theorem** extends this to noncompact settings with a priori bounds. These are the tools for proving existence of equilibria (Nash, competitive equilibrium) and of solutions to nonlinear PDEs (monotone operator methods) when contraction estimates are unavailable.

## 8. Functional Analysis of Stochastic Processes

### 8.1 The Space of Square-Integrable Claims

Let $L^2(\mathcal{F}_T)$ be the Hilbert space of $\mathcal{F}_T$-measurable square-integrable random variables — the space of contingent claims with finite variance. The subset $L^2(\mathcal{F}_t)$ for $t \le T$ is a closed subspace; the family $(L^2(\mathcal{F}_t))_{t \le T}$ is a **filtration of Hilbert spaces**. The **martingale representation theorem** in Brownian filtration says every $L^2(\mathcal{F}_T)$ claim $H$ decomposes as
$$H = \mathbb{E}[H] + \int_0^T \phi_t\,dW_t, \qquad \phi \in L^2([0,T]\times\Omega),$$
which is precisely the statement that $L^2(\mathcal{F}_T) = \mathbb{R} \oplus \{\text{Itô integrals}\}$ — an orthogonal decomposition because Itô integrals are centered. The integrand $\phi$ is the **hedging strategy**: this is the Hilbert-space proof of the martingale representation theorem underlying complete-market hedging.

### 8.2 Reproducing Kernel Hilbert Spaces

A **reproducing kernel Hilbert space** (RKHS) $\mathcal{H}$ on a set $E$ is a Hilbert space of functions on $E$ where point evaluation is continuous: for each $x \in E$ there is $k_x \in \mathcal{H}$ with $f(x) = \langle f, k_x\rangle$. By the Moore–Aronszajn theorem, every positive-definite kernel $K(x,y)$ defines a unique RKHS with $K(x,\cdot) = k_x$. Examples: the Sobolev space $H^1$ with kernel $K(x,y) = \min(x,y)$ is the Cameron–Martin space of Brownian motion; Gaussian kernels define the RKHS of Gaussian process regression; spline spaces are RKHSs with specific kernels. RKHS methods appear in kernel-based calibration, Gaussian-process surrogates for pricing, and in the analysis of the Cameron–Martin theorem (Girsanov's theorem is precisely the statement that the RKHS Cameron–Martin space controls which measure changes have finite relative entropy).

### 8.3 Sobolev Spaces and Regularity

Sobolev spaces $W^{k,p}(\Omega)$ consist of functions with weak derivatives up to order $k$ in $L^p$. $H^s = W^{s,2}$ is a Hilbert space; $H^1_0$ is the energy space of the Dirichlet Laplacian, on which the heat semigroup acts. Elliptic regularity (solutions of $-\Delta u = f$ gain two derivatives), parabolic regularity (heat equation smooths instantly), and trace theorems ($H^1$ functions have well-defined boundary values in $H^{1/2}$) are the analytic foundations of PDE methods in option pricing — the Black–Scholes equation is uniformly parabolic, so solutions are smooth in the interior and inherit boundary regularity from payoffs. Weak solutions via the Lax–Milgram theorem (coercive bilinear forms on Hilbert spaces) replace classical solutions when payoffs are only $L^2$ or when coefficients are merely measurable — essential for models with nonsmooth payoffs or discontinuous local volatility.

### 8.4 Infinite-Dimensional Stochastic Analysis

For term-structure models the state space is a function space: the forward curve $f(t,\cdot) \in H$ (a Sobolev or weighted $L^2$ space of curves). Stochastic integration requires a **$Q$-Wiener process** — a cylindrical process on $H$ with trace-class covariance $Q$ — or more generally a **cylindrical Wiener process** on a larger space. The stochastic heat equation $du = Au\,dt + \sigma(u)\,dW$ on $H$ has solutions via mild formulation $u(t) = S(t)u_0 + \int_0^t S(t-s)\sigma(u_s)dW_s$ when $A$ generates an analytic semigroup $S(t) = e^{tA}$. These are the mathematical foundations of the **Musiela parametrization** (forward curves as a Hilbert-space-valued diffusion), infinite-dimensional HJM models, and random-field models of volatility surfaces.

## 9. Compactness and Tightness in Function Spaces

Beyond Arzelà–Ascoli, the relevant compactness results are:

- **Kolmogorov–Riesz–Fréchet theorem**: a bounded subset of $L^p$ is relatively compact iff it is equi-integrable (uniformly small tails) and equicontinuous in mean ($\|f(\cdot + h) - f\|_p \to 0$ uniformly). This is how tightness of families of density functions and of empirical measures on function spaces is verified.
- **Dunford–Pettis**: weak compactness in $L^1$ requires uniform integrability — precisely the condition that prevents mass from escaping to infinity in payoff expectations and guarantees stability of risk measures under weak convergence.
- **Alaoglu + separability**: the closed unit ball of a dual space is weak-* compact; on separable spaces weak-* compactness plus metrizability gives sequential compactness — used in existence proofs for optimal portfolios and martingale measures.

## 10. Summary: Which Tools Where

| Finance problem | Analytic tool | Key theorem |
|---|---|---|
| Option price = expectation of payoff | Lebesgue integral, DCT/MCT | Dominated convergence |
| Complete-market hedge | Hilbert-space projection | Martingale representation |
| Calibration inverse problem | Compact operator regularization | Tikhonov / SVD truncation |
| Weak convergence of models | Measure theory on path space | Prokhorov + Skorokhod |
| Term-structure dynamics | Hilbert-space SDE | $Q$-Wiener process |
| Gaussian curve models | Covariance operator spectral theory | Karhunen–Loève |
| Fixed points in pricing/hedging | Banach contraction | Banach fixed-point |
| Convex risk measures | Convex analysis on $L^\infty$ | Fenchel duality (see 26) |

## 11. Further Reading

- Rudin, *Principles of Mathematical Analysis* and *Real and Complex Analysis* — the standard graduate references for metric spaces, Lebesgue integration, and functional analysis.
- Folland, *Real Analysis* — measure theory and $L^p$ spaces with exceptional clarity.
- Conway, *A Course in Functional Analysis* — Banach/Hilbert space theory, spectral theorem, compact operators.
- Brezis, *Functional Analysis, Sobolev Spaces and PDEs* — Sobolev spaces, Lax–Milgram, elliptic theory.
- Da Prato & Zabczyk, *Stochastic Equations in Infinite Dimensions* — cylindrical Wiener processes, SPDEs, curve models.
- Kallenberg, *Foundations of Modern Probability* — weak convergence, Prokhorov, Skorokhod in probabilistic context.
- Billingsley, *Convergence of Probability Measures* — the definitive weak-convergence reference.
- Karatzas & Shreve, *Brownian Motion and Stochastic Calculus* — $L^2$ theory of stochastic integration, martingale representation.

## 12A. Worked Examples and Applications

### 12A.1 $L^2$ Hedging as Orthogonal Projection

In an incomplete market, the set of attainable claims is a closed subspace $\mathcal{A} \subset L^2(\mathcal{F}_T)$ (the closure of stochastic integrals $\int_0^T \phi_t\,dS_t$). The **variance-optimal hedge** of a claim $H$ is $\hat H = P_{\mathcal{A}}H$, the orthogonal projection of $H$ onto $\mathcal{A}$, and the hedging error $H - \hat H$ is orthogonal to every attainable claim: $\mathbb{E}[(H - \hat H)\phi] = 0$ for all strategies $\phi$. This is precisely the statement that the residual risk is uncorrelated with any hedgeable component — the minimum-variance property. The cost of the hedge is $\mathbb{E}[\hat H]$ under the pricing measure (when $\mathcal{A}$ consists of martingale transforms with zero initial cost). The projection characterization gives both existence (closed subspace of Hilbert space) and the explicit formula $\hat H = H - P_{\mathcal{A}^\perp}H$, where $\mathcal{A}^\perp$ contains claims unspanned by traded assets. This is the Hilbert-space foundation of Föllmer–Schweizer quadratic hedging and of the mean-variance hedging literature.

### 12A.2 Compactness of the Black–Scholes Pricing Operator

Consider the map $T : \sigma \mapsto C_{BS}(\sigma)$ sending implied volatility to call price, or more generally the map from a local-volatility surface $\sigma(x,t)$ to the vector of European option prices. The pricing map is a Fredholm integral operator with smooth kernel when payoffs are smoothed; such operators are compact on bounded domains. Compactness means: the image of the unit ball is precompact, eigenvalues accumulate only at zero, and the singular values decay — typically exponentially for analytic kernels, polynomially for finite-smoothness kernels. Consequences for calibration: (i) infinitely many distinct volatility surfaces produce nearly identical price vectors — the null space is large; (ii) regularization is mandatory; (iii) the decay rate of singular values controls achievable accuracy — with $n$ options you cannot resolve features of the surface finer than the $n$-th singular scale. This explains why local-volatility calibration from ~50 strikes is stable only under smoothness penalties (Tikhonov on second derivatives of $\sigma$), and why stochastic-volatility models with 4–6 parameters are preferred for robustness despite less flexibility.

### 12A.3 Tightness of Empirical Measures and the Donsker Invariance Principle

Let $X_1, X_2, \ldots$ be i.i.d. with mean zero, variance $\sigma^2$, and define the scaled partial-sum process $W_n(t) = n^{-1/2}\sum_{i=1}^{\lfloor nt \rfloor} X_i$ on $[0,1]$. The **Donsker invariance principle** states $W_n \Rightarrow W$ in $D([0,1])$ (Skorokhod topology) where $W$ is Brownian motion with variance $\sigma^2 t$. Proof structure: (i) finite-dimensional convergence follows from the multivariate CLT; (ii) tightness follows from moment bounds — $\mathbb{E}|W_n(t) - W_n(s)|^4 \le C|t-s|^2$ uniformly in $n$ (the Kolmogorov criterion applied uniformly), which controls the modulus of continuity and yields tightness by the Aldous–Rebolledo criterion. This is the rigorous justification for modeling high-frequency returns as Brownian motion over short horizons, for the binomial-to-Black–Scholes convergence, and for bootstrap validity: the bootstrap empirical process is tight under the same moment conditions, which is why the bootstrap works for option-price functionals.

### 12A.4 The Cameron–Martin Space and Girsanov's Theorem

The Cameron–Martin space of Brownian motion on $[0,T]$ is
$$\mathcal{H} = \left\{ h(t) = \int_0^t \dot h(s)\,ds : \dot h \in L^2[0,T] \right\}, \qquad \|h\|_\mathcal{H}^2 = \int_0^T \dot h(s)^2\,ds.$$
It consists of absolutely continuous paths with square-integrable derivative — the "smooth directions" in which Brownian paths can be shifted. The **Cameron–Martin theorem** states that for $h \in \mathcal{H}$, the law of $W + h$ is absolutely continuous with respect to Wiener measure, with Radon–Nikodym derivative $\exp(\int_0^T \dot h\,dW - \frac12\|h\|^2)$. **Girsanov's theorem** is the stochastic-process version: if $L$ is a positive martingale with $L_t = \mathcal{E}(\int \theta\,dW)_t = \exp(\int_0^t \theta_s dW_s - \frac12\int_0^t \theta_s^2 ds)$, then under the measure $d\mathbb{Q} = L_T d\mathbb{P}$, the process $W^\mathbb{Q}_t = W_t - \int_0^t \theta_s ds$ is a Brownian motion. The integrability condition $\mathbb{E}[L_T] = 1$ is exactly the condition that the Cameron–Martin shift has finite relative entropy — Novikov's condition $\mathbb{E}[\exp(\frac12\int_0^T \theta_s^2 ds)] < \infty$ is the standard sufficient condition. This RKHS picture explains why only drift changes (absolutely continuous shifts of the mean) are admissible measure changes for Brownian motion: singular shifts (e.g., adding a jump) produce measures singular to Wiener measure — which is why jump risk cannot be hedged away by diffusion trading and why jump models admit arbitrage unless jumps are priced.

### 12A.5 Spectral Decomposition of the Covariance Operator

Let $X_t$ be a centered Gaussian process on $[0,T]$ with continuous covariance kernel $K(s,t) = \mathbb{E}[X_s X_t]$. The associated integral operator $(\mathcal{K}f)(s) = \int_0^T K(s,t) f(t)\,dt$ on $L^2[0,T]$ is compact, self-adjoint, and positive; by the spectral theorem it has eigenvalues $\lambda_1 \ge \lambda_2 \ge \cdots \ge 0$ with $\sum \lambda_k < \infty$ and orthonormal eigenfunctions $\phi_k$. The **Mercer theorem** gives the uniform convergence $K(s,t) = \sum_k \lambda_k \phi_k(s)\phi_k(t)$, and the Karhunen–Loève expansion $X_t = \sum_k \sqrt{\lambda_k} Z_k \phi_k(t)$ converges in $L^2$ and, for continuous kernels with mild conditions, uniformly on compacts a.s. The trace $\sum \lambda_k = \int_0^T K(t,t)\,dt = \int_0^T \mathbb{E}[X_t^2]dt$ equals the integrated variance of the process — for Brownian motion on $[0,1]$, $\sum \lambda_k = \int_0^1 t\,dt = 1/2$. Eigenvalue decay rates govern approximation: for Brownian motion $\lambda_k \sim k^{-2}$ (algebraic, reflecting the $1/2$-Hölder roughness); for the squared-exponential kernel $\lambda_k$ decay exponentially (analytic paths); for Matérn kernels with smoothness parameter $\nu$, $\lambda_k \sim k^{-(2\nu+1)}$ — the spectral signature of path regularity. This is why Gaussian-process regression on yield curves (smooth, exponential eigenvalues) is spectrally efficient while modeling Brownian drivers requires many modes.

## 12B. Key Theorems: Statements and Proof Ideas

### 12B.1 Banach Fixed-Point Theorem

**Statement.** Let $(X,d)$ be a complete metric space and $T : X \to X$ satisfy $d(Tx,Ty) \le q\,d(x,y)$ for some $q < 1$. Then $T$ has a unique fixed point, and $x_n = T^n x_0$ converges to it geometrically.

**Proof.** The iterates form a Cauchy sequence: $d(x_{n+1}, x_n) \le q^n d(x_1, x_0)$, so $d(x_{n+k}, x_n) \le q^n d(x_1,x_0)/(1-q) \to 0$. Completeness gives $x_n \to x^*$; continuity of $T$ gives $Tx^* = \lim Tx_n = \lim x_{n+1} = x^*$. Uniqueness: if $x^*, y^*$ are fixed points, $d(x^*,y^*) = d(Tx^*,Ty^*) \le q\,d(x^*,y^*)$, forcing $d = 0$. Rate: $d(x_n, x^*) \le q^n d(x_0,x^*)/(1-q)$.

**Application to SDEs.** For $dX_t = b(t,X_t)dt + \sigma(t,X_t)dW_t$ with Lipschitz coefficients, define the Picard map $\Phi(X)_t = X_0 + \int_0^t b(s,X_s)ds + \int_0^t \sigma(s,X_s)dW_s$ on the space of adapted processes with norm $\|X\|_K = (\mathbb{E}\sup_{t\le T} e^{-Kt}|X_t|^2)^{1/2}$. For $K$ large enough, $\Phi$ is a contraction with constant $\sqrt{C/K} < 1$; Banach's theorem yields a unique strong solution. This is the standard existence/uniqueness proof for SDEs (Karatzas–Shreve, §5.2).

### 12B.2 Prokhorov's Theorem

**Statement.** Let $\mathcal{P}(E)$ be the space of probability measures on a Polish space $E$ with the weak topology. A family $\Pi \subset \mathcal{P}(E)$ is relatively compact (its closure is compact) iff it is tight: $\forall \epsilon > 0\ \exists$ compact $K \subset E$ with $\inf_{\mu \in \Pi} \mu(K) \ge 1 - \epsilon$.

**Proof idea (necessity).** If $\Pi$ is relatively compact, cover the closure by finitely many balls of radius $1/2$ centered at $\mu_1,\ldots,\mu_m$; choose compacts $K_i$ with $\mu_i(K_i) \ge 1 - \epsilon/2$ and set $K = \bigcup K_i$; then every $\mu$ in a small neighborhood of some $\mu_i$ has $\mu(K) \ge 1 - \epsilon$ by weak continuity.

**Proof idea (sufficiency).** Tightness implies sequential compactness via a diagonal argument: choose a countable convergence-determining class (e.g., bounded Lipschitz functions), extract a subsequence converging on each, use tightness to extend the limit to a probability measure (no mass escapes), and verify countable additivity via tightness. Polishness ensures the weak topology on $\mathcal{P}(E)$ is metrizable (Prokhorov metric) and separable.

### 12B.3 The Spectral Theorem for Compact Self-Adjoint Operators

**Statement.** Let $T : H \to H$ be a compact self-adjoint operator on a Hilbert space $H$. Then $H$ has an orthonormal basis of eigenvectors of $T$, the eigenvalues are real, and the only possible accumulation point is $0$.

**Proof sketch.** Self-adjointness gives $\sup_{\|x\|=1} |\langle Tx,x\rangle| = \|T\|$ and the numerical range is real. The norm $\|T\|$ (or $-\|T\|$) is attained at a unit vector $e_1$ by compactness (the unit sphere is not compact, but the image of the unit ball is relatively compact, and a maximizing sequence has a convergent subsequence in norm). Then $Te_1 = \lambda_1 e_1$ with $|\lambda_1| = \|T\|$. Restrict $T$ to $e_1^\perp$ (invariant since $T$ self-adjoint) and iterate; eigenvalues satisfy $|\lambda_1| \ge |\lambda_2| \ge \cdots \to 0$ because otherwise one could extract an orthonormal sequence $e_k$ with $\|Te_k\| \ge c > 0$, contradicting compactness (the sequence $Te_k$ would have no convergent subsequence). If eigenvectors don't span $H$, the orthogonal complement is a reducing subspace on which $T = 0$, which is absorbed by adding zero-eigenvalue basis vectors.

### 12B.4 Riesz Representation Theorem

**Statement.** Every bounded linear functional $\ell : H \to \mathbb{C}$ on a Hilbert space is represented uniquely as $\ell(x) = \langle x, y\rangle$ for some $y \in H$, with $\|\ell\| = \|y\|$.

**Proof.** $\ker \ell$ is a closed subspace; $H = \ker\ell \oplus (\ker\ell)^\perp$ with $\dim(\ker\ell)^\perp \le 1$. If $\ell \ne 0$, pick unit $z \perp \ker\ell$; then every $x = (x - \frac{\ell(x)}{\ell(z)}z) + \frac{\ell(x)}{\ell(z)}z$ decomposes, and $y = \overline{\ell(z)} z$ gives the representation. This identifies $H^* \cong H$ — the reason $L^2$ hedging is clean and why every square-integrable claim has a unique risk-minimizing hedge in complete markets.

### 12B.5 Lax–Milgram Theorem

**Statement.** Let $H$ be a Hilbert space and $a : H \times H \to \mathbb{R}$ a bilinear form that is continuous ($|a(u,v)| \le M\|u\|\|v\|$) and coercive ($a(u,u) \ge \alpha\|u\|^2$, $\alpha > 0$). Then for every $\ell \in H^*$ there is a unique $u \in H$ with $a(u,v) = \ell(v)$ for all $v \in H$.

**Proof.** By Riesz, $\ell(v) = \langle v, f\rangle$. Define $A : H \to H$ by $\langle Au, v\rangle = a(u,v)$; continuity gives $\|A\| \le M$, coercivity gives $\|Au\| \ge \alpha\|u\|$ (since $\alpha\|u\|^2 \le a(u,u) = \langle Au, u\rangle \le \|Au\|\|u\|$), so $A$ is injective with closed range. If $Au \perp$ range... the range is dense because $\ker A^* = \{0\}$ by the same coercivity applied to $A^*$; hence $A$ is surjective, and $u = A^{-1}f$ solves the problem with $\|u\| \le \|f\|/\alpha$. This is the existence theorem for weak solutions of elliptic PDEs — applied to the stationary Black–Scholes equation and to the Feynman–Kac semigroup generator.

## 12. Exercises and Problems

1. Prove that $L^p(\mu)$ is complete for $1 \le p < \infty$ (Riesz–Fischer theorem) and give a counterexample showing $L^\infty$-convergence does not imply $L^p$ convergence.
2. Show that the unit ball of an infinite-dimensional normed space is not compact, and construct a bounded sequence in $L^2[0,1]$ with no convergent subsequence.
3. Verify the dominated convergence theorem hypotheses fail for $f_n = n\mathbf{1}_{[0,1/n]}$ on $[0,1]$ and compute $\lim \int f_n$ vs. $\int \lim f_n$.
4. Prove the martingale representation theorem for a simple claim $H = h(W_T)$ with $h$ smooth, using Itô's formula, then extend by density.
5. Compute the eigenvalues and eigenfunctions of the covariance operator of Brownian motion on $[0,1]$ and verify $\sum \lambda_k = 1$ (trace = variance at $t=1$).
6. State Prokhorov's theorem and use it to prove tightness of the laws of $N^{-1/2}\sum_{i=1}^N X_i$ for i.i.d. bounded $X_i$.
7. Prove the Banach fixed-point theorem and apply it to show existence of a solution to $dX_t = b(X_t)dt + \sigma dW_t$ with Lipschitz $b,\sigma$.
8. Show that the map $T : L^2 \to L^2$, $(Tf)(x) = \int_0^1 K(x,y)f(y)dy$ with continuous kernel $K$ is compact, and conclude its spectrum is discrete.
9. Verify that the Cameron–Martin space of Brownian motion on $[0,T]$ is $H^1_0([0,T])$ with norm $\|h\|^2 = \int_0^T (h'(t))^2 dt$.
10. Prove Jensen's inequality for a convex $\phi$ and a probability measure, and apply it to show that a convex combination of attainable claims has price at most the combination of prices.
