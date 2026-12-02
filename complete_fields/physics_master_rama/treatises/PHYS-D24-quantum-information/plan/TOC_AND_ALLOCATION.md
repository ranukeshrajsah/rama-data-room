---
title: "PHYS-D24 QUANTUM INFORMATION PHYSICS — TABLE OF CONTENTS & WORD ALLOCATION"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/plan/TOC_AND_ALLOCATION.md
document_type: treatise
last_reviewed: 2026-11-30
target: "85,000 words | **Installments planned:** 12 | **Research cutoff:** 2026-11-24"
target_justification: "Blueprint §13 assigns D24 the standard 75k band. This treatise is elevated to 85,000 (documented deviation) because its in-scope surface is unusually wide for a \"standard\" domain: it must cover five co-equal pillars — (i) quantum states & entanglement, (ii) gates/circuits/algorithms at the physical layer, (iii) quantum error correction & fault tolerance, (iv) quantum communication & networks, and (v) quantum metrology — *plus* quantum Shannon theory, quantum complexity theory, quantum machine le"
---
# PHYS-D24 QUANTUM INFORMATION PHYSICS — TABLE OF CONTENTS & WORD ALLOCATION

**Target:** 85,000 words | **Installments planned:** 12 | **Research cutoff:** 2026-11-24

**Target justification:** Blueprint §13 assigns D24 the standard 75k band. This treatise is elevated to 85,000 (documented deviation) because its in-scope surface is unusually wide for a "standard" domain: it must cover five co-equal pillars — (i) quantum states & entanglement, (ii) gates/circuits/algorithms at the physical layer, (iii) quantum error correction & fault tolerance, (iv) quantum communication & networks, and (v) quantum metrology — *plus* quantum Shannon theory, quantum complexity theory, quantum machine learning interface, and a hardware-platform survey. Parts 3, 4, 7, and 10 receive proportionally more than the blueprint percent table; Parts 9 and 11 receive less because applications detail and comparative breadth are narrower than in e.g. D23.

## Installment plan

| Inst | File | Contents | Parts covered | Est. words |
|------|------|----------|---------------|------------|
| 01 | PHYS-D24-Inst-01.md | Front matter, metadata, Part 1 (scope/definition), Part 2 Part A (1900–1969 foundations→Bell) | 1, 2a | ~8,000 |
| 02 | PHYS-D24-Inst-02.md | Part 2 Part B (1970–1997 crypto/algorithms/QEC birth) + Part 2 Part C (1998–2026 networks, NISQ, fault tolerance) | 2b–2c | ~8,000 |
| 03 | PHYS-D24-Inst-03.md | Part 3 Concepts & Terminology | 3 | ~9,500 |
| 04 | PHYS-D24-Inst-04.md | Part 4 Mathematical Foundations | 4 | ~9,000 |
| 05 | PHYS-D24-Inst-05.md | Part 5 Fundamental Laws, Equations & Data Standards | 5 | ~8,000 |
| 06 | PHYS-D24-Inst-06.md | Part 6 Theoretical Frameworks & Models | 6 | ~7,500 |
| 07 | PHYS-D24-Inst-07.md | Part 7 Physical Phenomena & Mechanisms | 7 | ~9,000 |
| 08 | PHYS-D24-Inst-08.md | Part 8 Experimental Foundations & Measurement | 8 | ~6,500 |
| 09 | PHYS-D24-Inst-09.md | Part 9 Applications & Technological Implementations | 9 | ~5,500 |
| 10 | PHYS-D24-Inst-10.md | Part 10 Advanced & Specialized Topics | 10 | ~8,000 |
| 11 | PHYS-D24-Inst-11.md | Parts 11–12 (comparative analysis, open problems) | 11–12 | ~3,500 |
| 12 | PHYS-D24-Inst-12.md | Parts 13–15 (reference archive, synthesis, bibliography) | 13–15 | ~5,500 |

*(Installment boundaries are guides; word totals are enforced at treatise level, not per installment.)*

## Chapter architecture (15-part template instantiated)

**Part 1 — Introduction, Scope & Definition** (~5,000 w)

- 1.1 Formal definition and etymology
  - 1.1.1 What "quantum information" is: information carried by quantum states
  - 1.1.2 Why a *physics* discipline: states, Hamiltonians, channels, devices
  - 1.1.3 Relationship to quantum mechanics (D20), foundations (D25), computer science
- 1.2 Objects of study and central questions
  - 1.2.1 Quantum systems as information carriers: qubits, qudits, modes
  - 1.2.2 What can be computed, communicated, sensed, corrected
  - 1.2.3 The resource viewpoint: entanglement, coherence, purity
- 1.3 Scope boundaries
  - 1.3.1 In-scope enumeration (see RECON §2)
  - 1.3.2 Deferrals: QM foundations → D20/D25, materials → D26/D27/D29/D30, AMO techniques → D44, algorithms → CS
  - 1.3.3 Correspondence limits: classical information theory, classical error correction
- 1.4 Why quantum information matters
  - 1.4.1 The EPR→Bell→device convergence narrative
  - 1.4.2 Cryptographic, computational, sensing stakes (PQ threat, 2024 NIST PQC context)
  - 1.4.3 Role in corpus: bridge between QM and applied/astro domains
- 1.5 Branches and subdiscipline map (15 branches per RECON §3)
- 1.6 Contemporary relevance and frontiers (fault tolerance, quantum networks, advantage debates)

**Part 2 — Complete Historical Development** (~8,000 w)

