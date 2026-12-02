---
domain_id: AA-21-375
title: Relativistic Cosmology
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-relativistic-astro
evidence_labels: [MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/21_RELATIVISTIC_ASTROPHYSICS/relativistic_cosmology.md
document_type: document
last_reviewed: 2026-11-24
---

# Relativistic Cosmology

## Abstract

Relativistic cosmology is the application of general relativity to the
universe as a whole — the study of the large-scale structure, expansion,
and geometry of spacetime on cosmological scales. This treatise covers
the Friedmann–Lemaître–Robertson–Walker (FLRW) metric, the Friedmann
equations governing cosmic expansion, the cosmological distance measures
(comoving, luminosity, angular-diameter), the cosmic microwave background
(CMB), big-bang nucleosynthesis (BBN), large-scale structure formation,
inflation, dark energy, and the current concordance model (ΛCDM). It
also addresses the Hubble tension (discrepancy between early- and
late-universe H₀ measurements), the S₈ tension (structure-growth
amplitude), and the role of gravitational waves as standard sirens. Real
equations are derived with dimensional analysis and worked numerical
examples; evidence labels distinguish well-established physics
(FLRW metric, CMB, BBN) from contested results (dark energy nature,
tensions) and speculative ideas (modified gravity, exotic dark energy).

**Keywords:** relativistic cosmology, FLRW metric, Friedmann equations,
Hubble constant, dark energy, cosmological constant, inflation, CMB,
big-bang nucleosynthesis, large-scale structure, ΛCDM, Hubble tension,
standard sirens, gravitational waves

## 1. Definition and Scope

Relativistic cosmology applies Einstein's field equations to the
universe on the largest scales, assuming the cosmological principle:
the universe is homogeneous and isotropic on scales ≳ 100 Mpc. This
leads to the FLRW metric and the Friedmann equations, which describe
the expansion history of the universe. This treatise covers the
mathematical framework (FLRW metric, Friedmann equations, distance
measures), the physical components (matter, radiation, dark energy,
curvature), the observational probes (CMB, supernovae, baryon acoustic
oscillations, weak lensing, gravitational waves), and the current
standard model (ΛCDM) and its tensions.

It does not cover the detailed physics of structure formation (19_
LARGE_SCALE_STRUCTURE), galaxy formation (18_GALAXIES), or the
particle-physics candidates for dark matter and dark energy (22_DARK_
MATTER_AND_DARK_ENERGY); it focuses on the relativistic framework and
its observational tests. Gravitational-wave cosmology (standard
sirens) is covered in 374_GRAVITATIONAL_RADIATION; this treatise
treats its cosmological applications.

## 2. Historical Origins

- **1915** — Einstein publishes general relativity; the field equations
  admit cosmological solutions.
- **1917** — Einstein introduces the cosmological constant Λ to allow
  a static universe; later abandoned when Hubble discovers expansion.
- **1922** — Alexander Friedmann derives the first expanding-universe
  solution (without Λ).
- **1927** — Georges Lemaître independently derives the expanding
  solution and proposes the "primeval atom" (big bang).
- **1929** — Edwin Hubble discovers the redshift–distance relation,
  establishing cosmic expansion.
- **1948** — George Gamow, Ralph Alpher, and Robert Herman predict
  the cosmic microwave background (CMB) at ~5 K.
- **1965** — Penzias & Wilson discover the CMB at 2.725 K, confirming
  the big-bang theory.
- **1980** — Alan Guth proposes inflation to solve the horizon and
  flatness problems.
- **1998** — Riess et al. and Perlmutter et al. discover the
  accelerating expansion of the universe (dark energy); Nobel Prize
  2011.
- **2000s–present** — WMAP and Planck measure CMB anisotropies;
  SDSS maps large-scale structure; precision cosmology era.
- **2015–present** — LIGO detects gravitational waves; standard sirens
  become a new cosmological probe.

## 3. Development of Scientific Understanding

The development of relativistic cosmology proceeded in stages:

1. **Einstein's static universe (1917)** — Einstein adds Λ to allow a
   static solution; unstable but historically important.

2. **Friedmann–Lemaître expanding universe (1922–1927)** — the first
   dynamic solutions; Lemaître proposes the primeval atom.

3. **Hubble's discovery (1929)** — establishes cosmic expansion;
   the universe is not static.

4. **Big-bang nucleosynthesis (1948–present)** — predicts light-element
   abundances; confirmed by observations.

5. **CMB discovery (1965)** — confirms the hot big bang; the universe
   was once hot and dense.

6. **Inflation (1980–present)** — solves horizon and flatness problems;
   predicts nearly scale-invariant perturbations.

7. **ΛCDM concordance (1998–present)** — dark energy + cold dark
   matter; fits all major observations.

8. **Precision cosmology (2000s–present)** — Planck, SDSS, DES, LSST;
   tensions emerge (H₀, S₈).

9. **Multimessenger cosmology (2017–present)** — gravitational-wave
   standard sirens; independent H₀ measurement.

## 4. Fundamental Physical Principles

### 4.1 The cosmological principle

The cosmological principle states that the universe is homogeneous
(same everywhere) and isotropic (same in all directions) on scales
≳ 100 Mpc. This is an approximation — the universe is clearly
inhomogeneous on smaller scales (galaxies, clusters, voids) — but it
holds remarkably well on the largest scales, as evidenced by the
uniformity of the CMB and the large-scale distribution of galaxies.

### 4.2 The FLRW metric

The FLRW metric describes a homogeneous, isotropic, expanding
universe:

    ds² = −c²dt² + a(t)² [ dr²/(1 − kr²) + r²(dθ² + sin²θ dφ²) ]       (1)

where:
- a(t) is the scale factor (dimensionless, normalized to a(t₀) = 1
  today)
- k is the curvature parameter (k = 0 flat, k = +1 closed, k = −1
  open)
- r is the comoving radial coordinate
- t is cosmic time

The scale factor a(t) describes the expansion: physical distances are
a(t) times comoving distances. The expansion rate is the Hubble
parameter:

    H(t) = (1/a) da/dt                                                       (2)

### 4.3 The Friedmann equations

Einstein's field equations applied to the FLRW metric give the
Friedmann equations:

    H² = (8πG/3) ρ − (kc²)/(a²) + (Λc²)/3                                   (3)

    d²a/dt² / a = −(4πG/3)(ρ + 3p/c²) + (Λc²)/3                             (4)

where ρ is the total energy density, p is the pressure, and Λ is the
cosmological constant. The first equation is the Friedmann constraint;
the second is the acceleration equation. Combining them gives the
continuity equation:

    dρ/dt + 3H(ρ + p/c²) = 0                                                (5)

For a perfect fluid with equation of state p = wρc² (w constant),
the solution is ρ ∝ a^{−3(1+w)}:

- Matter (w = 0): ρ_m ∝ a^{−3}
- Radiation (w = 1/3): ρ_r ∝ a^{−4}
- Cosmological constant (w = −1): ρ_Λ = constant

### 4.4 Cosmological parameters

The Friedmann equation can be written in terms of density parameters:

    H²/H₀² = Ω_r a^{−4} + Ω_m a^{−3} + Ω_k a^{−2} + Ω_Λ                (6)

where:
- Ω_r = ρ_r/ρ_crit (radiation)
- Ω_m = ρ_m/ρ_crit (matter, including dark matter)
- Ω_k = −kc²/(a²H²) (curvature)
- Ω_Λ = Λc²/(3H²) (dark energy)
- ρ_crit = 3H₀²/(8πG) (critical density)

The constraint Ω_r + Ω_m + Ω_k + Ω_Λ = 1 must be satisfied today.

Current best-fit values (Planck 2018 + other probes):
- H₀ = 67.4 ± 0.5 km/s/Mpc (Planck CMB)
- Ω_m = 0.315 ± 0.007
- Ω_Λ = 0.685 ± 0.007
- Ω_k ≈ 0.001 ± 0.002 (consistent with flat)

### 4.5 Cosmological distances

There are three distinct distance measures in cosmology:

- **Comoving distance**: d_C = ∫_0^z c dz'/H(z') — the distance
  today between two objects that were separated by this comoving
  distance.

