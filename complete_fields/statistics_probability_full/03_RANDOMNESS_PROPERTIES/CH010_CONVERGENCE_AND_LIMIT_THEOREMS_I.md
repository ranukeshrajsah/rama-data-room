---
domain_id: STAT-03-010
title: Convergence and Limit Theorems I — Modes of Convergence, LLN, CLT
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p03
keywords: [almost sure convergence, convergence in probability, convergence in distribution, Lp convergence, convergence of moments, Slutsky theorem, continuous mapping theorem, portmanteau theorem, law of large numbers, central limit theorem, Lindeberg-Feller, Berry-Esseen, Lyapunov condition]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/03_RANDOMNESS_PROPERTIES/CH010_CONVERGENCE_AND_LIMIT_THEOREMS_I.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Convergence and Limit Theorems I — Modes of Convergence, LLN, CLT

## Abstract

Probability has two kinds of limit theorems: laws of large numbers, which say averages settle down, and central limit theorems, which say standardized averages become Gaussian. Both require a precise vocabulary of convergence — almost sure, in probability, in Lᵖ, in distribution, of moments — whose relationships are subtle and whose interchange is the technical heart of asymptotic statistics. This chapter develops each mode with counterexamples, proves the relationships between them, states and sketches the proofs of the weak and strong LLN, the Lindeberg–Feller and Lyapunov CLT conditions, the multivariate CLT, the Berry–Esseen rate bound, and the tools (Slutsky, continuous mapping, portmanteau) that make convergence usable. The sequel chapter CH011 covers the delta method, functional CLT, and extreme-value limits.

## Keywords

Almost sure convergence, convergence in probability, convergence in distribution, Lᵖ convergence, Slutsky's theorem, continuous mapping theorem, portmanteau theorem, weak/strong law of large numbers, central limit theorem, Lindeberg condition, Berry–Esseen bound.

## 1. Five Modes of Convergence

Let (Xₙ) be random variables on a common probability space and X a limit random variable.

**Definition 1.1.**

- **Almost sure (a.s.) convergence**, Xₙ → X a.s.: P(limₙ Xₙ = X) = 1, i.e., P({ω : Xₙ(ω) → X(ω)}) = 1.
- **Convergence in probability**, Xₙ →ᵖ X: for every ε > 0, limₙ P(|Xₙ − X| > ε) = 0.
- **Convergence in Lᵖ** (p ≥ 1), Xₙ →^{Lᵖ} X: E|Xₙ − X|ᵖ → 0.
- **Convergence in distribution**, Xₙ →ᵈ X: F_{Xₙ}(x) → F_X(x) at every continuity point x of F_X (equivalently E[g(Xₙ)] → E[g(X)] for all bounded continuous g).
- **Convergence of moments:** E[Xₙᵏ] → E[Xᵏ] for each k (requires moments to exist).

Distributional convergence needs only the laws, not a coupling on one space — this is what makes it the workhorse of asymptotics, since the limit is often a convenient distribution (normal, chi-square) regardless of the finite-n law.

**Example 1.2 (Distinguishing the modes).** Let Xₙ = n·1_{Aₙ} where P(Aₙ) = 1/n. Then Xₙ →ᵖ 0 (P(Xₙ > ε) = 1/n → 0) but Xₙ ↛ 0 a.s. if the events are independent infinitely often (Borel–Cantelli: ΣP(Aₙ) = ∞ ⇒ Aₙ occurs infinitely often ⇒ limsup Xₙ = ∞ a.s.). Also E[Xₙ] = 1 ↛ 0: convergence in probability does not imply convergence of means. Conversely, let Xₙ take values n with probability 1/n² and 0 otherwise: ΣP = Σ1/n² < ∞ ⇒ by Borel–Cantelli Xₙ ≠ 0 finitely often ⇒ Xₙ → 0 a.s., yet E[Xₙ] = 1/n → 0 while E[Xₙ²] = n²·1/n² = 1 ↛ 0 — a.s. convergence need not give L² convergence. These examples show every arrow in the hierarchy below can fail.