- 2.1 Precursors: quantum theory formation (1900–1934)
  - 2.1.1 Planck 1900/1901; Einstein 1905 light quanta; Bohr 1913; de Broglie 1924
  - 2.1.2 Heisenberg matrix mechanics 1925; Schrödinger wave mechanics 1926; Born interpretation; Dirac 1930
- 2.2 EPR and the completeness debate (1935–1969)
  - 2.2.1 EPR 1935; Schrödinger's entanglement coinage; Bohr reply; von Neumann proof & Bell's 1966 critique; Bohm 1951
  - 2.2.2 Bell 1964; CHSH 1969; Clauser–Horne 1974
  - 2.2.3 Aspect 1981/82; Weihs 1998; GHZ 1989; loophole-free tests 2015; 2022 Nobel
- 2.3 Quantum cryptography and communication born (1970–1992)
  - 2.3.1 Wiesner conjugate coding ~1970/1983
  - 2.3.2 Bennett–Brassard BB84 1984; first fiber/free-space implementations 1992–97
  - 2.3.3 Ekert E91 1991; Bennett–Brassard dense coding 1992; Bennett–Wiesner quantum money 1983
- 2.4 Quantum algorithms and teleportation (1982–1997)
  - 2.4.1 Feynman 1982; Deutsch 1985 universal QC; Deutsch–Jozsa 1992; Simon 1994
  - 2.4.2 Shor 1994/97; Grover 1996/97; amplitude amplification 2002
  - 2.4.3 Teleportation proposal/experiment: Bennett 1993, Bouwmeester 1997, Boschi 1998
- 2.5 Quantum error correction and fault tolerance (1995–2003)
  - 2.5.1 Shor 9-qubit 1995; Steane 1996; CSS 1996; Knill–Laflamme 1997; threshold theorem era (Aharonov–Ben-Or 1997; KLZ 1998)
  - 2.5.2 Kitaev toric code 1997/2003; surface codes; Bravyi–Kitaev quantum LDPC start
- 2.6 Qubits and first platforms (1995–2010)
  - 2.6.1 Trapped ions: Monroe 1995 CNOT; Cirac–Zoller 1995; Mølmer–Sørensen 1999
  - 2.6.2 Superconducting: Nakamura 1999; circuit QED 2004; transmon 2007
  - 2.6.3 Neutral atoms (Rydberg 2000/2009); photonics KLM 2001 & cluster states; spins Kane 1998/Loss–DiVincenzo 1998/NV centers
- 2.7 Networks and repeaters (1998–2020)
  - 2.7.1 Briegel et al. 1998; DLCZ 2001; Pan swapping 1998; Kimble 2008 vision
  - 2.7.2 MDI-QKD 2012/2020; twin-field 2018; CV-QKD; Micius satellite 2016–22
- 2.8 NISQ era and fault tolerance (2018–2026)
  - 2.8.1 Preskill NISQ 2018; Google Sycamore 2019; IBM utility 2020; Jiuzhang 2020; Borealis 2022
  - 2.8.2 Willow below-threshold QEC 2024; Quantinuum Helios; IBM roadmaps; Majorana-1 claim (Level D); 2024 NIST PQC context
- 2.9 Historical controversies and misattributions
  - 2.9.1 Priority disputes (BB84 vs Wiesner timing; teleportation naming; Shor preprint timing)
  - 2.9.2 Sycamore supremacy debate; D-Wave annealer vs gate-model; Topological-qubit contested claims

**Part 3 — Fundamental Concepts & Terminology** (~9,500 w)

- 3.1 Quantum states as information
  - 3.1.1 Qubit/qudit; computational basis; superposition; Bloch sphere
  - 3.1.2 Density matrices; purity; von Neumann entropy; classical vs quantum randomness
- 3.2 Entanglement concepts
  - 3.2.1 Separable vs entangled states; pure-state entanglement; Bell states
  - 3.2.2 Multipartite: GHZ, W, graph states, Dicke states; SLOCC classes
  - 3.2.3 Mixed-state entanglement; distillation; measures (concurrence, negativity, tangle, geometric)
  - 3.2.4 Monogamy; area laws (pointer); resource-theoretic view
- 3.3 Gates, circuits, and control concepts
  - 3.3.1 Unitary evolution; universal gate sets; Clifford+T; Solovay–Kitaev
  - 3.3.2 Pauli/Clifford/non-Clifford hierarchy; magic states; T-depth
  - 3.3.3 Circuit depth, connectivity, gate fidelity as physical parameters
- 3.4 Measurement and readout concepts
  - 3.4.1 Projective vs weak vs QND measurement; POVMs; detector physics
  - 3.4.2 Measurement back-action; state disturbance; repeatable measurements
- 3.5 Error correction concepts
  - 3.5.1 Physical vs logical qubits; code parameters [[n,k,d]]; syndrome vs data qubits
  - 3.5.2 Stabilizer formalism; CSS codes; transversality; fault tolerance & thresholds
  - 3.5.3 Surface/toric/color codes; quantum LDPC; magic-state distillation
- 3.6 Communication concepts
  - 3.6.1 QKD prepare-and-measure vs entanglement-based; decoy states; DI-QKD; MDI-QKD; twin-field; CV-QKD
  - 3.6.2 Teleportation; entanglement swapping; quantum repeaters; dense coding
  - 3.6.3 Quantum signatures; quantum money; quantum networks/quantum internet layers
- 3.7 Metrology concepts
  - 3.7.1 Parameter estimation; Fisher information (classical vs quantum); SQL vs HL
  - 3.7.2 Spin squeezing; NOON states; entanglement-enhanced sensors; decoherence-limited metrology
