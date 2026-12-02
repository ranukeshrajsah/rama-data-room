---
id: qc-001
title: "Quantum Information Foundations"
domain: "Quantum Computing"
subdomain: "Quantum Information Theory"
abstract: "The mathematical and conceptual foundations of quantum information: Hilbert spaces, quantum states, superposition, measurement postulates, density operators, and the information-theoretic framework underlying quantum computation."
keywords: ["quantum information", "Hilbert space", "quantum state", "superposition", "measurement", "density operator", "qubit", "Born rule"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Nielsen, M.A. & Chuang, I.L. (2010). 'Quantum Computation and Quantum Information'. Cambridge University Press."
  - "Mermin, N.D. (2007). 'Quantum Computer Science: An Introduction'. Cambridge University Press."
  - "Wilde, M.M. (2013). 'Quantum Information Theory'. Cambridge University Press."
verification_status: "unverified_draft"
evidence_class: "mathematically_proven"
related: ["qc-002", "qc-003", "qc-004", "qc-007", "qc-008"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/38_QUANTUM_COMPUTING/01_quantum_information_foundations.md
document_type: document
last_reviewed: 2026-11-25
---

# Quantum Information Foundations

## 1. From Classical to Quantum Information

Classical information theory, founded by Shannon in 1948, treats information as bits — binary units that are either 0 or 1. Quantum information theory generalizes this framework by replacing bits with quantum bits (qubits), which can exist in superpositions of 0 and 1. This generalization is not merely quantitative but qualitative: quantum systems exhibit phenomena — superposition, entanglement, and interference — with no classical analogue, and these phenomena enable computational capabilities fundamentally beyond classical limits.

Quantum information theory provides the mathematical language for describing quantum states, transformations, and measurements. It is the foundation for quantum computing, quantum cryptography, and quantum communication.

## 2. Hilbert Spaces and Quantum States

### 2.1 The Mathematical Framework

Quantum mechanics describes physical systems using Hilbert spaces — complete inner-product vector spaces over the complex numbers. A quantum state is represented as a unit vector in a Hilbert space, or more generally as a density operator (positive semi-definite operator with trace 1).

For a single qubit, the Hilbert space is ℂ² (two-dimensional complex vector space). A general pure state is:

```
|ψ⟩ = α|0⟩ + β|1⟩
```

where |0⟩ = (1,0)ᵀ and |1⟩ = (0,1)ᵀ are orthonormal basis vectors, α and β are complex amplitudes satisfying |α|² + |β|² = 1.

The state can also be written in terms of angles:

```
|ψ⟩ = cos(θ/2)|0⟩ + e^(iφ)sin(θ/2)|1⟩
```

where θ ∈ [0,π] and φ ∈ [0,2π) parameterize the Bloch sphere.

### 2.2 Dirac Notation

Dirac notation (bra-ket notation) provides a compact representation:

- **Ket** |ψ⟩: column vector representing a quantum state.
- **Bra** ⟨ψ|: conjugate transpose (row vector).
- **Inner product** ⟨φ|ψ⟩: complex number measuring overlap.
- **Outer product** |ψ⟩⟨φ|: operator (matrix).

Examples:
- ⟨0|1⟩ = 0 (orthogonal states)
- ⟨0|0⟩ = 1 (normalized state)
- ⟨+|−⟩ = 0 where |±⟩ = (|0⟩ ± |1⟩)/√2

### 2.3 Superposition

A qubit in state α|0⟩ + β|1⟩ is in a superposition of |0⟩ and |1⟩. Unlike classical bits that are definitively 0 or 1, superposed qubits have amplitudes for both possibilities. Measurement collapses the superposition to a definite outcome with probability |α|² for 0 and |β|² for 1.

Superposition enables quantum parallelism: a quantum computer can process multiple states simultaneously, though extracting useful information requires clever algorithm design.

## 3. Composite Systems and Tensor Products

### 3.1 Tensor Product Structure

Composite quantum systems are described by tensor products of individual Hilbert spaces. For n qubits:

```
ℋ = ℂ² ⊗ ℂ² ⊗ ... ⊗ ℂ² = (ℂ²)ⁿ
```

A two-qubit state is:

```
|ψ⟩ = α|00⟩ + β|01⟩ + γ|10⟩ + δ|11⟩
```

where |00⟩ = |0⟩⊗|0⟩, etc. The state space dimension grows exponentially: n qubits require 2ⁿ complex amplitudes.

### 3.2 Product States vs Entangled States

A state is a **product state** if it can be written as:

```
|ψ⟩ = |ψ₁⟩ ⊗ |ψ₂⟩ ⊗ ... ⊗ |ψₙ⟩
```

Otherwise, it is **entangled**. Entanglement is a uniquely quantum phenomenon where qubits share correlations stronger than any classical system can exhibit.

Example of entangled state (Bell state):

```
|Φ⁺⟩ = (|00⟩ + |11⟩)/√2
```

This state cannot be written as a product of individual qubit states. Measuring one qubit immediately determines the other, regardless of distance.

## 4. Measurement

### 4.1 The Measurement Postulate

Measurement is the process by which quantum states are converted to classical outcomes. For a state |ψ⟩ measured in basis {|mᵢ⟩}:

1. **Probability**: Outcome i occurs with probability pᵢ = |⟨mᵢ|ψ⟩|².
2. **State collapse**: After measurement, the state collapses to |mᵢ⟩.
3. **Expectation value**: ⟨A⟩ = ⟨ψ|A|ψ⟩ for observable A.

### 4.2 Born Rule

The Born rule states that the probability of measuring outcome i is the squared magnitude of the amplitude:

```
pᵢ = |⟨mᵢ|ψ⟩|²
```

This rule connects quantum amplitudes to observable probabilities.

### 4.3 Projective Measurement

Projective measurement uses a set of orthogonal projectors {Pᵢ} that sum to identity. The probability of outcome i is Tr(Pᵢρ) for density matrix ρ, and the post-measurement state is PᵢρPᵢ/Tr(Pᵢρ).

### 4.4 POVM (Positive Operator-Valued Measure)

Generalized measurements use POVM elements {Eᵢ} that are positive semi-definite and sum to identity. POVMs can implement measurements that are not possible with projective measurements, such as unambiguous state discrimination.

## 5. Density Operators

### 5.1 Mixed States

When a quantum system is in a probabilistic mixture of pure states, it is described by a density operator:

```
ρ = Σᵢ pᵢ |ψᵢ⟩⟨ψᵢ|
```

where pᵢ are probabilities and |ψᵢ⟩ are pure states. The density operator is positive semi-definite with trace 1.

### 5.2 Pure vs Mixed States

- **Pure state**: ρ = |ψ⟩⟨ψ|, Tr(ρ²) = 1.
- **Mixed state**: Tr(ρ²) < 1, representing classical uncertainty about the quantum state.

### 5.3 Bloch Sphere Representation

Single-qubit density operators can be represented as points in the Bloch sphere:

```
ρ = (I + r·σ)/2
```

where r is a vector with |r| ≤ 1 and σ = (σₓ, σᵧ, σ_z) are Pauli matrices. Pure states lie on the surface (|r| = 1); mixed states are inside.

## 6. Quantum Operations

### 6.1 Unitary Evolution

Closed quantum systems evolve unitarily:

```
|ψ(t)⟩ = U(t)|ψ(0)⟩
```

where U is a unitary operator (U†U = I). Unitary evolution is reversible and preserves information.

### 6.2 Quantum Channels

Open quantum systems interact with the environment, leading to non-unitary evolution. Quantum channels describe these processes:

- **Completely positive trace-preserving (CPTP) maps**: General quantum operations.
- **Kraus representation**: E(ρ) = Σᵢ KᵢρKᵢ† where Σᵢ Kᵢ†Kᵢ = I.

### 6.3 No-Cloning Theorem

The no-cloning theorem states that it is impossible to create an identical copy of an unknown quantum state. This is a fundamental limitation with implications for quantum communication and computing.

Proof sketch: If cloning were possible, U|ψ⟩|0⟩ = |ψ⟩|ψ⟩ for all |ψ⟩. Taking |ψ⟩ = |0⟩ and |ψ⟩ = |1⟩ gives U|0⟩|0⟩ = |0⟩|0⟩ and U|1⟩|0⟩ = |1⟩|1⟩. By linearity, U(|0⟩+|1⟩)|0⟩ = (|0⟩+|1⟩)(|0⟩+|1⟩)/√2, but also U(|0⟩+|1⟩)|0⟩ = (|0⟩|0⟩ + |1⟩|1⟩)/√2 by linearity. These are different, contradiction.

## 7. Entanglement

### 7.1 Entanglement Measures

Entanglement is quantified by various measures:

- **Entropy of entanglement**: S(ρ_A) = -Tr(ρ_A log ρ_A) where ρ_A is reduced density matrix.
- **Concurrence**: For two-qubit states, C = max(0, λ₁ - λ₂ - λ₃ - λ₄).
- **Negativity**: Based on partial transpose of density matrix.

### 7.2 Bell Inequalities

Bell inequalities provide classical bounds on correlations. Quantum mechanics violates these inequalities, demonstrating that quantum correlations are fundamentally non-classical. The CHSH inequality is the most commonly tested:

```
|⟨A₁B₁⟩ + ⟨A₁B₂⟩ + ⟨A₂B₁⟩ - ⟨A₂B₂⟩| ≤ 2 (classical)
```

Quantum mechanics allows up to 2√2 (Tsirelson bound).

## 8. Quantum Information Tasks

### 8.1 Quantum Teleportation

Transmits an unknown quantum state using entanglement and classical communication. Requires a shared Bell pair and 2 classical bits. Fidelity can reach 100% in ideal conditions.

### 8.2 Superdense Coding

Transmits 2 classical bits using 1 qubit and shared entanglement.

### 8.3 Quantum Key Distribution (QKD)

Uses quantum mechanics for secure key exchange. BB84 and E91 protocols exploit the no-cloning theorem and measurement disturbance.

## 9. Summary

Quantum information foundations provide the mathematical framework for quantum computation. Hilbert spaces, quantum states, superposition, measurement, and entanglement are the fundamental concepts. The exponential growth of state space (2ⁿ for n qubits) enables quantum parallelism, while measurement collapse and the no-cloning theorem impose fundamental constraints. Density operators handle mixed states and open systems, and quantum channels describe noisy evolution. These foundations underpin all quantum algorithms, error correction, and quantum technologies.

## 10. The Postulates of Quantum Mechanics — Formal Statement

The entire framework described above can be condensed into four postulates, the standard formulation used in quantum information theory (Nielsen & Chuang, Wilde). Stating them precisely makes clear exactly which parts are axiomatic and which are derived theorems.

**Postulate 1 (State space).** The state of a closed quantum system is described by a unit vector |ψ⟩ in a complex Hilbert space ℋ, or equivalently by a density operator ρ on ℋ with Tr(ρ) = 1 and ρ ⪰ 0. Composite systems are described by tensor products of the constituent Hilbert spaces: ℋ_AB = ℋ_A ⊗ ℋ_B.

**Postulate 2 (Evolution).** The state of a closed system evolves according to the Schrödinger equation d|ψ⟩/dt = −(i/ℏ)H|ψ⟩, whose solution is |ψ(t)⟩ = U(t)|ψ(0)⟩ with U(t) = exp(−iHt/ℏ). Because H is Hermitian, U(t) is unitary: U†U = I. Unitarity is what makes quantum evolution reversible and norm-preserving.

**Postulate 3 (Measurement).** A measurement is described by a set of measurement operators {M_m} (positive semi-definite operators, possibly POVM elements) satisfying Σ_m M_m†M_m = I. The probability of outcome m is p(m) = ⟨ψ|M_m†M_m|ψ⟩, and the post-measurement state is |ψ_m⟩ = M_m|ψ⟩/√p(m). For projective measurement with orthonormal projectors P_m, this reduces to the familiar Born rule p(m) = ⟨ψ|P_m|ψ⟩ and collapse onto the measured eigenstate. The expectation value of an observable A (a Hermitian operator) is ⟨A⟩ = ⟨ψ|A|ψ⟩ = Σ_m m·p(m) when A|ψ_m⟩ = m|ψ_m⟩.

**Postulate 4 (Composite systems).** The state space of a composite system is the tensor product of the state spaces of its components. This single postulate is responsible for entanglement: the tensor product space contains states (like the Bell states) that have no classical analogue and cannot be factorized into independent subsystem states.

Two consequences deserve emphasis. First, unitarity (Postulate 2) combined with linearity makes quantum evolution an isometry on state space — it can rotate and interfere amplitudes but never create or destroy norm. Second, measurement (Postulate 3) is the only non-unitary, non-deterministic element of the theory, and it is precisely this discontinuity that converts quantum superposition into classical information.

## 11. Density Matrices: Formal Properties and Worked Examples

### 11.1 Why Density Operators Are Needed

A pure state |ψ⟩ gives a complete description of a quantum system only when the system is isolated and known exactly. In practice, a system may be (a) entangled with another system we do not observe, or (b) known only probabilistically — we know it is in state |ψ₁⟩ with probability p₁, |ψ₂⟩ with probability p₂, and so on. Both situations are captured by the density operator ρ = Σᵢ pᵢ |ψᵢ⟩⟨ψᵢ|.

### 11.2 Formal Properties

A valid density operator satisfies:

1. **Hermiticity**: ρ = ρ†.
2. **Positive semi-definiteness**: ⟨φ|ρ|φ⟩ ≥ 0 for all |φ⟩; equivalently all eigenvalues λᵢ ≥ 0.
3. **Unit trace**: Tr(ρ) = 1.

The eigenvalues λᵢ of ρ form a probability distribution — they are the probabilities of finding the system in the corresponding eigenstates. This gives a clean diagnostic: a state is pure iff ρ² = ρ (equivalently Tr(ρ²) = 1), and mixed otherwise. The quantity Tr(ρ²) = Σᵢ λᵢ² is called the **purity**; it equals 1 for pure states and 1/d for the maximally mixed state I/d on a d-dimensional space.

### 11.3 Worked Example: Two Ways to Get the Same Density Matrix

Consider a single qubit. Ensemble A prepares |0⟩ with probability 1/2 and |1⟩ with probability 1/2. Ensemble B prepares |+⟩ = (|0⟩+|1⟩)/√2 with probability 1/2 and |−⟩ = (|0⟩−|1⟩)/√2 with probability 1/2. The two ensembles are physically indistinguishable:

```
ρ_A = (1/2)|0⟩⟨0| + (1/2)|1⟩⟨1| = (1/2)I
ρ_B = (1/2)|+⟩⟨+| + (1/2)|−⟩⟨−| = (1/2)I
```

Both equal I/2, the maximally mixed state, with purity 1/2. This illustrates a deep point: density matrices describe *preparation procedures*, not ontological states, and many different ensembles give the same ρ. No measurement can distinguish ρ_A from ρ_B — this is the operational content of the density operator formalism.

### 11.4 Partial Trace: Deriving the Reduced State of a Bell Pair

Take |Φ⁺⟩ = (|00⟩ + |11⟩)/√2 shared between Alice and Bob. The joint density matrix is ρ_AB = |Φ⁺⟩⟨Φ⁺|. Alice's reduced state is obtained by tracing out Bob's subsystem:

```
ρ_A = Tr_B(ρ_AB) = Σⱼ (I ⊗ ⟨j|) ρ_AB (I ⊗ |j⟩)
```

Computing the four terms with j ∈ {0,1}: only the diagonal contributions survive, giving

```
ρ_A = (1/2)|0⟩⟨0| + (1/2)|1⟩⟨1| = I/2
```

Alice's qubit is maximally mixed — she has zero information about her own qubit, yet her outcomes are perfectly correlated with Bob's. This is the mathematical signature of entanglement: locally each party sees noise, globally the pair is pure. The entropy S(ρ_A) = log 2 = 1 bit quantifies the entanglement, since for a pure bipartite state the entanglement entropy of one side equals that of the other and equals the von Neumann entropy of either reduced state.

## 12. The No-Cloning Theorem — Complete Proof

**Theorem (No-Cloning).** There is no unitary operator U and fixed state |s⟩ such that U|ψ⟩|s⟩ = |ψ⟩|ψ⟩ for all |ψ⟩ ∈ ℂ².

**Proof.** Suppose such a U and |s⟩ existed. Apply the cloning property to two orthogonal basis states |0⟩ and |1⟩:

```
U|0⟩|s⟩ = |0⟩|0⟩
U|1⟩|s⟩ = |1⟩|1⟩
```

Now consider the superposition |+⟩ = (|0⟩ + |1⟩)/√2. By linearity of U:

```
U|+⟩|s⟩ = (1/√2)(U|0⟩|s⟩ + U|1⟩|s⟩) = (|00⟩ + |11⟩)/√2
```

But the cloning property demands U|+⟩|s⟩ = |+⟩|+⟩ = (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2. The two results differ: (|00⟩ + |11⟩)/√2 ≠ (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2. Contradiction. Hence no such U exists. ∎

The proof relies on two ingredients: linearity (superpositions evolve into superpositions of evolved states) and the requirement that cloning work for *all* inputs, including superpositions. A weaker version — the **no-broadcasting theorem** — extends this to mixed states: two parties sharing an unknown mixed state cannot both obtain a copy while preserving all measurement statistics.

## 13. Classical vs Quantum Information: Comparison

| Aspect | Classical bit | Qubit |
|---|---|---|
| State space | {0,1} — two points | Unit sphere in ℂ² — continuum |
| Superposition | None | α|0⟩ + β|1⟩ |
| Measurement | Non-disturbing read | Collapses state probabilistically |
| Copying | Trivial (fan-out) | Forbidden (no-cloning) |
| Composite state space | Cartesian product, size 2ⁿ | Tensor product, dimension 2ⁿ |
| Correlations | Bounded by Bell/CHSH inequalities | Violates CHSH up to 2√2 |
| Reversibility | Gates need not be reversible | All evolution unitary/reversible |
| Information capacity | 1 bit | Holevo bound: n qubits carry ≤ n classical bits |

The last row deserves care: although n qubits live in a 2ⁿ-dimensional space, Holevo's theorem proves that at most n classical bits of accessible information can be extracted, even with entanglement assistance (superdense coding achieves exactly 2 bits per qubit only when entanglement is pre-shared). The exponential state space is a *computational* resource — it enables interference patterns — not a communication resource.

## 14. Exercises

1. Verify that ρ = |+⟩⟨+| is pure: compute Tr(ρ²) and ρ² explicitly.
2. Compute the reduced density matrix of Bob for |Φ⁺⟩ and show it equals I/2 by the same partial-trace calculation.
3. Show that |Ψ⁺⟩ = (|01⟩+|10⟩)/√2 also gives maximally mixed reduced states, and compute its entanglement entropy.
4. Prove the no-cloning theorem for a general d-dimensional system, or show where the qubit proof fails to generalize verbatim.
5. Given ρ = (3/4)|0⟩⟨0| + (1/4)|1⟩⟨1|, find its eigenvalues, purity, and von Neumann entropy S(ρ) = −Σλᵢ log λᵢ.
6. Show that any convex combination ρ = p|0⟩⟨0| + (1−p)|+⟩⟨+| can also be written as a mixture of two *orthogonal* pure states, and find which ones.

## 15. Further Reading

- Nielsen & Chuang (2010), Chapters 2–3: the standard reference for density operators, measurement, and the postulates.
- Wilde (2013), *Quantum Information Theory*: rigorous treatment of channels, capacities, and entanglement measures.
- Preskill's lecture notes (Chapter 2–3): freely available, excellent on the density-operator and channel formalism.

## 16. Additional Worked Examples

### 16.1 Computing an Expectation Value from a Density Matrix

Let ρ = (1/3)|0⟩⟨0| + (2/3)|+⟩⟨+| and compute ⟨Z⟩. First write |+⟩⟨+| = (1/2)[[1,1],[1,1]] and |0⟩⟨0| = [[1,0],[0,0]]. Then

```
ρ = (1/3)[[1,0],[0,0]] + (2/3)(1/2)[[1,1],[1,1]]
  = [[1/3 + 1/3, 1/3], [1/3, 1/3]]
  = [[2/3, 1/3], [1/3, 1/3]]
```

⟨Z⟩ = Tr(Zρ) = ρ₀₀ − ρ₁₁ = 2/3 − 1/3 = 1/3. Sanity check via ensemble interpretation: with probability 1/3 the state is |0⟩ (⟨Z⟩ = +1), with probability 2/3 it is |+⟩ (⟨Z⟩ = 0). Weighted average: (1/3)(1) + (2/3)(0) = 1/3. ✓ The density-matrix and ensemble pictures always agree — that agreement is the consistency condition that defines what ρ means.

### 16.2 Entanglement Entropy of a Non-Maximally Entangled State

Take |ψ⟩ = √0.8|00⟩ + √0.2|11⟩. Schmidt coefficients are √0.8 and √0.2, so the reduced state on either side is ρ_A = 0.8|0⟩⟨0| + 0.2|1⟩⟨1| with eigenvalues {0.8, 0.2}. Entanglement entropy:

```
S = −0.8 log₂0.8 − 0.2 log₂0.2 ≈ 0.8(0.322) + 0.2(2.322) ≈ 0.258 + 0.464 = 0.722 bits
```

Less than 1 bit — partially entangled. Only the Bell states (equal Schmidt coefficients 1/√2, 1/√2) achieve the maximum S = 1 bit for two qubits. The entropy is zero iff the state is a product state — a clean diagnostic.

### 16.3 Schmidt Decomposition — Worked Example

Any bipartite pure state |ψ⟩ = Σᵢⱼ cᵢⱼ|i⟩|j⟩ has a Schmidt decomposition |ψ⟩ = Σₖ λₖ|aₖ⟩|bₖ⟩ where λₖ > 0, Σλₖ² = 1, and {|aₖ⟩}, {|bₖ⟩} are orthonormal sets. To find it: form the matrix M with entries cᵢⱼ, compute its singular value decomposition M = UΣV†; the singular values are λₖ, columns of U are |aₖ⟩, columns of V* are |bₖ⟩.

Example: |ψ⟩ = (|00⟩ + |01⟩ + |10⟩ − |11⟩)/2. Write |ψ⟩ = Σᵢⱼ Mᵢⱼ|i⟩|j⟩ with amplitude matrix M = (1/2)[[1,1],[1,−1]]. The matrix c = [[1,1],[1,−1]] satisfies c c† = 2I, so c = √2·(unitary); hence M = c/2 has singular values {1/√2, 1/√2}. These are the Schmidt coefficients λₖ, and indeed Σλₖ² = 1 — the state is normalized, as required. The Schmidt decomposition therefore has two equal terms: the state is maximally entangled and locally equivalent to a Bell state (it can be rewritten as (|0⟩|+⟩ + |1⟩|−⟩)/√2 up to local unitaries). This example also illustrates the general recipe: form the amplitude matrix, take its singular value decomposition M = UΣV†; the singular values σₖ are the Schmidt coefficients, the columns of U give the left Schmidt vectors, and the conjugated columns of V give the right ones.

### 16.4 A Note on Conventions

Different texts use different conventions for R_y, R_z, and phase gates (e^{iθ} vs e^{−iθ}, factor-of-2 differences in rotation angles). When reading multiple sources, always verify a gate's action on |0⟩ and |1⟩ before trusting formulas — a sign error in a phase gate silently corrupts interference patterns.

## 17. Glossary of Core Terms

- **Amplitude**: complex coefficient αᵢ in a superposition; probabilities are |αᵢ|².
- **Bra-ket**: Dirac notation; ⟨ψ| is the conjugate transpose of |ψ⟩.
- **Computation basis**: {|0⟩, |1⟩} for a qubit; the basis in which measurement outcomes are labeled 0/1.
- **Density operator**: ρ = Σ pᵢ|ψᵢ⟩⟨ψᵢ|; describes pure and mixed states uniformly.
- **Entanglement**: non-factorizable correlations between subsystems; quantified by entropy of entanglement for pure bipartite states.
- **Kraus operators**: {Kᵢ} with E(ρ) = Σ KᵢρKᵢ†, ΣKᵢ†Kᵢ = I; represent quantum channels.
- **Partial trace**: Tr_B(ρ_AB) = Σⱼ(I⊗⟨j|)ρ_AB(I⊗|j|) — extracts a subsystem's reduced state.
- **Purity**: Tr(ρ²); =1 iff pure.
- **Schmidt decomposition**: |ψ⟩ = Σλₖ|aₖbₖ⟩; the canonical form of a bipartite state.
- **Stabilizer**: Pauli operator P with P|ψ⟩ = |ψ⟩ for all codewords; defines QEC codes.
- **Tensor product**: ⊗; the composition rule for composite quantum systems.
- **Unitary**: U with U†U = I; preserves inner products and norms.
- **Von Neumann entropy**: S(ρ) = −Tr(ρ log ρ); generalizes Shannon entropy to quantum states.
