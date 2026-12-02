---
title: "PHYSICS DOMAIN 24 — QUANTUM INFORMATION PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/installments/PHYS-D24-Inst-01.md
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
actual_word_count: "~7,000 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 12 (per TOC_AND_ALLOCATION)"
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
ACTUAL WORD COUNT:      ~7,000 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 12 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Graduate-level quantum mechanics (PHYS-D20): Hilbert
                        space, density matrices, spin-1/2, measurement postulates;
                        linear algebra and tensor products; elementary probability
                        theory and Shannon information theory
PRIMARY SUBJECTS:       quantum states and entanglement; quantum gates and circuits;
                        quantum error correction; quantum communication and networks;
                        quantum metrology; quantum Shannon theory; quantum complexity
RELATED DOMAINS:        PHYS-D15, PHYS-D20, PHYS-D21, PHYS-D25, PHYS-D26, PHYS-D27,
                        PHYS-D29, PHYS-D30, PHYS-D34, PHYS-D42, PHYS-D44, PHYS-D46,
                        PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Hilbert spaces, tensor products, operator theory,
                        density matrices, CPTP maps, group theory (Clifford/Pauli),
                        Fisher information, coding theory
EXPERIMENTAL REQUIREMENTS: None assumed for Installment 1; experimental
                        foundations documented from Part 8
PRIMARY SOURCES:        Einstein–Podolsky–Rosen Phys. Rev. 1935; Bell Physics
                        1964; Clauser–Horne–Shimony–Holt PRL 1969; Clauser–Horne
                        PRD 1974; Bell's collected essays 1987; Wootters 2017 history
SECONDARY SOURCES:      Nielsen & Chuang 2010; Watrous 2018; Wilde 2017;
                        Preskill lecture notes; Mermin 2007; Shimony 2014;
                        Pais 1982; Kragh 1999; Aaronson 2013
KNOWN LIMITATIONS:      Installments 2–12 pending; Parts 2b–15 incomplete;
                        Bell-test experimental literature deferred to Installment 2
NEXT INSTALLMENT:       PHYS-D24-Inst-02.md (Part 2 Part B §§2.3–2.4: quantum
                        cryptography 1970–1992 + algorithms/teleportation
                        1982–1997; Part 2 Part C §§2.5–2.9: QEC, platforms,
                        networks, NISQ era, controversies)
