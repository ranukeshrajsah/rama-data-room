---
domain_id: AA-LSS-329
title: "Baryon Acoustic Oscillations"
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-lss
keywords: ["baryon acoustic oscillations", "BAO", "standard ruler", "cosmic distance", "large-scale structure", "dark energy"]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/19_LARGE_SCALE_STRUCTURE/baryon_acoustic_oscillations.md
document_type: document
last_reviewed: 2026-11-24
---

# Baryon Acoustic Oscillations

## Abstract

Baryon acoustic oscillations (BAO) are the imprint of sound waves in
the primordial photon–baryon plasma on the large-scale distribution
of matter. Before recombination, photons and baryons were coupled
and supported acoustic oscillations; at recombination, the photons
decoupled, freezing the oscillations into a characteristic scale —
the sound horizon at recombination, ~150 Mpc. This scale is imprinted
in the matter distribution and appears as a subtle bump in the
galaxy correlation function and as wiggles in the power spectrum. BAO
are cosmology's most precise standard ruler: measuring their apparent
size in galaxy surveys at different redshifts constrains the
expansion history and the nature of dark energy. This treatise
reviews the physics of BAO — from their origin in the early Universe
through their detection in galaxy surveys — including their
theoretical basis, observational methods, and cosmological
applications.

**Keywords:** baryon acoustic oscillations, BAO, standard ruler,
cosmic distance, dark energy, galaxy surveys, correlation function,
power spectrum, sound horizon, recombination

## 1. Definition and Scope

Baryon acoustic oscillations are the periodic fluctuations in the
density of baryons (and the coupled photon–baryon plasma) that were
imprinted on the matter distribution at recombination. They appear
as:

- **A bump in the correlation function** at r ≈ 150 Mpc (the sound
  horizon at recombination).
- **Wiggles in the power spectrum** at k ≈ 0.05–0.3 h Mpc⁻¹,
  corresponding to the acoustic oscillations.
- **A standard ruler:** the known physical scale of the sound
  horizon allows measurement of the cosmic distance scale at
  different redshifts.

BAO are distinct from:
- **CMB anisotropies:** the acoustic oscillations in the CMB are
  the same physics but observed at recombination, not in the
  matter distribution today.
- **Galaxy clustering:** the overall clustering of galaxies,
  which includes the BAO feature but is dominated by the broader
  power spectrum.
- **Weak lensing:** the projected mass distribution, which also
  contains the BAO feature.

## 2. Historical Origins

- **1960s–1970s:** Silk (1968) and others predicted acoustic
  oscillations in the photon–baryon plasma before recombination [OBSERVATIONALLY INFERRED].
- **1970:** Zeldovich and others recognized that these oscillations
  would be imprinted on the matter distribution.
- **1980s:** the cold dark matter paradigm predicted that BAO
  would be present in the galaxy distribution.
- **1990s:** Eisenstein & Hu (1998) derived the linear theory of
  BAO; the acoustic oscillations were predicted to be detectable
  in galaxy surveys.
- **2005:** the first detection of BAO in the SDSS Luminous Red
  Galaxy sample (Eisenstein et al. 2005) — a landmark result.
- **2006:** the 2dFGRS detected BAO (Cole et al. 2005).
- **2010s–present:** BOSS, eBOSS, DES, and other surveys measured
  BAO to percent-level precision; DESI and Euclid will extend this
  to higher redshift.

## 3. Development of Scientific Understanding

### 3.1 The physics of BAO

Before recombination (z > 1100), photons and baryons were coupled
by Thomson scattering and supported acoustic oscillations — sound
waves in the photon–baryon plasma. These oscillations were driven
by gravity and resisted by radiation pressure. At recombination,
the photons decoupled, and the baryons were left with the
imprinted oscillation pattern. The characteristic scale is the
sound horizon at recombination:

  r_s = ∫₀^{t_rec} c_s dt ≈ 150 Mpc,

where c_s is the sound speed of the photon–baryon plasma.

### 3.2 The BAO feature in the matter distribution

The acoustic oscillations are imprinted on the matter distribution
as a series of wiggles in the power spectrum and as a bump in the
correlation function at r ≈ r_s ≈ 150 Mpc. The feature is subtle —
the correlation function bump is only ~1% of the total correlation
— but it is a robust prediction of the standard cosmological model.

### 3.3 BAO as a standard ruler

The sound horizon r_s is a known physical scale (computed from the
CMB and early-Universe physics). By measuring its apparent size in
the galaxy distribution at different redshifts, we can measure the
cosmic distance scale:

