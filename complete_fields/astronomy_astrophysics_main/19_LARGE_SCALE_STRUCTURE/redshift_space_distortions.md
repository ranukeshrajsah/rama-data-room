---
domain_id: AA-LSS-330
title: "Redshift-Space Distortions"
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-lss
keywords: ["redshift-space distortions", "RSD", "Kaiser effect", "fingers of God", "peculiar velocities", "growth rate"]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/19_LARGE_SCALE_STRUCTURE/redshift_space_distortions.md
document_type: document
last_reviewed: 2026-11-24
---

# Redshift-Space Distortions

## Abstract

Redshift-space distortions (RSD) are the apparent distortions in the
observed distribution of galaxies caused by their peculiar velocities
— the deviations from the pure Hubble flow. Because galaxy redshifts
measure the line-of-sight velocity (Hubble expansion plus peculiar
motion), the observed 3D positions of galaxies are distorted: on
large scales, coherent infall toward overdensities produces the
Kaiser squashing effect; on small scales, random virial motions
within clusters produce the fingers-of-God elongation. RSD are not
just a nuisance — they encode information about the growth rate of
structure and the nature of gravity, making them a powerful
cosmological probe. This treatise reviews the physics of RSD — from
their origin in peculiar velocities through their use as a probe of
the growth rate — including their theoretical description,
observational signatures, and cosmological applications.

**Keywords:** redshift-space distortions, RSD, Kaiser effect,
fingers of God, peculiar velocities, growth rate, large-scale
structure, cosmology, modified gravity

## 1. Definition and Scope

Redshift-space distortions are the apparent distortions in the
observed distribution of galaxies caused by their peculiar velocities [DIRECTLY OBSERVED].
They arise because:

- **Observed redshift** measures the line-of-sight velocity:
  z_obs = z_cosmo + v_pec/c, where z_cosmo is the cosmological
  redshift and v_pec is the peculiar velocity.
- **Observed position** is inferred from redshift assuming pure
  Hubble flow: r_obs = cz_obs/H₀.
- **Peculiar velocities** add a velocity component that shifts the
  observed position along the line of sight.

The distortions have two regimes:

- **Large scales (linear regime):** coherent infall toward
  overdensities produces the **Kaiser squashing effect** — structures
  appear flattened perpendicular to the line of sight.
- **Small scales (nonlinear regime):** random virial motions within
  clusters produce the **fingers-of-God elongation** — clusters
  appear stretched along the line of sight.

RSD are both a systematic (they distort the observed distribution)
and a signal (they encode the growth rate of structure).

## 2. Historical Origins

- **1970s:** Peebles and others recognized that galaxy redshifts
  include peculiar velocities, not just Hubble expansion.
- **1987:** Kaiser derived the linear theory of RSD — the Kaiser
  effect — showing that large-scale infall squashes structures
  perpendicular to the line of sight.
- **1980s–1990s:** the fingers-of-God effect was recognized in
  cluster surveys — clusters appear elongated along the line of
  sight.
- **1990s–2000s:** 2dFGRS and SDSS measured RSD; the growth rate f
  was constrained.
- **2010s–present:** BOSS, eBOSS, DES, and other surveys measured
  RSD to percent-level precision; RSD became a leading probe of
  the growth rate and modified gravity.

## 3. Development of Scientific Understanding

### 3.1 The Kaiser effect

On large scales, galaxies fall coherently toward overdensities. This
infall produces a velocity field that is correlated with the density
field. In redshift space, this produces an apparent squashing of
structures perpendicular to the line of sight — the Kaiser effect.
The observed power spectrum is boosted by a factor

  P_s(k, μ) = (1 + βμ²)² P_r(k),

where μ is the cosine of the angle between **k** and the line of
sight, β = f/b is the RSD parameter, f = d ln D/d ln a is the
growth rate, and b is the galaxy bias.

### 3.2 The fingers-of-God effect

On small scales, galaxies within clusters have random virial
velocities. These random motions smear the cluster along the line
of sight, producing the fingers-of-God elongation. The effect is
modeled by a damping term that suppresses power on small scales [THEORETICALLY DERIVED].

### 3.3 RSD as a cosmological probe

RSD are not just a nuisance — they encode the growth rate f, which
depends on the cosmological model. In ΛCDM, f ≈ Ω_m(z)^0.55; in
modified gravity, f can differ. Measuring f from RSD tests GR on
cosmological scales and constrains dark energy and modified
gravity.

## 4. Fundamental Physical Principles

### 4.1 Peculiar velocities

Peculiar velocities are the deviations from the pure Hubble flow —
the velocities of galaxies relative to the expanding background.
They arise from gravitational acceleration by large-scale structure [OBSERVATIONALLY INFERRED].

