---
title: "PHYSICS DOMAIN 25 — FOUNDATIONS OF QUANTUM THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D25-foundations-quantum/installments/PHYS-D25-Inst-03.md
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
actual_word_count: "7,017 (this installment; verified via wc -w 2026-11-24;"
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
ACTUAL WORD COUNT:      7,017 (this installment; verified via wc -w 2026-11-24;
                        includes markdown/LaTeX tokens)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 10 (see continuity record)
ACADEMIC LEVEL:         Postgraduate / research-level monograph
PREREQUISITE KNOWLEDGE: Installments 1–2 (Parts 1–2 complete); Hilbert-space QM
                        formalism (PHYS-D20); density operators; probability theory
PRIOR INSTALLMENT:      PHYS-D25-Inst-02.md
NEXT INSTALLMENT:       PHYS-D25-Inst-04.md (Part 4 Mathematical Foundations
                        §§4.1–4.10: probability foundations, Hilbert-space tools,
                        spectral theory, Bell-inequality derivations, decoherence
                        mathematics, collapse-model mathematics, interpretations
                        formalizations, finite-dimensional case studies, limits)
```

**Installment:** 03 · **Parts covered:** Part 3 (Fundamental Concepts and Terminology, §§3.1–3.12 complete) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2; source-class tags per S2.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(This part defines the conceptual vocabulary of quantum foundations. The strategy follows the Master Directive: every concept receives its formal definition, its physical meaning, its conditions of applicability, its mathematical representation, examples, common misunderstandings, and connections to related concepts. Where a "concept" is itself a theorem (Bell-locality, ψ-onticity), the theorem is stated precisely but its proof is deferred to Parts 4–5.)*

## 3.1 Ontology versus epistemology: the master taxonomy

Every interpretive dispute in quantum foundations can be organized along a single axis: **what is the quantum state — or more generally, what is the formalism — a statement about?**

- **Ontology** concerns what exists: what the world is made of, what properties systems possess, whether those properties obtain independently of observers or measurements.
- **Epistemology** concerns what we can know: what information states encode, what probability statements license, what rational agents should believe.

The classification of interpretations by this axis is itself contested at the margins, and the taxonomy below should be read as a map, not as a theorem. Level C as a classification scheme; the underlying commitments are Level D–E where they go beyond experiment.

**Realist** interpretations hold that the formalism (or some completion of it) describes how the world *is*, independently of observers: hidden variables (Bohmian mechanics [D25-B25, B58, B59]), collapse models ([D25-B33, B34]), many-worlds ([D25-B27, B28]), consistent histories ([D25-B32]). Within realism, further subdivisions concern *what* exists: particles with definite positions (Bohm), a universal wavefunction branching into worlds (Everett), a stochastic state-vector collapse (GRW/CSL), or decohered history sets (Griffiths/Gell-Mann–Hartle).

**Instrumentalist** or **operational** interpretations hold that the formalism describes the *relations between preparations and measurement outcomes* — what can be observed and predicted — and decline to posit an ontology beyond that. The minimal reading is that |ψ⟩ and measurement operators are bookkeeping devices for probabilities; Copenhagen in its strictest Bohrian reading has often been characterized this way, though historians caution that "Copenhagen" is a historiographic construct with multiple incompatible strands [D25-B50, B64, B70]. The statistical/ensemble interpretation (Ballentine [D25-B53, B54]) is a realist-lite variant: the state describes an ensemble of systems, not a single system — an ontic commitment about ensembles that refuses to answer the single-system question.

**Epistemic/Psi-epistemic** programs hold that the quantum state represents *knowledge, information, or belief* about an underlying reality, not the reality itself. QBism ([D25-B38, B64]) pushes this to its personalist limit: quantum states are an individual agent's degrees of belief, updated by the Born rule as a normative constraint. Relational QM ([D25-B39, B64]) holds that states are relational — a system's state is relative to another system — which is ontic about relations but refuses absolute states. ψ-epistemic hidden-variable programs (Spekkens' ontological models framework — Spekkens 2005, *Phys. Rev. A* 71, 052102; **pending Part 15 key**, no [D25-Bnn] exists yet) ask whether a classical-like model could underlie the quantum statistics; the PBR theorem ([D25-B41]) constrains this severely.

**Personalist/agent-centered** readings (QBism proper, and some versions of relational QM) locate the state in the agent rather than in any intersubjective reality; they are therefore neither realist nor instrumentalist in the classical senses — they relocate the subject of the state entirely.

A subtle but important distinction: **ψ-ontic vs ψ-epistemic** (defined precisely in §3.10) is a question about the *state*, not about the whole interpretation. A ψ-ontic model can be realist (wavefunction is a physical field) or can coexist with a classical ontology (the state corresponds one-to-one to hidden variables). A ψ-epistemic model asserts that distinct quantum states can correspond to the same underlying reality — the state is "about" our ignorance. The PBR theorem shows that, under its assumptions, ψ-epistemic models with certain natural properties are impossible ([D25-B41], Level B as a theorem under stated assumptions; see Part 10 for the assumptions analysis).

A methodological warning belongs here, because the taxonomy is routinely misused in both directions. First, it is a mistake to treat the categories as exhaustive or exclusive: relational QM is simultaneously epistemic-flavored (states are relative) and ontic (relations are real); QBism is agent-centered yet normative about an external world. Second, it is a mistake to treat the axis as empirically decidable: no experiment performed to date distinguishes a ψ-ontic from a ψ-epistemic reading, because both reproduce the Born rule by construction. The taxonomy's value is *diagnostic* — it organizes what each interpretation is committed to — not *adjudicative*. Adjudication, where it is possible at all, comes from no-go theorems with explicit premises (Bell, KS, PBR, Leggett-type), not from the labels themselves. This is why Parts 6 and 10 score interpretations on explicit criteria rather than on taxonomy membership.

## 3.2 The wavefunction and the state vector

**Wavefunction** (or **state vector**) |ψ⟩: a unit vector in a Hilbert space ℋ encoding the complete specification of a quantum system's state *within the formalism*. Its status is precisely the contested object of this treatise. Level A as a mathematical object; Level D–E as an ontological claim depending on interpretation.

Formal properties (all Level A, D20 cross-ref):
- Normalization: ⟨ψ|ψ⟩ = 1 (probability interpretation requires it).
- Global phase irrelevance: |ψ⟩ and e^{iφ}|ψ⟩ give identical statistics — the first hint that the state may encode *relations*, not absolute quantities.
- Linear superposition: if |ψ₁⟩ and |ψ₂⟩ are possible states, aα|ψ₁⟩ + β|ψ₂⟩ is a possible state with |α|² + |β|² = 1 (for orthogonal components). Superposition is the formal root of interference, entanglement, and most of the interpretive difficulty.
- Time evolution: iℏ ∂|ψ⟩/∂t = Ĥ|ψ⟩ — deterministic and unitary *between* measurements (or, in interpretations without measurement, always).
- Measurement: the Born rule assigns probabilities p(a) = |⟨a|ψ⟩|² for projective outcomes.

**Pure vs mixed states.** A pure state is one specified by a single state vector — equivalently, a density operator ρ = |ψ⟩⟨ψ| with Tr(ρ²) = 1. A **mixed state** is a statistical ensemble {pᵢ, |ψᵢ⟩} represented by ρ = Σᵢ pᵢ|ψᵢ⟩⟨ψᵢ| with Tr(ρ²) < 1. The density operator formalism (von Neumann 1932 [D25-B15]) is required for: (i) subsystems of entangled systems, (ii) thermal or otherwise statistically prepared ensembles, (iii) open systems undergoing decoherence. The physical difference between "a system in a superposition" and "a system drawn from an ensemble" is invisible in ρ alone for many purposes — which is precisely why the improper-vs-proper mixture distinction (§3.8) matters.

**Epistemic vs ontic readings of the state vector** — the deepest fork in the interpretive road:

- *ψ-ontic*: the quantum state corresponds to (or *is*) a physical reality; two systems in different states are physically different. The wavefunction-as-field reading, Bohmian particle-plus-wave ontology, and Everett's universal state are all ψ-ontic.
- *ψ-epistemic*: the quantum state represents knowledge or information about an underlying reality; two different states may correspond to the same underlying physical situation described differently. QBism, statistical/ensemble readings, and hidden-variable models in which the state is a probability distribution over ontic states are ψ-epistemic.

The PBR theorem ([D25-B41]) argues, under assumptions of preparation independence and a natural "overlap" condition, that ψ-epistemic models of a certain class cannot reproduce quantum statistics — a Level B result (theorem with explicit premises) whose significance is that it converts a philosophical preference into a constrained research program. Counter-programs (e.g., models relaxing preparation independence) remain active; see Part 10.

**State vector vs density operator vs state**: terminology traps abound. "State" sometimes means the state vector (pure), sometimes the density operator (general), sometimes the preparation procedure. This treatise uses *state vector* for |ψ⟩, *density operator* for ρ, and *state* generically; the distinctions are tabulated in §3.11.

**Connection to Part 4.** The mathematical content deferred here includes: Gleason's theorem (which states that, in dimension ≥ 3, the Born rule is the *unique* probability measure consistent with the Hilbert-space structure — a Level A theorem with interpretive consequences for why probabilities arise at all); the no-signaling theorem (why the Born rule's tensor-product structure forbids superluminal communication); and the spectral theory of observables that underlies contextuality. These are the mathematical facts on which the interpretive disputes rest; Part 4 supplies them.

## 3.3 Measurement: projection, Lüders rule, POVMs

**Measurement** in foundations is not the same as measurement in laboratory practice. Three nested concepts must be separated (Level A as definitions; the physics is contested):

1. **Measurement as physical process.** Any interaction between system and apparatus that correlates an apparatus pointer with a system property. This is physics — Hamiltonian dynamics, decoherence — and is studied experimentally and theoretically (Part 8, D41). No interpretive commitment is required.
2. **Measurement as projection (von Neumann).** The postulate that an ideal measurement of observable A with spectral decomposition A = Σₐ a Pₐ transforms ρ → Σₐ Pₐ ρ Pₐ (Lüders rule for nondegenerate spectra; von Neumann's projection postulate for degenerate cases — the subtle difference matters, Part 4). This is a *rule*, not a derivation, in orthodox presentations.
3. **Measurement as primitive.** In some interpretations (strict Copenhagen in its strongest reading), "measurement" is an irreducible category — the point at which quantum rules yield classical facts. Other interpretations (Everett, Bohm, collapse models) attempt to *derive* apparent collapse from more fundamental dynamics; QBism relocates measurement to an agent's experience. The disagreement over whether (2) is fundamental or emergent is the measurement problem (Part 6.12).

**POVMs (positive-operator-valued measures).** The most general measurement in quantum theory is described by a set of positive operators {Eᵢ} with Σᵢ Eᵢ = I, yielding outcome probabilities p(i) = Tr(ρEᵢ) without necessarily disturbing the system projectively. POVMs include projective measurements as a special case, plus unsharp measurements, weak measurements, and informationally complete tomographically complete sets. D20 owns the formalism; here we note that POVMs demonstrate the Born rule is not tied to self-adjoint observables — the association "observable ↔ measurement" is itself a convention with exceptions (e.g., POVM elements need not be Hermitian projections, though they are positive operators; POVMs can be realized by Naimark dilation as projective measurements on a larger space — Part 4.2).

A subtlety worth flagging: the term "observable" in the projection postulate refers to a self-adjoint operator with spectral decomposition A = Σₐ a Pₐ. For degenerate spectra, von Neumann's original projection rule and Lüders' refinement differ — von Neumann projected onto the *eigenspace* (preserving coherence within degenerate subspaces), Lüders projected onto the *ray* (destroying it). The difference is physically real for degenerate observables and matters for sequential measurements; the Lüders rule is now standard for "ideal" measurements. Neither rule is derived from unitary dynamics — both are postulates whose status is exactly what interpretations dispute.

**The measurement chain.** von Neumann's analysis ([D25-B15], §III–IV) modeled measurement as a chain: microscopic system → apparatus pointer → observer's consciousness, each stage entangling the next. The chain makes the problem vivid: unitary evolution alone produces an entangled superposition of all outcomes, never a definite one. Where the chain "terminates" — at the apparatus, at decoherence, at the observer — is precisely what interpretations disagree about.

## 3.4 Complementarity and the wave–particle duality

**Complementarity** (Bohr): the principle that certain descriptions of a system are mutually exclusive yet jointly necessary for a complete account. Canonical pairs: wave vs particle, position vs momentum, which-path vs interference. Bohr's formulation was deliberately *not* a mechanical uncertainty relation but a statement about the conditions of unambiguous description — "there is no quantum world. There is only an abstract quantum physical description" ([D25-B50], Bohr's later essays). Level B as a heuristic principle historically central to Copenhagen; Level C as a precise physical claim (modern work translates complementarity into entropic uncertainty relations and information-disturbance tradeoffs — Part 5).

**Wave–particle duality** is the phenomenon complementarity was invented to describe: quantum entities exhibit interference (wave-like) in propagation and discrete detection events (particle-like) in measurement. The resolution is not that entities are "sometimes waves, sometimes particles" in a classical sense — that reading is a misconception (§3.12) — but that the formalism assigns amplitudes that interfere while detection probabilities are discrete. de Broglie's λ = h/p ([D25-B05]) and the Davisson–Germer / G.P. Thomson electron-diffraction experiments (1927, discussed Part 2) established matter-wave duality as Level A experimental fact; which interpretation explains *why* duality holds is Level D.

**Bohr's concept of "phenomenon."** In his later essays ([D25-B50, B64]) Bohr argued that quantum mechanics describes *phenomena* — the entirety of an experimental arrangement plus the registered result — not objects possessing observer-independent properties. This is the deepest anti-realist strand in the Copenhagen family and the source of much interpretive dispute. Historians (Howard [D25-B70], Beller [D25-B69]) caution that "Copenhagen" bundles incompatible views; Bohr's own position was subtler than textbook summaries.

**Connection.** Complementarity is sometimes conflated with the uncertainty principle; they are distinct — uncertainty relations (§3.5) are quantitative theorems about state preparation, while complementarity is Bohr's qualitative claim about mutually exclusive descriptions. The two are related through entropic uncertainty relations (Part 5.2) but are not identical.

**Historical caution.** "Complementarity" is among the most quoted and least precisely defined terms in physics. Bohr never gave it a single formal statement; his usage shifted across essays from 1927 to 1958 ([D25-B04, B50]). Historians (Howard [D25-B70], Beller [D25-B69]) document that the term was contested even among Bohr's collaborators — Heisenberg preferred "uncertainty," Pauli preferred "complementarity," and Einstein rejected both as evasions. Treating complementarity as a *principle* (a constraint on description) rather than a *theorem* (a derivable result) is the historically accurate reading; treating it as a theorem is a later systematization (Level C).

## 3.5 Uncertainty: preparation, disturbance, and entropic formulations

The word **uncertainty** covers at least four distinct physical statements, a primary source of confusion (§3.11, §3.12).

**(i) Preparation uncertainty (Kennard–Robertson).** For any state ρ and observables A, B:

ΔA·ΔB ≥ ½ |⟨[A,B]⟩|

where ΔA² = ⟨A²⟩ − ⟨A⟩² and [A,B] = AB − BA. For position and momentum, [x,p] = iℏ gives Δx·Δp ≥ ℏ/2. This is a theorem about the *state* — it constrains what spreads a single prepared state can have. Level A (Kennard 1927 [D25-B12]; Robertson 1929 [D25-B13]). It is **not** a statement about measurement disturbance.

**(ii) Heisenberg's measurement-disturbance relation.** Heisenberg's 1927 γ-ray-microscope argument ([D25-B11]) suggested that measuring position disturbs momentum by ~ℏ/Δx, giving Δx·Δp ≈ ℏ as a *dynamical* constraint on sequential measurements. The rigorous modern version is the **Ozawa uncertainty relation** (2003; **pending Part 15 key** — no [D25-Bnn]) relating measurement error and disturbance; it differs from the naive Heisenberg form and has been tested experimentally (e.g., Erhart et al. *Nat. Phys.* 2011; Rozema et al. *PRL* 2012 — **pending keys**). Level A as a tested inequality; the historical attribution "Heisenberg uncertainty = disturbance" is a Level C historiographic simplification.

**(iii) Entropic uncertainty relations.** Maassen–Uffink (1988; **pending key**) and subsequent work replace variances with Shannon entropies: H(A) + H(B) ≥ log₂(1/c), where c = max|⟨a|b⟩|² over eigenbases. For position–momentum the entropic form is tighter and basis-independent of state. Level A as mathematics; the physical interpretation (what "uncertainty" means information-theoretically) is Level C–D.

**(iv) Heisenberg's original "anschaulicher Inhalt" claim.** The 1927 paper mixed preparation and disturbance language; historians (Beller [D25-B69]; Jammer [D25-B66]) document that Heisenberg himself distinguished and blurred the two. The modern consensus: preparation uncertainty is a theorem; disturbance relations require extra assumptions (measurement models, unbiasedness) and are weaker/different.

**(v) State-independent vs state-dependent bounds.** Robertson's bound is state-dependent through ⟨[A,B]⟩; for canonical pairs [x,p] = iℏ the commutator is a constant and the bound is state-independent, but for general observables the right-hand side varies with the state — a subtlety that matters for tight uncertainty relations. The *optimal* uncertainty relation for given observables is found by minimizing ΔA·ΔB over states; for x and p the Gaussian saturates it, but for other pairs the optimal states are nontrivial (solved via the Schrödinger–Robertson inequality including the anticommutator term, Part 4.5). This is why "the uncertainty principle" is really a family of relations, not a single formula.

**Worked example 3.1 — preparation uncertainty for a Gaussian wavepacket (Level A).**

Take a one-dimensional Gaussian minimum-uncertainty state:

ψ(x) = (1/(2πσₓ²))^{1/4} exp(−x²/(4σₓ²)) · exp(ip₀x/ℏ)

with position variance ⟨x²⟩−⟨x⟩² = σₓ² and momentum variance σ_p² = ℏ²/(4σₓ²) (the minimum allowed by [x,p] = iℏ). For σₓ = 1.0×10⁻¹⁰ m (atomic scale):

σ_p = ℏ/(2σₓ) = (1.054571817×10⁻³⁴ J·s)/(2×10⁻¹⁰ m) = 5.27×10⁻²⁵ kg·m·s⁻¹.

Check: Δx·Δp = 10⁻¹⁰ m × 5.27×10⁻²⁵ kg·m·s⁻¹ = 5.27×10⁻³⁵ J·s = ℏ/2 = 5.27×10⁻³⁵ J·s. ✓ Units: m·kg·m·s⁻¹ = kg·m²·s⁻¹ = J·s. ✓ The state saturates the bound exactly. For σₓ = 10⁻⁹ m, σ_p drops to 5.27×10⁻²⁶ kg·m·s⁻¹ — the reciprocal scaling is the mathematical content of "the smaller the position spread, the larger the momentum spread." Constants from CODATA 2022 exact values [D25-B65].

**Connection to interpretations.** Each interpretation must accommodate uncertainty relations but reads them differently. Statistical/ensemble readings treat ΔA as a property of the ensemble spread; ψ-ontic readings treat it as a property of the individual state's wavefunction; QBism treats it as a constraint on an agent's probability assignments. The *theorem* is interpretation-neutral; its *meaning* is not. This is why uncertainty relations appear in Part 5 as equations with a status column, not as settled physics.

## 3.6 Entanglement, separability, and steering

**Entanglement**: a composite quantum state that cannot be written as a product (or convex mixture of products) of subsystem states. Formally, ρ_AB is **separable** if ρ_AB = Σᵢ pᵢ ρ_Aⁱ ⊗ ρ_Bⁱ; otherwise it is **entangled**. For pure states |ψ⟩_AB, entanglement is equivalent to non-factorizability: |ψ⟩ ≠ |a⟩⊗|b⟩. Level A as a definition; Level A as a ubiquitous experimental phenomenon (Bell tests, Part 8).

**Bell states** — the four maximally entangled two-qubit states, e.g., the singlet |Ψ⁻⟩ = (|↑↓⟩ − |↓↑⟩)/√2 — are the canonical entangled states. The singlet's statistics violate the CHSH inequality up to the Tsirelson bound 2√2 (worked in Inst-02 §2.13). Level A for the mathematics; Level A for the experimental violation.

**Quantum steering** (Schrödinger 1935 [D25-B16, context]; modern revival Wiseman–Jones–Doherty 2007 — **pending key**): the ability of one party's local measurement choice to *steer* the other's conditional state into different ensembles. Steering is logically intermediate between entanglement and Bell nonlocality: it requires entanglement but not necessarily Bell violation. Experiments (e.g., steering with spacelike separation; Uola et al. review *Rev. Mod. Phys.* 2019 — **pending key**) confirm steering as Level A phenomenology. Its place in the nonlocality hierarchy (§3.7) is a live research topic.

**Why entanglement matters foundationally.** Entanglement is the resource behind Bell nonlocality, teleportation, and most quantum-information advantages (D24), but for D25 its significance is *evidential*: Bell-test violations of local realism rely on entangled states; the question of whether entanglement is "real" nonlocality or merely a correlation is exactly the EPR/Bell debate of Part 2. Entanglement also drives decoherence: an entangled system's reduced state becomes mixed when the environment is traced out (§3.8).

**Entanglement measures and the separability boundary.** For two qubits, the *concurrence* C and *entanglement of formation* quantify entanglement; for pure states these reduce to the Schmidt decomposition — any bipartite pure state |ψ⟩ = Σᵢ λᵢ |aᵢ⟩|bᵢ⟩ has entanglement determined by the Schmidt coefficients {λᵢ}. The boundary between separable and entangled is sharp for pure states (non-factorizability) but subtle for mixed states: *bound entangled* states are entangled yet cannot be distilled into pure entanglement by local operations — a Level A mathematical fact with Level D physical significance (bound entanglement's role in quantum information is active research, D24). The *positive partial transpose* (PPT) criterion gives a necessary and sufficient separability test for 2×2 and 2×3 systems; for higher dimensions PPT is necessary but not sufficient — the separability problem is NP-hard in general. These mathematical facts constrain what "entanglement" can mean physically; the interpretive question (is entanglement a real relation or a bookkeeping device?) remains Level D.

## 3.7 Nonlocality, signaling, and contextuality

These three terms are routinely conflated; separating them is essential.

**Bell-locality** (or *local causality* in Bell's later formulation): a theory is Bell-local if (i) outcomes at each wing depend only on local settings and hidden variables, and (ii) the hidden-variable distribution is independent of the settings. Bell's theorem (1964 [D25-B23]; CHSH form [D25-B24]) proves no Bell-local theory reproduces all quantum predictions — Level A theorem; the *interpretation* of what is falsified (locality? realism? both? the conjunction?) is the interpretive dispute of Parts 6–7. Experiments (Freedman–Clauser through the 2015 loophole-free tests [D25-B45–B49]) establish Level A violation under stated assumptions.

**Signal locality vs ontic nonlocality.** A crucial distinction: quantum mechanics is *non-signaling* — no measurement at A can transmit information to spacelike-separated B faster than light (a theorem derivable from the no-signaling constraint of the Born rule; Level A). Yet Bell-nonlocal correlations are *ontically* nonlocal in the sense that no local hidden-variable model reproduces them. The reconciliation: nonlocality without signaling — correlations without communication. Bohmian mechanics makes this explicit (the guidance equation is manifestly nonlocal yet respects no-signaling for the quantum equilibrium distribution [D25-B25, B58, B59]); collapse models have a more delicate story (GRW/CSL collapse is instantaneous in some formulations — a known tension reviewed in [D25-B34]).

**Contextuality** (Kochen–Specker 1967 [D25-B35]): the value of an observable cannot be a pre-existing property independent of which compatible observables are co-measured. Contextuality is a *single-system* phenomenon — no entanglement required — and is therefore logically distinct from Bell nonlocality, though related (any Bell violation in dimensions ≥ 3 implies contextuality; not conversely). The KCBS inequality (Cabello et al. 2008 — **pending Part 15 key**) gives the simplest quantitative test; experiments (Lapkiewicz et al. *Nature* 2011; Klyachko-type tests — **pending keys**) confirm contextuality at Level A phenomenology / Level B–C as foundational claim.

**Hierarchy**: entanglement ⊋ steering ⊋ Bell-nonlocality ⊋ (in d ≥ 3) contextuality possibilities; contextuality is neither necessary nor sufficient for Bell violation. This hierarchy (Wiseman et al. 2007 steering; Uola et al. 2019 review — **pending keys**) is now standard; the boundary with D24 (entanglement-as-resource) is that D25 studies these as evidence about physical structure, D24 as computational resources.

**The no-signaling theorem.** Quantum mechanics respects *no-signaling*: for any bipartite state and any local measurement at A, the reduced state at B is unchanged regardless of A's setting — Tr_A[(Eᵢ⊗I)ρ] summed over i gives ρ_B independent of the POVM {Eᵢ}. This is a theorem (Level A; derivation in Part 4.2) and it is what makes quantum nonlocality *correlation without communication*. The theorem's assumptions — tensor-product structure, Born rule, no superselection — are exactly what interpretations must preserve; collapse models that violate it (GRW's instantaneous collapse in the preferred frame) face a known tension reviewed in [D25-B34].

## 3.8 Decoherence, einselection, pointer states, and quantum Darwinism

**Decoherence**: the suppression of interference between macroscopically distinct states through interaction with an environment. Mechanism: the system entangles with environmental degrees of freedom; tracing out the environment leaves the system in an *improper mixture* that is approximately diagonal in a preferred basis. Zeh 1970 [D25-B29]; Zurek's einselection program [D25-B30, B31]; reviews [D25-B55, B56, B60]. Level A as a physical process (universally observed); Level C as a *solution* to the measurement problem (the total state remains a pure entangled superposition — the "and" is never literally eliminated, only inaccessible).

**Einselection and pointer states.** Environmental interaction does not merely suppress interference; it *selects* which states remain stable — the **pointer basis**. States commuting with the system–environment interaction Hamiltonian are robust; superpositions of them decohere rapidly. For position-like interactions (scattering), position is the pointer basis — explaining why classical objects have definite positions. Zurek's **predictability sieve** formalizes the selection criterion. Level B as a well-supported mechanism; uniqueness conditions are Level C (Part 4.10).

**Quantum Darwinism** (Zurek, ~2003 onward; review [D25-B56]): environments do not merely decohere the system; they *redundantly encode* information about pointer states. Many independent environmental fragments each carry a nearly complete record of the system's pointer observable, making the pointer basis *objective* — accessible to many observers without disturbing it. The redundancy R (number of fragments carrying the information) grows with system size. Level B as theory; experimental confirmations in photonic and cavity-QED settings are Level B–C (primary papers **pending Part 15 keys**; see Inst-02 continuity record).

**The core dispute.** Decoherence explains the *appearance* of collapse — the reduced density matrix becomes effectively diagonal — but the global state remains pure and entangled. Whether this *solves* the measurement problem depends on whether an improper mixture (reduced state of an entangled whole) is ontologically a mixture at all. Everettians say yes (the mixture is the branching structure); Copenhagen says no (a definite outcome still requires projection); collapse models say the appearance is because collapse is real. The FAPP ("for all practical purposes") debate — Bell's phrase [D25-B51] — is whether FAPP suffices. This is Level D as a resolution; Level A as the underlying physics.

**Quantitative estimates.** Decoherence timescales are computable: for a dust grain of radius ~10⁻⁵ m in air at room temperature, position-space coherence is destroyed in ~10⁻³¹ s; for a large molecule (C₇₀) in matter-wave interferometry, τ_dec ~ 10⁻⁶–10⁻³ s depending on vacuum pressure; for a SQUID flux qubit, engineered decoherence times ~10⁻⁷–10⁻⁶ s have been measured (experiments in Part 8). These numbers make the classical–quantum boundary quantitative: "macroscopic" is not a principle but a regime where τ_dec ≪ any accessible timescale. The estimates rely on standard quantum-optics input-output theory (D15/D20 cross-ref); their precision is Level B, their interpretive sufficiency Level C–D.

## 3.9 Collapse models: GRW, CSL, and mass-proportional collapse

**Objective collapse models** modify quantum dynamics so that macroscopic superpositions spontaneously localize, deriving definite outcomes without observers or environments. The GRW model (Ghirardi–Rimini–Weber 1986 [D25-B33]): each particle undergoes spontaneous localization "hits" at rate λ ≈ 10⁻¹⁶ s⁻¹ with localization width r_C ≈ 10⁻⁷ m; for N-particle systems the effective collapse rate is Nλ, so microscopic systems are unaffected while macroscopic superpositions collapse in ~10⁻⁷ s. Level B as a viable alternative dynamics; Level D as the correct description of nature (no confirmed deviation from unitary QM).

**CSL (continuous spontaneous localization)** replaces discrete jumps with a continuous stochastic noise field; **mass-proportional** variants scale the collapse rate with mass rather than particle number, making collapse a genuinely macroscopic phenomenon. Parameter space (λ, r_C) is constrained by matter-wave interferometry (large-molecule experiments — Zeilinger group, **pending keys**), optomechanical tests, and precision measurements; current bounds restrict but do not exclude the proposed parameter region ([D25-B34] review). Level A for the bounds; Level D for the models as physics.

**Foundational significance.** Collapse models are the only interpretive program that makes *falsifiable* predictions distinct from standard QM — spontaneous photon emission, anomalous decoherence, loss of interference at large mass. Their experimental status (no confirmed deviation) is Level A; their viability as interpretations is Level D; their ontological appeal (a single world, definite outcomes, no branching) is a Level D–E philosophical judgment. The models also face known tensions: relativistic extensions are incomplete ([D25-B34]); energy non-conservation is bounded but present; the choice of collapse basis (position vs mass density) is partly conventional.

**Decoherence versus collapse: the operational boundary.** A recurring question is when decoherence becomes "collapse enough." The quantitative criterion involves comparing the decoherence timescale τ_dec to the collapse timescale τ_GRW ≈ 1/(Nλ) for an N-particle system: for microscopic systems τ_GRW is astronomically long and τ_dec is short — decoherence dominates and collapse is irrelevant; for macroscopic superpositions both are short, and the models make different predictions about residual coherence. This crossover is precisely what collapse-model experiments probe (Part 8.9): matter-wave interferometers with increasingly massive objects test whether interference survives beyond the decoherence prediction. The experiments' null results so far constrain λ and r_C but do not exclude the models — a Level A experimental fact whose Level D interpretive consequence (collapse is unnecessary) is contested by collapse-model advocates who note the bounds still permit viable parameters.

## 3.10 Interpretations taxonomy: ontological models and the ψ-question

**Ontological models framework** (Spekkens 2005 — *Phys. Rev. A* 71, 052102; **pending Part 15 key**): a general framework for hidden-variable models in which a system has an *ontic state* λ (the "real" state), preparations correspond to probability distributions μ(λ) over ontic states, and measurements correspond to response functions ξ(k|λ) giving outcome probabilities. Quantum mechanics is recovered when the model reproduces the Born-rule statistics. The framework unifies hidden-variable programs and enables precise no-go theorems.

**ψ-ontic vs ψ-epistemic** within this framework: a model is **ψ-ontic** if distinct quantum states |ψ⟩, |φ⟩ correspond to disjoint distributions over ontic states — the quantum state is written into the ontology; **ψ-epistemic** if the distributions overlap — the state is "about" our ignorance. The PBR theorem ([D25-B41]) shows that, under preparation independence and a natural overlap condition, ψ-epistemic models cannot reproduce quantum statistics — converting the ψ-question from philosophy to constrained theorem (Level B under premises; premises analysis in Part 10.1).

**Hidden variables**: any completion of QM by additional variables determining outcomes. Bell's theorem rules out *local* hidden variables (Level A); Bohmian mechanics is a nonlocal hidden-variable theory consistent with all data ([D25-B25, B58, B59]); superdeterministic models evade Bell's assumptions at the cost of rejecting measurement independence (§2.10; 't Hooft's program — **pending key**; status Level E). The term "hidden variables" is sometimes used loosely for any completion; the ontological-models framework gives it precision.

**The ψ-ontic/ψ-epistemic boundary in practice.** The PBR theorem's assumptions — preparation independence (independent preparations yield product ontic distributions) and the "overlap" condition (quantum states with nonzero overlap correspond to overlapping ontic distributions) — are precisely what ψ-epistemic models need. Relaxing either reopens the space: models with preparation contextuality, or with ontic-state-dependent preparation correlations, can be ψ-epistemic. This is why PBR is a *constraint*, not a *closure* — it eliminated the most natural ψ-epistemic models while leaving engineered exceptions. The research program of finding ψ-epistemic models that survive PBR is active (Leifer–Pusey reviews — **pending keys**); its status is Level D as physics, Level A as mathematical no-go results under stated premises.

**Superdeterminism**: the hypothesis that measurement settings and hidden variables are correlated at a common past, violating the "freedom-of-choice" assumption of Bell tests. Logically possible; constrained by cosmic Bell tests (quasar light — Handsteiner et al. 2017/2018 — **pending keys**) to correlations predating human choices by billions of years; highly speculative (Level E). Conway–Kochen free-will theorem (2006 — **pending key**) adds a related constraint.

**Modal interpretations** (Bacciagaluppi–Crull 1996; Vermaas–Díez 1995 — **pending keys**) occupy a middle ground: they attempt to define definite properties dynamically without hidden variables or branching, using the spectral decomposition of the reduced density matrix. Their status is Level D — mathematically precise but with unresolved technical issues (the "preferred basis" problem returns in a new guise). They are included here for completeness; Part 6.10 treats them in detail.

**Two-state vector formalism and transactional interpretation** (Aharonov et al.; Cramer — **pending keys**) offer minority realist programs based on pre- and post-selection; they reproduce standard statistics but add interpretive structure whose empirical distinctiveness is unestablished (Level E). Their inclusion reminds us that the taxonomy is not closed — new interpretations continue to appear, and the field's pluralism is itself a datum recorded in Part 2.

**Taxonomy figure**: Figure 3 (below) maps the interpretive landscape by ontology/epistemology axis and state commitment.

## 3.11 Terminology distinctions table

The following table consolidates the most consequential confusions. Each row distinguishes terms that are routinely conflated in the literature and in popular accounts.

| Term A | Term B | Distinction |
|--------|--------|-------------|
| Uncertainty (preparation) | Uncertainty (disturbance) | Preparation: theorem about state spreads (Kennard–Robertson [D25-B12, B13]). Disturbance: constraint on sequential measurement error (Ozawa — pending key). Different theorems, different assumptions. |
| Collapse | Decoherence | Collapse: actual state reduction to a definite outcome (postulate or GRW dynamics). Decoherence: suppression of interference via environment; improper mixture, not definite outcome. Decoherence ≠ collapse unless one accepts the FAPP identification. |
| Collapse | Branching (MWI) | Collapse: single outcome realized. Branching: all outcomes realized in decohered branches. Opposite ontologies; same statistics. |
| Locality | Signal locality | Locality (Bell): hidden variables + setting independence. Signal locality: no faster-than-light communication. QM violates the former, respects the latter — no-signaling theorem (Part 4.2). |
| Nonlocality | Contextuality | Nonlocality: correlations between spacelike-separated systems violating Bell inequalities. Contextuality: single-system dependence on measurement context (KS theorem). Distinct; related in d ≥ 3. |
| Realism | Hidden variables | Realism: properties exist independently of measurement. Hidden variables: a specific *mechanism* for realism. One can be realist without hidden variables (wavefunction-as-field, MWI); hidden variables are one realist program. |
| Definite values | Hidden variables | Definite values: observables have pre-existing values. Hidden variables: variables determining outcomes. KS theorem rules out *noncontextual* definite values; contextual definite values (Bohm) remain possible. |
| Pure state | Mixed state | Pure: ρ = |ψ⟩⟨ψ|, Tr(ρ²) = 1. Mixed: ensemble, Tr(ρ²) < 1. Same density operator can represent either — the improper/proper mixture distinction (§3.8) is the crux. |
| Wavefunction | Density operator | Wavefunction: pure-state vector. Density operator: general state including mixtures and reduced states. Wavefunction insufficient for entangled subsystems and open systems. |
| Measurement (process) | Measurement (postulate) | Process: physical interaction (Hamiltonian dynamics). Postulate: projection rule. Interpretations disagree whether the postulate is fundamental or emergent. |
| Complementarity | Uncertainty | Complementarity: Bohr's qualitative mutual-exclusivity principle. Uncertainty: quantitative theorems about spreads/disturbance. Related via entropic URs; not identical. |
| Ontic state | Quantum state | Ontic state λ: the "real" state in an ontological model. Quantum state |ψ⟩: the formal object. ψ-ontic models identify them; ψ-epistemic do not. |
| Entanglement | Nonlocality | Entanglement: non-factorizable composite state. Nonlocality: violation of Bell inequalities. Entanglement is necessary but not sufficient for Bell violation (e.g., Werner states, bound entanglement — D24 cross-ref). |

## 3.12 Common misconceptions catalog

The following catalog addresses misconceptions that recur in the literature and in popular accounts. Each entry states the misconception, the correct statement, and the evidence level.

**M1 — "The wavefunction collapses when observed."** Collapse (if it occurs) is a physical process tied to measurement interactions, not to *consciousness*. No experiment shows observer-dependence; Wigner's-friend scenarios probe the boundary but do not establish consciousness-induced collapse. Level A for "no demonstrated consciousness effect"; the ontology of collapse remains Level D.

**M2 — "Quantum mechanics means nothing is definite until measured."** Overstatement. Many properties are definite independent of measurement: energy eigenstates have definite energy; conserved quantities are definite; classical limit gives definite trajectories. The correct claim is narrower: superpositions of eigenstates do not have definite eigenvalues prior to measurement *in the operational sense* — but whether they have *ontic* definite values is interpretation-dependent (KS theorem rules out noncontextual ones; contextual ones like Bohm's survive). Level A for the operational statement; Level D for the ontological extension.

**M3 — "Entanglement allows faster-than-light communication."** False. The no-signaling theorem proves quantum correlations cannot transmit information superluminally (Level A). Bell violations are correlations without communication — the "spooky action" Einstein objected to is real as correlation, absent as signal.

**M4 — "The uncertainty principle limits measurement precision."** Misleading. It limits *preparation* — how sharply conjugate properties can be simultaneously specified in a state. Measurement precision is limited by apparatus noise, not by ℏ (in principle arbitrary precision is possible for a single observable). Disturbance relations are a separate, weaker statement (Ozawa — pending key).

**M5 — "Decoherence solves the measurement problem."** Decoherence explains the *appearance* of classicality — diagonal reduced density matrices, einselection — but the global state remains a pure entangled superposition. Whether this *is* a solution depends on accepting FAPP as ontology — the core interpretive dispute (§3.8, Part 6.12). Level A for the physics; Level D for the claim of solution.

**M6 — "Many-worlds is the only interpretation consistent with decoherence."** Decoherence is interpretation-neutral: it derives diagonal reduced states that all interpretations must accommodate. Everettians read them as branches; Bohmians as effective mixtures guiding particles; collapse models as precursor to collapse. Level A for decoherence's neutrality.

**M7 — "Bell's theorem proves quantum mechanics is nonlocal."** Bell's theorem proves no *local hidden-variable* theory reproduces quantum statistics. Whether "quantum mechanics itself" is nonlocal depends on interpretation: Bohm says yes (manifest nonlocality); Everett says the question is malformed (no single outcome); QBism says nonlocality is an agent-centered update, not a physical influence. Level A for the theorem; Level D for the ontological reading.

**M8 — "The wavefunction is a real physical field in space."** Only in ψ-ontic interpretations (and even there, for entangled states it lives in configuration space, not 3-space — a known oddity). In ψ-epistemic readings it is a state of knowledge; in QBism, a degree of belief. Level D–E for any ontological claim; Level A that the 3-space field picture fails for entangled systems.

**M9 — "Quantum effects vanish for macroscopic objects."** Approximately true via decoherence (interference timescales become astronomically short) but not absolutely — macroscopic superpositions have been prepared (SQUIDs, BECs, optomechanical oscillators; Part 8). The boundary is quantitative, not principled. Level A for the quantitative suppression; Level C for "effectively classical."

**M10 — "All interpretations make the same predictions, so the choice is purely philosophical."** Mostly true empirically — all mainstream interpretations reproduce identical statistics — but not entirely: collapse models make testable deviations (none confirmed); superdeterminism is constrained by cosmic Bell tests; some interpretations differ on relativistic extensions or quantum-gravity interfaces. Level A for empirical equivalence of mainstream readings; Level B for collapse-model testability; Level D for any claimed empirical distinction.

**M11 — "The Born rule is a postulate that could be anything."** Not quite. Gleason's theorem (dimension ≥ 3) shows the Born rule is the *unique* probability measure consistent with the Hilbert-space structure and noncontextuality (Part 4.1); Deutsch–Wallace-style decision-theoretic derivations offer an alternative route whose status is contested. The Born rule is thus less arbitrary than textbook presentations suggest — though "derivable" does not mean "interpreted." Level A for Gleason; Level C–D for derivation programs.

---

## FIGURE 3 — Interpretive landscape taxonomy

**Figure 3.** Schematic classification of quantum interpretations along two axes: (horizontal) state commitment — ψ-ontic ↔ ψ-epistemic ↔ agent-centered; (vertical) dynamics — unitary-only ↔ unitary + collapse ↔ modified dynamics. Nodes: Copenhagen cluster (ψ-ontic-adjacent, unitary + projection); statistical/ensemble (ψ-epistemic about ensembles); Bohmian (ψ-ontic, unitary + guidance); Everett/MWI (ψ-ontic, unitary only, branching); consistent histories (ψ-ontic histories, unitary); GRW/CSL (ψ-ontic, modified dynamics); QBism (agent-centered, normative Born rule); relational QM (relational ontology). The figure is a map of commitments, not a ranking; empirical content is identical across the top row.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        25 — Foundations of Quantum Theory
CURRENT DOCUMENT ID:   PHYS-D25
CURRENT PART:          3 (COMPLETE through §3.12)
CURRENT CHAPTER:       Parts 1–3
COMPLETED SECTIONS:    Part 3 §§3.1–3.12 (ontology/epistemology taxonomy;
                       wavefunction/state vector pure vs mixed epistemic/ontic;
                       measurement projection/Lüders/POVM/chain; complementarity &
                       Bohr phenomenon; uncertainty 4-fold distinction + worked
                       example; entanglement/separability/Bell states/steering;
                       nonlocality vs signal locality vs contextuality hierarchy;
                       decoherence/einselection/pointer states/Darwinism/FAPP;
                       GRW/CSL collapse models & parameter bounds; ontological
                       models framework ψ-ontic/ψ-epistemic PBR; superdeterminism;
                       terminology distinctions table 12 rows; misconceptions
                       catalog M1–M10)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 4–15 (see TOC_AND_ALLOCATION.md installment plan)
APPROXIMATE WORD COUNT: see wc -w output; cumulative in 00_metadata.json
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md keys cited inline; TOC_AND_ALLOCATION
                       §Part 3; Inst-02 continuity record scope
EQUATIONS DOCUMENTED:  Kennard–Robertson ΔAΔB ≥ ½|⟨[A,B]⟩|; Gaussian minimum-
                       uncertainty packet ψ(x) with σ_p = ℏ/(2σ_x) worked example
                       (σ_x = 10⁻¹⁰ m → σ_p = 5.27×10⁻²⁵ kg·m·s⁻¹; ΔxΔp = ℏ/2 =
                       5.27×10⁻³⁵ J·s; unit check J·s ✓); separability definition
                       ρ = Σ p_i ρ_A^i ⊗ ρ_B^i; Born rule p(i) = Tr(ρE_i) for POVM
IMPORTANT CONCEPTS ESTABLISHED: ontology/epistemology 4-way taxonomy (realist/
                       instrumentalist/epistemic/personalist); ψ-ontic vs ψ-
                       epistemic; improper vs proper mixture; von Neumann chain;
                       Lüders vs projection; POVM/Naimark; Bohr phenomenon;
                       4-fold uncertainty distinction (preparation/dissipation/
                       entropic/Heisenberg-original); steering hierarchy;
                       signal locality vs ontic nonlocality; einselection/
                       predictability sieve; quantum Darwinism redundancy;
                       FAPP debate; GRW λ≈10⁻¹⁶ s⁻¹, r_C≈10⁻⁷ m; CSL mass-
                       proportional; ontological models μ(λ), ξ(k|λ);
                       superdeterminism; terminology table; misconceptions M1–M10
WORKED EXAMPLE:        Gaussian minimum-uncertainty wavepacket — σ_x = 10⁻¹⁰ m,
                       σ_p = ℏ/(2σ_x) = 5.27×10⁻²⁵ kg·m·s⁻¹, ΔxΔp = 5.27×10⁻³⁵ J·s
                       = ℏ/2 exactly; reciprocal scaling check; CODATA 2022
                       constants [D25-B65]; units verified kg·m²·s⁻¹ = J·s
FIGURE:               Figure 3 — interpretive landscape taxonomy (ψ-ontic ↔
                       ψ-epistemic ↔ agent-centered × unitary-only ↔ collapse ↔
                       modified dynamics); 8 interpretation nodes mapped
CROSS-REFERENCES CREATED: D20 (formalism/density operators/POVMs), D24
                       (entanglement-as-resource, steering, bound entanglement),
                       D05 (realism/instrumentalism/personalism), D41 (generic
                       measurement), D46 (relativistic extensions preview),
                       D03 (probability foundations preview)
BIBLIOGRAPHY GAPS FLAGGED (pending Part 15 keys): Spekkens 2005 ontological
                       models (*PR A* 71, 052102); Ozawa 2003 measurement-
                       disturbance; Maassen–Uffink 1988 entropic UR; Erhart
                       2011 / Rozema 2012 UD tests; Wiseman–Jones–Doherty 2007
                       steering; Uola et al. RMP 2019 steering review; 't Hooft
                       superdeterminism; Conway–Kochen 2006 free-will theorem;
                       Handsteiner 2017/2018 cosmic Bell; Zeilinger-group large-
                       molecule interferometry; photonic/CQED Darwinism tests;
                       SQUID macroscopic superposition experiments — cited
                       descriptively with Level tags, no [D25-Bnn] keys
UNRESOLVED RESEARCH QUESTIONS: none blocking; interpretive underdetermination
                       is the domain's subject, not a blocker
KNOWN ERRORS REQUIRING REVIEW: none
NOTE:                 All post-1985 experimental claims tagged Level B/C without
                       [D25-Bnn] keys as before; Part 15 must add primary-source
                       entries before audit (S2 compliance)
EXACT NEXT GENERATION TASK: Write PHYS-D25-Inst-04.md — Part 4 Mathematical
                       Foundations (§§4.1–4.10, ~7,500 words per TOC): Kolmogorov
                       probability foundations & Gleason theorem; Hilbert-space
                       tools (POVM/Naimark/tensor products/no-signaling derivation);
                       spectral theory & KS coloring/orthogonality graphs; Bell-
                       inequality derivations (probability/CHSH/Wigner/Leggett/
                       causal); decoherence mathematics (reduced ρ, pointer sieve,
                       master equations, Darwinism redundancy measures); collapse-
                       model math (stochastic Schrödinger, CSL rates, noise);
                       interpretations formalizations (Everett branching, pilot-wave
                       guidance, RQM, QBism, consistent histories functional);
                       finite-dimensional case studies (KCBS, CHSH qubits, GHZ);
                       infinite-dimensional issues; limits/approximations
```

---

*Installment 3 ends at §3.12, completing Part 3. Installment 4 begins Part 4 (Mathematical Foundations, §§4.1–4.10).*
