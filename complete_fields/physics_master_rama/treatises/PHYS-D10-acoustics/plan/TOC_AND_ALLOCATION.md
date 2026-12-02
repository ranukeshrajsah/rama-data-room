---
title: "PHYS-D10 ACOUSTICS & WAVE MECHANICS — TABLE OF CONTENTS & WORD ALLOCATION"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/plan/TOC_AND_ALLOCATION.md
document_type: treatise
last_reviewed: 2026-11-30
target: "75,000 words | **Installments planned:** 8 | **Research cutoff:** 2026-11-24"
hierarchy_depth: "domain → part → chapter → section → subtopic (S1 compliant)"
---
# PHYS-D10 ACOUSTICS & WAVE MECHANICS — TABLE OF CONTENTS & WORD ALLOCATION

**Target:** 75,000 words | **Installments planned:** 8 | **Research cutoff:** 2026-11-24
**Hierarchy depth:** domain → part → chapter → section → subtopic (S1 compliant)

## Installment plan

**CORRECTION NOTE (2026-11-24, Stage-3 execution):** The original 8-installment plan below was superseded during generation. Actual mapping used 11 installments because Parts 2, 5, and 7 each split across installment boundaries at section granularity. The table below is the ORIGINAL plan retained for allocation reference; the ACTUAL mapping is:

| Inst | File | Actual contents | Parts covered | Actual words (wc -w) |
|------|------|-----------------|---------------|----------------------|
| 01 | PHYS-D10-Inst-01.md | Part 1 + Part 2 §§2.1–2.8 | 1, 2a | 4,740 |
| 02 | PHYS-D10-Inst-02.md | Part 2 §§2.9–2.10 + Part 3 | 2b, 3 | 5,471 |
| 03 | PHYS-D10-Inst-03.md | Part 4 | 4 | 5,013 |
| 04 | PHYS-D10-Inst-04.md | Part 5 §§5.1–5.8 | 5a | 7,071 |
| 05 | PHYS-D10-Inst-05.md | Part 5 §§5.9–5.13 | 5b | 7,408 |
| 06 | PHYS-D10-Inst-06.md | Part 6 | 6 | 7,997 |
| 07 | PHYS-D10-Inst-07.md | Part 7 §§7.1–7.6 | 7a | 6,266 |
| 08 | PHYS-D10-Inst-08.md | Part 7 §§7.7–7.12 | 7b | 4,418 |
| 09 | PHYS-D10-Inst-09.md | Part 8 + Part 9 | 8, 9 | 4,212 |
| 10 | PHYS-D10-Inst-10.md | Part 10 | 10 | 4,500 |
| 11 | PHYS-D10-Inst-11.md | Parts 11–15 | 11–15 | 5,888 |
| | | **Total** | | **62,984** |

Word-count shortfall vs 75,000 target: ~12,000 words, concentrated in Parts 8–15 (compressed vs plan). Coverage of all TOC sections is complete; audit (Stage 4) should assess adequacy.

### Original plan (superseded — retained for allocation record)

## Chapter architecture (15-part template instantiated)

**Part 1 — Introduction, Scope & Definition** (~3,750 w)
- 1.1 Formal definition; etymology (Greek *akoustikos* "of hearing"; *akouein* "to hear"; wave mechanics = general wave theory)
- 1.2 Objects of study: sound, elastic waves, wave fields in media, waveguides, room/underwater sound fields
- 1.3 Central questions: how do waves propagate, carry energy, reflect, diffract, interfere, steepen into shocks?
- 1.4 Boundaries: acoustics vs electromagnetism vs optics vs quantum wave mechanics
- 1.5 Branches/subdisciplines overview
- 1.6 Contemporary relevance: noise control, medical ultrasound, sonar, room acoustics, musical instrument design

