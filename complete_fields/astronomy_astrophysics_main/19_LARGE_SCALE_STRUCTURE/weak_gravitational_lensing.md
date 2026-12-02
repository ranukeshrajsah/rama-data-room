---
domain_id: AA-LSS-331
title: "Weak Gravitational Lensing"
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-lss
keywords: ["weak gravitational lensing", "cosmic shear", "convergence", "shear", "large-scale structure", "dark matter"]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/19_LARGE_SCALE_STRUCTURE/weak_gravitational_lensing.md
document_type: document
last_reviewed: 2026-11-24
---

# Weak Gravitational Lensing

## Abstract

Weak gravitational lensing is the subtle distortion of the shapes of
distant galaxies caused by the gravitational bending of light by
intervening matter — primarily dark matter. Unlike strong lensing
(which produces arcs and multiple images), weak lensing produces
statistical distortions that must be measured by averaging over many
galaxies. Weak lensing is the most direct probe of the total matter
distribution in the Universe: it does not rely on galaxy bias or on
the assumption that light traces mass. It has become one of the most
powerful tools in observational cosmology, constraining dark matter,
dark energy, neutrino mass, and the growth of structure. This
treatise reviews the physics of weak lensing — from the deflection of
light by gravity through the cosmic shear signal — including its
theoretical description, observational methods, and cosmological
applications.

**Keywords:** weak gravitational lensing, cosmic shear, convergence,
shear, large-scale structure, dark matter, dark energy, galaxy
shapes, cosmology

## 1. Definition and Scope

Weak gravitational lensing is the regime where the gravitational
deflection of light is small and the distortion of galaxy shapes is
subtle — typically ~1% ellipticity changes. It encompasses:

- **Cosmic shear:** the coherent distortion of background galaxy
  shapes by the large-scale matter distribution — the primary
  cosmological probe.
- **Galaxy–galaxy lensing:** the distortion of background galaxies
  by individual foreground galaxies or haloes — probes halo mass [OBSERVATIONALLY INFERRED].
- **Cluster lensing:** the distortion of background galaxies by
  galaxy clusters — probes cluster mass.
- **CMB lensing:** the distortion of CMB temperature and polarization
  by intervening matter — probes structure at high z.

Weak lensing is distinct from strong lensing (which produces arcs
and multiple images) and from microlensing (which produces
brightness variations). It is the most direct probe of the total
matter distribution — it does not rely on galaxy bias or on the
assumption that light traces mass.

## 2. Historical Origins

- **1915:** Einstein predicted the deflection of light by gravity
  in general relativity.
- **1919:** Eddington's solar eclipse expedition confirmed the
  deflection — the first observational test of GR.
- **1930s–1960s:** Zwicky recognized that galaxy clusters could
  act as gravitational lenses; the first cluster lenses were
  discovered in the 1980s.
- **1990s:** weak lensing was recognized as a cosmological probe;
  the first weak-lensing detections were made in the 1990s.
- **2000s:** cosmic shear surveys (CFHTLS, VIRMOS, SDSS) measured
  the large-scale matter distribution.
- **2010s–present:** DES, KiDS, HSC measured cosmic shear to
  percent-level precision; weak lensing became a leading probe of
  dark energy and neutrino mass.

## 3. Development of Scientific Understanding

### 3.1 The physics of weak lensing

Weak lensing arises because the gravitational field of intervening
matter bends light rays. The bending is described by the lens
equation:

  β = θ − α(θ),

where θ is the observed image position, β is the true source
position, and α is the deflection angle. In the weak-lensing
regime, the deflection is small and the distortion is described by
the convergence κ and shear γ.

### 3.2 The convergence and shear

The lensing distortion is described by two quantities:

- **Convergence κ:** the isotropic magnification — related to the
  projected surface mass density Σ: κ = Σ/Σ_crit, where Σ_crit is
  the critical surface density.
- **Shear γ:** the anisotropic distortion — the ellipticity change
  of background galaxies.

The observed ellipticity of a background galaxy is

  e_obs = e_int + γ,

where e_int is the intrinsic ellipticity and γ is the shear. Since
e_int is random, averaging over many galaxies reveals the shear
signal.

