---
title: "PHYSICS DOMAIN 24 — QUANTUM INFORMATION PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/installments/PHYS-D24-Inst-07.md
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
actual_word_count: "8,547 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 7 of 12 (per TOC_AND_ALLOCATION)"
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
ACTUAL WORD COUNT:      8,547 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 7 of 12 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Graduate-level quantum mechanics (PHYS-D20): Hilbert
                        space, density matrices, measurement postulates;
                        quantum information theory at Parts 3–6 of this
                        treatise (states, channels, entanglement measures,
                        gates, codes, communication and metrology laws)
PRIMARY SUBJECTS:       physical phenomena and mechanisms of quantum
                        information: nonclassical correlations and entanglement
                        dynamics; measurement and detector physics; decoherence,
                        noise spectra, and dynamical decoupling; physical gate
                        implementation; quantum error-correction phenomenology;
                        photonic loss, dark counts, swapping, and repeater
                        mechanisms; shot noise, squeezing, and NOON-state decay;
                        digital and analog quantum-simulation phenomena
RELATED DOMAINS:        PHYS-D15, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D25, PHYS-D26,
                        PHYS-D27, PHYS-D29, PHYS-D30, PHYS-D34, PHYS-D42, PHYS-D44,
                        PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Density matrices and CPTP noise channels; Bloch
                        representation; entanglement measures; POVMs and
                        detector POVM models; Lindblad-style relaxation and
                        dephasing rates; stabilizer syndrome extraction;
                        channel-loss and QBER bookkeeping; Fisher information
                        and squeezing; Trotter error estimates
EXPERIMENTAL REQUIREMENTS: Experimental realization details are treated at the
                        mechanism level; detailed benchmark protocols,
                        tomography, and device metrics are deferred to Part 8
PRIMARY SOURCES:        Bell 1964 [D24-B2]; CHSH 1969 [D24-B3]; Aspect et al.
                        1982 [D24-B5]; Hensen et al. 2015 [D24-B6]; Giustina
                        et al. 2015 [D24-B7]; Shalm et al. 2015 [D24-B154];
                        BIG Bell Test 2018 [D24-B155]; Pan et al. GHZ 2000
                        [D24-B144]; Nielsen & Chuang 2010 [D24-B80]; Watrous
                        2018 [D24-B81]; Horodecki et al. RMP 2009 [D24-B90];
                        Devoret & Schoelkopf 2013 [D24-B98]; Monroe et al. RMP
                        2021 [D24-B99]; Saffman et al. RMP 2010 [D24-B101];
                        Kok et al. RMP 2007 [D24-B105]; Fowler et al. 2012
                        [D24-B96]; Terhal RMP 2015 [D24-B97]; Wehner et al.
                        2018 [D24-B104]; Luo/Lo review chain [D24-B67];
                        Giovannetti et al. 2006 [D24-B73]; Pezzè & Smerzi RMP
                        2018 [D24-B74]; Aasi et al. 2013 [D24-B78]; Leibfried
                        et al. 2004 [D24-B77]; Arute et al. 2019 [D24-B54];
                        Zhong et al. 2020 [D24-B55]; Madsen et al. 2022
                        [D24-B56]; Wu et al. 2021 [D24-B157]; Gao et al. 2025
                        [D24-B159]
SECONDARY SOURCES:      Benenti et al. 2007 [D24-B84]; Nielsen 2005 [D24-B123];
                        Preskill NISQ 2018 [D24-B156]; platform reviews
                        [D24-B98]–[D24-B102]; historical/contextual sources
                        [D24-B135]–[D24-B146]
KNOWN LIMITATIONS:      Installments 8–12 pending; Parts 7–15 incomplete;
                        platform parameters are given only as representative or
                        order-of-magnitude values unless a bibliography-keyed
                        experiment supplies a measurement; several noise and
                        decoder details remain device- and model-dependent;
                        B157/B159 are now cited for superconducting sampling
                        experiments while their interpretation remains contested
NEXT INSTALLMENT:       PHYS-D24-Inst-08.md (Part 8 Experimental Foundations &
                        Measurement, §§8.1–8.6: landmark experiments, qubit
                        initialization/control/readout, error-correction
                        experiments, quantum-advantage experiments, metrology
                        experiments, benchmarking infrastructure, ~6,500 words)