### 4.2 The continuity equation

The continuity equation relates the density contrast to the
velocity divergence:

  ∂δ/∂t + ∇·[(1+δ)**v**/a] = 0.

In the linear regime, this gives ∇·**v** = −a f H δ — the velocity
divergence is proportional to the density contrast.

### 4.3 The Kaiser effect

On large scales, coherent infall toward overdensities produces a
velocity field correlated with the density field. In redshift
space, this produces an apparent squashing of structures
perpendicular to the line of sight. The observed power spectrum is
boosted by (1 + βμ²)².

### 4.4 The fingers-of-God effect

On small scales, random virial motions within clusters smear the
cluster along the line of sight. The effect is modeled by a
damping term — typically a Lorentzian or Gaussian in k_∥.

### 4.5 The growth rate

The growth rate f = d ln D/d ln a describes how quickly structure
grows. In ΛCDM, f ≈ Ω_m(z)^0.55; in modified gravity, f can
differ. Measuring f from RSD tests GR on cosmological scales.

## 5. Mathematical Foundations

### 5.1 The redshift-space mapping

Observed positions map from real space via

  s_∥ = r_∥ + v_∥/H₀,   s_⊥ = r_⊥,

where v_∥ is the line-of-sight peculiar velocity. This is the
fundamental equation of RSD.

### 5.2 The Kaiser power spectrum

On large scales, the redshift-space power spectrum is

  P_s(k, μ) = (1 + βμ²)² P_r(k),

where μ = k_∥/k is the cosine of the angle between **k** and the
line of sight. The Kaiser factor (1 + βμ²)² boosts power along
the line of sight and suppresses it perpendicular — producing the
squashing effect.

### 5.3 The fingers-of-God damping

On small scales, the fingers-of-God effect is modeled by a damping
term:

  P_s(k, μ) = (1 + βμ²)² P_r(k) D_FoG(k, μ),

where D_FoG is typically a Lorentzian or Gaussian in k_∥:

  D_FoG = 1 / [1 + (k_∥ σ_v)²]  (Lorentzian)

or

  D_FoG = exp[−(k_∥ σ_v)²]  (Gaussian),

with σ_v the velocity dispersion.

### 5.4 The growth rate

The growth rate is

  f = d ln D/d ln a ≈ Ω_m(z)^0.55,

where Ω_m(z) is the matter density parameter at redshift z. In
modified gravity, f can differ — e.g., f ≈ Ω_m(z)^γ with γ ≠ 0.55.

### 5.5 The RSD parameter

The RSD parameter is β = f/b, where f is the growth rate and b is
the galaxy bias. Measuring β from RSD constrains f/b — a
combination of the growth rate and bias.

### 5.6 Worked numerical example: Kaiser boost

For a galaxy sample with β = 0.5 at μ = 1 (along the line of
sight), the Kaiser factor is (1 + βμ²)² = (1 + 0.5)² = 2.25 —
power is boosted by 125% along the line of sight. At μ = 0
(perpendicular), the factor is 1 — no boost. At μ = 0.5, the
factor is (1 + 0.5 × 0.25)² = 1.27 — a 27% boost. This angular
dependence is the Kaiser squashing effect.

## 6. Physical Mechanisms

1. **Gravitational acceleration:** galaxies are accelerated by
   large-scale structure, producing peculiar velocities.
2. **Coherent infall:** on large scales, galaxies fall coherently
   toward overdensities — the Kaiser effect.
3. **Virial motions:** on small scales, galaxies have random
   velocities within clusters — the fingers-of-God effect.
4. **Redshift-space mapping:** observed positions are distorted by
   peculiar velocities along the line of sight.
5. **Growth rate:** the amplitude of RSD depends on the growth
   rate f, which depends on cosmology.
6. **Galaxy bias:** the observed RSD depends on β = f/b, so bias
   must be modeled.

## 7. Classification Systems

- **By scale:** large-scale (Kaiser) vs. small-scale (fingers of
  God).
- **By regime:** linear (Kaiser) vs. nonlinear (fingers of God).
- **By tracer:** galaxies, clusters, gas, lensing.
- **By redshift:** high-z (high f) to low-z (low f).
- **By statistic:** power spectrum, correlation function,
  multipoles.

## 8. Observational Evidence

- **Galaxy surveys:** 2dFGRS, SDSS, 6dFGS, 2M++, BOSS, eBOSS, DES
  measured RSD — DIRECTLY OBSERVED.
- **Cluster surveys:** cluster velocity dispersions measured
  fingers-of-God — DIRECTLY OBSERVED.
