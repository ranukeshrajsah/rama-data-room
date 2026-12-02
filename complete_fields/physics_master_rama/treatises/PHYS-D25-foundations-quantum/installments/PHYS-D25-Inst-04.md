---
title: "PHYSICS DOMAIN 25 — FOUNDATIONS OF QUANTUM THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D25-foundations-quantum/installments/PHYS-D25-Inst-04.md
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
target_words_this_installment: "7,500"
actual_word_count: "7,486 (this installment; verified via wc -w 2026-11-24;"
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
TARGET WORDS (THIS INSTALLMENT): 7,500
ACTUAL WORD COUNT:      7,486 (this installment; verified via wc -w 2026-11-24;
                        includes markdown/LaTeX tokens)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 10 (see continuity record)
ACADEMIC LEVEL:         Postgraduate / research-level monograph
PREREQUISITE KNOWLEDGE: Installments 1–3 (Parts 1–3 complete); Hilbert-space QM
                        formalism (PHYS-D20); density operators; probability theory
PRIOR INSTALLMENT:      PHYS-D25-Inst-03.md
NEXT INSTALLMENT:       PHYS-D25-Inst-05.md (Part 5 Fundamental Laws,
                        Principles & Equations: Born rule variants, uncertainty
                        catalog, Bell-type/Leggett–Garg inequalities, master
                        equations, collapse bounds, no-signaling/no-cloning,
                        equation catalog)