```

**Installment:** 07 · **Parts covered:** Part 7 complete (§§7.1–7.8: entanglement phenomena; measurement phenomena; noise and decoherence phenomena; gate implementation phenomena; error correction phenomena; communication phenomena; metrology phenomena; simulation phenomena) · **Evidence classification:** claims carry Level A–E epistemic tags and `[D24-Bnn]` bibliography keys per standards addendum S2.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS

Parts 3–6 established the objects, mathematics, laws, and frameworks of quantum information. Part 7 changes register: instead of asking what the formalism permits, it asks **what physically happens**. The questions are mechanistic. What interaction produces a Bell correlation? What microscopic process makes a measurement projective, weak, or quantum nondemolition? Which bath degrees of freedom cause relaxation, dephasing, 1/f noise, quasiparticle poisoning, charge noise, or flux noise — and which dynamical-control sequences suppress them? How does a two-qubit gate actually arise in a superconducting circuit, a trapped ion, a neutral-atom array, or a photonic interferometer? What does a stabilizer syndrome look like in hardware, how do error chains form, and why does a larger code distance suppress logical failure? What limits a quantum key over deployed fiber or free space? How is squeezing generated, why does a NOON state decay so rapidly, and what does a random-circuit-sampling experiment physically measure? This part answers those questions at the level of mechanisms, while leaving the systematic experimental protocols and benchmark metrics of Part 8 to that part.

The recurring methodological point is that quantum-information "phenomena" are rarely universal constants. A Bell violation, a gate infidelity, a QBER, a squeezed quadrature, or a logical error rate is the output of a specific physical model with assumptions about Hamiltonians, baths, detectors, calibration, and statistics. The correct unit of explanation is therefore not a slogan — entanglement is "spooky," noise is "decoherence," advantage is "quantum" — but a mechanism plus a parameter regime plus an evidence level.

## 7.1 Entanglement phenomena

### 7.1.1 Nonclassical correlations, Bell tests, GHZ contradictions, and contextuality pointers

The first entanglement phenomenon is the **nonclassical correlation itself**: measurement outcomes on two or more subsystems that cannot be reproduced by any local hidden-variable model respecting the operational assumptions of the experiment. For two qubits the canonical quantitative witness is the CHSH expression. For measurement settings a,b on Alice's side and a′,b′ on Bob's side, define correlators E(a,b) = P(++) + P(--) − P(+-) − P(-+) and the CHSH parameter

S = |E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′)|.

Any local realistic model obeying locality and measurement independence gives S ≤ 2; quantum mechanics permits values up to the Tsirelson bound S ≤ 2√2 for a maximally entangled two-qubit state and suitable Pauli-basis settings (Level A as theorems; src: [D24-B2], [D24-B3], [D24-B80]). The physical phenomenon is therefore not merely correlation — classical correlations can reach the algebraic maximum of local expressions in other settings — but **correlation without a common-cause decomposition compatible with the chosen measurements**. The aspect experiments of Aspect, Dalibard, and Roger closed the locality loophole by switching analyzer settings while photons were in flight [D24-B5], and the 2015 loophole-free tests by Hensen et al. [D24-B6], Giustina et al. [D24-B7], and Shalm et al. [D24-B154] closed the detection and locality loopholes in separate platforms; the BIG Bell Test used human-generated measurement choices to address freedom-of-choice concerns [D24-B155]. These experiments establish the phenomenon as Level A physics: nature produces correlations incompatible with local realism under the stated assumptions, while remaining compatible with no-signaling.

Multipartite entanglement changes the *form* of the phenomenon. Bell-inequality violations for two parties are statistical; Greenberger–Horne–Zeilinger (GHZ) arguments show that for three or more parties certain perfect correlations lead to a contradiction with local realism **without an inequality** (Level A as logic; src: [D24-B145], [D24-B144]). The 2000 three-photon GHZ experiment of Pan et al. observed the required correlations in a photonic implementation [D24-B144]. The physical mechanism is the same — a single entangled state assigned to a joint Hilbert space, with local measurement bases chosen so that the joint outcomes have a parity incompatible with any local assignment — but the contradiction is deterministic rather than statistical. GHZ states therefore function as sharp logical witnesses: they test the structure of local realism more cleanly than CHSH, at the cost of requiring higher-quality state preparation and lower loss tolerance.

A related but distinct phenomenon is **contextuality**: the outcome statistics of a measurement can depend on which compatible observables are measured jointly, even when the state itself is not entangled across spatially separated parties. The Kochen–Specker theorem shows that noncontextual hidden-variable models cannot reproduce quantum mechanics in dimension d ≥ 3 [D24-B146]. Contextuality is not the same as entanglement, but the two share the same root in Hilbert-space structure; in modern quantum information, contextuality supplies resources for computation with restricted gate sets and for certain device-independent certification schemes (Level B as resource claims; deeper interpretation deferred to PHYS-D25). This part treats contextuality only as a phenomenon adjacent to entanglement phenomena; its philosophical and foundational status belongs to D25.

### 7.1.2 Entanglement sudden death, revivals, and decoherence-free subspaces

Entanglement is not a conserved quantity. Under local noise a composite state can lose all entanglement in finite time even though the local subsystems retain substantial purity — a phenomenon called **entanglement sudden death** (ESD). The mechanism is transparent in the amplitude-damping channel of §7.3: for two qubits subject to independent local damping, an initially entangled state acquires a mixed component whose concurrence can hit zero at a finite time and remain zero thereafter under Markovian noise (Level A as channel prediction; Level B as observed in specific platforms; src: [D24-B90], [D24-B80]). The reason is quantitative: concurrence is a nonlinear function of the density matrix, so it can cross zero before either local Bloch vector becomes maximally mixed. ESD is therefore a property of the *entanglement measure and channel*, not a mysterious extra interaction; it marks the point at which the remaining correlations become compatible with a separable decomposition.

By contrast, **entanglement revivals** occur when the bath retains memory or when the noise is non-Markovian: information temporarily leaves the system, partially returns, and the entanglement measure can rise again after a dip (Level B/C; src: [D24-B90], [D24-B80]). Whether a given experiment shows revivals depends on bath correlation times relative to gate and measurement times — a parameter regime question, not a universal law.

The constructive counterpart is the **decoherence-free subspace (DFS)** and, more generally, noiseless subsystems. If the dominant noise couples identically to two or more qubits — for example, a common fluctuating magnetic field or a shared phonon mode — states that are invariant under the noise algebra remain uncorrupted while still encoding logical information. A simple DFS for two qubits under collective dephasing is the singlet-like subspace spanned by states with total-spin symmetry appropriate to the noise algebra; the precise code depends on the noise group (Level A as general theory; Level B/C for realized DFS implementations; src: [D24-B80], [D24-B87]). DFSs are not a replacement for active QEC: they require engineering or discovering a symmetry, and residual noncollective noise still requires correction. They are best understood as a first step in the hierarchy — exploit symmetry if available, then encode redundantly, then actively correct — that reappears in surface-code and bosonic-code design in §7.5.

**Figure 7.1 — Entanglement phenomena under local noise (schematic).** The figure traces the qualitative trajectory of concurrence for three cases. In the first, independent amplitude damping drives concurrence monotonically to zero at a finite time — entanglement sudden death. In the second, a non-Markovian or revival-capable bath produces a dip followed by partial recovery. In the third, a decoherence-free subspace keeps the encoded entanglement approximately constant until residual nonsymmetric noise dominates. The point of the figure is not a particular experimental curve — the timescales are platform-dependent — but the structural distinction among monotonic Markovian loss, memory-assisted revival, and symmetry-protected persistence.

## 7.2 Measurement phenomena

### 7.2.1 Projective, weak, and quantum nondemolition measurement

Measurement is where abstract postulates become device physics. In the strongest idealization, a **projective measurement** couples the system to an apparatus whose pointer states are orthogonal and whose interaction implements the Lüders update: outcome m occurs with probability Tr(E_mρ) and the conditional state is projected onto the corresponding eigenspace (Level A; src: [D24-B80]). Real measurements are never infinitely projective in one step. A **weak measurement** couples the system weakly to a meter and extracts only partial information; the back-action is correspondingly partial, and continuous sequences of weak measurements generate stochastic quantum trajectories rather than definite collapses (Level A as theory; Level B as implemented in circuit-QED and atomic systems; src: [D24-B80], [D24-B81]). Weak measurements are essential not only for foundational questions but for feedback control, state estimation, and continuous parity measurement in error correction (Part 10).

A **quantum nondemolition (QND) measurement** is stronger than weak: it measures an observable without adding the noise that would disturb that same observable in subsequent measurements. The canonical QND mechanism is dispersive coupling: a photon number or qubit state shifts the resonance frequency of a cavity or oscillator, and the phase or amplitude of a probe field reveals the observable while leaving its eigenvalue unchanged to leading order (Level A as mechanism; Level B as device performance; src: [D24-B45], [D24-B102], [D24-B98]). Circuit QED realizes this naturally: a superconducting qubit coupled to a microwave resonator produces a state-dependent dispersive shift χ, so microwave transmission through the resonator reports the qubit state without directly absorbing a qubit excitation (Level B; src: [D24-B45], [D24-B98]). Cavity-QED implementations with atoms or ions use the same principle in optical domains [D24-B102]. QND readout is therefore not a separate postulate but a designed interaction Hamiltonian whose back-action is routed into an ancilla degree of freedom.

The general operational description is the POVM. Any detector — threshold photodetector, homodyne receiver, charge sensor — defines a positive operator-valued measure {E_m} satisfying Σ_m E_m = I; Born's rule gives probabilities and, for nonselective evolution, the system undergoes the CPTP map ρ ↦ Σ_m M_m ρ M_m† with E_m = M_m†M_m (Level A; src: [D24-B80], [D24-B81]). Detector imperfections — finite efficiency, dark counts, timing jitter, afterpulsing, gain noise, dead time — appear as deviations of {E_m} from an ideal projective or Gaussian measurement. Part 8 treats their characterization systematically; here the mechanism is what matters: a detector is a physical amplifier that converts a quantum signal into a classical record, and every amplifier adds noise bounded by quantum-limited uncertainty relations (Level A for the limits; Level B for specific amplifiers).

### 7.2.2 Detector physics: SNSPDs, transition-edge sensors, single-electron devices, amplifiers, and homodyne readout

Single-photon detection illustrates how microscopic physics becomes a binary or analog classical record. A **superconducting nanowire single-photon detector (SNSPD)** biases a narrow superconducting wire near its critical current. Absorption of a photon creates a local hotspot that temporarily destroys superconductivity; the resulting voltage pulse across the wire is amplified and timestamped. The detector's figures of merit — system detection efficiency, dark-count rate, timing jitter, maximum count rate — arise from the hotspot dynamics, optical coupling, and readout electronics (Level B as device physics; src: [D24-B67], [D24-B52], [D24-B95]). SNSPDs are the dominant high-efficiency telecom-band detectors in modern QKD and photonic experiments because they combine high efficiency with low timing jitter; their dark counts and dead time still enter QBER budgets (§7.6).

A **transition-edge sensor (TES)** operates differently: a superconducting film biased within its superconducting transition absorbs a photon, and the resulting temperature change produces a measurable resistance change read out by a superconducting quantum interference device (SQUID) or similar low-noise amplifier. TESs can resolve photon energy and photon number with high efficiency, at the cost of slower recovery and more complex cryogenic readout than SNSPDs (Level B; src: [D24-B52], [D24-B95]). The contrast is instructive: SNSPDs trade energy resolution for speed and simplicity, while TESs trade speed for spectroscopic information.

For solid-state qubits, **single-electron transistors (SETs)** and related charge sensors detect tiny changes in electrostatic potential or current. An SET is a nanoscale tunnel junction whose conductance is exquisitely sensitive to the charge state of a nearby island or quantum dot; it can resolve single-electron charging events and, in spin-qubit architectures, enable spin-to-charge conversion readout (Level B; src: [D24-B130], [D24-B44]). The mechanism is again amplifier physics: the qubit does not announce itself directly but shifts an electrochemical potential, current, or tunnel rate that a classical electrometer resolves.

Microwave readout of superconducting qubits uses two related technologies. A **parametric amplifier** — most importantly the Josephson parametric amplifier in circuit QED — amplifies a weak microwave signal while adding noise approaching the quantum limit; near-quantum-limited amplification is what makes single-shot dispersive readout possible in reasonable integration times (Level B; src: [D24-B98]). **Homodyne and heterodyne detection** measure a quadrature or both quadratures of a microwave or optical field by interfering the signal with a strong local oscillator; homodyne yields one quadrature, heterodyne yields a joint noisy measurement of both. In continuous-variable QKD and optical metrology these are the canonical measurement primitives (Level A as formalism; Level B as deployed implementations; src: [D24-B52], [D24-B95], [D24-B105]). The unifying mechanism across all these detectors is **quantum-limited amplification followed by classical discrimination**: the quantum signal is converted into a noisy classical variable, and the measurement POVM is set jointly by the quantum interaction and the classical decision threshold.

## 7.3 Noise and decoherence phenomena

### 7.3.1 Relaxation, dephasing, and structured noise spectra

Open quantum systems lose information because the system couples to degrees of freedom that are not controlled. At the operational level used in QIP, the dominant phenomenology is captured by characteristic times and noise spectra rather than by a unique microscopic Hamiltonian (Level A for the channel formalism; Level B for platform-specific mechanisms; src: [D24-B80], [D24-B87]):

- **Energy relaxation (T₁).** An excited state |1⟩ decays toward the ground state |0⟩ at rate Γ₁ = 1/T₁. Mechanisms include spontaneous emission into electromagnetic modes, quasiparticle tunneling in superconducting circuits, phonon emission in ions and defects, and leakage from a computational subspace into noncomputational states. T₁ limits how long population information survives.
- **Dephasing (T₂).** Coherences ρ₀₁ decay at rate Γ₂ = 1/T₂. If amplitude damping is the only channel, T₂ = 2T₁; in practice additional pure dephasing makes T₂ < 2T₁. Mechanisms include fluctuations in transition frequency, magnetic-field noise for spin qubits, charge noise for transmons and quantum dots, flux noise for flux-tunable circuits, and laser phase noise for atomic qubits (Level B; platform specifics cited below).
- **Inhomogeneous dephasing (T₂*).** In ensembles, static or slowly varying disorder produces a Gaussian or nonexponential decay of ensemble coherence characterized by T₂*; refocusing pulses can recover part of this loss, distinguishing it from irreversible T₂ decay (Level A as ensemble concept; Level B for specific systems).
- **1/f noise.** Many solid-state qubits exhibit noise spectral density S(ω) ∝ 1/ω^α with α near unity over broad frequency ranges. The microscopic origins differ by platform — fluctuating two-level defects in dielectrics, charge traps near semiconductor interfaces, flux noise from surface spins or vortex motion — but the operational consequence is similar: low-frequency noise produces random frequency shifts that accumulate phase errors and are especially damaging to idle qubits and slow gates (Level B; src: [D24-B98], [D24-B130]).
- **Quasiparticle poisoning.** In superconducting circuits, unpaired quasiparticles can tunnel across Josephson junctions, changing parity and inducing correlated or random transitions. Because the quasiparticle density depends on temperature, shielding, and device geometry, it is both a fundamental decoherence channel and an engineering target (Level B; src: [D24-B98]).
- **Charge and flux noise.** For charge-sensitive qubits such as the original Cooper-pair box and for flux-tunable couplers, offset charge and flux bias fluctuations directly modulate the qubit frequency or coupling; transmon design mitigates charge noise by reducing charge dispersion, while tunable couplers must be operated or filtered to avoid flux-noise-induced crosstalk (Level B; src: [D24-B46], [D24-B98]).

These channels are not independent in hardware. A single physical defect can produce both relaxation and dephasing, and a single control line can carry correlated noise to several qubits. The correct description is therefore a noise **spectrum** S(ω) plus correlation structure across qubits, not a list of isolated rates (Level B as methodology; src: [D24-B98], [D24-B130]).

### 7.3.2 Dynamical decoupling, noise spectroscopy, and bath engineering

Once noise is represented spectrally, three control strategies emerge. **Dynamical decoupling (DD)** applies a sequence of fast control pulses that effectively average the system-bath coupling to zero over a cycle. The spin-echo sequence is the canonical two-pulse example: a π pulse midway through free evolution refocuses static or slowly varying detuning and converts dephasing into a measurable echo. Carr–Purcell–Meiboom–Gill (CPMG) and XY-family sequences generalize this to multiple refocusing pulses and suppress broader bands of low-frequency noise; the filter-function formalism shows that a DD sequence acts as a frequency filter on the noise spectrum (Level A for filter theory; Level B for implemented performance; src: [D24-B80], [D24-B87]). DD does not reduce energy relaxation T₁ — it cannot undo spontaneous emission — but it can substantially extend effective coherence for phase errors when noise is concentrated at low frequencies.

**Noise spectroscopy** measures the spectrum itself. By applying dynamical-decoupling sequences with varied pulse spacings and recording the resulting coherence decay, one reconstructs S(ω) over a bandwidth set by the pulse timing and hardware bandwidth; related techniques use Ramsey fringes, echo decay, or engineered noise to identify defect and fluctuator models (Level B; src: [D24-B98], [D24-B130]). The phenomenon being measured is real — noise is not merely a nuisance parameter — and identifying whether it is 1/f, Lorentzian fluctuator noise, or white quantum noise determines which mitigation is possible.

**Bath engineering** changes the environment rather than only the system. Examples include filtering control lines to remove microwave noise, thermalizing or shielding a sample to reduce quasiparticles, choosing materials and dielectrics with fewer two-level defects, operating at sweet spots where first-order noise sensitivity vanishes, and using symmetries to place logical information in a decoherence-free subspace (§7.1.2). In each case the physical mechanism is the same: modify either the spectral density of the bath or the system's coupling to it (Level B as engineering practice; src: [D24-B98], [D24-B101], [D24-B130]). The strategic hierarchy is therefore: identify the noise spectrum, choose control (DD/filtering/sweet-spot operation) if the noise is addressable, and encode against what remains — exactly the logic that later becomes fault-tolerant QEC.

**Worked Example 7.1 — coherence decay under amplitude damping plus pure dephasing (unit checks).** Consider an illustrative two-level channel with T₁ = 120 µs and measured ensemble coherence time T₂ = 180 µs. Write the coherence decay as

ρ₀₁(t) = ρ₀₁(0) exp(−t/(2T₁)) exp(−t/T_φ),

where the first factor is the amplitude-damping contribution and the second is pure dephasing. Defining T₂ by ρ₀₁(t)=ρ₀₁(0)e^{−t/T₂} gives

1/T₂ = 1/(2T₁) + 1/T_φ.

With T₂ = 180 µs and 2T₁ = 240 µs,

1/T_φ = 1/180 − 1/240 = (4−3)/720 µs⁻¹ = 1/720 µs⁻¹,

so T_φ = 720 µs. For an initial |+⟩ = (|0⟩+|1⟩)/√2, ρ₀₁(0)=1/2 and p_e(0)=1/2. At t = 90 µs:

p_e(t) = 0.5 e^{−90/120} = 0.5 e^{−0.75} ≈ 0.236,
ρ₀₁(t) = 0.5 e^{−90/180} = 0.5 e^{−0.5} ≈ 0.303,

so in the computational basis ρ(t) ≈ [[0.764, 0.303],[0.303, 0.236]] and the Bloch-vector length is √(0.528² + 0.607²) ≈ 0.804, corresponding to purity Trρ² ≈ 0.823. **Unit checks:** T₁, T₂, and T_φ are all times in microseconds; their inverses are rates in µs⁻¹; the exponents t/T are dimensionless; density-matrix elements and Bloch components are dimensionless. The result shows why gate fidelity budgets must be expressed per operation time: at t = 90 µs the population has lost about 52.8% of its excited-state probability relative to the initial value (1 − e^{−0.75} ≈ 0.528), while the off-diagonal coherence retains about 60.7% of its initial magnitude (e^{−0.5} ≈ 0.607). These numerical values are illustrative parameters, not a claim about a specific device; actual T₁, T₂, and noise spectra are Level B device quantities (src: [D24-B98], [D24-B130]).

## 7.4 Gate implementation phenomena

### 7.4.1 Single-qubit rotations and two-qubit entangling mechanisms

A single-qubit gate is physically a shaped Hamiltonian evolution. In the rotating frame of the qubit transition, a resonant microwave or laser drive produces Rabi oscillations between |0⟩ and |1⟩; detuning and pulse area control the rotation axis and angle. In superconducting circuits the drive is a microwave tone applied through a control line or cavity; in trapped ions it is a laser or Raman transition; in neutral atoms it is an optical or microwave transition between hyperfine or Rydberg states; in spin qubits it is an electron-spin resonance or exchange-mediated coupling (Level B; platform reviews [D24-B98], [D24-B99], [D24-B101], [D24-B130]). The ideal unitary U = exp(−iθ n·σ/2) emerges only after calibration of amplitude, phase, detuning, and duration; errors appear as over-rotation, leakage to noncomputational levels, and stochastic phase noise.

Two-qubit entangling gates are more varied because the interaction Hamiltonian differs by platform:

- **Superconducting circuits.** Coupling through a tunable bus or parametric drive produces effective interactions that can implement iSWAP-like swap oscillations or CZ-like controlled-phase gates. The transmon's insensitivity to charge noise [D24-B46] and circuit-QED strong coupling [D24-B45] provide the physical substrate; gate errors arise from residual ZZ coupling, leakage to higher transmon levels, flux noise in tunable elements, and microwave crosstalk (Level B; src: [D24-B98]).
- **Trapped ions.** The Mølmer–Sørensen mechanism uses spin-dependent optical forces to couple internal spin states to collective motional modes; adiabatic or pulsed control of the forces produces entangling XX interactions and geometric-phase gates. Ion systems have long coherence and high-fidelity state-dependent fluorescence readout, but scaling requires shuttling, mode control, and mitigation of motional heating (Level B; src: [D24-B42], [D24-B99], [D24-B151], [D24-B152]).
- **Neutral atoms.** Rydberg blockade exploits the strong, state-dependent interaction between atoms excited to high-lying Rydberg states: one excitation shifts neighboring atoms out of resonance, implementing conditional phase or controlled-Z operations. Optical tweezers provide reconfigurable arrays; challenges include Rydberg decay, atomic motion, and blockade leakage to doubly excited states (Level B; src: [D24-B47], [D24-B101]).
- **Photonic systems.** Linear-optical quantum computing does not provide deterministic two-qubit gates from beam splitters alone; the KLM scheme uses ancilla photons, measurement, and feed-forward to implement effective nonlinear gates probabilistically, while fusion-based architectures consume entangled resource states and Bell measurements to build larger computations (Level B as schemes; Level C/D for resource overhead at scale; src: [D24-B48], [D24-B105], [D24-B128]).
- **Spin and donor qubits.** Exchange coupling between neighboring electron spins or hyperfine-coupled donor nuclei provides short-range entangling gates; readout often converts spin information to charge or optical fluorescence. The mechanisms are well established, but fabrication variability and charge noise remain major error sources (Level B; src: [D24-B130], [D24-B129]).

The common lesson is that a "gate" is a protocol-level unitary produced by a specific time-dependent Hamiltonian and control waveform. Its physical content is a compromise among coupling strength, coherence time, leakage, crosstalk, and calibration stability — not merely a matrix in SU(4).

### 7.4.2 Leakage, spectator errors, crosstalk, and calibration drift

Gate errors are rarely confined to the ideal two-level subspace. **Leakage** moves population out of the computational subspace — for example, from the transmon |1⟩ state to |2⟩ during a fast pulse, or from a neutral-atom qubit state into a Rydberg manifold or untrapped motional state. Leakage is especially dangerous because it is not corrected by standard Pauli-error models; a leaked state may be invisible to syndrome measurements that only check the computational subspace (Level B; src: [D24-B98], [D24-B101]).

**Spectator errors** occur when a gate intended for one qubit or pair perturbs nearby idle qubits through residual coupling, shared control lines, or always-on ZZ interactions. **Crosstalk** is the related phenomenon in which a control pulse addressed to qubit i partially drives qubit j; in superconducting lattices it can arise from microwave packaging and shared resonators, while in ion chains it arises from mode coupling and imperfect addressing (Level B; src: [D24-B98], [D24-B99]). **Calibration drift** is the slow change of gate parameters — transition frequencies, pulse amplitudes, coupling strengths — caused by temperature fluctuations, charge redistribution, mechanical drift, or aging electronics. Because drift is low-frequency, it is often indistinguishable from a slowly changing Hamiltonian unless tracked by calibration and benchmarking cycles (Level B; src: [D24-B98], [D24-B130]).

These phenomena explain why randomized benchmarking, gate-set tomography, and cross-entropy benchmarking are essential experimental tools: average gate fidelity alone does not reveal leakage, correlated errors, or drift. The physical gate is therefore best understood as a noisy quantum channel with a preferred error model — coherent, stochastic, leakage, or correlated — rather than as a scalar infidelity. Part 8 develops the characterization protocols; Part 10 uses these error models to estimate logical overhead.

## 7.5 Error correction phenomena

### 7.5.1 Syndrome extraction, error chains, and logical rates versus distance

Quantum error correction replaces unprotected quantum information with an encoded subspace and uses redundant measurements — **syndromes** — to detect errors without learning the encoded data. In a stabilizer code, each stabilizer generator is measured by coupling data qubits to an ancilla; the pattern of ancilla outcomes identifies which Pauli error class occurred, up to the degeneracy of the code (Level A as stabilizer theory; src: [D24-B36], [D24-B37], [D24-B38], [D24-B80]). The physical mechanism is entanglement between data and ancilla followed by ancilla measurement: the data qubits are not measured directly, so the encoded quantum information survives while the error information is extracted classically.

Errors accumulate between syndrome rounds as **error chains**. A single-qubit error is the elementary chain; over time, independent physical errors can connect into longer chains whose endpoints define a logical operator. In topological codes such as the surface code, the decoder interprets the syndrome as a graph-matching problem: pairs of detection events are joined by minimum-weight paths, and the inferred correction is applied [D24-B40], [D24-B41], [D24-B96]. The logical error rate therefore depends not only on the physical error probability p but on the **code distance d**, the number of rounds, the decoder, and the noise correlations. Below threshold, increasing distance suppresses logical failure approximately exponentially with d for the phenomenological model ε_L ~ ε₀(p/p_th)^{⌊(d+1)/2⌋}; above threshold, increasing distance makes things worse because error chains percolate (Level A for threshold theory; Level B for realized suppression; src: [D24-B39], [D24-B133], [D24-B97], [D24-B158]).

The 2023 Google surface-code experiment demonstrated that increasing code distance could suppress logical error relative to the best physical qubit under the stated protocol [D24-B59]. The 2024–25 Willow result pushed this further, reporting below-threshold scaling and error suppression as distance increased [D24-B158]. On other platforms, Quantinuum demonstrated fault-tolerant control of an error-corrected qubit [D24-B125], neutral-atom arrays demonstrated logical processors built from reconfigurable atom arrays [D24-B124], and quantum-LDPC work demonstrated that alternative code families can reduce overhead at small distances [D24-B60]. These are milestones in the *phenomenon* — physical error correction now operates in hardware — but the engineering end state, a practical fault-tolerant computer, remains a resource-and-noise problem rather than a solved theorem.

### 7.5.2 Magic-state distillation and gate architecture overhead

Not all quantum gates are equally cheap to protect. Clifford gates can often be implemented transversally or by lattice surgery, but non-Clifford gates such as T are usually supplied by **magic-state distillation**: many noisy approximate |T⟩ states are consumed by Clifford circuits and Pauli measurements to produce fewer high-fidelity magic states, which are then injected into the computation by teleportation (Level A as protocol family; Level B for overhead estimates; src: [D24-B80], [D24-B96], [D24-B97]). The physical phenomenon is purification through postselection: the Clifford operations and measurements act as a nonlinear filter that amplifies the desired nonstabilizer component while discarding noisy branches. Because the factories must run continuously to supply T gates, they often dominate the space-time cost of a surface-code architecture.

Two architectural patterns organize the overhead. **Transversal gates** apply the same physical operation across a code block; they are naturally fault-tolerant for Clifford operations but are limited by the Eastin–Knill theorem — no quantum error-correcting code admits a universal transversal gate set (Level A; src: [D24-B80]). **Lattice surgery** merges and splits surface-code patches to implement logical CNOTs and measurements using only local operations on a two-dimensional layout; it trades some spacetime overhead for hardware compatibility (Level B as architecture; src: [D24-B96], [D24-B97]). The practical phenomenon is therefore a hybrid: Clifford logic by surgery or transversal blocks, non-Clifford logic by magic-state factories, and classical decoding fast enough to keep pace with the physical error rate — the real-time decoding demonstrated in trapped-ion QEC being an early milestone [D24-B61].

## 7.6 Communication phenomena

### 7.6.1 Photon loss, dark counts, QBER, and decoy-state security

Long-distance quantum communication is governed by photon loss. In fiber, transmission falls approximately exponentially with distance because of absorption and scattering; in free space or satellite links, loss depends on atmospheric turbulence, pointing, and weather. Every lost photon removes potential key material and, more subtly, can bias the surviving detection statistics because dark counts become relatively more important at low channel transmission (Level A for loss models; Level B for deployed channel parameters; src: [D24-B67], [D24-B68], [D24-B95]).

The observed figure of merit is the **quantum bit error rate (QBER)** — the fraction of sifted bits that disagree. Its physical sources include optical misalignment, polarization or phase drift, detector dark counts, timing jitter, afterpulsing, Raman or fluorescence noise in fiber, and eavesdropping-induced disturbance. QBER enters key-rate formulas such as the asymptotic BB84 bound r ≥ 1 − 2h(Q), where h is the binary entropy: as Q rises, error correction and privacy amplification consume more of the raw key, and above a threshold no secret key is possible (Level A for the bound; Level B for finite-key implementations; src: [D24-B66], [D24-B67]).

Dark counts are detector clicks not caused by signal photons. Their probability per detection window sets an additive noise floor; when channel transmission is low, dark counts can dominate the click statistics and randomize the bit value, raising QBER. SNSPDs minimize dark counts but do not eliminate them, and every detector has a trade-off among efficiency, dark count rate, dead time, and timing jitter [D24-B67], [D24-B52]. Afterpulsing and detector efficiency mismatch can also open side channels if not included in the security proof (Level B; src: [D24-B67]).

**Decoy-state methods** address a different attack surface: photon-number-splitting. Weak coherent pulses are not single photons; some pulses contain multiple photons, which an eavesdropper can split. By randomly varying the mean photon number among signal and decoy intensities, Alice and Bob can bound the single-photon contribution and detect channel changes without needing a true single-photon source. This made practical QKD with attenuated laser pulses possible and is now standard in fiber QKD (Level B as deployed technique; security proofs Level A asymptotically; src: [D24-B67], [D24-B95]). Measurement-device-independent and twin-field protocols further move trust away from detectors and relay nodes [D24-B53], [D24-B51]; their physical mechanisms are still photon loss and interference, but the security assumptions are reorganized.

### 7.6.2 Entanglement swapping, quantum memories, and repeater-node fidelity

**Entanglement swapping** is the mechanism that extends entanglement beyond the distance over which two photons could interact directly. Two independent entangled pairs share a middle node; a Bell-state measurement on the two middle photons projects the outer photons into an entangled state, even though those photons never interacted. The first photonic demonstration by Pan et al. in 1998 established the phenomenon experimentally [D24-B12]. Operationally, swapping is entanglement distribution by measurement: the Bell measurement consumes the middle entanglement and transfers correlations to the endpoints, with a classical outcome needed to apply the correct local unitary.

For communication over intercity or longer distances, swapping must be combined with **quantum memories** that hold entanglement while neighboring links are established. Candidate memories include atomic ensembles using collective spin-wave excitations, rare-earth-ion crystals with long optical or spin coherence, trapped ions, and defect centers; each stores a photonic excitation as a matter excitation that can be retrieved on demand (Level B as platforms; Level C/D for network-scale performance; src: [D24-B23], [D24-B69], [D24-B70], [D24-B104]). The physical requirements are stringent: memory efficiency and fidelity must be high, storage time must exceed the link establishment time, and the retrieved photons must remain indistinguishable enough for interference.

A repeater node therefore has a fidelity budget: entanglement generation fidelity, memory write/read fidelity, Bell-measurement fidelity, and swapping-gate fidelity multiply across segments. If each elementary link has fidelity F_link and there are N segments, the end-to-end fidelity without purification can fall below the threshold needed for QKD or teleportation; entanglement purification or QEC-based repeaters are needed to restore fidelity at the cost of additional resources (Level A for the scaling logic; Level B/C for demonstrated node performance; src: [D24-B22], [D24-B23], [D24-B69], [D24-B70]). The quantum internet architecture of Kimble and the layered vision of Wehner, Elkouss, and Hanson place these mechanisms into physical-link, entanglement-distribution, memory, and application layers [D24-B103], [D24-B104]; as of the cutoff, deployed systems are largely point-to-point QKD networks and research testbeds rather than a fault-tolerant repeater chain (Level B for status).

## 7.7 Metrology phenomena

### 7.7.1 Shot noise, the standard quantum limit, and the Heisenberg limit

Quantum metrology studies how precisely a parameter θ encoded in a state ρ(θ) can be estimated. For ν independent repetitions and a measurement optimized for the state, the quantum Cramér–Rao bound gives Var(θ̂) ≥ 1/(νℱ_Q), where ℱ_Q is the quantum Fisher information (Level A; src: [D24-B73], [D24-B74], [D24-B75]). The physically measurable phenomena are the noise floors this bound implies:

- **Shot noise / standard quantum limit (SQL).** N independent probes each contribute independent information, giving precision scaling as 1/√N. In optical interferometry this is the photon-shot-noise limit; in atomic clocks it corresponds to projection noise of uncorrelated atoms. The SQL is not a fundamental quantum limit — it is the limit of *uncorrelated* probes — but it is the baseline against which quantum enhancement is measured (Level A; src: [D24-B73], [D24-B74]).
- **Heisenberg limit (HL).** Entangled probes can in principle achieve variance scaling as 1/N² for suitable generators and noiseless dynamics, corresponding to phase uncertainty Δφ ~ 1/N. This is a scaling law for ideal probes, not a universal guarantee: decoherence, loss, and generator constraints can reduce the attainable scaling toward the SQL or worse (Level A for the bound; Level B/C for achieved scalings; src: [D24-B73], [D24-B74], [D24-B75]).
- **Decoherence-limited metrology.** Real sensors lose photons, atoms decohere, and control imperfections add noise. Under Markovian noise the best attainable scaling often returns toward the SQL unless error correction or dynamical decoupling extends the effective coherence time; this is one of the most important negative results of modern metrology (Level B for theoretical consensus; Level C for specific proposed exceptions; src: [D24-B74], [D24-B75]).

### 7.7.2 Squeezing generation and NOON-state decay

**Squeezing** reduces quantum noise in one quadrature at the expense of increased noise in the conjugate quadrature. In optics, degenerate parametric down-conversion in a χ⁽²⁾ nonlinear crystal produces squeezed vacuum: the pump photon splits into signal and idler modes whose quadrature fluctuations are correlated, and homodyne detection measures a quadrature below the shot-noise level. LIGO's 2013 injection of squeezed vacuum improved the interferometer's broadband sensitivity — a real deployment of a quantum resource in a precision instrument [D24-B78]. The mechanism is not "less noise overall" but a redistribution of uncertainty mandated by the Heisenberg uncertainty principle: the measured quadrature is squeezed while the conjugate quadrature is anti-squeezed.

**Spin squeezing** is the atomic analogue. An ensemble of N two-level atoms has collective spin J; uncorrelated atoms have projection noise ΔJ ~ √N. Interactions, measurements, or one-axis twisting can correlate the atoms so that one spin component has variance below the SQL while preserving a large mean spin. Wineland et al.'s 1992 ion-trap demonstration and subsequent atomic-clock and matter-wave experiments established spin squeezing as a practical metrological resource [D24-B76], [D24-B79]. The relevant observable is often the Wineland parameter or a generalized squeezing parameter comparing phase sensitivity to the SQL; the quantum Fisher information formalism unifies optical and atomic squeezing (Level A for theory; Level B for implemented squeezing levels).

**NOON states**, (|N,0⟩ + |0,N⟩)/√2, distribute N excitations between two modes and can in principle acquire phase Nφ, giving Heisenberg-limited phase sensitivity. Leibfried et al.'s 2004 experiment demonstrated multiparticle entanglement approaching the HL for small N [D24-B77]. The physical vulnerability is equally important: a NOON state is a superposition of all-excitations-in-one-mode and all-in-the-other, so losing even one photon destroys the interference pattern; dephasing or loss therefore scales catastrophically with N. This is why NOON states are conceptually clean metrological probes but practically fragile, and why error-corrected or decoherence-free metrology is an active research direction (Level A for the state and bound; Level D for large-N practical claims).

## 7.8 Simulation phenomena

### 7.8.1 Digital simulation of spin models and analog quantum simulators

Quantum simulation is the phenomenon in which a controllable quantum system is made to evolve under a Hamiltonian that mimics a target system too complex to simulate classically. **Digital simulation** decomposes the target evolution e^{−iHt} into a sequence of native gates using Trotter–Suzuki product formulas; the phenomenon is that local interactions in H map to local gates, so the physical cost grows with Hamiltonian locality, evolution time, and desired precision. Digital simulation inherits the full gate-error and coherence constraints of §7.4–7.5 (Level A as scaling framework; Level B as implemented demonstrations; src: [D24-B80], [D24-B42]).

**Analog simulation** engineers the Hamiltonian directly rather than decomposing it into gates. Cold atoms in optical lattices realize Hubbard and spin models through tunneling and interactions; trapped ions simulate spin chains through phonon-mediated couplings; superconducting circuits can emulate bosonic or spin Hamiltonians with tunable couplers; photonic systems simulate Gaussian and linear-optical dynamics naturally. The physical mechanism is Hamiltonian engineering: the simulator's native degrees of freedom play the role of the target particles, and its controls tune couplings, detunings, and disorder. Analog simulators can access regimes inaccessible to exact classical methods, but their advantage is problem-specific and must be validated against known limits and experiments (Level B for platform capabilities; Level C/D for broad quantum-advantage claims; src: [D24-B44], [D24-B47], [D24-B101], [D24-B98]).

### 7.8.2 Quantum supremacy and advantage experiments as physical phenomena

The most publicized simulation phenomenon is **random circuit sampling (RCS)**: a programmable quantum processor applies a deep random circuit to an initial product state and samples bitstrings from the output distribution. Because the ideal output distribution is believed to be hard to sample classically for sufficiently large circuits, a quantum device that samples it faster than the best known classical method demonstrates a complexity-theoretic separation in the average-case/distributional setting — at least until a faster classical algorithm is found. Google’s Sycamore experiment in 2019 was the first widely publicized claim of this kind on a superconducting processor [D24-B54]. Photonic implementations followed with Jiuzhang [D24-B55] and Borealis [D24-B56], and superconducting Zuchongzhi experiments extended the platform-specific evidence base [D24-B157], [D24-B159]. Quantinuum’s trapped-ion system and neutral-atom processors have also entered the quantum-advantage landscape, though their flagship claims often concern different tasks such as logical qubits or entanglement generation [D24-B126], [D24-B124].

The correct physical interpretation is narrower than the slogan. RCS experiments demonstrate that a noisy quantum device can produce samples from a distribution that the best *known* classical algorithms cannot efficiently reproduce for the chosen circuit size and noise level; they do not prove that no classical algorithm exists, they do not solve a practically useful problem, and they do not by themselves establish fault-tolerant quantum computation. Classical tensor-network and GPU-based counter-simulations have already challenged specific supremacy claims, most notably the 2021 classical simulation of the Sycamore experiment by Liu et al. [D24-B58]; this is not a refutation of quantum mechanics but a demonstration that "advantage" is a moving boundary defined by the best classical algorithm. IBM’s utility experiments occupy a different niche: they claim that a quantum processor can perform a specific many-body simulation or computation with accuracy competitive with or beyond tractable classical methods for that task, without claiming an asymptotic complexity separation [D24-B57]. The terminology distinction — supremacy, advantage, and utility — is therefore a physical one: different experiments probe different claims about classical simulability, noise, and usefulness, and each must be evaluated against its own classical benchmark (Level B for experimental demonstrations; Level D for broad implications; src: [D24-B54]–[D24-B59], [D24-B126], [D24-B157], [D24-B159]).

**Figure 7.2 — Quantum simulation mechanisms (schematic).** The figure contrasts two routes from a target Hamiltonian H_target to a physical implementation. In the digital route, H_target is Trotter-decomposed into native gates; errors accumulate through gate infidelity, decoherence, and Trotter error, and readout is digital. In the analog route, the simulator’s own Hamiltonian is engineered to coincide with H_target; errors are dominated by calibration, unwanted couplings, finite temperature, and state-preparation/readout imperfections rather than by gate decomposition. The bottom panel schematically compares three experimental regimes: exact diagonalization for small systems, tensor-network/classical simulation for structured states, and quantum simulation for regimes where the entanglement or dynamics is believed to defeat known classical methods — with RCS experiments occupying the random-circuit corner rather than the practical-application corner.

### 7.8.3 Validation, noise, and readout in simulation experiments

A simulation experiment is only as meaningful as its validation chain. The first step is **Hamiltonian certification**: before trusting the simulator, one must show that its native couplings, detunings, and dissipation approximate the target model within stated tolerances. In digital simulators this reduces to gate characterization, coherence budgeting, and Trotter-error analysis; in analog simulators it requires independent measurements of tunneling rates, interaction strengths, trapping frequencies, Rydberg blockade radii, or effective spin couplings. Because analog devices often have fewer knobs than digital gate sets, their calibration is simultaneously simpler and less flexible — a miscalibrated tunneling amplitude can look like a different phase of matter rather than a gate error (Level B; src: [D24-B44], [D24-B47], [D24-B101], [D24-B98]).

The second step is **noise-aware comparison**. A quantum simulator is itself an open quantum system, so the honest comparison is not between the ideal target Hamiltonian and the device, but between the target dynamics and a noisy effective model that includes decoherence, spontaneous emission, atom loss, photon loss, or quasiparticle poisoning. In optical-lattice simulators, atom loss changes the filling and can mimic or mask interaction effects; in Rydberg arrays, decay from Rydberg states limits the coherent evolution window; in superconducting analog circuits, quasiparticle and dielectric loss set the usable evolution time; in trapped-ion simulators, motional heating and laser phase noise distort the spin-dependent forces [D24-B44], [D24-B47], [D24-B98], [D24-B99], [D24-B101]. The correct response is not to demand zero noise — no experiment has it — but to quantify which observables are robust and which are sensitive to the dominant error channels.

The third step is **readout and state tomography**. Digital simulators typically measure computational-basis populations or local observables after a final rotation; analog simulators may use in-situ fluorescence imaging, time-of-flight expansion, homodyne detection, or collective spin readout. Each readout has its own POVM and back-action model of the kind introduced in §7.2: fluorescence imaging can be nearly projective but destructive, homodyne detection is continuous and quadrature-specific, and collective spin measurements can achieve sub-projection-noise sensitivity only when the readout itself is quantum-limited [D24-B80], [D24-B95], [D24-B101], [D24-B105]. Finite detection efficiency and state-preparation-and-measurement (SPAM) errors must be propagated into the inferred Hamiltonian parameters; otherwise an apparent phase transition or dynamical exponent may be an artifact of detector response.

Finally, simulation experiments require **cross-validation against tractable limits**. Small system sizes, short times, integrable points, noninteracting limits, and exactly solvable models provide calibration targets where classical computation remains reliable. Once the device reproduces those limits, the scientifically interesting regime is the extrapolation to larger size, longer time, stronger interactions, or higher connectivity — precisely the regime where classical verification becomes expensive. This is why quantum simulation is often described as a *controlled extrapolation* rather than a proof: the device is trusted because it passes a hierarchy of benchmarks, not because its output is independently known (Level B as methodology; src: [D24-B42], [D24-B54], [D24-B57], [D24-B58]).

The same validation logic applies to sampling experiments. In RCS, the output is a probability distribution rather than an expectation value, so validation must compare many samples against approximate classical models, tensor-network simulations, or noise-aware predictions. The Sycamore and Zuchongzhi experiments [D24-B54], [D24-B157], [D24-B159] used cross-entropy benchmarking and fidelity estimators to argue that the devices sampled the intended noisy distributions; subsequent classical counter-simulations showed how sensitive those conclusions are to circuit geometry, tensor-network contraction order, and hardware noise [D24-B58]. The phenomenon is therefore not merely "the quantum computer sampled faster" but "a physical device produced a distribution whose classical reproduction is expensive under the best known algorithms" — a claim that must be re-evaluated each time classical simulation improves.

## 7.9 Chapter synthesis: from phenomenon to engineering

Part 7 shows that quantum information is not a collection of abstract postulates but a hierarchy of physical mechanisms. Entanglement appears as nonclassical correlations constrained by monogamy and destroyed or preserved by specific noise geometries. Measurement appears as amplifier physics, dispersive coupling, and detector POVMs. Decoherence appears as relaxation, dephasing, structured noise spectra, and bath engineering. Gates appear as shaped Hamiltonians with leakage, spectator errors, crosstalk, and drift. Error correction appears as syndrome extraction, error-chain decoding, magic-state distillation, and lattice surgery. Communication appears as photon loss, dark counts, QBER, decoy states, swapping, and memories. Metrology appears as shot noise, squeezing, and fragile NOON states. Simulation appears as Hamiltonian engineering and sampling complexity. Each phenomenon has parameters, assumptions, and evidence levels; none should be reduced to a slogan. Part 8 now turns from mechanisms to experimental practice: how these phenomena are prepared, controlled, measured, benchmarked, and validated.

---

```
SESSION CONTINUITY RECORD — PHYS-D24 Installment 07
═══════════════════════════════════════════════════
INSTALLMENT:        PHYS-D24-Inst-07.md (COMPLETE)
DATE:               2026-11-24
PARTS COVERED:      Part 7 complete (§§7.1–7.8): entanglement phenomena
                    (Bell/CHSH/GHZ/contextuality pointers; ESD/revivals/
                    DFS); measurement phenomena (projective/weak/QND;
                    SNSPD/TES/SET/parametric amplifiers/homodyne);
                    noise & decoherence phenomena (T1/T2/T2*/1/f/
                    quasiparticle/charge/flux noise; DD/CPMG/XY/
                    noise spectroscopy/bath engineering); gate
                    implementation phenomena (single-qubit rotations;
                    iSWAP/CZ/MS/Rydberg/fusion/spin-exchange gates;
                    leakage/spectator/crosstalk/calibration drift);
                    QEC phenomena (syndrome extraction/error chains/
                    distance scaling/magic-state distillation/
                    transversal vs lattice surgery); communication
                    phenomena (photon loss/dark counts/QBER/decoy
                    security/entanglement swapping/memories/repeater
                    fidelity); metrology phenomena (shot noise/SQL/HL;
                    squeezing generation/NOON-state decay); simulation
                    phenomena (digital spin-model simulation; analog
                    simulators; supremacy/advantage/utility as
                    phenomena)