- **Luminosity distance**: d_L = (1+z) d_C — the distance inferred
  from the observed flux: F = L/(4π d_L²).

- **Angular-diameter distance**: d_A = d_C/(1+z) — the distance
  inferred from the observed angular size: θ = s/d_A.

These satisfy the Etherington relation: d_L = (1+z)² d_A.

## 5. Mathematical Foundations

### 5.1 The Friedmann equation in terms of redshift

Using dz = −(1+z) da/a (since 1+z = a(t₀)/a(t) = 1/a(t) for a(t₀)=1),
the Friedmann equation becomes

    H(z) = H₀ √[Ω_r(1+z)⁴ + Ω_m(1+z)³ + Ω_k(1+z)² + Ω_Λ]              (7)

The comoving distance to redshift z is

    d_C(z) = c ∫_0^z dz'/H(z') = (c/H₀) ∫_0^z dz'/E(z')                (8)

where E(z) = H(z)/H₀.

### 5.2 The luminosity distance and standard candles

For Type Ia supernovae (standard candles), the distance modulus is

    μ = 5 log₁₀(d_L/10 pc) = m − M                                  (9)

where m is the apparent magnitude and M is the absolute magnitude.
The luminosity distance is d_L = (1+z) d_C. The discovery of the
accelerating expansion came from measuring μ(z) for high-redshift
supernovae and finding them fainter (farther) than expected in a
matter-only universe.

