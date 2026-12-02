---
title: "PHYSICS DOMAIN 24 — QUANTUM INFORMATION PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/installments/PHYS-D24-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D24
department: "V — Quantum and Fundamental Physics"
domain_number: 24
domain_title: Quantum Information Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000"
actual_word_count: "7,230 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 6 of 12 (per TOC_AND_ALLOCATION)"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Graduate-level quantum mechanics (PHYS-D20): Hilbert"
---
# PHYSICS DOMAIN 24 — QUANTUM INFORMATION PHYSICS

```
DOCUMENT ID:            PHYS-D24
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          24
DOMAIN TITLE:           Quantum Information Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000
ACTUAL WORD COUNT:      7,230 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 12 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Graduate-level quantum mechanics (PHYS-D20): Hilbert
                        space, density matrices, measurement postulates;
                        linear algebra and probability theory at graduate level;
                        Installments 1–5 of this treatise (Parts 1–5 complete)
PRIMARY SUBJECTS:       theoretical frameworks and models of quantum information:
                        state-space and resource-theory frameworks (density
                        matrix, purification, LOCC resource theory, stabilizer
                        formalism, Clifford hierarchy, magic-state resource);
                        circuit and algorithmic frameworks (gate-set
                        universality, Hamiltonian-based implementation, pulse-level
                        control, oracle algorithms, VQA/hybrid frameworks,
                        digital/analog/digital-analog simulation);
                        error-correction frameworks (stabilizer/CSS/topological/
                        quantum-LDPC codes; transversal/lattice-surgery/
                        magic-state-factory fault-tolerant architectures);
                        communication frameworks (QKD families BB84/B92/E91/MDI/
                        TF/CV/DI; DLCZ/memory-based/all-photonic repeaters;
                        quantum internet layers); metrology frameworks
                        (quantum parameter estimation, squeezing, atomic
                        ensembles and spin squeezing); complexity-theoretic
                        frameworks (BQP, QMA-complete local Hamiltonian, quantum
                        PCP conjecture); Shannon-theoretic frameworks (Holevo
                        bound, channel capacities)
RELATED DOMAINS:        PHYS-D15, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D25, PHYS-D26,
                        PHYS-D27, PHYS-D29, PHYS-D30, PHYS-D34, PHYS-D42, PHYS-D44,
                        PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Density matrices and purifications; CPTP maps;
                        Pauli and Clifford groups; stabilizer tableau;
                        resource-theoretic monotones; oracle models and query
                        complexity; stabilizer/CSS/LDPC code parameters; channel
                        capacity formulas; quantum Fisher information
EXPERIMENTAL REQUIREMENTS: None assumed for Installment 6; device-level
                        phenomena are deferred to Part 7 and experimental
                        foundations to Part 8
PRIMARY SOURCES:        Nielsen & Chuang 2010 [D24-B80]; Watrous 2018 [D24-B81];
                        Wilde 2017 [D24-B82]; Kitaev–Shen–Vyalyi 2002 [D24-B88];
                        Tomamichel 2016 [D24-B89]; Horodecki et al. RMP 2009
                        [D24-B90]; Bravyi–Cross et al. Nature 2024 [D24-B60];
                        Fowler et al. 2012 [D24-B96]; Terhal RMP 2015 [D24-B97];
                        Wehner–Elkouss–Hanson 2018 [D24-B104]; Azuma et al.
                        2015 [D24-B70]; Lucamarini et al. 2018 [D24-B51];
                        Giovannetti–Lloyd–Maccone 2006 [D24-B73]; Pezzè–Smerzi
                        RMP 2018 [D24-B74]; Tóth–Apellaniz 2014 [D24-B75]
SECONDARY SOURCES:      Nielsen & Chuang-adjacent texts [D24-B83]–[D24-B87];
                        QML/hybrid-algorithm reviews [D24-B108]–[D24-B112];
                        complexity references [D24-B116]–[D24-B123];
                        platform reviews [D24-B98]–[D24-B102];
                        foundational algorithm papers [D24-B149]–[D24-B152],
                        [D24-B18]–[D24-B20], [D24-B115]
KNOWN LIMITATIONS:      Installments 7–12 pending; Parts 6–15 incomplete; this
                        installment states frameworks at the level of their
                        defining theorems and standard constructions, with
                        resource estimates quoted at representative scale and
                        flagged where they are estimates rather than proofs;
                        items lacking bibliography keys are flagged in the
                        continuity record; B157/B159 remain reserved for
                        Parts 7–8
NEXT INSTALLMENT:       PHYS-D24-Inst-07.md (Part 7 Physical Phenomena &
                        Mechanisms, §§7.1–7.8: entanglement phenomena,
                        measurement phenomena, noise/decoherence phenomena,
                        gate implementation phenomena, error correction
                        phenomena, communication phenomena, metrology
                        phenomena, simulation phenomena, ~9,000 words)
```

**Installment:** 06 · **Parts covered:** Part 6 complete (§§6.1–6.7: state/resource frameworks; circuit and algorithmic frameworks; error-correction frameworks; communication frameworks; metrology frameworks; complexity-theoretic frameworks; Shannon-theoretic frameworks) · **Evidence classification:** claims carry Level A–E epistemic tags and `[D24-Bnn]` bibliography keys per standards addendum S2.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

Parts 3 and 4 supplied the vocabulary and the mathematics; Part 5 consolidated the laws those objects obey. Part 6 does the third thing a mature discipline requires: it assembles the **frameworks** — the structured ways of organizing the subject matter into models that make predictions, guide experiments, and bound what is possible. A framework here means more than a notation: it is a specification of (i) the objects in the model, (ii) the operations permitted on them, (iii) the cost or resource accounting that makes the model predictive, and (iv) the asymptotic regime in which the model's statements are exact. Quantum information is unusually rich in such frameworks because the field grew from the intersection of physics, information theory, and computer science, each of which contributes its own organizing abstractions — density matrices and resource theories from physics, channels and capacities from information theory, oracles and complexity classes from computer science. This part states each framework at the level of its defining structure, notes its assumptions and asymptotic limits, and flags where the framework is exact (Level A), where it is an approximation or heuristic (Level C), or where it is conjectural (Level D/E).

## 6.1 State and resource frameworks

### 6.1.1 Density-matrix formalism, purification, and the resource-theory template

**The state framework.** The foundational state framework of quantum information is the density-matrix formalism of §4.2: every state of every quantum system — pure, mixed, entangled, or classically correlated — is a positive semidefinite operator ρ on a Hilbert space with Tr ρ = 1, and every physically admissible transformation is a completely positive trace-preserving (CPTP) map (§4.3). What makes this a *framework* rather than merely a formalism is that it is closed under the operations the discipline cares about: tensor products compose systems, partial traces discard them, unitaries evolve them, POVMs measure them, and CPTP maps transform them. No generality is lost — Gleason's theorem and the Stinespring dilation theorem show the framework is complete for finite-dimensional systems (Level A; src: [D24-B80], [D24-B81]).

