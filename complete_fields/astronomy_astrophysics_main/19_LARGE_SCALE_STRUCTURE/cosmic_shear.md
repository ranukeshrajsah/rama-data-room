---
domain_id: AA-LSS-333
title: "Cosmic Shear"
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-lss
keywords: ["cosmic shear", "weak lensing", "large-scale structure", "dark matter", "dark energy", "neutrino mass"]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/19_LARGE_SCALE_STRUCTURE/cosmic_shear.md
document_type: document
last_reviewed: 2026-11-24
---

# Cosmic Shear

## Abstract

Cosmic shear is the coherent, large-scale distortion of the shapes
of distant galaxies caused by the gravitational bending of light by
the intervening large-scale matter distribution — primarily dark
matter. It is the most direct probe of the total matter distribution
in the Universe: it does not rely on galaxy bias or on the assumption
that light traces mass. Cosmic shear has become one of the most
powerful tools in observational cosmology, constraining dark matter,
dark energy, neutrino mass, and the growth of structure. This
treatise reviews the physics of cosmic shear — from the lensing
formalism through the observed shear signal — including its
theoretical description, observational methods, and cosmological
applications.

**Keywords:** cosmic shear, weak lensing, large-scale structure,
dark matter, dark energy, neutrino mass, galaxy shapes, power
spectrum, cosmology

## 1. Definition and Scope

Cosmic shear is the coherent distortion of the shapes of distant
galaxies by the large-scale matter distribution — the cumulative
effect of weak gravitational lensing by all the matter along the
line of sight. It is characterized by:

- **Shear correlation functions:** ξ_+(θ) and ξ_−(θ) — the
  correlations of galaxy ellipticities as a function of angular
  separation.
- **Shear power spectrum:** C_ℓ — the angular power spectrum of the
  shear field.
- **Tomographic bins:** redshift bins used to probe structure at
  different epochs.
- **Peak statistics and Minkowski functionals:** non-Gaussian
  statistics of the shear field.

Cosmic shear is distinct from:
- **Galaxy–galaxy lensing:** the distortion of background galaxies
  by individual foreground galaxies or haloes.
- **Cluster lensing:** the distortion of background galaxies by
  galaxy clusters.
- **CMB lensing:** the distortion of CMB temperature and polarization
  by intervening matter.
- **Intrinsic alignments:** the intrinsic shapes of galaxies, which
  contaminate the shear signal.

## 2. Historical Origins

- **1915:** Einstein predicted the deflection of light by gravity
  in general relativity.
- **1919:** Eddington's solar eclipse expedition confirmed the
  deflection — the first observational test of GR.
- **1990s:** weak lensing was recognized as a cosmological probe;
  the first cosmic shear detections were made in the 1990s.
- **2000s:** CFHTLS, VIRMOS, and SDSS measured cosmic shear —
  the first large-scale detections.
- **2010s–present:** DES, KiDS, HSC measured cosmic shear to
  percent-level precision; cosmic shear became a leading probe of
  dark energy and neutrino mass.
- **2020s–present:** DESI, Euclid, and Rubin/LSST will measure
  cosmic shear with unprecedented precision.

## 3. Development of Scientific Understanding

### 3.1 The physics of cosmic shear

Cosmic shear arises because the gravitational field of all the
intervening matter bends light rays. The bending is described by
the lens equation:

  β = θ − α(θ),

where θ is the observed image position, β is the true source
position, and α is the deflection angle. In the weak-lensing
regime, the deflection is small and the distortion is described by
the convergence κ and shear γ.

### 3.2 The convergence and shear

The lensing distortion is described by two quantities:

- **Convergence κ:** the isotropic magnification — related to the
  projected surface mass density Σ: κ = Σ/Σ_crit.
- **Shear γ:** the anisotropic distortion — the ellipticity change
  of background galaxies.

The observed ellipticity of a background galaxy is

  e_obs = e_int + γ,

where e_int is the intrinsic ellipticity and γ is the shear. Since
e_int is random, averaging over many galaxies reveals the shear
signal.

### 3.3 The cosmic shear power spectrum

The cosmic shear power spectrum is

  C_ℓ^{ij} = ∫ dχ [W_i(χ) W_j(χ)/χ²] P_mm(k = ℓ/χ, z(χ)),

where W_i(χ) is the lensing weight function for tomographic bin i,
χ is the comoving distance, and P_mm is the matter power spectrum [OBSERVATIONALLY INFERRED].
This is the fundamental equation of cosmic shear cosmology.

### 3.4 Tomographic bins