## 2. The Convergence Hierarchy

**Theorem 2.1 (Implications).**

  Xₙ → X a.s.  ⇒  Xₙ →ᵖ X  ⇒  Xₙ →ᵈ X.
  Xₙ →^{Lᵖ} X  ⇒  Xₙ →ᵖ X  (Markov on |Xₙ−X|ᵖ).
  Xₙ → X a.s. and |Xₙ| ≤ Y ∈ L¹ ⇒ Xₙ →^{L¹} X (dominated convergence).
  Xₙ →ᵖ X and |Xₙ| ≤ Y ∈ Lᵖ ⇒ Xₙ →^{Lᵖ} X.
  Xₙ →ᵈ X does NOT imply convergence in probability unless the limit is a.s. constant (then convergence in distribution *does* imply convergence in probability — Lemma 2.2 below).

Proof of a.s. ⇒ in probability: {|Xₙ − X| > ε i.o.} has probability zero by definition of a.s. convergence (the sequence converges on a set of measure 1, so for each ω in that set eventually |Xₙ(ω) − X(ω)| ≤ ε); convergence of probabilities follows since P(limsup{|Xₙ−X|>ε}) = 0 and P(limsup Aₙ) = lim P(⋃_{k≥n} Aₖ) bounds. In probability ⇒ in distribution is proved via the portmanteau theorem below. ∎

**Lemma 2.2 (Convergence to a constant).** Xₙ →ᵈ c (constant) iff Xₙ →ᵖ c. Proof: for the nontrivial direction use Slutsky or directly: |Xₙ − c| > ε implies convergence in distribution of |Xₙ−c| to 0 forces the probability to 0 since the limit CDF has a jump at 0. ∎

**Counterexample to converse.** Xₙ = (−1)ⁿ deterministic alternation: no convergence at all. Better: X ~ N(0,1) fixed, Xₙ = X + Zₙ with Zₙ ⊥ X taking ±1 each w.p. 1/2: Xₙ →ᵈ X but Xₙ ↛ᵖ X since P(|Xₙ − X| > ε) = 1. The failure is precisely that the limit is non-degenerate — the "noise" Zₙ keeps the sequence wandering without converging on the same space, though its law converges.

**Moment convergence.** Even L¹ convergence plus convergence in distribution does not give E[Xₙ] → E[X] without uniform integrability: Xₙ = n·1_{[0,1/n]} on [0,1] has Xₙ → 0 a.s. and in L¹? E[Xₙ] = 1 ↛ 0, and indeed Xₙ ↛ L¹ (E|Xₙ| = 1). The correct statement: Xₙ →ᵖ X and {|Xₙ|} uniformly integrable ⇒ E[Xₙ] → E[X] and E|Xₙ − X| → 0 (Vitali convergence theorem). Uniform integrability — supₙ E[|Xₙ|1_{|Xₙ|>K}] → 0 as K → ∞ — is the exact condition bridging convergence in probability and convergence of means; it is the hypothesis needed to turn CLT-type distributional convergence into convergence of expectations (e.g., E|Zₙ| → E|Z| = √(2/π) for standardized sums).

## 3. Vitali, Fatou, Monotone, Dominated Convergence

These are the measure-theoretic convergence theorems (see CH013) specialized to expectations:

- **Fatou's lemma:** Xₙ ≥ 0 ⇒ E[liminf Xₙ] ≤ liminf E[Xₙ]. Allows "passing liminf inside" at the cost of inequality.
- **Monotone convergence:** 0 ≤ Xₙ ↑ X a.s. ⇒ E[Xₙ] ↑ E[X].
- **Dominated convergence:** Xₙ → X a.s. and |Xₙ| ≤ Y ∈ L¹ ⇒ E[Xₙ] → E[X].
- **Vitali convergence theorem:** Xₙ → X in probability (or a.s.) iff E|Xₙ − X| → 0 iff (Xₙ → X in probability AND {|Xₙ|} uniformly integrable). The cleanest single criterion for L¹ convergence.