ACTUAL WORDS:       8,547 (this installment; true wc -w recorded in
                    metadata; cumulative 53,429 — see 00_metadata.json)
VERSION:            1.0
NEXT INSTALLMENT:   PHYS-D24-Inst-08.md — Part 8 Experimental Foundations
                    & Measurement, §§8.1–8.6 (~6,500 words per TOC
                    allocation): landmark experiments chronicle (Bell
                    tests, teleportation, QKD milestones); qubit
                    initialization/control/readout (state preparation,
                    randomized benchmarking, gate-set tomography,
                    cross-entropy benchmarking, single-shot and QND
                    readout); error-correction experiments (surface/
                    color/Bacon–Shor logical qubits, Google 2023/Willow
                    2024–25, logical tomography, magic-state injection);
                    quantum advantage experiments (RCS Sycamore/
                    Zuchongzhi/Jiuzhang/Borealis/Quantinuum; classical
                    counter-simulations; utility vs advantage);
                    metrology experiments (atomic clocks, LIGO
                    squeezing, atom interferometry, NV magnetometry);
                    benchmarking infrastructure (quantum volume, CLOPS,
                    mirror circuits, application benchmarks, hardware
                    datasheets as of 2026)
CARRIED FLAGS:      0.40-bit accessible-info Level B/approximate
                    (unchanged); B157/B159 now cited in §7.8.2 for
                    Zuchongzhi sampling experiments — interpretation
                    remains contested; quantum PCP conjecture flagged
                    Level E; BQP vs PH and private-capacity
                    superadditivity flagged Level D; bosonic-code
                    overhead and digital-analog hybrids flagged Level
                    C/D (no canonical bibliography keys yet); finite-key
                    QKD requires one-shot theory (Part 10); platform
                    noise parameters in Worked Example 7.1 are
                    illustrative, not device claims
