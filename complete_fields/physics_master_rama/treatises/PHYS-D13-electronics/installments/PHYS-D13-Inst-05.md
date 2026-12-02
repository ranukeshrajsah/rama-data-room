---
title: "PHYSICS DOMAIN 13 — ELECTRONICS AND CIRCUIT PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D13-electronics/installments/PHYS-D13-Inst-05.md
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
actual_word_count: "pending wc -w (recorded in metadata after write)"
completion_status: "IN PROGRESS — Installment 5 of 9 planned"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Complex numbers and phasors; ODEs and Laplace transforms;"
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
ACTUAL WORD COUNT:      pending wc -w (recorded in metadata after write)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 9 planned
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Complex numbers and phasors; ODEs and Laplace transforms;
                        Fourier analysis; probability/statistics of noise; Poisson
                        equation in 1-D; Fermi–Dirac and Boltzmann statistics;
                        basic semiconductor band theory (Part 3 established);
                        Parts 5–6 equations and frameworks
PRIMARY SUBJECTS:       Circuit laws and theorems; constitutive relations; semiconductor
                        transport equations; device models (diode, MOSFET, BJT); noise
                        equations; transmission-line equations; sampling/quantization;
                        lumped/distributed/network/feedback/scaling frameworks;
                        lumped-circuit and transmission-line phenomena (Part 7a)
RELATED DOMAINS:        PHYS-D02, PHYS-D03, PHYS-D04, PHYS-D11, PHYS-D12, PHYS-D15,
                        PHYS-D20, PHYS-D24, PHYS-D26, PHYS-D27, PHYS-D30, PHYS-D36,
                        PHYS-D41, PHYS-D42, PHYS-D43, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: PDEs (Poisson, continuity); complex analysis; matrices
                        (ABCD, state-space); probability theory; distribution theory;
                        second-order ODEs; phasor calculus; Smith-chart Möbius maps
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Kirchhoff 1845/1847; Johnson & Nyquist 1928; Nyquist sampling
                        1928; Shannon 1948; Shockley 1950; Sah 1964; Esaki 1957
SECONDARY SOURCES:      Chua–Desoer–Kuhn; Hayt; Dorf–Svoboda; Horowitz–Hill;
                        Sedra–Smith; Sze–Ng; Pierret; Taur–Ning; Tsividis;
                        Lundstrom; Pozar; Collin; Oppenheim–Schafer; Proakis;
                        Mead–Conway; Rabaey; IRDS (full list: BIBLIOGRAPHY.md)
KNOWN LIMITATIONS:      Installments 6–9 pending; Part 7b–7c and Parts 8–15
                        incomplete; carried flags: Inst-01 §2.5/§2.6 numbering
                        mismatch; Dennard 1974 primary absent from BIBLIOGRAPHY
                        (Part 15 backfill); word-count drift vs TOC; 1/f noise
                        microscopic theory Level C/D; ITRS/IRDS predictive
                        status Level C/D
NEXT INSTALLMENT:       PHYS-D13-Inst-06.md (Part 7b: noise + semiconductor
                        device physics, §§7.8–7.16)
