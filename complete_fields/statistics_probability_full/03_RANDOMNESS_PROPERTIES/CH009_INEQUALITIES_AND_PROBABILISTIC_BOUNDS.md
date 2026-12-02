---
domain_id: STAT-03-009
title: Inequalities and Probabilistic Bounds
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p03
keywords: [Markov inequality, Chebyshev inequality, Cauchy-Schwarz, Holder inequality, Minkowski inequality, union bound, Chernoff bound, Hoeffding inequality, Bernstein inequality, McDiarmid inequality, Azuma-Hoeffding, concentration of measure, tail bounds]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/03_RANDOMNESS_PROPERTIES/CH009_INEQUALITIES_AND_PROBABILISTIC_BOUNDS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Inequalities and Probabilistic Bounds

## Abstract

Inequalities convert moment information into tail probabilities: they are the tools that turn "we know the mean and variance" into "the probability of an extreme deviation is at most this number," without any distributional assumption. This chapter develops the classical moment inequalities (Markov, Chebyshev, Lyapunov, Jensen restated), the functional-analysis inequalities (Cauchy–Schwarz, Hölder, Minkowski, AM–GM), the union bound and its refinements, and then the modern concentration inequalities — Chernoff, Hoeffding, Bernstein, McDiarmid, Azuma–Hoeffding — that underlie sample-size calculations, confidence bounds, randomized algorithm analysis, and high-dimensional statistics. Each result is stated with hypotheses, proved or proof-sketched, and illustrated. All material is established theory.

## Keywords

Markov inequality, Chebyshev inequality, Cauchy–Schwarz, Hölder, union bound, Chernoff bound, Hoeffding inequality, Bernstein inequality, McDiarmid inequality, Azuma–Hoeffding, concentration of measure.

## 1. Moment Inequalities: Markov and Chebyshev

