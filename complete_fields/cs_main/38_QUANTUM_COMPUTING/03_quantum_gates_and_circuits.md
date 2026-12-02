---
id: qc-003
title: "Quantum Gates and Quantum Circuits"
domain: "Quantum Computing"
subdomain: "Quantum Operations"
abstract: "The building blocks of quantum computation: universal gate sets, single-qubit and multi-qubit gates, quantum circuit models, gate decomposition, and the universality of quantum computation."
keywords: ["quantum gate", "quantum circuit", "universal gate set", "Pauli gates", "Hadamard", "CNOT", "Toffoli", "universality", "gate decomposition"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Nielsen & Chuang (2010). 'Quantum Computation and Quantum Information'."
  - "Barenco et al. (1995). 'Elementary gates for quantum computation'. Physical Review A."
  - "Qiskit, Cirq, and Pennylane documentation."
verification_status: "unverified_draft"
evidence_class: "mathematically_proven"
related: ["qc-001", "qc-002", "qc-005", "qc-006", "qc-007"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/38_QUANTUM_COMPUTING/03_quantum_gates_and_circuits.md
document_type: document
last_reviewed: 2026-11-25
---

# Quantum Gates and Quantum Circuits















## 1. Quantum Gates as Unitary Operations

Quantum gates are unitary operations that transform quantum states. Unlike classical logic gates that operate on bits, quantum gates operate on qubits and can create superpositions and entanglement. A quantum gate is represented by a unitary matrix U satisfying U†U = I.

Quantum circuits are compositions of quantum gates applied to qubits. The circuit model is the most common abstraction for quantum computation, analogous to classical circuit diagrams but with quantum gates.

## 2. Single-Qubit Gates

### 2.1 Pauli Gates

The Pauli gates are fundamental single-qubit operations:

- **X gate** (NOT): |0⟩ → |1⟩, |1⟩ → |0⟩. Matrix: [[0,1],[1,0]]
- **Y gate**: |0⟩ → i|1⟩, |1⟩ → -i|0⟩. Matrix: [[0,-i],[i,0]]
- **Z gate** (Phase flip): |0⟩ → |0⟩, |1⟩ → -|1⟩. Matrix: [[1,0],[0,-1]]

Pauli gates correspond to 180° rotations about the x, y, z axes on the Bloch sphere.

### 2.2 Hadamard Gate

The Hadamard gate creates equal superposition:

```
H = (1/√2)[[1,1],[1,-1]]
```

- H|0⟩ = |+⟩ = (|0⟩ + |1⟩)/√2
- H|1⟩ = |−⟩ = (|0⟩ − |1⟩)/√2
- H|+⟩ = |0⟩
- H|−⟩ = |1⟩

The Hadamard gate is self-inverse (H² = I) and is essential for creating superposition.

### 2.3 Phase Gates

- **S gate** (√Z): Phase of π/2. S|0⟩ = |0⟩, S|1⟩ = i|1⟩.
- **T gate** (π/8): Phase of π/4. T|0⟩ = |0⟩, T|1⟩ = e^(iπ/4)|1⟩.

Phase gates are crucial for quantum algorithms requiring phase manipulation.

![Empirical scaling: O(n) vs O(n log n) vs O(n²) timings](assets/big_o.png) <!-- asset:cs_main-big_o.png -->

![Sorting algorithm timing comparison (simulated)](assets/sort_scaling.png) <!-- asset:cs_main-sort_scaling.png -->

### 2.4 Rotation Gates

General rotations about Bloch sphere axes:

- **R_x(θ)**: Rotation about x-axis by angle θ.
- **R_y(θ)**: Rotation about y-axis by angle θ.
- **R_z(φ)**: Rotation about z-axis by angle φ (phase rotation).

These gates can prepare arbitrary single-qubit states.

## 3. Two-Qubit Gates

### 3.1 CNOT (Controlled-NOT)

The CNOT gate flips the target qubit if the control qubit is |1⟩:

```
CNOT = [[1,0,0,0],
        [0,1,0,0],
        [0,0,0,1],
        [0,0,1,0]]
```

- |00⟩ → |00⟩
- |01⟩ → |01⟩
- |10⟩ → |11⟩
- |11⟩ → |10⟩

CNOT is the most common two-qubit entangling gate.

### 3.2 CZ (Controlled-Z)

The CZ gate applies a phase flip to the target if control is |1⟩:

```
CZ = [[1,0,0,0],
      [0,1,0,0],
      [0,0,1,0],
      [0,0,0,-1]]
```

CZ is symmetric (control and target interchangeable) and is native to many superconducting architectures.

### 3.3 SWAP Gate

The SWAP gate exchanges two qubit states:

```
SWAP|ψ₁ψ₂⟩ = |ψ₂ψ₁⟩
```

SWAP is useful for qubit routing in constrained architectures.

## 4. Three-Qubit Gates

### 4.1 Toffoli Gate

The Toffoli gate is a controlled-controlled-NOT:

```
CCNOT|a,b,c⟩ = |a,b,c⊕ab⟩
```

The Toffoli gate is universal for classical computation and is essential for reversible classical logic.

### 4.2 Fredkin Gate

The Fredkin gate is a controlled-SWAP:

```
Fredkin|a,b,c⟩ = |a⟩ ⊗ (SWAP^{a} applied to |bc⟩)
```

## 5. Universal Gate Sets

A gate set is **universal** if any unitary operation can be approximated to arbitrary precision using gates from the set.

### 5.1 Common Universal Sets

- **{H, T, CNOT}**: Clifford+T gates, used in fault-tolerant quantum computing.
- **{H, S, T, CNOT}**: Extended Clifford+T set.
- **{R_x, R_y, R_z, CNOT}**: Continuous gate set for variational algorithms.
- **{Toffoli, Hadamard}**: Classical-reversible gates.

### 5.2 Solovay-Kitaev Theorem

Any single-qubit unitary can be approximated to accuracy ε using O(log^c(1/ε)) gates from a universal set. This enables efficient gate decomposition.

### 5.3 Clifford Gates

Clifford gates (Hadamard, S, CNOT) can be efficiently simulated classically (Gottesman-Knill theorem). Universal quantum computation requires non-Clifford gates (e.g., T gate) for quantum advantage.

## 6. Gate Decomposition

### 6.1 Single-Qubit Decomposition

Any single-qubit unitary can be decomposed as:

```
U = e^(iα) R_z(β) R_y(γ) R_z(δ)
```

This requires at most 3 rotation gates.

### 6.2 Two-Qubit Decomposition

Any two-qubit unitary can be decomposed into at most 3 CNOT gates and single-qubit rotations (Kraus-Cirac decomposition).

### 6.3 Multi-Qubit Decomposition

Large unitaries are decomposed recursively using CNOT and single-qubit gates. The number of gates scales exponentially with qubit count for arbitrary unitaries, but structured unitaries (e.g., sparse matrices) can be more efficient.

## 7. Quantum Circuit Model

### 7.1 Circuit Representation

Quantum circuits are typically drawn with:
- **Qubit wires**: Horizontal lines representing qubits.
- **Gates**: Boxes or symbols on wires representing operations.
- **Measurements**: Meter symbols at the end.

Example: Bell state preparation

```
|0⟩ ──[H]──●──  →  (|00⟩ + |11⟩)/√2
|0⟩ ───────[X]──
```

### 7.2 Circuit Depth and Complexity

- **Circuit depth**: Longest path from input to output, determines execution time.
- **Gate count**: Total number of gates, affects error accumulation.
- **Connectivity**: Physical qubit layout constrains which gates can be applied.

### 7.3 Transpilation

Transpilation converts logical circuits to hardware-native gates:

1. **Decompose**: Break gates into native gate set.
2. **Optimize**: Cancel redundant gates, merge rotations.
3. **Route**: Map logical qubits to physical qubits, insert SWAP gates.

## 8. Parameterized Quantum Circuits

Parameterized quantum circuits (PQCs) have gates with tunable parameters:

```
U(θ) = ∏ᵢ R(θᵢ)
```

PQCs are used in variational quantum algorithms (VQE, QAOA) where parameters are optimized classically.

## 9. Quantum Circuit Optimization

- **Gate cancellation**: Remove consecutive inverse gates.
- **Commutation**: Reorder commuting gates.
- **Template matching**: Replace gate sequences with optimized templates.
- **Synthesis**: Generate optimal circuits for specific unitaries.

## 10. Summary

Quantum gates are unitary operations that transform quantum states, with single-qubit gates (Pauli, Hadamard, rotations) and multi-qubit gates (CNOT, CZ, Toffoli) forming the building blocks. Universal gate sets enable arbitrary quantum computation, with the Solovay-Kitaev theorem guaranteeing efficient approximation. Quantum circuits provide a graphical model for quantum algorithms, while transpilation maps logical circuits to physical hardware. Parameterized quantum circuits enable hybrid quantum-classical algorithms, and circuit optimization reduces resource requirements. Understanding gate sets, decomposition, and circuit models is essential for quantum algorithm design and implementation.

## 11. Gate Algebra: Commutation, Inverses, and Identities

### 11.1 Commutation Relations

Whether two gates commute determines whether their order matters. Key facts:

- Pauli matrices satisfy XZ = −ZX, XY = iZ, YZ = iX (cyclic). Each pair anticommutes up to a phase.
- H does not commute with X, Y, or Z individually, but HXH = Z, HZH = X, HYH = −Y — conjugation by H swaps the x and z axes and flips y. This is the algebraic reason H|0⟩ = |+⟩ and H|+⟩ = |0⟩.
- CNOT conjugation rules: CX(X⊗I)CX = X⊗X, CX(I⊗X)CX = I⊗X, CX(Z⊗I)CX = Z⊗I, CX(I⊗Z)CX = Z⊗Z. In words: a bit-flip on either qubit propagates forward through CNOT as bit-flips on both; a phase-flip on the target propagates backward as a phase-flip on the control. These propagation rules are the engine of stabilizer simulation.
- S = diag(1, i): SX S† = Y (up to phase), SZ S† = Z. T does not preserve the Pauli group — T X T† is not a Pauli operator — which is exactly why T is non-Clifford and enables universality.

### 11.2 Circuit Identities

Frequently used rewrite rules (all verifiable by matrix multiplication):

- CNOT = (I⊗H)·CZ·(I⊗H): the two entangling gates are locally equivalent.
- SWAP = CNOT(a→b)·CNOT(b→a)·CNOT(a→b) — three CNOTs implement a swap.
- Toffoli = H(target)·CNOT(control2→target)·T†(target)·CNOT(control1→target)·T(target)·CNOT(control2→target)·T†(target)·CNOT(control1→target)·H(target)·T(control1)·T(control2)·CNOT(control1→control2)·H(target)·T†(target)·CNOT(control1→control2): the standard 6-CNOT decomposition of Toffoli using only {H, T, CNOT}. (A well-known decomposition; exact gate counts vary slightly by convention.)
- Any controlled-U with U = A·X·B·X·C (where ABC = I) decomposes into two CNOTs and single-qubit gates — the general controlled-unitary construction.

### 11.3 Why CNOT Is Special Among Two-Qubit Gates

Of all two-qubit gates, CNOT is the unique (up to local unitaries) gate that can create entanglement from product states — every other two-qubit gate is either locally equivalent to CNOT or is a product of single-qubit gates. The entangling power of CNOT can be seen directly: CNOT|+⟩|0⟩ = (|00⟩+|11⟩)/√2. A gate set with only single-qubit gates and any gate locally equivalent to CNOT is therefore universal for quantum computation. This is the reason CNOT (or CZ) appears in essentially every universal gate set.

## 12. Solovay-Kitaev and Gate Synthesis — Details

### 12.1 The Theorem, Stated Precisely

**Solovay-Kitaev theorem.** Let G be a finite gate set that is (a) universal — generates a dense subgroup of SU(2) — and (b) contains its own inverses. Then for any single-qubit unitary U and any ε > 0, there exists a sequence of O(log^c(1/ε)) gates from G approximating U to operator-norm distance ε, for some constant c (commonly cited as c ≈ 3.97 in the original analysis, improved in later work).

Two conditions matter. Density: the gate set must be able to reach *every* point of SU(2) arbitrarily closely — {H, T} alone is not dense because it only generates Clifford+T rotations at angles that are multiples of π/4 combined with the Hadamard's irrational rotation; the actual requirement is that the set generates a group dense in SU(2), which {H, T} does satisfy since T provides a π/4 phase and H provides rotations by irrational multiples of π about tilted axes. Inverses: needed so the approximation algorithm can move freely in the group.

### 12.2 Proof Sketch

The proof has three stages:

1. **Approximate to constant accuracy.** Because G is dense, some fixed-length word w approximates U to within a constant ε₀ < 1 (say, within distance 1/2 in operator norm). This is a finite search.
2. **Commutator trick (group contraction).** If A and B are two approximations each within ε of target unitaries, their commutator [A,B] = ABA⁻¹B⁻¹ approximates the identity to within O(ε²) — errors multiply rather than add. Commutators of nearby group elements produce much better approximations of the identity.
3. **Bootstrap.** Repeatedly take commutators to get approximations of the identity to accuracy ε₀, ε₀², ε₀⁴, ... (doubly-exponentially good). Multiplying these fine corrections onto the stage-1 approximation yields ε-accuracy with gate count O(log(1/ε)) per stage and O(log log(1/ε)) stages — total O(log^c(1/ε)).

### 12.3 Practical Consequences

- Clifford+T is the workhorse of fault-tolerant compilation: T gates are distilled into high-fidelity "magic states" (see QEC chapter), then arbitrary rotations are synthesized to ε-precision with O(log^c(1/ε)) T-count.
- Modern compilers (e.g., gridsynth, Ross–Selinger algorithm) achieve better T-counts than naive Solovay–Kitaev by exploiting number-theoretic structure — T-count optimization is an active research area because T gates dominate fault-tolerant cost.
- The theorem applies per-qubit; multi-qubit synthesis (KAK decomposition) handles two-qubit unitaries with at most 3 CNOTs plus single-qubit rotations.

## 13. Transpilation and Hardware-Native Gates — Expanded

### 13.1 The Transpilation Pipeline

```
Logical circuit (algorithm gates)
   → Decompose into universal set {H, S, T, CNOT}
   → Optimize (cancel inverse pairs, commute gates, merge rotations)
   → Map logical → physical qubits (initial placement + routing)
   → Insert SWAPs for non-adjacent two-qubit gates
   → Decompose into hardware-native gates (e.g., √iSWAP, CZ, Rz(θ)XY(β))
   → Schedule respecting parallelism and crosstalk constraints
```

### 13.2 Native Gate Sets in Practice

- **Superconducting (IBM, Google)**: CZ or iSWAP-family two-qubit gates, single-qubit rotations Rz(θ) and √X. Google's Sycamore uses √iSWAP†; IBM uses echoed cross-resonance implementing CNOT-equivalent gates.
- **Trapped ions**: Mølmer–Sørensen XX(θ) gates are native — they can implement arbitrary two-qubit entangling operations with a single pulse, and all-to-all connectivity means no SWAP overhead.
- **Photonic**: measurement-induced entangling gates (fusion gates) and linear-optical networks; two-qubit gates are probabilistic, so cluster-state or fusion-based architectures dominate.
- **Neutral atoms**: Rydberg blockade gives CZ-like gates on reconfigurable geometries.

### 13.3 Routing Cost

On a 2D nearest-neighbor grid (e.g., heavy-hex for IBM), arbitrary logical circuits need SWAP insertion. Routing is an NP-hard problem in general; heuristic mappers (SABRE, lookahead routers) typically add O(depth × √n) SWAP overhead for grid topologies. This is why connectivity is a first-order hardware metric alongside fidelity and coherence.

## 14. Parameterized Quantum Circuits (PQCs) — Structure

A PQC ansatz is a fixed topology of parameterized gates U(θ) = ∏ U_k(θ_k). Common ansätze:

- **Hardware-efficient**: alternating layers of single-qubit rotations and entangling gates matching hardware connectivity — shallow, but may suffer barren plateaus.
- **Hamiltonian variational (VQE-style)**: U(θ) = exp(−i Σ θ_k H_k) Trotterized — problem-inspired, respects symmetries.
- **QAOA**: U(β,γ) = ∏ e^{−iβ_m B} e^{−iγ_m C} where C is the cost Hamiltonian and B the mixer — provably reaches optimal at p → ∞ layers.
- **Tensor-network-inspired**: brickwork or MERA-like entanglement patterns matched to expected entanglement scaling.

Each has different expressibility–trainability trade-offs: deeper circuits express more functions but gradients vanish exponentially (barren plateaus); shallower circuits train easily but may not reach the target.

## 15. Exercises

1. Prove the conjugation identity CNOT·(X⊗I)·CNOT = X⊗X by multiplying the 4×4 matrices.
2. Show that T X T† ∉ {I, X, Y, Z} up to phase, and identify what it equals.
3. Decompose the controlled-Z gate into CNOT and single-qubit gates (hint: use the identity CZ = (I⊗H)CNOT(I⊗H) reversed appropriately, or H on both sides).
4. Count the CNOTs needed for a Toffoli using the standard Clifford+T decomposition, and explain why fewer than 5 are impossible for exact Toffoli in {H,T,CNOT} without ancillas.
5. Given a 3-qubit GHZ preparation circuit, compute its depth assuming single-qubit gates are depth-1 and CNOTs between disjoint pairs can run in parallel.
6. Explain why a gate set consisting only of {H, CNOT} (no T or phase gates) cannot be universal, connecting to the Gottesman–Knill theorem.

## 16. Further Reading

- Nielsen & Chuang (2010), Chapters 4 and 7: gate sets, universality, and Solovay–Kitaev.
- Barenco et al. (1995): elementary constructions including Toffoli decomposition.
- Ross & Selinger (2016/2021): number-theoretic single-qubit synthesis with optimal T-count.

## 17. Circuit Identities — More Examples and Proofs

### 17.1 The SWAP Decomposition

Three CNOTs suffice for SWAP: CNOT(a→b), CNOT(b→a), CNOT(a→b). Verify on basis states: |10⟩ (first qubit 1, second 0) → CNOT(a→b) flips b since a=1, giving |11⟩ → CNOT(b→a) flips a since b=1, giving |01⟩ → CNOT(a→b) does nothing since a=0, giving |01⟩. And SWAP|10⟩ = |01⟩ ✓. Checking |01⟩ similarly gives |10⟩ ✓. The pattern works because each CNOT "moves" the excitation one step; three moves exchange the two positions. Two CNOTs are insufficient: each CNOT can flip at most one target bit, and the intermediate states must remain consistent, so exchanging two bits requires an odd number of flips — at least 3.

### 17.2 Phase Kickback — Why Controlled Unitaries Work

Phase kickback is the mechanism that makes controlled gates and phase estimation work. Apply controlled-U to |−⟩ on the target and arbitrary state on control: since U|−⟩... more precisely, if U|u⟩ = e^{iφ}|u⟩ for eigenstate |u⟩, then controlled-U acting on |c⟩|u⟩ gives (|0⟩ + e^{iφ}|1⟩)|u⟩/√2 — the eigenvalue phase appears on the *control* qubit. This is why QFT-based algorithms measure phases on control registers: the eigenvalue information migrates from target to control, where it can be read out.

### 17.3 The KAK Decomposition

Any two-qubit unitary U ∈ U(4) decomposes as

```
U = (A₁ ⊗ A₂)·exp(i(αXX + βYY + γZZ))·(B₁ ⊗ B₂)
```

where Aᵢ, Bᵢ are single-qubit unitaries and XX, YY, ZZ are Pauli products. The middle "canonical" part contains all the entangling power; the outer parts are local. Since each of XX, YY, ZZ can be implemented with 2 CNOTs (and they share CNOTs), any two-qubit gate needs at most 3 CNOTs — this is the Kraus–Cirac / Vatan–Williams result cited earlier. The decomposition is found via the "magic basis" — a change of basis where the canonical invariants (α, β, γ) are directly readable.

### 17.4 Gate Cancellation Rules in Compilers

Real compilers apply these rewrite rules aggressively:

- U·U† = I (any gate followed by its inverse cancels).
- R_z(α)R_z(β) = R_z(α+β) (merge rotations).
- CNOT commutes with Z on control and X on target (from the conjugation rules).
- H·H = I, S·S = Z, S·Z = Z·S·... S and Z commute (both diagonal).
- Template matching: replace known 3-CNOT Toffoli patterns with optimized versions.

### 17.5 T-Count Optimization

In fault-tolerant computing, T gates dominate cost because they require magic-state distillation. The T-count of a circuit — minimum number of T gates needed — is an active optimization target. Techniques include number-theoretic synthesis (gridsynth), meet-in-the-middle search for small circuits, and phase-polynomial optimization: represent the circuit's phase function as a polynomial over ℤ₈ and minimize T-count via Reed–Muller decoding techniques.

## 18. Worked Circuit Examples

### 18.1 Bell State + Measurement in X Basis

```
|0⟩ ──[H]──●──[H]──M   |0⟩ ──────●──────────M
|0⟩ ──────[X]──────────
```

After Bell prep: (|00⟩+|11⟩)/√2. Apply H to first qubit: H|0⟩ = |+⟩, H|1⟩ = |−⟩, so state becomes (|+0⟩ + |−1⟩)/√2 = (|00⟩+|10⟩+|01⟩−|11⟩)/2... in the X basis of qubit 1 this is (|+⟩|0⟩ + |−⟩|1⟩)/√2 — measuring qubit 1 in Z after H gives random 0/1, and qubit 2 ends perfectly correlated: outcome 0 → qubit2 = |0⟩-branch... the joint measurement yields perfectly correlated results, demonstrating that local basis choice doesn't affect the correlation — only the basis in which correlation is expressed.

### 18.2 Phase Estimation Circuit (2-qubit unitary)

For U with eigenvalue e^{2πiφ}, phase estimation uses:

```
|0⟩ ──[H]──●──[H]──M    (control, t=1 qubit)
|u⟩ ───[U^{2⁰}]────────   (target eigenstate)
```

With t=1: H on control → (|0⟩+|1⟩)/√2; controlled-U applies U^0=I if control 0, U if control 1: state (|0⟩|u⟩ + |1⟩U|u⟩)/√2 = (|0⟩ + e^{2πiφ}|1⟩)|u⟩/√2. H on control → measurement gives 0 with prob cos²(πφ), 1 with prob sin²(πφ) — estimates φ to 1 bit. More control qubits give more bits; QFT on the control register extracts the phase efficiently.

## 19. Additional Exercises

7. Verify the Toffoli = 6-CNOT decomposition claim by counting CNOTs in the standard construction and explaining why 4 suffice for Toffoli with one ancilla but not without.
8. Compute the KAK invariants (α, β, γ) for CNOT and show it is locally equivalent to exp(iπ/4·(XX−YY)/2...) — identify which canonical class CNOT belongs to.
9. Show that the gate set {H, T} generates a group dense in SU(2) but does not contain CNOT — explain why single-qubit universality alone is insufficient for quantum computation.
10. For the phase estimation circuit with t=2 control qubits and U = S (phase gate, eigenvalue i on |1⟩), compute the measurement outcome probabilities exactly.
11. Implement (on paper) the transpilation of a Toffoli gate into {H, T, CNOT}: write the gate sequence and count T gates.
12. Explain why circuit depth matters independently of gate count: two circuits with the same gates but different parallelism have different runtimes and different noise exposure.
