---
title: "PHYS-D13 ELECTRONICS AND CIRCUIT PHYSICS — TABLE OF CONTENTS & WORD ALLOCATION"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D13-electronics/plan/TOC_AND_ALLOCATION.md
document_type: treatise
last_reviewed: 2026-11-30
target: "75,000 words | **Installments planned:** 9 | **Research cutoff:** 2026-11-24"
---
# PHYS-D13 ELECTRONICS AND CIRCUIT PHYSICS — TABLE OF CONTENTS & WORD ALLOCATION

**Target:** 75,000 words | **Installments planned:** 9 | **Research cutoff:** 2026-11-24

## Installment plan

| Inst | File | Contents | Parts covered | Est. words |
|------|------|----------|---------------|------------|
| 01 | PHYS-D13-Inst-01.md | Front matter, metadata, Part 1 (Intro/Scope), Part 2 Part A (pre-1800 → 1900) | 1, 2a | ~8,000 |
| 02 | PHYS-D13-Inst-02.md | Part 2 Part B (1900 → present: tubes, transistor, IC, MOSFET, modern) | 2b | ~9,000 |
| 03 | PHYS-D13-Inst-03.md | Part 3 Concepts + Part 4 Math Foundations | 3, 4 | ~10,500 |
| 04 | PHYS-D13-Inst-04.md | Part 5 Laws/Equations + Part 6 Theoretical Frameworks | 5, 6 | ~12,500 |
| 05 | PHYS-D13-Inst-05.md | Part 7 Part A: lumped circuits, AC/DC, transients, transmission lines, waveguides | 7a | ~8,000 |
| 06 | PHYS-D13-Inst-06.md | Part 7 Part B: noise + semiconductor device physics (pn, BJT, MOSFET, heterojunction) | 7b | ~8,000 |
| 07 | PHYS-D13-Inst-07.md | Part 7 Part C: analog, digital, power electronics, signals, radio, displays | 7c | ~8,000 |
| 08 | PHYS-D13-Inst-08.md | Part 8 Experiments + Part 9 Applications + Part 10 Advanced Topics | 8, 9, 10 | ~12,000 |
| 09 | PHYS-D13-Inst-09.md | Parts 11–15 (comparative, open problems, reference archive, synthesis, bibliography) | 11–15 | ~9,000 |

**Actual words written (wc -w):** Inst-01: 4,050 · Inst-02: 7,626 · Inst-03: 8,286 · Inst-04: 8,040 · Inst-05: 7,339 · Inst-06: 7,798 · Inst-07: 6,770 · Inst-08: 7,446 · cumulative: 57,355 / 75,000. Remaining planned: Inst-09 ~9,000 (Parts 11–15).

## Chapter architecture (15-part template instantiated)

**Part 1 — Introduction, Scope & Definition** (~3,000 w)
- 1.1 Formal definition; etymology ("electronics" = study of electron control in engineered systems; "circuit physics" = physics of lumped/distributed electrical networks)
- 1.2 Objects of study: charge, current, voltage, fields-in-devices, ports, signals, noise
- 1.3 Central questions: when can fields be replaced by voltages/currents? What limits device speed, density, efficiency, sensitivity?
- 1.4 Boundaries: lumped vs distributed; classical vs quantum device physics; device vs circuit vs system levels
- 1.5 Neighboring fields map (D11/D12/D14/D15/D20/D26/D27/D28/D30/D36/D41/D42/D43/D49)
- 1.6 Branches overview; contemporary relevance (compute, energy, communications)

**Part 2 — Historical Development** (~7,000 w)
- 2.1 Ancient and pre-modern electrical phenomena (amber, lodestone, Gilbert 1600 *De Magnete*)
- 2.2 18th century: Franklin, Coulomb, Galvani–Volta controversy; Volta's pile 1800
- 2.3 Early 19th century: Ohm 1827, Kirchhoff 1845/1847; telegraphy drives circuit theory
- 2.4 Mid-19th century: Kelvin's mirror galvanometer, cable theory, Maxwell's unification; Hertz 1887–88
- 2.5 Vacuum tube era: Edison effect 1883, Fleming diode 1904, de Forest triode 1907, Armstrong superheterodyne/FM 1912–33
- 2.6 Semiconductor prehistory: Faraday 1833, Braun 1874 crystal rectifier, Pickard 1906 silicon
- 2.7 Point-contact transistor 1947 (Bardeen, Brattain, Shockley); junction transistor theory 1949; Shockley–Pearson–Hayes 1951
- 2.8 IC: Kilby 1958, Noyce 1959; planar process; Moore's law 1965; Dennard scaling 1974; CMOS 1963–64
- 2.9 MOSFET physics era: Kahng–Atalla 1960, MOS electrostatics (Sah 1964), short-channel effects 1980s
- 2.10 Noise theory: Johnson 1928, Nyquist 1928, Schottky 1/f 1926, shot noise
- 2.11 Signal theory: Nyquist sampling 1928, Shannon 1948; DSP/communication theory co-evolution
- 2.12 21st century: scaling limits, FinFET 2011, GAA nanosheets, 2D materials, quantum devices; power electronics growth
- 2.13 Historical controversies and myths: Volta–Galvani; "Edison effect" credit; Shockley–Bardeen–Brattain credit disputes; Moore's law misreading; Fleming vs de Forest priority

