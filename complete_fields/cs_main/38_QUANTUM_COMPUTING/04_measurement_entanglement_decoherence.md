---
id: qc-004
title: "Measurement, Entanglement, and Decoherence"
domain: "Quantum Computing"
subdomain: "Quantum Phenomena"
abstract: "The quantum phenomena that underpin quantum computation: measurement theory, entanglement and its applications, decoherence and noise, and the fundamental limits on quantum information processing."
keywords: ["measurement", "entanglement", "decoherence", "quantum noise", "Bell inequality", "quantum discord", "density matrix", "open quantum system"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Nielsen & Chuang (2010). 'Quantum Computation and Quantum Information'."
  - "Horodecki et al. (2009). 'Quantum entanglement'. Reviews of Modern Physics."
  - "Schlosshauer, M. (2007). 'Decoherence and the Quantum-to-Classical Transition'."
verification_status: "unverified_draft"
evidence_class: "mathematically_proven"
related: ["qc-001", "qc-002", "qc-003", "qc-007", "qc-008"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/38_QUANTUM_COMPUTING/04_measurement_entanglement_decoherence.md
document_type: document
last_reviewed: 2026-11-25
---

# Measurement, Entanglement, and Decoherence

## 1. Measurement in Quantum Mechanics

### 1.1 The Measurement Problem

Measurement is the process by which quantum superpositions collapse to definite classical outcomes. Unlike unitary evolution, measurement is non-deterministic and non-reversible, making it fundamentally different from other quantum operations.

### 1.2 Measurement Postulates

For a quantum state |ψ⟩ measured in basis {|mᵢ⟩}:

1. **Probability**: Outcome i occurs with probability pᵢ = |⟨mᵢ|ψ⟩|².
2. **State collapse**: After measurement, the state collapses to |mᵢ⟩.
3. **Expectation value**: ⟨A⟩ = ⟨ψ|A|ψ⟩ for observable A.

### 1.3 Types of Measurement

- **Projective measurement**: Ideal measurement onto orthogonal states.
- **POVM**: Generalized measurement with non-orthogonal outcomes.
- **Weak measurement**: Partial measurement that minimally disturbs the state.
- **Continuous measurement**: Measurement of continuously evolving observables.

### 1.4 Measurement in Quantum Computing

Quantum algorithms use measurement to extract classical information:

- **Computational basis measurement**: Standard readout of qubits.
- **Basis rotation**: Measure in rotated basis for phase estimation.
- **Partial measurement**: Measure subset of qubits for error correction or algorithms.

## 2. Entanglement

### 2.1 Entanglement as Quantum Correlation

Entanglement is a uniquely quantum phenomenon where qubits share correlations stronger than any classical system can exhibit. For a bipartite state ρ_AB, entanglement means it cannot be written as a convex combination of product states:

```
ρ_AB ≠ Σᵢ pᵢ ρ_Aⁱ ⊗ ρ_Bⁱ
```

### 2.2 Bell States and Bell Inequalities

Bell states are maximally entangled two-qubit states:

```
|Φ⁺⟩ = (|00⟩ + |11⟩)/√2
|Φ⁻⟩ = (|00⟩ - |11⟩)/√2
|Ψ⁺⟩ = (|01⟩ + |10⟩)/√2
|Ψ⁻⟩ = (|01⟩ - |10⟩)/√2
```

Bell inequalities provide classical bounds on correlations. The CHSH inequality is the most commonly tested:

```
|⟨A₁B₁⟩ + ⟨A₁B₂⟩ + ⟨A₂B₁⟩ - ⟨A₂B₂⟩| ≤ 2 (classical)
```

Quantum mechanics allows up to 2√2 (Tsirelson bound), demonstrating non-classical correlations.

### 2.3 Entanglement Measures

- **Entropy of entanglement**: S(ρ_A) = -Tr(ρ_A log ρ_A).
- **Concurrence**: For two-qubit states.
- **Negativity**: Based on partial transpose.
- **Entanglement of formation**: Minimum entanglement needed to create state.

### 2.4 Entanglement Applications

- **Quantum teleportation**: Transmit quantum states using entanglement.
- **Superdense coding**: Transmit 2 classical bits using 1 qubit.
- **Quantum key distribution**: Secure communication via entanglement.
- **Quantum algorithms**: Speedup via entanglement (Shor, Grover).

## 3. Decoherence

### 3.1 What is Decoherence?

Decoherence is the loss of quantum coherence due to interaction with the environment. It causes superpositions to decay into classical mixtures, destroying quantum advantages.

### 3.2 Mechanisms

- **Amplitude damping**: Energy relaxation (T₁ process).
- **Phase damping**: Loss of phase coherence (T₂ process).
- **Depolarizing noise**: Random Pauli errors.
- **Dephasing**: Loss of relative phase between states.

### 3.3 Decoherence Models

Density matrix evolution under decoherence:

```
ρ(t) = E(ρ(0))
```

where E is a quantum channel describing the noise process.

### 3.4 Decoherence Times

- **T₁**: Energy relaxation time (typically 10–1000 μs for superconducting).
- **T₂**: Phase coherence time (typically 1–100 μs).
- **T₂* **: Inhomogeneous dephasing time.

Longer coherence times enable more operations before decoherence.

## 4. Quantum Noise and Error Rates

### 4.1 Gate Errors

- **Single-qubit gate error**: ~0.01–0.1% (state-of-the-art).
- **Two-qubit gate error**: ~0.1–1% (superconducting), ~0.01% (trapped ion).

### 4.2 Readout Errors

- **Measurement error**: ~1–5% typical.

### 4.3 Crosstalk

Unintended interactions between qubits can introduce correlated errors.

## 5. Open Quantum Systems

### 5.1 Lindblad Master Equation

Open quantum systems are described by the Lindblad equation:

```
dρ/dt = -i[H,ρ] + Σₖ (LₖρLₖ† - (1/2){Lₖ†Lₖ,ρ})
```

where H is the Hamiltonian and Lₖ are Lindblad operators describing dissipation.

### 5.2 Quantum Channels

Quantum channels describe noisy quantum operations:

- **Depolarizing channel**: Random Pauli errors.
- **Amplitude damping**: Energy relaxation.
- **Phase damping**: Dephasing.
- **Bit flip**: X errors.
- **Phase flip**: Z errors.

## 6. Fundamental Limits

### 6.1 No-Cloning Theorem

Cannot create identical copies of unknown quantum states. Fundamental limitation for quantum communication and computing.

### 6.2 No-Signaling Theorem

Quantum entanglement cannot transmit information faster than light.

### 6.3 Holevo Bound

Limits classical information accessible from quantum states.

### 6.4 Quantum Capacity

Maximum rate of reliable quantum communication over a noisy channel.

## 7. Summary

Measurement is the non-unitary process that extracts classical information from quantum states, while entanglement provides uniquely quantum correlations enabling teleportation, superdense coding, and quantum algorithms. Decoherence — the loss of quantum coherence due to environmental interaction — is the primary obstacle to quantum computation, characterized by T₁ and T₂ times. Open quantum systems are described by quantum channels and the Lindblad equation, while fundamental limits (no-cloning, no-signaling, Holevo bound) constrain quantum information processing. Understanding these phenomena is essential for quantum algorithm design, error correction, and hardware development.

## 8. Generalized Measurement: POVMs in Detail

### 8.1 POVM Formalism

A general measurement is described by a set {Eᵢ} of positive semi-definite operators with Σᵢ Eᵢ = I. Outcome i occurs with probability p(i) = Tr(Eᵢρ), and the post-measurement state is ρᵢ = √Eᵢ ρ √Eᵢ / p(i) (for the canonical "square-root" implementation; the post-measurement state is not unique because only Eᵢ = Mᵢ†Mᵢ is fixed by the statistics).

Every POVM can be realized as a projective measurement on a larger system: append an ancilla, apply a unitary coupling system to ancilla, and projectively measure the ancilla. This is the **Naimark dilation theorem** — it guarantees POVMs are physically implementable and explains why they appear naturally whenever an ancilla is involved (as in weak measurement and many error-correction readouts).

### 8.2 Worked Example: Unambiguous State Discrimination

Suppose we are promised the qubit is either |ψ₁⟩ = |0⟩ or |ψ₂⟩ = |+⟩ = (|0⟩+|1⟩)/√2, each with prior probability 1/2, and we must identify which — but we may decline to answer. Because the states are non-orthogonal, no projective measurement identifies them with certainty. A POVM with three elements achieves the optimal trade-off:

- E₁ = (1 − 1/√2)|−⟩⟨−| detects |ψ₁⟩ = |0⟩... more precisely, choosing E₁ proportional to the projector onto the state orthogonal to |+⟩ gives an outcome that can *only* occur for |0⟩.
- E₂ proportional to |1⟩⟨1|-related projector gives an outcome that can only occur for |+⟩.
- E₃ = I − E₁ − E₂ is the inconclusive outcome.

When E₁ clicks, the state must have been |0⟩ (since ⟨+|E₁|+⟩ = 0 by construction); when E₂ clicks it must have been |+⟩; E₃ means "don't know." The optimal inconclusive probability for two states with overlap |⟨ψ₁|ψ₂⟩| is (1 − √(1 − |⟨ψ₁|ψ₂⟩|²))/2 per state... the well-known Ivanović–Dieks–Peres result: minimum error probability of conclusive identification is |⟨ψ₁|ψ₂⟩|, here 1/√2 ≈ 0.707 success at best. No projective measurement can do this — POVMs are strictly more powerful for state discrimination.

### 8.3 Weak Measurement

A weak measurement couples the system weakly to a meter and reads out a small pointer shift. Formally it is a POVM with elements E± = (I ± εA)/2 for small ε — outcomes barely disturb the state (the post-measurement state is close to the original). Weak values, the conditional expectation ⟨A⟩_w = ⟨ψ_f|A|ψ_i⟩/⟨ψ_f|ψ_i⟩ for pre-selected |ψ_i⟩ and post-selected |ψ_f⟩, can take values outside the eigenvalue spectrum of A — a striking but well-tested phenomenon. Weak measurements underlie some quantum feedback protocols and "direct measurement" techniques for reconstructing quantum states.

## 9. Entanglement: Detailed Structure

### 9.1 The EPR Argument and Bell's Theorem

The Einstein–Podolsky–Rosen (1935) argument reasoned that if quantum mechanics predicts perfect correlations between space-like-separated measurements, there must be "elements of reality" (hidden variables) determining outcomes. Bell (1964) turned this into a testable inequality. For the CHSH setup with two parties choosing between two measurements each (observables A₁, A₂ for Alice; B₁, B₂ for Bob, each ±1-valued), any local hidden-variable theory satisfies

```
|⟨A₁B₁⟩ + ⟨A₁B₂⟩ + ⟨A₂B₁⟩ − ⟨A₂B₂⟩| ≤ 2
```

For the singlet state |Ψ⁻⟩ with optimal measurement angles (Alice measures σ_z or σ_x; Bob measures at ±45° in the x–z plane), quantum mechanics gives 2√2 ≈ 2.828 — the Tsirelson bound, proven to be the maximum any quantum theory can achieve. Experiments (Aspect et al. 1982; loophole-free tests 2015–2017) confirm violations, ruling out local hidden variables.

### 9.2 Multipartite Entanglement

For three or more parties, entanglement has a richer classification. The GHZ state |GHZ⟩ = (|000⟩ + |111⟩)/√2 exhibits correlations with no two-party analogue: measuring any one qubit in the X basis leaves the other two in a Bell state, but measuring two in Z basis determines the third perfectly. Mermin's argument shows GHZ correlations violate local realism with certainty (probability-1 contradiction) rather than statistically. Other classes — W states (|001⟩+|010⟩+|100⟩)/√2, which retain bipartite entanglement when one qubit is lost — are inequivalent to GHZ under stochastic local operations and classical communication (SLOCC): no sequence of local operations can convert one into the other with nonzero probability.

### 9.3 Entanglement and Mixed States

For mixed states, "entangled" means not preparable by LOCC from product states — equivalently, not a convex combination of product states. The **partial transpose criterion** (Peres–Horodecki) provides a practical test: if ρ^{T_B} (transpose on Bob's subsystem) has a negative eigenvalue, the state is entangled. For two qubits and qubit–qutrit systems, negative partial transpose is also *sufficient* for entanglement — a rare case where the criterion is exact. Entangled mixed states can exhibit bound entanglement: entanglement that cannot be distilled into pure Bell pairs by LOCC, a subtle phenomenon unique to mixed-state quantum information.

## 10. Decoherence: Worked Calculations

### 10.1 Amplitude Damping Channel

The amplitude damping channel models energy relaxation |1⟩ → |0⟩ with probability γ. Its Kraus operators are

```
K₀ = [[1, 0], [0, √(1−γ)]],   K₁ = [[0, √γ], [0, 0]]
```

Apply it to a general state ρ = [[ρ₀₀, ρ₀₁], [ρ₁₀, ρ₁₁]] (with ρ₀₀ + ρ₁₁ = 1). Computing E(ρ) = K₀ρK₀† + K₁ρK₁†:

```
ρ₀₀' = ρ₀₀ + γρ₁₁        (population flows from |1⟩ to |0⟩)
ρ₁₁' = (1−γ)ρ₁₁
ρ₀₁' = √(1−γ)·ρ₀₁        (coherences decay by √(1−γ))
```

For γ = 1 (complete relaxation), every state ends at |0⟩. For a superposition |+⟩ with γ small, the off-diagonal terms shrink by √(1−γ) ≈ 1 − γ/2 each application — coherences decay twice as fast as populations change, which is the mathematical reason T₂ ≤ 2T₁ in many systems: dephasing and relaxation act together.

### 10.2 Phase Damping (Pure Dephasing)

Phase damping kills coherences without changing populations: E(ρ) has ρ₀₀' = ρ₀₀, ρ₁₁' = ρ₁₁, ρ₀₁' = (1−λ)ρ₀₁. After time t, ρ₀₁ decays as e^{−t/T₂*} — an exponential loss of phase information with no energy exchange. Physically this models random phase kicks from fluctuating fields; it is the dominant decoherence mechanism in many platforms (e.g., flux noise in superconducting qubits, magnetic field noise in spins).

### 10.3 The Pointer Basis and Environment-Induced Superselection

Why does decoherence pick out particular states (|0⟩, |1⟩) rather than arbitrary superpositions? The environment interacts with the system via an interaction Hamiltonian H_int that couples system states to distinct environmental states. States that the environment can distinguish become decohered ("pointer states"); superpositions of pointer states lose coherence rapidly, while superpositions *within* a pointer state may survive longer. This is **environment-induced superselection (einselection)** — the modern explanation of the quantum-to-classical transition, replacing the older "collapse" language. In a superconducting qubit, charge or flux eigenstates are typically pointer states because they couple most strongly to the electromagnetic environment.

## 11. Fundamental Limits — Statements and Context

- **No-cloning**: proved in full in the foundations chapter; forbids copying unknown states, underpinning QKD security.
- **No-signaling**: if Alice measures her half of an entangled pair, Bob's reduced state is unchanged (it was already maximally mixed) — so no faster-than-light communication. Formally: Tr_A[(M⊗I)ρ(M†⊗I)] summed over outcomes is independent of which measurement M Alice performs.
- **Holevo bound**: for an ensemble {pᵢ, ρᵢ} of quantum states, the mutual information between the preparation index and any measurement outcome is at most S(ρ̄) − Σ pᵢ S(ρᵢ), where ρ̄ = Σ pᵢρᵢ. Even entangled measurements across many copies cannot beat this asymptotic bound. It caps classical capacity of a quantum channel and shows n qubits carry at most n bits of accessible classical information.
- **Quantum capacity**: the coherent information max rate Q = max over input ensembles of I(A⟩B) = S(B) − S(AB). Channels with positive quantum capacity can transmit quantum states faithfully; the amplitude damping channel has Q > 0 only below a critical damping rate.

## 12. Exercises

1. Construct explicit Kraus operators for the phase-damping channel and verify E(ρ) preserves populations.
2. For the amplitude damping channel with γ = 0.5 applied twice, compute the final ρ starting from |+⟩⟨+| and compare with a single application at γ = 0.75. Are they equal?
3. Show that |Ψ⁻⟩ violates the CHSH inequality: choose measurement settings and compute all four correlators ⟨AᵢBⱼ⟩.
4. Verify that the partial transpose of |Φ⁺⟩⟨Φ⁺| has a negative eigenvalue (−1/2), proving entanglement.
5. Explain why the GHZ state gives a probability-1 violation of local realism in Mermin's argument, while the Bell state only violates an inequality statistically.
6. Given a noisy channel E(ρ) = (1−p)ρ + p·(I/2), compute the purity Tr(E(ρ)²) for a pure input ρ and show it decreases for any p > 0.

## 13. Further Reading

- Nielsen & Chuang (2010), Chapters 2, 8, and 11: measurement, entanglement, and open systems.
- Horodecki, Horodecki, Horodecki & Horodecki (2009), "Quantum entanglement," Rev. Mod. Phys. 81:865 — the standard review.
- Schlosshauer (2007), *Decoherence and the Quantum-to-Classical Transition*: comprehensive treatment of einselection.
- Aspect, Dalibard & Roger (1982): the landmark CHSH experiment.

## 14. Additional Worked Examples

### 14.1 Depolarizing Channel on a Pure State

The depolarizing channel E(ρ) = (1−p)ρ + p·(I/2) replaces the state with the maximally mixed state with probability p. For input |+⟩⟨+| = (1/2)[[1,1],[1,1]]:

```
E(|+⟩⟨+|) = (1−p)/2 [[1,1],[1,1]] + p/2 [[1,0],[0,1]]
           = 1/2 [[1, 1−p], [1−p, 1]]
```

The populations stay equal (⟨Z⟩ = 0) but coherences shrink by (1−p). Purity: Tr(ρ²) = (1/4)(1 + (1−p)² + (1−p)² + 1)... computing: ρ² has diagonal entries (1+(1−p)²)/4 each and off-diagonal (1−p)/2·... Tr(ρ²) = 2·((1+(1−p)²)/4) + 2·((1−p)²/4) = (1 + 2(1−p)²)/2 = (1+(1−p)²)/2. For p = 0: (1+1)/2 = 1 ✓ pure. For p = 1: (1+0)/2 = 1/2 — maximally mixed ✓.

### 14.2 Loschmidt Echo and T₂ Decay

A useful way to see dephasing: prepare (|0⟩+|1⟩)/√2, let it evolve under a random phase φ(t), giving (|0⟩ + e^{iφ(t)}|1⟩)/√2. The off-diagonal element of ρ is (1/2)e^{iφ(t)}. Averaging over the ensemble of φ: ⟨ρ₀₁⟩ = (1/2)⟨e^{iφ}⟩. If φ is Gaussian-distributed with variance σ²(t) growing linearly in t (diffusive phase noise), ⟨e^{iφ}⟩ = e^{−σ²/2} = e^{−t/T₂}. This is the microscopic origin of exponential T₂ decay — phase diffusion in a fluctuating environment.

### 14.3 Measurement-Induced State Change

Projective measurement in basis {|mᵢ⟩} transforms ρ → PᵢρPᵢ/pᵢ where pᵢ = Tr(Pᵢρ). For ρ = |+⟩⟨+| measured in Z basis: outcome 0 with p = 1/2 gives ρ' = |0⟩⟨0|; outcome 1 gives |1⟩⟨1|. The *average* post-measurement state is ρ_avg = Σ pᵢ ρᵢ' = (1/2)|0⟩⟨0| + (1/2)|1⟩⟨1| = I/2 — measurement has increased the mixedness from purity 1 to purity 1/2. This is the density-matrix statement of wavefunction collapse: measurement is an entropy-producing, information-extracting map.

## 15. Conceptual Checklist: Measurement vs Decoherence

A common confusion: both measurement and decoherence are non-unitary, but they differ fundamentally.

| Aspect | Projective measurement | Decoherence |
|---|---|---|
| Cause | Deliberate readout apparatus | Uncontrolled environment |
| Information | Extracted to observer | Lost to environment |
| Reversibility | Irreversible (in practice) | Irreversible for all practical purposes |
| Post-state | Eigenstate of measured observable | Pointer-state mixture |
| Usefulness | Algorithm output | Noise to be corrected |

Both are described by the same mathematical machinery (Kraus operators / quantum channels) — the difference is epistemic: measurement produces classical information for us, decoherence produces correlations with an environment we ignore (tracing it out yields the same mathematical form as an unobserved measurement).

## 16. Additional Exercises

7. Compute the post-measurement states and probabilities when ρ = (3/4)|0⟩⟨0| + (1/4)|1⟩⟨1| is measured in the X basis {|+⟩,|−⟩}.
8. Show that the depolarizing channel with p = 2/3 maps every input state to I/2 (the completely depolarizing channel) and verify complete positivity.
9. For the amplitude damping channel, find the fixed point (steady state) and show it is |0⟩⟨0|.
10. Explain why the CHSH value 2√2 cannot be exceeded by any quantum state — what property of quantum mechanics enforces the Tsirelson bound?
11. A qubit undergoes phase damping with ⟨ρ₀₁(t)⟩ = ρ₀₁(0)e^{−t/T₂}. After time t = T₂, what fraction of the original coherence remains? After 2T₂?
12. Argue why entanglement alone does not enable faster-than-light signaling, using the no-signaling calculation for a specific measurement choice.

## 17. Measurement in Quantum Algorithms — Practical Notes

### 17.1 Mid-Circuit Measurement and Reset

Modern hardware supports mid-circuit measurement — measuring a qubit, reading the classical outcome, and continuing the computation (unlike the textbook model where all measurements are terminal). This enables dynamic circuits: conditional operations based on measurement outcomes, qubit reuse via reset, and feed-forward error correction. Superconducting processors with fast readout (~100 ns) and real-time classical processing can execute thousands of measurement-conditioned operations within a coherence window.

### 17.2 Measurement Errors and Mitigation

Real measurements are imperfect: a qubit in |0⟩ may be reported as 1 with probability ε₀, and vice versa. Readout fidelities of 95–99% are typical. Mitigation strategies:

- **Calibration matrices**: measure known states, build confusion matrix, invert classically.
- **Single-shot vs. averaged readout**: repeated measurements of the same state (for QEC syndromes) average out noise.
- **Dispersive readout optimization**: tune measurement power/duration to maximize SNR while minimizing back-action on the qubit.

### 17.3 The Measurement Problem — Modern View

The "measurement problem" (why definite outcomes emerge from unitary evolution) is less central in quantum information theory than in foundations: the operational answer is that measurement is a physical process — system + apparatus + environment — described by the same quantum mechanics, and decoherence explains why the apparatus ends up in a definite state. Interpretations (Copenhagen, many-worlds, QBism, objective collapse) differ on ontology but agree on the mathematics used for computation.