- **Weak lensing:** DES, KiDS, HSC measured the matter power
  spectrum — DIRECTLY OBSERVED.
- **Peculiar velocities:** Cosmicflows, 2M++ measured the velocity
  field — DIRECTLY OBSERVED.
- **Simulations:** Millennium, IllustrisTNG, EAGLE reproduce RSD
  — MULTI-OBSERVATION SUPPORTED.

## 9. Experimental Methods

- **Galaxy surveys:** measure the redshift-space power spectrum or
  correlation function; extract RSD parameters.
- **Multipole analysis:** decompose the redshift-space power
  spectrum into Legendre multipoles P_ℓ(k); the monopole, quadrupole,
  and hexadecapole constrain β.
- **Reconstruction:** algorithms that partially undo nonlinear
  evolution.
- **Peculiar velocity surveys:** measure distances + redshifts to
  map the velocity field directly.
- **N-body simulations:** predict RSD statistics.

## 10. Instrumentation and Measurement

Key instruments: SDSS, 2dF, 6dFGS, DESI, VLT, Subaru/HSC, Dark Energy
Camera, XMM-Newton, Chandra, eROSITA, Planck, ACT, SPT, LOFAR.
The main challenges: RSD are degenerate with galaxy bias; nonlinear
modeling is challenging; survey incompleteness creates systematic
errors; redshift-space distortions complicate the interpretation of
other clustering statistics.

## 11. Theoretical Models

- **ΛCDM:** the standard model — f ≈ Ω_m(z)^0.55.
- **Modified gravity:** f(R), DGP, scalar-tensor theories predict
  different f — RSD test GR on cosmological scales.
- **Dynamical dark energy:** evolves with time — affects f.
- **Massive neutrinos:** suppress small-scale power — affects RSD.
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  affects RSD.
- **Nonlinear modeling:** perturbation theory and simulations
  describe the fingers-of-God effect.

## 12. Important Discoveries

1. **Peculiar velocities (1970s):** Peebles and others recognized
   that galaxy redshifts include peculiar velocities.
2. **Kaiser effect (1987):** Kaiser derived the linear theory of
   RSD — the squashing effect.
3. **Fingers-of-God (1980s–1990s):** clusters appear elongated
   along the line of sight.
4. **2dFGRS/SDSS RSD (2000s):** measured the growth rate f.
5. **BOSS/eBOSS RSD (2010s):** percent-level measurements of f.
6. **DES RSD (2010s–present):** photometric RSD measurements.
7. **DESI RSD (2020s–present):** high-precision RSD at z ~ 0.5–2.

## 13. Major Scientific Contributors

- **James Peebles** — statistical theory of clustering.
- **Nick Kaiser** — Kaiser effect, linear bias.
- **Shaun Cole, John Peacock** — 2dFGRS RSD.
- **David Schlegel, Michael Levi** — BOSS/eBOSS.
- **Uroš Seljak, Martin White** — power spectrum and halo model.
- **Volker Springel, Carlos Frenk, Simon White** — Millennium and
  successor simulations.
- **Risa Wechsler, Andrew Hearin** — galaxy bias and RSD.

## 14. Important Objects and Systems

- **Kaiser effect:** large-scale squashing of structures.
- **Fingers-of-God:** small-scale elongation of clusters.
- **Growth rate f:** the rate of structure growth, f ≈ Ω_m^0.55.
- **RSD parameter β:** β = f/b.
- **Peculiar velocity:** deviation from Hubble flow.
- **Multipole analysis:** decomposition of the power spectrum.

## 15. Representative Case Studies

**Case study 1 — The CfA Great Wall.** The first clear evidence of
web-scale structure, discovered in the CfA redshift slice (1986) [DIRECTLY OBSERVED].
Its apparent shape is distorted by RSD — the Great Wall appears
flattened perpendicular to the line of sight due to the Kaiser
effect.

**Case study 2 — The Coma Cluster.** One of the richest nearby
clusters, at ~100 Mpc. Its galaxies show fingers-of-God elongation
along the line of sight — a direct measurement of the cluster's
velocity dispersion.

**Case study 3 — BOSS RSD measurements.** BOSS measured the growth
rate f to ~5% precision at z ~ 0.5–0.7, consistent with ΛCDM and
providing constraints on modified gravity.

**Case study 4 — DESI RSD.** DESI is currently measuring RSD at
z ~ 0.5–2 with unprecedented precision, providing new constraints
on the growth rate and dark energy.

## 15a. RSD Modeling in Detail

### 15a.1 The Kaiser formula

The Kaiser formula describes the linear redshift-space power
spectrum:

  P_s(k, μ) = (1 + βμ²)² P_r(k),

