---
domain_id: STAT-04-014
title: Conditional Expectation and Martingales
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p4-6
keywords: [martingale, filtration, optional stopping, Doob inequality, martingale convergence, martingale difference, upcrossing]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/04_ADVANCED_PROBABILITY/CH014_CONDITIONAL_EXPECTATION_MARTINGALES.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Conditional Expectation and Martingales

## Abstract

Martingales are the stochastic-process analogue of sequences with zero drift, and conditional expectation is the operator that generates them. This chapter develops conditional expectation as an L² projection and L¹ operator, defines filtrations and martingale/submartingale/supermartingale processes, proves the two fundamental convergence theorems, establishes optional stopping and Doob's maximal and Lᵖ inequalities, develops the martingale difference CLT, and illustrates applications to fair games, Polya urns, and sequential analysis.

## Keywords

Martingale, filtration, conditional expectation, optional stopping, Doob inequality, martingale convergence, martingale difference, upcrossing, uniform integrability.

## 1. Conditional Expectation: Operator Viewpoint

Let (Ω, F, P) be a probability space and G ⊂ F a sub-σ-algebra. For X ∈ L¹(F), E[X|G] is the (a.s.-unique) G-measurable random variable satisfying E[E[X|G] 1_A] = E[X 1_A] for all A ∈ G.

**Properties (recall and sharpen).** (i) Linearity and monotonicity; (ii) tower property: for H ⊂ G ⊂ F, E[E[X|G]|H] = E[X|H]; (iii) conditional Jensen: for convex φ with φ(X) integrable, φ(E[X|G]) ≤ E[φ(X)|G]; (iv) contraction: ‖E[X|G]‖ₚ ≤ ‖X‖ₚ, p ≥ 1; (v) if X is G-measurable and bounded, E[XY|G] = X E[Y|G]; (vi) independence: if σ(X) ⊥ G then E[X|G] = E[X].

**L² projection.** When X ∈ L²(F), E[·|G] is the orthogonal projection of L²(F) onto the closed subspace L²(G): X − E[X|G] ⊥ Y for all Y ∈ L²(G), since E[(X − E[X|G])Y] = 0 follows from the defining property applied to level sets of bounded Y approximated by simple functions. Consequences: Pythagoras E[X²] = E[E[X|G]²] + E[(X − E[X|G])²]; the conditional variance Var(X|G) = E[X²|G] − E[X|G]²; and the *law of total variance* Var(X) = E[Var(X|G)] + Var(E[X|G]).

**L¹ and a.s. existence.** For X ∈ L¹, define the signed measure ν(A) = E[X 1_A] on (Ω, G); ν ≪ P|_G, so Radon–Nikodym gives a G-measurable density = E[X|G]. For general integrable X, approximate by bounded Xₙ = (−n) ∨ X ∧ n; monotone/dominated convergence gives convergence of E[Xₙ|G] to a limit, and martingale convergence (below) proves it is the conditional expectation. Conditional expectations are defined only up to P-null sets — statements about them are always "almost surely" statements.

**Discrete conditioning.** If G = σ(Y) with Y taking values y₁, y₂, …, then E[X|Y](ω) = Σᵢ E[X|Y = yᵢ] 1_{Y = yᵢ}(ω) a.s., where E[X|Y = y] = E[X 1_{Y=y}]/P(Y = y) when P(Y = y) > 0. For continuous Y, use regular conditional distributions (CH013 §8): E[X|Y = y] is defined for P_Y-a.e. y via the kernel.

## 2. Filtrations and Adapted Processes

**Definition 2.1.** A *filtration* on (Ω, F, P) is an increasing family (Fₜ)_{t ∈ T} of sub-σ-algebras of F: F_s ⊂ F_t for s ≤ t. T = ℕ (discrete time) or T = ℝ₊ (continuous time). F_t represents *information available at time t*. The process is *adapted* to (Fₜ) if X_t is F_t-measurable for each t — i.e., X_t is observable at time t.

