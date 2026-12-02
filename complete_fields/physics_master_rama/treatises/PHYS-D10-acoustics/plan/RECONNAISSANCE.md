---
title: "PHYS-D10 ACOUSTICS & WAVE MECHANICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D10-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (~8 installments)"
---
# PHYS-D10 ACOUSTICS & WAVE MECHANICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D10-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (~8 installments)

---

## 1. Discipline identity

Acoustics and Wave Mechanics is the study of mechanical waves — the propagation of vibrations through continuous media — together with the general theory of one- and three-dimensional wave phenomena that cuts across acoustics, elasticity, hydrodynamics, and optics. It encompasses linear acoustics in fluids (sound), wave mechanics in elastic solids (elastic waves, seismic waves at introductory level), the acoustics of rooms and rooms' occupants' perception (architectural/room acoustics), underwater acoustics, nonlinear wave phenomena (shock formation, parametric arrays, soliton introductions), musical acoustics, and the general mathematical theory of wave propagation (1D wave equation, d'Alembert solutions, Fourier decomposition, dispersion, phase vs group velocity, waveguides). Psychoacoustics enters as an introduction only; deep perceptual treatment defers to D38/D43 territory (actually D38 biophysics/nerve and hearing science cross-references).

## 2. Scope

### 2.1 In scope

- **Wave mechanics (general foundations):** 1D wave equation; d'Alembert solution; standing waves; separation of variables; Fourier series/transforms for waves; superposition; energy transport; dispersion relations ω(k); phase vs group velocity; wave packets; waveguides and modes (introductory).
- **Linear acoustics in fluids:** derivation of the wave equation from mass/momentum/energy conservation for a compressible inviscid fluid; speed of sound c₀ = √(∂p/∂ρ)_s; density/pressure/velocity relations; acoustic impedance Z = ρc; intensity, power, radiation impedance; reflection/transmission at boundaries; decibel scale and level quantities; reciprocity principle.
- **Acoustics in solids (elastic waves):** longitudinal (P), shear (S), and surface/Rayleigh waves at introductory level; elastic moduli and wave speeds; plate and rod waves intro; seismic wave types mapped to D37 boundary.
- **Room acoustics:** reverberation time (Sabine formula and Eyring/Sabine refinements); absorption coefficients; modes in enclosures; critical distance; early reflections; acoustic metrics (RT60, C50, STI intro); architectural acoustics applications.
- **Underwater acoustics:** sound speed profile; SOFAR channel; absorption mechanisms; sonar equation (active/passive); transducers.
- **Nonlinear acoustics:** finite-amplitude effects; waveform steepening; shock formation distance; Burgers equation intro; parametric arrays (Westervelt); soliton introduction (Korteweg–de Vries, deferring deep treatment to D49); radiation pressure.
- **Musical acoustics:** strings, pipes, membranes, bars; harmonic series; inharmonicity; instrument families; Helmholtz resonators.
- **Ultrasound and infrasound:** generation, propagation, applications; infrasound detection and environmental monitoring.
- **Noise and vibration control:** sound insulation, active noise control intro, damping treatments, vibration isolation.
- **Psychoacoustics (introductory only):** pitch/loudness perception basics, masking, critical bands — full hearing neuroscience → D38.

### 2.2 Out of scope (deferred / boundary rulings)

- Vorticity, turbulence, Navier–Stokes full theory → **D08** (D10 uses only the compressible inviscid Euler equations' acoustic limit).
- Full elasticity theory, stress/strain tensors, plasticity → **D09** (D10 uses linear isotropic elasticity results as tools).
- Electromagnetic waves, optics → **D11/D12/D14/D15**; only *analogies* between acoustic and EM wave phenomena are noted.
- Deep seismology, Earth's interior, earthquake mechanics → **D37** (D10 covers elastic wave types and propagation physics only).
- Solitons, chaos, nonlinear dynamics deep theory → **D49** (D10 treats acoustic nonlinearity phenomenologically + KdV intro).
- Plasma waves → **D36**; EM waveguide theory details → **D12**.
- Full hearing/perception neuroscience → **D38/D43**; D10 covers psychoacoustics at textbook-intro level.
- Quantum acoustics / phonon quantization → **D20/D27** (phonons as quasiparticles live in D27).

## 3. Branch / subdiscipline map

1. Wave mechanics fundamentals (1D/3D wave equations, superposition, Fourier methods)
2. Linear acoustics in fluids (theory, sources, radiation, impedance)
3. Elastic waves in solids (P/S/Rayleigh, rods/plates, anisotropy intro)
4. Room and architectural acoustics
5. Underwater acoustics
6. Nonlinear acoustics
7. Musical acoustics
8. Ultrasound & infrasound
9. Noise control and vibration engineering
10. Psychoacoustics (introductory)
11. Waveguide/acoustic modes & scattering (advanced intro)
12. History of acoustics (Antiquity→modern)

## 4. Mathematical prerequisites

Algebra, trigonometry, calculus (single & multivariable), ODEs (second-order linear constant coefficient — D01), partial derivatives, basic vector calculus (divergence, gradient, curl — D03), Fourier series/transforms (D03 authoritative), complex exponentials, basic tensor/continuum notation (D09-light), separation of variables for PDEs (D03). D03 supplies: PDE classification, Green's functions, distributions (delta functions for point sources), Fourier transform theory, asymptotics.

## 5. Notation conventions (fixed for this treatise)

- Acoustic pressure: p(**r**,t) — the *excess* pressure over ambient p₀; never confuse with total pressure.
- Particle velocity: **v**(**r**,t); condensation s = ρ'/ρ₀; density ρ = ρ₀ + ρ'.
- Speed of sound in fluid: c₀ = √(∂p/∂ρ)_s; in solids c_L, c_T, c_R for longitudinal, transverse, Rayleigh.
- Angular frequency ω = 2πf; wavenumber k = ω/c; wavelength λ = c/f.
- Specific acoustic impedance Z = p/v (Pa·s/m); characteristic impedance of medium Z₀ = ρ₀c₀.
- Intensity I = ⟨p v⟩ (W/m²); sound intensity level L_I = 10 log₁₀(I/I_ref), I_ref = 10⁻¹² W/m²; sound pressure level L_p = 20 log₁₀(p_rms/p_ref), p_ref = 20 µPa.
- Decibel: level = 10 log₁₀(quantity/reference quantity).
- Time-averaging ⟨·⟩ over one period for harmonic fields.
- SI units throughout; c₀ ≈ 343 m/s air at 20 °C (compute from thermodynamic properties, not memorized).

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D01 Classical Mechanics | Oscillations (SHM, damped/driven) assumed known; D10 extends to *fields* and *waves in media*. |
| D03 Mathematical Physics | PDE theory, Fourier methods, Green's functions, distributions authoritative in D03; D10 applies them. |
| D04 Measurement | Microphone calibration, sound level meter standards, uncertainty → D04 details; D10 uses results. |
| D08 Fluid Mechanics | Compressible Euler equations → D08 full; D10 derives acoustic limit and stops at weakly nonlinear (Burgers). |
| D09 Continuum Mechanics | Stress/strain tensor, elasticity constants authoritative in D09; D10 uses c_L, c_T, c_R results. |
| D11/D12 Electromagnetism | EM waves authoritative there; D10 notes acoustic–EM analogies (impedance, reflection) without re-deriving Maxwell. |
| D14/D15 Optics | Optics authoritative there; D10 uses wave-optics *analogies* only (Huygens, diffraction of sound). |
| D37 Geophysics | Seismic wave *physics* (P/S/Rayleigh/Love, anisotropy) → D10 intro; Earth structure, tomography, earthquake source mechanics → D37. |
| D49 Nonlinear Dynamics | Solitons, KdV inverse scattering, chaos → D49; D10 covers acoustic shocks, parametric arrays, KdV *introduction*. |
| D36 Plasma Physics | Plasma waves, Langmuir waves, MHD waves → D36; D10 notes formal analogies only. |
| D38 Biophysics | Hearing physiology, cochlea mechanics, psychoacoustics deep → D38; D10 gives perception-level intro. |
| D43 Applied Physics | Transducer engineering detail, sonar systems engineering → D43; D10 covers physical principles. |

## 7. Key figures and canonical contributions (verified)

- **Ancient/medieval:** Pythagoras (string ratios, consonance); Aristotle (sound as motion of air); Vitruvius (theater acoustics, resonance vessels); Boethius (transmission of vibration); Chinese bell-founders; Jesuit acoustics in 17th-c. China.
- **Scientific revolution:** Galileo Galilei — pitch proportional to frequency of vibration (Discorsi, 1638); Marin Mersenne — first systematic acoustic treatise *Harmonie universelle* (1636); measured speed of sound (~340–350 m/s, within ~5%); string vibration laws (Mersenne's law f ∝ √(T/μ)/L).
- **18th century:** Newton — Principia (1687) Book I corollary? Actually the sound-speed passage in *Principia* (Prop. on propagation of pulses in elastic media, 1687) gave erroneous v = √(P/ρ) ≈ 968 ft/s (~295 m/s, missing adiabatic factor γ); Euler — fluid mechanics foundations (1740s–50s); Bernoulli — Hydrodynamica (1738), pressure; d'Alembert; Lagrange; Biot — measured speed of sound in gases/solids (1809 *Traité de physique*); Laplace — 1816 correction: adiabatic compression gives v = √(γP/ρ) ≈ 1.41× Newton's value, resolving the discrepancy with experiment.
- **19th century:** Stokes — viscous/acoustic boundary-layer theory, attenuation; Helmholtz — *Die Lehre von den Tonempfindungen* (1863, *On the Sensations of Tone*, trans. 1870/1877/1885); resonators; Rayleigh — *The Theory of Sound* (1877–78, 2 vols, 2nd ed. 1894–96) — the founding systematic treatise: wave equation, vibration of plates, room acoustics, diffraction of sound; Kundt's tube (1866); Quincke; Koenig; Savart; Wheatstone (acoustic instruments); Helmholtz–Kelvin vortex analogies.
- **Early 20th century:** Sommerfeld — wave propagation theory, radiation condition, diffraction integrals; Lummer & Pringsheim — blackbody (cross-ref); Langevin — piezoelectric ultrasound generation (1917); Wood — ultrasonic interference optics; Debye — relaxation absorption in liquids; Stokes–Kirchhoff attenuation formula.
- **Mid-20th century:** Lighthill — aeroacoustics (*On Sound Generated Aerodynamically*, Proc. Roy. Soc. A 211, 1952; 1978 review); sonar and WWII acoustics (Thorp 1967 absorption measurements); Westervelt — parametric arrays (1960s); Blackstock — nonlinear acoustics synthesis (1960s–70s); Burgers equation; Korteweg–de Vries (1895) solitons.
- **Late 20th century:** Kuttruff — *Room Acoustics*; Beranek — *Acoustics* (1954/1960/1993/2006); Morse & Ingard — *Theoretical Acoustics* (1968); Pierce — *Acoustics* (1981/1989/2019); Kinsler, Frey, Coppens, Sanders — *Fundamentals of Acoustics* (4th ed. 2000); Skudrzyk — *The Foundations of Acoustics* (1971); Medwin & Clay — *Fundamentals of Acoustics Underwater*; Beyer — nonlinear acoustics texts; Hamilton & Blackstock — *Nonlinear Acoustics* (1998/2008); Crighton et al. — *Modern Methods in Analytical Acoustics*.

## 8. Landmark experiments / evidence

- Mersenne's pendulum-timed cannon measurement of v_sound (1636, *Harmonie universelle*).
- Newton's erroneous prediction vs. measured ~340 m/s → Laplace's 1816 adiabatic correction.
- Biot's sound-speed measurements in solids and gases (1809).
- Kundt's tube standing-wave visualization (1866).
- Rayleigh's reverberation experiments (Sabine's precursor data).
- Sabine's 1895–1900 Harvard lecture-hall reverberation measurements → Sabine formula (Sabine 1922/1930).
- Langevin's piezoelectric transducer (1917) enabling ultrasonic generation/detection.
- Wood's ultrasonic diffraction experiments; pulse-echo ultrasound (Dussik 1942 medical; naval sonar WWII).
- Thorp's underwater absorption measurements (1963/1967).
- Lighthill's aeroacoustic theory validated by jet-noise data (1950s–60s).
- Blackstock's shock-tube / parametric-array experiments; N-wave waveforms in shock tubes.
- Modern: precision laser-vibrometry sound fields; phased-array sonar; finite-element room acoustics; soliton experiments in shallow water (Zabusky & Kruskal 1965 numerical discovery context).

## 9. Research literature (primary anchors)

**Tier 1 primary:** Mersenne *Harmonie universelle* (1636); Newton *Principia* (1687, sound passage in Book I); Laplace "Sur la vitesse du son" *J. Phys.* 1816; Biot *Traité de physique* (1809/1816); Stokes papers on sound attenuation (1845–1851); Rayleigh *The Theory of Sound* (1877–78); Helmholtz *Die Lehre von den Tonempfindungen* (1863); Sabine *Collected Papers on Acoustics* (1922) and *Architectural Acoustics* (1930); Langevin 1917 C. R. Acad. Sci. piezoelectric papers; Lighthill Proc. Roy. Soc. A 211 (1952) 564–587; Blackstock early N-wave/shock papers (1960s); Westervelt J. Acoust. Soc. Am. parametric-array papers (1963); Korteweg–de Vries 1895; Zabusky & Kruskal PRL 15 (1965) 240–243 (soliton recurrence — cross-ref D49).

**Tier 2 authoritative texts (candidate core set):** Morse & Ingard *Theoretical Acoustics* (1968); Pierce *Acoustics: An Introduction to Its Physical Principles and Applications* (1989/2019); Kinsler, Frey, Coppens & Sanders *Fundamentals of Acoustics* (4th ed. 2000); Beranek & Mellow *Acoustics: Sound Fields and Transducers*; Skudrzyk *The Foundations of Acoustics* (1971); Kuttruff *Room Acoustics* (5th/6th ed.); Medwin & Clay *Fundamentals of Acoustics Underwater*; Hamilton & Blackstock *Nonlinear Acoustics* (2nd ed. 2008); Beyer *Nonlinear Acoustics* (1974); Crighton, Dowling, Ffowcs Williams, Heckl & Leppington *Modern Methods in Analytical Acoustics* (1992); Kinsler & Frey earlier eds.; Irvine *Acoustics of Elastic Solids*; Eringen & Suhubi *Elastodynamics* (elastic waves); Graff *Wave Motion in Elastic Solids*; Miklowitz *Elastic Waves and Waveguides*; Achenbach *Wave Propagation in Elastic Solids*; Junger & Feit *Sound, Structures, and Their Interaction* (vibroacoustics); Bies & Hansen *Engineering Noise Control*; Crocker *Encyclopedia of Acoustics*; Rossing, Moore & Wheeler *The Science of Sound*; Fletcher & Rossing *The Physics of Musical Instruments*; Benade *Fundamentals of Musical Acoustics*; Thorp & Rashlec? (no — use Medwin & Clay); Urick *Principles of Underwater Sound*; Jensen, Kuperman, Porter & Schmidt *Computational Ocean Acoustics*; Tolstoy & Clay *Ocean Acoustics*; Glegg & Devenish *Aircraft Noise* (aeroacoustics intro); Dowling & Ffowcs Williams *Sound and Sources of Sound* (Lighthill formalism); Howe *Theory of Vortex Sound*; Pierce *Acoustics*; spectral/Fourier references: Bracewell *The Fourier Transform and Its Applications*.

**Tier 3 reviews/databases:** JASA review articles; Acoustical Society of America standards; ANSI S1 series; ISO 3744/9613; ITU-R noise recommendations; NIST acoustics calibration; CODATA 2022 (speed of sound data); Infrasound monitoring network (CTBTO); NOAA ocean acoustics references.

**Tier 4 historical:** Mersenne correspondence; Euler *Scientia navalis*; Rayleigh's collected works; Sabine's collected papers; C. V. Raman? (no — Raman's work is optics); Laplace *Mécanique céleste* vol. V supplement (sound-speed memoir); Truesdell *Rational Thermodynamics* historical essays on elasticity; Darrigol *Worlds of Sound* (2018 — excellent scholarly history of acoustics).

## 10. Known pitfalls to avoid

- Confusing *acoustic pressure* p (excess over ambient) with total pressure.
- Presenting Newton's v = √(P/ρ) as "wrong physics" — it was correct for isothermal compression; Laplace showed adiabatic (γ ≈ 1.4) is correct.
- Confusing intensity (W/m²) with intensity *level* (dB); pressure vs intensity level reference values (20 µPa vs 10⁻¹² W/m²).
- Treating decibel as linear — it is logarithmic.
- Group velocity ≠ energy velocity in general; energy velocity ≤ c in passive media; anomalous dispersion.
- Speed of sound in air depends on temperature (∝√T absolute); do not give a single "constant" without conditions.
- Sabine formula assumes diffuse field; fails in small/absorptive rooms → Eyring correction.
- Nonlinear acoustics: shocks violate naive energy conservation intuition — entropy production matters (Burgers).
- Historical misattribution: Galton whistle (1870s) vs Galton's earlier work; Kundt tube attribution; Marconi? No — sonar credit disputes (Fessenden vs echo-ranging pioneers) — present carefully.
- Musical acoustics: inharmonicity of stiff strings; end correction for pipes.
- Seismology boundary: do not teach earthquake source theory (D37); do teach wave types.
- Avoid claiming psychoacoustic "laws" beyond established psychoacoustics (equal-loudness contours ISO 226, A/C/Z weighting IEC 61672).

## 11. Completion criteria for this treatise

All 15 parts developed; 75,000 words target met; `audit/PHYS-D10_AUDIT.md` signed off before COMPLETE status. Hierarchical topic tree (S1) present in TOC_AND_ALLOCATION.md.