**Part 2 — Historical Development** (~7,000 w)
- 2.1 Antiquity: Pythagorean string ratios; Aristotle's *De Anima* acoustics; Vitruvius' theater design and resonance vessels
- 2.2 Medieval & Renaissance: Boethius' transmission theory; Renaissance instrument acoustics; Chinese acoustics in the Jesuit period
- 2.3 Scientific revolution: Galileo's pitch–frequency relation (1638); Mersenne's *Harmonie universelle* (1636): speed of sound measurement, string laws, harmonic theory
- 2.4 18th century: Newton's *Principia* (1687) sound-speed passage; Euler's fluid mechanics; Bernoulli's pressure; d'Alembert; Lagrange; wind instruments & organ physics
- 2.5 Early 19th century: Biot's sound-speed and string measurements (1809); Laplace's 1816 adiabatic correction (γ factor)
- 2.6 Mid–late 19th century: Stokes' attenuation theory; Helmholtz's *On the Sensations of Tone* (1863); Kundt's tube; Rayleigh's *Theory of Sound* (1877–78): systematic wave theory, room acoustics, diffraction
- 2.7 Early 20th century: Langevin's piezoelectric ultrasound (1917); Sommerfeld's propagation theory; Debye relaxation absorption; Wood's ultrasound experiments
- 2.8 Mid–late 20th century: sonar and WWII; Lighthill's aeroacoustics (1952, 1978); Thorp's absorption measurements; Westervelt's parametric arrays; Blackstock's nonlinear acoustics; KdV solitons; Sabine→Kuttruff room-acoustics tradition; Beranek, Morse & Ingard, Pierce syntheses
- 2.9 Historical controversies & myths: Newton vs Laplace; "acoustics began with Rayleigh" fallacy; sonar priority disputes; adiabatic vs isothermal debate

**Part 3 — Fundamental Concepts & Terminology** (~8,500 w)
- 3.1 Wave concept: disturbance, medium, propagation vs oscillation at a point
- 3.2 Harmonic waves: frequency f, angular frequency ω, wavenumber k, wavelength λ, phase, amplitude
- 3.3 Wave types: longitudinal vs transverse; P/S/Rayleigh/Love surface waves (intro); plane vs spherical vs cylindrical waves
- 3.4 Superposition and interference: constructive/destructive; standing waves; nodes/antinodes
- 3.5 Energy concepts: kinetic/potential energy density; energy flux; intensity; radiation impedance
- 3.6 Levels and logarithmic quantities: decibel, sound pressure/intensity/power levels; A/C/Z weighting (IEC 61672)
- 3.7 Absorption, reflection, transmission coefficients; impedance mismatch
- 3.8 Dispersion: phase velocity vs group velocity vs energy velocity; normal vs anomalous dispersion
- 3.9 Nonlinearity concepts: finite amplitude, waveform steepening, shock formation, harmonic generation
- 3.10 Terminology distinctions table: intensity vs level; pressure vs condensation; phase vs group velocity; absorption vs attenuation; reverberation vs resonance; diffraction vs scattering
- 3.11 Common misconceptions catalog

**Part 4 — Mathematical Foundations** (~9,000 w)
- 4.1 Vectors and fields: scalar/vector fields, gradients, divergence, curl (D03 cross-ref)
- 4.2 ODEs: second-order linear constant-coefficient (oscillators — D01 cross-ref); damped/driven systems
- 4.3 PDEs: classification (elliptic/hyperbolic/parabolic); the wave equation as hyperbolic; Helmholtz equation
- 4.4 Fourier analysis: series, transforms, spectral representation of wavefields; Parseval; bandwidth-duration product
- 4.5 Complex notation: phasors; e^{i(kx−ωt)} convention; real-part interpretation
- 4.6 Separation of variables; eigenfunction expansions in cavities/waveguides
- 4.7 Green's functions for the wave equation; retarded potentials (intro to D03 formalism)
- 4.8 Distributions: delta function sources; Huygens' principle; Kirchhoff–Helmholtz integral (intro)
- 4.9 Special functions: Bessel functions for cylindrical/spherical waves; Legendre functions for spherical harmonics (D03 cross-ref)
- 4.10 Numerical methods: FDTD for wave equations intro (D42 authoritative)

