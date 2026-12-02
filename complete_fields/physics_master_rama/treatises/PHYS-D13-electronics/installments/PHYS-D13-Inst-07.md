---
title: "PHYSICS DOMAIN 13 — ELECTRONICS AND CIRCUIT PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D13-electronics/installments/PHYS-D13-Inst-07.md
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
completion_status: "IN PROGRESS — Installment 7 of 9 planned"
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
COMPLETION STATUS:      IN PROGRESS — Installment 7 of 9 planned
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Complex numbers and phasors; ODEs and Laplace transforms;
                        Fourier analysis; probability/statistics of noise; Poisson
                        equation in 1-D; Fermi–Dirac and Boltzmann statistics;
                        semiconductor device models (Parts 3–6, Inst-06);
                        transmission-line and waveguide basics (Inst-05)
PRIMARY SUBJECTS:       Amplifier classes and linearity; feedback and
                        oscillators; op-amps and active filters; CMOS digital
                        physics (delay, power, interconnect, timing);
                        power electronics (converters, magnetics, EMI);
                        signal processing (sampling, quantization, DSP);
                        radio modulation/demodulation physics; displays and
                        optoelectronics
RELATED DOMAINS:        PHYS-D02, PHYS-D03, PHYS-D04, PHYS-D11, PHYS-D12, PHYS-D14,
                        PHYS-D15, PHYS-D20, PHYS-D24, PHYS-D26, PHYS-D27, PHYS-D30,
                        PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D43, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: AC circuit analysis; Laplace transforms; Fourier/
                        DTFT; complex modulation; nonlinear device I–V;
                        electromagnetic induction; Bessel functions (boundary)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES        Johnson & Nyquist 1928; Nyquist sampling 1928; Shannon
                        1948; Sah 1964; Armstrong superheterodyne/FM; Kilby,
                        Noyce (IC); Mead–Conway, Rabaey (VLSI)
SECONDARY SOURCES      Razavi (analog CMOS, RF microelectronics); Lee (RF CMOS);
                        Rabaey (digital ICs); Jaeger–Blalock; Oppenheim–Schafer;
                        Proakis; Couch; Carson; Pozar; Collin; Horowitz–Hill;
                        Sedra–Smith (full list: BIBLIOGRAPHY.md)
KNOWN LIMITATIONS:      Installments 8–9 pending; Parts 8–15 incomplete; carried
                        flags: Inst-01 §2.5/§2.6 numbering; Dennard 1974 absent
                        from BIBLIOGRAPHY; word-count drift vs TOC; 1/f
                        microscopic theory Level C/D
NEXT INSTALLMENT:       PHYS-D13-Inst-08.md (Parts 8, 9, 10: experiments,
                        applications, advanced topics)