BIBLIOGRAPHY USED:  [D24-B2],[D24-B3],[D24-B5],[D24-B6],[D24-B7],
                    [D24-B12],[D24-B22],[D24-B23],[D24-B42],[D24-B44],
                    [D24-B45],[D24-B46],[D24-B47],[D24-B48],[D24-B51],
                    [D24-B52],[D24-B53],[D24-B54],[D24-B55],[D24-B56],
                    [D24-B57],[D24-B58],[D24-B59],[D24-B60],[D24-B61],
                    [D24-B66],[D24-B67],[D24-B68],[D24-B69],[D24-B70],
                    [D24-B73],[D24-B74],[D24-B75],[D24-B76],[D24-B77],
                    [D24-B78],[D24-B79],[D24-B80],[D24-B81],[D24-B87],
                    [D24-B90],[D24-B95],[D24-B96],[D24-B97],[D24-B98],
                    [D24-B99],[D24-B101],[D24-B102],[D24-B103],
                    [D24-B104],[D24-B105],[D24-B124],[D24-B125],
                    [D24-B126],[D24-B128],[D24-B129],[D24-B130],
                    [D24-B133],[D24-B144],[D24-B145],[D24-B146],
                    [D24-B151],[D24-B152],[D24-B154],[D24-B155],
                    [D24-B156],[D24-B157],[D24-B158],[D24-B159];
                    all keys verified in plan/BIBLIOGRAPHY.md
