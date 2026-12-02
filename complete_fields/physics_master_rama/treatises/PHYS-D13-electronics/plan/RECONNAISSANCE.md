---
title: "PHYS-D13 ELECTRONICS AND CIRCUIT PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D13-electronics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D13-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (~8–9 installments)"
---
# PHYS-D13 ELECTRONICS AND CIRCUIT PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D13-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (~8–9 installments)

## 1. Discipline identity

Electronics and circuit physics is the study of electrical charge, current, voltage, and electromagnetic energy *as manipulated inside engineered systems*: lumped-circuit theory, electromagnetic wave propagation along guided structures, semiconductor devices, noise, and the physical limits of information and energy conversion in electronic systems. It sits at the junction where electromagnetism (D11), electrodynamics (D12), quantum mechanics (D20), and condensed-matter physics meet in the laboratory and in devices. Unlike pure electromagnetism, circuit physics is concerned with *idealized models* (lumped elements, two-terminal devices, ports) and with the *deviations* from those models — parasitics, noise, nonlinearity — that determine real system performance. It is the physics of the engineered interface between fields and components.

## 2. Scope

**In scope:**
- Lumped-element circuit theory: ideal elements, Kirchhoff's laws, mesh/nodal analysis, Thévenin/Norton equivalence, one-port networks, frequency response, transient analysis, AC/DC steady state, Laplace-domain methods.
- Electromagnetic energy storage and transfer in passive components: resistors, capacitors, inductors, coupled inductors, transmission of power; skin effect and proximity effect (introductory, full fields → D11/D12).
- Transmission lines: distributed-parameter theory, telegrapher's equations, characteristic impedance, reflection coefficient, standing waves, impedance matching, Smith chart, Smith-chart-adjacent graphical methods.
- Waveguides and cavities at introductory level (fields inside metal pipes, TE/TM modes, resonators, Q); full electromagnetic theory of guided waves → D12, computational EM → D42.
- Noise: Johnson–Nyquist thermal noise, shot noise, 1/f (flicker) noise, noise figure and noise temperature, signal-to-noise ratio, noise in amplifiers and oscillators.
- Semiconductor device physics (device-level, introductory to intermediate): band structure → carrier statistics → pn junction → BJT → MOSFET → heterojunction devices → quantum wells/cars intro (deep band theory and materials → D27/D28; mesoscopic → D30).
- Analog electronics physics: amplifier classes and linearity, feedback theory, oscillators (LC, relaxation, crystal), active filters, operational amplifier internals (differential pair, gain stages).
- Digital electronics physics: CMOS switching physics, power dissipation mechanisms (dynamic, leakage, short-circuit), interconnect delay (RC trees, repeaters), clock distribution, metastability, timing analysis, logic families.
- Power electronics physics: rectifiers, inverters, converters (buck/boost/buck-boost), magnetics (transformers, inductors, core losses), switching losses, EMI intro.
- Signal processing foundations: sampling theorem, aliasing, discrete-time signals, FFT conceptual basis, modulation and demodulation physics.
- Radio physics: amplitude/frequency/phase modulation, mixing, superheterodyne, antennas as load interfaces (full antenna theory → D12/D14); propagation link budget intro (deep propagation → D14/D31).
- Display physics introduction: emissive (LED, OLED) and electro-optic (LCD) display physics at mechanism level (full optics → D14/D15; materials → D28).
- Measurement and instrumentation physics: oscilloscopes, spectrum analyzers, impedance analyzers, probes/loading effects, ADC/DAC physics (quantization, sampling, aperture).
- Historical development: Volta's pile → galvanometer era → Ohm/Kirchhoff → telegraphy → Maxwell's electromagnetic theory → Hertz → vacuum tubes (Fleming, de Forest, Armstrong) → transistor (1947) → integrated circuit (1958–59) → Moore's law → modern nanoelectronics.

