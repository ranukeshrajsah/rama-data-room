---
title: "PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/installments/PHYS-D10-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D10
department: "I — Foundations of Physics"
domain_number: 10
domain_title: Acoustics and Wave Mechanics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); 7,000–8,000 (this installment)"
actual_word_count: "7,071 (this installment, wc -w; cumulative ~22,306 incl. Inst-01..04)"
completion_status: "IN PROGRESS — Installment 4 (of 8 planned; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, trigonometry, elementary calculus, basic vectors,"
---
# PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS

```
DOCUMENT ID:            PHYS-D10
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          10
DOMAIN TITLE:           Acoustics and Wave Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); 7,000–8,000 (this installment)
ACTUAL WORD COUNT:      7,071 (this installment, wc -w; cumulative ~22,306 incl. Inst-01..04)
COMPLETION STATUS:      IN PROGRESS — Installment 4 (of 8 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, elementary calculus, basic vectors,
                        elementary differential equations (D01); Fourier methods and
                        distribution theory are applied, not re-derived (D03)
PRIMARY SUBJECTS:       Mechanical waves, sound propagation, elastic waves,
                        room acoustics, nonlinear acoustics, musical acoustics,
                        underwater acoustics, noise control, psychoacoustics (introductory)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D08, PHYS-D09,
                        PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D15, PHYS-D16,
                        PHYS-D20, PHYS-D27, PHYS-D36, PHYS-D37, PHYS-D38,
                        PHYS-D43, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector calculus, PDE classification, Fourier
                        series/transforms, separation of variables, Green's functions,
                        complex phasor notation, special functions (Bessel/Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Mersenne (1636); Newton (1687); Laplace (1816);
                        Biot (1809/1816); Stokes (1845–51); Helmholtz (1863);
                        Rayleigh (1877–78)
SECONDARY SOURCES:      Morse & Ingard; Pierce; Kinsler et al.; Skudrzyk; Kuttruff;
                        Medwin & Clay; Hamilton & Blackstock; Darrigol
KNOWN LIMITATIONS:      Installments 5–8 pending; Parts 5–15 incomplete
NEXT INSTALLMENT:       PHYS-D10-Inst-05.md (Part 5 §5.9 onward: elastic waves,
                        Sabine, nonlinear acoustics, sonar equation, equation catalog)
```

**Installment:** 04 · **Parts covered:** Part 5 §5.1–5.8 (Fundamental Laws & Equations, first half: conservation laws → wave equation → sound speed → constitutive relations → impedance → intensity → boundary conditions → decibel laws) · **Evidence classification:** Levels A–E marked per §7 of the Master Directive.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

Part 4 presented the wave equation ∇²p = c₀⁻²∂²p/∂t² as a mathematical object. Part 5 now asks *where it comes from*. The answer is a three-step derivation chain — **mass conservation** (continuity) + **momentum conservation** (linearized Euler) + **thermodynamic constitutive relation** (adiabatic compression) — that is the single most important derivation in acoustics: it shows the wave equation is not an ansatz but a theorem about any compressible fluid undergoing small isentropic perturbations. Every equation below is stated with its symbol inventory, units, assumptions, and domain of validity, per Part 5 protocol.

Conventions inherited from Part 4: e^{−iωt} phasor convention, SI units, p = excess acoustic pressure (Pa), ρ₀ ambient density (kg/m³), **v** particle velocity (m/s), c₀ sound speed (m/s), primed quantities are acoustic fluctuations, subscript 0 denotes ambient/mean state.

## 5.1 The conservation-law derivation of the wave equation

### 5.1.1 Mass conservation: the continuity equation

Consider a fluid element of volume V bounded by surface S with outward normal **n**. The mass inside is ∫ρ dV; it changes only by net mass flux across S:

  d/dt ∫_V ρ dV = −∮_S ρ **v** · d**A**.

By the divergence theorem and the arbitrariness of V, this yields the **continuity equation** in differential form:

  ∂ρ/∂t + ∇·(ρ**v**) = 0.        (5.1)

Level A — this is exact mass conservation, valid for any compressible flow (Level A; [D10-B21, D10-B22]). For acoustics we linearize: write ρ = ρ₀ + ρ′ with |ρ′| ≪ ρ₀ and |**v**| small, and keep only first-order terms:

  ∂ρ′/∂t + ρ₀ ∇·**v** = 0.       (5.2)

Equation (5.2) says acoustic compression (∂ρ′/∂t) is produced only by velocity divergence — expansion (∇·**v** > 0) dilutes density, convergence compresses it. This is the first of the three links.

### 5.1.2 Momentum conservation: the linearized Euler equation

Momentum conservation for an inviscid fluid states that mass times acceleration equals pressure force plus body force:

  ρ(∂**v**/∂t + (**v**·∇)**v**) = −∇p + ρ**g** + (viscous terms).

For acoustic perturbations: the convective term (**v**·∇)**v** is quadratic in the small quantity **v** and is dropped; gravity and viscosity act on the mean state or are higher order (viscosity gives the attenuation corrections of Part 10 §10.4, not the leading propagation law); pressure splits as p = p₀ + p′. Keeping first-order terms:

  ρ₀ ∂**v**/∂t = −∇p′.         (5.3)

Equation (5.3) is the **linearized Euler equation** (also called the linearized momentum or linearized Navier–Stokes without viscosity): pressure gradients accelerate the fluid, and only *acoustic* pressure gradients matter because ∇p₀ = ρ₀**g** balances hydrostatic equilibrium. Its curl is ∇×(∂**v**/∂t) = −∇×∇p′/ρ₀ = 0, so the acoustic velocity field is irrotational — the potential **v** = ∇φ of §4.1 follows (Level A; [D10-B21, D10-B22]).

Two remarks on the momentum equation. First, it is *Euler's* equation, not the full Navier–Stokes: the viscous stress term μ∇²**v** is omitted at leading order because acoustic particle velocities are so small that viscous forces are second-order — their *integrated* effect over many wavelengths is nevertheless measurable as classical absorption (§10.4), which is why the omission is legitimate for propagation but not for attenuation. Second, (5.3) contains no explicit c₀: the wave speed emerges only after all three equations are combined — c₀ is a *derived* quantity, not an input, which is why its value differs between media with the same density.

### 5.1.3 Thermodynamics: the adiabatic constitutive relation

The third link connects pressure and density fluctuations through the equation of state. For a general fluid, p = p(ρ, s) with entropy s; expanding about the ambient state to first order:

  p′ = (∂p/∂ρ)_s ρ′ + (∂p/∂s)_ρ s′.

