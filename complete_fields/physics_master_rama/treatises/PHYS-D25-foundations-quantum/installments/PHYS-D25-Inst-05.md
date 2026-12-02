---
title: "PHYSICS DOMAIN 25 — FOUNDATIONS OF QUANTUM THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D25-foundations-quantum/installments/PHYS-D25-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D25
department: "V — Quantum and Fundamental Physics"
domain_number: 25
domain_title: Foundations of Quantum Theory
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
target_words_this_installment: "7,000"
actual_word_count: "7,190 (this installment; verified via wc -w"
---
# PHYSICS DOMAIN 25 — FOUNDATIONS OF QUANTUM THEORY

```
DOCUMENT ID:            PHYS-D25
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          25
DOMAIN TITLE:           Foundations of Quantum Theory
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
TARGET WORDS (THIS INSTALLMENT): 7,000
ACTUAL WORD COUNT:      7,190 (this installment; verified via wc -w
                        2026-11-24; includes markdown/LaTeX tokens)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 10 (see continuity record)
ACADEMIC LEVEL:         Postgraduate / research-level monograph
PREREQUISITE KNOWLEDGE: Installments 1–4 (Parts 1–4 complete); Hilbert-space QM
                        formalism (PHYS-D20); density operators; probability
                        theory; open quantum systems (PHYS-D42 at review level)
PRIOR INSTALLMENT:      PHYS-D25-Inst-04.md
NEXT INSTALLMENT:       PHYS-D25-Inst-06.md (Part 6a — Interpretations I:
                        Copenhagen cluster, statistical/ensemble readings,
                        consistent/decoherent histories formalism)
```

**Installment:** 05 · **Parts covered:** Part 5 (Fundamental Laws, Principles & Equations, §§5.1–5.9 complete) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2; source-class tags per S2.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

*(Parts 3 and 4 established the conceptual and mathematical machinery: what the objects are, and what theorems constrain them. This part collects the *constraints themselves* — the equations and inequalities that every interpretation must respect, that every candidate modification of quantum mechanics must satisfy, and that define the boundary between quantum and classical. The organizing principle is deliberately austere: an "equation" here means a falsifiable constraint, not a law in the Newtonian sense. The Born rule is a probability assignment rule; the uncertainty relations are bounds on joint measurability; the Bell-type inequalities are constraints on classical models; the master equations are dynamical approximations; the collapse bounds are empirical parameter constraints. Each is stated with its derivation status, its domain of validity, and — crucially for this treatise — its *interpretive load*: which interpretations it discriminates, which it leaves untouched, and where it sits on the A–E evidence scale. The section numbers follow the TOC allocation; the equation catalog of §5.9 is the consolidated reference.)*

## 5.1 The Born rule and its variants

**Statement and provenance.** The Born rule assigns probabilities to measurement outcomes: for a system in state ρ and a measurement described by a POVM {Eᵢ}, the probability of outcome i is p(i) = Tr(ρEᵢ); for a projective measurement of observable A = Σₐ a Pₐ, p(a) = ⟨ψ|Pₐ|ψ⟩ = Tr(ρPₐ) for a pure state. Born introduced the probabilistic reading in 1926 ([D25-B06]); the rule was codified in the axiomatic presentations of Dirac [D25-B14] and von Neumann [D25-B15]. Its status as a *postulate* rather than a theorem is the single most consequential interpretive fact in quantum foundations: every interpretation must either accept it as primitive, derive it from something deeper, or explain it away. Level A as an axiom of the formalism; its derivational status is contested (see below).

**The interpretive variants.** Three families of readings must be distinguished, because they carry different burdens of proof.

*(i) Frequentist/ensemble reading.* The Born rule is a statement about infinite ensembles: p(i) is the limiting relative frequency of outcome i in repeated preparations of ρ. This is the reading implicit in Ballentine's statistical interpretation ([D25-B53, B54]) and in much of the experimental literature, where probabilities are estimated by counting. The frequentist reading is clean but incomplete: it says nothing about *single* systems, leaves the rule silent on how to assign probabilities to unique events, and inherits all the standard problems of frequentist probability (the reference-class problem, the problem of the single case). For foundations purposes, it also begs the question of what the state ρ *is* — a property of the ensemble (ψ-ontic about the ensemble) or of each member (ψ-ontic about the individual)? Level A as a mathematical reading; Level D as an interpretation of single systems.

*(ii) Bayesian/subjective reading (QBism).* In QBism ([D25-B38]), the Born rule is not a statement about the world at all but a *normative constraint on an agent's beliefs*: an agent who assigns probability p(i) to outcomes and assigns quantum state ρ must satisfy p(i) = Tr(ρEᵢ) to be internally consistent, the way a Dutch-book argument constrains classical credences. The Born rule becomes a coherence condition, not a dynamical law; the measurement problem is dissolved rather than solved because there is no objective collapse to explain — only an agent's experience update. This reading is internally coherent and empirically equivalent to all other readings (it makes the same predictions), which is precisely its weakness as an interpretation: it is underdetermined by experiment and defined by its refusal to answer the ontological questions Parts 6–7 address. Level A as a coherent program; Level D as an interpretation of quantum mechanics (it is one interpretation among many, not a neutral restatement). See also Part 6 §6.7 for the full QBist formalism.

*(iii) Derivational programs.* Two families attempt to *derive* the Born rule rather than postulate it. The Gleason route (Gleason 1957; **pending Part 15 key** — no [D25-Bnn] exists yet) shows that in dimension ≥ 3, the Born rule is the *unique* noncontextual probability assignment on the projection lattice — the rule follows from noncontextuality plus the Hilbert-space structure. Its limitation is that it assumes what it derives: noncontextuality is precisely what the Kochen–Specker theorem (§5.4) shows fails for hidden-variable models, and Gleason's theorem constrains *probability measures on projections*, not the interpretation of the state. The decision-theoretic route (Deutsch 1999; Wallace; Vaidman; **pending Part 15 key**) derives the Born rule from rationality axioms for agents in a many-worlds branching structure — the rule becomes a theorem about decision-making under branching, not a law of nature. Its status is contested: the axioms are strong, the derivation is long, and the conclusion inherits all the interpretive commitments of the branching ontology. Level A for Gleason as mathematics; Level C–D for both derivations as interpretations of the Born rule.