where μ = k_∥/k is the cosine of the angle between **k** and the
line of sight, β = f/b is the RSD parameter, f is the growth rate,
and b is the galaxy bias. This formula is exact in linear theory
and is the foundation of RSD analysis.

### 15a.2 The fingers-of-God damping

On small scales, the fingers-of-God effect is modeled by a damping
term. The most common models are:

- **Lorentzian:** D_FoG = 1/[1 + (k_∥σ_v)²], where σ_v is the
  velocity dispersion.
- **Gaussian:** D_FoG = exp[−(k_∥σ_v)²].
- **Scoccimarro model:** a more sophisticated model that accounts
  for the scale dependence of σ_v.

### 15a.3 Perturbation theory

On mildly nonlinear scales, perturbation theory describes the RSD
power spectrum. The standard approach is the Taruya–Nishimichi–
Saito (TNS) model, which includes corrections to the Kaiser
formula from nonlinear evolution:

  P_s(k, μ) = D_FoG(k, μ) [P_δδ(k) + 2fμ²P_δθ(k) + f²μ⁴P_θθ(k) +
              2fμ²(k μ/ k²) ... ],

where P_δδ, P_δθ, P_θθ are the density-density, density-velocity,
and velocity-velocity power spectra.

### 15a.4 Multipole expansion

The redshift-space power spectrum is often decomposed into
Legendre multipoles:

  P_s(k, μ) = Σ_ℓ P_ℓ(k) L_ℓ(μ),

where L_ℓ are Legendre polynomials. The monopole P_0, quadrupole
P_2, and hexadecapole P_4 are the most commonly measured. The
ratios P_2/P_0 and P_4/P_0 constrain β.

### 15a.5 Reconstruction

Reconstruction algorithms partially undo nonlinear evolution to
sharpen the BAO feature and improve RSD measurements. The standard
approach (Eisenstein et al. 2007) displaces galaxies by their
estimated peculiar velocities to recover the linear density field.

## 16. Current Research

- **DESI:** measuring RSD at z ~ 0.5–2 with unprecedented precision.
- **Euclid:** will measure RSD at z ~ 0.7–2.
- **Rubin/LSST:** will measure photometric RSD at z ~ 0.3–3.
- **21-cm intensity mapping:** will measure RSD at z > 2.
- **Modified gravity:** RSD test GR on cosmological scales.
- **Neutrino mass:** RSD is affected by neutrino free-streaming —
  constrains Σ m_ν.
- **Nonlinear modeling:** understanding the fingers-of-God effect
  through simulations and perturbation theory.
- **Machine learning:** neural-network emulators of N-body
  simulations enable Bayesian inference.

## 17. Competing Theories

The ΛCDM paradigm is strongly supported. Alternatives:

- **Modified gravity:** f(R), DGP, scalar-tensor theories predict
  different f — RSD test GR on cosmological scales.
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  affects RSD.
- **Massive neutrinos:** suppress small-scale power — affects RSD.
- **Dynamical dark energy:** evolves with time — affects f.
- **Non-Gaussian initial conditions:** would alter the RSD
  statistics — observations are consistent with Gaussian.

No serious alternative to ΛCDM currently reproduces the RSD
phenomenology as well.

## 18. Uncertainties and Observational Limitations

- **Galaxy bias:** RSD are degenerate with bias; separating them
  requires multiple probes.
- **Nonlinear modeling:** the fingers-of-God effect is challenging
  to model.
- **Survey incompleteness:** masks and magnitude limits create
  systematic errors.
- **Redshift-space distortions:** complicate the interpretation of
  other clustering statistics.
- **Cosmic variance:** the observable Universe is one realization;
  statistics on the largest scales are limited.
- **Systematic errors:** calibration, fiber collisions, and other
  observational systematics.

## 19. Unsolved Problems

- **The growth rate:** what is the precise value of f at different
  redshifts?
- **Modified gravity:** can RSD distinguish GR from modified
  gravity?
- **Nonlinear modeling:** how does the fingers-of-God effect evolve
  nonlinearly?
- **Dark energy:** what is the nature of dark energy?
- **Neutrino mass:** the absolute mass scale and hierarchy.
- **The Hubble tension:** the discrepancy between early- and
  late-Universe measurements of H₀.

## 20. Interdisciplinary Relationships

RSD connect to: cosmology (dark energy, neutrinos, modified
gravity), galaxy formation (bias, environment), plasma physics
(21-cm, magnetic fields), statistics (random fields, power spectra),
computer science (N-body algorithms, machine learning), and
philosophy of science (the emergence of structure from simple
initial conditions).