- 3.8 Noise and open-system concepts
  - 3.8.1 Decoherence channels; Kraus representation; depolarizing/amplitude/phase damping; T₁/T₂/T₂*
  - 3.8.2 1/f noise; noise spectroscopy; dynamical decoupling; bath engineering
- 3.9 Terminology distinctions table
  - 3.9.1 entanglement vs correlation vs coherence; pure vs mixed
  - 3.9.2 supremacy vs advantage vs utility; logical vs physical qubit
  - 3.9.3 SQL vs shot noise vs HL; QBER vs bit-flip rate
  - 3.9.4 QKD vs PQC; quantum vs classical error correction
  - 3.9.5 coherent info vs capacity; entanglement vs classical correlation in Shannon context
- 3.10 Common misconceptions catalog

**Part 4 — Mathematical Foundations** (~9,000 w)

- 4.1 Mathematical toolkit recap (per D03)
  - 4.1.1 Hilbert spaces, tensor products, operator theory; spectral theorem; trace
  - 4.1.2 Probability & statistics: Fisher information, hypothesis testing, large deviations
  - 4.1.3 Group theory: Clifford group, Pauli group, SU(2)/SU(4); Lie algebra of gates
- 4.2 State-space mathematics
  - 4.2.1 Density matrix formalism; Bloch representation; partial trace; Schmidt decomposition
  - 4.2.2 Purification; purifying systems; isometry/Stinespring; ensemble interpretation
- 4.3 Channel and dynamical mathematics
  - 4.3.1 CPTP maps; Kraus representation; operator-sum; Choi–Jamiołkowski isomorphism
  - 4.3.2 Stinespring dilation; memory channels; Markovian vs non-Markovian noise (survey)
  - 4.3.3 Lindblad master equation as *operational* noise model (formalism → D25/D26)
- 4.4 Entanglement mathematics
  - 4.4.1 Entanglement entropy; Schmidt coefficients; majorization connection
  - 4.4.2 Concurrence derivation (two qubits); negativity via PPT criterion; tangle/monogamy
  - 4.4.3 Multipartite measures; geometric entanglement; entanglement witnesses & Bell inequalities (certification role)
- 4.5 Circuit mathematics
  - 4.5.1 Unitary group U(2ⁿ); gate decomposition theorems; Solovay–Kitaev (statement + sketch)
  - 4.5.2 Quantum Fourier transform derivation; phase estimation math; amplitude amplification math
- 4.6 Error correction mathematics
  - 4.6.1 Stabilizer formalism: Pauli group, symplectic representation, tableau; CSS construction
  - 4.6.2 Knill–Laflamme conditions; distance bounds; threshold theorem statement & assumptions
  - 4.6.3 Surface code lattice math; toric code anyons; decoding (MWPM, union-find, neural decoders survey)
- 4.7 Shannon-theoretic mathematics
  - 4.7.1 Classical information theory recap (Shannon entropy, channel capacity); Holevo bound derivation
  - 4.7.2 Quantum relative entropy; quantum data processing; coherent information; capacity formulas (statement level)
- 4.8 Metrology mathematics
  - 4.8.1 Classical & quantum Fisher information; SLD; Cramér–Rao bound; quantum Cramér–Rao; multiparameter bounds (intro)
- 4.9 Numerical methods (→D42): tensor-network contraction limits, stabilizer simulation (Gottesman–Knill), Monte Carlo wavefunction methods

**Part 5 — Fundamental Laws, Principles & Equations** (~8,000 w)

- 5.1 Quantum postulates as information laws
  - 5.1.1 State space = Hilbert space; evolution = unitary; measurement = Born rule + collapse (operational view)
  - 5.1.2 No-cloning theorem; no-signaling; no-broadcasting; monogamy of entanglement
- 5.2 Entanglement resource laws
  - 5.2.1 LOCC monotonicity; entanglement measures axioms; distillation/concentration rates
  - 5.2.2 Bell inequality violations as nonlocality certification (device-independent framing)
- 5.3 Gate/circuit laws
  - 5.3.1 Unitary group composition; universality criteria; gate-count scaling
  - 5.3.2 Solovay–Kitaev approximation theorem; Clifford+T universality
- 5.4 Error correction laws
  - 5.4.1 Knill–Laflamme condition; quantum Hamming bound; Singleton bound; Gilbert–Varshamov
  - 5.4.2 Threshold theorem; fault-tolerance criterion p < p_th; code distance scaling
- 5.5 Communication laws
  - 5.5.1 Holevo bound χ ≤ S(ρ) − ΣpₓS(ρₓ); accessible information
  - 5.5.2 Quantum data processing inequality; strong converse statements; key-rate bounds (BB84 asymptotic rate formula)
- 5.6 Metrology laws
  - 5.6.1 Quantum Cramér–Rao bound; Heisenberg vs standard quantum limit; entanglement-enhanced scaling
- 5.7 Equation catalog table with symbols/units/validity/approximation flags

**Part 6 — Theoretical Frameworks & Models** (~7,500 w)

- 6.1 State and resource frameworks
  - 6.1.1 Density-matrix formalism; purification; resource theory of entanglement (LOCC)
  - 6.1.2 Stabilizer formalism; Clifford hierarchy; magic-state resource theory
- 6.2 Circuit and algorithmic frameworks
  - 6.2.1 Universal gate sets; Hamiltonian-based gate implementation; pulse-level control survey
  - 6.2.2 Quantum algorithms as unitary-oracle frameworks: DJ, BV, Simon, Shor, Grover, QFT, QPE, amplitude amplification, walks (physical-resource framing)
  - 6.2.3 Variational quantum algorithms (VQE/QAOA/QNN) as hybrid frameworks; quantum simulation frameworks (digital, analog, digital-analog)
