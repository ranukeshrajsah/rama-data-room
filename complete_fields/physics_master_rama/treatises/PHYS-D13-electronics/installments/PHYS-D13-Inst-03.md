---
title: "PHYSICS DOMAIN 13 — ELECTRONICS AND CIRCUIT PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D13-electronics/installments/PHYS-D13-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D13
department: "III — Electromagnetism and Optics"
domain_number: 13
domain_title: Electronics and Circuit Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~8,286 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 of 9 planned"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, trigonometry, complex numbers, elementary"
---
# PHYSICS DOMAIN 13 — ELECTRONICS AND CIRCUIT PHYSICS

```
DOCUMENT ID:            PHYS-D13
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          13
DOMAIN TITLE:           Electronics and Circuit Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~8,286 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 9 planned
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, complex numbers, elementary
                        differential equations, basic Fourier series; introductory
                        electrostatics and magnetostatics; basic thermodynamics
                        (k_B T, Boltzmann statistics) helpful from §2.10 onward
PRIMARY SUBJECTS:       Lumped circuits, network theory, transmission lines, noise,
                        semiconductor device physics, analog/digital/power electronics,
                        signal processing, radio physics, display physics
RELATED DOMAINS:        PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20,
                        PHYS-D26, PHYS-D27, PHYS-D28, PHYS-D30, PHYS-D36,
                        PHYS-D41, PHYS-D42, PHYS-D43, PHYS-D49
MATHEMATICAL REQUIREMENTS: Complex analysis (phasors), ODEs, Laplace/Fourier analysis,
                        probability/statistics (noise), matrix methods, Bessel functions
                        (waveguides, statement level), Poisson equation (1-D)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Volta 1800; Ohm 1827; Kirchhoff 1845/1847; Maxwell 1873;
                        Hertz 1893; Fleming 1904/1905; de Forest 1907 patent;
                        Johnson & Nyquist 1928; Shannon 1948; Shockley 1950;
                        Bardeen & Brattain 1948; Esaki 1957; Kahng–Atalla 1960;
                        Kilby 1960; Noyce 1961; Moore 1965; Sah 1964
SECONDARY SOURCES:      Chua–Desoer–Kuhn; Hayt; Dorf–Svoboda; Horowitz–Hill;
                        Sedra–Smith; Sze–Ng; Pozar; Collin; Oppenheim–Schafer;
                        Razavi; Rabaey; Mead–Conway; Taur–Ning (full list: BIBLIOGRAPHY.md)
KNOWN LIMITATIONS:      Installments 4–9 pending; Parts 5–15 incomplete; Part 4
                        treats advanced topics at statement level where proofs
                        belong to other domains
NEXT INSTALLMENT:       PHYS-D13-Inst-04.md (Parts 5–6: laws/equations + frameworks)
```

**Installment:** 03 · **Parts covered:** Part 3 (Fundamental Concepts & Terminology, §§3.1–3.14) and Part 4 (Mathematical Foundations, §§4.1–4.12) · **Evidence classification:** Levels A–E applied inline.

---

# PART 3 — FUNDAMENTAL CONCEPTS & TERMINOLOGY

*Part 2 established what electronics is and how it came to be. Part 3 fixes the vocabulary and the physical quantities on which all subsequent development depends. The order of presentation is deliberate: macroscopic circuit quantities first (charge through power), then field-energy elements (capacitance, inductance), then phasor representation, then network abstractions (ports, ground), then semiconductor quantities, then device metrics (threshold, gain, noise), then signal metrics (sampling, quantization), and finally the terminology distinctions and misconceptions that separate rigorous use from loose engineering habit. Every term defined here is used operationally — each comes with its defining relation, its units, and its regime of validity.*

## Contents of Part 3

| § | Title |
|---|-------|
| 3.1 | Charge, current, voltage, power; conventional current; drift velocity |
| 3.2 | Electromotive force vs potential difference; sources and sinks |
| 3.3 | Resistance, conductance, impedance, reactance, susceptance |
| 3.4 | Capacitance, inductance, mutual inductance; energy storage in fields |
| 3.5 | Phasors, complex amplitude, phase; rms vs peak |
| 3.6 | Port, two-terminal element, one-port/two-port networks; terminal relations |
| 3.7 | Ground, reference node, floating circuits; common-mode vs differential |
| 3.8 | Band structure, Fermi level, doping, carriers, effective mass |
| 3.9 | Built-in potential, depletion region, quasi-Fermi levels |
| 3.10 | Threshold voltage, transconductance, gain, input/output impedance |
| 3.11 | Noise figure, SNR, dynamic range, bandwidth, slew rate |
| 3.12 | Sampling, quantization, aliasing; Nyquist rate |
| 3.13 | Terminology distinctions |
| 3.14 | Common misconceptions catalog |

## 3.1 Charge, current, voltage, power; conventional current; drift velocity

**Charge** is the conserved scalar quantity whose flux produces the electromagnetic phenomena of interest; in circuits its carriers are electrons (charge −e = −1.602176634×10⁻¹⁹ C, exact by SI definition since 2019) in metals and both electrons and holes in semiconductors [D13-B57, Level A]. **Current** i(t) is the rate of charge transport through a cross-section, i = dq/dt, with SI unit the ampere (C/s) [D13-B30, Level A]. The **conventional current direction** — positive charge flow, opposite to electron drift — is a historical convention retained for circuit clarity; it is a bookkeeping choice, not a physical claim, and reversing it (electron-current convention) leaves all measurable quantities unchanged [D13-B25, Level A].

The microscopic relation between current and carrier motion is the drift relation i = n q v_d A for a uniform conductor, where n is carrier density (m⁻³), q the carrier charge magnitude, v_d the drift velocity, and A the cross-sectional area. The drift velocity is the *average* velocity acquired in the direction of the field between scattering events; the instantaneous thermal velocity (~10⁵ m/s in metals) is ~10⁸ times larger and averages to zero. **Voltage** (potential difference) v(t) is the work per unit charge between two points, measured in volts (J/C); **power** p(t) = v(t)i(t) is the rate of energy transfer, in watts. For sinusoidal steady state the average power is ⟨p⟩ = V_rms I_rms cos φ, where φ is the phase angle — a quantity whose full treatment requires phasors (§3.5, §4.1). Energy and charge bookkeeping — ∮i dt = ΔQ, and conservation of charge as the origin of KCL — is deferred to Part 5.

**Worked example — drift velocity in copper (Level A; units checked).** A 1.0 mm diameter copper wire carries i = 1.0 A. Copper's conduction-electron density is n ≈ 8.5×10²⁸ m⁻³ [D13-B46, Level A]. Then v_d = i/(n q A):

- A = π(5.0×10⁻⁴ m)² = 7.85×10⁻⁷ m².
- n q A = 8.5×10²⁸ × 1.602×10⁻¹⁹ C × 7.85×10⁻⁷ m² = 1.069×10³ C/m.
- v_d = 1.0 A / 1.069×10³ C·m⁻¹ = 9.35×10⁻⁴ m/s ≈ **0.94 mm/s**.

Unit check: A/(m⁻³·C·m²) = (C/s)/(C·m⁻¹) = m/s. ✓. The drift velocity is millimeters per second — a spectacular illustration that electric current is *not* a fast flow of charge but a slow drift superimposed on rapid random thermal motion; the signal propagates near light speed because the *field* establishes the drift everywhere essentially simultaneously (electromagnetic induction, D11), not because electrons traverse the wire.

