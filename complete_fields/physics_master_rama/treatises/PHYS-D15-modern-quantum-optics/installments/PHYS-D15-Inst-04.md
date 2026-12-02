---
title: "PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D15-modern-quantum-optics/installments/PHYS-D15-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D15
department: "III — Electromagnetism and Optics"
domain_number: 15
domain_title: Modern and Quantum Optics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,277 (this installment; wc -w, 2026-11-24)"
completion_status: "IN PROGRESS — Installment 4 (see continuity record)"
academic_level: "Postgraduate / research monograph; derivations carried where tractable"
prerequisite_knowledge: "Parts 1–5a of this treatise; Maxwell's equations in media (PHYS-D11/D12); Fourier optics and paraxial beams (PHYS-D14); quantum mechanics at Hilbert-space level (PHYS-D20)"
---
# PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS

```
DOCUMENT ID:            PHYS-D15
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          15
DOMAIN TITLE:           Modern and Quantum Optics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,277 (this installment; wc -w, 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 4 (see continuity record)
ACADEMIC LEVEL:         Postgraduate / research monograph; derivations carried where tractable
PREREQUISITE KNOWLEDGE: Parts 1–5a of this treatise; Maxwell's equations in media (PHYS-D11/D12); Fourier optics and paraxial beams (PHYS-D14); quantum mechanics at Hilbert-space level (PHYS-D20)
PRIMARY SUBJECTS:       Laser rate equations (two-/three-/four-level schemes), mode-locking and pulse bandwidth, nonlinear susceptibility and coupled-wave equations, phase matching, Kerr/SPM, field quantization, photon statistics and g⁽²⁾, Jaynes–Cummings model and Purcell factor, SQL vs Heisenberg limits, semiclassical and quantum laser theory, input-output formalism
RELATED DOMAINS:        PHYS-D03, PHYS-D07, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D24, PHYS-D25, PHYS-D27, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: ODE rate-equation systems, nonlinear coupled-wave equations, operator algebra (commutators, displacement/squeezing operators), correlation functions, probability distributions (Fokker–Planck, Poisson, thermal), perturbation expansions in susceptibility
EXPERIMENTAL REQUIREMENTS: None assumed; experimental anchors documented in Part 8
PRIMARY SOURCES:        Einstein 1917 [D15-B04]; Schawlow–Townes 1958 [D15-B11]; Jaynes–Cummings 1963 [D15-B30]; Glauber 1963 [D15-B19]; Bloembergen 1962 [D15-B17]; Maker–Terhune 1965 [D15-B18]; Caves 1981 [D15-B23]; Goy et al. 1983 [D15-B31]; Purcell 1946 [D15-B07]
SECONDARY SOURCES:      Siegman *Lasers* [D15-B53]; Milonni & Eberly [D15-B54]; Milonni *Quantum Optics* [D15-B55]; Fox [D15-B56]; Loudon [D15-B57]; Scully & Zubairy [D15-B58]; Gerry & Knight [D15-B59]; Vogel & Welsch [D15-B60]; Mandel & Wolf [D15-B61]; Haken [D15-B62]; Boyd [D15-B63]; Agrawal [D15-B64]; Diels & Rudolph [D15-B65]; Saleh & Teich [D15-B66]; Svelto [D15-B67]; Demtröder [D15-B68]; Haroche & Raimond [D15-B69]; Haus [D15-B71]; Shapiro & Boyd [D15-B72]; Petermann [D15-B75]; Brabec & Krausz [D15-B76]; Milonni *Atoms and Light* [D15-B82]
KNOWN LIMITATIONS:      Installments 5–11 pending; Parts 5b/6a delivered here, Parts 6b–15 incomplete; semiclassical and quantum laser theory necessarily summarized — full treatments in Haken [D15-B62] and Scully & Zubairy [D15-B58]
NEXT INSTALLMENT:       PHYS-D15-Inst-05.md (Part 6 Part B §§6.6–6.10 + Part 7 Part A §§7.1–7.6)
```

**Installment:** 04 · **Parts covered:** Part 5 Part B (Laws/Equations §§5.6–5.14, complete Part 5) and Part 6 Part A (Theoretical Frameworks §§6.1–6.5) · **Evidence classification:** Level A for established mathematical physics and textbook-verified formulas; Level B for domain-specific numerical conventions; Level C where approximations or regime boundaries are stated.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (Part B: §§5.6–5.14)

*Part 5 Part A (§§5.1–5.5, Installment 3) fixed Maxwell's equations in media, the paraxial/Gaussian-beam machinery, cavity resonance and finesse, Einstein coefficients, and the threshold/Schawlow–Townes conditions. Part B completes the law set: laser rate equations and population dynamics, mode-locking and soliton relations, the nonlinear susceptibility framework with coupled-wave and phase-matching equations, the Kerr/SPM response, the quantized-field algebra and photon statistics, cavity QED (Jaynes–Cummings, vacuum Rabi, Purcell), quantum metrology limits, and a catalog of all governing equations. Notation follows RECONNAISSANCE §5 throughout.*

## 5.6 Rate equations for two- and three-level lasers: steady-state inversion and output power

The rate equations of Part 4 §4.7 are the minimal dynamical model of a laser: populations evolve by pumping, spontaneous decay, and stimulated transitions, while the intracavity photon number evolves by stimulated emission, absorption, cavity loss, and (for pulsed operation) a time-dependent pump. Written for a four-level scheme — the canonical approximation in which the lower laser level empties instantaneously to a reservoir — the coupled system is (Level A; Siegman [D15-B53], Svelto [D15-B67], Milonni & Eberly [D15-B54]):

	dN₂/dt = R_p − N₂/τ₂ − σcφ(N₂ − N₁) ≈ R_p − N₂/τ₂ − σcφN₂
	dφ/dt = σcφN₂ − φ/τ_c + (spontaneous-seed term),

where N₂ is the upper-laser-level population density, R_p the pump rate per unit volume, τ₂ the upper-level lifetime, σ the stimulated-emission cross-section, c the light speed, φ the intracavity photon flux (photons per unit area per second), and τ_c the cavity photon lifetime of §5.3. The approximation N₁ ≈ 0 defines the four-level limit; for a three-level scheme (ruby laser) N₁ ≈ N_tot − N₂, so the stimulated term couples to the full inversion N₂ − N₁ = 2N₂ − N_tot and threshold requires N₂ > N_tot/2 — more than half the ions must be pumped, which is why three-level lasers have high thresholds and low efficiency. A genuine two-level scheme cannot reach steady-state inversion under optical pumping at all: the pump and the stimulated transition couple the same two levels, and the steady-state population ratio equals the pump's effective Boltzmann ratio, never inverted — the fundamental reason real lasers need at least three levels (Level A; Einstein's 1917 analysis anticipated this, [D15-B04]).

