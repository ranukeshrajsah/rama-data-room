---
domain_id: AA-20-347
title: Cosmic Microwave Background
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/cosmic_microwave_background.md
document_type: document
last_reviewed: 2026-11-24
---

# 347. Cosmic Microwave Background

## Abstract

The cosmic microwave background (CMB) is the thermal radiation
relic of the hot, dense early universe, emitted at recombination
(z ≈ 1100, t ≈ 380,000 yr) when electrons and protons combined into
neutral hydrogen and photons decoupled. Today it is a nearly perfect
blackbody with T₀ = 2.7255 ± 0.0006 K, isotropic to ~10⁻⁵ after removing
the kinematic dipole, with temperature anisotropies that encode the
geometry, contents, and initial conditions of the universe. This
treatise covers the CMB's blackbody spectrum (FIRAS), the anisotropy
power spectrum (COBE, WMAP, Planck), the physics of acoustic peaks,
polarization (E-modes, B-modes), secondary anisotropies (lensing,
SZ, ISW), foregrounds, and the parameter constraints that make the CMB
cosmology's most powerful probe. Evidence labels follow corpus
standards; low-ℓ anomalies are CONTESTED.

## Keywords

CMB, cosmic microwave background, blackbody, recombination, acoustic peaks, polarization, Sachs-Wolfe, Planck, WMAP, COBE

---

## 1. Definition and Scope

The CMB is the blackbody radiation field permeating the universe,
with present temperature

    T₀ = 2.7255 ± 0.0006 K        (Fixsen 2009)

corresponding to a photon energy density

    u_γ = a_R T₀⁴ ≈ 4.2 × 10⁻¹⁴ J/m³

where a_R = 7.566×10⁻¹⁶ J m⁻³ K⁻⁴ is the radiation constant. It was
emitted at recombination (z ≈ 1100) when the universe was ~380,000
years old and T ≈ 3000 K, then redshifted by a factor 1100 to its
current microwave temperature.

Scope: the spectrum, anisotropies, polarization, secondary effects,
foregrounds, and cosmological parameter extraction.

## 2. Historical Origins

- **Alpher, Herman, Gamow (1948)**: predicted a ~5 K blackbody
  background from the hot Big Bang.
- **Dicke, Peebles, Roll, Wilkinson (1965)**: calculated expected
  anisotropies (~10⁻³–10⁻⁴).
- **Penzias & Wilson (1965)**: serendipitous discovery of the 3 K
  background at Bell Labs — Nobel Prize 1978.
- **COBE (1989–1993)**: FIRAS measured perfect blackbody; DMR
  detected anisotropies at 10⁻⁵ — Nobel 2006 (Mather, Smoot).
- **WMAP (2001–2010)**: precision full-sky maps.
- **Planck (2009–2013)**: definitive temperature and polarization
  maps; parameters to ~1%.
- **Ground-based**: ACT, SPT, BICEP/Keck — small-scale and
  polarization.

## 3. Development of Understanding

1. **1948–1965**: prediction and discovery.
2. **1965–1990**: confirmation as Big Bang relic; Sunyaev–Zel'dovich
   effect predicted.
3. **1990–2003**: COBE blackbody + anisotropies; WMAP precision.
4. **2009–present**: Planck definitive parameters; polarization
   searches for inflationary B-modes.

## 4. Fundamental Physical Principles

### 4.1 Blackbody spectrum

The CMB spectrum is Planckian:

    I_ν = (2hν³/c²) / [exp(hν/kT) − 1]

FIRAS measured deviations < 10⁻⁴ of peak — the most perfect blackbody
observed in nature. Chemical potential |μ| < 9×10⁻⁵ (Mather et al.
1994), Compton y < 1.5×10⁻⁵.

### 4.2 Temperature evolution

The CMB temperature scales as T ∝ 1/a:

    T(z) = T₀(1+z)

At recombination z ≈ 1100: T ≈ 3000 K. The spectrum remains
blackbody because expansion preserves the Planck form (Liouville's
theorem + adiabatic expansion).

### 4.3 Anisotropies

Temperature fluctuations ΔT/T ~ 10⁻⁵ on degree scales encode:

- **Sachs–Wolfe plateau** (large scales): gravitational redshift from
  potential wells at last scattering + intrinsic fluctuations.
- **Acoustic peaks** (degree scales): photon–baryon plasma oscillations
  frozen at recombination.
- **Damping tail** (small scales): Silk damping from photon diffusion.
- **Secondary anisotropies**: lensing, SZ, ISW, reionization.

### 4.4 Polarization

Thomson scattering at recombination polarizes the CMB:

- **E-modes**: gradient-type polarization, detected by Planck.
- **B-modes**: curl-type, from lensing (detected) and possibly
  inflationary gravitational waves (not yet detected at primordial
  level).

## 5. Mathematical Foundations