**Purification as a framework move.** A subtle but load-bearing construction is **purification** (§4.2.3): for every mixed state ρ_A on ℋ_A there exists a pure state |Ψ⟩_{AR} on a (possibly larger) Hilbert space ℋ_A ⊗ ℋ_R such that ρ_A = Tr_R |Ψ⟩⟨Ψ|. The purification is not unique — any two purifications of the same ρ_A are related by a unitary on the reference system R (the Uhlmann theorem, Level A). Operationally, purification converts *ignorance* into *entanglement*: the mixedness of ρ_A is exactly the entanglement of |Ψ⟩_{AR} with an inaccessible reference. This single move underlies the entire resource-theoretic reading of quantum information — entanglement measures on pure states reduce to entropies of purifications (§4.5), channel capacities are defined through purified channel inputs (§5.7, §6.7), and even classical probability enters the framework as a special case where all purifications are product states (Level A; src: [D24-B80], [D24-B82]).

**The resource-theory template.** The most general organizing framework of the discipline is the **resource theory** (RT). An RT is a triple (𝒮, ℱ, ℛ): a set of states 𝒮, a set of free operations ℱ that cannot create the resource, and a set of resource measures (monotones) that quantify it. The paradigm case — the resource theory of entanglement — takes free operations to be LOCC and free states to be separable states; the laws of §5.2 (separability preservation, measure monotonicity, the entropy-of-entanglement asymptotic reversibility for pure states) are precisely the axioms that make the RT well-defined (Level A; src: [D24-B90]). The same template organizes coherence theory (free operations = incoherent operations; free states = diagonal density matrices), the resource theory of magic (§6.1.2), thermodynamic frameworks for quantum states (free operations = thermal operations; free state = Gibbs state), and asymmetry theories where the resource is quantum Fisher information itself (Level A as framework; the individual RTs have their own status tags). The RT viewpoint is not merely classificatory: it converts "can X be done?" into "is X free or costly under ℱ, and at what monotone rate?", which is exactly the question experimentalists and theorists both need answered (Level A as methodology; src: [D24-B90], [D24-B87]).

Within the entanglement RT specifically, the framework distinguishes three operational regimes that must not be conflated: the **single-shot** regime (one copy, exact or ε-error transformations — governed by smooth entropies, Level A; src: [D24-B89]), the **asymptotic i.i.d.** regime (n → ∞ identical copies — governed by entanglement of formation E_F, distillable entanglement E_D, and entanglement cost E_C of §5.2.1), and the **one-shot/finite-regime** corrections that dominate near-term implementations (Level B; src: [D24-B89]). For pure two-qubit states the asymptotic theory collapses to the entropy of entanglement S(ρ_A), which makes the framework exactly solvable — and makes it the cleanest worked example in the discipline.

Three sibling resource theories deserve explicit mention because they recur throughout Parts 7–10. The **resource theory of coherence** takes free states to be diagonal in a fixed basis and free operations to be incoherent operations; its monotones (relative entropy of coherence, coherence of formation) mirror the entanglement measures, and coherence is the resource consumed by quantum algorithms that must maintain phase relationships against decoherence (Level A as framework; src: [D24-B87]). The **resource theory of magic** (§6.1.2) quantifies non-stabilizerness; its free operations are stabilizer protocols, and its asymptotic reversibility for pure magic states parallels the pure-state entanglement result (Level A as theory; src: [D24-B80]). The **resource theory of thermodynamics** (thermal operations with Gibbs free states) connects quantum information to nonequilibrium thermodynamics — Landauer's principle, erasure costs, and the thermodynamic arrow all acquire information-theoretic proofs within it (Level A as framework; applications flagged Level B/C; src: [D24-B87]). The unifying lesson of the RT template is methodological: once a discipline fixes its free operations and free states, the entire structure of "what is possible and at what cost" follows from monotonicity arguments — which is why Parts 9–10 can treat applications uniformly once their resource choices are declared.

**Worked Example 6.1 — Entanglement concentration and dilution rates (real numbers, unit checks).** Consider n = 10⁶ copies of the pure two-qubit state |Ψ⟩ = √(3/4)|00⟩ + √(1/4)|11⟩, whose Schmidt coefficients are λ₁ = 3/4, λ₂ = 1/4 and whose reduced state ρ_A = diag(3/4, 1/4) has von Neumann entropy

S(ρ_A) = −(3/4)log₂(3/4) − (1/4)log₂(1/4) = h₂(1/4) ≈ 0.811278 bits per copy,

where h₂ is the binary entropy. By the entropy-of-entanglement law (§5.2.1, Level A; src: [D24-B24], [D24-B25]), entanglement concentration converts the 10⁶ copies into ≈ 0.811278 × 10⁶ ≈ 8.11 × 10⁵ Bell pairs (ebits) with vanishing error as n → ∞, and dilution shows the reverse cost: creating 10⁶ copies of |Ψ⟩ from Bell pairs costs ≈ 10⁶/0.811278 ≈ 1.233 × 10⁶ ebits. **Unit checks:** S(ρ_A) is dimensionless (bits of entanglement per copy); multiplying by the dimensionless copy count yields ebits; the dilution ratio 1.233 > 1 correctly reflects that partially entangled states are *cheaper to store* but *costlier to prepare* than Bell pairs per unit of stored correlation — the asymptotic irreversibility of mixed-state entanglement disappears for pure states precisely because E_D = E_C = S(ρ_A) (Level A). At finite n = 10⁶ the actual yield deviates from 8.11 × 10⁵ by O(log n / n) corrections and requires collective LOCC measurements; these are Level B refinements of one-shot theory [D24-B89].

### 6.1.2 The stabilizer framework and the resource theory of magic

The **stabilizer formalism** is the second great state framework: an alternative description in which quantum states are specified not by amplitudes but by the group of Pauli operators that leave them invariant (§4.6.1). An n-qubit stabilizer state is the unique +1 eigenstate of an abelian subgroup of the Pauli group with n independent generators; Clifford unitaries permute stabilizer groups, and the Gottesman–Knill theorem states that stabilizer circuits (Clifford gates + Pauli measurements + classical feed-forward) are efficiently simulable classically — the stabilizer tableau of 2n × 2n binary symplectic data suffices for exact simulation (Level A; src: [D24-B80]). Stabilizer states are precisely the "free" states of a second resource theory: **magic**, the non-stabilizerness that is the actual fuel of quantum advantage. The Clifford hierarchy organizes this: the k-th level consists of unitaries U such that U P U† is a (k−1)-level operator for every Pauli P; the first nontrivial non-Clifford level contains T = diag(1, e^{iπ/4}), and any universal gate set must contain elements outside the Clifford group (Level A; src: [D24-B80], [D24-B83]).