**Definition 2.2 (Martingale).** An adapted integrable process (Mₜ) is a *martingale* w.r.t. (Fₜ) if E[M_t | F_s] = M_s a.s. for all s ≤ t. A *submartingale* satisfies E[M_t|F_s] ≥ M_s (favorable drift upward); a *supermartingale* satisfies E[M_t|F_s] ≤ M_s.

**Canonical example.** If X₁, X₂, … are i.i.d. with mean 0 and Mₙ = Σᵢ₌₁ⁿ Xᵢ, then Mₙ is a martingale w.r.t. Fₙ = σ(X₁,…,Xₙ), since E[Mₙ|F_{n−1}] = M_{n−1} + E[Xₙ] = M_{n−1}. More generally, for independent increments with conditional mean zero. Discrete-time martingales include sums of centered independent variables, the Polya urn proportion process, and likelihood-ratio processes (which are *positive* martingales — see §8).

**Transformations.** If (Mₙ) is a martingale and φ is convex with φ(Mₙ) integrable, then φ(Mₙ) is a submartingale by conditional Jensen — e.g., |Mₙ| and Mₙ² (for square-integrable Mₙ) are submartingales. **Doob decomposition.** Every submartingale (Xₙ) has a unique decomposition Xₙ = Mₙ + Aₙ where (Mₙ) is a martingale and (Aₙ) is predictable and increasing with A₀ = 0: set Aₙ = Σᵢ₌₁ⁿ E[Xᵢ − X_{i−1} | F_{i−1}] and Mₙ = Xₙ − Aₙ. For bounded X this is well-defined; for unbounded submartingales apply it to Xₙ ∧ N and pass to the limit. This decomposition separates the "drift" (predictable compensator) from the "noise" (martingale), and it is the discrete ancestor of the semimartingale decomposition in stochastic analysis.

## 3. Martingale Convergence Theorems

The reason martingale theory is powerful is that it extracts convergence from almost nothing.

**Definition 3.1 (Upcrossing).** For a ≤ b, the *number of upcrossings* U_T(a,b) of [M₀,…,M_T] counts the completed oscillations of the path from below a to above b.