### 5.1 Angular power spectrum

The temperature anisotropy is expanded in spherical harmonics:

    ΔT(θ,φ)/T₀ = Σ_{ℓm} a_{ℓm} Y_{ℓm}(θ,φ)

The power spectrum C_ℓ = ⟨|a_{ℓm}|²⟩. Acoustic peaks at ℓ ≈ 220
(first), 540, 800 correspond to oscillation modes.

### 5.2 Acoustic scale

The angular size of the sound horizon at last scattering:

    θ_* = r_s(z_*)/D_A(z_*) ≈ 0.0104 rad ≈ 0.6°

where r_s ≈ 147 Mpc is the comoving sound horizon and D_A the angular
diameter distance. This fixes Ω_m h² and Ω_Λ.

### 5.3 Parameter constraints (Planck 2018)

| Parameter | Value | Meaning |
|-----------|-------|---------|
| Ω_b h² | 0.02237 ± 0.00015 | Baryon density |
| Ω_c h² | 0.1200 ± 0.0012 | Cold dark matter |
| H₀ | 67.36 ± 0.54 km/s/Mpc | Hubble constant |
| n_s | 0.9649 ± 0.0042 | Scalar spectral index |
| A_s | 2.1×10⁻⁹ | Scalar amplitude |
| τ | 0.0544 ± 0.0073 | Reionization optical depth |
| Ω_k | 0.0007 ± 0.0019 | Curvature |
| t₀ | 13.787 ± 0.020 Gyr | Age |

### 5.4 Worked example: acoustic peak position

The first peak at ℓ ≈ 220 corresponds to the fundamental acoustic mode
that completed half an oscillation by recombination. The peak positions
are determined by the sound horizon and angular diameter distance —
encoding the geometry and expansion history.

## 6. Observational Evidence

### 6.1 Spectrum

- **FIRAS (COBE)**: T = 2.725 ± 0.002 K, perfect blackbody.
- **ARCADE 2**: confirmed; possible excess at low frequency (disputed).

### 6.2 Anisotropies

- **COBE DMR**: first detection ΔT/T ~ 10⁻⁵.
- **WMAP**: 5-year, 7-year, 9-year maps; parameters.
- **Planck**: definitive temperature + polarization; lensing.
- **ACT, SPT**: small-scale (ℓ > 2000) temperature + polarization.

### 6.3 Polarization

- **Planck**: E-mode spectrum; τ measurement.
- **BICEP/Keck**: upper limit r < 0.036 (95% CL) on tensor/scalar
  ratio — no primordial B-mode detection yet.
- **SPTPol, ACTPol**: lensing B-modes.

### 6.4 Secondary anisotropies

- **CMB lensing**: Planck lensing power spectrum; mass maps.
- **SZ effect**: cluster distortions; used for cluster cosmology.
- **ISW**: cross-correlation with galaxy surveys probes dark energy.
- **kSZ**: kinetic SZ from cluster motions.

## 7. Major Contributors

- **Alpher, Herman, Gamow**: prediction.
- **Penzias, Wilson**: discovery.
- **Dicke, Peebles, Roll, Wilkinson**: theory.
- **Mather, Smoot**: COBE (Nobel 2006).
- **Page, Bennett**: WMAP.
- **Planck Collaboration**: definitive parameters.
- **BICEP/Keck, ACT, SPT**: ground-based polarization.

## 8. Theoretical Models

- **ΛCDM**: standard model; C_ℓ fits with 6 parameters.
- **Inflation**: predicts nearly scale-invariant, Gaussian perturbations
  — confirmed by CMB.
- **Non-Gaussianity**: Planck limits f_NL ~ O(10) — consistent with
  inflation.
- **Topological defects**: ruled out as primary perturbation source.
- **Alternative**: cosmic strings, textures — subdominant constraints.

## 9. Uncertainties and Unsolved Problems

- **Low-ℓ anomalies**: axis of evil, cold spot, hemispherical asymmetry
  — CONTESTED (may be systematics or flukes).
- **B-mode detection**: inflationary gravitational waves not yet
  detected; r < 0.036.
- **Hubble tension**: CMB H₀ = 67.4 vs. distance ladder 73.
- **Optical depth τ**: affects n_s and H₀; Planck τ = 0.054 ± 0.007.
- **Foregrounds**: Galactic dust, synchrotron — must be separated.
- **Lensing**: nonlinear effects complicate small-scale interpretation.

## 10. Interdisciplinary Relationships

General relativity, plasma physics (recombination), atomic physics
(hydrogen transitions), nuclear physics (BBN context), particle
physics (neutrinos, inflation), and observational astronomy
(instrumentation, data analysis).

## 11. Comprehensive Synthesis