The resource-theoretic reading is exact: magic monotones such as the mana and stabilizer extent quantify non-Clifford resources, and **magic-state distillation** — the protocol that converts many noisy |T⟩-type states into fewer high-fidelity ones using only Clifford operations and Pauli measurements — is the physical mechanism that makes fault-tolerant universality affordable (§6.3.2; Level A as protocol, Level B as overhead estimates; src: [D24-B96], [D24-B97]). The stabilizer/magic framework is the cleanest example in quantum information of a theory where the "hard" part of computation has been isolated into a single, quantifiable, distillable resource — a structure with no classical analogue (Level A as structural fact).

**Figure 6.1 — The framework stack of quantum information (schematic).** The figure arranges Part 6 as a dependency hierarchy. At the base sit the state frameworks of §6.1: the density-matrix/purification formalism and the resource-theory template (objects = states and CPTP maps; free operations = LOCC or analogues; monotones = entanglement measures, magic monotones). Built on the state layer are the circuit frameworks of §6.2 (objects = gate sequences on n qubits; cost = gate count, depth, and oracle queries) and, in parallel, the code frameworks of §6.3 (objects = encoded subspaces; cost = physical-to-logical overhead). The communication frameworks of §6.4 and the metrology frameworks of §6.5 each consume both layers — QKD protocols run on encoded or unencoded states depending on the threat model, and metrological protocols trade entanglement (a §6.1 resource) against decoherence. At the top sit the two "meta" frameworks: complexity theory (§6.6), which asks what the circuit layer can decide in principle, and Shannon theory (§6.7), which asks what the state layer can transmit asymptotically. The pedagogical point: every claim in Parts 7–12 inherits its assumptions from one of these framework choices — changing the free operations or the noise model changes the answer, which is why this part fixes the choices explicitly.

## 6.2 Circuit and algorithmic frameworks

### 6.2.1 Gate implementation as a layered framework

The circuit framework of Part 5 (§5.3) treats computation as a sequence of unitaries drawn from a universal gate set — {H, S, CNOT, T} being the canonical choice. Part 6's first task is to make explicit the **implementation stack** that this abstraction hides, because every real quantum computer is a specific physical instantiation of it (Level A as framework; Level B for per-platform details deferred to Parts 7–8 and 10):

- **Layer 0 — Hamiltonian.** The system is described by a time-dependent Hamiltonian H(t) = H₀ + Σⱼ uⱼ(t)Hⱼ, where H₀ is the always-on drift and the controls uⱼ(t) are experimentally available knobs (microwave pulses, laser fields, flux biases, trap voltages). All quantum gates are, at bottom, shaped versions of H(t) (Level A; src: [D24-B98], [D24-B99], [D24-B101]).
- **Layer 1 — Logical gate.** Idealized unitaries (Clifford + T, or a platform-native set such as iSWAP + single-qubit rotations for superconducting circuits, or Mølmer–Sørensen XX(θ) gates for ions) with defined fidelity and duration targets (Level A as abstraction; per-gate fidelities are Level B experimental quantities → Part 8).
- **Layer 2 — Pulse-level control.** The actual waveforms uⱼ(t) engineered by optimal-control methods (GRAPE and descendants, DRAG pulse shaping to suppress leakage) to implement Layer-1 gates despite hardware nonidealities — finite bandwidth, crosstalk, and unwanted transitions. Pulse-level control is where most of the per-platform engineering knowledge lives and where analog and digital paradigms meet: a "digital" quantum computer is one whose Layer-2 pulses are segmented into discrete gate slots, while an "analog" simulator leaves uⱼ(t) continuously shaped to emulate a target Hamiltonian directly (Level B as engineering status; src: [D24-B98], [D24-B101]). Platform specifics illustrate the range: superconducting transmons use shaped microwave pulses through the circuit-QED bus with DRAG to suppress leakage to the second excited state [D24-B46], [D24-B98]; trapped ions use precisely timed laser pulses implementing Mølmer–Sørensen spin-dependent forces [D24-B151], [D24-B152]; neutral atoms use optical tweezers and Rydberg-blockade pulses [D24-B47], [D24-B101]; photonic systems use parametric sources, linear interferometers, and feed-forward to implement KLM-type gates [D24-B48], [D24-B105]. Each platform's Layer-2 is different; the Layer-0/1 abstraction is what lets the algorithmic frameworks of §6.2.2 remain platform-independent.

The framework's cost accounting is threefold: **gate count** (total unitaries), **depth** (longest causal chain, setting the coherence-time budget), and **connectivity** (which qubits can interact — a major constraint on real hardware, e.g., nearest-neighbor coupling on superconducting lattices and Rydberg blockade geometries). These three numbers, plus the physical error rate, are what determine whether an algorithm is executable — which is why the algorithmic frameworks below must always be read together with their resource estimates (Level A as methodology).

### 6.2.2 Quantum algorithms as unitary-oracle frameworks

The second circuit framework is the **oracle model of quantum query complexity**: an algorithm is a sequence of unitaries interleaved with calls to a black-box oracle U_f implementing a function f, and its cost is measured in oracle queries plus elementary gates. Within this framework the discipline's canonical algorithms occupy fixed positions (Level A as complexity statements; src: [D24-B88], [D24-B83]):

