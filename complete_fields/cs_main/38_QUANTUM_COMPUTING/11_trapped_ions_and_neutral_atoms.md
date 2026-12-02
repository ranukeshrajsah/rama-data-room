---
id: qc-011
title: "Trapped Ions and Neutral Atoms"
domain: "Quantum Computing"
subdomain: "Quantum Hardware"
abstract: "Atomic quantum computing platforms: trapped ion qubits with laser control, neutral atoms in optical tweezers, Rydberg interactions, and the trade-offs between these platforms and superconducting qubits."
keywords: ["trapped ion", "neutral atom", "optical tweezer", "Rydberg", "laser control", "quantum gate", "IonQ", "Quantinuum", "Pasqal"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Bruzewicz et al. (2019). 'Trapped-ion quantum computing: Progress and challenges'. Applied Physics Reviews."
  - "Henriet et al. (2020). 'Quantum computing with neutral atoms'. Quantum."
  - "IonQ and Quantinuum documentation."
verification_status: "unverified_draft"
evidence_class: "experimentally_demonstrated"
related: ["qc-002", "qc-007", "qc-010", "qc-012", "qc-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/38_QUANTUM_COMPUTING/11_trapped_ions_and_neutral_atoms.md
document_type: document
last_reviewed: 2026-11-25
---

# Trapped Ions and Neutral Atoms

## 1. Trapped Ion Qubits

### 1.1 Principle

Individual ions (charged atoms) are trapped by electromagnetic fields (Paul trap) in ultra-high vacuum. The qubit is encoded in internal electronic states, typically hyperfine or optical transitions.

### 1.2 Qubit States

- **Hyperfine qubits**: Ground-state hyperfine splitting (~GHz), long coherence (~seconds).
- **Optical qubits**: Excited-state transitions (~THz), shorter coherence (~ms).

Common ions: ⁴³Ca⁺, ⁸⁸Sr⁺, ¹⁷¹Yb⁺, ¹³⁷Ba⁺.

### 1.3 Control and Measurement

- **Single-qubit gates**: Laser pulses or microwave pulses.
- **Two-qubit gates**: Laser-mediated (Mølmer-Sørensen) or microwave-mediated.
- **Measurement**: State-dependent fluorescence.

### 1.4 Advantages

- **High fidelity**: >99.9% single-qubit, >99.9% two-qubit.
- **Long coherence**: Seconds to minutes.
- **All-to-all connectivity**: Ions can be reordered.
- **Room-temperature operation**: Only lasers and electronics needed.

### 1.5 Challenges

- **Slow gates**: ~10–100 μs (vs ~50 ns superconducting).
- **Scaling**: Hard to trap many ions in single trap.
- **Laser complexity**: Multiple lasers required.

### 1.6 Multi-Zone Architectures

Multiple traps connected by ion shuttling:
- **QCCD (Quantum Charge-Coupled Device)**: Ions shuttled between zones.
- **QSCOUT**: Honeywell/Quantinuum architecture.
- **Ion chains**: Linear chains with individual addressing.

## 2. Neutral Atom Qubits

### 2.1 Principle

Neutral atoms are trapped by optical tweezers (focused laser beams) or optical lattices. Qubits are encoded in hyperfine ground states.

### 2.2 Rydberg Interactions

Atoms excited to Rydberg states exhibit strong dipole-dipole interactions:

- **Blockade**: One atom's excitation blocks another's.
- **Entanglement**: Controlled-phase gates via Rydberg blockade.
- **Range**: ~10 μm interaction range.

### 2.3 Control and Measurement

- **Single-qubit gates**: Laser pulses (Raman transitions).
- **Two-qubit gates**: Rydberg blockade.
- **Measurement**: Fluorescence imaging.

### 2.4 Advantages

- **Scalability**: Thousands of atoms in arrays.
- **Reconfigurability**: Optical tweezers can move atoms.
- **Fast gates**: ~100 ns to 1 μs.
- **High fidelity**: >99% two-qubit gates.

### 2.5 Challenges

- **Atom loss**: Atoms can be lost from traps.
- **Coherence**: Limited by laser noise and collisions.
- **Readout**: Destructive measurement requires reloading.

### 2.6 Architectures

- **Optical tweezers**: Reconfigurable arrays.
- **Optical lattices**: Regular grids.
- **Atom arrays**: Defect-free arrays with rearrangement.

## 3. Comparison with Superconducting

| Feature | Trapped Ions | Neutral Atoms | Superconducting |
|---------|-------------|---------------|-----------------|
| Gate speed | Slow (μs) | Medium (ns–μs) | Fast (ns) |
| Fidelity | Highest (>99.9%) | High (>99%) | High (>99%) |
| Coherence | Long (s) | Medium (ms) | Short (μs) |
| Connectivity | All-to-all | Reconfigurable | Nearest-neighbor |
| Scalability | Moderate | High | High |
| Operation | Room temp | Room temp | Cryogenic (~10 mK) |

## 4. State-of-the-Art

### 4.1 IonQ

- **Processors**: Aria, Forte, Tempo.
- **Qubits**: 25–64 trapped ions.
- **Cloud access**: AWS Braket, Azure Quantum.

### 4.2 Quantinuum

- **Processors**: H1, H2.
- **Qubits**: 10–32 trapped ions.
- **Architecture**: QCCD with ion shuttling.

### 4.3 Pasqal

- **Processors**: Fresnel, Alder.
- **Qubits**: 100+ neutral atoms.
- **Architecture**: Rydberg atom arrays.

### 4.4 QuEra

- **Processors**: Aquila, Beryllium.
- **Qubits**: 256 neutral atoms.
- **Architecture**: Neutral atom arrays.

## 5. Quantum Error Correction

### 5.1 Trapped Ions

- **All-to-all connectivity**: Simpler error correction codes.
- **High fidelity**: Lower overhead.
- **Demonstrations**: Logical qubits with distance 3–5.

### 5.2 Neutral Atoms

- **Reconfigurability**: Dynamic error correction codes.
- **Scalability**: Large arrays for surface code.
- **Challenges**: Atom loss, readout errors.

## 6. Future Directions

### 6.1 Trapped Ions

- **More ions**: Increase qubit count per trap.
- **Faster gates**: Improve gate speed.
- **Modular**: Connect multiple ion traps.

### 6.2 Neutral Atoms

- **Larger arrays**: Thousands of atoms.
- **Better control**: Improved laser systems.
- **Integration**: Combine with photonic interconnects.

## 7. Summary

Trapped ions offer the highest gate fidelities and longest coherence times, with all-to-all connectivity enabling simpler error correction. Neutral atoms provide scalability through large reconfigurable arrays and fast Rydberg-mediated gates. Both platforms operate at room temperature, unlike superconducting qubits. The choice between platforms depends on application requirements: trapped ions excel at high-fidelity small-scale computing, neutral atoms at scalable reconfigurable systems, and superconducting at fast high-qubit-count processors.

## 8. Trapped-Ion Physics in Depth

### 8.1 The Paul Trap

A Paul trap confines ions using a combination of static and oscillating electric fields. Earnshaw's theorem forbids stable confinement by static fields alone, so the trap applies a radio-frequency (RF) electric field at Ω_RF ≈ 10–50 MHz whose ponderomotive potential creates a harmonic pseudopotential:

    V_pseudo(r) = (e² E_RF² / 4 m Ω_RF²) · r²,

plus static axial confinement. Ions settle into a Wigner crystal — a linear chain (or 2D/3D crystal at large N) — because Coulomb repulsion balances the trap. The chain's normal modes of vibration (center-of-mass, stretch, etc.) mediate entanglement: laser pulses couple internal states to collective motion, and the resulting spin–motion entanglement is converted to spin–spin entanglement by closing the loop in phase space.

### 8.2 Qubit Encoding and the Lamb–Dicke Regime

Typical hyperfine qubits use the "clock" states of ions like ⁴³Ca⁺, ⁸⁸Sr⁺, ¹³⁷Ba⁺, or ¹⁷¹Yb⁺ — pairs of ground-state hyperfine levels separated by ~GHz that are first-order insensitive to magnetic field fluctuations, yielding coherence times of seconds to minutes. The Lamb–Dicke parameter η = k·z₀ quantifies the coupling between internal states and motion; when η ≪ 1 the ion's wavepacket is small compared to the optical wavelength, suppressing spontaneous emission into motional sidebands.

### 8.3 The Mølmer–Sørensen Gate

The workhorse two-qubit gate is the Mølmer–Sørensen (MS) gate, implemented by applying spin-dependent optical forces that excite a collective motional mode. In the Lamb–Dicke regime the effective interaction is

    H_MS = ℏ Ω η (σ_x^(1) + σ_x^(2)) (a e^{iδt} + a† e^{−iδt}),

where δ is the detuning from the motional sideband. When δ is chosen so that the motional state traverses a closed loop in phase space, the motion disentangles and the spins acquire the entangling operation exp(−i π/4 σ_x⊗σ_x) — locally equivalent to CNOT. MS gates are insensitive to the ions' thermal motion to first order, which is why they work well even with Doppler-cooled (not ground-state-cooled) chains, and they can address any pair of ions in the chain simultaneously, giving all-to-all connectivity.

### 8.4 Measurement

State-dependent fluorescence distinguishes qubit states: one state scatters many photons (bright) while the other is dark. Detection efficiencies approach unity because photons are collected for ~200 μs. This destructive readout is extremely high fidelity (>99.9%) but resets the ion — relevant for error correction cycles that reinitialize data qubits.

## 9. Trapped-Ion Architectures

### 9.1 Linear Chains and the Mode Spectrum

A chain of N ions has N axial modes; the center-of-mass mode couples most strongly and is the usual gate bus. Addressing individual ions requires tightly focused beams (~1 μm), which becomes harder as the chain grows — a 50-ion chain spans ~100 μm, and cross-talk between neighboring ions' beams rises. Mode crowding (adjacent modes approaching degeneracy) also complicates multi-mode gates.

### 9.2 QCCD Architectures

The Quantum Charge-Coupled Device (QCCD) paradigm, pursued by Quantinuum (formerly Honeywell), partitions the vacuum chamber into zones: memory zones hold long ion chains, gate zones perform operations on small subsets, and shuttling zones transport ions between them. Shuttling is performed by time-varying electrode voltages that move the crystal without heating it excessively; each shuttling operation costs ~10–100 μs and infidelity ~10⁻⁴–10⁻³. QCCD preserves high connectivity while bounding the size of any single chain.

### 9.3 Why Ion Count Stays Low

Trapped-ion systems today run 10–64 qubits commercially (IonQ Aria-class, Quantinuum H-series), far below superconducting counts. The reasons are physical: trap volume scales with ion number, laser addressing complexity grows, and every additional ion adds motional modes that must be cooled and controlled. The community bets on modularity — linking multiple traps via photonic interconnects — rather than single enormous chains.

## 10. Neutral-Atom Physics in Depth

### 10.1 Optical Tweezers and Atom Arrays

Neutral atoms (typically ⁸⁷Rb, ⁸⁵Rb, or Cs) are trapped in the intensity maxima of tightly focused laser beams (optical tweezers, ~0.5–1 μm waist, ~1 mK depth) or in optical lattices. Defect-free arrays of hundreds to thousands of atoms are assembled by loading a sparse random distribution and then **rearranging** atoms with movable tweezers into a target pattern — a logistics problem solved with sorting-network-style algorithms in ~tens of milliseconds. Once assembled, atoms can be moved individually during computation, enabling dynamic connectivity.

### 10.2 Rydberg Blockade in Detail

Exciting an atom to a Rydberg state (principal quantum number n ~ 50–100) produces a huge dipole moment; two nearby Rydberg atoms interact with a van der Waals shift V = C₆/r⁶ that can reach hundreds of MHz at r ~ 5–10 μm. If one atom is already in |r⟩, a laser resonant with the ground→Rydberg transition is shifted out of resonance for its neighbor — the **Rydberg blockade**. This conditional interaction implements a CZ gate: a π-pulse on the control atom, a 2π-pulse on the target conditioned on blockade, and a second π-pulse — with fidelities now exceeding 99% and gate times ~100–500 ns. Because interactions have finite range, atoms must be placed on a lattice with spacing tuned to the blockade radius.

### 10.3 Neutral-Atom Qubit Encoding and Readout

Qubits are typically encoded in hyperfine ground states (e.g., the clock states of ⁸⁷Rb or Cs) addressed by Raman transitions through an excited state. Readout is by fluorescence imaging: atoms in one hyperfine state are ejected or shelved while the other fluoresces, yielding site-resolved detection with >99% fidelity. The catch: imaging is destructive to the array's coherence budget in the sense that the measurement collapses and often loses atoms; mid-circuit readout and atom replacement are active engineering areas.

### 10.4 Atom Loss and Error Mechanisms

The dominant neutral-atom error is **atom loss** — background-gas collisions or tweezer intensity noise ejecting atoms — occurring at ~0.1–1% per operation timescale. Loss is detectable (the site goes dark) and can be corrected by reloading, which is an advantage over silent errors. Other errors include spontaneous emission during Rydberg excitation (mitigated by using two-photon excitation through intermediate states), Doppler shifts from atomic temperature (atoms are ~10–50 μK, requiring Raman or magic-wavelength addressing), and laser phase noise.

## 11. Comparative Analysis Revisited

| Dimension | Trapped Ions | Neutral Atoms | Superconducting |
|---|---|---|---|
| Physical qubit | Internal electronic state of charged atom | Internal state of neutral atom | Josephson-junction circuit |
| Gate mechanism | Laser/microwave + motion | Optical tweezers + Rydberg | Microwave pulses + couplers |
| Two-qubit gate time | 10–100 μs | 0.1–1 μs | 0.03–0.2 μs |
| Two-qubit fidelity | >99.9% | ~99–99.5% | ~99–99.7% |
| Coherence | 0.1–10 s | ~0.1–1 s (ground-state) | ~50–500 μs |
| Connectivity | All-to-all (chain/QCCD) | Programmable geometry | Fixed nearest-neighbor |
| Scaling path | Modular traps + photonics | Arrays of thousands | 3D + modular + cryo-CMOS |
| Operating environment | Room-temperature vacuum | Room-temperature vacuum | ~10 mK dilution fridge |
| Commercial maturity | IonQ, Quantinuum | Pasqal, QuEra, Atom Computing | IBM, Google, Rigetti, IQM |

## 12. Worked Examples

### 12.1 Lamb–Dicke Estimate

For a ⁴³Ca⁺ ion (m ≈ 40 u) in a trap with axial frequency ω_z/2π = 1 MHz, the ground-state wavepacket size is z₀ = √(ℏ/(2mω_z)) ≈ 6 nm. A 397 nm addressing beam gives η = 2πz₀/λ ≈ 0.09 — squarely in the Lamb–Dicke regime. Sideband Rabi frequency is ηΩ₀ where Ω₀ is the carrier Rabi frequency; sideband gates therefore run ~10× slower than carrier transitions, explaining why MS gates take tens of microseconds.

### 12.2 Rydberg Blockade Shift

For two ⁸⁷Rb atoms in n = 70 S states separated by r = 6 μm, C₆ ≈ 2π × 1000 GHz·μm⁶ (order of magnitude), giving V/h = C₆/(h r⁶) ≈ 1000 GHz·μm⁶ / (6 μm)⁶ ≈ 2π × 21 MHz. A laser Rabi frequency of ~1 MHz is far below this shift, so excitation of the second atom is blocked — clean CZ gate operation.

## 13. Exercises

1. **MS gate time.** Derive the condition for the motional loop closure in an MS gate and show why detuning δ = 2ηΩ√N (for N ions in the COM mode) gives a maximally entangling gate at time t = π/(2ηΩ√N)·(π/2)... (set up the phase-space trajectory; state the final spin operation).

2. **Blockade radius.** Define the blockade radius R_b by V(R_b) = ℏΩ_Rydberg. For C₆/h = 500 GHz·μm⁶ and Ω_Rydberg/2π = 2 MHz, compute R_b and the maximum lattice spacing that still gives blockade.

3. **Chain mode spacing.** A 10-ion chain has axial COM frequency 1 MHz. Estimate the spacing between the COM and first stretch modes and explain why mode crowding limits chain length for fixed trap frequency.

4. **Comparative fidelity.** A 1000-gate circuit runs on each platform with per-two-qubit-gate infidelity 10⁻³ (ions), 5×10⁻³ (atoms), 3×10⁻³ (superconducting), and 1000 single-qubit gates with 10⁻⁴ infidelity. Rank the platforms by expected circuit infidelity and discuss where the crossover lies.

5. **Atom rearrangement.** A 10×10 tweezer array loads with 50% filling. Describe a greedy algorithm to compact atoms to a defect-free 8×8 region and estimate the number of atom moves required.

## 14. Further Reading

- Bruzewicz, Schafer, Sage & Chiaverini (2019), "Trapped-ion quantum computing: Progress and challenges", Applied Physics Reviews — standard review.
- Henriet et al. (2020), "Quantum computing with neutral atoms", Quantum — neutral-atom review.
- Saffman, Walker & Mølmer (2010), "Quantum information with Rydberg atoms", Reviews of Modern Physics — Rydberg gates.
- Wright et al. (2019), "Benchmarking an 11-qubit quantum computer", Nature Communications — trapped-ion benchmark.
- Browaeys & Lahaye (2020), "Many-body physics with individually controlled Rydberg atoms", Nature Physics — atom-array physics.
- Bruzewicz et al. and QCCD literature: Lekitsch et al. (2007), "Blueprint for a microwave trapped ion quantum computer", PRL.

## 15. Error Correction on Atomic Platforms

### 15.1 Why Connectivity Matters

Error-correcting codes like the surface code assume geometrically local interactions. Atomic platforms invert this: trapped ions offer all-to-all connectivity, so codes designed for arbitrary connectivity — such as qLDPC (quantum low-density parity-check) codes — can achieve better encoding rates and lower overhead than surface codes. Neutral atoms sit in between: their geometry is reconfigurable, so they can implement surface-code-like local layouts **and** long-range links by moving atoms, at the cost of shuttling time.

### 15.2 Demonstrations

Trapped-ion systems have demonstrated small logical qubits — for example, encoding a logical qubit in a few-ion code and showing error suppression as code size grows — leveraging gate fidelities above 99.9%. Neutral-atom arrays have demonstrated high-fidelity entanglement of dozens of atoms and are scaling toward surface-code-size arrays (hundreds to thousands of sites). Neither platform has yet demonstrated a fully error-corrected logical qubit outperforming its best physical qubit at scale; that milestone — "below threshold" logical operation — has so far been claimed publicly only on superconducting hardware, though atomic platforms' lower physical error rates suggest they may reach it with fewer physical qubits.

### 15.3 Atom Loss as a Correctable Error

A unique feature of neutral atoms: loss is heralded (the site goes dark in fluorescence imaging), so erasure errors can be handled more efficiently than depolarizing errors — erasure thresholds for surface codes are roughly twice as high. This has motivated proposals to convert atom loss into a known erasure and use erasure-adapted codes, potentially making neutral atoms unusually well suited to early fault tolerance despite their lower gate fidelity.

## 16. Outlook and Open Problems

The central open problem for trapped ions is **scaling without losing fidelity**: larger chains degrade gate speed and addressing, and QCCD shuttling introduces new error channels. Photonic interconnects between ion traps could bypass this entirely but require high-efficiency ion–photon interfaces that remain an active research frontier.

For neutral atoms, the central problems are **survival and control**: extending coherence while rearranging and imaging, improving two-qubit gate fidelity toward the 99.9%+ regime where error-corrected advantage becomes cheap, and integrating fast classical feedback (rearrangement and decoding) within the coherence window. The platform's combination of reconfigurability, thousands of sites, and room-temperature operation makes it arguably the most credible path to million-qubit-scale arrays, provided gate fidelity keeps pace with scale.

Both platforms share a strategic role: they are the strongest candidates for **early fault-tolerant quantum simulation and chemistry** — domains where all-to-all or reconfigurable connectivity and high fidelity matter more than raw gate speed, and where even a few hundred high-quality logical qubits could outperform classical methods.

## 17. Practical Considerations for Practitioners

When evaluating these platforms for a workload, three questions dominate. **Circuit depth**: atomic platforms' microsecond gates limit the number of sequential operations within a coherence time to roughly coherence_time / gate_time — on the order of 10⁴–10⁵ entangling gates for ions and 10³–10⁵ for atoms — comfortably above what near-term error-corrected circuits require but far below what unencoded deep algorithms would need. **Connectivity pattern**: algorithms heavy in nonlocal two-qubit gates (quantum chemistry's all-to-all orbital interactions, certain QAOA graphs) favor ions; algorithms with local geometric structure (lattice models, some optimization) favor atoms and superconductors alike. **Classical integration**: atomic systems need fast beam/ tweezer control and imaging pipelines rather than cryostats, which changes data-center requirements fundamentally — a neutral-atom machine is closer to a precision optics laboratory than a supercomputer. Finally, note that all three platforms expose cloud access, so platform choice today is rarely binding: the same algorithms (VQE, QAOA, QPE circuits) are being benchmarked across platforms to build the empirical evidence base that will inform the eventual hardware convergence.
