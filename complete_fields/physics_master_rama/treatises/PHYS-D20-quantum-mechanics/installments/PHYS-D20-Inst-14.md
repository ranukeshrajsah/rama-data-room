---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-14.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 2.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~2,800 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 14 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–9 complete: postulates, Hilbert space, spectral"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~2,800 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 14 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–9 complete: postulates, Hilbert space, spectral
                        theorem, CCR, representations, perturbation theory,
                        scattering, applications
PRIMARY SUBJECTS:       Quantum mechanics advanced topics, group theory,
                        Wigner's theorem, path integrals, density matrices,
                        gauge invariance, Aharonov–Bohm effect, Berry phase
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D18–D19,
                        PHYS-D21–D26, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Group representation theory, path integrals,
                        density matrices, gauge theory, Berry connection
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES        Schrödinger 1926; Born 1926; Dirac 1926/30; von Neumann 1932;
                        Heisenberg 1925; Born–Jordan 1926; Feynman 1948;
                        Wigner 1931; Aharonov–Bohm 1959; Berry 1984
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Ballentine; Weinberg;
                        Gottfried; Teschl; Reed–Simon; Feynman–Hibbs;
                        Schulman (path integrals); Stone (many-body)
KNOWN LIMITATIONS:      Installments 15–40 pending; Parts 10–15 incomplete;
                        §10.1–10.3 covered here; §10.4–10.12 pending;
                        QFT boundary → PHYS-D21; interpretation → PHYS-D25;
                        many-body → PHYS-D26