### 5.3 The angular-diameter distance and standard rulers

For baryon acoustic oscillations (BAO) — a standard ruler of ~150 Mpc
comoving — the angular-diameter distance is measured from the angular
separation of the BAO feature in galaxy clustering. The angular-
diameter distance is d_A = d_C/(1+z). The BAO feature is seen in the
radial direction (redshift-space) and transverse direction (angular),
providing both H(z) and d_A(z).

### 5.4 Worked numerical examples

**Example 1 — Hubble time.** The Hubble time is

    t_H = 1/H₀ = 1/(67.4 km/s/Mpc) = 1/(67.4 × 10³ m/s / 3.086×10²² m)
        = 1/(2.18×10⁻¹⁸ s⁻¹) = 4.58×10¹⁷ s ≈ 14.5 Gyr                (10)

The age of the universe is ~13.8 Gyr, slightly less than t_H because
matter and dark energy affect the expansion history.

**Example 2 — Comoving distance to z = 1.** For a flat ΛCDM universe
with Ω_m = 0.315, Ω_Λ = 0.685:

    d_C = (c/H₀) ∫_0^1 dz'/E(z')
        = (299792.458/67.4) Mpc ∫_0^1 dz'/√(0.315(1+z')³ + 0.685)
        ≈ 4448 Mpc × ∫_0^1 dz'/√(0.315(1+z')³ + 0.685)

Numerically, the integral is ~0.78, so d_C ≈ 3470 Mpc ≈ 3.5 Gpc.
The luminosity distance is d_L = (1+z)d_C = 2 × 3.5 = 7.0 Gpc.

**Example 3 — Angular-diameter distance to z = 1.** d_A = d_C/(1+z)
= 3.5/2 = 1.75 Gpc. A galaxy of physical size 10 kpc at z = 1 would
have angular size θ = 10 kpc/1.75 Gpc ≈ 0.0033 rad ≈ 0.19° ≈ 11 arcmin.

## 6. Physical Mechanisms and Components

### 6.1 Matter (baryons + dark matter)

- **Baryonic matter** — protons, neutrons, electrons; Ω_b ≈ 0.05.
  Constrained by BBN and CMB.
- **Cold dark matter (CDM)** — non-baryonic, collisionless, cold
  (non-relativistic at matter-radiation equality); Ω_cdm ≈ 0.26.
  Constrained by CMB, galaxy clustering, weak lensing.
- **Total matter** — Ω_m = Ω_b + Ω_cdm ≈ 0.315.

### 6.2 Radiation

- **Photons** — CMB photons; Ω_γ ≈ 5×10⁻⁵.
- **Neutrinos** — cosmic neutrino background; Ω_ν ≈ 0.001–0.01
  (depends on neutrino masses).
- **Total radiation** — Ω_r ≈ 9×10⁻⁵ (dominated by photons + neutrinos
  at early times; photons dominate today).

### 6.3 Dark energy

- **Cosmological constant (Λ)** — w = −1 exactly; constant density;
  Ω_Λ ≈ 0.685. The simplest explanation but suffers from the
  "cosmological constant problem" (why is ρ_Λ so small?).
- **Dynamical dark energy** — scalar field (quintessence) with w ≠ −1
  and possibly w(z) varying; constrained by observations to be close
  to −1.
- **Modified gravity** — modifications to Einstein's equations that
  mimic dark energy; constrained by multiple probes.

### 6.4 Curvature (detailed)

The curvature parameter k determines the global geometry:
- **Flat (k = 0)** — Euclidean geometry; parallel lines stay parallel;
  Ω_k = 0. Favored by CMB and BAO.
- **Closed (k = +1)** — spherical geometry; parallel lines converge;
  Ω_k > 0.
- **Open (k = −1)** — hyperbolic geometry; parallel lines diverge;
  Ω_k < 0.

The curvature density parameter is Ω_k = −kc²/(a²H²). Current
constraints: Ω_k = 0.001 ± 0.002 (Planck + BAO + SNe) — consistent
with flat. Inflation predicts Ω_k ≈ 0 to exponential precision;
any deviation would signal either incomplete inflation or new
physics (CONTESTED; the universe appears flat but exact flatness
is not proven).

### 6.5 The cosmological constant problem