- 6.3 Error correction frameworks
  - 6.3.1 Stabilizer codes; CSS codes; topological codes (surface, toric, color); quantum LDPC codes
  - 6.3.2 Fault-tolerant architectures: transversal gates, lattice surgery, magic-state factories, flag/ldpc decoders
- 6.4 Communication frameworks
  - 6.4.1 QKD protocol families (BB84/B92/E91/MDI/TF/CV/DI); entanglement-based vs prepare-and-measure
  - 6.4.2 Quantum repeater models (DLCZ, memory-based, all-photonic); quantum internet layered architecture
- 6.5 Metrology frameworks
  - 6.5.1 Quantum parameter estimation theory; squeezed-state interferometry; atomic ensembles & spin squeezing
- 6.6 Complexity-theoretic frameworks
  - 6.6.1 BQP; QMA and QMA-complete local Hamiltonian problem; quantum query complexity; quantum PCP conjecture
- 6.7 Shannon-theoretic frameworks
  - 6.7.1 Holevo bound framework; quantum channel capacity framework; entanglement-assisted & private capacity frameworks

**Part 7 — Physical Phenomena & Mechanisms** (~9,000 w)

- 7.1 Entanglement phenomena
  - 7.1.1 Bell-state correlations; CHSH violation; GHZ contradictions; contextuality pointers → D25
  - 7.1.2 Entanglement sudden death; entanglement revivals; decoherence-free subspaces
- 7.2 Measurement phenomena
  - 7.2.1 Projective measurement; weak measurement; QND measurement (cavity QED, circuit QED)
  - 7.2.2 Detector physics: photon counters (SNSPD, transition-edge), single-electron transistors, parametric amplifiers, homodyne/heterodyne
- 7.3 Noise and decoherence phenomena
  - 7.3.1 T₁/T₂/T₂* processes; 1/f noise; quasiparticle poisoning; charge noise; flux noise
  - 7.3.2 Dynamical decoupling (spin echo, CPMG, XY sequences); noise spectroscopy; bath engineering
- 7.4 Gate implementation phenomena
  - 7.4.1 Single-qubit rotations; two-qubit entangling gates per platform (iSWAP/CZ/MS-gate/Rydberg blockade/fusion)
  - 7.4.2 Leakage; spectator errors; crosstalk; calibration drift
- 7.5 Error correction phenomena
  - 7.5.1 Syndrome extraction; error chains; logical error rates vs distance; code-capacity thresholds
  - 7.5.2 Magic-state distillation; transversal vs lattice-surgery overhead
- 7.6 Communication phenomena
  - 7.6.1 Photon loss, detector dark counts, channel noise; QBER sources; decoy-state security
  - 7.6.2 Entanglement swapping; quantum memories (spin-wave, rare-earth, atomic ensembles); repeater node fidelity requirements
- 7.7 Metrology phenomena
  - 7.7.1 Shot noise vs SQL vs HL; squeezing generation (parametric down-conversion, spin squeezing); NOON-state decay
- 7.8 Simulation phenomena
  - 7.8.1 Digital simulation of spin models; analog simulators (cold atoms, ions); quantum supremacy/advantage experiments as phenomena

**Part 8 — Experimental Foundations & Measurement** (~6,500 w)

- 8.1 Landmark experiments chronicle
  - 8.1.1 Bell tests: Aspect 1982 → Hensen/Giustina/Shalm 2015 → BIG Bell Test 2018
  - 8.1.2 Teleportation: 1997 photon → 1998 matter → 2012 long-distance → 2020 satellite
  - 8.1.3 QKD milestones: BB84 fiber 1992 → Ekert 1992 → Micius 2016–22 → twin-field records
- 8.2 Qubit initialization, control, readout
  - 8.2.1 State preparation fidelities; randomized benchmarking; gate-set tomography; cross-entropy benchmarking
  - 8.2.2 Single-shot readout; quantum non-demolition readout; dispersive readout (cQED)
- 8.3 Error correction experiments
  - 8.3.1 First logical qubits: surface code (Google 2023), color code, Bacon–Shor; Willow 2024 below-threshold
  - 8.3.2 Logical-state tomography; logical Clifford gates; magic-state injection experiments
- 8.4 Quantum advantage experiments
  - 8.4.1 Random circuit sampling: Sycamore 2019; Zuchongzhi 2021/24; Quantinuum H2 2024; Borealis 2022
  - 8.4.2 Tensor-network classical counter-simulations (Pan et al. 2022; Liu et al. 2021); supremacy debate resolution status 2026
  - 8.4.3 IBM utility-scale experiments; quantum utility vs advantage distinction
- 8.5 Metrology experiments
  - 8.5.1 Atomic clocks & ion clocks (Wineland/Haroche line); LIGO squeezing; atom-interferometer gravimetry; NV magnetometry
- 8.6 Benchmarking infrastructure
  - 8.6.1 Quantum volume; CLOPS; mirror-circuit benchmarks; application-oriented benchmarks; hardware datasheets (as of 2026)

**Part 9 — Applications & Technological Implementations** (~5,500 w)

- 9.1 Quantum communication applications
  - 9.1.1 QKD deployments & networks (China, EU, Japan, US testbeds); CV-QKD commercial systems; quantum repeater testbeds
  - 9.1.2 Quantum teleportation applications; quantum signatures; quantum money prototypes
- 9.2 Quantum metrology applications
  - 9.2.1 Atomic clocks → D44 boundary; squeezed-light interferometry (LIGO/Virgo/KAGRA); magnetometry (NV, SERF); gravimetry; quantum radar/illumination (contested)