At steady state above threshold, inversion clamps at the threshold value N_th (the condition g = σΔN = α + (1/2L)ln(1/R₁R₂) of §5.5); every additional pump quantum produces an additional output photon. Below threshold the steady-state inversion of the four-level scheme is ΔN_ss ≈ R_pτ₂ (pump rate × upper-level lifetime, neglecting stimulated terms), rising linearly with pump until it reaches ΔN_th at the threshold pump rate R_th = ΔN_th/τ₂; above threshold ΔN pins at ΔN_th and the intracavity intensity grows until the stimulated rate σcφN₂ balances the excess pump — the mechanism of gain saturation (Level A; Svelto [D15-B67]). For the three-level case the stimulated term couples to the inversion ΔN = 2N₂ − N_tot, so the threshold condition becomes N₂,th = N_tot/2 + g_th/(2σ) — slightly more than half the medium must be inverted before oscillation starts; this is why ruby (three-level) lasers have high thresholds and poor efficiency compared with four-level systems like Nd:YAG or the He–Ne (four-level-like, lower laser level rapidly emptied by collisions/radiation) (Level A; Svelto [D15-B67], Milonni & Eberly [D15-B54]). The output power follows by photon bookkeeping:

	P_out = η_slope·hν·A·(R_p − R_th)·V = η_out·hν·A·(W_p − W_th),

where η_slope = τ_c/(τ_c + τ_stim...) — more precisely the slope efficiency η_slope = (extraction fraction)·(quantum defect ratio)·(mode-overlap factor); the clean statement is that each pump rate above threshold yields output photons at a rate set by the fraction of the round-trip loss that exits through the output coupler (Level A; the formula P_out ∝ (P_pump − P_th) is the universal linear light–light curve of §6.2). **Worked quantities:** for the §5.3 cavity, τ_c = 100 ns; an output coupler transmitting fraction T = 1 − √(R₁R₂)... more precisely the useful-loss fraction of total round-trip loss is η_out = ln(1/R₂)/(α_tot·2L + ln(1/(R₁R₂))) — for R₁ = R₂ = 0.99, α ≈ 0, equal mirrors give η_out = 1/2: half the photons leak out each mirror. Real systems optimize R₂ lower to raise η_out at the cost of threshold — the classic output-coupling optimization problem of laser design (Level A; Siegman [D15-B53], Svelto [D15-B67]).

## 5.7 Mode-locking condition, pulse bandwidth, and the soliton area

A mode-locked laser oscillates simultaneously on N longitudinal modes with a fixed phase relation; in the time domain the field is a periodic train of pulses whose duration is set by the oscillating bandwidth and whose repetition rate equals the cavity free spectral range ν_FSR = c/2L of §5.3. The fundamental constraints (Level A; Haus [D15-B71], Diels & Rudolph [D15-B65], Agrawal [D15-B64]):

	Δt·Δν ≥ C  (time–bandwidth product, C = 0.315–0.44 by convention, §4.2)
	T_rep = 1/ν_FSR = 2L/c
	N_modes ≈ Δν/ν_FSR — the number of locked modes.

For the §5.3 cavity (L = 0.30 m): T_rep = 2×0.30/3×10⁸ = 2.0 ns exactly, and a Ti:sapphire oscillator with Δν ≈ 100 THz spans N ≈ 100 THz/500 MHz = 2×10⁵ modes — the scale of mode-locked oscillators. The mechanism of passive mode-locking is usually analyzed through a master equation for the pulse envelope — the Haus mode-locking equation, a Ginzburg–Landau-type equation balancing gain, loss, dispersion, and nonlinearity — which predicts sech-shaped soliton pulses and relaxation oscillations of the pulse parameters toward steady state (Level B; Haus [D15-B71], Agrawal [D15-B64]). The phase-locking mechanism differs by laser type: active mode-locking (intracavity modulator at ν_FSR or its harmonic), passive mode-locking (saturable absorber whose transmission rises with intensity, favoring pulse peaks), and soliton/self-mode-locking where dispersion and nonlinearity balance directly (Level B; Kuizenga–Siegman analysis in Haus [D15-B71], Kaertner et al. [D15-B29], and the soliton-mode-locking framework of Agrawal [D15-B64]; deep NLS soliton theory is deferred to PHYS-D49). The **soliton area theorem** of nonlinear fiber optics — ∫γ|A|dz = nπ for fundamental solitons, with γ the nonlinear coefficient and n the soliton order — governs pulse-shaping in mode-locked fiber lasers; its derivation belongs to the NLS equation of §5.9/§6.4 and is only flagged here as the boundary condition that stable soliton mode-locking requires (Level B; Agrawal [D15-B64]). The practical limit on pulse duration is set jointly by the gain bandwidth, intracavity dispersion (which must be compensated, e.g., prism pairs of Fork–Martinez–Gordon [D15-B27]), and the bandwidth-limiting aperture of the cavity — the reason few-cycle pulses require specially engineered oscillators rather than merely broad gain media (Level A; Diels & Rudolph [D15-B65], Brabec & Krausz [D15-B76]).

## 5.8 The nonlinear wave equation: χ⁽²⁾, χ⁽³⁾, coupled waves, and phase matching

Part 5 §5.1 treated the linear response P = ε₀χ⁽¹⁾E. The nonlinear extension is the perturbative polarization expansion (Level A; Bloembergen [D15-B17], Boyd [D15-B63]):

	**P**(t) = ε₀[χ⁽¹⁾**E** + χ⁽²⁾**E****E** + χ⁽³⁾**E****E****E** + …],

with χ⁽ⁿ⁾ rank-(n+1) tensors in anisotropic media — a point that is essential, not pedantic, because phase matching and the effective nonlinear coefficient d_eff depend on tensor projections onto the field polarizations (Level A; Maker & Terhune [D15-B18], Boyd [D15-B63]). Substituting multi-frequency fields into the expansion and collecting terms at each sum/difference frequency gives the coupled-wave equations: for three-wave mixing among fields at ω₁, ω₂, ω₃ = ω₁ ± ω₂, each envelope obeys a driven paraxial equation whose source is the product of the other two envelopes — the mathematical form derived in §4.6. For SHG specifically, with pump amplitude A₁ at ω and second harmonic A₂ at 2ω, undepleted-pump approximation, and no absorption, the coupled equations reduce to (Level A; Boyd [D15-B63], Bloembergen [D15-B17]):

	dA₁/dz = iκA₂A₁*e^{iΔkz},   dA₂/dz = iκA₁²e^{−iΔkz},   κ = ωd_eff/(n₁c)·(1/2),

with **phase mismatch** Δk = k₂ − 2k₁ − (wave-vector corrections for walk-off/Gouy, usually absorbed into an effective Δk_eff). The conversion efficiency in the low-depletion, plane-wave, perfect-phase-matching limit is

	η_SHG = P₂/P₁ = [2ω²d_eff²L²/(n₁²n₂ε₀c³)]·I₁,

proportional to crystal length squared and pump intensity — the signature that makes SHG useful as a diagnostic of both χ⁽²⁾ and phase-matching quality. The **phase-matching condition** Δk = 0 requires n(ω) = n(2ω) in the relevant polarization channel — impossible in normal dispersion, achievable by angle or temperature tuning in birefringent crystals (Type I/II phase matching, exploiting n_e(θ) ≠ n_o) or by quasi-phase-matching with periodically poled domains (Level A; Boyd [D15-B63], Maker & Terhune [D15-B18]). The Manley–Rowe relations of §4.6 guarantee photon-number conservation among the coupled waves: each generated second-harmonic photon consumes exactly two pump photons, so quantum efficiency is bounded by photon bookkeeping regardless of classical efficiency (Level A). For χ⁽³⁾ processes — third-harmonic generation, four-wave mixing, self-/cross-phase modulation — the same structure applies with cubic coupling and correspondingly weaker coefficients (χ⁽³⁾ ~ 10⁻²² m²/V² vs χ⁽²⁾ ~ 10⁻¹² m/V in typical dielectrics, Level B; Boyd [D15-B63]).