- **Transverse distance:** D_A(z) = r_s / θ_BAO.
- **Line-of-sight distance:** H(z) = c / (Δz_BAO × r_s) — more
  precisely, the radial BAO scale measures the Hubble parameter
  through the derivative of the distance.

This makes BAO a powerful probe of dark energy: the expansion
history H(z) and the distance scale D_A(z) constrain w = p/ρ of
dark energy.

## 4. Fundamental Physical Principles

### 4.1 Acoustic oscillations in the photon–baryon plasma

Before recombination, photons and baryons were coupled by Thomson
scattering. The coupled plasma supported acoustic oscillations —
sound waves with a characteristic wavelength set by the sound
speed and the age of the Universe. These oscillations were driven
by gravity (which pulled matter together) and resisted by radiation
pressure (which pushed it apart).

### 4.2 Recombination and decoupling

At recombination (z ≈ 1100), the Universe cooled enough for
protons and electrons to combine into neutral hydrogen. The
photons decoupled, and the baryons were left with the imprinted
oscillation pattern. The sound horizon at recombination is the
characteristic scale of the BAO feature.

### 4.3 The sound horizon

The sound horizon is the distance sound waves traveled before
recombination:

  r_s = ∫₀^{t_rec} c_s dt,

where c_s = c/√(3(1 + R)) is the sound speed of the photon–baryon
plasma, with R = 3ρ_b/4ρ_γ the baryon-to-photon ratio. Numerically,
r_s ≈ 150 Mpc (more precisely ~147 Mpc for Planck 2018 cosmology).

### 4.4 The BAO feature as a standard ruler

The BAO feature is a standard ruler because its physical scale is
known (r_s ≈ 150 Mpc) and its apparent scale depends on the cosmic
distance. By measuring the apparent size of the BAO feature at
different redshifts, we can measure the expansion history H(z) and
the distance scale D_A(z).

## 5. Mathematical Foundations

### 5.1 The sound horizon

The sound horizon is

  r_s = ∫₀^{t_rec} c_s dt = ∫₀^{z_rec} c_s dz / H(z),

where c_s = c/√(3(1+R)) and R = 3ρ_b/4ρ_γ. For Planck 2018
cosmology, r_s ≈ 147 Mpc.

### 5.2 The BAO feature in the correlation function

The BAO feature appears as a bump in the correlation function at
r ≈ r_s ≈ 150 Mpc. The correlation function is modeled as

  ξ(r) = ξ_smooth(r) [1 + A_BAO exp(−(r − r_s)²/2σ²)],

where ξ_smooth is the smooth component and the exponential term
describes the BAO bump. The amplitude A_BAO ~ 0.01 and the width
σ ~ 10–20 Mpc (broadened by nonlinear evolution and redshift-space
distortions).

### 5.3 The BAO feature in the power spectrum

The BAO feature appears as wiggles in the power spectrum:

  P(k) = P_smooth(k) [1 + A_BAO(k) sin(k r_s + φ)],

where the oscillatory term describes the acoustic oscillations [THEORETICALLY DERIVED].
The wiggles are at k ≈ 0.05–0.3 h Mpc⁻¹.

### 5.4 The distance measures

BAO measure two distance measures:

- **Transverse distance:** D_A(z) = r_s / θ_BAO, where θ_BAO is
  the angular scale of the BAO feature.
- **Line-of-sight distance:** H(z) = c / (Δz_BAO × r_s), where
  Δz_BAO is the redshift interval corresponding to r_s. More
  precisely, the radial BAO scale measures the Hubble parameter
  through the derivative of the distance.

### 5.5 Worked numerical example: BAO distance measurement

Suppose a galaxy survey at z = 0.5 measures the BAO bump at
r = 150 Mpc with an uncertainty of 2 Mpc. The transverse distance
is D_A = r_s / θ. For a flat ΛCDM cosmology with Ω_m = 0.3,
Ω_Λ = 0.7, h = 0.7, the comoving distance to z = 0.5 is
D_C ≈ 1900 Mpc, and D_A = D_C/(1+z) ≈ 1270 Mpc. The angular scale
of the BAO feature is θ ≈ r_s / D_A ≈ 150/1270 ≈ 0.118 rad ≈
6.8°. Measuring this angle to 1% precision constrains D_A to 1% —
a powerful test of dark energy.

## 6. Physical Mechanisms

1. **Primordial fluctuations:** nearly scale-invariant Gaussian
   random field from inflation.