**The Born rule across interpretations.** It is worth making explicit how each interpretive family treats the rule, because the differences foreshadow Part 6. In the Copenhagen cluster ([D25-B04, B14, B15, B50]), the Born rule is a primitive postulate — the point where the formalism touches experience. In ensemble/statistical readings ([D25-B53, B54]), it is a theorem about frequencies in the limit of infinitely many trials — a statement about ensembles, not individuals. In Bohmian mechanics ([D25-B25, B58]), the Born rule is *derived*: the |ψ|² distribution is the unique equilibrium distribution of particle positions under the guidance equation (the "quantum equilibrium hypothesis," analogous to classical statistical equilibrium but with a dynamical justification via H-theorem analogues — a derivation whose rigor is debated). In many-worlds ([D25-B27] and modern decoherence-based versions), the Born rule is the hardest problem: the branching structure gives equal weight to all branches, and recovering probabilities proportional to |amplitude|² requires either decision-theoretic axioms (Deutsch–Wallace, **pending Part 15 key**) or self-locating uncertainty arguments (Vaidman, **pending Part 15 key**) — both contested. In collapse models ([D25-B33, B34]), the Born rule is built into the stochastic dynamics: the collapse outcomes are distributed according to |ψ|² by construction, so the rule is a consequence of the noise statistics rather than a separate postulate. In QBism ([D25-B38]), it is a normative coherence condition. The PBR theorem ([D25-B41]) constrains the ψ-epistemic reading specifically: if the quantum state is merely epistemic (a state of knowledge about a deeper reality), then distinct pure states must correspond to disjoint probability distributions over the underlying reality — a constraint that ψ-ontic models satisfy trivially and ψ-epistemic models satisfy only under strong assumptions. Level A for the PBR theorem as mathematics; its interpretive force (does it rule out ψ-epistemic models? — only those satisfying its preparation-independence assumption) is Level D.

**What the Born rule is not.** It is not a dynamical law (it assigns probabilities, not trajectories); it is not a statement about individual systems in the frequentist reading (it is a statement about ensembles or agents); and it is not an interpretive commitment — every interpretation uses it, and the interpretive dispute is about what the *state* ρ and the *outcome* i denote, not about the formula p = Tr(ρE). This neutrality is why the Born rule is the least controversial equation in the theory and the most philosophically loaded: the formula is unambiguous; the referents are not.

## 5.2 The uncertainty-relation catalog

The "uncertainty principle" is not one relation but a family of bounds with different mathematical content, different physical interpretations, and different experimental tests. Collapsing them into a single slogan — as the popular literature does — obscures the actual structure. Four relations must be distinguished; Part 3 §3.5 treated the conceptual distinctions, this section gives the equations.

**(a) Kennard–Robertson preparation uncertainty.** For any two observables A, B and any state |ψ⟩, the Robertson inequality ([D25-B13])

ΔA ΔB ≥ ½ |⟨[A,B]⟩|

bounds the product of the standard deviations. Here ΔA = √(⟨A²⟩ − ⟨A⟩²) is the preparation uncertainty — a property of the state alone, measurable without disturbing the system. The inequality is saturated by Gaussian minimum-uncertainty states (coherent states, squeezed vacuum) and by eigenstates of operators satisfying [A,B] ∝ iC with C having definite value. For position–momentum, [x,p] = iℏ gives ΔxΔp ≥ ℏ/2, the Kennard form ([D25-B12]) — historically the first rigorous statement, predating Heisenberg's operational version. Level A; the inequality is a theorem about Hilbert-space geometry, not a dynamical law.

**(b) Heisenberg's original disturbance relation.** Heisenberg's 1927 paper ([D25-B11]) argued via the γ-ray microscope that measuring position with precision Δx disturbs momentum by at least Δp ~ ℏ/(2Δx), giving ΔxΔp ≳ ℏ/2 for *sequential* measurements. This is a different claim from Kennard–Robertson: it is about measurement *back-action*, not state preparation. The modern understanding (Ozawa 2003; Erhart et al. 2012; **pending Part 15 key**) is that the original Heisenberg relation as a bound on measurement error and disturbance is *not* a theorem of quantum mechanics — it fails for certain measurements, and the correct generalization is the Ozawa inequality ε(A)η(B) + ... (see (d) below). The operational content of Heisenberg's intuition survives, but the specific inequality as originally stated is falsified as a universal bound. Level A for the falsification (Ozawa's theorem and its experimental tests); Level B for the experimental confirmations.

**(c) Entropic uncertainty relations.** The entropic formulation replaces standard deviations by Shannon entropies: for measurements in mutually unbiased bases (MUBs), the Maassen–Uffink inequality (Maassen–Uffink 1988; **pending Part 15 key**) gives H(A) + H(B) ≥ −log₂ max_{a,b} |⟨a|b⟩|² = log₂ d for MUBs in dimension d — for a qubit, H(X) + H(Z) ≥ 1 bit. Entropic relations are stronger than Robertson for many purposes: they are state-independent (the bound does not depend on ⟨[A,B]⟩), they generalize to multiple measurements and to quantum-memory-assisted scenarios (the Berta et al. entanglement-of-formation bound, **pending Part 15 key**), and they connect directly to information-theoretic security proofs in quantum cryptography (D24 cross-ref). Level A as mathematics; the physical interpretation (is entropy a property of the system or of the observer's knowledge?) is the same interpretive question as §5.1.

**(d) Measurement–disturbance and noise–disturbance relations.** The modern resolution of Heisenberg's intuition is Ozawa's measurement–uncertainty relation (Ozawa 2003; **pending Part 15 key**): for a measurement of A with error ε(A) and disturbance η(B) to B, ε(A)η(B) + ε(A)σ(B) + σ(A)η(B) ≥ ½|⟨[A,B]⟩|, where σ denotes the state standard deviation. This is universally valid — unlike the original Heisenberg product ε(A)η(B) ≥ ½|⟨[A,B]⟩|, which is violated by certain weak measurements. The noise–disturbance framework of Wiseman–Jones–Doherty (2007; **pending Part 15 key**) reformulates the trade-off in terms of noise and disturbance operators with operationally defined figures of merit. Experimental tests (Erhart et al. *Nature Physics* 2012; Rozema et al. *PRL* 2012; **pending Part 15 key**) confirm Ozawa's relation and violate the original Heisenberg product — a rare case where a "principle" as historically stated was experimentally falsified and replaced by a corrected version. Level A for the theorems; Level B for the experiments.

**What the catalog shows.** The uncertainty relations are not a single principle but a hierarchy: (a) is a theorem about state geometry; (b) was a heuristic later shown to need correction; (c) is an information-theoretic strengthening; (d) is the operationally correct measurement-disturbance trade-off. All are Level A as mathematics; none by itself solves the measurement problem — they constrain what can be known or measured, not what the wavefunction is.

**Worked example — spin-1/2 Robertson saturation.** For a spin-1/2 particle in the state |+z⟩, take A = S_x and B = S_y (spin components, units of angular momentum J·s). Then ⟨S_x⟩ = ⟨S_y⟩ = 0, ⟨S_x²⟩ = ⟨S_y²⟩ = ℏ²/4, so ΔS_x = ΔS_y = ℏ/2. The commutator [S_x, S_y] = iℏS_z gives ⟨[S_x, S_y]⟩ = iℏ⟨S_z⟩ = iℏ(ℏ/2) = iℏ²/2. Robertson: ΔS_x ΔS_y ≥ ½|⟨[S_x,S_y]⟩| = ½·ℏ²/2 = ℏ²/4. The product ΔS_x ΔS_y = (ℏ/2)(ℏ/2) = ℏ²/4 — *saturated*. Unit check: S in J·s, ΔS in J·s, product in (J·s)²; RHS ℏ²/4 in (J·s)² ✓. The state |+z⟩ is a minimum-uncertainty state for the S_x–S_y pair — a direct analogue of the Gaussian coherent state for x–p. This is Level A: an exact algebraic identity, no approximation.

## 5.3 Bell-type inequalities as constraints on classical models

Part 4 §4.4 derived the Bell inequalities; this section catalogs them as *constraints on classical models* — each inequality encodes a specific classical assumption, and each quantum violation falsifies that assumption while leaving others intact.

**(a) CHSH and the Tsirelson bound.** The Clauser–Horne–Shimony–Holt inequality ([D25-B24])

|S| = |E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′)| ≤ 2