EQUATIONS DOCUMENTED: CHSH parameter S and local bound S≤2 vs
                    Tsirelson bound 2√2; decoherence-free/amplitude-
                    damping coherence factor e^{−t/T₂}; amplitude damping
                    population decay e^{−t/T₁}; worked example rates
                    1/T₂ = 1/(2T₁)+1/T_φ; QBER/key-rate functional
                    dependence r ≥ 1−2h(Q) (recalled, not rederived);
                    quantum Cramér–Rao Var(θ̂) ≥ 1/(νℱ_Q); SQL 1/√N vs
                    HL 1/N scaling; Trotter decomposition framework
WORKED EXAMPLES THIS INSTALLMENT: Worked Example 7.1 — illustrative
                    amplitude-damping + pure-dephasing channel with
                    T₁=120 µs, T₂=180 µs (§7.3.2): derived
                    T_φ=720 µs; at t=90 µs, p_e≈0.236,
                    ρ₀₁≈0.303, Bloch length ≈0.804, purity ≈0.823;
                    unit checks (times in µs, rates µs⁻¹, exponents
                    dimensionless, density-matrix/Bloch components
                    dimensionless); values flagged illustrative, not a
                    device claim
FIGURES THIS INSTALLMENT: Figure 7.1 — entanglement trajectories under
                    local noise (ESD vs revival vs DFS); Figure 7.2 —
                    digital vs analog simulation mechanisms and classical/
                    quantum simulation regimes; both schematic text
                    descriptions, no rendered images