The CMB is cosmology's most powerful probe: a nearly perfect blackbody
whose anisotropies encode the universe's geometry, contents, age, and
initial conditions. COBE discovered it, WMAP mapped it, Planck
measured it to ~1% precision. The acoustic peaks confirm flat ΛCDM
with Ω_b h² = 0.022, Ω_c h² = 0.12, H₀ = 67.4. Polarization searches
for inflationary B-modes continue; current limits r < 0.036. The CMB
is DIRECTLY OBSERVED and MULTI-OBSERVATION SUPPORTED; low-ℓ
anomalies and the Hubble tension are CONTESTED.

## Depth-Expansion Addendum (2026-11-24)

### A1. Discovery history and observational milestones

The CMB was predicted by Alpher, Bethe & Gamow (1948) as the
relic radiation of the hot Big Bang, with temperature ~5 K.
Dicke, Peebles, Roll & Wilkinson (1965) at Princeton were
building a horn antenna to detect it when Penzias & Wilson at
Bell Labs found an unexplained 3.5 K excess at 7.35 cm
(4080 MHz) — the discovery paper (ApJ 142, 419) appeared July
1965. The blackbody spectrum was confirmed by COBE FIRAS
(1990): T = 2.72548 ± 0.00057 K, deviations < 50 ppm — the most
perfect blackbody ever measured (DIRECTLY OBSERVED).

Mission timeline:
- **COBE** (1989–1993): DMR discovered anisotropies at δT/T ~
  10⁻⁵ on 7°–90° scales; FIRAS measured spectrum.
- **WMAP** (2001–2010): 13-yr mission, 0.2° resolution, measured
  Ω_b, Ω_m, Ω_Λ, n_s, τ to few %; first year data (2003) gave
  H₀ = 71 ± 4 km/s/Mpc.
- **Planck** (2009–2013): 9 frequency channels 30–857 GHz,
  5 arcmin resolution; definitive parameter constraints;
  polarization data on large scales.
- **ACT** (2013–): 6 m telescope, small-scale anisotropies,
  lensing, SZ clusters.
- **SPT** (2010–): 10 m, damping tail, lensing, B-modes search.
- **Simons Observatory** (2025–): upgraded ACT+SPT, polarization.
- **CMB-S4** (2030s): proposed Stage-IV, cosmic-variance-limited.

### A2. The blackbody spectrum in detail

The CMB spectrum is the most perfect Planck blackbody ever
measured:

    I_ν = (2hν³/c²) / (exp(hν/kT) − 1)

with T = 2.72548 K. FIRAS measured 43 frequencies from
2 cm⁻¹ to 21 cm⁻¹ wavenumber (60–630 GHz); residuals < 50 ppm
of peak brightness. The y-distortion parameter |y| < 1.5×10⁻⁶
and μ-distortion |μ| < 9×10⁻⁵ (95% CL) — constraining energy
injection at z < 5×10⁴ and z > 5×10⁴ respectively.

The temperature is measured via:
- FIRAS absolute calibration (thermodynamic, ~1 mK accuracy).
- DMR/WMAP/Planck dipole: T_dipole = 3.364 ± 0.017 mK (our
  motion ~369 km/s toward (l,b) = (264°, 48°)).
- Spectral index: β = −2.996 ± 0.017 (consistent with −3 Rayleigh-
  Jeans... actually β ≈ −3 for blackbody I_ν ∝ ν³ in RJ limit).

### A3. Anisotropy structure — detailed

The CMB temperature field ΔT(θ,φ)/T decomposes into spherical
harmonics:

    ΔT/T = Σ_{ℓm} a_{ℓm} Y_{ℓm}(θ,φ)

Power spectrum C_ℓ = ⟨|a_{ℓm}|²⟩:

- **Large scales (ℓ < 30)**: Sachs–Wolfe plateau C_ℓ ≈ const
  (ℓ(ℓ+1)C_ℓ/2π ≈ 1000 μK²); probes inflation + reionization.
- **First peak (ℓ ≈ 220)**: compression maximum of acoustic
  oscillations; position θ_* = r_s/D_* ≈ 1.04°.
- **Second peak (ℓ ≈ 550)**: rarefaction; height ratio to first
  peak constrains Ω_b h².
- **Third peak (ℓ ≈ 800)**: compression; constrains Ω_m h².
- **Damping tail (ℓ > 1500)**: Silk damping + finite
  last-scattering width; exponential cutoff.
- **Lensing smoothing**: CMB photons are lensed by intervening
  matter, smoothing peaks slightly; measured via 4-point
  functions.

### A4. Polarization in detail

CMB polarization arises from Thomson scattering of quadrupole
anisotropies at last scattering:

- **E-modes**: gradient-type polarization; generated at
  recombination (acoustic peaks at ℓ ~ 400–1000) and
  reionization (large scales ℓ < 20).
- **B-modes**: curl-type; from primordial gravitational waves
  (inflation) + lensing conversion of E-modes.