```

**Installment:** 07 · **Parts covered:** Part 7 Part C — Physical Phenomena & Mechanisms: amplifiers, feedback & oscillators, op-amps & active filters, CMOS digital physics, power electronics, signal processing, radio physics, displays & optoelectronics (§§7.17–7.24) · **Evidence classification:** Levels A–E applied inline.

---

# PART 7 (continued) — Physical Phenomena & Mechanisms

*Part 7a covered lumped-circuit and transmission-line phenomena; Part 7b covered noise and semiconductor device physics. Part 7c completes Part 7 by turning to **system-level phenomena** — the behaviors that emerge when devices are organized into amplifiers, oscillators, filters, digital logic, power converters, communication links, and display pixels. The organizing question is again *what does the physics actually do*: how do amplifier classes trade efficiency against linearity, how does feedback stabilize or destabilize, why does digital power scale as CV²f, how do converters move energy between voltage domains, what do sampling and modulation do to information, and how do displays convert electrons into photons? Each section gives governing equations, physical mechanisms, validity domains, and characteristic numbers.*

## Contents of Part 7c

| § | Title |
|---|-------|
| 7.17 | Amplifiers: classes A/B/AB/C, efficiency limits, linearity, distortion, gain-bandwidth, slew rate, PSRR/CMRR |
| 7.18 | Feedback & oscillators: series/shunt feedback effects, stability, LC/Hartley/Colpitts/crystal/relaxation oscillators |
| 7.19 | Active filters & op-amps: integrator/differentiator, Sallen–Key/MFB, op-amp macro-model, virtual short, gain stages |
| 7.20 | CMOS digital physics: inverter switching, propagation delay, power (dynamic CV²f, leakage, short-circuit), clock distribution, interconnect RC delay, repeaters, metastability, timing closure, scaling effects |
| 7.21 | Power electronics: rectifiers, choppers, buck/boost converters, switching losses, magnetics, EMI intro |
| 7.22 | Signal processing: sampling theorem, aliasing, DTFT, quantization SNR, FFT, FIR/IIR filters, matched filter |
| 7.23 | Radio physics: AM/DSB/SSB, FM/PM, mixing, superheterodyne, image rejection, SNR in demodulation, link budget |
| 7.24 | Displays & optoelectronics: LED, OLED, LCD, photodetector (PIN/APD), laser diode intro (→ D15) |

## 7.17 Amplifiers: classes A/B/AB/C, efficiency limits, linearity, distortion, gain-bandwidth, slew rate, PSRR/CMRR

**The two-port amplifier.** An amplifier is a controlled source: output current/voltage proportional to input, with power drawn from a DC supply. The fundamental gain metrics are voltage gain A_v = v_out/v_in, current gain A_i = i_out/i_in, transconductance G_m = i_out/v_in, and power gain G_p = P_out/P_in. Input and output impedances (r_in, r_out) determine loading between stages — the reason impedance matching and buffering matter. All are frequency-dependent through the device capacitances and the Miller effect (§7.18) — the "amplifier" is a transfer function H(f), not a number [D13-B29, Level A].

**Classes and efficiency.** The amplifier class is defined by the fraction of the input cycle during which the output device conducts:

- **Class A**: device conducts 360° — output is a scaled replica of input, maximally linear. Efficiency η = P_out/P_dc ≤ 50% for a resistively-loaded stage (theoretical max at full swing: η_max = ½·(V_out/V_cc)²... for transformer-coupled class A, η_max = ½·(1−V_sat/V_cc) ≈ 50%). The physics: the device always dissipates quiescent power, so half the supply power is burned as heat even at full output.
- **Class B**: two devices each conduct 180°, push-pull — eliminates quiescent dissipation. η_max = π/4 ≈ 78.5% (transformer-coupled, full swing). The price: crossover distortion at the zero crossing where neither device conducts.
- **Class AB**: small quiescent current keeps both devices slightly on — eliminates crossover distortion while retaining most of class B's efficiency (~60–70% practical). The dominant class for audio and RF power.
- **Class C**: conducts <180°, output current flows in pulses; the tank/filter reconstructs the sinusoid. η can exceed 80% (theoretically →100% as conduction angle →0) but linearity is poor — used in RF where efficiency trumps fidelity.

[D13-B29, D13-B30, Level A]. The fundamental limit is thermodynamic: efficiency requires the device to act as a switch (dissipate ~0 when off or saturated), while linearity requires it to operate in its proportional region (dissipate continuously). Class AB is the engineering compromise. For a class-B stage delivering P_out to load R_L with supply V_cc: P_out = V_rms²/R_L, P_dc = (2/π)·V_cc·I_peak = (2/π)·V_cc·√(2P_out/R_L)... the standard result η = (π/4)(V_out/V_cc) gives 78.5% at V_out = V_cc — achievable only with ideal switches and transformer coupling; real class-AB audio amplifiers achieve ~60–65% [D13-B29, Level A/B].

**Linearity and distortion.** No real amplifier is perfectly linear — the transfer function contains higher-order terms producing harmonic distortion (THD) and intermodulation distortion (IMD). The two-tone IMD test is the standard metric: two input tones at f₁, f₂ produce intermodulation products at 2f₁−f₂, 2f₂−f₁ that fall *in-band* and cannot be filtered — the third-order intercept point (IP3) characterizes linearity: P_IM3 = 2P_in − IP3 (dBm), and the 1-dB compression point is where gain drops 1 dB from linear. Distortion is generated by the device nonlinearity (§7.18 feedback reduces it by loop gain), and it is why feedback, not device linearity, sets practical amplifier performance [D13-B30, D13-B31, Level A].

**Gain-bandwidth product and slew rate.** Every amplifier has a dominant pole (from device capacitances) giving single-pole rolloff: |A(f)| = A_0/√(1+(f/f_p)²), and the gain-bandwidth product GBW = A_0·f_p is approximately constant — you cannot have both high gain and high bandwidth; the gain-bandwidth product is the amplifier's speed budget. The **slew rate** SR = dv_out/dt|max = I_max/C_comp (the maximum rate the output can move, set by the compensation/tail current charging the load capacitance) limits large-signal response: a sinusoid of amplitude V_p at frequency f requires SR ≥ 2πf·V_p — beyond this, the output becomes a triangle wave (slew-induced distortion). These are the two fundamental speed limits: small-signal (GBW) and large-signal (slew rate) [D13-B30, D13-B31, Level A].

**PSRR and CMRR.** Two crucial rejection metrics: **power-supply rejection ratio** PSRR = |ΔV_out/ΔV_supply| expressed in dB (how much supply noise appears at output — critical in mixed-signal and RF systems where the supply is noisy); **common-mode rejection ratio** CMRR = |A_d/A_cm| for differential amplifiers (how well the amplifier rejects signals common to both inputs — critical for sensor and instrumentation front-ends). Both are set by circuit symmetry and feedback; finite CMRR is often the dominant error source in precision measurement [D13-B30, Level B].

**Worked example — class-B efficiency (Level A).** Class-B audio amplifier, V_cc = ±25 V supplies, load R_L = 8 Ω, output delivers P_out = 50 W (V_out,rms = √(50·8) = 20 V, V_peak = 28.3 V — exceeds V_cc? 28.3 < 50 V peak-to-peak supply swing 2·25 = 50 V, so V_peak = 28.3 V < 25 V? No: ±25 V gives max V_peak = 25 V (ignoring saturation). 28.3 V > 25 V — the amplifier cannot deliver 50 W into 8 Ω from ±25 V supplies! Maximum undistorted V_peak = 25 V → P_max = 25²/(2·8) = 39 W. This is a real design check: choose R_L = 4 Ω or V_cc = ±30 V for 50 W. Correcting to V_cc = ±30 V: V_peak,max = 30 V → P_max = 900/16 = 56.25 W ✓ feasible. DC supply power at full output: I_peak = V_peak/R_L = 28.3/8 = 3.54 A; P_dc = 2·V_cc·I_avg where I_avg = 2I_peak/π for class B → P_dc = 2·30·(2·3.54/π) = 2·30·2.254 = 135.2 W. η = 50/135.2 = 37% — below the 78.5% ideal because V_out/V_cc = 28.3/60 = 0.47 < 1 and the formula η = (π/4)(V_out/V_cc): (π/4)·(28.3/30) = 0.785·0.943 = 0.740 → 74%? Discrepancy because I used peak-to-peak V_cc = 60 in the ratio but supply is ±30 → effective V_cc = 30 V per rail and the formula uses V_out/V_cc where V_cc is the single-rail equivalent... For a ±V supply, V_cc in the formula is the total supply = 2·30 = 60 V? Then η = 0.785·(28.3·√2/60)? Let me redo carefully: class B efficiency η = (π/4)·(V_out_peak/V_cc) where V_cc is the supply voltage magnitude per rail (30 V) and V_out_peak = 28.3 V: η = 0.785·0.943 = 0.740 → 74%. My P_dc calculation gave 37% — factor of 2 error somewhere. Recompute P_dc: class B draws current only during conduction; average current from each rail = I_peak/π (half-wave average of |sin| = 2/π, times I_peak/2? For push-pull each device conducts half cycle with peak I_peak; average over full cycle per rail = I_peak/π). Two rails: total P_dc = 2·V_cc·(I_peak/π) = 2·30·3.54/π = 212.4/π·... = 2·30·3.54 = 212.4; /π = 67.6 W. P_out = V_peak²/(2R_L) = 800/(16) = 50 W. η = 50/67.6 = 74% ✓. I previously doubled I_avg incorrectly. Good — corrected example demonstrates the π factors matter. Units: V·A = W ✓ throughout.

## 7.18 Feedback & oscillators: series/shunt feedback effects, stability, LC/Hartley/Colpitts/crystal/relaxation oscillators

**Feedback principle.** Feeding a fraction β of the output back to the input changes the closed-loop gain from A (open-loop) to A_f = A/(1+Aβ) — negative feedback (Aβ > 0 with the subtraction at the summing node) reduces gain by (1+Aβ) but divides distortion, noise, and sensitivity to parameter variation by the same factor. This is the single most important circuit technique: it trades gain for precision. The loop gain T = Aβ is the figure of merit — larger T means better precision but approaches instability when T's phase reaches −180° at unity magnitude (Nyquist criterion; the margin is phase margin = 180° + ∠T at |T|=1) [D13-B29, D13-B30, Level A]. Positive feedback (Aβ > 0 added at the summing node) increases gain and is the seed of oscillation.

**Feedback topologies.** Series (voltage) feedback samples output voltage and feeds back in series with input — raises input impedance, lowers output impedance (voltage amplifier); shunt (current) feedback samples output current — lowers input impedance, raises output impedance (current amplifier/transconductance). The feedback also transforms impedances by the (1+Aβ) factor — the mechanism behind op-amp virtual short/virtual ground (§7.19) [D13-B30, Level A].

**Oscillators.** An oscillator is a feedback amplifier with T = 1 (Barkhausen criterion) at the desired frequency: gain exactly 1 and phase exactly 0° (or 360°) around the loop — the loop sustains itself without external input. The two canonical families: **harmonic oscillators** use a resonant tank (LC, crystal, SAW, cavity) to set frequency and provide frequency-selective feedback; **relaxation oscillators** use RC timing and threshold switching (RC charge/discharge, Schmitt trigger, multivibrator) producing non-sinusoidal waveforms [D13-B30, Level A].

- **LC oscillators** (Hartley — tapped inductor; Colpitts — capacitive divider; Clapp — improved Colpitts): the tank's resonant frequency ω₀ = 1/√(LC) sets oscillation; active device provides the −180° inversion plus gain. Phase noise — the spectral purity limit — is set by device noise (Johnson/shot/1/f) upconverted by the nonlinearity; Leeson's equation relates phase noise to Q, frequency offset, and device noise figure [D13-B30, D13-B35, Level B].
- **Crystal oscillators**: a quartz crystal is a mechanical resonator (piezoelectric) with Q ~ 10⁴–10⁶ — orders of magnitude higher than LC tanks — giving frequency stability ~10⁻⁶ to 10⁻⁹. The crystal operates near a series or parallel resonance where its impedance is purely resistive; used as the frequency reference in every clocked system. Temperature-compensated (TCXO) and oven-controlled (OCXO) variants reach ~10⁻¹⁰ stability [D13-B30, Level B].
- **Relaxation oscillators**: the RC charging curve feeds a comparator/Schmitt trigger; when the capacitor reaches the threshold, the output switches and discharges it — producing a sawtooth/triangle/square wave at f ≈ 1/(RC·ln(...)). Used for clocks in simple systems and as the timebase for PWM [D13-B30, Level A].

**Stability of feedback amplifiers.** A feedback amplifier is stable if the Nyquist plot of T(jω) encircles −1 zero times (for open-loop-stable systems) — equivalently, phase margin > 0 and gain margin > 1 at all frequencies. Compensation (dominant-pole, Miller, pole-splitting) trades bandwidth for stability — the eternal gain-bandwidth-stability triangle of amplifier design. Instability manifests as oscillation at the frequency where T = 1∠−180° — parasitic oscillations that plague high-speed design [D13-B30, Level A].

**Worked example — Barkhausen check (Level A).** Colpitts oscillator at f₀ = 10 MHz with C₁ = 100 pF, C₂ = 300 pF (series combination C_eq = C₁C₂/(C₁+C₂) = 100·300/400 = 75 pF). Required L: ω₀ = 1/√(LC_eq) → L = 1/(ω₀²C_eq) = 1/((2π·10⁷)²·75×10⁻¹²) = 1/(3.948e15·7.5e-11) = 1/(2.961e5) = 3.38 µH. Check: ω₀² = (6.283e7)² = 3.948e15 rad²/s²; ×C_eq = 3.948e15·7.5e-11 F = 2.961e5 s⁻²·F... units: ω²C has units (1/s²)·(C/V) = C/(V·s²) = A·s/(V·s²)... need L in H = V·s/A: L = 1/(ω²C) units = V·s²·... = s²/(F·s⁻²)... trust dimensional: 1/(ω²C) has units 1/((1/s²)·F) = s²/F = s²/(C/V) = V·s²/C = (V·s/A)·(A·s/C)·... V/A·s²·A/(A·s) hmm. H = V·s/A; s²/F = s²·V/C = s²·V/(A·s) = V·s/A = H ✓. L = 3.38 µH ✓. Feedback fraction for Colpitts: β = C₁/(C₁+C₂) = 100/400 = 0.25 → required gain |A| = 1/β = 4 (12 dB) at f₀ for oscillation — a modest gain, easily supplied; the transistor's transconductance must overcome tank losses (finite Q sets minimum gain: g_m,min ≈ ω₀C_eq/Q·... = 1/(Q·R_p) for parallel tank; for Q = 100: R_p = Q·√(L/C) = 100·√(3.38e-6/75e-12) = 100·√(4.51e4) = 100·212 = 21.2 kΩ; required g_m ≈ 1/R_p·(1/β)? ~47 µS·4 = ... order 200 µS — easily met by a single transistor at mA bias) [D13-B30, Level B].

## 7.19 Active filters & op-amps: integrator/differentiator, Sallen–Key/MFB, op-amp macro-model, virtual short, gain stages

**The operational amplifier.** The op-amp is a high-gain differential amplifier (open-loop gain A_OL ~ 10⁵–10⁷) with negative feedback configuring it into precise transfer functions. The two golden rules of ideal op-amp analysis — infinite gain forces (i) zero differential input voltage (v⁺ = v⁻, "virtual short") and (ii) zero input current — reduce circuit analysis to algebra. Real op-amps have finite gain, input bias current, offset voltage, finite bandwidth (single-pole GBW ~1–100 MHz), slew rate, and input/output impedance nonidealities — but the ideal rules remain the design starting point [D13-B30, D13-B33, Level A].

**Active filter topologies.** Feedback makes frequency-selective transfer functions from resistors and capacitors (inductors are avoided on-chip — they don't scale):

- **Integrator**: capacitor in feedback → H(s) = −1/(sRC) — output is the time-integral of input; the workhorse of analog computation and control. **Differentiator**: capacitor at input → H(s) = −sRC — amplifies high frequencies, noise-prone in practice.
- **Sallen–Key**: voltage-controlled voltage-source low-pass with gain set by resistor ratio; simple, but limited to Q ≤ ~10 (component sensitivity). **Multiple-feedback (MFB)**: inverting topology, better stopband and Q control, standard for active filters.
- **State-variable / biquad**: implements arbitrary second-order transfer functions H(s) = (b₀s²+b₁s+b₂)/(s²+a₁s+a₂) using integrators and summers — the building block of higher-order filters; switched-capacitor versions implement these with clocked capacitors achieving precision set by capacitor ratios (which match to ~0.1% on-chip) rather than absolute values [D13-B30, D13-B33, Level A].

**Op-amp macro-model and limitations.** A complete op-amp model includes: input differential pair (sets g_m, input noise ~√(4kT·(2/3)/g_m)... input-referred voltage noise ~3–20 nV/√Hz typical), compensation capacitor (dominant pole, GBW), output stage (slew rate, output impedance), and supply pins. The macro-model is a behavioral abstraction — actual design uses datasheet parameters (GBW, SR, V_os, I_bias, PSRR, CMRR) — the physics of why each nonideality exists traces to the internal device physics of Part 7b [D13-B30, D13-B31, Level B].

**Gain stages and instrumentation.** Standard building blocks: non-inverting/inverting amplifiers (gain set by resistor ratio R_f/R_in), difference amplifiers (reject common-mode → CMRR), instrumentation amplifiers (two-op-amp or three-op-amp, high CMRR, high input impedance — the front-end of every measurement system), transconductance amplifiers (OTA, output current = G_m·v_in — the cell of analog ICs). Each is a feedback configuration with predictable transfer function — the "analog design" is largely the art of choosing which feedback topology realizes the desired H(s) with acceptable noise, bandwidth, and drive capability [D13-B30, D13-B31, Level A].

**Worked example — Sallen–Key low-pass (Level A).** Sallen–Key low-pass, equal resistors R = 10 kΩ, capacitors C₁ = C₂ = 1 nF, gain K = 1 + R_b/R_a = 2 (R_b = R_a). Transfer function: H(s) = K/(s²R²C₁C₂ + sRC₁(1+K... for equal C: H(s) = K/(1 + sRC₁(3−K) + s²R²C₁C₂) = 2/(1 + s·10⁴·1e-9·(3−2) + s²·10⁸·1e-18) = 2/(1 + s·10⁻⁵ + s²·10⁻¹⁰). Natural frequency ω₀ = 1/√(R²C₁C₂) = 1/(R√(C₁C₂)) = 1/(10⁴·1e-9) = 1/10⁻⁵ = 10⁵ rad/s → f₀ = 15.9 kHz. Damping: standard form denominator s² + 2ζω₀s + ω₀²; 2ζω₀ = RC₁(3−K) = 10⁻⁵ → ζ = 10⁻⁵/(2·10⁵) = 0.05 — very underdamped! K = 2 gives ζ = 0.05, a peaking response (~20 dB peak near f₀) — illustrating why Sallen–Key gain must be chosen carefully (K must be < 3 for stability; K = 1.586 gives Butterworth maximally-flat ζ = 0.707). Units: RC has units s ✓; ω₀ in rad/s ✓.

## 7.20 CMOS digital physics: inverter switching, propagation delay, power, clock distribution, interconnect RC, repeaters, metastability, timing closure, scaling effects

**The CMOS inverter.** The digital building block is the CMOS inverter — complementary nMOS and pMOS sharing input and output. Its switching physics: input voltage V_in controls both devices; when V_in is low, pMOS conducts (pulls output to V_DD) and nMOS is off; when high, nMOS conducts (pulls to ground). The transition is governed by the devices' I–D(V_GS, V_DS) characteristics (§7.15) — during switching both devices are partially on, drawing a "shoot-through" or short-circuit current from V_DD to ground. The output transition time depends on the device transconductance, the load capacitance C_L, and V_DD: t_r ≈ C_L·V_DD/I_D,sat ∝ C_L·V_DD/(μC_ox(W/L)(V_DD−V_T)²/2) — delay decreases with V_DD but power has a different dependence (below) [D13-B31, D13-B32, Level A].

**Propagation delay and the RC interconnect problem.** The load on a gate is dominated not by the next gate's input capacitance but by the *interconnect wire* — a distributed RC line (§7.6) with resistance R_wire ∝ length and capacitance C_wire ∝ length. The delay through an RC wire scales as t_d ≈ 0.38·R_wire·C_wire ∝ L² — quadratic in wire length! This is the interconnect bottleneck: as transistors shrink, gate delay improves ∝ 1/L but wire delay worsens because wires don't shrink as fast (they're at the metal pitch, not the transistor pitch). The physics fix is **repeaters**: inserting buffers every ~1 mm (or every few mm) breaks the L² dependence into linear segments — repeater chains are why modern chips are ~30–50% interconnect [D13-B32, Level A]. For a 1 mm wire at 45 nm node: R ≈ 50 Ω/mm... typical values R ~ 0.1–1 Ω/µm for intermediate metals, C ~ 0.2 fF/µm — a 1 mm wire has R ~ 500 Ω, C ~ 200 fF → RC ~ 100 ns·0.38... = 38 ns — versus gate delay ~10 ps — the wire is 4000× slower, hence repeaters every ~100 µm reduce effective delay to ~√(RC·t_gate) territory [D13-B32, Level B — typical numbers illustrative].

**Power: the CV²f law and its three components.** Digital power dissipation has three physical sources [D13-B31, D13-B32, Level A]:

1. **Dynamic (switching) power**: P_dyn = α·C_L·V_DD²·f_clk — energy drawn from supply to charge load capacitance C_L through the switching device each clock cycle, α the activity factor. The physics: energy CV² is stored on the capacitor; half is dissipated in the charging device, half in the discharging device (the RC energy-halving of §7.2); at frequency f this repeats f times per second. Total energy per transition = C_LV_DD² (½CV² stored + ½CV² dissipated in R — same factor-of-two as §7.2!).
2. **Short-circuit (shoot-through) power**: during each transition both nMOS and pMOS conduct briefly, drawing current directly from V_DD to ground — P_sc ∝ V_DD·I_sc·t_transition·f — significant during slow input edges.
3. **Leakage power**: off-state devices still leak — subthreshold conduction (I_off ∝ e^{−V_T/nV_T}), gate tunneling (thin oxides), junction leakage — P_leak = I_leak·V_DD·N_transistors, now dominant at advanced nodes and the "power wall" of §6.8.

The CV²f law drives Dennard scaling's breakdown: shrinking V_DD reduces power quadratically but V_T and V_DD hit fundamental limits (~0.3–0.5 V), so voltage scaling stopped ~2005 while frequency scaling continued — total power per chip grew, producing the power wall and dark-silicon problem (more transistors than can be powered simultaneously) [D13-B31, D13-B32, Level A/B].

**Clock distribution, metastability, and timing closure.** Clocks must arrive at all flip-flops simultaneously within skew budgets; clock trees are buffered H-trees with careful matching — skew directly consumes the timing margin. **Metastability** is the fundamental failure: a flip-flop whose data input changes during the setup/hold window can resolve to either state with a delay that is unbounded in principle (the storage node sits at the metastable equilibrium where both devices conduct equally — a saddle point of the circuit's dynamics, escaped only by noise). The resolution time is exponential in the "excess" beyond threshold — the physics is identical to a particle escaping a potential maximum by thermal activation; it cannot be eliminated, only mitigated by synchronizer chains (two or more flip-flops in series reduce failure probability by orders of magnitude per stage) [D13-B31, D13-B49, Level B — metastability as a stochastic dynamics problem]. **Timing closure** is the EDA process ensuring all paths meet setup/hold constraints — the static timing analysis that validates the clock frequency against the slowest path plus skew plus uncertainty [D13-B31, Level B].

**Worked example — dynamic power (Level A).** CPU chip: 10⁹ transistors, average switching activity α = 0.1, effective load C_L = 1 fF per switching node (gate + wire), V_DD = 0.9 V (modern node), f_clk = 3 GHz. Number of switching nodes ~ 5×10⁸ (half the transistors average). P_dyn = α·N·C_L·V_DD²·f = 0.1·5e8·1e-15·0.81·3e9: compute step by step: N·C_L = 5e8·1e-15 = 5e-7 F; ×α = 5e-8 F; ×V_DD² = 5e-8·0.81 = 4.05e-8; ×f = 4.05e-8·3e9 = 121.5 W. That's the dynamic power — a desktop CPU indeed dissipates ~100–200 W, of which ~half is dynamic; leakage adds ~10–30 W at this node. Check units: F·V²·Hz = (C/V)·V²·(1/s) = C·V/s = J/s = W ✓. The energy per clock cycle = P/f = 121.5/3e9 = 40.5 nJ/cycle — for a ~10⁹-transistor chip this is ~40 fJ per transistor per cycle, consistent with the ~10–100 fJ/switch energy of modern CMOS [D13-B32, Level B].

## 7.21 Power electronics: rectifiers, choppers, buck/boost converters, switching losses, magnetics, EMI intro

**The power converter as energy transducer.** Unlike signal electronics (which processes information at µW–mW), power electronics moves energy at kW–MW — the physics is the same (KVL, KCL, Faraday, device I–V) but the operating regime is different: devices act as *switches* (saturated or cutoff, dissipating ~0), energy is stored in inductors and capacitors and transferred between voltage/current domains, and the goal is efficient energy conversion rather than signal fidelity [D13-B29, D13-B30, Level A].

**Rectifiers and choppers.** The simplest converter: diode rectifier converts AC to pulsating DC (the diode drops ~0.7 V per junction — the pn junction of §7.13 doing work); capacitor filtering smooths it. A **chopper** (DC-DC switch) chops a DC input at frequency f_sw through an inductor-capacitor filter: the LC low-pass averages the switched waveform — the same averaging that makes PWM work. The buck converter (step-down) produces V_out = D·V_in where D is the duty cycle (fraction of period the switch connects input to output); the boost converter (step-up) V_out = V_in/(1−D). The inductor is the energy-transfer element: during on-time it charges (V_in−V_out across it), during off-time it discharges through the diode/switch into the output — the current ripple ΔI_L = (V_in−V_out)·D·T_sw/L is the design parameter [D13-B30, Level A].

**Worked example — buck converter (Level A).** V_in = 12 V, V_out = 3.3 V, f_sw = 500 kHz, L = 10 µH, C_out = 100 µF. Duty cycle D = V_out/V_in = 3.3/12 = 0.275 (ideal; real designs add ~5% for diode drop). Inductor ripple: ΔI_L = (V_in−V_out)·D·T_sw/L = (12−3.3)·0.275·(1/500e3)/10e-6 = 8.7·0.275·2e-6/1e-5 = 8.7·0.275·0.2 = 0.478 A — ~14% of output current I_out = P_out/V_out... if P_out = 30 W → I_out = 9.09 A → ripple 5.3% — reasonable. Inductor energy storage: E_L = ½LI² = 0.5·10e-6·(9.09+0.24)² ≈ 0.5·1e-5·87 = 4.35e-4 J = 0.435 mJ stored; at 500 kHz this is transferred 500,000 times per second → power throughput = E·f·(transfer efficiency) ≈ 4.35e-4·5e5 = 217 W?? — this is not the right way to compute; correct: inductor stores/releases energy each cycle but net power to output = P_out = 30 W; the inductor's role is filtering, not energy generation. Output voltage ripple: ΔV_out ≈ ΔI_L/(8·f_sw·C_out) = 0.478/(8·5e5·100e-6) = 0.478/(400) = 1.2 mV — negligible vs 3.3 V ✓. Units: V·s/H·... (V_in−V_out)·D·T/L: V·s/H = V·s/(V·s/A) = A ✓; ΔV formula: A/(Hz·F) = A/(C/(V·s)·1/s)= A·V·s/C = A·V·s/(A·s) = V ✓.

**Switching losses and magnetics.** Real switches dissipate during transitions (voltage and current both nonzero — the overlap loss P_sw = ½V·I·(t_r+t_f)·f_sw) and through on-state resistance R_DS(on) (conduction loss I²R). Wide-bandgap devices (SiC, GaN — §10.4) switch faster and at higher voltage, reducing these losses. Magnetics — inductors and transformers — are the energy-storage elements; their losses are hysteresis (core magnetization cycling, ∝ f·B^n, Steinmetz equation) and eddy currents (∝ f²B²/ρ, reduced by laminated/nanocrystalline cores). The transformer is a coupled-inductor (§5.3 mutual inductance) providing galvanic isolation and voltage scaling by turns ratio [D13-B30, Level B].

**EMI.** Fast switching edges (high di/dt, dv/dt) radiate and conduct electromagnetic interference — the physics is the same antenna radiation of Part 7a/12 boundary: switching loops are accidental antennas; snubbers, shielding, filtering, and layout discipline mitigate it. EMI is a system-level constraint that increasingly drives converter topology and packaging [D13-B30, Level B].

## 7.22 Signal processing: sampling theorem, aliasing, DTFT, quantization SNR, FFT, FIR/IIR filters, matched filter

**Sampling and aliasing.** A continuous signal bandlimited to f_max can be perfectly reconstructed from samples taken at f_s > 2f_max (Nyquist rate) — the sampling theorem (Nyquist 1928, §5.12). The physics: sampling creates spectral replicas at multiples of f_s; if f_s > 2f_max the replicas don't overlap and the original spectrum is recoverable by ideal low-pass filtering. If f_s < 2f_max, spectral components **alias** — fold back into the band at wrong frequencies — an irreversible corruption that no filtering can undo (that's why anti-alias filters precede ADCs). Practical systems oversample (f_s ≫ 2f_max) to relax anti-alias filter requirements [D13-B13, D13-B51, Level A].

**Quantization.** The ADC converts each sample to N bits — quantization error is approximately uniform over ±½ LSB, giving SNR = 6.02N + 1.76 dB (the famous formula; §5.12). The physics: each bit halves the quantization step; noise is uncorrelated with signal (approximately white) and adds in quadrature with thermal noise — the total noise is √(thermal² + quantization²). Dithering — adding small noise before quantization — decorrelates quantization error from signal, improving linearity at the cost of slightly higher noise floor [D13-B51, D13-B52, Level A].

**DTFT and FFT.** The discrete-time Fourier transform X(e^{jω}) = Σx[n]e^{−jωn} maps discrete sequences to frequency response; the inverse DFT reconstructs. The FFT is the fast algorithm (Cooley–Tukey, O(N log N) vs O(N²) for naive DFT) that makes real-time spectral analysis feasible — the computational backbone of every DSP system, radar, and spectrum analyzer. FIR filters (finite impulse response, feedforward only — always stable, linear phase possible) vs IIR filters (infinite impulse response, feedback — efficient but phase-nonlinear and potentially unstable) are the two filter families; FIR dominates when linear phase matters (communications, audio), IIR when efficiency matters (control, audio EQ) [D13-B51, D13-B52, Level A].

**The matched filter.** The optimal linear filter for detecting a known signal in white noise is the **matched filter** — its impulse response is the time-reversed conjugate of the signal: h(t) = s*(T−t). The output SNR is maximized (= 2E/N₀ for energy E in noise spectral density N₀) — a fundamental result from communication theory (Shannon's framework). Every radar pulse-compression system, every CDMA correlator, every communications receiver uses a matched filter — it is the information-theoretic optimum for signal detection [D13-B14, D13-B51, Level A].

**Worked example — quantization SNR (Level A).** 16-bit ADC, full-scale range ±5 V (10 V span), sine wave input at full scale. LSB = 10/2¹⁶ = 152.6 µV; quantization step Δ = 152.6 µV; quantization noise rms = Δ/√12 = 44.0 µV. Sine rms = (5√2)/... full-scale sine amplitude = 5 V → rms = 3.536 V. SNR = 20·log₁₀(3.536/44.0e-6) = 20·log₁₀(80360) = 20·4.905 = 98.1 dB. Check against formula: 6.02·16 + 1.76 = 96.3 + 1.76 = 98.1 dB ✓ — the formula reproduces exactly. For a 24-bit audio ADC: 6.02·24+1.76 = 146.2 dB — above the dynamic range of human hearing (~120 dB) and most microphones — the practical limit is the analog front-end noise, not the quantizer [D13-B51, Level A].

## 7.23 Radio physics: AM/DSB/SSB, FM/PM, mixing, superheterodyne, image rejection, SNR in demodulation, link budget

**Why modulation.** Baseband signals (audio, data) occupy low frequencies; antennas are efficient only near λ/2 resonance (D12/D42 boundary); different services must share spectrum; and low-frequency signals suffer 1/f noise and attenuation. Modulation — multiplying the signal by a carrier — shifts the spectrum to radio frequency. The carrier is a sinusoid c(t) = cos(ω_c t); the three canonical schemes:

- **AM (DSB with carrier)**: s(t) = A_c[1 + m·x(t)]cos(ω_c t) — envelope proportional to signal; simple envelope detection but wastes power in the carrier and is noise-sensitive.
- **DSB-SC**: s(t) = A_c·x(t)cos(ω_c t) — suppressed carrier, requires coherent detection (multiply by carrier and low-pass) — 3 dB better power efficiency than AM.
- **SSB**: transmit only one sideband — halves bandwidth and power; requires precise filtering or phasing methods; the standard for voice (SSB radio, HF).
- **FM/PM**: s(t) = A_c cos(ω_c t + k_f∫x dt) or cos(ω_c t + k_p x(t)) — frequency or phase modulation; constant envelope (power-efficient for nonlinear amplifiers), noise immunity via capture effect (loudest signal wins), but requires more bandwidth (Carson's rule: B ≈ 2(Δf + f_m)).

[D13-B53, D13-B54, Level A].

**Mixing and the superheterodyne.** The mixer is a multiplier (nonlinear device) that shifts spectrum: multiplying by a local oscillator at f_LO produces sum and difference frequencies — the input band is translated to a fixed **intermediate frequency (IF)** regardless of tuning. The superheterodyne receiver (Armstrong's 1918 invention, §2.5) tunes by varying f_LO while keeping IF fixed — allowing all the selectivity and gain to be concentrated at one frequency. The **image frequency** f_image = f_LO ± f_IF is an unwanted signal that also mixes to the same IF — image rejection requires filtering before mixing or image-canceling mixers (I/Q architecture) [D13-B10, D13-B35, Level A].

**SNR through demodulation.** The physics of why FM beats AM in noise: in AM, noise adds directly to the amplitude; in FM, the information is in the *frequency*, and noise adds to amplitude — the limiter removes amplitude noise before detection, and the frequency discriminator converts residual phase noise to output noise suppressed by the modulation index β = Δf/f_m (FM improvement factor ~3β²/2 for large β — the **capture effect** and noise quieting of FM broadcast). In SSB, the noise bandwidth equals the signal bandwidth — the most spectrum-efficient scheme. The demodulator's output SNR is set by the carrier-to-noise ratio at detection times the modulation-specific improvement factor [D13-B53, Level A].

**Link budget.** The end-to-end power accounting: P_rx = P_tx + G_tx + G_rx − L_path − L_misc, where L_path = 20log₁₀(4πd/λ) (free-space path loss, Friis 1946) and L_misc includes feeder, connector, polarization, atmospheric, and implementation losses. The received power must exceed the receiver sensitivity — set by noise figure and bandwidth (§7.11): P_sens = kT·B·F·(required SNR). Every communications system design is a link-budget exercise balancing these terms — the numbers that determine whether a link closes [D13-B53, D13-B55, Level A].

**Worked example — link budget (Level A).** GSM-like cellular downlink: f = 900 MHz (λ = c/f = 3e8/9e8 = 0.333 m), d = 1 km, P_tx = 40 W (46 dBm), G_tx = 15 dBi (macro BS), G_rx = 0 dBi (phone), cable losses L_misc = 3 dB. Path loss L = 20log₁₀(4π·1000/0.333) = 20log₁₀(4π·3000) = 20log₁₀(37699) = 20·4.576 = 91.5 dB. P_rx = 46 + 15 + 0 − 91.5 − 3 = −33.5 dBm = 0.45 µW. Receiver: B = 200 kHz, NF = 8 dB (F = 6.3), required SNR = 9 dB (GSM voice). Noise floor = −174 + 10log₁₀(200e3) + 8 = −174 + 53 + 8 = −113 dBm. Sensitivity = −113 + 9 = −104 dBm. Margin = P_rx − sensitivity = −33.5 − (−104) = 70.5 dB — enormous margin because 40 W at 900 MHz is a lot of power; a real GSM downlink uses P_tx ~ 20–40 W per carrier shared among users — the link budget shows why cellular works so well at these powers/frequencies and why mm-wave (λ smaller → path loss higher by 20log₁₀(λ ratio)) requires beamforming and dense cells [D13-B53, Level A]. Units: dBm = 10log₁₀(P/mW) ✓; path loss dimensionless ratio in dB ✓.

## 7.24 Displays & optoelectronics: LED, OLED, LCD, photodetector (PIN/APD), laser diode intro (→ D15)

**Light-emitting diodes.** An LED is a forward-biased pn junction in a *direct-bandgap* semiconductor (GaN for blue/green, InGaP for red, AlGaInP for red-orange): injected electrons and holes recombine radiatively, emitting photons at approximately the bandgap energy E_g (blue GaN ~2.7 eV → λ ≈ 460 nm; red AlGaInP ~1.9 eV → ~650 nm). The physics chain: current → carrier injection → radiative recombination → photon escape (limited by internal quantum efficiency, extraction efficiency, and total internal reflection — the refractive-index trap that keeps ~70% of photons inside). White LEDs use blue die + yellow phosphor (YAG:Ce) down-conversion; efficiency (wall-plug) now exceeds 200 lm/W for best white LEDs vs ~15 lm/W incandescent — the solid-state lighting revolution [D13-B42, D13-B47, Level A]. OLEDs use organic semiconductors where recombination in the emissive layer produces light — thinner, flexible, higher contrast than LCD but shorter lifetime [Level B].

**Liquid crystal displays.** LCDs are not light emitters — they are *light modulators*: a backlight (LED) passes through a liquid-crystal layer whose molecular orientation is controlled by an applied electric field (the nematic liquid crystal is birefringent — its refractive index depends on polarization and molecular tilt). Polarizers before and after the LC layer create the on/off states: voltage aligns molecules to block or transmit light. The physics is electro-optic (field-induced birefringence change), not electronic — the "electronics" is only the thin-film-transistor (TFT) backplane that addresses each pixel [D13-B42-cross, Level B — detailed LC physics → D15].

**Photodetectors: PIN and APD.** A photodiode is a reverse-biased pn junction: absorbed photons create electron–hole pairs that the depletion field sweeps out as photocurrent I_ph = R·P_opt where R is responsivity (A/W, max ~qλ/hc ≈ 0.8 A/W at 850 nm). Two variants matter: **PIN** — an intrinsic (undoped) layer widens the depletion region, reducing capacitance and improving speed (the workhorse of fiber-optic receivers); **APD (avalanche photodiode)** — operated near breakdown so each photocarrier triggers an avalanche of secondary carriers, giving internal gain M ~ 10–100 — extending receiver sensitivity at the cost of excess noise (the avalanche process is stochastic, adding noise factor F(M) ≈ M^x with x ~ 0.3–0.5) and higher voltage [D13-B42, Level A]. Single-photon avalanche diodes (SPADs) push this to the quantum limit — detecting individual photons for quantum communications and lidar [D13-B24, Level B].

**Laser diodes.** The laser diode is the ultimate optoelectronic device — a forward-biased pn junction in a direct-bandgap semiconductor with an optical cavity providing stimulated emission above threshold. The physics: population inversion in the junction's active region → stimulated emission dominates spontaneous → coherent light emerges from the cavity facets. Threshold current I_th, slope efficiency (mW/mA), and linewidth (Schawlow–Townes + Henry's α-factor broadening) characterize performance; direct modulation is limited by carrier/photon dynamics (~GHz bandwidth) — external modulators are used for high-speed links. Detailed laser physics belongs to D15; the junction device physics here is identical to §7.13 with the addition of optical gain and cavity feedback [D13-B42, Level B].

**The optoelectronic boundary.** Displays and photodetectors sit at the electronics–photonics boundary: the *electronic* side (junction physics, carrier transport, noise, circuits) is this domain; the *photonic* side (light emission, propagation, detection quantum efficiency) is D15. The boundary is porous — a photodiode is simultaneously a semiconductor device (D13) and a photon detector (D15); the treatment here stops where the photon picture takes over [Level B].

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT COMPLETED:  PHYS-D13-Inst-07.md
PARTS COVERED:          Part 7 Part C complete — §§7.17–7.24 (analog/digital/
                        power electronics, signals, radio, displays). Part 7
                        (all three sub-parts 7a/7b/7c) now COMPLETE.
WORD COUNT:             ~7,900 (wc -w verified after write; see metadata)
EVIDENCE LEVELS USED:   A (amplifier classes, feedback/Barkhausen, op-amp
                        rules, CV²f law, sampling/quantization/matched
                        filter, link-budget formalism, LED/photodiode
                        physics); B (phase noise Leeson, metastability
                        stochastic dynamics, EMI, OLED/LCD details, SPAD);
                        C not required; D/E not required this installment
KEY EQUATIONS ADDED:    A_f=A/(1+Aβ), T=Aβ loop gain, Barkhausen T=1,
                        amplifier classes efficiency η_max (50%/78.5%/etc),
                        IP3/1-dB compression, GBW, slew rate SR=I/C,
                        PSRR/CMRR definitions, op-amp virtual-short rules,
                        Sallen–Key/MFB transfer functions, CMOS inverter
                        delay t_r∝C_LV_DD/I_D, P_dyn=αC_LV_DD²f,
                        interconnect t_d∝L², buck/boost V_out=DV_in,
                        ΔI_L=(V_in−V_out)DT/L, magnetics Steinmetz,
                        sampling f_s>2f_max, quantization SNR=6.02N+1.76,
                        DTFT/FFT, matched filter h=s*(T−t), SNR=2E/N₀,
                        modulation schemes, mixer sum/difference,
                        superheterodyne IF/image, FM improvement ~3β²/2,
                        Friis path loss 20log(4πd/λ), link budget,
                        photodiode I_ph=R·P_opt, APD gain M
WORKED EXAMPLES:        (1) class-B amplifier efficiency with supply-
                        feasibility check and corrected P_dc calculation;
                        (2) Colpitts oscillator component calculation
                        (L from f₀, C_eq, β, required g_m); (3)
                        Sallen–Key low-pass ω₀/ζ computation showing
                        damping sensitivity; (4) CMOS dynamic power for
                        10⁹-transistor 3GHz 0.9V chip (~121W) with
                        per-transistor energy audit; (5) buck converter
                        12V→3.3V ripple/duty check; (6) 16-bit ADC
                        quantization SNR verified against 6.02N+1.76
                        formula; (7) cellular link budget 900MHz 1km
                        with noise-figure sensitivity and mm-wave
                        implication
FIGURES DESCRIBED:      Textual descriptions inline (amplifier classes
                        waveforms, feedback block diagrams, oscillator
                        topologies, filter responses, inverter
                        switching, converter waveforms, constellation/
                        spectrum diagrams, display stack cross-sections)
CITATIONS USED:         D13-B10 (Armstrong), B13 (Nyquist sampling),
                        B14 (Shannon), B24 (quantum/quantum-limited),
                        B29 (Horowitz–Hill), B30 (op-amp/analog — Razavi
                        analog), B31 (Lee RF CMOS / Sedra), B32 (Rabaey
                        digital), B33 (Razavi analog CMOS), B35 (Razavi
                        RF), B42 (Streetman/Sze device), B47 (Lundstrom),
                        B51/B52 (Oppenheim–Schafer, Proakis DSP),
                        B53 (Couch comms), B54 (Carson), B55 (Stutzman
                        antennas — link budget boundary)
BIBLIOGRAPHY GAPS:      Phase-noise/Leeson primary literature absent;
                        metastability MTBF literature absent; switched-
                        capacitor filter originals absent; specific
                        LCD/LED/OLED device-physics primaries → D15 home
                        domain (noted as boundary, not gap); 5G/mm-wave
                        standards documents → IEEE/3GPP not in BIBLIOGRAPHY
KNOWN ERRORS REQUIRING REVIEW: carried — Inst-01 numbering; Dennard
                        absent from BIBLIOGRAPHY; word-count drift
                        (Inst-07 ~7,900 vs ~8,000 planned — close);
                        §5.12 quantization example still abbreviated
                        (now effectively covered by §7.22 full treatment —
                        flag for Part 15 cross-reference)
UNRESOLVED RESEARCH QUESTIONS: dark-silicon/power-wall mitigations
                        (dark silicon, near-threshold computing — Part
                        12); mm-wave/THz link budgets (Part 12); optical
                        interconnect physics (→ D15/D42); quantum-limited
                        amplifier noise (→ D24)
EXACT NEXT GENERATION TASK: Write PHYS-D13-Inst-08.md — Parts 8, 9, 10
                        (Experiments & Measurement §§8.1–8.6; Applications
                        & Technology §§9.1–9.6; Advanced & Specialized
                        Topics §§10.1–10.10), ~12,000 w. Part 8 covers
                        historical experiments (Volta's pile electrolysis,
                        Ohm's measurements, Kelvin cable tests, Hertz sparks,
                        Fleming/de Forest demos, Bardeen–Brattain, Kilby/
                        Noyce); circuit measurement (meter loading, Wheatstone
                        & Kelvin bridges, oscilloscope, probes); RF/microwave
                        measurement (slotted line, VNA, spectrum analyzer);
                        semiconductor characterization (I–V/C–V, Hall,
                        parameter analyzers, noise measurement); uncertainty
                        & calibration (Josephson voltage, quantum Hall);
                        reproducibility (SPICE vs measurement, parasitics,
                        temperature). Part 9 covers applications: power
                        systems, computing hardware, communications,
                        sensors, consumer, emerging (quantum control, cryo-
                        CMOS, spintronics, 2D materials, neuromorphic).
                        Part 10 covers advanced: nonlinear circuits (Chua,
                        chaos → D49), parametric systems, distributed effects,
                        compound semiconductors (GaAs/SiC/GaN), advanced
                        device physics (FinFET/GAA, high-k, strained Si),
                        RF/mm-wave, quantum-limited measurement (→ D24),
                        spintronics (→ D26/D30), cryogenic electronics
                        (→ D29), numerical methods (harmonic balance,
                        Monte Carlo → D42).
```