**Part 5 — Fundamental Laws, Principles & Equations** (~9,000 w)
- 5.1 Conservation laws → wave equation: mass continuity, momentum (Euler), energy/entropy → adiabatic constitutive relation
- 5.2 The linear acoustic wave equation: ∂²p/∂t² = c₀²∇²p; d'Alembert solution; harmonic solutions
- 5.3 Speed of sound: c₀ = √(∂p/∂ρ)_s = √(γP/ρ) ideal gas; c₀ = √(K/ρ) general; temperature dependence c₀ ∝ √T
- 5.4 Constitutive relations: p = c₀²ρ'; **v** = −(1/ρ₀)∫∇p dt; linearized Euler equation
- 5.5 Impedance: Z₀ = ρ₀c₀; specific vs characteristic impedance; radiation impedance
- 5.6 Intensity: I = |p|²/(2ρ₀c₀) for plane progressive wave; I = p²_rms/Z₀
- 5.7 Boundary conditions: pressure-release (p=0), rigid (v_n=0), impedance boundary; reflection coefficient R = (Z₂−Z₁)/(Z₂+Z₁)
- 5.8 Decibel laws: level addition (10logΣ10^{Li/10}); doubling distance −6 dB spherical, −3 dB cylindrical
- 5.9 Elastic wave equations: Navier equations; c_L = √((λ+2μ)/ρ), c_T = √(μ/ρ); Rayleigh wave speed (implicit equation)
- 5.10 Sabine formula: T₆₀ = 0.161 V/ΣαS (SI); Eyring refinement
- 5.11 Nonlinear acoustics: Burgers equation; Westervelt equation; KdV equation (intro); shock formation distance x̄ = 1/(β ε k)
- 5.12 Sonar equation: SL − 2TL + TS = DT (active); SL − TL = DT (passive)
- 5.13 Equation catalog table with symbols/units/validity flags