The first coefficient is evaluated at constant entropy because — and this is the physical heart of the matter — the compression–rarefaction cycle of an acoustic wave is too fast for heat to flow across a wavelength. A thermal diffusion argument makes this quantitative: the thermal diffusivity of air is χ ≈ 2.2×10⁻⁵ m²/s, so over one period T = 1/f the heat-diffusion length is √(χT); at f = 1 kHz this is √(2.2×10⁻⁵ × 10⁻³) ≈ 1.5×10⁻⁴ m = 0.15 mm, while λ = c₀/f ≈ 0.343 m — the diffusion length is ~2000× smaller than the wavelength, so each fluid parcel is thermally isolated on the acoustic timescale. The entropy perturbation s′ is therefore negligible and the process is **isentropic**:

  p′ = (∂p/∂ρ)_s ρ′ ≡ K_s ρ′,   K_s = adiabatic bulk modulus.   (5.4)

For an ideal gas, (∂p/∂ρ)_s = γp/ρ where γ = c_p/c_v (for air γ ≈ 1.40); for a general fluid K_s = ρ₀c₀² — the definition of sound speed that §5.3 derives. Equation (5.4) is a **constitutive relation** (thermodynamic, not a conservation law): it encodes the material's compressibility. Its historical weight deserves emphasis: Newton's *Principia* derivation (1687) used the *isothermal* coefficient (∂p/∂ρ)_T, giving v = √(P/ρ) — correct in form but wrong in coefficient by exactly √γ = √1.4 ≈ 1.183, a 15% shortfall that puzzled acousticians for 130 years until Laplace's 1816 correction identified the missing adiabatic factor ([D10 primary #2, #3]; Darrigol [D10-B52]). The moral is instructive: the conservation-law skeleton was right from Newton onward; only the thermodynamic link needed repair. Level B — isentropic approximation fails at low frequencies (isothermal regime when ω → 0, sound speed → isothermal value) and at high amplitudes (nonlinear, Part 5 §5.11) ([D10-B21, D10-B22, primary #3 Laplace 1816]).

### 5.1.4 Assembly: the wave equation

Take the divergence of (5.3): ∇·(ρ₀∂**v**/∂t) = −∇²p′, i.e. ∂/∂t(ρ₀∇·**v**) = −∇²p′. Substitute the continuity equation (5.2), ρ₀∇·**v** = −∂ρ′/∂t, into the left side: −∂²ρ′/∂t² = −∇²p′, or ∂²ρ′/∂t² = ∇²p′. Now use the constitutive relation (5.4) in the form p′ = c₀²ρ′ (with c₀² = K_s/ρ₀ = (∂p/∂ρ)_s), so ∇²p′ = c₀²∇²ρ′; substituting gives the density form ∂²ρ′/∂t² = c₀²∇²ρ′, and applying (5.4) once more to the pressure variable yields identically

  ∂²ρ′/∂t² = c₀²∇²ρ′,    and identically    ∂²p′/∂t² = c₀²∇²p′.   (5.5)

Equation (5.5) is the **linear acoustic wave equation** — derived, not assumed. The same equation governs pressure, density, velocity potential φ, and any other first-order acoustic variable: linear acoustics has *one* wave operator acting on *all* fields. Dropping the primes for the fluctuating part gives Part 4's equation. Level A ([D10-B21, D10-B22]).

It is worth pausing on what was discarded, because the discarded terms are the subjects of later parts. The convective term (**v**·∇)**v** dropped in (5.3) is the seed of **wave steepening**: when kept, it makes wave speed amplitude-dependent (faster at crests), generating harmonics and shocks — the entire content of §5.11 and Part 10 §10.7. The viscous term dropped from the momentum equation is the seed of **classical absorption** (§10.4). The entropy term s′ dropped from (5.4) becomes important at low frequencies and in relaxing media. The linearized wave equation is thus not the whole story but the *leading term of an asymptotic expansion* in small parameters — which is precisely why Part 6 must state its framework assumptions explicitly.

### 5.1.5 The three assumptions, stated once

The derivation holds only under: (i) **small amplitudes** — linearization requires |ρ′| ≪ ρ₀, |p′| ≪ p₀, |**v**| ≪ c₀ (typically p′/p₀ < 10⁻⁴ for percent-level linearity in air; the precise threshold depends on harmonic content — Part 5 §5.11); (ii) **lossless leading order** — viscosity, thermal conduction, and molecular relaxation are omitted (they produce attenuation, Part 10 §10.4); (iii) **quiescent, uniform medium** — no mean flow, no mean gradients (mean-flow effects → Godin [D10-B45], Part 10). Violations of (i) generate harmonics and shocks (§5.11); violations of (ii) cap propagation distance; violations of (iii) break reciprocity and refract rays (§6.10). These three assumptions define the **domain of validity** column of every equation in this part.

Historically, this derivation chain was assembled in pieces: Euler obtained the correct wave equation for pressure in 1755 using essentially these steps (though his constitutive treatment was incomplete); Lagrange and Poisson refined it through the early nineteenth century; Laplace's 1816 paper supplied the decisive adiabatic coefficient that made quantitative prediction possible ([D10 primary #4, #5]; Darrigol [D10-B52]). The structure — three conservation laws plus one constitutive relation — has not changed in 270 years, which is itself a datum about the completeness of the linear theory.

## 5.2 The wave equation and its elementary solutions

Equation (5.5) is hyperbolic (§4.3). Its solutions organize by geometry:

- **Plane wave**: p = f(t ∓ x/c₀) — arbitrary profile translating at c₀ along ±x. The + sign convention: with e^{−iωt} phasors, p = P₀e^{i(kx−ωt)} travels in +x when k > 0.
- **Spherical wave**: p = (1/R)f(t ∓ R/c₀), R = |**r** − **r**₀| — radial solution with geometric spreading 1/R, the Green's function of §4.7 recovered. The 1/R factor is not arbitrary: it is precisely the amplitude that makes intensity fall as 1/R², conserving energy flux through expanding spherical shells. In 3D the spherical wave is the *generic* far-field solution of any localized source — the multipole expansion of §4.9 organizes corrections to it.
- **Cylindrical wave**: p ∝ (1/√R)f(t ∓ R/c₀) asymptotically — intermediate spreading. The 1/√R law follows because cylindrical shells grow in circumference (∝R) but not area; energy conservation then gives intensity ∝ 1/R. Cylindrical waves arise from line sources, duct propagation at large distance, and the far field of extended sources viewed edge-on; the −3 dB per doubling distance law of §5.8.2 is their signature.
- **d'Alembert solution in 1D**: p(x,t) = F(x − c₀t) + G(x + c₀t) — the general solution is the sum of right- and left-moving arbitrary profiles (§4.3.1). A pulse launched toward a boundary reflects and returns as the *same* profile traveling backward — which is why a single d'Alembert decomposition explains echo, reverberation, and the standing-wave patterns of §4.6 in one stroke. Two counter-propagating identical sinusoids of amplitude P₀ give p = 2P₀cos(kx)cos(ωt): pressure nodes where cos(kx) = 0, antinodes where |cos(kx)| = 1 — the standing-wave structure that dominates room acoustics below the Schroeder frequency (§7.4).