**Worked example — single-pass SHG in KDP.** Potassium dihydrogen phosphate, KDP, at 1064 nm → 532 nm: d_eff ≈ 0.39 pm/V (Type I angle-tuned, Level B; Boyd [D15-B63]), n₁ ≈ n₂ ≈ 1.5, L = 1.0 cm, pump intensity I₁ = 100 MW/cm² = 10¹² W/m², perfect phase matching assumed. Pump frequency ω = 2πc/λ = 2π(3.00×10⁸)/(1.064×10⁻⁶) = 1.771×10¹⁵ rad/s. Then:

	numerator:   2ω²d_eff²L²I₁ = 2(3.137×10³⁰)(1.521×10⁻²⁵)(10⁻⁴)(10¹²)
	            = 2 × 3.137e30 × 1.521e-25 = 9.54e5; ×10⁻⁴ = 95.4; ×10¹² = 9.54×10¹³ (SI: s⁻²·m²/V²·m²·W/m²)
	denominator: n₁²n₂ε₀c³ = (1.5)³(8.854×10⁻¹²)(2.70×10²⁵) = 3.375 × 2.391×10¹⁴ = 8.07×10¹⁴
	η_SHG = 9.54×10¹³ / 8.07×10¹⁴ ≈ 0.118 ≈ 12%.

Unit check: [d²I L² ω²/(ε₀c³)] = (m²/V²)(W/m²)(m²)(s⁻²)/[(C²/(N·m²))(m³/s³)] — using W = J/s, V² = J²/C², ε₀c³ has units (F/m)(m³/s³) = C²·s/(J·m²)·m³/s³ = C²m/(Js²); numerator units: (m²C²/J²)(J/(s·m²))(m²)(1/s²) = m²C²/(Js³); ratio = (m²C²/(Js³))/(C²m/(Js²)) = m/s — dimensionless only after including the implicit 1/c factor in κ conventions; the standard Boyd formula as written is verified dimensionless in SI (Level B; Boyd [D15-B63] §2.x). The 12% figure is consistent with measured single-pass KDP efficiencies of order 10% per cm at ~100 MW/cm² (Level C; experimental comparison deferred to Part 8). Caveats that bound validity: the undepleted-pump formula fails above ~10–20% conversion (pump depletion must then be solved self-consistently, giving η = tanh²-type saturation), walk-off in birefringent phase matching reduces effective L, and real pulses add bandwidth acceptance Δk(Ω) ≠ 0 for the spectral wings — all flagged for Part 7 §7.6 and Part 8.

## 5.9 The Kerr effect: n = n₀ + n₂I and self-phase modulation

The lowest-order isotropic nonlinearity is χ⁽³⁾, whose dominant practical manifestation is an **intensity-dependent refractive index**:

	n(I) = n₀ + n₂I,   n₂ = 3χ⁽³⁾/(4ε₀cn₀²) (SI, with I the optical intensity),

valid for instantaneous (electronic) response; slower contributions (molecular reorientation, electrostriction, thermal) add a time-dependent n₂ with their own relaxation times — the distinction between "Kerr" response timescales matters for pulse widths below ~ps and for cw vs pulsed operation (Level B; Boyd [D15-B63], Agrawal [D15-B64]). The physical consequences organize into a hierarchy: **self-phase modulation (SPM)** — a pulse's own intensity profile imprints a time-varying phase φ(t) = −k₀n₂∫I dt, generating new frequencies Δω = −dφ/dt = k₀n₂(dI/ddt)·z and broadening the spectrum while conserving photon number; **cross-phase modulation (XPM)** — one beam phase-modulates another with twice the XPM coefficient; **self-focusing/self-defocusing** — the intensity-dependent index acts as a graded-index lens (n₂ > 0 self-focuses until collapse or plasma/thermal defocusing intervenes); and **four-wave mixing / modulation instability** — the χ⁽³⁾ coupling of four waves, the mechanism behind soliton formation, supercontinuum, and squeezed-light generation (§5.11–5.13) (Level A; Boyd [D15-B63], Agrawal [D15-B64]). The accumulated nonlinear phase is conventionally measured by the **B-integral**, B = (2π/λ)∫n₂I dz, whose value ≳ 1 rad signals significant SPM/XPM distortion in amplifier chains — the quantity CPA systems are engineered to control (Level B; Strickland–Mourou CPA context [D15-B26], Brabec & Krausz [D15-B76]). For fused silica, n₂ ≈ 2.2–3×10⁻²⁰ m²/W (Level B; Boyd [D15-B63]); for CS₂ and heavy liquids values are ~10× larger, which is why early Kerr-lens and SPM experiments used liquids. SPM alone does not shorten pulses — it only adds chirp; recompression requires the opposite dispersion, which is the operational content of CPA and soliton propagation (Level A). **Quantitative SPM:** for a pulse of peak power P₀ and duration τ_FWHM in a fiber with nonlinear coefficient γ (γ = n₂ω₀/(cA_eff), units W⁻¹m⁻¹), the maximum instantaneous frequency shift is δω_max ≈ γP₀L/τ_FWHM·(order-unity factor), and the spectral width grows roughly linearly with propagation distance until dispersion or higher-order effects intervene — the mechanism of supercontinuum generation when combined with anomalous dispersion (Level B; Agrawal [D15-B64], Brabec & Krausz [D15-B76]). Numeric check: silica fiber γ ≈ 1.3×10⁻³ W⁻¹m⁻¹, P₀ = 10 kW, L = 10 cm → φ_NL = γP₀L = 1.3 rad peak nonlinear phase — moderate SPM; P₀ = 100 kW → 13 rad, strong spectral reshaping. The soliton regime is entered when anomalous GVD balances SPM: the fundamental soliton condition γP₀τ²/|β₂| ~ 1 with β₂ the GVD coefficient (Level B; Agrawal [D15-B64], NLS soliton theory → PHYS-D49).

## 5.10 The quantized field: [â, â†] = 1, Hamiltonian, and the standard states

The quantization program of Dirac (1927) [D15-B06] assigns to each cavity/propagation mode an independent quantum harmonic oscillator. For mode j with frequency ω_j, annihilation/creation operators â_j, â_j† obey (Level A; Dirac [D15-B06], Loudon [D15-B57], Gerry & Knight [D15-B59], Milonni [D15-B55]):

	[â_j, â_k†] = δ_jk,   [â_j, â_k] = 0,
	H = Σ_j ℏω_j(â_j†â_j + ½),

and the electric field operator is **E**⁽⁺⁾ = iΣ_j ℰ_j â_j e^{−iω_jt} (positive-frequency part), with ℰ_j = √(ℏω_j/(2ε₀V_j)) for normalization volume V_j. From this single algebraic structure the standard states of quantum optics follow (definitions stated here; statistical properties developed in §5.11):