```

**Installment:** 04 · **Parts covered:** Part 4 (Mathematical Foundations, §§4.1–4.10 complete) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2; source-class tags per S2.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*(This part supplies the mathematical machinery on which the interpretive disputes of Parts 6–10 rest. The strategy differs from Part 3: here the objects are theorems, constructions, and derivations — stated with proofs sketched at the level appropriate to a foundations monograph. The recurring theme is *what kind of probability is quantum probability*, and the answers converge on a single diagnosis: quantum mechanics replaces Kolmogorov's classical probability space with a noncommutative, contextual structure whose consequences (Gleason, Bell, Kochen–Specker, no-signaling) are theorems with explicit premises — not metaphysical assertions. Every theorem cited here is Level A as mathematics; its interpretive significance is Level D where it exceeds the formalism.)*

## 4.1 Probability foundations: Kolmogorov, quantum probability, and Gleason's theorem

**Classical probability.** The Kolmogorov axioms (Kolmogorov 1933; **pending Part 15 key** — no [D25-Bnn] exists yet) assign to a measurable space (Ω, Σ) a measure P: Σ → [0,1] with P(Ω) = 1 and countable additivity. Every event of interest is a measurable subset; conditional probability is a derived notion; independence is a property of the σ-algebra structure. Classical probability theory is *ontologically neutral* — it does not say what Ω "is" — which is precisely why it can serve both classical statistical mechanics and subjective Bayesianism. Level A as mathematics; its physical adequacy for quantum systems is the question this section addresses.

**Why quantum probability is not Kolmogorovian.** Three structural differences, each a theorem rather than an interpretation:

1. **Noncommutativity.** Classical random variables commute: AB = BA for all observables. In quantum mechanics, [A,B] ≠ 0 in general, and the order of measurement matters. There is no joint probability distribution P(a,b) for noncommuting observables — this is not an epistemic limitation but a structural fact about the state space.
2. **No joint distribution for incompatible observables.** In a classical probability space, any finite collection of events has a joint distribution. For noncommuting quantum observables, no such joint distribution exists consistent with the Born rule for all measurement orders — a result that follows directly from the Kochen–Specker analysis of §4.3.
3. **Measurement dependence.** The statistics of measuring A then B differ from B then A when [A,B] ≠ 0 — sequential-measurement probabilities are order-sensitive in a way classical conditional probabilities are not.

**Quantum probability as a noncommutative generalization.** The mathematically natural framework is the *noncommutative probability space* (A, ρ): a von Neumann algebra (or finite-dimensional matrix algebra) A with a state ρ — a positive, normalized, linear functional — replacing (Σ, P). "Events" are projections P ∈ A with 0 ≤ P ≤ I; "observables" are self-adjoint elements; the Born rule p(E) = Tr(ρE) is the quantum analogue of the Kolmogorov measure. This is not merely a reformulation: it changes which theorems hold. For example, the quantum law of large numbers and central limit theorem have noncommutative versions (free probability, quantum probability — see D20/D24 cross-refs) with genuinely different combinatorics (Wick vs. classical moments). Level A as mathematics; the physical interpretation of "quantum probability space" is precisely the measurement-problem question.

**Gleason's theorem.** The deepest result connecting Hilbert-space structure to probability is Gleason's theorem (Gleason 1957, *J. Math. Mech.* 6, 885–893; **pending Part 15 key** — no [D25-Bnn] exists yet): *in a Hilbert space of dimension ≥ 3, every countably additive probability measure on the lattice of closed subspaces (equivalently, every noncontextual assignment of probabilities to projection operators) is given by the Born rule* p(P) = Tr(ρP) for a unique density operator ρ. Two qualifications matter. First, the theorem requires dimension ≥ 3; in dimension 2 the conclusion fails (there exist non-Born probability measures — a fact exploited in some contextuality constructions). Second, Gleason's hypotheses are precisely what the Kochen–Specker theorem (§4.3) shows cannot be *jointly* satisfied by a noncontextual hidden-variable model: Gleason says the Born rule is the unique consistent probability assignment on the projection lattice; KS says that assignment cannot be read as a distribution over pre-existing values. The two theorems are complementary halves of one result: quantum probabilities are uniquely determined by the Hilbert-space structure *and* cannot be underwritten by a classical probability space. Level A as theorem (proof sketched in §4.1.1 below); Level C for the claim that Gleason "explains" the Born rule — it characterizes it, it does not derive it from dynamics.

**4.1.1 Proof sketch of Gleason's theorem.** The argument (standard; see also Peres [D25-B52] for a physics-oriented treatment) proceeds in three steps. (i) *Frame functions.* A probability measure μ on projections extends by finite additivity to sums of orthogonal projections; one shows μ is determined by its values on rank-1 projections P = |ψ⟩⟨ψ|, giving a "frame function" f(ψ) = μ(|ψ⟩⟨ψ|) with Σᵢ f(ψᵢ) = 1 for every orthonormal basis {ψᵢ}. (ii) *Continuity and quadratic form.* One proves f is continuous on the unit sphere and then, using the geometry of three-dimensional subspaces (where any two orthonormal triples can be connected through a chain of rotations preserving additivity), that f(ψ) = ⟨ψ|ρ|ψ⟩ for a self-adjoint operator ρ with 0 ≤ ρ ≤ I. The key lemma — that additivity over orthogonal decompositions forces quadratic dependence — is where dimension ≥ 3 enters: in dimension 2, orthogonal decompositions are too sparse to pin down f. (iii) *Normalization.* Tr(ρ) = 1 follows from evaluating on any orthonormal basis. The measure is then μ(P) = Tr(ρP), the Born rule. The full proof occupies ~20 pages in Gleason's original and is reproduced in standard texts; the sketch here conveys the logical structure. Level A.

**Contextuality as failure of global probability assignment.** The deepest consequence of the noncommutative structure is the following definition, due to the ontological-models program (Spekkens 2005; **pending Part 15 key**): a model is *noncontextual* if the outcome statistics of a measurement depend only on the POVM element realized, not on which compatible measurement context it is embedded in. Classical probability spaces are automatically noncontextual — a joint distribution over all random variables exists and marginalizes consistently. Quantum mechanics is contextual in precisely the sense that the Kochen–Specker theorem (§4.3) forbids: for dimension ≥ 3, no noncontextual assignment of definite values to all observables reproduces the quantum statistics. Contextuality is thus not an interpretive preference but a *theorem about the structure of quantum probability* — Level A as mathematics; its ontological significance (does contextuality imply the world is contextual? does it merely reflect our description?) is Level D and is the business of Parts 6 and 10.

**Quantum probability vs. classical probability: the summary.** Quantum probability differs from Kolmogorov probability in three irreducible ways: (i) events form a non-distributive lattice (the projection lattice of a Hilbert space is orthomodular, not Boolean — the distributive law P ∧ (Q ∨ R) = (P ∧ Q) ∨ (P ∧ R) fails); (ii) incompatible observables admit no joint distribution; (iii) probabilities are state-dependent in a way classical probabilities are not — the state ρ is not a distribution over hidden variables but a functional on the algebra itself. These are not metaphysical claims; they are structural facts about the mathematical object the formalism uses. What interpretations dispute is whether these structures reflect an ontology (ψ-ontic readings), an epistemology (ψ-epistemic readings), or an agent's beliefs (QBism) — a question Part 4 makes precise but cannot answer.

## 4.2 Hilbert-space tools: PVMs, POVMs, tensor products, and the no-signaling theorem

**Projection-valued vs. operator-valued measures.** A *projection-valued measure* (PVM) is a map E: Σ → {projections in ℋ} on a measurable space with E(Ω) = I and countable additivity; for discrete spectra it reduces to the spectral decomposition A = Σₐ a Pₐ of a self-adjoint operator. PVMs are the sharp, repeatable measurements of textbook quantum mechanics. A *positive-operator-valued measure* (POVM) relaxes the requirement that E(X) be a projection: each E(X) is merely a positive operator, with E(Ω) = I and countable additivity; outcome probabilities are p(i) = Tr(ρEᵢ) for discrete outcomes or p(X) = Tr(ρE(X)) in general. Every PVM is a POVM; the converse fails — POVMs describe unsharp measurements, weak measurements, and informationally complete tomographically complete sets that PVMs cannot. Level A as definitions (D20 owns the formalism; Part 3 §3.3 states the physical significance). The foundational point: the Born rule is not tied to self-adjoint observables — the association "observable ↔ measurement" is a convention with exceptions, and POVMs show the convention can be relaxed without changing the probability structure. This matters for contextuality: Spekkens' noncontextuality is defined over *preparations and measurements* (POVMs), not over observables, precisely because the observable framework is too narrow to capture all measurements.

**Naimark dilation.** Every POVM {Eᵢ} on ℋ can be realized as a PVM on a larger space: there exists an ancilla space ℋₐ, an isometry V: ℋ → ℋ ⊗ ℋₐ, and a PVM {Fᵢ} on the extended space such that Eᵢ = V† Fᵢ V. Operationally, every generalized measurement is a sharp measurement on a sufficiently large system-plus-ancilla. Naimark's theorem (Naimark 1940; **pending Part 15 key** — no [D25-Bnn] exists yet) is a *representation theorem*, not a physical claim: it shows POVMs are not a different kind of measurement but a restriction of PVMs to a subsystem. The interpretive consequence — that "unsharpness" is always reducible to sharpness-plus-ignorance — is real mathematics but its physical reading depends on whether one accepts the ancilla as part of the measured system, which is precisely the measurement-chain question of §3.3. Level A as theorem; Level C for the interpretive inference.

**Tensor-product structure.** Composite systems are described by the tensor product ℋ = ℋ_A ⊗ ℋ_B, not the direct sum. The tensor product is what makes entanglement possible: a general state |ψ⟩ ∈ ℋ_A ⊗ ℋ_B need not factor as |ψ_A⟩ ⊗ |ψ_B⟩, and the reduced state ρ_A = Tr_B(ρ_AB) can be mixed even when ρ_AB is pure. The tensor product structure is not derived from the formalism — it is an axiom (or, in algebraic approaches, a consequence of the choice of observable algebra). Its physical significance is enormous: it is the mathematical root of entanglement, nonlocality, and most of the interpretive difficulty. Whether the tensor product is *fundamental* or *emergent* is a live question at the interface with quantum gravity (D46 cross-ref; Level C as an open problem).

**The no-signaling theorem.** The Born rule's tensor-product structure implies a theorem with direct interpretive consequences: *no quantum operation on system B can change the statistics of measurements on system A alone.* Formally, for a bipartite state ρ_AB and any completely positive trace-preserving map Φ_B on B, Tr_B[(I_A ⊗ Φ_B)(ρ_AB)] = ρ_A — Bob's local operations cannot alter Alice's reduced state. The proof is a one-line computation using the cyclic property of the trace and the fact that Tr_B[ρ_AB (I_A ⊗ M)] = Tr[ρ_A M] for any operator M on A; the key step is that Bob's operations act as I_A ⊗ (·), which commutes with Alice's observables A ⊗ I_B. Level A as theorem (standard; see Norsen [D25-B57] for a physics-oriented treatment). The theorem is the formal content of "quantum mechanics is nonlocal but not signaling": Bell violations are correlations without communication — the "spooky action" Einstein objected to is real as correlation, absent as signal (M3 in §3.12). What the theorem does *not* say — and what interpretations dispute — is whether the correlations have an ontological explanation (Bohm: yes, manifest nonlocality; Everett: the question is malformed; QBism: nonlocality is an agent-centered update). Level A for the theorem; Level D for the ontological reading.

**Why these tools matter for foundations.** These results are the infrastructure on which every later section rests — and on which interpretations disagree: whether POVMs are fundamental or derivative, whether the tensor product is fundamental or emergent, whether no-signaling describes the world or our description. Part 4 supplies the theorems; Parts 6–10 supply the readings.

## 4.3 Spectral theory for contextuality: the Kochen–Specker coloring problem

**Commuting vs. noncommuting observables.** The spectral theorem for self-adjoint operators on a Hilbert space gives A = Σₐ a Pₐ with orthogonal projections Pₐ. Two observables A, B *commute* ([A,B] = 0) iff they are simultaneously diagonalizable — they share an eigenbasis and admit a joint probability distribution P(a,b) = ⟨ψ|PₐP_b|ψ⟩. Noncommuting observables have no joint distribution; measuring one disturbs the other (the disturbance is quantified by uncertainty relations, §3.5). The distinction commuting/noncommuting is the mathematical root of contextuality: contextuality arises precisely because the value assigned to an observable can depend on which commuting context (which set of mutually compatible observables) it is measured in.

**The Kochen–Specker theorem.** The theorem (Kochen & Specker 1967 [D25-B35]) states: *for a Hilbert space of dimension ≥ 3, there exists no assignment of definite values v(A) ∈ {eigenvalues of A} to all observables such that (i) v is a homomorphism on commuting observables — v(A+B) = v(A) + v(B) and v(AB) = v(A)v(B) when [A,B] = 0 — and (ii) the Born-rule statistics are reproduced for all measurements.* The proof is a finite combinatorial construction: one exhibits a finite set of projection operators (a "KS set") that cannot be colored with two colors (value 0/1 for projections) such that every orthonormal basis contains exactly one "1" — a graph-coloring impossibility. The smallest known KS sets have hundreds of vectors in dimension 3 (the original KS construction used 117; subsequent reductions reached ~33 and below — the current record is in the tens, **pending Part 15 keys** for the specific papers). Level A as theorem.

**Orthogonality graphs.** The modern formulation of KS contextuality uses *orthogonality graphs*: vertices are unit vectors (or rank-1 projections), edges connect orthogonal vectors. A noncontextual hidden-variable model assigns each vertex a definite value (0 or 1 for projective measurements) such that every clique (maximal set of mutually orthogonal vectors, i.e., every orthonormal basis) contains exactly one "1." The KS theorem is the statement that certain orthogonality graphs are not 01-colorable in this sense — they are "KS-uncolorable." The KCBS pentagon (Klyachko–Can–Binicioğlu–Shumovsky 2008, *PRL* 101, 020403; **pending Part 15 key** — no [D25-Bnn] exists yet) is the simplest such graph in dimension 3: five vectors arranged in a pentagon where adjacent vertices are orthogonal, admitting a quantum violation of a classical inequality. The Peres–Mermin square (Peres 1990; Mermin 1990 — Mermin's papers are collected under [D25-B36]) is a state-independent KS proof in dimension 4 using nine observables arranged in a 3×3 grid where rows and columns commute but the full set does not. Level A as mathematics; experimental tests are Level B (see Part 8).

**Contextuality vs. nonlocality vs. noncontextuality.** Bell nonlocality is a special case of contextuality — any Bell-violating theory is contextual — but contextuality is strictly more general: state-dependent single-system violations (KCBS) require no entanglement. Ontological-models framework (§3.10) makes the distinction precise: noncontextuality is a property of the *model*, not the predictions; whether a given interpretation is contextual depends on its commitments (Bohm yes, Everett noncontextual in a precise sense, QBism agent-centered). Level A for the theorems; Level D for the readings.

## 4.4 Bell-inequality derivations: from Kolmogorov probability to causal structure

**The probability-theoretic derivation.** The cleanest derivation of the CHSH inequality (Clauser–Horne–Shimony–Holt 1969 [D25-B24]) starts from Kolmogorov probability plus two locality assumptions. Consider two parties, Alice and Bob, measuring observables A, A′ and B, B′ with outcomes ±1. The locality assumption states that the outcome statistics factorize: P(a,b|x,y,λ) = P(a|x,λ)P(b|y,λ) where λ is a shared hidden variable and x,y are measurement settings. The derivation proceeds by defining the correlation function E(x,y) = Σ_{a,b} ab P(a,b|x,y) and showing, for any local hidden-variable model, that the CHSH combination

S = E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′)

satisfies |S| ≤ 2. The proof is elementary: for each fixed λ, the four expectation values E_λ(a,b) etc. each lie in [−1,1], and a direct computation shows the combination is bounded by 2 for any assignment of ±1 values to the four outcomes — the bound is saturated by deterministic strategies and approached by probabilistic ones. Quantum mechanics violates this bound, achieving |S| ≤ 2√2 (the Tsirelson bound — Tsirelson 1980; **pending Part 15 key** — no [D25-Bnn] exists yet) for the singlet state. Level A as theorem; the singlet calculation is worked in §4.8.

**The algebraic derivation.** An alternative derivation avoids probability entirely: for observables A, A′ on Alice's side and B, B′ on Bob's, with A² = A′² = B² = B′² = I and [A,B] = [A,B′] = [A′,B] = [A′,B′] = 0 (the locality/commutativity assumption), one defines the operator C = AB + AB′ + A′B − A′B′ and shows C² ≤ 4I, hence ||C|| ≤ 2. For the singlet state, quantum mechanics achieves ⟨C⟩ = 2√2, saturating the Tsirelson bound. This derivation makes the locality assumption explicit as *commutativity of spacelike-separated observables* — a cleaner statement than the probability version but equivalent in content. Level A.

**Wigner's version.** Wigner (1970; **pending Part 15 key** — no [D25-Bnn] exists yet) gave a version of the Bell argument using three observables per party and a contradiction with a single experimental outcome — a "proof by contradiction" rather than an inequality. The argument shows that the assumption of local realism leads to a prediction contradicted by quantum mechanics for a specific measurement; it is less general than CHSH (applies to specific states) but conceptually striking because it derives a contradiction from a single run rather than from statistics. Level A as logic; the physical assumptions (locality + realism) are the same as CHSH.

**Leggett-type inequalities.** Leggett (2003 [D25-B37]) derived inequalities for a different class of hidden-variable models: those satisfying *macroscopic realism* (measurement outcomes are definite independent of observation) and *noninvasive measurability* — assumptions motivated by classical intuition about macroscopic systems, not by locality. The Leggett inequality constrains models in which hidden variables determine outcomes via a convex combination of local and nonlocal terms; quantum mechanics violates it for certain entangled states. The significance: Leggett-type inequalities test a *different* assumption set than Bell inequalities — they constrain "crypto-nonlocal" theories that reproduce Bell violations but retain classical realism at the macroscopic level. Experimental tests (e.g., Groblacher et al. *Nature* 2007; **pending Part 15 key** — no [D25-Bnn] exists yet) report violations; interpretation remains contested because the noninvasiveness assumption is itself questionable. Level A for the theorem; Level B for experimental violations; Level C for the claim that Leggett-type tests "rule out" classical realism (the assumptions are stronger than locality).

**Causal-structure inequalities (Brukner).** A more recent development replaces the bipartite-locality assumption with a general causal structure: the assumption is not "locality" but "the observed correlations are compatible with a directed acyclic causal model" — a strictly weaker assumption. Brukner and collaborators (Brukner 2012 *Nature Physics*; **pending Part 15 key** — no [D25-Bnn] exists yet) derived inequalities violated by quantum correlations that satisfy all Bell inequalities — demonstrating that quantum mechanics is incompatible with *any* classical causal explanation, not merely with local ones. This is the strongest form of the Bell argument: it shows the problem is not nonlocality but the failure of classical causality itself. Level A as theorem; the interpretive implications (does this rule out all hidden-variable theories? — no, it rules out *classical causal* hidden-variable theories; superdeterministic and other non-classical-causal models survive) are Level D.

**The common structure.** All Bell-type derivations share a template: assume a classical probability space or causal model, derive an inequality, and exhibit a quantum violation. The differences are *which* classical assumption is made — locality (Bell/CHSH), macroscopic realism + noninvasiveness (Leggett), or classical causal structure (Brukner). The theorems are Level A; which assumption to abandon is Level D, the business of Parts 6 and 10.

## 4.5 Decoherence mathematics: reduced states, the predictability sieve, and Darwinism

**Reduced density matrix and the decoherence factor.** The fundamental object is the reduced density matrix ρ_S = Tr_E(ρ_SE). For a system initially in a superposition |ψ⟩ = (|s₁⟩ + |s₂⟩)/√2 entangled with an environment, the off-diagonal element ρ_S(s₁,s₂) = ½⟨ε₂|ε₁⟩ decays as the environment states |ε₁⟩, |ε₂⟩ become orthogonal — the decoherence factor D(t) = |⟨ε₁(t)|ε₂(t)⟩| → 0. The timescale depends on the system-environment coupling: for collisional decoherence by air molecules, D(t) ≈ exp(−Λt(Δx/λ)²) where Λ is the collision rate, Δx the superposition separation, and λ the environmental de Broglie wavelength. For a dust grain of radius ~1 μm in air at STP (see worked example below), τ_dec ~ 10⁻¹⁹–10⁻²⁵ s — effectively instantaneous on any laboratory timescale. Level A for the formalism; Level C for specific timescale estimates (model-dependent, order-of-magnitude).

**Pointer states and the predictability sieve.** Not all states decohere equally: pointer states are those that remain pure longest under environmental monitoring. Zurek's predictability sieve ([D25-B30, B31]) selects them by minimizing the entropy production rate Ṡ = −Tr(ρ̇ ln ρ) — equivalently, maximizing the "predictability" |α|²+|β|² for a two-level system. For position–position coupling (the generic case for macroscopic objects), pointer states are localized wavepackets; for momentum–position coupling (QED-like), they are momentum eigenstates. The sieve is a *selection principle*, not a derivation: it explains why classical-like states emerge, not why the measurement problem is solved (M5, §3.12). Level A as mathematics; Level C for the claim of uniqueness (the pointer basis is unique only under specific coupling assumptions).

**Master equations.** The reduced dynamics is governed by a master equation for ρ_S. The Born–Markov approximation (weak system-environment coupling, short environmental correlation time) yields the Gorini–Kossakowski–Sudarshan–Lindblad (GKSL) form: dρ/dt = −i[H,ρ] + Σₖ (LₖρLₖ† − ½{Lₖ†Lₖ,ρ}), a completely positive trace-preserving semigroup. The Lindblad operators Lₖ encode the decoherence channels; for collisional decoherence they are spatial localization operators. The Caldeira–Leggett model (spin-boson / Brownian motion) provides the canonical microscopic derivation: a harmonic-oscillator system coupled to a bath of harmonic oscillators yields, in the high-temperature limit, a Fokker–Planck equation for the Wigner function with diffusion coefficient D = 2mγk_BT/ℏ² — the quantum-to-classical transition made quantitative. Level A as mathematics (D20/D42 cross-ref for the formalism); Level C for specific parameter values.

**Quantum Darwinism and redundancy measures.** Decoherence alone gives a mixed reduced state; quantum Darwinism ([D25-B56, B60]) adds that information about the system is redundantly encoded in many environment fragments, making it *objective* — accessible to many observers without disturbing the system. The quantitative measure is the quantum mutual information I(S:F) = S(ρ_S) + S(ρ_F) − S(ρ_{SF}), where S(ρ) = −Tr(ρ ln ρ) is the von Neumann entropy. For a classical-quantum state ρ_SE = Σᵢ pᵢ |sᵢ⟩⟨sᵢ| ⊗ ρ_Eⁱ with orthogonal environment states, I(S:F) ≈ H({pᵢ}) for any fragment carrying a full environment copy — the information is redundant. The redundancy R_δ is the maximum number of disjoint fragments each carrying (1−δ) of the total mutual information; for N independent copies, R ≈ N(1−δ). Level A as formalism; Level C for experimental confirmation (limited photonic tests — Part 8).

**Worked example — decoherence timescale for a dust grain.** Consider a dust grain of radius r = 0.5 μm (mass m ≈ 10⁻¹⁵ kg for density ~10³ kg/m³) in superposition of two positions separated by Δx = 1 μm, in air at T = 300 K, pressure 10⁵ Pa. Using the standard collisional-decoherence estimate (Schlosshauer [D25-B55, B60]; Joos–Zeh 1985 — **pending Part 15 key** — no [D25-Bnn] exists yet):

- Air molecule number density: n = P/(k_BT) = 10⁵/(1.38×10⁻²³×300) ≈ 2.4×10²⁵ m⁻³.
- Mean thermal speed of N₂: v̄ = √(8k_BT/πm_N₂) ≈ √(8×1.38×10⁻²³×300/(π×4.65×10⁻²⁶)) ≈ 4.7×10² m/s.
- Collision rate for the grain: Λ ≈ n·v̄·σ ≈ 2.4×10²⁵ × 4.7×10² × π(10⁻⁶)² ≈ 2.4×10²⁵ × 4.7×10² × 3.1×10⁻¹² ≈ 3.5×10¹⁶ s⁻¹.
- Thermal de Broglie wavelength of N₂: λ = h/√(2πm_N₂k_BT) ≈ 6.6×10⁻³⁴/√(2π×4.65×10⁻²⁶×1.38×10⁻²³×300) ≈ 6.0×10⁻¹¹ m.
- Decoherence rate: Γ ≈ Λ(Δx/λ)² ≈ 3.5×10¹⁶ × (10⁻⁶/6.0×10⁻¹¹)² ≈ 3.5×10¹⁶ × 2.8×10⁸ ≈ 10²⁵ s⁻¹.
- Decoherence time: τ_dec ≈ 1/Γ ≈ 10⁻²⁵ s.

Unit check: n [m⁻³] × v̄ [m/s] × σ [m²] = s⁻¹ ✓; (Δx/λ)² dimensionless ✓; Γ [s⁻¹] → τ [s] ✓. The result is an order-of-magnitude estimate within the collisional-decoherence model; the true value depends on the grain's internal degrees of freedom, surface chemistry, and the precise coupling — Level C as a number, Level A as the formalism. The key physical point: for any macroscopic superposition (Δx ~ μm), decoherence is effectively instantaneous — this is why classicality emerges without any interpretive commitment.

**Worked example — quantum Darwinism mutual information.** Consider a qubit system S in state ρ_S = ½(|0⟩⟨0| + |1⟩⟨1|) (maximally mixed, one bit of missing information) entangled with N = 100 environment qubits via the classical-quantum state ρ_SE = ½(|0⟩⟨0| ⊗ |ε₀⟩⟨ε₀| + |1⟩⟨1| ⊗ |ε₁⟩⟨ε₁|) where |ε₀⟩ = |0⟩^⊗100, |ε₁⟩ = |1⟩^⊗100 are orthogonal environment states. For any fragment F of m environment qubits, ρ_F = ½(|0⟩⟨0|^⊗m + |1⟩⟨1|^⊗m) — maximally mixed, S(ρ_F) = m bits. The joint state ρ_SF = ½(|0⟩⟨0| ⊗ |0⟩⟨0|^⊗m + |1⟩⟨1| ⊗ |1⟩⟨1|^⊗m) is classical-quantum with S(ρ_SF) = m bits (the system is perfectly correlated with the fragment). Thus I(S:F) = S(ρ_S) + S(ρ_F) − S(ρ_SF) = 1 + m − m = 1 bit — *independent of fragment size m*. Every fragment, however small, carries the full one bit about S. The redundancy R_δ = N = 100 disjoint fragments each carrying (1−0) of the information. This is the quantitative signature of objectivity: the information is not just in the environment but *redundantly* in many fragments, accessible to many observers independently. Level A as mathematics; Level C for the claim that this explains classical objectivity (the model assumes perfect orthogonality of environment states, which is the idealization decoherence provides approximately).

## 4.6 Collapse-model mathematics: GRW, CSL, and the stochastic Schrödinger equation

**The GRW jump process.** The Ghirardi–Rimini–Weber model ([D25-B33]) modifies quantum mechanics by adding spontaneous localization events. For a system of N particles, each particle experiences stochastic "hits" at rate λ (GRW original: λ ≈ 10⁻¹⁶ s⁻¹ per particle); each hit localizes the particle's wavefunction to a Gaussian of width r_C ≈ 10⁻⁷ m centered at a random position distributed according to |ψ|². Between hits, evolution is unitary. The stochastic Schrödinger equation (SSE) is the continuous-time limit: d|ψ⟩ = [−iH/ℏ + stochastic terms]dt + [localization operators]dW_t, where dW_t is a Wiener process. The key feature: the collapse rate is *amplified by particle number* — a macroscopic object with N ~ 10²³ particles collapses on timescale ~1/(Nλ) ~ 10⁻⁷ s, while a single particle collapses on ~10¹⁶ s (longer than the age of the universe). This is the mechanism by which quantum mechanics is recovered for microscopic systems and classicality is enforced for macroscopic ones — *dynamically*, not interpretively. Level A as mathematics; Level B for experimental bounds (no collapse detected — see Part 8).

**CSL: the mass-proportional continuous model.** The continuous spontaneous localization (CSL) model (Pearle, Ghirardi–Pearle–Rimini; review [D25-B34]) replaces discrete jumps with a continuous stochastic process driven by a classical noise field. The collapse rate is mass-proportional: λ_M = λ₀(M/m₀)² where m₀ is a reference mass (typically the nucleon mass) and λ₀ is the fundamental rate. The noise field couples to mass density, so collapse is faster for more massive systems — a superposition of a dust grain collapses rapidly while an electron superposition persists. The SSE for CSL is d|ψ⟩ = [−iH/ℏ − (λ₀/2)∫dx (M(x) − ⟨M(x)⟩)²]|ψ⟩dt + √λ₀ ∫dx M(x) dW_x(t)|ψ⟩ where M(x) is the mass-density operator and W_x is a Wiener process in space-time. Level A as mathematics; the parameter values (λ₀, r_C) are constrained experimentally to a region orders of magnitude below the original GRW values — the "parameter space" of allowed collapse models is the empirical content of Part 5.

**Collapse vs. decoherence: the mathematical distinction.** Decoherence produces a mixed reduced state by entangling the system with the environment — the global state remains pure, and the "collapse" is apparent (FAPP). Collapse models modify the dynamics itself: the global state genuinely becomes a mixture (or a definite outcome in trajectory formulations), independent of any environment. The mathematical difference is precise: decoherence is derived from unitary system-environment interaction (a theorem about reduced states); collapse models are postulated modifications of the Schrödinger equation (a hypothesis about dynamics). The experimental distinction is that collapse models predict deviations from quantum mechanics — spontaneous heating, diffusion, and loss of coherence even in isolated systems — that decoherence does not. No such deviations have been detected; the bounds on (λ, r_C) are the strongest experimental constraints on modifications of quantum mechanics. Level A for the formal distinction; Level B for the experimental bounds; Level D for any claim that collapse models are "ruled out" (they are constrained, not falsified — a sufficiently weak collapse rate remains viable).

**Worked example — collapse rate amplification.** For GRW with λ = 10⁻¹⁶ s⁻¹ per particle and r_C = 10⁻⁷ m ([D25-B33, B34]), a superposition of a dust grain of mass m = 10⁻¹⁵ kg (≈6×10¹¹ nucleons) has effective collapse rate λ_eff ≈ Nλ ≈ 6×10¹¹ × 10⁻¹⁶ ≈ 6×10⁻⁵ s⁻¹ → τ_collapse ≈ 1.7×10⁴ s ≈ 5 hours. For a superposition of a single electron, τ ≈ 10¹⁶ s ≈ 3×10⁸ years — effectively stable. Unit check: λ [s⁻¹] × N [dimensionless] = s⁻¹; τ = 1/λ_eff [s] ✓. The amplification factor N ~ 10¹¹–10²³ is what makes collapse models viable: they leave microscopic physics untouched while enforcing classicality for macroscopic objects. This is the quantitative content of the "quantum-to-classical transition" in collapse models — and the reason experimental bounds come from *intermediate* mass scales (large molecules, optomechanical oscillators) where collapse effects are marginally detectable. Level A for the scaling; Level B for the parameter values (GRW original values are now largely excluded; current bounds are in Part 5).

## 4.7 Interpretations formalizations: the mathematical content of each framework

**Everett: branching and decoherence-defined worlds.** The Everett interpretation ([D25-B27]) takes the Schrödinger equation as universally valid and derives apparent collapse from decoherence. The mathematical formalization: the universal state |Ψ⟩ = Σᵢ cᵢ |sᵢ⟩|Eᵢ⟩ evolves unitarily; decoherence makes the environment states |Eᵢ⟩ approximately orthogonal, defining "branches" — components of the wavefunction that evolve independently for all practical purposes. The branching is not a discrete event but a continuous process of increasing orthogonality; the "worlds" are the decohered components. The probability problem — why should an observer expect |cᵢ|² rather than some other measure? — is the central technical challenge; modern approaches (Deutsch–Wallace decision-theoretic; Vaidman; **pending Part 15 keys**) derive the Born rule from symmetry and decision theory, but the derivation is contested. Level A for the formalism (decoherence is a theorem); Level D for the ontological claim that branches are "real worlds."

**Pilot-wave: the guidance equation.** Bohmian mechanics ([D25-B25, B58, B59]) supplements the wavefunction with definite particle positions guided by a velocity field. For a single particle, the guidance equation is v = (ℏ/m) Im(∇ψ/ψ) — the phase gradient of the wavefunction determines the velocity. For N particles, the velocity of particle i is v_i = (ℏ/mᵢ) Im(∇ᵢψ/ψ) where ψ is a function on 3N-dimensional configuration space — the wavefunction lives in configuration space, not 3-space, which is the theory's most radical ontological commitment. The quantum potential Q = −(ℏ²/2m)(∇²ψ/ψ) provides an alternative formulation: particles move under classical forces plus Q. The theory reproduces all quantum predictions (Born rule emerges from equilibrium distribution |ψ|²) while maintaining definite trajectories — at the cost of manifest nonlocality (the guidance equation for particle i depends instantaneously on the positions of all other particles) and the configuration-space ontology. Level A for the formalism; Level B for experimental indistinguishability (no experiment distinguishes Bohm from standard QM); Level C for the ontological claims.

**Relational QM: perspectival states.** Rovelli's relational quantum mechanics ([D25-B39]) holds that quantum states are relative to an observer: the state of system S relative to observer O is |ψ⟩_O, and different observers can assign different states to the same system without contradiction. The formalism is standard QM applied perspectivally — there is no absolute state, only relational ones. The measurement problem dissolves: there is no "collapse," only the updating of an observer's information about a relational state. The Wigner's-friend scenario is resolved by noting that Wigner and his friend assign different states to the same system, both correct relative to their perspectives. Level A for the formalism (it is standard QM with a relational interpretation); Level C for the claim that this "solves" the measurement problem (it dissolves it by denying the absolute state — whether that is a solution or an evasion is interpretive).

**QBism: agent-centered update.** QBism ([D25-B38]) holds that quantum states are an agent's degrees of belief, not descriptions of reality. The formalism is a normative framework: the Born rule is a constraint on rational belief updating, not a law of nature. Measurement is an agent's experience; "collapse" is belief revision. The quantum state |ψ⟩ is not "the state of the system" but "the agent's state of knowledge about the system." Level A for the formalism (it reproduces standard QM); Level D for the ontological claims (QBism denies that there is a "quantum state of the world" at all — a philosophical commitment, not a physical one).

**Consistent histories: the decoherence functional.** Griffiths' consistent histories ([D25-B32]) replaces the state vector with a history — a sequence of projection operators at different times — and assigns probabilities via the decoherence functional D(α,β) = Tr(C_α ρ C_β†) where C_α = P_{α_n}(t_n)...P_{α_1}(t_1) is the history operator. Histories α, β are consistent if D(α,β) ≈ 0 for α ≠ β — they do not interfere. The probabilities p(α) = D(α,α) satisfy Kolmogorov axioms *within* a consistent set, but different consistent sets can assign different probabilities — the "single-framework rule" forbids combining them. Level A for the formalism; Level C for the claim of completeness (the choice of consistent set is not derived — it is an interpretive input).

## 4.8 Finite-dimensional case studies: CHSH, KCBS, and GHZ

**CHSH for two qubits.** The singlet state |Ψ⁻⟩ = (|01⟩ − |10⟩)/√2 maximally violates the CHSH inequality. For measurement directions a, a′ on Alice's side and b, b′ on Bob's, the quantum correlation is E_QM(a,b) = ⟨Ψ⁻|σ·a ⊗ σ·b|Ψ⁻⟩ = −a·b. Choosing a = x̂, a′ = ŷ, b = (x̂+ŷ)/√2, b′ = (x̂−ŷ)/√2 gives E(a,b) = E(a′,b′) = −1/√2 and E(a,b′) = E(a′,b) = +1/√2, so S = −1/√2 − 1/√2 − 1/√2 − 1/√2 = −2√2 ≈ −2.83 — violating the classical bound |S| ≤ 2 and saturating the Tsirelson bound 2√2. The violation is maximal: no quantum state achieves |S| > 2√2 (Tsirelson's theorem; **pending Part 15 key** — no [D25-Bnn] exists yet). Level A as calculation; experimental confirmation is Level B (loophole-free tests: [D25-B42, B43, B44]).

**KCBS for a qutrit.** The Klyachko–Can–Binicioğlu–Shumovsky inequality (2008; **pending Part 15 key** — no [D25-Bnn] exists yet) uses five observables A_i = 1 − 2|v_i⟩⟨v_i| on a qutrit (dimension 3) where consecutive vectors are orthogonal (⟨v_i|v_{i+1}⟩ = 0, cyclic). The classical bound is Σᵢ ⟨A_i A_{i+1}⟩ ≥ −3; quantum mechanics achieves 5 − 4√5 ≈ −3.94 for a specific state. The violation demonstrates state-dependent contextuality in a single system — no entanglement required. Level A as mathematics; experimental tests (e.g., Lapkiewicz et al. *Nature* 2011; **pending Part 15 key**) are Level B.

**GHZ: the algebraic proof.** The Greenberger–Horne–Zeilinger state |GHZ⟩ = (|000⟩ + |111⟩)/√2 provides a state-independent proof of quantum nonlocality without inequalities (Greenberger–Horne–Zeilinger 1989; Mermin 1990 — collected under [D25-B36]). The argument: consider four measurement settings X⊗X⊗X, X⊗Y⊗Y, Y⊗X⊗Y, Y⊗Y⊗X where X,Y are Pauli operators. Quantum mechanics predicts the product of outcomes for the first setting is +1 and for each of the other three is −1. Any local hidden-variable theory assigning definite ±1 values to X and Y for each particle must satisfy X₁X₂X₃ · (X₁Y₂Y₃) · (Y₁X₂Y₃) · (Y₁Y₂X₃) = +1 (each X_i² = Y_i² = 1), but the quantum predictions multiply to −1 — a contradiction. The GHZ proof is stronger than Bell's: it derives a contradiction from a single set of measurement outcomes, not from statistics. Level A as logic; experimental tests (e.g., Pan et al. *PRL* 2000; **pending Part 15 key** — no [D25-Bnn] exists yet) are Level B.

## 4.9 Infinite-dimensional issues: continuous spectra and domain problems

**Position and momentum.** Unlike finite-dimensional systems, position and momentum have continuous spectra and their eigenstates are not normalizable — they live in a rigged Hilbert space (or are handled via projection-valued measures on Borel sets). The spectral theorem for unbounded self-adjoint operators requires care: domains matter, and the commutator [x,p] = iℏ is only defined on a dense domain of smooth functions — the "canonical commutation relations" are rigorous only in the Weyl form e^{isx}e^{itp} = e^{istℏ}e^{itp}e^{isx}. Level A as mathematics; the physical significance (does the continuous spectrum reflect a real continuum or an approximation?) is Level D.

**Domain problems for collapse models.** Collapse models face a technical challenge absent in finite dimensions: localization operators must be defined for continuous fields, and the stochastic Schrödinger equation requires rigorous construction of the noise field in infinite dimensions — a problem still under development. The mass-proportional CSL rate requires a "mass density operator" for relativistic fields, which is nontrivial since the energy-momentum tensor is not positive-definite. Level C as an open mathematical problem; current experiments are unaffected at prediction level.

**Decoherence in infinite dimensions.** The predictability sieve and master-equation formalism extend to continuous systems with technical complications: the Caldeira–Leggett model's high-temperature approximation fails for low-temperature baths, and the position-decoherence rate depends on the environmental ultraviolet cutoff. Level C technical issues, not conceptual problems — the formalism is well-defined but the approximations are model-dependent.

## 4.10 Limits and approximations: when decoherence ≈ collapse, and macroscopicity measures

**Decoherence as effective collapse.** For all practical purposes (FAPP — "for all practical purposes"), decoherence produces the same statistics as collapse: the reduced density matrix becomes diagonal in the pointer basis, and interference terms are exponentially suppressed. The mathematical criterion: if the decoherence factor D(t) = |⟨ε₁|ε₂⟩| < ε for all accessible times and ε is below experimental resolution, the superposition is indistinguishable from a mixture. The question "is this a solution to the measurement problem?" is not mathematical — it depends on whether one accepts FAPP as ontology (M5, §3.12). Level A for the formal criterion; Level D for the interpretive claim.

**Pointer-basis uniqueness.** The pointer basis is unique only under specific conditions: (i) the system-environment coupling must be of a form that selects a preferred observable (e.g., position-position coupling selects position); (ii) the environment must be large enough that different pointer states produce orthogonal environment states; (iii) the coupling must be stable under perturbations. When these conditions fail, the pointer basis is ambiguous — a problem for interpretations that rely on decoherence to define classicality. Level A for the conditions; Level C for the claim that they are generically satisfied (they are satisfied for macroscopic objects but may fail for carefully engineered mesoscopic systems).

**Macroscopicity measures.** Proposed measures include (i) the Leggett–Garg parameter K₃ (violation of macrorealism); (ii) superposition "size" in mass, displacement, and coherence time (Nimmrichter–Hornberger measure — **pending Part 15 key** — no [D25-Bnn] exists yet); (iii) the decoherence rate itself. They are not equivalent — a system can be macroscopic by one measure and microscopic by another — and their significance is interpretation-dependent. Level C as a set of proposals; no consensus measure exists.

---

## FIGURE 4 — Decoherence, Darwinism, and collapse: three routes to classicality

**Figure 4.** Schematic comparison of three mechanisms that produce apparent classicality from quantum superpositions. (a) *Decoherence*: system S entangles with environment E; the reduced state ρ_S = Tr_E(ρ_SE) becomes diagonal in the pointer basis; the global state remains pure (unitary evolution). (b) *Quantum Darwinism*: information about S is redundantly encoded in many environment fragments F_i, making it objectively accessible; mutual information I(S:F_i) ≈ H(S) for each fragment. (c) *Collapse models*: the Schrödinger equation is modified by stochastic localization terms; the global state genuinely becomes a mixture (or definite outcome in trajectory formulations), independent of any environment. The figure shows that (a) and (b) are derived from unitary dynamics (theorems), while (c) is a postulated modification (hypothesis) — the experimental distinction is that (c) predicts deviations from quantum mechanics that (a) and (b) do not.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        25 — Foundations of Quantum Theory
CURRENT DOCUMENT ID:   PHYS-D25
CURRENT PART:          4 (COMPLETE through §4.10)
CURRENT CHAPTER:       Parts 1–4
COMPLETED SECTIONS:    Part 4 §§4.1–4.10 (probability foundations Kolmogorov vs
                       quantum/Gleason theorem proof sketch/contextuality as
                       noncontextuality failure; Hilbert-space tools PVM/POVM/
                       Naimark/tensor product/no-signaling derivation; spectral
                       theory KS coloring/orthogonality graphs KCBS pentagon/
                       Peres–Mermin square; Bell-inequality derivations
                       probability/CHSH algebraic/Wigner/Leggett-type/Brukner
                       causal; decoherence mathematics reduced ρ/predictability
                       sieve/master equations GKSL/Caldeira–Leggett/quantum
                       Darwinism I(S:F)/redundancy R_δ; collapse-model math
                       GRW jump/CSL mass-proportional SSE/parameter bounds;
                       interpretations formalizations Everett branching/pilot-
                       wave guidance/RQM perspectival/QBism agent-centered/
                       consistent histories decoherence functional; finite-
                       dimensional case studies CHSH singlet/KCBS qutrit/GHZ
                       algebraic proof; infinite-dimensional issues continuous
                       spectra/domain problems; limits/approximations FAPP/
                       pointer-basis uniqueness/macroscopicity measures)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 5–15 (see TOC_AND_ALLOCATION.md installment plan)
APPROXIMATE WORD COUNT: see wc -w output; cumulative in 00_metadata.json
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md keys cited inline; TOC_AND_ALLOCATION
                       §Part 4; Inst-03 continuity record scope
EQUATIONS DOCUMENTED:  CHSH S = E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′) ≤ 2
                       classical, 2√2 Tsirelson; singlet E_QM = −a·b;
                       quantum probability p(E) = Tr(ρE); decoherence factor
                       D(t) = |⟨ε₁|ε₂⟩| ≈ exp(−Λt(Δx/λ)²); GKSL master
                       equation; quantum mutual information I(S:F) = S(ρ_S) +
                       S(ρ_F) − S(ρ_{SF}); GRW λ ≈ 10⁻¹⁶ s⁻¹, r_C ≈ 10⁻⁷ m;
                       CSL λ_M = λ₀(M/m₀)²; pilot-wave guidance v = (ℏ/m)Im(∇ψ/ψ);
                       quantum potential Q = −(ℏ²/2m)(∇²ψ/ψ); consistent
                       histories D(α,β) = Tr(C_α ρ C_β†)
IMPORTANT CONCEPTS ESTABLISHED: Kolmogorov vs quantum probability (noncommutative
                       probability space); Gleason theorem (dimension ≥ 3, frame
                       functions, Born rule uniqueness); contextuality as
                       failure of noncontextuality; PVM vs POVM; Naimark
                       dilation; tensor-product structure; no-signaling theorem
                       derivation; KS coloring/orthogonality graphs; KCBS
                       pentagon; Peres–Mermin square; Bell-inequality
                       derivation variants (probability/CHSH algebraic/Wigner/
                       Leggett-type/Brukner causal); decoherence factor/
                       predictability sieve/GKSL master equation/Caldeira–
                       Leggett; quantum Darwinism mutual information/redundancy
                       R_δ; GRW jump process/CSL mass-proportional rate/SSE;
                       collapse vs decoherence distinction; Everett branching/
                       pilot-wave guidance/RQM perspectival/QBism agent-centered/
                       consistent histories decoherence functional; CHSH singlet
                       S = −2√2; KCBS 5−4√5 ≈ −3.94; GHZ algebraic proof;
                       continuous spectra/domain problems; FAPP/pointer-basis
                       uniqueness/macroscopicity measures
WORKED EXAMPLE:        (i) Decoherence timescale for 0.5 μm dust grain in air at
                       300 K: n = 2.4×10²⁵ m⁻³, v̄ ≈ 470 m/s, σ ≈ 3.1×10⁻¹² m²,
                       Λ ≈ 3.5×10¹⁶ s⁻¹, λ_N₂ ≈ 6.0×10⁻¹¹ m, (Δx/λ)² ≈ 2.8×10⁸,
                       Γ ≈ 10²⁵ s⁻¹, τ_dec ≈ 10⁻²⁵ s — Level C order-of-magnitude;
                       unit check m⁻³·m/s·m² = s⁻¹ ✓. (ii) Quantum Darwinism:
                       qubit + 100 environment qubits, I(S:F) = 1 bit independent
                       of fragment size m, R_δ = 100 — Level A mathematics;
                       (iii) GRW collapse amplification: N ≈ 6×10¹¹ nucleons →
                       λ_eff ≈ 6×10⁻⁵ s⁻¹, τ ≈ 5 h for dust grain; electron
                       τ ≈ 3×10⁸ yr — Level A scaling, Level B parameters
FIGURE:               Figure 4 — decoherence vs quantum Darwinism vs collapse
                       models: three routes to classicality (unitary-derived
                       vs postulated modification)
CROSS-REFERENCES CREATED: D20 (Hilbert-space formalism/GKSL master equations),
                       D24 (quantum information/entanglement), D42 (open quantum
                       systems), D46 (quantum gravity/interface), D05 (ontology/
                       epistemology), D03 (probability foundations)
BIBLIOGRAPHY GAPS FLAGGED (pending Part 15 keys): Gleason 1957 J. Math. Mech.;
                       Naimark 1940; Tsirelson 1980; Wigner 1970 Bell version;
                       Klyachko–Can–Binicioğlu–Shumovsky 2008 PRL 101, 020403;
                       Peres 1990 / Mermin 1990 GHZ (Mermin collected under B36);
                       Brukner 2012 causal inequalities; Groblacher 2007 Leggett
                       test; Pan 2000 GHZ experiment; Lapkiewicz 2011 KCBS test;
                       Nimmrichter–Hornberger macroscopicity measure; Joos–Zeh
                       1985 collisional decoherence; Spekkens 2005 (carried
                       from Inst-03); Deutsch–Wallace decision-theoretic Born
                       rule; Vaidman probability; Caldeira–Leggett original;
                       Lindblad 1976 / GKSL 1976
UNRESOLVED RESEARCH QUESTIONS: pointer-basis uniqueness conditions; collapse-
                       model parameter space (λ, r_C bounds); Born-rule
                       derivation status (Gleason vs Deutsch–Wallace); quantum
                       Darwinism experimental confirmation; macroscopicity
                       measure consensus; infinite-dimensional collapse-model
                       construction
KNOWN ERRORS REQUIRING REVIEW: none
NOTE:                 All post-1985 experimental claims tagged Level B/C without
                       [D25-Bnn] keys as before; Part 15 must add primary-source
                       entries before audit (S2 compliance)
EXACT NEXT GENERATION TASK: Write PHYS-D25-Inst-05.md — Part 5 Fundamental
                       Laws, Principles & Equations (~6,750 words per TOC): Born
                       rule & variants (frequentist vs Bayesian/QBism); uncertainty
                       catalog (Kennard–Robertson/entropic/Ozawa/Maassen–Uffink);
                       Bell-type inequalities as classical-model constraints
                       (CHSH/Clauser–Horne/Leggett/Leggett–Garg K₃/causal); KS/
                       contextuality inequalities (KCBS β bounds/state-independent
                       Peres–Mermin/exclusivity graphs); master equations
                       (Lindblad/GKS/Caldeira–Leggett/GRW-CSL stochastic);
                       collapse-model parameter bounds as empirical equations;
                       no-signaling/no-cloning/information-disturbance tradeoffs;
                       correspondence principle & Ehrenfest theorem; equation
                       catalog table (symbol/unit/domain/interpretation-status)
```

---

*Installment 4 ends at §4.10, completing Part 4. Installment 5 begins Part 5 (Fundamental Laws, Principles & Equations).*