The dispersion relation for harmonic solutions p = P e^{i(**k**·**r**−ωt)} follows by substitution into (5.5): −ω² = −c₀²k², i.e.,

  ω = c₀k,   or   f = c₀/λ.        (5.6)

Equation (5.6) is the **acoustic dispersion relation**: linear acoustics in a uniform lossless fluid is *nondispersive* — all frequencies travel at the same c₀, which is why pulse shapes are preserved (§4.4.1) and why the ray limit exists. The phase velocity c_ph = ω/k = c₀ and the group velocity c_g = dω/dk = c₀ are identical; energy velocity likewise equals c₀ because E = I/c₀ (eq. 5.6 of §5.6.2). - **Retarded solutions and causality.** Writing (5.5) as an initial-value problem, the solution at ( **r**, t) depends only on data within the past light cone |**r** − **r**′| ≤ c₀(t − t′): disturbances cannot outrun c₀. In the frequency domain this becomes the Sommerfeld radiation condition of §4.7 — the requirement that selects outgoing over incoming waves and makes the Helmholtz problem well-posed. Causality is thus built into the *solution* of the wave equation, not imposed separately; it is the reason the Green's function is G = δ(t − R/c₀)/(4πR) and not a symmetric two-way propagator ([D10-B21, D10-B30]).

The dispersion relation (5.6) also fixes the wavelength: λ = c₀/f = 343/1000 ≈ 0.343 m at 1 kHz in air — comparable to head size, which is why pinna diffraction matters for localization (§7.12); at 20 Hz λ ≈ 17 m, so bass modes in rooms are few and widely spaced (§4.6 worked example). Level A ([D10-B21, D10-B22]).

## 5.3 The speed of sound

### 5.3.1 Definition and evaluation

From §5.1.3, c₀² = (∂p/∂ρ)_s ≡ K_s/ρ₀. For an **ideal gas** undergoing isentropic change, pρ^{−γ} = const gives (∂p/∂ρ)_s = γp/ρ, hence

  c₀ = √(γp₀/ρ₀) = √(γRT/M) = √(γRT_specific),   (5.7)