- **Planck measurement**: EE spectrum to ℓ ~ 1500; TE cross-
  correlation; reionization optical depth τ = 0.054 ± 0.007.
- **BICEP/Keck**: B-mode search; r < 0.036 (95% CL) latest;
  claimed BICEP2 signal (2014) was dust foreground.
- **Lensing B-modes**: detected at ~10σ by SPT/ACT/Planck
  cross-correlation; amplitude consistent with ΛCDM lensing.

Polarization power spectra:
- EE: peaks at ℓ ~ 400, 800, 1200 (recombination).
- BB: lensing peak at ℓ ~ 1000; inflationary signal would peak
  at ℓ ~ 80–100.
- TE: out-of-phase with TT by ~90°.

### A5. Secondary anisotropies

After last scattering, CMB photons interact with structure:

- **Thermal SZ effect**: CMB photons gain energy scattering
  off hot cluster electrons; ΔT/T = y g(x) with y ~ 10⁻⁴–10⁻⁵;
  detected by Planck, ACT, SPT — catalog of ~1000+ clusters.
- **Kinetic SZ**: Doppler shift from cluster bulk motion;
  ~μK level; detected statistically.
- **CMB lensing**: matter deflects CMB photons; remaps
  temperature/polarization; measured via trispectrum and
  cross-correlation with LSS; constrains Σm_ν and growth.
- **ISW effect**: photons gain/lose energy traversing evolving
  gravitational potentials; detected at ~4σ; probes dark energy
  and modified gravity.
- **Rees–Sciama effect**: nonlinear ISW from collapsing
  structures; small (~sub-μK).
- **Patchy reionization**: spatially varying optical depth
  creates additional anisotropies at ℓ ~ 3000–10000.

### A6. Foreground contamination

CMB observations must subtract Galactic and extragalactic
foregrounds:

- **Synchrotron**: Galactic + extragalactic; steep spectrum
  (I ∝ ν^{−0.7}); dominant at low frequencies (< 70 GHz).
- **Free-free (bremsstrahlung)**: Galactic H II regions;
  flat spectrum; significant at 30–100 GHz.
- **Thermal dust**: Galactic dust emission; I ∝ ν^{1.5–2}B_ν(T_d)
  with T_d ~ 20 K; dominant at high frequencies (> 100 GHz).
- **Anomalous microwave emission (AME)**: dust-correlated
  emission at 20–60 GHz; likely spinning dust grains; detected
  by Planck.
- **Point sources**: radio galaxies, dusty star-forming galaxies;
  subtracted statistically.
- **Zodiacal light**: interplanetary dust; significant for
  FIRAS absolute calibration.

Multi-frequency observations (30–857 GHz for Planck) allow
component separation via spectral fitting (Commander, NILC,
SEVEM pipelines).

### A7. CMB anomalies

Several large-scale anomalies persist:

- **Low quadrupole**: C_2 lower than ΛCDM expectation (~1 in
  1000 probability); could be statistical fluke or physics.
- **Axis of evil**: quadrupole and octupole aligned; ~99.9%
  significance; unexplained.
- **Cold spot**: ~5° region in Eridanus ~70 μK colder than
  surroundings; could be supervoid (ISW) or statistical.
- **Hemispherical asymmetry**: power slightly higher in one
  hemisphere; ~3σ.
- **Parity asymmetry**: odd-ℓ modes stronger than even-ℓ;
  ~3σ.

Most are likely statistical or foreground residuals; none
survives rigorous scrutiny as evidence for new physics
(label: CONTESTED).

### A8. Cosmological parameter constraints

Planck 2018 + BAO + SNe best-fit parameters:

- Ω_b h² = 0.0224 ± 0.0001 (baryon density)
- Ω_c h² = 0.120 ± 0.001 (cold dark matter)
- Ω_Λ = 0.685 ± 0.007
- H₀ = 67.4 ± 0.5 km/s/Mpc
- n_s = 0.965 ± 0.004 (scalar spectral index)
- τ = 0.054 ± 0.007 (reionization optical depth)
- σ₈ = 0.811 ± 0.006 (matter fluctuation amplitude)
- Σm_ν < 0.12 eV (95% CL, with BAO)

These are the most precise cosmological parameters ever measured,
constraining physics from BBN to dark energy.

### A9. CMB and inflation

The near-scale-invariant spectrum (n_s ≈ 0.965 ≠ 1) and Gaussianity
are predictions of inflation. Constraints on inflationary models:

- **r < 0.036** (BICEP/Keck + Planck): rules out large-field
  models V ∝ φ² (predict r ~ 0.15) and V ∝ φ⁴ (r ~ 0.2).
- **n_s ≈ 0.965**: consistent with Starobinsky R² (n_s ~ 0.96,
  r ~ 0.004) and Higgs inflation (n_s ~ 0.96, r ~ 0.003).