The observed dark-energy density ρ_Λ ≈ 10⁻⁴⁷ GeV⁴ is ~10¹²⁰ times
smaller than the naive quantum-field-theory prediction (the
vacuum energy of quantum fields). This "cosmological constant
problem" is one of the deepest mysteries in physics. Possible
resolutions include: (i) a symmetry that sets Λ = 0 and a small
breaking; (ii) anthropic selection (multiverse); (iii) modified
gravity that mimics Λ; (iv) unknown physics (SPECULATIVE;
UNKNOWN).

## 7. Observational Probes

### 7.1 Cosmic microwave background (CMB)

- **Temperature** — T_CMB = 2.7255 ± 0.0006 K (Fixsen 2009);
  blackbody spectrum to ~50 ppm precision (COBE/FIRAS).
- **Anisotropies** — temperature fluctuations ΔT/T ~ 10⁻⁵ on degree
  scales; acoustic peaks in the power spectrum constrain Ω_m, Ω_Λ,
  H₀, Ω_b.
- **Polarization** — E-mode polarization detected; B-mode search for
  inflationary gravitational waves ongoing.
- **Experiments** — COBE, WMAP, Planck; future: CMB-S4, LiteBIRD.

### 7.2 Type Ia supernovae

- **Standard candles** — peak luminosity calibrated by light-curve
  shape; measure d_L(z).
- **Discovery of acceleration** — high-z SNe are fainter than
  expected; evidence for dark energy (1998).
- **Surveys** — SDSS, SNLS, Pantheon, DES, LSST; ~2000+ SNe Ia.

### 7.3 Baryon acoustic oscillations (BAO)

- **Standard ruler** — ~150 Mpc comoving scale imprinted by sound
  waves in the early universe; seen in galaxy clustering.
- **Measurements** — SDSS, 2dFGRS, BOSS, eBOSS; H(z) and d_A(z).

### 7.4 Weak gravitational lensing

- **Cosmic shear** — distortion of galaxy shapes by intervening
  matter; constrains Ω_m and σ₈ (structure-growth amplitude).
- **Surveys** — DES, KiDS, HSC, LSST; S₈ tension emerges.

### 7.5 Gravitational waves

- **Standard sirens** — binary mergers with EM counterparts give
  d_L directly from waveform + redshift from EM; independent H₀
  measurement.
- **GW170817** — H₀ = 70⁺¹²₋₈ km/s/Mpc; consistent with both Planck
  and SH0ES but not precise enough to discriminate.

## 8. Classification Systems

### 8.1 By epoch

- **Inflation** — t ~ 10⁻³⁶–10⁻³² s; exponential expansion; seeds
  perturbations.
- **Radiation era** — t ~ 10⁻³² s–50,000 yr; ρ_r dominates.
- **Matter era** — t ~ 50,000 yr–9 Gyr; ρ_m dominates.
- **Dark-energy era** — t ~ 9 Gyr–present; ρ_Λ dominates; acceleration.

### 8.2 By component

- **Baryons** — ordinary matter; Ω_b ≈ 0.05.
- **Cold dark matter** — Ω_cdm ≈ 0.26.
- **Radiation** — photons + neutrinos; Ω_r ≈ 9×10⁻⁵.
- **Dark energy** — Λ or dynamical field; Ω_Λ ≈ 0.685.
- **Curvature** — Ω_k ≈ 0.

### 8.3 By probe

- **CMB** — early universe; Ω_m, Ω_Λ, H₀, Ω_b, n_s.
- **SNe Ia** — late universe; dark energy, H₀.
- **BAO** — intermediate; H(z), d_A(z).
- **Weak lensing** — structure growth; Ω_m, σ₈.
- **Gravitational waves** — standard sirens; H₀, dark energy.

## 9. Important Discoveries

- **Hubble's law** (1929) — cosmic expansion; d ∝ v/H₀.
- **CMB discovery** (1965) — hot big bang confirmed.
- **BBN light elements** (1948–present) — helium-4, deuterium,
  lithium-7 abundances match predictions.
- **Inflation** (1980–present) — solves horizon and flatness problems;
  predicts nearly scale-invariant perturbations.
- **Dark energy** (1998) — accelerating expansion; Nobel Prize 2011.
- **Hubble tension** (2010s–present) — H₀ discrepancy between early
  (Planck: 67.4) and late (SH0ES: 73.0) universe; CONTESTED.
- **S₈ tension** — structure-growth amplitude lower than predicted;
  CONTESTED.
- **Pulsar timing background** (2023) — possible nHz gravitational-
  wave background; PRELIMINARY.

## 10. Major Scientific Contributors

- **Albert Einstein** — field equations, cosmological constant.
- **Alexander Friedmann** — expanding-universe solution.
- **Georges Lemaître** — primeval atom, Hubble-law interpretation.
- **Edwin Hubble** — cosmic expansion discovery.
- **Arno Penzias & Robert Wilson** — CMB discovery; Nobel Prize 1978.
- **Alan Guth** — inflation theory.
- **Andrei Linde** — chaotic inflation, eternal inflation.
- **Saul Perlmutter, Brian Schmidt, Adam Riess** — dark energy
  discovery; Nobel Prize 2011.