**Part 3 — Fundamental Concepts & Terminology** (~4,500 w)
- 3.1 Charge, current, voltage, power; conventional current; drift velocity
- 3.2 Electromotive force vs potential difference; sources and sinks
- 3.3 Resistance, conductance, impedance, reactance, susceptance
- 3.4 Capacitance, inductance, mutual inductance; energy storage in fields
- 3.5 Phasors, complex amplitude, phase; rms vs peak
- 3.6 Port, two-terminal element, one-port/two-port networks; terminal relations
- 3.7 Ground, reference node, floating circuits; common-mode vs differential
- 3.8 Band structure, Fermi level, doping, carriers (electrons/holes), effective mass
- 3.9 Built-in potential, depletion region, quasi-Fermi levels
- 3.10 Threshold voltage, transconductance, gain, input/output impedance
- 3.11 Noise figure, SNR, dynamic range, bandwidth, slew rate
- 3.12 Sampling, quantization, aliasing; Nyquist rate
- 3.13 Terminology distinctions: voltage vs EMF, current vs charge flux, impedance vs resistance, noise figure vs noise factor, gain vs transconductance, threshold vs flatband
- 3.14 Common misconceptions catalog

**Part 4 — Mathematical Foundations** (~6,000 w)
- 4.1 Complex analysis for phasors: Euler's formula, impedance as complex ratio, AC steady-state
- 4.2 ODEs for circuits: first-order RC/RL natural response, second-order RLC, characteristic equation, damping regimes
- 4.3 Laplace transforms: definition, properties, circuit analysis, poles/zeros, final value theorem, transfer functions
- 4.4 Fourier series and Fourier transform: spectral content, Parseval, windowing intro
- 4.5 Fourier/Laplace connection; s-plane; stability (poles in LHP); Nyquist stability criterion (statement level; proofs → D02/D03)
- 4.6 Probability and statistics for noise: Gaussian processes, PSD, autocorrelation, variance of noise voltage
- 4.7 Bessel functions and separation of variables for waveguide fields (statement level; derivation → D12)
- 4.8 Matrix methods: state-space representation, nodal/mesh matrix formulation
- 4.9 Transmission-line telegrapher's equation solution; Smith chart as Möbius map
- 4.10 Semiconductor statistics: Fermi–Dirac distribution, Boltzmann approximation validity, Poisson equation in 1D
- 4.11 Numerical methods intro: Newton–Raphson for nonlinear circuits, SPICE-class companion models (conceptual → D42)
- 4.12 Dimensional analysis in circuits (cross-ref D04): time constants, scaling laws

**Part 5 — Fundamental Laws, Principles & Equations** (~7,000 w)
- 5.1 Conservation of charge → continuity equation → KCL; lumped approximation criterion
- 5.2 Faraday's law → KVL; loop rule; path-independence in lumped circuits
- 5.3 Constitutive relations: Ohm's law (linear + nonlinear devices), capacitor v–i, inductor v–i, mutual inductance; *flagged as material/device models, not universal laws*
- 5.4 Maxwell boundary conditions as circuit interface (normal D, tangential H → surface charge/current on conductors)
- 5.5 Circuit theorems as derived results: superposition, Thévenin/Norton, reciprocity, maximum power transfer, substitution, compensation
- 5.6 Semiconductor equations: drift-diffusion J_n = qμ_n nℰ + qD_n∇n; Einstein relation D/μ = kT/q; Poisson ∇²ψ = −ρ/ε
- 5.7 Junction law: diode equation I = I_S(e^{qV/nkT}−1); ideality factor n; breakdown mechanisms
- 5.8 MOS electrostatics: threshold voltage V_T = V_FB + 2φ_F + √(2ε_s qN_A(2φ_F))/C_ox; gradual-channel I_D equations (long/short channel)
- 5.9 BJT transport: Ebers–Moll, current gains α_F, α_R, β; Gummel–Poon charge control
- 5.10 Noise equations: Johnson S_v = 4kTR; shot S_i = 2qI; 1/f S_v ∝ 1/f; noise figure F = SNR_in/SNR_out
- 5.11 Transmission-line equations: V(z), I(z); Z₀ = √(z/y); γ = √(zy); Γ = (Z_L−Z₀)/(Z_L+Z₀)
- 5.12 Sampling theorem statement and conditions; quantization SNR = 6.02N + 1.76 dB
- 5.13 Equation catalog table with symbols/units/validity domains

