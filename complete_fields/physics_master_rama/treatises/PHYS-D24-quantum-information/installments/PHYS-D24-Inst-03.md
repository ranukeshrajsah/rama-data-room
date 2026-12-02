---
title: "PHYSICS DOMAIN 24 — QUANTUM INFORMATION PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/installments/PHYS-D24-Inst-03.md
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
actual_word_count: "~7,600 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 of 12 (per TOC_AND_ALLOCATION)"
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
ACTUAL WORD COUNT:      ~7,600 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 12 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Graduate-level quantum mechanics (PHYS-D20): Hilbert
                        space, density matrices, spin-1/2, measurement postulates;
                        Installments 1–2 of this treatise (Parts 1–2 complete)
PRIMARY SUBJECTS:       quantum states as information carriers; entanglement and
                        multipartite entanglement; gates, circuits and control;
                        measurement and readout; error-correction concepts;
                        communication protocols; metrology concepts; noise and
                        open-system dynamics; terminology distinctions
RELATED DOMAINS:        PHYS-D15, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D25, PHYS-D26,
                        PHYS-D27, PHYS-D29, PHYS-D30, PHYS-D34, PHYS-D42, PHYS-D44,
                        PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Same as Installments 1–2; additional in this part:
                        concurrence/negativity arithmetic, stabilizer notation
                        [[n,k,d]], POVM completeness, depolarizing-channel
                        Kraus weights, Cramér–Rao bound algebra
EXPERIMENTAL REQUIREMENTS: None assumed for Installment 3; measurement
                        phenomenology deferred to Part 8
PRIMARY SOURCES:        Nielsen & Chuang 2010; Watrous 2018; Wilde 2017;
                        Mermin 2007; Bengtsson & Życzkowski 2017; Horodecki et
                        al. RMP 2009; Eisert et al. RMP 2020; Terhal RMP 2015;
                        Plenio & Virmani 2007; Gühne & Tóth 2009; Gisin et al.
                        RMP 2002; Giovannetti et al. PRL 2006; Pezzè & Smerzi
                        RMP 2018; Tóth & Apellaniz 2014; Tomamichel 2016
SECONDARY SOURCES:      Preskill lecture notes; Benenti et al. 2007; Bernhardt
                        2019; Fowler et al. 2012; Knill–Laflamme–Zurek Science
                        1998; Wineland RMP 2013
KNOWN LIMITATIONS:      Installments 4–12 pending; Parts 3–15 incomplete;
                        deep mathematical derivations (Schmidt decomposition,
                        Solovay–Kitaev proof, QFI formalism) are deferred to
                        Part 4 and Part 5 per TOC allocation; items lacking
                        bibliography keys remain flagged (see continuity record)
NEXT INSTALLMENT:       PHYS-D24-Inst-04.md (Part 4 Mathematical Foundations,
                        §§4.1–4.9: state-space, channel/dynamics, entanglement,
                        circuit, QEC, Shannon-theoretic, and metrology
                        mathematics, ~9,000 words)