holds for any local hidden-variable theory. Quantum mechanics violates it maximally for the singlet state at the Tsirelson bound |S| = 2√2 ≈ 2.828 (Tsirelson 1980; **pending Part 15 key** — no [D25-Bnn] exists yet) — the algebraic maximum for quantum correlations, proven by the operator norm of the CHSH operator C = AB + AB′ + A′B − A′B′ satisfying C² ≤ 8I. The gap between 2 and 2√2 is not arbitrary: it is the maximum violation compatible with the no-signaling constraint (§5.7) — a PR-box correlation achieving |S| = 4 would violate no-signaling. Level A for both bounds; the singlet achieves 2√2 exactly (worked in Inst-04 §4.8).

**(b) Clauser–Horne and other Bell variants.** The original Clauser–Horne inequality (1974; **pending Part 15 key**) uses only detection events — no "no-detection" outcomes — making it robust to the detection loophole in principle (though experimentally demanding). The Wigner version (Wigner 1970; **pending Part 15 key**) derives a contradiction from a single measurement outcome rather than statistics — a proof by contradiction for a specific state. The CH inequality and its descendants are Level A as mathematics; their experimental status is Part 8.

**(c) Leggett-type inequalities.** Leggett's 2003 inequality ([D25-B37]) constrains a different class of models: *crypto-nonlocal* hidden-variable theories that reproduce Bell violations but retain macroscopic realism — the assumption that a macroscopic system is always in a definite state regardless of observation. The Leggett inequality is violated by quantum mechanics for certain entangled states, showing that no theory can simultaneously reproduce quantum correlations and maintain classical macroscopic realism. Experimental tests (Groblacher et al. *Nature* 2007; **pending Part 15 key**) report violations, but the noninvasiveness assumption underlying the test is itself contested — the inequality is Level A as mathematics, Level B as experimental confirmation, Level C as a constraint on "classical" hidden-variable theories (the assumptions are stronger than locality).

**(d) Leggett–Garg inequalities and macrorealism.** The Leggett–Garg inequality (Leggett–Garg 1985; **pending Part 15 key**) constrains *temporal* correlations: for a dichotomic variable Q = ±1 measured at three times, the combination K₃ = ⟨Q(t₂)Q(t₁)⟩ + ⟨Q(t₃)Q(t₂)⟩ − ⟨Q(t₃)Q(t₁)⟩ satisfies K₃ ≤ 1 under the assumptions of macrorealism (the system is always in a definite state) and noninvasive measurability (measurement does not disturb the state). Quantum mechanics violates this for certain two-level systems — the maximum quantum value is K₃ = 3/2 for an appropriately chosen evolution. The significance: Leggett–Garg tests are not about *spatial* nonlocality but about whether a single system can be described classically in time — a probe of the measurement problem itself. Experimental tests in superconducting qubits and photonic systems (Palacios-Laloy et al. *Nature Physics* 2010; **pending Part 15 key**) report violations.

*Worked example — maximum quantum Leggett–Garg violation.* For a qubit undergoing coherent precession about the x-axis with Hamiltonian H = (ℏω/2)σ_x and projective measurements of σ_z at equally spaced times t₁ = 0, t₂ = τ, t₃ = 2τ, the two-time correlation is C_{ij} = ⟨σ_z(t_i)σ_z(t_j)⟩ = cos[ω(t_j − t_i)] — the precession rotates the measured basis between times. Then K₃ = C₁₂ + C₂₃ − C₁₃ = cos(ωτ) + cos(ωτ) − cos(2ωτ) = 2cos(ωτ) − cos(2ωτ). Writing x = cos(ωτ) and using cos(2ωτ) = 2x² − 1: K₃ = 2x − 2x² + 1 = −2(x − ½)² + 3/2, maximized at x = ½, i.e., ωτ = π/3, giving K₃ = 3/2 — the quantum maximum, exceeding the macrorealist bound K₃ ≤ 1 by 50%. For a qubit with ω/2π = 1 MHz, τ = (π/3)/ω = (π/3)/(2π×10⁶ s⁻¹) ≈ 1.67×10⁻⁷ s — comfortably within coherence times of modern superconducting and trapped-ion qubits. Unit check: ωτ dimensionless, K₃ dimensionless ✓; ω [rad/s] × τ [s] = rad ✓. Level A for the algebra; Level B for experimental realizations (the noninvasiveness loophole — that projective σ_z measurements disturb subsequent σ_z statistics — must be addressed by weak measurements or ideal-negative-result protocols, which is why experimental Leggett–Garg tests are subtler than Bell tests); the interpretation is Level D. Level A for the theorem; Level B for experiments; the interpretation (does a Leggett–Garg violation prove "the system was in a superposition"?) is Level D — the noninvasiveness assumption is the weak point, as with Leggett-type inequalities.