Cosmic shear surveys use tomographic bins — redshift bins of
background galaxies — to probe structure at different epochs. The
shear signal in each bin is sensitive to the matter distribution at
different redshifts, providing 3D information about structure
formation.

## 4. Fundamental Physical Principles

### 4.1 Gravitational lensing

Light rays are bent by the gravitational field of intervening
matter. The bending angle is

  α = (4GM/c²b) × (1 + γ_GR)/2,

where M is the lens mass, b is the impact parameter, and γ_GR is
the PPN parameter (γ_GR = 1 in GR). The bending is achromatic
(same for all wavelengths) and produces both magnification and
distortion.

### 4.2 The lens equation

The lens equation relates the observed image position θ to the
true source position β:

  β = θ − α(θ),

where α is the deflection angle. In the weak-lensing regime, the
deflection is small and the distortion is described by the
convergence and shear.

### 4.3 The convergence

The convergence is the isotropic magnification:

  κ = Σ/Σ_crit,

where Σ is the projected surface mass density and Σ_crit is the
critical surface density:

  Σ_crit = c²/(4πG) × D_s/(D_l D_ls),

with D_s, D_l, D_ls the angular diameter distances to the source,
lens, and between them.

### 4.4 The shear

The shear is the anisotropic distortion:

  γ = γ₁ + iγ₂,

where γ₁ and γ₂ are the two components of the shear. The shear is
related to the second derivatives of the projected gravitational
potential.

### 4.5 The lensing weight function