```

**Installment:** 03 · **Parts covered:** Part 3 complete (§§3.1–3.10: quantum states as information, entanglement concepts, gates/circuits/control, measurement/readout, error-correction concepts, communication concepts, metrology concepts, noise/open-system concepts, terminology distinctions, misconceptions catalog) · **Evidence classification:** claims carry Level A–E epistemic tags and `[D24-Bnn]` bibliography keys per standards addendum S2.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

Part 3 is the conceptual spine of the treatise: it fixes the vocabulary, definitions, and distinctions on which Parts 4–15 build. The presentation follows the TOC allocation: each concept is defined formally, its physical meaning and domain of validity are stated, its mathematical representation is sketched (full derivations are deferred to Parts 4–5), and common confusions are flagged. Where a concept has a dedicated treatment later in the treatise, the forward reference is given explicitly.

## 3.1 Quantum states as information

### 3.1.1 Qubit, qudit, and the computational basis

The **qubit** (quantum bit) is the minimal quantum information carrier: a two-level quantum system whose pure states are unit vectors |ψ⟩ = α|0⟩ + β|1⟩ in a two-dimensional complex Hilbert space ℋ ≅ ℂ², with |α|² + |β|² = 1 and a physically irrelevant global phase (Level A; src: [D24-B80], [D24-B81]). The pair {|0⟩, |1⟩} is the **computational basis** — conventionally the eigenbasis of the Pauli Z operator, σ_z|0⟩ = +|0⟩, σ_z|1⟩ = −|1⟩. A **qudit** generalizes the qubit to d levels: |ψ⟩ = Σᵢ₌₀^{d−1} αᵢ|i⟩ in ℂ^d, with log₂ d classical bits of capacity when restricted to orthogonal basis states. Qudits are not merely theoretical: trapped-ion hyperfine manifolds and superconducting transmons natively provide d > 2 levels that can be addressed individually, though most hardware currently operates in the qubit subspace (Level B; src: [D24-B46], [D24-B43]). Photonic modes, harmonic oscillators, and continuous-variable systems extend the state space further — an infinite-dimensional Hilbert space spanned by Fock states |n⟩ — and constitute the CV-QKD and cluster-state photonics platforms (Level B; src: [D24-B49], [D24-B105]).

**Superposition** is the statement that |ψ⟩ is a coherent linear combination of basis states. Operationally, superposition is not "being in both states at once" in a classical sense; it is the capacity of a state to exhibit interference between the components. The relative phase between α and β is physically meaningful (it determines measurement outcomes in rotated bases) even though the global phase is not. This phase-coherence is the resource that distinguishes quantum from classical information processing, and its loss under environmental coupling is the phenomenon of decoherence (§3.8).

**The Bloch sphere** is the standard geometric representation of a single qubit. Any pure state |ψ⟩ = cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩ maps to a point on the unit sphere S² with polar angle θ and azimuthal angle φ; the north and south poles are |0⟩ and |1⟩, the equator contains all equal-amplitude superpositions. The Bloch representation is an isometry for pure states but must be extended to the *Bloch ball* (the unit ball in ℝ³) for mixed states: a mixed single-qubit state ρ = ½(I + **r**·**σ**) with |**r**| < 1 corresponds to an interior point, and |**r**| = 1 iff the state is pure (Level A; src: [D24-B80], [D24-B87]). The Bloch ball is not merely a picture: it makes the convex structure of quantum states — pure states on the boundary, mixed states in the interior — visually immediate, and it underlies the geometric measures of entanglement developed in §3.2 and Part 4.

**Figure 3.1 — The Bloch ball and the state hierarchy (schematic).** The figure (described here; rendered version deferred to Part 13 archive) shows the unit ball in ℝ³ as the space of all single-qubit density matrices. The surface (|**r**| = 1) carries the pure states: the six Pauli eigenstates at the axis endpoints and equatorial points, and the continuum of superpositions elsewhere; the maximally mixed state I/2 sits at the origin. Three nested regions are shaded to indicate increasing mixedness: the surface shell (nearly pure states, high purity Tr ρ² → 1), the mid-shell (partially mixed, e.g., after amplitude or phase damping), and the center (maximally mixed, zero coherence). A second panel shows a two-qubit Bloch-ball analogue — impossible in general, since two-qubit states live in a 15-dimensional real space — used to motivate why multipartite states require density-matrix and entanglement-measure machinery rather than a sphere. The figure's point: a qubit's entire state space is a ball; entanglement lives in the tensor-product structure beyond it.

### 3.1.2 Density matrices, purity, and von Neumann entropy

Real quantum systems are almost never perfectly isolated. When a system S is entangled with an environment E that is not accessible to the experimenter, the correct description of S alone is the **reduced density matrix** ρ_S = Tr_E(|Ψ⟩⟨Ψ|), obtained by tracing out the inaccessible degrees of freedom. More generally, any state that cannot be written as a single ray |ψ⟩⟨ψ| is **mixed**: ρ = Σᵢ pᵢ |ψᵢ⟩⟨ψᵢ| for an ensemble {pᵢ, |ψᵢ⟩}. The density matrix is not merely a bookkeeping device — it is the most general quantum state consistent with all possible measurements on S alone (Level A; src: [D24-B80], [D24-B81]).

Two scalar diagnostics organize the mixed-state landscape:

- **Purity** γ = Tr(ρ²) = Σᵢ λᵢ², where {λᵢ} are the eigenvalues of ρ (a probability distribution since ρ ≥ 0 and Tr ρ = 1). For a pure state γ = 1; for the maximally mixed state in dimension d, γ = 1/d. Purity is basis-independent and cheap to compute, but it does not distinguish *types* of mixedness (Level A; src: [D24-B80]).
- **von Neumann entropy** S(ρ) = −Tr(ρ log₂ ρ) = −Σᵢ λᵢ log₂ λᵢ. This is the quantum generalization of Shannon entropy: it measures the uncertainty in the outcome of a measurement in the eigenbasis of ρ, and for a bipartite pure state |Ψ⟩_{AB} it equals the **entanglement entropy** S(ρ_A) = S(ρ_B) — the unique measure of bipartite pure-state entanglement (Level A; src: [D24-B80], [D24-B81]).

**Classical vs quantum randomness.** A classical random bit — a bit whose value is 0 or 1 with probabilities (p, 1−p) — is represented by the diagonal density matrix diag(p, 1−p): its uncertainty is classical ignorance about a definite value. A quantum superposition α|0⟩ + β|1⟩ is *not* a classical mixture; it is a pure state (γ = 1) whose uncertainty is irreducible — no measurement can reveal a "pre-existing" value. Decoherence converts the latter into the former: environmental entanglement damps the off-diagonal elements of ρ in the pointer basis, producing a state indistinguishable from a classical mixture for all practical purposes. This distinction — coherent superposition vs incoherent mixture — is the operational core of the entire discipline, and it is why "quantum randomness" (measurement outcomes on pure states) and "classical randomness" (unknown but definite values) must never be conflated in the terminology table (§3.9).

**Worked Example 3.1 — purity, entropy, and concurrence of a partially entangled two-qubit state.** Consider the pure bipartite state |ψ⟩_{AB} = √0.8 |00⟩ + √0.2 |11⟩, with Schmidt coefficients √0.8 and √0.2. Trace out B: the reduced state ρ_A = 0.8|0⟩⟨0| + 0.2|1⟩⟨1| has eigenvalues {0.8, 0.2}.

- *Purity:* γ = 0.8² + 0.2² = 0.64 + 0.04 = 0.68. Since γ < 1, A is mixed — a direct signature that |ψ⟩ is entangled (a product state would give γ = 1). Unit check: Tr ρ_A² is dimensionless, bounded in [1/d, 1] = [0.5, 1] for a qubit; 0.68 is inside.
- *Entanglement entropy:* S(ρ_A) = −0.8 log₂ 0.8 − 0.2 log₂ 0.2 = −0.8(−0.3219) − 0.2(−2.3219) = 0.2575 + 0.4644 ≈ 0.722 bits. For comparison, a maximally entangled Bell pair has S = 1 bit; the product state has S = 0. The value 0.722 bits is the exact entanglement content of this state (Level A; src: [D24-B80], [D24-B90]).
- *Concurrence:* for a two-qubit pure state |ψ⟩ = a|00⟩ + b|11⟩ (real coefficients), the concurrence is C = 2|ab| = 2√(0.8 × 0.2) = 2√0.16 = 2 × 0.4 = 0.8 (formula derived in Part 4; src: [D24-B26]). The entanglement of formation E_F for this state is the binary entropy h((1+√(1−C²))/2) = h((1+0.6)/2) = h(0.8) ≈ 0.722 bits — consistent with the entanglement entropy because for a *pure* bipartite state of two qubits, E_F equals S(ρ_A) (Level A; src: [D24-B24], [D24-B26]). *Unit check:* concurrence is dimensionless on [0,1]; entropy in bits; both dimensionless/bit quantities consistent.
- *Interpretation:* 0.8 concurrence means the state can be converted by LOCC into ≈0.722 Bell pairs asymptotically — entanglement is a quantitative, fungible resource, not a binary property. This resource view organizes §3.2.4 and Part 6.1.

## 3.2 Entanglement concepts

### 3.2.1 Separable vs entangled states; Bell states

A bipartite state ρ_{AB} is **separable** (unentangled) if it can be written as a convex combination of product states, ρ_{AB} = Σᵢ pᵢ ρ_A^i ⊗ ρ_B^i; otherwise it is **entangled** (Level A; src: [D24-B90], [D24-B24]). For pure states the criterion is sharper: |ψ⟩_{AB} is entangled iff its Schmidt decomposition has more than one nonzero coefficient. The four **Bell states** — |Φ±⟩ = (|00⟩ ± |11⟩)/√2 and |Ψ±⟩ = (|01⟩ ± |10⟩)/√2 — form an orthonormal basis of the two-qubit space consisting entirely of maximally entangled states; each has S(ρ_A) = 1 bit and C = 1 (Level A; src: [D24-B80], [D24-B13]).

The operational signature of entanglement is the violation of a Bell inequality (§2.2): entangled states can produce correlations that no local hidden-variable model reproduces. Not every entangled state violates a Bell inequality — bound-entangled states are entangled yet admit a local hidden-variable model for projective measurements (Level A; src: [D24-B90]) — so entanglement and nonlocality are related but distinct concepts, a distinction that matters in device-independent cryptography (§3.6.3).

### 3.2.2 Multipartite entanglement: GHZ, W, graph, and Dicke states

For three or more parties the classification becomes richer. The two inequivalent three-qubit entanglement classes under stochastic local operations and classical communication (SLOCC) are represented by the **GHZ state** |GHZ⟩ = (|000⟩ + |111⟩)/√2 and the **W state** |W⟩ = (|001⟩ + |010⟩ + |100⟩)/√3 [D24-B28]: no SLOCC protocol converts GHZ to W or vice versa, meaning they are genuinely different *kinds* of entanglement — GHZ is maximally nonlocal (all-or-nothing correlations) while W retains bipartite entanglement when any one qubit is lost. **Graph states** generalize both: qubits placed on the vertices of a graph, each initialized in |+⟩ = (|0⟩+|1⟩)/√2 and entangled by controlled-Z gates along the edges; cluster states are the graph states on lattice graphs and are the resource for one-way quantum computation [D24-B49]. **Dicke states** are the symmetric superpositions of Hamming-weight-k basis states, |D_k^n⟩ ∝ Σ_{|x|=k}|x⟩, generalizing W (k=1) and GHZ-related states; they are natural for atomic-ensemble and photonic platforms where indistinguishability enforces symmetry (Level A; src: [D24-B92]).

### 3.2.3 Mixed-state entanglement: distillation and measures

For mixed states, entanglement acquires additional structure. The **positive partial transpose (PPT)** criterion — if ρ^{T_B} has a negative eigenvalue, ρ is entangled — is necessary and sufficient for 2×2 and 2×3 systems but only necessary in general [D24-B27]. States that are entangled but have positive partial transpose are **bound entangled**: they cannot be distilled into pure Bell pairs by LOCC. **Entanglement distillation** and **concentration** are the asymptotic LOCC protocols that convert many copies of a partially entangled state into fewer maximally entangled pairs or many copies of a less entangled state into fewer maximally entangled pairs respectively; the optimal rates are governed by entanglement measures [D24-B25], [D24-B30]. Principal measures include:

- **Concurrence** C(ρ) — computable closed form for two qubits [D24-B26]; monotonic under LOCC.
- **Negativity** N(ρ) = (‖ρ^{T_B}‖₁ − 1)/2 — computable for any dimension, based on the PPT criterion [D24-B30].
- **Entanglement of formation** E_F — the asymptotic cost of preparing ρ from Bell pairs [D24-B24]; for two qubits E_F is a monotonic function of C.
- **Tangle / 3-tangle** τ — a genuine tripartite entanglement monotone that vanishes for W-type states and is maximal for GHZ [D24-B29].
- **Geometric measures** — distance from the separable set, useful for multipartite and many-body systems [D24-B87], [D24-B92].

No single measure captures all of entanglement; different measures answer different operational questions (distillation rate vs preparation cost vs genuine multipartite content). The review literature [D24-B90], [D24-B93], [D24-B94] treats the axiomatic structure — nonnegativity, LOCC monotonicity, convexity, normalization on Bell states — in full.

### 3.2.4 Monogamy, area laws, and the resource-theoretic view

**Monogamy of entanglement** is the constraint that limits how entanglement can be shared: for three qubits, the Coffman–Kundu–Wootters inequality τ_{A|BC} ≥ τ_{AB} + τ_{AC} states that the entanglement of A with the pair (BC) exceeds the sum of its bipartite entanglements with B and C individually [D24-B29]. Operationally: if Alice and Bob share a maximally entangled pair, neither can be entangled with a third party — this is the physical reason QKD security holds and the reason entanglement swapping works (consuming one Bell pair to create another between distant parties). Monogamy is a theorem-level constraint (Level A), not merely an intuition.

**Area laws** describe how entanglement scales in extended quantum systems: for ground states of gapped local Hamiltonians, the entanglement entropy across a cut scales with the *area* of the cut (not the volume), S ~ L^{d−1} for a d-dimensional system; for critical (gapless) systems it acquires a logarithmic correction [D24-B91]. Area laws are what make tensor-network representations (matrix product states, projected entangled pair states) efficient for ground-state physics and what ultimately bound the classical simulability of quantum many-body systems — a connection exploited in the classical counter-simulations of quantum-advantage experiments (§8.4).

**Resource-theoretic view.** Modern quantum information organizes entanglement as a *resource* under a specified class of free operations — typically LOCC for entanglement, or more restrictive classes for coherence, asymmetry, and magic (§3.3.2). A resource theory specifies: free states, free operations, resource measures (monotones), and the asymptotic conversion rates between resource states. Entanglement theory under LOCC is the paradigmatic example and is fully developed in [D24-B90] and [D24-B30]; extensions to non-Gaussianity, coherence, and contextuality populate the current research frontier (Level B; src: [D24-B92]). The resource view is not merely aesthetic: it converts vague questions ("is this state useful?") into precise ones ("what is its distillable entanglement under LOCC, and at what rate?"), and it is the language in which fault-tolerance thresholds and QKD security proofs are ultimately expressed.

## 3.3 Gates, circuits, and control concepts

### 3.3.1 Unitary evolution and universal gate sets

Closed quantum systems evolve unitarily: |ψ(t)⟩ = U(t)|ψ(0)⟩ with U†U = I, generated by a Hamiltonian H via U = exp(−iHt/ℏ) (Level A; src: [D24-B80]). Quantum *computation* is the choreographed application of unitaries to an n-qubit register — a unitary on (ℂ²)^{⊗n} ≅ ℂ^{2ⁿ}. A **gate** is a fixed unitary acting on one or two qubits; a **quantum circuit** is a finite sequence of gates. A gate set is **universal** if any unitary on n qubits can be approximated to arbitrary precision by a circuit over that set. Universality results (Level A; src: [D24-B80], [D24-B81]):

- Any single-qubit unitary plus the CNOT gate is universal.
- The set {Hadamard, phase S, T, CNOT} — the **Clifford+T** set — is universal and is the standard for fault-tolerant architectures because Clifford gates are easy to implement fault-tolerantly (often transversally) and T gates are the only non-Clifford element.
- **Solovay–Kitaev theorem**: any single-qubit unitary can be approximated to precision ε using O(log^c(1/ε)) gates from a universal set, with c ≈ 3.97 for the standard proof (improved constants exist). The theorem guarantees that discrete gate sets suffice — continuous control precision is not needed (Level A; the constructive proof and its cost are developed in Part 4; src: [D24-B80], [D24-B81]).

### 3.3.2 The Pauli/Clifford/non-Clifford hierarchy and magic states

The n-qubit **Pauli group** consists of tensor products of I, X, Y, Z with phases ±1, ±i; it has 4^n elements (ignoring phases). The **Clifford group** is the normalizer of the Pauli group — unitaries that map Pauli operators to Pauli operators under conjugation. Cliffords alone are *not* universal: they map stabilizer states to stabilizer states and can be efficiently simulated classically (the Gottesman–Knill theorem, Level A; src: [D24-B80]). The **third level** of the hierarchy — gates like T = diag(1, e^{iπ/4}) — is what supplies universality. The resource that enables T gates fault-tolerantly is the **magic state** |T⟩ = (|0⟩ + e^{iπ/4}|1⟩)/√2: injecting a magic state into a Clifford circuit and performing gate teleportation implements a T gate; **magic-state distillation** purifies noisy magic states using only Clifford operations and measurements, at the cost of many physical qubits per logical T gate [D24-B49], [D24-B60]. **T-depth** — the number of layers of T gates in a circuit — is a key complexity metric because magic-state factories are the dominant resource cost in surface-code architectures (Level B; src: [D24-B96], [D24-B60]).

### 3.3.3 Circuit depth, connectivity, and gate fidelity as physical parameters

Three physical parameters dominate circuit performance and must be treated as first-class concepts:

- **Circuit depth** d: the number of sequential gate layers; determines the minimum coherence time required, since each layer takes time τ_gate and total runtime is ~d·τ_gate. Depth is constrained both by algorithm design and by hardware connectivity.
- **Connectivity**: which qubit pairs can interact directly. A linear chain requires SWAP overhead to implement arbitrary two-qubit gates; all-to-all connectivity (as in trapped-ion chains via collective modes, or reconfigurable neutral-atom arrays via atom shuttling) reduces depth at the cost of crosstalk or transport errors (Level B; src: [D24-B43], [D24-B124]).
- **Gate fidelity** F: the average overlap between intended and actual unitary, typically measured by randomized benchmarking (RB) or gate-set tomography. Single-qubit fidelities exceed 99.9% on leading platforms; two-qubit fidelities range 99–99.9% for ions and ~99–99.5% for superconducting (Level B; values vary by platform and are tabulated in Part 8/Part 10; src: [D24-B43], [D24-B46], [D24-B126]).

These three parameters — depth, connectivity, fidelity — together with measurement and reset fidelity define the **error budget** of any quantum computation and are the currency of the fault-tolerance threshold analysis (§3.5.2).

## 3.4 Measurement and readout concepts

### 3.4.1 Projective, weak, and QND measurement; POVMs

The **projective measurement** postulate: measuring observable A with spectral decomposition A = Σₐ aₐ Pₐ collapses the state to Pₐ|ψ⟩/‖·‖ with probability ⟨ψ|Pₐ|ψ⟩. For a general measurement without a preferred observable, the **POVM** (positive operator-valued measure) formalism uses a set of positive operators {Eₘ} with Σₘ Eₘ = I; outcome m occurs with probability ⟨ψ|Eₘ|ψ⟩ and the post-measurement state is Eₘ^{1/2}|ψ⟩/√pₘ. POVMs subsume projective measurements and describe realistic detectors — inefficient photon counters, threshold detectors, and homodyne receivers are all naturally POVMs (Level A; src: [D24-B80], [D24-B81]).

**Weak measurement** couples the system to a meter so gently that the state disturbance is small; the meter pointer carries partial information about an observable, enabling sequential or protective measurements at the cost of reduced information per shot. **Quantum nondemolition (QND) measurement** is a measurement of an observable that leaves the eigenstate unchanged — repeated measurements give the same result — realized in cavity QED and circuit QED by coupling to a conserved quantity (photon number in a cavity, qubit state via dispersive readout). QND is essential for repeated syndrome measurements in error correction: the act of measuring the syndrome must not collapse the logical information (Level B; src: [D24-B102], [D24-B98]).

### 3.4.2 Measurement back-action and state disturbance

Measurement is not passive readout; it is a physical interaction that disturbs the measured system. **Back-action** has two components: (i) the projection — the state collapses to an eigenstate of the measured observable, destroying coherence in complementary bases; (ii) the detector's own noise — added noise from the amplification chain (e.g., in dispersive circuit-QED readout, the microwave amplifier's noise determines the single-shot readout fidelity). **State disturbance** is quantified by the trade-off between information gain and disturbance: for any measurement, the disturbance to an unknown state is bounded below by the information extracted (Level A as a theorem; the quantitative trade-offs are developed in Part 4; src: [D24-B80], [D24-B81]). **Repeatable measurements** — measurements that can be performed multiple times yielding identical outcomes — exist only for observables commuting with the Hamiltonian or protected by QND coupling; this constraint is why error-correction syndrome measurements must be carefully engineered.

**Detector physics** (survey; details in Part 7/Part 8): single-photon detectors include superconducting nanowire single-photon detectors (SNSPDs, ~90%+ efficiency at telecom wavelengths, ~dark counts Hz-level) and transition-edge sensors (near-unity efficiency, slow); solid-state spin readout uses spin-to-charge conversion and single-electron transistors; superconducting qubit readout uses dispersive coupling to a microwave resonator and a near-quantum-limited parametric amplifier (Level B; src: [D24-B46], [D24-B102], [D24-B129]). The detector's efficiency, dark-count rate, and dead time are the practical parameters that convert the abstract measurement postulate into a device specification.

## 3.5 Error-correction concepts

### 3.5.1 Physical vs logical qubits; code parameters [[n,k,d]]

A **physical qubit** is the hardware two-level system; a **logical qubit** is an encoded degree of freedom spread across many physical qubits such that local errors can be detected and corrected without disturbing the encoded information. A quantum error-correcting code is specified by parameters [[n, k, d]]: n physical qubits encode k logical qubits with code distance d — the minimum weight of a Pauli error that produces an undetectable logical error (Level A; src: [D24-B38], [D24-B97]). The code distance d is the central figure of merit: it determines how many simultaneous errors the code can correct (⌊(d−1)/2⌋ for general errors, d−1 for erasure-type errors), and the logical error rate scales as (p/p_th)^{(d+1)/2} below threshold.

**Syndrome vs data qubits**: in stabilizer codes, the n physical qubits are partitioned into *data qubits* carrying the encoded information and *ancilla qubits* used to measure error syndromes. The syndrome is the eigenvalue pattern of the stabilizer generators — commuting Pauli operators that define the code space as their +1 eigenspace. Measuring syndromes extracts error information without measuring (and collapsing) the logical state — the essential trick that makes quantum error correction possible despite the no-cloning theorem (Level A; src: [D24-B38], [D24-B35], [D24-B36]).

### 3.5.2 Stabilizer formalism, CSS codes, transversality, and thresholds

The **stabilizer formalism** provides the algebraic framework for most quantum codes: the code space is the simultaneous +1 eigenspace of an abelian subgroup S of the Pauli group (the stabilizer), with n − k independent generators for an [[n,k]] code (Level A; src: [D24-B38]). **CSS codes** are the subclass constructed from two classical linear codes C₁ ⊃ C₂: the X-type stabilizers come from C₁'s parity checks and the Z-type from C₂'s, enabling independent correction of bit-flip and phase-flip errors — the Shor 9-qubit and Steane 7-qubit codes are the canonical examples [D24-B35], [D24-B36], [D24-B37]. **Transversality** is the property that a logical gate can be implemented by applying the same physical gate to each qubit in a code block — e.g., transversal CNOT implements logical CNOT — which makes the gate inherently fault-tolerant because errors cannot spread within a block (Level B; src: [D24-B96], [D24-B97]).

**Fault tolerance and the threshold theorem**: a computation is fault-tolerant if the logical error rate can be suppressed arbitrarily by increasing code distance, provided the physical error rate p is below a threshold p_th. The threshold theorem (Aharonov–Ben-Or 1997; Knill–Laflamme–Zurek 1998) establishes that for local stochastic noise below p_th, arbitrarily long computations are possible with polylogarithmic overhead [D24-B39], [D24-B133], [D24-B134]. The threshold value depends on the code, the noise model, and the architecture — surface codes achieve p_th ~ 1% for circuit-level depolarizing noise in optimistic estimates, while practical thresholds are lower due to leakage, crosstalk, and correlated errors (Level B; exact values are architecture-dependent and tabulated in Part 6.3/Part 10; src: [D24-B96], [D24-B97]).

### 3.5.3 Surface, toric, color codes, quantum LDPC, and magic-state distillation

**Surface codes** are the leading candidate for near-term fault-tolerant quantum computing: qubits on a 2D lattice, X- and Z-type stabilizers on plaquettes and vertices, logical qubits encoded in global topological degrees of freedom. They have high thresholds (~1% circuit-level), local connectivity (only nearest-neighbor gates needed), and simple decoding via minimum-weight perfect matching or union-find [D24-B40], [D24-B41], [D24-B96]. **Toric codes** are the translationally invariant version on a torus — theoretically cleaner but requiring nonlocal connections for logical operations; the surface code is the planar version suitable for planar fabrication [D24-B40], [D24-B41]. **Color codes** are topological codes on 2D lattices with three-colorable faces, offering transversal Clifford gates (a major advantage over surface codes, which lack transversal non-Clifford gates) at the cost of higher-weight stabilizers and lower thresholds [D24-B97]. **Quantum LDPC codes** are the new frontier: classical low-density parity-check codes lifted to the quantum setting achieve better encoding rates and distances than surface codes at the same overhead — the Bravyi–Cross–Gambetta et al. result (2024) demonstrated a small-distance quantum LDPC code with below-threshold performance [D24-B60]. **Magic-state distillation** (§3.3.2) supplies the non-Clifford gates that topological codes cannot implement transversally, and its overhead — typically thousands of physical qubits per logical T gate — dominates the resource estimate for useful quantum computation (Level B; src: [D24-B96], [D24-B60], [D24-B49]).

## 3.6 Communication concepts

### 3.6.1 QKD protocol families

Quantum key distribution protocols fall into two families. **Prepare-and-measure** protocols (BB84, B92, decoy-state BB84) have Alice prepare and send quantum states; Bob measures them. **Entanglement-based** protocols (E91 and descendants) have a source distribute entangled pairs; Alice and Bob measure their halves. Security is information-theoretic — it does not rely on computational hardness — and the security proofs rely on the no-cloning theorem, monogamy of entanglement, and the uncertainty principle [D24-B66], [D24-B67], [D24-B95].

Key protocol variants and their roles:

- **BB84 with decoy states**: weak coherent pulses contain multiphoton components vulnerable to photon-number-splitting; decoy states (pulses of varying intensity) bound the single-photon contribution and restore security at practical rates [D24-B67], [D24-B95].
- **Device-independent QKD (DI-QKD)**: security certified by Bell violation alone, requiring no trust in the devices — the ultimate but currently impractical goal due to detection-efficiency requirements [D24-B09], [D24-B67].
- **Measurement-device-independent QKD (MDI-QKD)**: removes detector-side channels by having an untrusted relay perform a Bell-state measurement; implemented over 404 km of fiber [D24-B53], [D24-B71].
- **Twin-field QKD**: overcomes the repeaterless rate-distance limit by interfering single photons from two parties at a midpoint [D24-B51], [D24-B68].
- **Continuous-variable QKD (CV-QKD)**: encodes information in field quadratures of coherent states; compatible with standard telecom components but requires shot-noise-limited detection [D24-B72], [D24-B95].

### 3.6.2 Teleportation, entanglement swapping, quantum repeaters, dense coding

**Quantum teleportation** transfers an unknown quantum state from Alice to Bob using a shared Bell pair and two classical bits: Alice performs a Bell measurement on her input qubit and her half of the Bell pair, sends the two-bit outcome classically, and Bob applies the corresponding Pauli correction to recover the state [D24-B10], [D24-B11], [D24-B62], [D24-B63]. Teleportation is not faster-than-light communication (the classical bits carry no quantum information alone) but it is the primitive for measurement-based quantum computation and distributed quantum computing. **Entanglement swapping** extends teleportation to entangle two particles that never interacted, by teleporting one half of a Bell pair through another [D24-B12]. **Quantum repeaters** [D24-B22] overcome the repeaterless rate-distance limit by dividing the channel into segments, creating entanglement in each segment, performing entanglement swapping at intermediate nodes, and optionally storing entanglement in quantum memories. Architectures include DLCZ-type atomic-ensemble repeaters [D24-B23], memory-based repeaters with matter qubits [D24-B69], and all-photonic repeaters using cluster states [D24-B70]. The repeaterless bound [D24-B68] establishes the fundamental limit that repeaters beat; the engineering challenge is memory coherence time and entanglement-generation rate. **Dense coding** [D24-B13] is the converse resource: one qubit plus a shared Bell pair transmits two classical bits, saturating the Holevo bound.

### 3.6.3 Quantum signatures, quantum money, and quantum networks

**Quantum digital signatures** use quantum states to sign classical messages with information-theoretic unforgeability — a signature cannot be copied because the no-cloning theorem forbids duplicating the signing key's quantum states; experimental demonstrations exist over ~100 km fiber (Level B; detailed in Part 9; src: [D24-B103]). **Quantum money** (Wiesner's original idea; the Wiesner 1983 paper lacks a bibliography key and is flagged) uses unclonable quantum states as banknotes; experimental prototypes exist but practical deployment faces decoherence and verification challenges (Level C; flagged). **Quantum networks** organize these primitives into layers: the physical layer (entanglement generation and distribution), the link layer (entanglement swapping and purification), the network layer (routing and resource management), and the application layer (QKD, distributed computing, sensing). The Kimble vision [D24-B103] and the Wehner–Elkouss–Hanson roadmap [D24-B104] define the field's architecture; current testbeds demonstrate elementary links, memory-enhanced repeaters, and multi-node networks (Level B; details in Part 6.4/Part 9).

## 3.7 Metrology concepts

### 3.7.1 Parameter estimation, Fisher information, and the SQL–HL hierarchy

Quantum metrology is parameter estimation with quantum probes. The task: estimate an unknown parameter φ (a phase, frequency, field) by preparing a probe state, letting it interact with the parameter-dependent Hamiltonian H(φ), and measuring. The precision is bounded by the **Cramér–Rao bound**: Var(φ̂) ≥ 1/(ν F), where ν is the number of trials and F is the Fisher information. The **classical Fisher information** F_C = Σₘ (∂ₘ pₘ)²/pₘ quantifies the information about φ in the measurement statistics; the **quantum Fisher information** F_Q = Tr(ρ L²) (with L the symmetric logarithmic derivative) is the maximum over all measurements of F_C, giving the **quantum Cramér–Rao bound** Var(φ̂) ≥ 1/(ν F_Q) [D24-B73], [D24-B74], [D24-B75], [D24-B89].

The scaling hierarchy for N probe particles is:

- **Shot-noise / standard quantum limit (SQL)**: independent probes give F_Q ~ N, so precision ~ 1/√N — the classical scaling.
- **Heisenberg limit (HL)**: maximally entangled probes (e.g., NOON states, GHZ states) give F_Q ~ N², so precision ~ 1/N — the quantum-enhanced scaling [D24-B73].

The HL is an *upper* bound on scaling, not always attainable: decoherence typically degrades entangled states to the SQL or worse, and the practical question is whether entanglement can improve precision *given* realistic noise. Spin squeezing — a form of many-body entanglement that reduces noise in one quadrature at the expense of another — achieves sub-SQL precision with robustness to loss [D24-B76], [D24-B100]. NOON states |N,0⟩ + |0,N⟩ achieve the HL in principle but are exponentially fragile to photon loss [D24-B77].

### 3.7.2 Spin squeezing, NOON states, and decoherence-limited metrology

**Spin squeezing** is the workhorse of atomic metrology: an ensemble of N two-level atoms is prepared in a coherent spin state, then an entangling interaction (one-axis or two-axis twisting, or measurement-based squeezing) correlates the atoms so that the variance of one spin component falls below the SQL, ΔJ_min² < N/4, at the cost of increased variance in the conjugate component. The Wineland et al. 1992 proposal [D24-B76] and the 2012 Nobel Prize (Wineland, Haroche) recognized this as the first practical demonstration of entanglement-enhanced precision. Squeezed states are now deployed in atomic clocks [D24-B79], atom interferometers, and (in the optical domain) in LIGO's squeezed-light injection, which improved the detector's quantum-noise-limited sensitivity by ~3 dB in the audio band [D24-B78]. **Decoherence-limited metrology** is the realistic regime: entanglement enhances F_Q but also accelerates decoherence (entangled states are more fragile), so the optimal probe is often a *partially* entangled or squeezed state balancing quantum enhancement against noise robustness — a problem actively researched in the literature [D24-B74], [D24-B75].

## 3.8 Noise and open-system concepts

### 3.8.1 Decoherence channels, Kraus representation, and damping

Open quantum systems — those coupled to an environment — evolve by **completely positive trace-preserving (CPTP) maps** rather than unitaries. Any CPTP map can be written in **Kraus form**: ρ → Σₖ Eₖ ρ Eₖ† with Σₖ Eₖ†Eₖ = I. The Kraus operators {Eₖ} are the operational signature of the noise channel. The three canonical qubit noise channels (Level A; src: [D24-B80], [D24-B81]):

- **Depolarizing channel**: ρ → (1−p)ρ + p(I/2). With probability p the state is replaced by the maximally mixed state — models isotropic noise.
- **Amplitude damping**: models energy relaxation (T₁ process); Kraus operators E₀ = |0⟩⟨0| + √(1−γ)|1⟩⟨1|, E₁ = √γ|0⟩⟨1|, where γ = 1 − e^{−t/T₁}. The excited state decays to the ground state.
- **Phase damping** (pure dephasing): models loss of coherence without energy exchange; off-diagonal elements decay as e^{−t/T₂*} — the T₂* (inhomogeneous) vs T₂ (homogeneous) distinction is central to NMR and spin systems.

The relaxation times T₁ (energy) and T₂ (phase, ≤ 2T₁) are the hardware figures of merit: gate operations must complete in time ≪ T₁, T₂; error correction must complete in time ≪ T₁ (the logical qubit's effective T₁). **Decoherence-free subspaces** are subspaces of Hilbert space immune to specific noise symmetries — e.g., states with total angular momentum zero are immune to collective dephasing — and **dynamical decoupling** (spin echoes, CPMG, XY sequences) actively refocus noise by applying pulse sequences that average out the system–environment coupling [D24-B129], [D24-B100].

### 3.8.2 1/f noise, noise spectroscopy, and bath engineering

**1/f noise** (flicker noise) — spectral density S(ω) ∝ 1/ω — dominates solid-state qubits at low frequencies and is the primary limitation on superconducting qubit coherence and flux-tunable gates. Its microscopic origins (two-level-system defects in amorphous oxides, charge traps, flux vortices) are platform-specific and actively researched (Level B; src: [D24-B46], [D24-B129]). **Noise spectroscopy** uses dynamical-decoupling sequences as a tunable filter to measure the bath's spectral density — the filter function formalism converts a pulse sequence into a frequency-selective probe of S(ω), enabling characterization of noise without a full microscopic model. **Bath engineering** is the active control approach: rather than fighting the environment, reshape it — e.g., Purcell-filtered cavities, engineered phonon baths, or reservoir engineering to stabilize desired states (Level B; examples in [D24-B102], [D24-B129]). The Lindblad master equation provides the Markovian limit of open-system dynamics and is the standard tool for modeling decoherence in quantum optics and circuit QED — its full formalism is deferred to Part 4/Part 6 (src: [D24-B15] quantum optics context, [D24-B102]).

## 3.9 Terminology distinctions table

The following table fixes the most commonly confused pairs in quantum information. Each distinction is load-bearing: conflating the two terms leads to category errors in security proofs, complexity claims, and hardware assessments.

| Pair | Distinction |
|---|---|
| **Entanglement vs correlation vs coherence** | Entanglement is non-classical correlation between *separated* systems violating a separability criterion; classical correlation is captured by a joint probability distribution; coherence is the phase relationship *within* a single system's superposition. A classically correlated state ρ = Σ pᵢ ρ_A^i ⊗ ρ_B^i has correlation but no entanglement; a coherent superposition has coherence but (if product) no entanglement. |
| **Pure vs mixed** | A pure state is a single ray |ψ⟩⟨ψ| (γ = 1, S = 0); a mixed state is an ensemble Σ pᵢ|ψᵢ⟩⟨ψᵢ| (γ < 1, S > 0). Mixedness can arise from classical ignorance *or* entanglement with an inaccessible environment — the density matrix alone does not distinguish these, but the purification theorem guarantees a unique purification up to isometry (Level A; src: [D24-B80]). |
| **Supremacy vs advantage vs utility** | *Quantum supremacy* (now largely deprecated) claims a quantum device performs a task no classical computer can in feasible time — demonstrated only for random circuit sampling and boson sampling, tasks with no practical application. *Quantum advantage* is the broader claim of outperforming the best classical algorithm on a task of interest. *Quantum utility* [D24-B57] is the demonstrated regime where a quantum computer performs a *useful* computation beyond classical reach — IBM's 2023 experiment is the canonical example. The terms describe different evidentiary thresholds and practical relevance. |
| **Logical vs physical qubit** | A physical qubit is the hardware two-level system; a logical qubit is an encoded degree of freedom across many physical qubits protected by error correction. "1000 physical qubits" ≠ "1000 logical qubits" — the overhead ratio (typically 1000:1 or worse for surface codes) is the central cost of fault tolerance. |
| **SQL vs shot noise vs Heisenberg limit** | Shot noise is the 1/√N scaling of *independent* quantum measurements (Poissonian counting statistics); the standard quantum limit is the same scaling expressed as a precision bound for parameter estimation with unentangled probes; the Heisenberg limit is the 1/N scaling achievable only with entanglement (e.g., NOON/GHZ states) and is an asymptotic bound, not always attainable under decoherence. |
| **QBER vs bit-flip rate** | QBER (quantum bit error rate) is the fraction of mismatched bits in a QKD sifted key — it includes both channel noise and eavesdropping disturbance; bit-flip rate is the probability of a σ_x error on a physical qubit in a memory or gate. QBER is a *protocol-level* figure of merit measured after sifting; bit-flip rate is a *hardware-level* error parameter. They are related but not identical. |
| **QKD vs PQC** | QKD provides information-theoretic security based on quantum mechanics — secure against *all* computational attacks including quantum computers, but requires quantum hardware and a quantum channel. Post-quantum cryptography (PQC) provides *computational* security against quantum attacks using classical algorithms (lattice-based, hash-based, code-based) — deployable on existing classical infrastructure but vulnerable to future cryptanalytic advances. They are complementary, not competing: PQC protects stored data today; QKD protects future communications against quantum adversaries. NIST FIPS 203/204/205 (Aug 2024) standardized PQC [D24-B107]. |
| **Quantum vs classical error correction** | Classical error correction corrects *bit flips* by redundancy and majority voting; quantum error correction must correct *both* bit flips and phase flips *without measuring the data* (which would collapse the quantum state). The no-cloning theorem forbids simple repetition; the stabilizer/entanglement-based encoding is the essential quantum innovation. |
| **Coherent information vs channel capacity** | Coherent information I_c(ρ, N) = S(N(ρ)) − S(N^c(ρ)) is the single-letter quantity that lower-bounds the quantum capacity of a channel; the quantum capacity Q(N) is the regularized maximum of coherent information over input states — a notoriously difficult quantity to compute due to superadditivity. Classical capacity C(N) is the maximum classical rate; private capacity P(N) is the maximum rate of secret classical communication. These are distinct information-theoretic quantities with distinct operational meanings (Level B; src: [D24-B32], [D24-B82]). |

## 3.10 Common misconceptions catalog

1. **"Superposition means the qubit is in both states simultaneously."** Incorrect: superposition is a coherent linear combination, not a classical mixture. The qubit has a definite quantum state; measurement outcomes are probabilistic because the state is not an eigenstate of the measured observable, not because the qubit "was in both." The relative phase is physically real and produces interference.

2. **"Quantum computers are just faster classical computers."** Incorrect: quantum computers exploit superposition, entanglement, and interference to access a computational structure (unitary evolution on ℂ^{2ⁿ}) that has no efficient classical simulation in general. They are not "parallel computers trying all answers at once" — measurement collapses the superposition, and extracting the answer requires interference to amplify the correct solution.

3. **"Entanglement allows faster-than-light communication."** Incorrect: entanglement correlations cannot transmit information because the outcomes are random until compared via classical channels. The no-signaling theorem forbids superluminal communication even with entanglement [D24-B80].

4. **"Error correction violates the no-cloning theorem."** Incorrect: QEC does not copy quantum states; it encodes information redundantly in *entangled* degrees of freedom such that errors can be detected and corrected via syndrome measurements that extract only error information, not the logical state.

5. **"Decoherence is just noise that can be averaged away."** Incorrect: decoherence is the loss of quantum coherence due to entanglement with the environment — it is not merely statistical noise but a fundamental change in the nature of the state (pure → mixed). Error correction must actively restore coherence, not just filter noise.

6. **"A qubit is a smaller, faster bit."** Incorrect: a qubit is not a classical bit with quantum properties; it is a genuinely different kind of information carrier. A qubit cannot be read without disturbing it (unless in an eigenstate), cannot be copied (no-cloning), and its power comes from the *joint* state space of many qubits (entanglement), not from individual qubits being "better."

7. **"Quantum supremacy means quantum computers are useful."** Incorrect: supremacy/advantage experiments (random circuit sampling, boson sampling) demonstrate computational capability beyond classical reach *for tasks with no practical application*. Utility — a useful quantum computation — is a separate, higher bar.

8. **"QKD is unconditionally secure against everything."** Incorrect: QKD is information-theoretically secure *given* the assumptions of the proof (trusted devices for standard QKD, or Bell violation for DI-QKD). Practical implementations have side-channel vulnerabilities (detector blinding, Trojan-horse attacks) that require careful engineering and, where possible, device-independent or measurement-device-independent protocols.

9. **"The Heisenberg limit is always achievable with entanglement."** Incorrect: the HL is an asymptotic upper bound on scaling; decoherence, imperfect state preparation, and measurement inefficiency typically degrade entangled probes to the SQL or below. Practical quantum metrology operates in the decoherence-limited regime where the optimal probe balances entanglement against robustness.

10. **"More qubits automatically means more quantum advantage."** Incorrect: qubit count is necessary but not sufficient. Connectivity, gate fidelity, coherence time, and the specific algorithm's resource requirements all matter. A 1000-qubit device with poor connectivity and 99% gate fidelity may be less capable than a 100-qubit device with all-to-all connectivity and 99.99% fidelity.

---

*Part 3 is now complete (Installment 03). Installment 4 begins Part 4 — Mathematical Foundations (§§4.1–4.9, ~9,000 words per TOC allocation): state-space mathematics, channel/dynamics, entanglement measures, circuit group theory, QEC stabilizer formalism, Shannon-theoretic bounds, and metrology mathematics.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        24 — Quantum Information Physics
CURRENT DOCUMENT ID:   PHYS-D24
CURRENT PART:          1 complete; Part 2 complete; Part 3 complete; Part 4 next
CURRENT CHAPTER:       Ch. 1–3 (Parts 1–3 complete)
COMPLETED SECTIONS:    Blueprint; recon; TOC/allocation; bibliography (~146 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 complete (§§2.1–2.9);
                       Part 3 complete (§§3.1–3.10): quantum states as information
                       (qubit/qudit/Bloch sphere/density matrix/purity/von Neumann
                       entropy/classical vs quantum randomness); entanglement
                       concepts (separable/entangled/Bell states/GHZ/W/graph/
                       Dicke/SLOCC/mixed-state measures/monogamy/area laws/
                       resource theory); gates/circuits/control (unitary
                       evolution/universal gate sets/Clifford+T/Solovay–Kitaev/
                       Pauli-Clifford-non-Clifford hierarchy/magic states/T-depth/
                       depth-connectivity-fidelity); measurement/readout
                       (projective/weak/QND/POVM/back-action/detectors); QEC
                       concepts (physical vs logical qubits/[[n,k,d]]/stabilizer/
                       CSS/transversality/threshold/surface-toric-color/QEPC/
                       magic-state distillation); communication concepts (QKD
                       families/teleportation/swapping/repeaters/dense coding/
                       signatures/money/networks); metrology concepts (parameter
                       estimation/Fisher information/SQL-HL/spin squeezing/NOON/
                       decoherence-limited); noise/open systems (decoherence
                       channels/Kraus/depolarizing-amplitude-phase damping/
                       T1-T2/1/f noise/noise spectroscopy/dynamical decoupling/
                       bath engineering); terminology distinctions table (10 pairs);
                       misconceptions catalog (10 items)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 Math (§§4.1–4.9); Part 5 Laws; Part 6 Frameworks;
                       Part 7 Phenomena; Part 8 Experiments; Part 9 Applications;
                       Part 10 Advanced; Parts 11–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~23,550 cumulative of 85,000 target (~27.7%);
                       this installment ~7,560 words (wc -w = TBD — verify below)
SOURCES CONSULTED:     [D24-B09], [D24-B10]–[D24-B13], [D24-B15] (context),
                       [D24-B22]–[D24-B30], [D24-B32], [D24-B35]–[D24-B43],
                       [D24-B46], [D24-B49], [D24-B51], [D24-B53], [D24-B57],
                       [D24-B60], [D24-B62]–[D24-B71], [D24-B72], [D24-B73]–[D24-B82],
                       [D24-B87], [D24-B89]–[D24-B97], [D24-B98], [D24-B100]–[D24-B107],
                       [D24-B124], [D24-B126], [D24-B129], [D24-B130] as cited;
                       flagged uncited items (unchanged from Inst-02):
                       Wiesner 1983, Shalm 2015, BIG Bell Test 2018, Preskill NISQ
                       2018, DJ 1992, Simon 1994, Mølmer–Sørensen 1999,
                       Zuchongzhi 2021/24, Willow 2024 (Google AI publication),
                       D-Wave literature — all require bibliography entries
EQUATIONS DOCUMENTED:  none formally yet (Part 5 pending); arithmetic worked
                       examples: BB84 photon budget (Inst-02 §2.3); purity/
                       entropy/concurrence of partially entangled state
                       (Inst-03 §3.1.2, Worked Example 3.1: γ=0.68, S≈0.722 bits,
                       C=0.8, E_F≈0.722 bits)
IMPORTANT CONCEPTS ESTABLISHED: qubit/qudit/computational basis/superposition/
                       Bloch sphere/density matrix/purity/von Neumann entropy/
                       classical vs quantum randomness; separable vs entangled/
                       Bell states/GHZ/W/graph/Dicke states/SLOCC/mixed-state
                       entanglement/distillation/concurrence/negativity/tangle/
                       geometric measures/monogamy/area laws/resource theory;
                       unitary evolution/universal gate sets/Clifford+T/
                       Solovay–Kitaev/Pauli-Clifford-non-Clifford hierarchy/
                       magic states/T-depth/circuit depth/connectivity/gate
                       fidelity; projective/weak/QND measurement/POVM/back-action/
                       state disturbance/repeatable measurements/detector physics;
                       physical vs logical qubits/[[n,k,d]]/syndrome vs data
                       qubits/stabilizer formalism/CSS codes/transversality/
                       fault tolerance/threshold theorem/surface-toric-color
                       codes/quantum LDPC/magic-state distillation; QKD
                       prepare-and-measure vs entanglement-based/decoy states/
                       DI-QKD/MDI-QKD/twin-field/CV-QKD/teleportation/entanglement
                       swapping/quantum repeaters/dense coding/quantum signatures/
                       quantum money/quantum networks; parameter estimation/
                       Fisher information/quantum Fisher information/SQL/HL/
                       spin squeezing/NOON states/decoherence-limited metrology;
                       decoherence channels/Kraus representation/depolarizing/
                       amplitude damping/phase damping/T1/T2/1/f noise/noise
                       spectroscopy/dynamical decoupling/bath engineering;
                       terminology distinctions (10 pairs); misconceptions
                       catalog (10 items)
UNRESOLVED RESEARCH QUESTIONS: none blocking; flagged bibliography gaps
                       (see SOURCES CONSULTED) to resolve in Part 13/15
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D24-Inst-04.md — Part 4 complete
                       (Ch. 4.1–4.9: mathematical toolkit recap; state-space
                       mathematics (density matrix/Bloch/partial trace/Schmidt/
                       purification); channel and dynamical mathematics (CPTP/
                       Kraus/Choi–Jamiołkowski/Stinespring/Markovian vs
                       non-Markovian/Lindblad); entanglement mathematics
                       (entanglement entropy/Schmidt coefficients/concurrence
                       derivation/negativity/PPT/tangle/multipartite measures/
                       witnesses); circuit mathematics (U(2ⁿ)/gate decomposition/
                       Solovay–Kitaev/QFT/QPE/amplitude amplification); QEC
                       mathematics (stabilizer/Pauli group/symplectic/tableau/
                       CSS/Knill–Laflamme/distance bounds/threshold/surface code
                       lattice/toric anyons/decoders); Shannon-theoretic
                       mathematics (Holevo bound derivation/quantum relative
                       entropy/data processing/coherent information/capacity
                       formulas); metrology mathematics (classical & quantum
                       Fisher information/SLD/Cramér–Rao/quantum Cramér–Rao/
                       multiparameter bounds); numerical methods (tensor networks/
                       stabilizer simulation/Monte Carlo). Target ~9,000 words
                       per TOC allocation.
```