2. **Photon–baryon coupling:** before recombination, photons and
   baryons were coupled by Thomson scattering.
3. **Acoustic oscillations:** the coupled plasma supported sound
   waves driven by gravity and resisted by radiation pressure.
4. **Recombination:** photons decoupled, freezing the oscillations
   into the matter distribution.
5. **Structure formation:** the BAO feature is preserved in the
   matter distribution as galaxies form in the same potential wells.
6. **Nonlinear evolution:** the BAO feature is broadened and
   damped by nonlinear structure formation and redshift-space
   distortions.
7. **Dark energy:** the expansion history determines the apparent
   size of the BAO feature at different redshifts.

## 7. Classification Systems

- **By scale:** the sound horizon r_s ≈ 150 Mpc.
- **By redshift:** high-z (CMB) to low-z (galaxy surveys).
- **By tracer:** galaxies, clusters, gas, lensing.
- **By method:** correlation function, power spectrum, reconstruction.

## 8. Observational Evidence

- **CMB:** COBE, WMAP, Planck measured the acoustic oscillations
  in the CMB — DIRECTLY OBSERVED.
- **Galaxy surveys:** SDSS, 2dFGRS, BOSS, eBOSS, DES measured BAO
  in the galaxy distribution — DIRECTLY OBSERVED.
- **Weak lensing:** DES, KiDS, HSC detected BAO in the matter
  distribution — DIRECTLY OBSERVED.
- **Lyman-α forest:** BOSS, eBOSS measured BAO at z ~ 2–3 —
  DIRECTLY OBSERVED.
- **Simulations:** Millennium, IllustrisTNG, EAGLE reproduce BAO
  — MULTI-OBSERVATION SUPPORTED.

## 9. Experimental Methods

- **Galaxy surveys:** spectroscopic surveys (SDSS, 2dF, BOSS,
  eBOSS, DESI) measure the 3D galaxy distribution; BAO are
  extracted from the correlation function or power spectrum.
- **Photometric surveys:** DES, KiDS, HSC, LSST measure the
  angular BAO feature.
- **Weak lensing:** cosmic shear surveys measure the matter BAO.
- **Lyman-α forest:** BOSS, eBOSS measure BAO at high z.
- **Reconstruction:** algorithms that partially undo nonlinear
  evolution to sharpen the BAO feature.
- **N-body simulations:** predict the BAO feature and its
  evolution.

## 10. Instrumentation and Measurement

Key instruments: SDSS, 2dF, BOSS, eBOSS, DESI, VLT, Subaru/HSC,
Dark Energy Camera, Planck, ACT, SPT, LOFAR. The main challenges:
the BAO feature is subtle (~1% of the correlation function);
nonlinear evolution broadens and damps the feature; redshift-space
distortions smear it; survey incompleteness creates systematic
errors.

## 11. Theoretical Models

- **ΛCDM:** the standard model — Gaussian initial conditions, cold
  dark matter, cosmological constant.
- **Modified gravity:** f(R), DGP, scalar-tensor theories alter the
  growth rate and the BAO feature.
- **Warm/hot dark matter:** free-streaming erases small-scale power
  — affects the BAO feature.
- **Massive neutrinos:** suppress small-scale power — affects the
  BAO feature.
- **Dynamical dark energy:** evolves with time — affects the
  expansion history and the BAO distance measures.
- **Nonlinear evolution:** perturbation theory and simulations
  describe the BAO feature's evolution.

## 12. Important Discoveries

1. **Silk damping (1968):** Silk predicted acoustic oscillations in
   the photon–baryon plasma.
2. **Eisenstein & Hu (1998):** derived the linear theory of BAO.
3. **SDSS BAO detection (2005):** Eisenstein et al. detected the
   BAO bump in the SDSS LRG sample — a landmark result.
4. **2dFGRS BAO detection (2005):** Cole et al. detected BAO in
   the 2dFGRS.
5. **BOSS/eBOSS (2010s):** percent-level BAO measurements.
6. **Planck CMB (2013–present):** precision measurement of the
   sound horizon.
7. **DES BAO (2010s–present):** photometric BAO measurements.
8. **DESI (2020s–present):** high-precision BAO at z ~ 0.5–2.

## 13. Major Scientific Contributors

- **Richard Sunyaev, Yakov Zeldovich** — CMB and structure theory.
- **Daniel Eisenstein, Wayne Hu** — BAO theory and detection.
- **Shaun Cole, John Peacock** — 2dFGRS BAO.
- **David Schlegel, Michael Levi** — BOSS/eBOSS.
- **Risa Wechsler, Andrew Hearin** — galaxy bias and BAO.
- **Volker Springel, Carlos Frenk, Simon White** — Millennium and
  successor simulations.