## 3.2 Electromotive force vs potential difference; sources and sinks

The **electromotive force (EMF)** ℰ of a source is the energy per unit charge supplied by a *non-electrostatic* mechanism — chemical (Voltaic cell), mechanical (generator), or photoelectric — across the source's terminals when no current flows (open circuit). The **potential difference (PD)** or terminal voltage V is the measurable electrostatic potential difference between the terminals *under load*. They differ by internal losses: V = ℰ − I r for a source with internal resistance r (Thevenin equivalent, Part 5); a "1.5 V battery" spec is its EMF, not its loaded terminal voltage [D13-B26, D13-B28, Level A].

The proper field-theoretic statement (D11) is that EMF is the line integral of the total force per unit charge around a closed path, ∮(F/q)·dl, which vanishes for purely electrostatic fields but is nonzero when non-conservative forces act. In circuit language this is KVL's deeper meaning: the sum of EMFs equals the sum of resistive drops around any loop. **Sources and sinks** label elements that deliver vs absorb average power; a passive resistor is always a sink (p = i²R ≥ 0), while a source may alternate between delivering and absorbing (e.g., during battery charging) [D13-B30].

## 3.3 Resistance, conductance, impedance, reactance, susceptance

**Resistance** R relates voltage and current through Ohm's law V = IR for ohmic elements; its SI unit is the ohm (Ω = V/A). **Conductance** G = 1/R is measured in siemens (S). For time-varying signals, the generalization is the **impedance** Z(ω) = V(ω)/I(ω), a complex quantity whose real part is resistance and whose imaginary part is reactance X; **admittance** Y = 1/Z = G + jB has conductance G and **susceptance** B as components [D13-B30, Level A]. The decomposition Z = R + jX separates dissipation (R) from energy storage-and-return (X): a pure reactance stores energy in fields and returns it each cycle, averaging zero net power — the conceptual origin of the distinction between watts and VAR (volt-amperes reactive) in AC systems [D13-B28, Level A].

Impedance is defined only for *linear, time-invariant* elements at a single frequency; for nonlinear devices it generalizes to describing functions or full nonlinear analysis (Part 6). The reactive elements realizing X are covered in §3.4. The distinction between resistance (a property of the element) and impedance (a property of element + frequency + excitation) is one of §3.13's key pairs.

## 3.4 Capacitance, inductance, mutual inductance; energy storage in fields

**Capacitance** C = Q/V (farads, F) measures charge stored per volt; its physical content is energy stored in the electric field, U_E = ½CV² = ½QV — for a parallel-plate capacitor U_E = ½ε₀ε_r(A/d)V², showing C as the geometric/material coefficient converting voltage into stored field energy [D13-B28, Level A]. **Inductance** L relates flux linkage to current, λ = LI (henries, H); its content is energy in the magnetic field, U_B = ½LI². **Mutual inductance** M couples two coils, with coupling coefficient k = M/√(L₁L₂) bounded by |k| ≤ 1 — the bound a consequence of energy conservation [D13-B25, Level A].

The two energy forms oscillate in an LC circuit at ω₀ = 1/√(LC), exchanging U_E ↔ U_B at fixed total energy in the ideal lossless case — the mechanism of resonance treated in Part 7. In semiconductor devices these reappear microscopically: junction and diffusion capacitance (Part 7b) are stored charge in depletion and quasi-neutral regions; gate capacitance sets MOSFET transconductance; interconnect capacitance limits IC clock frequency (Part 9). The field-energy viewpoint — C and L as integrals of field energy density — is what makes these quantities meaningful beyond circuit abstraction.

## 3.5 Phasors, complex amplitude, phase; rms vs peak

For sinusoidal steady-state analysis, a real signal x(t) = X_m cos(ωt + φ) is represented by the **phasor** X = X_m∠φ = X_m e^{jφ}, a complex number encoding amplitude and phase while suppressing the common time dependence e^{jωt} [D13-B30, Level A]. The convention (peak vs rms phasor, e^{jωt} vs e^{−iωt} time dependence) must be stated and held fixed; this treatise uses peak phasors with e^{jωt} time dependence unless noted. With this convention, impedance multiplies current phasors directly: V = ZI, and Kirchhoff's laws — being linear — apply to phasors unchanged. Time-domain operations (d/dt → jω, ∫dt → 1/(jω)) make differential equations algebraic in the phasor domain, which is why AC steady-state analysis is almost always done with phasors.

Two amplitude conventions coexist and must not be mixed: **peak** amplitude X_m and **rms** amplitude X_rms = X_m/√2 for sinusoids. Power calculations require rms values (⟨p⟩ = V_rms I_rms cos φ); "output 5 V" requires knowing which convention. The rms convention has a physical justification beyond convenience: it equates AC and DC heating, since Joule heating depends on ⟨i²⟩. For nonsinusoidal periodic signals the Fourier series (§4.4) extends phasor analysis term-by-term, each harmonic getting its own phasor and impedance.

## 3.6 Port, two-terminal element, one-port/two-port networks; terminal relations

A **port** is a pair of terminals through which a network exchanges energy with the exterior; current enters one terminal and leaves the other, so a port is fully described by two quantities (v, i). A **two-terminal element** (resistor, capacitor, inductor, battery, diode) is a one-port device. A **one-port network** — any collection of elements accessible through a single port pair, including sources with their internal impedance — is characterized by a single terminal relation v = f(i) or i = f(v); for linear one-ports this reduces to an effective impedance or admittance, possibly frequency-dependent, possibly with internal sources (affine relation v = ZI + V_oc) [D13-B25, D13-B30, Level A].

A **two-port network** has two ports and is described by four terminal quantities (v₁, i₁, v₂, i₂) related by six standard parameter sets: impedance Z, admittance Y, hybrid h, transmission ABCD, and — at high frequency where voltage/current are hard to measure — scattering S-parameters [D13-B37, Level A]. The choice among them depends on which variables are independent and convenient: h-parameters suit transistor characterization, ABCD suits cascade connection, S-parameters suit microwave measurement. Interconnection rules follow from linearity: series → impedance addition, cascade → ABCD multiplication, parallel → admittance addition. Every amplifier, filter, and transmission-line section is analyzed as a network of ports; the port concept is the bridge between device physics (§3.8–3.10) and system design (Parts 9–10).

## 3.7 Ground, reference node, floating circuits; common-mode vs differential

**Ground** in circuit theory is the *reference node* — the node whose potential is defined as zero for analysis — not necessarily earth ground, not necessarily a safety ground, and not necessarily even a conductor at zero potential relative to infinity [D13-B28, Level A]. This is a common source of confusion (§3.14): "ground" is a *label*, and only one is strictly needed per circuit; additional ground symbols in a schematic denote the same node. The reference choice is arbitrary — all measurable voltages are *differences* — but it affects intermediate algebra, and choosing a node that minimizes numerical range improves conditioning in simulation (Part 4.11).