- **Deutsch–Jozsa [D24-B149]** distinguishes constant from balanced functions in exactly 1 query, versus up to 2ⁿ classical queries in the worst case — the first proof that quantum parallelism yields an exponential *query* separation, though not a computational one (the problem is trivially solvable classically on average).
- **Bernstein–Vazirani** generalizes this to learning a hidden n-bit string in 1 query.
- **Simon's algorithm [D24-B150]** finds the period of a 2-to-1 function in O(n) queries where classical algorithms need Ω(2^{n/2}); it is the direct ancestor of Shor's factoring algorithm and supplies the first super-polynomial *oracle* separation.
- **Shor's algorithm [D24-B18]** implements Simon's period-finding inside the quantum Fourier transform: order-finding in the multiplicative group mod N reduces to phase estimation on a modular-exponentiation unitary, giving polynomial-time factoring and discrete logarithms — a super-polynomial separation over all known classical algorithms (Level A as algorithm; the classical hardness assumption is Level B, contingent on factoring not falling to polynomial classical algorithms).
- **Grover's search [D24-B19]** achieves O(√N) queries for unstructured search, and the matching Ω(√N) lower bound (Bennett–Bernstein–Brassard–Vazirani) makes it *optimal* among quantum algorithms for this problem — quadratic, not exponential, but unconditional (Level A; src: [D24-B19], [D24-B88]).
- **Quantum amplitude amplification [D24-B115]** is Grover's algorithm abstracted: any algorithm with success probability a can be boosted to ≈1 with O(1/√a) iterations — the framework that underlies amplitude-estimation metrology (§6.5) and many quantum-walk speedups.
- **Quantum Fourier transform and phase estimation** — the QFT [D24-B80] is the n-qubit Fourier transform implemented in O(n²) gates and is the engine of period-finding; quantum phase estimation wraps it around a controlled-U^{2^j} ladder to extract eigenphases to precision 2^{−m} with m ancilla qubits — the subroutine that makes Shor's algorithm and essentially all quantum chemistry/state-preparation protocols work (Level A; src: [D24-B80]).
- **Quantum walks [D24-B113], [D24-B114]** generalize Grover's diffusion to structured graphs; they give provable polynomial speedups for element distinctness, triangle finding, and spatial search, and supply the algorithmic backbone of quantum-walk simulation frameworks. Continuous-time and discrete-time walks on graphs interpolate between classical random walks and quantum interference, and their speedups are problem- and graph-dependent rather than universal (Level A for the algorithmic results; Level B for physical implementations).
- **HHL [D24-B20]** solves n×n linear systems in time polylog(n) *in the condition number and precision*, with the Aaronson caveat [D24-B121] that state preparation and readout can erase the advantage — the canonical example of why oracle-model speedups must always be translated back into physical-resource accounting.

**Worked Example 6.2 — Grover oracle-query budget (unit checks).** For an unstructured database of N = 10⁶ entries with a single marked item, Grover's algorithm requires ≈ (π/4)√N ≈ 0.785 × 10³ ≈ 785 oracle queries to succeed with high probability, versus a classical average of N/2 = 5 × 10⁵ queries (Level A as query counts; src: [D24-B19], [D24-B88]). **Unit checks:** N is dimensionless (count of database entries); √N ≈ 10³ has units of "queries" only in the oracle model where one query evaluates f in unit time — the physical cost per query is set by the oracle's implementation (e.g., a reversible circuit of depth d_oracle), so the *gate* cost is ≈785·d_oracle plus O(n) diffusion gates per iteration with n = log₂N = 20 qubits; the quadratic speedup is a statement about oracle calls, not wall-clock time, and disappears if the oracle itself is expensive (Level A for the query bound; Level B for any wall-clock claim). This example is the template for reading every algorithmic speedup in the literature: always convert "queries" or "gate complexity" back into the physical resource stack of §6.2.1 before claiming an advantage.

**Figure 6.2 — The quantum algorithm landscape by cost model (schematic).** The figure plots the canonical algorithms of §6.2.2 on two axes: oracle-query complexity (horizontal) and classical best-known complexity (vertical). Deutsch–Jozsa, Bernstein–Vazirani, and Simon occupy the "exponential query separation" region; Shor occupies "super-polynomial time separation"; Grover and amplitude amplification occupy "provable quadratic speedup"; quantum walks occupy "problem-dependent polynomial speedups"; HHL sits at "exponential-in-n but caveated by state preparation"; and VQE/QAOA/QNN (§6.2.3) sit in a separate "heuristic, no proven worst-case separation" region. The figure's point is that "quantum speedup" is not a single claim: it is a family of statements in different cost models, and only the oracle/query and gate-count statements are Level A theorems.

### 6.2.3 Hybrid and simulation frameworks

The NISQ era (§2.9) produced a third circuit framework: **variational/hybrid quantum-classical algorithms**, in which a parameterized quantum circuit (the "ansatz") is co-optimized with a classical optimizer against a cost function evaluated on quantum hardware [D24-B108], [D24-B109], [D24-B110]. The two canonical members are **VQE** (variational quantum eigensolver — ground-state energy estimation for quantum chemistry and materials; first demonstrated on a photonic processor by Peruzzo et al. 2014 [D24-B21]) and **QAOA** (quantum approximate optimization — alternating cost and mixer unitaries for combinatorial problems, with performance bounds that are problem-dependent). Quantum neural networks and quantum kernel methods extend the same hybrid template to machine learning [D24-B111], [D24-B112]. The framework's honest status: it is a *heuristic* framework — it has produced the IBM "quantum utility" result [D24-B57] and useful chemistry benchmarks, but no proven super-polynomial worst-case advantage, and its trainability is limited by barren-plateau phenomena in which cost-function gradients vanish exponentially with system size for sufficiently expressive ansätze (Level B for demonstrated utility; Level C/D for scaling claims; src: [D24-B108], [D24-B110]). The framework also carries a resource-accounting subtlety that recurs throughout the NISQ literature: because the ansatz is problem-specific and the classical optimizer sees only sampled expectation values, the relevant cost model is not oracle queries but *measurement shots × circuit depth × classical optimization iterations* — a three-dimensional resource that hardware benchmarks (quantum volume, CLOPS → Part 8) are designed to probe (Level B; src: [D24-B156]).

The **quantum simulation framework** is the oldest and still most physically motivated: Feynman's 1982 observation [D24-B17] that quantum systems are efficiently simulable *by quantum systems* organized the field. Three sub-frameworks exist: **digital simulation** (Trotter–Suzuki decomposition of e^{−iHt} into gate sequences — resource cost scales with Hamiltonian locality and evolution time, Level A as scaling statement; src: [D24-B80]), **analog simulation** (engineer H(t) directly so the hardware's natural evolution *is* the target dynamics — used by cold-atom optical lattices and trapped-ion simulators; advantage claims are problem-specific, Level B; src: [D24-B44], [D24-B47], [D24-B101]), and **digital-analog hybrids** (analog blocks interleaved with digital gates — an active 2020s research direction, Level C/D; no bibliography-keyed canonical reference yet, flagged). Quantum walks and tensor-network methods (§4.9) bound what classical simulation can do, which is what makes simulation the most credible near-term application framework (Level B; src: [D24-B42]).

## 6.3 Error correction frameworks

### 6.3.1 Code families as a design space

The error-correction framework of §5.4 is here organized as an explicit **design space**: quantum codes are points in a parameter space (n physical qubits, k logical qubits, distance d) with associated thresholds, gate sets, and decoder complexities. The canonical families (Level A as code constructions; Level B for performance claims → Parts 7–8):