- **Non-Gaussianity**: f_NL = −0.9 ± 5.1 (local), consistent with
  single-field slow-roll (f_NL ~ 0); constrains multi-field and
  non-standard inflation.
- **Running**: dn_s/dlnk = −0.0045 ± 0.0067, consistent with 0.

### A10. Future CMB experiments

- **Simons Observatory** (2025–): 6 telescopes, polarization-
  focused; will measure lensing B-modes and improve τ.
- **CMB-S4** (2030s): 500k detectors, cosmic-variance-limited to
  ℓ ~ 3000; will detect inflationary B-modes if r > 10⁻³.
- **PIXIE/PRISM**: spectral distortions, μK precision; probes
  energy injection at z > 5×10⁴.
- **LiteBIRD** (2030s): JAXA satellite, polarization, r ~ 10⁻³.
- **PICO** (proposed): CMB polarization satellite.

### A11. CMB as cosmological probe — synthesis

The CMB is simultaneously:

- A **standard ruler**: θ_* = r_s/D_* measures distance to
  recombination.
- A **standard clock**: acoustic peak spacing measures expansion
  rate at z ~ 1100.
- A **laboratory**: spectral distortions probe physics at
  z ~ 10⁵–10⁶.
- A **lens**: CMB lensing maps matter distribution to z ~ 5.
- A **polarimeter**: E/B modes probe inflation and reionization.
- A **thermometer**: T = 2.725 K sets the thermal history.

No other observable provides such comprehensive coverage of
cosmic history from inflation to today.

### A12. The physics of acoustic oscillations

Before recombination, photons and baryons form a coupled fluid.
Gravity pulls matter into potential wells; photon pressure
resists compression. The result is acoustic oscillations:

- **Photon-baryon fluid**: sound speed c_s = c/√3 (radiation-
  dominated) decreasing to c_s ≈ c/√(3(1+R)) with
  R = 3ρ_b/4ρ_γ ≈ 0.6 at recombination.
- **Oscillation equation**: δ̈ + (c_s²k²/a² + ...)δ = source;
  solutions are standing waves with frequency ω = c_s k.
- **Sound horizon**: r_s = ∫ c_s dt/a ≈ 147 Mpc — the distance
  sound waves travel before decoupling. This sets the BAO
  scale and CMB peak spacing.
- **Peak pattern**: odd peaks (compression) vs. even peaks
  (rarefaction) alternate; baryon loading enhances compression
  peaks (odd) relative to rarefaction (even) — the peak height
  ratio measures Ω_b.

The oscillations freeze at recombination, imprinting their
pattern on the CMB temperature field. The angular scale of the
first peak θ_* = r_s/D_* ≈ 1.04° encodes both early-universe
physics (r_s) and late-time geometry (D_*).

### A13. Initial conditions and inflation

The CMB anisotropies originate from quantum fluctuations during
inflation:

- **Scalar perturbations**: curvature fluctuations ζ(k) with
  power spectrum P_ζ(k) = A_s (k/k_*)^{n_s−1}; A_s ≈ 2.1×10⁻⁹,
  n_s ≈ 0.965.
- **Tensor perturbations**: gravitational waves with tensor-to-
  scalar ratio r = P_t/P_s < 0.036.
- **Gaussianity**: single-field slow-roll predicts nearly
  Gaussian fluctuations; f_NL consistent with 0.
- **Scale dependence**: n_s ≠ 1 (slightly red spectrum) rules
  out exact scale invariance; consistent with inflationary
  potentials V ∝ φ², Starobinsky R², Higgs inflation.

The fluctuations are adiabatic (all components fluctuate
together) — isocurvature modes constrained to < few %.

### A14. CMB lensing in detail

CMB photons are deflected by intervening matter:

- **Deflection angle**: α = ∇ψ where ψ is the lensing potential;
  typical deflection ~2–3 arcmin RMS.
- **Effect on TT**: smooths acoustic peaks slightly; shifts
  power from large to small scales.
- **Effect on polarization**: converts E-modes to B-modes;
  lensing B-mode power peaks at ℓ ~ 1000 with amplitude
  ~0.01 μK² — detected by SPT/ACT/Planck at high significance.
- **Reconstruction**: lensing potential reconstructed from
  4-point functions (trispectrum) or cross-correlation with
  galaxy surveys; maps matter distribution to z ~ 2–5.
- **Cosmological constraints**: lensing amplitude A_L ≈ 1.0–1.2
  consistent with ΛCDM; constrains Σm_ν < 0.12 eV, σ₈,
  Ω_m independently of primary CMB.

### A15. CMB and neutrinos

CMB anisotropies constrain neutrino properties:

- **Effective number N_eff**: 3.044 ± 0.018 (Planck+BAO);
  consistent with 3 Standard Model neutrinos; extra species
  constrained.
