---
domain_id: STAT-03-008
title: Expectation and Moments
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p03
keywords: [expectation, linearity of expectation, conditional expectation, variance, covariance, correlation, higher moments, skewness, kurtosis, moment generating function, characteristic function, cumulants, Jensen's inequality, law of total variance]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/03_RANDOMNESS_PROPERTIES/CH008_EXPECTATION_AND_MOMENTS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Expectation and Moments

## Abstract

Expectation and moments are the quantitative backbone of probability: they compress an entire distribution into a sequence of summary numbers that govern tail behavior, dependence, limiting laws, and estimator quality. This chapter develops the theory rigorously — the Lebesgue-integral definition of expectation, linearity without independence, conditional expectation as a projection, variance and covariance, higher-order moments (skewness, kurtosis), the moment generating, probability generating, and characteristic functions, cumulants, joint and conditional moments, the law of total variance, and Jensen's inequality — with derivations and worked examples throughout. All results are classical and established; the chapter serves as the computational prerequisite for the inequalities of CH009 and the limit theorems of CH010–CH011.

## Keywords

Expectation, linearity, conditional expectation, variance, covariance, correlation, moments, generating functions, cumulants, Jensen's inequality.

## 1. Expectation: Definition and Elementary Properties

**Definition 1.1 (Expectation).** Let X be a random variable on (Ω, F, P). Its *expectation* (or *mean*) is

  E[X] = ∫_Ω X dP,

the Lebesgue integral of X with respect to P. X is *integrable* if E|X| < ∞. For a discrete variable with pmf p(x), E[X] = Σ_x x·p(x); for a continuous variable with density f, E[X] = ∫ x·f(x) dx; for a general distribution with CDF F, E[X] = ∫₀^∞ P(X > t) dt − ∫₋∞⁰ P(X ≤ t) dt (valid when E|X| < ∞; the "layer-cake" representation). Not every random variable has a finite expectation: the standard Cauchy distribution has undefined mean because ∫ |x| f(x) dx diverges logarithmically.

**Theorem 1.2 (Basic properties).** For integrable X, Y and constants a, b:

- (i) **Positivity/monotonicity:** X ≥ 0 ⇒ E[X] ≥ 0; X ≤ Y ⇒ E[X] ≤ E[Y].
- (ii) **Linearity:** E[aX + bY] = aE[X] + bE[Y] — no independence required.
- (iii) **Constants:** E[c] = c.
- (iv) **Indicator:** E[1_A] = P(A).
- (v) **Change of variable:** for measurable g with g(X) integrable, E[g(X)] = ∫ g(x) dF_X(x); for X ≥ 0, E[X] = ∫₀^∞ (1 − F_X(t)) dt.

Proofs follow from the corresponding properties of the Lebesgue integral (linearity is the linearity of the integral; monotonicity from positivity of the integral of nonnegative functions). Linearity is the single most used fact in applied probability: E[X₁ + ⋯ + Xₙ] = Σ E[Xᵢ] holds for dependent variables, which is why means add under dependence while variances do not.

**Example 1.3 (Linearity under dependence).** Let X ~ Bernoulli(p) and Y = X (perfect dependence). Then E[X + Y] = E[2X] = 2p = E[X] + E[Y] = p + p. Dependence does not affect the sum rule. But Var(X + Y) = Var(2X) = 4p(1−p) ≠ 2p(1−p) = Var(X) + Var(Y); dependence enters at second order.

**Example 1.4 (St. Petersburg paradox).** A casino pays 2^k dollars if the first head occurs on toss k (p(k) = 2^{−k}). The expected payout is Σ_{k≥1} 2^k·2^{−k} = Σ 1 = ∞: expectation is infinite, so no fair price exists in the EV sense — the paradox that motivated utility theory.

**Theorem 1.5 (Expectation of functions of one variable).** If X has mgf M_X(t) = E[e^{tX}] finite on an open interval around 0, then M_X is infinitely differentiable there and E[Xⁿ] = M_X^{(n)}(0). Similarly for the characteristic function φ_X(t) = E[e^{itX}] (always finite, |φ_X(t)| ≤ 1), and the pgf G_X(s) = E[s^X] for nonnegative integer-valued X.

## 2. Conditional Expectation

**Definition 2.1.** Given a sub-σ-algebra G ⊂ F, E[X|G] is the (a.s.-unique) G-measurable random variable satisfying E[Y 1_A] = E[X 1_A] for all A ∈ G. For a random variable Z, E[X|Z] := E[X|σ(Z)]; in density terms, if (X, Z) has joint density p(x, z), then

  E[X|Z = z] = ∫ x·p(x, z) dx / ∫ p(x, z) dx,

the elementary conditional mean, valid for a.e. z.

**Theorem 2.2 (Properties of conditional expectation).**

- (i) **Tower property:** for H ⊂ G ⊂ F, E[E[X|G]|H] = E[X|H]. In particular E[E[X|Z]|W] = E[X|W] when σ(W) ⊂ σ(Z). Taking H = {∅, Ω} gives E[E[X|G]] = E[X].
- (ii) Linearity, monotonicity, conditional Jensen.
- (iii) **Taking out what is known:** if Z is σ(G)-measurable and XZ integrable, E[XZ|G] = Z·E[X|G].
- (iv) **Independence:** if X ⊥ Z, then E[X|Z] = E[X].
- (v) **Best L² predictor:** E[X|G] minimizes E[(X − g)²] over all G-measurable g; it is the orthogonal projection of X onto L²(G).

Property (v) is the precise sense in which conditional expectation is "the best predictor of X given the information in G" — the foundation of regression as conditional mean and of martingale theory.

**Example 2.3 (Conditional expectation of a sum).** Let Sₙ = X₁ + ⋯ + Xₙ with i.i.d. mean μ, and let Fₖ = σ(X₁,…,Xₖ). Then E[Sₙ | Fₖ] = Sₖ + (n−k)μ: the past is known, the future contributes its mean. This is the prototype martingale computation (CH014).

## 3. Variance, Covariance, and Correlation

**Definition 3.1.** For X with finite second moment, Var(X) = E[(X − E[X])²] = E[X²] − (E[X])² ≥ 0; σ_X = √Var(X) is the *standard deviation*. For jointly second-moment variables,

  Cov(X, Y) = E[(X − E[X])(Y − E[Y])] = E[XY] − E[X]E[Y],

and the *correlation coefficient* is ρ(X, Y) = Cov(X,Y)/(σ_X σ_Y) when σ_X, σ_Y > 0.

**Theorem 3.2 (Properties).** Var is nonnegative, Var(c) = 0, Var(aX + b) = a²Var(X); Cov is bilinear and symmetric, Cov(X, X) = Var(X); |Cov(X,Y)| ≤ √(Var(X)Var(Y)) (Cauchy–Schwarz, proved below in §3.3); Var(X + Y) = Var(X) + Var(Y) + 2Cov(X,Y). Iterating,

  Var(Σᵢ Xᵢ) = Σᵢ Var(Xᵢ) + Σᵢ≠ⱼ Cov(Xᵢ, Xⱼ).

Under independence all covariances vanish and Var(Σ Xᵢ) = Σ Var(Xᵢ). Dependence can make variance larger or smaller than the independent sum — negatively correlated variables (e.g., sampling without replacement) reduce variance below independence.

**Definition 3.3 (Correlation bounds and meaning).** |ρ| ≤ 1 with ρ = ±1 iff Y = aX + b a.s. (perfect linear dependence, either sign); ρ = 0 means *uncorrelated*, which is weaker than independence: for jointly normal variables uncorrelated ⇔ independent, but in general independence ⇒ uncorrelated, not conversely. Classic counterexample: X ~ Unif(−1,1), Y = X²: E[XY] = E[X³] = 0, so ρ = 0, yet Y is a deterministic function of X.

**Example 3.4 (Portfolio variance).** For assets with weights wᵢ, return R = Σ wᵢ Rᵢ: Var(R) = Σᵢ wᵢ²σᵢ² + 2Σᵢ<ⱼ wᵢwⱼσᵢσⱼρᵢⱼ. Diversification works because ρᵢⱼ < 1 caps the covariance contribution — the entire mathematical basis of modern portfolio theory.

## 4. Higher Moments, Skewness, and Kurtosis

**Definition 4.1.** The *k-th raw moment* is μ'ₖ = E[Xᵏ]; the *k-th central moment* is μₖ = E[(X − μ)¹... ] = E[(X − EX)^k]. The *standardized* (dimensionless) moments remove scale: the *skewness* is

  γ₁ = μ₃ / μ₂^{3/2} = E[(X−μ)³]/σ³,

and the *kurtosis* is

  γ₂ = μ₄ / μ₂² = E[(X−μ)⁴]/σ⁴,

with *excess kurtosis* γ₂ − 3 often reported instead (the normal distribution has γ₁ = 0, γ₂ = 3).

Interpretation: γ₁ > 0 indicates a right tail (mean > median typically); γ₂ > 3 (leptokurtic) indicates heavy tails relative to the normal — financial returns routinely show γ₁ ≈ −0.5 to 0 and γ₂ ≈ 5–30; γ₂ < 3 (platykurtic) indicates light tails, e.g., uniform (γ₂ = 9/5 = 1.8). Kurtosis does not measure peakedness alone: for fixed variance, high γ₂ can come from tail mass or a sharp peak; it is properly a statement about tail weight combined with peakedness.

**Example 4.2 (Moments of standard distributions).**

- Bernoulli(p): μ = p, σ² = p(1−p), γ₁ = (1−2p)/√(p(1−p)), γ₂ = (1−6p(1−p))/(p(1−p)).
- Exponential(λ): μ = 1/λ, σ² = 1/λ², γ₁ = 2, γ₂ = 9 — always right-skewed, leptokurtic.
- Normal(μ, σ²): all odd central moments vanish, γ₂ = 3.
- Uniform(a,b): μ = (a+b)/2, σ² = (b−a)²/12, γ₁ = 0, γ₂ = 9/5.

**Moment problem warning.** Moments do not always determine a distribution: the lognormal and a certain discrete distribution share all moments yet differ (Heyde's example; Stieltjes moment problem). The characteristic function (§6) does determine the law uniquely — that is why it is preferred when available.

## 5. Joint and Conditional Moments; Law of Total Variance

For a vector X = (X₁,…,Xₙ), the *mean vector* is μ = (E[Xᵢ]) and the *covariance matrix* Σ has entries Σᵢⱼ = Cov(Xᵢ, Xⱼ); Σ is symmetric positive semidefinite since for any a ∈ ℝⁿ, aᵀΣa = Var(aᵀX) ≥ 0.

**Theorem 5.1 (Law of total expectation and variance).** Let Z be any random variable (the "conditioning variable"). Then

  (i) E[X] = E[ E[X | Z] ]   (tower property);
  (ii) Var(X) = E[ Var(X|Z) ] + Var( E[X|Z] ).

Proof of (ii): write X − EX = (X − E[X|Z]) + (E[X|Z] − EX). The two terms are uncorrelated: E[(X − E[X|Z])(E[X|Z] − EX)] = E[(E[X|Z] − EX)·E[X − E[X|Z] | Z]] = 0 since E[X − E[X|Z]|Z] = 0. Hence Var(X) = Var of the sum = E[Var(X|Z)] + Var(E[X|Z]) after applying (i) to each piece. ∎

The decomposition reads: total variance = average within-group variance + variance of group means — the ANOVA identity. It is indispensable for variance components, random-effects models, and understanding how much of an outcome's variability is explained by a covariate.

**Example 5.2 (Mixture variance).** Let X|Θ ~ N(Θ, σ²) with Θ ~ N(μ₀, τ²). Then E[X] = μ₀ and Var(X) = σ² + τ²: within-component plus between-component variance. This is exactly the computation behind why clustered data have larger variance than independence suggests — the intraclass correlation is τ²/(σ² + τ²).

**Higher conditional moments.** Mixed central moments μ_{jk} = E[(X−EX)^j (Y−EY)^k] exist when the corresponding absolute moments do; standardized mixed moments give *coskewness* and *cokurtosis*. For joint moments of n variables, the full moment sequence can be arranged as a tensor; cumulants (§7) provide the additivity property that moments lack.

## 6. Moment Generating Functions

**Definition 6.1.** The *moment generating function* (mgf) of X is M_X(t) = E[e^{tX}], defined for t in the set where it is finite — always an interval containing 0 (since M_X(0) = 1 and M_X is convex where finite). When finite on an open interval around 0, M_X determines the distribution uniquely.

**Theorem 6.2 (Properties).**

- M_{aX+b}(t) = e^{bt} M_X(at).
- **Sum of independent variables:** M_{X+Y}(t) = M_X(t)M_Y(t) for independent X, Y (more generally, independent ⇒ mgfs multiply; the converse fails in general but holds when one mgf exists in a neighborhood of 0).
- **Derivatives:** M_X^{(n)}(0) = E[Xⁿ] provided a neighborhood of 0 is in the domain; hence moments are read off by differentiating.
- **Tail bound (Chernoff-ready):** P(X ≥ a) ≤ e^{−ta} M_X(t) for t > 0 — the seed of all Chernoff bounds (CH009).

**Example 6.3 (Deriving distributions from mgfs).** If X ~ Bin(n, p), M_X(t) = (1 − p + pe^t)ⁿ by independence of Bernoulli summands; differentiating at 0 gives E[X] = np, Var = np(1−p). For X ~ N(μ, σ²), completing the square in the Gaussian integral gives M_X(t) = exp(μt + σ²t²/2) — the generating function from which all Gaussian moments follow: E[X²] = M''(0) = σ² + μ², E[(X−μ)³] = 0.

**Caveat.** M_X may fail to exist on any interval: the lognormal mgf is infinite for all t > 0 (its right tail is too heavy). This motivates the characteristic function.

## 7. Characteristic Functions and Cumulants

**Definition 7.1.** The *characteristic function* (cf) is φ_X(t) = E[e^{itX}], t ∈ ℝ. It always exists (|e^{itX}| = 1), is continuous, positive definite, φ_X(0) = 1, and — crucially — *uniquely determines the distribution*: φ_X = φ_Y ⇒ X =ᵈ Y (Lévy's inversion / uniqueness theorem). It is the Fourier transform of the law.

**Theorem 7.2 (Properties).** φ_{aX+b}(t) = e^{ibt} φ_X(at); independent sums: φ_{X+Y} = φ_X·φ_Y (no domain restrictions — this is why cf's are preferred for CLT proofs); φ_{−X}(t) = conj(φ_X(t)); if E|X|ⁿ < ∞ then φ_X is n-times differentiable and E[Xⁿ] = (−i)ⁿ φ_X^{(n)}(0).

**Cumulants.** Define the *cumulant generating function* K_X(t) = log M_X(t) (when defined near 0). The *n-th cumulant* κₙ is the n-th derivative of K at 0: κₙ = K^{(n)}(0). Cumulants satisfy *additivity*: for independent X, Y, κₙ(X+Y) = κₙ(X) + κₙ(Y), because K_{X+Y} = K_X + K_Y — the property moments lack (Var is the first instance: κ₂ = μ₂). The first three cumulants are κ₁ = μ, κ₂ = σ², κ₃ = μ₃; the standardized third cumulant is the skewness γ₁ = κ₃/κ₂^{3/2}. Higher cumulants of the normal law vanish beyond κ₂ — cumulants are the natural coordinates in which "Gaussian" means "only first two nonzero."

**Example 7.3.** For X ~ Poisson(λ): M_X(t) = exp(λ(e^t − 1)), so K_X(t) = λ(e^t − 1), and κₙ = λ for all n ≥ 1 — the Poisson law has all cumulants equal to λ, a fact used in Edgeworth expansions and in testing Poissonness.

## 8. Jensen's Inequality

**Theorem 8.1 (Jensen).** Let φ be convex on an interval I and X a random variable with values in I and E|X| < ∞. Then E[φ(X)] ≥ φ(E[X]); strict unless φ is affine on the support of X or X is a.s. constant. For concave φ the inequality reverses.

Proof for the differentiable case: convexity gives φ(x) ≥ φ(μ) + φ'(μ)(x − μ) with μ = E[X]; taking expectations, the linear term vanishes and E[φ(X)] ≥ φ(μ). The general case follows by supporting-hyperplane arguments (a subgradient exists at every interior point of a convex function's domain).

**Corollaries.** (i) E[X²] ≥ (EX)², i.e., Var ≥ 0. (ii) For p ≥ 1, (E|X|ᵖ)^{1/p} is nondecreasing in p — the Lᵖ norm hierarchy; in particular E|X|² ≥ (E|X|)². (iii) φ(x) = e^x gives e^{E[X]} ≤ E[e^X] — used in bounding mgfs. (iv) φ(x) = x log x (x > 0) yields the *information inequality*: for probability vectors p, q, Σ pᵢ log(pᵢ/qᵢ) ≥ 0 — the nonnegativity of KL divergence, which is Jensen applied to −log (concave ⇒ reversed). (v) AM–GM: for nonnegative xᵢ, (Πxᵢ)^{1/n} ≤ (1/n)Σxᵢ — Jensen on log. Jensen's inequality is the single inequality from which most "the mean of a convex function exceeds the function of the mean" results in statistics flow — including why plug-in estimators of convex functionals are biased upward, and why the arithmetic mean exceeds the geometric mean.

**Example 8.2 (Convexity bias).** Estimating σ² by the plug-in s² = (1/n)Σ(Xᵢ − X̄)² is fine, but estimating σ⁴ by s⁴ overestimates E[σ⁴] since x ↦ x² is convex — Jensen quantifies exactly this direction of bias.

## 9. Probability Generating Functions and Mixed Variables

For nonnegative integer-valued X, the *probability generating function* G_X(s) = E[s^X] = Σₖ pₖ sᵏ exists for |s| ≤ 1 (finite since it's a power series with coefficients summing to 1). It satisfies G_X(1) = 1, G'_X(1) = E[X], G''_X(1) = E[X(X−1)], and G_{X+Y} = G_X G_Y for independent summands — combinatorially, convolution of pmfs corresponds to multiplication of pgfs, which is how the binomial pmf is derived from Bernoulli pgfs (1 − p + ps)ⁿ and the negative-binomial pgf (q/(1 − ps))^r. G_X also encodes factorial moments: E[(X)_k] = G^{(k)}(1), and P(X = k) = G^{(k)}(0)/k!.

For variables that are neither purely discrete nor continuous (mixed distributions — e.g., insurance claims with a mass at 0 plus a continuous severity), the general definition E[g(X)] = ∫ g(x) dF_X(x) with respect to the Lebesgue–Stieltjes measure dF handles all cases uniformly; the three decomposition pieces (atoms, density, singular continuous) of F contribute additively to every moment.

## 10. Synthesis: How the Pieces Fit

Expectation is the first moment and the anchor of the theory: linearity makes sums tractable without independence assumptions. The second moment measures spread and, through covariance, dependence; higher moments encode asymmetry and tail weight. Generating functions (M_X, φ_X, G_X, K_X) package the entire moment sequence into a single analytic object with multiplicativity under convolution — the algebraic engine behind stability, CLT, and infinitely divisible distributions. Cumulants restore additivity and isolate the Gaussian case. Conditional expectation upgrades all of this to a filtration-indexed calculus. Jensen's inequality governs when means of nonlinear functions exceed functions of means — the origin of many biases and bounds. These tools feed directly into CH009 (inequalities built from moments and mgfs), CH010 (LLN/CLT, which are statements about convergence of means and standardized sums), and CH011 (delta method and extreme-value limits, which use mgf/tail expansions).

## Cross-References

- Chapter CH005 (Axiomatic Probability; STAT-02-005) — events, independence, conditional probability foundations
- Chapter CH007 (Random Variables; STAT-02-007) — CDF/PMF/PDF formalism used here
- Chapter CH009 (Inequalities and Probabilistic Bounds; STAT-03-009) — Markov, Chebyshev, Chernoff bounds built from these moments
- Chapter CH010 (Convergence and Limit Theorems I; STAT-03-010) — LLN and CLT as convergence of empirical means
- Chapter CH014 (Conditional Expectation and Martingales; STAT-04-014) — conditional expectation in depth
- Part VI chapters on estimation (STAT-06) — moments as population quantities estimated by sample moments
- Part XVII chapters on information theory (STAT-17) — Jensen underlies KL divergence and entropy inequalities

## References / Further Reading

- Durrett, R. (2019). *Probability: Theory and Examples*, 5th ed. Cambridge University Press. — moments, mgf/cf/cumulants, conditional expectation.
- Grimmett, G. R. and Stirzaker, D. R. (2001). *Probability and Random Processes*, 3rd ed. Oxford University Press. — accessible treatment with many worked examples.
- Casella, G. and Berger, R. L. (2002). *Statistical Inference*, 2nd ed. Duxbury. — moments from the estimation viewpoint.
- van der Vaart, A. W. (1998). *Asymptotic Statistics*. Cambridge. — cumulants and Edgeworth-type expansions.
- Feller, W. (1968). *An Introduction to Probability Theory and Its Applications*, Vol. I, 3rd ed. Wiley. — classical moment and generating-function theory.
- Billingsley, P. (1995). *Probability and Measure*, 3rd ed. Wiley. — conditional expectation as projection.