- **Stabilizer/CSS codes** — the general [[n,k,d]] framework of §4.6.1–4.6.2: Calderbank–Shor–Steane codes [D24-B37] and their descendants (Steane [[7,1,3]] [D24-B36], Shor's 9-qubit [D24-B35], surface-code CSS variants). Universality requires magic-state distillation or code switching because transversal Clifford gates alone are not universal (Eastin–Knill theorem, Level A).
- **Topological codes** — Kitaev's surface/toric code [D24-B40], [D24-B41] and color codes: local stabilizers on a 2D lattice give a threshold error rate (~0.5–1% for the surface code under circuit-level noise, Level A as threshold existence; the precise value is decoder- and noise-model-dependent, Level B; src: [D24-B96], [D24-B97]). The surface code is the workhorse: it needs only nearest-neighbor gates, has efficient decoders (MWPM, union-find), and was the first code demonstrated below threshold [D24-B59], then scaled below threshold by Willow [D24-B158].
- **Quantum LDPC codes** — the 2020s breakthrough: high-rate, low-overhead codes that beat the surface code's qubit overhead at the cost of nonlocal or higher-weight stabilizers [D24-B60] (Bravyi–Cross et al. 2024) and related constructions; whether they reach a *useful* logical-qubit overhead at practical distances remains Level B/C.
- **Bosonic/cat/GKP codes** — encoding in a single harmonic oscillator's continuous-variable Hilbert space (cat codes, GKP lattice states) that correct photon loss natively; an active framework with experimental progress but contested overhead (Level B/C; platform detail deferred to Part 10).

### 6.3.2 Fault-tolerant architectures

The framework's second half is the **fault-tolerant gadget library**: given a code below threshold, how are logical operations actually performed? Three architectural patterns organize the field (Level A as constructions; overhead figures are Level B estimates):

1. **Transversal gates** — apply the same physical gate to corresponding qubits of each code block; protected by code distance but limited to the Clifford group by Eastin–Knill. Cheap but insufficient alone.
2. **Lattice surgery / code deformation** — perform logical CNOTs and measurements by merging and splitting surface-code patches; the leading near-term architecture because it needs only local operations on a 2D grid [D24-B96], [D24-B97].
3. **Magic-state factories** — distill high-fidelity |T⟩ states offline in dedicated regions, then teleport them into the computation for non-Clifford gates; the dominant overhead in surface-code architectures, with factory throughput setting the logical clock rate (Level B; src: [D24-B96]).

**Decoders** — the classical algorithms that infer errors from syndromes — are the third architectural pillar: minimum-weight perfect matching (MWPM) on the syndrome graph, union-find near-linear-time decoding, and increasingly machine-learning and neural decoders [D24-B97]. Real-time decoding latency (the "decoding bottleneck") is now recognized as a first-order constraint on fault-tolerant throughput, demonstrated experimentally by real-time ion-trap QEC [D24-B61] and addressed architecturally by Willow-class systems [D24-B158]. Two further architectural facts complete the framework: first, **magic-state factories** set the non-Clifford clock rate, and their overhead — typically the dominant term in surface-code resource estimates — is why distillation protocol improvements (15-to-1, then more efficient magic-state cultivation schemes) receive outsized attention [D24-B96]; second, the **Eastin–Knill theorem** forces every fault-tolerant scheme to choose between transversal gates, state injection (magic states), or code switching — there is no free universal transversal gate set, which is why all practical architectures are hybrids of the three patterns above (Level A; src: [D24-B80], [D24-B96], [D24-B97]). The 2024–25 milestone — logical error rates *below* the physical error rate, i.e., actual error suppression rather than mere detection — marks the transition of this framework from existence proof to engineering discipline (Level B for the demonstrations; Level A for the threshold theorem they instantiate).

## 6.4 Communication frameworks

### 6.4.1 QKD protocol families as security frameworks

Quantum key distribution is the discipline's most mature *applied* framework: a family of protocols unified by the goal of information-theoretically secure key generation, differing in what they assume about the devices and channels (Level A as protocol definitions; security proofs are Level A asymptotically, Level B for finite-key implementations; src: [D24-B67], [D24-B95], [D24-B8], [D24-B9]):

- **Prepare-and-measure (P&M)** — BB84 [D24-B8] and B92: Alice sends nonorthogonal states, Bob measures in random bases, they reconcile over an authenticated classical channel and distill key via privacy amplification. Security proofs [D24-B66], [D24-B67] bound Eve's information by the observed quantum bit error rate; the asymptotic BB84 rate r ≥ 1 − 2h(Q) was derived in §5.5.2 (Level A). Decoy-state variants restore security against photon-number-splitting attacks with weak coherent sources — the version actually deployed in fiber networks (Level B; src: [D24-B52], [D24-B67]).
- **Entanglement-based** — E91 [D24-B9]: Alice and Bob share Bell pairs (from a source or a repeater), measure in CHSH-optimized bases, and use Bell violations to certify secrecy; security is device-independent in principle and composable with the laws of §5.2 (Level A as proof structure; Level B as implementation fidelity).
- **Measurement-device-independent (MDI)** — [D24-B53]: an untrusted relay performs a Bell-state measurement; security holds even if the detectors are malicious, removing the most vulnerable component of P&M systems. MDI-QKD has been demonstrated over 404 km of fiber [D24-B71] and is the current practical security frontier.
- **Twin-field / sending-or-not-sending** — [D24-B51]: single-photon interference at a central node beats the repeaterless rate-distance bound without full quantum memories; the 2018 Nature result and subsequent records (hundreds of km) make it the leading near-term long-distance protocol (Level B; src: [D24-B51], [D24-B68]).
- **Continuous-variable (CV)** — coherent-state protocols with homodyne detection, compatible with telecom hardware; security proofs exist but finite-size and composable guarantees are less mature than discrete-variable protocols (Level B; src: [D24-B52], [D24-B95]).
- **Device-independent (DI)** — security from observed Bell violation alone, no device trust [D24-B6], [D24-B7], [D24-B154]; rates are extremely low and detection-efficiency requirements stringent, so DI-QKD remains a proof-of-principle rather than a deployment (Level A as security; Level B/C as practicality).

A cross-cutting framework point unifies the families: all are instances of the **prepare-and-measure vs entanglement-based dichotomy** formalized by the BB84–E91 correspondence — any P&M protocol has an entanglement-based twin (BB84 ↔ E91 via source replacement), and security proofs can be transported between them under the right assumptions [D24-B67], [D24-B95]. The choice among families is therefore a choice of *which device imperfections to trust*: BB84 trusts the source but not the channel; MDI trusts neither detectors nor relay; DI trusts nothing. This trust taxonomy — not the quantum mechanics — is what distinguishes the protocols operationally, and it is why the field's deployment trajectory has moved from BB84 (most trusted devices) toward MDI/twin-field (less trusted devices) as the security frontier advanced (Level A as taxonomy; Level B as deployment status).

### 6.4.2 Quantum repeater models and the quantum internet

The **repeater framework** addresses the central obstacle to long-distance quantum communication: photon loss in fiber scales exponentially with distance, capping key rates (the repeaterless bound [D24-B68]). Three architectural models organize the solution space (Level A as architectures; Level B/C for achievable rates):

1. **DLCZ-type ensemble repeaters** [D24-B23]: atomic ensembles + linear optics generate entanglement heraldedly; swapping and purification build end-to-end Bell pairs. The original 2001 proposal; long-lived quantum memories remain the bottleneck.
2. **Memory-based / all-photonic repeaters** — Briegel–Dür–Cirac–Zoller [D24-B22] established the repeater paradigm with matter qubits; Azuma et al.'s all-photonic repeater [D24-B70] replaces matter memories with cluster-state photonics, trading memory coherence for photon generation rate.
3. **Twin-field / measurement-device-independent links** — partial solutions that beat repeaterless bounds without full repeater infrastructure (§6.4.1).

The **quantum internet framework** [D24-B103], [D24-B104] layers these into an architecture: physical links (fiber/satellite/free-space QKD and entanglement distribution — Micius demonstrated satellite-to-ground QKD and teleportation [D24-B14], [D24-B15]), entanglement distribution and purification, quantum memories, and application-layer protocols (distributed computing, clock synchronization, secure communication). As of the 2026 cutoff the deployed reality is point-to-point QKD networks and research testbeds; a multi-node repeater chain with fault-tolerant memories does not yet exist — the framework is sound (Level A) but its engineering maturity is Level B/C (src: [D24-B104]).

## 6.5 Metrology frameworks

Quantum metrology is the framework for extracting maximum information about a parameter θ encoded in a quantum state ρ(θ) (§5.6 stated the law; here the framework is organized): the **quantum parameter estimation** template specifies (i) a probe state, (ii) a parameter-encoding channel U(θ) = e^{−iθH} or a dissipative generalization, (iii) a measurement, and (iv) an estimator, with the quantum Cramér–Rao bound Var(θ̂) ≥ 1/(νℱ_Q) setting the precision floor (Level A; src: [D24-B73], [D24-B74], [D24-B75]). The framework's central dichotomy is the **standard quantum limit** (SQL, Var ~ 1/N for N uncorrelated probes) versus the **Heisenberg limit** (HL, Var ~ 1/N²) — and the framework's hard-won lesson is that the HL is *not* a generic entanglement bonus: it requires both entanglement in a form compatible with the generator H *and* decoherence times long enough to exploit it; under realistic noise the attainable scaling reverts toward the SQL, a result now understood as a fundamental constraint on noisy quantum metrology (Level A for the bounds; Level B for achieved scalings; src: [D24-B73], [D24-B74], [D24-B75]).

Three concrete sub-frameworks instantiate this:

- **Interferometric phase estimation** — the canonical metrology circuit: a probe state passes through a phase shift U(φ) = e^{−iφĤ} and is read out by Ramsey or Mach–Zehnder interferometry; the QFI for a pure probe is F_Q = 4Var_ψ(Ĥ) (§5.6.2), and the framework's design problem is choosing the probe to maximize this variance subject to the noise model (Level A for the bound; Level B for implementations; src: [D24-B73], [D24-B74]).
- **Squeezed-state interferometry** — squeezed vacuum injected into the dark port of an interferometer reduces noise below the shot-noise limit in one quadrature; LIGO's 2013 deployment [D24-B78] is the flagship demonstration, improving broadband sensitivity by ~3 dB (a real, measured improvement; Level A as experiment, Level B as routine status).
- **Atomic ensembles and spin squeezing** — collective spin states of N atoms squeezed below the standard quantum limit via atom–atom interactions or measurement back-action; Wineland et al.'s 1992 ion-trap demonstration [D24-B76] and subsequent optical-clock and matter-wave implementations make this the most mature HL-adjacent framework (Level B; src: [D24-B75], [D24-B79]).
- **NOON states and multiparticle entanglement** — (|N,0⟩ + |0,N⟩)/√2 states give phase sensitivity Δφ ~ 1/N in principle; Leibfried et al.'s 2004 demonstration [D24-B77] reached the HL for small N, but NOON-state fragility (decoherence scales with N) means practical HL remains an open problem (Level A as theory; Level D for large-N claims).

The framework's 2020s frontier is **distributed and networked metrology** — entanglement shared across nodes for clock synchronization and baseline sensing — and **quantum error-corrected metrology**, where QEC is used to extend the effective coherence time and recover HL scaling under noise; both are active research (Level D/C; → Parts 10 and 12).

## 6.6 Complexity-theoretic frameworks

Quantum complexity theory asks not what quantum systems *do* but what they can *decide* — the framework that separates quantum information from quantum mechanics as a physical theory (Level A as definitions; src: [D24-B88], [D24-B83]):

- **BQP** (bounded-error quantum polynomial time) is the class of decision problems solvable by polynomial-size quantum circuits with bounded error; it contains factoring and discrete logarithm (via Shor) and is contained in PP and PSPACE. Whether BQP ⊄ PH (i.e., whether quantum computers can solve problems outside the polynomial hierarchy) is a major **open problem** (Level D; src: [D24-B88]).
- **QMA** is the quantum analogue of NP: problems whose yes-instances have efficiently preparable quantum witnesses verifiable by a quantum polynomial-time verifier. The **local Hamiltonian problem** — given a sum of local terms H = Σ Hᵢ, is the ground-state energy below a threshold? — is QMA-complete [D24-B118], [D24-B119], making it the canonical "quantum NP-hard" problem and the complexity-theoretic foundation of quantum simulation's hardness.
- **Quantum interactive proofs** — QIP = PSPACE [D24-B120] established that quantum provers with polynomial rounds capture exactly polynomial-space power, a striking collapse result.
- **Quantum PCP conjecture** — the hypothesis that QMA has a constant-query PCP theorem, i.e., that local Hamiltonian instances are hard even with constant relative error; the quantum PCP conjecture is the central open problem of quantum complexity theory, with only partial results (Level E as conjecture; Level A for the partial theorems; src: [D24-B88]).
- **Quantum query complexity** — the oracle framework of §6.2.2 formalized: separations like Deutsch–Jozsa, Simon, and Grover are Level A theorems; the polynomial method and adversary method are the two main lower-bound techniques (Level A; src: [D24-B88]).

The framework's honest status: quantum complexity theory is rigorous about *upper bounds* (what quantum computers can do) and *oracle separations*, but the relationship between BQP and classical complexity classes, and the complexity of realistic (non-oracle) quantum advantage, remain open — which is exactly why "quantum supremacy" claims (§2.9) must be evaluated case by case (Level A for the class definitions; Level D for unresolved separations). Two methodological points complete the framework: first, the two dominant lower-bound techniques — the **polynomial method** (degree of the acceptance polynomial bounds quantum query complexity) and the **adversary method** (a semidefinite-programming bound) — are what convert oracle separations into theorems rather than examples, and they are Level A tools [D24-B88]; second, the framework distinguishes *worst-case* from *average-case* and *distributional* complexity, and the sampling-based supremacy experiments of §2.9 live in the average-case/distributional regime where no classical algorithm is *known* to be efficient — a weaker claim than a proven separation, which is why the 2019–2025 experiments are Level B evidence of quantum advantage rather than Level A proofs (src: [D24-B54]–[D24-B58]).

## 6.7 Shannon-theoretic frameworks

Quantum Shannon theory is the asymptotic framework for *communication and storage* — the quantum generalization of Shannon's 1948 theory (Level A as theory; src: [D24-B82], [D24-B33], [D24-B34]):

- **Holevo bound framework** — the accessible information of an ensemble {pₓ, ρₓ} is bounded by χ = S(ρ̄) − ΣpₓS(ρₓ) (§5.5.1); the HSW theorem [D24-B34] shows this bound is *achievable* asymptotically for classical capacity, making the Holevo quantity the exact classical capacity of a quantum channel in the appropriate regularized sense (Level A; src: [D24-B82]).
- **Quantum capacity framework** — the rate at which *quantum* information can be transmitted is given by the coherent information I_c(ρ,ℰ) = S(ℰ(ρ)) − S(ℰᶜ(ρ)) (using the complementary channel ℰᶜ), regularized over channel uses; the LSD theorem identifies this as the quantum capacity for degradable channels and gives the general formula (Level A; src: [D24-B82], [D24-B34]).
- **Private capacity framework** — Devetak [D24-B32] showed private classical capacity can exceed coherent information and is characterized by a regularized private information; **superadditivity** of private capacity — the possibility that two channel uses together transmit more than twice one — is a famous open problem (Level D; src: [D24-B32], [D24-B82]).
- **Entanglement-assisted capacity** — Bennett–Shor–Smolin–Thapliyal [D24-B31] proved that with prior entanglement the classical capacity of a quantum channel is exactly 2× the quantum mutual information, a clean closed form that also yields the reverse Shannon theorem (Level A).

The framework's unifying structure is the **quantum relative entropy** D(ρ‖σ) and the **data-processing inequality** (§5.5.3): all capacity formulas are regularizations of single-letter quantities built from D, and the strong converse theorems — showing that rates above capacity fail with probability →1 — were established for the main channels in the 2010s (Level A; src: [D24-B82], [D24-B89]). Two extensions round out the framework: the **quantum broadcast channel** and **wiretap channel** generalize the private-capacity problem to multicast settings, where the regularization difficulties are even less understood (Level D; src: [D24-B82]), and the **reverse Shannon theorem** [D24-B31] shows that any quantum channel can be simulated by classical communication plus entanglement at a rate equal to its entanglement-assisted capacity — the asymptotic equivalence that makes the capacity formulas operationally complete (Level A). The frontier is **one-shot/finite-size** information theory [D24-B89], which replaces asymptotic capacities with smooth min/max-entropies and is the correct framework for the finite-key QKD and near-term communication regimes of Parts 7–10 (Level A as theory; Level B as deployed relevance).

## 6.8 Framework integration and the equation catalog (Part 6)

Part 6's frameworks are not independent: the resource theories of §6.1 supply the cost accounting that makes §6.2's algorithms meaningful, §6.3's codes supply the protection that makes §6.4's communication and §6.5's metrology possible at scale, and §6.6–6.7 supply the asymptotic limits within which all of it operates. The key framework-level equations collected for reference:

1. Purification: ρ_A = Tr_R |Ψ⟩⟨Ψ|_{AR}, unique up to isometry on R (Uhlmann).
2. Resource-theory monotonicity: E(Λ(ρ)) ≤ E(ρ) for free Λ.
3. Gottesman–Knill: stabilizer circuits simulable in poly(n) classical time.
4. Clifford hierarchy: U ∈ 𝒞_k iff UPU† ∈ 𝒞_{k−1} ∀P ∈ Pauli.
5. Solovay–Kitaev: ε-approximation of SU(2ⁿ) unitaries with O(log^c(1/ε)) gates.
6. Grover: O(√N) queries; matching Ω(√N) lower bound.
7. Amplitude amplification: O(1/√a) iterations for success probability a.
8. Knill–Laflamme: P Eₐ†E_b P = c_{ab}P for correctable errors.
9. Threshold: logical error ε_L ~ ε₀(p/p_th)^{⌊(d+1)/2⌋} below threshold p_th.
10. BB84 key rate: r ≥ 1 − 2h(Q) (asymptotic).
11. Quantum Cramér–Rao: Var(θ̂) ≥ 1/(νℱ_Q); SQL ~1/N, HL ~1/N².
12. Holevo bound: χ = S(ρ̄) − ΣpₓS(ρₓ); HSW achievability.
13. Coherent information: I_c = S(ℰ(ρ)) − S(ℰᶜ(ρ)); quantum capacity = lim I_c/n.
14. Entanglement-assisted capacity: C_E = 2I(A;B) for maximally entangled input.
15. QMA-completeness of local Hamiltonian; BQP ⊆ PP ⊆ PSPACE.

---

```
SESSION CONTINUITY RECORD — PHYS-D24 Installment 06
═══════════════════════════════════════════════════
INSTALLMENT:        PHYS-D24-Inst-06.md (COMPLETE)
DATE:               2026-11-24
PARTS COVERED:      Part 6 complete (§§6.1–6.7): state/resource frameworks
                    (density matrix/purification/resource-theory template;
                    stabilizer formalism/Clifford hierarchy/magic-state RT);
                    circuit & algorithmic frameworks (implementation stack;
                    oracle-model algorithms DJ/BV/Simon/Shor/Grover/QFT/QPE/
                    amplification/walks/HHL; VQA/QNN hybrid; digital/analog/
                    digital-analog simulation); error-correction frameworks
                    (stabilizer/CSS/topological surface-toric-color/quantum
                    LDPC/bosonic; transversal/lattice-surgery/magic-state-
                    factory architectures; decoders); communication
                    frameworks (QKD families BB84/B92/E91/MDI/TF/CV/DI;
                    DLCZ/memory/all-photonic repeaters; quantum internet
                    layers); metrology frameworks (QPE/QCRB; SQL vs HL;
                    squeezing/atomic ensembles/NOON); complexity frameworks
                    (BQP/QMA/local Hamiltonian/QIP=PSPACE/quantum PCP
                    conjecture/query complexity); Shannon frameworks (Holevo/
                    HSW/coherent information/private capacity superadditivity/
                    entanglement-assisted capacity/reverse Shannon/one-shot)
ACTUAL WORDS:       7,230 (this installment; cumulative 44,882 — see metadata)
VERSION:            1.0
NEXT INSTALLMENT:   PHYS-D24-Inst-07.md — Part 7 Physical Phenomena &
                    Mechanisms, §§7.1–7.8 (~9,000 words per TOC allocation):
                    7.1 entanglement phenomena (Bell/CHSH/GHZ/contextuality
                    pointers; entanglement sudden death/revivals/DFS);
                    7.2 measurement phenomena (projective/weak/QND;
                    detector physics SNSPD/TES/parametric amplifiers/
                    homodyne); 7.3 noise & decoherence phenomena (T1/T2/T2*/
                    1/f/quasiparticle/charge/flux noise; dynamical decoupling/
                    noise spectroscopy/bath engineering); 7.4 gate
                    implementation phenomena (single-qubit rotations;
                    platform two-qubit gates iSWAP/CZ/MS/Rydberg/fusion;
                    leakage/spectator/crosstalk/calibration drift); 7.5 QEC
                    phenomena (syndrome extraction/error chains/logical rates
                    vs distance; magic-state distillation; transversal vs
                    lattice surgery); 7.6 communication phenomena (photon
                    loss/dark counts/QBER/decoy security; entanglement
                    swapping/memories/repeater fidelity); 7.7 metrology
                    phenomena (shot noise/SQL/HL; squeezing generation;
                    NOON decay); 7.8 simulation phenomena (digital spin-model
                    simulation; analog simulators; supremacy/advantage as
                    phenomena)
CARRIED FLAGS:      0.40-bit accessible-info Level B/approximate (unchanged);
                    B157/B159 remain reserved for Parts 7–8 (Zuchongzhi
                    experiments) — not cited in this installment;
                    quantum PCP conjecture flagged Level E; BQP vs PH and
                    private-capacity superadditivity flagged Level D;
                    bosonic-code overhead and digital-analog hybrids flagged
                    Level C/D (no canonical bibliography keys yet);
                    finite-key QKD requires one-shot theory (Part 10)
BIBLIOGRAPHY USED:  [D24-B8],[D24-B9],[D24-B14],[D24-B15],[D24-B17]–[D24-B23],
                    [D24-B31]–[D24-B34],[D24-B35]–[D24-B37],[D24-B40],[D24-B41],
                    [D24-B42],[D24-B44],[D24-B47],[D24-B51]–[D24-B53],[D24-B57],
                    [D24-B59],[D24-B60],[D24-B61],[D24-B66]–[D24-B71],[D24-B73]–
                    [D24-B79],[D24-B80]–[D24-B90],[D24-B95]–[D24-B99],
                    [D24-B101],[D24-B103]–[D24-B106],[D24-B108]–[D24-B112],
                    [D24-B113]–[D24-B115],[D24-B116]–[D24-B123],[D24-B149]–
                    [D24-B152]; all keys verified in plan/BIBLIOGRAPHY.md
EQUATIONS DOCUMENTED: 15 framework-level equations cataloged in §6.8
                    (purification/Uhlmann; RT monotonicity; Gottesman–Knill;
                    Clifford hierarchy; Solovay–Kitaev; Grover O(√N)+lower
                    bound; amplitude amplification O(1/√a); Knill–Laflamme;
                    threshold scaling; BB84 r≥1−2h(Q); quantum Cramér–Rao;
                    Holevo/HSW; coherent information; entanglement-assisted
                    capacity; QMA-completeness/BQP⊆PP⊆PSPACE)
WORKED EXAMPLES THIS INSTALLMENT: Worked Example 6.1 — entanglement
                    concentration/dilution of 10⁶ copies of
                    |Ψ⟩=√(3/4)|00⟩+√(1/4)|11⟩ (§6.1.1): S(ρ_A)=h₂(1/4)≈
                    0.811278 bits/copy → ≈8.11×10⁵ ebits concentrated;
                    dilution cost ≈1.233×10⁶ ebits; unit checks (bits/copy
                    dimensionless, ebit counts consistent, irreversibility
                    direction correct); finite-n O(log n/n) corrections
                    flagged Level B. Worked Example 6.2 — Grover oracle-query
                    budget (§6.2.2): N=10⁶ → ≈(π/4)√N≈785 queries vs
                    classical N/2=5×10⁵; unit checks (queries dimensionless,
                    gate cost = queries×oracle depth, speedup is oracle-model
                    not wall-clock)
FIGURES THIS INSTALLMENT: Figure 6.1 — framework stack/dependency hierarchy
                    (state RTs → circuit & code frameworks → communication/
                    metrology → complexity & Shannon meta-frameworks);
                    Figure 6.2 — algorithm landscape by cost model (query vs
                    classical complexity, with VQA in heuristic region);
                    both schematic text descriptions, no rendered images
IMPORTANT CONCEPTS ESTABLISHED: (Part 6 framework vocabulary:) resource-
                    theory triple (𝒮,ℱ,ℛ); purification/Uhlmann; single-shot
                    vs asymptotic-iid vs finite regimes; stabilizer formalism;
                    Clifford hierarchy levels; magic-state resource/distillation;
                    implementation stack (Hamiltonian→logical gate→pulse-level);
                    oracle model & query complexity; algorithm zoo positions;
                    VQA/QNN hybrid heuristic status; digital/analog/digital-
                    analog simulation; code design space [[n,k,d]]; surface/
                    toric/color/LDPC/bosonic families; Eastin–Knill;
                    transversal/lattice-surgery/magic-state-factory/gadget
                    library; real-time decoding bottleneck; QKD security-
                    assumption taxonomy (P&M/E91/MDI/TF/CV/DI); repeaterless
                    bound; DLCZ/memory/all-photonic repeaters; quantum internet
                    layers; QPE template/QCRB/SQL-vs-HL/noisy-metrology
                    constraint; BQP/QMA/QIP=PSPACE/quantum PCP conjecture;
                    Holevo/HSW/coherent information/private capacity/
                    entanglement-assisted capacity/reverse Shannon/one-shot
UNRESOLVED RESEARCH QUESTIONS: quantum PCP conjecture (Level E); BQP vs PH
                    (Level D); private-capacity superadditivity (Level D);
                    bosonic-code overhead (Level C/D); digital-analog hybrid
                    advantage (Level C/D); practical HL under decoherence
                    (Level D); repeater-chain engineering maturity (Level B/C)
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D24-Inst-07.md — Part 7 complete
                    (Ch. 7.1–7.8: entanglement phenomena; measurement
                    phenomena; noise/decoherence phenomena; gate
                    implementation phenomena; QEC phenomena; communication
                    phenomena; metrology phenomena; simulation phenomena).
                    Target ~9,000 words per TOC allocation. Cite B157/B159
                    (Zuchongzhi) where sampling experiments are treated.
═══════════════════════════════════════════════════
```