A **floating** circuit or element has no DC path to ground; its absolute potential is set only by parasitic capacitances, which makes it susceptible to common-mode drift and electrostatic pickup. The **common-mode/differential-mode** decomposition applies to any two signals: given v₁, v₂, the differential component v_d = (v₁−v₂)/2 (or v₁−v₂, convention-dependent) and common component v_c = (v₁+v₂)/2. Differential signals are the information-bearing mode in virtually all precision electronics — twisted-pair cables, differential amplifiers, USB, Ethernet — because common-mode interference (pickup from power lines, ground loops) is rejected by symmetry; the **common-mode rejection ratio** CMRR = differential gain / common-mode gain is a key amplifier specification (§3.10). The concepts of reference, floating, and common/differential are what allow "ground" to be treated rigorously rather than as an intuitive but imprecise notion.

## 3.8 Band structure, Fermi level, doping, carriers (electrons/holes), effective mass

**Band structure** — the allowed energy levels of electrons in a crystal, grouped into bands separated by gaps — is developed in D20/D27; used here as established result. The **Fermi level** E_F is the energy at which the occupation probability is one-half (at thermal equilibrium); its position within the gap determines the material's character: near mid-gap → intrinsic (n = p = n_i); near the conduction band → n-type; near the valence band → p-type [D13-B40, Level A]. **Doping** — controlled incorporation of donor (P, As in Si) or acceptor (B in Si) impurities at ~10¹⁵–10²⁰ cm⁻³ — shifts E_F and sets the majority-carrier density: donors ionize to donate electrons to the conduction band, acceptors to create holes in the valence band [D13-B40, Level A].

The two carrier species are treated symmetrically in device physics: **electrons** in the conduction band (charge −q) and **holes** — missing valence electrons treated as positive carriers (charge +q) — each with its own **effective mass** m* = ℏ²/(d²E/dk²), which parameterizes the crystal's influence on carrier acceleration and differs from the free-electron mass [D13-B40, D13-B46, Level A]. Carrier densities obey the Fermi–Dirac distribution (§4.10); the intrinsic carrier concentration n_i = √(N_c N_v)e^{−E_g/2k_BT} is exponentially temperature-sensitive (Si: ~1.0×10¹⁰ cm⁻³ at 300 K) — the temperature dependence that makes semiconductor devices so thermally sensitive [D13-B40, Level A]. These quantities — n, p, E_F, m*, μ — are the material inputs to every device equation in Parts 5 and 7b.

## 3.9 Built-in potential, depletion region, quasi-Fermi levels

At a p–n junction, the equilibrium band diagram bends: the Fermi level is flat (equilibrium) while the bands shift by the **built-in potential** ψ_bi = (k_BT/q) ln(N_A N_D/n_i²) ≈ 0.7–0.9 V for typical Si doping [D13-B40, Level A]. This potential arises because the doping discontinuity creates a space-charge region — the **depletion region** — in which mobile carriers are absent and only the fixed ionized dopant charges remain, producing a Poisson-equation field that exactly balances the diffusion tendency of carriers to move down their concentration gradients. The depletion approximation — treating the region as fully depleted with abrupt boundaries — gives depletion widths W = √(2ε_s ψ/qN) and capacitance C_j = ε_s A/W, the junction capacitance that limits high-frequency device speed [D13-B40, Level A].

Under bias, the system leaves equilibrium: quasi-Fermi levels E_Fn and E_Fp split by the applied voltage, and carrier populations are described by *quasi*-equilibrium statistics locally. The **quasi-Fermi level** formalism — one quasi-Fermi level per carrier species, flat within quasi-neutral regions and splitting across junctions — is the standard framework for non-equilibrium device operation; it reduces to the single Fermi level at equilibrium and is the device-physics analog of local thermodynamic equilibrium [D13-B40, Level A]. These concepts convert the abstract band picture of §3.8 into the quantitative theory of the pn junction.

## 3.10 Threshold voltage, transconductance, gain, input/output impedance

For a MOSFET, the **threshold voltage** V_T is the gate voltage at which the semiconductor surface reaches strong inversion — the onset of the conducting channel. Its approximate form V_T = V_FB + 2φ_F + √(2ε_s qN_A·2φ_F)/C_ox separates into flat-band voltage V_FB, the threshold surface potential 2φ_F, and the depletion-charge term [D13-B40, D13-B45, Level A]. V_T is the most important device parameter for digital circuits: it sets leakage (subthreshold current ∝ e^{V_GS/nV_th}, thermal voltage V_th = k_BT/q ≈ 25.9 mV — a *different* quantity sharing the symbol, a notorious collision flagged in §3.13), noise margins, and minimum supply voltage [D13-B44, Level A].

**Transconductance** g_m = ∂I_D/∂V_GS (siemens) measures gate-voltage-to-output-current conversion — the small-signal gain mechanism of every FET; for a long-channel MOSFET in saturation g_m ≈ 2I_D/(V_GS−V_T) within the square-law model [D13-B45, Level A]. **Gain** is the dimensionless ratio of output to input *signal* — voltage gain A_v = v_out/v_in for voltage amplifiers, or power gain for RF stages — distinct from transconductance (current out per voltage in) and from current gain β = I_C/I_B of a BJT. **Input and output impedance** Z_in, Z_out characterize how the device loads its source and load; for amplifiers, high Z_in and low Z_out are desirable for voltage amplification. These four parameters — V_T, g_m, gain, Z_in/Z_out — plus noise figure (§3.11) and bandwidth constitute the complete small-signal description of any amplifier or switching device, and they are the figures of merit by which devices are compared in datasheets and roadmaps [D13-B30, D13-B43].

## 3.11 Noise figure, SNR, dynamic range, bandwidth, slew rate

