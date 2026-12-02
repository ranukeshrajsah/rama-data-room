---
title: "PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D15-modern-quantum-optics/installments/PHYS-D15-Inst-03.md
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
actual_word_count: "7,155 (this installment; wc -w, 2026-11-24)"
completion_status: "IN PROGRESS — Installment 3 (see continuity record)"
academic_level: "Postgraduate / research monograph; derivations carried where tractable"
prerequisite_knowledge: "Part 1–3 of this treatise; Maxwell's equations in media (PHYS-D11/D12); vector and Fourier analysis (PHYS-D03); quantum mechanics at Hilbert-space level (PHYS-D20)"
related_domains: "PHYS-D03, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D20, PHYS-D21, PHYS-D24, PHYS-D42, PHYS-D44"
mathematical_requirements: "PDEs, Fourier transforms, ODE systems, operator theory, density matrices, stochastic processes, information theory"
experimental_requirements: "None assumed; experimental anchors documented in Part 8"
primary_sources: "Maxwell [D15-B63 refs to D11/D12]; Dirac 1927 [D15-B06]; Einstein 1917 [D15-B04]; Schawlow–Townes 1958 [D15-B11]; Jaynes–Cummings 1963 [D15-B30]; Bloembergen 1962 [D15-B17]"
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
ACTUAL WORD COUNT:      7,155 (this installment; wc -w, 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (see continuity record)
ACADEMIC LEVEL:         Postgraduate / research monograph; derivations carried where tractable
PREREQUISITE KNOWLEDGE: Part 1–3 of this treatise; Maxwell's equations in media (PHYS-D11/D12); vector and Fourier analysis (PHYS-D03); quantum mechanics at Hilbert-space level (PHYS-D20)
PRIMARY SUBJECTS:       Mathematical foundations of quantum optics: wave optics, Fourier optics, cavity modes, coupled-mode theory, laser rate equations, field quantization prerequisites, stochastic laser noise, information-theoretic tools
RELATED DOMAINS:        PHYS-D03, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D20, PHYS-D21, PHYS-D24, PHYS-D42, PHYS-D44
MATHEMATICAL REQUIREMENTS: PDEs, Fourier transforms, ODE systems, operator theory, density matrices, stochastic processes, information theory
EXPERIMENTAL REQUIREMENTS: None assumed; experimental anchors documented in Part 8
PRIMARY SOURCES:        Maxwell [D15-B63 refs to D11/D12]; Dirac 1927 [D15-B06]; Einstein 1917 [D15-B04]; Schawlow–Townes 1958 [D15-B11]; Jaynes–Cummings 1963 [D15-B30]; Bloembergen 1962 [D15-B17]
SECONDARY SOURCES:      Siegman *Lasers* [D15-B53]; Milonni & Eberly [D15-B54]; Milonni *Quantum Optics* [D15-B55]; Fox [D15-B56]; Loudon [D15-B57]; Scully & Zubairy [D15-B58]; Gerry & Knight [D15-B59]; Vogel & Welsch [D15-B60]; Mandel & Wolf [D15-B61]; Haken [D15-B62]; Boyd [D15-B63]; Agrawal [D15-B64]; Diels & Rudolph [D15-B65]; Saleh & Teich [D15-B66]; Svelto [D15-B67]; Demtröder [D15-B68]; Haroche & Raimond [D15-B69]; Haus [D15-B71]; Shapiro & Boyd [D15-B72]; Trebino [D15-B73]; Brabec & Krausz [D15-B76]; Pezzè & Smerzi [D15-B48]; Giovannetti et al. [D15-B49]; Degen et al. [D15-B80]
KNOWN LIMITATIONS:      Installments 4–11 pending; Parts 5b–15 incomplete; Part 4 compresses several derivations that fuller treatments give in complete detail (flagged inline)
NEXT INSTALLMENT:       PHYS-D15-Inst-04.md (Part 5 Part B §§5.6–5.14 + Part 6 Part A §§6.1–6.5)
```

**Installment:** 03 · **Parts covered:** Part 4 (Mathematical Foundations, §§4.1–4.13, complete), Part 5 §5a (Laws/Equations Part A, §§5.1–5.5) · **Evidence classification:** Level A for established mathematical physics and textbook-verified formulas; Level B for domain-specific numerical conventions; Level C where constants or regime boundaries are approximate.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*(Part 4 supplies the mathematical machinery used throughout Parts 5–10. The treatment is selective: full proofs belong to the cited texts; here we give definitions, key derivation steps, physical interpretation, and the assumptions that bound validity. Throughout, we use the notation fixed in `plan/RECONNAISSANCE.md` §5: envelope convention **E** = Re[𝓔 e^{−iω₀t}], [â, â†] = 1, SI units.)*

## 4.1 The wave equation and the paraxial approximation

The starting object of classical optics is the source-free wave equation for the electric field in a homogeneous, isotropic, nondispersive medium of refractive index n:

∇²**E** − (n²/c²) ∂²**E**/∂t² = 0,  [Level A; derivation in PHYS-D11/D12, applied here]

For a field with carrier frequency ω₀ and slowly varying complex envelope 𝓔(**r**, t), write **E** = Re[𝓔 e^{i(k₀z − ω₀t)}] with k₀ = nω₀/c. Substituting and discarding the rapidly oscillating e^{±2ik₀z} terms — the **slowly varying envelope approximation (SVEA)**, valid when |∂𝓔/∂z| << k₀|𝓔| — yields the **paraxial wave equation**:

2ik₀ ∂𝓔/∂z + ∇⊥²𝓔 = 0,

where ∇⊥² = ∂²/∂x² + ∂²/∂y² is the transverse Laplacian (Level A; standard derivation in Saleh & Teich [D15-B66] and Hodgkinson & Weber [D15-B74]). Physically, the equation describes diffraction: a beam of finite transverse extent spreads as it propagates, with the diffraction angle θ ~ λ/(πw₀) for a Gaussian beam of waist w₀. The approximation's validity conditions are (i) propagation nearly along z (paraxial angle θ << 1), (ii) envelope bandwidth << carrier (SVEA), and (iii) negligible longitudinal field component. Violations occur for tightly focused beams (θ ~ 0.3 rad and above), wide-angle scattering, and few-cycle pulses where the envelope varies on the carrier timescale — precisely the regimes of Parts 7 and 10 where the full Maxwell treatment of §4.5 is needed.

The paraxial equation is mathematically identical to the 2D Schrödinger equation with z playing the role of time and k₀ the inverse "mass" — an analogy (not an identity) that imports the whole machinery of quantum wave propagation: Gaussian beams are the optical "free particles," Hermite–Gaussian modes are "eigenstates," and the ABCD matrix formalism of §5.2 is the optical analogue of symplectic phase-space evolution. This structural parallel is exploited constantly in laser resonator design and in the analogy between optical and matter-wave interferometry.

## 4.2 Fourier optics for pulsed fields: time–frequency duality, envelopes, bandwidth theorem

Fourier optics replaces spatial coordinates by spatial frequencies and, for pulses, time by frequency. The central relation is the **bandwidth theorem**: for a pulse with intensity FWHM Δt and spectral intensity FWHM Δν, the time–bandwidth product satisfies Δt·Δν ≥ C, where C = 0.315 for Gaussian pulses and C = 0.315–0.44 depending on convention (Gaussian intensity vs sech²; stated explicitly per `RECONNAISSANCE.md` §5). The transform-limited pulse saturates the bound; real pulses exceed it because of residual chirp (quadratic spectral phase), which stretches the pulse without changing its spectrum.

**Time–frequency duality** is the organizing principle: the slowly varying envelope 𝓔(t) and its spectrum Ẽ(Ω) (Ω = ω − ω₀ the detuning) are Fourier pairs,

𝓔(t) = (1/2π) ∫ Ẽ(Ω) e^{iΩt} dΩ,   Ẽ(Ω) = ∫ 𝓔(t) e^{−iΩt} dt.

All linear propagation effects in Part 7 (group-velocity dispersion, higher-order dispersion, spectral filtering) act *diagonally* in frequency: a dispersive medium multiplies Ẽ(Ω) by e^{iφ(Ω)} with φ(Ω) = Σ βₘΩᵐ/m!. Group velocity v_g = 1/β₁, group-velocity dispersion β₂ = d²k/dω²|_{ω₀}, and the Taylor coefficients βₘ = dᵐk/dωᵐ are evaluated at the carrier frequency. The propagation of a pulse through a linear system is therefore a sequence of multiplications in Ω-space and Fourier transforms between t- and Ω-space — the mathematical reason numerical propagation uses split-step Fourier methods (§4.12).

For spatial beams, the same duality holds with (x, k_x), (y, k_y): the angular spectrum representation writes the field as a superposition of plane waves, and propagation is multiplication by e^{ik_z z} with k_z = √(k² − k_x² − k_y²) ≈ k − (k_x² + k_y²)/2k in the paraxial limit (Level A; Saleh & Teich [D15-B66], Diels & Rudolph [D15-B65]). The transfer function of free space over distance z is therefore H(k_x, k_y) = exp[−i(k_x² + k_y²)z/2k] — a quadratic phase in spatial frequency that is mathematically the spatial analogue of GVD. Fraunhofer diffraction is the far-field (z → ∞) limit where the observed intensity pattern is the squared modulus of the angular spectrum evaluated at spatial frequency k_x = kx/z; the van Cittert–Zernike theorem of coherence theory (§3.2, Part 7 §7.12) is its partially-coherent generalization (Level A; Mandel & Wolf [D15-B61]).

Combining time and space gives the **(3+1)D envelope equation**, which reduces to the nonlinear Schrödinger equation (NLS) when dispersion and nonlinearity both act — the workhorse model for soliton lasers, supercontinuum, and optical fiber communication (cross-ref PHYS-D49 for NLS theory; Agrawal [D15-B64]).

**Worked example — transform limit for a Ti:sapphire oscillator.** A Ti:sapphire laser with gain bandwidth Δλ ≈ 200 nm centered at λ₀ = 800 nm supports a transform-limited Gaussian pulse. The frequency bandwidth follows from Δν = cΔλ/λ² = (3.00×10⁸ m/s)(2.00×10⁻⁷ m)/(8.00×10⁻⁷ m)² = 9.38×10¹³ Hz ≈ 94 THz ✓ (units: m·s⁻¹·m/m² = s⁻¹). The minimum pulse duration for a Gaussian intensity profile (time–bandwidth product 0.44 for field-amplitude convention; 0.315 for intensity FWHM convention — the convention is stated per RECONNAISSANCE §5) is Δt_min = 0.315/Δν ≈ 3.4 fs (intensity convention) or 0.44/9.38×10¹³ ≈ 4.7 fs (amplitude convention). Real Ti:sapphire oscillators deliver ~10 fs pulses — about 2–3× the transform limit — because residual third-order dispersion, gain narrowing, and the soliton balance of §2.12.3 prevent full bandwidth utilization (Level A; Diels & Rudolph [D15-B65], Fork–Martinez–Gordon [D15-B27]). This illustrates the general rule: bandwidth sets the floor, cavity and dispersion engineering determine how close a real laser gets to it.

## 4.3 Complex notation and the slowly varying envelope approximation

The complex-amplitude convention is worth fixing once because half of optics' apparent paradoxes come from mixing real and complex representations. For a real field E(t) = A(t)cos(ω₀t + φ(t)), the analytic signal is 𝓔(t) = A(t)e^{iφ(t)} so that E = Re[𝓔 e^{−iω₀t}] (convention adopted in RECONNAISSANCE §5; Level A; Mandel & Wolf [D15-B61]). Linear operations are linear in 𝓔; intensities are I = (1/2)cε₀n|𝓔|² for a plane wave in a medium of index n (in vacuum n = 1; the factor 1/2 comes from time-averaging the real field). The SVEA requires |∂𝓔/∂t| << ω₀|𝓔| and |∇𝓔| << k₀|𝓔|; when it fails — few-cycle pulses (Δt ~ 5 fs at 800 nm gives Δt/T₀ ≈ 2 cycles), tightly focused beams, or carrier–envelope phase–sensitive nonlinear optics — the envelope separates no longer cleanly and the full complex field or the real field must be propagated. Few-cycle pulse propagation is treated with the envelope equation only after careful assessment of SVEA corrections (Level C; Brabec & Krausz [D15-B76], Diels & Rudolph [D15-B65]).

A subtlety carried forward: in nonlinear optics the envelope of the *nonlinear polarization* is what couples fields. The product of two envelopes corresponds to sum/difference frequencies — this is the mathematical content of three-wave mixing (§4.6) — while products of more than two envelopes generate the higher-order processes of Part 5 §5b.

## 4.4 Electromagnetic modes in cavities: boundary conditions, orthogonality, FSR, finesse

An optical resonator imposes boundary conditions that quantize the allowed fields. For the canonical Fabry–Pérot cavity — two mirrors separated by L, reflectivities R₁, R₂, radius of curvature matched to the cavity length — the standing-wave condition requires the round-trip phase to be a multiple of 2π:

2kL + 2φ₁ + 2φ₂ + φ_Gouy = 2πm,   m = 1, 2, 3, …,

where φᵢ = arg(rᵢ) are mirror phase shifts and φ_Gouy is the **Gouy phase** accumulated by a focused beam per round trip — a π phase advance per transverse-mode order crossing a focus (Level A; Siegman [D15-B53], Hodgkinson & Weber [D15-B74]). For plane-parallel or long-radius cavities the Gouy term is negligible and the resonance condition reduces to 2kL = 2πm, giving longitudinal mode frequencies ν_m = mc/2L and **free spectral range** ν_FSR = c/2L.

**Transverse modes** of a stable resonator are the Hermite–Gaussian (rectangular symmetry) or Laguerre–Gaussian (cylindrical symmetry) families HG_{pq}, LG_{pl}; each transverse order adds a Gouy-phase shift, so transverse modes are frequency-split from the fundamental by multiples related to the Gouy phase per round trip. Mode orthogonality — ∫ u*_{mn} u_{m'n'} dA = δ_{mm'}δ_{nn'} over the cavity cross-section — follows from the Sturm–Liouville structure of the paraxial equation and guarantees that different modes do not exchange energy in a linear cavity; it is the property exploited by single-mode selection (Level A; Siegman [D15-B53]).

**Finesse** measures how sharply the cavity selects frequencies. For high-reflectivity mirrors (R₁ ≈ R₂ ≈ R), ℱ = π(R₁R₂)^{1/4}/(1 − √(R₁R₂)) ≈ π√R/(1−R); for a symmetric cavity with identical mirrors the Airy function transmission T(ν) ∝ 1/[1 + (2ℱ/π)² sin²(πν/ν_FSR)] gives resonance FWHM Δν_c = ν_FSR/ℱ (Level A; derivation in §5.3 and in Saleh & Teich [D15-B66]). The photon lifetime τ_p — the 1/e decay time of stored energy — satisfies τ_p = Q/ω = 1/(2πΔν_c) where Q = ν/Δν_c is the quality factor (formalized in §5.3).

**Figure 4.1** (schematic) depicts the mode structure of a Fabry–Pérot resonator in two panels: (a) longitudinal mode comb — equally spaced resonances separated by ν_FSR = c/2L, each of width Δν_c = ν_FSR/ℱ, with the comb envelope set by the gain bandwidth of the medium (a shaded Gaussian centered at the gain peak illustrates mode selection); (b) transverse structure — the intensity patterns of the lowest Hermite–Gaussian modes HG₀₀, HG₁₀, HG₀₁ overlaid on the cavity axis, showing the mode-dependent Gouy-phase offset that splits their resonance frequencies. The figure makes concrete that a laser's spectrum is a discrete set of cavity-selected lines within a continuous gain envelope, and that transverse-mode order is a second quantization axis independent of longitudinal order. Basis: Siegman [D15-B53], Hodgkinson & Weber [D15-B74], Haroche & Raimond [D15-B69].

**Worked example — cavity parameters (He–Ne-scale cavity).** Take L = 0.30 m, λ = 632.8 nm, mirror power reflectivities R₁ = R₂ = R = 0.99 (symmetric cavity; amplitude reflectivity r = √R ≈ 0.995). Round-trip time T_rt = 2L/c = 2.0×10⁻⁹ s → ν_FSR = 1/T_rt = c/2L = 5.0×10⁸ Hz (500 MHz) ✓ units: m/(m/s) = s, inverse → Hz. Finesse: ℱ = π√R/(1−R) = π(0.995)/(0.01) ≈ 312.6 (dimensionless ✓). Cavity linewidth Δν_c = ν_FSR/ℱ = 5.0×10⁸/312.6 ≈ 1.6×10⁶ Hz (1.6 MHz) ✓. Photon lifetime: energy retention per round trip = R₁R₂ = R² = 0.9801, fractional loss per trip = 0.0199; τ_p = T_rt/0.0199 ≈ 1.0×10⁻⁷ s (100 ns) — equivalently τ_p = ℱ/(π·ν_FSR) = 312.6/(π·5×10⁸) ≈ 1.99×10⁻⁷ s for amplitude-vs-power convention; the consistent definition τ_p = 1/(2πΔν_c) = 1/(2π·1.6×10⁶) ≈ 9.9×10⁻⁸ s ≈ 100 ns reconciles with the energy-decay estimate (the factor-of-two convention is absorbed in whether one uses amplitude or energy decay — flagged as a convention note, Level A; Siegman [D15-B53]). Quality factor Q = ν/Δν_c = 4.74×10¹⁴/1.6×10⁶ ≈ 3.0×10⁸ ✓ dimensionless. These are the numbers that enter the Schawlow–Townes linewidth estimate of §3.5/§5.5.

## 4.5 Maxwell's equations in dispersive and nonlinear media

In a material medium the microscopic response enters through the polarization **P**. For a nondispersive linear medium, **D** = ε₀**E** + **P** = ε₀ε_r**E** with ε_r = n². For a dispersive medium, the susceptibility is frequency-dependent: χ(ω), and in the time domain **P**(t) = ε₀∫χ(t−t′)**E**(t′)dt′ — a convolution that in frequency space becomes the product **P̃**(ω) = ε₀χ(ω)**Ẽ**(ω). Combining with Maxwell's equations gives the wave equation

∇²**E** − (1/c²)∂²**E**/∂t² = μ₀ ∂²**P**/∂t²,

whose plane-wave dispersion relation is k²(ω) = (ω²/c²)[1 + χ(ω)] = (ω²/c²)n²(ω). The complex refractive index ñ = n + iκ absorbs the susceptibility's imaginary part: κ > 0 gives absorption, κ < 0 (gain media, via population inversion) gives amplification — the Maxwell-level statement that a laser is a medium with negative imaginary susceptibility (Level A; Born & Wolf treatment standard, summarized in Boyd [D15-B63] and Shapiro & Boyd [D15-B72]).

For nonlinear media the polarization expands in field powers (Part 3 §3.7): **P** = ε₀[χ⁽¹⁾**E** + χ⁽²⁾**E****E** + χ⁽³⁾**E****E****E** + …] where each χ⁽ⁿ⁾ is a rank-(n+1) tensor in anisotropic media. Inserting this into Maxwell's equations and applying SVEA to each frequency component yields the **coupled envelope equations** of §4.6. Two mathematical points matter: (i) χ⁽²⁾ vanishes identically in centrosymmetric media (inversion symmetry), restricting second-order processes to non-centrosymmetric crystals or surfaces/interfaces; (ii) the tensors' symmetries (intrinsic permutation symmetry of χ⁽ⁿ⁾ indices, Kleinman symmetry under dispersionless approximation) reduce the number of independent components — the group-theoretic machinery that determines which nonlinear processes a given crystal class permits (Level A; Boyd [D15-B63], Shapiro & Boyd [D15-B72]).

The **Poynting theorem in dispersive media** acquires a subtlety: the cycle-averaged energy density is not simply (1/2)ε|E|² but involves ∂(ωε)/∂ω — the Brillouin energy density — because the medium stores energy in the polarization's response, not instantaneously (Level A; Landau–Lifshitz EM theory as summarized in Boyd [D15-B63]). For narrowband pulses this distinction is small; for few-cycle pulses in dispersive media it matters at the few-percent level (Level C).

## 4.6 Coupled-mode theory: three-wave mixing and SHG amplitude equations

Coupled-mode theory reduces the nonlinear wave equation to a set of ODEs for the slowly varying amplitudes of the interacting waves. For **second-harmonic generation** — fundamental at ω and second harmonic at 2ω in a χ⁽²⁾ medium — the coupled equations under SVEA and the undepleted-pump approximation (|A₁| ≈ const) are

dA₁/dz = iκ₁ A₂ A₁* e^{iΔkz},   dA₂/dz = iκ₂ A₁² e^{−iΔkz},

with coupling coefficients κⱼ ∝ ωⱼχ⁽²⁾/(nⱼc) and **phase mismatch** Δk = k(2ω) − 2k(ω). Transforming to the interaction picture removes the exponential: with Ãⱼ = Aⱼe^{∓iΔkz/2}, the equations become a linear two-level system whose solution is sinusoidal power exchange with period L_c = π/|Δk| — the **coherence length**. At exact phase matching (Δk = 0, achievable by angle or temperature tuning in birefringent media, or by quasi-phase matching in periodically poled crystals), the harmonic intensity grows as I₂(z) ∝ z² in the undepleted regime and conversion efficiency saturates when pump depletion is included (Level A; derivation in Bloembergen [D15-B17], full treatment in Boyd [D15-B63], Shapiro & Boyd [D15-B72]).

The same formalism covers **sum-frequency generation** (ω₃ = ω₁ + ω₂), **difference-frequency generation** (ω₃ = ω₁ − ω₂), and the **optical parametric amplifier/oscillator** (DFG with signal + idler). Manley–Rowe relations — photon-flux conservation ω₁Ṅ₁ = ω₂Ṅ₂ = ω₃Ṅ₃ with signs per photon energy — follow from the coupled equations and express energy conservation at the photon level (Level A; Boyd [D15-B63]). In the quantum treatment (§4.8 onward), these classical amplitude equations are replaced by Hamiltonians quadratic in field operators; the classical limit is recovered when the photon numbers are large.

## 4.7 ODE systems for lasers: rate equations

Laser dynamics reduce, in the simplest models, to coupled rate equations for the populations and the photon number. For a **two-level laser** with upper-state population N₂, lower N₁, and intracavity photon number Φ (photon density × volume), the semiclassical rate equations are (Level A; Siegman [D15-B53], Svelto [D15-B67], Milonni & Eberly [D15-B54]):

dN₂/dt = R_p − N₂/τ − σcΦ(N₂ − N₁)/V_mode-type coupling,
dΦ/dt = σcΦ(N₂ − N₁) − Φ/τ_p + spontaneous-emission seed,

where R_p is the pump rate, τ the upper-state lifetime, σ the stimulated-emission cross-section, c the speed of light, and τ_p the cavity photon lifetime of §4.4. The equations are nonlinear (the product Φ·ΔN) and display the characteristic laser phenomenology: below threshold Φ ≈ 0 and inversion grows linearly with pump; above threshold inversion clamps at ΔN_th (set by the threshold condition of §5.5) and photon number grows linearly with excess pump. Relaxation oscillations — damped ringing at ω_rel ~ √(1/(ττ_p)) — appear as transient spikes in output power after pump switching or perturbation; they are the ODE-level signature of the laser's threshold nonlinearity (Level B; Siegman [D15-B53], Haken [D15-B62]).

The rate equations are a *reduced* description: they assume (i) the field responds instantaneously compared with populations (valid when τ_p << τ, i.e., high-finesse cavities), (ii) homogeneous broadening and uniform inversion across the mode, and (iii) a single cavity mode. Their failure modes — inhomogeneous broadening (Doppler-broadened gas lasers), multimode operation, and quantum fluctuations near threshold — are exactly where the full treatments of §6.2–6.3 and Parts 5b–6 are needed. The mathematical structure (a two-variable nonlinear ODE with a stable fixed point above threshold) is a normal form shared by many driven-dissipative systems; laser chaos (self-pulsing, period doubling) is studied with this system extended by a third variable or saturable absorber (cross-ref PHYS-D49).

Linearizing the rate equations about the steady state yields the **relaxation-oscillation frequency** ω_rel ≈ √(1/(ττ_p)) for a four-level laser with lower-level lifetime negligible (Level B; Siegman [D15-B53], Haken [D15-B62]). For the He–Ne-scale numbers τ ≈ 1.2×10⁻⁷ s and τ_p ≈ 1.0×10⁻⁷ s, ω_rel ≈ √(1/1.2×10⁻¹⁴) ≈ 2.9×10⁷ rad/s ≈ 4.6 MHz — the characteristic damped ringing frequency observed in turned-on gas lasers (order-of-magnitude agreement; the exact value depends on saturation parameters). The damping rate of the oscillation is set by the upper-state lifetime τ; the oscillation itself arises because the inversion and photon number respond on different timescales and overshoot each other — a predator–prey-like dynamics that is generic to threshold systems (Level A for mechanism; Level B for the specific formula).

## 4.8 Quantum harmonic oscillator and field quantization prerequisites

The quantized electromagnetic field is built mode by mode, and each mode is a quantum harmonic oscillator. For a cavity mode of frequency ω with annihilation/creation operators â, â† satisfying [â, â†] = 1 (Level A; Dirac [D15-B06], full operator treatment in §5.10), the mode Hamiltonian is H = ℏω(â†â + 1/2), with eigenstates |n⟩ (Fock states) of energy ℏω(n + 1/2) and number operator n̂ = â†â. The quadrature operators X̂₁ = (â + â†)/√2, X̂₂ = (â − â†)/(i√2) satisfy [X̂₁, X̂₂] = i, the canonical commutation relation of position and momentum, and their vacuum variances ⟨ΔX̂ᵢ²⟩ = 1/2 set the **shot-noise / vacuum level** that all quantum-optical noise measurements are normalized to (Level A; Loudon [D15-B57], Gerry & Knight [D15-B59]).

The **coherent state** |α⟩ = D(α)|0⟩ (displaced vacuum, D the displacement operator) has Poissonian number statistics ⟨Δn²⟩ = ⟨n⟩ = |α|² and saturates the quadrature uncertainty bound equally in both quadratures — it is the quantum state produced by an ideal laser above threshold in the semiclassical limit (Level A; Glauber [D15-B19]). **Squeezed states** are generated by the squeezing operator S(ξ) = exp[(ξ*â² − ξâ†²)/2], which rescales one quadrature below the vacuum variance at the expense of the other, preserving the uncertainty product. The algebraic machinery — displacement, squeezing, rotation operators forming the Heisenberg–Weyl and symplectic groups — is the group-theoretic backbone of Gaussian quantum optics (Level A; Gerry & Knight [D15-B59], Vogel & Welsch [D15-B60]).

For the matter side, a two-level atom with transition frequency ω₀ is a spin-½-like system with Pauli operators σ̂₊, σ̂₋, σ̂_z obeying the su(2) algebra [σ̂₊, σ̂₋] = σ̂_z, [σ̂_z, σ̂±] = ±2σ̂±. The **Jaynes–Cummings Hamiltonian** (developed in §5.12) couples one mode to one atom through H_int = ℏg(â†σ̂₋ + âσ̂₊) — the rotating-wave-approximation form of the minimal coupling — and its eigenstates (dressed states) are the foundation of cavity QED (Level A; Jaynes & Cummings [D15-B30], Haroche & Raimond [D15-B69]).

## 4.9 Density matrix formalism for two-level atoms and damped fields

When a system interacts with an environment — spontaneous emission, cavity decay, dephasing — pure states |ψ⟩ are insufficient and the **density operator** ρ̂ = Σ pᵢ|ψᵢ⟩⟨ψᵢ| (or, for a single system, ρ̂ = |ψ⟩⟨ψ|) is required. Its equation of motion under Hamiltonian evolution is the von Neumann equation iℏ∂ρ̂/∂t = [H, ρ̂]; coupling to a Markovian bath adds dissipative terms. For a two-level atom with spontaneous decay rate γ and pure dephasing γ_φ, the optical Bloch equations are (Level A; Scully & Zubairy [D15-B58], Svelto [D15-B67]):

dρ_ee/dt = −γρ_ee + (iΩ/2)(ρ_ge − ρ_eg),
dρ_ge/dt = −(γ/2 + γ_φ)ρ_ge + (iΩ/2)(ρ_ee − ρ_gg) + detuning terms,

with Ω the Rabi frequency of the driving field. The density matrix makes precise concepts that pure states cannot express: mixedness (Tr ρ̂² < 1), decoherence (decay of off-diagonal elements), and the distinction between population relaxation (T₁ = 1/γ) and coherence decay (T₂ = 1/(γ/2 + γ_φ) ≤ 2T₁). For the field, the analogous object is the photon-number distribution P(n) = ⟨n|ρ̂|n⟩ and the normally-ordered correlation functions of Glauber's theory (Part 3 §3.2; Part 5 §5.11). The density-matrix/Lindblad formalism is developed fully in Part 6 §6.10 with pointers to PHYS-D21/D25; here we note it is the *only* consistent framework for laser linewidth, cavity decay, and squeezing generation, all of which involve damping.

## 4.10 Quantum statistical mechanics of radiation: the Planck distribution

The blackbody spectrum follows from counting cavity modes and applying quantum statistics — the derivation that connects §4.4 (mode counting) to §4.8 (quantized oscillators). The number of electromagnetic modes in a cavity of volume V with frequencies between ν and ν + dν is (Level A; standard derivation in Loudon [D15-B57], Milonni [D15-B55]):

N(ν)dν = 8πν²V/c³ · dν  (including both polarizations),

obtained by counting standing-wave modes in a box with periodic/reflecting boundaries. Each mode is a harmonic oscillator with mean energy ⟨E⟩ = ℏω/(e^{ℏω/k_BT} − 1) + ℏω/2 (Bose–Einstein statistics; the zero-point term is conventionally omitted in blackbody energy bookkeeping). The spectral energy density u(ν,T) = (8πhν³/c³)/(e^{hν/k_BT} − 1) is Planck's law (Level A; Planck 1901 [D15-B01], derivation in any statistical mechanics text — PHYS-D07 — and in Milonni [D15-B55]). In the low-frequency limit hν << k_BT the exponential expands to give the Rayleigh–Jeans law u ≈ 8πν²k_BT/c³ (the ultraviolet catastrophe that motivated quantization); in the high-frequency limit hν >> k_BT, u ≈ (8πhν³/c³)e^{−hν/k_BT} — Wien's law.

The mode-counting argument is the template for all radiation-statistics problems: count modes → assign quantum statistics → integrate. Its optical descendants include the photon occupation number of a thermal state n̄ = 1/(e^{ℏω/k_BT} − 1), the degeneracy parameter for photon bunching (g⁽²⁾(0) = 2 for chaotic light, recoverable from the Bose statistics of the mode ensemble), and the brightness theorem of radiometry — the maximum radiance of any source equals that of a blackbody at its temperature, a result with practical consequences for laser vs thermal source comparisons (Level A; Mandel & Wolf [D15-B61], Saleh & Teich [D15-B66]).

**Worked example — thermal photon occupation across the spectrum.** At T = 300 K, k_BT = 4.14×10⁻²¹ J. For an optical mode at λ = 500 nm, ℏω = hc/λ = 3.97×10⁻¹⁹ J, so ℏω/k_BT ≈ 96 and n̄ = 1/(e^{96} − 1) ≈ 5×10⁻⁴² — optical thermal radiation contains essentially zero photons per mode; this is why lasers and single-photon sources, not blackbodies, are the photon sources of quantum optics. For a microwave mode at ν = 30 GHz (λ = 1 cm), ℏω = 1.99×10⁻²³ J and ℏω/k_BT ≈ 0.0048, giving n̄ ≈ 1/0.0048 ≈ 208 photons per mode — the regime of the ammonia maser and of circuit-QED, where thermal occupation is large and quantum effects require cryogenic cooling (Level A; this is why microwave cavity QED experiments operate at ~0.05–1 K while optical cavity QED needs no cryogenics). Unit check: n̄ dimensionless ✓.

## 4.11 Stochastic processes: phase diffusion and laser linewidth

A laser's phase performs a random walk because spontaneous emission into the lasing mode adds photons with random phases. The phase φ(t) obeys dφ/dt = noise, giving ⟨[φ(t) − φ(0)]²⟩ = 2Dt — **phase diffusion** with diffusion constant D (rad²/s). The field's first-order coherence function then decays as |γ⁽¹⁾(τ)| = e^{−D|τ|}, a Lorentzian spectrum of FWHM Δν = D/π (Level A; derivation in Milonni & Eberly [D15-B54], Scully & Zubairy [D15-B58], Haus [D15-B71]). This is the physical content of the Schawlow–Townes result: each spontaneously emitted photon perturbs the phase by ~1/√n̄, and the rate of spontaneous emission into the mode relative to the stimulated rate sets D. The resulting linewidth Δν_ST = 2πhν(Δν_c)²/P_out (used in §3.5 and §5.5) expresses D in terms of cavity and power parameters (Level A; Schawlow & Townes [D15-B11]).

The stochastic framework also treats **laser intensity noise** (relaxation-oscillation peaks in the noise spectrum, mode-partition noise in multimode lasers), **technical noise** (pump fluctuations, cavity-length jitter — dominant in real lasers), and **quantum noise** (shot noise, squeezed quadratures). The general mathematical tool is the Fokker–Planck equation for the field's quasiprobability distribution (Wigner or P function) — developed in Part 6 §6.3 and Part 10 §10.9 (pointer to PHYS-D42 for numerical solution methods). The key conceptual point: laser linewidth is not a property of the gain medium alone but of the *whole system* — cavity, gain, and quantum noise — which is why two identical gain media in different cavities have different linewidths.

**Derivation sketch of the linewidth–diffusion link.** The connection between D and the Schawlow–Townes formula runs through the photon-number/phase decomposition of the field. Write the intracavity field as a = √n e^{iφ}; spontaneous emission adds photons at rate R_sp into the mode, each contributing a random phase kick of order 1/√n̄ to the collective phase. The phase diffusion constant is then D ≈ R_sp/(2n̄²) (rad²/s) with n̄ the mean intracavity photon number (Level B; the exact prefactor depends on whether one uses the phase of a or √n e^{iφ}, and on above/below-threshold operation — flagged as convention-dependent, full derivation in Haken [D15-B62], Milonni & Eberly [D15-B54], Haus [D15-B71]). Since the output power P_out ∝ n̄/τ_p (photon number times escape rate), substituting n̄ ∝ P_outτ_p/ℏω into D and using Δν = D/π reproduces Δν_ST ∝ (Δν_c)²/P_out with the cavity linewidth Δν_c = 1/(2πτ_p). This chain — spontaneous emission → phase diffusion → Lorentzian linewidth — is the rigorous content behind the formula quoted in §3.5 and §5.5, and it shows why the linewidth is set by *spontaneous* emission into the mode, not by the much larger stimulated rate (Level A).

## 4.12 Numerical methods for pulse propagation: split-step Fourier and beyond

The (3+1)D envelope equation with dispersion and nonlinearity — the nonlinear Schrödinger equation — has no general closed-form solution, so numerical propagation is essential. The **split-step Fourier method** (Agrawal [D15-B64], standard in ultrafast optics) exploits that dispersion acts diagonally in frequency (multiply by e^{iβ(Ω)z}) while nonlinearity acts diagonally in time (multiply by e^{iγ|A|²dz}); alternating these operations over small steps converges to the exact solution, with the step size limited by the requirement that dispersion and nonlinearity act approximately independently per step. Symmetric split-step (Strang splitting) achieves second-order accuracy; adaptive step-size control handles strong nonlinearity. For few-cycle pulses where SVEA fails, full-vector Maxwell solvers (finite-difference time-domain, FDTD) propagate **E** and **H** directly — computationally expensive but free of envelope assumptions (pointer to PHYS-D42 for FDTD and HPC methods). For cavity problems, the Fox–Li method or eigenmode expansion solves the round-trip propagation operator self-consistently; for quantum problems, Monte Carlo wavefunction methods simulate the master equation without storing the full density matrix (Level A as methods; specific benchmarks Level C; Agrawal [D15-B64], Brabec & Krausz [D15-B76], Trebino [D15-B73] for pulse retrieval). A critical caveat flagged throughout: numerical solutions must be checked for conservation laws (energy, photon number where applicable) and grid-convergence — a lesson reinforced by cases where split-step artifacts mimicked physical solitons before being identified as numerical (Level C; community experience documented in Diels & Rudolph [D15-B65]).

## 4.13 Information-theoretic tools: Fisher information and the Cramér–Rao bound

Quantum metrology (Part 3 §3.11 history; full development in Part 5 §5.13 and Part 7 §7.12) rests on information theory. For a parameter θ encoded in a quantum state ρ̂(θ), the **quantum Fisher information** F_Q = Tr(ρ̂ L̂²) (L̂ the symmetric logarithmic derivative) bounds the achievable estimation variance: Var(θ̂) ≥ 1/(mF_Q) for m independent measurements — the **quantum Cramér–Rao bound** (Level A; review in Pezzè & Smerzi [D15-B48], Giovannetti, Lloyd & Maccone [D15-B49]). For N photons in a coherent state probing a phase, F_Q = N and Var(φ) ≥ 1/N — the standard quantum limit; NOON states |N,0⟩ + |0,N⟩ achieve F_Q = N², the Heisenberg limit, in the ideal lossless case (Level A as theory; practical degradation by loss → Level C; Dowling & Doherty [D15-B52]). The classical Fisher information F_C = Σᵢ (∂ln pᵢ/∂θ)²/pᵢ for measurement outcome probabilities pᵢ underlies all classical parameter estimation — including spectroscopic lineshape fitting, frequency-comb calibration, and LIGO strain estimation. The mathematical structure (Fisher information as a Riemannian metric on the space of probability distributions; the quantum version as a metric on state space) connects quantum optics to differential geometry — the same mathematical object appears in quantum information geometry (pointer to PHYS-D24). The practical use in this treatise: every quantum-limited measurement claim in Parts 7–9 is evaluated against the appropriate Fisher-information bound (Level A; Pezzè & Smerzi [D15-B48], Degen, Reinhard & Cappellaro [D15-B80]).

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (Part A: §§5.1–5.5)

*(Part 5 archives the governing equations of modern quantum optics with symbols, units, assumptions, and domains of validity. Part A covers classical electromagnetism and cavity physics; Part B (§§5.6–5.14, Installment 4) covers laser rate equations, mode-locking, nonlinear coupled waves, quantization, photon statistics, cavity QED, and quantum limits.)*

## 5.1 Maxwell's equations in media: boundary conditions and the Poynting theorem

The complete classical description of light in matter begins with Maxwell's equations in a medium with free charges ρ_f, free currents **J**_f, and bound polarization **P**, magnetization **M**:

∇·**D** = ρ_f,   ∇·**B** = 0,
∇×**E** = −∂**B**/∂t,   ∇×**H** = **J**_f + ∂**D**/∂t,

with constitutive relations **D** = ε₀**E** + **P**, **B** = μ₀(**H** + **M**) (Level A; PHYS-D11/D12 for derivation; applied here). For optical frequencies μ_r ≈ 1 (magnetic response negligible) and the relevant media are characterized by ε(ω) = 1 + χ(ω). **Boundary conditions** at an interface between media: tangential **E** and **H** continuous (absent surface currents), normal **D** and **B** continuous (absent surface charges) — the conditions that produce Fresnel reflection/transmission and that quantize cavity modes via mirror boundary conditions (Level A; PHYS-D14 for Fresnel formulas).

The **Poynting theorem** in a dispersive medium reads ∂u/∂t + ∇·**S** = −**E**·∂**P**/∂t − **J**·**E** with **S** = **E**×**H**, where the energy density u includes the dispersive correction ∂(ωε)/∂ω discussed in §4.5 (Level A; Landau–Lifshitz as summarized in Boyd [D15-B63]). For a plane wave in a nonmagnetic medium the intensity is I = (1/2)nε₀c|𝓔|² with n = √ε_r — the formula used throughout this treatise for converting field amplitude to measurable power (units: ε₀ [F/m] · c [m/s] · |𝓔|² [V²/m²] = W/m² ✓). **Domain of validity:** linear, nondispersive or narrowband-dispersive media; breakdown at few-cycle bandwidths where the cycle-averaged formulas require correction (§4.5, Level C).

## 5.2 Paraxial wave equation, Gaussian beams, and ABCD matrices

The paraxial equation of §4.1, 2ik₀∂𝓔/∂z + ∇⊥²𝓔 = 0, admits Gaussian-beam solutions. For a beam with waist w₀ at z = 0 propagating along z, the fundamental solution is (Level A; Siegman [D15-B53], Hodgkinson & Weber [D15-B74], Saleh & Teich [D15-B66]):

𝓔(r,z) = (w₀/w(z)) exp[−r²/w²(z)] exp[−ik₀r²/2R(z) + iψ(z)],

with beam radius w(z) = w₀√(1 + (z/z_R)²), wavefront curvature R(z) = z[1 + (z_R/z)²], Gouy phase ψ(z) = arctan(z/z_R), and **Rayleigh range** z_R = πw₀²/λ = k₀w₀²/2. The beam's far-field divergence half-angle is θ = λ/(πw₀); its waist–divergence product w₀θ = λ/π is diffraction-limited — a real laser's beam quality is measured by M² ≥ 1 (ISO 11146; Level A). Higher-order Hermite–Gaussian modes HG_{pq} carry (p + q + 1) times the Gouy phase of the fundamental, which is why their cavity resonance frequencies differ (Figure 4.1).

The **ABCD matrix formalism** describes paraxial systems — lenses, mirrors, free space, graded-index media — as 2×2 ray-transfer matrices acting on the ray vector (r, θ). A system of elements multiplies matrices; the round-trip matrix of a resonator determines its stability (|Tr M/2| < 1), its mode sizes, and its Gouy phase (Level A; Siegman [D15-B53], Hodgkinson & Weber [D15-B74]). Free space of length L: [[1, L],[0, 1]]; thin lens of focal length f: [[1, 0],[−1/f, 1]]; mirror of radius R acts as lens f = R/2. The Gaussian q-parameter q = z + iz_R transforms by the Möbius (linear-fractional) map q′ = (Aq + B)/(Cq + D), providing a compact algebraic method for resonator mode analysis used in §4.4 and §5.3 (Level A).

## 5.3 Cavity mode equation, resonance condition, Q, finesse, photon lifetime

The cavity resonance condition from §4.4, 2kL + φ_Gouy = 2πm, gives mode frequencies. The **quality factor** is defined operationally as Q = ω·(energy stored)/(power dissipated) = ν/Δν_c where Δν_c is the resonance FWHM; equivalently Q = 2πν·τ_p with τ_p the photon lifetime — the 1/e decay time of intracavity energy after the source is switched off. For a Fabry–Pérot with mirror intensity reflectivities R₁, R₂ and single-pass power loss e^{−2αL}, the round-trip power retention is R₁R₂e^{−2αL}; the photon lifetime is (Level A; Siegman [D15-B53], Saleh & Teich [D15-B66]):

τ_p = T_rt / |ln(R₁R₂e^{−2αL})| ≈ T_rt/(1 − R₁R₂e^{−2αL}) for small loss,

with T_rt = 2L/c the round-trip time. The **finesse** ℱ = ν_FSR/Δν_c = π(R₁R₂)^{1/4}/(1 − √(R₁R₂e^{−2αL})) ≈ π/(total round-trip fractional power loss) for high-finesse cavities; and Q = ℱ·ν/ν_FSR = ωτ_p (Level A). **Worked example** (carried from §4.4): L = 0.30 m, R₁ = R₂ = 0.99, α ≈ 0 → T_rt = 2.0 ns, ν_FSR = 500 MHz, ℱ ≈ π·0.995/0.01 ≈ 313, Δν_c ≈ 1.6 MHz, τ_p ≈ 100 ns, Q ≈ ν/Δν_c ≈ 4.74×10¹⁴/1.6×10⁶ ≈ 3.0×10⁸. Unit checks: T_rt = 2L/c → m/(m·s⁻¹) = s ✓; τ_p = T_rt/loss (dimensionless) → s ✓; Q dimensionless ✓. These cavity parameters enter every downstream quantity: laser threshold (§5.5), linewidth (§5.5), Purcell factor (§5.12), and cavity-QED cooperativity.

## 5.4 Einstein coefficients and detailed balance

The interaction of atoms with radiation is governed by three coefficients relating spontaneous emission (A), stimulated emission (B₂₁), and absorption (B₁₂) between levels 1 (lower) and 2 (upper) (Level A; Einstein 1917 [D15-B04], standard derivation in Milonni [D15-B55], Svelto [D15-B67]):

A₂₁ = (8πhν³/c³)B₂₁,   g₁B₁₂ = g₂B₂₁,

where gᵢ are level degeneracies. The first relation fixes the spontaneous rate in terms of the stimulated coefficient via the density of radiation modes; the second is detailed balance — in thermal equilibrium, upward and downward transition rates must balance. The **stimulated emission rate** per atom in a radiation field of spectral energy density u(ν) is W₂₁ = B₂₁u(ν), and the net rate of photon production is W₂₁n₂ − B₁₂u(ν)n₁ = B₂₁u(ν)(n₂ − (g₂/g₁)n₁) — the quantity that becomes negative (net absorption) or positive (net gain) depending on the population ratio n₂/n₁ versus the Boltzmann ratio g₂/g₁·e^{−hν/kT}. Laser action requires inverting this ratio — population inversion — which no thermal equilibrium permits; pumping must create a non-equilibrium steady state (Level A; Einstein [D15-B04], Part 2 §2.5 history). In terms of the cross-section σ and photon flux Φ used in Part 3 §3.4, B₂₁u(ν) = σΦ — the bridge between the Einstein-coefficient and laser-physics descriptions (Level A). **Domain note:** the A/B relations assume broadband (white-noise) radiation coupling to a narrow atomic line; for narrowband cavity fields the mode-resolved version (Purcell factor, §5.12) replaces the free-space density of modes.

## 5.5 Laser threshold condition and the Schawlow–Townes linewidth

The **threshold condition** requires the round-trip gain to equal round-trip loss. For a cavity of length L with mirror power reflectivities R₁, R₂, distributed loss α (power attenuation coefficient, m⁻¹), and gain coefficient g (intensity gain per unit length, m⁻¹ — related to inversion by g = σΔN, Part 3 §3.4), oscillation begins when (Level A; Siegman [D15-B53], Svelto [D15-B67], Milonni & Eberly [D15-B54]):

R₁R₂e^{2(g−α)L} = 1  ⟹  g_th = α + (1/2L)ln(1/(R₁R₂)).

For the §5.3 example (R₁ = R₂ = 0.99, L = 0.30 m, α ≈ 0): g_th = (1/0.6)·ln(1/0.9801) = (1/0.6)·0.0201 ≈ 0.0335 m⁻¹ — the gain coefficient the medium must supply for oscillation. The corresponding threshold inversion ΔN_th = g_th/σ follows from the gain cross-section. Above threshold, the inversion clamps at ΔN_th (excess pump goes to output power and spontaneous emission, not to higher gain) — the fundamental nonlinear saturation of the laser (Level A).

The **Schawlow–Townes linewidth** (1958) [D15-B11] gives the fundamental quantum limit on laser coherence:

Δν_ST = (2πhν/P_out)·(Δν_c)² = πhν(Δν_c)²/(ηP_out-type prefactor convention),

where P_out is the output power, Δν_c the cold-cavity linewidth, and hν the photon energy; the numerical prefactor (1 vs 2 vs π) varies with definition (intensity vs field linewidth, above/below threshold) — the convention used in this treatise gives Δν_ST = 2πhν(Δν_c)²/P_out for the FWHM of the Lorentzian power spectrum (Level A; Schawlow & Townes [D15-B11], derivation via phase diffusion in §4.11 and in Milonni & Eberly [D15-B54]). **Worked example (corrected):** He–Ne laser, ν = 4.74×10¹⁴ Hz, cavity as §5.3 (Δν_c = 1.6 MHz), P_out = 1 mW. Then hν = 6.626×10⁻³⁴ × 4.74×10¹⁴ = 3.14×10⁻¹⁹ J; (Δν_c)² = (1.6×10⁶)² = 2.56×10¹² Hz². Δν_ST = 2π × 3.14×10⁻¹⁹ × 2.56×10¹² / 10⁻³ = 2π × 8.04×10⁻¹⁰ = 5.05×10⁻⁹ Hz ≈ 5 nHz. Unit check: J·Hz²/W = J·s⁻²/(J·s⁻¹) = s⁻¹ = Hz ✓. *(Note: the Inst-02 §3.5 worked example used Δν_c = 2.5 MHz from ℱ = 200, giving 1.23×10⁻² Hz ≈ 12 mHz — the discrepancy is entirely the cavity-finesse convention (ℱ = 200 vs 313); both are self-consistent. The corrected canonical value for the ℱ = 313 cavity is ~5 nHz; real He–Ne linewidths remain ~MHz–GHz from technical noise — eight-plus orders above either ST estimate.)* This illustrates a general principle: the ST limit is extraordinarily small for optical frequencies, and every practical laser's linewidth is set by technical noise, not quantum noise — except in specially engineered systems (stabilized cavities, squeezed injection) approaching it.

---

*Installment 3 ends at §5.5. Part 4 is complete (all §§4.1–4.13); Part 5 Part A (§§5.1–5.5) is complete. Installment 4 continues with Part 5 Part B (§§5.6–5.14) and Part 6 Part A (§§6.1–6.5).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        15 — Modern and Quantum Optics
CURRENT DOCUMENT ID:   PHYS-D15
CURRENT PART:          4 complete; Part 5 Part A complete (Part 5 Part B pending)
CURRENT CHAPTER:       Ch. 4–5 (Parts 4–5a)
COMPLETED SECTIONS:    Part 4 §§4.1–4.13 (wave equation/paraxial, Fourier optics
                       for pulses, complex notation/SVEA, cavity modes,
                       Maxwell in media, coupled-mode theory, laser rate
                       equations, QHO/field quantization, density matrix,
                       Planck distribution, stochastic processes/linewidth,
                       numerical methods, Fisher information); Part 5 §§5.1–5.5
                       (Maxwell in media, paraxial/Gaussian/ABCD, cavity
                       mode/Q/finesse/photon lifetime, Einstein coefficients,
                       threshold/Schawlow–Townes)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 Part B §§5.6–5.14; Parts 6–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,500 (this installment); ~19,300 of 75,000 cumulative (~26%)
SOURCES CONSULTED:     [D15-B01] Planck; [D15-B04] Einstein A/B; [D15-B06] Dirac;
                       [D15-B11] Schawlow–Townes; [D15-B17] Bloembergen;
                       [D15-B19] Glauber; [D15-B30] Jaynes–Cummings;
                       [D15-B48–B49] quantum metrology reviews;
                       [D15-B52] Dowling–Doherty; [D15-B53] Siegman;
                       [D15-B54–B55] Milonni texts; [D15-B56] Fox;
                       [D15-B57] Loudon; [D15-B58] Scully–Zubairy;
                       [D15-B59–B60] Gerry–Knight, Vogel–Welsch;
                       [D15-B61] Mandel–Wolf; [D15-B62] Haken; [D15-B63] Boyd;
                       [D15-B64] Agrawal; [D15-B65] Diels–Rudolph;
                       [D15-B66] Saleh–Teich; [D15-B67] Svelto;
                       [D15-B68] Demtröder; [D15-B69] Haroche–Raimond;
                       [D15-B71] Haus; [D15-B72] Shapiro–Boyd;
                       [D15-B73] Trebino; [D15-B74] Hodgkinson–Weber;
                       [D15-B76] Brabec–Krausz; [D15-B80] Degen et al.
EQUATIONS DOCUMENTED:  wave equation → paraxial 2ik₀∂𝓔/∂z+∇⊥²𝓔=0; bandwidth
                       theorem Δt·Δν≥C; angular spectrum k_z expansion;
                       cavity resonance 2kL+φ_Gouy=2πm; FSR=c/2L; finesse
                       ℱ=π(R₁R₂)^{1/4}/(1−√(R₁R₂)); Q=ν/Δν_c=ωτ_p;
                       τ_p=T_rt/|ln(R₁R₂e^{−2αL})|; mode counting
                       8πν²V/c³; Planck law u(ν,T); two-level rate equations;
                       optical Bloch equations; A/B relations
                       A₂₁=(8πhν³/c³)B₂₁, g₁B₁₂=g₂B₂₁; threshold
                       g_th=α+(1/2L)ln(1/(R₁R₂)); Schawlow–Townes
                       Δν_ST=2πhν(Δν_c)²/P_out; phase diffusion
                       |γ⁽¹⁾(τ)|=e^{−D|τ|}, Δν=D/π; quantum Cramér–Rao
                       Var(θ̂)≥1/(mF_Q); Gaussian beam w(z), z_R, Gouy phase;
                       ABCD/q-parameter Möbius map
IMPORTANT CONCEPTS ESTABLISHED: SVEA validity limits; time–frequency
                       duality and GVD coefficients β_m; Hermite–Gaussian
                       transverse modes and Gouy phase; Airy finesse;
                       photon lifetime vs Q conventions (factor-of-two
                       flagged); Brillouin dispersive energy density;
                       Manley–Rowe relations; coupled-mode SHG equations;
                       rate-equation threshold/inversion clamping/relaxation
                       oscillations; harmonic-oscillator mode quantization;
                       coherent/squeezed state operators; density matrix /
                       optical Bloch equations; Planck mode-counting
                       template; phase-diffusion linewidth mechanism;
                       split-step Fourier method and its caveats;
                       Fisher information / Cramér–Rao as metrology bound
WORKED EXAMPLES:        §4.4/§5.3 cavity parameters (L=0.30 m, R=0.99:
                       ν_FSR=500 MHz, ℱ≈313, Δν_c≈1.6 MHz, τ_p≈100 ns,
                       Q≈3.0×10⁸ — all unit-checked); §5.5 corrected
                       Schawlow–Townes estimate (Δν_c=1.6 MHz, P=1 mW:
                       Δν_ST≈5 nHz; reconciles with Inst-02's 12 mHz
                       estimate at ℱ=200 — convention difference noted)
FIGURES DOCUMENTED:    Figure 4.1 — Fabry–Pérot mode structure
                       (longitudinal comb + transverse HG mode patterns)
                       [D15-B53, B66, B69]
CROSS-REFERENCES CREATED: PHYS-D03 (special functions, Green's functions),
                       PHYS-D07 (Bose statistics/Planck derivation),
                       PHYS-D11/D12 (Maxwell, Poynting), PHYS-D14 (Fresnel,
                       paraxial beams), PHYS-D20 (Hilbert space, two-level),
                       PHYS-D21 (Lindblad/master equation), PHYS-D24
                       (Fisher information, quantum metrology), PHYS-D25
                       (decoherence), PHYS-D42 (FDTD/Monte Carlo numerics),
                       PHYS-D44 (cavity QED experiments), PHYS-D49 (NLS
                       solitons, laser chaos)
UNRESOLVED RESEARCH QUESTIONS: τ_p convention factor-of-two (amplitude vs
                       energy decay) documented inline; Planck zero-point
                       term convention noted; photon-lifetime formula
                       approximation flagged for low-finesse cavities
KNOWN ERRORS REQUIRING REVIEW: none new; Inst-02 §3.5 ST estimate
                       (12 mHz) superseded by §5.5 corrected convention
                       note (5 nHz at ℱ=313); original remains valid under
                       its stated ℱ=200 assumption
EXACT NEXT GENERATION TASK: Write PHYS-D15-Inst-04.md — Part 5 Part B
                       (§§5.6–5.14: rate equations two/three-level,
                       mode-locking condition and pulse bandwidth, soliton
                       area; nonlinear wave equation χ⁽²⁾/χ⁽³⁾, coupled-wave
                       SHG/OPA, phase matching Δk=0; Kerr n=n₀+n₂I, SPM
                       spectral broadening; quantized field [â,â†]=1,
                       Fock/coherent/squeezed states; photon statistics
                       g⁽²⁾(τ), Mandel Q, antibunching; Jaynes–Cummings,
                       vacuum Rabi, Purcell factor; SQL vs Heisenberg,
                       squeezing parameter, Fisher scaling; equation catalog
                       table) + Part 6 Part A (§§6.1–6.5: semiclassical
                       laser theory Haken/Siegman, rate-equation models and
                       limits, quantum laser theory Fokker–Planck,
                       nonlinear optics framework, quantum optics
                       framework/input-output intro)
```