- **Neutrino mass Σm_ν**: < 0.12 eV (95% CL with BAO); massive
  neutrinos suppress small-scale power and shift peaks.
- **Neutrino free-streaming**: affects perturbation growth and
  CMB lensing; signature in phase shift of acoustic peaks.
- **Sterile neutrinos**: extra relativistic species constrained
  by N_eff; a 1 eV sterile neutrino would raise N_eff to ~4 —
  ruled out at high significance by CMB+BBN.

### A16. CMB and dark matter

CMB constrains dark matter through:

- **Ω_c h² = 0.120**: cold dark matter density; affects
  expansion rate and perturbation growth.
- **Warm dark matter**: lighter particles (m ~ keV) free-stream
  and suppress small-scale power; CMB+Lyman-α constrain
  m_WDM ≳ 3–5 keV.
- **Self-interacting DM**: affects halo structure but not CMB
  directly (unless strong enough to affect recombination).
- **Decaying DM**: energy injection during recombination
  would broaden visibility function and create spectral
  distortions — constrained.
- **Annihilating DM**: similar constraints via energy injection.

### A17. CMB spectral distortions — future probe

Beyond anisotropies, the CMB spectrum itself can reveal physics:

- **μ-distortion** (chemical potential): energy injection at
  z ~ 5×10⁴–2×10⁶; PIXIE/PRISM target sensitivity ~10⁻⁸.
- **y-distortion** (Compton y): energy injection at z < 5×10⁴;
  current limit |y| < 1.5×10⁻⁶.
- **r-distortion** (recombination): spectral features from
  recombination lines; predicted ~nK level.
- **B-mode spectral distortions**: polarization spectral
  features from recombination.

These probe physics inaccessible to anisotropy measurements —
the "cosmic calorimeter" for energy injection.

### A18. CMB and the distance ladder

The CMB provides the absolute calibration for cosmological
distances:

- θ_* = r_s/D_* gives D_* ≈ 14 Gpc (distance to last scattering).
- r_s ≈ 147 Mpc (sound horizon) calibrated by CMB physics.
- BAO uses same r_d ≈ 147 Mpc at lower z.
- The CMB-calibrated distance scale is what the Hubble tension
  challenges: local measurements give ~5% smaller distances
  (higher H₀) than CMB predicts.

### A19. Summary of CMB science

The CMB is the most information-dense observable in cosmology:

- 2.725 K blackbody spectrum (FIRAS precision ~50 ppm).
- Anisotropies δT/T ~ 10⁻⁵ with acoustic peak structure.
- Polarization E/B modes probing inflation and reionization.
- Lensing, SZ, ISW secondary effects mapping structure.
- Spectral distortions probing energy injection.
- Parameter constraints at ~1% level for 6+ parameters.

It is simultaneously a probe of inflation (initial conditions),
recombination (atomic physics), structure formation (perturbation
growth), dark energy (expansion history), and fundamental
physics (neutrinos, dark matter, constants).

### A20. Evidence labels

- DIRECTLY OBSERVED: blackbody spectrum, anisotropies,
  polarization, lensing, SZ clusters.
- MULTI-OBSERVATION SUPPORTED: ΛCDM parameters, acoustic
  oscillation interpretation, inflationary initial conditions.
- THEORETICALLY DERIVED: acoustic oscillation equations,
  polarization generation, spectral distortion predictions.
- PRELIMINARY: B-mode inflation detection claims, spectral
  distortion detections.
- CONTESTED: large-scale anomalies, Hubble tension implications.
- SPECULATIVE: non-standard recombination, exotic dark matter.

### A21. Detailed CMB power spectrum features

The temperature power spectrum ℓ(ℓ+1)C_ℓ/2π in μK²:

- **Sachs–Wolfe plateau** (ℓ < 30): ~1000 μK²; caused by
  gravitational redshift of photons climbing out of potential
  wells at last scattering; amplitude ∝ A_s.
- **First peak** (ℓ ≈ 220, amplitude ~5700 μK²): maximum
  compression of photon-baryon fluid; position fixes θ_*.
- **Second peak** (ℓ ≈ 540, ~2300 μK²): rarefaction phase;
  suppressed by baryon loading — ratio to first peak gives
  Ω_b h² ≈ 0.022.
- **Third peak** (ℓ ≈ 800, ~2000 μK²): compression; height
  relative to second gives Ω_m h² ≈ 0.14.
- **Higher peaks** (ℓ > 1000): progressively damped by Silk
  diffusion and finite shell thickness.
- **Damping tail** (ℓ > 1500): exponential cutoff, scale
  ~10 Mpc comoving.

Polarization spectra:
- **EE**: peaks at ℓ ~ 400 (first), ~800, ~1200; amplitude
  ~5–10% of TT.
- **BB**: lensing peak ℓ ~ 1000, ~0.01 μK²; inflationary
  signal would peak ℓ ~ 80–100.
