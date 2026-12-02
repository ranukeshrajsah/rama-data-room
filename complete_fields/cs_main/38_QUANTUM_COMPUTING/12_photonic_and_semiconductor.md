---
id: qc-012
title: "Photonic and Semiconductor Quantum Computing"
domain: "Quantum Computing"
subdomain: "Quantum Hardware"
abstract: "Alternative quantum computing platforms: photonic quantum computers using single photons, semiconductor spin qubits in quantum dots, and topological qubits based on Majorana fermions."
keywords: ["photonic quantum computing", "single photon", "boson sampling", "semiconductor qubit", "quantum dot", "spin qubit", "topological qubit", "Majorana"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "O'Brien, J.L. (2007). 'Optical quantum computing'. Science."
  - "Loss & DiVincenzo (1998). 'Quantum computation with quantum dots'. PRA."
  - "Kitaev (2003). 'Fault-tolerant quantum computation by anyons'. Annals of Physics."
  - "Xanadu and PsiQuantum documentation."
verification_status: "unverified_draft"
evidence_class: "experimentally_demonstrated"
related: ["qc-002", "qc-007", "qc-010", "qc-011", "qc-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/38_QUANTUM_COMPUTING/12_photonic_and_semiconductor.md
document_type: document
last_reviewed: 2026-11-25
---

# Photonic and Semiconductor Quantum Computing

## 1. Photonic Quantum Computing

### 1.1 Principle

Photonic quantum computers use single photons as qubits. Photons are naturally isolated from the environment, enabling room-temperature operation and long-distance communication.

### 1.2 Qubit Encoding

- **Polarization**: Horizontal/vertical polarization.
- **Path**: Different optical paths.
- **Time-bin**: Different arrival times.
- **Frequency**: Different frequencies.

### 1.3 Linear Optical Quantum Computing (LOQC)

LOQC uses only linear optical elements (beam splitters, phase shifters) plus single-photon sources and detectors:

- **Single-qubit gates**: Waveplates, phase shifters.
- **Two-qubit gates**: Probabilistic via Hong-Ou-Mandel interference.
- **Measurement**: Single-photon detectors.

### 1.4 Boson Sampling

Boson sampling is a task believed to be classically hard but efficiently implementable with linear optics:

- **Task**: Sample from output distribution of photons through linear interferometer.
- **Advantage**: Exponential speedup over classical for specific instances.
- **Demonstrations**: Quantum advantage claimed by multiple groups.

### 1.5 Advantages

- **Room temperature**: No cryogenics needed.
- **Long-distance**: Photons travel through fiber/air.
- **Integration**: Silicon photonics enables integration.

### 1.6 Challenges

- **Probabilistic gates**: Two-qubit gates succeed with probability <1.
- **Photon loss**: Photons are easily lost.
- **Scalability**: Hard to generate and detect many photons.

### 1.7 State-of-the-Art

- **Xanadu**: Borealis, 216 modes.
- **PsiQuantum**: Developing fault-tolerant photonic.
- **Chinese Academy of Sciences**: Jiuzhang boson sampler.

## 2. Semiconductor Spin Qubits

### 2.1 Principle

Electrons or holes confined in semiconductor quantum dots serve as qubits. Spin states encode quantum information.

### 2.2 Quantum Dots

- **Structure**: Semiconductor nanostructures confining electrons.
- **Types**: GaAs/AlGaAs, Si/SiGe, InAs/InP.
- **Size**: ~10–100 nm.

### 2.3 Qubit Encoding

- **Electron spin**: Spin up/down.
- **Hole spin**: Heavy/light hole states.
- **Valley states**: Si quantum dots have valley degeneracy.

### 2.4 Control and Measurement

- **Control**: Electric fields (spin-orbit coupling) or magnetic fields (ESR).
- **Measurement**: Spin-to-charge conversion, Pauli spin blockade.

### 2.5 Advantages

- **CMOS compatibility**: Can leverage semiconductor fabrication.
- **Small size**: Quantum dots are nanoscale.
- **Scalability**: Potential for large-scale integration.

### 2.6 Challenges

- **Coherence**: Limited by nuclear spins and charge noise.
- **Control**: Requires precise voltage/pulse control.
- **Readout**: Destructive measurement.

### 2.7 State-of-the-Art

- **Intel**: Tunnel Falls processor (12 qubits).
- **HRL**: Silicon spin qubits.
- **QuTech**: Delft quantum dot qubits.
- **SiSC**: Silicon spin qubit foundry.

## 3. Topological Qubits

### 3.1 Principle

Topological qubits encode information in topological properties of the system, providing intrinsic fault tolerance.

### 3.2 Majorana Fermions

Majorana fermions are their own antiparticles:

- **Non-Abelian statistics**: Exchange operations perform quantum gates.
- **Topological protection**: Information stored in global properties.
- **Candidates**: Semiconductor-superconductor hybrids, fractional quantum Hall.

### 3.3 Advantages

- **Intrinsic fault tolerance**: Topological protection.
- **Long coherence**: Topological states are robust.

### 3.4 Challenges

- **No confirmed realization**: Majorana fermions not yet unambiguously demonstrated.
- **Fabrication**: Requires precise materials engineering.
- **Measurement**: Topological charge measurement is difficult.

### 3.5 State-of-the-Art

- **Microsoft**: Majorana-based topological qubit program.
- **Delft**: Majorana experiments.
- **Purdue**: Topological quantum computing research.

## 4. Comparison of Platforms

| Platform | Strengths | Weaknesses | Maturity |
|----------|-----------|------------|----------|
| Photonic | Room temp, long distance | Probabilistic gates | Medium |
| Semiconductor | CMOS compatible, small | Coherence, control | Low |
| Topological | Intrinsic fault tolerance | Not realized | Very low |

## 5. Hybrid Approaches

### 5.1 Photonic-Superconducting

Use photonics for communication, superconducting for computation.

### 5.2 Spin-Photon

Use spin qubits for computation, photons for communication.

## 6. Summary

Photonic quantum computing offers room-temperature operation and long-distance communication but faces challenges with probabilistic gates and photon loss. Semiconductor spin qubits promise CMOS compatibility and scalability but struggle with coherence and control. Topological qubits could provide intrinsic fault tolerance but remain unproven. Each platform has distinct advantages and challenges, and the future of quantum computing may involve hybrid approaches combining multiple technologies.

## 7. Linear Optical Quantum Computing in Depth

### 7.1 The Beam Splitter Unitary

A lossless beam splitter is a two-mode linear optical element. In the Heisenberg picture it transforms the mode operators as

    a_out = t·a_in + r·b_in,   b_out = −r*·a_in + t*·b_in,

with |t|² + |r|² = 1. A 50:50 beam splitter has t = r = 1/√2. Phase shifters and waveplates act diagonally on modes or polarizations, so arbitrary single-qubit unitaries on polarization/path qubits are easy. The difficulty is entirely in the two-qubit interaction.

### 7.2 Hong–Ou–Mandel Interference

When two indistinguishable photons enter a 50:50 beam splitter simultaneously, one in each input port, they **bunch**: both exit through the same output port. The probability of one photon in each output is P_coincidence = |t r* − r t*|²·(...) → for identical photons the amplitude for the |1,1⟩ output vanishes due to destructive interference of the two paths (both-transmit vs both-reflect), a purely quantum effect with no classical analog. HOM interference is the entangling resource of LOQC: it converts which-path information into polarization/path entanglement when the photons are non-identical or when combined with polarizing elements.

### 7.3 The KLM Scheme

Knill, Laflamme and Milburn (2001) proved that linear optics + single-photon sources + detectors + **measurement-induced nonlinearity** is universal for quantum computation. The trick: a two-photon interference event acts as a probabilistic entangling gate (the "NS gate" — a nonlinear sign shift on the |2⟩ component, applied via ancilla photons and post-selection). KLM gates succeed with probability 1/4 to 1/16 depending on construction, but **teleportation converts probabilistic gates into near-deterministic ones**: gate failures are detected (lost photons) and the computation is teleported forward until success. The resource cost is enormous — thousands of ancilla photons per logical gate — which is why LOQC has not yet produced a general-purpose machine, though the underlying primitives (HOM interference, fusion gates, cluster-state generation) are actively used in photonic quantum computing and boson sampling.

### 7.4 Fusion and Cluster States

A more practical route builds **cluster states** — large entangled graph states of photons — by fusing smaller entangled resource states via Bell-state measurements on photons. Each fusion succeeds probabilistically (~50% for type-I fusion on dual-rail qubits), but failure merely removes a photon and is heralded; by generating the cluster in a streaming fashion and switching feed-forward, large cluster states can be built with polynomial overhead. Measurement-based quantum computing (MBQC, the one-way quantum computer of Raussendorf and Briegel) then runs the computation by single-qubit measurements alone, with feed-forward rotations implementing the gates. This is the architecture pursued by Xanadu (continuous-variable) and PsiQuantum (dual-rail, matter-based sources and detectors).

## 8. Boson Sampling and Gaussian Boson Sampling

### 8.1 The Computational Problem

Boson sampling (Aaronson & Arkhipov, 2011) asks: given n single photons sent into an m-mode linear interferometer described by a Haar-random unitary U (m ≫ n), sample from the output photon-number distribution. The probability of output configuration S is |Per(U_S)|²/n!, where Per is the matrix permanent — a #P-hard quantity to compute exactly, unlike the determinant which governs fermions and is polynomial-time computable. No known classical algorithm samples this distribution efficiently; the best classical approaches scale exponentially in n (with the best algorithms running roughly in time scaling like 2^n·poly for n-photon instances via tensor-network or truncated methods).

### 8.2 Gaussian Boson Sampling

Gaussian boson sampling replaces Fock-state inputs with squeezed vacuum states and uses photon-number-resolving detectors. Its output probabilities are given by **hafnians** of submatrices of the covariance matrix — also #P-hard. GBS is easier to implement (squeezed states are readily generated, no single-photon sources needed) and has driven the Jiuzhang/Borealis quantum-advantage experiments, though the boundary between "quantum advantage" and "classically simulable with approximations" remains contested for specific instance sizes.

### 8.3 Photonic Sources and Detectors

- **Single-photon sources**: spontaneous parametric down-conversion (SPDC) produces photon pairs probabilistically; semiconductor quantum dots can emit near-deterministic single photons but with purity/decoherence challenges. True on-demand sources remain a bottleneck.
- **Detectors**: superconducting nanowire single-photon detectors (SNSPDs) achieve >90% efficiency with low dark counts but require cryogenics (~2 K); the "room temperature" advantage of photonics applies to the computation, not necessarily the detection.
- **Loss**: every optical element, fiber coupling, and detector inefficiency attenuates the signal; loss tolerance of boson sampling degrades the quantum advantage claim unless loss is below a threshold scaling with n.

## 9. Semiconductor Spin Qubits in Depth

### 9.1 Loss–DiVincenzo Criteria

The 1998 Loss–DiVincenzo paper established the requirements for a viable semiconductor qubit: (1) a scalable physical system with well-characterized qubits; (2) initialization to a known state; (3) long decoherence times relative to gate times; (4) universal gate set; (5) qubit-specific measurement. Spin qubits in quantum dots satisfy most of these and uniquely offer **CMOS-compatible fabrication** — the same lithography, epitaxy, and integration techniques used for classical chips.

### 9.2 Encoding and Control

An electron spin in a quantum dot provides a natural two-level system (spin up/down), but the energy splitting from a static magnetic field (~28 GHz/T for electrons) is awkward for control. Two dominant control approaches:

- **Electric-dipole spin resonance (EDSR)**: oscillating magnetic field gradients or spin–orbit coupling convert microwave electric fields into effective magnetic fields, enabling electron-spin resonance at ~10–40 GHz.
- **Exchange interaction**: bringing two electrons' wavefunctions into overlap produces a Heisenberg exchange coupling J that splits the singlet/triplet states; pulsing the inter-dot barrier implements √SWAP or CZ-like gates in ~10–100 ns.

### 9.3 Silicon and the Valley Problem

Si/SiGe quantum dots are attractive for coherence — silicon can be isotopically purified to remove ²⁹Si nuclear spins, and the conduction band has weak spin–orbit coupling — but the conduction band minimum has **sixfold valley degeneracy**, creating additional low-lying states that cause leakage and dephasing unless valley splitting exceeds the electron temperature. Interface quality and strain engineering determine whether valley splitting is large enough; this remains a central materials challenge. GaAs dots have strong spin–orbit coupling (fast gates) but suffer from hyperfine coupling to Ga/As nuclei; isotopic purification is impossible, so dynamical decoupling and nuclear-spin narrowing are used.

### 9.4 Readout and State of the Art

Readout converts spin to charge: a spin-dependent tunneling rate into a reservoir or neighboring dot produces a measurable current, or Pauli spin blockade maps spin states to charge configurations detectable by nearby charge sensors (quantum point contacts or radio-frequency reflectometry). Fidelities of ~95–99% are typical; single-shot readout takes ~1–10 μs. Intel demonstrated a 12-qubit Si/SiGe "Tunnel Falls" device with foundry-fabricated dots, and academic groups have demonstrated two-qubit gate fidelities above 99% and small error-corrected demonstrations, though the platform trails superconducting and atomic systems in demonstrated algorithmic capability.

## 10. Topological Qubits

### 10.1 The Idea

Topological quantum computation (Kitaev, 1997–2003) stores quantum information in the **topological degeneracy** of a many-body system — states that differ only by nonlocal properties and are therefore immune to local perturbations. The canonical example is the Kitaev chain: a 1D p-wave superconductor supporting zero-energy Majorana modes γ₁, γ₂ at its ends. Each pair of spatially separated Majoranas encodes one logical qubit; local noise cannot couple them because they are far apart.

### 10.2 Braiding and Non-Abelian Statistics

Quantum gates are implemented by **braiding** — physically exchanging Majorana modes — which implements unitary operations in the degenerate ground-state manifold. For Ising anyons (the expected statistics of Majorana zero modes), braiding yields only Clifford gates; universality requires supplementing with magic-state distillation or using richer anyon types (e.g., Fibonacci anyons in fractional quantum Hall systems at ν = 12/5, whose braiding is universal).

### 10.3 The Experimental Situation

Candidate platforms include semiconductor–superconductor nanowires (InAs/Al, InSb/Al) in magnetic fields, fractional quantum Hall heterostructures, and topological insulator edges. Experiments have observed zero-bias conductance peaks and related signatures consistent with Majorana zero modes, but the evidence has remained **controversial and ambiguous** — alternative explanations (Andreev bound states, disorder-induced trivial zero modes) reproduce many signatures. A definitive demonstration requires either braiding experiments showing non-Abelian statistics or improved materials with cleaner signatures. Microsoft's topological-qubit program is the most heavily funded industrial effort, but no operational topological qubit exists as of this writing. The payoff if realized is substantial: braiding gates are topologically protected and potentially fault-tolerant at the physical level.

## 11. Platform Decision Framework

| Criterion | Photonic | Semiconductor Spin | Topological |
|---|---|---|---|
| Qubit lifetime | Photons don't decohere en route; memory needs matter qubits | T₂ ~ ms–s (isotopically pure Si) | Topologically protected (theoretical) |
| Gate speed | ns–μs (probabilistic) | ns–100 ns | ~μs (braiding) |
| Connectivity | Reconfigurable (measurement-based) | Nearest-neighbor (exchange) | Nonlocal (braiding) |
| Fabrication | Silicon photonics mature | CMOS foundry compatible | Exotic heterostructures |
| Room temperature? | Mostly yes (detectors excepted) | Needs ~100 mK dilution | Needs ~10–50 mK |
| Maturity | Boson sampling demonstrated; universal QC early | Few-qubit demonstrations | No confirmed qubit |

## 12. Exercises

1. **Beam splitter.** Show that a 50:50 beam splitter transforms |1,0⟩ to (|1,0⟩ + i|0,1⟩)/√2 and derive the HOM bunching result for two input photons.

2. **Permanent vs determinant.** Explain why boson sampling probabilities involve the permanent (not the determinant) and why computing the permanent of an n×n complex matrix is #P-hard while the determinant is polynomial.

3. **Loss–DiVincenzo checklist.** Score trapped-ion, superconducting, and semiconductor-spin platforms against the five Loss–DiVincenzo criteria; identify which criterion is hardest for each.

4. **Valley splitting.** A Si/SiGe dot has valley splitting Δ_v = 50 μeV and electron temperature T_e = 100 mK (k_BT ≈ 8.6 μeV). Estimate the valley-state thermal occupation and explain why Δ_v ≫ k_BT is desired.

5. **Majorana braiding.** Describe qualitatively how exchanging two Majorana zero modes γ₁, γ₂ implements the unitary exp(πγ₁γ₂/4) and why this operation squares to a phase (up to sign) — i.e., why braiding statistics are non-Abelian only for ≥3 anyons in 2D.

6. **Photon loss budget.** A boson-sampling experiment loses photons with probability p per mode. For n = 50 photons through m = 100 modes with per-element transmission η = 0.97, estimate the probability that all photons survive and discuss implications for quantum-advantage claims.

## 13. Further Reading

- O'Brien (2007), "Optical quantum computing", Science — LOQC overview.
- Knill, Laflamme & Milburn (2001), "A scheme for efficient quantum computation with linear optics", Nature — KLM.
- Aaronson & Arkhipov (2011), "The computational complexity of linear optics", Theory of Computing — boson sampling.
- Madsen et al. (2022), "Quantum computational advantage with photons", Nature — Borealis/GBS.
- Loss & DiVincenzo (1998), "Quantum computation with quantum dots", PRA — semiconductor qubits.
- Burkard, Ladd, Pan & Nichol (2023), "Semiconductor spin qubits", Reviews of Modern Physics — modern review.
- Alicea (2012), "New directions in the pursuit of Majorana fermions in solid state systems", Reports on Progress in Physics — topological qubits.
- Nayak, Simon, Stern, Freedman & Das Sarma (2008), "Non-Abelian anyons and topological quantum computation", Reviews of Modern Physics — theory of braiding.

## 14. Hybrid Architectures in Practice

The most realistic near-term role for these platforms is **not** standalone universal quantum computers but specialized modules inside a heterogeneous stack:

- **Photonic interconnects** are the natural "quantum network card" — single photons interface with matter qubits (superconducting, atomic, or spin) through cavity-QED-style transducers, enabling entanglement distribution between processors. Efficient microwave-to-optical transduction is an active research area with current efficiencies still far from the ~50%+ needed for fault-tolerant links.
- **Boson sampling and Gaussian boson sampling** are already useful as specialized samplers — not for general computation but for demonstrating quantum advantage and potentially for specific sampling tasks (e.g., molecular vibronic spectra, where GBS has been proposed as a simulation tool).
- **Semiconductor spin qubits** are the natural candidate for **co-packaged quantum–classical integration**: because they fabricate on the same semiconductor processes as control electronics, a spin-qubit chip could in principle sit beside cryogenic CMOS control, dramatically reducing wiring — the same problem superconducting processors face at a much harder scale.
- **Topological qubits**, if realized, would collapse much of the error-correction overhead rather than compete with other platforms — their value proposition is orthogonal.

## 15. Outlook

The honest assessment: photonics will likely keep its niche in communication, networking, and specialized sampling rather than universal computing, unless deterministic photon sources and near-lossless circuits mature dramatically. Semiconductor spin qubits are the sleeper platform — their CMOS compatibility is a unique long-term advantage, and the field's fidelity trajectory has been steep, but they remain several years behind in demonstrated capability. Topological qubits are the high-risk, high-reward option: a confirmed Majorana qubit would be a field-defining event, but the experimental record to date argues for patience. The broader lesson for quantum engineering is that **no single platform wins on all axes** — speed, fidelity, connectivity, temperature, and manufacturability trade off against each other — which is why the industry is converging on modular, heterogeneous architectures rather than a single "winner."

## 16. Cross-Platform Synthesis

Read together, these three platforms illustrate a general pattern in quantum hardware: **each platform optimizes a different point in the trade-off space**, and no amount of engineering eliminates the fundamental compromises. Photonics trades determinism for connectivity and temperature; semiconductor spins trade gate speed for manufacturability; topological qubits trade maturity for a theoretical error-immunity that may never materialize. The practical consequence is that the "quantum computer" of the future is likely not a monolithic machine but a **heterogeneous system** — perhaps superconducting or atomic compute modules connected by photonic links, with spin qubits integrated where classical electronics already live. Understanding these platforms individually is therefore not just academic: it is the vocabulary needed to evaluate which combinations will actually work.