## 21. Future Research Directions

- **DESI:** will measure RSD at z ~ 0.5–2 with unprecedented
  precision.
- **Euclid:** will measure RSD at z ~ 0.7–2.
- **Rubin/LSST:** will measure photometric RSD at z ~ 0.3–3.
- **21-cm intensity mapping:** will measure RSD at z > 2.
- **Modified gravity:** RSD will test GR on cosmological scales.
- **Neutrino mass:** RSD will constrain Σ m_ν.
- **Nonlinear modeling:** understanding the fingers-of-God effect
  through simulations and perturbation theory.
- **Machine learning:** neural-network emulators will enable
  Bayesian inference.

## 21a. Key RSD Results and Applications

The major RSD measurements have produced a wealth of results:

### 21a.1 Growth rate measurements

RSD measurements constrain the growth rate f — the rate at which
structure grows. The measured f is consistent with ΛCDM
predictions, providing a test of GR on cosmological scales. Current
measurements constrain fσ8 to ~5% precision at z ~ 0.5–1.

### 21a.2 Modified gravity tests

RSD is one of the most powerful probes of modified gravity because
it directly measures the growth rate. In modified gravity theories
(f(R), DGP, etc.), f can differ from the ΛCDM prediction. Current
RSD data are consistent with GR at the ~10–20% level on linear
scales.

### 21a.3 Neutrino mass

RSD is affected by neutrino free-streaming — massive neutrinos
suppress small-scale power, affecting the RSD signal. Current RSD
data constrain Σ m_ν when combined with other probes.

### 21a.4 Galaxy bias

RSD measurements are degenerate with galaxy bias — the observed
signal depends on β = f/b. Separating f from b requires multiple
probes (e.g., weak lensing, peculiar velocities) or assumptions
about bias.

### 21a.5 The Alcock–Paczynski test

RSD measurements can be combined with the Alcock–Paczynski test
to constrain cosmological parameters. The AP test uses the
anisotropy of the clustering signal to measure the angular diameter
distance and Hubble parameter — a powerful probe of dark energy [OBSERVATIONALLY INFERRED].

### 21a.6 High-redshift RSD

Upcoming surveys (DESI, Euclid, Rubin/LSST) will measure RSD at
z ~ 0.5–3 with unprecedented precision, providing new constraints
on the growth rate and dark energy.

## 21a. RSD Results and Interpretation

### 21a.1 Growth rate measurements

RSD measurements constrain the growth rate f — the rate at which
structure grows. The measured f is consistent with ΛCDM
predictions, providing a test of GR on cosmological scales.
Current measurements constrain fσ8 to ~5% precision at z ~ 0.5–1.

### 21a.2 The Kaiser effect in observations

The Kaiser effect is observed as the squashing of structures
perpendicular to the line of sight. In redshift-space maps, walls
and filaments appear flattened — a direct signature of coherent
infall. The effect is strongest on large scales and is the
foundation of RSD cosmology.

### 21a.3 The fingers-of-God effect

The fingers-of-God effect is observed as the elongation of
clusters along the line of sight. In redshift-space maps, clusters
appear as elongated fingers pointing toward the observer — a
direct signature of virial motions within clusters.

### 21a.4 RSD and the Alcock–Paczynski test

RSD measurements can be combined with the Alcock–Paczynski test
to constrain cosmological parameters. The AP test uses the
anisotropy of the clustering signal to measure the angular
diameter distance and Hubble parameter — a powerful probe of
dark energy.

## 21b. RSD Modeling and Interpretation

### 21b.1 The Kaiser formula

The Kaiser formula describes the linear redshift-space power
spectrum:

  P_s(k, μ) = (1 + βμ²)² P_r(k),

where μ = k_∥/k is the cosine of the angle between **k** and the
line of sight, β = f/b is the RSD parameter, f is the growth rate,
and b is the galaxy bias. This formula is exact in linear theory
and is the foundation of RSD analysis.

### 21b.2 The fingers-of-God damping

On small scales, the fingers-of-God effect is modeled by a damping
term. The most common models are:

- **Lorentzian:** D_FoG = 1/[1 + (k_∥σ_v)²], where σ_v is the
  velocity dispersion.
- **Gaussian:** D_FoG = exp[−(k_∥σ_v)²].
- **Scoccimarro model:** a more sophisticated model that accounts
  for the scale dependence of σ_v.

### 21b.3 Perturbation theory

On mildly nonlinear scales, perturbation theory describes the RSD
power spectrum. The standard approach is the Taruya–Nishimichi–
Saito (TNS) model, which includes corrections to the Kaiser
formula from nonlinear evolution:

  P_s(k, μ) = D_FoG(k, μ) [P_δδ(k) + 2fμ²P_δθ(k) + f²μ⁴P_θθ(k) +
              2fμ²(k μ/ k²) ... ],