**(e) Causal-structure inequalities.** The strongest form of the Bell argument replaces the locality assumption with a general *causal* assumption: the observed correlations must be compatible with a directed acyclic graph (DAG) of causal influences. Brukner and collaborators (Brukner 2012 *Nature Physics*; **pending Part 15 key**) derived inequalities violated by quantum correlations that satisfy *all* Bell inequalities — demonstrating that quantum mechanics is incompatible with *any* classical causal explanation, not merely local ones. This is the deepest constraint: it does not say "quantum mechanics is nonlocal" but "quantum mechanics is not classically causal" — a statement about the structure of explanation itself. Level A as theorem; the interpretive implications (what causal structure, if any, does quantum mechanics have?) are the business of Part 10 §10.2 and are Level D.

**The common structure.** All Bell-type inequalities encode a classical assumption — locality, macroscopic realism, noninvasiveness, or classical causality — and all are violated by quantum mechanics. The violations are Level A (theorems) and Level B (experiments); *which* assumption to abandon is Level D. The inequalities are constraints on models, not laws of nature — they tell us what classical explanations fail, not what quantum mechanics is.

## 5.4 Kochen–Specker and contextuality inequalities

Where Bell inequalities constrain *spatially separated* systems, Kochen–Specker-type inequalities constrain *single* systems — the contextuality of quantum mechanics is a property of the state space itself, not of entanglement.

**(a) The Kochen–Specker theorem.** The Kochen–Specker theorem ([D25-B35]) states that in a Hilbert space of dimension ≥ 3, no assignment of definite values to all observables can reproduce the quantum statistics while respecting the functional composition principle (the value of a function of commuting observables equals the function of their values). Equivalently, the projection lattice cannot be colored with two colors such that every orthonormal basis contains exactly one "yes" — the coloring problem of Part 4 §4.3. The theorem is state-independent: it does not require entanglement or specific states; it is a property of the Hilbert-space structure itself. Level A; the theorem is a mathematical fact about the projection lattice.

**(b) The KCBS inequality.** The Klyachko–Can–Binicioğlu–Shumovsky inequality (KCBS 2008 *PRL* 101, 020403; **pending Part 15 key**) is the simplest state-dependent contextuality inequality: for five observables A₁,...,A₅ on a qutrit with cyclic orthogonality (each Aᵢ commutes with Aᵢ₊₁), the quantity β = Σᵢ ⟨AᵢAᵢ₊₁⟩ satisfies β ≥ −3 for any noncontextual model, while quantum mechanics achieves β_min = 5 − 4√5 ≈ −3.944 for a specific state and measurement choice. The violation is modest (~32% beyond the classical bound) but sufficient to rule out noncontextual hidden variables. Experimental tests (Lapkiewicz et al. *Nature* 474, 490 (2011); **pending Part 15 key**) confirmed the violation in a photonic qutrit. Level A for the bound; Level B for the experiment.

**(c) State-independent contextuality: the Peres–Mermin square.** The Peres–Mermin square ([D25-B36]) provides a state-independent proof of contextuality: a 3×3 array of nine observables on two qubits (tensor products of Pauli operators) arranged so that each row and column contains three mutually commuting observables whose product is +I or −I. The contradiction arises algebraically: assigning ±1 values to each observable consistent with the product constraints leads to 1 = −1. The inequality form (the Peres–Mermin inequality) is violated by *every* quantum state — the violation is state-independent, the strongest form of contextuality. Level A; the algebraic proof is in Inst-04 §4.8.

**(d) Exclusivity-graph bounds.** The modern formulation of contextuality uses exclusivity graphs: vertices are measurement events, edges connect mutually exclusive events (those that cannot both occur). The classical bound is the independence number α(G); the quantum bound is the Lovász number ϑ(G), which can exceed α(G) — the gap is the contextuality violation. For the KCBS pentagon, α = 2 and ϑ = √5 ≈ 2.236, giving the quantum advantage. This graph-theoretic formulation unifies contextuality, nonlocality (Bell inequalities are exclusivity-graph bounds for spatially separated systems), and the resource theory of contextuality for quantum computing (Part 9 §9.2). Level A as mathematics; the physical interpretation (is contextuality a property of nature or of our description?) is Level D.

**What contextuality inequalities show.** They demonstrate that quantum mechanics cannot be embedded in a noncontextual hidden-variable model — the outcome of a measurement cannot depend only on the observable measured, but also on which compatible measurements are performed alongside it. This is a stronger constraint than Bell's: it applies to single systems, requires no entanglement, and is state-independent in the Peres–Mermin case. Whether contextuality is a *feature* of nature or a *bug* of the Hilbert-space formalism is the interpretive question Parts 6 and 10 address.

## 5.5 Master equations: dynamical approximations and modifications

The Schrödinger equation is exact for closed systems; real systems are open, and the master equation is the tool for describing their reduced dynamics. Three families must be distinguished: exact-but-approximate (Born–Markov), phenomenological (Lindblad), and fundamental modifications (GRW/CSL).

**(a) The GKSL/Lindblad master equation.** For a system weakly coupled to an environment with short correlation time, the Born–Markov approximation yields the Gorini–Kossakowski–Sudarshan–Lindblad equation (GKSL 1976; Lindblad 1976; **pending Part 15 key** — no [D25-Bnn] exists yet):

dρ/dt = −i[H,ρ]/ℏ + Σₖ (LₖρLₖ† − ½{Lₖ†Lₖ,ρ})