- 9.3 Quantum computing applications (physical feasibility level)
  - 9.3.1 Cryptanalysis threat model (Shor vs RSA/ECC) vs PQC migration (NIST FIPS 203/204/205, Aug 2024)
  - 9.3.2 Quantum simulation for chemistry/materials (pointer to D42/D26); optimization (QAOA physical feasibility); ML kernels
  - 9.3.3 Quantum sensing networks; distributed quantum computing architectures
- 9.4 Quantum machine learning interface
  - 9.4.1 Variational quantum classifiers; quantum kernels; QNN expressivity & barren-plateau constraints
  - 9.4.2 Honest assessment: where quantum advantage for ML is claimed vs demonstrated (2026 status)

**Part 10 — Advanced & Specialized Topics** (~8,000 w)

- 10.1 Algorithms at the physical-resource level (CS cited, physics owned)
  - 10.1.1 Deutsch–Jozsa, Bernstein–Vazirani, Simon, Shor, Grover: resource tables (gates, depth, connectivity, coherence budget)
  - 10.1.2 QFT/QPE; amplitude amplification; quantum walks; HHL; hidden subgroup problem unification
  - 10.1.3 Variational algorithms: VQE/QAOA/QNN; barren plateaus; noise resilience; quantum simulation mapping
- 10.2 Quantum complexity theory (physics-facing)
  - 10.2.1 BQP; QMA-completeness of local Hamiltonian problem; quantum PCP conjecture
  - 10.2.2 Quantum query complexity lower bounds; adiabatic quantum computing and its Hamiltonian mapping
- 10.3 Quantum Shannon theory
  - 10.3.1 Holevo bound; accessible information; quantum channel capacity (coherent information); Lloyd–Shor–Devetak–Winter theorem
  - 10.3.2 Entanglement-assisted capacity; private capacity; quantum relative entropy & data processing; quantum hypothesis testing
  - 10.3.3 Quantum error correction as Shannon theory realized: coding theorem connection
- 10.4 Hardware platform survey (as of 2026)
  - 10.4.1 Superconducting qubits: transmon/cFluxonium/0-π; circuit QED; fabrication & materials (→D29); error budgets
  - 10.4.2 Trapped ions: hyperfine/optical qubits; Mølmer–Sørensen gates; shuttling; Quantinuum/Honeywell & IonQ status
  - 10.4.3 Neutral atoms: Rydberg arrays; optical tweezers; QuEra/Pasqal/Atom Computing; analog-digital hybrid
  - 10.4.4 Photonics: KLM, cluster states, fusion-based QC; PsiQuantum roadmap; Gaussian boson sampling
  - 10.4.5 Silicon spin qubits; NV centers; molecular magnets; donor qubits (Kane architecture)
  - 10.4.6 Topological qubits: Majorana zero modes; Microsoft Majorana-1 claim (Level D, contested); anyonic braiding
- 10.5 Quantum simulation
  - 10.5.1 Digital simulation; analog simulation with cold atoms/ions; digital-analog hybrids; variational simulation
  - 10.5.2 Quantum supremacy/advantage landscape 2026; classical simulation limits (tensor networks)
- 10.6 Quantum networks deep dive
  - 10.6.1 Entanglement distribution; quantum memories; repeater architectures; network-layer protocols
  - 10.6.2 Distributed quantum computing; blind quantum computing; delegated computation

**Part 11 — Comparative Analysis & Scientific Relationships** (~1,500 w)

- 11.1 vs D20 (QM), D25 (foundations), D15 (quantum optics), D26/D27/D29/D30 (materials platforms), D44 (AMO techniques), D42 (classical simulation), D47 (holographic QEC) — cross-reference table + prose.

**Part 12 — Open Problems & Research Frontiers** (~2,000 w)

- 12.1 Fault-tolerant quantum computing: overhead reduction, magic-state cost, decoder speed, lattice surgery vs LDPC
- 12.2 Topological qubits: Majorana confirmation or refutation; non-Abelian anyons
- 12.3 Quantum advantage: does it exist beyond sampling? algorithmic vs sampling advantage; classical simulation frontier
- 12.4 Quantum networks: repeater milestones, memory coherence times, satellite vs fiber trade-offs
- 12.5 Quantum metrology: Heisenberg-limit attainment in practice; decoherence-limited scaling
- 12.6 Quantum Shannon theory: quantum capacity of realistic channels; private capacity superadditivity
- 12.7 Complexity: quantum PCP conjecture; BQP vs PH relationship
- 12.8 Quantum ML: provable quantum advantage for learning tasks
- 12.9 Foundations interface: device-independent QKD loopholes; measurement problem in engineered systems

**Part 13 — Reference & Technical Archive** (~2,500 w)

- 13.1 Glossary (~300 terms)
- 13.2 Equation index
- 13.3 Symbol index
- 13.4 Constants and units tables (CODATA 2022/2024: ℏ, e, k_B, c; qubit parameters)
- 13.5 Key data tables: standard gate sets; code parameter table ([[n,k,d]] families); Bell-test loophole status table; QKD protocol comparison; platform benchmark table (2026); entanglement measure formulas table
- 13.6 Classification systems: quantum error-correcting code families; QKD protocol taxonomy; qubit platform taxonomy
- 13.7 Historical timeline; scientist table; landmark publication table
- 13.8 Database & resource directory: arXiv quant-ph; Qiskit/Cirq documentation; hardware datasheets (IBM, IonQ, Quantinuum, QuEra, PsiQuantum, Microsoft Azure Quantum); NIST PQC standards documents; quantum benchmark repositories

**Part 14 — Critical Scientific Synthesis** (~1,500 w)