**Noise figure** F = SNR_in/SNR_out (noise factor; Friis 1938, treated in §2.10) quantifies how much a device degrades signal-to-noise ratio; **noise figure** in dB is 10 log₁₀F. **SNR** itself is 10 log₁₀(P_signal/P_noise) for power ratios (20 log₁₀ for voltage ratios of equal impedances). **Dynamic range** is the ratio of the largest to smallest *usable* signal — bounded below by noise and above by distortion or saturation — often expressed in dB; for an ADC it is approximately 6.02N + 1.76 dB for N bits (§4.4's quantization result) [D13-B14, Level A]. **Bandwidth** B is the frequency range over which a device responds (e.g., the −3 dB bandwidth); it enters noise through the noise-equivalent bandwidth B_n and sets the speed–noise trade-off since noise power ∝ B. **Slew rate** SR = dv/dt|_max (V/µs) is the maximum rate an amplifier's output can change — set by internal compensation and bias currents, not by the small-signal bandwidth — and it determines maximum output swing at a given frequency (SR ≥ 2πfV_pk for undistorted sine) [D13-B30, Level A].

These metrics are not independent: bandwidth, noise, slew rate, gain, and power dissipation form a tightly coupled trade-off space — the gain-bandwidth product, noise-bandwidth product, and slew-rate-power relations constrain all analog design (Part 7c). The underlying noise physics (Johnson ∝√(4kTRB), shot ∝√(2qIB), 1/f) was established in §2.10 and is derived in Part 5.

## 3.12 Sampling, quantization, aliasing; Nyquist rate

**Sampling** converts a continuous-time signal into discrete samples x[n] = x(nT_s); the **Nyquist rate** is 2f_max, the minimum rate at which a bandlimited signal can be reconstructed without loss (§2.11, §4.4). **Aliasing** is the folding of out-of-band frequency content into the baseband when sampling below Nyquist — an *information-theoretic* error, not a noise error; anti-aliasing filters exist to prevent it. **Quantization** maps each sample's amplitude to one of 2^N levels (N bits); quantization error is approximately uniformly distributed and acts as additive noise with SNR ≈ 6.02N + 1.76 dB for a full-scale sinusoid — the formula that makes "16-bit ADC" a statement about ~98 dB dynamic range [D13-B14, Level A]. **Oversampling** and **noise shaping** trade bandwidth for resolution, exploiting the same information theory from the other direction [D13-B51, Level A].

The sampling–quantization pair defines the interface between analog physics and digital abstraction: every ADC, digital oscilloscope, and software-defined radio samples and quantizes real (noisy, continuous) signals into the discrete domain where DSP operates. The mathematical conditions — bandlimited signal, sample rate ≥ 2f_max, fine quantization — are the assumptions under which the DSP edifice (Part 7c) is exact; real systems violate each slightly and manage the violations with filters, dithering, and calibration (Part 8).

## 3.13 Terminology distinctions

Precision in electronics requires distinguishing pairs of terms that are often conflated:

- **Voltage vs EMF:** voltage is a measurable potential difference between two points under load; EMF is the energy per unit charge supplied by a source's non-electrostatic mechanism, measured open-circuit. They coincide only for ideal sources (§3.2).
- **Current vs charge flux:** current i = dq/dt is a *rate* (A); charge flux ∫i dt is the accumulated quantity (C). "Current flows" is shorthand for charge transport; no single electron traverses a circuit — the drift (§3.1) propagates.
- **Resistance vs impedance:** resistance R is the real, frequency-independent dissipation of an ohmic element; impedance Z(ω) = R + jX is the complex, frequency-dependent ratio V/I for linear time-invariant elements (§3.3).
- **Noise figure vs noise factor:** Friis's *noise factor* F is the linear ratio SNR_in/SNR_out (F ≥ 1); *noise figure* NF = 10 log₁₀F is the same quantity in dB [D13-B30].
- **Gain vs transconductance:** voltage/power gain is dimensionless (V_out/V_in or P_out/P_in); transconductance g_m = ∂I_D/∂V_GS is a small-signal current-per-voltage (S). A FET's voltage gain is g_m × load resistance — the product of transconductance and output resistance — not g_m alone (§3.10).
- **Threshold voltage vs thermal voltage vs flatband voltage:** V_T (MOSFET threshold, volts) ≠ V_T,th = k_BT/q ≈ 25.9 mV (thermal voltage appearing in diode/MOS exponential laws) ≠ V_FB (flatband voltage, the gate voltage at which the semiconductor bands are flat). The symbol collision V_T for both threshold voltage and thermal voltage is a notorious source of error in the literature; this treatise writes thermal voltage as V_th throughout.
- **Conductance vs susceptance:** Y = G + jB; G is in-phase (dissipative), B is quadrature (energy storage) (§3.3).
- **rms vs peak vs average:** amplitude conventions for AC quantities; power uses rms, gain specs must state convention (§3.5).

## 3.14 Common misconceptions catalog

Misconceptions in electronics are persistent because they encode intuitive but wrong pictures of charge, energy, and information:

1. **"Electrons flow fast through wires."** False: drift velocity ~mm/s (§3.1 worked example); the *signal* propagates at a substantial fraction of c via the field, not via carrier motion.
2. **"Current is used up in a circuit."** False: charge is conserved; the same current (in series) flows through every element — what is "used" is energy, dissipated as heat, not charge.
3. **"Ground means zero potential / earth."** False: ground is a reference node choice (§3.7); "ground" symbols denote the same node, and earth ground is a safety/EMC concept, not a circuit-theoretic necessity.
4. **"Capacitors store charge; inductors store current."** Half-true and misleading: both store *energy in fields* — electric (U_E = ½CV²) and magnetic (U_B = ½LI²); "storing charge/current" is the terminal manifestation, not the physics (§3.4).
5. **"A battery's voltage is its EMF."** Only at open circuit; under load terminal voltage drops by Ir (§3.2). A "1.5 V battery" is an EMF spec.
6. **"Higher bandwidth always means better amplifier."** No: bandwidth trades against gain, noise, and power (§3.11); the gain-bandwidth product is often the invariant.
7. **"Sampling faster than Nyquist guarantees no error."** Only for bandlimited signals with ideal reconstruction; real signals need anti-aliasing filters, and quantization adds independent error (§3.12).
8. **"A MOSFET turns on instantly at V_GS = V_T."** Subthreshold conduction is exponential, not abrupt; "threshold" is a defined convention, and subthreshold swing — not V_T itself — limits how sharply devices switch (§3.10).
9. **"Noise can be eliminated by better engineering."** Johnson and shot noise are thermodynamic/quantum floors; only their *referred* contribution can be minimized (§3.11, Part 5).
10. **"DC and AC are different physics."** AC steady state is the same Maxwell physics at a single frequency; phasors are a computational convenience, not a different phenomenon (§3.5, §4.1).

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*Part 3 defined the quantities; Part 4 develops the mathematical machinery used throughout the treatise. The treatment is deliberately selective: each topic is developed to the level needed for the physics of Parts 5–10, with proofs and full generality deferred to the domains that own them (control theory → D02/D03 for stability proofs; waveguide field solutions → D12; semiconductor statistics proofs → D20/D27; computational methods → D42). Where a topic is treated at "statement level," the precise statement and its domain of validity are given, and the deeper derivation is referenced rather than reproduced.*

## Contents of Part 4

| § | Title |
|---|-------|
| 4.1 | Complex analysis for phasors |
| 4.2 | ODEs for circuits: RC/RL/RLC |
| 4.3 | Laplace transforms: definition, properties, poles/zeros |
| 4.4 | Fourier series and Fourier transform |
| 4.5 | s-plane, stability, Nyquist criterion (statement level) |
| 4.6 | Probability and statistics for noise |
| 4.7 | Bessel functions and separation of variables (statement level) |
| 4.8 | Matrix methods: state-space, nodal/mesh |
| 4.9 | Telegrapher's equation; Smith chart as Möbius map |
| 4.10 | Semiconductor statistics: Fermi–Dirac, Poisson 1-D |
| 4.11 | Numerical methods: Newton–Raphson, SPICE companion models |
| 4.12 | Dimensional analysis in circuits |

## 4.1 Complex analysis for phasors

The complex exponential e^{jωt} = cos ωt + j sin ωt (Euler's formula, Level A) is the eigenfunction of the time-derivative operator: d/dt e^{jωt} = jω e^{jωt}. For a linear time-invariant system driven sinusoidally at ω, every quantity has the form x(t) = Re{X e^{jωt}}, and the differential equation reduces to algebraic equations in complex amplitudes. The impedance of the three passive elements follows directly:

- Resistor: V = RI → Z_R = R (real).
- Capacitor: i = C dv/dt → in phasors I = jωC V → Z_C = 1/(jωC) = −j/(ωC) (pure negative reactance; current leads voltage by 90°).
- Inductor: v = L di/dt → V = jωL I → Z_L = jωL (pure positive reactance; current lags voltage by 90°).

Series combinations add impedances (Z_eq = ΣZ_k); parallel combinations add admittances. The complex ratio Z = V/I encodes both magnitude (|Z| = √(R²+X²)) and phase (∠Z = arctan(X/R)); power factor cos φ = R/|Z| for a load. **Figure D13-4.1** (phasor diagram) shows the phasor triangle for a series RLC circuit: voltage phasors V_R = IR (in phase with I), V_L = jωLI (leading I by 90°), V_C = I/(jωC) (lagging I by 90°), with the total V = V_R + V_L + V_C; at resonance ωL = 1/(ωC), the reactive terms cancel and V is in phase with I (unity power factor). The diagram makes visible what the algebra states: the circuit's behavior is a vector sum in the complex plane, with resonance the condition of reactive cancellation.

The phasor method extends to any linear network via Kirchhoff's laws applied to complex amplitudes — mesh and nodal analysis carry over verbatim — and to periodic nonsinusoidal signals via Fourier series (each harmonic is an independent phasor problem). Its limitation is equally clear: phasors describe *steady-state sinusoidal* response only; transients require §4.2–4.3.

## 4.2 ODEs for circuits: first-order RC/RL natural response, second-order RLC, characteristic equation, damping regimes

Circuit analysis reduces to solving ordinary differential equations because the circuit elements impose linear constraints among v, i, and their derivatives. The canonical cases:

**First-order RC:** For a series RC driven by a step, v_C obeys RC·dv_C/dt + v_C = V_s. The **natural response** (source zeroed) is v_C(t) = V_0 e^{−t/τ} with time constant τ = RC; the **forced response** is the particular solution v_C = V_s. General solution: v_C(t) = V_s + (V_0−V_s)e^{−t/τ}. The time constant τ = RC has units of seconds and sets the 63.2% charging time — after one τ, v_C reaches 1−e⁻¹ ≈ 63.2% of its final value [D13-B28, Level A]. The RL dual gives τ = L/R.

**Second-order RLC:** A series RLC circuit obeys L d²q/dt² + R dq/dt + q/C = V_s, or in standard form d²v/dt² + 2αv' + ω₀²v = 0 with α = R/(2L) (damping coefficient) and ω₀ = 1/√(LC) (natural frequency). The characteristic equation r² + 2αr + ω₀² = 0 gives roots r = −α ± √(α²−ω₀²), producing three **damping regimes** [D13-B28, Level A]:

- *Underdamped* (α < ω₀): complex roots r = −α ± jω_d, ω_d = √(ω₀²−α²); oscillatory decay e^{−αt}cos(ω_d t + φ). Quality factor Q = ω₀/(2α) = ω₀L/R = (1/R)√(L/C) measures oscillation sharpness.
- *Critically damped* (α = ω₀): repeated root r = −α; fastest non-oscillatory return, v(t) = (A+Bt)e^{−αt}.
- *Overdamped* (α > ω₀): two real roots r₁,₂ = −α ± √(α²−ω₀²); sum of two exponentials, slowest mode dominates.

These three regimes — and the Q factor governing the underdamped case — are the vocabulary of every resonant circuit, filter, and oscillator; they reappear in AC steady state as resonance bandwidth (BW = ω₀/Q) and in device physics as the trade-off between speed and ringing.

## 4.3 Laplace transforms: definition, properties, circuit analysis, poles/zeros, final value theorem, transfer functions

The **Laplace transform** X(s) = ∫₀^∞ x(t)e^{−st}dt, s = σ + jω, converts linear constant-coefficient ODEs into algebraic equations in the complex frequency variable s. Key properties [D13-B28, Level A]: linearity; time differentiation d/dt ↔ sX(s) − x(0⁺); time integration ↔ X(s)/s; time shift ↔ e^{−sT}X(s); and the **convolution theorem**: L{x*y} = X(s)Y(s) — multiplication in s-domain equals convolution in time. The transform of e^{st} is 1/(s−a), so exponentials map to poles; the transform of sinusoids e^{jωt} maps to poles on the imaginary axis.

For circuit analysis, Laplace transforms replace each element by its **s-domain impedance**: Z_R = R, Z_C = 1/(sC), Z_L = sL — the phasor formulas with jω → s. Kirchhoff's laws apply unchanged, giving algebraic equations whose inverse transform yields the full time response including transients and steady state in one calculation. The **transfer function** H(s) = Y(s)/X(s) — output transform over input transform with zero initial conditions — is the complete input-output description of a linear system: its **poles** determine the natural modes and stability (§4.5), its **zeros** determine frequency-selective behavior, and H(jω) gives the AC steady-state response [D13-B28, Level A]. The **final value theorem** lim_{t→∞}x(t) = lim_{s→0}sX(s) extracts the steady-state value without full inversion — used constantly to check DC operating points.

## 4.4 Fourier series and Fourier transform

The **Fourier series** represents a periodic signal x(t) with period T as x(t) = a₀/2 + Σ[a_n cos(nω₀t) + b_n sin(nω₀t)], ω₀ = 2π/T, with coefficients given by projection integrals; equivalently in complex form x(t) = Σ c_n e^{jnω₀t}, c_n = (1/T)∫x e^{−jnω₀t}dt [D13-B51, Level A]. **Parseval's theorem** — (1/T)∫|x|²dt = Σ|c_n|² — states that total power equals the sum of harmonic powers, the energy-conservation identity underlying spectral analysis and the RMS additivity of harmonics.

The **Fourier transform** X(f) = ∫x(t)e^{−j2πft}dt extends the series to aperiodic signals, producing a continuous spectrum; the inverse x(t) = ∫X(f)e^{j2πft}df. For finite-energy signals both exist; for periodic signals the transform is a set of delta functions at harmonics (recovering the series). The **windowing** issue — truncating an infinite observation to finite length convolves the true spectrum with the window's spectrum (sinc for rectangular windows), causing spectral leakage — is the practical limitation of all real spectral measurements, mitigated by window functions (Hann, Hamming, Blackman) in Part 7c [D13-B51, Level A]. The **sampling theorem** of §2.11 follows directly: sampling at rate f_s produces spectral replicas spaced f_s apart; if f_s > 2f_max the replicas do not overlap and the original spectrum is recoverable by low-pass filtering — the condition for alias-free sampling. The **quantization SNR** result — ≈ 6.02N + 1.76 dB for N-bit quantization of a full-scale sinusoid — derives from modeling quantization error as uniform noise of variance Δ²/12, Δ the LSB step [D13-B14, Level A]. These results — spectral decomposition, sampling, quantization — are the mathematical foundation of the digital signal processing chain.

## 4.5 Fourier/Laplace connection; s-plane; stability; Nyquist criterion (statement level)

The Laplace and Fourier transforms are connected by s = σ + jω: the Fourier transform is the Laplace transform evaluated on the imaginary axis (σ = 0), X(jω) = X(s)|_{s=jω}, valid when the Laplace integral converges there — i.e., when all poles lie in the open left half-plane (LHP) for Fourier-transformable signals [D13-B28, Level A]. The **s-plane** (complex frequency plane) organizes system behavior geometrically: poles in the LHP give decaying exponentials (stable); poles on the imaginary axis give undamped oscillation (marginally stable); poles in the right half-plane (RHP) give growing exponentials (unstable). **Stability** for linear systems means all natural modes decay — equivalently all poles of H(s) in the open LHP.

The **Nyquist stability criterion** extends pole analysis to *feedback* systems where the open-loop transfer function's poles may not be directly accessible: it states that the number of clockwise encirclements of the critical point (−1, 0) by the Nyquist plot of L(jω) equals the number of RHP poles of the closed-loop system minus the number of RHP poles of the open loop [D13-B28, Level A as statement; the full proof and Nyquist-contour construction belong to control theory, D02/D03]. The criterion's practical power is that stability margins — gain margin and phase margin, the distances from the critical point — can be read from experimentally measured frequency response without knowing the system's internal poles. These stability concepts govern every feedback amplifier, oscillator, and control loop in electronics; the statement level here suffices for Parts 7c and 9, with proofs deferred.

## 4.6 Probability and statistics for noise

Electronic noise is fundamentally a *statistical* phenomenon: the measurable quantities are random processes, and circuit analysis must be supplemented by probabilistic tools [D13-B30, Level A]. A **random process** x(t) is characterized by its **mean** μ_x = E[x], **variance** σ_x² = E[(x−μ_x)²], and **autocorrelation** R_x(τ) = E[x(t)x(t+τ)] — the last measuring how quickly the process decorrelates. The **power spectral density** (PSD) S_x(f) is the Fourier transform of the autocorrelation (Wiener–Khinchin theorem): S_x(f) = ∫R_x(τ)e^{−j2πfτ}dτ, with total power ∫S_x(f)df = R_x(0) = σ_x² (for zero-mean) — the spectral decomposition of noise power [D13-B30, Level A].

**Gaussian processes** — those whose values at any set of times are jointly Gaussian-distributed — are the default noise model because thermal noise is Gaussian by the central limit theorem (many independent carrier collisions), a Gaussian process is fully characterized by its mean and PSD, and linear systems preserve Gaussianity. For Gaussian noise with PSD S_n(f) through a linear system H(f), output PSD is S_y(f) = |H(f)|²S_n(f), and output variance is ∫|H(f)|²S_n(f)df — the formula converting a resistor's white noise (S_v = 4kTR V²/Hz) into noise in finite bandwidth: σ_v² = 4kTR·B_n where B_n is the **noise-equivalent bandwidth** [D13-B30, Level A]. This machinery — autocorrelation, PSD, Gaussian statistics, noise bandwidth — is the complete toolkit for noise analysis; its application to Johnson, shot, and 1/f noise is in Part 5, and to amplifier noise figure in Part 7b.

## 4.7 Bessel functions and separation of variables for waveguide fields (statement level)

When circuit dimensions become comparable to wavelength — waveguides, resonators, antennas — the lumped/phasor description fails and fields must be solved from Maxwell's equations directly (D11/D12). The mathematical tool is **separation of variables**: assume field components factor as f(x)g(y)h(z)e^{jωt}, substitute into the wave equation ∇²E + k²E = 0, and obtain ordinary differential equations in each coordinate. In cylindrical geometries (coaxial lines, circular waveguides, optical fibers) the angular dependence produces **Bessel functions** J_n(kr), Y_n(kr), H_n(kr) as the radial solutions; in rectangular waveguides the solutions are sinusoidal standing waves with cutoff wavenumbers determined by boundary conditions [D13-B37, Level A as statement].

The physically important results are: TE/TM mode classification (transverse-electric vs transverse-magnetic, determined by which field component vanishes on the boundary); **cutoff frequency** f_c = c/(2a) for the dominant TE₁₀ mode of a rectangular waveguide of width a; and evanescent decay below cutoff (fields decay exponentially rather than propagate). Bessel functions enter through mode orthogonality and the field profiles of circular waveguides and fibers. This treatise uses these results at statement level — mode structure, cutoff, and propagation constants are quoted where needed in Part 7a; the full field derivations belong to D12.

## 4.8 Matrix methods: state-space representation, nodal/mesh matrix formulation

**Nodal analysis** (modified nodal analysis, MNA) writes KCL at each non-reference node: for linear circuits this yields **G**·**v** = **i**, where **G** is the conductance matrix (symmetric for reciprocal circuits), **v** the node-voltage vector, **i** the independent current-source vector [D13-B25, Level A]. Capacitors and inductors contribute s-dependent admittances in the frequency domain or companion-model equivalents in time domain; voltage sources are handled by constraint equations (MNA). The matrix is sparse — each element connects only its own nodes — which is why sparse solvers make large-circuit simulation practical (D42).

**Mesh analysis** is the dual: KVL around independent loops gives **R**·**i** = **v**_loop, with the resistance matrix for mesh currents. State-space representation is the time-domain generalization: choose energy-storage variables (capacitor voltages, inductor currents) as **state variables** x, write ẋ = **A**x + **B**u, y = **C**x + **D**u; the matrix **A**'s eigenvalues are the system's natural frequencies and damping — poles of the transfer function — making stability analysis an eigenvalue problem (§4.5). State-space form is essential for time-domain simulation, control design, and the connection between circuit and system theory; its use in SPICE-class simulators is treated in §4.11.

## 4.9 Transmission-line telegrapher's equation solution; Smith chart as Möbius map

The **telegrapher's equations** — ∂v/∂z = −(r + jlω)i, ∂i/∂z = −(g + jcω)v for a uniform line with per-unit-length resistance r, inductance l, conductance g, capacitance c — form a coupled first-order system whose solution is superposition of forward and backward waves: v(z) = V⁺e^{−γz} + V⁻e^{+γz}, i(z) = (V⁺/Z₀)e^{−γz} − (V⁻/Z₀)e^{+γz}, with propagation constant γ = √((r+jlω)(g+jcω)) = α + jβ and characteristic impedance Z₀ = √((r+jlω)/(g+jcω)) [D13-B37, Level A]. At microwave frequencies (r, g negligible) these reduce to γ = jβ = jω√(lc) and Z₀ = √(l/c) — real and frequency-independent, the regime where transmission-line theory is exact.

The **Smith chart** is a graphical representation of the bilinear (Möbius) transformation Γ = (Z − Z₀)/(Z + Z₀) mapping the complex impedance plane onto the unit disk: the unit circle is pure reactance, the horizontal diameter is pure resistance, and constant-|Γ| circles are constant-VSWR loci. Reflection coefficient Γ relates incident and reflected waves; VSWR = (1+|Γ|)/(1−|Γ|); return loss = −20 log₁₀|Γ| dB. The chart's power is that lossless line transformations (stubs, quarter-wave sections, impedance inverters) are circles/rotations on the chart, making matching design graphical rather than computational [D13-B37, Level A]. The Möbius-map structure — bilinear transformations preserve circles and map impedance plane to reflection plane — connects transmission-line theory to complex analysis (§4.1).

## 4.10 Semiconductor statistics: Fermi–Dirac distribution, Boltzmann approximation validity, Poisson equation in 1D

The occupation probability of an electron state at energy E is the **Fermi–Dirac distribution** f(E) = 1/(1 + e^{(E−E_F)/k_BT}) [D13-B46, Level A]. Its properties: f(E_F) = ½; f → 1 for E ≪ E_F (states deep below Fermi level occupied); f → 0 for E ≫ E_F. When E − E_F ≫ k_BT (nondegenerate semiconductor, carrier density ≪ effective density of states), f(E) ≈ e^{−(E−E_F)/k_BT} — the **Boltzmann approximation** — and carrier densities become n = N_c e^{(E_F−E_c)/k_BT}, p = N_v e^{(E_v−E_F)/k_BT}, with N_c, N_v the effective densities of states (~2.8×10¹⁹ cm⁻³ in Si at 300 K) [D13-B40, Level A]. The validity condition E_c − E_F > ~3k_BT (i.e., E_F at least ~3k_BT ≈ 78 meV below the conduction band edge at 300 K) defines the nondegenerate regime; heavily doped or degenerate semiconductors require the full Fermi–Dirac form, which is why modern devices with degenerate sources/drains need Fermi–Dirac statistics [D13-B44, Level A as device-relevant fact].

The **Poisson equation** ∇²ψ = −ρ/ε_s, with ρ = q(p − n + N_D⁺ − N_A⁻) the net charge density, governs electrostatics in the semiconductor. In 1-D depletion approximation (fully depleted region, ρ = qN constant), it integrates to parabolic potential and linear field profiles: ψ(x) = qN x²/(2ε_s), ℰ(x) = −qNx/ε_s, giving depletion width W = √(2ε_s ψ_bi/qN) and maximum field ℰ_max = qNW/ε_s = √(2qNψ_bi/ε_s) [D13-B40, Level A]. These 1-D solutions are the workhorse of junction and MOS electrostatics; the full treatment including free carriers (not just ionized dopants) requires solving Poisson self-consistently with the drift-diffusion equations — the numerical core of device simulation (§4.11, D42).

**Worked example — depletion width and field in a Si pn junction (Level A; units checked).** Consider a one-sided p⁺n junction: N_A = 10¹⁹ cm⁻³ (p⁺ side, effectively infinite) and N_D = 10¹⁶ cm⁻³ (n side), ε_s = 11.7ε₀ = 1.036×10⁻¹⁰ F/m, ψ_bi ≈ 0.8 V (typical for this doping). The depletion region lies almost entirely on the lightly doped n side:

- W ≈ √(2ε_s ψ_bi / (q N_D)) = √(2 × 1.036×10⁻¹⁰ F/m × 0.8 V / (1.602×10⁻¹⁹ C × 10²² m⁻³)).
- Numerator: 2 × 1.036×10⁻¹⁰ × 0.8 = 1.658×10⁻¹⁰ F·V/m = 1.658×10⁻¹⁰ C/m.
- Denominator: 1.602×10⁻¹⁹ × 10²² = 1.602×10³ C/m³.
- W = √(1.658×10⁻¹⁰ / 1.602×10³) = √(1.035×10⁻¹³) m² = 3.22×10⁻⁷ m = **0.32 µm**.

Unit check: F·V/m ÷ (C/m³) = (C/m)/(C/m³) = m²; √m² = m. ✓. Maximum field ℰ_max = 2ψ_bi/W = 1.6/3.22×10⁻⁷ = 4.97×10⁶ V/m ≈ **50 kV/cm** — the field at which avalanche breakdown begins in Si (~3×10⁵ V/cm for low doping, rising with doping; this junction is below breakdown). The junction capacitance per unit area C_j/A = ε_s/W = 1.036×10⁻¹⁰/3.22×10⁻⁷ = 3.22×10⁻⁴ F/m² = 32 nF/cm² — a value that sets the speed limit of junction devices. These numbers are the quantitative bridge between the abstract band picture (§3.8) and the device equations of Part 5.

## 4.11 Numerical methods intro: Newton–Raphson for nonlinear circuits, SPICE companion models (conceptual → D42)

Most electronic devices are **nonlinear**: diode I–V is exponential, MOSFET I–V is quadratic-plus-exponential, BJT transport is exponential. Circuit equations with nonlinear elements cannot be solved in closed form; they require numerical methods. The dominant approach is **Newton–Raphson iteration**: for a system of nonlinear equations f(x) = 0, iterate x_{n+1} = x_n − J(x_n)⁻¹f(x_n), where J is the Jacobian matrix of partial derivatives; convergence is quadratic near the solution [D13-B25, Level A]. For circuits, the unknowns are node voltages (MNA form), and the Jacobian is the small-signal conductance matrix — the same matrix that gives AC analysis, evaluated at the current DC operating point.

**SPICE-class simulators** (UC Berkeley, 1973) implement this via **companion models**: each nonlinear device is replaced at each time step by a linear equivalent — a conductance in parallel with a current source for diodes/transistors, computed from the device's I–V and charge equations linearized about the current solution — plus capacitive/inductive companion models (trapezoidal or backward-Euler integration). The Newton iteration solves the resulting linear circuit; convergence is declared when voltage/current changes fall below tolerance. This predict–correct–iterate loop is the engine of all modern circuit simulation, and its physics content is the device models themselves rather than the numerical method (computational details → D42) [D13-B30, Level A as method].

## 4.12 Dimensional analysis in circuits (cross-ref D04): time constants, scaling laws

**Dimensional analysis** — the systematic use of units to constrain functional relationships — is a powerful check on circuit and device formulas and a tool for deriving scaling laws. The fundamental circuit dimensions reduce to four: charge [C], mass [M] (via force), length [L], time [T]; voltage [V] = [M L² T⁻³ I⁻¹]·... more usefully, the practical set {V, A, Ω, F, H, W, s, Hz} with relations Ω = V/A, F = C/V = A·s/V, H = V·s/A, W = V·A — all derivable from {V, A, s} alone since C = A·s. Every circuit formula must be dimensionally consistent; violations signal algebraic error.

Dimensional analysis yields the **time-constant** structure of circuits: RC has units Ω·F = (V/A)(A·s/V) = s; L/R has units (V·s/A)/(V/A) = s; √(LC) has units √(H·F) = s. The natural frequency ω₀ = 1/√(LC) has units rad/s; Q = ω₀L/R is dimensionless (reactance/resistance). In device physics, dimensional analysis underlies **scaling laws**: Dennard scaling (§2.8) follows from requiring constant electric fields under dimensional scaling — voltages ∝ length, doping ∝ 1/length, time ∝ length — giving V_dd, L, t_ox, N scaling together; departures from these scalings (velocity saturation, tunneling) mark the onset of new physics (§2.12). Full methodology belongs to D04; here it serves as the consistency check on every formula in Parts 5–7.

---

*Installment 3 ends Parts 3 and 4 (complete through §4.12). Installment 4 begins Part 5 (Fundamental Laws, Principles & Equations, §5.1–5.13) and Part 6 (Theoretical Frameworks & Models, §6.1–6.9), per plan/TOC_AND_ALLOCATION.md.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Applied & Engineering Physics
CURRENT DOMAIN:        13 — Electronics and Circuit Physics
CURRENT DOCUMENT ID:   PHYS-D13
CURRENT PART:          3–4 (COMPLETE — §§3.1–3.14 and §§4.1–4.12)
CURRENT CHAPTER:       Parts 1–4 complete; Parts 5–15 pending
COMPLETED SECTIONS:    Blueprint read; D13 reconnaissance; TOC/allocation;
                       bibliography mapping; Part 1 complete (§§1.1–1.7);
                       Part 2 complete (§§2.1–2.13): prehistory through present;
                       Part 3 complete (§§3.1–3.14): charge/current/voltage/power,
                       EMF vs PD, R/G/Z/X/B, C/L/M, phasors, ports, ground,
                       band structure/Fermi level/doping/carriers/effective mass,
                       built-in potential/depletion/quasi-Fermi levels,
                       V_T/g_m/gain/Z_in/out, noise figure/SNR/dynamic range/
                       bandwidth/slew rate, sampling/quantization/aliasing,
                       terminology distinctions, misconceptions catalog;
                       Part 4 complete (§§4.1–4.12): phasor complex analysis,
                       RC/RL/RLC ODEs + damping regimes, Laplace transforms +
                       transfer functions + FVT, Fourier series/transform +
                       sampling/quantization, s-plane + stability + Nyquist
                       (statement level), probability/PSD/Gaussian noise,
                       Bessel/separation of variables (statement level),
                       state-space + nodal/mesh matrix methods, telegrapher's
                       equation + Smith chart as Möbius map, Fermi–Dirac +
                       Boltzmann validity + Poisson 1-D + worked depletion
                       example, Newton–Raphson + SPICE companion models,
                       dimensional analysis in circuits
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 (Fundamental Laws/Equations, §§5.1–5.13, ~7,000 w);
                       Part 6 (Theoretical Frameworks, §§6.1–6.9, ~5,500 w);
                       Parts 7–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~20,000 cumulative of 75,000 target (~27%)
SOURCES CONSULTED:     RECONNAISSANCE.md; TOC_AND_ALLOCATION.md; BIBLIOGRAPHY.md;
                       MASTER_DIRECTIVE.md §§5–7; STANDARDS_ADDENDUM.md;
                       Inst-01/02 continuity records; primary anchors: Johnson
                       1928 [B11], Nyquist noise/sampling 1928 [B12,B13],
                       Shannon 1948 [B14], Sah 1964 [B24], CODATA 2022 [B57];
                       textbooks: Chua–Desoer–Kuhn [B25], Hayt [B26],
                       Alexander–Sadiku [B27], Dorf–Svoboda [B28],
                       Agarwal–Lang [B29], Horowitz–Hill [B30], Sedra–Smith [B31],
                       Rabaey [B32], Razavi [B34], Pozar [B37], Collin [B38],
                       Sze–Ng [B40], Pierret [B41], Taur–Ning [B44], Tsividis [B45],
                       Kittel [B46], Lundstrom [B47,B48], Oppenheim–Schafer [B51],
                       Proakis [B52]
EQUATIONS DOCUMENTED:  i = n q v_d A (drift, worked example); ⟨p⟩ = V_rms I_rms
                       cos φ; Z = R + jX, Y = G + jB; U_E = ½CV², U_B = ½LI²;
                       phasor Z_C = 1/jωC, Z_L = jωL; RC/RL τ; RLC characteristic
                       equation + damping regimes + Q = ω₀L/R; Laplace s-domain
                       impedances + transfer function + FVT; Fourier series/
                       transform + Parseval + sampling 2f_max + quantization
                       SNR 6.02N+1.76 dB; PSD/autocorrelation/Wiener–Khinchin +
                       noise bandwidth; telegrapher's equations + γ, Z₀ + Smith
                       chart Γ = (Z−Z₀)/(Z+Z₀); Fermi–Dirac + Boltzmann validity
                       + Poisson 1-D + depletion W = √(2εψ/qN) (worked example);
                       all formally cataloged in Part 5
IMPORTANT CONCEPTS ESTABLISHED: conventional current and drift velocity;
                       EMF vs terminal voltage (Thevenin r); impedance/reactance/
                       susceptance decomposition; field-energy storage (C, L, M,
                       k ≤ 1); phasor convention (peak, e^{jωt}); port abstraction
                       + Z/Y/h/ABCD/S parameters; ground as reference node;
                       common/differential modes + CMRR; band structure/Fermi
                       level/doping/effective mass; built-in potential/depletion/
                       quasi-Fermi levels; V_T vs V_th notation collision; g_m,
                       gain, Z_in/Z_out; noise figure/SNR/dynamic range/bandwidth/
                       slew rate; sampling/quantization/aliasing; phasor math;
                       ODE natural/forced response + damping; Laplace transfer
                       functions + poles/zeros + FVT; Fourier spectral analysis +
                       windowing; s-plane stability + Nyquist criterion (statement);
                       Gaussian noise + PSD + noise bandwidth; separation of
                       variables + Bessel (statement); state-space + MNA/mesh;
                       telegrapher's equation + Smith chart Möbius map;
                       Fermi–Dirac + Boltzmann approximation validity + Poisson
                       1-D; Newton–Raphson + SPICE companion models; dimensional
                       analysis + time constants + Dennard scaling relations
CROSS-REFERENCES CREATED: D11 (EMF/KVL field origin), D12 (waveguide fields,
                       Bessel/separation of variables), D20/D27 (band theory,
                       Fermi statistics proofs), D02/D03/D04/D49 (control theory,
                       stability proofs, dimensional analysis, chaos),
                       D42 (SPICE/numerical methods detail), D15 (optoelectronics
                       boundary), D24 (quantum noise boundary)
UNRESOLVED RESEARCH QUESTIONS: 1/f noise microscopic theory (Level C/D);
                       subthreshold device physics details (Part 7b);
                       degenerate-semiconductor Fermi–Dirac effects (Level B);
                       numerical convergence issues in Newton–Raphson for
                       strongly nonlinear circuits (Level B)
KNOWN ERRORS REQUIRING REVIEW: carried from Inst-02 — Inst-01 used provisional
                       §2.5/§2.6 numbering; TOC word estimates remain optimistic
                       (Inst-01 ~4,050 vs ~8,000 planned; Inst-02 ~7,626 vs ~9,000
                       planned; Inst-03 ~7,700 vs ~10,500 planned). Part 4 topics
                       treated at statement level where proofs belong to other
                       domains (noted inline per STANDARDS_ADDENDUM S2).
EXACT NEXT GENERATION TASK: Write PHYS-D13-Inst-04.md — Part 5 (Fundamental
                       Laws, Principles & Equations, §§5.1–5.13, ~7,000 w) +
                       Part 6 (Theoretical Frameworks & Models, §§6.1–6.9,
                       ~5,500 w), per plan/TOC_AND_ALLOCATION.md. Part 5 covers
                       conservation of charge → KCL + lumped criterion;
                       Faraday → KVL; constitutive relations (Ohm, C, L, M —
                       flagged as material models not universal laws); Maxwell
                       boundary conditions as circuit interface; circuit
                       theorems (superposition, Thévenin/Norton, reciprocity,
                       max power transfer, substitution, compensation);
                       semiconductor equations (drift-diffusion J_n, Einstein
                       relation, Poisson); junction law I = I_S(e^{qV/nkT}−1);
                       MOS electrostatics V_T formula + I_D equations; BJT
                       Ebers–Moll + α/β + Gummel–Poon; noise equations
                       (4kTR, 2qI, 1/f, F); transmission-line equations
                       (Z₀, γ, Γ); sampling theorem + quantization SNR;
                       equation catalog table. Part 6 covers lumped-parameter
                       approximation derivation + validity criteria; distributed
                       framework; network theory (Z/Y/ABCD/S parameters);
                       feedback framework (return ratio, stability margins);
                       semiconductor transport frameworks (drift-diffusion,
                       thermionic, ballistic intro); device physics models
                       hierarchy; circuit simulation frameworks (MNA,
                       companion models, Newton–Raphson); scaling frameworks
                       (Dennard + breakdown + ITRS/IRDS); unified
                       energy-information transducer framing.
```