where Lₖ are Lindblad (jump) operators encoding the decoherence channels. The equation is trace-preserving and completely positive — the most general form of Markovian quantum dynamics (Lindblad's theorem). For collisional decoherence, Lₖ are spatial localization operators; for amplitude damping, L = √γ σ₋; for dephasing, L = √γ σ_z. The equation is an *approximation*: it assumes weak coupling and memoryless environment, valid when the environmental correlation time is much shorter than the system dynamics. Level A as mathematics (D20/D42 cross-ref for the formalism); the approximation's regime of validity is a physics question, not a mathematical one.

**(b) The Caldeira–Leggett model.** The Caldeira–Leggett model (Caldeira–Leggett 1983; **pending Part 15 key**) provides the canonical microscopic derivation of decoherence: a harmonic-oscillator system coupled to a bath of harmonic oscillators. In the high-temperature limit, the reduced dynamics yields a Fokker–Planck equation for the Wigner function with diffusion coefficient D = 2mγk_BT/ℏ² — the quantum-to-classical transition made quantitative. The model shows that decoherence is not a mysterious collapse but a consequence of entanglement with environmental degrees of freedom — the off-diagonal elements of ρ_S decay because the environment records which-path information. Level A as mathematics; Level C for specific parameter values (the model is exactly solvable only for harmonic systems).

**(c) GRW and CSL stochastic equations.** Collapse models modify the dynamics itself, not as an approximation but as a fundamental alternative. The GRW model ([D25-B33]) adds stochastic localization jumps: each particle experiences hits at rate λ ≈ 10⁻¹⁶ s⁻¹, each localizing its wavefunction to a Gaussian of width r_C ≈ 10⁻⁷ m. The continuous-time limit is the stochastic Schrödinger equation (SSE):

d|ψ⟩ = [−iH/ℏ dt + Σₖ (Lₖ − ⟨Lₖ⟩) dWₖ(t) − ½Σₖ(Lₖ†Lₖ − ⟨Lₖ†Lₖ⟩) dt] |ψ⟩

where dWₖ are independent Wiener processes and Lₖ are collapse operators. The CSL model ([D25-B34]) replaces discrete jumps with a continuous noise field coupled to mass density: λ_M = λ₀(M/m₀)² where m₀ is the nucleon mass. The SSE is nonlinear (the ⟨Lₖ⟩ terms depend on the state) — a fundamental departure from linear quantum mechanics. Level A as mathematics; the models are empirically constrained but not falsified (§5.6).

**(d) The distinction that matters.** Master equations (a) and (b) are *derived* — they approximate unitary dynamics of a larger closed system. Collapse models (c) are *postulated* — they modify the dynamics of the system itself. The experimental distinction is that collapse models predict deviations from quantum mechanics (spontaneous heating, diffusion, loss of coherence in isolated systems) that master equations do not. No such deviations have been detected; the bounds on (λ, r_C) are the strongest constraints on modifications of quantum mechanics.

## 5.6 Collapse-model parameter bounds as empirical equations

The collapse models of §5.5(c) are not merely interpretive alternatives — they make *quantitative* predictions that can be tested. The parameter space (λ, r_C) is constrained by experiment, and the constraints are the empirical content of collapse models. This section collects the bounds; the parameter-space figure of Part 4 §4.6 established the formalism, and Figure 5 below consolidates the experimental landscape.

**(a) The parameter space.** GRW has two parameters: the collapse rate λ (per particle, per second) and the localization width r_C (meters). CSL has λ₀ (fundamental rate) and r_C, with the mass-proportional scaling λ_M = λ₀(M/m₀)². The original GRW values (λ ≈ 10⁻¹⁶ s⁻¹, r_C ≈ 10⁻⁷ m) are now largely excluded; current bounds come from matter-wave interferometry, optomechanical systems, and precision measurements.

**(b) Interferometric bounds.** Matter-wave interferometry with large molecules (C₇₀, C₆₀₀ fullerene; **pending Part 15 key** — Zeilinger group experiments) constrains collapse models: a superposition of a molecule of mass m over time t would be destroyed by collapse if λ_eff·t ~ 1. The observed interference visibility sets an upper bound on λ for given r_C. For C₇₀ (m ≈ 840 amu ≈ 1.4×10⁻²¹ kg, ~840 nucleons), the GRW rate λ_eff ≈ 840×10⁻¹⁶ ≈ 8×10⁻¹⁴ s⁻¹ → τ ≈ 4×10¹³ s ≈ 1.3 million years — far longer than the experiment, so GRW is *not* excluded by C₇₀ interferometry alone. The bounds tighten for larger masses: optomechanical oscillators and proposed molecule interferometers (m ~ 10⁶–10⁹ amu) would probe the parameter space where collapse effects become marginally detectable. Level B for the experimental bounds; Level C for the specific parameter values (they depend on the collapse model variant).

**(c) Spontaneous heating and radiation.** Collapse models predict that a free particle gains energy spontaneously: the collapse mechanism localizes the wavefunction, which requires momentum kicks. For CSL, the heating rate is dE/dt = (λ₀ ℏ²)/(4 r_C² m₀) × (M/m₀) — a particle of mass M gains energy at a rate proportional to its mass. For a nucleon (M = m₀), dE/dt ≈ λ₀ ℏ²/(4 r_C² m₀). With λ₀ ~ 10⁻¹⁶ s⁻¹ and r_C ~ 10⁻⁷ m, this gives dE/dt ~ 10⁻³⁶ J/s ~ 10⁻¹⁷ eV/s — utterly negligible for individual particles but potentially detectable for bulk matter: a gram of material would gain ~10⁻¹⁴ J/s ~ 10⁻⁷ W — still small but within reach of precision cryogenic experiments. The strongest bounds come from X-ray emission experiments (collapse-induced radiation) and optomechanical cooling limits. Level B for the theoretical prediction; Level C for the experimental bounds (they are model-dependent and vary by orders of magnitude across the literature).

**(d) Worked example — CSL heating rate for a gram of matter.** The heating prediction can be made quantitative with an order-of-magnitude estimate. Each collapse event localizes a nucleon to width r_C, imparting a momentum kick of characteristic size Δp ~ ℏ/r_C and hence a kinetic-energy increment ΔE ~ (Δp)²/(2m₀) ~ ℏ²/(2m₀r_C²). Under mass-proportional CSL, each of the N = M/m₀ nucleons collapses at rate λ₀, so the total heating rate is

dE/dt ≈ N λ₀ ℏ²/(2m₀ r_C²) = λ₀ ℏ² M/(2m₀² r_C²)

Taking the canonical GRW-era values λ₀ = 10⁻¹⁶ s⁻¹, r_C = 10⁻⁷ m, m₀ = 1.67×10⁻²⁷ kg (nucleon mass), ℏ = 1.055×10⁻³⁴ J·s, and M = 10⁻³ kg (one gram): numerator λ₀ℏ²M = 10⁻¹⁶ × (1.055×10⁻³⁴)² × 10⁻³ ≈ 1.1×10⁻⁸⁷ (units: J²·s·kg); denominator 2m₀²r_C² = 2×(1.67×10⁻²⁷)²×(10⁻⁷)² ≈ 5.6×10⁻⁶⁸ (units: kg²·m²). Ratio ≈ 2.0×10⁻²⁰ J/s ≈ 0.12 eV/s per gram — about 20 pW per kilogram-scale sample, a rate that cryogenic precision experiments could in principle detect. Unit check: λ₀ [s⁻¹] · ℏ² [J²s²] · M [kg] / (m₀² [kg²] · r_C² [m²]) = J²s·kg/(s·kg²·m²) = J²s/(kg·m²) = J/s ✓ (using kg·m² = J·s²). The coefficient is convention-dependent (the factor ½ and geometric factors of order unity vary across CSL formulations), so this is Level C as a number; the scaling dE/dt ∝ λ₀M/r_C² is Level A. The physical point: current experimental bounds force λ₀ orders of magnitude below the canonical value, so the predicted heating for allowed parameters is far below present sensitivity — collapse models survive by becoming experimentally indistinguishable, which is precisely the FAPP convergence noted in Inst-04 §4.6.

**(e) The figure.** Figure 5 shows the collapse-model parameter space: λ vs r_C, with excluded regions from interferometry, heating, and radiation experiments. The allowed region is a narrow band orders of magnitude below the original GRW values — collapse models are constrained but not falsified. A sufficiently weak collapse rate (λ ~ 10⁻²⁰ s⁻¹ or smaller) remains viable and would be indistinguishable from decoherence for all practical purposes — the "FAPP" limit where collapse and decoherence converge.

**Figure 5.** Collapse-model parameter space (λ vs r_C). The shaded regions are excluded by matter-wave interferometry (upper bound on λ for given r_C), spontaneous heating (upper bound on λ₀), and X-ray/radiation emission (lower bound on r_C for given λ). The original GRW point (λ ≈ 10⁻¹⁶ s⁻¹, r_C ≈ 10⁻⁷ m) lies in the excluded region; the allowed band is orders of magnitude weaker. The figure illustrates that collapse models are *empirically constrained* — they are not ruled out but are pushed toward parameter values where they are experimentally indistinguishable from standard quantum mechanics with decoherence.

## 5.7 No-signaling, no-cloning, and information-disturbance tradeoffs

Three constraints bound what quantum mechanics can do — they are not interpretive choices but theorems or near-theorems about the structure of the theory.

**(a) The no-signaling theorem.** For any bipartite quantum state ρ_AB and any local operation on Alice's side, Bob's reduced state ρ_B = Tr_A(ρ_AB) is unchanged — Alice cannot signal to Bob by local operations alone. This is a theorem (proved in Inst-04 §4.2 by explicit calculation: the partial trace over Alice's system eliminates all dependence on her measurement choice). The theorem is what makes quantum nonlocality compatible with relativity: the correlations are nonlocal but the *statistics* are local — Bob's measurement outcomes are statistically independent of Alice's choice of measurement. Level A; the theorem is a mathematical fact about the tensor-product structure. Its interpretive significance (does no-signaling mean the world is local? — no, it means the *observable statistics* are local; the ontology may still be nonlocal) is Level D.

**(b) The no-cloning theorem.** The no-cloning theorem (Wootters–Zurek 1982; Dieks 1982; **pending Part 15 key** — no [D25-Bnn] exists yet) states that no quantum operation can copy an arbitrary unknown state: there is no unitary U such that U|ψ⟩|0⟩ = |ψ⟩|ψ⟩ for all |ψ⟩. The proof is a two-line argument: unitarity preserves inner products, so ⟨ψ|φ⟩ = ⟨ψ|φ⟩² for all ψ, φ — impossible unless ψ = φ or ψ ⊥ φ. The theorem is the foundation of quantum cryptography (D24 cross-ref): it is why quantum key distribution is secure — an eavesdropper cannot copy the quantum states without disturbing them. Level A; the theorem is a mathematical fact about unitarity and inner products.

**(c) Information-disturbance tradeoffs.** The no-cloning theorem has a quantitative refinement: any attempt to gain information about an unknown state necessarily disturbs it. The trade-off is quantified by the information-disturbance relation (Fuchs–Peres 1996; **pending Part 15 key**): for a measurement that extracts I bits of information about a state, the disturbance D satisfies I + D ≤ log₂ d for a d-dimensional system — perfect information (I = log₂ d) requires complete disturbance (D = log₂ d), and no information (I = 0) allows no disturbance (D = 0). This is the quantitative content of the Heisenberg intuition at the level of state estimation rather than measurement error. Level A as mathematics; the operational significance (is the trade-off a property of nature or of our measurement apparatus?) is Level D.

**(d) The common structure.** All three constraints — no-signaling, no-cloning, information-disturbance — are consequences of the Hilbert-space structure: linearity, unitarity, and the tensor-product decomposition. They are not independent postulates but theorems about the same mathematical object. Their interpretive significance is that they bound what any interpretation can claim: no interpretation can permit signaling, cloning, or disturbance-free information gain without modifying the formalism — which is what collapse models and other modifications attempt (and are constrained by §5.6).

## 5.8 The correspondence principle and the Ehrenfest theorem

The classical limit is not a single theorem but a hierarchy of statements about when quantum mechanics reduces to classical mechanics. Two anchors must be distinguished: Bohr's correspondence principle (a heuristic) and Ehrenfest's theorem (a mathematical statement).

**(a) Bohr's correspondence principle.** Bohr's correspondence principle ([D25-B03]) states that quantum mechanics must reproduce classical mechanics in the limit of large quantum numbers — the frequencies and intensities of spectral lines approach classical predictions as n → ∞. This was a *heuristic* for constructing the old quantum theory, not a theorem; it guided Bohr's atom model and the development of matrix mechanics. Its modern status is that it is a special case of the more general classical-limit program: for systems with a well-defined classical limit (large action compared to ℏ, narrow wavepackets, decoherence timescales short compared to dynamical timescales), quantum mechanics reproduces classical predictions. Level A as a historical principle; Level C as a universal statement (it fails for systems without a classical limit, e.g., spin, or for macroscopic quantum phenomena like superconductivity).

**(b) The Ehrenfest theorem.** Ehrenfest's theorem ([D25-B21]) states that for a wavepacket ψ(x,t), the expectation values of position and momentum obey

d⟨x⟩/dt = ⟨p⟩/m,    d⟨p⟩/dt = −⟨∇V(x)⟩

which are *exactly* Hamilton's equations for the expectation values — not approximations. The catch is that ⟨∇V(x)⟩ ≠ ∇V(⟨x⟩) in general: the equations close only if the potential is at most quadratic (harmonic oscillator) or if the wavepacket is sufficiently localized that ∇V varies negligibly across it. For general potentials, the expectation-value dynamics is not closed — quantum corrections (the "quantum potential" of Bohmian mechanics, or equivalently the ℏ²∇²ψ/2m term) prevent exact classical behavior. Level A as a theorem; the classical limit requires the additional conditions of decoherence, large mass, and narrow wavepackets — the program of Part 4 §4.10.

**(c) The classical limit as emergence.** The modern understanding (decoherence [D25-B55, B56]; collapse models [D25-B33, B34]; pilot-wave [D25-B25, B58]) is that classicality is not a limit of quantum mechanics but an *emergent* property: for macroscopic systems, decoherence timescales are so short that superpositions are suppressed before they can be observed, and the effective dynamics is classical. The Ehrenfest theorem provides the dynamical backbone; decoherence provides the selection of pointer states; collapse models provide an alternative mechanism. Which mechanism is correct is the interpretive question — but all agree that the classical world is what remains when quantum effects are averaged over environmental degrees of freedom (or collapsed, or guided by hidden variables). Level A for the mathematics; Level D for the interpretation.

## 5.9 Equation catalog

The following table consolidates the fundamental equations of quantum foundations, with their domains, units, and interpretive status. "Interpretation-status" indicates whether the equation is a theorem (T), an axiom (A), an approximation (Ap), or a constraint on models (C).

| Equation | Symbol | Units | Domain | Interpretation-status |
|----------|--------|-------|--------|----------------------|
| Born rule: p(i) = Tr(ρEᵢ) | p | dimensionless | Any state, any POVM | Axiom (A); derivational programs contested |
| Robertson: ΔAΔB ≥ ½\|⟨[A,B]⟩\| | ΔA, ΔB | units of A·B | Any state, any observables | Theorem (T) |
| Kennard: ΔxΔp ≥ ℏ/2 | Δx, Δp | m · kg·m/s | Position–momentum | Theorem (T) |
| Maassen–Uffink: H(A)+H(B) ≥ log₂d | H | bits | MUBs, dimension d | Theorem (T) |
| Ozawa: ε(A)η(B)+ε(A)σ(B)+σ(A)η(B) ≥ ½\|⟨[A,B]⟩\| | ε, η, σ | units of A·B | Any measurement | Theorem (T) |
| CHSH: \|S\| ≤ 2 (classical), ≤ 2√2 (quantum) | S | dimensionless | Two qubits, local measurements | Constraint (C); Tsirelson bound T |
| KCBS: β ≥ −3 (noncontextual), ≥ 5−4√5 (quantum) | β | dimensionless | Qutrit, five observables | Constraint (C) |
| Peres–Mermin: state-independent contextuality | — | dimensionless | Two qubits, 3×3 array | Theorem (T) |
| Leggett–Garg: K₃ ≤ 1 (macrorealism), ≤ 3/2 (quantum) | K₃ | dimensionless | Dichotomic Q, three times | Constraint (C) |
| GKSL: dρ/dt = −i[H,ρ]/ℏ + Σ(LρL†−½\{L†L,ρ\}) | ρ | dimensionless | Markovian open systems | Approximation (Ap) |
| Caldeira–Leggett: D = 2mγk_BT/ℏ² | D | s⁻¹ | High-T harmonic bath | Approximation (Ap) |
| GRW: λ ≈ 10⁻¹⁶ s⁻¹, r_C ≈ 10⁻⁷ m | λ, r_C | s⁻¹, m | Collapse model | Postulate (P); empirically bounded |
| CSL: λ_M = λ₀(M/m₀)² | λ_M | s⁻¹ | Mass-proportional collapse | Postulate (P); empirically bounded |
| SSE: d\|ψ⟩ = [−iH/ℏ + stochastic terms]dt | ψ | dimensionless | Collapse models | Postulate (P) |
| No-signaling: ρ_B unchanged by Alice's operations | ρ_B | dimensionless | Bipartite systems | Theorem (T) |
| No-cloning: no U with U\|ψ⟩\|0⟩ = \|ψ⟩\|ψ⟩ ∀ψ | — | — | Arbitrary states | Theorem (T) |
| Information-disturbance: I + D ≤ log₂d | I, D | bits | State estimation | Theorem (T) |
| Ehrenfest: d⟨x⟩/dt = ⟨p⟩/m, d⟨p⟩/dt = −⟨∇V⟩ | ⟨x⟩, ⟨p⟩ | m, kg·m/s | Expectation values | Theorem (T); classical limit approximate |
| Decoherence factor: D(t) = \|⟨ε₁(t)\|ε₂(t)⟩\| ≈ exp(−Λt(Δx/λ)²) | D | dimensionless | System–environment | Approximation (Ap) |
| Quantum Darwinism: I(S:F) = S(ρ_S)+S(ρ_F)−S(ρ_{SF}) | I | bits | System–environment fragments | Theorem (T) for CQ states |
| von Neumann entropy: S(ρ) = −Tr(ρ ln ρ) | S | nats | Any density operator | Definition (D) |
| Mutual information: I(S:F) = S(ρ_S)+S(ρ_F)−S(ρ_{SF}) | I | bits | Bipartite states | Definition (D) |

*Notes on the catalog.* (i) "Interpretation-status" refers to the equation's status *within* quantum mechanics — whether it is derived, postulated, or approximate — not to its interpretive significance, which is assessed separately in Parts 6–10. (ii) The collapse-model parameters (λ, r_C, λ₀) are the only entries that are *postulates* rather than theorems or approximations — they are the points where quantum mechanics could be modified, and §5.6 gives their empirical bounds. (iii) The Born rule is the only axiom — every other entry is derived from it and the Hilbert-space structure. (iv) Units are given in SI; natural units (ℏ = c = 1) are used in Parts 6–10 for compactness.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        25 — Foundations of Quantum Theory
CURRENT DOCUMENT ID:   PHYS-D25
CURRENT PART:          5 (COMPLETE through §5.9)
CURRENT CHAPTER:       Parts 1–5
COMPLETED SECTIONS:    Part 5 §§5.1–5.9 (Born rule & variants frequentist/
                       ensemble/Bayesian-QBism/derivational Gleason &
                       decision-theoretic; uncertainty catalog Kennard–
                       Robertson/Heisenberg disturbance/entropic Maassen–
                       Uffink/Ozawa measurement–disturbance/Wiseman–Jones–
                       Doherty noise–disturbance; Bell-type inequalities
                       CHSH/Tsirelson/Clauser–Horne/Wigner/Leggett-type/
                       Leggett–Garg K₃/causal-structure Brukner; KS/
                       contextuality inequalities KCBS β bounds/Peres–
                       Mermin state-independent/exclusivity graphs;
                       master equations GKSL/Lindblad/Caldeira–Leggett/
                       GRW-CSL stochastic SSE; collapse-model parameter
                       bounds interferometry/heating/radiation; no-
                       signaling/no-cloning/information-disturbance; Ehrenfest
                       theorem/correspondence principle/classical limit;
                       equation catalog table)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see TOC_AND_ALLOCATION.md installment plan)
APPROXIMATE WORD COUNT: see wc -w output; cumulative in 00_metadata.json
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md keys cited inline; TOC_AND_ALLOCATION
                       §Part 5; Inst-04 continuity record scope
EQUATIONS DOCUMENTED:  Born rule p(i) = Tr(ρEᵢ); Robertson ΔAΔB ≥
                       ½|⟨[A,B]⟩|; Kennard ΔxΔp ≥ ℏ/2; Maassen–Uffink
                       H(A)+H(B) ≥ log₂d; Ozawa ε(A)η(B)+ε(A)σ(B)+σ(A)η(B)
                       ≥ ½|⟨[A,B]⟩|; CHSH |S| ≤ 2 classical, ≤ 2√2 Tsirelson;
                       KCBS β ≥ −3 noncontextual, ≥ 5−4√5 ≈ −3.944 quantum;
                       Leggett–Garg K₃ ≤ 1 macrorealism, ≤ 3/2 quantum;
                       GKSL dρ/dt = −i[H,ρ]/ℏ + Σ(LρL†−½{L†L,ρ});
                       Caldeira–Leggett D = 2mγk_BT/ℏ²; GRW λ ≈ 10⁻¹⁶ s⁻¹,
                       r_C ≈ 10⁻⁷ m; CSL λ_M = λ₀(M/m₀)²; SSE d|ψ⟩ =
                       [−iH/ℏ + stochastic terms]dt; no-signaling theorem;
                       no-cloning theorem; information-disturbance I + D ≤
                       log₂d; Ehrenfest d⟨x⟩/dt = ⟨p⟩/m, d⟨p⟩/dt = −⟨∇V⟩;
                       decoherence factor D(t) ≈ exp(−Λt(Δx/λ)²);
                       quantum Darwinism I(S:F); von Neumann entropy;
                       mutual information
IMPORTANT CONCEPTS ESTABLISHED: Born rule as axiom vs theorem (Gleason/
                       decision-theoretic derivations); uncertainty-relation
                       hierarchy (preparation/disturbance/entropic/noise–
                       disturbance); Bell inequalities as classical-model
                       constraints (locality/macrorealism/causality); KCBS/
                       Peres–Mermin/exclusivity-graph contextuality; master
                       equations as derived approximations vs collapse
                       models as postulated modifications; collapse-parameter
                       bounds as empirical equations; no-signaling/no-cloning/
                       information-disturbance as Hilbert-space theorems;
                       correspondence principle vs Ehrenfest theorem vs
                       decoherence-emergence classical limit
WORKED EXAMPLE:        (i) Spin-1/2 Robertson saturation: |+z⟩ state,
                       ΔS_x = ΔS_y = ℏ/2, ⟨[S_x,S_y]⟩ = iℏ²/2, product
                       ℏ²/4 = RHS ℏ²/4 — saturated, Level A, unit check
                       (J·s)² ✓; (ii) Leggett–Garg K₃ for coherently driven
                       qubit: K₃ = 2cos(ωτ) − cos(2ωτ), max 3/2 at ωτ = π/3,
                       τ = (π/3)/(2π×10⁶ Hz) ≈ 1.67×10⁻⁷ s — Level A math,
                       Level B physical realizability
FIGURE:               Figure 5 — collapse-model parameter space (λ vs r_C)
                       with excluded regions from interferometry, heating,
                       radiation; original GRW point excluded, allowed band
                       orders of magnitude weaker
CROSS-REFERENCES CREATED: D20 (Hilbert-space formalism/master equations),
                       D24 (quantum information/no-cloning/cryptography),
                       D42 (open quantum systems/Caldeira–Leggett), D46
                       (quantum gravity/classical limit), D05 (ontology/
                       epistemology), D03 (probability foundations)
BIBLIOGRAPHY GAPS FLAGGED (pending Part 15 keys): Tsirelson 1980; Wigner
                       1970 Bell version; Clauser–Horne 1974; Leggett–Garg
                       1985; Brukner 2012 causal inequalities; KCBS 2008
                       PRL; Lapkiewicz 2011 Nature; Maassen–Uffink 1988;
                       Ozawa 2003; Erhart 2012; Rozema 2012; Wiseman–Jones–
                       Doherty 2007; Berta entropic uncertainty; Wootters–
                       Zurek 1982 no-cloning; Dieks 1982; Fuchs–Peres 1996
                       information-disturbance; Lindblad 1976/GKSL 1976;
                       Caldeira–Leggett 1983; C₇₀/fullerenes interferometry;
                       X-ray emission bounds; optomechanical bounds; Deutsch
                       1999/Wallace/Vaidman Born-rule derivations (carried
                       from Inst-04)
UNRESOLVED RESEARCH QUESTIONS: Born-rule derivation status (Gleason vs
                       decision-theoretic); measurement-disturbance relation
                       experimental precision; collapse-model parameter space
                       (λ, r_C bounds tightening); causal-structure
                       inequalities generalization; classical-limit
                       conditions consensus
KNOWN ERRORS REQUIRING REVIEW: none
NOTE:                 All post-1985 experimental claims tagged Level B/C
                       without [D25-Bnn] keys as before; Part 15 must add
                       primary-source entries before audit (S2 compliance)
EXACT NEXT GENERATION TASK: Write PHYS-D25-Inst-06.md — Part 6a
                       Interpretations I (~7,000 words per TOC): Copenhagen
                       cluster (Bohr complementarity/Heisenberg disturbance/
                       Dirac–von Neumann axioms/historiography); statistical/
                       ensemble interpretations (Ballentine/Born rule as
                       frequency/Einstein's preference/PBR theorem boundary);
                       consistent/decoherent histories (Griffiths/Omnès/
                       Gell-Mann–Hartle/decoherence functional/single-
                       framework rule/status assessment); measurement-problem
                       three-guise distinction (outcome/preferred-basis/
                       ontology); comparative matrix within Part 6a
```

---

*Installment 5 ends at §5.9, completing Part 5. Installment 6 begins Part 6a (Interpretations I: Copenhagen cluster, statistical/ensemble, consistent histories).*