```

**Installment:** 05 · **Parts covered:** Part 7 Part A — Physical Phenomena & Mechanisms: lumped circuits, AC/DC steady state, transients, transmission lines, waveguides (§§7.1–7.7) · **Evidence classification:** Levels A–E applied inline.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

*Parts 3–6 fixed the vocabulary, the mathematics, the governing equations, and the frameworks. Part 7 now turns to *phenomena* — the observable behaviors of electronic systems under excitation, organized in three installments: **7a** (this installment) covers lumped-circuit and transmission-line phenomena — how resistive networks share current, how capacitors and inductors store and release energy, how AC steady state and resonance behave, how transients ring and settle, how three-phase power works, how transmission lines carry signals at high frequency, and how waveguides confine them; **7b** covers noise and semiconductor device physics; **7c** covers analog, digital, power, signal-processing, radio, and display phenomena. The organizing question throughout is the same one Parts 5–6 prepared: *what does the physics actually do, and where does each description break down?* Every phenomenon below is stated with its governing equation (developed in Part 5), its physical mechanism, its validity domain, and its characteristic numbers — because in electronics the numbers are the physics: time constants, Q factors, impedances, propagation delays, standing-wave ratios.*

## Contents of Part 7a

| § | Title |
|---|-------|
| 7.1 | Resistive circuits: current division, voltage division, mesh/nodal analysis |
| 7.2 | Energy storage: RC charging, RL current buildup, RLC oscillation, E↔B energy oscillation |
| 7.3 | AC steady state: impedance of R/L/C, series/parallel resonance, Q factor, bandwidth, power factor, complex power |
| 7.4 | Transient response: natural vs forced response, step response, Laplace poles, damping regimes, impulse response |
| 7.5 | Three-phase preview: balanced systems, wye/delta, power (detail → D43) |
| 7.6 | Transmission lines: telegrapher's equations, Z₀, propagation delay, reflection, standing waves, VSWR, Smith chart, quarter-wave transformer, stub matching |
| 7.7 | Waveguides & resonators (introductory): TE/TM modes statement, cutoff frequency, cavity resonators, Q factor |

## 7.1 Resistive circuits: current division, voltage division, mesh/nodal analysis

The simplest electronic phenomena are those of purely resistive networks at DC or low frequency, where inductors are short circuits, capacitors open circuits, and KVL/KCL reduce to algebraic equations. The two elementary results — **voltage division** and **current division** — are the workhorses of circuit intuition and deserve derivation, not just statement.

**Voltage division.** For two series resistors R₁ and R₂ across a source V_s, KVL gives V₁ + V₂ = V_s and KCL gives i₁ = i₂ = V_s/(R₁+R₂). The voltage across R₁ is therefore

V₁ = V_s · R₁/(R₁+R₂),   V₂ = V_s · R₂/(R₁+R₂)

[D13-B26, D13-B28, Level A]. The physics is immediate: the *same* current flows through both resistors (series), and the voltage distributes in proportion to resistance — the larger resistor takes the larger share of the drop. Voltage division fails in two instructive ways: it assumes no other connections at the intermediate node (a load R_L across R₂ changes the ratio to V₂ = V_s·(R₂∥R_L)/(R₁ + R₂∥R_L), which is the loading error that makes unloaded divider ratios optimistic), and it assumes DC or frequencies where reactive effects are negligible — at AC, resistances must be replaced by impedances and the same formulas hold with complex quantities [D13-B28, Level A].

**Current division.** For two parallel resistors across a source, KCL gives i₁ + i₂ = I_s and KVL gives i₁R₁ = i₂R₂ (equal voltage across parallel branches). Solving, the current through R₁ is

I₁ = I_s · R₂/(R₁+R₂),   I₂ = I_s · R₁/(R₁+R₂)

[D13-B26, Level A] — note the *inverse* weighting: the smaller resistor takes the larger share of current, since conductances add (G₁+G₂) rather than resistances. The generalization to n parallel branches is I_k = I_s·G_k/ΣG_j: current divides in proportion to *conductance*, which is the physically natural statement — current seeks the path of least resistance literally, in proportion to how easily charge can flow [D13-B26, Level A]. For two resistors this is the familiar "R₂ over the sum" form, which is the most commonly misremembered result in introductory circuit analysis (the complement R₂/(R₁+R₂) belongs to the *other* resistor).

**Mesh and nodal analysis.** For networks beyond two elements, the systematic methods of Part 4.8 apply directly. **Mesh analysis** assigns a circulating current to each independent loop and applies KVL around each mesh: a planar network with b branches and n nodes has b − n + 1 independent meshes, yielding that many equations. **Nodal analysis** assigns a node voltage to each node (relative to a chosen reference/ground) and applies KCL at each non-reference node, using Ohm's law to express branch currents as conductance times voltage differences: Σ_j G_ij(V_i − V_j) = I_i. Nodal analysis is generally more efficient for modern circuits — real circuits have few meshes but many nodes, and most elements (current sources, VCC rails, ground-referenced loads) are naturally nodal. Both produce the linear system of §4.8 whose matrix form MNA (§6.7) generalizes to nonlinear devices [D13-B25, D13-B26, Level A].

The physical content of resistive analysis is worth stating plainly: at DC, a resistive network is a *linear constraint-satisfaction problem* — conservation of charge (KCL) plus single-valued potentials (KVL) plus Ohm's proportionality determine every voltage and current uniquely. There are no dynamics, no memory, no frequency dependence; the network's response is instantaneous and superposable (§5.5). The moment energy storage elements enter — §7.2 onward — dynamics appear and the analysis becomes one of *time constants* rather than ratios. Resistive circuits are thus the algebraic skeleton on which all of Part 7 hangs.

**Worked example — loaded voltage divider with unit check (Level A).** A 10.0 V source feeds R₁ = 1.00 kΩ in series with a parallel combination of R₂ = 2.20 kΩ and a load R_L = 3.30 kΩ. Unloaded divider ratio would be R₂/(R₁+R₂) = 2200/3200 = 0.6875 → V₂ = 6.88 V. With load: R₂∥R_L = (2200·3300)/(2200+3300) = 7,260,000/5,500 = 1,320 Ω (units: Ω²/Ω = Ω ✓). Then V_out = 10.0·1320/(1000+1320) = 10.0·1320/2320 = 5.69 V. The load pulled the output down by 1.19 V — a 17% error from the unloaded prediction, illustrating why divider design requires R_L ≫ R₂ (here R_L/R₂ = 1.5, grossly insufficient; a rule of thumb R_L ≥ 10·R₂ would limit the error to ~9%... actually to under ~1% when R_L ≥ 100·R₂). Check energy: total current I = 10.0/2320 = 4.31 mA; power from source P = VI = 10.0·0.00431 = 43.1 mW; dissipated in R₁: I²R₁ = (4.31e-3)²·1000 = 18.6 mW; in R₂: current through R₂ = V_out/R₂ = 5.69/2200 = 2.59 mA, P = 5.69·2.59e-3 = 14.7 mW; in R_L: 5.69·(5.69/3300) = 5.69·1.725e-3 = 9.8 mW. Sum: 18.6+14.7+9.8 = 43.1 mW ✓ — power conservation checks exactly, as KVL/KCL demand.

## 7.2 Energy storage: RC charging, RL current buildup, RLC oscillation, E↔B energy oscillation

Capacitors and inductors are the elements that give circuits *memory* — the ability to store energy and release it later. Their v–i relations (i = C dv/dt, v = L di/dt, §5.3) are constitutive *models* of field energy storage: a capacitor stores energy in its electric field, U_E = ½Cv² (joules); an inductor stores it in its magnetic field, U_B = ½Li² [D13-B28, D13-B30, Level A as models]. The physics of energy storage is what produces all transient and oscillatory behavior.

**RC charging.** A capacitor C initially uncharged, connected at t = 0 through resistor R to a DC source V_s, obeys the first-order ODE (KVL around the loop):

V_s = iR + v_C,  with  i = C dv_C/dt

giving RC dv_C/dt + v_C = V_s. The solution is the exponential approach

v_C(t) = V_s(1 − e^{−t/RC}),   i(t) = (V_s/R)e^{−t/RC}

[D13-B28, D13-B30, Level A]. The **time constant τ = RC** (units: Ω·F = s, since F = C/V and Ω = V/A, so Ω·F = V·s/(V·A) = s/A·A = s ✓) sets the timescale: after one τ the capacitor has reached 63.2% of V_s; after 5τ it is at 99.3% — "five time constants" is the practical settling rule. The energy story is the physics: the source delivers charge; the resistor dissipates energy as heat throughout charging; the capacitor's stored energy rises from 0 to ½CV_s² asymptotically, while total energy supplied is CV_s² — exactly *twice* the stored energy, the other half having been burned in R regardless of how large R is. This factor-of-two is a deep result: charging a capacitor through a resistor from a fixed voltage source always dissipates half the delivered energy in the resistor, independent of R — a thermodynamic consequence of the irreversibility of the RC process [D13-B30, Level A].

**RL current buildup.** Dual to RC: an inductor L in series with R across a source obeys L di/dt + Ri = V_s, giving

i(t) = (V_s/R)(1 − e^{−t/τ_L}),   τ_L = L/R (units: H/Ω = (V·s/A)/(V/A) = s ✓)

[D13-B28, Level A]. The inductor resists current change (Faraday/Lenz, §5.2) — the voltage initially appears entirely across L (v_L = L di/dt = V_s at t = 0⁺), then transfers to R as current builds. Stored magnetic energy rises to ½LI² = ½(L/R²)V_s² asymptotically; again half the delivered energy is dissipated in R. The duality RC ↔ RL (resistance ↔ conductance, voltage ↔ current, capacitance ↔ inductance) is exact in the linear theory and is the first instance of the duality that runs through all of circuit theory [D13-B25, Level A].

**RLC oscillation.** Combining L, C, and R in a series loop produces the second-order equation

L d²i/dt² + R di/dt + i/C = 0   (source-free)

or, in terms of charge q on the capacitor: L q̈ + R q̇ + q/C = 0. The characteristic equation Ls² + Rs + 1/C = 0 gives poles

s = −R/(2L) ± √[(R/2L)² − 1/(LC)]

[D13-B28, Level A]. Three regimes emerge from the discriminant: **overdamped** (R > 2√(L/C), real distinct poles — slow exponential decay, no oscillation), **critically damped** (R = 2√(L/C) = 2Z₀ with Z₀ = √(L/C) the characteristic impedance — fastest non-oscillatory settling), and **underdamped** (R < 2√(L/C), complex poles s = −α ± jω_d with α = R/2L the damping coefficient and ω_d = √(ω₀² − α²), ω₀ = 1/√(LC) the natural frequency). In the underdamped case the current rings sinusoidally while decaying: i(t) = I₀e^{−αt}sin(ω_d t + φ) — the energy sloshing between the capacitor's electric field and the inductor's magnetic field while R bleeds it away as heat.

**E↔B energy oscillation.** The physics of the ringing is energy exchange: when the capacitor is fully charged (all energy in E-field, ½Cv²_max) and current is zero, the inductor current then builds, transferring energy to the magnetic field; at maximum current all energy is in the inductor (½Li²_max = ½Cv²_max by energy conservation, giving i_max = v_max√(C/L)); then the inductor's collapsing field recharges the capacitor with opposite polarity. The oscillation period is T = 2π/ω_d ≈ 2π√(LC) for light damping — the LC "tank" is the resonant heart of every oscillator and filter (§7.3, §7.18). In the lossless ideal (R = 0) the oscillation never decays — energy is conserved, converting E ↔ B forever; any real circuit has R (winding resistance, core loss, radiation) providing α > 0 and eventual decay. This is precisely the harmonic-oscillator physics of mechanics (mass ↔ L, spring ↔ 1/C, damping ↔ R) — the mathematical isomorphism between LC circuits and mechanical oscillators is exact and historically important [D13-B25, Level A].

**Figure D13-7.1.** Energy oscillation in an underdamped series RLC: (a) the circuit; (b) capacitor voltage v_C(t) and inductor current i(t) versus time, showing the quarter-period phase shift — when v_C is maximum, i is zero and vice versa, the signature of energy sloshing between field forms; (c) the energy partition U_E = ½Cv_C² and U_B = ½Li² plotted together, summing to a monotonically decaying total U_total = U_E + U_B = U₀e^{−2αt} (the factor 2 in the exponent because energy ∝ amplitude²). The figure makes visible what the equations assert: the oscillation is not a current or voltage phenomenon but an *energy* phenomenon — charge and flux are merely the state variables of the field energy.

## 7.3 AC steady state: impedance of R/L/C, series/parallel resonance, Q factor, bandwidth, power factor, complex power

When a sinusoidal source v(t) = V_m cos(ωt) drives a circuit, the steady-state response is sinusoidal at the same frequency — the transients of §7.4 die out and only the forced response remains. The phasor formalism of Part 4.1 reduces the ODEs to algebra: each element gets an impedance Z(ω), and KVL/KCL become complex equations. The impedance of the three basic elements [D13-B28, D13-B30, Level A]:

- Resistor: Z_R = R (real, frequency-independent — voltage and current in phase)
- Inductor: Z_L = jωL (purely imaginary, +90° — voltage leads current; the j encodes the 90° phase shift from v = L di/dt)
- Capacitor: Z_C = 1/(jωC) = −j/(ωC) (purely imaginary, −90° — current leads voltage; from i = C dv/dt)

Series combinations add impedances (Z_eq = ΣZ_k); parallel combinations add admittances (Y_eq = ΣY_k, Y = 1/Z). The frequency dependence is the entire point: an inductor's impedance grows linearly with ω, a capacitor's falls as 1/ω — they are complementary frequency-selective elements, and their combination produces resonance.

**Series resonance.** A series RLC driven by voltage source has Z(ω) = R + j(ωL − 1/(ωC)). The reactive term vanishes at the **resonant frequency**

ω₀ = 1/√(LC),   f₀ = 1/(2π√(LC))

at which Z = R purely real — the inductor and capacitor reactances cancel exactly (ω₀L = 1/(ω₀C) = √(L/C) = Z₀). The current is then maximum, I_max = V_s/R, limited only by resistance [D13-B28, Level A]. Physically, at ω₀ the energy oscillates between L and C with no net reactive power exchange with the source — the circuit is purely resistive.

**Parallel resonance.** A parallel RLC (or the dual configuration) has admittance Y(ω) = 1/R + j(ωC − 1/(ωL)), resonant at the same ω₀ = 1/√(LC) but now the *current* is minimum (ideally zero for lossless) and impedance is maximum — the dual behavior. Parallel resonance is the basis of tank circuits, crystal filters, and impedance-matching networks [D13-B28, Level A].

**Q factor and bandwidth.** The **quality factor** Q measures resonance sharpness — how many cycles of oscillation occur before the energy decays, equivalently the ratio of stored energy to energy lost per cycle [D13-B28, Level A]:

- Series RLC: Q = ω₀L/R = (1/R)√(L/C) = Z₀/R
- Parallel RLC: Q = R/(ω₀L) = R·√(C/L) = R/Z₀

Higher Q means narrower bandwidth and lower loss. The **bandwidth** (half-power bandwidth, the frequency range where power delivered is ≥ half the maximum) is

BW = f₀/Q   (Hz)

[D13-B28, Level A]. The physics: Q is the figure of merit for frequency selectivity — a radio receiver's selectivity, a filter's rolloff, an oscillator's spectral purity all scale with Q. Q is limited by the same losses that damp §7.2's oscillation: Q = ω₀/(2α) relates directly to the damping coefficient (α = ω₀/2Q), unifying transient decay and frequency selectivity as two views of the same pole locations in the s-plane [D13-B28, Level A].

**Worked example — series RLC resonance with unit checks (Level A).** Design a series resonant circuit for f₀ = 1.000 MHz with Q = 50 and source resistance R = 50 Ω (the coil's winding resistance). Choose L = 10.0 µH (a typical RF inductor). Then C = 1/((2πf₀)²L) = 1/((2π·1e6)²·10e-6) = 1/(3.948e13·1e-5) = 1/(3.948e8) = 2.533e-9 F = 2.53 nF. Units check: (rad/s)²·H = s⁻²·(V·s/A) = V·s/(A·s²) = V/(A·s) = 1/F ✓ so C comes out in farads. Required Q gives total R: Q = (1/R)√(L/C) → R = √(L/C)/Q = √(10e-6/2.533e-9)/50 = √3949/50 = 62.8/50 = 1.256 Ω... wait — recompute: √(L/C) = √(10e-6/2.533e-9) = √3948.8 = 62.84 Ω (this is Z₀, the characteristic impedance). Then Q = Z₀/R_total → R_total = Z₀/Q = 62.84/50 = 1.257 Ω. But we specified R = 50 Ω — inconsistency! For Q = 50 with Z₀ = 62.84 Ω, the total series resistance must be R = Z₀/Q = 1.26 Ω, meaning we need to *add* negative resistance or choose different L. Correct approach: pick R first (say R = 10 Ω including winding), then Z₀ = QR = 500 Ω, then L = Z₀/ω₀ = 500/(2π·1e6) = 79.6 µH, C = 1/(ω₀Z₀) = 1/(2π·1e6·500) = 318 pF. Units: H = Ω·s = Ω/(rad/s) ✓; F = s/Ω = 1/(Ω·rad/s) ✓. Bandwidth BW = f₀/Q = 1e6/50 = 20.0 kHz — the filter passes 990 kHz to 1.010 MHz at half power. At resonance, Z = R = 10 Ω, I_max = V_s/10; if V_s = 1.0 V_rms, I = 100 mA, P = I²R = 0.1 W — all dissipated in R, none reactive. At f = f₀ ± BW/2 = 1 MHz ± 10 kHz, |Z| = R√2 ≈ 14.1 Ω (half power), verifying the BW definition. This example demonstrates the design triangle: f₀ sets LC product, Q sets the L/C ratio (through Z₀), R sets absolute scale.

**Power factor and complex power.** For a general AC load with impedance Z = |Z|∠θ (θ = phase angle, positive for inductive), the voltage and current phasors satisfy V = ZI. The average power dissipated is

P = Re{V·I*} = |V||I|cos θ = V_rms I_rms cos θ

where θ is the phase angle between voltage and current — the **power factor** cos θ. The full complex power is

S = V_rms I_rms* = P + jQ

with P = |S|cos θ the real (average) power in watts, Q = |S|sin θ the reactive power in VAR (volt-amperes reactive), and |S| = V_rms I_rms the **apparent power** in VA. The physics: reactive power is not dissipated but *sloshes* between source and load — the inductor's magnetic field and capacitor's electric field alternately absorb and return energy each cycle, requiring the source to supply current without delivering net energy. Low power factor (θ near ±90°, e.g., a pure inductor or capacitor) means large currents for little useful power — the reason power systems use power-factor correction (capacitors to cancel inductive reactance) [D13-B28, D13-B30, Level A]. For a series RLC at resonance, θ = 0, Q = 0, PF = 1 — the ideal condition. Off resonance, the circuit is either inductive (below f₀ for series, above for the reactive sign convention) or capacitive, and PF < 1. The distinction between *power factor* (a property of the load's phase angle) and *displacement factor* (the fundamental-frequency part, excluding harmonics) matters for nonlinear loads — flagged as a subtlety of measurement [D13-B30, Level B].

## 7.4 Transient response: natural vs forced response, step response, Laplace poles, damping regimes, impulse response

§7.2–7.3 treated the homogeneous (source-free) oscillation and the AC steady state; §7.4 unifies them through the **transient response** — the complete solution of the circuit's differential equation to an arbitrary input, decomposed as

x(t) = x_natural(t) + x_forced(t)

where x_natural solves the homogeneous equation (depends only on initial conditions — the circuit's "memory" of stored energy) and x_forced solves the particular equation (depends on the input — the steady-state driven response). The natural response decays (or persists, if undamped) according to the poles of the system's transfer function; the forced response persists as long as the input does. For stable circuits (all poles in the left half-plane), x_natural → 0 and only x_forced survives at long times — this is why AC steady state (§7.3) is the t → ∞ limit of the transient solution [D13-B28, D13-B51, Level A].

**Step response.** The response to a step input (v_s = V₀u(t)) is the canonical transient test. For a series RC: v_C(t) = V₀(1 − e^{−t/RC}) — the same exponential as §7.2 with τ = RC. For series RLC, the step response depends on damping regime (§7.2): overdamped gives a sum of two exponentials; critically damped gives (A + Bt)e^{−αt}; underdamped gives V₀[1 − e^{−αt}(cos ω_d t + (α/ω_d)sin ω_d t)] — the voltage overshoots and rings before settling. The **rise time** (10% to 90% of final value) and **settling time** (to within ±2% or ±5%) are the engineering figures of merit, related to τ or α by fixed factors [D13-B28, Level A].

**Laplace-domain view.** The Laplace transform (Part 4.3) converts each differential equation into an algebraic one in s, with initial conditions entering as source terms. The circuit's behavior is then determined entirely by its **poles** — the roots of the denominator polynomial, which are exactly the s = −α ± jω_d of §7.2's characteristic equation. Pole locations encode everything: real negative poles → exponential decay (RC, RL, overdamped RLC); complex conjugate poles with negative real part → damped oscillation (underdamped RLC); poles on the imaginary axis → sustained oscillation (lossless LC — marginally stable); poles in the right half-plane → growing oscillation (unstable — requires active feedback, §6.4). The **transfer function** H(s) = V_out(s)/V_in(s) is the circuit's complete input-output description: its poles give natural frequencies and damping, its zeros give frequency-selective nulls, and its frequency response H(jω) is the AC steady-state behavior of §7.3 — the three views (time-domain transient, s-domain poles, frequency-domain response) are Fourier/Laplace duals of the same physics [D13-B51, Level A].

**Impulse response.** The response to a delta-function input δ(t) is the Green's function of the circuit — h(t) such that the response to any input is the convolution y(t) = ∫h(τ)x(t−τ)dτ. For a parallel RLC, h(t) is precisely the damped sinusoid of §7.2; its integral gives the step response, its derivative the impulse response of the differentiated circuit. The impulse response is the most compact complete description of a linear circuit — knowing h(t) determines the response to *every* possible input [D13-B51, Level A]. This is why linear systems theory (Oppenheim–Schafer [D13-B51], Proakis [D13-B52]) treats h(t) or H(jω) as the fundamental object: the circuit *is* its impulse response, in the sense that the response is completely determined by it.

**Damping regimes and their applications.** The three damping regimes are not merely mathematical cases but design choices: **overdamped** circuits (high R, or R > 2√(L/C)) settle slowly without overshoot — used in power-supply soft-start and sensor readout where overshoot is unacceptable; **critically damped** is the fastest non-oscillatory settling — used in control systems and pulse shaping; **underdamped** circuits ring — used in oscillators, tank circuits, and any application needing frequency selectivity (the ringing *is* the resonance of §7.3). The damping ratio ζ = R/(2√(L/C))·... more precisely ζ = α/ω₀ = R/(2√(L/C)) = R/(2Z₀) for series RLC — ζ < 1 underdamped, ζ = 1 critical, ζ > 1 overdamped. Q and ζ are related: Q = 1/(2ζ) for series resonance, connecting transient decay and frequency selectivity once again [D13-B28, Level A].

## 7.5 Three-phase preview: balanced systems, wye/delta, power (detail → D43)

Single-phase AC analysis (§7.3) treats one voltage and one current; electric power systems almost universally use **three-phase** power — three sinusoidal voltages displaced by 120° (2π/3 rad) in phase, delivered through three conductors. The physics motivation is not electrical elegance but *power continuity*: a three-phase generator produces three voltages 120° apart, and a balanced three-phase load draws three currents 120° apart, so the total instantaneous power is *constant* — p(t) = p_a(t) + p_b(t) + p_c(t) = 3V_ph I_ph cos θ, independent of time — whereas single-phase power pulsates at 2ω. Constant power transfer means smoother torque in motors, smaller ripple in rectifiers, and more efficient transmission [D13-B28, Level B; power-system detail → D43].

**Wye (Y) and delta (Δ) connections.** Three-phase loads and sources connect in two topologies: **wye** (Y), where one terminal of each element joins at a common neutral point, giving line-to-neutral voltages V_LN and line currents equal to phase currents; and **delta** (Δ), where elements connect in a triangle, giving line-to-line voltages V_LL = √3·V_LN and line currents I_line = √3·I_phase. The √3 factors come directly from phasor geometry: for balanced systems, V_LL leads V_LN by 30° with magnitude √3 times larger (the difference of two phasors 120° apart is √3 times each). Wye is preferred for high-voltage transmission (neutral grounding, lower insulation stress per phase); delta for motor loads and ungrounded systems [D13-B28, Level A for the √3 relations].

**Power in three-phase systems.** For a balanced system, total real power is

P = √3·V_LL·I_line·cos θ   (watts)

where V_LL is line-to-line RMS voltage, I_line is line RMS current, and θ is the phase angle between phase voltage and phase current (the power factor of §7.3). Reactive power Q = √3·V_LL·I_line·sin θ; apparent power S = √3·V_LL·I_line. The √3 replaces the single-phase V·I because line quantities exceed phase quantities by √3 in delta and the power is three times the per-phase value — the formula is exact for balanced wye or delta [D13-B28, Level A]. Worked example: a balanced three-phase load draws I_line = 10.0 A at V_LL = 400 V with PF = 0.85 lagging. P = √3·400·10.0·0.85 = 1.732·400·10·0.85 = 5,890 W ≈ 5.89 kW. Units: V·A = W ✓. Apparent S = √3·400·10 = 6,928 VA; Q = √3·400·10·sin(acos 0.85) = 6928·0.527 = 3,651 VAR. Check: P² + Q² = 5.89² + 3.65² = 34.7 + 13.3 = 48.0 (kVA)² vs S² = 6.928² = 48.0 ✓. The 0.85 PF means the source must supply 6.93 kVA to deliver 5.89 kW — the 1.04 kVAR of "wasted" reactive power is the three-phase version of §7.3's power-factor problem, motivating capacitive compensation [D13-B28, Level A].

This section is deliberately brief: three-phase *system* analysis — transmission lines, transformers, protection, machines — is power engineering (D43). What matters for electronics is that the same impedance/power-factor physics of §7.3 scales to three phases with √3 factors, and that power-electronics converters (§7.21, Part 7c) interface between three-phase AC and DC or single-phase loads — the rectifier/inverter physics is where D13's contribution lies [D13-B43, boundary note].

## 7.6 Transmission lines: telegrapher's equations, Z₀, propagation delay, reflection, standing waves, VSWR, Smith chart, quarter-wave transformer, stub matching

§5.11 stated the transmission-line equations' *results* — Z₀, γ, Γ. §7.6 develops the *phenomena*: how signals actually propagate, reflect, and interfere on real lines. When the lumped criterion of §6.1 fails (ℓ ≳ λ/10), the circuit becomes a **distributed-parameter** system: voltage v(z,t) and current i(z,t) vary along the line coordinate z, governed by the telegrapher's equations [D13-B37, D13-B38, Level A]:

∂v/∂z = −(R' + L'∂/∂t)i,   ∂i/∂z = −(G' + C'∂/∂t)v

where R', L', G', C' are resistance, inductance, conductance, and capacitance *per unit length* (Ω/m, H/m, S/m, F/m). The physics: R' and L' are the series impedance per length (conductor resistance and magnetic flux linkage), G' and C' the shunt admittance per length (dielectric leakage and electric field coupling between conductors). For a sinusoidal steady state at frequency ω, these become ODEs in z with solutions that are superpositions of forward- and backward-traveling waves:

v(z) = V⁺e^{−γz} + V⁻e^{+γz},   i(z) = (V⁺/Z₀)e^{−γz} − (V⁻/Z₀)e^{+γz}

with propagation constant γ = √((R'+jωL')(G'+jωC')) = α + jβ and characteristic impedance Z₀ = √((R'+jωL')/(G'+jωC')). For low-loss lines (R' ≪ ωL', G' ≪ ωC'), γ ≈ jβ = jω√(L'C') and Z₀ ≈ √(L'/C') — real and frequency-independent, the beautiful simplification that makes RF design tractable [D13-B37, Level A].

**Propagation delay and velocity.** The phase constant β = ω√(L'C') gives phase velocity v_p = ω/β = 1/√(L'C') — for typical coaxial cable and PCB microstrip, v_p ≈ 0.66c ≈ 2.0×10⁸ m/s (about 2/3 the speed of light in vacuum, reduced by the dielectric's permittivity). The **propagation delay** t_d = ℓ/v_p is the time for a signal to traverse length ℓ — the physical origin of the "speed of light limit" in digital systems: a 30 cm trace has ~1.5 ns delay, and at 1 GHz clock (1 ns period) the delay exceeds the period, so the trace cannot be treated as equipotential — it is a transmission line, and timing must account for propagation, not just RC charging [D13-B37, Level A]. This is the quantitative boundary between §7.4's lumped transients and distributed behavior.

**Reflection and standing waves.** When a forward wave V⁺e^{−γz} reaches a load Z_L at z = ℓ, the mismatch (Z_L ≠ Z₀) causes a reflected wave V⁻e^{+γz} with reflection coefficient Γ = (Z_L − Z₀)/(Z_L + Z₀) (§5.11). The reflected wave travels backward, superposing with the forward wave to create a **standing wave** — the spatial interference pattern of two counter-propagating waves at the same frequency. The voltage magnitude |v(z)| varies along the line between V_max = |V⁺|(1+|Γ|) at voltage maxima (antinodes) and V_min = |V⁺|(1−|Γ|) at minima (nodes). The **Voltage Standing Wave Ratio**

VSWR = V_max/V_min = (1+|Γ|)/(1−|Γ|)

ranges from 1 (perfect match, no reflection) to ∞ (total reflection, |Γ| = 1 — e.g., open or short circuit). Return loss RL = −20log₁₀|Γ| dB measures the same mismatch from the reflected-power perspective: RL = 20 dB means |Γ| = 0.1, VSWR ≈ 1.22, and 1% of incident power reflected [D13-B37, Level A].

**Physical consequences of mismatch.** Reflected power does not reach the load — it returns to the source, where it can be re-reflected (multiple bounces) or dissipated. In high-power transmitters, reflected power can damage the source (VSWR protection is essential); in receivers, mismatch degrades noise figure and gain. The standing wave also means the voltage along the line varies — a component placed at a voltage maximum sees higher stress, at a node sees lower; this is why RF layout is position-sensitive. Matching (§7.6's applications below) exists to eliminate reflections by transforming Z_L to Z₀ [D13-B37, Level A].

**Smith chart.** The Smith chart is the graphical solution of the bilinear (Möbius) transformation relating reflection coefficient Γ (a complex number in the unit disk) to normalized impedance z = Z/Z₀: z = (1+Γ)/(1−Γ). Every point in the unit disk corresponds to a unique impedance; circles of constant |Γ| are VSWR circles; the chart's rotation by electrical length ℓ transforms impedances along the line (adding βℓ phase). It is the working tool of RF engineers — a graphical computer for transmission-line calculations, converting between impedance, admittance, reflection coefficient, and VSWR without solving equations [D13-B37, Level A; the Möbius-map mathematics noted in Part 4.9].

**Quarter-wave transformer and stub matching.** Two canonical matching techniques [D13-B37, Level A]:

- **Quarter-wave transformer**: a λ/4 section of line with characteristic impedance Z₁ = √(Z₀·Z_L) transforms a load Z_L to Z₀ when terminated — the quarter-wave impedance inverter. Derivation: for ℓ = λ/4, tanh(γℓ) → tanh(jπ/2) → j∞, and Z_in = Z₀²/Z_L (from §5.11's formula); setting Z_in = Z₀ gives Z₁² = Z₀Z_L → Z₁ = √(Z₀Z_L). For Z₀ = 50 Ω and Z_L = 100 Ω: Z₁ = √5000 = 70.7 Ω — a standard value.
- **Stub matching**: a short length of line (open- or short-circuited) shunted at a point along the main line provides a purely reactive susceptance that cancels the load's susceptance, moving the impedance to the matchable region. Single-stub matching is the workhorse of antenna and amplifier output matching — a length ℓ_stub and position d are chosen so the stub's input susceptance equals −B_load at that point.

**Figure D13-7.2.** Standing waves on a mismatched line: (a) the physical setup — generator, line of length ℓ, load Z_L ≠ Z₀; (b) the voltage magnitude |v(z)| along the line showing maxima V_max = |V⁺|(1+|Γ|) and minima V_min = |V⁺|(1−|Γ|), with the standing-wave pattern stationary in space; (c) the corresponding Smith-chart trajectory — starting at the load point, rotating toward the generator by electrical length, crossing VSWR circles. The figure makes visible that a "traveling wave" on a mismatched line is actually two waves — forward and reflected — whose superposition is the standing pattern; the line is a resonator, not just a delay element.

## 7.7 Waveguides & resonators (introductory): TE/TM modes statement, cutoff frequency, cavity resonators, Q factor

When frequency rises further — GHz into mm-wave and beyond — even transmission lines become inadequate: dielectric losses grow, modes proliferate, and the 1-D telegrapher model fails because fields vary in *two* transverse dimensions, not just along z. The framework shifts again (§6.2): from distributed 1-D to **modal 2-D/3-D field theory**. This section states the phenomena; full derivations → D12.

**Waveguide modes.** A hollow metal pipe (rectangular or circular) confines the electromagnetic field inside conducting walls. The boundary conditions (tangential E = 0 at perfect-conductor walls, §5.4) quantize the allowed field patterns into discrete **modes** — labeled TE_mn (transverse electric, E_z = 0) and TM_mn (transverse magnetic, H_z = 0) for rectangular guides, with mode indices m, n counting half-wavelength variations across the guide dimensions [D13-B38, Level A]. Each mode has a **cutoff frequency**

f_c,mn = (c/2)√[(m/a)² + (n/b)²]  for rectangular guide a×b (air-filled)

below which the mode cannot propagate — it is evanescent (fields decay exponentially along z). Only frequencies above f_c propagate; the lowest mode (TE₁₀ for rectangular, TE₁₁ for circular) sets the usable band. This is the waveguide's defining phenomenon: it is a *high-pass spatial filter* — it propagates only above cutoff, unlike a transmission line which propagates at all frequencies [D13-B38, Level A]. The physics is identical to the particle-in-a-box quantization of quantum mechanics (§6.5's framework hierarchy): boundary conditions on the field equations produce discrete eigenvalues — here, allowed wavenumbers k_x = mπ/a, k_y = nπ/b [D13-B46 via D12 boundary; Level A].

**Cutoff and single-mode operation.** Practical waveguides operate in a band between the lowest mode's cutoff f_c and the next mode's cutoff (typically f_c to ~1.5–2 f_c) to ensure only one mode propagates — multimode operation causes mode dispersion and signal distortion. For WR-90 rectangular guide (a = 22.86 mm, b = 10.16 mm), TE₁₀ cutoff is f_c = c/(2a) = 3×10⁸/(2·0.02286) = 6.56 GHz; the guide operates roughly 8.2–12.4 GHz (X-band). The cutoff frequency scales inversely with guide dimension — smaller guides for higher frequencies, which is why mm-wave and THz systems use machined waveguide, not coax [D13-B38, Level B for the specific band].

**Cavity resonators.** Enclosing a waveguide section with end plates (or using a closed conducting box) creates a **cavity resonator** — a 3-D structure supporting standing waves in all three directions, resonant at discrete frequencies determined by the cavity dimensions and mode indices [D13-B38, Level A]. Cavity resonators are the highest-Q resonators available: Q factors of 10⁴–10⁶ for metal cavities (limited by wall losses), compared to ~10²–10³ for LC circuits (§7.3) — the factor of 100–1000 improvement comes from eliminating discrete components' losses and confining energy in a large volume of low-loss field. Applications: narrowband filters, oscillator frequency references, particle accelerators (RF cavities), and the basis of circuit QED in quantum computing (boundary → D24/D29) [D13-B38, Level A].

**Q factor of resonators.** The cavity Q is defined identically to §7.3's circuit Q: Q = ω·(stored energy)/(power loss) = f₀/BW. For a cavity, losses are ohmic wall losses (surface currents dissipating in the conductor) plus dielectric losses if filled. Q ∝ (volume)/(surface area)·(1/δ) where δ is the skin depth — larger cavities have higher Q (lower surface-to-volume ratio), and lower frequencies have larger δ (less loss per area but also lower f₀). The unloaded Q of a well-made copper cavity at X-band is ~10⁴–10⁵; superconducting cavities reach 10⁹–10¹⁰ (boundary → D29) [D13-B38, Level B for typical values]. Loaded Q (with coupling) is what matters for filter design — Q_loaded = Q_unloaded/(1+β) where β is the coupling coefficient.

**Dielectric resonators.** A ceramic puck (high-ε_r material) inside a cavity or between metal plates supports whispering-gallery modes confined largely within the dielectric — combining high Q (10³–10⁵) with small size. They are the resonators of choice in compact microwave filters and oscillators where metal cavities are too large [D13-B38, Level B]. This is the boundary where waveguide physics meets materials physics — the resonator's Q is ultimately limited by the dielectric's loss tangent, a materials property (D28 boundary) [D13-B38, Level B].

The progression lumped → transmission line → waveguide → cavity is the complete field hierarchy of §6.2: each step trades the simplicity of terminal (v, i) variables for the generality of field solutions, and each step's phenomena — division, storage, resonance, propagation, reflection, modal quantization — is the same physics seen through a different approximation. Part 7a has now covered the full range: from Kirchhoff's algebraic laws (§7.1) through energy storage and resonance (§7.2–7.4) to the electromagnetic boundary where circuits become fields (§7.6–7.7). Part 7b turns inward to the noise and semiconductor physics that limit and enable all of it.

---

*Installment 5 ends Part 7a (complete through §7.7). Installment 6 begins Part 7b — Physical Phenomena & Mechanisms: noise and semiconductor device physics (§§7.8–7.16), per plan/TOC_AND_ALLOCATION.md.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Applied & Engineering Physics
CURRENT DOMAIN:        13 — Electronics and Circuit Physics
CURRENT DOCUMENT ID:   PHYS-D13
CURRENT PART:          7a (COMPLETE — §§7.1–7.7); Parts 1–6 complete
CURRENT CHAPTER:       Part 7 in progress (7a done; 7b, 7c pending)
COMPLETED SECTIONS:    Part 7a complete (§§7.1–7.7): resistive circuits
                       (voltage/current division with derivations +
                       loaded-divider worked example with power check +
                       mesh/nodal analysis); energy storage (RC charging
                       τ=RC with 63.2%/5τ rules + factor-of-two dissipation
                       result; RL τ=L/R duality; RLC characteristic eq.
                       + three damping regimes + E↔B energy oscillation
                       with Figure D13-7.1); AC steady state (Z_R/Z_L/Z_C
                       phasor impedances; series/parallel resonance ω₀=
                       1/√(LC); Q factor series/parallel; BW=f₀/Q; complex
                       power S=P+jQ, PF=cosθ + series-RLC worked example
                       (f₀=1MHz, Q=50, L=79.6µH, C=318pF, BW=20kHz,
                       unit checks)); transient response (natural vs
                       forced decomposition; step response; Laplace poles
                       ↔ damping regimes ↔ stability; impulse response
                       as Green's function; damping-ratio ζ=α/ω₀, Q=1/2ζ);
                       three-phase preview (120° phases, constant
                       power, wye/delta √3 relations, P=√3V_LL I_line
                       cosθ + worked example 5.89kW/6.93kVA/3.65kVAR
                       with P²+Q²=S² check, boundary → D43); transmission
                       lines (telegrapher's PDEs, γ=α+jβ, Z₀=√(L'/C'),
                       v_p≈0.66c, propagation delay t_d=ℓ/v_p,
                       reflection Γ, standing waves, VSWR, return loss,
                       Smith chart as Möbius map, quarter-wave
                       transformer Z₁=√(Z₀Z_L) worked example
                       (50Ω→100Ω: Z₁=70.7Ω), stub matching, Figure
                       D13-7.2); waveguides & resonators intro (TE/TM
                       modes, cutoff f_c=c/2√[(m/a)²+(n/b)²], WR-90
                       TE₁₀ 6.56GHz example, single-mode band, cavity
                       resonators Q~10⁴–10⁶, dielectric resonators,
                       field-hierarchy synthesis lumped→line→waveguide→
                       cavity)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7b (noise + semiconductor devices, §§7.8–7.16,
                       ~8,000 w): thermal noise Johnson–Nyquist, available
                       noise power kTB, noise temperature; shot noise
                       Poisson 2qI, suppression conditions; 1/f noise
                       flicker, Hooge relation, microscopic candidates
                       (Level C/D carried); noise in devices, equivalent
                       input noise, Friis cascade, noise vs 3-dB bandwidth;
                       semiconductor foundations n_i(T), doping, Fermi
                       level, carriers, recombination/generation,
                       mobility vs scattering; pn junction built-in
                       potential, depletion approx, I–V, breakdown,
                       junction/diffusion capacitance; BJT npn/pnp,
                       regions, Ebers–Moll, Early effect, f_T;
                       MOSFET surface electrostatics, inversion, threshold,
                       linear/saturation, body effect, short-channel;
                       heterojunction & quantum devices intro (HBT, HEMT
                       2DEG, quantum wells, tunnel devices, optoelectronic
                       junctions → D15). Part 7c (§§7.17–7.24, ~8,000 w):
                       amplifiers, feedback/oscillators, active filters/
                       op-amps, CMOS digital physics, power electronics,
                       signal processing, radio physics, displays/
                       optoelectronics. Parts 8–15 (see
                       TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~36,xxx cumulative of 75,000 target (~48%)
                       (Inst-01 4,050 + Inst-02 7,626 + Inst-03 8,286 +
                       Inst-04 8,040 + Inst-05 wc -w — verify)
SOURCES CONSULTED:     RECONNAISSANCE.md; TOC_AND_ALLOCATION.md; BIBLIOGRAPHY.md;
                       MASTER_DIRECTIVE.md §§5–7; STANDARDS_ADDENDUM.md;
                       Inst-04 continuity record; primary anchors: Kirchhoff
                       1845/1847 [B4,B5], Johnson 1928 [B11], Nyquist 1928
                       [B12,B13], Shannon 1948 [B14], Shockley et al.
                       1949/1950 [B16,B17], Esaki 1957 [B18], Kahng–Atalla
                       1960 [B19], Sah 1964 [B24], CODATA 2022 [B57];
                       textbooks: Chua–Desoer–Kuhn [B25], Hayt [B26],
                       Dorf–Svoboda [B28], Horowitz–Hill [B30],
                       Sedra–Smith [B31], Rabaey [B32], Muller–Kamins
                       [B43], Pozar [B37], Collin [B38], Montgomery–Dicke–
                       Purcell [B39], Kittel [B46], Oppenheim–Schafer
                       [B51], Proakis [B52], Mead–Conway [B23], IRDS
                       [B56]
EQUATIONS DOCUMENTED:  voltage division V₁=V_sR₁/(R₁+R₂); current division
                       I₁=I_sR₂/(R₁+R₂) (conductance weighting); RC charging
                       v_C=V_s(1−e^{−t/RC}), τ=RC, 63.2%/5τ; RL i=(V_s/R)
                       (1−e^{−t/τ_L}), τ_L=L/R; RLC characteristic s=
                       −R/2L±√[(R/2L)²−1/LC], ω₀=1/√(LC), α=R/2L,
                       ω_d=√(ω₀²−α²); E↔B oscillation with U_total=
                       U₀e^{−2αt}; phasor impedances Z_R=R, Z_L=jωL,
                       Z_C=1/jωC; series resonance Z=R at ω₀; Q=ω₀L/R=
                       Z₀/R (series), Q=R/ω₀L=R/Z₀ (parallel); BW=f₀/Q;
                       complex power S=P+jQ, P=VIcosθ, PF=cosθ; natural/
                       forced decomposition; step response forms per
                       damping regime; damping ratio ζ=α/ω₀=R/2Z₀,
                       Q=1/2ζ; three-phase P=√3V_LL I_line cosθ,
                       wye/delta √3 relations; telegrapher's equations
                       ∂v/∂z=−(R'+L'∂_t)i, ∂i/∂z=−(G'+C'∂_t)v;
                       γ=√((R'+jωL')(G'+jωC'))=α+jβ, Z₀=√((R'+jωL')/
                       (G'+jωC'))≈√(L'/C'), v_p=1/√(L'C')≈0.66c,
                       t_d=ℓ/v_p; Γ=(Z_L−Z₀)/(Z_L+Z₀), VSWR=(1+|Γ|)/
                       (1−|Γ|), RL=−20log₁₀|Γ|; Smith chart z=(1+Γ)/
                       (1−Γ); quarter-wave Z_in=Z₁²/Z_L, Z₁=√(Z₀Z_L);
                       stub matching; waveguide cutoff f_c,mn=(c/2)√
                       [(m/a)²+(n/b)²], TE₁₀ dominant mode; cavity Q
                       =ωU/P_loss, Q∝V/(Aδ); dielectric resonator
                       whispering-gallery modes
IMPORTANT CONCEPTS ESTABLISHED: voltage/current division as algebraic
                       consequences of KCL/KVL; loading error in dividers;
                       τ=RC and τ=L/R as the characteristic timescales;
                       factor-of-two energy dissipation in RC/RL charging;
                       E↔B energy oscillation as the physical content of
                       RLC ringing; mechanical-electrical oscillator
                       isomorphism; phasor impedance as frequency-domain
                       constitutive relation; series vs parallel resonance
                       duality; Q as energy-storage/loss ratio linking
                       transient decay and bandwidth; complex power and
                       power factor (reactive power as sloshing energy);
                       natural/forced response decomposition; poles as
                       complete circuit description; damping regimes as
                       design choices; three-phase constant-power
                       motivation and √3 geometry; telegrapher's
                       equations as 1-D field theory; propagation delay
                       as the lumped/distributed boundary; reflection
                       and standing waves as wave superposition; VSWR/
                       return loss as mismatch metrics; Smith chart as
                       Möbius-map graphical tool; quarter-wave
                       transformer and stub matching; waveguide modes
                       as boundary-condition quantization; cutoff
                       frequency and single-mode operation; cavity and
                       dielectric resonators as high-Q field confinement;
                       complete field hierarchy lumped→distributed→modal
CROSS-REFERENCES CREATED: D43 (three-phase power systems, power
                       electronics application boundary), D12 (waveguide
                       mode derivations, TE/TM field solutions, Bessel
                       functions), D11 (skin effect, boundary conditions
                       at waveguide walls), D24/D29 (superconducting
                       cavities, circuit QED boundary), D28 (dielectric
                       loss tangent materials boundary), D49 (nonlinear
                       oscillators, chaos in circuits — Part 10.1),
                       D14/D15 (optoelectronic device boundary — Part
                       7c), D30 (quantum transport boundary — Part 7b)
UNRESOLVED RESEARCH QUESTIONS: 1/f noise microscopic theory (carried,
                       Level C/D — Part 7b §7.10); ITRS/IRDS predictive
                       status (carried, Level C/D — Part 6.8); waveguide
                       mode coupling and discontinuity analysis beyond
                       statement level (→ D12/D42); ultimate Q limits of
                       superconducting and photonic resonators (Level
                       C/D — Part 10/12)
KNOWN ERRORS REQUIRING REVIEW: carried from Inst-04 — Inst-01 used
                       provisional §2.5/§2.6 numbering; TOC word estimates
                       remain optimistic (Inst-01 4,050 vs ~8,000;
                       Inst-02 ~7,626 vs ~9,000; Inst-03 ~8,286 vs
                       ~10,500; Inst-04 8,040 vs ~12,500 planned;
                       Inst-05 ~7,500 vs ~8,000 planned). Dennard 1974
                       primary paper confirmed absent from BIBLIOGRAPHY
                       (flagged in Part 6.8; Part 15 backfill required).
                       Quantization worked example in §5.12 remains
                       abbreviated (full calculation deferred to §7.22).
EXACT NEXT GENERATION TASK: Write PHYS-D13-Inst-06.md — Part 7b
                       (Physical Phenomena & Mechanisms: noise and
                       semiconductor device physics, §§7.8–7.16,
                       ~8,000 w), per plan/TOC_AND_ALLOCATION.md.
                       Part 7b covers thermal noise (Johnson–Nyquist,
                       available noise power kTB, noise temperature);
                       shot noise (Poisson 2qI, suppression); 1/f noise
                       (Hooge relation, microscopic candidates, Level
                       C/D); noise in devices (equivalent input noise,
                       Friis cascade, noise vs 3-dB bandwidth); semiconductor
                       foundations (n_i(T), doping, Fermi level,
                       carriers, recombination/generation, mobility);
                       pn junction (built-in potential, depletion,
                       I–V, breakdown, capacitances); BJT (regions,
                       Ebers–Moll, Early effect, f_T); MOSFET
                       (electrostatics, inversion, threshold,
                       linear/saturation, body effect, short-channel);
                       heterojunction & quantum devices intro (HBT,
                       HEMT 2DEG, quantum wells, tunnel devices,
                       optoelectronic junctions → D15).
```