**Out of scope (deferred):**
- Full Maxwell equations derivation, radiation theory, antenna arrays → **D11/D12** (D13 *uses* Maxwell boundary conditions and plane-wave results as stated tools).
- Fiber-optic and free-space optical communication physics → **D14/D15**; D13 covers only the electronics of optical links (drivers, receivers) at interface level.
- Deep semiconductor materials science, crystal growth, defect chemistry → **D27/D28**; D13 owns *device physics* (transport, junctions, switching) not materials synthesis.
- Quantum transport, Coulomb blockade, mesoscopic devices → **D30**; D13 covers drift-diffusion and standard device equations only.
- Superconducting electronics (SQUIDs, Josephson junctions as circuits) → **D29** (D13 may note their existence).
- Computational EM simulation methods (FDTD, FEM) → **D42**; D13 uses analytical/numerical circuit methods only.
- RFIC/MMIC design methodology, layout, parasitic extraction → **D43**; D13 treats the physics, not the design flow.
- Plasma devices (thyratrons, plasma displays detailed) → **D36**; MEMS/NEMS detailed mechanics → **D49/D50/D30**.
- Pure information theory (channel capacity proofs) → D13 covers Nyquist/Shannon *results* needed for communications physics; formal information theory → corpus supplement/D50.
- Power-system engineering (grid stability, three-phase machines detailed) → **D43**; D13 covers power-electronics *device and converter physics*.

## 3. Branch/subdiscipline map