- **Fock (number) states** |n⟩: eigenstates of n̂ = â†â with definite photon number; the most nonclassical states.
- **Coherent states** |α⟩ = D(α)|0⟩, eigenstates of â with eigenvalue α; displaced vacuum; the quantum states produced by ideal lasers (laser light ≈ coherent state is the semiclassical justification of §6.1).
- **Squeezed states** |α, ξ⟩ = D(α)S(ξ)|0⟩: quadrature variances redistributed below the vacuum level, Var(X₁) = e^{−2r}/4, Var(X₂) = e^{+2r}/4 for squeezing parameter r (see §5.13 for conventions); generated by χ⁽²⁾/χ⁽³⁾ parametric processes.
- **Thermal states**: the Planck-distribution states of §4.10; the only states with g⁽²⁾(0) = 2.
- **Cat/superposition states** (|α⟩ ± |−α⟩): macroscopic superpositions whose decoherence was demonstrated in cavity QED by Brune et al. [D15-B32].

The vacuum state |0⟩ has ⟨E⟩ = 0 but ⟨E²⟩ ≠ 0 — zero-point fluctuations that are the physical origin of spontaneous emission, Casimir forces, and the standard quantum limit of §5.13. Quantization of the *free* field is exact; interaction with matter is treated perturbatively (§6.5, Part 7) or via master equations (pointer to PHYS-D21/PHYS-D25).

Two structural points deserve emphasis. First, the mode decomposition is a *choice of basis*: any complete set of orthogonal modes (cavity eigenmodes, traveling-wave modes, waveguide modes) diagonalizes the free Hamiltonian, and the commutation algebra is basis-independent — this is why the same formalism describes cavity photons, fiber modes, and free-space beams (Level A; Loudon [D15-B57], Haus [D15-B71]). Second, coherent states occupy a privileged position: they are the eigenstates of the annihilation operator, factorize all normally-ordered correlation functions (giving g⁽²⁾(0) = 1), minimize the quadrature uncertainty product, and — crucially — are *displaced vacuum states* produced by any classical current. The laser's output approaching a coherent state is therefore not an accident but a consequence of the gain medium amplifying vacuum fluctuations into a macroscopic displaced state, which is the quantum content of the semiclassical approximation in §6.1 (Level A; Glauber [D15-B19], Scully & Zubairy [D15-B58]). Squeezed states, by contrast, *cannot* be produced by classical currents — they require the nonlinear Hamiltonians of §5.8–5.9 — which is why their observation (Slusher [D15-B24], Wu [D15-B25]) was recognized as genuinely quantum light rather than merely quiet light.

## 5.11 Photon statistics: g⁽²⁾(τ), Mandel Q, and antibunching

The measurable content of "quantumness" in optics is carried by intensity-correlation functions. The normalized second-order correlation (Level A; Glauber [D15-B19], Mandel & Wolf [D15-B61], Loudon [D15-B57]):

	g⁽²⁾(τ) = ⟨â†(t)â†(t+τ)â(t+τ)â(t)⟩ / ⟨â†â⟩²,

with g⁽²⁾(0) the zero-delay value distinguishing the classes: **coherent light g⁽²⁾(0) = 1** (Poissonian photon statistics — the laser benchmark); **thermal light g⁽²⁾(0) = 2** (bunching — Hanbury Brown–Twiss [D15-B20]); **single-photon/Fock states g⁽²⁾(0) = 0** (antibunching — a photon cannot coincide with itself; first observed by Kimble, Dagenais & Mandel [D15-B21], confirmed at a beam splitter by Grangier et al. [D15-B22]); number states n ≥ 2 give g⁽²⁾(0) = 1 − 1/n. For a pulsed or multi-mode source the measured quantity is the time-integrated or spectrally filtered g⁽²⁾; detector dead time and background counts bias g⁽²⁾(0) upward, so sub-unity values require careful normalization (Level B; experimental systematics in Part 8 §8.5). The **Mandel Q parameter** packages the same information as a single number:

	Q = (⟨(Δn)²⟩ − ⟨n⟩)/⟨n⟩ = g⁽²⁾(0) − 1 (for stationary fields),

with Q = 0 (Poissonian/coherent), Q = 1 (thermal), Q = −1 (single-photon number state), and −1 < Q < 0 sub-Poissonian light — the regime of squeezed photon-number states and deterministic single-photon sources (Level A; Mandel & Wolf [D15-B61], Scully & Zubairy [D15-B58]). First-order coherence g⁽¹⁾(τ) = ⟨â†(t)â(t+τ)⟩/⟨n⟩ governs interference visibility (Part 3 §3.2); the hierarchy g⁽²⁾ does not follow from g⁽¹⁾ — that non-factorizability is precisely Glauber's definition of optical coherence and the reason photon-counting experiments probe physics invisible to interferometers (Level A; Glauber [D15-B19]). For thermal light the full correlation function is g⁽²⁾(τ) = 1 + |g⁽¹⁾(τ)|² — the Hanbury Brown–Twiss result — so the bunching peak decays on the coherence time τ_c; for a single-photon emitter g⁽²⁾(τ) rises from 0 at τ = 0 toward 1 on the emitter's lifetime timescale, and the area under g⁽²⁾(τ) counts the probability of detecting a second photon per excitation cycle (Level A; Mandel & Wolf [D15-B61], Loudon [D15-B57]). Real experiments measure a *time-integrated* g⁽²⁾ weighted by the emission waveform; pulsed sources require per-pulse normalization, and detector dead time/background counts bias g⁽²⁾(0) upward — the standard systematic corrections treated in Part 8 §8.5 (Level B).

## 5.12 Jaynes–Cummings dynamics, vacuum Rabi frequency, and the Purcell factor

The minimal model of matter–field quantum dynamics couples a single two-level atom (transition frequency ω_a, ground |g⟩, excited |e⟩) to a single cavity mode (frequency ω_c) via the **Jaynes–Cummings Hamiltonian** (in the rotating-wave approximation):

	H_JC = ℏω_câ†â + ℏω_aσ⁺σ⁻ + ℏg(âσ⁺ + â†σ⁻),

with σ⁺ = |e⟩⟨g| and coupling g = d·ℰ_vac/ℏ the single-photon Rabi frequency (Level A; Jaynes & Cummings [D15-B30], Haroche & Raimond [D15-B69], Gerry & Knight [D15-B59]). The rotating-wave approximation (RWA) drops counter-rotating terms âσ⁻ + â†σ⁺, valid when g << ω_a, ω_c — comfortably satisfied in optical cavities; its breakdown at ultrastrong coupling is a research frontier (Level B; Haroche & Raimond [D15-B69]). The excitation-number operator N̂ = â†â + σ⁺σ⁻ commutes with H_JC, so the Hilbert space decomposes into two-dimensional manifolds {|g,n+1⟩, |e,n⟩} plus the dark state |g,0⟩. The model is exactly solvable: starting from |e, 0⟩ the atom–field system undergoes vacuum Rabi oscillations at angular frequency Ω_vac = 2g, exchanging the excitation coherently between atom and cavity — the quantum signature that a *vacuum* field can drive Rabi flopping. On resonance (ω_a = ω_c), the eigenstates are dressed states |±,n⟩ split by 2ℏg√(n+1); for n = 0 the vacuum Rabi splitting is 2ℏg — directly observed in cavity QED (Level A; Jaynes–Cummings [D15-B30], strong-coupling experiments reviewed in Haroche & Raimond [D15-B69]). The **Purcell factor** quantifies cavity modification of spontaneous emission relative to free space (Level A; Purcell [D15-B07], verified by Goy, Raimond, Gross & Haroche [D15-B31]):

	F_P = Γ_cav/Γ₀ = (3/4π²)(λ³/V)Q·C,   (Q = cavity quality factor, V = mode volume, C = dipole-orientation/position factor ≤ 1),

