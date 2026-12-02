---
id: qc-002
title: "Qubits and Quantum States"
domain: "Quantum Computing"
subdomain: "Quantum Bits"
abstract: "A detailed examination of qubits as the fundamental unit of quantum information: Bloch sphere representation, state preparation, measurement, physical implementations, and the properties that distinguish qubits from classical bits."
keywords: ["qubit", "Bloch sphere", "quantum state", "superposition", "entanglement", "measurement", "physical qubit", "logical qubit"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Nielsen & Chuang (2010). 'Quantum Computation and Quantum Information'."
  - "Preskill, J. (2018). 'Quantum Computing in the NISQ era'. Quantum."
  - "IBM Quantum Experience documentation."
verification_status: "unverified_draft"
evidence_class: "mathematically_proven"
related: ["qc-001", "qc-003", "qc-010", "qc-011", "qc-012", "qc-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/38_QUANTUM_COMPUTING/02_qubits_and_quantum_states.md
document_type: document
last_reviewed: 2026-11-25
---

# Qubits and Quantum States

## 1. The Qubit

A qubit (quantum bit) is the fundamental unit of quantum information, analogous to the classical bit but with quantum properties. While a classical bit is definitively 0 or 1, a qubit can exist in a superposition of both states simultaneously.

A qubit's state is represented as a unit vector in ℂ²:

```
|ψ⟩ = α|0⟩ + β|1⟩
```

where |0⟩ = (1,0)ᵀ and |1⟩ = (0,1)ᵀ are computational basis states, and α, β are complex amplitudes with |α|² + |β|² = 1.

## 2. Bloch Sphere Representation

Every single-qubit pure state can be represented as a point on the surface of the Bloch sphere:

```
|ψ⟩ = cos(θ/2)|0⟩ + e^(iφ)sin(θ/2)|1⟩
```

where θ ∈ [0,π] is the polar angle and φ ∈ [0,2π) is the azimuthal angle.

Key points on the Bloch sphere:
- **North pole**: |0⟩ state
- **South pole**: |1⟩ state
- **Equator**: Equal superpositions (|+⟩, |−⟩, |+i⟩, |−i⟩)
- **Arbitrary points**: All possible pure states

Mixed states lie inside the Bloch sphere; pure states are on the surface.

## 3. State Preparation

### 3.1 Basis States

- |0⟩ and |1⟩ are computational basis states, analogous to classical 0 and 1.
- |+⟩ = (|0⟩ + |1⟩)/√2 and |−⟩ = (|0⟩ − |1⟩)/√2 are Hadamard basis states.
- |+i⟩ = (|0⟩ + i|1⟩)/√2 and |−i⟩ = (|0⟩ − i|1⟩)/√2 are circular polarization states.

### 3.2 Arbitrary State Preparation

Any qubit state can be prepared using:

1. **Initialization**: Start in |0⟩ state.
2. **Rotation gates**: Apply R_y(θ) and R_z(φ) rotations.

```
|ψ⟩ = R_z(φ)R_y(θ)|0⟩
```

Physical implementations:
- **Superconducting**: Microwave pulses control qubit state.
- **Trapped ion**: Laser pulses drive transitions.
- **Photon**: Waveplates rotate polarization.
- **Spin**: Magnetic resonance pulses.

### 3.3 Entangled State Preparation

Entangled states are prepared using two-qubit gates:

```
|Φ⁺⟩ = CNOT(H⊗I)|00⟩ = (|00⟩ + |11⟩)/√2
```

## 4. Measurement

### 4.1 Computational Basis Measurement

Measuring in the {|0⟩, |1⟩} basis:
- Outcome 0 with probability |α|²
- Outcome 1 with probability |β|²
- Post-measurement state collapses to |0⟩ or |1⟩

### 4.2 Arbitrary Basis Measurement

Measurement in any orthonormal basis {|m₀⟩, |m₁⟩}:
- Outcome i with probability |⟨mᵢ|ψ⟩|²
- Post-measurement state collapses to |mᵢ⟩

### 4.3 Measurement Statistics

For state |ψ⟩ = α|0⟩ + β|1⟩:
- ⟨Z⟩ = |α|² - |β|² = cos(θ) (Bloch sphere z-component)
- ⟨X⟩ = 2Re(α*β) = sin(θ)cos(φ)
- ⟨Y⟩ = 2Im(α*β) = sin(θ)sin(φ)

## 5. Multi-Qubit States

### 5.1 Tensor Product States

n qubits occupy a 2ⁿ-dimensional Hilbert space:

```
|ψ⟩ = Σ_{x∈{0,1}ⁿ} α_x |x⟩
```

where |x⟩ = |x₁⟩ ⊗ |x₂⟩ ⊗ ... ⊗ |xₙ⟩.

### 5.2 Product States

A state is separable (product) if:

```
|ψ⟩ = |ψ₁⟩ ⊗ |ψ₂⟩ ⊗ ... ⊗ |ψₙ⟩
```

### 5.3 Entangled States

Non-separable states exhibit quantum correlations. Bell states are maximally entangled two-qubit states:

```
|Φ⁺⟩ = (|00⟩ + |11⟩)/√2
|Φ⁻⟩ = (|00⟩ - |11⟩)/√2
|Ψ⁺⟩ = (|01⟩ + |10⟩)/√2
|Ψ⁻⟩ = (|01⟩ - |10⟩)/√2
```

## 6. Physical Qubit Implementations

### 6.1 Superconducting Qubits

- **Principle**: Josephson junctions create artificial atoms.
- **State**: Superconducting current/charge in LC circuit.
- **Control**: Microwave pulses.
- **Measurement**: Dispersive readout.
- **Advantages**: Fast gates (~50 ns), scalable fabrication.
- **Challenges**: Decoherence (~100 μs), crosstalk, calibration.

### 6.2 Trapped Ions

- **Principle**: Individual ions trapped by electromagnetic fields.
- **State**: Internal electronic states (hyperfine or optical).
- **Control**: Laser pulses.
- **Measurement**: Fluorescence detection.
- **Advantages**: Long coherence (~seconds), high fidelity (>99.9%).
- **Challenges**: Slow gates (~μs–ms), scaling difficulty.

### 6.3 Photonic Qubits

- **Principle**: Single photons.
- **State**: Polarization, path, or time-bin.
- **Control**: Waveplates, phase shifters.
- **Measurement**: Single-photon detectors.
- **Advantages**: Room temperature, long-distance communication.
- **Challenges**: Probabilistic gates, photon loss, scaling.

### 6.4 Neutral Atoms

- **Principle**: Atoms trapped by optical tweezers or optical lattices.
- **State**: Hyperfine ground states.
- **Control**: Laser pulses, Rydberg interactions.
- **Measurement**: Fluorescence imaging.
- **Advantages**: Scalable arrays (thousands of atoms), reconfigurable.
- **Challenges**: Gate fidelity, atom loss, coherence time.

### 6.5 Spin Qubits

- **Principle**: Electron or nuclear spins in semiconductors.
- **State**: Spin up/down.
- **Control**: Magnetic resonance (ESR/NMR).
- **Measurement**: Spin-to-charge conversion.
- **Advantages**: Small size, CMOS compatibility.
- **Challenges**: Decoherence, control complexity.

### 6.6 Topological Qubits

- **Principle**: Non-Abelian anyons in topological phases.
- **State**: Topological charge.
- **Advantages**: Intrinsic fault tolerance.
- **Challenges**: No confirmed experimental realization.

## 7. Qubit Quality Metrics

### 7.1 Coherence Time (T₁, T₂)

- **T₁**: Energy relaxation time (|1⟩ → |0⟩).
- **T₂**: Phase coherence time (superposition decay).

Longer coherence enables more operations before decoherence.

### 7.2 Gate Fidelity

Probability that a gate operation succeeds correctly. State-of-the-art:
- Single-qubit: >99.9%
- Two-qubit: >99% (superconducting), >99.9% (trapped ion)

### 7.3 Readout Fidelity

Probability of correctly measuring qubit state. Typically 95–99%.

### 7.4 Crosstalk

Unintended interactions between qubits. Critical for scaling.

## 8. Logical vs Physical Qubits

### 8.1 Physical Qubits

Actual hardware qubits with limited coherence and fidelity.

### 8.2 Logical Qubits

Error-corrected qubits encoded across multiple physical qubits. Required for fault-tolerant quantum computing.

## 9. NISQ Era

Noisy Intermediate-Scale Quantum (NISQ) devices have 50–1000 physical qubits with limited coherence and no error correction. They can demonstrate quantum advantage for specific problems but cannot run large-scale fault-tolerant algorithms.

## 10. Summary

Qubits are the fundamental units of quantum information, existing in superpositions of classical states. The Bloch sphere provides an intuitive representation of single-qubit states, while multi-qubit systems exhibit entanglement — uniquely quantum correlations. Physical implementations span superconducting circuits, trapped ions, photons, neutral atoms, and spin qubits, each with distinct trade-offs in coherence, gate speed, and scalability. Qubit quality metrics (coherence time, fidelity, readout) determine computational capability, and the NISQ era represents the current state of quantum hardware development.

## 11. Bloch Sphere: Geometry and Derivations

### 11.1 Why the Bloch Sphere Works

A general single-qubit pure state has two complex amplitudes (α, β) with one normalization constraint |α|² + |β|² = 1, leaving three real degrees of freedom after removing the irrelevant global phase. The Bloch sphere has exactly three coordinates (θ, φ plus radius fixed at 1 for pure states), so the parameterization is complete: every point on the sphere corresponds to a unique pure state up to global phase.

The connection is made explicit by expanding the density matrix in the Pauli basis. Any 2×2 Hermitian matrix can be written as a real linear combination of I, X, Y, Z (the Pauli matrices together with identity form a basis for Hermitian 2×2 matrices). Imposing Tr(ρ) = 1 and positivity gives ρ = (I + r·σ)/2 with r ∈ ℝ³, |r| ≤ 1. For a pure state |ψ⟩, det(ρ) = 0 forces |r| = 1 — the state lives on the sphere's surface.

### 11.2 Geometric Correspondences

- **Orthogonal states are antipodal.** ⟨ψ|φ⟩ = 0 iff r_ψ = −r_φ. Thus |0⟩ and |1⟩ are poles; |+⟩ and |−⟩ are opposite equatorial points; |+i⟩ and |−i⟩ are the remaining opposite pair.
- **Expectation values are projections.** For observable σ_k, ⟨σ_k⟩ = r_k. Measuring in the eigenbasis of σ_k yields outcomes ±1 with probabilities (1 ± r_k)/2 — the Born probabilities are literally the projection of the Bloch vector onto the measurement axis.
- **Unitary gates are rotations.** Every single-qubit unitary corresponds (up to global phase) to a rotation SO(3) on the Bloch sphere: SU(2) is the double cover of SO(3). The Hadamard gate is a π rotation about the axis (x̂ + ẑ)/√2; the phase gate S is a π/2 rotation about ẑ.
- **Great circles are great-circle rotations.** R_y(θ) traces a meridian through the poles; R_x and R_z rotations trace great circles. Any two non-antipodal states are connected by a unique shortest rotation.

### 11.3 Mixed States Inside the Sphere

Interior points correspond to mixed states. The maximally mixed state I/2 sits at the origin — complete ignorance. States on a diameter between two pure states are classical mixtures of those states. Importantly, the boundary is the only place pure states live: any infinitesimal depolarizing noise (ρ → (1−p)ρ + pI/2) pushes a surface point strictly inside, which is why decoherence is so destructive — it is geometrically inevitable that noise moves states off the surface.

## 12. State Preparation: Detailed Circuits

### 12.1 Preparing an Arbitrary State

Given target angles (θ, φ), the standard preparation circuit is

```
|0⟩ ──[R_y(θ)]──[R_z(φ)]── |ψ⟩
```

Working through the algebra: R_y(θ)|0⟩ = cos(θ/2)|0⟩ + sin(θ/2)|1⟩ (using the convention R_y(θ) = exp(−iθY/2)). Then R_z(φ) multiplies the |1⟩ amplitude by e^{−iφ/2} relative to |0⟩... more precisely R_z(φ)|0⟩ = e^{−iφ/2}|0⟩ and R_z(φ)|1⟩ = e^{iφ/2}|1⟩, so the relative phase between the two amplitudes becomes e^{iφ}. Collecting: cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩. The global phase e^{−iφ/2} is physically irrelevant, confirming the state equals the standard form.

### 12.2 Preparing from |1⟩

Starting from |1⟩ instead, R_y(θ)|1⟩ = −sin(θ/2)|0⟩ + cos(θ/2)|1⟩, which reaches the south-pole-centered region; to hit an arbitrary target one uses R_y(π−θ) or applies an X gate first. In practice, most hardware initializes |0⟩ and only the (θ, φ) decomposition is needed.

### 12.3 Preparing Entangled Pairs

The canonical Bell-pair circuit:

```
|0⟩ ──[H]──●──      |0⟩ ──[H]──●──
|0⟩ ──────[X]──  =  |0⟩ ──────[X]──
```

Step by step: H on the first qubit gives (|0⟩+|1⟩)/√2 ⊗ |0⟩ = (|00⟩+|10⟩)/√2. CNOT (control = first qubit, target = second) maps |10⟩ → |11⟩, yielding (|00⟩ + |11⟩)/√2 = |Φ⁺⟩. The other three Bell states follow by applying single-qubit gates to one side: Z on either qubit gives |Φ⁻⟩; X on the first qubit gives |Ψ⁺⟩; X then Z gives |Ψ⁻⟩.

### 12.4 GHZ States

For n qubits, the Greenberger-Horne-Zeilinger state generalizes the Bell pair:

```
|GHZ_n⟩ = (|0⟩^⊗n + |1⟩^⊗n)/√2
```

Prepared by H on the first qubit followed by n−1 CNOTs fanning out to all others. GHZ states exhibit maximal n-party entanglement and enable tests of quantum nonlocality (Mermin's argument) that require no statistical inequalities — just perfect correlations in a single basis.

## 13. Measurement in Arbitrary Bases — Worked Examples

### 13.1 Measuring in the X Basis

Take |ψ⟩ = α|0⟩ + β|1⟩ and measure in the Hadamard basis {|+⟩, |−⟩}. Rewrite |ψ⟩ in that basis: |0⟩ = (|+⟩+|−⟩)/√2, |1⟩ = (|+⟩−|−⟩)/√2, so

```
|ψ⟩ = [(α+β)/√2]|+⟩ + [(α−β)/√2]|−⟩
```

Outcome "+" with probability |α+β|²/2, outcome "−" with probability |α−β|²/2. Check: if |ψ⟩ = |+⟩ itself (α=β=1/√2), the "−" probability vanishes — consistent, since |+⟩ is a basis vector of the measurement. Physically this measurement is implemented by applying H then measuring in the Z basis: H maps {|+⟩,|−⟩} back to {|0⟩,|1⟩} before readout.

### 13.2 Expectation Value Calculation

For |ψ⟩ = cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩, compute ⟨Z⟩ = ⟨ψ|Z|ψ⟩ = |α|² − |β|² = cos²(θ/2) − sin²(θ/2) = cos θ. Similarly ⟨X⟩ = 2Re(α*β) = sin θ cos φ and ⟨Y⟩ = 2Im(α*β) = sin θ sin φ. These three numbers are exactly the Bloch vector components — a worked demonstration that measurement statistics fully determine the state (for a single qubit; state tomography uses measurements in X, Y, Z bases to reconstruct ρ).

### 13.3 Sequential Measurement and Disturbance

Measure |+⟩ in the Z basis: outcome is random (50/50) and the state collapses to |0⟩ or |1⟩. Re-measuring in the X basis immediately after gives a random outcome again — the first measurement destroyed the X-basis information. This is the **disturbance principle**: incompatible observables (non-commuting operators) cannot both have definite values. Z and X do not commute ([Z,X] = 2iY ≠ 0), which is the algebraic root of the Heisenberg uncertainty relation ΔZ·ΔX ≥ |⟨Y⟩|/2.

## 14. Beyond Qubits: Qudits and Continuous Variables

The qubit is not the only quantum information carrier. A **qudit** is a d-level quantum system with state |ψ⟩ = Σᵢ₌₀^{d−1} αᵢ|i⟩ in ℂ^d. Qudits offer denser information encoding — a qudit of dimension d carries log₂d bits of "address space" per carrier — but are harder to control; most hardware is qubit-native.

**Continuous-variable (CV) quantum computing** uses infinite-dimensional Hilbert spaces, typically the quantized electromagnetic field. States are described by quadrature operators (position x̂ and momentum p̂ with [x̂,p̂] = iℏ). CV gates are Gaussian operations (beam splitters, squeezers, displacements) supplemented by non-Gaussian elements for universality. Photonic CV platforms (e.g., Xanadu's approach) pursue this route; its advantage is native compatibility with optical communication links.

## 15. Exercises

1. Prepare |−i⟩ = (|0⟩ − i|1⟩)/√2 from |0⟩ using R_y and R_z rotations; draw the corresponding Bloch-sphere path.
2. Verify that H|+i⟩ = ? and identify the resulting Bloch-sphere rotation axis and angle.
3. Compute ⟨X⟩, ⟨Y⟩, ⟨Z⟩ for the state (3|0⟩ + 4i|1⟩)/5 and confirm |r| = 1.
4. Show that measuring |ψ⟩ = cos(θ/2)|0⟩ + sin(θ/2)|1⟩ in the {|+⟩,|−⟩} basis gives outcome probabilities (1 ± sin θ)/2.
5. Construct the circuit preparing |Ψ⁻⟩ = (|01⟩ − |10⟩)/√2 and verify each step algebraically.
6. Explain why a single measurement of a single qubit cannot determine its state completely, and describe the minimum set of measurements (in which bases) needed for single-qubit state tomography of a pure state.

## 16. Further Reading

- Nielsen & Chuang (2010), Chapter 4: single-qubit operations, Bloch sphere, and state preparation.
- Preskill's lecture notes, Chapter 2: Bloch sphere and measurements.
- IBM Quantum Learning / Qiskit textbook chapters on single-qubit gates for a practical companion.

## 17. State Tomography and State Verification

### 17.1 Single-Qubit State Tomography

A general single-qubit density matrix has four real parameters:

```
ρ = (1/2)[[1+z, x−iy], [x+iy, 1−z]]
```

The three unknowns x, y, z are exactly the Bloch vector components, measurable as expectation values ⟨X⟩, ⟨Y⟩, ⟨Z⟩. Experimentally: prepare the state, measure in the Z basis many times to estimate ⟨Z⟩ = P(0) − P(1); apply H and measure to estimate ⟨X⟩; apply S† then H (or H then measure in a rotated basis) to estimate ⟨Y⟩. With N shots per basis, statistical error is ~1/√N. For pure states, three measurement bases suffice; for mixed states the same procedure reconstructs the full ρ because x, y, z parameterize all 2×2 Hermitian trace-1 matrices.

### 17.2 Two-Qubit Tomography

Two qubits have a 4×4 density matrix with 15 real parameters (16 minus trace constraint). Full tomography requires measuring in 9 product bases (XX, XY, XZ, YX, ..., ZZ) — 3^n bases for n qubits, exponential in n. This exponential scaling is why tomography is only practical for few qubits and motivates direct fidelity estimation and randomized benchmarking for larger systems.

### 17.3 Fidelity Measures

To compare an experimentally prepared state ρ_exp with target |ψ⟩:

- **State fidelity**: F = ⟨ψ|ρ_exp|ψ⟩ for pure targets.
- **Process fidelity**: for gates, F_proc = ⟨Φ_target|ρ_exp|Φ_target⟩ where |Φ⟩ is the Choi state — measures how well the entire operation matches.
- **Average gate fidelity**: F_avg = ∫⟨ψ|U†ρ_exp U|ψ⟩dψ over the Haar measure — relates to error rate via e ≈ (1−F)·d/(d+1) for d-dimensional systems.

Randomized benchmarking estimates average fidelity efficiently: apply random sequences of gates of increasing length, measure survival probability decay — the decay rate gives fidelity without full tomography.

## 18. Entanglement in Multi-Qubit Systems

### 18.1 Entanglement Classes for Three Qubits

For two qubits, all entangled states are equivalent under local unitaries up to one parameter (concurrence). For three qubits, the classification is richer: the GHZ class and the W class are inequivalent under SLOCC — no local operations can convert one to the other even probabilistically. Genuine multipartite entanglement (GME) — entanglement not reducible to bipartite correlations — is the resource enabling measurement-based quantum computing and quantum secret sharing.

### 18.2 Cluster States

A cluster state is a highly entangled multi-qubit state defined on a graph: each vertex is a qubit initialized in |+⟩, then CZ gates are applied along edges. Cluster states are the resource for **measurement-based quantum computation (MBQC)**: computation proceeds by single-qubit measurements alone — no entangling gates during computation. The measurement outcomes feed forward as corrections. This "one-way quantum computer" model (Raussendorf–Briegel 2001) shows entanglement + measurement is computationally equivalent to the circuit model.

### 18.3 Entanglement Scaling

How entanglement scales with system size distinguishes phases of matter and computational regimes:

- **Area law**: ground states of gapped local Hamiltonians have entanglement entropy scaling with boundary area, not volume — simulable by tensor networks (MPS/DMRG).
- **Volume law**: highly excited states and critical systems have entropy ~ volume — require exponentially many parameters, the regime where quantum computers may excel.
- **Logarithmic**: critical (conformal) systems in 1D have S ~ (c/3)log L where c is central charge — intermediate complexity.

This connection between entanglement scaling and classical simulability (via tensor networks) is one of the deepest links between quantum information and condensed matter physics.

## 19. Additional Exercises

7. Estimate the number of measurement shots needed to determine ⟨Z⟩ to precision ±0.01 for a qubit with true ⟨Z⟩ = 0.5, assuming binomial statistics.
8. Show that the state (|00⟩ + |01⟩ + |10⟩ − |11⟩)/2 is a product state by factoring it, and compute its entanglement entropy (should be 0).
9. For a cluster state on a 2×2 square lattice, write down the stabilizer generators and verify they commute.
10. Explain why measurement-based quantum computation can be more robust to certain errors than circuit-model computation (hint: errors propagate only forward through the cluster).
11. Compute the concurrence of the state √0.7|00⟩ + √0.3|11⟩ and compare with the maximally entangled value.
12. Design a state-preparation circuit for the W state (|001⟩+|010⟩+|100⟩)/√2 on 3 qubits and count the CNOTs required.

## 20. Physical Implementation Trade-offs — Summary Table

| Platform | Coherence | 2Q gate time | 2Q fidelity | Connectivity | Scaling path |
|---|---|---|---|---|---|
| Superconducting | ~100 μs | ~30–50 ns | ~99.5–99.9% | Nearest-neighbor (2D) | Lithography, proven fabrication |
| Trapped ion | ~seconds | ~10–100 μs | ~99.9% | All-to-all | Shuttling, modular traps |
| Photonic | Indefinite (loss-limited) | Probabilistic | Varies | Reconfigurable | Integrated photonics |
| Neutral atom | ~seconds | ~1 μs (Rydberg) | ~99%+ | Reconfigurable arrays | Optical tweezers, thousands of atoms |
| Spin (Si/SiGe) | ~ms–s (isotopic) | ~ns–μs | Improving | Nearest-neighbor | CMOS-compatible, small footprint |
| Topological | Theoretical | Theoretical | Theoretical | Braiding | Majorana-based, unproven |

No platform dominates all metrics: superconducting leads in speed and fabrication maturity, trapped ions in fidelity and connectivity, neutral atoms in reconfigurability and scale, photonics in communication compatibility. The field is betting on modular architectures — connecting smaller high-quality modules via photonic or shuttling interconnects — to reach the million-qubit scale fault-tolerant computing requires.