- **Uroš Seljak, Martin White** — power spectrum and halo model.

## 14. Important Objects and Systems

- **BAO feature:** the ~150 Mpc bump in the correlation function
  and wiggles in the power spectrum.
- **Sound horizon:** the distance sound waves traveled before
  recombination, r_s ≈ 150 Mpc.
- **Recombination:** when photons decoupled, z ≈ 1100.
- **SDSS LRG sample:** the first sample with BAO detection.
- **BOSS/eBOSS:** the surveys that measured BAO to percent level.
- **DESI:** the current survey measuring BAO at z ~ 0.5–2.

## 15. Representative Case Studies

**Case study 1 — The SDSS BAO detection (2005).** Eisenstein et
al. (2005) detected the BAO bump in the SDSS Luminous Red Galaxy
sample at z ~ 0.35 — the first detection of BAO in the galaxy
distribution. This was a landmark result that established BAO as
a precision cosmological probe.

**Case study 2 — The BOSS/eBOSS BAO measurements.** BOSS and
eBOSS measured the BAO scale to ~1% precision over z ~ 0.2–2.3,
using galaxies, quasars, and the Lyman-α forest. These measurements
provided some of the tightest constraints on dark energy.

**Case study 3 — The Planck sound horizon.** Planck measured the
sound horizon r_s ≈ 147 Mpc with ~0.3% precision from the CMB
acoustic peaks — providing the standard ruler for BAO measurements.

**Case study 4 — DESI BAO.** DESI is currently measuring BAO at
z ~ 0.5–2 with unprecedented precision, using emission-line
galaxies, luminous red galaxies, and quasars. Early results show
consistency with ΛCDM and provide new constraints on dark energy [OBSERVATIONALLY INFERRED].

## 16. Current Research

- **DESI:** measuring BAO at z ~ 0.5–2 with unprecedented precision.
- **Euclid:** will measure BAO at z ~ 0.7–2 with photometric and
  spectroscopic surveys.
- **Rubin/LSST:** will measure photometric BAO at z ~ 0.3–3.
- **21-cm intensity mapping:** will measure BAO at z > 2.
- **Nonlinear evolution:** understanding the BAO feature's
  evolution through simulations and perturbation theory.
- **Reconstruction:** algorithms that sharpen the BAO feature.
- **Dark energy:** BAO measurements constrain w and its evolution.
- **Neutrino mass:** BAO is affected by neutrino free-streaming —
  constrains Σ m_ν.

## 17. Competing Theories

The ΛCDM paradigm is strongly supported. Alternatives:

- **Modified gravity:** f(R), DGP, scalar-tensor theories alter the
  growth rate and the BAO distance measures — constrained but not
  excluded.
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  affects the BAO feature.
- **Massive neutrinos:** suppress small-scale power — affects the
  BAO feature.
- **Dynamical dark energy:** evolves with time — affects the
  expansion history and the BAO distance measures.
- **Non-Gaussian initial conditions:** would alter the BAO
  statistics — observations are consistent with Gaussian.

No serious alternative to ΛCDM currently reproduces the BAO
phenomenology as well.

## 18. Uncertainties and Observational Limitations

- **Nonlinear evolution:** broadens and damps the BAO feature;
  modeling this is challenging.
- **Redshift-space distortions:** smear the BAO feature along the
  line of sight.
- **Galaxy bias:** the BAO feature in galaxies is affected by bias;
  separating it requires modeling.
- **Survey incompleteness:** masks and magnitude limits create
  systematic errors.
- **Photometric redshift errors:** blur the radial BAO feature in
  photometric surveys.
- **Cosmic variance:** the observable Universe is one realization;
  statistics on the largest scales are limited.
- **Systematic errors:** calibration, fiber collisions, and other
  observational systematics.

## 19. Unsolved Problems

- **Nonlinear evolution:** how does the BAO feature evolve
  nonlinearly?
- **Reconstruction:** can we partially undo nonlinear evolution to
  sharpen the BAO feature?
- **Dark energy:** what is the nature of dark energy?
- **Neutrino mass:** the absolute mass scale and hierarchy.
- **Modified gravity:** can BAO distinguish GR from modified
  gravity?
- **High-redshift BAO:** how does the BAO feature evolve to high z?
- **The Hubble tension:** the discrepancy between early- and
  late-Universe measurements of H₀.