```

**Installment:** 01 · **Parts covered:** Part 1 complete (§§1.1–1.7); Part 2 Part A (§§2.1–2.2.2: precursors 1900–1934 and the EPR/completeness debate through Bell 1964 and CHSH 1969) · **Evidence classification:** claims carry Level A–E epistemic tags and `[D24-Bnn]` bibliography keys per standards addendum S2.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D24 Quantum Information Physics: Rabi oscillations P_e(t)=sin²(Ωt/2)](assets/plots/qubit_rabi.png) <!-- asset:PHYS-D24-qubit_rabi.png -->
## 1.1 Formal definition and etymology

### 1.1.1 What quantum information is

**Quantum information** is information — meaning any distinguishable, copyable-in-principle, measurable-about-a-system content — whose carrier obeys the laws of quantum mechanics rather than classical mechanics. The minimal concrete realization is the **qubit**: a two-level quantum system whose state is a unit vector in a two-dimensional complex Hilbert space, conventionally spanned by |0⟩ and |1⟩ (Level A; src: [D24-B80], [D24-B81]). A general qubit state is a superposition α|0⟩ + β|1⟩ with |α|² + |β|² = 1; unlike a classical bit, which is *either* 0 or 1, the qubit exists in a continuum of superposition states parameterized by two real angles on the Bloch sphere (Part 3 develops the full state formalism).

The discipline asks a precise question set: given quantum states, unitary dynamics, and measurements, what information-processing tasks become possible that are impossible, or impossible efficiently, classically? The answer, accumulated over nine decades, is a small but rigorous catalog: unconditionally secure key distribution (BB84, E91), exponential speedups for factoring and order-finding (Shor) and hidden-subgroup problems, quadratic search speedup (Grover), teleportation of quantum states, entanglement-enhanced sensing below the standard quantum limit, and fault-tolerant quantum computation via quantum error correction. Each item is developed in later parts; the point here is that quantum information is not a metaphor — every claimed capability rests on a theorem or a published experiment with stated evidence level.

### 1.1.2 Why a physics discipline

Quantum information physics is distinguished from its parent — quantum mechanics (PHYS-D20) — and from its mathematical superstructure — quantum information *theory* — by its subject matter. The theory treats abstract Hilbert spaces and channel maps; the physics treats the physical systems that instantiate them: trapped ions, superconducting circuits, neutral-atom arrays, photonic modes, spin ensembles. The relevant questions are therefore physical: What Hamiltonian implements a two-qubit entangling gate? What is the T₁ and T₂ of this qubit under this noise spectrum? What is the photon-loss probability per kilometer of fiber? What fidelity does this surface code achieve at physical error rate p? What is the quantum Fisher information of this squeezed state under this decoherence model?

The boundary is operational rather than doctrinal. Quantum mechanics supplies the axioms — states, unitary evolution, measurement — and the information-theoretic program supplies the resource accounting — entanglement, coherence, channel capacity — but the *physics* of quantum information lives in the device layer: platform Hamiltonians, noise channels, error-correction thresholds, metrological limits, and the engineering trade-offs among them. Where the algorithms themselves are concerned, the division of labor is explicit: algorithmic correctness and asymptotic complexity are computer science and are cited as inputs; this treatise owns the *physical resource demands* — gate counts, circuit depth, connectivity requirements, coherence budgets — of those algorithms.

A concrete illustration of the boundary: consider implementing the two-qubit entangling gate CNOT on a superconducting transmon processor. The quantum information scientist knows CNOT is a Clifford gate that maps |a,b⟩ → |a, a⊕b⟩ and is essential for universality; the quantum information *physicist* asks which microwave pulse sequence on the coupled transmon Hamiltonian H = Σᵢ(ωᵢaᵢ†aᵢ + (αᵢ/2)aᵢ†aᵢ†aᵢaᵢ) + g(a₁†a₂ + a₁a₂†) realizes it, what the residual ZZ coupling does to spectator qubits, and how the gate error ε compares to the surface-code threshold p_th ≈ 1% (the precise value is code- and architecture-dependent; see Part 5). The algorithm designer never needs to know the pulse shape; the device physicist never needs to know which algorithm will run. D24 owns the middle layer — the physical implementation, the noise budget, and the fidelity accounting — that connects the two.

### 1.1.3 Relationship to neighboring disciplines

The neighbor relations are fixed by the reconnaissance boundary rulings (plan/RECONNAISSANCE.md §7) and restated here:

- **Quantum mechanics (D20).** D20 ends at single-particle and N-body formalism: states, dynamics, measurement postulates. D24 takes the same Hilbert-space mathematics into the composite-system regime and asks what entanglement, multi-party measurement, and engineered open-system dynamics permit. D20 supplies the toolkit; D24 supplies the information-theoretic questions and their physical answers.
- **Foundations of quantum theory (D25).** D25 owns the measurement problem, interpretations of quantum mechanics, the philosophical analysis of Bell's theorem, decoherence-as-emergence-of-classicality, and quantum Darwinism. D24 uses Bell inequalities in a strictly operational role — as *device-independent certification* tools whose violation certifies non-classical correlations usable for cryptography — and treats decoherence as a noise-engineering constraint (Kraus channels, T₁/T₂ budgets), not as a foundational problem.
- **Quantum optics (D15) and AMO physics (D44).** D15 owns the quantum theory of light — Fock states, coherent and squeezed states, photon statistics. D44 owns laser cooling, trapping, and precision AMO techniques. D24 treats photonic qubits, squeezed-light metrology, and AMO platforms only insofar as they function as information carriers and sensors.
- **Condensed matter and materials (D26–D30).** Band structure, superconductivity, mesoscopic transport, and defect physics belong to D26–D30; D24 treats qubit effective Hamiltonians (transmon, fluxonium, donor spin, NV center) and their coherence parameters, citing the material physics.
- **Quantum field theory (D21) and quantum gravity (D46).** QFT proper — Fock space, canonical quantization, renormalization — is D21; the holographic/error-correction connection between quantum gravity and quantum codes is D47, with black-hole information in D34/D46. D24 owns quantum error-correcting codes as physics in their own right.
- **Computational physics (D42).** Classical simulation of quantum systems — tensor networks, stabilizer simulators, exact diagonalization — is D42; quantum *simulation by quantum systems* (digital, analog, variational) is D24.
- **Computer science.** Algorithm design, complexity classes (BQP, QMA), and cryptographic proof techniques are cited as inputs; their formal development is not re-derived here.

### 1.1.4 Etymology

The name encodes its history. **Quantum** enters physics through Max Planck's 1900–1901 analysis of blackbody radiation, in which energy exchange between matter oscillators and the electromagnetic field occurs in finite parcels that Planck called *quanta* (from Latin *quantus*, "how much"); the term was fixed by Einstein's 1905 light-quanta hypothesis and is now universal (Level A; primary sources → PHYS-D20; historical context in [D24-B137], [D24-B138]). **Information** entered physics through Claude Shannon's 1948 mathematical theory of communication, which made information a measurable physical quantity — bits, entropy, channel capacity — rather than a colloquial term. The compound **quantum information** was coined in the late 1970s–1980s as the program — Wiesner's conjugate coding (~1970, published 1983), Bennett and Brassard's BB84 (1984), Ekert's E91 (1991) — moved from metaphor to protocol. The discipline name as used here, *quantum information physics*, is this corpus's designation for the physical layer of that program: not the abstract theory of quantum channels but the devices, Hamiltonians, noise processes, and experiments that make the theory operational.

## 1.2 Objects of study and central questions

### 1.2.1 Quantum systems as information carriers

The fundamental carriers are:

- **Qubits** — two-level systems: spin-½ particles, photon polarizations, superconducting Josephson-junction circuits, trapped-ion hyperfine or optical transitions, neutral-atom internal states. A qubit's state space is ℂ²; n qubits span (ℂ²)⊗ⁿ ≅ ℂ^{2ⁿ}.
- **Qudits** — d-level generalizations (photon number states, angular-momentum states, multilevel atoms); their state space is ℂ^d. Qudits offer denser encoding and native qudit gates but are experimentally less mature.
- **Continuous-variable modes** — quantized field modes (harmonic oscillators) with infinite-dimensional Hilbert spaces, used in CV-QKD, CV cluster-state computing, and squeezed-state metrology.
- **Ensembles and collective modes** — atomic ensembles, spin waves, and collective atomic excitations whose symmetric subspace behaves like a large-spin qudit; central to quantum memories and repeater architectures.

Each carrier is instantiated by a physical Hamiltonian whose parameters — transition frequency, anharmonicity, coupling strength, coherence times — determine what gates are available and how noisy they are.

### 1.2.2 What can be computed, communicated, sensed, corrected

The four capability questions organize the entire treatise:

- **Computed:** which functions admit efficient quantum algorithms? Shor's algorithm factors integers in polynomial time — a super-polynomial advantage over all known classical algorithms (Level A as an algorithm; hardware feasibility is an open engineering question). Grover's search gives a provable quadratic speedup. The complexity classes BQP and QMA bound what quantum computers can decide and verify; whether BQP ⊄ PH is open (Level D).
- **Communicated:** what rates does a quantum channel support? The Holevo bound caps accessible classical information at the von Neumann entropy difference; quantum capacity is given by coherent information regularized over channel uses; private capacity can exceed coherent information due to superadditivity — itself an open problem (Level A for the bounds' statements; Level D for superadditivity claims).
- **Sensed:** what is the best achievable precision for a parameter encoded in a quantum state? The quantum Cramér–Rao bound sets Δθ ≥ 1/√(νℱ_Q); entangled probe states (NOON states, spin-squeezed ensembles) can reach the Heisenberg scaling Δθ ~ 1/N in principle, but decoherence typically degrades this to the standard quantum limit 1/√N in practice (Level A for the bounds; Level B for achieved scaling; Level D for practical HL claims).
- **Corrected:** can noisy quantum evolution be made reliable? Yes, in principle: the threshold theorem guarantees that below a critical physical error rate, arbitrarily long quantum computations can be performed reliably using quantum error-correcting codes — provided the overhead is affordable, which is the central open engineering problem.

### 1.2.3 The resource viewpoint

The deepest structural insight of the field is that quantum information processing is **resource accounting**. The resources are:

- **Entanglement** — non-classical correlations between subsystems, quantified by entanglement entropy, concurrence, negativity, tangle, and their many-body generalizations (Part 3). Entanglement is *consumed* by teleportation, *amplified* into metrological advantage, and *protected* by error correction.
- **Coherence** — the phase relationships between superposition components; lost to dephasing (T₂ processes), the dominant noise in most qubit platforms.
- **Purity** — the distance of a state from being a mixture; lost to relaxation (T₁ processes) and entanglement with the environment.
- **Non-Clifford operations / magic** — the resource that promotes Clifford circuits (efficiently simulable classically) to universal quantum computation; magic states must be distilled at cost.
- **Classical communication** — two bits of classical communication plus one shared Bell pair suffice to teleport one qubit; classical communication is a *free but limited* resource in most protocols.
- **Energy and time** — every gate consumes energy and takes time; the product of gate fidelity and gate count versus coherence time T₂ is the central budget constraint of NISQ-era devices.

- **Entanglement** — non-classical correlations between subsystems, quantified by entanglement entropy, concurrence, negativity, tangle, and their many-body generalizations (Part 3). Entanglement is *consumed* by teleportation, *amplified* into metrological advantage, and *protected* by error correction.
- **Coherence** — the phase relationships between superposition components; lost to dephasing (T₂ processes), the dominant noise in most qubit platforms.
- **Purity** — the distance of a state from being a mixture; lost to relaxation (T₁ processes) and entanglement with the environment.
- **Non-Clifford operations / magic** — the resource that promotes Clifford circuits (efficiently simulable classically) to universal quantum computation; magic states must be distilled at cost.
- **Classical communication** — two bits of classical communication plus one shared Bell pair suffice to teleport one qubit; classical communication is a *free but limited* resource in most protocols.

This resource framing — entanglement as currency, coherence as fuel, magic as the non-stabilizer reagent — is what makes quantum information a physics discipline rather than a branch of logic: every resource has a Hamiltonian, a noise budget, and a measurable lifetime.

**Worked Example 1.1 — Bohr energy levels as a unit check (historical).** Bohr's quantization condition mvr = nℏ, combined with Coulomb force balance m_ev²/r = e²/(4πε₀r²), yields the hydrogen energy levels E_n = −m_e e⁴/(8ε₀²h²)·1/n² = −13.6 eV/n². The numerical coefficient is the Rydberg energy, R_∞hc ≈ 13.606 eV — a real, measured quantity (Level A; → D18 for atomic physics detail). The n = 3→2 transition gives ΔE = 13.6(1/4 − 1/9) eV = 13.6 × 5/36 eV ≈ 1.89 eV, corresponding to wavelength λ = hc/ΔE = (1240 eV·nm)/(1.89 eV) ≈ 656 nm — the Hα Balmer line, one of the most precisely measured spectral lines in physics. This example matters for quantum information not because Bohr's model is correct (it is superseded by Schrödinger's equation) but because it demonstrates the unit discipline this treatise will enforce throughout: every quantum-information claim must reduce to numbers with correct units — joules for energies, seconds for coherence times, dimensionless fidelities — that can be checked against CODATA constants and experimental datasheets.

## 1.3 Scope boundaries

The scope of this treatise is fixed by the reconnaissance rulings (plan/RECONNAISSANCE.md §2) and restated as the in-scope enumeration:

**In scope:**

1. The history of quantum information from Planck (1900) through the fault-tolerance era (2026), including the EPR–Bell–device convergence.
2. Quantum states and entanglement theory: qubits, qudits, density matrices, pure and mixed entanglement, entanglement measures and their operational meanings.
3. Quantum gates, circuits, and control: universal gate sets, Clifford+T, Solovay–Kitaev, Hamiltonian-level gate implementation, pulse-level control at survey level.
4. Quantum algorithms at the physical-resource level: Shor, Grover, QFT/QPE, amplitude amplification, walks, HHL, variational algorithms, quantum simulation — physical demands owned here, algorithmic correctness cited to CS.
5. Quantum error correction and fault tolerance: stabilizer formalism, CSS codes, surface/toric/color codes, quantum LDPC, magic-state distillation, threshold theorem, decoder physics.
6. Quantum communication and networks: BB84, E91, MDI-QKD, twin-field QKD, CV-QKD, decoy states, teleportation, entanglement swapping, quantum repeaters, quantum internet architectures.
7. Quantum metrology and sensing: Fisher information, SQL vs Heisenberg limit, spin squeezing, NOON states, entanglement-enhanced interferometry.
8. Quantum Shannon theory: Holevo bound, channel capacities, coherent/private/entanglement-assisted capacities, quantum relative entropy, data processing.
9. Quantum complexity theory at the physics-facing level: BQP, QMA-complete local Hamiltonian, quantum PCP conjecture, adiabatic mapping.
10. Hardware platforms at survey level: superconducting, trapped ions, neutral atoms, photonics, silicon spins, NV centers, topological qubits (the last flagged Level D/contested).
11. Quantum machine learning at interface level: variational classifiers, quantum kernels, QNN expressivity — with honest advantage assessment.
12. Open quantum systems and noise as QIP constraint: decoherence channels, Kraus operators, T₁/T₂/T₂*, dynamical decoupling, noise spectroscopy.

**Out of scope (deferrals):**

| Neighbor | Deferral |
|---|---|
| D20 Quantum Mechanics | Single-particle formalism, scattering, identical-particle second quantization |
| D25 Foundations | Measurement problem, interpretations, deep Bell-theorem analysis, decoherence-as-classicality |
| D15/D44 | Quantum optics formalism; AMO techniques (laser cooling, trapping, clocks) |
| D26–D30 | Condensed matter, band structure, superconductivity, mesoscopic transport, materials physics |
| D42 | Classical simulation of quantum systems (tensor networks, stabilizer simulation) |
| D47/D34/D46 | Holographic QEC, black-hole information, AdS/CFT |
| D48 | Dark-sector detection physics (quantum-enhanced sensing technique stays here) |
| CS | Algorithm design, complexity proofs, cryptographic protocol proofs |

**Correspondence limits:** classical information theory (Shannon 1948) is the classical limit of quantum Shannon theory; classical error-correcting codes are the classical limit of quantum codes. The quantum generalizations reduce to the classical ones when coherences vanish; this correspondence is used repeatedly as a sanity check throughout. The boundary with computer science deserves one further note: quantum algorithms are often presented as "quantum speedups" of classical algorithms, but the physically meaningful statement is about *resource consumption* — how many qubits, how much coherence time, how many error-corrected operations — not merely asymptotic query complexity. A Grover search on N items needs O(√N) oracle calls but also O(log N) qubits and circuit depth O(√N); whether that is *physically* faster than a classical parallel search depends on constants, connectivity, and error rates that only the physics layer can supply. This treatise therefore treats algorithmic complexity claims as motivation, never as evidence, and demands physical-resource accounting for every claimed advantage.

## 1.4 Why quantum information matters

### 1.4.1 The EPR→Bell→device convergence

The discipline's origin story is the most remarkable convergence in modern physics. In 1935, Einstein, Podolsky, and Rosen argued that quantum mechanics must be *incomplete* — that "elements of physical reality" exist which the wavefunction fails to describe [D24-B01]. Schrödinger coined *entanglement* (*Verschränkung*) for the correlation EPR had identified. Bohr replied that the EPR criterion of reality was itself ill-defined. Von Neumann claimed to prove no hidden-variable theory could reproduce quantum statistics — a proof Bell later showed to be flawed (Level A; [D24-B02], [D24-B135]).

In 1964, John Bell converted the metaphysical dispute into an experimental one: he derived an inequality that any local hidden-variable theory must satisfy, and showed quantum mechanics violates it [D24-B02]. The Clauser–Horne–Shimony–Holt (CHSH) reformulation (1969) made the test practical [D24-B03]. The experimental program that followed — Aspect's 1982 test with rapidly switched analyzers closing the locality loophole [D24-B05], Weihs et al.'s 1998 relativistically separated test [D24-B143], the three 2015 loophole-free tests [D24-B06, B07], and the 2022 Nobel Prize to Aspect, Clauser, and Zeilinger — established that nature is genuinely nonlocal.

The convergence is this: the same entanglement that Einstein found "spooky" turned out to be a *resource* — the fuel for teleportation, the key for unconditionally secure cryptography, the catalyst for metrological enhancement. What began as a paradox about the completeness of quantum mechanics became an engineering specification for quantum devices.

**Figure 1.1 — The EPR→Bell→device convergence (conceptual diagram).** The figure (described here; rendered version deferred to Part 13 archive) is a three-stage timeline diagram. Stage 1 (1935–1965): EPR paper → Schrödinger's entanglement coinage → Bohr's reply → von Neumann's flawed impossibility proof → Bohm's spin reformulation — labeled "metaphysical dispute." Stage 2 (1964–1995): Bell's inequality → CHSH/CH reformulations → Aspect/Weihs/loophole-free tests → Wiesner/BB84/E91 cryptography → teleportation proposal/experiment — labeled "experimental certification." Stage 3 (1995–2026): Shor/Grover algorithms → quantum error correction → repeaters/networks → NISQ and fault-tolerance era — labeled "engineering realization." Arrows connect stages, emphasizing that each stage converts the previous stage's conceptual puzzle into the next stage's technical specification. The figure's point: entanglement traveled from paradox to proof to product.

### 1.4.2 Cryptographic, computational, and sensing stakes

The stakes are concrete:

- **Cryptography:** Shor's algorithm, if implemented on a sufficiently large fault-tolerant quantum computer, factors RSA moduli and computes discrete logarithms in polynomial time — breaking RSA and ECC public-key cryptography. NIST finalized post-quantum cryptography standards FIPS 203/204/205 in August 2024, standardizing lattice-based and other PQC schemes designed to resist quantum attack [D24-B107] (Level A; institutional). QKD offers an information-theoretically secure alternative based on quantum mechanics rather than computational hardness — a qualitatively different security foundation. The two approaches are complementary, not competing: PQC protects existing infrastructure against a future quantum adversary; QKD provides security whose proof does not depend on computational assumptions at all. The "harvest now, decrypt later" threat — adversaries recording encrypted traffic today to decrypt it once quantum computers mature — is the operational driver of the current PQC migration.
- **Computation:** quantum simulation of quantum systems — chemistry, materials, nuclear physics — is the near-term application with the clearest physical motivation; Feynman's original 1982 observation that classical computers cannot efficiently simulate quantum systems remains the field's founding insight [D24-B17]. Beyond simulation, quantum algorithms for linear algebra (HHL [D24-B20]), optimization (QAOA [D24-B110]), and machine learning (quantum kernels [D24-B111]) are active research areas whose physical feasibility is assessed honestly in Part 9.
- **Sensing:** entanglement-enhanced metrology can in principle improve phase estimation beyond the standard quantum limit; LIGO's use of squeezed light (2013) demonstrated a deployed quantum-enhancement technique in gravitational-wave detection [D24-B78]. Atomic clocks — the most precise measurements in physics — are themselves quantum sensors whose stability is limited by quantum projection noise; entanglement and squeezing offer routes to further improvement (boundary with D44).

### 1.4.3 Role in the corpus

Within this physics corpus, D24 is the bridge between the microscopic quantum mechanics of D20 and the applied, materials, and frontier domains that consume quantum technologies. It supplies the physical layer for quantum technologies that D15 (optics), D26–D30 (materials), D42 (simulation), D44 (AMO), and D48 (dark-sector sensing) all draw upon. The treatise's obligation is to state what is established (Level A), what is strongly supported (Level B), what is model-dependent (Level C), what is active research (Level D), and what is speculative (Level E) — and to never blur these distinctions.

## 1.5 Branches and subdiscipline map

The fifteen branches identified in reconnaissance §3 organize the treatise:

1. **History of quantum information** (Part 2) — 1900–2026, EPR→Bell→device→QIP.
2. **Quantum states and entanglement theory** (Part 3) — qubits, qudits, density matrices, entanglement measures.
3. **Quantum gates, circuits, and control** (Part 3) — universal sets, Clifford+T, Solovay–Kitaev, Hamiltonian gates.
4. **Quantum algorithms at physical-resource level** (Parts 4, 6, 10) — Shor, Grover, QFT/QPE, variational, simulation.
5. **Quantum error correction and fault tolerance** (Parts 3, 5, 6, 7) — stabilizer, CSS, surface, LDPC, threshold.
6. **Quantum communication and networks** (Parts 3, 6, 7) — QKD families, repeaters, teleportation, quantum internet.
7. **Quantum metrology and sensing** (Parts 3, 5, 7) — Fisher information, SQL/HL, squeezing, NOON states.
8. **Quantum Shannon theory** (Parts 4, 5, 6, 10) — Holevo bound, capacities, coherent information.
9. **Quantum complexity theory** (Parts 4, 10) — BQP, QMA, quantum PCP, query complexity.
10. **Hardware platforms** (Part 10) — superconducting, ions, atoms, photonics, spins, topological.
11. **Open quantum systems and noise** (Part 7) — decoherence channels, T₁/T₂, dynamical decoupling.
12. **Quantum simulation** (Part 10) — digital, analog, digital-analog, variational.
13. **Experimental foundations** (Part 8) — landmark experiments, benchmarking.
14. **Quantum machine learning interface** (Part 9) — variational classifiers, kernels, QNNs.
15. **Current status and frontiers** (Parts 12, 14) — fault tolerance, advantage debates, networks.

## 1.6 Contemporary relevance and frontiers

As of the research cutoff (2026-11-24), the field's frontier status is:

- **Fault-tolerant quantum computing:** Google demonstrated the first below-threshold surface-code logical qubit in 2023 [D24-B59] and the Willow processor in 2024 showed below-threshold scaling [Level A as published; details in Part 8]. Quantinuum's trapped-ion systems have demonstrated fault-tolerant logical-qubit control [D24-B125, B126]. IBM's roadmap targets fault-tolerant utility-scale machines by decade's end. These are real milestones; the remaining gap is *overhead* — the physical qubit count required per logical qubit is still orders of magnitude above what a useful algorithm needs.
- **Quantum advantage:** random-circuit sampling experiments (Sycamore 2019 [D24-B54], Jiuzhang 2020 [D24-B55], Borealis 2022 [D24-B56], Zuchongzhi 2024) demonstrated computational tasks beyond exact classical simulation at the time of publication, though subsequent tensor-network counter-simulations narrowed the claimed advantage [D24-B58]. Whether *useful* quantum advantage — beyond sampling benchmarks — exists is open (Level D).
- **Quantum networks:** Micius satellite QKD [D24-B14, B15], 404-km fiber MDI-QKD [D24-B71], and twin-field QKD [D24-B51] are deployed demonstrations; a functional quantum repeater remains a grand challenge.
- **Topological qubits:** Microsoft's Majorana-1 announcement (Feb 2025) claims a topological qubit based on Majorana zero modes [D24-B127] — this is a **contested claim at Level D** pending independent verification; the treatise flags it explicitly wherever cited.
- **Quantum ML:** variational quantum algorithms and quantum kernels are active research areas [D24-B108–B112]; provable quantum advantage for machine learning remains unestablished (Level D/E).

## 1.7 Notation conventions

Fixed for the entire treatise (plan/RECONNAISSANCE.md §6):

- Computational basis |0⟩, |1⟩; Bloch sphere |ψ⟩ = cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩; |±⟩ = (|0⟩±|1⟩)/√2.
- Pauli matrices σ_x, σ_y, σ_z (also X, Y, Z); identity I.
- Density matrix ρ; purity Tr(ρ²); von Neumann entropy S(ρ) = −Tr(ρ log₂ρ).
- Entanglement measures: concurrence C, negativity N, logarithmic negativity E_N, entanglement entropy S(ρ_A), tangle τ.
- Quantum channels: Kraus operators {E_k}; CPTP maps; depolarizing channel parameter p.
- QEC: Pauli errors X, Y, Z; stabilizer group 𝒮; logical operators L̄; code parameters [[n,k,d]].
- Metrology: quantum Fisher info ℱ_Q; Cramér–Rao Δθ ≥ 1/√(νℱ_Q); SQL = 1/√N, HL = 1/N.
- Communication: BB84 bases {Z,X}; QBER; key rate (bits/s); fidelity F.
- Hardware: T₁ relaxation, T₂ dephasing, T₂* inhomogeneous, gate error ε, gate time t_g, coherence budget T₂/t_g.
- Units: SI; ℏ = 1.054571817×10⁻³⁴ J·s (exact, SI 2019); e, k_B, c exact post-2019 SI.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

## 2.1 Precursors: quantum theory formation (1900–1934)

The formation of quantum theory from 1900 to 1934 is treated in full in PHYS-D20; this section records only the milestones that matter for quantum information — the specific discoveries that later became the physical substrate of qubits, gates, and measurements.

### 2.1.1 The quantum hypothesis and early quantum mechanics

**Planck 1900/1901.** Max Planck's analysis of blackbody radiation introduced the quantum of action h = 6.62607015×10⁻³⁴ J·s (now exact by SI definition). Planck quantized the *energy exchange* between matter oscillators and the field, not the field itself — a distinction that mattered historically and matters conceptually: the quantum hypothesis was born as a boundary condition on energy transfer, the very kind of discrete, indivisible exchange that information theory later formalized as the bit. [Level A; primary → D20; historical context in [D24-B137], [D24-B138]].

**Einstein 1905.** Einstein's light-quanta hypothesis extended Planck's quantization to radiation itself: light consists of localized particles (photons) of energy hν and momentum hν/c, explaining the photoelectric effect's threshold frequency and instantaneous emission. This was the first explicit *particle* picture of light — the conceptual foundation of photonic qubits. [Level A; primary → D20].

**Bohr 1913.** Niels Bohr's atomic model combined Rutherford's nuclear atom with Planck's quantum: stationary states with quantized angular momentum mvr = nℏ (n = 1,2,…), transitions emitting hν = |E_n − E_m|, and the correspondence principle demanding classical recovery at large n. Bohr's model is a semi-classical precursor, not quantum mechanics proper — it has no wavefunction and no superposition — but it established the *discrete state* picture that qubits later inherit. [Level C historical model; → D20].

**de Broglie 1924.** Louis de Broglie proposed matter waves with wavelength λ = h/p, extending wave-particle duality to all matter. The Davisson–Germer (1927) and G.P. Thomson electron-diffraction experiments confirmed the hypothesis. De Broglie's insight — that *every* particle has a wave aspect — is what makes the qubit's state a vector in Hilbert space rather than a classical point. [Level A; → D20].

### 2.1.2 The quantum mechanical revolution (1925–1934)

**Heisenberg 1925.** Werner Heisenberg's matrix mechanics recast atomic physics in terms of non-commuting matrices — observables as operators with [x̂,p̂] = iℏ. The non-commutativity is the mathematical seed of quantum information: it is why measurements disturb the measured system, why no-cloning holds, and why entanglement cannot be simulated classically. [Level A; → D20].

**Schrödinger 1926.** Erwin Schrödinger's wave mechanics provided the equivalent wavefunction formulation iℏ∂ψ/∂t = Ĥψ, with ψ(x,t) evolving unitarily. The equivalence of matrix and wave mechanics — proved by Schrödinger himself and by Dirac's transformation theory — established that the *representation* (position, momentum, energy basis) is arbitrary while the abstract state is invariant. This invariance under change of basis is the formal foundation of qubit abstractness: a qubit is a vector in ℂ², independent of which physical observable we choose to call "computational basis." [Level A; → D20].

**Born 1926.** Max Born's statistical interpretation — |ψ(x)|² gives the *probability density* for finding a particle at x — introduced probability into the theory's foundations. This is the first appearance of the Born rule that quantum information inherits: measurement outcomes are probabilistic, and the probabilities are determined by the state vector's amplitudes. [Level A; → D20].

**Dirac 1930.** Paul Dirac's *The Principles of Quantum Mechanics* synthesized the formalism and introduced the bra-ket notation, the δ-function, and the transformation theory. Dirac's notation is the language of this treatise. [Level A; → D20].

**Two supporting discoveries deserve recording** because they fixed the empirical and mathematical boundaries of the theory. Compton scattering (1923) showed X-rays exchanging discrete energy and momentum quanta with electrons — kinematics that only makes sense if radiation carries particle-like momentum hν/c — providing the decisive experimental confirmation of Einstein's light quanta [D20-B21; Level A]. Franck–Hertz (1914) showed that electrons lose energy in fixed quanta when scattering from mercury atoms — the first direct measurement of atomic excitation energies and the experimental anchor of Bohr's stationary-state picture [D20-B20; Level A]. Together these experiments established that quantization is not a property of light alone or of matter alone but of *energy exchange* between them — precisely the kind of discrete, countable event that information theory would later formalize.

**von Neumann 1932.** John von Neumann's *Mathematische Grundlagen der Quantenmechanik* (1932; English translation 1955) placed quantum mechanics on rigorous mathematical footing: Hilbert space, self-adjoint operators, spectral theorem, and the density-matrix formalism for mixed states. Von Neumann also proved what he believed was an impossibility theorem — that no hidden-variable theory could reproduce quantum statistics. Bell later showed the proof's key assumption was unjustified (see §2.2.1). The density-matrix formalism is essential for quantum information: entangled mixed states, decoherence, and channel outputs are all described by density matrices, not state vectors. [Level A; → D20; [D24-B80], [D24-B81]].

### 2.1.3 What was missing: the information question

By 1934, quantum mechanics was complete as a *dynamical* theory but had not been asked the *informational* question: what can be done with quantum states as carriers of information? The answer required two ingredients not yet present:

1. **A classical theory of information** — Shannon's 1948 mathematical theory of communication, which provided the vocabulary (entropy, channel capacity, coding) against which quantum information would be defined.
2. **The entanglement concept** — Schrödinger's 1935 coinage of *Verschränkung* for the non-factorizable correlations in composite quantum states, which would become the central resource of the field.

Both arrived in 1935–1948, setting the stage for the EPR debate that follows.

## 2.2 EPR and the completeness debate (1935–1969)

### 2.2.1 The EPR paper and the entanglement concept

**Einstein, Podolsky, and Rosen 1935.** "Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?" (*Physical Review* 47, 777–780) [D24-B01] argued that quantum mechanics is incomplete. Their reasoning: if two particles interact and then separate, quantum mechanics predicts perfect correlations between their measurement outcomes. If measuring particle A allows one to *predict with certainty* the outcome of measuring particle B without disturbing B, then B's property must have been real all along — an "element of physical reality." Since the wavefunction does not contain this element (it describes only the correlation, not the individual values), the wavefunction is incomplete. [Level A as published argument; the philosophical status remains contested → D25].

**Schrödinger 1935.** In a three-part paper responding to EPR, Erwin Schrödinger introduced the term **entanglement** (*Verschränkung*) for the non-classical correlation EPR had identified. He showed that entanglement is not a special property of EPR's particular state but a generic feature of composite quantum systems — the wavefunction of a composite system need not factorize into product states. Schrödinger's insight, overlooked for decades, is the founding observation of entanglement theory: entanglement is the *generic* state of composite systems, and separability is the special case. [Level A; → D20 for the formalism; → D25 for interpretation].

**Bohr's reply 1935.** Niels Bohr responded to EPR in *Physical Review* 48, 696, arguing that the EPR criterion of reality is itself problematic: the quantum-mechanical description of a system includes the *whole experimental arrangement*, so one cannot speak of particle B's properties independently of the measurement performed on A. Bohr's reply was philosophically subtle and, to many, unsatisfying — it did not identify a specific mathematical error in EPR's reasoning, and it did not produce a testable prediction. The debate remained unresolved until Bell. [Level B; → D25 for the philosophical analysis].

It is worth recording *why* the EPR argument was so compelling, because the same reasoning structure reappears throughout quantum information. EPR's logic was: (i) if a measurement on A lets you predict B's outcome with certainty without disturbing B, then B's value was an element of reality; (ii) quantum mechanics assigns no definite value to B before measurement; (iii) therefore quantum mechanics is incomplete. The flaw — identified only in hindsight — is that step (i) assumes the measurement on A does not *create* the correlation retroactively, an assumption about causality that quantum mechanics itself does not obviously violate but also does not obviously satisfy. Bell's 1964 theorem would show that *any* theory completing quantum mechanics with local hidden variables must satisfy constraints quantum mechanics violates — turning EPR's philosophical discomfort into an experimental question with a definite answer.

**Von Neumann's impossibility proof 1932; Bell's critique 1966.** Von Neumann's *Mathematische Grundlagen* contained a proof that no hidden-variable theory could reproduce quantum statistics. In 1966, John Bell showed that von Neumann's proof contained a crucial unjustified assumption — that the expectation value of a sum of observables equals the sum of their expectation values even when the observables are not simultaneously measurable. This assumption fails for non-commuting observables, which is precisely the quantum case. Bell's critique reopened the hidden-variable question and set the stage for his own theorem. [Level A; [D24-B135], [D24-B136], [D24-B142]].

**Bohm 1951.** David Bohm's *Quantum Theory* reformulated the EPR paradox in terms of two spin-½ particles in a singlet state — a simpler, more experimentally accessible version of EPR's position-momentum entanglement. Bohm's spin version is the form in which Bell's theorem and all subsequent tests are actually formulated. [Level A; → D20].

### 2.2.2 Bell's theorem and the CHSH/CH inequalities

**Bell 1964.** John Bell's "On the Einstein Podolsky Rosen Paradox" (*Physics* 1, 195–200) derived a mathematical inequality that any *local* hidden-variable theory must satisfy, and showed that quantum mechanics predicts a violation. The key insight: if two particles share hidden variables λ that determine their measurement outcomes, and if measurements at A and B are spacelike separated (so no signal can pass between them), then the joint probability distribution must factorize in a way that leads to an inequality quantum mechanics violates. Bell converted a metaphysical dispute into an experimental prediction. [Level A; [D24-B02], [D24-B135], [D24-B136]].

**CHSH 1969.** Clauser, Horne, Shimony, and Holt's "Proposed Experiment to Test Local Hidden-Variable Theories" (*Physical Review Letters* 23, 880–884) reformulated Bell's inequality into the experimentally practical CHSH form: for four measurement settings a, a′ on particle A and b, b′ on particle B, the quantity S = E(a,b) + E(a,b′) + E(a′,b) − E(a′,b′) satisfies |S| ≤ 2 for any local hidden-variable theory, while quantum mechanics permits |S| ≤ 2√2 (the Tsirelson bound, proved by Tsirelson 1980). The CHSH inequality is the version used in virtually all experimental tests; sign conventions for S differ across papers, so this treatise fixes the convention above and states all correlation functions explicitly. [Level A; [D24-B03]].

**Clauser–Horne 1974.** Clauser and Horne's "Experimental Consequences of Objective Local Theories" (*Physical Review D* 10, 526–535) derived an inequality without the auxiliary assumption of "no-enhancement" (that detection cannot increase the probability of a coincident count) — a variant that closes a subtle loophole in the original Bell formulation. [Level A; [D24-B04]].

**Figure 2.1 — The Bell-test apparatus (schematic).** The canonical CHSH experiment (described here; experimental details in Part 8): a source emits pairs of entangled particles — typically photons in polarization-entangled pairs or electron spins in a singlet state — flying in opposite directions to two distant stations, Alice and Bob. At each station, a random-number generator selects one of two measurement settings (e.g., polarization angles θ_A ∈ {0°, 45°} for Alice, θ_B ∈ {22.5°, −22.5°} for Bob), implemented by rotatable polarizers or Stern–Gerlach-type analyzers followed by single-photon detectors or spin-readout electronics. Coincidence electronics record joint outcomes ±1 for each pair. The experiment measures four correlation functions E(a,b) and combines them into S = E(a,b) + E(a,b′) + E(a′,b) − E(a′,b′). For a local hidden-variable theory |S| ≤ 2; for the singlet state with optimal angles |S| = 2√2 ≈ 2.828 — the Tsirelson bound, the maximum quantum violation of CHSH. Crucially, the measurement settings must be chosen *after* the particles are emitted and *while they are in flight* (the locality loophole), and detection must be sufficiently efficient that the detected subset cannot be a biased sample (the detection loophole). Aspect's 1982 experiment first closed the locality loophole with acousto-optic switches changing the analyzer settings every ~10 ns; the 2015 experiments closed all major loopholes simultaneously.

**Worked Example 2.1 — CHSH arithmetic.** For polarization-entangled photon pairs in the singlet-like state |Ψ⁻⟩ = (|HV⟩ − |VH⟩)/√2, quantum mechanics predicts the polarization correlation E(θ_A, θ_B) = −cos[2(θ_A − θ_B)], where θ_A, θ_B are the polarizer angles (the factor of 2 reflects the π-periodicity of photon polarization). Choosing θ_a = 0°, θ_a′ = 45°, θ_b = 22.5°, θ_b′ = −22.5° gives:

- E(a,b) = −cos[2(0° − 22.5°)] = −cos(−45°) = −0.7071
- E(a,b′) = −cos[2(0° − (−22.5°))] = −cos(45°) = −0.7071
- E(a′,b) = −cos[2(45° − 22.5°)] = −cos(45°) = −0.7071
- E(a′,b′) = −cos[2(45° − (−22.5°))] = −cos(135°) = +0.7071

Then S = E(a,b) + E(a,b′) + E(a′,b) − E(a′,b′) = (−0.7071) + (−0.7071) + (−0.7071) − (+0.7071) = −2.8284, so |S| = 2.828 ≈ 2√2 — the Tsirelson bound, the maximum quantum violation of the CHSH inequality. Any local hidden-variable theory is bounded by |S| ≤ 2; the quantum prediction exceeds this by √2 ≈ 1.414, a margin of ~41%. The unit check is trivial — all quantities are dimensionless probabilities and correlations — but the *physical* check matters: E(a,b) is measured as the normalized coincidence-count combination E = (N_{++} + N_{−−} − N_{+−} − N_{−+})/N_total, a ratio of detector clicks, and the violation |S| > 2 is only meaningful if the four settings were chosen randomly and spacelike-separated — otherwise a classical model with signaling could reproduce it. The arithmetic is exact; the experimental challenge is closing the detection and locality loopholes.

**The significance for quantum information.** Bell's theorem did more than settle a philosophical dispute: it identified entanglement as a *physical resource* with operational consequences. The CHSH violation S > 2 certifies that the correlations cannot be explained by any local classical model — a property now exploited in device-independent quantum cryptography, where security is certified by the violation itself rather than by trust in the devices. The Bell-test program thus became the first *engineering specification* derived from a foundational paradox. [Level A; [D24-B135], [D24-B136], [D24-B142]].

### 2.2.3 Bell tests: experimental program (deferred to Installment 02)

The experimental confirmation of Bell's theorem — Aspect's 1982 test with time-varying analyzers closing the locality loophole [D24-B05], Weihs et al.'s 1998 relativistically separated test [D24-B143], the GHZ three-photon test (Pan et al. 2000 [D24-B144]), the loophole-free tests of Hensen et al. 2015 [D24-B06], Giustina et al. 2015 [D24-B07], and Shalm et al. 2015, and the 2022 Nobel Prize to Aspect, Clauser, and Zeilinger — is treated in full in Installment 02 (§2.2.3 and Part 8). The key point for this installment: by 1969, Bell's theorem had converted the EPR paradox into a testable prediction; the experimental confirmation that followed established entanglement as a real, usable physical resource.

---

*Installment 1 ends at §2.2.2 (CH inequality, 1974). Installment 2 continues Part 2 Part B (§§2.3–2.4: quantum cryptography 1970–1992, algorithms and teleportation 1982–1997) and Part 2 Part C (§§2.5–2.9: QEC/fault tolerance, qubit platforms, networks/repeaters, NISQ era 2018–2026, historical controversies).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        24 — Quantum Information Physics
CURRENT DOCUMENT ID:   PHYS-D24
CURRENT PART:          1 (complete); Part 2 Part A complete (§§2.1–2.2.2)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2 Part A)
COMPLETED SECTIONS:    Blueprint; recon; TOC/allocation; bibliography (~146 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 §§2.1–2.2.2
                       (precursors 1900–1934; EPR/entanglement/debate through
                       Bell 1964 + CHSH 1969 + Clauser–Horne 1974)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 Part B §§2.3–2.4 (crypto 1970–92; algorithms/
                       teleportation 1982–97); Part 2 Part C §§2.5–2.9
                       (QEC 1995–2003; platforms 1995–2010; networks 1998–2020;
                       NISQ/FT 2018–2026; controversies); Parts 3–15
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,000 of 85,000 target (~8.2%)
SOURCES CONSULTED:     Bibliography keys [D24-B01]–[D24-B04], [D24-B135]–[D24-B144]
                       as cited; historical context via [D24-B137] Pais,
                       [D24-B138] Kragh, [D24-B142] Wootters; institutional
                       [D24-B107] NIST PQC; frontier flags [D24-B126] Quantinuum
                       Helios, [D24-B127] Majorana-1 (Level D, contested)
EQUATIONS DOCUMENTED:  none formally yet (Part 5 pending); notation conventions
                       fixed in §1.7 (Bloch sphere, Pauli, density matrix,
                       entanglement measures, CPTP, [[n,k,d]], QFI, SQL/HL,
                       T₁/T₂, SI constants)
IMPORTANT CONCEPTS ESTABLISHED: quantum information definition; qubit/qudit/CV
                       mode/ensemble carriers; four capability questions
                       (compute/communicate/sense/correct); resource viewpoint
                       (entanglement/coherence/purity/magic/classical comm);
                       scope boundaries and deferrals; EPR→Bell→device
                       convergence; PQC/cryptographic stakes; 15-branch map;
                       2026 frontier status (Willow, Quantinuum, Majorana-1
                       Level D); Planck→Dirac→von Neumann precursors;
                       Schrödinger's entanglement coinage; Bohr reply;
                       von Neumann proof flaw; Bohm 1951 spin version;
                       Bell 1964 theorem; CHSH S≤2 vs 2√2; CH 1974 no-enhancement
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D24-Inst-02.md — Part 2 Part B
                       (Ch. 2.3–2.4: Wiesner ~1970/83 conjugate coding;
                       BB84 1984 + first implementations 1992–97; E91 1991;
                       dense coding 1992; quantum money; Feynman 1982;
                       Deutsch 1985; DJ 1992; Simon 1994; Shor 1994/97;
                       Grover 1996/97; teleportation proposal/experiment
                       1992–97) THEN Part 2 Part C (Ch. 2.5–2.9: Shor 9-qubit
                       1995; Steane/CSS 1996; Knill–Laflamme 1997; threshold
                       era; toric/surface codes; quantum LDPC; trapped-ion/
                       superconducting/neutral-atom/photon/spin platforms;
                       DLCZ/repeaters/Kimble vision; MDI/twin-field/CV-QKD/
                       Micius; Preskill NISQ; Sycamore/Jiuzhang/Borealis/
                       utility/Willow/Helios/Majorana-1/PQC 2024; priority
                       disputes; supremacy debate; D-Wave). Target ~8,000 words
                       per TOC allocation.
```