These four results are the rigorous machinery justifying every interchange of limit and expectation in probability — e.g., proving E[X̄ₙ] = μ via dominated convergence when the summands are bounded, or handling unbounded cases via truncation plus uniform integrability.

**Example 3.1 (Truncation argument).** To show E[X̄ₙ] → μ for i.i.d. Xᵢ with E|X| < ∞ but possibly heavy tails: truncate Xᵢ at level M, apply the bounded LLN to the truncated mean, then let M → ∞ using uniform integrability of {|X̄ₙ|} — a standard two-step proof that appears throughout asymptotic statistics.

## 4. Slutsky's Theorem and the Continuous Mapping Theorem

**Theorem 4.1 (Slutsky).** If Xₙ →ᵈ X and Yₙ →ᵖ c (a constant), then (i) Xₙ + Yₙ →ᵈ X + c; (ii) XₙYₙ →ᵈ cX; (iii) Xₙ/Yₙ →ᵈ X/c if c ≠ 0. More generally, if (Xₙ, Yₙ) →ᵈ (X, Y) jointly and Y = c constant, the same conclusions hold. Proof: standard via portmanteau and the fact that convergence in probability to a constant preserves joint convergence (the pair (Xₙ, Yₙ) →ᵈ (X, c) because Yₙ is asymptotically degenerate).

Slutsky is what lets one write "√n(X̄ₙ − μ)/σ →ᵈ N(0,1), and since sₙ →ᵖ σ, √n(X̄ₙ−μ)/sₙ →ᵈ N(0,1)" — replacing unknown parameters by consistent estimators in the denominator. It is used in literally every Wald statistic.

**Theorem 4.2 (Continuous mapping theorem).** If Xₙ →ᵈ X and g is continuous on a set C with P(X ∈ C) = 1, then g(Xₙ) →ᵈ g(X). Proof: portmanteau — for closed F, {g⁻¹(F)} is closed intersected appropriately; handle discontinuity sets of measure zero. Consequences: Xₙ →ᵈ X ⇒ Xₙ² →ᵈ X², e^{Xₙ} →ᵈ e^X, |Xₙ| →ᵈ |X|; and Xₙ →ᵖ c ⇒ g(Xₙ) →ᵖ g(c) for continuous g.