## 20. Interdisciplinary Relationships

BAO connect to: cosmology (dark energy, neutrinos, inflation),
particle physics (dark matter, neutrinos), plasma physics (early
Universe, recombination), statistics (random fields, power spectra),
computer science (N-body algorithms, machine learning), and
philosophy of science (the emergence of structure from simple
initial conditions).

## 21. Future Research Directions

- **DESI:** will measure BAO at z ~ 0.5–2 with unprecedented
  precision.
- **Euclid:** will measure BAO at z ~ 0.7–2.
- **Rubin/LSST:** will measure photometric BAO at z ~ 0.3–3.
- **21-cm intensity mapping:** will measure BAO at z > 2.
- **Nonlinear evolution:** understanding the BAO feature's
  evolution through simulations and perturbation theory.
- **Reconstruction:** algorithms that sharpen the BAO feature.
- **Dark energy:** BAO measurements will constrain w and its
  evolution.
- **Neutrino mass:** BAO will constrain Σ m_ν.
- **Machine learning:** neural-network emulators will enable
  Bayesian inference.

## 21a. BAO Physics in Depth

### 21a.1 The physics of acoustic oscillations

Before recombination (z > 1100), photons and baryons were coupled
by Thomson scattering. The coupled plasma supported acoustic
oscillations — sound waves with a characteristic wavelength set
by the sound speed and the age of the Universe. These oscillations
were driven by gravity (which pulled matter together) and
resisted by radiation pressure (which pushed it apart).

The oscillations can be described by a driven harmonic oscillator:
the gravitational force drives the oscillation, while radiation
pressure provides the restoring force. The result is a series of
peaks and troughs in the photon–baryon density field — the
acoustic peaks seen in the CMB power spectrum.

### 21a.2 The sound horizon

The sound horizon is the distance sound waves traveled before
recombination:

  r_s = ∫₀^{t_rec} c_s dt = ∫₀^{z_rec} c_s dz / H(z),

where c_s = c/√(3(1+R)) is the sound speed of the photon–baryon
plasma, with R = 3ρ_b/4ρ_γ the baryon-to-photon ratio. For Planck
2018 cosmology, r_s ≈ 147 Mpc.

The sound horizon is a fundamental scale of cosmology — it is set
by the physics of the early Universe and is known to ~0.3%
precision from the CMB.

### 21a.3 The BAO feature in the matter distribution

The acoustic oscillations are imprinted on the matter distribution
as a series of wiggles in the power spectrum and as a bump in the
correlation function at r ≈ r_s ≈ 150 Mpc. The feature is subtle —
the correlation function bump is only ~1% of the total correlation
— but it is a robust prediction of the standard cosmological model.

The BAO feature is preserved in the matter distribution because
the baryons and dark matter fall into the same potential wells.
The feature is broadened by nonlinear evolution and redshift-space
distortions, but its scale is preserved — this is what makes it a
useful standard ruler.

### 21a.4 BAO as a standard ruler

The BAO feature is a standard ruler because its physical scale is
known (r_s ≈ 150 Mpc) and its apparent scale depends on the cosmic
distance. By measuring the apparent size of the BAO feature at
different redshifts, we can measure:

- **Transverse distance:** D_A(z) = r_s / θ_BAO.
- **Line-of-sight distance:** H(z) = c / (Δz_BAO × r_s).
- **Volume distance:** D_V(z) = [D_A(z)² z/H(z)]^{1/3}.

These distance measures constrain the expansion history H(z) and
the distance scale D_A(z) — powerful probes of dark energy.

### 21a.5 BAO measurements

BAO are measured in galaxy surveys by:

- **Correlation function:** the BAO bump at r ≈ 150 Mpc.
- **Power spectrum:** the wiggles at k ≈ 0.05–0.3 h Mpc⁻¹.
- **Reconstruction:** algorithms that partially undo nonlinear
  evolution to sharpen the BAO feature.

The measurements are affected by:

- **Nonlinear evolution:** broadens and damps the feature.
- **Redshift-space distortions:** smear the feature along the line
  of sight.
- **Galaxy bias:** the BAO feature in galaxies is affected by bias.
- **Survey incompleteness:** masks and magnitude limits create
  systematic errors.

### 21a.6 BAO and dark energy

BAO measurements constrain dark energy through the expansion
history. The distance measures D_A(z) and H(z) depend on the
equation of state w = p/ρ of dark energy. Current BAO data are
consistent with w = −1 (cosmological constant) to ~5% precision [MULTI-OBSERVATION SUPPORTED].