### 3.3 Cosmic shear

Cosmic shear is the coherent distortion of background galaxy shapes
by the large-scale matter distribution. It is the primary
cosmological probe of weak lensing, measuring the projected matter
power spectrum and constraining dark energy, neutrino mass, and
the growth of structure.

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

### 4.5 Cosmic shear power spectrum

The cosmic shear power spectrum is

  C_ℓ^{ij} = ∫ dχ [W_i(χ) W_j(χ)/χ²] P_mm(k = ℓ/χ, z(χ)),

where W_i(χ) is the lensing weight function for tomographic bin i,
χ is the comoving distance, and P_mm is the matter power spectrum.
This is the fundamental equation of cosmic shear cosmology.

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

where W_i(χ) is the lensing weight function for tomographic bin i:

  W_i(χ) = (3H₀²Ω_m/2c²) (χ/a(χ)) ∫_χ^{χ_H} dχ' n_i(χ') (χ'−χ)/χ'.

### 5.5 Worked numerical example: shear signal

For a typical cosmic shear survey, the shear signal is ~0.01–0.03
(1–3% ellipticity change). For a tomographic bin at z ~ 0.5, the
convergence κ ~ 0.01–0.03 on scales of ~10 arcmin. The shear
correlation function ξ_±(θ) is measured at separations of
~1–100 arcmin, with amplitudes ~10⁻⁵–10⁻³. These tiny signals must
be measured by averaging over millions of galaxies — the reason
weak lensing requires large surveys.

## 6. Physical Mechanisms

1. **Gravitational deflection:** light rays are bent by the
   gravitational field of intervening matter.
2. **Tidal distortion:** the differential bending of light rays
   produces shear — the anisotropic distortion of galaxy shapes [THEORETICALLY DERIVED].
3. **Projection:** the lensing signal is a projection of the
   3D matter distribution along the line of sight.
4. **Large-scale structure:** the cosmic shear signal is produced
   by the large-scale matter distribution — clusters, filaments,
   and voids.
5. **Dark matter:** the lensing signal is dominated by dark matter
   — it is the most direct probe of the total matter distribution.
6. **Dark energy:** the expansion history affects the lensing
   geometry — cosmic shear constrains dark energy.

## 7. Classification Systems

- **By scale:** cosmic shear (large-scale) vs. galaxy–galaxy lensing
  (halo scale) vs. cluster lensing (cluster scale).
- **By tracer:** galaxies, clusters, CMB.
- **By redshift:** low-z (nearby lenses) to high-z (distant lenses).
- **By statistic:** shear correlation function, power spectrum,
  peak statistics, Minkowski functionals.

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
- **Galaxy–galaxy lensing:** measure the distortion of background
  galaxies by foreground galaxies or haloes.
- **Cluster lensing:** measure the distortion of background
  galaxies by clusters.
- **CMB lensing:** measure the distortion of CMB temperature and
  polarization.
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

## 12. Important Discoveries

1. **Einstein deflection (1919):** Eddington's eclipse expedition
   confirmed the deflection of light by gravity.
2. **Cluster lenses (1980s):** the first cluster lenses were
   discovered — strong lensing by clusters.
3. **Weak lensing detection (1990s):** the first weak-lensing
   detections were made.
4. **CFHTLS/VIRMOS cosmic shear (2000s):** first cosmic shear
   detections.
5. **SDSS galaxy–galaxy lensing (2000s):** measured halo masses.
6. **DES/KiDS/HSC cosmic shear (2010s–present):** percent-level
   measurements.
7. **Planck CMB lensing (2013–present):** detected CMB lensing.
8. **DESI/Euclid/Rubin (2020s–present):** upcoming surveys will
   measure cosmic shear to unprecedented precision.

## 13. Major Scientific Contributors

- **Albert Einstein** — predicted the deflection of light.
- **Arthur Eddington** — confirmed the deflection in 1919.
- **Fritz Zwicky** — recognized that clusters could act as lenses.
- **Yuan-Chuan Schneider** — weak lensing theory.
- **Bernardeau, Van Waerbeke, Mellier** — cosmic shear theory.
- **Ludovic Van Waerbeke, Yannick Mellier** — cosmic shear surveys.
- **Bhuvnesh Jain, Martin White** — weak lensing cosmology.
- **Rachel Mandelbaum** — galaxy shape measurement.
- **Henk Hoekstra** — weak lensing surveys.

## 14. Important Objects and Systems

- **Cosmic shear:** the large-scale distortion of background
  galaxies by the matter distribution.
- **Convergence κ:** the isotropic magnification.
- **Shear γ:** the anisotropic distortion.
- **Critical surface density Σ_crit:** the lensing efficiency.
- **Lensing weight function W(χ):** describes the lensing
  efficiency as a function of distance.
- **Tomographic bins:** redshift bins used to probe structure at
  different epochs.
- **Intrinsic alignments:** contamination of the shear signal by
  the intrinsic shapes of galaxies.
- **Baryonic effects:** feedback effects on the small-scale matter
  distribution.

## 15. Representative Case Studies

**Case study 1 — The Bullet Cluster.** A cluster-cluster merger at
z ~ 0.3. Its mass distribution (from lensing) is offset from its
gas distribution (from X-ray) — direct evidence for dark matter
and a landmark weak-lensing result.

**Case study 2 — DES cosmic shear.** DES Year 3 measured cosmic
shear to ~2% precision, constraining σ8 and Ω_m and providing
constraints on dark energy and neutrino mass.

**Case study 3 — KiDS-1000.** KiDS-1000 measured cosmic shear with
~1000 deg² of imaging, providing some of the tightest constraints
on σ8 and Ω_m.

**Case study 4 — Planck CMB lensing.** Planck measured CMB lensing
to high precision, providing an independent probe of the matter
distribution at high z.

## 15a. Weak Lensing Formalism in Depth

### 15a.1 The lens equation and Jacobian

The lens equation β = θ − α(θ) maps source positions to image
positions. The Jacobian of this mapping is

  A = ∂β/∂θ = I − ∂α/∂θ = I − [κ I + γ_1 σ_3 + γ_2 σ_1],

where κ is the convergence, γ_1 and γ_2 are the shear components,
σ_1 and σ_3 are Pauli matrices, and I is the identity matrix. The
Jacobian can be written as

  A = [1 − κ − γ_1,    −γ_2    ]
      [   −γ_2,     1 − κ + γ_1].

The magnification is μ = 1/det(A), and the shear is related to
the off-diagonal components.

### 15a.2 The shear correlation functions

The shear correlation functions are

  ξ_+(θ) = ⟨γ_t γ_t⟩ + ⟨γ_× γ_×⟩,
  ξ_−(θ) = ⟨γ_t γ_t⟩ − ⟨γ_× γ_×⟩,

where γ_t and γ_× are the tangential and cross components of the
shear measured in a coordinate system aligned with the separation
vector between galaxy pairs. These are related to the power
spectrum by

  ξ_±(θ) = ∫ (dℓ ℓ/2π) J_{0,4}(ℓθ) C_ℓ,

where J_0 and J_4 are Bessel functions. The ξ_+ function is
sensitive to larger scales; ξ_− is sensitive to smaller scales [OBSERVATIONALLY INFERRED].

### 15a.3 Galaxy shape measurement

Galaxy shapes are measured by fitting elliptical models to the
galaxy images. The key challenges are:

- **PSF correction:** the point-spread function (PSF) smears the
  galaxy image, diluting the ellipticity. The PSF must be
  measured and corrected.
- **Noise bias:** faint galaxies have noisy shape measurements
  that are biased toward rounder shapes.
- **Model bias:** the assumed galaxy model may not match the true
  galaxy shape.
- **Selection bias:** the sample of galaxies used for lensing may
  be biased.

Modern shape measurement methods (e.g., METACALIBRATION,
IM3SHAPE, DEIMOS) use image simulations and calibration to
control these biases to ~0.1% level.

### 15a.4 Intrinsic alignments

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

### 15a.5 Photometric redshifts

Cosmic shear surveys use photometric redshifts (photo-z) to
divide galaxies into tomographic bins. Photo-z errors blur the
redshift bins, diluting the shear signal. The photo-z errors are
calibrated using spectroscopic subsamples and must be modeled
carefully.

### 15a.6 Baryonic effects

Baryonic feedback (AGN, supernovae) affects the small-scale matter
distribution, altering the shear signal on small scales. This is
a leading systematic in cosmic shear surveys and is being studied
through hydrodynamical simulations.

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
- **Machine learning:** neural-network emulators of N-body
  simulations enable Bayesian inference.

## 17. Competing Theories

The ΛCDM paradigm is strongly supported. Alternatives:

- **Modified gravity:** f(R), DGP, scalar-tensor theories alter the
  growth rate and the lensing signal — constrained but not excluded [OBSERVATIONALLY INFERRED].
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  affects the lensing signal.
- **Massive neutrinos:** suppress small-scale power — affects the
  lensing signal.
- **Dynamical dark energy:** evolves with time — affects the
  expansion history and the lensing geometry.
- **Baryonic physics:** feedback affects the small-scale matter
  distribution — affects the lensing signal.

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
- **Modified gravity:** can weak lensing distinguish GR from
  modified gravity?
- **Neutrino mass:** the absolute mass scale and hierarchy.
- **The Hubble tension:** the discrepancy between early- and
  late-Universe measurements of H₀.
- **Dark energy:** what is the nature of dark energy?

## 20. Interdisciplinary Relationships

Weak lensing connects to: cosmology (dark energy, neutrinos,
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
- **Machine learning:** neural-network emulators will enable
  Bayesian inference.

## 21a. Weak Lensing Results and Applications

### 21a.1 Cosmic shear measurements

Cosmic shear surveys (DES, KiDS, HSC) measure the shear correlation
functions ξ_±(θ) and the shear power spectrum C_ℓ. The measurements
are fit to theoretical predictions to constrain cosmological
parameters — primarily σ8 (the rms matter fluctuation in 8 h⁻¹ Mpc
spheres) and Ω_m (the matter density parameter).

Current measurements constrain σ8Ω_m^0.5 to ~3–5% precision —
competitive with galaxy clustering and CMB. The constraints are
degenerate with galaxy bias, but combining with galaxy clustering
and RSD breaks the degeneracy.

### 21a.2 The S8 tension

There is a mild (~2–3σ) discrepancy between early-Universe (CMB)
and late-Universe (weak lensing) measurements of σ8 — the "S8
tension." This may be due to:

- **Systematics:** unmodeled baryonic effects, intrinsic
  alignments, or photometric redshift errors.
- **New physics:** modified gravity, dynamical dark energy, or
  massive neutrinos.
- **Statistical fluctuation:** the discrepancy may be a statistical
  fluctuation.

This is an active area of research — upcoming surveys (Euclid,
LSST) will resolve it.

### 21a.3 Neutrino mass

Weak lensing constrains Σ m_ν through the suppression of small-
scale power. Massive neutrinos free-stream and erase power below
their free-streaming scale, affecting the shear signal on small
scales. Current constraints are Σ m_ν ≲ 0.3–0.5 eV — competitive
with CMB and laboratory experiments.

### 21a.4 Modified gravity

Weak lensing tests GR on cosmological scales because it directly
probes the matter distribution. In modified gravity theories
(f(R), DGP, etc.), the growth rate f differs from the ΛCDM
prediction — affecting the shear signal. Current data are
consistent with GR at the ~10–20% level on linear scales.

### 21a.5 Galaxy–galaxy lensing

Galaxy–galaxy lensing measures the distortion of background
galaxies by foreground galaxies or haloes — probing the halo mass
profile. This is a powerful probe of the galaxy–halo connection
and the inner density profile of dark matter haloes.

### 21a.6 Cluster lensing

Cluster lensing measures the distortion of background galaxies by
clusters — probing the cluster mass profile. Strong lensing
(arcs, multiple images) provides the most precise mass profiles;
weak lensing provides the larger-scale mass distribution.

### 21a.7 CMB lensing

CMB lensing measures the distortion of CMB temperature and
polarization by intervening matter — probing structure at high z.
Planck, ACT, and SPT have measured CMB lensing to high precision —
an independent probe of the matter distribution.

## 21c. Weak Lensing Cosmology

### 21c.1 Cosmic shear measurements

Cosmic shear surveys (DES, KiDS, HSC) measure the shear correlation
functions ξ_±(θ) and the shear power spectrum C_ℓ. The measurements
are fit to theoretical predictions to constrain cosmological
parameters — primarily σ8 and Ω_m. Current measurements constrain
σ8Ω_m^0.5 to ~3–5% precision.

### 21c.2 The S8 tension

There is a mild (~2–3σ) discrepancy between early-Universe (CMB)
and late-Universe (weak lensing) measurements of σ8 — the "S8
tension." This is an active area of research.

### 21c.3 Neutrino mass

Weak lensing constrains Σ m_ν through the suppression of small-
scale power. Current constraints are Σ m_ν ≲ 0.3–0.5 eV.

### 21c.4 Modified gravity

Weak lensing tests GR on cosmological scales because it directly
probes the matter distribution. Current data are consistent with
GR at the ~10–20% level on linear scales.

### 21c.5 Galaxy–galaxy lensing

Galaxy–galaxy lensing measures the distortion of background
galaxies by foreground galaxies or haloes — probing the halo mass
profile.

### 21c.6 Cluster lensing

Cluster lensing measures the distortion of background galaxies by
clusters — probing the cluster mass profile.

### 21c.7 CMB lensing

CMB lensing measures the distortion of CMB temperature and
polarization by intervening matter — probing structure at high z [OBSERVATIONALLY INFERRED].

## 22. Comprehensive Synthesis

Weak gravitational lensing is the subtle distortion of the shapes
of distant galaxies caused by the gravitational bending of light by
intervening matter — primarily dark matter. It is the most direct
probe of the total matter distribution in the Universe: it does
not rely on galaxy bias or on the assumption that light traces
mass. Cosmic shear — the coherent distortion of background galaxy
shapes by the large-scale matter distribution — has become one of
the most powerful tools in observational cosmology, constraining
dark matter, dark energy, neutrino mass, and the growth of
structure. Weak lensing is simultaneously the most subtle and most
powerful probe in cosmology: subtle because the signal is tiny
(~1% ellipticity change) and must be measured by averaging over
millions of galaxies; powerful because it directly probes the total
matter distribution, free from the systematic uncertainties of
galaxy bias. Every major imaging survey — CFHTLS, VIRMOS, SDSS,
DES, KiDS, HSC, LSST — has measured weak lensing, and it remains
one of the most powerful probes of the nature of dark matter and
dark energy.

## 27. Supplementary Weak-Lensing Survey Results and Cosmology

### 27.1 Survey generations and headline results

Weak-lensing cosmology has progressed through three survey generations.
The first wide-field cosmic-shear measurements came from the
Canada–France–Hawaii Telescope Legacy Survey (CFHTLenS, ~154 deg²) and
early Subaru Hyper Suprime-Cam (HSC) analyses around 2013–2017. The
second generation — KiDS (Kilo-Degree Survey, ~1,350 deg² in KiDS-1000),
DES Year 3 (~4,000 deg²), and HSC Year 3 — delivered percent-level
cosmic-shear power spectra and tomographic constraints competitive with
the CMB. The third generation — Euclid (launched 2023, ~15,000 deg²
imaging plus spectroscopy) and the Vera C. Rubin Observatory's Legacy
Survey of Space and Time (LSST, first light 2025, ~18,000 deg²) — is
now beginning to deliver data and will dominate weak-lensing
constraints within the decade. All headline weak-lensing cosmology
measurements are DIRECTLY OBSERVED statistics; their interpretation as
matter clustering is OBSERVATIONALLY INFERRED under the standard
lensing formalism.

### 27.2 The S₈ parameter and survey constraints

Weak lensing constrains the amplitude of matter fluctuations through
the combination S₈ = σ₈ √(Ω_m/0.3), which the lensing kernel weights
most sensitively. Second-generation surveys find S₈ ≈ 0.73–0.78 with
uncertainties of order 0.02–0.04: KiDS-1000 reports S₈ consistent with
this range, DES Year 3 finds a value somewhat lower than the Planck CMB
inference, and HSC Year 3 results are broadly consistent with the
other two. The resulting ~2–3σ tension between weak-lensing S₈ and the
Planck CMB value (S₈ ≈ 0.83 for the best-fit Planck ΛCDM cosmology) is
now a well-documented feature of the data — labelled CONTESTED, with
candidate explanations including baryonic feedback on small scales,
shear-calibration residuals, intrinsic-alignment modelling, and
possible new physics. Euclid's first-year cosmology results and LSST
are expected to sharpen or resolve this tension.

### 27.3 Systematic error budget

The dominant systematics in weak-lensing cosmology are multiplicative
shear-calibration biases (now controlled to ~1% through image
simulations), photometric-redshift uncertainties (mitigated by
spectroscopic calibration samples such as those from DESI and PAU),
intrinsic galaxy alignments (physically motivated models calibrated on
data), and baryonic effects on the matter power spectrum below ~few
Mpc (handled through halo-model or simulation-based marginalisation) [THEORETICALLY DERIVED].
Residual point-spread-function modelling errors and blending/selection
effects contribute at sub-percent levels in the best analyses. These
systematics are the limiting factor for interpreting differences
between surveys at the few-percent level.

### 27.4 Cross-correlations and multi-probe combinations

Modern analyses combine cosmic shear with galaxy–galaxy lensing,
galaxy clustering, and CMB lensing in joint likelihoods. The
3×2pt analysis (cosmic shear + galaxy–galaxy lensing + galaxy
clustering) of DES Year 3 and KiDS-1000 yields joint constraints on
Ω_m, σ₈, and galaxy bias simultaneously. Cross-correlating shear with
the CMB lensing convergence map (e.g., Planck × DES) provides an
independent check on the redshift distribution of sources. Forecasts
for Euclid and LSST project S₈ constraints at the ~0.5–1% level,
which will decisively test whether the current low-S₈ preference is a
statistical fluctuation or a systematic effect. These combined
constraints remain MULTI-OBSERVATION SUPPORTED and subject to the
joint systematic budget described above.
## 23. Bibliography

### Books and reviews
- Schneider, P., Kochanek, C. S., & Wambsganss, J. 2006, *Gravitational
  Lensing: Strong, Weak and Micro* (Springer).
- Bartelmann, M., & Schneider, P. 2001, Phys. Rep. 340, 291 (weak
  lensing review).
- Munshi, D., et al. 2008, Phys. Rep. 462, 67 (cosmic shear review).
- Kilbinger, M. 2015, Rep. Prog. Phys. 78, 086901 (cosmic shear
  review).

### Original papers
- Einstein, A. 1915, Sitzungsber. Preuss. Akad. Wiss. 831.
- Eddington, A. S. 1919, Obs. 42, 119.
- Zwicky, F. 1937, Phys. Rev. 51, 290.
- Kaiser, N., Squires, G., & Broadhurst, T. 1995, ApJ 449, 460
  (cosmic shear detection).
- van Waerbeke, L., et al. 2000, A&A 358, 30 (VIRMOS cosmic shear).
- Hoekstra, H., et al. 2002, ApJ 572, 55 (SDSS galaxy–galaxy lensing).
- Wittman, D. M., et al. 2000, Nature 405, 143 (cosmic shear).
- DES Collaboration 2018, PRL 121, 031301 (DES cosmic shear).
- KiDS Collaboration 2020, A&A 645, A104 (KiDS-1000).
- HSC Collaboration 2022, PASJ 74, 1 (HSC Y3).
- Planck Collaboration 2018, A&A 641, A8 (CMB lensing).

### Catalogues / data releases
- CFHTLS; VIRMOS; SDSS; DES Y3; KiDS-1000; HSC Y3; Planck 2018;
  ACT; SPT; LSST (future).

## 24. Glossary

- **Weak gravitational lensing:** subtle distortion of galaxy shapes
  by intervening matter.
- **Cosmic shear:** the large-scale distortion of background
  galaxies by the matter distribution.
- **Convergence κ:** the isotropic magnification.
- **Shear γ:** the anisotropic distortion.
- **Critical surface density Σ_crit:** the lensing efficiency.
- **Lensing weight function W(χ):** the lensing efficiency as a
  function of distance.
- **Tomographic bins:** redshift bins for probing structure at
  different epochs.
- **Intrinsic alignments:** contamination by intrinsic galaxy shapes.
- **Baryonic effects:** feedback effects on the small-scale matter
  distribution.
- **CMB lensing:** distortion of CMB by intervening matter.

## 25. Equation and Symbol Index

- β = θ − α(θ) — lens equation.
- κ = Σ/Σ_crit — convergence.
- Σ_crit = c²/(4πG) × D_s/(D_l D_ls) — critical surface density.
- γ = γ₁ + iγ₂ — shear.
- e_obs = e_int + γ — observed ellipticity.
- C_ℓ^{ij} = ∫ dχ [W_i(χ)W_j(χ)/χ²] P_mm(ℓ/χ, z(χ)) — cosmic shear
  power spectrum.
- W_i(χ) = (3H₀²Ω_m/2c²)(χ/a(χ))∫_χ^{χ_H} dχ' n_i(χ')(χ'−χ)/χ' —
  lensing weight function.
- α = (4GM/c²b)(1+γ_GR)/2 — deflection angle.

## 26. Suggested Further Study

- Schneider, Kochanek & Wambsganss, *Gravitational Lensing*.
- Bartelmann & Schneider (2001) for the weak lensing review.
- Kilbinger (2015) for the cosmic shear review.
- DES, KiDS, HSC papers for current measurements.
- Euclid and LSST documentation for upcoming surveys.

## 27. Weak lensing as a probe of modified gravity and neutrino mass

Weak gravitational lensing measures the total matter distribution
along the line of sight, making it sensitive to both the geometry of
the universe (through the lensing kernel) and the growth of structure
(through the matter power spectrum). This dual sensitivity allows weak
lensing to test whether the observed acceleration of the universe is
driven by dark energy (a modification to the expansion history) or by
a modification to gravity itself (a change in the Poisson equation or
the growth rate). In modified-gravity models such as f(R) gravity or
dynamical dark energy, the lensing signal differs from the ΛCDM
prediction in characteristic ways that are now being constrained by
cosmic-shear measurements [CONTESTED].

Weak lensing also provides a probe of neutrino mass. Massive neutrinos
suppress the growth of structure on small scales (below the neutrino
free-streaming length) while leaving large-scale structure nearly
unchanged. The amplitude of this suppression depends on the sum of
neutrino masses Σm_ν, with current cosmic-shear and galaxy-clustering
data constraining Σm_ν to below ~0.3–0.5 eV at 95% confidence —
competitive with laboratory constraints from tritium beta decay and
cosmological constraints from the CMB [MULTI-OBSERVATION SUPPORTED].
Future surveys will tighten these limits, potentially reaching the
minimum mass required by neutrino oscillation experiments
(Σm_ν ≳ 0.06 eV), which would provide a detection of the absolute
neutrino mass scale — a major goal of particle physics.

The systematic errors in weak-lensing measurements — photometric
redshift uncertainties, shear calibration biases, intrinsic galaxy
alignments, and baryonic feedback effects — are now the dominant
source of uncertainty in cosmological analyses. Intrinsic alignments —
the tendency of nearby galaxies to align with each other and with the
large-scale tidal field — contaminate the cosmic-shear signal at the
10–20% level and must be modeled or mitigated through scale cuts and
self-calibration techniques. The upcoming Euclid, LSST, and Roman
Space Telescope surveys will reduce statistical errors to the point
where these systematics dominate, making it essential to develop
robust mitigation strategies and to cross-correlate weak lensing with
other probes (galaxy clustering, CMB lensing, and spectroscopic
redshifts) to break degeneracies and validate the results. The
combination of these datasets over the next decade promises to
transform weak lensing from a promising probe into a precision tool
for cosmology and fundamental physics.