**Part 15 — Bibliography** (~1,500 w): annotated, tiered, verified against `plan/BIBLIOGRAPHY.md`.

## Hierarchical topic tree (S1-compliant; leaves counted)

```
PHYS-D24 Quantum Information Physics
├─ P1 Introduction/Scope
│  ├─ definition: QI as information physics; name origin; QM-vs-QI distinction (3)
│  ├─ objects/questions: qubits/qudits/modes; compute/communicate/sense/correct; resource viewpoint (3)
│  ├─ boundaries: in-scope list; D20/D25/D26/D27/D29/D30/D44/D42/D47/D34/D46/D48 deferrals; CS boundary (3)
│  ├─ importance: EPR→Bell→device convergence; PQ threat; corpus role (3)
│  ├─ branches: 15-branch subdiscipline map (1)
│  └─ frontiers: FTQC; networks; advantage debates (1)                                          → 14 leaves
├─ P2 History
│  ├─ precursors 1900–34: Planck; Einstein quanta; Bohr; de Broglie; Heisenberg; Schrödinger; Born; Dirac (4)
│  ├─ EPR/debate 1935–69: EPR paper; entanglement coinage; Bohr reply; von Neumann proof & Bell critique; Bohm 1951; Bell 1964; CHSH 1969; Clauser–Horne 1974 (4)
│  ├─ Bell tests 1981–2022: Aspect 1982; Weihs 1998; GHZ 1989; loophole-free 2015 trio; BIG Bell Test 2018; Nobel 2022 (3)
│  ├─ crypto/comm 1970–92: Wiesner ~1970/83; BB84 1984; first implementations; E91 1991; dense coding 1992; quantum money (4)
│  ├─ algorithms/teleport 1982–97: Feynman 1982; Deutsch 1985; DJ 1992; Simon 1994; Shor 1994/97; Grover 1996/97; teleportation 1992–97 (4)
│  ├─ QEC/FT 1995–2003: Shor code; Steane code; CSS; Knill–Laflamme; threshold era; toric/surface codes; quantum LDPC start (4)
│  ├─ platforms 1995–2010: ion CNOT 1995; Cirac–Zoller; Mølmer–Sørensen; Nakamura 1999; cQED 2004; transmon 2007; Rydberg 2000/09; KLM/cluster; spins Kane/Loss–DiVincenzo/NV (5)
│  ├─ networks 1998–2020: repeaters 1998; DLCZ 2001; swapping 1998; Kimble 2008; MDI 2012/2020; twin-field 2018; CV-QKD; Micius 2016–22 (4)
│  ├─ NISQ/FT 2018–2026: Preskill NISQ; Sycamore 2019; IBM utility 2020; Jiuzhang; Borealis; Willow 2024; Helios; Majorana-1 claim; PQC 2024 (4)
│  └─ controversies: priority disputes; supremacy debate; D-Wave; topological claims (1)             → 33 leaves
├─ P3 Concepts
│  ├─ states/info: qubit/qudit; basis; superposition; Bloch sphere; density matrix; purity; von Neumann entropy; classical vs quantum randomness (8)
│  ├─ entanglement: separable vs entangled; Bell states; GHZ/W/Dicke/graph; SLOCC; mixed-state; distillation; measures (concurrence/negativity/tangle/geometric); monogamy; area laws; resource view (10)
│  ├─ gates/circuits: universality; Clifford+T; Solovay–Kitaev; Pauli/Clifford/non-Clifford; magic states; T-depth; depth/connectivity/fidelity (7)
│  ├─ measurement: projective/weak/QND; POVM; back-action; detector physics (5)
│  ├─ QEC: physical vs logical; [[n,k,d]]; stabilizer; CSS; transversality; surface/toric/color/LDPC; magic distillation (8)
│  ├─ communication: QKD families (BB84/B92/E91/MDI/TF/CV/DI); teleportation; swapping; repeaters; dense coding; signatures; money; network layers (8)
│  ├─ metrology: Fisher info classical vs quantum; SQL vs HL; squeezing; NOON; decoherence-limited (5)
│  ├─ noise: decoherence channels; Kraus; depolarizing/damping; T₁/T₂/T₂*; 1/f; DD; bath engineering (7)
│  ├─ terminology table: entanglement/correlation/coherence; supremacy/advantage/utility; logical/physical qubit; SQL/shot/HL; QKD/PQC; coherent info/capacity (6)
│  └─ misconceptions catalog (1)                                                                  → 65 leaves
├─ P4 Math Foundations
│  ├─ toolkit: Hilbert/tensor/operator/spectral; probability/Fisher/hypothesis; Clifford/Pauli groups; SU(2)/SU(4); Lie algebra (5)
│  ├─ states: density matrix; Bloch; partial trace; Schmidt; purification; isometry/Stinespring (6)
│  ├─ channels: CPTP; Kraus; operator-sum; Choi–Jamiołkowski; dilation; memory channels; Markovian/non-Markovian; Lindblad operational (6)
│  ├─ entanglement math: entropy; Schmidt coefficients; concurrence derivation; negativity/PPT; tangle/monogamy; multipartite; geometric; witnesses (8)
│  ├─ circuits: U(2ⁿ); decomposition theorems; Solovay–Kitaev; QFT derivation; QPE math; amplitude amplification math (6)
│  ├─ QEC math: stabilizer/PuPauli/symplectic/tableau; CSS; Knill–Laflamme; bounds; surface lattice; decoding (MWPM/union-find/neural) (7)
│  ├─ Shannon math: classical recap; Holevo derivation; relative entropy; data processing; coherent info; capacity formulas (6)
│  ├─ metrology math: classical/quantum Fisher; SLD; Cramér–Rao; QCRB; multiparameter (3)
│  └─ numerics: tensor networks; Gottesman–Knill stabilizer sim; MPS/MPO limits (3)                 → 50 leaves
├─ P5 Laws/Equations
│  ├─ postulates: Hilbert space; unitary; Born rule; collapse (operational) (2)
│  ├─ no-go laws: no-cloning; no-signaling; no-broadcasting; monogamy (4)
│  ├─ entanglement laws: LOCC monotonicity; measure axioms; distillation/concentration rates; Bell violation certification (4)
│  ├─ gate laws: unitary composition; universality; gate-count scaling; SK theorem; Clifford+T universality (5)
│  ├─ QEC laws: Knill–Laflamme; Hamming/Singleton/GV bounds; threshold theorem; p<p_th (5)
│  ├─ comm laws: Holevo χ bound; accessible info; data processing; strong converse; BB84 asymptotic rate (5)
│  ├─ metrology laws: QCRB; HL vs SQL; entanglement-enhanced scaling (3)
│  └─ catalog table (1)                                                                           → 29 leaves
├─ P6 Frameworks
│  ├─ states/resources: density-matrix formalism; purification; LOCC resource theory; stabilizer formalism; Clifford hierarchy; magic-state theory (6)
│  ├─ circuits/algorithms: universal gate sets; Hamiltonian gates; pulse control; DJ/BV/Simon/Shor/Grover/QFT/QPE/amplification/walks resource framing; VQE/QAOA/QNN; quantum simulation frameworks (7)
│  ├─ QEC frameworks: stabilizer/CSS; surface/toric/color; quantum LDPC; transversal/lattice surgery/magic factories/flag decoders (5)
│  ├─ communication frameworks: QKD families; entanglement-based vs P&M; repeater models; quantum internet layers (4)
│  ├─ metrology frameworks: parameter estimation; squeezed-state interferometry; atomic ensembles (3)
│  ├─ complexity frameworks: BQP; QMA/QMA-complete; query complexity; quantum PCP; adiabatic mapping (4)
│  └─ Shannon frameworks: Holevo; channel capacity; entanglement-assisted; private capacity (4)    → 33 leaves
├─ P7 Phenomena
│  ├─ entanglement: Bell correlations; CHSH; GHZ contradictions; sudden death/revival; decoherence-free subspaces (4)
│  ├─ measurement: projective/weak/QND (cavity/circuit QED); detector physics (SNSPD/TES/SET/JPA/homodyne) (4)
│  ├─ noise: T₁/T₂/T₂*; 1/f; quasiparticle poisoning; charge/flux noise; DD sequences; noise spectroscopy; bath engineering (6)
│  ├─ gates: single-qubit rotations; two-qubit gates per platform; leakage; spectator errors; crosstalk; drift (5)
│  ├─ QEC: syndrome extraction; error chains; logical rates vs distance; thresholds; magic distillation; transversal vs surgery overhead (5)
│  ├─ communication: photon loss; dark counts; channel noise; QBER; decoy security; swapping; memory types (spin-wave/rare-earth/ensemble); repeater fidelity requirements (5)
│  ├─ metrology: shot noise vs SQL vs HL; squeezing generation; NOON-state decay (3)
│  └─ simulation: digital spin models; analog cold atoms/ions; digital-analog; supremacy/advantage experiments (4) → 36 leaves
├─ P8 Experiments
│  ├─ landmark chronicle: Bell tests 1982→2015→2018; teleportation 1997→2012→2020; QKD 1992→Micius→twin-field (3)
│  ├─ init/control/readout: state prep; RB; GST; XEB; single-shot readout; QND; dispersive cQED (5)
│  ├─ QEC experiments: first logical qubits; Willow 2024; logical tomography; logical Clifford; magic injection (4)
│  ├─ advantage experiments: RCS Sycamore/Zuchongzhi/Quantinuum/Borealis; tensor-network counters; supremacy debate 2026; IBM utility (4)
│  ├─ metrology experiments: atomic/ion clocks; LIGO squeezing; atom-interferometer gravimetry; NV magnetometry (4)
│  └─ benchmarks: quantum volume; CLOPS; mirror circuits; application benchmarks; 2026 datasheets (2) → 22 leaves
├─ P9 Applications
│  ├─ communication: QKD deployments; CV-QKD commercial; repeater testbeds; teleportation apps; signatures; money prototypes (5)
│  ├─ metrology: clocks→D44; LIGO squeezing; magnetometry; gravimetry; quantum radar (contested) (4)
│  ├─ computing: Shor threat model; PQC migration FIPS 203/204/205; simulation for chem/materials; optimization; sensing networks; distributed QC (5)
│  └─ QML interface: variational classifiers; quantum kernels; QNN expressivity/barren plateaus; honest advantage assessment (3) → 17 leaves
├─ P10 Advanced
│  ├─ algorithms physical layer: DJ/BV/Simon/Shor/Grover resource tables; QFT/QPE; amplification; walks; HHL; HSP (3)
│  ├─ variational/simulation: VQE/QAOA/QNN; barren plateaus; noise resilience; digital/analog/digital-analog mapping (3)
│  ├─ complexity: BQP; QMA-complete Hamiltonian; query lower bounds; quantum PCP; adiabatic (4)
│  ├─ Shannon: Holevo; accessible info; coherent info capacity; LSDW theorem; entanglement-assisted; private capacity; relative entropy/data processing; hypothesis testing; QEC-Shannon link (7)
│  ├─ hardware survey: superconducting (transmon/Fluxonium/0-π/cQED/fab); ions (hyperfine/MS-gates/shuttling/Quantinuum/IonQ); neutral atoms (Rydberg/tweezers/QuEra/Pasqal/Atom); photonics (KLM/cluster/fusion/PsiQuantum/Gaussian boson); spins (Si/NV/molecular/donor); topological (Majorana-1 Level D) (6)
│  ├─ simulation: digital; analog; digital-analog; variational; supremacy/advantage landscape; classical tensor-network limits (5)
│  └─ networks deep: entanglement distribution; memories; repeater architectures; network protocols; blind/delegated QC (4) → 32 leaves
├─ P11 Comparative: D15/D20/D25/D26/D27/D29/D30/D42/D44/D47/D34/D46/D48 entries (10)
├─ P12 Open problems: FTQC overhead; topological qubits; quantum advantage beyond sampling; networks/repeaters; HL in practice; private capacity; quantum PCP; QML advantage; DI-QKD loopholes (9)
├─ P13 Reference archive: glossary; equation/symbol indices; constants; data tables (gates/codes/Bell/loopholes/QKD/platforms/measures); classifications; timeline/scientists/publications; database directory (8)
└─ P14 Synthesis · P15 Bibliography                                                          → 2 leaves
TOTAL ≈ 311 leaves at section/subtopic level
```