where P_δδ, P_δθ, P_θθ are the density-density, density-velocity,
and velocity-velocity power spectra.

### 21b.4 Multipole expansion

The redshift-space power spectrum is often decomposed into
Legendre multipoles:

  P_s(k, μ) = Σ_ℓ P_ℓ(k) L_ℓ(μ),

where L_ℓ are Legendre polynomials. The monopole P_0, quadrupole
P_2, and hexadecapole P_4 are the most commonly measured. The
ratios P_2/P_0 and P_4/P_0 constrain β.

### 21b.5 Reconstruction

Reconstruction algorithms partially undo nonlinear evolution to
sharpen the BAO feature and improve RSD measurements. The standard
approach (Eisenstein et al. 2007) displaces galaxies by their
estimated peculiar velocities to recover the linear density field [OBSERVATIONALLY INFERRED].

### 21b.6 RSD and the Alcock–Paczynski test

RSD measurements can be combined with the Alcock–Paczynski test
to constrain cosmological parameters. The AP test uses the
anisotropy of the clustering signal to measure the angular
diameter distance and Hubble parameter — a powerful probe of
dark energy.

### 21b.7 RSD and modified gravity

RSD is one of the most powerful probes of modified gravity because
it directly measures the growth rate f. In modified gravity
theories (f(R), DGP, etc.), f can differ from the ΛCDM prediction
f ≈ Ω_m^0.55. Current RSD data are consistent with GR at the
~10–20% level on linear scales.

## 21c. RSD Cosmology

### 21c.1 The growth rate

The growth rate f = d ln D/d ln a describes how quickly structure
grows. In ΛCDM, f ≈ Ω_m(z)^0.55; in modified gravity, f can
differ. RSD measure f through the Kaiser factor (1 + βμ²)² with
β = f/b.

### 21c.2 RSD and modified gravity

RSD is one of the most powerful probes of modified gravity because
it directly measures the growth rate f. In modified gravity
theories (f(R), DGP, etc.), f can differ from the ΛCDM prediction
f ≈ Ω_m^0.55. Current RSD data are consistent with GR at the
~10–20% level on linear scales.

### 21c.3 RSD and neutrino mass

RSD is affected by neutrino free-streaming — massive neutrinos
suppress small-scale power, affecting the RSD signal. Current RSD
data constrain Σ m_ν when combined with other probes.

### 21c.4 RSD and galaxy bias

RSD measurements are degenerate with galaxy bias — the observed
signal depends on β = f/b. Separating f from b requires multiple
probes (e.g., weak lensing, peculiar velocities) or assumptions
about bias.

### 21c.5 RSD and the Alcock–Paczynski test

RSD measurements can be combined with the Alcock–Paczynski test
to constrain cosmological parameters. The AP test uses the
anisotropy of the clustering signal to measure the angular
diameter distance and Hubble parameter — a powerful probe of
dark energy.

## 21e. RSD and Cosmological Parameters

### 21e.1 The growth rate f

The growth rate f = d ln D/d ln a describes how quickly structure
grows. In ΛCDM, f ≈ Ω_m(z)^0.55; in modified gravity, f can
differ. RSD measure f through the Kaiser factor (1 + βμ²)² with
β = f/b. Current measurements constrain fσ8 to ~5% precision at
z ~ 0.5–1.

### 21e.2 RSD and dark energy

RSD constrain dark energy through the growth rate — the expansion
history affects the growth of structure. Combining RSD with BAO
and weak lensing breaks degeneracies and constrains dark energy
to ~5% precision.

### 21e.3 RSD and the Alcock–Paczynski test

RSD measurements can be combined with the Alcock–Paczynski test
to constrain cosmological parameters. The AP test uses the
anisotropy of the clustering signal to measure the angular
diameter distance and Hubble parameter — a powerful probe of
dark energy.

### 21e.4 RSD and neutrino mass

RSD is affected by neutrino free-streaming — massive neutrinos
suppress small-scale power, affecting the RSD signal. Current RSD
data constrain Σ m_ν when combined with other probes.

## 22. Comprehensive Synthesis