**Example 4.3.** If √n(θ̂ₙ − θ) →ᵈ N(0, σ²) and g(θ) = θ², then √n(g(θ̂ₙ) − g(θ)) does NOT converge to a normal via CMT alone (g is nonlinear — need the delta method, CH011); but g(θ̂ₙ) →ᵖ g(θ) by consistency + CMT, and √n(g(θ̂ₙ)−g(θ)) →ᵈ N(0, [g'(θ)]²σ²) when g'(θ) exists — the delta method.

## 5. The Portmanteau Theorem

**Theorem 5.1 (Portmanteau).** The following are equivalent for random variables Xₙ, X: (i) Xₙ →ᵈ X; (ii) E[g(Xₙ)] → E[g(X)] for all bounded continuous g; (iii) limsupₙ P(Xₙ ∈ F) ≤ P(X ∈ F) for all closed F; (iv) liminfₙ P(Xₙ ∈ G) ≥ P(X ∈ G) for all open G; (v) P(Xₙ ∈ A) → P(X ∈ A) for every Borel set A with P(X ∈ ∂A) = 0 (boundary-null sets). Proof: (i)⇒(ii) is essentially the definition via approximation of bounded continuous functions; (ii)⇒(iii) by approximating 1_F from above by continuous functions (Urysohn-type); (iii)⇔(iv) by complements; (iii)+(iv)⇒(v) by squeezing P(Xₙ ∈ A) between open/closed approximations; (v)⇒(i) since convergence at continuity points of F_X is exactly (v) for A = (−∞, x].

The portmanteau theorem is the master equivalence: it converts distributional convergence into statements about probabilities of sets, expectations of test functions, and weak inequalities on closed/open sets — the three forms used throughout statistics (convergence of CDFs, of expectations, of tail probabilities).

## 6. The Weak Law of Large Numbers

**Theorem 6.1 (Weak LLN, Khinchin).** Let X₁, X₂,… be i.i.d. with E[X₁] = μ < ∞. Then X̄ₙ = (1/n)ΣXᵢ →ᵖ μ.

Proof (Chebyshev, finite variance): Var(X̄ₙ) = σ²/n → 0, so Chebyshev gives P(|X̄ₙ − μ| ≥ ε) ≤ σ²/(nε²) → 0. For merely E|X| < ∞ (possibly infinite variance), truncate at level n and use a refined estimate: write Xᵢ = Xᵢ1_{|Xᵢ|≤n} + Xᵢ1_{|Xᵢ|>n}; the truncated part has mean → μ by dominated convergence and variance o(n) (since E[X²1_{|X|≤n}] = o(n) when E|X| < ∞ — proof: E[X²1_{|X|≤n}] = ∫₀ⁿ 2tP(|X|>t)dt + n²P(|X|>n) = o(n) via tail integrability), so Chebyshev applies to the truncated sum; the remainder has expectation → 0 by dominated convergence. ∎

**General (non-identically distributed) weak LLN.** If Xᵢ independent with uniformly bounded variance (or more generally Var(X̄ₙ) → 0) and E[X̄ₙ] → μ, then X̄ₙ →ᵖ μ by Chebyshev. More generally, for pairwise uncorrelated Xᵢ with (1/n²)ΣVar(Xᵢ) → 0 and (1/n)Σ(EXᵢ − μ) → 0, the same conclusion holds — pairwise uncorrelatedness suffices; full independence is not needed for the weak law.

## 7. The Strong Law of Large Numbers

**Theorem 7.2 (Strong LLN, Kolmogorov).** Let X₁, X₂,… be i.i.d. with E|X₁| < ∞ and E[X₁] = μ. Then X̄ₙ → μ almost surely.

Proof sketch (the standard truncation + subsequence argument):

1. *Truncation.* Replace Xᵢ by Yᵢ = Xᵢ1_{|Xᵢ|≤i} (or a fixed large truncation). Since Σᵢ P(|Xᵢ| > i) = Σᵢ P(|X| > i) ≤ E|X| < ∞ (integral test), Borel–Cantelli gives Xᵢ = Yᵢ for all but finitely many i a.s.; it suffices to prove the SLLN for the truncated sequence.
2. *Variance control.* Var(Ȳₙ) ≤ (1/n²)Σᵢ₌₁ⁿ E[Yᵢ²] where E[Yᵢ²] ≤ E[X²1_{|X|≤i}] = o(i) when E|X| < ∞, so Var(Ȳₙ) ≤ (1/n²)·o(n²) = o(1) — actually one needs the sharper Σ E[Yᵢ²]/i² < ∞ argument: Σᵢ Var(Yᵢ)/i² ≤ Σᵢ E[X²1_{|X|≤i}]/i² < ∞ (Fubini: Σᵢ 1_{i≥|X|}/i² ~ 1/|X|... the computation yields ≤ C·E|X| < ∞).
3. *Subsequence.* Chebyshev gives Σₖ P(|Ȳ_{2^k} − EȲ_{2^k}| > ε) ≤ Σₖ Var(Ȳ_{2^k})/ε² < ∞ since Var(Ȳ_{2^k}) = O(2^{−k})-summable; Borel–Cantelli ⇒ Ȳ_{2^k} → μ a.s. along dyadic subsequence.
4. *Interpolation.* For 2^k ≤ n < 2^{k+1}, Ȳₙ is a weighted average of Ȳ_{2^k} and the block means over (2^k, n]; block means → μ a.s. by the same argument applied to each block; monotonicity/sandwiching gives Ȳₙ → μ a.s.
5. *Debiasing.* E[Ȳₙ] → μ by dominated convergence; the difference Ȳₙ − EȲₙ → 0 a.s. by steps 3–4. ∎

The condition E|X| < ∞ is necessary and sufficient: if E|X| = ∞, then limsup X̄ₙ = +∞ and liminf X̄ₙ = −∞ a.s. (a theorem of Kesten/Feller). The SLLN says the sample path of averages converges — not just in distribution — which is why it underlies almost-sure consistency of estimators and the "frequency = probability" interpretation.

**Non-i.i.d. extensions.** For independent non-identically distributed Xᵢ, Kolmogorov's criterion: if Σᵢ Var(Xᵢ)/i² < ∞ and suitable centering, then (1/n)Σ(Xᵢ − EXᵢ) → 0 a.s. For martingale difference sequences, the martingale SLLN (Chow/Scott) gives a.s. convergence under Σ E|Dᵢ|ᵖ/iᵖ < ∞ conditions — the foundation of stochastic approximation (CH014, CH015).

## 8. The Central Limit Theorem

**Theorem 8.1 (Lindeberg–Feller CLT).** Let X₁, X₂,… be independent with E[Xᵢ] = μᵢ, Var(Xᵢ) = σᵢ², and Sₙ = Σᵢ₌₁ⁿ Xᵢ, sₙ² = Σᵢ₌₁ⁿ σᵢ² → ∞. Then

  (Sₙ − E[Sₙ]) / sₙ →ᵈ N(0, 1)

if and only if the *Lindeberg condition* holds: for every ε > 0,

  (1/sₙ²) Σᵢ₌₁ⁿ E[ (Xᵢ − μᵢ)² 1_{|Xᵢ − μᵢ| > ε sₙ} ] → 0.

The Lindeberg condition says no single summand contributes a non-vanishing fraction of the total variance at scale sₙ — the "no dominant term" condition. *Necessity* (Feller) is the deep half; *sufficiency* is proved by the characteristic-function/Lindeberg swapping argument: write φ of the normalized sum as a product of φ_{Xᵢ−μᵢ}(t/sₙ), expand each factor via Taylor to second order with the Lindeberg condition controlling the remainder, and the product converges to e^{−t²/2} — the cf of N(0,1). Uniqueness of cf's then gives convergence in distribution.

**Corollary 8.2 (i.i.d. case).** For i.i.d. Xᵢ with mean μ and finite variance σ² > 0, √n(X̄ₙ − μ)/σ →ᵈ N(0,1). The Lyapunov condition — existence of δ > 0 with E|X₁ − μ|^{2+δ} < ∞ — implies Lindeberg (Lyapunov's inequality bounds the truncated second moment by sₙ^{−δ}E|X−μ|^{2+δ} → 0), so finite (2+δ)-moment suffices; i.i.d. finite variance is exactly the boundary case where Lindeberg holds automatically since maxᵢ|Xᵢ−μ|/ (σ√n) → 0 a.s. by SLLN applied to |Xᵢ−μ|.

**Multivariate CLT.** For i.i.d. random vectors Xᵢ ∈ ℝᵈ with mean μ and finite covariance matrix Σ (positive definite), √n(X̄ₙ − μ) →ᵈ N_d(0, Σ). Proof: Cramér–Wold device — convergence in distribution of the vector is equivalent to convergence of all linear combinations aᵀX̄ₙ, each of which is a scalar CLT with variance aᵀΣa; the limit's cf is exp(−½tᵀΣt). The Cramér–Wold device (Xₙ →ᵈ X iff aᵀXₙ →ᵈ aᵀX for all a ∈ ℝᵈ) reduces every multivariate distributional question to one-dimensional ones — the single most useful tool in multivariate asymptotics.

**Berry–Esseen theorem.** The CLT comes with a rate: for i.i.d. Xᵢ with E|X−μ|³ = ρ < ∞, sup_x |F_{√n(X̄ₙ−μ)/σ}(x) − Φ(x)| ≤ C·ρ/(σ³√n) with C < 0.5 (best known C ≈ 0.47; Esseen 1942, sharpened by Shevtsova). Without third moments, rates deteriorate (e.g., n^{−1/2}-type replaced by slower functions of the tail). Berry–Esseen quantifies *when* the normal approximation is trustworthy — it is the rigorous basis for the rule of thumb n ≥ 30 in introductory texts, and for Edgeworth corrections when skewness is large (the next term involves the standardized third cumulant κ₃/σ³).

**Example 8.3 (When CLT fails).** For i.i.d. symmetric α-stable summands with tail index α ∈ (0,2) (infinite variance), no normalization by √n yields a Gaussian limit: (Sₙ − median)/n^{1/α} converges to an α-stable law instead — the generalized CLT for domains of attraction (CH011 §extremes). The Lindeberg condition detects exactly this failure: a single huge jump contributes variance ~ n^{2/α}·n^{−1}... the normalized sum retains jumps of order 1.

## 9. Applications and the Role of the Theorems

The LLN justifies frequency interpretations of probability and consistency of sample means; the CLT justifies normal approximations for test statistics, confidence intervals, and the entire frequentist machinery of Part VI. Slutsky + CMT convert CLT statements into statements about estimators with estimated parameters; the portmanteau theorem converts distributional convergence into probability statements. Berry–Esseen warns that "asymptotically normal" is not "normal for n = 30" when skewness is high — a caution that recurs in every applied normal approximation. CH011 develops the refinements (delta method, FCLT) and the extreme-value analogue.

## 10. Conclusion / Synthesis

Convergence modes form a strict hierarchy — a.s. ⇒ in probability ⇒ in distribution, with Lᵖ convergence implying in-probability and (with uniform integrability) convergence of means. The limit theorems are: weak LLN (Chebyshev/truncation, needs only E|X| < ∞), strong LLN (Borel–Cantelli + truncation, same condition, gives pathwise convergence), CLT (Lindeberg's "no dominant term" condition, i.i.d. finite variance being the canonical case), multivariate CLT (Cramér–Wold), and Berry–Esseen (explicit rates). Together they convert "randomness averages out" into precise theorems with rates and conditions — the mathematical foundation on which statistical inference is built. The tools of Slutsky, CMT, and portmanteau are the interface between abstract convergence and applied statements about estimators and test statistics.

## Cross-References

- Chapter CH008 (Expectation and Moments; STAT-03-008) — moments, mgfs, Jensen used throughout
- Chapter CH009 (Inequalities and Probabilistic Bounds; STAT-03-009) — Chebyshev, Chernoff, Hoeffding feed LLN proofs and rates
- Chapter CH011 (Convergence and Limit Theorems II; STAT-03-011) — delta method, functional CLT, extreme-value limits
- Chapter CH013 (Measure-Theoretic Probability; STAT-04-013) — Fatou/monotone/dominated convergence, Vitali theorem
- Chapter CH014 (Conditional Expectation and Martingales; STAT-04-014) — martingale SLLN/CLT
- Part VI statistical inference (STAT-06) — CLT-based Wald tests, MLE asymptotic normality
- Part XII extremes (STAT-12) — extreme-value limit theorems

## References / Further Reading

- Durrett, R. (2019). *Probability: Theory and Examples*, 5th ed. Cambridge. — the standard graduate text; LLN/CLT proofs and counterexamples.
- Billingsley, P. (1999). *Convergence of Probability Measures*, 2nd ed. Wiley. — weak convergence theory, portmanteau, Prohorov.
- van der Vaart, A. W. (1998). *Asymptotic Statistics*. Cambridge. — Slutsky, delta method, MLE asymptotics.
- Grimmett, G. R. and Stirzaker, D. R. (2001). *Probability and Random Processes*, 3rd ed. Oxford. — accessible LLN/CLT treatments.
- Feller, W. (1971). *An Introduction to Probability Theory and Its Applications*, Vol. II, 2nd ed. Wiley. — Lindeberg–Feller necessity, domains of attraction.
- Bhattacharya, R. N. and Rao, R. Ranga (2010). *Normal Approximation and Asymptotic Expansions*. SIAM. — Berry–Esseen and Edgeworth theory.