### 21a.7 BAO and neutrino mass

BAO is affected by neutrino free-streaming — massive neutrinos
suppress small-scale power, affecting the BAO feature on small
scales. BAO measurements constrain Σ m_ν when combined with other
probes.

### 21a.8 High-redshift BAO

BAO at high redshift (z > 2) are measured through the Lyman-α
forest — the absorption spectrum of the intergalactic medium.
BOSS and eBOSS measured BAO at z ~ 2–3 using the Lyman-α forest,
providing constraints on the expansion history at early times.

## 21b. BAO Cosmology

### 21b.1 The sound horizon

The sound horizon is the distance sound waves traveled before
recombination:

  r_s = ∫₀^{t_rec} c_s dt = ∫₀^{z_rec} c_s dz / H(z),

where c_s = c/√(3(1+R)) is the sound speed of the photon–baryon
plasma, with R = 3ρ_b/4ρ_γ the baryon-to-photon ratio. For Planck
2018 cosmology, r_s ≈ 147 Mpc.

The sound horizon is a fundamental scale of cosmology — it is set
by the physics of the early Universe and is known to ~0.3%
precision from the CMB.

### 21b.2 The BAO feature as a standard ruler

The BAO feature is a standard ruler because its physical scale is
known (r_s ≈ 150 Mpc) and its apparent scale depends on the cosmic
distance. By measuring the apparent size of the BAO feature at
different redshifts, we can measure:

- **Transverse distance:** D_A(z) = r_s / θ_BAO.
- **Line-of-sight distance:** H(z) = c / (Δz_BAO × r_s).
- **Volume distance:** D_V(z) = [D_A(z)² z/H(z)]^{1/3}.

These distance measures constrain the expansion history H(z) and
the distance scale D_A(z) — powerful probes of dark energy.

### 21b.3 BAO and dark energy

BAO measurements constrain dark energy through the expansion
history. The distance measures D_A(z) and H(z) depend on the
equation of state w = p/ρ of dark energy. Current BAO data are
consistent with w = −1 (cosmological constant) to ~5% precision.

### 21b.4 BAO and neutrino mass

BAO is affected by neutrino free-streaming — massive neutrinos
suppress small-scale power, affecting the BAO feature on small
scales. BAO measurements constrain Σ m_ν when combined with other
probes.

### 21b.5 High-redshift BAO

BAO at high redshift (z > 2) are measured through the Lyman-α
forest — the absorption spectrum of the intergalactic medium [OBSERVATIONALLY INFERRED].
BOSS and eBOSS measured BAO at z ~ 2–3 using the Lyman-α forest,
providing constraints on the expansion history at early times.

## 21c. BAO Cosmology

### 21c.1 The sound horizon

The sound horizon is the distance sound waves traveled before
recombination — r_s ≈ 147 Mpc for Planck 2018 cosmology. It is a
fundamental scale of cosmology, known to ~0.3% precision from the
CMB.

### 21c.2 The BAO feature as a standard ruler

The BAO feature is a standard ruler because its physical scale is
known (r_s ≈ 150 Mpc) and its apparent scale depends on the cosmic
distance. By measuring the apparent size of the BAO feature at
different redshifts, we can measure the transverse distance D_A(z)
and the line-of-sight distance H(z) — powerful probes of dark
energy.

### 21c.3 BAO and dark energy

BAO measurements constrain dark energy through the expansion
history. The distance measures D_A(z) and H(z) depend on the
equation of state w = p/ρ of dark energy. Current BAO data are
consistent with w = −1 (cosmological constant) to ~5% precision.

### 21c.4 BAO and neutrino mass

BAO is affected by neutrino free-streaming — massive neutrinos
suppress small-scale power, affecting the BAO feature on small
scales. BAO measurements constrain Σ m_ν when combined with other
probes.

### 21c.5 High-redshift BAO

BAO at high redshift (z > 2) are measured through the Lyman-α
forest — the absorption spectrum of the intergalactic medium [OBSERVATIONALLY INFERRED].
BOSS and eBOSS measured BAO at z ~ 2–3 using the Lyman-α forest.

## 21d. BAO and Galaxy Formation

### 21d.1 The BAO feature in galaxies

The BAO feature is preserved in the galaxy distribution because
galaxies form in the same potential wells as the dark matter.
The feature is broadened by nonlinear evolution and redshift-
space distortions, but its scale is preserved — this is what
makes it a useful standard ruler.