Redshift-space distortions are the apparent distortions in the
observed distribution of galaxies caused by their peculiar
velocities — both a systematic and a signal. On large scales, the
Kaiser effect squashes structures perpendicular to the line of
sight; on small scales, the fingers-of-God effect elongates clusters
along the line of sight. RSD encode the growth rate f — the rate at
which structure grows — which depends on the cosmological model.
Measuring f from RSD tests GR on cosmological scales and constrains
dark energy and modified gravity. RSD are simultaneously the most
subtle and most powerful feature in large-scale structure: subtle
because they are a distortion of the observed distribution rather
than a physical feature; powerful because they encode the growth
rate, a key cosmological observable. Every major galaxy survey —
2dFGRS, SDSS, BOSS, eBOSS, DES, DESI — has measured RSD, and they
remain one of the most powerful probes of the growth of structure
and the nature of gravity.

## 27. Supplementary RSD Measurements and Growth-Rate Constraints

### 27.1 Historical detections and early measurements

The Kaiser effect was first detected in the 1986 Center for
Astrophysics redshift survey and confirmed in the 2dFGRS and early SDSS
samples. The 2dFGRS measured β ≈ 0.43–0.49 on large scales, consistent
with Ω_m^0.6/b for reasonable bias values. Early SDSS analyses of the
main galaxy sample and LRGs measured similar β values, establishing the
methodology that now underpins modern RSD cosmology. These early
measurements were DIRECTLY OBSERVED and provided the first empirical
evidence for the growth rate f = d ln D/d ln a predicted by
linear perturbation theory.

### 27.2 Modern survey measurements

The Baryon Oscillation Spectroscopic Survey (BOSS) within SDSS-III
measured RSD in LOWZ and CMASS galaxy samples at z ≈ 0.3–0.6, achieving
fσ₈ precision of ~5% per redshift bin. The extended BOSS (eBOSS)
extended measurements to emission-line galaxies, luminous red galaxies,
and quasars at z ≈ 0.7–1.5, reaching ~10% precision. The VIMOS Public
Extragalactic Redshift Survey (VIPERS) provided high-redshift RSD
measurements at z ≈ 0.8–1.2. The Dark Energy Spectroscopic Instrument
(DESI), which began science operations in 2024, is obtaining spectra
for roughly 14 million targets and is expected to measure fσ₈ to ~1%
precision across 0 < z < 1.6, with forecasts of similar precision from
the Euclid spectroscopic survey. All RSD measurements are DIRECTLY
OBSERVED; their interpretation as growth-rate constraints relies on
the THEORETICALLY DERIVED Kaiser formula and nonlinear modelling [THEORETICALLY DERIVED].

### 27.3 Cosmological parameters and the growth-rate tension

RSD measurements primarily constrain the growth rate f = d ln D/d ln a,
which in ΛCDM is approximately Ω_m(z)^0.55. In combination with galaxy
bias (constrained independently by galaxy clustering or weak lensing),
RSD yield direct measurements of fσ₈ at each redshift. The observed
fσ₈ values are broadly consistent with ΛCDM predictions, though some
analyses find mild tensions at z ≈ 0.5–1 where measured growth rates
are slightly lower than Planck-ΛCDM expectations — a feature sometimes
discussed alongside the S₈ tension. The combination fσ₈ is sensitive to
both the matter density Ω_m and the fluctuation amplitude σ₈, making
RSD a powerful probe of structure growth and a key test of modified
gravity theories that predict enhanced or suppressed growth relative
to ΛCDM.

### 27.4 Modeling systematics and future prospects

The dominant systematic in RSD analyses is the nonlinear modelling of
the small-scale velocity field, which damps the Kaiser enhancement on
scales k ≳ 0.1 h Mpc⁻¹. Modern analyses use perturbation-theory
models (e.g., TNS, EFTofLSS) or simulation-based emulators to model
this damping, validated against N-body simulations. Galaxy-bias
modelling — the relationship between galaxy and matter density fields
— is the second major systematic, since RSD measures the biased
velocity field. Redshift failures, fibre collisions, and survey-window
effects also contribute. DESI's first-year results and Euclid data
will test whether current nonlinear models remain adequate at the
precision demanded by next-generation surveys. These projected
constraints are STRONGLY SUPPORTED INCOMPLETE, pending the completion
of DESI and Euclid observations.
## 23. Bibliography

### Books and reviews
- Dodelson, S., & Schmidt, F. 2020, *Modern Cosmology* (Academic
  Press).
- Percival, W. J., & White, M. 2009, MNRAS 393, 297 (BAO/RSD
  review).
- Hamilton, A. J. S. 1998, in *The Evolving Universe* (RSD review).

### Original papers
- Kaiser, N. 1984, ApJ 284, L9 (Kaiser effect).
- Kaiser, N. 1987, MNRAS 227, 1 (RSD theory).
- Peacock, J. A., & Dodds, S. J. 1994, MNRAS 267, 1020 (RSD
  modeling).