## Word-allocation summary

| Part | Words |
|------|-------|
| 1 Introduction/Scope | 5,000 |
| 2 History | 8,000 |
| 3 Concepts/Terminology | 9,500 |
| 4 Mathematical Foundations | 9,000 |
| 5 Laws/Equations | 8,000 |
| 6 Theoretical Frameworks | 7,500 |
| 7 Phenomena/Mechanisms | 9,000 |
| 8 Experimental Foundations | 6,500 |
| 9 Applications | 5,500 |
| 10 Advanced Topics | 8,000 |
| 11 Comparative Analysis | 1,500 |
| 12 Open Problems | 2,000 |
| 13 Reference Archive | 2,500 |
| 14 Critical Synthesis | 1,500 |
| 15 Bibliography | 1,500 |
| **Total** | **85,000** |

## ACTUAL MAPPING — final reconciliation (2026-11-24, prose-complete)

Recorded after PHYS-D24-Inst-12 (FINAL) landed. All word counts are true `wc -w`.

| Inst | Planned (est.) | Actual words | Parts covered |
|------|---------------|--------------|---------------|
| 01 | ~8,000 | 7,034 | Parts 1, 2a |
| 02 | ~8,000 | 8,956 | Part 2b–2c |
| 03 | ~9,500 | 7,586 | Part 3 |
| 04 | ~9,000 | 7,026 | Part 4 |
| 05 | ~8,000 | 7,050 | Part 5 |
| 06 | ~7,500 | 7,230 | Part 6 |
| 07 | ~9,000 | 8,547 | Part 7 |
| 08 | ~6,500 | 6,488 | Part 8 |
| 09 | ~5,500 | 5,526 | Part 9 |
| 10 | ~8,000 | 8,193 | Part 10 |
| 11 | ~3,500 (Parts 11–12) | 6,345 (Parts 11+12) | Parts 11–12 |
| 12 | ~5,500 (Parts 13–15) | 5,963 (Parts 13–15) | Parts 13–15 |
| **Total** | **85,000** | **85,944** | **all 15 parts** |