- **Jean-Loup Puget, Uros Seljak** — CMB anisotropy theory.
- **David Spergel, Lyman Page** — WMAP/Planck analysis.

## 11. Important Objects and Systems

- **Planck satellite** — CMB anisotropies; precision cosmology.
- **WMAP** — CMB anisotropies; first-year precision cosmology.
- **SDSS** — galaxy redshift survey; BAO, large-scale structure.
- **DES** — dark energy survey; SNe Ia, weak lensing, clusters.
- **LSST/Rubin Observatory** — legacy survey of space and time;
  will map billions of galaxies.
- **LIGO/Virgo/KAGRA** — gravitational-wave detectors; standard
  sirens.
- **NANOGrav/EPTA/PPTA/CPTA** — pulsar timing arrays; nHz background.

## 12. Representative Case Studies

### 12.1 The accelerating universe (1998)

Two teams — the Supernova Cosmology Project (Perlmutter et al.)
and the High-z Supernova Search Team (Riess et al., Schmidt et al.)
— independently discovered that high-redshift Type Ia supernovae
are fainter than expected in a matter-only universe. This implies
the expansion is accelerating, driven by dark energy with w ≈ −1.
The discovery was confirmed by subsequent surveys (SDSS, SNLS,
Pantheon) and earned the 2011 Nobel Prize. The evidence is
MULTI-OBSERVATION SUPPORTED; the nature of dark energy remains
UNKNOWN.

### 12.2 The Hubble tension

The Hubble constant H₀ is measured by two independent methods:
- **Early universe** (Planck CMB): H₀ = 67.4 ± 0.5 km/s/Mpc
- **Late universe** (SH0ES Cepheids + SNe Ia): H₀ = 73.0 ± 1.0 km/s/Mpc

The ~5σ discrepancy persists across multiple probes. Possible
explanations: (i) new physics (early dark energy, modified gravity,
new particles); (ii) systematic errors in one or both methods;
(iii) unknown astrophysics (Cepheid calibration, SNe Ia evolution).
The tension is CONTESTED — it may signal new physics or unresolved
systematics. Gravitational-wave standard sirens provide an
independent check.

### 12.3 GW170817: the first standard siren

GW170817 provided the first gravitational-wave standard-siren
measurement of H₀. The gravitational waves gave d_L = 40 ± 4 Mpc;
the electromagnetic counterpart (AT2017gfo) gave z = 0.0098 ±
0.0003. Combining gives H₀ = 70⁺¹²₋₈ km/s/Mpc — consistent with both
Planck and SH0ES but not precise enough to discriminate. Future
events with better distance measurements and more counterparts will
sharpen this constraint.

## 13. Current Research Frontiers

- **Hubble tension** — is it new physics or systematics? Multiple
  probes (Cepheids, TRGB, Miras, gravitational waves) are being
  pursued.
- **S₈ tension** — structure-growth amplitude lower than predicted;
  weak-lensing surveys (DES, KiDS, HSC) see the discrepancy.
- **Dark energy nature** — is it a cosmological constant, a scalar
  field, or modified gravity? DESI and future surveys will constrain
  w(z).
- **Inflation** — what is the inflationary potential? B-mode
  polarization search for gravitational waves.
- **Gravitational-wave cosmology** — standard sirens, stochastic
  background, modified gravity tests.
- **Primordial black holes** — could they contribute to dark matter?
  Could they explain some LIGO events?

## 14. Competing Theories and Uncertainties

- **Λ vs dynamical dark energy** — is w = −1 exactly, or does it
  evolve? Current data favor w ≈ −1 but cannot rule out evolution.
- **Hubble tension** — new physics vs systematics; unresolved.
- **S₈ tension** — baryonic feedback vs modified gravity vs
  systematics.
- **Inflation** — single-field vs multi-field; what is the potential?
- **Curvature** — is the universe exactly flat, or slightly curved?
  Current constraints allow |Ω_k| ≲ 0.005.

## 15. Unsolved Problems

1. What is the nature of dark energy (Λ, scalar field, modified
   gravity)?
2. Is the Hubble tension real, and if so, what causes it?
3. Is the S₈ tension real, and if so, what causes it?
4. What is the inflationary potential, and can we detect its
   gravitational-wave signature?
5. What is the curvature of the universe?
6. Are there primordial black holes, and do they contribute to dark
   matter?
7. What is the nature of dark matter (WIMPs, axions, primordial
   black holes, other)?
