---
title: "PHYSICS DOMAIN 49 — NONLINEAR DYNAMICS AND CHAOS THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D49-nonlinear-dynamics/installments/PHYS-D49-Inst-04.md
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
actual_word_count: "7,118 (verified by wc -w, 2026-11-24)"
completion_status: "IN PROGRESS — Installment 4"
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
ACTUAL WORD COUNT:      7,118 (verified by wc -w, 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 4
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Ordinary and Hamiltonian mechanics (D01, D02), vector
                        calculus, linear algebra, basic ODE theory,
                        functional analysis (introductory), measure theory
                        (introductory); prerequisites stated inline where used
PRIMARY SUBJECTS:       Koopman/Perron–Frobenius operators, symbolic dynamics,
                        Markov partitions, fractal geometry, Lyapunov theory/
                        Pesin theory, Shannon/KS entropy, thermodynamic
                        formalism, Hamiltonian structure, numerical and
                        rigorous methods, delay/infinite-dimensional systems
RELATED DOMAINS:        PHYS-D01, D02, D03, D07, D08, D20, D24, D26, D31,
                        D36, D38, D39, D42, D45, D46, D47, D50
MATHEMATICAL REQUIREMENTS: Operator theory on Banach spaces, measure theory,
                        symbolic dynamics, fractal geometry, symplectic geometry,
                        functional analysis, interval arithmetic
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Koopman & von Neumann 1931/32 (secondary citation);
                        Perron 1931 (secondary citation); Sinai 1972; Ruelle 1978;
                        Pesin 1977; Mather 1982; Smale 1967; see
                        plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Cvitanović et al. ChaosBook; Katok & Hasselblatt 1995;
                        Ott 2002; Robinson 1995; Schuster 1984/2005;
                        Alligood, Sauer & Yorke 2000; Guckenheimer & Holmes
                        1990; Lichtenberg & Lieberman 1992; Arnold 1989;
                        Falconer 1990; Barnsley 1988; Verhulst 1990; Devaney
                        1986; Gambaudo et al. 2000; Wiggins 2003
KNOWN LIMITATIONS:      Installments 5–12 pending; Parts 4 (complete after
                        this installment)–15 incomplete; Part 5 (equation
                        catalog) begins Installment 5
NEXT INSTALLMENT:       PHYS-D49-Inst-05.md — Part 5 (Fundamental Laws,
                        Principles & Equations: §5.1–5.11 equation catalog
                        with symbols/units/validity) + Part 6 Part A
                        (theoretical frameworks: ODE qualitative theory,
                        bifurcation framework, local/global/codimension
                        bifurcations, normal forms, catastrophe theory)
```

**Installment:** 04 · **Parts covered:** Part 4 Part B complete (§§4.5–4.13: operator theory, symbolic dynamics, fractal geometry, Lyapunov theory, information theory, thermodynamic formalism, Hamiltonian mathematics, numerical foundations, delay/infinite-dimensional systems) — **Part 4 complete as of this installment** · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2.

**Citation-convention note.** Three primary sources are not in `plan/BIBLIOGRAPHY.md`: Koopman & von Neumann (1931/32, *Proc. Nat. Acad. Sci.*), Perron's original Perron–Frobenius paper (1931), and Ulam's method paper (Ulam 1960, *Proc. Nat. Acad. Sci.*). Per the Inst-03 convention for uncovered primary sources (SNA 1984 PRL; Singer 1978), these are cited here through verified secondary treatments (Cvitanović et al. ChaosBook; Schuster; Alligood, Sauer & Yorke; Katok & Hasselblatt) and flagged for Part-15 bibliography additions. Interval-arithmetic and computer-assisted-proof primary literature (e.g., Moore; Tucker; Mischaikow) is likewise absent from the bibliography and is cited via Cvitanović et al. and standard accounts.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (Part B)

*(Part 4 Part B in this installment: §§4.5–4.13, the operator-theoretic, symbolic, fractal-geometric, Lyapunov, information-theoretic, thermodynamic-formalism, Hamiltonian, numerical, and infinite-dimensional foundations. This completes Part 4.)*

## 4.5 Operator theory: Koopman, Perron–Frobenius, transfer operators

The deepest re-formulation of dynamical systems replaces the nonlinear evolution of *points* by the *linear* evolution of *functions* or *measures*. Two dual operator families do this.

**The Koopman operator.** Let *T*: *X* → *X* be a measurable map on a measure space (*X*, ℬ, μ). The **Koopman operator** 𝒰 acts on observables *g*: *X* → ℂ by

(𝒰 *g*)(*x*) = *g*(*T* *x*),

or equivalently (𝒰 *g*) = *g* ∘ *T*. Because composition is linear, 𝒰 is a *linear* operator even when *T* is nonlinear — the central trick of modern operator-theoretic dynamics. If *T* preserves μ, 𝒰 is an isometry on L²(μ); if *T* is invertible and measure-preserving, 𝒰 is *unitary* with inverse 𝒰⁻¹ *g* = *g* ∘ *T*⁻¹. Koopman & von Neumann introduced this viewpoint in 1931–32; the original papers are not in the bibliography and are cited here through Cvitanović et al. ChaosBook and Schuster (Level A as a mathematical framework; src: Koopman & von Neumann 1931/32 via Cvitanović et al.; Schuster 1984).

**Spectral meaning.** The spectrum of 𝒰 encodes the dynamics: an eigenfunction 𝒰 *g* = e^{iω} *g* is a *Koopman mode* — a coherent oscillation at frequency ω. For an ergodic rotation on a torus, the spectrum is pure point (discrete frequencies ω = *k*·Ω); for a mixing system (e.g., a chaotic attractor), the continuous spectrum dominates and correlations decay. The distinction between point and continuous spectrum is the operator-theoretic shadow of the ergodic hierarchy §4.4: pure point spectrum ⟺ quasiperiodicity/integrability, continuous spectrum ⟺ mixing/chaos (Level A for the correspondence on standard classes; src: Katok & Hasselblatt 1995; Cvitanović et al.).

**A concrete spectral example.** For the irrational rotation *T*(*x*) = *x* + α mod 1 on the circle (α irrational), the Koopman operator acts on Fourier modes e^{2πi*nx*} by 𝒰 e^{2πi*nx*} = e^{2πi*nα} e^{2πi*nx*} — every Fourier mode is an eigenfunction with eigenvalue e^{2πi*nα} on the unit circle. The spectrum is pure point, supported on the dense countable set {e^{2πi*nα}}; no decay of correlations occurs, consistent with the rotation being ergodic but not mixing (Level A; src: Katok & Hasselblatt 1995). For the doubling map *T*(*x*) = 2*x* mod 1 preserving Lebesgue measure, the Koopman operator is a unilateral shift on Fourier modes with spectrum the full unit circle — purely continuous, the signature of mixing (in fact Bernoulli) dynamics. The contrast illustrates the spectral diagnostic: point spectrum = regular motion, continuous spectrum = chaos (Level A; src: Cvitanović et al.).

**The Perron–Frobenius operator.** The adjoint operator 𝒫 acts on densities (or measures): for a map *T* with Jacobian, the density ρ evolves as

(𝒫 ρ)(*y*) = Σ_{x: T(x)=y} ρ(*x*) / |det *DT*(*x*)|,

i.e., mass is transported along preimages weighted by local expansion. 𝒫 is positive (maps nonnegative densities to nonnegative densities) and preserves the integral: ∫ 𝒫ρ dμ = ∫ ρ dμ. Its leading eigenvalue is 1, with eigenfunction the invariant density — for the logistic map at r = 4 the invariant density is the arcsine law ρ(*x*) = 1/(π√(*x*(1−*x*))) (Level A; src: Alligood, Sauer & Yorke 2000; Cvitanović et al.). Perron's original 1931 formulation for positive integral operators is not in the bibliography; the dynamical-systems version is standard (Level A framework; src: Ruelle 1978; Katok & Hasselblatt 1995).

**Transfer operators and Ulam's method.** For noninvertible or expanding maps the Perron–Frobenius operator is *smoothing*: it contracts densities onto the attractor's natural measure. Ulam's method (Ulam 1960; not in bibliography — cited via standard accounts) discretizes 𝒫: partition the phase space into *N* bins {B_i}, replace densities by vectors of bin masses, and approximate 𝒫 by the *N*×*N* stochastic matrix

*P*_{ij} = μ(B_i ∩ *T*⁻¹ B_j) / μ(B_i),

i.e., the probability that a point uniformly distributed in bin *i* lands in bin *j* after one iteration. Estimated either analytically (for piecewise-linear maps) or by Monte-Carlo iteration of test points, this matrix turns the infinite-dimensional operator into finite linear algebra: its leading eigenvector approximates the invariant density, its leading eigenvalue is exactly 1 (the matrix is stochastic), and the subleading eigenvalue modulus sets the correlation-decay rate. Iterating *P*^n applied to a flat initial vector converges to the invariant density at the rate of the subleading eigenvalue — Ulam's method is thus simultaneously a *measure estimator* and a *mixing-rate estimator*. Convergence as *N* → ∞ is guaranteed for expanding maps (Lasota–Yorke theory); for general attractors the approximation is heuristic but remarkably effective — Ulam originally used it to estimate the invariant measure of the logistic map, and it remains the workhorse of approximate SRB-measure computation (Level A for expanding maps; Level B–C for general systems; src: Cvitanović et al.; Robinson 1995; Alligood, Sauer & Yorke 2000).

**Spectral gap and mixing rates.** If 𝒫 has a spectral gap — eigenvalue 1 isolated from the rest of the spectrum — correlations decay exponentially at a rate set by the subleading eigenvalue; absence of a gap permits slow (algebraic) decay, as at intermittency and crisis points. For uniformly hyperbolic systems the gap exists and its size relates to the topological pressure (Level A for Axiom-A; Level B–C in general; src: Ruelle 1978; Katok & Hasselblatt 1995).

**Koopmanism (data-driven spectral analysis).** The modern revival — dynamic mode decomposition (DMD) and extended DMD (EDMD), kernel methods approximating 𝒰 from time-series data — uses the Koopman spectrum to extract coherent structures, frequencies, and stability from experiments. The idea is to fit a finite-rank approximation 𝒰̃ to the Koopman operator from snapshot pairs (*x*ₖ, *x*ₖ₊₁) and then read off its eigenvalues/eigenvectors as approximations to Koopman modes. This is a Level C–D frontier: rigorous connections to the true Koopman spectrum exist for measure-preserving ergodic systems and for observables in the range of 𝒰, but finite-data estimation introduces noise comparable to the chaos diagnostics of §8.2, and the choice of observable dictionary is the method's central weakness — the Koopman operator is infinite-dimensional and its finite approximations can produce spurious eigenvalues with no dynamical meaning. Specific Koopman-DMD papers (Rowley, Kutz, Brunton, Mezić) are not in the bibliography and are flagged for Part-15 additions (Level D for general claims; src: Cvitanović et al. and arXiv:chao-dyn per bibliography #104).

## 4.6 Symbolic dynamics

Symbolic dynamics replaces continuous trajectories by sequences of symbols, converting smooth dynamics into combinatorics.

**Shift spaces.** The **full shift** Σ_k = {0,…,*k*−1}^ℤ with the shift map σ(*s*)_n = *s*_{n+1} is the universal chaotic system: it has topological entropy ln *k*, is mixing, and is semi-conjugate to every system with a Markov partition into *k* symbols. A **subshift** restricts to sequences avoiding forbidden words; a **subshift of finite type (SFT)** is defined by a *k*×*k* 0–1 adjacency matrix *A* — allowed transitions *i* → *j* iff *A*_{ij} = 1. The entropy of an SFT is ln λ_PF(*A*), the logarithm of the Perron–Frobenius eigenvalue of *A* (Level A; src: Katok & Hasselblatt 1995; Devaney 1986; Gambaudo et al. 2000).

**Markov partitions.** A partition 𝒫 of phase space into rectangles is *Markov* if the image of each rectangle crosses partition boundaries only along stable/unstable manifolds — equivalently, each *f*(B_i) is a union of partition elements up to boundary sets. Markov partitions exist for hyperbolic systems (Smale; Bowen) and make the dynamics *conjugate* to an SFT: the coding map *x* ↦ (…, *s*_{−1}, *s*₀, *s*₁, …) recording which partition element the orbit visits is a homeomorphism onto the shift space (Level A for hyperbolic systems; Level B–C in general — general chaotic attractors admit only approximate/Markov-like partitions; src: Katok & Hasselblatt 1995; Cvitanović et al.).

**The horseshoe conjugacy.** Smale's horseshoe invariant set Λ is conjugate to the full 2-shift: the two "legs" of the horseshoe define symbols 0/1, and the itinerary map is a homeomorphism Λ → Σ₂. This is the rigorous content of "chaos on the horseshoe": periodic orbits of all periods correspond to periodic symbol sequences, dense orbits to aperiodic ones, sensitive dependence to the shift's own property (Level A; src: Smale 1967; Guckenheimer & Holmes 1990; Robinson 1995). The construction is explicit: a square *Q* is stretched in one direction, compressed in the other, and folded back across itself; the invariant set Λ = ∩_{n∈ℤ} *f*ⁿ(*Q*) is a Cantor set of unstable manifolds × Cantor set of stable manifolds — the product structure that makes the coding bijective. The conjugacy transfers *all* dynamical invariants exactly: entropy, dimension, periodic-orbit counts, and the full spectrum of ergodic properties. For noninvertible maps the shift is one-sided; for flows one codes a Poincaré return map, not the continuous flow itself — the suspension flow over the SFT adds continuous-time structure.

**Entropy computation via partitions.** Topological entropy is the exponential growth rate of admissible symbol sequences: *h*_top = lim_{n→∞} (1/n) log *N*(n), where *N*(n) counts distinct length-*n* itineraries. For an SFT, *N*(n) grows as λ_PF^n exactly, giving *h*_top = ln λ_PF — computable to machine precision from the adjacency matrix alone (Level A; src: Katok & Hasselblatt 1995). The metric (KS) entropy is obtained by weighting itineraries with the SRB measure's cylinder probabilities; for measures of maximal entropy on SFTs it again equals ln λ_PF (Level A; src: Ruelle 1978).

**The conjugacy–semi-conjugacy distinction matters.** On the horseshoe the coding is a true *conjugacy* — topology-preserving bijection — so all dynamical invariants transfer exactly. On the logistic map at r = 4 the coding is only a *semi*-conjugacy: the critical point x = 1/2 has two preimages under the map, so itineraries are not unique at countably many points, and the invariant measure of maximal entropy on the shift pushes forward to the arcsine measure of the logistic map rather than Lebesgue measure. This is why the logistic map's KS entropy equals ln 2 under its natural measure but its invariant density is nonuniform (Level A; src: Alligood, Sauer & Yorke 2000; Cvitanović et al.).

**Beyond SFTs.** Countable-state shifts, sofic shifts (finitely presented, e.g., β-shifts coding Lorenz-type maps), and sofic-like codings of nonhyperbolic attractors extend the framework; the Lorenz attractor admits a *return map* conjugate to a one-dimensional expanding map with a countable partition — the basis of its rigorous dimension and entropy estimates (Level B–C; src: Cvitanović et al.; Sparrow's Lorenz computations as reported in Ott 2002).

## 4.7 Fractal geometry

Installment 3 §3.9 defined the five dimension notions for *measuring* strange sets; here the constructive geometry — self-similarity, iterated function systems, and fractal measures — that *generates* them.

**Self-similarity and IFSs.** A set *A* is *self-similar* if it is the union of finitely many contracted copies of itself: *A* = ∪_{i=1}^{m} *S*_i(*A*) with each *S*_i a contraction (ratio *r*_i < 1). The **iterated function system (IFS)** formalism (Barnsley; Hutchinson — Barnsley's monograph is in the bibliography, Hutchinson's paper is not and is flagged) proves that a unique nonempty compact attractor *A* exists, given by the fixed point of the set-valued map *B* ↦ ∪ *S*_i(*B*), found by iterating from any starting set. The middle-thirds Cantor set is the IFS attractor of *S*₁(x) = *x*/3, *S*₂(x) = *x*/3 + 2/3; the Sierpiński gasket uses three contractions of ratio 1/2 (Level A; src: Barnsley 1988; Falconer 1990).

**The similarity dimension.** When the IFS satisfies the open-set condition (copies overlap only on boundaries), the Hausdorff and box dimensions coincide with the *similarity dimension* *s* solving the Moran equation

Σ_{i=1}^{m} *r*_i^{s} = 1.

For the Cantor set, 2·(1/3)^s = 1 gives *s* = ln 2/ln 3 ≈ 0.6309 — recovering §3.9. For self-affine sets (different contraction ratios in different directions, e.g., strange attractors) the formula fails and dimension becomes a subtle thermodynamic quantity (Level A under OSC; Level B–C for attractors; src: Falconer 1990; Pesin 1977).

**Fractal measures and multifractals.** The IFS construction generalizes to *probability-weighted* IFSs: place masses *p*_i with Σ*p*_i = 1 on the pieces, producing a self-similar measure μ supported on *A* (the Cantor distribution/Lebesgue singular measure; SRB measures of hyperbolic attractors are fractal measures in this sense). The multifractal formalism organizes the measure's scaling: define the *partition function* Z_q(ε) = Σ_i p_i(ε)^q over ε-boxes covering the support; for self-similar measures the *L*^q-spectrum τ(q) = lim_{ε→0} log Z_q(ε)/log ε is piecewise linear in *q*, and the Renyi dimensions are *D*_q = τ(q)/(q−1). The local scaling exponent α(x) = lim_{ε→0} log μ(B_ε(x))/log ε — the pointwise dimension — varies across the support, and the *singularity spectrum* *f*(α) (the Hausdorff dimension of the set where α(x) = α) is the Legendre transform of τ(q). A nonconstant τ(q) signals *multifractality* — different regions of the attractor have different local dimensions, so a single "dimension" cannot describe the measure. Strange attractors of nonuniformly hyperbolic systems (intermittency, critical attractors at the onset of chaos) are the paradigmatic multifractals: at the Feigenbaum accumulation point r_∞ ≈ 3.5699 the logistic-map attractor is a multifractal Cantor set whose dimension spectrum was computed by Grassberger and Hentschel–Procaccia (papers not in bibliography; flagged — values cited via Cvitanović et al. and Ott 2002) (Level A for definitions; Level B for the logistic-map spectrum; src: Falconer 1990; Peitgen, Jürgens & Saupe 1992; Grassberger & Procaccia 1983 methodology).

**Information dimension.** The information dimension *D*_1 = lim_{ε→0} H(ε)/log(1/ε) (with H the Shannon entropy of the ε-partition probabilities) equals the Hausdorff dimension of the measure for self-similar measures under the OSC; for SRB measures it is the dimension relevant to observable averages. Pesin theory (§4.8) gives the exact formula *D*_1 = *h*_KS/λ⁺ + (dimension of the stable foliation contribution), connecting measure dimension to dynamics rather than geometry alone — the information dimension is thus a *dynamical* quantity, computable from the Lyapunov spectrum and entropy without measuring the set (Level A for hyperbolic systems; src: Pesin 1977; Eckmann & Ruelle 1985; Cvitanović et al.).

**Figure 4.7 (description).** Three-panel figure of self-similar construction and multifractality. Panel (a): the middle-thirds Cantor set after four iterations of the IFS {*x*/3, *x*/3+2/3}, showing the two copies scaled by 1/3 inside each parent interval. Panel (b): a weighted Cantor measure with unequal probabilities (e.g., *p*₁ = 0.7, *p*₂ = 0.3) rendered as a density plot, illustrating how unequal weights produce a singular measure concentrated on a subset of the Cantor set. Panel (c): the Renyi spectrum *D*_q versus *q* for the logistic map at the Feigenbaum point r_∞, showing *D*_q decreasing from *D*₀ ≈ 0.538 (box dimension) through *D*₁ ≈ 0.517 to *D*₂ ≈ 0.500 — a nonconstant spectrum demonstrating multifractality (values Level B; src: Grassberger & Procaccia 1983 methodology as applied at criticality, reported in Ott 2002; Cvitanović et al.).

## 4.8 Lyapunov theory: Oseledets, Pesin, Kaplan–Yorke

**Oseledets' theorem (reprise and sharpening).** §4.4 stated existence and metric invariance of the Lyapunov spectrum; the multiplicative ergodic theorem also supplies the *splitting*: for a C^{1+α} diffeomorphism preserving an ergodic hyperbolic measure, phase space splits invariantly into Oseledets subspaces *E*₁ ⊕ … ⊕ *E*_k with Lyapunov exponents λ₁ > … > λ_k, defined for μ-a.e. point and depending measurably on the base point. The exponents are unchanged under *smooth* coordinate changes but not under merely topological ones — they are metric invariants (Level A; src: Oseledets 1968; Katok & Hasselblatt 1995).

**Covariant Lyapunov vectors (CLVs).** The Oseledets splitting has a computational realization: propagate an orthonormal basis forward with periodic reorthonormalization (Benettin et al. 1980, §3.7); the resulting vectors converge to the covariant Lyapunov vectors — the directions of asymptotic growth/decay along the orbit — and the logarithmic growth rates to the exponents. CLVs are essential for high-dimensional chaos: they identify the expanding directions used in chaos control (§10.8), predictability horizons, and the geometry of the attractor's unstable foliation (Level A as algorithm; Level B–C for finite-data accuracy in high dimension; src: Benettin et al. 1980; Wolf et al. 1985; Cvitanović et al.).

**Pesin theory.** For C^{1+α} diffeomorphisms preserving a smooth measure with *no zero exponents* (hyperbolic measure), Pesin's theorem guarantees that almost every point has *local stable and unstable manifolds* whose tangent spaces are the Oseledets stable/unstable subspaces, varying measurably, with sizes bounded below on sets of large measure. The system is *smoothly* ergodic on each ergodic component, and entropy satisfies Pesin's formula *h* = ∫ Σ_{λᵢ>0} λᵢ dμ (§3.8). The theory converts the a.e. metric statement of Oseledets into geometric objects — stable manifolds — enabling the construction of SRB measures via absolutely continuous conditional measures on unstable manifolds (Level A; src: Pesin 1977; Ruelle 1978; Eckmann & Ruelle 1985).

**Pesin hierarchy and its dissipative counterpart.** The Pesin hierarchy orders systems by their nonuniform hyperbolicity: SRB measures exist for systems with nonzero Lyapunov exponents a.e. and absolutely continuous conditional measures on unstable manifolds; Pesin's entropy formula holds; and the Kaplan–Yorke conjecture becomes a theorem. For *dissipative* systems the relevant measure is the SRB measure (singular, supported on the attractor), and Ruelle's inequality *h*_KS ≤ Σ λ⁺ with equality for SRB measures replaces Pesin's formula — the distinction between the smooth-measure (Hamiltonian) and singular-measure (dissipative) cases is the deepest structural difference between conservative and dissipative chaos (Level A; src: Pesin 1977; Ruelle 1978; Eckmann & Ruelle 1985).

**Kaplan–Yorke revisited.** §3.7 defined D_KY = *j* + (Σ_{i≤j} λᵢ)/|λ_{j+1}| as a conjecture; Pesin–Ledrappier–Young theory proves that for hyperbolic attractors with SRB measures the *information dimension* equals the Lyapunov dimension D_LY = *j* + Σ_{i≤j} λᵢ/|λ_{j+1}| — the conjecture is a theorem precisely in the regime where Pesin theory applies, and remains open for nonhyperbolic attractors (Level A for hyperbolic+SRB; Level B as estimate elsewhere; src: Pesin 1977; Ruelle 1978; Ledrappier–Young via Eckmann & Ruelle 1985; Kaplan & Yorke 1979).

**Finite-time exponents and covariant structure.** FTLEs (§3.7) are the finite-Δt shadow of the asymptotic spectrum; their spatial field reveals Lagrangian coherent structures in fluids (→D08) and transport barriers in celestial mechanics. The distinction between *finite-time* and *asymptotic* exponents is quantitative, not cosmetic: near crisis points and intermittency, FTLE distributions are broad and non-Gaussian, and the asymptotic limit may require integration times far exceeding experimental windows (Level B; src: Wolf et al. 1985; Ott 2002).

**Unit check (worked).** For the Lorenz spectrum λ = (0.906, 0, −14.57) time⁻¹ (Level B; src: Ott 2002; Cvitanović et al.): the Kaplan–Yorke fraction S₂/|λ₃| = 0.906/14.57 is dimensionless, D_KY = 2.062 — as computed in Worked Example 3.1 (§3.7). The Oseledets sum rule Σ mᵢλᵢ = ∫ log|det *DT*| dμ for the Lorenz flow gives Σλᵢ ≈ −13.66 time⁻¹, consistent with phase-space contraction rate |Σλᵢ| ≈ 13.7 per unit time — the Kaplan–Yorke overshoot 0.062 = S₂/|λ₃| is the ratio of information production to total contraction, a pure number (Level B; src: Kaplan & Yorke 1979 methodology).

## 4.9 Information theory connections

**Shannon entropy and KS entropy.** §3.8 defined the Kolmogorov–Sinai entropy as the supremum over partitions of asymptotic information growth; the information-theoretic reading is precise: *h*_KS is the minimum rate (bits or nats per unit time) at which an observer must acquire information about the system's state to predict its future to fixed accuracy. A partition with cell size ε resolves the state to ~log₂(1/ε) bits; refinement by dynamics adds ~*h*_KS·Δt bits per unit time indefinitely — no finite observation suffices, which is the rigorous form of "unpredictability" (Level A; src: Shannon via Ruelle 1978; Kolmogorov 1958 via standard accounts).

**Topological entropy as orbit counting.** *h*_top (§4.6) counts distinct orbit segments regardless of measure — the *capacity* of the system to generate distinguishable histories. The inequality *h*_top ≥ *h*_KS(μ) for every invariant μ, with equality for measures of maximal entropy, formalizes the intuition that a system cannot produce more information than its orbit structure permits (Level A; src: Katok & Hasselblatt 1995; Ruelle 1978).

**Algorithmic complexity links.** Kolmogorov complexity *K*(*s*) — the length of the shortest program generating string *s* — connects to dynamics through two theorems: (i) for a chaotic trajectory, *K* of the symbolic itinerary grows linearly in time at rate *h*_top (Ziv–Lempel complexity of chaotic sequences equals entropy, proved for normal sequences; Level A for the correspondence on standard systems; src: Cvitanović et al.; Grassberger 1986 via standard accounts — Grassberger's algorithmic-entropy paper is flagged for Part 15); (ii) a random (incompressible) sequence has *K*(*s*) ≈ |*s*|, so deterministic chaos generates strings indistinguishable from random ones *by any finite computation* — the precise sense in which chaos "mimics" randomness (Level A; src: Ruelle 1991; Cvitanović et al.).

**Brudno's theorem.** For ergodic systems, the algorithmic complexity of a typical orbit's symbolic coding equals the metric entropy: lim (1/n) *K*(*s*₀…*s*_{n−1}) = *h*_KS a.e. This is the deepest information-theoretic statement: entropy *is* the asymptotic algorithmic information production rate of the dynamics (Level A; src: Brudno 1978 via standard accounts — Brudno's paper flagged for Part 15; Katok & Hasselblatt 1995).

**Practical consequences.** The information-theoretic reading resolves several apparent paradoxes: (i) a chaotic system is *not* more random than a stochastic one — both generate incompressible sequences at their respective rates; the difference is that chaos's randomness is *deterministic* (reproducible given exact state) while noise's is not. (ii) Prediction requires information acquisition at rate ≥ *h*_KS — for the Lorenz system ≈ 0.9 nats per time unit, i.e., roughly one nat of new information per unit time must be supplied to track the attractor indefinitely; this is the information-theoretic form of the predictability horizon (§1.3.2). (iii) The KS entropy bounds the *channel capacity* of any encoding of the dynamics — no compression scheme can beat *h*_KS bits per unit time asymptotically (Level A as framework; Level B for the Lorenz numerical value; src: Ruelle 1978; Cvitanović et al.).

## 4.10 Thermodynamic formalism

Ruelle's thermodynamic formalism (Ruelle 1978) imports the structure of equilibrium statistical mechanics into dynamical systems — a *mathematical* analogy, not a physical identification (the analogy's limits are noted below).

**Pressure.** For a continuous potential φ: *X* → ℝ and a subshift of finite type (or uniformly hyperbolic system), the **topological pressure** is

*P*(φ) = lim_{n→∞} (1/n) log Σ_{allowed length-n words w} exp(sup_{x∈[w]} S_n φ(x)),

where S_n φ = Σ_{k=0}^{n−1} φ(*T*ᵏ*x*) is the Birkhoff sum. For φ = 0, *P*(0) = *h*_top; for φ = −log|det *DT*| (the geometric potential), pressure relates to dimension; for φ = −β·(local expansion rate) it gives the *dimension spectrum*. *P*(φ) is convex in φ, satisfies a variational principle *P*(φ) = sup_μ (h_μ + ∫φ dμ), and its derivatives give averages under the equilibrium state (Level A; src: Ruelle 1978; Katok & Hasselblatt 1995).

**Equilibrium states and SRB measures.** For each φ there is a unique equilibrium state μ_φ maximizing h_μ + ∫φ dμ; for Hölder φ on SFTs it is a Gibbs measure — the measure that "sees" the potential as a statistical-mechanical energy. The SRB measure of an Axiom-A attractor is the equilibrium state for the geometric potential φ = −log|det *DT*|_*E*ᵘ* (unstable Jacobian) — this is the rigorous construction of SRB measures and proves Pesin's formula: the measure weights orbits by their instability, so more unstable regions contribute more to the statistics (Level A for Axiom-A; src: Sinai 1972; Ruelle 1978; Eckmann & Ruelle 1985).

**Dimension from pressure.** The thermodynamic formalism generates dimensions dynamically: the Hausdorff dimension of a conformal repeller or the information dimension of an attractor is the unique *s* solving *P*(−*s* log|*DT*|_*E*ᵘ*) = 0 — pressure zero selects the dimension. For the middle-thirds Cantor set this returns *s* = ln 2/ln 3 via the potential −*s* log(1/3) (Level A; src: Ruelle 1978; Falconer 1990). This is the mechanism by which fractal geometry (§4.7) and ergodic theory (§4.8) unify: dimensions are equilibrium-state parameters, not merely geometric counts.

**Escape rates and open systems.** For a chaotic set with a hole *H* ⊂ *X*, trajectories surviving *n* iterates number ~e^{−γn}; the *escape rate* γ = *P*(φ₀) − *P*_H(φ₀) where the second pressure is computed on the survivor set — positive escape rates quantify transient chaos lifetime statistics (§2.12, §7.1) and chaotic scattering dwell times. The survivor set itself is a fractal repeller whose dimension is again a pressure-zero solution, and the escape rate is the gap between the closed and open pressures — a direct measure of how much the hole "costs" in information production (Level A for hyperbolic systems; Level B for general; src: Ruelle 1978; Ott 2002).

**The thermodynamic analogy and its limits.** The formalism borrows equilibrium statistical mechanics' machinery — partition function ↔ pressure, potential ↔ energy, equilibrium state ↔ Gibbs measure — but the analogy is *structural, not physical*: there is no temperature, no heat bath, and no second law in the thermodynamic-formalism sense. What transfers is the variational structure (entropy + potential maximized) and the analyticity properties of pressure. Conflating the two is a common error: the "temperature" β in the pressure function *P*(βφ) is a mathematical parameter conjugate to the observable φ, not a physical temperature — the formalism applies equally to maps with no energy interpretation whatsoever (Level A as framework; Level B caution; src: Ruelle 1978; Cvitanović et al.).

**Worked example 4.1 — topological entropy of a golden-mean shift and tent-map check.** *Given:* two model systems — (a) the golden-mean subshift of finite type with adjacency *A* = [[1,1],[1,0]] (forbidding consecutive 1s); (b) the tent map T(x) = 2 min(x, 1−x) on [0,1] with Markov partition {[0,1/2], [1/2,1]}. *Find:* *h*_top for each and verify against symbolic dynamics.

*(a) Golden-mean shift.* The adjacency matrix has characteristic polynomial λ² − λ − 1 = 0, so λ_PF = (1+√5)/2 ≈ 1.618034 (the golden ratio). Hence *h*_top = ln λ_PF ≈ ln 1.618 ≈ 0.4812 nats per iterate (≈ 0.694 bits/iterate). Unit check: λ_PF is dimensionless (a count per iterate), ln of a dimensionless number is dimensionless — entropy per iterate is a pure number. *Interpretation:* the forbidden-word constraint reduces entropy below ln 2 ≈ 0.693 — grammar matters.

*(b) Tent map.* Each branch maps its interval onto all of [0,1], so every symbol can follow every symbol: adjacency *A* = [[1,1],[1,1]], λ_PF = 2, *h*_top = ln 2 ≈ 0.693 nats = 1 bit/iterate — the tent map at slope 2 is conjugate to the doubling map and to the logistic map at r = 4 (§4.2), all sharing the full 2-shift's entropy (Level A; src: Alligood, Sauer & Yorke 2000; Cvitanović et al.). Cross-check: for the tent map the metric KS entropy under Lebesgue measure equals ln 2 (it is a K-automorphism — actually Bernoulli), consistent with *h*_top since the measure of maximal entropy coincides (Level A; src: Katok & Hasselblatt 1995).

*Interpretation:* symbolic dynamics converts entropy from a measure-theoretic supremum into finite matrix algebra — the computational foundation of all entropy estimation in practice.

## 4.11 Hamiltonian mathematics

**Symplectic structure and Liouville's theorem.** A Hamiltonian system on ℝ^{2n} with coordinates (*q*, *p*) preserves the symplectic form ω = Σ dq_i ∧ dp_i; Hamilton's equations give a divergence-free vector field, so the flow preserves phase-space volume (Liouville's theorem) — already stated in §4.1 for flows. More strongly, the flow is *symplectic*: it preserves ω itself, not just volume. This forbids attractors in Hamiltonian systems — chaos there lives on the *energy shell* in the form of stochastic layers, cantori, and resonance webs rather than strange attractors (Level A; src: Arnold 1989; Lichtenberg & Lieberman 1992).

**Action-angle variables.** For an integrable Hamiltonian with *n* degrees of freedom, canonical transformation to (*I*, θ) yields *H* = *H*(*I*) alone; the angles evolve linearly θ̇ = ∂*H*/∂*I* = Ω(*I*) = const, and the *I* are constants of motion — motion is quasiperiodic on invariant tori. Actions are adiabatic invariants (§3.13): slowly varying parameters leave *I* approximately constant, the mechanism behind magnetic-moment conservation in plasmas (→D36) and secular stability in celestial mechanics (Level A; src: Arnold 1989; Lichtenberg & Lieberman 1992).

**Canonical perturbation theory.** Three complementary perturbative schemes organize the near-integrable problem *H* = *H*₀(*I*) + ε*H*₁(*I*, θ):

- *Poincaré–Lindstedt method*: expand the frequency and orbit in powers of ε, choosing corrections to kill secular terms order by order. It fails when denominators *k*·Ω vanish — the **small-divisor problem**; solvability requires the Diophantine condition |*k*·Ω| ≥ γ/|*k*|^τ that defines KAM tori (§3.13, §5.7). The method's failure is not a technicality but the mechanism of chaos: each near-resonance where |*k*·Ω| is small produces a stochastic layer of width ~√ε, and overlapping layers (Chirikov criterion) destroy all tori — the perturbative and KAM viewpoints are two descriptions of the same resonance web.
- *Averaging*: over fast angles, replace *H*₁ by its torus average ⟨*H*₁⟩(*I*) = ∮ *H*₁ dθ/(2π)^n, valid when frequencies are well-separated; the averaged system is integrable and captures secular drift — the mechanism by which weak perturbations produce slow evolution of actions (Level A; src: Arnold 1989; Verhulst 1990).
- *Multiple scales*: when two time scales coexist (fast oscillation + slow envelope), introduce independent slow times εt, ε²t,… to remove secular growth — the method behind amplitude equations near Hopf bifurcations (§6.2).

**Birkhoff normal forms.** Near an elliptic equilibrium, successive canonical transformations remove nonresonant nonlinear terms, putting *H* into Birkhoff normal form *H* = Σ *h*_k(*I*) + resonant remainder; the normal form's coefficients determine stability (KAM applicability), the twist condition for Moser's theorem, and the local structure of the resonance web. The computation is algorithmic but factorially divergent in general — the asymptotic nature of perturbation series is itself a manifestation of small divisors (Level A; src: Arnold 1989; Guckenheimer & Holmes 1990).

**Symplectic integrators.** Numerical integration of Hamiltonian systems demands structure preservation: symplectic integrators (leapfrog/Verlet, implicit Gauss–Legendre, symplectic Runge–Kutta) preserve ω exactly, hence preserve phase-space volume and adiabatic invariants over exponentially long times (error grows linearly rather than exponentially for integrable systems). For chaotic Hamiltonian systems no integrator avoids exponential error growth — but symplectic methods keep the *statistical* properties (energy-shell measure, Lyapunov spectrum) correct far longer than non-symplectic ones, which systematically drift off the energy shell (Level A; src: Hairer, Lubich & Wanner via standard accounts — Hairer et al. flagged for Part-15 additions; Cvitanović et al.).

## 4.12 Numerical foundations

**Integration error and shadowing.** Numerical integration of chaotic systems produces *pseudo-orbits* — sequences satisfying the equations only approximately. The **shadowing lemma** (Anosov; Bowen) guarantees that for hyperbolic systems, every pseudo-orbit with small local error is shadowed by a true orbit staying within O(error) — so long integrations of uniformly hyperbolic systems are trustworthy *as orbits of some nearby system*, though not necessarily of the intended one (Level A for hyperbolic; fails for nonhyperbolic systems like Lorenz where shadowing times can be short; src: Katok & Hasselblatt 1995; Cvitanović et al.). For nonhyperbolic attractors, *shadowing time distributions* — how long numerical orbits track true orbits — are themselves a diagnostic of nonhyperbolicity (Level B; src: Ott 2002; Farmer & Ott 1983).

**Finite-time exponents and covariant vectors.** §4.8 covered the algorithms; numerically, FTLE fields computed on grids of initial conditions are the standard tool for Lagrangian coherent structures (fluid barriers, transport in celestial mechanics), with the caveat that grid resolution must resolve the unstable-manifold tangling scale (Level B; src: Wolf et al. 1985; Cvitanović et al.).

**Interval arithmetic and rigorous numerics.** Interval arithmetic encloses each quantity in [a, b] and propagates rigorous bounds through every operation — including the solution operator of ODEs via validated integrators (Lohner-type methods). Combined with interval Newton methods (Krawczyk operator), one obtains *computer-assisted proofs*: existence of periodic orbits, horseshoe conjugacy, covering relations proving chaos. Landmark results include the CAP proof of the Lorenz attractor's existence and the proof of Smale's horseshoe in the Hénon map; the Lorenz CAP was completed by Tucker (2002) — Tucker's paper and the interval-arithmetic literature are not in the bibliography and are flagged for Part-15 additions, with the methods described via Cvitanović et al. and standard accounts (Level A for existence of such proofs; Level B for the specific Lorenz/Hénon results as reported; src: Cvitanović et al.; Robinson 1995).

**Rigorous chaos verification.** Beyond CAP, topological methods — Conley index theory, covering relations, cone conditions — verify chaos without resolving trajectories to machine precision; the strategy is to prove a *semiconjugacy to a shift* or existence of a horseshoe-like invariant set. The Conley index assigns topological invariants to isolating neighborhoods, and a nontrivial index combined with a covering relation proves the existence of invariant sets without computing them — the modern successor to Smale's horseshoe proof. Scaling to high-dimensional systems remains a frontier: interval methods suffer exponential wrapping (the "wrapping effect"), motivating Taylor-model and radii-polynomial approaches that enclose the solution in high-order polynomial bounds rather than naive intervals (Level D for general scalability claims; src: Cvitanović et al.; arXiv:chao-dyn per bibliography #104).

**The numerical-diagnostics interface.** All chaos diagnostics of §3 — Lyapunov exponents, correlation dimension, KS entropy estimates — are numerical in practice and inherit §4.12's error structure: finite-time exponents are FTLEs (§4.8), correlation dimensions are estimated from finite point clouds (§3.9), and entropy estimates from symbolic partitions inherit both the partition choice and the integration error. The rigorous position is: these quantities are *well-defined mathematical invariants* whose *numerical estimates* carry systematic biases (finite-N, finite-T, noise, transients) that must be reported with their error bars — the difference between a mathematical invariant and a numerical estimate is precisely the content of this section (Level A for the theory; Level B for typical numerical accuracy; src: Ott 2002; Cvitanović et al.).

## 4.13 Random, delayed, and infinite-dimensional systems

**Stochastic differential equations (introductory; →D07).** Adding noise to deterministic chaos gives stochastic differential equations d**x** = *f*(**x**)dt + σ d**W**_t. The interplay produces *noise-induced chaos* (noise stabilizes or destabilizes depending on basin geometry), *noisy periodicity* (noise destroys sharp bifurcations into gradual transitions), and *stochastic resonance* boundary phenomena (→D07 owns the statistical mechanics). Lyapunov exponents generalize to random dynamical systems via Oseledets' theorem for stationary noise (Furstenberg–Kifer theory — Furstenberg's and Kifer's papers flagged for Part 15; framework cited via Katok & Hasselblatt 1995 and Cvitanović et al.) (Level A framework; Level C–D for specific noise-chaos results; src: Katok & Hasselblatt 1995; D07 boundary per RECON §2). The key qualitative point: for σ → 0 the noisy system's statistics converge to the deterministic SRB measure, but for any σ > 0 the measure smooths and the sharp fractal structure of the attractor blurs at scales below the noise amplitude — a practical limit on dimension estimation from noisy data (Level B; src: Ott 2002; Ott, Sauer & Yorke via standard accounts).

**Delay differential equations.** ẋ(*t*) = *f*(**x**(*t*), **x**(*t*−τ)) requires specifying a *history function* on [−τ, 0] — an infinite-dimensional state space. The linearization about a fixed point is a *linear DDE* whose stability is governed by a characteristic equation det(λ*I* − *A*₀ − *A*₁e^{−λτ}) = 0 — a transcendental equation with infinitely many roots λ_n accumulating toward Re λ → −∞, so the spectrum is always infinite with only finitely many unstable directions possible. This explains why DDEs generate finite-dimensional-looking chaos despite infinite-dimensional state spaces: the Mackey–Glass equation ẋ = β*x*(*t*−τ)/(1+*x*ⁿ(*t*−τ)) − γ*x*(*t*) shows chaos for moderate τ (n ≈ 10, τ ≈ 17 in the classic parameter regime — Level B; the original Mackey–Glass paper is flagged for Part-15 additions), and the Ikeda delay system likewise. The mechanism is the infinite spectrum of Floquet-like exponents accumulating toward −∞ — formally infinite-dimensional, effectively low-dimensional on the attractor (Level B; src: Cvitanović et al.; §5.3 owns the equations).

**PDE dynamics and extensive chaos.** Spatially extended systems — fluids (→D08), reaction-diffusion (→D50), neural fields (→D38) — are governed by PDEs whose phase space is a function space (infinite-dimensional). The linearization spectrum of a PDE typically has essential spectrum accumulating along curves in ℂ plus isolated eigenvalues; instability is controlled by the rightmost eigenvalues while the essential spectrum governs decay of perturbations. *Extensive chaos*: in large systems the number of positive Lyapunov exponents and the KS entropy grow *extensively* with system size, Λ and *h*_KS ∝ *L*^d, and the dynamics factorizes into a collection of weakly interacting chaotic units — the *thermodynamic limit of chaos* (Ruelle's program). The Lyapunov dimension density and entropy density become the relevant intensive quantities; the Kaplan–Yorke dimension per unit volume, not the total dimension, is what characterizes spatiotemporal chaos (Level B; src: Ruelle 1978; Cvitanović et al.; cross-ref D50 for spatiotemporal chaos proper). The transition from low-dimensional chaos (§3) to extensive chaos is not a difference of degree but of mechanism: low-D chaos is governed by homoclinic tangles of finitely many orbits, while extensive chaos is governed by the density of unstable modes across space — the two regimes meet at the boundary of the D50 domain (Level B interpretation; src: Cvitanović et al.).

**Functional-analytic framework.** The infinite-dimensional viewpoint unifies DDEs and PDEs: state = function on a Banach space; the evolution is a semiflow generated by an unbounded operator; spectral theory of the linearization (essential spectrum, point spectrum) replaces the finite matrix analysis; inertial manifolds (when they exist) reduce the effective dimension by attracting all long-time dynamics onto a finite-dimensional surface. This is the framework connecting chaos theory to the theory of evolution equations — the rigorous foundation for §10.10 (PDE chaos) and §10.11 (many-body quantum chaos) (Level A as framework; Level C–D for specific results; src: Temam via standard accounts — Temam's *Infinite-Dimensional Dynamical Systems* flagged for Part-15 additions; Cvitanović et al.).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        49 — Nonlinear Dynamics and Chaos Theory
CURRENT DOCUMENT ID:   PHYS-D49
CURRENT PART:          4 COMPLETE (all §4.1–4.13) — Parts 1–4 complete
CURRENT CHAPTER:       Ch. 4 (Part 4 Part B)
COMPLETED SECTIONS:    Part 4 Part B complete (§§4.5–4.13: Koopman operator,
                       Perron–Frobenius operator, transfer operators, Ulam's
                       method, spectral gap, Koopmanism/DMD; shift spaces,
                       SFTs, Markov partitions, horseshoe conjugacy, entropy
                       via partitions; Hausdorff/Bowen dimension, IFS,
                       similarity dimension, multifractal measures, Renyi
                       spectrum, information dimension; Oseledets theorem,
                       CLVs, Pesin theory, Kaplan–Yorke/Ledrappier–Young,
                       FTLEs; Shannon/KS/topological entropy, algorithmic
                       complexity, Brudno's theorem; pressure, equilibrium
                       states, SRB construction, escape rates; symplectic
                       structure, Liouville theorem, action-angle variables,
                       Poincaré–Lindstedt, averaging, multiple scales,
                       Birkhoff normal forms; shadowing lemma, interval
                       arithmetic, CAP proofs, rigorous chaos verification;
                       SDE intro, delay differential equations, PDE/extensive
                       chaos, functional-analytic framework)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 (Laws/Equations catalog §5.1–5.11); Part 6
                       (§6.1–6.10 frameworks); Parts 7–15
APPROXIMATE WORD COUNT: 7,118 this installment (wc -w, within the
                       recalibrated ~7,000–8,000 target after Inst-03's
                       10,466-word overrun); 32,692 cumulative of 75,000
                       target (~43.6%)
SOURCES CONSULTED:     Koopman & von Neumann 1931/32 (via Cvitanović);
                       Perron 1931 (via standard accounts); Ulam 1960 (via
                       standard accounts); Sinai 1972; Ruelle 1978; Pesin
                       1977; Oseledets 1968; Smale 1967; Mather 1982;
                       Birkhoff 1931; Kaplan & Yorke 1979; Benettin et al.
                       1980; Wolf et al. 1985; Grassberger & Procaccia 1983;
                       Eckmann & Ruelle 1985; Farmer & Ott 1983; Katok &
                       Hasselblatt 1995; Cvitanović et al. ChaosBook;
                       Robinson 1995; Devaney 1986; Schuster 1984/2005;
                       Alligood, Sauer & Yorke 2000; Guckenheimer & Holmes
                       1990; Lichtenberg & Lieberman 1992; Arnold 1989;
                       Falconer 1990; Barnsley 1988; Mandelbrot 1982;
                       Peitgen, Jürgens & Saupe 1992; Verhulst 1990;
                       Gambaudo et al. 2000; Ruelle 1991; Ott 2002
IMPORTANT CONCEPTS ESTABLISHED: Koopman operator (unitary, spectrum, modes);
                       Perron–Frobenius operator; transfer operators; Ulam's
                       method; spectral gap; Koopmanism/DMD; shift spaces;
                       SFTs; Markov partitions; horseshoe conjugacy;
                       thermodynamic-formalism entropy via partitions;
                       self-similarity; IFS; similarity/Moran dimension;
                       multifractal measures; Renyi spectrum; information
                       dimension; Oseledets splitting; covariant Lyapunov
                       vectors; Pesin stable/unstable manifolds; Ledrappier–
                       Young dimension formula; FTLEs; Shannon/KS/topological
                       entropy hierarchy; algorithmic complexity; Brudno's
                       theorem; topological pressure; equilibrium states;
                       SRB via geometric potential; escape rates; symplectic
                       form; Liouville theorem; action-angle variables;
                       adiabatic invariants; Poincaré–Lindstedt; averaging;
                       multiple scales; Birkhoff normal forms; small
                       divisors; shadowing lemma; interval arithmetic; CAP
                       proofs; rigorous chaos verification; SDEs; delay
                       differential equations; PDE dynamics; extensive chaos;
                       inertial manifolds
CROSS-REFERENCES CREATED: D01/D02 (mechanics foundations), D03 (measure
                       theory, functional analysis), D07 (stat mech/ergodic
                       bridge, stochastic systems), D08 (Lagrangian chaos,
                       FTLEs), D20/D24/D26 (quantum chaos), D31/D35
                       (celestial applications), D36/D38/D39/D42/D45
                       (applications), D46/D47 (holographic chaos), D50
                       (spatiotemporal chaos, chimera boundary), D05
                       (philosophy)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none new; Errata C-02.1 remains applied at
                       §3.13
EXACT NEXT GENERATION TASK: Write PHYS-D49-Inst-05.md — Part 5 (Fundamental
                       Laws, Principles & Equations: §5.1 ODE systems
                       catalog, §5.2 map systems catalog, §5.3 delay &
                       infinite-dimensional equations, §5.4 conservation &
                       dissipation laws, §5.5 entropy & dimension formulas,
                       §5.6 universality relations, §5.7 Hamiltonian chaos
                       criteria, §5.8 synchronization equations, §5.9
                       control equations, §5.10 quantum chaos formulas,
                       §5.11 equation index table) + Part 6 Part A
                       (theoretical frameworks: §6.1 qualitative theory of
                       ODEs, §6.2 bifurcation theory framework incl.
                       normal forms/codimension/catastrophe theory)
```