**Part 6 — Theoretical Frameworks & Models** (~7,000 w)
- 6.1 Linear acoustics in ideal fluids (framework A): assumptions, derivation, domain of validity
- 6.2 Linear acoustics with viscosity/thermal losses (framework B): Kirchhoff–Stokes attenuation, boundary layers
- 6.3 Geometrical acoustics / ray acoustics (high-frequency limit)
- 6.4 Wave theory of sound: full wave equation solutions (Rayleigh's framework)
- 6.5 Elasticity theory for solids: isotropic linear elasticity → elastic waves (cross-ref D09)
- 6.6 Statistical room acoustics: diffuse-field theory, Sabine/Eyring models
- 6.7 Modal room acoustics: normal modes of enclosures
- 6.8 Nonlinear acoustics frameworks: Burgers, KZK (Khokhlov–Zabolotskaya–Kuznetsov), Westervelt parametric array
- 6.9 Aeroacoustic theory: Lighthill's acoustic analogy (intro; full → applications)
- 6.10 Underwater acoustics frameworks: ray + normal-mode + parabolic-equation methods (intro)
- 6.11 Model hierarchy: 1D string → membrane → plate → 3D continuum → nonlinear continuum → statistical/ensemble approaches

**Part 7 — Physical Phenomena & Mechanisms** (~7,000 w, two installments)
- 7.1 Wave propagation phenomena: plane/spherical/cylindrical spreading; diffraction; interference; standing waves
- 7.2 Reflection and transmission: impedance mismatch; pressure-release vs rigid boundaries; transmission loss; coincidence effect (panel transmission)
- 7.3 Dispersion phenomena: waveguide dispersion; elastic plate dispersion; water-loaded interfaces
- 7.4 Room acoustics phenomena: reverberation, absorption, modes, critical distance, flutter echo, standing waves in rooms
- 7.5 Underwater phenomena: refraction by sound-speed profile, SOFAR channel, surface/bottom interaction, scattering from bubbles and organisms
- 7.6 Elastic-wave phenomena in solids: P/S/Rayleigh/Love waves; mode conversion at interfaces; guided waves in rods/plates
- 7.7 Nonlinear phenomena: waveform steepening, harmonic generation, shock formation, radiation pressure, acoustic streaming, cavitation (intro)
- 7.8 Aeroacoustic phenomena: jet noise, edge scattering, dipole/quadrupole sources (Lighthill)
- 7.9 Musical phenomena: standing waves on strings, pipe resonance, membrane modes, Helmholtz resonance, inharmonicity
- 7.10 Ultrasound phenomena: piezoelectric generation, pulse-echo, Doppler shift, cavitation (medical/industrial)
- 7.11 Infrasound phenomena: atmospheric infrasound from volcanoes/meteors; detection networks
- 7.12 Perceptual phenomena (intro): pitch, loudness, masking, critical bands, equal-loudness contours

**Part 8 — Experimental Foundations & Measurement** (~5,250 w)
- 8.1 Historical experiments: Mersenne's timing; Biot's measurements; Kundt's tube; Rayleigh's reverberation data; Sabine's lecture-hall experiments
- 8.2 Sound measurement: microphones (condenser, dynamic, MEMS); sound level meters; calibrators; IEC 61672 classes
- 8.3 Acoustic field measurement: intensity probes, p-u probes, beamforming arrays, laser Doppler vibrometry
- 8.4 Ultrasonic transducers: piezoelectric, CMUT; pulse-echo methods; hydrophones
- 8.5 Room-acoustics measurement: RT60 (integrated impulse response), C50, STI; ISO 3382
- 8.6 Underwater measurement: hydrophone arrays, sonar calibration, CTD + sound-speed profiling
- 8.7 Nonlinear acoustics experiments: shock tubes, parametric arrays, waveform measurements (B&K, NPL)
- 8.8 Uncertainty and calibration chains; traceability to SI (cross-ref D04)

**Part 9 — Applications & Technology** (~4,500 w)
- 9.1 Architectural acoustics: concert halls, recording studios, offices, churches; acoustic materials
- 9.2 Noise control engineering: sound insulation, active noise control, silencers, vibration isolation (Bies & Hansen)
- 9.3 Underwater acoustics applications: sonar (naval/civil), ocean monitoring, fishery acoustics, seismic exploration (intro → D37)
- 9.4 Medical ultrasound: imaging, therapy, lithotripsy, HIFU (cross-ref D40)
- 9.5 Industrial ultrasound: NDT, cleaning, welding, flow metering
- 9.6 Musical instruments and audio engineering: instruments, loudspeakers, room correction, psychoacoustic codecs (MP3/AAC intro)
- 9.7 Aeroacoustics applications: aircraft noise certification, wind-turbine noise, quiet design
- 9.8 Environmental acoustics: noise pollution, infrasound monitoring (CTBTO), animal bioacoustics (cross-ref D38)
- 9.9 Future technologies: acoustic metamaterials, acoustic tweezers/levitation, quantum-limited sensing

**Part 10 — Advanced & Specialized Topics** (~5,500 w)
- 10.1 Waveguides and normal modes: ducts, plates, layered media; mode orthogonality; cutoff frequencies
- 10.2 Elastic waveguides: rods, plates, shells; Lamb waves; dispersion curves (intro → D09/D27)
- 10.3 Scattering: Rayleigh/Mie scattering of sound; target strength; reverberation
- 10.4 Viscothermal losses: Kirchhoff attenuation, boundary-layer losses, relaxation absorption (Debye)
- 10.5 Porous materials: Biot theory of sound in porous media; absorbers; metamaterials
- 10.6 Active noise control: feedforward/feedback; spatial sampling; limitations
- 10.7 Nonlinear acoustics advanced: KZK equation, shock dynamics, soliton propagation (KdV intro → D49)
- 10.8 Aeroacoustics advanced: Lighthill stress tensor, Ffowcs Williams–Hawkings equation, jet noise scaling
- 10.9 Underwater advanced: parabolic equation, normal modes, time reversal, ocean tomography
- 10.10 Time-domain room acoustics: image-source method, ray tracing, auralization
- 10.11 Statistical wave theory: random fields, reverberation statistics, diffusion equation for energy density

**Part 11 — Comparative Analysis** (~1,500 w): vs D08, D09, D11/D12, D14/D15, D37, D49, D36 — table + prose; acoustic–EM analogies and their limits.

**Part 12 — Open Problems & Frontiers** (~1,500 w): turbulence noise prediction; nonlinear shock–turbulence interaction; quantum-limited acoustic sensing; acoustic metamaterial limits; room-acoustics auralization fidelity; infrasound source inversion; medical ultrasound beyond diffraction limit.

**Part 13 — Reference & Technical Archive** (~2,250 w): glossary (~250 terms), equation index, symbol index, constants table (c₀ in air/water/solids), unit conversions (dB formulas), timeline, scientist table, data tables (absorption coefficients, sound speeds, animal hearing ranges), standards list (ISO/ANSI/IEC).

**Part 14 — Critical Synthesis** (~1,250 w)

**Part 15 — Bibliography** (~2,000 w): annotated, tiered, verified.

## Hierarchical topic tree (S1) — selected deep branches

```
PHYS-D10 Acoustics & Wave Mechanics
├── Part 1 Scope
├── Part 2 History
│   ├── 2.x Mersenne 1636
│   │   ├── speed-of-sound measurement method
│   │   ├── string vibration laws
│   │   └── harmonic theory
│   ├── 2.x Newton→Laplace sound-speed saga
│   │   ├── Principia passage (1687)
│   │   ├── Biot measurements (1809)
│   │   └── Laplace adiabatic correction (1816)
│   └── 2.x 20th c.: Langevin, sonar, Lighthill, Blackstock
├── Part 3 Concepts
│   ├── Wave quantities (f, ω, k, λ, c)
│   ├── Levels (dB, weighting)
│   └── Impedance (Z, Z₀, radiation impedance)
├── Part 4 Math
│   ├── Wave equation derivation chain
│   ├── Fourier methods
│   ├── Separation of variables
│   └── Green's functions / distributions
├── Part 5 Laws
│   ├── Linear acoustics equation set
│   ├── Elastic wave equations
│   ├── Sabine formula
│   └── Nonlinear equations (Burgers, KdV, Westervelt)
├── Part 6 Frameworks
│   ├── Linear fluid acoustics
│   ├── Statistical vs modal room acoustics
│   ├── Nonlinear frameworks
│   └── Aeroacoustic analogy
├── Part 7 Phenomena
│   ├── Propagation: spreading, diffraction, interference
│   ├── Boundary phenomena: reflection, transmission, absorption
│   ├── Room acoustics: RT60, modes, critical distance
│   ├── Underwater: SOFAR, refraction, scattering
│   ├── Elastic waves: P/S/Rayleigh/Love
│   ├── Nonlinear: steepening, shocks, streaming, cavitation
│   ├── Musical: strings, pipes, membranes, Helmholtz
│   └── Perceptual: pitch, loudness, masking
├── Part 8 Experiments
│   ├── Microphones & calibration
│   ├── Field probes & arrays
│   ├── Ultrasound transducers
│   └── Room/underwater measurement standards
├── Part 9 Applications
│   ├── Architectural acoustics
│   ├── Noise control
│   ├── Sonar & ocean monitoring
│   ├── Medical/industrial ultrasound
│   ├── Musical instruments & audio
│   └── Environmental/infrasound
├── Part 10 Advanced
│   ├── Waveguides & normal modes
│   ├── Elastic waveguides (Lamb waves)
│   ├── Scattering & reverberation
│   ├── Porous media (Biot theory)
│   ├── Active noise control
│   ├── KZK equation & shock dynamics
│   └── Aeroacoustic advanced methods
└── Parts 11–15 Comparative/Open/Archive/Synthesis/Bibliography
```

| Part | Words |
|------|-------|
| 1 | 3,750 |
| 2 | 7,000 |
| 3 | 8,500 |
| 4 | 9,000 |
| 5 | 9,000 |
| 6 | 7,000 |
| 7 | 7,000 |
| 8 | 5,250 |
| 9 | 4,500 |
| 10 | 5,500 |
| 11 | 1,500 |
| 12 | 1,500 |
| 13 | 2,250 |
| 14 | 1,250 |
| 15 | 2,000 |
| **Total** | **75,000** |

## Allocation note (justification, per BLUEPRINT §13)

The blueprint's percentage table sums to 96.5%, not 100% (verified). This plan uses a corrected allocation summing exactly to 75,000. D10 receives +2.5% to Part 4 (wave mechanics demands heavier PDE/Fourier infrastructure), +2.5% to Part 5 (extensive equation set: acoustic, elastic, room, nonlinear, sonar), +0.5% each to Parts 6, 7, 10 (broad framework/phenomena coverage), and +0.75% to Part 15 (55-entry bibliography). Deviations documented here per blueprint rules.