8. Can gravitational-wave standard sirens resolve the Hubble
   tension?

## 16. Interdisciplinary Relationships

- **General relativity** (05_PHYSICAL_FOUNDATIONS) — Einstein's
  equations, FLRW metric.
- **Particle physics** (23_PARTICLE_ASTROPHYSICS) — dark matter,
  dark energy candidates, neutrinos.
- **Gravitational waves** (374) — standard sirens, stochastic
  background.
- **Large-scale structure** (19_LARGE_SCALE_STRUCTURE) — galaxy
  clustering, BAO, weak lensing.
- **High-energy astrophysics** — early universe, phase transitions.
- **Observational astronomy** (07_OBSERVATIONAL_ASTRONOMY) — CMB,
  supernovae, surveys.

## 17. Future Research Directions

- **DESI** — dark energy spectroscopic instrument; BAO, RSD, H(z).
- **LSST/Rubin Observatory** — will map billions of galaxies; weak
  lensing, SNe Ia, clusters.
- **CMB-S4** — next-generation CMB experiment; B-mode polarization,
  lensing.
- **LISA** — space-based gravitational-wave detector; supermassive
  black-hole mergers, EMRIs.
- **Einstein Telescope & Cosmic Explorer** — third-generation
  ground-based detectors; standard sirens, stochastic background.
- **Multi-messenger astronomy** — coordinated GW + EM + neutrino
  observations.

## 18. Comprehensive Synthesis

Relativistic cosmology applies general relativity to the universe as
a whole, describing its expansion, geometry, and contents through
the FLRW metric and Friedmann equations. The concordance ΛCDM model
— ~5% baryons, ~26% cold dark matter, ~69% dark energy, ~0% curvature
— fits all major observations: CMB anisotropies, Type Ia supernovae,
BAO, and weak lensing. The universe is ~13.8 Gyr old, H₀ ~ 67–73
km/s/Mpc (depending on method), and currently accelerating. The
field faces two major tensions: the Hubble tension (H₀ discrepancy
between early and late universe) and the S₈ tension (structure-growth
amplitude). These may signal new physics or unresolved systematics.
Gravitational-wave standard sirens provide an independent H₀
measurement, and future detectors (LISA, Einstein Telescope, Cosmic
Explorer) will sharpen cosmological constraints. The ultimate goal
is to understand the nature of dark energy, dark matter, and the
initial conditions of the universe — questions that may require
physics beyond the Standard Model and general relativity.

## Appendix A — Depth expansion (2026-11-24, agent: devin-depth-expansion-21-final)

### A.1 Horizon distances

The comoving particle horizon — the maximum distance light could
have traveled since the Big Bang — is

    d_H = c ∫_0^{t_0} dt/a(t) = (c/H_0) ∫_0^∞ dz/E(z),

which in a matter-dominated universe reduces to
d_H = (2c/H_0)(1 − 1/√(1+z)). Numerically, for
H_0 = 67.4 km/s/Mpc and Ω_m = 0.315, Ω_Λ = 0.685, the current
particle horizon is ≈ 46.5 Gly (comoving), while the event
horizon ∫_{z=0}^∞ dz/[(1+z)E(z)] converges because Λ drives
eventual de Sitter expansion — meaning observers today can only
receive signals from a finite comoving volume in the far future.
The Hubble radius c/H ≈ 4.4 Gly today is smaller than the
particle horizon because the expansion was slower in the past,
allowing light to have traveled farther than one Hubble radius.

### A.2 Angular-diameter distance and the turnover

The angular-diameter distance d_A = d_C/(1+z) is non-monotonic
in ΛCDM: it peaks near z ≈ 1.6 and declines at higher
redshift. This means objects at z ~ 2–3 can appear larger on
the sky than nearer objects — the angular-diameter–redshift
test, historically one of the first proposed cosmological
diagnostics. The CMB acoustic scale provides a worked example:
the sound horizon at recombination r_s ≈ 147 Mpc subtends
θ_* ≈ r_s/d_A(z_*≈1090) ≈ 0.0104 rad ≈ 0.6°, matching the
observed first acoustic peak position to ~0.1% and providing a
precision geometric probe of the expansion history.

### A.3 Growth of structure

Matter perturbations grow as δ ∝ a during matter domination
(suppressed on small scales by radiation pressure before
recombination, the Meszaros effect) and growth slows once dark
energy dominates. The growth rate f = d ln δ/d ln a ≈ Ω_m(z)^{0.55}
is measured by redshift-space distortions in galaxy surveys;
fσ_8 ≈ 0.45–0.5 at z ≈ 0.5 is consistent with Planck ΛCDM.
Tensions exist between early-universe σ_8 ≈ 0.81 (Planck) and
late-universe weak-lensing/cluster constraints suggesting
σ_8 ≈ 0.76–0.80 — the "S_8 tension" — which may indicate new
physics (e.g., massive neutrinos, interacting dark matter) or
unmodeled baryonic feedback suppressing small-scale power.