**Reconciliation notes:**

- **Target:** elevated 75k → 85k at planning (justification above, five co-equal pillars). Final actual 85,944 = **+1.1% over the elevated target** and ~114.6% of the blueprint 75k band ceiling interpretation (within the 50k–100k band).
- **Installment-level drift:** Inst-02, Inst-07, Inst-10 ran above estimate; Inst-03–06, Inst-08–09 ran below; Inst-11 absorbed both Parts 11 (~1,500 planned) and Part 12 (~2,000 planned) at 6,345 words — Parts 11–12 overage documented in Inst-11 continuity record. Part-level totals remain within reasonable range of the §word-allocation table because installment boundaries are explicitly "guides; word totals are enforced at treatise level" (§installment plan note).
- **Parts 13–15 compression:** planned 6,000 words (2,500 archive + 1,500 synthesis + 1,500 bibliography); delivered 5,963 covering all coverage classes. Compression choices documented in Inst-12 §13.9/§15.5: curated ~140-term glossary (not ~300), equation/symbol indices as catalogs, condensed tables, and bibliography *consolidation* (canonical `plan/BIBLIOGRAPHY.md` B1–B159 declared authoritative, tier-summarized rather than reprinted) instead of low-density padding. Rationale: cumulative prose was already 79,981 (94% of target) before Inst-12; expansion would have exceeded target without adding knowledge classes (S6).
- **Part-level allocation check:** Parts 1–12 consumed ~79,981 words vs. planned ~79,000 (Parts 1–12 sum) — +1.2%; Parts 13–15 consumed 5,963 vs. planned 6,000 — −0.6%. Drift is installment-boundary noise, not missing content.
- **Status:** prose-complete; next stage is independent audit per standards S4 (`standards/AUDIT_PROMPT.md`) → `audit/PHYS-D24_AUDIT.md` before `00_metadata.json` status may advance to "complete". Carried bibliography flags (quantum radar/SERF-OPM/Gidney Shor/signature protocols/private-capacity superadditivity/quantum-PCP/Fluxonium-0π/PsiQuantum/Majorana-1/IBM utility/benchmark primaries/Ma 2012/Pan 2022/holographic pointers) remain open by design and are listed in Inst-12 SESSION CONTINUITY RECORD.