- **TE**: cross-correlation, ~90° phase shift from TT.

### A22. Reionization signature

Reionization at z ~ 6–10 scatters CMB photons again, generating:

- **Large-scale E-mode polarization** (ℓ < 20): "reionization
  bump"; amplitude ∝ τ²; Planck measures τ = 0.054 ± 0.007.
- **Suppression of small-scale power**: e^{−2τ} factor reduces
  TT/EE/TE amplitudes at high ℓ by ~10%.
- **Patchy reionization**: spatial fluctuations in τ create
  additional anisotropies at ℓ ~ 3000–10000 (kSZ-like).

The reionization bump is the only direct CMB probe of the
epoch when the first stars ionized the IGM.

### A23. CMB and the distance ladder tension

The Hubble tension manifests in CMB as:

- CMB measures θ_* = r_s/D_* precisely.
- r_s depends on pre-recombination physics (Ω_b, Ω_m, N_eff,
  recombination).
- D_* depends on post-recombination expansion (Ω_m, Ω_Λ, H₀).
- Local distance ladder measures H₀ directly via SNe Ia +
  Cepheids.
- The ~5% discrepancy means either r_s is ~5% larger than
  ΛCDM predicts (early dark energy, extra relativistic
  species) or D_* is ~5% smaller (modified late expansion).

CMB alone cannot resolve this — it measures the ratio. Breaking
the degeneracy requires independent H(z) or r_s measurements.

### A24. CMB foreground separation techniques

Modern CMB analysis uses multi-frequency data to separate
components:

- **Internal Linear Combination (ILC)**: combine frequency maps
  with weights minimizing foreground variance while preserving
  CMB spectrum.
- **Commander**: Bayesian parametric fitting of sky components
  (CMB + dust + synchrotron + free-free + AME + point sources).
- **NILC**: needlet-based ILC for localized foreground removal.
- **SEVEM**: template fitting using difference maps.
- **Cross-spectral methods**: use cross-correlations between
  frequencies to avoid noise bias and reduce foreground
  contamination.

Residual foregrounds are the dominant systematic for
polarization measurements, especially B-modes.

### A25. CMB and fundamental physics tests

The CMB tests physics beyond cosmology:

- **Lorentz invariance**: birefringence (rotation of polarization
  plane) would indicate CPT violation; Planck constrains
  Δα < 0.3°.
- **Photon mass**: dispersion of CMB photons would distort
  spectrum; m_γ < 10⁻¹⁸ eV.
- **Varying constants**: α, m_e variations shift recombination;
  constrained to ~10⁻⁵ at z ~ 1000.
- **Parity violation**: TB/EB cross-correlations consistent
  with 0; constrains Chern-Simons coupling.
- **Axion-photon mixing**: would distort spectrum and
  anisotropies; constrained by spectral distortions.
- **Primordial black holes**: evaporation would inject energy;
  constrained by spectral distortions and anisotropies.

### A26. CMB education summary

Key concepts for students:

- CMB = relic radiation from recombination (z ~ 1100).
- Blackbody spectrum T = 2.725 K, perfect to 50 ppm.
- Anisotropies δT/T ~ 10⁻⁵ encode acoustic oscillations.
- Peaks at ℓ ~ 220, 550, 800 encode Ω_b, Ω_m, geometry.
- Polarization E/B modes probe inflation and reionization.
- Secondary effects (lensing, SZ, ISW) map structure.
- Foregrounds (dust, synchrotron, free-free) must be removed.
- CMB is simultaneously ruler, clock, laboratory, lens,
  polarimeter, and thermometer.

The CMB remains the most precise probe of the early universe and
the standard cosmological model. Its combination of perfect
blackbody spectrum, rich anisotropy structure, polarization
information, and secondary effects makes it indispensable for
testing inflation, dark energy, neutrino physics, and possible
extensions to the standard model.

### A27. Addendum note

This addendum expanded the CMB treatise with detailed discovery
history and mission timeline (A1), blackbody spectrum precision
(A2), anisotropy structure and power spectrum (A3), polarization
physics (A4), secondary anisotropies (A5), foregrounds (A6),
anomalies (A7), parameter constraints (A8), inflation connection
(A9), future experiments (A10), synthesis (A11), acoustic
oscillation physics (A12), initial conditions (A13), CMB lensing
(A14), neutrino constraints (A15), dark matter probes (A16),
spectral distortions (A17), distance ladder role (A18), science
summary (A19), evidence labels (A20), detailed power spectrum
features (A21), reionization signature (A22), Hubble tension
implications (A23), foreground separation (A24), fundamental
physics tests (A25), and educational summary (A26–A27).

The cosmic microwave background stands as the most precisely
measured relic of the early universe, encoding the physics of
recombination, the geometry of spacetime, the spectrum of
primordial fluctuations, and the composition of the cosmos in a
single all-sky signal that continues to yield new discoveries.