NEXT INSTALLMENT:       PHYS-D20-Inst-15.md
```

**Installment:** 14 · **Parts covered:** Part 10 §10.1 (group-theoretic formulation: Wigner's theorem, SU(2) double cover, selection rules, induced representations intro) and §10.2 (path-integral formulation: Feynman postulate, propagator, equivalence with Schrödinger equation) and §10.3 (density matrices: mixed states, ρ operator, purity, von Neumann entropy, reduced density matrices, entanglement measures intro) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** Part 10 covers the advanced formulations and extensions of quantum mechanics — the topics that distinguish a graduate treatment from an undergraduate one. This installment covers the three most important: §10.1 the group-theoretic formulation, which reveals the deep connection between symmetry and quantum mechanics (Wigner's theorem is the rigorous foundation of all selection rules and degeneracies); §10.2 the path-integral formulation, Feynman's alternative to the Schrödinger equation that becomes the foundation of quantum field theory; and §10.3 density matrices, the extension from pure states to mixed states that is essential for open systems, decoherence, and quantum information. Each is treated at the level needed for Parts 11–15, with pointers to the deeper treatments in neighboring domains. One worked example and one figure accompany the text. §10.4–10.12 (gauge invariance, advanced time-dependent methods, relativistic extensions, many-body, WKB, exactly-solvable zoo, numerical QM, generalized measurements, open problems) continue in Installments 15–17.

---

# PART 10 — ADVANCED AND SPECIALIZED TOPICS

## 10.1 The Group-Theoretic Formulation of Quantum Mechanics

### 10.1.1 Wigner's theorem: symmetry → unitary operators

The deepest formulation of quantum mechanics is the group-theoretic one: physical symmetries are represented by unitary (or antiunitary) operators on Hilbert space, and the entire structure of the theory — selection rules, degeneracies, conservation laws — follows from the representation theory of the symmetry group. Wigner's theorem (1931) makes this precise: **any symmetry of the transition probabilities** — any transformation that preserves \(|\langle\phi|\psi\rangle|^2\) — **is represented by a unitary or antiunitary operator on \(\mathcal{H}\)**. This is the rigorous foundation of the claim that symmetries are unitary operators, and it applies whether the symmetry is continuous (rotations, translations, time evolution) or discrete (parity, charge conjugation, time reversal) (Level A [D20-B34]).

The theorem has a crucial corollary: continuous symmetries correspond to self-adjoint generators via Stone's theorem — rotations ↔ angular momentum, translations ↔ momentum, time translations ↔ Hamiltonian. Discrete symmetries correspond to unitary operators that may square to ±1 (parity \(\hat\Pi^2=I\), time reversal \(\hat\Theta^2=\pm I\)). The classification of possible symmetries is therefore the classification of unitary representations of groups — the mathematical machinery of representation theory (Level A [D20-B15, B34]).

### 10.1.2 SU(2) and the double cover of SO(3)

The rotation group in three dimensions is \(SO(3)\), the group of 3×3 orthogonal matrices with determinant +1. Its Lie algebra \(so(3)\) has generators satisfying \([J_i,J_j]=i\epsilon_{ijk}J_k\) — the same algebra as \(su(2)\), the Lie algebra of \(SU(2)\), the group of 2×2 unitary matrices with determinant 1. The two groups have the *same* Lie algebra but are *topologically different*: \(SU(2)\) is the double cover of \(SO(3)\), meaning each rotation in \(SO(3)\) corresponds to two elements of \(SU(2)\) differing by a sign. This matters physically: orbital angular momentum (integer \(l\)) transforms under \(SO(3)\) — a \(2\pi\) rotation returns the state to itself; spin-1/2 (half-integer \(s\)) transforms under \(SU(2)\) — a \(2\pi\) rotation gives a minus sign, and only a \(4\pi\) rotation restores the state (Level A [D20-B27, B34]).

This is not a mathematical curiosity — it is the reason spin-1/2 particles exist and obey Fermi statistics. The spin-statistics theorem of QFT (→ PHYS-D21) proves that half-integer-spin particles must be fermions and integer-spin particles must be bosons, and the half-integer representations exist only because nature uses \(SU(2)\), not \(SO(3)\) (Level B [D20-B13, B21]).

### 10.1.3 Selection rules and degeneracies from group theory

The practical power of group theory appears in selection rules and degeneracies. When a perturbation \(\hat V\) is applied to a system with symmetry group \(G\), the transition matrix elements \(\langle f|\hat V|i\rangle\) vanish unless the product of the irreducible representations of \(|i\rangle\), \(\hat V\), and \(|f\rangle\) contains the trivial representation — the group-theoretic selection rule. This explains why atomic transitions obey \(\Delta l=\pm1\), why molecular vibrations have specific symmetries, and why nuclear transitions have selection rules — all consequences of the symmetry group's representation theory (Level B [D20-B27, B34]).

The degeneracies of energy levels are also determined by group theory: the \(n^2\)-fold degeneracy of hydrogen comes from the accidental \(SO(4)\) symmetry (§7.5.2); the \((2l+1)\)-fold degeneracy of the rigid rotor comes from \(SO(3)\) rotational symmetry; the \((N+1)(N+2)/2\)-fold degeneracy of the 3D oscillator comes from the accidental \(SU(3)\) symmetry. In each case, the degeneracy is the dimension of an irreducible representation of the symmetry group — a direct readout of the group's structure (Level B [D20-B34, B36]).

### 10.1.4 Induced representations and internal symmetries

For systems with internal symmetries (isospin in nuclear physics, flavor in particle physics), the relevant representations are **induced representations** — representations of a larger group constructed from representations of a subgroup. The formalism is technical but the physical content is clear: internal symmetries (like isospin, which treats protons and neutrons as two states of the same particle) are represented by unitary operators just like spatial symmetries, and they give rise to conserved quantum numbers and selection rules (Level B [D20-B34]; detailed → PHYS-D21/D22).

## 10.2 The Path-Integral Formulation

### 10.2.1 Feynman's postulate

Feynman's 1948 formulation [D20-B25] replaces the state-vector postulate with a sum over histories. The probability amplitude for a particle to go from \((\mathbf{x}_a,t_a)\) to \((\mathbf{x}_b,t_b)\) is
\[
K(\mathbf{x}_b,t_b;\mathbf{x}_a,t_a)=\int\mathcal{D}\mathbf{x}(t)\,e^{iS[\mathbf{x}(t)]/\hbar},
\]
where \(S[\mathbf{x}(t)]=\int_{t_a}^{t_b}L\,dt\) is the classical action and the integral is over *all* paths connecting the endpoints — the **path integral**. The amplitude is the sum of phase factors \(e^{iS/\hbar}\) over all possible histories, with paths of stationary action dominating by constructive interference (Level A [D20-B25]).

The connection to the Schrödinger equation is direct: the path integral satisfies the same propagator equation \(i\hbar\partial_t K=\hat H K\), and the wavefunction \(\psi(\mathbf{x},t)=\int K(\mathbf{x},t;\mathbf{x}',t_0)\psi(\mathbf{x}',t_0)d^3x'\) obeys the Schrödinger equation. The path integral is therefore not a different theory but a different *representation* of the same dynamics — the sum-over-histories formulation that makes the classical limit (stationary action) and the quantum corrections (fluctuations around classical paths) manifest (Level A [D20-B25, B36]).

### 10.2.2 The classical limit and the stationary-phase approximation

The path integral makes the classical limit transparent: in the limit \(\hbar\to0\), the phase \(S/\hbar\) varies rapidly, and only paths near the stationary point \(\delta S=0\) contribute significantly — recovering Hamilton's principle. The quantum corrections are fluctuations around the classical path, and the semiclassical approximation (WKB) is the systematic expansion in \(\hbar\) (→ §10.8) (Level B [D20-B25, B36]).

### 10.2.3 Path integrals in scattering and instantons

In scattering theory, the path integral gives the \(S\)-matrix directly as a sum over paths with the appropriate boundary conditions — the basis of the Feynman-diagram formulation of QFT (→ PHYS-D21). In quantum field theory, the path integral becomes the *definition* of the theory: the vacuum-to-vacuum amplitude is \(\int\mathcal{D}\phi\,e^{iS[\phi]/\hbar}\) over all field configurations, and Feynman diagrams are the perturbative expansion of this integral (Level B [D20-B25]; detailed → PHYS-D21).

## 10.3 Density Matrices and Mixed States

### 10.3.1 From pure to mixed states

The postulates of §5.1 describe *pure* states — states represented by a single vector \(|\psi\rangle\). But real systems are often in *mixed* states: the system is in one of several pure states with classical probabilities, not a quantum superposition. This happens when (a) the system is entangled with an environment we do not observe, (b) we have incomplete information about the preparation, or (c) the system is an ensemble (e.g., a beam of particles with a distribution of energies). The density matrix \(\hat\rho\) describes both cases uniformly: for a pure state \(|\psi\rangle\), \(\hat\rho=|\psi\rangle\langle\psi|\); for a mixed state, \(\hat\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|\) with probabilities \(p_i\) (Level A [D20-B15, B36]).

The density matrix has the properties \(\hat\rho^\dagger=\hat\rho\), \(\mathrm{Tr}\,\hat\rho=1\), and \(\hat\rho\ge0\) (positive semidefinite). Its eigenvalues \(\lambda_i\) are the probabilities of finding the system in the corresponding eigenstates. The **purity** \(\mathrm{Tr}\,\hat\rho^2\) distinguishes pure states (=1) from mixed states (<1), and the **von Neumann entropy** \(S=-\mathrm{Tr}(\hat\rho\ln\hat\rho)=-\sum_i\lambda_i\ln\lambda_i\) measures the degree of mixing — zero for pure states, maximal for the maximally mixed state \(\hat\rho=\hat I/d\) (Level A [D20-B15, B36]).

### 10.3.2 Reduced density matrices and entanglement

For a composite system \(AB\), the **reduced density matrix** of subsystem \(A\) is \(\hat\rho_A=\mathrm{Tr}_B\,\hat\rho_{AB}\), obtained by tracing out the unobserved degrees of freedom. If the total state is entangled, \(\hat\rho_A\) is mixed even though the total state is pure — the entanglement is precisely the loss of purity in the reduced description. The entanglement measures (entanglement entropy, concurrence, negativity) quantify this loss and are the foundation of quantum information theory (→ PHYS-D24) (Level B [D20-B15, B36]).

The density matrix also describes **open quantum systems** — systems interacting with an environment. The reduced dynamics is non-unitary (the environment causes decoherence), and the master equation (Lindblad equation) describes the evolution: \(d\hat\rho/dt=-\frac{i}{\hbar}[\hat H,\hat\rho]+\mathcal{L}[\hat\rho]\), where \(\mathcal{L}\) is the dissipative Lindblad superoperator. This is the rigorous framework for decoherence, dissipation, and quantum measurement — the physics that explains why quantum effects are fragile in macroscopic systems (→ PHYS-D25) (Level B [D20-B15, B36]).

**Worked Example 10.1 — Decoherence of a qubit.** A qubit initially in superposition \(|\psi\rangle=\frac{1}{\sqrt{2}}(|0\rangle+|1\rangle)\) interacts with an environment that measures its state. The reduced density matrix evolves from \(\hat\rho=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}\) (pure, with off-diagonal coherence) to \(\hat\rho=\frac12\begin{pmatrix}1&0\\0&1\end{pmatrix}\) (maximally mixed, no coherence) — the off-diagonal elements decay exponentially with rate \(\Gamma\), the decoherence rate. The von Neumann entropy increases from 0 to \(\ln 2\), quantifying the loss of quantum information to the environment. **Unit check:** \(\hat\rho\) dimensionless, eigenvalues probabilities; \(S=-\mathrm{Tr}\hat\rho\ln\hat\rho\) dimensionless (in nats) or in bits if log₂ used ✓. This simple example captures the essence of decoherence: quantum superpositions are fragile because the environment continuously "measures" the system, destroying coherence — the mechanism by which the quantum world becomes classical (Level B [D20-B15, B36]; interpretation → PHYS-D25).

**Figure 10.1** (textual description): Three-panel diagram. Left "Wigner's theorem": symmetry transformation → unitary/antiunitary operator → conserved quantities; SU(2) double cover of SO(3) shown as two-to-one mapping. Middle "Path integral": particle paths from (x_a,t_a) to (x_b,t_b), sum over all paths weighted by e^{iS/ħ}, classical path dominates by stationary phase. Right "Density matrix": pure state |ψ⟩⟨ψ| (rank-1) → mixed state Σp_i|ψ_i⟩⟨ψ_i| (full rank); reduced density matrix ρ_A=Tr_B ρ_AB showing entanglement as lost purity.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          10 IN PROGRESS
CURRENT CHAPTER:       Ch. 10 (Part 10 — Advanced & Specialized Topics)
COMPLETED SECTIONS:    Part 10 §10.1.1–10.1.4 (Wigner's theorem: symmetries
                       of transition probabilities → unitary/antiunitary
                       operators; continuous → self-adjoint generators via
                       Stone; SU(2) double cover of SO(3), half-integer
                       spin requires SU(2); selection rules from
                       representation theory; degeneracies = irrep
                       dimensions; induced representations →isospin/flavor);
                       Part 10 §10.2.1–10.2.3 (Feynman path integral
                       K=∫Dxe^{iS/ħ}, propagator satisfies Schrödinger eq,
                       classical limit via stationary phase, scattering
                       S-matrix, QFT definition →D21); Part 10 §10.3.1–10.3.2
                       (density matrix ρ=|ψ⟩⟨ψ| pure, ρ=Σp_i|ψ_i⟩⟨ψ_i|
                       mixed; Tr ρ=1, ρ≥0, purity Tr ρ², von Neumann
                       entropy S=−Tr ρ ln ρ; reduced density matrix
                       ρ_A=Tr_B ρ_AB, entanglement as lost purity →D24;
                       Lindblad master equation for open systems,
                       decoherence →D25)
IN PROGRESS SECTIONS:  Part 10 §10.4 (gauge invariance, Aharonov–Bohm,
                       Berry phase)
WORD COUNT:            This installment ~2,800; cumulative ~59,627
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: 2,981;
                       Inst-10: 2,357; Inst-11: 2,335; Inst-12: 2,992;
                       Inst-13: 1,904; Inst-14: ~2,800)
WORKED EXAMPLES:       Worked Example 10.1: qubit decoherence — ρ evolves
                       from pure (|0⟩+|1⟩)/√2 to maximally mixed, off-
                       diagonal decay rate Γ, entropy 0→ln2
FIGURES:               Fig 10.1 Wigner theorem + path integral + density
                       matrix three-panel diagram
IMPORTANT CONCEPTS ESTABLISHED: Wigner's theorem as rigorous foundation;
                       SU(2)/SO(3) double cover; selection rules from group
                       theory; path integral as sum over histories; classical
                       limit via stationary phase; density matrix for mixed
                       states; reduced density matrix and entanglement;
                       Lindblad equation for open systems
CROSS-REFERENCES CREATED: PHYS-D15 (quantum optics), PHYS-D18/D19
                       (atomic/molecular), PHYS-D21 (QFT, path integrals,
                       spin-statistics), PHYS-D22/D23 (nuclear/particle),
                       PHYS-D24 (entanglement, quantum info), PHYS-D25
                       (interpretation, decoherence), PHYS-D26/D42
                       (many-body, computation), PHYS-D44 (metrology),
                       PHYS-D49 (quantum chaos)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; numbering divergence continues
                       (TOC planned Part 10 in Inst-22–25; actual Inst-14+)
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-15.md — Part 10 §10.4:
                       gauge invariance (minimal coupling, Aharonov–Bohm
                       effect: phase ∮A·dl/ħ in field-free region,
                       Berry phase intro →D24/D15); §10.5 advanced time-
                       dependent methods (Dyson series, interaction picture
                       formalism); §10.6 relativistic extensions (KG/Dirac
                       revisited, Zitterbewegung, Foldy–Wouthuysen,
                       hole theory →D21); if scope permits §10.7 many-body
                       intro (second quantization statement →D21/D26).
```