### 21d.2 BAO and galaxy bias

The BAO feature in galaxies is affected by galaxy bias — the
galaxy overdensity is a biased tracer of the matter overdensity [OBSERVATIONALLY INFERRED].
Separating the BAO feature from the bias requires modeling —
the halo model and perturbation theory describe this.

### 21d.3 BAO reconstruction

Reconstruction algorithms partially undo nonlinear evolution to
sharpen the BAO feature. The standard approach (Eisenstein et
al. 2007) displaces galaxies by their estimated peculiar
velocities to recover the linear density field — improving the
BAO measurement precision.

## 22. Comprehensive Synthesis

Baryon acoustic oscillations are the imprint of sound waves in the
primordial photon–baryon plasma on the large-scale distribution of
matter — the most precise standard ruler in cosmology. They are a
direct prediction of the standard cosmological model, with a
physical scale (the sound horizon, ~150 Mpc) that is known from
the CMB and early-Universe physics. By measuring their apparent
size in galaxy surveys at different redshifts, we can measure the
cosmic distance scale and constrain the expansion history — a
powerful probe of dark energy. BAO are simultaneously the simplest
and most subtle feature in large-scale structure: simple because
their physics is well understood and their scale is known;
subtle because the feature is only ~1% of the correlation function
and is affected by nonlinear evolution, redshift-space distortions,
and galaxy bias. Every major galaxy survey — SDSS, 2dFGRS, BOSS,
eBOSS, DES, DESI — has measured BAO, and they remain one of the
most powerful probes of dark energy and the expansion history of
the Universe.

## 27. Supplementary BAO Measurements and Cosmological Parameters

### 27.1 Survey timeline and key detections

The BAO feature was first detected in the galaxy power spectrum by the
SDSS Luminous Red Galaxy sample (Eisenstein et al. 2005) and
independently in the 2dFGRS correlation function (Cole et al. 2005),
establishing the ~100 h⁻¹ Mpc scale as a standard ruler. Subsequent
measurements came from the WiggleZ survey of emission-line galaxies
(0.2 ≲ z ≲ 1), the Baryon Oscillation Spectroscopic Survey (BOSS) and
eBOSS within SDSS-III/IV, which measured BAO in galaxy samples, quasar
samples, and the Lyman-α forest out to z ≈ 2.3. The Dark Energy
Spectroscopic Instrument (DESI), which began science operations in 2024,
is obtaining spectra for roughly 14 million targets and has already
released BAO measurements over 0.3 ≲ z ≲ 3.5 from galaxies, quasars, and
the Lyman-α forest — the most precise BAO dataset to date. Euclid's
spectroscopic survey will extend BAO measurements to higher redshift.
All BAO detections are DIRECTLY OBSERVED; their use as distance
indicators relies on the THEORETICALLY DERIVED sound-horizon scale
r_d ≈ 147 Mpc calibrated by CMB observations.

### 27.2 Measured quantities and precision

BAO analyses measure two combinations of the comoving angular-diameter
distance D_M(z) and the Hubble parameter H(z): the transverse scale
D_M/r_d from angular separations, and the line-of-sight scale c/(H r_d)
from redshift separations. At low redshift, where the two are degenerate,
the spherically averaged distance D_V = [z D_M² c/H]^{1/3} is measured
instead — e.g., the 6dFGS survey measured D_V ≈ 456 ± 27 Mpc at
z_eff ≈ 0.106, the lowest-redshift BAO detection. BOSS and eBOSS
achieved ~1% precision on D_M/r_d and H r_d at z ≈ 0.3–0.7, while the
Lyman-α forest BAO at z ≈ 2–3 reaches comparable fractional precision
on c/(H r_d). DESI's first data release reports percent-level or better
constraints across the full redshift range, with the precision improving
toward the high-redshift Lyman-α measurements.

### 27.3 Cosmological parameters constrained by BAO

BAO measurements primarily constrain the expansion history and hence
the dark-energy equation-of-state parameter w and its possible
evolution w(a). In combination with CMB data, BAO tighten constraints on
Ω_m, the Hubble constant H₀, the baryon density Ω_b h² (which sets r_d
through the photon–baryon plasma physics before recombination), and the
total matter density. Because r_d depends on pre-recombination physics,
BAO measurements provide a test of early-universe physics and the
consistency of the sound horizon across redshift. Joint BAO+CMB
analyses within flat ΛCDM yield Ω_m ≈ 0.31 and H₀ ≈ 68 km s⁻¹ Mpc⁻¹;
the BAO data alone prefer slightly lower H₀ when combined with CMB
priors, contributing to the current Hubble-tension discussion. These
parameter values are MULTI-OBSERVATION SUPPORTED; deviations from
constant w remain CONTESTED pending higher-precision DESI and Euclid
data.