**Part 6 — Theoretical Frameworks & Models** (~5,500 w)
- 6.1 Lumped-parameter approximation: derivation of when ∇×E ≈ 0; validity criteria; breakdown at microwave frequencies
- 6.2 Distributed-parameter framework: transmission lines as 1D fields; transition to waveguides (2D/3D fields)
- 6.3 Network theory frameworks: impedance/admittance matrices, ABCD parameters, S-parameters for high-frequency two-ports
- 6.4 Feedback theory framework: return ratio, stability margins, loop gain (conceptual; control theory → D02/D49)
- 6.5 Semiconductor transport frameworks: drift-diffusion (hydrodynamic), thermionic emission, ballistic transport intro → D30
- 6.6 Device physics models hierarchy: ideal diode → real diode (series R, recombination, breakdown); square-law MOSFET → velocity saturation → short-channel → quantum (D30)
- 6.7 Circuit simulation frameworks: MNA, companion models, Newton–Raphson, SPICE-class solvers (conceptual)
- 6.8 Scaling frameworks: Dennard scaling (1974), its breakdown (power wall, leakage wall, interconnect wall), ITRS/IRDS roadmap physics
- 6.9 Unified framing: electronics as energy-information transducer — gain, efficiency, noise, bandwidth trade-offs

**Part 7 — Physical Phenomena & Mechanisms** (~15,000 w, three installments)

*7a — Lumped circuits & transmission (~5,000 w)*
- 7.1 Resistive circuits: current division, voltage division, mesh/nodal analysis
- 7.2 Energy storage: RC charging, RL current buildup, RLC oscillation, E↔B energy oscillation
- 7.3 AC steady state: impedance of R/L/C, series/parallel resonance, Q factor, bandwidth, power factor, complex power
- 7.4 Transient response: natural vs forced response, step response, Laplace poles, damping regimes, impulse response
- 7.5 Three-phase preview: balanced systems, wye/delta, power (detail → D43)
- 7.6 Transmission lines: telegrapher's equations, Z₀, propagation delay, reflection, standing waves, VSWR, Smith chart use, quarter-wave transformer, stub matching
- 7.7 Waveguides & resonators (introductory): TE/TM modes statement, cutoff frequency, cavity resonators, Q factor

*7b — Noise & semiconductor devices (~5,000 w)*
- 7.8 Thermal noise: Johnson–Nyquist, available noise power kTB, noise temperature
- 7.9 Shot noise: Poisson statistics, 2qI, suppression conditions
- 7.10 1/f noise: flicker, Hooge relation, microscopic candidates, empirical status
- 7.11 Noise in devices: equivalent input noise, noise figure cascades (Friis), noise bandwidth vs 3-dB bandwidth
- 7.12 Semiconductor foundations: n_i(T), doping, Fermi level, majority/minority carriers, recombination/generation, mobility vs scattering
- 7.13 pn junction: built-in potential, depletion approximation, I–V, breakdown (avalanche/Zener), junction & diffusion capacitance
- 7.14 BJT: npn/pnp, operating regions, Ebers–Moll, Early effect, f_T
- 7.15 MOSFET: surface MOS electrostatics, inversion, threshold, linear/saturation, body effect, short-channel effects
- 7.16 Heterojunction & quantum devices intro: HBT, HEMT 2DEG, quantum wells, tunnel devices, optoelectronic junctions (→ D15)

*7c — Analog, digital, power, signals, radio, displays (~5,000 w)*
- 7.17 Amplifiers: classes A/B/AB/C, efficiency limits, linearity, distortion, gain-bandwidth, slew rate, PSRR/CMRR
- 7.18 Feedback & oscillators: series/shunt feedback effects, stability (Bode/Nyquist statement), LC/Hartley/Colpitts/crystal/relaxation oscillators
- 7.19 Active filters & op-amps: integrator/differentiator, Sallen–Key/MFB, op-amp macro-model, virtual short, gain stages
- 7.20 CMOS digital physics: inverter switching, propagation delay, power components (dynamic CV²f, leakage, short-circuit), clock distribution, interconnect RC delay, repeaters, metastability, timing closure, scaling effects
- 7.21 Power electronics: rectifiers, choppers, buck/boost converters, switching losses, magnetics (core losses: hysteresis, eddy), EMI intro
- 7.22 Signal processing: sampling theorem, aliasing, DTFT, quantization SNR, FFT concept, FIR/IIR filters, matched filter
- 7.23 Radio physics: AM/DSB/SSB, FM/PM, mixing, superheterodyne, image rejection, SNR in demodulation, link budget
- 7.24 Displays & optoelectronics: LED (electroluminescence), OLED, LCD (birefringence), photodetector physics (PIN/APD), laser diode intro (→ D15)

