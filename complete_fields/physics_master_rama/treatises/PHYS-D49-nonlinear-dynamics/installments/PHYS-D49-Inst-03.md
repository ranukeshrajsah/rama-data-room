---
title: "PHYSICS DOMAIN 49 — NONLINEAR DYNAMICS AND CHAOS THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D49-nonlinear-dynamics/installments/PHYS-D49-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D49
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 49
domain_title: Nonlinear Dynamics and Chaos Theory
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "10,466 (verified by wc -w, 2026-11-24)"
completion_status: "IN PROGRESS — Installment 3"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Ordinary and Hamiltonian mechanics (D01, D02), vector"
---
# PHYSICS DOMAIN 49 — NONLINEAR DYNAMICS AND CHAOS THEORY

```
DOCUMENT ID:            PHYS-D49
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          49
DOMAIN TITLE:           Nonlinear Dynamics and Chaos Theory
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      10,466 (verified by wc -w, 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 3
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Ordinary and Hamiltonian mechanics (D01, D02), vector
                        calculus, linear algebra, basic ODE theory and
                        probability; prerequisites stated inline where used
PRIMARY SUBJECTS:       Lyapunov exponents, entropy, fractal dimensions,
                        ergodic theory, bifurcations, routes to chaos,
                        KAM/Aubry–Mather theory, synchronization, quantum
                        chaos, ODE/map theory, linearization, Floquet theory
RELATED DOMAINS:        PHYS-D01, D02, D03, D07, D08, D20, D24, D26, D31,
                        D36, D38, D39, D42, D45, D46, D47, D50
MATHEMATICAL REQUIREMENTS: Differential equations, measure theory (introductory),
                        ergodic theory, fractal geometry, symplectic geometry
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Oseledets 1968; Sinai 1972; Ruelle 1978; Pesin 1977;
                        Birkhoff 1931; Arnold 1963; Moser 1962; Greene 1979;
                        Mather 1982; Nekhoroshev 1977; see plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Strogatz 1994/2018; Guckenheimer & Holmes 1990;
                        Ott 2002; Cvitanović et al. ChaosBook; Katok &
                        Hasselblatt 1995; Arnold 1989; Alligood, Sauer & Yorke 2000
KNOWN LIMITATIONS:      Installments 4–12 pending; Parts 4 (continued)–15
                        incomplete; Part 4 Part B (§§4.5–4.13) begins
                        Installment 4
NEXT INSTALLMENT:       PHYS-D49-Inst-04.md — Part 4 Part B (§§4.5–4.13:
                        Koopman/Perron–Frobenius operators, symbolic dynamics,
                        fractal geometry foundations, Lyapunov theory/Pesin,
                        information theory connections, thermodynamic
                        formalism, Hamiltonian structure, numerical
                        foundations, delay/infinite-dimensional intro)
```

**Installment:** 03 · **Parts covered:** Part 3 Part B complete (§§3.6–3.17: chaos definitions formalized, Lyapunov exponents, entropy, fractal dimensions, ergodic concepts, bifurcation vocabulary, routes vocabulary, Hamiltonian vocabulary, synchronization vocabulary, quantum-chaos vocabulary, terminology distinctions, misconceptions catalog); Part 4 Part A complete (§§4.1–4.4: ODE theory, maps, linearization, ergodic theory) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2.

**TOC numbering note (continuity).** The Part-3 summary list in plan/TOC_AND_ALLOCATION.md numbers the terminology-distinction section as §3.16 and the misconceptions catalog as §3.17; the detailed topic tree uses different leaf numbering. This installment follows the **summary-list numbering**, as directed by Installment 1's continuity record and reaffirmed by Installment 2 (which covered §§3.1–3.5). Note that Installment 2's header shorthand "§§3.6–3.16" encompasses the full Part 3 Part B range including the §3.17 misconceptions catalog; the numbering is internally consistent once the summary list is treated as authoritative.

**Errata note carried forward.** Errata C-02.1 (Inst-01 §2.7 Arnold-diffusion degree-of-freedom threshold) is applied here at §3.13: the correct statement is *n* ≥ 2 degrees of freedom for a-priori-unstable (whiskered-torus/NHIM) systems and *n* ≥ 3 for a-priori-stable systems; Arnold's original 1964 example had 2½ degrees of freedom.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (Part B)

*(Part 3 Part A — §§3.1–3.5, phase space through chaos definitions — appeared in Installment 2. This installment completes Part 3: the quantitative characterization tools, the bifurcation/routes vocabulary, the Hamiltonian/synchronization/quantum vocabulary, the terminology distinction table, and the misconceptions catalog.)*

## 3.6 Chaos definitions — formal statements and their relations

Installment 2 §3.5 introduced chaos operationally; here the definitions are stated precisely and their logical relations mapped. The three classical definitions differ in *kind*: topological, combinatorial, and measure-theoretic.

**Devaney chaos.** A continuous map *f* on a compact metric space (*X*, *d*) is chaotic in Devaney's sense if (i) *f* is topologically transitive — for every pair of nonempty open sets *U*, *V* ⊂ *X* there is *n* > 0 with *f*ⁿ(*U*) ∩ *V* ≠ ∅; (ii) the periodic points of *f* are dense in *X*; and (iii) *f* exhibits sensitive dependence on initial conditions — there is δ > 0 such that for every *x* ∈ *X* and every neighborhood *U* of *x* there exist *y* ∈ *U* and *n* ≥ 0 with *d*(*f*ⁿ(*x*), *f*ⁿ(*y*)) ≥ δ. A theorem of Banks, Brooks, Cairns, Davis, and Stacey (1992) shows that on an infinite compact metric space, (i) and (ii) together *imply* (iii) — sensitivity is not independent of the other two conditions. Level A (src: Devaney 1986; the Banks et al. theorem is stated in standard accounts, e.g., Alligood, Sauer & Yorke 2000).

**Li–Yorke chaos.** For a map *f* on an interval *I*, there exists an uncountable *scrambled set* *S* ⊂ *I* such that for any distinct *x*, *y* ∈ *S*, lim supₙ |*f*ⁿ(*x*) − *f*ⁿ(*y*)| > 0 while lim infₙ |*f*ⁿ(*x*) − *f*ⁿ(*y*)| = 0 — trajectories separate at some times yet come arbitrarily close at others. Li and Yorke's theorem: the existence of a period-3 orbit implies Li–Yorke chaos. The definition is one-dimensional in spirit and combinatorial in character; it does not by itself guarantee positive entropy or positive Lyapunov exponent, though in practice the scrambled set accompanies them. Level A (src: Li & Yorke 1975).

**Measure-theoretic chaos.** A measure-preserving system (*X*, ℬ, μ, *f*) is chaotic in the Kolmogorov–Sinai sense if its metric entropy satisfies *h*_KS(*f*, μ) > 0 — the system generates information at a positive asymptotic rate. This is the definition that connects to physics: for a dissipative chaotic attractor the SRB measure μ_SRB is the relevant μ, and the Pesin–Ruelle formula *h*_KS = Σ_{λᵢ > 0} λᵢ equates information production with exponential divergence (see §§3.7–3.8). Level A (src: Ruelle 1978; Pesin 1977; Sinai 1972).

**The relations.** Devaney chaos implies Li–Yorke chaos but not conversely; measure-theoretic chaos implies neither topological property in general, yet for smooth systems with SRB measures all three coincide on the attractor. The hierarchy matters practically: an experimentalist can only access measure-theoretic statements (positive Lyapunov exponent, positive entropy); topological statements (dense periodic orbits, transitivity) are proven mathematically but observed only through their statistical shadows. Level A (src: Katok & Hasselblatt 1995).

**What chaos is not.** Chaos is *not* randomness: the evolution is deterministic, and the scrambled set's irregularity is generated by the dynamics itself, not by external noise. Chaos is *not* synonymous with turbulence, though turbulence is the field's archetypal chaotic flow (§7.7); chaos is *not* a statement about disorder of appearance — strange attractors have precise geometry (§3.9). These distinctions are collected systematically in §3.16.

## 3.7 Lyapunov exponents and the Lyapunov spectrum

The **Lyapunov exponents** are the quantitative heart of chaos: they measure the asymptotic exponential rates at which infinitesimally nearby trajectories separate or converge.

**Definition (continuous time).** Let ẋ = *f*(**x**) be a smooth flow and Φᵗ its flow map. For a reference trajectory **x**(t), consider the *variational equation* δẋ = *Df*(**x**(t)) δ**x** governing infinitesimal perturbations δ**x** along it. The **Lyapunov exponents** of the trajectory are

λᵢ = lim_{T→∞} (1/T) ln |σᵢ(Φ^T_{**x**₀})|,