- Cole, S., et al. 2005, MNRAS 362, 505 (2dFGRS RSD).
- Tegmark, M., et al. 2004, ApJ 606, 702 (SDSS RSD).
- Anderson, L., et al. 2014, MNRAS 441, 24 (BOSS RSD).
- Alam, S., et al. 2017, MNRAS 470, 2617 (eBOSS RSD).
- DES Collaboration 2018, PRL 121, 031301 (DES RSD).
- DESI Collaboration 2024, arXiv:2404.03000 (DESI RSD).

### Catalogues / data releases
- SDSS DR17; 2dFGRS; BOSS; eBOSS; DES Y3; KiDS-1000; HSC Y3;
  Planck 2018; DESI.

## 24. Glossary

- **Redshift-space distortions:** apparent distortions in the
  observed galaxy distribution caused by peculiar velocities.
- **Kaiser effect:** large-scale squashing of structures
  perpendicular to the line of sight.
- **Fingers-of-God:** small-scale elongation of clusters along the
  line of sight.
- **Peculiar velocity:** deviation from Hubble flow.
- **Growth rate f:** the rate of structure growth, f ≈ Ω_m^0.55.
- **RSD parameter β:** β = f/b.
- **Multipole analysis:** decomposition of the power spectrum into
  Legendre multipoles.
- **Redshift-space mapping:** s_∥ = r_∥ + v_∥/H₀.
- **Velocity dispersion σ_v:** the random velocity within clusters.
- **Modified gravity:** theories that alter the growth rate.

## 25. Equation and Symbol Index

- s_∥ = r_∥ + v_∥/H₀ — redshift-space mapping.
- s_⊥ = r_⊥ — transverse position.
- P_s(k, μ) = (1 + βμ²)² P_r(k) — Kaiser power spectrum.
- β = f/b — RSD parameter.
- f = d ln D/d ln a ≈ Ω_m(z)^0.55 — growth rate.
- D_FoG = 1/[1+(k_∥σ_v)²] — Lorentzian damping.
- D_FoG = exp[−(k_∥σ_v)²] — Gaussian damping.
- μ = k_∥/k — cosine of angle to line of sight.
- σ_v — velocity dispersion.

## 26. Suggested Further Study

- Dodelson & Schmidt, *Modern Cosmology*.
- Kaiser (1984, 1987) for the Kaiser effect.
- Hamilton (1998) for the RSD review.
- DESI and Euclid documentation for upcoming surveys.
- Springel et al. (2005) and Vogelsberger et al. (2014) for
  simulations.

## 27. RSD as a test of gravity and dark energy

Redshift-space distortions encode the growth rate of structure f(z)
through the amplitude of the Kaiser squashing and the Finger-of-God
damping. Because f(z) is sensitive to both the expansion history H(z)
and the theory of gravity — in modified-gravity models, the growth rate
differs from the ΛCDM prediction even at fixed expansion history —
RSD measurements provide a direct test of whether general relativity
describes structure formation on cosmological scales [MULTI-OBSERVATION
SUPPORTED]. Current constraints on fσ₈ from BOSS, eBOSS, and DESI are
consistent with ΛCDM at the ~5–10% level across z ~ 0.2–1.5, but the
precision is not yet sufficient to rule out all modified-gravity models
[CONTESTED].

The modeling of RSD has advanced significantly beyond the linear
Kaiser approximation. On quasi-linear scales, perturbation-theory
approaches (Eulerian standard perturbation theory, Lagrangian
perturbation theory, and effective field theory) extend the prediction
of the redshift-space power spectrum to k ~ 0.2–0.3 h Mpc⁻¹, while
simulation-based emulators and forward-modeling approaches using
N-body simulations directly model the full nonlinear RSD signal,
including Fingers-of-God, velocity bias, and galaxy bias. These
advances have reduced theoretical systematic errors to levels
comparable to current statistical errors, enabling robust constraints
on fσ₈ from the full shape of the galaxy power spectrum rather than
just the quadrupole-to-monopole ratio.

The next generation of surveys — DESI's final sample, Euclid, and
LSST — will measure RSD over an order of magnitude larger volume,
extending the redshift baseline to z ~ 2 and reducing statistical
errors by factors of several. Combined with weak-lensing measurements
of the same galaxy populations (which provide an independent measure
of the matter distribution and the growth rate through the lensing
kernel), these data will enable precise tests of the consistency
between the expansion history (from BAO and supernovae) and the
growth history (from RSD and lensing). Any discrepancy would signal
either modified gravity, dynamical dark energy, or new physics in the
dark sector — making RSD a cornerstone of the program to understand
the accelerated expansion of the universe.