**Part 8 — Experimental Foundations & Measurement** (~4,500 w)
- 8.1 Historical experiments: Volta's pile electrolysis, Ohm's wire measurements, Kelvin cable tests, Hertz spark gaps, Fleming/de Forest demonstrations, Bardeen–Brattain transistor demo, Kilby/Noyce IC photos
- 8.2 Circuit measurement: voltmeter/ammeter loading, Wheatstone bridge, Kelvin double bridge, oscilloscope physics, probes
- 8.3 RF/microwave measurement: slotted line, VNA (S-parameters), spectrum analyzer, power meters
- 8.4 Semiconductor characterization: I–V/C–V, Hall effect (boundary → D27/D41), parameter analyzers, noise measurement
- 8.5 Uncertainty & calibration: Josephson voltage standard, quantum Hall resistance standard (cross-ref D04/SUP-03)
- 8.6 Reproducibility: SPICE vs measurement discrepancies, parasitic modeling, temperature dependence

**Part 9 — Applications & Technology** (~4,000 w)
- 9.1 Power systems & energy: rectifiers, inverters, motor drives, grid interfaces, EV power electronics, renewables
- 9.2 Computing hardware: CPU/GPU/AI accelerators, memory cell physics (DRAM/flash/SRAM), interconnect bottlenecks
- 9.3 Communications: cellular, Wi-Fi, satellite, radar, optical links (driver/receiver electronics)
- 9.4 Sensors & instrumentation: ADC/DAC chains, sensor interfaces, biomedical electronics (cross-ref D40)
- 9.5 Consumer electronics: displays, audio, imaging sensors
- 9.6 Emerging: quantum computing control electronics, cryogenic CMOS, spintronics, 2D-material electronics, neuromorphic hardware

**Part 10 — Advanced & Specialized Topics** (~5,500 w)
- 10.1 Nonlinear circuits: Chua's circuit, chaos in circuits (boundary → D49), bifurcation in oscillators
- 10.2 Parametric systems: varactor tuning, parametric amplifiers, mixers as nonlinear elements
- 10.3 Distributed effects: skin/proximity effect, dielectric loss, conductor roughness, package parasitics
- 10.4 Compound semiconductors: GaAs, SiC, GaN power devices, wide-bandgap electronics
- 10.5 Advanced device physics: FinFET/GAA electrostatics, high-k dielectrics, strained silicon, HKMG
- 10.6 RF/mm-wave: LNA design physics, mixers, PLLs, antenna interface matching
- 10.7 Quantum-limited measurement: shot-noise-limited amplifiers, quantum noise in circuits (boundary → D24)
- 10.8 Spintronics & beyond-CMOS: spin valves, MRAM, tunnel magnetoresistance (intro → D26/D30)
- 10.9 Cryogenic electronics: superconducting circuits (boundary → D29), cryo-CMOS
- 10.10 Numerical methods deep-dive: harmonic balance, envelope simulation, Monte Carlo device simulation (conceptual → D42)

**Part 11 — Comparative Analysis** (~2,000 w): vs D11/D12/D14/D15/D20/D27/D30/D36/D41/D42/D43/D49 — table + prose.

**Part 12 — Open Problems & Frontiers** (~2,500 w): transistor scaling limits; interconnect bottleneck; power-density wall; beyond-CMOS devices; quantum-limited sensing; 1/f noise microscopic theory; mm-wave/THz electronics; neuromorphic computing physics; cryogenic control; exotic states in devices.

**Part 13 — Reference & Technical Archive** (~4,000 w): glossary (~300 terms), equation index, symbol index, constants table, unit conversions (Ω, dB, cm⁻³↔m⁻³, V_T), timeline of electronics milestones, scientist table, standard test conditions table, material properties reference (Si, GaAs, SiC, GaN), device parameter reference.

**Part 14 — Critical Synthesis** (~1,500 w)

**Part 15 — Bibliography** (~3,000 w): annotated, tiered, verified — see BIBLIOGRAPHY.md.

## Word-allocation summary

| Part | Words |
|------|-------|
| 1 | 3,000 |
| 2 | 7,000 |
| 3 | 4,500 |
| 4 | 6,000 |
| 5 | 7,000 |
| 6 | 5,500 |
| 7 | 15,000 |
| 8 | 4,500 |
| 9 | 4,000 |
| 10 | 5,500 |
| 11 | 2,000 |
| 12 | 2,500 |
| 13 | 4,000 |
| 14 | 1,500 |
| 15 | 3,000 |
| **Total** | **75,000** |