**Theorem 3.2 (Doob's upcrossing inequality).** For a submartingale (Xₙ) and stopping times τ₁ < τ₂ < … alternating between crossing a downward and b upward,
E[U_N(a,b)] ≤ E[(X_N − a)⁺] / (b − a).

**Theorem 3.3 (Martingale convergence, discrete time).** (i) If supₙ E|Mₙ| < ∞ (L¹-bounded), then Mₙ → M_∞ a.s. and in L¹. (ii) If supₙ E[Mₙ²] < ∞ (L²-bounded), then Mₙ → M_∞ a.s. and in L². (iii) Every nonnegative supermartingale converges a.s. to a finite limit (Fatou gives E[M_∞] ≤ liminf E[Mₙ] ≤ E[M₀]).

Proof of (i): the upcrossing inequality applied to rationals a < b shows E[U_∞(a,b)] < ∞, so a.s. only finitely many upcrossings occur; a bounded-oscillation argument then gives liminf = limsup a.s. L¹ convergence requires uniform integrability, which follows because |Mₙ| is itself a submartingale (convex φ(x) = |x|) and Doob's maximal inequality bounds the tails uniformly, giving UI. The limit M_∞ satisfies E[M_∞|Fₙ] = Mₙ, i.e., Mₙ = E[M_∞|Fₙ] — the martingale is *closed* by its terminal variable.

**Continuous time.** Analogues hold for right-continuous martingales on filtrations satisfying usual conditions (completeness + right-continuity); proofs pass through dyadic approximation or use upcrossing inequalities for càdlàg processes. Brownian motion's stochastic integrals are L²-bounded martingales, hence converge; this is how Itô integrals are constructed (CH016).

## 4. Optional Stopping and Maximal Inequalities

**Definition 4.1.** A stopping time τ w.r.t. (Fₜ) is a random time with {τ ≤ t} ∈ Fₜ for all t — the decision to stop at t uses only information up to t.

**Theorem 4.2 (Optional stopping).** Let (Mₙ) be a martingale and τ a bounded stopping time (τ ≤ N a.s.). Then E[M_τ] = E[M₀]. If (Mₙ) is UI (e.g., closed by M_∞ ∈ L¹) and τ < ∞ a.s., then E[M_τ] = E[M₀] provided E[|M_τ|] < ∞; for nonnegative submartingales, E[X_τ] ≥ E[X₀] for bounded τ.

The boundedness hypothesis is essential. **Gambler's ruin:** for simple symmetric random walk Mₙ = Σᵢ₌₁ⁿ ξᵢ, ξ = ±1 fair coin, and τ = first hit of {−a, b}, optional stopping gives E[M_τ] = 0 (apply the theorem to τ ∧ n and let n → ∞ using |M_{τ∧n}| ≤ max(a,b)). Writing p = P(hit b first): E[M_τ] = bp − a(1−p) = 0 gives p = a/(a+b) — starting at 0 with barriers −a and b, the probability of hitting the *upper* barrier first equals the *lower* barrier's distance divided by total width.

**Theorem 4.3 (Doob's maximal inequalities).** For a nonnegative submartingale (Xₙ), n ≤ N: (i) P(max_{n≤N} Xₙ ≥ λ) ≤ E[X_N]/λ (weak type (1,1)); (ii) for p > 1, ‖max_{n≤N} Xₙ‖ₚ ≤ (p/(p−1)) ‖X_N‖ₚ. For martingales, applying (ii) to |Mₙ| (a submartingale) gives control of the running maximum — the key estimate behind Kolmogorov's maximal inequality and the proof that L²-bounded martingale differences satisfy a CLT.

## 5. Martingale Differences and the Martingale CLT

**Definition 5.1.** Given filtration (Fₙ), a *martingale difference sequence* (MDS) is Xₙ = Mₙ − M_{n−1} where (Mₙ) is a martingale: equivalently E[Xₙ|F_{n−1}] = 0 and Xₙ is Fₙ-measurable. MDSs generalize independent centered sequences: dependence is allowed provided each increment is conditionally centered.

**Theorem 5.2 (Martingale CLT, Brown 1971 / Hall–Heyde).** Let Sₙ = Σᵢ₌₁ⁿ Xᵢ with (Xᵢ) an MDS w.r.t. (Fᵢ). Suppose (i) the conditional variance condition: (1/sₙ²) Σᵢ₌₁ⁿ E[Xᵢ²|F_{i−1}] →ₚ 1 for norming constants sₙ, or Lindeberg-type: for all ε > 0, sₙ⁻² Σᵢ₌₁ⁿ E[Xᵢ² 1_{|Xᵢ|>ε sₙ}|F_{i−1}] →ₚ 0; and (ii) negligibility max_{i≤n}|Xᵢ|/sₙ →ₚ 0. Then Sₙ/sₙ ⇒ N(0,1). A clean special case: if Xᵢ are uniformly bounded and (1/n)Σ E[Xᵢ²|F_{i−1}] → σ² > 0 in probability, then Sₙ/√n ⇒ N(0, σ²).

This theorem underlies inference in dependent-data settings: GMM estimation with martingale-difference scores (Part VI), adaptive experimental designs, and stochastic approximation. It also shows why conditional centering, not independence, is the operative assumption.

## 6. Applications

**Polya's urn.** Start with r red, b black balls; draw with replacement adding one ball of the drawn color. Let Rₙ = #red drawn so far and Mₙ = (r + Rₙ)/(r + b + n) the predictive proportion of red. The predictive probability of drawing red next is Mₙ itself, so E[R_{n+1}|Fₙ] = Rₙ + Mₙ, which yields E[M_{n+1}|Fₙ] = Mₙ (full derivation in §9): Mₙ is a bounded martingale, hence converges a.s. to a limit M_∞. Since the sequence of draws is exchangeable, de Finetti's theorem identifies M_∞ as the directing random probability, distributed Beta(r, b) — this is exactly Bayesian updating with a Beta prior. The urn is the prototype of Bayesian learning expressed as a martingale.

**Likelihood-ratio martingales.** In hypothesis testing, the likelihood ratio process Lₙ(θ) = Πᵢ f(Xᵢ;θ)/f(Xᵢ;θ₀) is a nonnegative martingale under θ₀ with E[Lₙ] = 1. Nonnegative martingale convergence gives Lₙ → L_∞ a.s.; Ville's inequality P(supₙ Lₙ ≥ c) ≤ 1/c underlies *anytime-valid* sequential tests and e-values (see sequential analysis and Part XX modern sequential methods).

**Stochastic approximation and Robbins–Monro.** Iterates θ_{n+1} = θₙ + aₙ Yₙ with E[Yₙ|Fₙ] pointing toward a root form martingale-plus-drift decompositions; martingale convergence theorems give almost-sure convergence of the iterates under standard step-size conditions (Σaₙ = ∞, Σaₙ² < ∞). This is the backbone of online learning and adaptive estimation.

**Fair-game interpretation.** A martingale is precisely a game with zero expected gain conditional on all past information — "no strategy based on the past can improve expected fortune." Optional stopping says no *bounded* stopping strategy can beat the game; unbounded stopping can (e.g., doubling strategies in idealized games), which is why integrability conditions matter.

## 7. Uniform Integrability and Closed Martingales

**Definition 7.1.** A family {X_α} is *uniformly integrable* (UI) if lim_{K→∞} sup_α E[|X_α| 1_{|X_α| > K}] = 0 — intuitively, no member puts nonvanishing mass in the tails.

**Theorem 7.2 (Martingale convergence, UI version).** A martingale (Mₙ) converges a.s. and in L¹ to M_∞ iff it is UI; in that case Mₙ = E[M_∞|Fₙ] — the martingale is *closed* by its terminal variable. For submartingales, L¹-boundedness gives a.s. convergence but not necessarily L¹ convergence; UI is the extra condition. Examples: (i) Mₙ = E[X|Fₙ] for X ∈ L¹ is UI and closed by X; (ii) a nonnegative martingale converges a.s. but may fail L¹ convergence (e.g., Mₙ = product of independent mean-1 variables can converge to 0 while E[Mₙ] = 1 — the limit is 0 a.s. but E[M_∞] = 0 < 1, showing L¹ convergence can fail); (iii) the likelihood-ratio martingale Lₙ → L_∞ is UI iff the model is correctly specified in an appropriate sense — model misspecification shows up as loss of UI.

UI is also the condition making optional stopping valid for unbounded stopping times: if (Mₙ) is UI and τ < ∞ a.s., then E[M_τ] = E[M₀] provided M_{τ∧n} → M_τ in L¹ — which UI guarantees. This is why "gambler's ruin" computations on unbounded horizons require care: for simple symmetric random walk, τ = first hit of {−a,b} is a.s. finite and |M_{τ∧n}| ≤ max(a,b), so bounded convergence applies.

## 8. Reverse Martingales and Zero-One Laws

**Reverse martingales.** A process (Mₙ) is a *reverse martingale* w.r.t. a *decreasing* filtration (Gₙ) if E[Mₙ|G_{n+1}] = M_{n+1}: information is revealed backward. The canonical example: sample means of i.i.d. variables form a reverse martingale — Mₙ = (1/n)Σᵢ₌₁ⁿ Xᵢ satisfies E[Mₙ|G_{n+1}] = M_{n+1} where Gₙ = σ(X₁,…,Xₙ) ∪ symmetric σ-field. Reverse martingale convergence proves the strong law of large numbers and de Finetti's theorem (exchangeable sequences are mixtures of i.i.d.). This is the rigorous link between exchangeability, conditional independence given a directing measure, and Bayesian updating.

**Zero-one laws.** Events in the tail σ-field ⋂ₙ σ(Xₙ, X_{n+1}, …) have probability 0 or 1 for independent sequences (Kolmogorov) and for exchangeable sequences (Hewitt–Savage). Martingale convergence applied to E[1_A|Fₙ] shows the conditional probability of a tail event is a.s. constant — the mechanism behind "remote futures don't change beliefs about tail events."

## 9. Applications: Detailed Examples

**Gambler's ruin computation.** Simple symmetric random walk Mₙ = Σᵢ₌₁ⁿ ξᵢ, P(ξ = ±1) = ½, start M₀ = 0, barriers at −a < 0 < b. τ = min{n : Mₙ ∈ {−a, b}} is a.s. finite (recurrent walk). Since |M_{τ∧n}| ≤ max(a,b), dominated convergence gives E[M_τ] = lim E[M_{τ∧n}] = 0. Writing p = P(M_τ = b): E[M_τ] = bp − a(1−p) = 0 ⇒ p = a/(a+b). The probability of hitting the *upper* barrier first is proportional to the *lower* distance — counterintuitive but correct: start closer to b means smaller a.

**Polya urn as Bayesian updating.** Urn starts with r red, b black; draw and return with one added of the drawn color. Let Rₙ = #red after n draws and Mₙ = (r + Rₙ)/(r + b + n) the predictive proportion of red. Since P(next draw red | Fₙ) = (r + Rₙ)/(r + b + n) = Mₙ, we have E[R_{n+1}|Fₙ] = Rₙ + Mₙ. Then

E[M_{n+1}|Fₙ] = E[(r + R_{n+1})/(r + b + n + 1) | Fₙ] = (r + Rₙ + Mₙ)/(r + b + n + 1).

But r + Rₙ = (r + b + n)Mₙ, so the numerator equals (r + b + n)Mₙ + Mₙ = (r + b + n + 1)Mₙ, giving E[M_{n+1}|Fₙ] = Mₙ. The predictive proportion is a bounded martingale, hence converges a.s.; exchangeability (de Finetti–Hewitt–Savage) identifies the limit as Beta(r, b) — the posterior under a Beta prior. Bayesian updating is literally a martingale.

**Likelihood-ratio martingale and Ville's inequality.** Testing H₀: θ = θ₀ vs H₁: θ = θ₁ with iid data, Lₙ = Πᵢ f(xᵢ;θ₁)/f(xᵢ;θ₀) is a nonnegative martingale under θ₀ with E_{θ₀}[Lₙ] = 1. Ville's inequality: P_{θ₀}(supₙ Lₙ ≥ c) ≤ E[L₀]/c = 1/c — the probability the likelihood ratio ever reaches c is at most 1/c. This is the foundation of *anytime-valid* sequential testing: reject H₀ the first time Lₙ ≥ 1/α gives Type I error ≤ α *at all times simultaneously* — no peeking penalty. E-values (Part XX) generalize this: any nonnegative statistic E with E_{H₀}[E] ≤ 1 yields an anytime-valid test by thresholding at 1/α.

## 10. Continuous-Time Martingales and Quadratic Variation

The discrete-time theory extends to continuous time with two technical additions: paths are required to be right-continuous with left limits (càdlàg), and the filtration satisfies the *usual conditions* (complete and right-continuous). Under these, the convergence theorems, optional stopping, and maximal inequalities carry over.

**Continuous-time martingales.** Examples: Brownian motion itself (W_t is a martingale); the compensated Poisson process N_t − λt; stochastic integrals ∫H dW for predictable H (always local martingales, true martingales under integrability); exponential martingales ℰ(M) from Girsanov theory (CH016).

**Quadratic variation as compensator.** For a square-integrable martingale M, [M]_t is the unique predictable increasing process making M_t² − [M]_t a martingale — the continuous-time Doob decomposition. This is why [M] plays the role of "conditional variance accumulated": for BM, [W]_t = t; for ∫H dW, [∫H dW]_t = ∫H²ds — recovering the Itô isometry E[(∫H dW)²] = E[∫H²ds] as a statement about quadratic variation.

**Martingale CLT in continuous time.** The Brown/Ethier–Kurtz martingale FCLT: for square-integrable martingales Mⁿ with [Mⁿ]_t →_p t (or more generally converging bracket), Mⁿ ⇒ Brownian motion — Dambis–Dubins–Schwarz in distributional form. This is the basis of martingale-based inference for diffusion models and point processes: score processes and likelihood-ratio processes are martingales whose asymptotic behavior is governed by their brackets.

**Kolmogorov's maximal inequality from Doob.** For independent centered Xᵢ with finite variances, Sₙ = ΣXᵢ is a martingale; Doob's L² maximal inequality gives P(max_{k≤n}|S_k| ≥ λ) ≤ E[Sₙ²]/λ² = (Σσᵢ²)/λ² — Kolmogorov's inequality, the key step in proving the SLLN: P(|Sₙ/n| > ε) ≤ σ²/(nε²) → 0 gives convergence in probability, and the maximal inequality applied to dyadic blocks gives almost-sure convergence. This is the canonical demonstration that martingale maximal inequalities *are* the engine of limit theorems.

**Submartingale maximal inequality application.** For the nonnegative submartingale |Sₖ| of a random walk, Doob's inequality P(max_{k≤n} Sₖ ≥ λ) ≤ E[Sₙ⁺]/λ bounds the probability the walk ever exceeds λ — the basis of boundary-crossing probabilities used in sequential analysis and fluctuation theory. The reflection principle for BM is its continuous-time analogue.

## 12. Conclusion / Synthesis

Martingale theory replaces independence with conditional centering: convergence theorems need only L¹-boundedness, optional stopping needs only bounded stopping times, and maximal inequalities transfer Lᵖ control to running maxima. The martingale CLT extends the classical CLT to dependent, heteroskedastic increments, making martingales the natural language for sequential analysis, adaptive inference, and stochastic control.

## Cross-References

- Chapter CH013 (Measure-Theoretic Probability; STAT-04-013) — conditional expectation foundations
- Chapter CH015 (Stochastic Processes; STAT-04-015) — filtrations in continuous time
- Chapter CH016 (Advanced Stochastic Analysis; STAT-04-016) — Itô integrals as continuous-time martingales
- Part VI chapters on estimation (STAT-06) — martingale-difference score functions, M-estimation
- Part XX frontier topics on sequential analysis and e-values (STAT-20)
- Part XXV theorem library (STAT-25) — upcrossing inequality, Doob decomposition proofs

## References / Further Reading

- Williams, D. (1991). *Probability with Martingales*. Cambridge. — best elementary-to-intermediate treatment; Polya urn, optional stopping.
- Durrett, R. (2019). *Probability: Theory and Examples*, 5th ed. Cambridge. — martingale chapters with measure-theoretic depth.
- Hall, P. & Heyde, C. C. (1980). *Martingale Limit Theory and Its Application*. Academic Press. — the standard reference for martingale CLTs.
- Brown, B. M. (1971). Martingale central limit theorems. *Annals of Mathematical Statistics* 42, 59–66.
- Kallenberg, O. (2002). *Foundations of Modern Probability*. Springer — optional stopping in continuous time.
- Neveu, J. (1975). *Discrete-Parameter Martingales*. North-Holland.