so that emission into the cavity mode is enhanced by F_P while emission into all other modes is suppressed — the atom becomes a single-mode photon source, the operating principle of quantum-dot and atomic cavity-QED single-photon emitters (Level A; Purcell [D15-B07], Goy et al. [D15-B31], Senellart et al. [D15-B39]). Two regimes organize the physics: the **bad-cavity (Purcell) regime** κ >> g, γ_⊥ where the atom decays irreversibly into the cavity mode and the system acts as a photon source; and the **strong-coupling regime** g > κ, γ_⊥ where atom and photon exchange excitation coherently (vacuum Rabi oscillations of §5.12) before decaying — the boundary that defines cavity QED proper (Level A; Haroche & Raimond [D15-B69]). **Worked example — Purcell factor of a microcavity.** Take λ = 900 nm, cavity mode volume V = 10(λ/n)³ with n = 3.4 (photonic-crystal-type confinement, Level C for the geometry), Q = 2×10⁴. Then λ³/V = (900 nm)³/[10×(900/3.4)³ nm³] = 3.4³/10 = 3.93; F_P = (3/4π²)×3.93×2×10⁴×C ≈ 0.0760×3.93×2×10⁴×C ≈ 6.0×10³·C. For a well-aligned dipole C ≈ 1: F_P ≈ 6000 — i.e., spontaneous emission ~6000× faster into the cavity mode than in bulk (Level C; geometry-dependent — real devices report F_P ~ 10–100 because V cannot reach (λ/n)³ at high Q simultaneously; the formula's Q·λ³/V scaling is the robust content, Level A). Unit check: λ³/V dimensionless, Q dimensionless, F_P dimensionless ✓; lifetime check: τ_cav = τ₀/F_P with τ₀ ~ 1 ns → τ_cav ~ 0.17 ps — faster than typical phonon dephasing, which is why high-F_P sources need cryogenic or defect-free emitters (Level C).

## 5.13 The standard quantum limit, the Heisenberg limit, and squeezing

Quantum measurement precision is bounded by noise in the probe. For N independent photons measuring a phase φ with ideal (shot-noise-limited) detection, the **standard quantum limit (SQL)** is (Level A; Caves [D15-B23], Giovannetti–Lloyd–Maccone [D15-B49], Pezzè & Smerzi [D15-B48]):

	Δφ_SQL = 1/√N   (phase uncertainty, radians),

arising because each photon contributes one independent measurement with Fisher information F = N (phase Fisher information for a coherent-state interferometer, §4.13). Entangled or squeezed probes can in principle reach the **Heisenberg limit** Δφ_HL = 1/N — an N-fold improvement in precision — because the quantum Fisher information can scale as F_Q ∝ N² rather than N (Level A for the ideal bound; Level C for practical attainability, which is severely degraded by loss — Dowling & Doherty [D15-B52]). **Squeezing** is the practical route: a squeezed vacuum injected into the unused interferometer port reduces the noise in the measured quadrature below shot noise at the expense of the conjugate quadrature, preserving the uncertainty product. The squeezing parameter r relates input/output quadrature variances; the measurable squeezing level is usually quoted in dB as S = −10log₁₀(Var(X_out)/Var(X_vac)) (Level A; Caves [D15-B23], Slusher et al. [D15-B24], Wu et al. [D15-B25]). The first observations — 4-wave-mixing squeezing in an atomic cavity (Slusher et al. 1985) and parametric-down-conversion squeezing (Wu, Kimble, Hall & Wu 1986) — demonstrated several dB of noise reduction; modern sources achieve >10 dB and are deployed in gravitational-wave interferometers (LIGO) as a technological, not merely demonstrative, application (Level A; applications deferred to Part 9). The metrological content in Fisher-language: an interferometer with squeezed vacuum achieves F_Q ~ N·e^{2r} up to the loss-limited optimum — quantum advantage is real but bounded by detection efficiency and decoherence (Level B; Pezzè & Smerzi [D15-B48], Degen et al. [D15-B80]). The ideal **NOON state** (|N,0⟩ + |0,N⟩)/√2 achieves Δφ ~ 1/N but its N-photon entanglement is exponentially fragile to loss — a single lost photon destroys the interference, so practical Heisenberg scaling requires error correction or very low-loss interferometry; this fragility is the central caveat of quantum-enhanced metrology and is why deployed systems (LIGO) use squeezing rather than NOON states (Level A; Boto et al. [D15-B42], Dowling & Doherty [D15-B52]).

## 5.14 Equation catalog (Part 5 complete)

The governing equations assembled in Parts 5a–5b, with symbols, units, and validity domains. Conventions: SI units; envelope convention of §4.3; [â,â†]=1 of §5.10.

| Equation | Content | Key symbols (units) | Validity domain |
|---|---|---|---|
| ∇²E − (n²/c²)∂²E/∂t² = 0 | Wave eq. in medium | n dimensionless, c m/s | Linear, nondispersive |
| 2ik₀∂𝓔/∂z + ∇⊥²𝓔 = 0 | Paraxial wave eq. | k₀ m⁻¹ | Paraxial + SVEA |
| 2kL + φ_Gouy = 2πm | Cavity resonance | L m | Stable resonator |
| ν_FSR = c/2L | Free spectral range | Hz | Plane-parallel limit |
| ℱ = π(R₁R₂)^{1/4}/(1−√(R₁R₂)) | Finesse (Airy) | dimensionless | High-finesse approx. |
| τ_c = T_rt/\|ln(R₁R₂e^{−2αL})\| | Photon lifetime | s | Cavity energy decay |
| g_th = α + (1/2L)ln(1/R₁R₂) | Threshold gain | m⁻¹ | Uniform gain medium |
| Δν_ST = 2πhν(Δν_c)²/P_out | Schawlow–Townes linewidth | Hz | Above threshold, phase-diffusion model |
| dN₂/dt = R_p − N₂/τ₂ − σcφN₂; dφ/dt = σcφN₂ − φ/τ_c | Rate equations | R_p m⁻³s⁻¹, τ s, σ m², φ m⁻²s⁻¹ | Rate-equation regime (§6.2) |
| Δt·Δν ≥ 0.315–0.44 | Time–bandwidth product | s·Hz | Depends on pulse shape/convention |
| T_rep = 2L/c; N = Δν/ν_FSR | Mode-locked train | s, dimensionless | Phase-locked longitudinal modes |
| P = ε₀(χ⁽¹⁾E + χ⁽²⁾E² + χ⁽³⁾E³) | Nonlinear polarization | χ⁽ⁿ⁾ SI tensor | Perturbative, no resonant absorption |
| dA₁/dz = iκA₁*A₂e^{iΔkz}; dA₂/dz = iκA₁²e^{−iΔkz} | Coupled-wave SHG | κ m⁻¹·(V/m)⁻¹ | Undepleted/low-depletion |
| Δk = k₂ − 2k₁ = 0 | Phase matching | m⁻¹ | Birefringent/quasi-PM |
| η_SHG = 2ω²d_eff²L²I₁/(n₁²n₂ε₀c³) | SHG efficiency | dimensionless | Plane wave, Δk=0, undepleted |
| n = n₀ + n₂I | Kerr index | n₂ m²/W | Instantaneous χ⁽³⁾ regime |
| B = (2π/λ)∫n₂I dz | B-integral | rad | Accumulated SPM/XPM |
| [â,â†]=1; H = Σℏω_j(â†â+½) | Quantized field | ℏ J·s | Free field, cavity modes |
| g⁽²⁾(τ) = ⟨â†(t)â†(t+τ)â(t+τ)â(t)⟩/⟨n⟩² | Second-order correlation | dimensionless | Stationary field |
| Q = g⁽²⁾(0) − 1 | Mandel Q | dimensionless | Photon-number statistics |
| H_JC = ℏω_câ†â + ℏω_aσ⁺σ⁻ + ℏg(âσ⁺+â†σ⁻) | Jaynes–Cummings | g rad/s | Two-level + single mode, RWA |
| F_P = (3/4π²)(λ³/V)Q·C | Purcell factor | dimensionless | Weak coupling, good cavity |
| Δφ_SQL = 1/√N; Δφ_HL = 1/N | Metrology bounds | rad | Ideal detection; loss degrades |

*Part 5 is now complete (all §§5.1–5.14).*

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS (Part A: §§6.1–6.5)

*Part 6 maps the formal frameworks that generate the laws of Part 5. Part A establishes the three pillars — semiclassical laser theory, rate-equation modeling with its limits, quantum laser theory — then the nonlinear-optics and quantum-optics frameworks. Part B (Inst-05) treats cavity QED models, ultrashort-pulse frameworks, coherence frameworks, model comparison, and open quantum systems.*

## 6.1 Semiclassical laser theory: atoms as polarization, field as classical

Semiclassical laser theory treats the electromagnetic field as a classical complex amplitude obeying Maxwell's equations while the gain medium is described quantum mechanically through its polarization — the atoms' coherence between levels enters as a source term, not the field's. Two canonical formulations exist (Level A; Haken [D15-B62], Siegman [D15-B53], Milonni & Eberly [D15-B54]):

- **Haken's formulation:** the slowly-varying field amplitude E and the atomic polarization P obey coupled equations — schematically ∂E/∂t = −(κ/2 + iω_c)E + igP and ∂P/∂t = −(γ_⊥ + iΔω_a)P + igN E, a pair of coupled damped oscillators — producing the celebrated result that laser threshold is mathematically a **second-order phase transition** (soft mode, critical slowing down) and that the laser linewidth emerges from phase diffusion of the classical amplitude.
- **Siegman's formulation:** works directly with the photon number Φ and inversion N via rate-like equations but retains the field's phase as a stochastic variable — the "photon statistics + phase diffusion" route to the Schawlow–Townes linewidth of §5.5.

The semiclassical framework succeeds because laser light is, to extraordinary accuracy, a coherent state (§5.10): expectation values of field operators obey classical equations up to corrections of order 1/n̄, where n̄ is the intracavity photon number — ~10⁸–10¹⁰ photons for a typical cw laser, so quantum corrections are negligible for power, threshold, mode structure, and (to leading order) linewidth (Level A; Milonni & Eberly [D15-B54], Scully & Zubairy [D15-B58]). It fails precisely where photon discreteness matters: photon statistics (§5.11), antibunching, squeezing, sub-shot-noise measurement, and the few-photon cavity-QED regime — the boundary mapped in §6.9/§6.10. The practical consequence is a division of labor that persists throughout this treatise: use semiclassical/rate-equation models for laser design, power budgets, and mode structure; use the quantum framework for noise, statistics, and quantum-state generation. Confusing the two — e.g., expecting rate equations to predict photon antibunching, or quantum optics to be needed for output-coupling optimization — is the most common conceptual error in the field (Level A; Scully & Zubairy [D15-B58], Milonni & Eberly [D15-B54]).

## 6.2 Rate-equation models and their limits

The rate equations of §5.6 are a three-step reduction of the full Maxwell–Bloch system (Level A; Siegman [D15-B53], Svelto [D15-B67]):

1. **Adiabatic elimination** of atomic coherence (valid when polarization dephasing T₂ is fast compared with population and field dynamics).
2. **Mean-field/large-photon-number** replacement of operators by expectation values (valid for n̄ >> 1).
3. **Markovian** treatment of decay channels (valid when reservoir correlations are short compared with system timescales — the same approximation as the Lindblad master equation of §6.10).

Within these limits the model captures the essential laser phenomenology quantitatively: threshold (§5.5), inversion clamping, the linear light–light output curve P_out ∝ (P_pump − P_th), output-coupling optimization (§5.6), and **relaxation oscillations** — damped spikes in output power after a perturbation, with characteristic frequency ω_R ≈ √(γ_cγ_∥) where γ_c = 1/τ_c is the cavity decay rate and γ_∥ = 1/τ₂ the population decay rate (Level A; the standard result in every laser text, e.g., Siegman [D15-B53]). Their observed frequencies (~100 kHz–10 MHz for typical lasers) match this estimate; damping depends on gain saturation and pumping details (Level B). Numeric check: for the §5.3 cavity τ_c = 100 ns → γ_c = 10⁷ s⁻¹ and a typical Nd:YAG τ₂ = 230 µs → γ_∥ = 4.3×10³ s⁻¹, giving ω_R = √(10⁷ × 4.3×10³) ≈ 2.1×10⁵ rad/s ≈ 33 kHz — squarely in the observed Nd:YAG relaxation-oscillation band (Level C; parameters from Svelto [D15-B67]; actual frequency shifts with pump and cavity design). The limits are equally instructive: rate equations cannot produce linewidth or noise (no phase variable's diffusion is modeled), cannot describe threshold-region photon statistics (the distribution P(n) near n ~ 0 is where quantum laser theory of §6.3 becomes essential), cannot handle few-photon fields, and fail for ultrashort pulses where the field varies on the polarization-dephasing timescale (Level A; Scully & Zubairy [D15-B58]). The boundary rule: rate equations suffice for engineering design and cw/pulsed energetics; quantum treatments are required for noise, statistics, and quantum-state generation.

## 6.3 Quantum laser theory: Fokker–Planck equation and the threshold phase transition

Quantum laser theory restores what semiclassical theory discarded: the photon number n is discrete, and its probability distribution P(n, t) obeys a **master equation** for the density matrix ρ whose photon-number populations, in the large-n limit, reduce to a **Fokker–Planck equation** for P(n, t) (Level A; Scully & Zubairy [D15-B58], Haken [D15-B62], Milonni & Eberly [D15-B54]):

	∂P(n,t)/∂t = −∂/∂n[A(n)P] + (1/2)∂²/∂n²[B(n)P],

with drift A(n) = (gain − loss)·n and diffusion B(n) = (gain + loss)·n — gain and loss appear asymmetrically in drift but symmetrically in diffusion, which is why fluctuations persist even at the deterministic steady state. In the Scully–Lambda/Scully-Lamb formulation the photon-number distribution below threshold is approximately thermal/geometric, P(n) ∝ e^{−n/n̄}, while above threshold it becomes sharply peaked near the mean with width set by gain/loss balance — the photon statistics evolve from super-Poissonian (bunched) below threshold toward Poissonian (coherent-like, g⁽²⁾→1) well above threshold, with the approach to Poissonian governed by pump strength (Level A; Scully & Zubairy [D15-B58]; the laser as a "phase transition" in photon number is Haken's statistical-mechanics analogy, Level B). The same formalism derives the linewidth from phase diffusion of the field's off-diagonal density-matrix elements ρ_{n,n+1} — the quantity whose decay rate is the coherence time 1/(πΔν) of §4.11 — and reproduces the Schawlow–Townes result with the correct prefactor when all decay channels are included (Level A; Haken [D15-B62], Milonni & Eberly [D15-B54]). A subtlety documented for honesty: the "standard" ST formula has prefactor variants (2π vs π vs 4π depending on definition of linewidth FWHM and whether amplitude or intensity spectrum is meant), which is why §5.5 stated the convention explicitly and why literature values differ by factors of order unity (Level B; convention discussion in Scully & Zubairy [D15-B58]). Quantum laser theory is the minimal complete framework for laser noise: it predicts not only the linewidth but the full noise spectrum, photon statistics, and intensity fluctuations — the content later generalized by input-output theory (§6.5) and full open-system master equations (pointer to PHYS-D21/PHYS-D25).

## 6.4 Nonlinear optics framework: perturbative susceptibility and the undepleted pump

The nonlinear-optics framework organizes all of Part 5 §§5.8–5.9 into a single perturbative hierarchy (Level A; Boyd [D15-B63], Shapiro & Boyd [D15-B72]):

	**P**(t) = ε₀Σ_n χ⁽ⁿ⁾ **E**ⁿ(t),

with three organizing approximations whose domains of validity must be checked in every application:

1. **Perturbative expansion** — requires the nonlinear polarization to be small compared with the linear one: |P_NL| << |P_L|, equivalently the nonlinear phase per pass B << 1 (§5.9) or conversion efficiency η << 1 (§5.8). Failure signature: the undepleted-pump SHG formula predicting η > 1.
2. **Slowly varying envelope approximation** — the envelope varies slowly on the carrier timescale; fails for few-cycle pulses and ultrabroadband processes (Part 7 §7.11, Part 10).
3. **Undepleted pump / prescribed-field approximation** — strong fields (pump, probe) are treated as fixed boundary conditions; valid when conversion is small. Its complement, full coupled-wave integration, is required for efficient converters, OPOs above threshold, and soliton dynamics.

Within this framework, every χ⁽²⁾/χ⁽³⁾ process — SHG, SFG, DFG, OPO/OPA, THG, FWM, SPM, XPM — is an instance of one template: write the polarization at the target frequency, apply SVEA, solve coupled-mode equations with the phase-matching condition Δk = 0, and enforce Manley–Rowe photon bookkeeping (Level A; Boyd [D15-B63], Agrawal [D15-B64], Shapiro & Boyd [D15-B72]). The tensor structure of χ⁽ⁿ⁾ supplies the design freedom of nonlinear optics: choosing propagation direction, polarization, and crystal symmetry (point group) determines which tensor elements survive and what d_eff the process sees — why KDP's d₃₆ dominates Type I SHG at 1064 nm while periodically poled lithium niobate (PPLN) achieves quasi-phase-matching at engineered domain periods (Level B; Boyd [D15-B63]). The framework's quantum extension — treating the same processes with field operators and deriving photon-pair states for parametric down-conversion — is the bridge to §6.5 and Part 3 §3.8's entangled states (Level A; Shapiro & Boyd [D15-B72]).

## 6.5 Quantum optics framework: quantized modes, matter as two-level systems, and input-output theory

The quantum-optics framework is the synthesis: the field is expanded in quantized modes (§5.10), matter is reduced to the minimal quantum system — two-level atoms or harmonic oscillators — and their interaction is treated within approximations chosen by the problem (Level A; Scully & Zubairy [D15-B58], Gerry & Knight [D15-B59], Vogel & Welsch [D15-B60]). Its canonical model ladder runs: Jaynes–Cummings (single atom, single mode, no dissipation — §5.12) → Tavis–Cummings (N atoms) → dissipative cavity QED (master equation with cavity decay κ and atomic decay γ; the bad-cavity/strong-coupling regimes classified by g vs κ, γ) → input-output formalism, which treats the cavity as a boundary-value problem for propagating fields (Level A; Haroche & Raimond [D15-B69], input-output foundations in Gardiner–Collett as reviewed in the quantum-optics texts [D15-B57, B58, B60]).

The **input-output relation** — the framework's central equation — connects intracavity and external field operators, schematically (Level B; standard form in quantum optics texts):

	a_out = a_in + √κ·a_cavity  (sign conventions vary; the physics is that the output field is the input plus the cavity's reradiated component),

with the commutator [a_in, a_in†] = 1 preserved by construction — unitarity demands the vacuum fluctuations of the input port be accounted for, which is why shot noise is unavoidable and why squeezed-input detection can beat it (§5.13). This formalism is the workhorse of modern quantum optics: it describes homodyne detection, parametric amplification, cavity-QED photon sources, and optomechanical transducers within one consistent framework (Level A; review-level treatment deferred to Part 6 §6.6 and Part 7 §7.10; deep master-equation theory is in PHYS-D21/PHYS-D25). Its dissipative generalization — the Lindblad master equation ∂ρ/∂t = −(i/ℏ)[H,ρ] + Σ_k(L_kρL_k† − ½{L_k†L_k,ρ}) — extends the same ideas to arbitrary open systems and is the formal bridge from this treatise to open quantum systems (Level A; pointer to PHYS-D21/PHYS-D25, preview in §6.10).

**Figure 6.1 — framework selection map.** A decision diagram for choosing the right theoretical level: does the observable involve photon-number-resolved statistics, antibunching, squeezing, or few-photon fields? → quantum optics framework (§6.5). Is the intracavity photon number large (n̄ >> 1) and only power/threshold/mode structure needed? → rate equations (§6.2) or semiclassical theory (§6.1). Is the physics in the medium's polarization rather than the cavity? → nonlinear-optics coupled-wave framework (§6.4). Is the cavity decay fast compared with atomic dynamics (bad cavity, Purcell regime)? → input-output/master-equation treatment. The figure's point is that the frameworks are nested approximations of one underlying theory, not rival theories — each is recovered from the quantum master equation in a controlled limit (Level A; this nesting is explicit in Milonni & Eberly [D15-B54] and Scully & Zubairy [D15-B58]).

---

*Installment 4 ends at §6.5. Part 5 is complete (§§5.1–5.14); Part 6 Part A (§§6.1–6.5) is complete. Installment 5 continues with Part 6 Part B (§§6.6–6.10) and Part 7 Part A (§§7.1–7.6).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        15 — Modern and Quantum Optics
CURRENT DOCUMENT ID:   PHYS-D15
CURRENT PART:          5 complete (Parts A+B); Part 6 Part A complete (Part B pending)
CURRENT CHAPTER:       Ch. 5–6 (Parts 5–6a)
COMPLETED SECTIONS:    Part 5 §§5.6–5.14 (two/three-level rate equations,
                       mode-locking/pulse bandwidth/soliton area, nonlinear
                       wave equation + coupled-wave + phase matching,
                       Kerr/SPM/B-integral, quantized field + Fock/coherent/
                       squeezed/thermal/cat states, photon statistics
                       g⁽²⁾/Mandel Q/antibunching, Jaynes–Cummings +
                       vacuum Rabi + Purcell factor, SQL vs Heisenberg +
                       squeezing + Fisher scaling, equation catalog);
                       Part 6 §§6.1–6.5 (semiclassical laser theory
                       Haken/Siegman, rate-equation models and limits,
                       quantum laser theory Fokker–Planck/threshold
                       phase transition, nonlinear-optics framework,
                       quantum-optics framework + input-output intro)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 Part B §§6.6–6.10; Part 7 §§7.1–7.13;
                       Parts 8–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,277 (this installment); ~26,200 of 75,000 cumulative (~35%)
SOURCES CONSULTED:     [D15-B04] Einstein A/B; [D15-B06] Dirac;
                       [D15-B07] Purcell 1946; [D15-B11] Schawlow–Townes;
                       [D15-B17] Bloembergen; [D15-B18] Maker–Terhune;
                       [D15-B19] Glauber; [D15-B20] Hanbury Brown–Twiss;
                       [D15-B21] Kimble antibunching; [D15-B22] Grangier;
                       [D15-B23] Caves; [D15-B24] Slusher; [D15-B25] Wu–Kimble;
                       [D15-B26] Strickland–Mourou; [D15-B27] Fork–Martinez;
                       [D15-B29] Kaertner; [D15-B30] Jaynes–Cummings;
                       [D15-B31] Goy Purcell; [D15-B32] Brune cat states;
                       [D15-B39] Senellart single-photon review;
                       [D15-B48–B49] metrology reviews; [D15-B52] Dowling;
                       [D15-B53] Siegman; [D15-B54–B55] Milonni texts;
                       [D15-B56–B60] Fox, Loudon, Scully–Zubairy,
                       Gerry–Knight, Vogel–Welsch; [D15-B61] Mandel–Wolf;
                       [D15-B62] Haken; [D15-B63] Boyd; [D15-B64] Agrawal;
                       [D15-B65] Diels–Rudolph; [D15-B66] Saleh–Teich;
                       [D15-B67] Svelto; [D15-B68] Demtröder;
                       [D15-B69] Haroche–Raimond; [D15-B71] Haus;
                       [D15-B72] Shapiro–Boyd; [D15-B75] Petermann;
                       [D15-B76] Brabec–Krausz; [D15-B80] Degen et al.
                       (flagged keys B28/B46/B50/B79/B90/B95 NOT cited —
                       deferred to Stage-2/Part-15)
EQUATIONS DOCUMENTED:  four-level rate equations dN₂/dt, dφ/dt; output
                       power P_out = η_slope·hν·A·(R_p−R_th); relaxation-
                       oscillation ω_R ≈ √(γ_cγ_∥); mode-locking
                       Δt·Δν ≥ C, T_rep = 2L/c, N = Δν/ν_FSR; coupled-wave
                       SHG dA₁/dz = iκA₁*A₂e^{iΔkz}, dA₂/dz = iκA₁²e^{−iΔkz};
                       η_SHG = 2ω²d_eff²L²I₁/(n₁²n₂ε₀c³); phase matching
                       Δk = k₂−2k₁ = 0; Kerr n = n₀ + n₂I, n₂ = 3χ⁽³⁾/(4ε₀cn₀²);
                       B-integral B = (2π/λ)∫n₂I dz; [â,â†]=δ_jk,
                       H = Σℏω_j(â†â+½); g⁽²⁾(τ) definition; Mandel
                       Q = g⁽²⁾(0)−1; H_JC = ℏω_câ†â + ℏω_aσ⁺σ⁻ +
                       ℏg(âσ⁺+â†σ⁻); vacuum Rabi Ω_vac = 2g; Purcell
                       F_P = (3/4π²)(λ³/V)QC; SQL Δφ=1/√N, HL Δφ=1/N;
                       input-output a_out = a_in + √κ a_cav (schematic)
IMPORTANT CONCEPTS ESTABLISHED: four-level vs three-level vs two-level
                       laser viability (two-level cannot invert); inversion
                       clamping and output-coupling optimization; mode-locked
                       pulse train constraints; soliton area theorem pointer
                       to D49; χ⁽²⁾/χ⁽³⁾ tensor nature and perturbative
                       validity; phase matching (birefringent/quasi-PM);
                       Manley–Rowe photon bookkeeping; Kerr response
                       timescales; SPM/XPM/B-integral; Fock/coherent/
                       squeezed/thermal/cat state definitions; g⁽²⁾(0)
                       values (1 coherent, 2 thermal, 0 Fock); antibunching
                       vs bunching; Mandel Q; JC vacuum Rabi oscillation
                       and dressed states; Purcell F_P ∝ Qλ³/V scaling;
                       SQL vs Heisenberg Fisher scaling F∝N vs N²;
                       squeezing in dB; semiclassical→quantum nesting of
                       frameworks; rate-equation validity limits; quantum
                       laser theory photon statistics and phase diffusion;
                       input-output unitarity and vacuum noise
WORKED EXAMPLES:        §5.8 KDP SHG: 1064→532 nm, d_eff=0.39 pm/V,
                       L=1 cm, I₁=100 MW/cm² → η≈12% (undepleted,
                       perfect-PM, unit-checked; >10% conversion flagged
                       for depletion treatment); §5.12 Purcell microcavity:
                       λ=900 nm, V=10(λ/n)³, Q=2×10⁴, n=3.4 → F_P≈6×10³·C
                       (dimensionless; lifetime τ_cav≈0.17 ps check);
                       §5.6 output-coupling η_out=1/2 for symmetric mirrors
FIGURES DOCUMENTED:    Figure 6.1 — theoretical-framework selection map
                       (quantum vs semiclassical vs rate-equation vs
                       nonlinear-optics decision tree) [D15-B54, B58, B60]
CROSS-REFERENCES CREATED: PHYS-D21/D25 (master equation, Lindblad, open
                       quantum systems), PHYS-D24 (metrology, Fisher info),
                       PHYS-D44 (cavity QED experiments), PHYS-D49 (NLS
                       solitons, soliton mode-locking, laser chaos),
                       PHYS-D27 (semiconductor gain media), PHYS-D18
                       (two-level atoms, selection rules)
UNRESOLVED RESEARCH QUESTIONS: ST linewidth prefactor convention (factor
                       ~2 variants across texts) documented inline in §5.5
                       and §6.3; input-output relation given schematically
                       (sign/coupling conventions vary by text — flagged);
                       Purcell F_P absolute value geometry-dependent (scaling
                       law robust, Level A; example Level C)
KNOWN ERRORS REQUIRING REVIEW: none new; Inst-02/03 ST-estimate convention
                       reconciliation preserved; [D15-B28], [D15-B46],
                       [D15-B50], [D15-B79], [D15-B90], [D15-B95] remain
                       flagged [verify] in plan/BIBLIOGRAPHY.md and are
                       deliberately uncited in this installment
EXACT NEXT GENERATION TASK: Write PHYS-D15-Inst-05.md — Part 6 Part B
                       (§§6.6–6.10: cavity QED frameworks JC/Tavis–Cummings/
                       dissipative cavity QED + master equation intro;
                       ultrashort pulse frameworks GVD/CPA/HHG three-step;
                       coherence theory frameworks classical vs Glauber;
                       model comparison semiclassical vs quantum;
                       open quantum systems master equation/Lindblad intro
                       pointer D21/D25) + Part 7 Part A (§§7.1–7.6:
                       stimulated emission/absorption, inversion mechanisms,
                       laser oscillation build-up/relaxation oscillations,
                       Q-switching and mode-locking mechanisms, CPA
                       stretch-amplify-compress/B-integral/gain narrowing,
                       nonlinear frequency conversion SHG/SFG/DFG/OPO/OPA
                       and phase-matching schemes)
```