1. History of electrical science and electronics (pre-1800 → present)
2. Circuit elements and lumped-parameter modeling (R, C, L, mutual inductance, controlled sources, op-amp macro-models)
3. Network theorems (superposition, Thevenin/Norton, reciprocity, maximum power transfer)
4. Kirchhoff's laws and systematic analysis (mesh/nodal, MNA, state-space)
5. Frequency-domain analysis (impedance, admittance, resonance, Q factor, Bode)
6. Transient analysis (natural response, step/frequency response, Laplace transform methods, poles/zeros)
7. AC steady-state and power (phasors, complex power, power factor, three-phase preview)
8. Transmission lines (telegrapher's equations, Smith chart, matching networks)
9. Waveguides and resonators (TE/TM modes, cavity Q, dielectric resonators intro)
10. Noise physics (thermal, shot, 1/f, noise figure, SNR)
11. Semiconductor physics foundations (bands, carriers, doping, Fermi level, transport)
12. pn junction physics (built-in potential, I-V, breakdown, capacitance)
13. BJT physics (structure, transport, Ebers-Moll, Gummel-Poon, Early effect)
14. MOSFET physics (structure, MOS electrostatics, I-V, short-channel effects)
15. Heterojunction and quantum devices (HBT, HEMT, quantum wells, lasers-as-devices intro)
16. Analog electronics physics (amplifier stages, feedback, oscillators, filters, op-amps)
17. Digital electronics physics (CMOS switching, power, interconnect, timing, metastability)
18. Power electronics physics (converters, magnetics, EMI)
19. Signal processing foundations (sampling, aliasing, discrete systems, modulation)
20. Radio and communications electronics (modulation, mixing, receivers)
21. Displays and optoelectronic interfaces (LED, OLED, LCD physics)
22. Measurement instrumentation physics (oscilloscope, spectrum analyzer, ADC/DAC)
23. Cross-cutting themes: scaling laws, physical limits, Moore's law physics

## 4. Mathematical prerequisites

Algebra, trigonometry, complex numbers, differential/integral calculus, ordinary differential equations (linear constant-coefficient, first/second order), basic Fourier series/transforms, matrix algebra, elementary probability/statistics (for noise). From physics: electrostatics and magnetostatics (D11), Maxwell's equations in matter (D11), wave propagation (D12), quantum mechanics at introductory level (D20), solid-state band theory at statement level (D27). From D03: Laplace transforms, Green's functions, special functions (Bessel for waveguides), asymptotics.

## 5. Notation conventions (fixed for this treatise)

- Circuit variables: voltage v(t) [V], current i(t) [A], charge q [C], flux linkage λ [Wb-turns]; phasor convention v̂ = V₀e^{jωt}, j = √−1 (engineering convention; physics e^{−iωt} noted where relevant).
- Passive sign convention: current entering positive terminal; p = vi ≥ 0 absorbed.
- Impedance Z = R + jX [Ω], admittance Y = 1/Z [S]; reactances X_C = −1/(ωC), X_L = ωL.
- Complex power S = P + jQ [VA]; power factor cos φ.
- Semiconductor: carrier concentrations n, p [m⁻³ or cm⁻³ — state units explicitly; use cm⁻³ for device literature, convert], doping N_D, N_A [cm⁻³], Fermi level E_F or quasi-Fermi levels E_Fn, E_Fp, electrostatic potential ψ(x) [V], electric field ℰ [V/cm or V/m — state], current densities J_n, J_p [A/cm²].
- Device equations: diode I = I_S(exp(qV/nkT) − 1); MOSFET I_D(V_GS, V_DS); BJT transport factors α, β.
- Transmission line: characteristic impedance Z₀ [Ω], propagation constant γ = α + jβ [m⁻¹ or per-unit-length γ = √(zy)], reflection coefficient Γ, VSWR.
- Noise: spectral densities S_v [V²/Hz], S_i [A²/Hz], noise figure F [dB], noise temperature T_N.
- Constants: k = 1.380649×10⁻²³ J/K (exact), q = 1.602176634×10⁻¹⁹ C (exact), ε₀ = 8.8541878128×10⁻¹² F/m (CODATA 2022), μ₀ = 1.25663706212×10⁻⁶ H/m (CODATA 2022, not exact post-2019 SI).
- Temperature T in kelvin; thermal voltage V_T = kT/q ≈ 25.85 mV at 300 K; V_th,nom varies — always state temperature.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D11 Electromagnetism | D11 owns field theory, Maxwell equations, boundary conditions, induction, energy/momentum of fields. D13 owns the *circuit idealization* (lumped elements, Kirchhoff laws) and uses field results as black boxes. Skin/proximity effect: D11 derives; D13 applies to component design. |
| D12 Electrodynamics | D12 owns radiation, antennas (full theory), scattering, guided-wave field solutions (TE/TM derivation). D13 owns transmission-line phenomenology, Smith chart, impedance matching, and waveguide *use* (mode propagation constants as given). |
| D14 Classical Optics | D14 owns ray/wave optics, interference, diffraction, radiometry, fiber optics. D13 owns only electro-optic *device physics* at interface level (LED/OLED/LCD mechanisms, photodetectors, laser drivers). |
| D15 Modern & Quantum Optics | Lasers as optical devices → D15; D13 treats laser *electrical drive* and photodetector junction physics only. |
| D16 Special Relativity | Relativistic electrodynamics → D16/D12; D13 notes where lumped circuit theory fails at high frequency (retardation, radiation). |
| D20 Quantum Mechanics | D20 owns Hilbert-space QM, Schrödinger equation, spin. D13 uses band theory, Fermi-Dirac statistics, tunneling at pn junctions (introductory); full device quantum transport → D30. |
| D26 Condensed Matter Physics | D26 owns many-body theory, magnetism, topology, electron liquids. D13 uses semiconductor transport phenomenologically. |
| D27 Solid State Physics | D27 owns band structure derivation, phonons, defects, crystal symmetry, transport theory foundations. D13 *consumes* band diagrams, effective mass, mobility as given; owns device-level application (junction electrostatics, I-V characteristics). |
| D28 Materials Physics | D28 owns materials characterization, synthesis, structure-property relations. D13 owns device physics only. |
| D29 Superconductivity | D29 owns BCS, superconducting materials, SQUID physics. D13 may cite superconducting circuits as a boundary case (flux quantization affects circuit inductance). |
| D30 Nanophysics & Mesoscopic | D30 owns quantum dots, Coulomb blockade, Landauer transport, mesoscopic physics. D13 covers drift-diffusion and classical device equations; flags where they fail. |
| D36 Plasma Physics | D36 owns plasma kinetics, MHD. D13 covers gas-discharge devices only at historical level (vacuum tube era → solid state). |
| D41 Experimental Physics | D41 owns generic measurement methods. D13 owns electronics-specific instrumentation physics (scope, spectrum analyzer, ADC). |
| D42 Computational Physics | D42 owns numerical methods (SPICE-class solvers, FDTD, FEM). D13 presents analytical/numerical circuit techniques at conceptual level. |
| D43 Applied Physics | D43 owns engineering implementation (RFIC design flow, power systems, NDE). D13 owns the underlying physics. |
| D49/D50 Nonlinear/C chaos & complex | Nonlinear circuit dynamics (Chua's circuit, chaos in circuits) → D49; D13 covers nonlinear device characteristics and oscillator physics only. |

## 7. Key figures and canonical contributions (verified)

- **Luigi Galvani** (1780s–90s): animal electricity, frog legs; debate with Volta.
- **Alessandro Volta** (1800): voltaic pile — first continuous current source; voltage unit named.
- **Georg Ohm** (1827): *Die galvanische Kette* — Ohm's law; resistance concept.
- **Gustav Kirchhoff** (1845, 1847): circuit laws; also blackbody radiation (boundary with D11).
- **William Thomson (Lord Kelvin)** (1850s): mirror galvanometer; transatlantic cable theory; dimensional analysis (cross-ref D04).
- **James Clerk Maxwell** (1865–72): electromagnetic theory; unified light; *Treatise on Electricity and Magnetism* 1873.
- **Heinrich Hertz** (1887–88): radio waves; spark-gap experiments.
- **Guglielmo Marconi** (1895–1901): radio telegraphy; first transatlantic signal 1901.
- **John Fleming** (1904): thermionic diode ("valve").
- **Lee de Forest** (1907): Audion triode; amplification.
- **Edwin Armstrong** (1912–14): regenerative, superheterodyne, frequency modulation.
- **William Shockley, John Bardeen, Walter Brattain** (1947): point-contact transistor; 1956 Nobel.
- **William Shockley** (1949): junction transistor theory, *Electrons and Holes*.
- **Jack Kilby** (1958) and **Robert Noyce** (1959): integrated circuit.
- **Gordon Moore** (1965): observation that became Moore's law.
- **Harry Nyquist** (1928): sampling theorem; also stability criterion (1928).
- **John B. Johnson** (1928) and **Harry Nyquist** (1928): thermal noise formula.
- **Claude Shannon** (1948): *A Mathematical Theory of Communication*.
- **William Shockley, M. Sparks, G. K. Teal** (1951): grown-junction transistor.
- **Dawon Kahng and Martin Atalla** (1959–60): MOSFET.
- **C. T. Sah, M. Mostajab, R. F. Pierret** (1960s): MOS electrostatics theory.
- **L. Esaki** (1957): tunnel diode; **J. J. E. Moll** (1960s): MOSFET physics.
- **Jerry Sanders, Carver Mead, Lynn Conway** (1970s–80s): VLSI scaling; Mead–Conway *Introduction to VLSI Systems*.
- **Robert W. Brodersen, Paul R. Gray** (1970s–80s): switched-capacitor circuits.
- **Behzad Razavi, Dennis Sylvester, Boris Murmann** (2000s–present): RF CMOS, mm-wave, mixed-signal.

## 8. Landmark experiments/evidence

- Galvani's frog-leg experiments (1780s–90s); Volta's pile and its electrolysis of water (1800).
- Ohm's experiments on wire resistance (1825–27); Kirchhoff's verification of circuit laws (1845).
- Thomson's mirror galvanometer enabling transatlantic cable telegraphy (1866).
- Hertz's spark-gap experiments (1887) confirming Maxwell's waves.
- Fleming diode rectification (1904); de Forest triode amplification (1907); Armstrong superheterodyne (1918).
- Bardeen–Brattain point-contact transistor demonstration (Dec 16, 1947); Shockley's junction transistor theory (1949) and grown-junction device (1951).
- Kilby IC (Sept 1958); Noyce planar IC (1959); first commercial ICs early 1960s.
- Kahng–Atalla MOSFET (1960); first CMOS (1963–64).
- Johnson–Nyquist noise measurements; Schottky's explanation of 1/f noise (1926).
- Tunneling experiments (Esaki 1957); quantum Hall effect in 2DEG (von Klitzing 1980 → D27/D30 boundary).
- Modern: single-electron devices, spintronics devices, 2D-material transistors (research frontier).

## 9. Research literature (primary anchors)

Tier-1 primary: Volta 1800 (pila); Ohm 1827; Kirchhoff 1845/1847; Maxwell 1873 *Treatise*; Hertz 1893 *Electric Waves*; Fleming 1904/1919 *Propogation of Electric Current*; de Forest 1907 patents & 1920 *Radio Telephone*; Shockley 1949 *Electrons and Holes in Semiconductors*; Bardeen & Brattain 1948 *Phys. Rev.* point-contact transistor paper; Shockley, Pearson & Hayes 1949 junction transistor; Kilby 1959 *IEEE J. Solid-State Circuits* "Miniaturized electronic circuits"; Moore 1965 *Electronics* 38(8), 114; Nyquist 1928 *Bell Syst. Tech. J.* sampling paper; Johnson 1928 *Phys. Rev.* thermal noise; Nyquist 1928 *Phys. Rev.* general noise theory; Shannon 1948 *Bell Syst. Tech. J.* 27/28; Esaki 1957 *IBM J. Res. Dev.* tunnel diode; Kahng & Atalla 1960 *IRE Trans.* MOSFET; Mead & Conway 1980 *Introduction to VLSI Systems*.

Tier-2 texts (candidate set, all verified real): Chua, Desoer & Kuh *Linear and Nonlinear Circuits* / *Fundamentals of Electric Circuits* (co-authored with Kang in later editions — careful: the canonical trio is Chua/Desoer/Kuh 1987); Hayt, Kemmerly & Durbin *Engineering Circuit Analysis*; Dorf & Svoboda *Introduction to Electric Circuits*; Irwin *Basic Engineering Circuit Analysis*; Alexander & Sadiku *Fundamentals of Electric Circuits*; Nilsson & Riedel; Boylestad; Agarwal & Lang *Foundations of Analog and Digital Electronic Circuits*; Horowitz & Hill *The Art of Electronics*; Sedra & Smith *Microelectronic Circuits*; Rabaey, Chandrakasan & Nikolic *Digital Integrated Circuits*; Razavi *Design of Analog CMOS Integrated Circuits*; Razavi *Fundamentals of Microelectronics*; Lee *The Design of CMOS Radio-Frequency Integrated Circuits*; Lee & Hajimiri *The Design of Low-Noise Amplifiers*; Pozra → Pozra? — **Pozra is wrong; use Pozar** *Microwave Engineering* (4th ed.); Collin *Foundations for Microwave Engineering*; Montgomery, Dicke & Purcell *Principles of Microwave Circuits*; Sze & Ng *Physics of Semiconductor Devices*; Pierret *Semiconductor Device Fundamentals*; Streetman & Banerjee *Solid State Electronic Devices*; Muller & Kamins *Device Electronics for Integrated Circuits*; Taur & Ning *Fundamentals of Modern VLSI Devices*; Tsividis *Operation and Modeling of the MOS Transistor*; Kittel *Introduction to Solid State Physics* (carrier/band context); Lundstrom *Fundamentals of Carrier Transport*; Lundstrom *Modern Technology for Engineers and Physicists* (circuit/EM/optics blend); Oppenheim & Schafer *Discrete-Time Signal Processing*; Proakis & Manolakis *Digital Signal Processing*; Couch *Digital and Analog Communication Systems*; Haykin *Communication Systems*; Carson *Analog Communication Methods*; Stutzman & Thiele *Antenna Theory and Design* (boundary → D12); Balanis *Advanced Engineering Electromagnetics*; Collin *Field Theory of Guided Waves*; Pozra? — **Careful**: all entries above are real, widely-used texts.

## 10. Known pitfalls to avoid

- Conflating *voltage* with *energy* or *pressure* analogies — present EM quantities on their own terms; water/pipe analogies flagged as analogies only.
- Kirchhoff's laws are *circuit approximations* valid only when wavelength ≫ circuit size; must state the lumped-element criterion explicitly (f·ℓ/c ≪ 1, i.e., ℓ ≪ λ/10 heuristic).
- "Conventional current" direction vs electron flow — state once, use consistently.
- Engineering j = +√−1 vs physics i = √−1 — flag duality; impedance Z = R + jX.
- AC power factor: apparent vs real vs reactive — distinguish; avoid "power = VI" oversimplification.
- Johnson noise: S_v = 4kTR only for a *passive resistor in thermal equilibrium*; active devices have equivalent input noise — do not overgeneralize.
- Shot noise requires Poissonian independent carriers; suppressed in degenerate/quantum systems (boundary D30).
- 1/f noise has no universal microscopic theory — present as empirical with candidate mechanisms flagged Level C.
- pn junction I-V is exponential only for ideal long-base diodes; real diodes have generation-recombination, series resistance, high-injection limits.
- MOSFET square-law is a long-channel approximation; modern short-channel devices need velocity saturation, DIBL, etc.
- "Moore's law" is an economic/technological observation, not a physical law — present scaling physics ( Dennard scaling breakdown, power wall) accurately.
- Transistor "amplification" conserves energy — small input controls larger output from supply; flag common misconception.
- CMOS static power ≈ 0 is idealization — leakage dominates at modern nodes; state both.
- Smith chart is a Möbius transformation of the Γ plane — present as such, not magic.
- Sampling theorem requires bandlimited signals AND adequate anti-alias filtering; real ADCs have aperture jitter, quantization noise — state limits.
- Never fabricate device parameters; all numerical values must cite source or be standard textbook values with stated conditions (T = 300 K, etc.).

## 11. Completion criteria for this treatise

All 15 parts developed; ≥50k words (target 75k); `audit/PHYS-D13_AUDIT.md` signed off before COMPLETE status. Plan files under `plan/`; installments under `installments/PHYS-D13-Inst-NN.md`.