**Theorem 1.1 (Markov's inequality).** If X ≥ 0 and a > 0, then P(X ≥ a) ≤ E[X]/a. Proof: a·P(X ≥ a) = a·E[1_{X≥a}] ≤ E[X·1_{X≥a}] ≤ E[X]. ∎

Markov's inequality is assumption-free beyond nonnegativity; it is weak (it cannot distinguish a distribution concentrated near 0 from one with rare huge values) but it is the raw material from which everything else is built — Chebyshev is Markov applied to (X − μ)².

**Theorem 1.2 (Chebyshev's inequality).** If E[X] = μ and Var(X) = σ² < ∞, then for any k > 0,

  P(|X − μ| ≥ kσ) ≤ 1/k²,   equivalently   P(|X − μ| ≥ a) ≤ σ²/a².

Proof: (X − μ)² ≥ 0, so Markov gives P((X−μ)² ≥ a²) ≤ E[(X−μ)²]/a² = σ²/a². ∎

The inequality is distribution-free and remarkably general, but the 1/k² rate is often pessimistic: for k = 3 it gives P ≤ 1/9 ≈ 0.111 even though most distributions satisfy far smaller tail probabilities — the gap between Chebyshev and truth is exactly what concentration inequalities exploit.

**Theorem 1.3 (Lyapunov / moment tail bounds).** If E|X|ᵖ < ∞ for p ≥ 1, then P(|X| ≥ a) ≤ E|X|ᵖ/aᵖ. Proof: aᵖ·1_{|X|≥a} ≤ |X|ᵖ. Chebyshev is the p = 2 case applied to X − μ; Markov the p = 1 case. Higher moments yield sharper bounds when available: knowing E|X − μ|⁴ bounds kurtosis-type tails as P(|X−μ| ≥ a) ≤ μ₄/a⁴.

**Example 1.4 (Chebyshev in practice).** For a sample mean X̄ₙ of i.i.d. variables with variance σ², Var(X̄ₙ) = σ²/n, so P(|X̄ₙ − μ| ≥ ε) ≤ σ²/(nε²) — Chebyshev already gives a weak law of large numbers with rate O(1/n). The CLT will replace the polynomial bound with exponential decay (CH010).

## 2. Functional Inequalities

These are deterministic inequalities between integrals/sums that recur throughout probability and statistics.

**Theorem 2.1 (Cauchy–Schwarz).** For random variables X, Y with E[X²], E[Y²] < ∞, |E[XY]| ≤ √(E[X²]E[Y²]), with equality iff X and Y are a.s. proportional. Proof: for any t, E[(X + tY)²] ≥ 0; the discriminant of this quadratic in t must be nonpositive. Equivalently, E[XY] = ⟨X, Y⟩ is an inner product on L² and the inequality is the Cauchy–Schwarz inequality for inner-product spaces. Consequence: |Cov(X,Y)| ≤ σ_X σ_Y, i.e., |ρ| ≤ 1, since Cov(X,Y) = E[(X−μ_X)(Y−μ_Y)] and σ_X² = E[(X−μ_X)²].

**Theorem 2.2 (Hölder's inequality).** If 1/p + 1/q = 1 (p, q > 1, conjugate exponents), then E|XY| ≤ (E|X|ᵖ)^{1/p}(E|Y|ᵖ)^{1/q}. Proof: Young's inequality xy ≤ xᵖ/p + yᵖ/q applied pointwise to |X|/‖X‖ₚ and |Y|/‖Y‖_q, then integrate. Cauchy–Schwarz is p = q = 2.

**Theorem 2.3 (Minkowski's inequality).** For p ≥ 1, (E|X + Y|ᵖ)^{1/p} ≤ (E|X|ᵖ)^{1/p} + (E|Y|ᵖ)^{1/p}. Proof: expand |X+Y|ᵖ, apply Hölder with conjugates p and p/(p−1) to cross terms, and use induction/iteration — the triangle inequality for the Lᵖ norm, making (Lᵖ, ‖·‖ₚ) a normed space.

**Theorem 2.4 (Lyapunov's inequality).** For 0 < r < s, (E|X|ʳ)^{1/r} ≤ (E|X|ˢ)^{1/s}. Proof: apply Jensen to φ(x) = x^{s/r} (convex for s > r) at x = |X|ʳ. This is the monotonicity of Lᵖ norms: variance bounds imply higher moments blow up at least as fast.

**Theorem 2.5 (Power mean / AM–GM).** For nonnegative x₁,…,xₙ, (Π xᵢ)^{1/n} ≤ (1/n)Σxᵢ; more generally power means are nondecreasing in the exponent. Proof: Jensen on the concave log (or convex x ↦ xᵖ).

**Theorem 2.6 (Bonferroni / union bound).** For events A₁,…,Aₙ, P(⋃ᵢ Aᵢ) ≤ Σᵢ P(Aᵢ) — immediate from countable subadditivity of probability (Boole's inequality). The *first Bonferroni inequality* is P(⋃Aᵢ) ≥ ΣP(Aᵢ) − Σ_{i<j} P(Aᵢ∩Aⱼ), the inclusion–exclusion truncation; all odd truncations give lower bounds, all even truncations upper bounds. Under independence with small probabilities, the union bound is nearly tight (Poisson clumping heuristic): if events are rare and weakly dependent, P(at least one) ≈ 1 − Π(1 − pᵢ) ≤ Σpᵢ.

## 3. Chernoff Bounds: Exponential Tail Inequalities

The idea, due to Herman Chernoff (1952), is to optimize a one-sided exponential bound. For any t > 0 and any event {X ≥ a} with X real-valued,

  P(X ≥ a) = P(e^{tX} ≥ e^{ta}) ≤ e^{−ta} E[e^{tX}] = e^{−ta} M_X(t),

by Markov applied to the nonnegative variable e^{tX}. Minimizing over t gives the *Chernoff bound* P(X ≥ a) ≤ inf_{t>0} e^{−ta}M_X(t). The bound is exponentially small when the mgf exists in a neighborhood of 0 — it exploits the full mgf, not just low moments. The lower tail uses t < 0: P(X ≤ a) ≤ e^{−ta}M_X(t) for t < 0.

**Worked derivation (sum of i.i.d. Bernoulli).** Let Sₙ = Σᵢ₌₁ⁿ Xᵢ, Xᵢ ~ Bernoulli(p) independent, μ = np. Then M_{Sₙ}(t) = (1 − p + peᵗ)ⁿ. Writing q = 1 − p and using 1 − p + peᵗ = q·(1 + (p/q)(eᵗ − 1)) ≤ q·exp((p/q)(eᵗ − 1)) ≤ exp(p(eᵗ − 1)/q)·... — the clean route: peᵗ + q ≤ exp(p(eᵗ−1)) since peᵗ + q = 1 + p(eᵗ − 1) ≤ exp(p(eᵗ−1)). Hence M_{Sₙ}(t) ≤ exp(np(eᵗ − 1)) and

  P(Sₙ ≥ np + na) ≤ exp(−n[t(np + na)/n ... ]) → optimize t: setting derivative to zero gives eᵗ = (p+ a)/(p)·(q/(q−a))... In the standard form with δ = a/p: for 0 < δ < 1,

  P(Sₙ ≥ (1+δ)np) ≤ [ e^δ / (1+δ)^{1+δ} ]^{np} ≤ exp(−npδ²/3)   for 0 < δ ≤ 1,

  P(Sₙ ≤ (1−δ)np) ≤ exp(−npδ²/2).

These are the multiplicative Chernoff bounds (see Mitzenmacher–Upfal, *Probability and Computing*, for the full derivation); the simplified quadratic forms follow from log(1+δ) ≥ δ − δ²/3-type estimates.

**Why exponential bounds matter.** Chebyshev gives P(|X̄ₙ − μ| ≥ ε) = O(1/n); Chernoff-type bounds give O(e^{−cnε²}) — the difference between "variance shrinks" and "deviation is exponentially unlikely," which is what makes Monte Carlo error control and randomized algorithm guarantees possible.

## 4. Hoeffding's Inequality

**Theorem 4.1 (Hoeffding 1963).** Let X₁,…,Xₙ be independent with Xᵢ ∈ [aᵢ, bᵢ] a.s., and Sₙ = ΣXᵢ, E[Sₙ] = Σμᵢ. Then for t > 0,

  P(Sₙ − E[Sₙ] ≥ t) ≤ exp( −2t² / Σᵢ(bᵢ − aᵢ)² ),

and the same bound holds for P(E[Sₙ] − Sₙ ≥ t); hence P(|Sₙ − E[Sₙ]| ≥ t) ≤ 2 exp(−2t²/Σ(bᵢ−aᵢ)²).

Proof: by independence it suffices to bound M_{Xᵢ}(s) for centered Xᵢ ∈ [−cᵢ, cᵢ]. The key lemma: for X ∈ [a,b] with mean μ, E[e^{s(X−μ)}] ≤ e^{s²(b−a)²/8}. Proof of lemma: e^{sx} is convex, so on [a−μ, b−μ] the function is bounded by the chord through the endpoints; writing u = (x − a)/(b − a), E[e^{s(X−μ)}] ≤ ((b−μ)e^{s(a−μ)} + (μ−a)e^{s(b−μ)})/(b−a); with p = (μ−a)/(b−a), this becomes e^{−spL}(1−p + pe^{sL}) with L = b−a; using 1 − p + pe^{sL} ≤ exp(p(e^{sL}−1))·e^{...} — the standard simplification: log[(1−p)e^{−spL} + p e^{s(1−p)L}] ≤ s²L²/8, proved by noting the exponent is a convex function of s vanishing at 0 with second derivative ≤ L²/4 at 0, then applying Hoeffding's lemma that E[e^{sY}] ≤ e^{s²(b−a)²/8} for mean-zero Y ∈ [a,b] via convexity of e^{sx} and the elementary inequality (e^u − 1 − u)/u²-type bounds. Summing the n mgf bounds and applying Markov/Chernoff with optimization over s yields the stated bound. (Full details in Hoeffding 1963, *JASA* 58:13–30.)

**Corollary 4.2 (sample mean of bounded variables).** If Xᵢ ∈ [0,1] i.i.d., P(|X̄ₙ − μ| ≥ ε) ≤ 2e^{−2nε²}. For general ranges, replace ε by ε/(b−a).

Hoeffding's inequality needs only boundedness — no variance assumption — and the exponent 2 is optimal up to constants for bounded summands. It is the workhorse of randomized algorithms, A/B testing sample-size formulas, and uniform convergence bounds (VC theory, CH015 of Part XV).

## 5. Bernstein, Bennett, and Bousquet Inequalities

Boundedness is often unrealistic; *variance-aware* bounds exploit small variances.

**Theorem 5.1 (Bernstein's inequality).** Let X₁,…,Xₙ be independent, centered (E[Xᵢ] = 0), with |Xᵢ| ≤ M a.s., and let v = Σᵢ E[Xᵢ²] (total variance). Then for t > 0,

  P(Σᵢ Xᵢ ≥ t) ≤ exp( − t² / (2v + (2/3)Mt) ).

Proof: expand E[e^{sXᵢ}] using e^x ≤ 1 + x + x²·(e^{sx₀}−1−sx₀)/(sx₀)²-type bound; for |x| ≤ M and sM ≤ 1, E[e^{sXᵢ}] ≤ exp(s²E[Xᵢ²]·g(sM)) with g(u) = 2(e^u − 1 − u)/u² ≤ 2/(1 − u/3)... Standard form: log M_{Xᵢ}(s) ≤ s²E[Xᵢ²]/(2(1 − sM/3)). Summing, applying Chernoff and optimizing s yields the bound. (Bernstein 1924; see also Boucheron–Lugosi–Massart *Concentration Inequalities*, §2.8.)

Bernstein interpolates: for t ≪ v/M the bound is ≈ exp(−t²/(2v)) — sub-Gaussian with variance proxy v; for large t it degrades to exp(−3t/(2M)) — exponential tail governed by the bound M. This captures the true behavior of sums of bounded heavy-tailed variables.

**Bennett's inequality** replaces the variance term by Σ E[φ(Xᵢ)] with φ(x) = (1+x)log(1+x) − x, giving sharper constants for Poisson-like tails. **Bousquet's inequality** extends Bernstein to functions of independent variables with bounded differences (empirical processes), foundational in statistics.

## 6. McDiarmid's Inequality and Bounded Differences

**Definition 6.1 (Bounded differences).** A function f: 𝒳ⁿ → ℝ has the *bounded differences property* with constants c₁,…,cₙ if changing coordinate i alone changes f by at most cᵢ: sup_x |f(x) − f(x')| ≤ cᵢ whenever x, x' differ only in coordinate i.

**Theorem 6.2 (McDiarmid 1989).** If X₁,…,Xₙ are independent and f has bounded differences cᵢ, then for t > 0,

  P( f(X) − E[f(X)] ≥ t ) ≤ exp( −2t² / Σᵢ cᵢ² ),

with the two-sided version having factor 2. Proof: the Doob martingale Mₖ = E[f(X)|X₁,…,Xₖ] has differences bounded by cₖ (since changing Xₖ changes f by at most cₖ, and conditional expectations preserve the bound), so the Azuma–Hoeffding inequality of §7 applies.

McDiarmid's inequality is extraordinarily general: it applies to any function of independent inputs — U-statistics, graph functionals, empirical risk, combinatorial optimization values — requiring only that the function be stable under single-coordinate perturbation. The constants cᵢ quantify *influence*; functions with small influences concentrate sharply. This is the modern workhorse behind generalization bounds in learning theory.

**Example 6.3.** For the sample mean f = (1/n)ΣXᵢ of [0,1] variables, cᵢ = 1/n and McDiarmid recovers Hoeffding: Σcᵢ² = 1/n gives exp(−2nt²). For the maximum f = maxᵢ Xᵢ of independent variables, changing one coordinate can change f arbitrarily — bounded differences fail unless coordinates are bounded, illustrating the property is about sensitivity, not the function's complexity.

## 7. Azuma–Hoeffding and Martingale Concentration

**Definition 7.1.** A sequence M₀, M₁,… is a *martingale* w.r.t. filtration {Fₖ} if E[Mₖ|Fₖ₋₁] = Mₖ₋₁ and Mₖ is Fₖ-measurable. A *martingale difference sequence* has E[Dₖ|Fₖ₋₁] = 0.

**Theorem 7.2 (Azuma–Hoeffding 1960).** If Mₖ is a martingale with M₀ = 0 and |Mₖ − Mₖ₋₁| ≤ cₖ a.s., then for t > 0, P(Mₙ ≥ t) ≤ exp(−t²/(2Σcₖ²)), and similarly below; two-sided factor 2. Proof: identical to Hoeffding — each increment's mgf is bounded by e^{s²cₖ²/2} via Hoeffding's lemma applied to the centered increment in [−cₖ, cₖ]; the martingale property makes the product telescope in expectation.

**Freedman's inequality** sharpens this when conditional variances are small: P(Mₙ ≥ t and Σ E[Dₖ²|Fₖ₋₁] ≤ v) ≤ exp(−t²/(2(v + Mt/3))) for |Dₖ| ≤ M. These martingale inequalities underpin sequential analysis, online learning regret bounds, and the analysis of stochastic approximation algorithms (Part XVI).

## 8. Concentration of Measure: Beyond Sums

**Theorem 8.1 (Lipschitz concentration on the cube).** If f: {0,1}ⁿ → ℝ is L-Lipschitz in Hamming distance (|f(x) − f(y)| ≤ L·d_H(x,y)), then f(X) for uniform X concentrates: P(|f − Ef| ≥ t) ≤ 2e^{−2t²/(nL²)}. More generally on product spaces with bounded coordinate effects, sub-Gaussian concentration holds with variance proxy Σ cᵢ²/4-type constants — a special case of McDiarmid.

**Gaussian concentration.** If Z ~ N(0, Iₙ) and f is L-Lipschitz, then f(Z) is sub-Gaussian: P(|f − Ef| ≥ t) ≤ 2e^{−t²/(2L²)} (Tsirelson–Ibragimov–Sudakov / Gaussian isoperimetry). This is the engine of high-dimensional statistics: norms, eigenvalues, and M-estimators of Gaussian data concentrate because they are Lipschitz functions of the data.

**The concentration phenomenon.** In high dimensions, most reasonable functions of many weakly dependent variables are nearly constant — measure concentrates near a median/sphere. The isoperimetric content: among all sets of given measure on the sphere or Gaussian space, spherical caps minimize boundary measure; equivalently, 1-Lipschitz functions have sub-Gaussian tails. Applications range from compressed sensing (RIP of random matrices) to spin glasses and to the analysis of neural network generalization.

## 9. Information-Theoretic Bounds

**Theorem 9.1 (Chernoff–Stein / data-processing style bounds).** For testing H₀: P vs H₁: Q, the best exponential decay rate of the Type-II error at fixed Type-I is the KL divergence D(P‖Q) (Chernoff–Stein lemma). The *Chernoff information* C(P,Q) = max_{0≤λ≤1} −log ∫ p^λ q^{1−λ} governs the optimal Bayesian error exponent for equal priors: P(error) ≈ e^{−nC}.

**Theorem 9.2 (Fano's inequality).** For estimating a random variable Θ taking m values from observations with error probability Pₑ: H(Θ|X) ≤ h(Pₑ) + Pₑ log(m−1), where h is binary entropy. This converts estimation error into information: it yields minimax lower bounds throughout statistics (Le Cam's method, Fano method — see Part XVII on information theory).

**Theorem 9.3 (Cramér's theorem / large deviations).** For i.i.d. Xᵢ with cumulant generating function Λ(t) = log E[e^{tX}] finite near 0, P(X̄ₙ ≥ a) ≈ exp(−n·I(a)) where I(a) = sup_t {ta − Λ(t)} is the *rate function* (Fenchel–Legendre transform of Λ). The Chernoff bound is the non-asymptotic version; Cramér's theorem gives the exact exponential rate — large deviations theory (Dembo–Zeitouni, *Large Deviations Techniques and Applications*).

**Pinsker's inequality**: TV(P,Q) ≤ √(D(P‖Q)/2) — total variation controlled by KL divergence; **transportation-cost inequalities** (Talagrand) bound Wasserstein distances by KL — all are information-theoretic concentration statements.

## 10. Additional Bounds and Refinements

A few further inequalities recur in specialized settings.

**Cantelli's one-sided Chebyshev.** For any real X with mean μ and variance σ² and any a > 0, P(X − μ ≥ a) ≤ σ²/(σ² + a²) — a strict improvement over Chebyshev for one-sided deviations, proved by applying Markov to (X − μ + c)² with the optimal shift c = σ²/a. The two-sided version remains 1/k².

**Paley–Zygmund inequality.** For X ≥ 0 with finite second moment, P(X > θE[X]) ≥ (1−θ)²(E[X])²/E[X²] for 0 < θ < 1. Proof: write E[X] = E[X1_{X≤θEX}] + E[X1_{X>θEX}] ≤ θEX + √(E[X²]P(X>θEX)) by Cauchy–Schwarz on the second term; solve for the probability. This is the standard tool for showing a nonnegative statistic is *not* too small with non-negligible probability — used in second-moment proofs of LLN-type results and in anti-concentration arguments.

**Efron–Stein inequality.** For f(X₁,…,Xₙ) a function of independent variables, Var(f) ≤ (1/2)Σᵢ E[(f − f⁽ⁱ⁾)²] where f⁽ⁱ⁾ replaces Xᵢ by an independent copy. This is a *variance* bound, not a tail bound, but it is the variance-side counterpart of McDiarmid: the same bounded-differences constants control spread. It underlies modern analyses of U-statistics and of stability of estimators.

**Bennett/Bernstein refinements.** Bennett's inequality replaces the quadratic mgf bound by the exact Bennett function h(u) = (1+u)log(1+u) − u, giving P(ΣXᵢ ≥ t) ≤ exp(−v·h(t/v)) for bounded summands — asymptotically sharp for Poisson tails. For sums of independent *sub-exponential* variables (those with ψ₁ norm finite, e.g., |X| tails decaying like e^{−cx}), Bernstein-type bounds with variance proxy apply even without boundedness — the modern "sub-exponential" concentration framework (Vershynin, *High-Dimensional Probability*, §2.8).

**Log-Sobolev and transport inequalities.** Stronger than concentration, functional inequalities like the log-Sobolev inequality (Gross) imply Gaussian concentration and control entropy decay of Markov chains; Talagrand's transportation inequality T₂ relates Wasserstein distance to KL divergence and yields dimension-free Gaussian concentration. These are advanced tools (see Ledoux, *The Concentration of Measure Phenomenon*) used in spin systems, mixing-time analysis, and sampling theory.

## 11. Worked Example: Choosing n for a Mean Estimate

Suppose we estimate the mean response of a bounded metric X ∈ [0,1] and want P(|X̄ₙ − μ| ≥ 0.05) ≤ 0.05. Chebyshev with worst-case variance σ² ≤ 1/4 gives n ≥ 1/(4·0.05²·0.05) = 20,000. Hoeffding gives 2e^{−2n·0.0025} ≤ 0.05 ⇒ n ≥ log(40)/(0.005) ≈ 738 — a 27-fold reduction, illustrating the gap between moment bounds and exponential bounds. If X is sub-Gaussian with variance proxy σ², the sharp bound n ≥ σ²log(40)/(2·0.05²·...) applies — the practical content of concentration inequalities is exactly this kind of sample-size arithmetic.

## 12. Conclusion / Synthesis

The inequality hierarchy is: Markov (one moment, nonnegative variables) → Lyapunov/Chebyshev (p-th moments) → Jensen/Cauchy–Schwarz/Hölder (integral inequalities) → union bound (events) → Chernoff (mgf optimization) → Hoeffding/Bernstein (bounded/independent sums) → McDiarmid/Azuma (functions of independent inputs / martingales) → concentration of measure (geometry of high dimensions) → information-theoretic bounds (KL, Fano, large deviations). Each layer assumes more structure and buys a stronger conclusion. These bounds are not merely technical: they are the quantitative content of "how much data do we need," the justification of confidence statements under minimal assumptions, and the foundation of the LLN/CLT proofs in CH010 — where Chebyshev gives weak convergence and exponential inequalities give rates.

## Cross-References

- Chapter CH008 (Expectation and Moments; STAT-03-008) — moments, mgfs, Jensen from which these inequalities derive
- Chapter CH010 (Convergence and Limit Theorems I; STAT-03-010) — LLN/CLT proofs use Chebyshev and mgf bounds
- Chapter CH011 (Convergence and Limit Theorems II; STAT-03-011) — Berry–Esseen quantifies CLT rate; extreme-value theory uses tail bounds
- Part XV statistical learning (STAT-15) — McDiarmid underlies generalization bounds; VC theory
- Part XVI computational statistics (STAT-16) — Monte Carlo error via Hoeffding/Chernoff; concentration in randomized algorithms
- Part XVII information theory (STAT-17) — KL, Fano, Chernoff information, large deviations

## References / Further Reading

- Durrett, R. (2019). *Probability: Theory and Examples*, 5th ed. Cambridge. — Chernoff/Hoeffding derivations and large deviations intro.
- Boucheron, S., Lugosi, G., and Massart, P. (2013). *Concentration Inequalities: A Nonasymptotic Theory of Independence*. Oxford. — modern comprehensive treatment.
- Mitzenmacher, M. and Upfal, E. (2017). *Probability and Computing*, 2nd ed. Cambridge. — Chernoff bounds with full derivations.
- McDiarmid, C. (1989). "On the method of bounded differences." *Surveys in Combinatorics*, LMS Lecture Notes 141, 148–188.
- Hoeffding, W. (1963). "Probability inequalities for sums of bounded random variables." *JASA* 58:13–30.
- Vershynin, R. (2018). *High-Dimensional Probability*. Cambridge. — modern treatment incl. Gaussian concentration.
- Dembo, A. and Zeitouni, O. (1998). *Large Deviations Techniques and Applications*. Springer.