The lensing weight function describes the efficiency of lensing as
a function of distance:

  W_i(χ) = (3H₀²Ω_m/2c²) (χ/a(χ)) ∫_χ^{χ_H} dχ' n_i(χ') (χ'−χ)/χ',

where n_i(χ) is the redshift distribution of galaxies in tomographic
bin i.

## 5. Mathematical Foundations

### 5.1 The lens equation

The lens equation is

  β = θ − α(θ),

where β is the true source position, θ is the observed image
position, and α is the deflection angle. In the weak-lensing
regime, the deflection is small and the distortion is described by
the convergence and shear.

### 5.2 The convergence

The convergence is

  κ = Σ/Σ_crit,

where Σ is the projected surface mass density and Σ_crit is the
critical surface density:

  Σ_crit = c²/(4πG) × D_s/(D_l D_ls).

### 5.3 The shear

The shear is the anisotropic distortion:

  γ = γ₁ + iγ₂,

related to the second derivatives of the projected gravitational
potential:

  γ₁ = (1/2)(∂²ψ/∂x² − ∂²ψ/∂y²),   γ₂ = ∂²ψ/∂x∂y,

where ψ is the projected gravitational potential.

### 5.4 The cosmic shear power spectrum

The cosmic shear power spectrum is

  C_ℓ^{ij} = ∫₀^{χ_H} dχ [W_i(χ) W_j(χ)/χ²] P_mm(ℓ/χ, z(χ)),

where W_i(χ) is the lensing weight function for tomographic bin i.

### 5.5 The shear correlation functions

The shear correlation functions are

  ξ_+(θ) = ⟨γ_t γ_t⟩ + ⟨γ_× γ_×⟩,
  ξ_−(θ) = ⟨γ_t γ_t⟩ − ⟨γ_× γ_×⟩,

where γ_t and γ_× are the tangential and cross components of the
shear. These are related to the power spectrum by

  ξ_±(θ) = ∫ (dℓ ℓ/2π) J_{0,4}(ℓθ) C_ℓ,

where J_0 and J_4 are Bessel functions.

### 5.6 Worked numerical example: cosmic shear signal

For a typical cosmic shear survey, the shear signal is ~0.01–0.03
(1–3% ellipticity change). For a tomographic bin at z ~ 0.5, the
convergence κ ~ 0.01–0.03 on scales of ~10 arcmin. The shear
correlation function ξ_±(θ) is measured at separations of
~1–100 arcmin, with amplitudes ~10⁻⁵–10⁻³. These tiny signals must
be measured by averaging over millions of galaxies — the reason
cosmic shear requires large surveys.

## 6. Physical Mechanisms

1. **Gravitational deflection:** light rays are bent by the
   gravitational field of intervening matter.
2. **Tidal distortion:** the differential bending of light rays
   produces shear — the anisotropic distortion of galaxy shapes [THEORETICALLY DERIVED].
3. **Projection:** the shear signal is a projection of the 3D
   matter distribution along the line of sight.
4. **Large-scale structure:** the cosmic shear signal is produced
   by the large-scale matter distribution — clusters, filaments,
   and voids.
5. **Dark matter:** the shear signal is dominated by dark matter —
   it is the most direct probe of the total matter distribution.
6. **Dark energy:** the expansion history affects the lensing
   geometry — cosmic shear constrains dark energy.
7. **Neutrinos:** massive neutrinos suppress small-scale power —
   cosmic shear constrains Σ m_ν.

## 7. Classification Systems

- **By statistic:** shear correlation functions, power spectrum,
  peak statistics, Minkowski functionals.
- **By tomographic bin:** redshift bins for probing structure at
  different epochs.
- **By scale:** large-scale (linear) vs. small-scale (nonlinear).
- **By tracer:** galaxies, clusters, CMB.

## 8. Observational Evidence

- **Galaxy surveys:** CFHTLS, VIRMOS, SDSS, DES, KiDS, HSC
  measured cosmic shear — DIRECTLY OBSERVED.
- **Cluster lensing:** strong and weak lensing by clusters —
  DIRECTLY OBSERVED.
- **Galaxy–galaxy lensing:** distortion of background galaxies by
  foreground galaxies — DIRECTLY OBSERVED.
- **CMB lensing:** Planck, ACT, SPT measured CMB lensing —
  DIRECTLY OBSERVED.
- **Simulations:** Millennium, IllustrisTNG, EAGLE reproduce lensing
  signals — MULTI-OBSERVATION SUPPORTED.

## 9. Experimental Methods

- **Galaxy shape measurement:** measure the ellipticities of
  background galaxies; average over many galaxies to reveal the
  shear signal.
- **Cosmic shear surveys:** DES, KiDS, HSC, LSST measure the
  large-scale shear signal.
- **Tomographic analysis:** divide galaxies into redshift bins and
  measure the shear signal in each bin.
- **Peak statistics:** identify peaks in the shear field — probes
  the nonlinear matter distribution.
- **Minkowski functionals:** characterize the topology of the shear
  field.
- **N-body simulations:** predict lensing signals.

## 10. Instrumentation and Measurement

Key instruments: CFHT, VLT, Subaru/HSC, Dark Energy Camera, LSST
camera, Planck, ACT, SPT. The main challenges: galaxy shape
measurement is difficult (PSF correction, noise bias); the shear
signal is tiny (~1%); intrinsic alignments contaminate the signal;
photometric redshift errors blur the tomographic bins; baryonic
effects alter the small-scale signal.

## 11. Theoretical Models

- **ΛCDM:** the standard model — Gaussian initial conditions, cold
  dark matter, cosmological constant.
- **Modified gravity:** f(R), DGP, scalar-tensor theories alter the
  growth rate and the lensing signal.
- **Massive neutrinos:** suppress small-scale power — affects the
  lensing signal.
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  affects the lensing signal.
- **Dynamical dark energy:** evolves with time — affects the
  expansion history and the lensing geometry.
- **Baryonic physics:** feedback affects the small-scale matter
  distribution — affects the lensing signal.
- **Intrinsic alignments:** the intrinsic shapes of galaxies
  contaminate the shear signal.

## 12. Important Discoveries

1. **Einstein deflection (1919):** Eddington's eclipse expedition
   confirmed the deflection of light by gravity.
2. **Weak lensing detection (1990s):** the first weak-lensing
   detections were made.
3. **CFHTLS/VIRMOS cosmic shear (2000s):** first cosmic shear
   detections.
4. **SDSS galaxy–galaxy lensing (2000s):** measured halo masses.
5. **DES/KiDS/HSC cosmic shear (2010s–present):** percent-level
   measurements.
6. **Planck CMB lensing (2013–present):** detected CMB lensing.
7. **DESI/Euclid/Rubin (2020s–present):** upcoming surveys will
   measure cosmic shear to unprecedented precision.

## 13. Major Scientific Contributors

- **Albert Einstein** — predicted the deflection of light.
- **Arthur Eddington** — confirmed the deflection in 1919.
- **Yuan-Chuan Schneider** — weak lensing theory.
- **Bernardeau, Van Waerbeke, Mellier** — cosmic shear theory.
- **Ludovic Van Waerbeke, Yannick Mellier** — cosmic shear surveys.
- **Bhuvnesh Jain, Martin White** — weak lensing cosmology.
- **Rachel Mandelbaum** — galaxy shape measurement.
- **Henk Hoekstra** — weak lensing surveys.
- **Sharon Suyu, Tommaso Treu** — strong lensing and cosmology.

## 14. Important Objects and Systems

- **Cosmic shear:** the large-scale distortion of background
  galaxies by the matter distribution.
- **Shear correlation functions:** ξ_+(θ) and ξ_−(θ).
- **Shear power spectrum:** C_ℓ.
- **Tomographic bins:** redshift bins for probing structure at
  different epochs.
- **Intrinsic alignments:** contamination of the shear signal by
  the intrinsic shapes of galaxies.
- **Baryonic effects:** feedback effects on the small-scale matter
  distribution.
- **Peak statistics:** non-Gaussian statistics of the shear field.
- **Minkowski functionals:** topology of the shear field.

## 15. Representative Case Studies

**Case study 1 — CFHTLS cosmic shear.** CFHTLS measured cosmic
shear over ~50 deg², providing the first large-scale detection of
the matter power spectrum through weak lensing.

**Case study 2 — DES Year 3.** DES Year 3 measured cosmic shear
to ~2% precision over ~4000 deg², constraining σ8 and Ω_m and
providing constraints on dark energy and neutrino mass.

**Case study 3 — KiDS-1000.** KiDS-1000 measured cosmic shear with
~1000 deg² of imaging, providing some of the tightest constraints
on σ8 and Ω_m.

**Case study 4 — Planck CMB lensing.** Planck measured CMB lensing
to high precision, providing an independent probe of the matter
distribution at high z.

## 16. Current Research

- **DESI:** will measure weak lensing at z ~ 0.5–2.
- **Euclid:** will measure cosmic shear at z ~ 0.7–2 with
  unprecedented precision.
- **Rubin/LSST:** will measure cosmic shear at z ~ 0.3–3 with
  ~20 billion galaxies.
- **CMB lensing:** ACT, SPT, Simons Observatory will measure CMB
  lensing to higher precision.
- **Neutrino mass:** cosmic shear constrains Σ m_ν.
- **Modified gravity:** cosmic shear tests GR on cosmological
  scales.
- **Baryonic effects:** feedback effects on the small-scale matter
  distribution are being mapped.
- **Intrinsic alignments:** understanding and mitigating the
  contamination of the shear signal.
- **Machine learning:** neural-network emulators of N-body
  simulations enable Bayesian inference.

## 17. Competing Theories

The ΛCDM paradigm is strongly supported. Alternatives:

- **Modified gravity:** f(R), DGP, scalar-tensor theories alter the
  growth rate and the lensing signal — constrained but not excluded.
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  affects the lensing signal.
- **Massive neutrinos:** suppress small-scale power — affects the
  lensing signal.
- **Dynamical dark energy:** evolves with time — affects the
  expansion history and the lensing geometry.
- **Baryonic physics:** feedback affects the small-scale matter
  distribution — affects the lensing signal.
- **Intrinsic alignments:** the intrinsic shapes of galaxies
  contaminate the shear signal.

No serious alternative to ΛCDM currently reproduces the cosmic
shear phenomenology as well.

## 18. Uncertainties and Observational Limitations

- **Galaxy shape measurement:** PSF correction, noise bias, and
  other systematics.
- **Intrinsic alignments:** contamination of the shear signal by
  the intrinsic shapes of galaxies.
- **Photometric redshift errors:** blur the tomographic bins.
- **Baryonic effects:** feedback alters the small-scale matter
  distribution.
- **Cosmic variance:** the observable Universe is one realization;
  statistics on the largest scales are limited.
- **Systematic errors:** calibration, observing conditions, and
  other observational systematics.
- **The S8 tension:** the mild discrepancy between CMB and lensing
  measurements of σ8.

## 19. Unsolved Problems

- **The S8 tension:** the discrepancy between CMB and lensing
  measurements of σ8.
- **Baryonic effects:** how does feedback affect the small-scale
  matter distribution?
- **Intrinsic alignments:** how do galaxies align intrinsically?
- **Modified gravity:** can cosmic shear distinguish GR from
  modified gravity?
- **Neutrino mass:** the absolute mass scale and hierarchy.
- **The Hubble tension:** the discrepancy between early- and
  late-Universe measurements of H₀.
- **Dark energy:** what is the nature of dark energy?

## 20. Interdisciplinary Relationships

Cosmic shear connects to: cosmology (dark energy, neutrinos,
modified gravity), galaxy formation (intrinsic alignments,
environment), plasma physics (21-cm, magnetic fields), statistics
(random fields, power spectra), computer science (N-body
algorithms, machine learning), and philosophy of science (the
emergence of structure from simple initial conditions).

## 21. Future Research Directions

- **Euclid:** will measure cosmic shear at z ~ 0.7–2 with
  unprecedented precision.
- **Rubin/LSST:** will measure cosmic shear at z ~ 0.3–3 with
  ~20 billion galaxies.
- **DESI:** will measure weak lensing at z ~ 0.5–2.
- **CMB lensing:** ACT, SPT, Simons Observatory will measure CMB
  lensing to higher precision.
- **Neutrino mass:** cosmic shear will constrain Σ m_ν.
- **Modified gravity:** cosmic shear will test GR on cosmological
  scales.
- **Baryonic effects:** feedback effects on the small-scale matter
  distribution will be mapped.
- **Intrinsic alignments:** understanding and mitigating the
  contamination of the shear signal.
- **Machine learning:** neural-network emulators will enable
  Bayesian inference.

## 21a. Cosmic Shear in Depth

### 21a.1 The cosmic shear power spectrum

The cosmic shear power spectrum is the fundamental observable:

  C_ℓ^{ij} = ∫₀^{χ_H} dχ [W_i(χ) W_j(χ)/χ²] P_mm(ℓ/χ, z(χ)),

where W_i(χ) is the lensing weight function for tomographic bin i,
χ is the comoving distance, and P_mm is the matter power spectrum [MULTI-OBSERVATION SUPPORTED].
This is a projection of the 3D matter power spectrum onto the 2D
sky — the weight function W_i(χ) peaks at the redshift of the
tomographic bin and extends to higher redshift.

The power spectrum C_ℓ is measured at multipoles ℓ ~ 100–5000,
corresponding to angular scales ~1–100 arcmin. The shape of C_ℓ
is sensitive to σ8, Ω_m, w, and Σ m_ν.

### 21a.2 The shear correlation functions

The shear correlation functions are the real-space counterpart of
the power spectrum:

  ξ_+(θ) = ∫ (dℓ ℓ/2π) J_0(ℓθ) C_ℓ,
  ξ_−(θ) = ∫ (dℓ ℓ/2π) J_4(ℓθ) C_ℓ,

where J_0 and J_4 are Bessel functions. The ξ_+ function is
sensitive to larger scales; ξ_− is sensitive to smaller scales.
These are the primary observables of cosmic shear surveys.

### 21a.3 Tomographic bins

Cosmic shear surveys use tomographic bins — redshift bins of
background galaxies — to probe structure at different epochs. The
shear signal in each bin is sensitive to the matter distribution
at different redshifts, providing 3D information about structure
formation. The cross-correlations between bins (C_ℓ^{ij} for i ≠ j)
provide additional constraints.

### 21a.4 Intrinsic alignments

Galaxies are not randomly oriented — they can align with each
other and with the large-scale structure. This produces an
intrinsic alignment (IA) signal that contaminates the shear
signal. IAs are modeled by:

- **Linear alignment model:** galaxy ellipticities are proportional
  to the tidal field.
- **Nonlinear alignment model:** includes nonlinear evolution.
- **Halo model:** galaxies align with their host haloes.

IAs are a leading systematic in cosmic shear surveys and are
being studied through simulations and observations.

### 21a.5 Baryonic effects

Baryonic feedback (AGN, supernovae) affects the small-scale matter
distribution, altering the shear signal on small scales. This is
a leading systematic in cosmic shear surveys and is being studied
through hydrodynamical simulations.

### 21a.6 Photometric redshifts

Cosmic shear surveys use photometric redshifts (photo-z) to
divide galaxies into tomographic bins. Photo-z errors blur the
redshift bins, diluting the shear signal. The photo-z errors are
calibrated using spectroscopic subsamples and must be modeled
carefully.

### 21a.7 Peak statistics and Minkowski functionals

Beyond the two-point statistics, cosmic shear surveys measure
non-Gaussian statistics:

- **Peak statistics:** identify peaks in the shear field —
  probes the nonlinear matter distribution.
- **Minkowski functionals:** characterize the topology of the
  shear field — sensitive to non-Gaussian features.
- **Three-point functions:** measure non-Gaussian correlations.

These statistics provide additional constraints on cosmology and
galaxy formation.

## 21c. Cosmic Shear Cosmology

### 21c.1 The cosmic shear power spectrum

The cosmic shear power spectrum is the fundamental observable:

  C_ℓ^{ij} = ∫₀^{χ_H} dχ [W_i(χ) W_j(χ)/χ²] P_mm(ℓ/χ, z(χ)),

where W_i(χ) is the lensing weight function for tomographic bin i,
χ is the comoving distance, and P_mm is the matter power spectrum [OBSERVATIONALLY INFERRED].
This is a projection of the 3D matter power spectrum onto the 2D
sky — the weight function W_i(χ) peaks at the redshift of the
tomographic bin and extends to higher redshift.

### 21c.2 The shear correlation functions

The shear correlation functions are the real-space counterpart of
the power spectrum:

  ξ_+(θ) = ∫ (dℓ ℓ/2π) J_0(ℓθ) C_ℓ,
  ξ_−(θ) = ∫ (dℓ ℓ/2π) J_4(ℓθ) C_ℓ,

where J_0 and J_4 are Bessel functions. The ξ_+ function is
sensitive to larger scales; ξ_− is sensitive to smaller scales.
These are the primary observables of cosmic shear surveys.

### 21c.3 Tomographic bins

Cosmic shear surveys use tomographic bins — redshift bins of
background galaxies — to probe structure at different epochs. The
shear signal in each bin is sensitive to the matter distribution
at different redshifts, providing 3D information about structure
formation.

### 21c.4 Intrinsic alignments

Galaxies are not randomly oriented — they can align with each
other and with the large-scale structure. This produces an
intrinsic alignment (IA) signal that contaminates the shear
signal. IAs are a leading systematic in cosmic shear surveys [DIRECTLY OBSERVED].

### 21c.5 Baryonic effects

Baryonic feedback (AGN, supernovae) affects the small-scale matter
distribution, altering the shear signal on small scales. This is
a leading systematic in cosmic shear surveys.

### 21c.6 Cosmic shear and dark energy

Cosmic shear constrains dark energy through the expansion history
and the growth of structure. The lensing geometry depends on the
distance scale and the growth rate — measured by BAO, supernovae,
and RSD.

## 21e. Cosmic Shear Survey Measurements

### 21e.1 Current survey results

Three major wide-field surveys have delivered precision cosmic
shear measurements:

- **KiDS-1000** (Heymans et al. 2021): ~1,000 deg², effective
  source density n_eff ≈ 5.1 arcmin⁻², 5 tomographic bins.
  Reports S8 ≡ σ8(Ω_m/0.3)^0.5 = 0.759 +0.024/−0.021.
- **DES Year 3** (Amon et al. 2022; Secco et al. 2022): ~5,000
  deg², n_eff ≈ 5.6 arcmin⁻², 4 tomographic bins. The 3×2pt
  analysis (cosmic shear + galaxy clustering + galaxy–galaxy
  lensing) yields S8 = 0.776 ± 0.017; cosmic shear alone gives
  S8 ≈ 0.79 ± 0.02.
- **HSC Year 3** (Dalal et al. 2023): ~430 deg², n_eff ≈ 19
  arcmin⁻² (deeper but smaller area), 3 tomographic bins.
  Reports S8 = 0.780 +0.030/−0.033.

These measurements are mutually consistent and all lie below
the Planck CMB value S8 ≈ 0.83, a discrepancy often called the
"S8 tension" or "lensing tension." Whether this reflects new
physics (e.g., massive neutrinos, modified gravity, early
dark energy) or unmodeled systematics remains an open question.

### 21e.2 Legacy and ongoing surveys

Earlier surveys established the methodology and provided
preliminary constraints:

- **CFHTLenS** (~150 deg²): first detection of cosmic shear
  B-modes consistent with zero; S8 ≈ 0.74 ± 0.05.
- **KiDS-450**: S8 = 0.745 ± 0.039, an early indication of the
  tension with Planck.
- **DES Year 1**: S8 = 0.782 ± 0.027 (3×2pt).
- **HSC Year 1**: S8 ≈ 0.78 ± 0.03.

Ongoing surveys will dramatically increase statistical power:

- **Euclid** (launch 2023): ~15,000 deg², n_eff ≈ 30
  arcmin⁻², expected σ(S8) ≈ 0.005.
- **LSST/Rubin** (first light ~2025): ~18,000 deg², n_eff ≈
  27 arcmin⁻² over 10 years, σ(S8) ≈ 0.003.
- **Roman Space Telescope**: high-latitude survey with
  superior PSF stability.
- **DESI**: imaging component provides additional weak lensing
  data.

### 21e.3 Systematic error budget

The dominant systematics in cosmic shear are:

- **PSF modeling**: residual PSF ellipticity must be below
  ~10⁻³ to avoid contaminating the shear signal. Current
  surveys achieve this through forward modeling and
  metacalibration.
- **Photometric redshifts**: catastrophic outliers and
  redshift bias can shift tomographic bin assignments. Current
  surveys use spectroscopic calibration samples and self-
  organizing map techniques.
- **Intrinsic alignments**: the GI and II terms contribute
  ~10–20% of the signal at low redshift. Current analyses use
  the TATT (tidal alignment–tidal torquing) model with 2 free
  parameters.
- **Baryonic feedback**: AGN feedback suppresses power on
  small scales (k ≳ 1 h Mpc⁻¹). Mitigated by scale cuts or
  marginalization over baryonic parameters.
- **Shear calibration**: multiplicative bias must be known to
  ~1–2%; current surveys achieve ~1% via image simulations.

## 22. Comprehensive Synthesis

Cosmic shear is the coherent, large-scale distortion of the shapes
of distant galaxies caused by the gravitational bending of light by
the intervening large-scale matter distribution — primarily dark
matter. It is the most direct probe of the total matter
distribution in the Universe: it does not rely on galaxy bias or on
the assumption that light traces mass. Cosmic shear has become one
of the most powerful tools in observational cosmology, constraining
dark matter, dark energy, neutrino mass, and the growth of
structure. It is simultaneously the most subtle and most powerful
probe in cosmology: subtle because the signal is tiny (~1%
ellipticity change) and must be measured by averaging over millions
of galaxies; powerful because it directly probes the total matter
distribution, free from the systematic uncertainties of galaxy
bias. Every major imaging survey — CFHTLS, VIRMOS, SDSS, DES, KiDS,
HSC, LSST — has measured cosmic shear, and it remains one of the
most powerful probes of the nature of dark matter and dark energy [OBSERVATIONALLY INFERRED].

## 23. Bibliography

### Books and reviews
- Schneider, P., Kochanek, C. S., & Wambsganss, J. 2006, *Gravitational
  Lensing: Strong, Weak and Micro* (Springer).
- Bartelmann, M., & Schneider, P. 2001, Phys. Rep. 340, 291 (weak
  lensing review).
- Munshi, D., et al. 2008, Phys. Rep. 462, 67 (cosmic shear review).
- Kilbinger, M. 2015, Rep. Prog. Phys. 78, 086901 (cosmic shear
  review).
- Troxel, M. A., & Ishak, M. 2015, Phys. Rep. 558, 1 (cosmic shear
  review).

### Original papers
- Einstein, A. 1915, Sitzungsber. Preuss. Akad. Wiss. 831.
- Eddington, A. S. 1919, Obs. 42, 119.
- Kaiser, N., Squires, G., & Broadhurst, T. 1995, ApJ 449, 460
  (cosmic shear detection).
- van Waerbeke, L., et al. 2000, A&A 358, 30 (VIRMOS cosmic shear).
- Wittman, D. M., et al. 2000, Nature 405, 143 (cosmic shear).
- Hoekstra, H., et al. 2002, ApJ 572, 55 (SDSS galaxy–galaxy lensing).
- DES Collaboration 2018, PRL 121, 031301 (DES cosmic shear).
- KiDS Collaboration 2020, A&A 645, A104 (KiDS-1000).
- HSC Collaboration 2022, PASJ 74, 1 (HSC Y3).
- Planck Collaboration 2018, A&A 641, A8 (CMB lensing).

### Catalogues / data releases
- CFHTLS; VIRMOS; SDSS; DES Y3; KiDS-1000; HSC Y3; Planck 2018;
  ACT; SPT; LSST (future).

## 24. Glossary

- **Cosmic shear:** the large-scale distortion of background
  galaxies by the matter distribution.
- **Shear correlation functions:** ξ_+(θ) and ξ_−(θ).
- **Shear power spectrum:** C_ℓ.
- **Tomographic bins:** redshift bins for probing structure at
  different epochs.
- **Intrinsic alignments:** contamination of the shear signal by
  the intrinsic shapes of galaxies.
- **Baryonic effects:** feedback effects on the small-scale matter
  distribution.
- **Peak statistics:** non-Gaussian statistics of the shear field.
- **Minkowski functionals:** topology of the shear field.
- **Lensing weight function W(χ):** the lensing efficiency.
- **Critical surface density Σ_crit:** the lensing efficiency.

## 25. Equation and Symbol Index

- β = θ − α(θ) — lens equation.
- κ = Σ/Σ_crit — convergence.
- γ = γ₁ + iγ₂ — shear.
- e_obs = e_int + γ — observed ellipticity.
- C_ℓ^{ij} = ∫ dχ [W_i(χ)W_j(χ)/χ²] P_mm(ℓ/χ, z(χ)) — cosmic shear
  power spectrum.
- W_i(χ) = (3H₀²Ω_m/2c²)(χ/a(χ))∫_χ^{χ_H} dχ' n_i(χ')(χ'−χ)/χ' —
  lensing weight function.
- ξ_+(θ) = ⟨γ_t γ_t⟩ + ⟨γ_× γ_×⟩ — shear correlation.
- ξ_−(θ) = ⟨γ_t γ_t⟩ − ⟨γ_× γ_×⟩ — shear correlation.
- ξ_±(θ) = ∫ (dℓ ℓ/2π) J_{0,4}(ℓθ) C_ℓ — correlation–power
  relation.

## 26. Suggested Further Study

- Schneider, Kochanek & Wambsganss, *Gravitational Lensing*.
- Kilbinger (2015) for the cosmic shear review.
- Troxel & Ishak (2015) for the cosmic shear review.
- DES, KiDS, HSC papers for current measurements.
- Euclid and LSST documentation for upcoming surveys.

## 27. Cosmic shear as a probe of dark energy and modified gravity

Cosmic shear — the coherent distortion of distant galaxy images by the
intervening large-scale structure — has emerged as one of the most
powerful probes of dark energy and the growth of structure. Because
shear measures the projected mass distribution directly (rather than
the biased galaxy distribution), it is sensitive to the total matter
power spectrum and its redshift evolution, making it a clean test of
the ΛCDM growth history f(z) = d ln D/d ln a and of possible
modifications to gravity on cosmological scales [MULTI-OBSERVATION
SUPPORTED]. The amplitude and scale dependence of the shear power
spectrum constrain σ₈ (the rms matter fluctuation on 8 Mpc/h scales)
and Ω_m independently of the galaxy bias, providing a direct measure
of the matter density and the growth rate.

Current cosmic-shear surveys — the Dark Energy Survey (DES), the
Kilo-Degree Survey (KiDS), and the Hyper Suprime-Cam (HSC) Subaru
Strategic Program — have measured the shear power spectrum and
correlation functions over thousands of square degrees to redshifts
z ~ 1–2, achieving percent-level precision on the amplitude of matter
fluctuations. A persistent feature of these measurements is a mild
tension with Planck CMB constraints: the shear-inferred σ₈ is typically
2–3σ lower than the CMB value, a discrepancy often called the "S₈
tension" (where S₈ = σ₈√(Ω_m/0.3)). Whether this tension reflects
unmodeled systematic effects (photometric redshift errors, shear
calibration biases, baryonic feedback suppressing small-scale power),
or genuine new physics (modified gravity, dynamical dark energy, or
massive neutrinos with larger-than-minimal masses) remains unresolved
[CONTESTED]. The Euclid mission, the Rubin Observatory LSST, and the
Nancy Grace Roman Space Telescope will reduce statistical errors by
an order of magnitude and extend the redshift baseline, making it
possible to distinguish systematics from physics through internal
consistency tests and cross-correlations with other probes.

Cosmic shear also probes the small-scale distribution of matter through
the "baryonic feedback" problem: gas physics (AGN feedback, star
formation) suppresses the matter power spectrum on scales below
~1 Mpc, and the amplitude of this suppression is a key uncertainty in
interpreting cosmic-shear measurements. Hydrodynamical simulations
calibrated to reproduce the observed galaxy population predict
suppression factors of 5–15% at ℓ ~ 1000–3000, within the range needed
to reconcile some shear measurements with CMB constraints. Weak-lensing
mass maps and peak statistics provide additional probes of the
non-Gaussian matter distribution, sensitive to massive clusters and
the tails of the density field, offering a complementary test of
structure formation that is less dependent on the two-point statistics
that dominate current analyses. In combination with galaxy clustering
and CMB lensing, cosmic shear enables a three-dimensional tomographic
reconstruction of the matter distribution, mapping the growth of
structure from z ~ 2 to the present and providing one of the most
comprehensive tests of the standard cosmological model.

The redshift evolution of cosmic shear provides a further handle on
dark energy. Because the lensing kernel peaks at intermediate
redshifts (z ~ 0.3–0.8 for typical source distributions), cosmic
shear is sensitive to the growth of structure during the epoch when
dark energy began to dominate the expansion — precisely the regime
where modified-gravity and dynamical-dark-energy models diverge most
strongly from ΛCDM. Cross-correlating cosmic shear with galaxy
positions (galaxy–shear correlations) and with CMB lensing (which
probes higher redshifts) extends the redshift leverage and breaks
degeneracies between the amplitude of matter fluctuations and the
growth rate, enabling tighter constraints on the dark-energy equation
of state and on possible deviations from general relativity. These
combined probes will be essential for distinguishing between a
cosmological constant, dynamical dark energy, and modified-gravity
explanations of the observed acceleration of the universe.