where σᵢ(Φ^T_{**x**₀}) are the singular values of the linearized evolution operator (the Jacobian matrix propagated along the orbit). Ordered λ₁ ≥ λ₂ ≥ … ≥ λ_d, they have units of inverse time. The sum over all exponents equals the time-averaged divergence of the vector field: Σᵢ λᵢ = lim_{T→∞} (1/T) ∫₀ᵀ ∇·*f*(**x**(t)) dt — for a dissipative system this is negative, for a Hamiltonian system it is zero (Liouville's theorem), for a volume-preserving map it is zero. Level A (src: Oseledets 1968; Guckenheimer & Holmes 1990; Arnold 1989).

**Oseledets' theorem** guarantees that, for an ergodic invariant measure, the exponents exist, are independent of the initial point (almost everywhere), and have constant multiplicities — the *Lyapunov spectrum* is a property of the system+measure, not of the trajectory. Level A (src: Oseledets 1968).

**The spectrum as diagnostic.** For the Lorenz system at σ = 10, r = 28, b = 8/3 the spectrum is approximately λ₁ ≈ +0.906, λ₂ = 0, λ₃ ≈ −14.57 per unit time (Level B; the system is nonhyperbolic so finite-time estimates fluctuate, src: Sparrow's computations as reported in Ott 2002 and Cvitanović et al. ChaosBook). λ₂ = 0 is mandatory for any continuous-time flow: the perturbation *along* the flow direction neither grows nor decays. For the logistic map at r = 4, λ₁ = ln 2 ≈ 0.693 nats/iterate exactly (Level A; src: Alligood, Sauer & Yorke 2000). A positive largest exponent is *the* signature of chaos on the attractor; the *number* of positive exponents counts the directions of exponential divergence and defines *hyperchaos* when it exceeds one.

**Finite-time Lyapunov exponents (FTLEs).** The limit in the definition is rarely reached numerically; in practice one computes finite-time exponents over windows of length *T*:

λᵢ(T) = (1/T) ln σᵢ(DΦ^T).

FTLE fields — the spatial distribution of λ₁(T) over initial conditions — are the standard tool for locating transport barriers (stable/unstable manifolds of saddle orbits) in fluid and celestial mechanics, and for computing *Lagrangian coherent structures*. The price of finiteness is distribution: FTLEs fluctuate and their distributions become broad near crisis points and intermittency (Level B; src: Wolf, Swift, Swinney & Vastano 1985 for the standard algorithm; Ott 2002).

**The Kaplan–Yorke (Lyapunov) dimension.** Given the spectrum, Kaplan and Yorke (1979) conjectured a formula for the attractor's information dimension:

D_KY = *j* + (Σ_{i=1}^{j} λᵢ)/|λ_{j+1}|,

where *j* is the largest integer such that Σ_{i≤j} λᵢ > 0. For the Lorenz spectrum: λ₁ = 0.906, λ₂ = 0, λ₃ = −14.57; partial sums S₁ = 0.906 > 0, S₂ = 0.906 > 0, S₃ = −13.67 < 0, so *j* = 2 and D_KY = 2 + 0.906/14.57 ≈ 2.062 — dimensionless, since each λᵢ has units of inverse time and only their *ratios* enter. This is a **conjecture**, not a theorem: it is proven for hyperbolic systems with SRB measures (Ledrappier–Young theory) but remains unproven in general (Level B; src: Kaplan & Yorke 1979; Ledrappier & Young via standard accounts in Eckmann & Ruelle 1985; the conjectural status is flagged explicitly per STANDARDS_ADDENDUM S2).

**Figure 3.7 (description).** A two-panel figure illustrating the Lyapunov spectrum and Kaplan–Yorke construction for the Lorenz attractor. Left panel: three horizontal bars representing λ₁ ≈ +0.906, λ₂ = 0, λ₃ ≈ −14.57 (units: inverse Lorenz time), with λ₁ highlighted. Right panel: the cumulative sums S_j = Σ_{i≤j} λᵢ plotted versus j = 0, 1, 2, 3: S₀ = 0, S₁ = +0.906, S₂ = +0.906, S₃ ≈ −13.67; a horizontal line at S = 0 is crossed between j = 2 and j = 3, and the fractional overshoot S₂/|λ₃| ≈ 0.062 marks D_KY = 2.062 on a vertical "dimension" axis. The caption should note that D_KY is the conjectured information dimension of the attractor, consistent with measured correlation dimensions D₂ ≈ 2.0–2.1 (Level B; src: Grassberger & Procaccia 1983 for D₂ measurements on Lorenz-type data).

**Worked example 3.1 — Kaplan–Yorke dimension of the Lorenz attractor, with unit check.**
*Given:* the Lorenz spectrum λ = (0.906, 0, −14.57) per Lorenz time unit (Level B; src: Ott 2002; Cvitanović et al. ChaosBook). *Find:* D_KY and compare with the measured correlation dimension.
*Method:* S₁ = 0.906 > 0, S₂ = 0.906 > 0, S₃ = 0.906 + 0 − 14.57 = −13.664 < 0 ⇒ *j* = 2.
*Calculation:* D_KY = 2 + S₂/|λ₃| = 2 + 0.906/14.57 = 2 + 0.0622 = 2.062.
*Unit check:* each λᵢ carries units of inverse time; the ratio S₂/|λ₃| is dimensionless; D_KY is a pure number (a dimension) — consistent. **Interpretation:** the attractor's fractal dimension exceeds its topological dimension (a smooth curve would have D = 1; a smooth surface D = 2) by ~0.06 — the "strangeness" is small but nonzero, concentrated in the unstable-direction Cantor structure. The measured correlation dimension of the Lorenz attractor from time series is D₂ ≈ 2.05 ± 0.02 (Level B; Grassberger & Procaccia 1983 methodology, values as compiled in Ott 2002), within 1% of D_KY — supporting, though not proving, the Kaplan–Yorke conjecture for this system. Caveat: the Lorenz attractor is robustly *nonhyperbolic* (Farmer & Ott 1983), which is precisely the regime where rigorous dimension theory is hardest; treat 2.062 as a well-supported estimate, not an exact value (Level B).

**Computational methods.** Benettin, Galgani, Giorgilli, and Strelcyn (1980) gave the standard algorithm: integrate the variational equations with periodic Gram–Schmidt reorthonormalization and accumulate log-norm growth rates; Wolf et al. (1985) extended it to experimental time series via delay embedding. Both are Level A as algorithms; any specific numerical value inherits the uncertainty of finite data (Level B for reported spectra).

## 3.8 Entropy: Shannon, Kolmogorov–Sinai, topological

Entropy is the measure-theoretic quantifier of chaos's "information production," and three distinct entropies must be distinguished.

**Shannon entropy.** For a discrete probability distribution {pᵢ}, the Shannon entropy H = −Σ pᵢ log pᵢ measures average information per symbol (in bits if log₂, nats if ln). It underlies the metric entropy of dynamical systems but is a static quantity — it knows nothing about time evolution. Level A (src: standard information theory; cf. Ruelle 1978 for the dynamical-systems interface).

**Metric (Kolmogorov–Sinai) entropy.** For a measure-preserving system (*X*, μ, *f*), partition *X* into measurable cells {Aᵢ}; the entropy of the partition is H(𝒜) = −Σ μ(Aᵢ) log μ(Aᵢ). Refining the partition by its dynamics, H(𝒜 ∨ *f*⁻¹𝒜 ∨ … ∨ *f*^{−(n−1)}𝒜), the KS entropy is

*h*_KS = sup_𝒜 lim_{n→∞} (1/n) H(∨_{k=0}^{n−1} *f*^{−k}𝒜) —

the supremum over all finite partitions of the asymptotic per-iterate information growth. Equivalently, *h*_KS is the exponential growth rate of the number of distinguishable orbit segments of length *n*: *h*_KS = lim_{n→∞} (1/n) log N(n, ε) for a suitable resolution ε. For the logistic map at r = 4, *h*_KS = ln 2 ≈ 0.693 nats = exactly 1 bit per iterate (Level A; the map is conjugate to the full 2-shift); for the Lorenz system *h*_KS ≈ λ₁ ≈ 0.9 nats per time unit (Level B; Pesin formula applied to the single positive exponent). Level A for definitions; Level B for numerical values (src: Kolmogorov 1958 via Ruelle 1978; Pesin 1977; Ruelle 1978).

**Topological entropy.** Bowen–Dinaburg topological entropy *h*_top counts orbit segments regardless of measure: for an open cover 𝒰, *N*(n, 𝒰) is the minimal number of *n*-cylinder sets needed to cover *X*, and *h*_top = lim_{n} (1/n) log *N*(n, 𝒰), independent of the cover. Always *h*_top ≥ *h*_KS(μ) for any invariant μ, with equality for the measure of maximal entropy. For the full 2-shift both equal ln 2. Level A (src: Bowen–Dinaburg theory as presented in Katok & Hasselblatt 1995; Cvitanović et al. ChaosBook).

**Pesin's entropy formula.** For a C^{1+α} diffeomorphism preserving a smooth (absolutely continuous) measure, *h*_KS = ∫ Σ_{λᵢ(x) > 0} λᵢ(x) dμ — entropy equals the phase-space average of the sum of positive Lyapunov exponents. For dissipative systems the invariant SRB measure is singular, and Ruelle proved the inequality *h*_KS ≤ Σ λ⁺ with equality for SRB measures: the **Pesin–Ruelle formula**. This is the rigorous content of "chaos = information production at the rate of divergence." Level A (src: Pesin 1977; Ruelle 1978; Eckmann & Ruelle 1985).

**Entropy production and irreversibility.** In dissipative chaos, phase-space volume contracts at rate Σ λᵢ < 0 while information is produced at rate *h*_KS > 0 — the attractor is a fractal set of zero volume supporting a singular measure, and the entropy quantifies the orbit complexity *on* that set. The contrast with equilibrium statistical mechanics (D07) is instructive: there, entropy counts microstates; here, *h*_KS counts the rate at which an observer must acquire information to predict the orbit — the Kolmogorov–Sinai entropy is, in effect, the algorithmic complexity production rate of the dynamics (Level B interpretation; src: Ruelle 1978; Grassberger's algorithmic-entropy connection, standard).

## 3.9 Fractal dimensions

Strange attractors are fractals, and "dimension" needs a precise definition because the naive notion fails. Five dimension notions must be distinguished; they coincide for many systems but differ in general.

**Hausdorff dimension.** The most general: *d*_H = inf{*s* ≥ 0 : H^s(*A*) = 0} = sup{*s* : H^s(*A*) = ∞}, defined via *s*-dimensional Hausdorff measures with covers by sets of arbitrarily small diameter. The middle-thirds Cantor set has *d*_H = ln 2/ln 3 ≈ 0.6309 (Level A; src: Falconer 1990).

**Box-counting (capacity, Minkowski) dimension.** Cover *A* by *N*(ε) boxes of side ε; *D*_0 = lim_{ε→0} log *N*(ε)/log(1/ε) when the limit exists (otherwise lower/upper box dimensions). For the Cantor set, at ε = 3^{−k} one needs *N* = 2^k boxes, giving *D*_0 = lim (k ln 2)/(k ln 3) = ln2/ln3 ≈ 0.6309 — equal to *d*_H here, as expected for self-similar sets satisfying the open-set condition (Level A; src: Falconer 1990; Peitgen, Jürgens & Saupe 1992).

**Information dimension *D*₁.** Partition into boxes of size ε with probabilities *pᵢ*(ε); the information dimension is *D*₁ = lim_{ε→0} [Σ pᵢ log pᵢ]/log ε (up to sign conventions). It equals the dimension of the measure's information content — for an SRB measure this is the "natural" fractal dimension of the attractor.

**Correlation dimension *D*₂.** Introduce the correlation integral *C*(ε) = lim_{N→∞} (2/N²) #{(i,j) : |**x**ᵢ − **x**ⱼ| < ε}; for small ε, *C*(ε) ~ ε^{D₂}. The Grassberger–Procaccia algorithm estimates *D*₂ directly from a scalar time series via delay embedding (Takens' theorem, §2.10): plot log *C*(ε) vs log ε; the slope is *D*₂. For the Lorenz attractor, *D*₂ ≈ 2.05 ± 0.02 (Level B; src: Grassberger & Procaccia 1983, 1983b).

**Renyi dimensions *D*_q.** A one-parameter family interpolating: *D*_q for *q* = 0, 1, 2, … gives box-counting, information, correlation, and higher-order dimensions; *D*_q is nonincreasing in *q*. The full spectrum characterizes multifractal measures — relevant for intermittent and nonuniformly hyperbolic systems where the measure is not self-similar (Level A definitions; Level B applications; src: Halsey et al. via standard accounts in Cvitanović et al. ChaosBook; Grassberger & Procaccia 1983).

**Why five notions.** For a smooth manifold all five equal the topological dimension; for a self-similar fractal with uniform measure they coincide; for a strange attractor with a nonuniform SRB measure they differ — *d*_H ≥ *D*₀ ≥ *D*₁ ≥ *D*₂ in general. The Kaplan–Yorke conjecture (§3.7) asserts *D*_₁ = *D*_KY under hyperbolicity + SRB conditions. This is the precise meaning of "fractal dimension" in physics: not a single number but a spectrum of numbers measuring different aspects of the invariant set's geometry and measure (Level A; src: Eckmann & Ruelle 1985; Falconer 1990).

## 3.10 Ergodic concepts: ergodicity, mixing, exactness, invariant measures

The statistical description of chaos rests on a hierarchy of measure-theoretic properties of increasing strength.

**Measure-preserving systems.** A dynamical system (*X*, ℬ, μ, *T*) is *measure-preserving* if μ(*T*⁻¹*A*) = μ(*A*) for all measurable *A* — the measure μ is *invariant*. Physical systems possess many invariant measures (every periodic orbit supports one); the question is which ones describe observable statistics.

**Birkhoff ergodic theorem.** For a measure-preserving system and any integrable observable *g*, the time averages converge almost everywhere:

lim_{N→∞} (1/N) Σ_{n=0}^{N−1} g(Tⁿ *x*) = *g*̄(*x*),

where *g*̄ is invariant under *T*. If the system is *ergodic* — every invariant set has measure 0 or 1, equivalently every invariant observable is constant a.e. — then *g*̄ = ∫ *g* dμ for a.e. *x*: time averages equal space averages. This is the rigorous justification for computing statistical properties of chaotic systems by long-time simulation. Level A (src: Birkhoff 1931).

**Khinchin's theorem** strengthens Birkhoff: for *any* invariant measure (not necessarily ergodic), the time average exists a.e. and defines the ergodic decomposition — the system splits into ergodic components weighted by invariant measures on the quotient space. Level A (src: Katok & Hasselblatt 1995).

**The mixing hierarchy.** Ergodicity is the weakest useful property; stronger ones form a strict chain:

- *Mixing:* μ(*A* ∩ *T*⁻ⁿ*B*) → μ(*A*)μ(*B*) as *n* → ∞ — correlations decay to zero.
- *K-automorphism (Kolmogorov automorphism):* the system has a countable increasing family of σ-algebras generating the full σ-algebra, with trivial tail — a strong form of "memory loss."
- *Bernoulli shift:* statistically indistinguishable from i.i.d. symbols — the strongest possible chaos; every K-system is a factor of a Bernoulli shift (Ornstein theory).
- *Exactness:* ∩_{n≥0} *T*⁻ⁿℬ is trivial — the remote past carries no information.

The chain Bernoulli ⇒ K ⇒ mixing ⇒ ergodicity is strict in general; the full 2-shift is Bernoulli, Anosov diffeomorphisms are K (conjecturally Bernoulli in many cases), and many physical attractors are at least mixing (Level A; src: Ornstein theory via Katok & Hasselblatt 1995; Smale 1967).

**Physical and SRB measures.** Among the infinitely many invariant measures of a chaotic system, the physically relevant one is the **physical measure** (also called *natural measure*): an invariant measure μ whose basin has positive Lebesgue measure — almost every initial condition in the basin has time averages converging to μ-averages. For Axiom-A attractors the unique physical measure is the SRB measure (Sinai–Ruelle–Bowen): it is smooth along unstable directions and fractal along stable ones, and it satisfies the Pesin entropy formula with equality (Level A; src: Sinai 1972; Ruelle 1978). For nonhyperbolic attractors (Lorenz, Hénon at typical parameters) physical measures exist but their structure is less understood — a Level B statement (src: Young's work via standard accounts; flagged as research frontier).

**Invariant densities vs. invariant measures.** A density ρ(**x**) satisfying the continuity equation is a special case (absolutely continuous invariant measure); most chaotic attractors support only singular measures — the SRB measure lives on the fractal attractor itself, a set of Lebesgue measure zero. The distinction is crucial: "the attractor has a density" is false in general; "the attractor has an SRB measure" is true for the systems of physical interest (Level A; src: Ruelle 1978).

## 3.11 Bifurcations: vocabulary of local and global change

As a parameter μ varies, a dynamical system undergoes **bifurcations** — qualitative changes in its invariant sets. The vocabulary distinguishes local from global, codimension, normal forms, and unfolding.

**Local vs. global bifurcations.** *Local* bifurcations are detectable by linearization at a fixed point or periodic orbit: they involve only a small neighborhood of the bifurcating object and are classified by the eigenvalues crossing the unit circle (maps) or imaginary axis (flows). *Global* bifurcations — homoclinic and heteroclinic tangencies, saddle-node of periodic orbits on the Poincaré section, crises — involve finite-size objects and cannot be seen by local analysis; they are the mechanisms of crises and strange-nonchaotic transitions (Level A; src: Guckenheimer & Holmes 1990; Kuznetsov 1998).

**The elementary local bifurcations (codimension one).** With μ the bifurcation parameter:

- *Saddle-node (fold):* ẋ = μ − x² — a pair of fixed points (one stable, one unstable) appears/disappears at μ = 0. Normal form; universal.
- *Transcritical:* ẋ = μx − x² — two fixed points exchange stability.
- *Pitchfork (supercritical):* ẋ = μx − x³ — a symmetric fixed point loses stability and two symmetric stable branches appear.
- *Subcritical pitchfork:* ẋ = μx + x³ — unstable branches appear; requires global effects (finite-amplitude escape) for stability.
- *Hopf:* a fixed point of a flow loses stability as a complex-conjugate eigenvalue pair crosses the imaginary axis, spawning a limit cycle; normal form ż = (μ + iω)z − |z|²z.
- *Period-doubling (flip):* a periodic orbit's Floquet multiplier passes through −1; the orbit loses stability and a period-2 orbit is born — the engine of the Feigenbaum cascade.
- *Neimark–Sacker (secondary Hopf / torus bifurcation):* a pair of complex multipliers crosses the unit circle, creating an invariant 2-torus.

Each is *codimension one*: one parameter controls the crossing, and the bifurcation diagram in the (μ, state) plane has a universal shape (Level A; src: Guckenheimer & Holmes 1990; Kuznetsov 1998; Hale & Koçak 1991).

**Codimension and degeneracy.** *Codimension* is the number of independent parameters needed to unfold a degenerate bifurcation: the pitchfork without symmetry is codimension two (the symmetry x → −x is itself a hidden parameter); the Bogdanov–Takens point (zero eigenvalue of multiplicity two) is codimension two; the cusp catastrophe is codimension two. Higher codimension points organize the bifurcation diagram — they are the "organizing centers" of global dynamics (Level A; src: Guckenheimer & Holmes 1990; Arnold 1989).

**Normal forms and unfolding.** A *normal form* is the simplest equation exhibiting a given bifurcation — the local dynamics near the bifurcation point is topologically equivalent to the normal form under smooth coordinate changes (the *unfolding*). The classification of generic codimension-≤2 bifurcations of vector fields and maps is complete (Thom's catastrophe theory for gradient systems; Arnold's classification for general ones). Level A (src: Arnold 1989; Guckenheimer & Holmes 1990).

**Catastrophe theory.** For gradient systems ẋ = −∇V(**x**, μ), bifurcations of equilibria correspond to singularities of the potential *V*; Thom's classification gives seven elementary catastrophes (fold, cusp, swallowtail, butterfly, hyperbolic and elliptic umbilics, parabolic umbilic) and higher codimension ones. Catastrophe theory is the static skeleton of bifurcation theory — it predicts the universal geometry of hysteresis, bistability, and discontinuous jumps, but not the dynamics away from equilibrium (Level A; src: Thom's work as presented in Arnold 1989; Poston & Stewart via standard accounts).

**Hysteresis and bistability.** The saddle-node bifurcation creates hysteresis: as μ is swept up and down, the system follows different branches — the signature of *bistability* and first-order-like transitions. This is the bifurcation-theoretic origin of discontinuous transitions in physics (Level A; src: Guckenheimer & Holmes 1990).

## 3.12 Routes to chaos: the phenomenological vocabulary

The *routes to chaos* are the canonical parameter-space pathways by which a system transitions from regular to chaotic behavior. Each route has a distinct signature in time series, power spectra, and bifurcation diagrams.

**Period-doubling cascade.** A periodic orbit undergoes successive flip bifurcations: period 1 → 2 → 4 → 8 → … → ∞, accumulating at μ_∞ with universal ratios δ ≈ 4.6692 (parameter spacing) and α ≈ 2.5029 (orbit width) — Feigenbaum's constants (§2.11). The signature is a sequence of subharmonic peaks in the power spectrum and a period-doubling tree in the bifurcation diagram. Level A (src: Feigenbaum 1978, 1979; May 1976).

**Intermittency.** The system alternates laminar (nearly periodic) phases with chaotic bursts; three types correspond to the local bifurcation producing the bottleneck — saddle-node (Type I), subcritical Hopf (Type II), subcritical period-doubling (Type III). Mean laminar length scales as ⟨τ⟩ ∝ |μ − μ_c|^{−1/2} for Type I (Level A; src: Pomeau & Manneville 1980; Bergé, Pomeau & Vidal 1984).

**Quasiperiodicity breakdown.** A 2-torus (two incommensurate frequencies) loses stability — either by the Ruelle–Takens–Newhouse scenario (torus → strange attractor after finitely many bifurcations) or by frequency locking into periodicity then chaos. The signature is the appearance of a second incommensurate frequency followed by broadband noise. Level A for the scenario's existence; Level B for its dominance in specific fluids (src: Ruelle & Takens 1971; Newhouse, Ruelle & Takens 1978 via standard accounts).

**Crises.** Sudden global changes: interior crisis (attractor expands), boundary crisis (attractor destroyed → transient chaos), attractor merging. The signature is an abrupt jump in attractor size or lifetime scaling; crises are the mechanism by which chaos appears/disappears without a local bifurcation (Level A; src: Ott, Grebogi & Yorke 1980; Grebogi & Ott 1982).

**Strange nonchaotic attractors (SNAs).** At the boundary between quasiperiodicity and chaos, a geometrically strange (fractal) attractor can exist *without* a positive Lyapunov exponent — trajectories are aperiodic but non-chaotic. SNAs arise in quasiperiodically forced systems (e.g., the quasiperiodically forced damped pendulum, the Harper map) and are characterized by a zero largest Lyapunov exponent coexisting with fractal geometry. Their existence was established by Grebogi, Ott, Pelikan, and Yorke (1984); rigorous proofs for specific models followed (Level B for existence in models; Level C for universality — the phenomenon is real but its genericity is debated; src: Ott 2002; Cvitanović et al. ChaosBook; flag: original 1984 PRL not in bibliography, cited via secondary sources).

**On-off and eyelet intermittency.** Variants where chaos switches on/off (on-off) or via "eyelet" periodic windows (eyelet) — refinements of the basic three types, important in coupled-map and spatiotemporal systems (Level B; src: Ott 2002; Kaneko & Tsuda 2003 for the broader intermittency taxonomy).

**Chaotic transients and transient chaos.** Before settling on an attractor, trajectories can exhibit long chaotic transients — especially near crises. The mean transient lifetime scales as a power law near the crisis parameter (Level A; src: Grebogi, Ott & Yorke 1983; Ott, Grebogi & Yorke 1980).

**Routes vocabulary summary.** The four canonical routes — period doubling, intermittency, quasiperiodicity breakdown, crises — are not exhaustive but are the empirically dominant ones; SNAs and transient chaos are the boundary cases. The choice of route is system-specific; the *universality* (Feigenbaum constants, crisis exponents, intermittency scaling) is what makes the routes more than taxonomy (Level A; src: Ott 2002; Strogatz 2018).

## 3.13 Hamiltonian-specific vocabulary: KAM tori, cantori, stochastic layers, Arnold diffusion

Hamiltonian systems have their own chaos vocabulary, rooted in the symplectic structure (volume preservation) that forbids attractors.

**KAM tori.** For a near-integrable Hamiltonian *H* = *H*₀(*I*) + ε*H*₁(*I*, θ), most invariant tori of the integrable system survive perturbation: the KAM theorem guarantees persistence of tori whose frequency vector ω = ∂*H*₀/∂*I* satisfies a Diophantine condition |**k**·ω| ≥ γ/|**k**|^τ for all integer vectors **k** ≠ 0, provided ε is small enough. The surviving tori occupy a phase-space measure → 1 as ε → 0 (Level A; src: Kolmogorov 1954; Arnold 1963; Moser 1962; de la Llave 2000 for modern treatment).

**Cantori and Aubry–Mather sets.** When a KAM torus breaks (as ε increases or ω fails Diophantine conditions), it does not vanish instantly: Greene's residue criterion and Aubry–Mather theory show it transforms into a **cantorus** — a Cantor-set invariant set that is a graph over the angle but has gaps — or, for rational rotation numbers, into periodic orbits (Birkhoff orbits) or Aubry–Mather sets (minimizers of the action). The cantorus is the "ghost" of the torus: trajectories can leak through its gaps, producing slow diffusion (Level A for existence; Level B for detailed transport properties; src: Mather 1982; Greene 1979; Aubry via standard accounts in MacKay's *Dynamical Systems and Chaos*, cited via Katok & Hasselblatt 1995).

**Stochastic layers and separatrix chaos.** Near a separatrix — the invariant manifold dividing librational from rotational motion — the perturbation destroys the separatrix and creates a thin **stochastic layer**: a chaotic band of trajectories that wander in angle but are confined in action. The layer's width grows with perturbation strength; it is the local seat of Hamiltonian chaos (Level A; src: Chirikov 1979; Lichtenberg & Lieberman 1992).

**Resonance overlap criterion.** Chirikov's criterion: chaos becomes global when neighboring resonances overlap — the half-width of a resonance in action space exceeds half the spacing between resonances. For the standard map, the criterion is *K* ≳ 1 (Level A; src: Chirikov 1959/1979).

**Arnold diffusion.** In systems with ≥ 2 degrees of freedom, trajectories can drift along the *web of resonances* — a connected network of resonant channels through phase space — gaining energy indefinitely (Arnold diffusion). The rigorous threshold, correcting Inst-01's error (Errata C-02.1), is: *n* ≥ 2 degrees of freedom for a-priori-unstable systems (where whiskered tori/NHIMs provide hyperbolic structure), and *n* ≥ 3 for a-priori-stable systems (where tori are elliptic and no NHIM exists). Arnold's original 1964 example had 2½ degrees of freedom (two fast angles + one slow). The diffusion timescale is exponentially long in 1/ε but much shorter than Nekhoroshev's stability time exp(*c*/ε^a) — Arnold diffusion is the mechanism by which "stable" Hamiltonian systems eventually thermalize (Level A for existence; Level B for timescale estimates; src: Arnold 1964; Nekhoroshev 1977; de la Llave 2000; Broer, Huitema & Takens 1991).

**Adiabatic invariants and action variables.** In slowly varying Hamiltonian systems, the action *J* = ∮*p* dq is approximately conserved (adiabatic invariant); its breakdown near separatrices signals chaos. Small divisors — denominators |**k**·ω| in perturbation series — are the mathematical origin of both KAM survival (Diophantine protection) and Arnold diffusion (resonant channels) (Level A; src: Arnold 1989; Lichtenberg & Lieberman 1992).

**Birkhoff islands and stickiness.** In mixed phase space, regular islands are surrounded by sticky chaotic layers — trajectories linger near island boundaries for long times, producing anomalous transport and long-time correlations. This is the Hamiltonian counterpart of crisis-induced transients (Level B; src: Zaslavsky's work via standard accounts; Chirikov 1979).

## 3.14 Synchronization concepts: phase locking, Arnold tongues, generalized synchronization

Synchronization is the entrainment of coupled oscillators — the most successful application of chaos theory to complex systems.

**Phase locking and Arnold tongues.** Two oscillators with natural frequencies ω₁, ω₂ coupled with strength *K* lock when |ω₁ − ω₂| < *K*·(coupling function): their phase difference becomes constant, and their frequency ratio becomes rational *p*:*q*. In the (detuning, *K*) plane, each *p*:*q* resonance occupies a wedge-shaped **Arnold tongue** — wider at strong coupling, narrowing to a point at *K* = 0. The tongues for different *p*:*q* overlap at large *K*, producing complex mode-locked regions (Level A; src: Arnold 1984/1989 for the circle-map theory; Pikovsky, Rosenblum & Kurths 2001).

**Devil's staircase and rotation number.** For the circle map θ_{n+1} = θ_n + Ω − (*K*/2π) sin θ_n, the rotation number ρ(Ω, *K*) = lim (θ_n − θ_0)/n is a nondecreasing function of Ω that is constant on intervals (mode-locked plateaus) — the **devil's staircase** — with irrational values only on a Cantor set of Ω of positive measure for *K* below critical. The staircase is the phase-locking diagram made rigorous (Level A; src: Herman 1979; de la Llave 2000).

**Types of synchronization.** Beyond complete synchronization (identical trajectories, Pecora–Carroll 1990), several weaker forms exist:

- *Phase synchronization:* phases lock but amplitudes remain independent — common in nonidentical chaotic oscillators.
- *Generalized (lag) synchronization:* there is a smooth functional relation **y**(t) = *H*(**x**(t − τ)) between driver and response — Pyragas' delayed-feedback control exploits this.
- *Anticipatory synchronization:* the response predicts the driver — possible with advanced coupling.
- *Amplitude death / oscillator death:* coupling stabilizes the trivial fixed point, quenching oscillations entirely.

Level A for definitions and existence; Level B for prevalence in specific systems (src: Pikovsky, Rosenblum & Kurths 2001; Strogatz 2003).

**Chimera states.** In networks of identical oscillators, coherent and incoherent domains can coexist — a chimera state (Abrams & Strogatz 2004; not in bibliography, cited via ChaosBook and Pikovsky et al. 2001). Level B for existence in models; Level C for physical realizability — chimeras are theoretically robust but experimentally delicate (flag: recent literature; src: Cvitanović et al. ChaosBook; arXiv:chao-dyn for current status).

**Master stability function.** For a network of coupled identical oscillators, the master stability function — the largest Lyapunov exponent of the *variational equation for transverse perturbations* — determines synchronizability: negative MSF ⇒ stable synchronization manifold. This reduces network synchronizability to a spectral property of the coupling matrix (Level A; src: Pecora & Carroll 1990 for the conditional-Lyapunov formulation; Pikovsky et al. 2001 for the MSF formalism).

## 3.15 Quantum chaos vocabulary

Quantum chaos is the study of quantum systems whose classical limit is chaotic; its vocabulary is distinct from classical chaos.

**Level statistics.** The energy-level spacing distribution *P*(*s*) (with *s* measured in mean level spacings) distinguishes integrable from chaotic systems: integrable systems show Poisson statistics *P*(*s*) = e^{−s} (level clustering, crossings allowed), while chaotic systems show Wigner–Dyson statistics — for time-reversal-invariant systems the GOE surmise *P*(*s*) ≈ (π*s*/2)e^{−πs²/4} — with strong level repulsion (Level A as empirical universality; Level B for theoretical justification via the Bohigas–Giannoni–Schmit conjecture and semiclassical periodic-orbit theory; src: Bohigas, Giannoni & Schmit 1984 via Haake 2001 and Stockmann 1999).

**Gutzwiller trace formula.** The quantum density of states is a sum over classical periodic orbits: g(*E*) ≈ Σ_γ *A*_γ cos(*S*_γ(*E*)/ħ − π*μ*_γ/2), where *S*_γ is the classical action, *A*_γ the stability amplitude, *μ*_γ the Maslov index. This is the rigorous bridge between classical periodic orbits and quantum spectra — the foundation of all semiclassical chaos theory (Level A; src: Gutzwiller 1971, 1990).

**Scars.** Unstable periodic orbits of the classical system leave imprints on quantum eigenfunctions — *scars*: enhanced probability density along the classical orbit, discovered by Heller (1984; not in bibliography, cited via Haake 2001 and Stockmann 1999). Level B for existence; Level C for their statistical significance.

**Dynamical localization.** In the quantum kicked rotor (the quantum analog of the standard map), classical chaos leads not to unbounded momentum diffusion but to *exponential localization* in momentum space — the quantum suppression of classical chaos, analogous to Anderson localization in disordered solids. Demonstrated theoretically (Fishman et al. 1982) and experimentally in atom-optics kicked-rotor experiments (Moore et al. 1995; not in bibliography, cited via Haake 2001, Stockmann 1999) (Level A for the phenomenon; Level B for the experiments).

**OTOC and scrambling.** The out-of-time-ordered correlator C(*t*) = ⟨[W(*t*), V(0)]²⟩ measures the growth of operator noncommutativity — the quantum analog of sensitivity to initial conditions. In chaotic systems C(*t*) ~ e^{λ*t} with λ* ≈ the classical Lyapunov exponent (Level B; src: Maldacena–Shenker–Stanford and related work via arXiv:chao-dyn; the precise correspondence λ* = λ_classical is conjectural, Level C/D).

**ETH and thermalization.** The eigenstate thermalization hypothesis (ETH) proposes that individual energy eigenstates of chaotic many-body systems encode thermal expectation values — the mechanism by which isolated quantum systems thermalize. Level C/D (active research; src: arXiv:chao-dyn; reviews via ChaosBook).

## 3.16 Terminology distinctions (master table)

The following table distinguishes the discipline's most-confused term pairs. Each row gives the distinction in one line; full treatments are in the cited sections.

| # | Term A | Term B | Distinction |
|---|--------|--------|-------------|
| 1 | Chaos | Randomness | Deterministic aperiodicity vs. stochastic noise; chaos is reproducible, randomness is not (§3.6). |
| 2 | Chaos | Turbulence | Chaos is a property of trajectories; turbulence is a specific chaotic flow regime (§7.7). |
| 3 | Sensitive dependence | Unpredictability | SDIC is exponential divergence; unpredictability is finite-precision epistemic limit (§2.18). |
| 4 | Strange attractor | Chaotic attractor | Strange = fractal geometry; chaotic = positive Lyapunov; they usually coincide but are distinct properties (§3.3). |
| 5 | Fractal | Self-similar | Fractal = noninteger dimension; self-similar = scale-invariant structure (implies fractal, not conversely) (§3.9). |
| 6 | SRB measure | Physical measure | SRB = smooth-on-unstable condition; physical = positive-Lebesgue basin; SRB measures are physical for Axiom-A (§3.10). |
| 7 | Invariant measure | SRB measure | Invariant = preserved by dynamics; SRB = the specific physical one for dissipative chaos (§3.10). |
| 8 | Ergodicity | Mixing | Ergodic = time avg = space avg; mixing = correlations decay to zero (stronger) (§3.10). |
| 9 | Mixing | K-automorphism | K = countable generator with trivial tail; implies mixing, not conversely (§3.10). |
| 10 | K-automorphism | Bernoulli | Bernoulli = i.i.d.-like statistics; strongest chaos; K is weaker (§3.10). |
| 11 | Ergodic theorem | Mixing | Birkhoff gives time averages; mixing gives decay of correlations — different theorems (§4.4). |
| 12 | KS entropy | Topological entropy | Metric = measure-dependent information rate; topological = orbit-counting supremum; h_top ≥ h_KS (§3.8). |
| 13 | KS entropy | Shannon entropy | KS = dynamical information production rate; Shannon = static distribution entropy (§3.8). |
| 14 | Box dimension | Hausdorff dimension | Box = covering by equal boxes; Hausdorff = optimal cover by arbitrary sets; coincide for self-similar (§3.9). |
| 15 | Correlation dimension | Information dimension | D₂ from pair correlations; D₁ from information content; D₁ ≥ D₂ generally (§3.9). |
| 16 | Kaplan–Yorke dim | Correlation dim | D_KY from Lyapunov spectrum (conjectural); D₂ measured from data; close but distinct (§3.7, §3.9). |
| 17 | Lyapunov exponent | FTLE | Asymptotic limit vs. finite-time window; FTLE is distribution, not single number (§3.7). |
| 18 | Largest Lyapunov | Sum of exponents | λ₁ = chaos indicator; Σλᵢ = volume contraction rate (§3.7). |
| 18a | Kaplan–Yorke | Pesin formula | D_KY relates exponents to dimension; Pesin relates positive exponents to entropy (§3.7–3.8). |
| 19 | KAM torus | Cantorus | Smooth surviving torus vs. Cantor-set remnant after breakup (§3.13). |
| 20 | Cantorus | Strange attractor | Cantorus = Hamiltonian, zero-measure gaps; strange attractor = dissipative, positive measure basin (§3.13 vs §3.3). |
| 21 | Stochastic layer | Strange attractor | Thin chaotic band near separatrix vs. global chaotic attractor (§3.13). |
| 22 | Arnold diffusion | Resonance overlap | Slow drift along resonance web vs. local criterion for chaos onset (§3.13). |
| 23 | Adiabatic invariant | KAM torus | Approximate conserved action vs. exact surviving torus (§3.13). |
| 24 | Small divisors | Resonances | Denominators |k·ω| small cause both KAM protection and Arnold diffusion (§3.13). |
| 25 | Phase locking | Frequency locking | Phase difference constant vs. frequency ratio rational; related but distinct (§3.14). |
| 26 | Arnold tongue | Devil's staircase | Wedge in (detuning,K) plane vs. rotation-number function; tongues are the 2D picture, staircase the 1D slice (§3.14). |
| 27 | Complete sync | Phase sync | Identical trajectories vs. locked phases only (§3.14). |
| 28 | Phase sync | Generalized sync | Phase-only locking vs. smooth functional relation y=H(x) (§3.14). |
| 29 | Generalized sync | Anticipatory sync | Response lags vs. predicts driver (§3.14). |
| 30 | Chimera | Amplitude death | Coherent+incoherent coexistence vs. oscillation quenching (§3.14). |
| 31 | Bifurcation | Crisis | Local parameter-induced change vs. global attractor collision (§3.11–3.12). |
| 32 | Codimension | Degeneracy | Number of parameters to unfold vs. failure of genericity (§3.11). |
| 33 | Normal form | Unfolding | Simplest representative vs. family of perturbations (§3.11). |
| 34 | Saddle-node | Pitchfork | Imbalanced pair creation vs. symmetric pitchfork (needs symmetry) (§3.11). |
| 35 | Hopf | Neimark–Sacker | Continuous-time limit cycle birth vs. discrete-time torus birth (§3.11). |
| 36 | Period-doubling | Torus bifurcation | Flip (multiplier −1) vs. complex pair crossing unit circle (§3.11). |
| 37 | Local bifurcation | Global bifurcation | Eigenvalue-driven vs. finite-size object collision (§3.11). |
| 38 | Homoclinic | Heteroclinic | Orbit returns to same saddle vs. connects two saddles (§3.11, §4.3). |
| 39 | Route to chaos | Bifurcation | Parameter path to chaos vs. single qualitative change (§3.12). |
| 40 | Period-doubling route | Intermittency route | Cascade of flips vs. laminar-chaotic alternation (§3.12). |
| 41 | Intermittency I | Intermittency II/III | Saddle-node vs. subcritical Hopf/flip bottlenecks (§3.12). |
| 42 | Crisis | Intermittency | Attractor size jump vs. temporal burst pattern (§3.12). |
| 43 | SNA | Strange attractor | Fractal + zero LE vs. fractal + positive LE (§3.12). |
| 44 | Transient chaos | Permanent chaos | Finite chaotic episode vs. asymptotic chaotic attractor (§3.12). |
| 45 | Riddled basin | Fractal basin | Measure-zero holes in basin vs. fractal boundary (§3.4). |
| 46 | Wada basin | Riddled basin | Three+ basins share every boundary point vs. two-basin riddling (§3.4). |
| 47 | Multistability | Bistability | Multiple coexisting attractors vs. exactly two (§3.4). |
| 48 | Devaney chaos | Li–Yorke chaos | Topological (transitive+dense periodic) vs. combinatorial (scrambled set) (§3.6). |
| 49 | Li–Yorke chaos | Measure-theoretic chaos | Scrambled orbits vs. positive KS entropy (§3.6). |
| 50 | Topological mixing | Ergodicity | Open-set intersection vs. invariant-set triviality (§3.10). |
| 51 | Flow | Map | Continuous-time group property vs. discrete iteration (§3.1). |
| 52 | Poincaré map | Stroboscopic map | Return to codim-1 surface vs. fixed-interval sampling (§3.1). |
| 53 | Fixed point | Periodic orbit | Period-1 vs. period-n invariant set (§3.3). |
| 54 | Limit cycle | Torus | Periodic orbit vs. quasiperiodic 2-torus (§3.4). |
| 55 | Stable manifold | Unstable manifold | Forward-time attraction vs. backward-time attraction (§4.3). |
| 56 | Center manifold | Stable manifold | Zero-real-part eigenvalues vs. negative real parts (§4.3). |
| 57 | Hartman–Grobman | Linearization | Topological conjugacy near hyperbolic point vs. naive linear approx (§4.3). |
| 58 | Hyperbolic | Structurally stable | No eigenvalues on imaginary axis vs. perturbation-invariant portrait (§3.3, §4.3). |
| 59 | Lyapunov stability | Asymptotic stability | Bounded perturbations vs. convergence to equilibrium (§3.2). |
| 60 | Orbital stability | Lyapunov stability | Nearby orbits stay close vs. nearby points stay close (§3.2). |
| 61 | Floquet theory | Variational equation | Periodic-coefficient solutions vs. general tangent dynamics (§4.1). |
| 62 | Monodromy matrix | Floquet multipliers | State transition over one period vs. its eigenvalues (§4.1). |
| 63 | Picard–Lindelöf | Peano existence | Unique solution (Lipschitz) vs. existence only (continuous) (§4.1). |
| 64 | Schwarzian derivative | Second derivative | f'''/f'−(3/2)(f''/f')² vs. curvature; negative ⇒ ≤1 attracting orbit (§4.2). |
| 65 | Conjugacy | Semi-conjugacy | Homeomorphic equivalence vs. many-to-one projection (§4.2). |
| 66 | Shift space | Subshift of finite type | Full symbolic dynamics vs. forbidden-word restriction (§4.2, §4.6). |
| 67 | Horseshoe | Smale attractor | Hyperbolic invariant set vs. attracting strange set (§2.8, §4.3). |
| 68 | Markov partition | Symbolic dynamics | Rectangle partition enabling coding vs. the coding itself (§4.6). |
| 69 | NHIM | KAM torus | Normally hyperbolic invariant manifold vs. elliptic torus (§3.13, §10.5). |
| 70 | Separatrix | Stochastic layer | Unperturbed invariant boundary vs. perturbed chaotic band (§3.13). |
| 71 | Integrable | Near-integrable | Exact action-angle vs. small perturbation of integrable (§3.13). |
| 72 | Diophantine | Resonant | |k·ω| bounded below vs. exact resonance (§3.13). |
| 73 | Quantum chaos | Classical chaos | Quantum signatures of chaotic classical limit vs. the classical dynamics itself (§3.15). |
| 74 | Level repulsion | Level clustering | Wigner–Dyson vs. Poisson spacing statistics (§3.15). |
| 75 | Scars | Dynamical localization | Eigenfunction enhancement on orbits vs. momentum-space exponential decay (§3.15). |
| 76 | OTOC | Loschmidt echo | Operator growth vs. state reversal fidelity (§3.15). |
| 77 | ETH | MBL | Eigenstate thermalization vs. many-body localization (integrable-like) (§3.15, §10.11). |
| 78 | Symplectic | Volume-preserving | Hamiltonian structure (canonical) vs. general divergence-free (§4.1). |
| 79 | Dissipative | Conservative | Phase-space contraction vs. volume preservation (§3.4, §3.13). |
| 80 | Shadowing | Ergodic theorem | Pseudo-orbit tracking vs. time-average convergence — different guarantees (§4.12). |
| 81 | SOC | Chaos | Self-organized criticality (scale-free avalanche statistics) vs. deterministic chaos (§1.4). |
| 82 | Chaos-based RNG | True randomness | Deterministic chaotic map vs. quantum/stochastic randomness (§9.4). |
| 83 | Predictability horizon | Lyapunov time | Time to lose initial info vs. 1/λ₁ characteristic time (§2.18, §3.7). |
| 84 | Arnold diffusion | Chaos | Slow resonance-web drift (can be weakly chaotic) vs. exponential divergence (§3.13). |
| 85 | N-body chaos | Few-body chaos | Many-body Hamiltonian chaos (→D50) vs. few-degree-of-freedom chaos (§1.4, §10.10). |

## 3.17 Common misconceptions catalog

The following misconceptions recur in the literature and popular accounts; each is corrected with the rigorous statement.

1. **"Chaos means random."** False. Chaos is deterministic; the irregularity is generated by the dynamics, not by noise. A chaotic trajectory is exactly reproducible given exact initial conditions (§3.6).
2. **"Chaos violates determinism."** False. The equations are deterministic; unpredictability is epistemic (finite precision + exponential divergence). Laplace's demon fails on information grounds, not on indeterminacy (§2.18).
3. **"The butterfly effect means a butterfly can cause a hurricane."** The rigorous statement is that the *predictability horizon* is finite: τ ~ (1/λ₁) ln(1/ε). The butterfly does not create the storm; it limits our ability to predict it (§2.18, §3.7).
4. **"Positive Lyapunov exponent ⟺ chaos."** Almost: positive λ₁ on an attractor is the signature of chaos, but one must specify the measure — a system can have positive exponents on a measure-zero set without being chaotic on the physical measure (§3.7, §3.10).
5. **"Fractal dimension is a single number."** False: there are at least five dimension notions (Hausdorff, box, information, correlation, Renyi spectrum) that coincide for simple fractals but differ for strange attractors (§3.9).
6. **"All strange attractors are chaotic."** A strange attractor has fractal geometry; chaos requires positive Lyapunov exponents. SNAs are fractal but non-chaotic (§3.12). Conversely, a chaotic set need not be an attractor (chaotic saddles, §2.12).
7. **"KAM tori are destroyed by any perturbation."** False: KAM tori persist for sufficiently small perturbation and Diophantine frequencies; only resonant tori break immediately (§3.13).
8. **"Arnold diffusion requires 3 degrees of freedom."** Corrected in Errata C-02.1: 2 DOF suffice for a-priori-unstable systems; 3 for a-priori-stable; Arnold's example was 2½ DOF (§3.13).
9. **"Synchronization requires identical systems."** False: phase synchronization works for nonidentical oscillators; generalized synchronization allows functional (not identical) relations (§3.14).
10. **"Quantum chaos means quantum randomness."** False: quantum chaos is about spectral and wavefunction signatures of classically chaotic dynamics — level repulsion, scars, localization — not about stochastic quantum evolution (§3.15).
11. **"The logistic map at r = 4 is 'as chaotic as possible'."** It is fully chaotic (λ = ln 2, 1 bit/iterate) but "maximally chaotic" is meaningless — different systems have different entropy rates (§3.8).
12. **"Chaos is a low-dimensional phenomenon."** False: high-dimensional chaos (many positive exponents, spatiotemporal chaos) is generic in spatially extended systems; the low-dimensional examples are pedagogically convenient (§10.10).
13. **"Bifurcations are always local."** False: crises and homoclinic bifurcations are global — they involve finite-size objects and cannot be detected by linearization (§3.11).
14. **"Ergodicity implies predictability."** False: ergodic systems have time averages = space averages but individual trajectories remain unpredictable if chaotic (§3.10).
15. **"The Kaplan–Yorke dimension is exact."** It is a conjecture proven only for hyperbolic systems with SRB measures; for nonhyperbolic attractors (Lorenz, Hénon) it is a well-supported estimate (§3.7).
16. **"Strange attractors have zero volume but positive measure."** The attractor itself has Lebesgue measure zero; the SRB measure is supported on it but is singular — "positive measure" refers to the basin, not the attractor (§3.10).
17. **"Chaos control requires knowing the equations."" Pyragas delayed feedback requires only the period of the target orbit, not its location or the full equations (§2.16, §10.8).
18. **"SOC and chaos are the same."** Self-organized criticality produces scale-free statistics without fine-tuning; chaos requires deterministic nonlinear dynamics; they are distinct mechanisms (§1.4).
19. **"Quantum chaos violates the correspondence principle."** No: quantum chaos is the quantum signature *of* classical chaos; the classical limit is recovered as ħ → 0 (§3.15).
20. **"All coupled chaotic systems synchronize."** False: synchronization requires negative conditional Lyapunov exponents — a specific coupling condition, not a generic property (§3.14).

---

# PART 4 — MATHEMATICAL FOUNDATIONS (Part A)

*(Part 4 Part A in this installment: §§4.1–4.4, the ODE/map/linearization/ergodic foundations. Part 4 Part B — operator theory, symbolic dynamics, fractal geometry, Lyapunov theory, thermodynamic formalism, Hamiltonian structure, numerics, delay systems — begins Installment 4.)*

## 4.1 Ordinary differential equations: existence, flows, variational equations, Floquet theory

**Picard–Lindelöf theorem.** For ẋ = *f*(**x**, *t*) with *f* continuous in *t* and Lipschitz in **x** on a domain, there exists a unique local solution through any initial condition; the solution extends to a maximal interval. Without Lipschitz continuity, existence may hold (Peano) but uniqueness fails — the classic counterexample ẋ = √|x| has non-unique solutions through x = 0. For smooth *f* (C¹ or better), solutions are C¹ and depend smoothly on initial conditions and parameters — the foundation of all bifurcation theory. Level A (src: Arnold 1992; Hale & Koçak 1991).

**Flows.** The solution map Φᵗ(**x**₀) = **x**(*t*; **x**₀) defines a flow: Φ⁰ = id, Φ^{t+s} = Φᵗ ∘ Φˢ. The vector field *f* is the infinitesimal generator: *f*(**x**) = d/dt Φᵗ(**x**)|_{t=0}. Flows preserve the orientation of time and, for divergence-free *f*, preserve phase-space volume (Liouville's theorem for Hamiltonian systems) (Level A; src: Arnold 1989; Guckenheimer & Holmes 1990).

**Variational equation.** The derivative of the flow with respect to initial conditions, Φᵗ_{**x**₀} = D_{**x**₀}Φᵗ, satisfies the *variational equation*:

(d/dt) Φᵗ_{**x**₀} = *Df*(**x**(*t*)) Φᵗ_{**x**₀},  Φ⁰_{**x**₀} = *I*.

This linear equation governs the evolution of infinitesimal perturbations — the tangent dynamics — and its singular values give the finite-time Lyapunov exponents (§3.7). Level A (src: Guckenheimer & Holmes 1990).

**Floquet theory.** For a *T*-periodic linear system ẋ = *A*(*t*)**x** with *A*(*t*+*T*) = *A*(*t*), the state transition matrix Φ(*t*) over one period — the **monodromy matrix** *M* = Φ(*T*) — determines stability: solutions are *x*(*t*) = *P*(*t*)e^{*Bt*} with *P*(*t*+*T*) = *P*(*t*) periodic, and the eigenvalues μᵢ of *M* (the **Floquet multipliers**) give the Floquet exponents λᵢ = (1/*T*) ln μᵢ. The orbit is asymptotically stable iff all |μᵢ| < 1, unstable if any |μᵢ| > 1, and marginally stable if all |μᵢ| = 1 (Level A; src: Hale & Koçak 1991; Arnold 1989). For a periodic orbit of a *nonlinear* system, the variational equation is a periodic linear system — Floquet theory applies directly to stability of limit cycles and periodic orbits.

**Example: parametric oscillator.** The Mathieu equation ẍ + (δ + ε cos *t*)*x* = 0 is the paradigm: for certain (δ, ε) the trivial solution is unstable (parametric resonance) despite the unforced system being stable — the mechanism of pump-driven instabilities in fluids, circuits, and celestial mechanics (Level A; src: Arnold 1989; Lichtenberg & Lieberman 1992).

## 4.2 Difference equations and maps

**Iteration and stability.** A map *f*: *M* → *M* generates sequences *x*_{n+1} = *f*(*x*_n). A fixed point *x*_* satisfies *f*(*x_*) = *x_*; it is asymptptically stable if all eigenvalues of *Df*(*x_*) lie inside the unit circle, unstable if any lie outside, and nonhyperbolic if any lie on it (Level A; src: Devaney 1986; Alligood, Sauer & Yorke 2000).

**Periodic orbits of maps.** A period-*n* orbit {x₁, …, x_n} is a fixed point of *f*ⁿ; its stability is determined by the eigenvalues of *Df*ⁿ at the orbit (the product of the Jacobian matrices along it). The multiplier λ = product of eigenvalues determines bifurcation type: λ = 1 (saddle-node), λ = −1 (period-doubling), complex pair on unit circle (Neimark–Sacker) (Level A; src: Kuznetsov 1998).

**Schwarzian derivative.** For a C³ map *f* on an interval, the Schwarzian derivative is

S*f* = *f*'''/*f*' − (3/2)(*f*''/*f*')².

The **Singer theorem**: if S*f* < 0 on the interval, then *f* has at most one attracting periodic orbit — a powerful tool for proving uniqueness of attractors in one-dimensional maps. The logistic map has S*f* < 0 everywhere, guaranteeing at most one attractor for each parameter value (Level A; src: Devaney 1986; Alligood, Sauer & Yorke 2000; the original Singer 1978 paper is not in the bibliography — cited via standard texts).

**Conjugacy and semi-conjugacy.** Two maps *f*, *g* are *topologically conjugate* if there is a homeomorphism *h* with *f* ∘ *h* = *h* ∘ *g* — they have identical qualitative dynamics. *Semi-conjugacy* relaxes *h* to a continuous surjection: many dynamics share the same "skeleton." The logistic map at r = 4 is semi-conjugate to the tent map via h(x) = sin²(πx/2)-type transformations — this is why its Lyapunov exponent is exactly ln 2 (Level A; src: Alligood, Sauer & Yorke 2000; Cvitanović et al. ChaosBook).

**Symbolic dynamics of maps.** The shift map σ on Σ₂ = {0,1}^ℤ is the universal model: Smale's horseshoe is conjugate to σ (restricted to the invariant set); the logistic map at r = 4 is semi-conjugate to σ; subshifts of finite type (SFTs) are the tractable subclass corresponding to Markov partitions (Level A; src: Smale 1967; Katok & Hasselblatt 1995; full treatment deferred to §4.6).

## 4.3 Linearization, stable/unstable/center manifolds, Hartman–Grobman

**Hartman–Grobman theorem.** Near a *hyperbolic* fixed point *x*_* (no eigenvalues of *Df*(*x_*) on the unit circle for maps, or with zero real part for flows), the nonlinear dynamics is *topologically conjugate* to its linearization: there is a homeomorphism *h* (not necessarily smooth) such that *h* ∘ *f* = *D**f*(*x_*) ∘ *h* in a neighborhood of *x_*. The theorem fails for nonhyperbolic points (centers, Bogdanov–Takens) where nonlinear terms dominate — precisely where bifurcations live (Level A; src: Guckenheimer & Holmes 1990; Katok & Hasselblatt 1995).

**Stable, unstable, and center manifolds.** At a hyperbolic fixed point, the tangent space splits as *E*^s ⊕ *E*^u (stable ⊕ unstable) according to eigenvalue moduli; the **stable manifold theorem** guarantees the existence of smooth invariant manifolds *W*^s(*x_*) and *W*^u(*x_*) tangent to these subspaces, consisting of all points converging to *x_* in forward (resp. backward) time. At a nonhyperbolic point, a **center manifold** *W*^c exists tangent to the center subspace (eigenvalues on the unit circle / imaginary axis); the dynamics on *W*^c captures all local bifurcations — reducing a high-dimensional problem to a low-dimensional one (Level A; src: Guckenheimer & Holmes 1990; Kuznetsov 1998).

**Homoclinic and heteroclinic orbits.** A *homoclinic orbit* is a trajectory that approaches the same saddle in both forward and backward time; a *heteroclinic orbit* connects two different saddles. Transverse homoclinic intersections imply the existence of a horseshoe (Smale's theorem): infinitely many periodic orbits, sensitive dependence, symbolic dynamics — the rigorous mechanism of chaos in both dissipative and Hamiltonian systems (Level A; src: Smale 1967; Guckenheimer & Holmes 1990).

**Resonance conditions.** The failure of smooth linearization (beyond topological) is governed by *resonance conditions*: eigenvalue relations λ_i = Σ m_j λ_j with nonnegative integers m_j, Σ m_j ≥ 2. Nonresonant systems admit smooth linearization (Poincaré–Dulac theorem); resonant ones require normal-form transformations (Level A; src: Arnold 1992; Guckenheimer & Holmes 1990).

## 4.4 Ergodic theory: Birkhoff, Khinchin, Oseledets

This section states the three theorems that make the statistical description of chaos rigorous.

**Measure-preserving systems.** A quadruple (*X*, ℬ, μ, *T*) with *T*: *X* → *X* measurable and μ(*T*⁻¹*A*) = μ(*A*) for all *A* ∈ ℬ. The system is *ergodic* if every invariant set (*T*⁻¹*A* = *A*) has μ(*A*) ∈ {0, 1}.

**Birkhoff's pointwise ergodic theorem (1931).** For any measure-preserving system and any *g* ∈ L¹(μ), the limit

*g*̄(*x*) = lim_{N→∞} (1/N) Σ_{n=0}^{N−1} *g*(*T*ⁿ*x*)

exists for μ-almost every *x* and is *T*-invariant. If the system is ergodic, *g*̄(*x*) = ∫ *g* dμ a.e. — time averages equal phase-space averages. This is the theorem that licenses computing statistical properties of chaotic systems by trajectory integration (Level A; src: Birkhoff 1931).

**Khinchin's theorem.** For *any* invariant measure μ (not necessarily ergodic), the Birkhoff average exists a.e.; the system decomposes into ergodic components indexed by invariant functions — the *ergodic decomposition*. Ergodicity is the case of a single component (Level A; src: Katok & Hasselblatt 1995).

**Oseledets' multiplicative ergodic theorem (1968).** For a C¹ diffeomorphism (or flow) preserving an ergodic measure μ, there exist numbers λ₁ > λ₂ > … > λ_k (with multiplicities) — the Lyapunov exponents — such that for μ-a.e. *x*, every tangent vector *v* ∈ T_x*X* has

lim_{n→∞} (1/n) log ‖*DT*ⁿ(*x*) *v*‖ = λᵢ

for some *i*, and the sum of exponents equals the phase-space average of the Jacobian determinant: Σᵢ mᵢ λᵢ = ∫ log |det *DT*| dμ. This is the rigorous foundation of the Lyapunov spectrum (§3.7): the exponents are metric invariants of the system+measure, independent of the trajectory (Level A; src: Oseledets 1968).

**The ergodic hierarchy.** The properties are strictly ordered: Bernoulli ⇒ K-automorphism ⇒ mixing ⇒ ergodicity ⇒ (Birkhoff averages exist). Each level adds a statement about decay of correlations or information: ergodicity gives time=space averages; mixing gives μ(*A* ∩ *T*⁻ⁿ*B*) → μ(*A*)μ(*B*); K gives trivial tail σ-algebra; Bernoulli gives i.i.d.-like statistics. For smooth chaotic systems with SRB measures, the relevant level is typically mixing or K (Level A; src: Katok & Hasselblatt 1995; Smale 1967).

**Physical measures.** A physical (natural) measure is an invariant measure whose basin has positive Lebesgue measure — almost every initial condition in the basin sees time averages converging to it. SRB measures are physical for Axiom-A attractors; their existence and uniqueness for general chaotic attractors is a major theorem of smooth ergodic theory (Young's work; Level A for Axiom-A, Level B in general; src: Sinai 1972; Ruelle 1978).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        49 — Nonlinear Dynamics and Chaos Theory
CURRENT DOCUMENT ID:   PHYS-D49
CURRENT PART:          3 COMPLETE (all §3.1–3.17) — Part 4 Part A complete (§4.1–4.4)
CURRENT CHAPTER:       Ch. 3–4 (Parts 3–4 Part A)
COMPLETED SECTIONS:    Part 3 complete (§§3.1–3.17: phase space, stability,
                       attractor taxonomy, basins, chaos definitions, Lyapunov
                       exponents, entropy, fractal dimensions, ergodic
                       concepts, bifurcation vocabulary, routes vocabulary,
                       Hamiltonian vocabulary, synchronization vocabulary,
                       quantum chaos vocabulary, terminology table ~85 pairs,
                       misconceptions catalog); Part 4 Part A complete
                       (§§4.1–4.4: ODE theory, maps, linearization, ergodic
                       theory)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 Part B (§§4.5–4.13: Koopman/Perron–Frobenius,
                       symbolic dynamics, fractal geometry, Lyapunov theory/
                       Pesin, information theory, thermodynamic formalism,
                       Hamiltonian structure, numerical foundations, delay
                       systems); Parts 5–15
APPROXIMATE WORD COUNT: 10,466 this installment (wc -w, over the ~7,000
                       target and the TOC's 8,500 estimate — Part 3 Part B
                       is concept-dense; depth prioritized per MASTER_
                       DIRECTIVE); 25,574 cumulative of 75,000 target
                       (~34.1%)
SOURCES CONSULTED:     Oseledets 1968; Sinai 1972; Ruelle 1978; Pesin 1977;
                       Birkhoff 1931; Kolmogorov 1954; Arnold 1963/1989;
                       Moser 1962; Chirikov 1959/1979; Arnold 1964;
                       Nekhoroshev 1977; Mather 1982; Greene 1979;
                       Kaplan & Yorke 1979; Grassberger & Procaccia 1983;
                       Benettin et al. 1980; Wolf et al. 1985; Feigenbaum
                       1978/79; Pomeau & Manneville 1980; Ott/Grebogi/Yorke
                       1980/1982/1983/1990; Grebogi/Ott/Yorke 1983;
                       Kennedy & Yorke 1991; Pecora & Carroll 1990;
                       Pyragas 1992; Kuramoto 1984; Pikovsky et al. 2001;
                       Gutzwiller 1971/1990; Haake 2001; Stockmann 1999;
                       Casati & Chirikov 1995; Herman 1979; Yoccoz 1995;
                       Broer 2009; de la Llave 2000; standard texts (Strogatz,
                       Guckenheimer & Holmes, Ott, Katok & Hasselblatt,
                       Alligood, Devaney, Arnold, Hale & Koçak, Kuznetsov,
                       Falconer, Cvitanović et al.)
EQUATIONS DOCUMENTED:  Lyapunov exponent definition; Kaplan–Yorke formula;
                       KS entropy definition; Pesin–Ruelle formula; correlation
                       integral; box-counting dimension; Hausdorff dimension;
                       Renyi dimensions; Birkhoff ergodic theorem; Khinchin
                       theorem; Oseledets theorem; Schwarzian derivative;
                       variational equation; monodromy matrix; Floquet
                       multipliers; Hartman–Grobman theorem; normal forms
                       (saddle-node, transcritical, pitchfork, Hopf, period-
                       doubling, Neimark–Sacker); KAM theorem statement;
                       Chirikov overlap criterion; Arnold tongues; circle map
                       rotation number; Gutzwiller trace formula; Wigner–Dyson
                       vs Poisson statistics; OTOC definition
IMPORTANT CONCEPTS ESTABLISHED: Lyapunov spectrum; FTLEs; Kaplan–Yorke
                       dimension; KS/topological/Shannon entropy; Pesin
                       formula; five fractal dimensions; Renyi spectrum;
                       ergodic/mixing/K/Bernoulli/exact hierarchy; physical/SRB
                       measures; local vs global bifurcations; codimension;
                       normal forms; catastrophe theory; hysteresis; four
                       canonical routes + SNA + transient chaos; KAM tori;
                       cantori/Aubry–Mather; stochastic layers; resonance
                       overlap; Arnold diffusion (corrected); adiabatic
                       invariants; small divisors; phase locking; Arnold
                       tongues; devil's staircase; sync types; chimera;
                       master stability function; level statistics; Gutzwiller;
                       scars; dynamical localization; OTOC; ETH; Picard–
                       Lindelöf; flows; variational equation; Floquet theory;
                       Schwarzian derivative; Singer theorem; conjugacy;
                       symbolic dynamics intro; Hartman–Grobman; stable/
                       unstable/center manifolds; homoclinic/heteroclinic;
                       Birkhoff/Khinchin/Oseledets theorems
CROSS-REFERENCES CREATED: D01/D02 (mechanics foundations), D03 (measure
                       theory, ODE theory), D07 (stat mech/ergodic bridge),
                       D08 (fluids/turbulence), D20/D24/D26 (quantum chaos),
                       D31/D35 (celestial chaos), D36/D38/D39/D42/D45
                       (applications), D46/D47 (holographic chaos), D50
                       (spatiotemporal/N-body boundary), D05 (philosophy)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: Errata C-02.1 applied at §3.13 (Arnold
                       diffusion DOF corrected to n≥2 a priori unstable /
                       n≥3 a priori stable; Arnold's example 2½ DOF)
EXACT NEXT GENERATION TASK: Write PHYS-D49-Inst-04.md — Part 4 Part B
                       (§§4.5–4.13 per TOC: Koopman operator,
                       Perron–Frobenius operator, transfer operators, Ulam's
                       method, spectral properties; symbolic dynamics: shift
                       spaces, Markov partitions, horseshoe conjugacy, SFTs;
                       fractal geometry: Hausdorff/Bowen dimension,
                       self-similarity, IFS, fractal measures; Lyapunov
                       theory: Oseledets theorem, Pesin theory, Kaplan–Yorke;
                       information theory connections: Shannon entropy, KS
                       entropy as information production; thermodynamic
                       formalism: pressure, partition functions, SRB measures;
                       Hamiltonian structure: symplectic maps, Liouville
                       theorem, action-angle variables, canonical perturbation
                       theory; numerical foundations: integration error,
                       shadowing lemma, finite-time exponents, CAP; delay &
                       infinite-dimensional chaos intro).
```