### A.4 Baryon acoustic oscillations

Before recombination, photons and baryons formed a coupled
fluid supporting sound waves at c_s ≈ c/√3. The sound horizon
at drag epoch r_s ≈ 147 Mpc imprints a characteristic scale in
the galaxy power spectrum (BAO peak at ~100 h⁻¹ Mpc comoving)
and in the CMB angular power spectrum. Measuring the BAO scale
at multiple redshifts (BOSS, eBOSS, DESI) traces H(z) and
d_A(z) independently of supernovae, and the Alcock–Paczynski
test using anisotropic clustering separates H(z) from d_A(z).
Combined with Type Ia supernovae, BAO data constrain w to
within ~5% of −1.

### A.5 The Hubble tension in detail

Early-universe measurements (Planck CMB + ΛCDM extrapolation)
give H_0 = 67.4 ± 0.5 km/s/Mpc, while the distance ladder
(SH0ES Cepheids + SNe Ia) gives 73.0 ± 1.0 km/s/Mpc — a
>5σ discrepancy. Proposed resolutions include new early-universe
physics (extra relativistic species N_eff, early dark energy,
modified recombination), late-time modifications (phantom dark
energy, decaying dark matter), or unrecognized systematics in
both ladders. Independent probes — strong-lens time delays,
megamaser distances (NGC 4258 anchor), gravitational-wave
standard sirens — increasingly favor the higher value, sharpening
the puzzle.

### A.6 Inflation, reheating, and primordial spectra

Inflation predicts a nearly scale-invariant spectrum of scalar
perturbations with spectral index n_s = 0.9649 ± 0.0042
(Planck 2018), consistent with slow-roll inflation. The
tensor-to-scalar ratio is constrained to r < 0.036 (BICEP/Keck +
Planck), ruling out the simplest monomial potentials at high
energy scales. Reheating converts inflaton energy into standard
particles; the reheating temperature T_reh is bounded below by
big-bang-nucleosynthesis requirements (T_reh ≳ 4 MeV) and
above by the inflationary energy scale, with CMB spectral
features providing indirect constraints on the reheating
history through the number of e-folds.

### A.7 Gravitational-wave standard sirens

Binary neutron-star mergers provide absolute distances from
their gravitational-wave strain, independent of the cosmic
distance ladder. GW170817 yielded H_0 = 70⁺¹²₋₈ km/s/Mpc —
imprecise but cosmology-independent. Future networks (LIGO A+
plus Virgo/KAGRA at design sensitivity, then LISA for
massive-black-hole binaries at z ≲ 10) will measure H_0 to
~1–2% and map dark-energy evolution through the siren redshift
distribution, providing a cross-check of the entire cosmological
model.

### A.8 Numerical check: age and distance scales

For the Planck 2018 parameters the age of the universe is
t_0 ≈ 13.8 Gyr and the comoving distance to z = 1 is
d_C ≈ 3.4 Gly, to z = 2 ≈ 5.3 Gly, and to recombination
(z ≈ 1090) ≈ 14.2 Gly. The conformal time today is
η_0 ≈ 46.4 Gyr-equivalent units, of which recombination
contributes η_* ≈ 280 Mpc — the acoustic scale's origin.
These numbers fix the geometric calibration used by every
distance-dependent observable in modern cosmology.
## 19. Bibliography

### Books

- **Ryden, B. (2017)** — *Introduction to Cosmology* (Cambridge
  University Press), 2nd ed.
- **Dodelson, S. (2020)** — *Modern Cosmology* (Academic Press), 2nd
  ed.
- **Weinberg, S. (2008)** — *Cosmology* (Oxford University Press).

### Review articles

- **Planck Collaboration (2020)** — "Planck 2018 results. VI.
  Cosmological parameters," *Astronomy & Astrophysics*, 641, A6.
- **Abbott, T.M.C. et al. (2019)** — "Dark Energy Survey year 1
  results: cosmological constraints from galaxy clustering and
  weak lensing," *Phys. Rev. D*, 100, 023541.
- **Riess, A.G. et al. (2022)** — "A comprehensive measurement of
  the local value of the Hubble constant with 1 km/s/Mpc uncertainty
  from the Hubble Space Telescope and the SH0ES Team," *ApJ*, 934, L7.
- **Verde, L., Treu, T., & Riess, A.G. (2019)** — "Tensions between
  the early and late Universe," *Nature Astronomy*, 3, 891.