IMPORTANT CONCEPTS ESTABLISHED: (Part 7 phenomenon vocabulary:)
                    nonclassical correlation vs classical correlation;
                    CHSH/Tsirelson bounds; GHZ deterministic
                    contradiction; contextuality pointer; entanglement
                    sudden death/revival; decoherence-free subspace;
                    projective/weak/QND measurement; dispersive readout;
                    POVM as detector model; SNSPD/TES/SET/JPA/homodyne
                    mechanisms; T₁/T₂/T₂*/1/f/quasiparticle/charge/
                    flux noise; spin echo/CPMG/XY DD; filter functions;
                    noise spectroscopy; bath engineering; leakage/
                    spectator/crosstalk/calibration drift; syndrome
                    extraction/error chains/decoders; distance scaling;
                    magic-state factories; transversal vs lattice
                    surgery; photon loss/dark counts/QBER/decoy states;
                    entanglement swapping/memory/repeater fidelity;
                    shot noise/SQL/HL/decoherence-limited metrology;
                    optical and spin squeezing; NOON-state fragility;
                    digital vs analog simulation; RCS/advantage/utility
                    distinctions
UNRESOLVED RESEARCH QUESTIONS: practical fault-tolerant overhead and
                    decoder speed; Majorana/topological-qubit status
                    (Level D); quantum advantage beyond sampling tasks;
                    repeater-chain engineering maturity; Heisenberg-limit
                    attainment under decoherence; QEC-based metrology
                    advantage; classical simulability boundary for NISQ
                    experiments
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D24-Inst-08.md — Part 8
                    complete (Ch. 8.1–8.6: landmark experiments
                    chronicle; qubit initialization/control/readout;
                    error-correction experiments; quantum advantage
                    experiments; metrology experiments; benchmarking
                    infrastructure). Target ~6,500 words per TOC
                    allocation. Continue Level A–E tagging and verified
                    [D24-Bnn] citations only.
═══════════════════════════════════════════════════
```