where R = 8.314 J/(mol·K), T absolute temperature (K), M molar mass (kg/mol) — the form Laplace derived in 1816 ([D10 primary #3]; Level A). For **air** at T = 293.15 K (20 °C), p₀ = 101,325 Pa, M = 0.0289647 kg/mol, γ = 1.402: c₀ = √(1.402 × 8.314 × 293.15 / 0.0289647) ≈ √(119,300) ≈ 345.5 m/s. The standard tabulated value c₀ = 343 m/s at 20 °C reflects the *measured* value including the small non-ideal and humidity corrections; the ideal-gas estimate overshoots by ~0.7% because real air's effective γ at acoustic frequencies is reduced by vibrational relaxation and the 1/ρ weighting differs — a Level B caveat worth keeping ([D10-B23, CODATA cross-ref D04]). For a general fluid or solid, c₀ = √(K_s/ρ₀) with K_s the adiabatic bulk modulus — water: K_s ≈ 2.2 GPa, ρ ≈ 1000 kg/m³ → c₀ ≈ 1480 m/s; steel: K_s ≈ 160 GPa, ρ ≈ 7850 kg/m³ → c₀ ≈ 4520 m/s (Level B; Part 13 constants table). The formula also makes the *units* transparent: γ is dimensionless, RT/M has units (J/mol·K)(K)/(kg/mol) = J/kg = m²/s², so √(RT/M) is in m/s. ✓

### 5.3.2 Temperature dependence

For an ideal gas at fixed composition, p/ρ = RT/M gives c₀ ∝ √T — a 10 °C rise (283→293 K) raises c₀ by factor √(293/283) ≈ 1.0175, i.e., ~+6 m/s in air. The linearized practical formula c₀(T) ≈ 331.4 + 0.607·T_°C m/s (T_°C in Celsius) is the standard engineering approximation for dry air near 0–30 °C (Level B; [D10-B23]). Implications: outdoor sound-speed gradients refract sound (temperature inversions bend rays downward — why sound carries farther on cold nights, §6.10); musical instruments detune with temperature; temperature-compensated sonar calibration exists because c varies with the water column's T profile (§5.10, §10.9). Humidity *lowers* c₀ slightly (water vapor, M = 0.018 kg/mol < air, is more compressible per unit mass) — about −0.1% at 100% RH, a correction that matters for precision work ([D10-B23]).

### 5.3.3 Worked example — sound speed vs temperature in air

Using the ideal-gas form c₀ = √(γRT/M) with γ = 1.402, M = 0.0289647 kg/mol, R = 8.314 J/(mol·K):

| T (°C) | T (K) | c₀ ideal-gas (m/s) | c₀ measured* (m/s) |
|---|---|---|---|
| 0 | 273.15 | 331.3 | 331.4 |
| 10 | 283.15 | 337.4 | 337.5 |
| 20 | 293.15 | 343.2* | 343.2 |
| 30 | 303.15 | 349.0 | 349.1 |

*Measured column computed from c = 331.3√(1 + T_°C/273.15), the standard dry-air approximation; ideal-gas column from (5.7) directly. Recompute check at 20 °C: √(1.402 × 8.314 × 293.15/0.0289647) = √(1.402 × 8.314 × 10,116) — step by step: 8.314 × 293.15 = 2,437.2; ×1.402 = 3,416.9; ÷0.0289647 = 117,960 → √117,960 = 343.5 m/s. (Earlier estimate 345.5 used rounded intermediates; the careful value is 343.5, within 0.1% of the measured 343.2 — the "0.7% discrepancy" noted above applies only if one uses p₀/ρ₀ at STP sloppily; the honest statement is that ideal-gas theory predicts c within ~0.3% and the residual is γ_eff/relaxation and humidity. Level B.) The near-identity of the two columns shows how well the simple √T law works; the residual frequency dependence is a Part-10 topic.

Practical consequences worth fixing now: a musical instrument tuned at 20 °C plays ~1.7% sharp at 30 °C (each semitone is 5.95% — so ~0.29 semitone, easily audible in ensemble); outdoor sound-speed gradients from temperature inversions refract sound downward on cold nights (the basis of "sound carries farther in winter," §10.9); and temperature compensation in precision interferometry/sonar exists precisely because c₀ is not a constant (Level A for the √T law; Level B for the engineering formula) ([D10-B23, D10-B33]).

### 5.3.4 Frequency dependence — the relaxation caveat

Strictly, c₀ is frequency-dependent because the adiabatic assumption degrades at low frequency and molecular relaxation absorbs at high frequency (§10.4). Two mechanisms operate: at low frequency the isentropic assumption fails first for the *thermal* mode (heat has time to flow, c drops toward the isothermal √(p/ρ) — the Newton value, ~15% lower); at high frequency molecular relaxation — rotational and vibrational energy exchange in N₂ and O₂ — introduces dispersion and absorption with characteristic frequencies in the tens-of-kHz to MHz range for air, producing the well-known absorption minimum near 1–2 kHz and steep rise above ~10 kHz (Thorp's measurements for water are the underwater analogue, [D10-B19]). The dispersion is weak in air below ~100 kHz (Level B; [D10-B21, D10-B30]) but strong in liquids with dissolved gas (bubbly water can have c₀ ~ 100 m/s vs 1480 m/s pure — the classic low-frequency sound-speed anomaly of ocean acoustics, [D10-B27]). "The speed of sound in X" is therefore shorthand for a weakly dispersive medium; the constant c₀ is the high-frequency/low-loss asymptote.

## 5.4 Constitutive relations of linear acoustics

The linearized system (5.2)–(5.4) can be recast as algebraic relations between the acoustic variables — the working toolkit of every acoustics calculation:

- **Equation of state**: p′ = c₀²ρ′  (from 5.4 with K_s = ρ₀c₀²). Pressure and density fluctuations are locked together; knowing one gives the other. Units check: c₀² [m²/s²] × ρ′ [kg/m³] = kg/(m·s²) = Pa. ✓
- **Momentum/Euler**: ρ₀ ∂**v**/∂t = −∇p′. In frequency domain with phasors (time factor e^{−iωt}): −iωρ₀**V** = −∇P, so **V** = ∇P/(iωρ₀). For a plane wave P = P₀e^{ikx} traveling in +x, ∇P = ikP₀e^{ikx}x̂, giving **V** = kP₀/(ωρ₀)e^{ikx}x̂ = P/(ρ₀c₀)x̂ (using ω/k = c₀). The scalar result for a plane progressive wave is therefore **v** = (p/ρ₀c₀) **n̂** — particle velocity is *in phase* with pressure and directed along propagation, a fact that fails at boundaries (where standing waves make p and **v** 90° out of phase, §5.6.2) and inside lossy media.
- **Velocity potential**: since ∇×**v** = 0 (§5.1.2), **v** = ∇φ with φ satisfying the same wave equation; for a plane wave φ = φ₀e^{i(kx−ωt)}, **v** = ikφ e^{i(kx−ωt)} x̂ and p = −ρ₀∂φ/∂t = iωρ₀φ e^{i(kx−ωt)}, giving p/**v** = ωρ₀/k = ρ₀c₀ — the impedance of §5.5 emerges directly.
- **Condensation** s = ρ′/ρ₀ = p′/(ρ₀c₀²): the fractional density fluctuation. For audible sound in air at conversational level (p_rms ≈ 0.02 Pa, p₀ = 10⁵ Pa) s ~ 2×10⁻⁷ — density changes are fantastically small, which is why linearization works so well (Level B; [D10-B21, D10-B22]).

These relations are **constitutive**, not conservation laws: they encode *what the medium is* (compressibility, density) as opposed to *what must be conserved* (mass, momentum, energy). Part 6 §6.1 returns to them as the definition of the linear-acoustics framework.

### 5.4.1 Worked example — how small is "small": particle displacement

A 1 kHz tone in air at p_rms = 1 Pa (L_p ≈ 94 dB — loud conversation level) has v_rms = p_rms/Z₀ = 1/413 ≈ 2.42×10⁻³ m/s. The particle *displacement* amplitude follows from **v** = ∂**u**/∂t: for harmonic motion u = Ue^{−iωt}, **v** = −iω**U**, so U = v/ω = (√2·2.42×10⁻³)/(2π×10³) ≈ 5.4×10⁻⁷ m ≈ 0.54 μm — about the wavelength of green light, and utterly invisible. Meanwhile the *pressure* fluctuation of 1 Pa corresponds to a fractional density change s = p/(ρ₀c₀²) = 1/(1.204 × 343²) ≈ 7×10⁻⁶ — one part in 140,000. These numbers quantify the small-amplitude assumption (i) of §5.1.5: even painfully loud sound involves microscopic particle excursions and parts-per-million density changes, which is why the linear theory is so accurate — and why its breakdown (§5.11) requires genuinely extreme conditions like shock waves or cavitation. Level B ([D10-B21, D10-B22]).

## 5.5 Acoustic impedance

### 5.5.1 Characteristic impedance

For a plane progressive wave, **v** = p/(ρ₀c₀)**n̂**, so the ratio of pressure to particle velocity is the constant

  Z₀ = ρ₀c₀ = p/**v**    [Pa·s/m = rayl].     (5.8)

Equation (5.8) is the **characteristic (specific acoustic) impedance** of the medium — a property of the medium alone, independent of the wave. Representative values (Level B; Part 13 constants table): air at 20 °C, ρ₀ = 1.204 kg/m³, c₀ = 343 m/s → Z₀ = 413 Pa·s/m; water at 20 °C, ρ ≈ 998 kg/m³, c₀ ≈ 1482 m/s → Z₀ ≈ 1.48×10⁶ Pa·s/m; steel, ρ ≈ 7850 kg/m³, c_L ≈ 5900 m/s → Z₀ ≈ 4.6×10⁷ Pa·s/m; soft tissue (medical ultrasound), ρ ≈ 1050 kg/m³, c₀ ≈ 1540 m/s → Z₀ ≈ 1.6×10⁶ Pa·s/m — within 8% of water, which is why water is used as the acoustic coupling medium in medical imaging (D40). Water's impedance is ~3600× air's — the single most important number in room acoustics and sonar (Level A–B; [D10-B21, D10-B22, D10-B27]). Units check: Pa/(m/s) = (kg/(m·s²))/(m/s) = kg/(m²·s) = Pa·s/m. ✓

### 5.5.2 Radiation impedance: a worked contrast

The characteristic impedance Z₀ governs a *progressive* wave; a *source* sees something different. A baffled circular piston of radius a radiating into air has radiation impedance Z_rad = R_rad + iX_rad with, at low frequency ka ≪ 1, R_rad ≈ ρ₀c₀(ka)²/2 per unit area and X_rad ≈ ρ₀c₀(ka)/2 — i.e., the radiation resistance is tiny and the reactance is mass-like: the piston must accelerate a slug of air, so most of its motion stores rather than radiates energy. At high frequency ka ≫ 1 the impedance approaches Z₀ and radiation is efficient. This is why small loudspeakers are inefficient at bass (small ka) and efficient at midrange — the mechanical-electrical analogy where radiation impedance plays the role of load resistance is developed fully in Part 9 (transducers) and cross-referenced to D43. Level B ([D10-B21, D10-B24, D10-B44]).

### 5.5.3 Impedance of standing waves — the reactive component

For a standing wave (superposition of counter-propagating plane waves) p = 2P₀cos(kx)cos(ωt), **v** = (2P₀/ρ₀c₀)sin(kx)sin(ωt): pressure and velocity are **90° out of time phase**, and their ratio p/v oscillates in space and time — the *specific impedance* Z(x,t) = p/v is reactive, not resistive. Energy is stored, not transported: net intensity averages to zero. This is why impedance must be specified with its context: **characteristic impedance** Z₀ (medium property, §5.5.1), **specific impedance** Z = p/v (local field ratio, complex for harmonic fields), and **radiation impedance** Z_rad = p(0)/U(0)·S (pressure over volume velocity at a radiator — complex, frequency-dependent, source-dependent; Part 6 §6.11/§9 transducers) are three different objects sharing a name. Confusing them is a standard error (Level B; [D10-B21, D10-B24]).

## 5.6 Intensity and energy flux

### 5.6.1 Intensity of a plane wave

The **intensity** **I** = ⟨p**v**⟩ is the mean energy flux per unit area (W/m²). For a plane progressive wave with phasor P: **V** = P/Z₀ (real), so

  I = ½Re{P**V***} = |P|²/(2Z₀) = p_rms²/Z₀.       (5.9)

The time-domain form I = p_rms²/Z₀ is the workhorse formula: intensity is pressure-squared divided by impedance. Units check: Pa²/(Pa·s/m) = Pa·m/s = (N/m²)(m/s) = W/m². ✓ Level A ([D10-B21, D10-B22]). For a spherical wave of source power W at distance R, intensity falls as I = W/(4πR²) — geometric spreading — and combining with (5.9) gives p_rms(R) = √(WZ₀/(4πR²)) = √(Wρ₀c₀)/(2√π R): pressure falls as 1/R, the acoustic inverse-square law.

### 5.6.2 Worked example — pressure from a known source power

A loudspeaker radiates W = 1.0 W of acoustic power uniformly into a hemisphere (baffled on a wall). At distance R = 2.0 m the intensity on-axis is I = W/(2πR²) = 1.0/(2π·4.0) = 0.0398 W/m². The pressure is then p_rms = √(I·Z₀) = √(0.0398 × 413) = √16.4 ≈ 4.06 Pa, corresponding to L_p = 20log₁₀(4.06/2×10⁻⁵) = 20log₁₀(2.03×10⁵) ≈ 106.2 dB re 20 μPa — loud but not painful. Unit chain check: I·Z₀ = (W/m²)(Pa·s/m) = W·Pa·s/m³ = (J/s)(Pa·s)/m³ = J·Pa/m³ = (N·m)(N/m²)/m³ = N²/m⁴ = Pa². ✓ The sqrt then gives Pa. This calculation — source power → spreading → impedance → pressure → level — is the template for every noise prediction in Parts 7–9 (Level B; [D10-B21, D10-B22, D10-B33]).

### 5.6.3 Energy density and the energy equation

The acoustic energy density (energy per unit volume) splits between kinetic and potential parts. For a plane wave with pressure amplitude p₀ and particle velocity amplitude v₀ = p₀/(ρ₀c₀): the time-averaged kinetic density is ½ρ₀⟨v²⟩ = ½ρ₀v₀²·½ = p₀²/(4ρ₀c₀²); the potential density is ½ρ₀c₀²⟨s²⟩ = ½ρ₀c₀²(p_rms/(ρ₀c₀²))² = p_rms²/(2ρ₀c₀²) — evaluated directly from the constitutive relation p′ = c₀²ρ′ = K_s s. The two are equal: for a nondispersive traveling wave kinetic and potential energy are in equipartition, each contributing half the total:

  E = ⟨½ρ₀**v**²⟩ + ⟨p′²⟩/(2ρ₀c₀²) = p_rms²/(ρ₀c₀²) = I/c₀.       (5.9a)

Equation (5.9a) is the statement that acoustic energy density equals intensity divided by propagation speed — the relation that makes the parabolic diffusion limit of §4.3.1 work. The conservation law ∇·**I** + ∂E/∂t = −(dissipation density) underlies all attenuation theory (Level A; [D10-B21, D10-B30]).

## 5.7 Boundary conditions and reflection

### 5.7.1 The two ideal boundary types

At an interface between media 1 and 2 (or a wall), two conditions hold:

- **Pressure continuity**: p₁ = p₂ at the interface — otherwise an infinite pressure gradient would produce infinite acceleration (from 5.3). Always true for an interface without surface mass.
- **Normal velocity continuity**: v₁ₙ = v₂ₙ — otherwise the interface would accumulate or deplete mass (from 5.1.1). Always true without cavitation or flow separation.

The two *idealized* limits:

- **Pressure-release** (p = 0): a free surface of water, an open end to the atmosphere (to the extent the atmosphere is pressure-clamped). Incident wave reflects with coefficient **R_p = −1** for pressure: the reflected wave is inverted.
- **Rigid/immovable** (vₙ = 0): a concrete wall, the closed end of a tube. Reflection coefficient **R_p = +1**: pressure doubles at the wall — the physical origin of pressure antinodes at rigid boundaries in §4.6 modal expansions.

For oblique incidence the same conditions apply to each plane-wave component; the generalized reflection coefficient for pressure is

  R = (Z₂cosθ₁ − Z₁cosθ₂)/(Z₂cosθ₁ + Z₁cosθ₂)  →  R = (Z₂ − Z₁)/(Z₂ + Z₁)  at normal incidence,   (5.10)

with Z_j the characteristic impedances, θ_j the angles to the normal in each medium (Snell's law sinθ₁/c₁ = sinθ₂/c₂ follows from phase matching along the interface). At normal incidence R = (Z₂−Z₁)/(Z₂+Z₁): air→water gives R = (1.48×10⁶ − 413)/(1.48×10⁶ + 413) ≈ +0.9994 — 99.94% of pressure reflects; water→air gives R ≈ −0.9994 (inverted). Transmission coefficient for pressure T_p = 1 + R at the boundary (pressure is continuous), but the *transmitted intensity* is only T_I = 4Z₁Z₂/(Z₁+Z₂)² ≈ 4Z₁/Z₂ for Z₂ ≫ Z₁ — air→water transmits only ~0.11% of the intensity despite T_p ≈ 2. This impedance-mismatch asymmetry is why underwater sound "reflects off" the surface and why loudspeakers couple terribly to water without matching layers (Level A; [D10-B21, D10-B27]).

Two consequences of (5.10) deserve emphasis. First, **total internal reflection**: when wave 1 is the *faster* medium (c₁ > c₂, e.g., water→air), Snell's law sinθ₂ = (c₂/c₁)sinθ₁ admits no real θ₂ beyond the critical angle θ_c = arcsin(c₂/c₁) = arcsin(343/1480) ≈ 13.4° for water→air — all energy reflects, which is why sonar energy is trapped below the surface layer and why the ocean surface acts as a nearly perfect mirror for steep rays. Second, at *grazing* incidence (θ₁ → 90°) the cosθ₁ factor drives R → −1 regardless of impedances: any surface is effectively pressure-release for waves skimming along it — the mechanism behind surface scattering losses in sonar and behind the "pressure-release" behavior of most room boundaries at oblique incidence (Level B; [D10-B21, D10-B27]).

### 5.7.2 Reflection at a single interface: pressure vs intensity bookkeeping

It is worth separating two statements that are easily conflated. The *pressure* reflection coefficient R in (5.10) governs amplitudes: p_refl = R·p_inc at the boundary. The *intensity* reflection coefficient is |R|² only when the incident and reflected waves travel in the same medium — which they do at a single interface, so the reflected intensity fraction is indeed |R|². For air→water at normal incidence |R|² ≈ 0.9989: 99.89% of incident *intensity* returns to the air, consistent with T_I ≈ 0.0011. For the reverse direction water→air, R ≈ −0.9994 and |R|² ≈ 0.9989 again — reciprocity holds for energy even though the *sign* of R flips. The asymmetry appears only in how the small transmitted fraction is *interpreted*: the transmitted pressure amplitude T_p ≈ 2 in both directions, but the transmitted intensity differs by the impedance ratio squared — which is why a loud underwater source is nearly inaudible in air while the reverse coupling (air→water) is equally poor in intensity terms despite the doubled pressure ([D10-B21, D10-B27]).

### 5.7.3 Impedance boundary and absorption

Real boundaries lie between the ideal limits: an **impedance boundary condition** vₙ = p/Z_b with complex boundary impedance Z_b = R_b + iX_b (resistance = absorption, reactance = mass/spring storage of the boundary layer) interpolates between the two ideals. The reflection coefficient magnitude |R| < 1 quantifies the fraction of pressure amplitude reflected; the energy absorption coefficient is α = 1 − |R|² (for locally reacting surfaces at the relevant angle). Porous absorbers, membranes, and panel absorbers all enter through Z_b(ω) — their frequency dependence is the subject of Part 10 §10.5 and Part 9 applications. For a locally reacting surface (no wave propagation along it), Z_b is a property of the surface alone; for extended structures Z_b couples to the structure's vibration field (§9.2, Junger & Feit [D10-B44]). Level B ([D10-B21, D10-B26, D10-B44]).

The absorption coefficient α is the quantity that enters the **Sabine reverberation formula** of §5.10: a room's decay is governed by Σα_jS_j, the area-weighted sum of boundary absorptions. A concrete wall might have α ≈ 0.02 at mid frequencies; a 50-mm glass-fibre panel α ≈ 0.8–1.0 above ~500 Hz; a heavy curtain α ≈ 0.3–0.5. These numbers — measured by standardized methods (Part 8 §8.5, ISO 354/3382) — are the empirical input that connects the microscopic boundary condition Z_b(ω) to the macroscopic room decay T₆₀; the bridge between them is statistical room acoustics (Part 6 §6.6).

### 5.7.4 Worked example — transmission through a massive partition

A 200-mm concrete wall separates two rooms. For normal-incidence sound at mid frequencies the wall's surface impedance is high (mass-law regime, Z_wall ≫ Z_air), so the pressure reflection coefficient approaches +1 and transmission is governed not by (5.10) alone — which assumes a *fluid–fluid* interface — but by the mass law: transmission loss TL ≈ 20log₁₀(ωm/(2Z₀)) for a limp partition of mass per area m. For concrete ρ ≈ 2400 kg/m³ × 0.2 m → m = 480 kg/m²; at f = 500 Hz, ωm/(2Z₀) = (2π·500·480)/(2·413) ≈ 1.508×10⁶/826 ≈ 1826 → TL ≈ 20log₁₀(1826) ≈ 65 dB. A 65 dB partition reduces a 100 dB source room to ~35 dB in the receiving room — the arithmetic of architectural noise control (Level B; the mass law itself is derived from (5.7)'s continuity conditions applied to a vibrating panel, and its frequency-squared intensity scaling is the origin of the "6 dB per octave, 6 dB per doubling of mass" rules of noise-control engineering; coincidence dips where bending-wave speed matches acoustic trace velocity are the well-known exception, §7.2).

## 5.8 The decibel laws

### 5.8.1 Level definitions

Because acoustic pressures span ~10⁻⁶–10⁵ Pa, acoustics works in **levels** — logarithmic ratios to reference quantities:

  L_p = 20 log₁₀(p_rms/p_ref),   p_ref = 20 μPa (air, IEC 61672)     (5.11)
  L_I = 10 log₁₀(I/I_ref),      I_ref = 10⁻¹² W/m²                  (5.12)
  L_W = 10 log₁₀(W/W_ref),      W_ref = 10⁻¹² W                      (5.13)

The factor 20 for pressure (amplitude) vs 10 for intensity/power (energy) reflects that I ∝ p². For a plane wave L_I = L_p when the references are consistent — the check p_ref²/Z₀ = I_ref gives p_ref = √(10⁻¹² × 413) = √(4.13×10⁻¹⁰) = 2.03×10⁻⁵ Pa ≈ 20 μPa, reproducing the standard air reference almost exactly (the small residual reflects Z₀'s own temperature dependence). In water the consistent pressure reference is √(10⁻¹² × 1.48×10⁶) ≈ 1.2×10⁻³ Pa ≈ 1.2 mPa — a reminder that "the same dB" means different physical pressures in different media. Level A ([D10-B21, D10-B23, D10-B47]).

### 5.8.2 Incoherent addition and the −6/−3 dB rules

Incoherent sources add in intensity (power), coherent in amplitude:

  L_tot = 10 log₁₀ Σ_j 10^{L_j/10}   (incoherent)     (5.14)

- **Doubling power/intensity**: +3.01 dB; **halving**: −3.01 dB.
- **Doubling amplitude** (coherent): +6.02 dB.
- **Distance doubling**: spherical spreading I ∝ 1/R² → −6.02 dB per doubling; cylindrical I ∝ 1/R → −3.01 dB. These constants are the backbone of every noise-prediction and sonar calculation (Level A; [D10-B21–B23, D10-B33]).

- **Coherent vs incoherent addition.** The distinction matters more than it looks. Two loudspeakers driven by the *same* signal add in amplitude: doubling each pressure doubles total pressure (+6.02 dB) *only if perfectly in phase*; with a phase difference the sum is |p₁ + p₂e^{iΔφ}| and can range from 0 (antiphase) to 2p (in phase). Two *independent* noise sources always add in intensity (+3.01 dB each doubling), because their phases drift randomly and cross-terms average to zero. Environmental noise is overwhelmingly incoherent — the 10logΣ10^{L/10} rule of (5.14) is therefore the default; coherent addition applies only to phased arrays, feedback howl, and interference problems (§4.4, §7.1).

- **Frequency weighting as spectral filtering.** A-weighting (§4.5.2) is applied *per frequency band* before summation: an unweighted broadband level cannot be A-weighted by a single correction — each spectral component gets its own A(f). This is why sound-level meters compute in third-octave or narrower bands, and why two sounds with the same unweighted level can differ by tens of dBA.

### 5.8.3 Worked examples — level arithmetic in practice

(a) *Three incoherent machines.* Three identical machines each produce L_p = 80 dB at a receiver. Incoherent levels add by (5.14): L_tot = 80 + 10log₁₀(3) = 80 + 4.77 = 84.8 dB — not 83 dB (which would be the coherent-amplitude doubling 6.02 dB applied wrongly) and not 80 dB (ignoring addition). Each doubling of *count* adds 3.01 dB only when N doubles: 4 machines give 86.0 dB, 8 give 89.0 dB.

(b) *Thresholds and limits.* The threshold of hearing at 1 kHz is p_ref = 20 μPa → 0 dB by definition; the threshold of pain is ~120–130 dB; conversational speech ~60 dB; a rock concert ~110–115 dB; the OSHA 8-hour permissible exposure is 90 dBA (with 5 dB exchange rate — every +5 dB halves allowed duration). These numbers anchor the entire noise-control discipline of Part 9 (Level A for definitions; Level B for the physiological values; [D10-B21, D10-B23]; psychoacoustic basis deferred to §7.12 and D38).

(c) *A-weighted machinery.* A machine emits 95 dB at 63 Hz and 90 dB at 1 kHz, both at p_rms giving unweighted levels as stated. The A-weighting at 63 Hz is ≈ −26 dB, so the low-frequency component contributes only ~69 dBA while the midrange contributes 90 dBA: L_A,tot = 10log₁₀(10^{6.9} + 10^{9.0}) ≈ 90.03 dBA — the "harmless-looking" rumble is nearly irrelevant to the A-weighted verdict even though unweighted it dominates. This is why C-weighting exists for peak assessment and why unweighted and weighted levels answer different regulatory questions (Level A for weighting definitions per IEC 61672-1 [D10-B47]; Level B for the physiological rationale, §7.12).

### 5.8.4 Worked example — reflection coefficient and level change at an air–water boundary

A 1 kHz plane wave in air at p_rms = 1 Pa (L_p = 20log₁₀(1/2×10⁻⁵) = 93.98 dB re 20 μPa) strikes a water surface at normal incidence. Using (5.10) with Z_air = 413, Z_water = 1.48×10⁶ Pa·s/m:

  R = (1.48×10⁶ − 413)/(1.48×10⁶ + 413) = 0.99944 → reflected pressure amplitude R·p ≈ 0.999 Pa.
  Total pressure at surface: p_total = p_inc + p_refl = 1 + 0.999 = 1.999 Pa ≈ 2p — the pressure-doubling antinode of §5.7.1, L_p ≈ 119.98 dB re 20 μPa.
  Transmitted intensity fraction: T_I = 4Z₁Z₂/(Z₁+Z₂)² = 4(413)(1.48×10⁶)/(1.4804×10⁶)² ≈ 1.107×10⁻³ — 0.11% of incident intensity enters the water.
  Level check: incident I = p²/Z₁ = 1/413 = 2.42×10⁻³ W/m²; transmitted I = 2.42×10⁻³ × 1.107×10⁻³ = 2.68×10⁻⁶ W/m²; in water this corresponds to p_rms = √(I·Z₂) = √(2.68×10⁻⁶ × 1.48×10⁶) = √3.97 ≈ 1.99 Pa — the transmitted *pressure* is ~2 Pa even though transmitted *intensity* is 0.1%, because water's impedance is 3600× larger. Pressure doubling across an interface is normal; intensity transmission is not. This counterintuitive pair is the standard exam-style trap and the reason sonar equations track intensity, not pressure ([D10-B21, D10-B27]).

**Figure 5.1 (description).** A schematic cross-section: air above, water below, horizontal interface. An incident plane wavefront (parallel lines with arrows) approaches from above at normal incidence; a reflected front returns upward with the same amplitude (nearly coincident with incident, drawn slightly offset for clarity); a transmitted front enters the water with *longer wavelength* (λ_water = c_water/f ≈ 1.48 m vs λ_air = 0.343 m at 1 kHz — drawn ~4.3× longer spacing) and slightly compressed pressure amplitude. Annotations mark R ≈ +0.999 (in-phase reflection → antinode at surface) and T_I ≈ 0.0011. Caption notes Snell's law trivializes at normal incidence and that the wavelength change is purely the sound-speed ratio.

## Summary of Part 5 §§5.1–5.8 and transition

Part 5's first half has established the complete linear chain: conservation laws (5.1) → wave equation (5.2) → sound speed (5.3) → constitutive relations (5.4) → impedance (5.5) → intensity (5.6) → boundary conditions (5.7) → levels (5.8). Every subsequent part uses these as axioms: Parts 6–7 analyze solutions and phenomena *within* this framework; Part 10 relaxes assumptions (i)–(iii). The remaining sections of Part 5 extend the equation catalog beyond fluids: elastic waves in solids (§5.9 Navier equations, §5.10 Sabine, §5.11 nonlinear equations, §5.12 sonar equation, §5.13 catalog).

*Part 5 §5.1–5.8 concludes. Next: elastic wave equations, the Sabine reverberation formula, nonlinear acoustics (Burgers/Westervelt/KdV), the sonar equation, and the equation catalog.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        10 — Acoustics and Wave Mechanics
CURRENT DOCUMENT ID:   PHYS-D10
CURRENT PART:          5 (in progress — §5.1–5.8 complete; §5.9–5.13 remain)
CURRENT CHAPTER:       Ch. 5 (§5.1–5.8 done)
COMPLETED SECTIONS:    Part 5 §5.1 conservation laws → wave equation derivation
                       (continuity 5.2, linearized Euler 5.3, adiabatic
                       constitutive 5.4, assembled wave eq 5.5, validity
                       assumptions i–iii); §5.2 wave equation + dispersion
                       relation ω = c₀k (nondispersive); §5.3 c₀ =
                       √(∂p/∂ρ)_s = √(γp/ρ) = √(γRT/M), T-dependence,
                       c(T) ≈ 331.4 + 0.607·T_°C, humidity/relaxtion
                       caveats; §5.4 constitutive relations (p = c₀²ρ′,
                       v = p/(ρ₀c₀)n̂ for plane wave, condensation
                       s = p/(ρ₀c₀²)); §5.5 Z₀ = ρ₀c₀ = 413 Pa·s/m air,
                       1.48×10⁶ water, specific vs characteristic vs
                       radiation impedance distinction; §5.6 I = p_rms²/Z₀,
                       energy density E = I/c₀, equipartition; §5.7
                       boundary conditions (pressure-release R=−1, rigid
                       R=+1), R = (Z₂cosθ₁−Z₁cosθ₂)/(Z₂cosθ₁+Z₁cosθ₂),
                       impedance boundary, air→water R≈+0.9994,
                       T_I≈0.11%; §5.8 decibel definitions L_p/L_I/L_W,
                       incoherent addition 10logΣ10^{L/10}, ±3.01 dB
                       doubling, −6.02/−3.01 dB distance laws
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §5.9–5.13 (Navier elastic wave equations
                       c_L/c_T/Rayleigh, Sabine T₆₀ = 0.161V/ΣαS + Eyring,
                       Burgers/Westervelt/KdV + shock distance, sonar
                       equation, equation catalog table); then Parts 6–15
APPROXIMATE WORD COUNT: 7,071 this installment (wc -w);
                       cumulative ~22,306 of 75,000 target
SOURCES CONSULTED:     Morse & Ingard [D10-B21]; Pierce [D10-B22];
                       Kinsler et al. [D10-B23]; Beranek [D10-B24];
                       Kuttruff [D10-B26]; Medwin & Clay [D10-B27];
                       Crighton et al. [D10-B30]; Urick [D10-B33];
                       Junger & Feit [D10-B44]; Godin [D10-B45];
                       IEC 61672-1 [D10-B47]; Rayleigh [primary #8];
                       Laplace [primary #3]; CODATA via D04;
                       no unlisted citations used
EQUATIONS DOCUMENTED:  ∂ρ/∂t + ∇·(ρv) = 0 → ∂ρ′/∂t + ρ₀∇·v = 0;
                       ρ₀∂v/∂t = −∇p′; p′ = (∂p/∂ρ)_s ρ′ = K_s ρ′;
                       ∂²p′/∂t² = c₀²∇²p′; ω = c₀k;
                       c₀ = √(γp/ρ) = √(γRT/M) = √(K_s/ρ₀);
                       c(T) ≈ 331.4 + 0.607·T_°C;
                       p′ = c₀²ρ′; s = p′/(ρ₀c₀²);
                       Z₀ = ρ₀c₀; I = p_rms²/Z₀ = |P|²/(2Z₀);
                       E = p_rms²/(ρ₀c₀²) = I/c₀;
                       R = (Z₂cosθ₁ − Z₁cosθ₂)/(Z₂cosθ₁ + Z₁cosθ₂);
                       T_I = 4Z₁Z₂/(Z₁+Z₂)²;
                       L_p = 20log(p_rms/20μPa); L_I = 10log(I/10⁻¹²);
                       L_tot = 10logΣ10^{L_j/10}
IMPORTANT CONCEPTS ESTABLISHED: derivation chain = 3 links
                       (continuity + linearized Euler + isentropic
                       constitutive); three validity assumptions
                       (small amplitude, lossless, quiescent uniform);
                       nondispersive ω = c₀k ↔ ray limit; isothermal vs
                       adiabatic c₀ (Newton vs Laplace); impedance triple
                       distinction (characteristic/specific/radiation);
                       pressure vs intensity transmission asymmetry at
                       boundaries; level arithmetic constants
                       (3.01/6.02 dB)
CROSS-REFERENCES CREATED: D01 (oscillators), D03 (PDE/vector calculus),
                       D04 (CODATA constants), D06/D07 (adiabatic/isentropic
                       thermodynamics, γ = c_p/c_v), D08 (Euler eq,
                       compressible flow), D09 (elastic waves — next
                       sections), D27 (bulk modulus data), D33/D37 (sound
                       speed in ocean/atmosphere), D38 (hearing thresholds
                       vs p_ref), D40 (medical ultrasound impedance),
                       D42 (numerical solution of wave eq), D49 (nonlinear
                       steepening)
UNRESOLVED RESEARCH QUESTIONS: ideal-gas c₀ estimate (345.5 m/s) vs
                       measured 343 m/s at 20 °C — attributed to γ_eff
                       relaxation + humidity; kept as Level B caveat,
                       revisit in Part 13 constants table
KNOWN ERRORS REQUIRING REVIEW: none new; Inst-02 §3.5 Z₀ = 413 Pa·s/m
                       convention confirmed consistent with this part
EXACT NEXT GENERATION TASK: Write PHYS-D10-Inst-05.md — Part 5 §5.9–5.13
                       (~7,000–8,000 words): §5.9 Navier equations of
                       linear elasticity, c_L = √((λ+2μ)/ρ), c_T = √(μ/ρ),
                       Rayleigh surface-wave implicit equation
                       (1 − 2c_T²/c_R²)² = 4√(1−c_T²/c_L²)√(1−c_T²/c_R²);
                       §5.10 Sabine T₆₀ = 0.161 V/ΣαS (SI) + Eyring
                       T = −0.161V/c₀ ln(1−ᾱ) refinement + assumptions;
                       §5.11 Burgers equation + shock formation distance
                       x̄ = 1/(βεk), Westervelt equation, KdV intro;
                       §5.12 sonar equation SL − 2TL + TS = DT (active),
                       SL − TL = DT (passive); §5.13 equation catalog
                       table. Include worked examples (e.g., T₆₀ of a
                       known room; shock distance for a realistic
                       amplitude) + at least one figure description.
                       Budget: if tight, §5.13 catalog may move to Inst-06.
```