- **Kamionkowski, M. & Kovetz, E.D. (2016)** — "The quest for
  B-modes from inflationary gravitational waves," *Ann. Rev.
  Astron. Astrophys.*, 54, 227.

### Original papers

- **Friedmann, A. (1922)** — "Über die Krümmung des Raumes,"
  *Z. Phys.*, 10, 377.
- **Lemaître, G. (1927)** — "Un Univers homogène de masse constante
  et de rayon croissant rendant compte de la vitesse radiale des
  nébuleuses extra-galactiques," *Ann. Soc. Sci. Bruxelles*, 47, 49.
- **Hubble, E. (1929)** — "A relation between distance and radial
  velocity among extra-galactic nebulae," *Proc. Natl. Acad. Sci.,
  15, 168.
- **Penzias, A. & Wilson, R. (1965)** — "A measurement of excess
  antenna temperature at 4080 Mc/s," *Astrophys. J.*, 142, 419.
- **Riess, A.G. et al. (1998)** — "Observational evidence from
  supernovae for an accelerating universe and a cosmological
  constant," *Astron. J.*, 116, 1009.
- **Perlmutter, S. et al. (1999)** — "Measurements of Ω and Λ from
  42 high-redshift supernovae," *Astrophys. J.*, 517, 565.
- **Guth, A. (1981)** — "Inflationary universe: a possible solution
  to the horizon and flatness problems," *Phys. Rev. D*, 23, 347.

### Catalogues/data

- **Planck 2018 data release** — https://pla.esac.esa.int.
- **DES Year 3** — https://des.ncsa.illinois.edu.
- **Pantheon+ supernova catalogue** — https://github.com/PantheonPlusSH0ES.
- **GWTC-3** — gravitational-wave event catalogue.

## 20. Glossary

- **Baryon acoustic oscillations (BAO)** — ~150 Mpc standard ruler
  imprinted by sound waves in the early universe.
- **Cold dark matter (CDM)** — non-baryonic, collisionless, cold
  matter; ~26% of the universe.
- **Comoving distance** — distance today between objects that were
  separated by this comoving distance; d_C = ∫c dz/H(z).
- **Cosmological constant (Λ)** — constant energy density with w = −1;
  the simplest dark-energy model.
- **Cosmological principle** — universe is homogeneous and isotropic
  on large scales.
- **Dark energy** — component driving the accelerating expansion;
  ~69% of the universe.
- **FLRW metric** — Friedmann–Lemaître–Robertson–Walker metric;
  describes homogeneous, isotropic, expanding universe.
- **Friedmann equations** — equations governing cosmic expansion.
- **Hubble constant (H₀)** — current expansion rate; ~67–73 km/s/Mpc.
- **Hubble tension** — discrepancy between early- and late-universe
  H₀ measurements.
- **Inflation** — exponential expansion in the early universe;
  solves horizon and flatness problems.
- **Luminosity distance** — distance inferred from observed flux;
  d_L = (1+z)d_C.
- **ΛCDM** — concordance model: cosmological constant + cold dark
  matter.
- **Standard siren** — gravitational-wave source with independently
  measurable distance and redshift.

## 21. Equation and Symbol Index

| Eq. | Expression | Symbols |
|-----|-----------|---------|
| 1 | ds² = −c²dt² + a²[dr²/(1−kr²) + r²dΩ²] | FLRW metric; a scale factor, k curvature |
| 2 | H = (1/a)da/dt | Hubble parameter |
| 3 | H² = (8πG/3)ρ − kc²/a² + Λc²/3 | Friedmann constraint |
| 4 | ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3 | acceleration equation |
| 5 | dρ/dt + 3H(ρ + p/c²) = 0 | continuity equation |
| 6 | H²/H₀² = Ω_r a^{−4} + Ω_m a^{−3} + Ω_k a^{−2} + Ω_Λ | Friedmann in density parameters |
| 7 | H(z) = H₀√[Ω_r(1+z)⁴ + Ω_m(1+z)³ + Ω_k(1+z)² + Ω_Λ] | Hubble parameter vs redshift |
| 8 | d_C = (c/H₀)∫₀^z dz'/E(z') | comoving distance |
| 9 | μ = 5log₁₀(d_L/10pc) = m − M | distance modulus |
| 10 | t_H = 1/H₀ | Hubble time |

## 22. Suggested Further Study

- Read Ryden (2017) or Dodelson (2020) for comprehensive cosmology.
- Study the Planck 2018 results papers for precision parameters.
- Analyze public supernova data (Pantheon+) with cosmological
  inference codes.
- Review the Hubble tension literature (Verde et al. 2019) for
  current status.
- Explore gravitational-wave standard-siren methods with LIGO data.

---