### 27.4 Nonlinear broadening and reconstruction

On small scales, nonlinear gravitational evolution broadens and damps
the BAO feature — the "nonlinear smearing" of the acoustic peak.
Standard reconstruction techniques (Eisenstein et al. 2007) partially
undo this broadening by displacing galaxies according to the estimated
density field, sharpening the BAO peak and improving distance
precision by ~30–50%. All modern BAO analyses apply some form of
reconstruction or forward-model the nonlinear broadening. Residual
systematics include galaxy-bias scale dependence, redshift-space
distortion effects on the peak position, and survey-window effects,
all of which are controlled at sub-percent levels in current analyses [OBSERVATIONALLY INFERRED].
The BAO method remains the most robust and least model-dependent
geometric probe of cosmic expansion.

## 23. Bibliography

### Books and reviews
- Dodelson, S., & Schmidt, F. 2020, *Modern Cosmology* (Academic
  Press).
- Eisenstein, D. J. 2014, "Baryon acoustic oscillations," in
  *The Universe in the Light of Modern Cosmology*.
- Percival, W. J., & White, M. 2009, MNRAS 393, 297 (BAO review).

### Original papers
- Silk, J. 1968, ApJ 151, 459 (Silk damping).
- Eisenstein, D. J., & Hu, W. 1998, ApJ 496, 605 (BAO theory).
- Eisenstein, D. J., et al. 2005, ApJ 633, 560 (SDSS BAO detection).
- Cole, S., et al. 2005, MNRAS 362, 505 (2dFGRS BAO detection).
- Anderson, L., et al. 2014, MNRAS 441, 24 (BOSS BAO).
- Alam, S., et al. 2017, MNRAS 470, 2617 (eBOSS BAO).
- Planck Collaboration 2018, A&A 641, A6.
- DES Collaboration 2018, PRL 121, 031301 (DES BAO).
- DESI Collaboration 2024, arXiv:2404.03000 (DESI BAO).

### Catalogues / data releases
- SDSS DR17; 2dFGRS; BOSS; eBOSS; DES Y3; KiDS-1000; HSC Y3;
  Planck 2018; DESI.

## 24. Glossary

- **Baryon acoustic oscillations:** sound waves in the primordial
  photon–baryon plasma imprinted on the matter distribution.
- **Sound horizon:** the distance sound waves traveled before
  recombination, r_s ≈ 150 Mpc.
- **Recombination:** when photons decoupled, z ≈ 1100.
- **Standard ruler:** a known physical scale used to measure
  cosmic distances.
- **Transverse distance:** D_A(z) = r_s / θ_BAO.
- **Line-of-sight distance:** H(z) = c / (Δz_BAO × r_s).
- **BAO bump:** the ~150 Mpc feature in the correlation function.
- **BAO wiggles:** the oscillatory feature in the power spectrum.
- **Silk damping:** diffusion damping of small-scale perturbations.
- **Reconstruction:** algorithms that sharpen the BAO feature.

## 25. Equation and Symbol Index

- r_s = ∫₀^{t_rec} c_s dt — sound horizon.
- c_s = c/√(3(1+R)) — sound speed.
- R = 3ρ_b/4ρ_γ — baryon-to-photon ratio.
- ξ(r) = ξ_smooth(r)[1 + A_BAO exp(−(r−r_s)²/2σ²)] — BAO correlation.
- P(k) = P_smooth(k)[1 + A_BAO(k) sin(kr_s + φ)] — BAO power.
- D_A(z) = r_s / θ_BAO — transverse distance.
- H(z) = c / (Δz_BAO × r_s) — line-of-sight distance.
- r_s ≈ 147 Mpc — Planck 2018 sound horizon.
- A_BAO ~ 0.01 — BAO amplitude.
- σ ~ 10–20 Mpc — BAO width.

## 26. Suggested Further Study

- Dodelson & Schmidt, *Modern Cosmology*.
- Eisenstein (2014) for the BAO review.
- Percival & White (2009) for the BAO review.
- Eisenstein et al. (2005) for the first detection.
- DESI and Euclid documentation for upcoming surveys.
- Springel et al. (2005) and Vogelsberger et al. (2014) for
  simulations.