Every major cosmological parameter — from the baryon density to
the dark energy equation of state — is calibrated against this
remarkable signal.

CMB science remains at the frontier of observational cosmology.

The cosmic microwave background is the single most important
observable in cosmology: a near-perfect blackbody at 2.725 K
whose tiny anisotropies encode the acoustic oscillations of the
primordial plasma, the polarization patterns reveal the quantum
fluctuations of inflation, and the secondary effects map the
large-scale structure of the universe across cosmic time.

It remains the benchmark against which all cosmological models
are tested.

Precision cosmology is built upon this foundation.

Future missions will push sensitivity to cosmic-variance limits and
potentially detect primordial B-mode polarization — the smoking gun
of inflationary gravitational waves.
 Until then, the CMB continues to constrain physics from the Planck scale to the present day with unmatched precision.
 Done.
 Finished.
## 12. Bibliography

**Books**
- Dodelson & Schmidt, *Modern Cosmology*, 2016.
- Ryden, *Introduction to Cosmology*, 2017.
- Hu & Dodelson (2002), "Cosmic microwave background anisotropies,"
  *ARA&A* 40, 171.

**Original papers**
- Penzias & Wilson (1965), *ApJ* 142, 419.
- Mather et al. (1994), *ApJ* 420, 439 (FIRAS).
- Smoot et al. (1992), *ApJ* 396, L1 (DMR).
- Planck Collaboration (2020), *A&A* 641, A1–A8.

**Mission documents**
- Planck Legacy Archive, ESA (2020).
- WMAP 9-year results, NASA/WMAP (2013).

## 13. Glossary

- **CMB**: cosmic microwave background.
- **Blackbody**: Planck spectrum.
- **Recombination**: z ≈ 1100, T ≈ 3000 K.
- **Acoustic peaks**: C_ℓ oscillation features.
- **E-mode/B-mode**: polarization types.
- **Sachs–Wolfe**: large-scale anisotropy mechanism.
- **Silk damping**: small-scale photon diffusion.

## 14. Equation Index

| Equation | Content |
|---|---|
| I_ν = (2hν³/c²)/(e^{hν/kT}−1) | Planck spectrum |
| T(z) = T₀(1+z) | Temperature evolution |
| ΔT/T = Σa_{ℓm}Y_{ℓm} | Spherical harmonic expansion |
| θ_* = r_s/D_A | Acoustic scale |
| C_ℓ = ⟨|a_{ℓm}|²⟩ | Power spectrum |

## 15. Suggested Further Study

Domains 348 (BBN), 349 (recombination), 350 (dark matter), 352
(inflation), 354 (ΛCDM), 356 (parameter estimation).


## Extended Application — CMB Anisotropies and Cosmological Parameters

The cosmic microwave background (CMB) is the oldest light in
the universe, emitted ~380,000 years after the Big Bang when
the universe cooled enough for atoms to form and photons to
decouple. Its anisotropies — temperature fluctuations of
~1 part in 100,000 — encode the cosmological parameters.

**The angular power spectrum** C_ℓ measures the variance of
temperature fluctuations at angular scale ℓ. The first peak
(at ℓ ~ 220) corresponds to the sound horizon at recombination
and determines the geometry of the universe (flat, Ω_k ≈ 0).
The second and third peaks constrain the baryon density and
the matter density.

**Polarization** of the CMB provides additional information:
E-modes (gradient) are generated by scalar perturbations;
B-modes (curl) would indicate primordial gravitational waves
from inflation. Current limits on B-modes are consistent
with inflationary predictions but do not yet detect the
signal.

**The CMB temperature** is 2.7255 ± 0.0006 K (Fixsen 2009),
the most precisely measured blackbody spectrum in nature.
Its spectrum is a perfect blackbody to ~50 parts per million,
confirming the thermal origin of the CMB.

**Secondary anisotropies** (Sunyaev–Zel'dovich effect, lensing,
reionization) provide additional constraints on structure
formation and the reionization history. The CMB thus serves
as the premier cosmological probe, constraining the standard
model to ~1% precision.

## Synthesis — Cosmology as an Integrated Science

These topics — alternative models, cosmic age, inflation, the
CMB, dark energy, dark matter, expansion, foundations,
homogeneity, the Hubble–Lemaître law, nucleosynthesis,
recombination, the cosmological principle, and the Hubble
tension — are not isolated subjects but components of a
unified cosmological framework. The standard model (ΛCDM)
connects the early universe (inflation, nucleosynthesis,
recombination) to the present day (expansion, structure
formation, dark energy) through a web of observational
constraints. Its successes are remarkable, but its tensions
— the Hubble tension, the σ_8 tension, the small-scale
problems — suggest that the model may be incomplete. The
future of cosmology lies in resolving these tensions through
improved observations and theoretical innovation.
