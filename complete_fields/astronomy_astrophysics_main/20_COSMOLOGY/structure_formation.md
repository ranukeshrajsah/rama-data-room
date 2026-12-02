---
domain_id: AA-20-353
title: Structure Formation
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/structure_formation.md
document_type: document
last_reviewed: 2026-11-24
---

# 353. Structure Formation

## Abstract

Structure formation is the gravitational amplification of tiny
primordial density fluctuations — seeded by quantum fluctuations
during inflation and measured in the CMB — into the cosmic web of
galaxies, clusters, filaments, and voids observed today. It is
described by the theory of gravitational instability: in an expanding
universe, overdense regions attract matter faster than the Hubble
flow can disperse it, collapsing into bound objects once they enter
the horizon. This treatise covers the linear theory of perturbation
growth (Jeans instability, the growing mode δ ∝ D(t)), the
Press–Schechter excursion-set formalism and halo mass functions,
numerical N-body simulations (Millennium, IllustrisTNG, FLAMINGO),
the role of dark matter and baryons, redshift-space distortions, and
the observed large-scale structure statistics (correlation functions,
power spectrum, BAO, cosmic web morphology). Evidence labels follow
corpus standards; several details (small-scale power, feedback,
σ8 normalization) remain actively debated.

## Keywords

structure formation, gravitational instability, linear perturbation
theory, halo mass function, Press-Schechter, excursion set, N-body
simulation, cosmic web, redshift-space distortions, baryon acoustic
oscillations, halo model, feedback

---

## 1. Definition and Scope

**Structure formation** is the process by which the nearly uniform
early universe (density fluctuations δρ/ρ ~ 10⁻⁵ at recombination,
seen in the CMB) evolved into the highly structured universe of
today — galaxies, groups, clusters, superclusters, filaments, walls,
and voids spanning ~10–10³ Mpc. The growth is driven by gravity
(dark matter providing the dominant scaffolding, baryons falling into
the potential wells), opposed by pressure, and regulated by cosmic
expansion and feedback processes.

Scope: the physics of gravitational instability from linear to
nonlinear regimes; the statistical description of the density field;
halo formation theory; simulations; observational tracers; current
tensions between predicted and measured clustering amplitude.

## 2. Historical Origins

- **Jeans (1902)**: gravitational instability of a static fluid —
  the Jeans length criterion (later adapted to expanding universes).
- **Lifshitz (1946)**: first relativistic treatment of perturbations
  in an expanding universe.
- **Gunn & Gott (1972), Press & Schechter (1974)**: first quantitative
  model of halo formation (Press–Schechter theory).
- **Peebles, White & Rees (1984)**: "The large-scale structure of the
  universe" — established the hierarchical clustering picture with
  dark matter halos.
- **Zeldovich (1970)**: pancake theory of structure formation.
- **Bond, Cole, Efstathiou & Kaiser (1991)**: peaks formalism.
- **Springel et al. (2005)**: Millennium Simulation — first billion-
  particle cosmological N-body run matching observations.
- **Planck (2013–2018)**: precise measurement of initial conditions
  (A_s, n_s) that feed structure-formation models.

## 3. Initial Conditions

### 3.1 The primordial power spectrum

Inflation predicts a nearly scale-invariant power spectrum of
curvature perturbations, parameterized as

    P_R(k) = A_s (k/k_*)^{n_s − 1}

with A_s ≈ 2.1 × 10⁻⁹, n_s ≈ 0.9649 (Planck 2018). The matter power
spectrum today is related by a transfer function T(k) that encodes
the processing of modes through radiation domination, matter–radiation
equality, and baryon acoustic oscillations:

    P_m(k) ∝ k^{n_s} T(k)².

The transfer function suppresses power on small scales (below the
Silk damping scale and the horizon scale at matter–radiation
equality), producing the characteristic turnover of P_m(k) at
k_eq ≈ 0.01 Mpc⁻¹.

### 3.2 Linear growth

Before perturbations become nonlinear (δ ≳ 1), density
perturbations grow linearly. In an Einstein–de Sitter universe,
δ ∝ a(t); in ΛCDM the growing mode D(t) is computed by solving

    D̈ + 2H Ḋ − 4πG ρ_m D = 0,

with D(a=1) = 1 today. Growth is suppressed at late times by dark
energy (the "growth suppression" factor f ≡ d ln D/d ln a ≈ Ω_m^0.55
in ΛCDM).

## 4. Linear Perturbation Theory

### 4.1 The continuity and Euler equations

For a pressureless fluid (dark matter) in an expanding universe, the
linearized perturbation equations in Fourier space are

    δ̇ + θ = 0
    θ̇ + 2Hθ + (k²/a²)Φ = 0
    ∇²Φ = 4πG a² ρ̄ δ   (Poisson equation)

where δ = δρ/ρ̄ is the density contrast, θ = ∇·v is the velocity
divergence, and Φ is the gravitational potential. Combining yields
the second-order growth equation

    δ̈ + 2Hδ̇ − 4πGρ̄_m δ = 0.

The two solutions are the growing mode D_+(t) ∝ a(t) (EdS) and a
decaying mode D_−(t). The growing mode dominates after recombination.

### 4.2 The Jeans instability

For a fluid with pressure, perturbations smaller than the **Jeans
length**

    λ_J = c_s sqrt(π/(Gρ̄))

are stabilized by pressure; larger scales collapse. For dark matter
(c_s ≈ 0), all scales are unstable — the reason cold dark matter
(CDM) is the scaffolding of structure.

### 4.3 The transfer function

The matter power spectrum P_m(k) is the primordial spectrum modulated
by the transfer function T(k), which encodes:
- Mészáros effect: modes entering the horizon during radiation
  domination grow only logarithmically (suppressed power at small
  scales).
- Silk damping: baryon-photon diffusion erases small-scale baryon
  perturbations.
- BAO: acoustic oscillations before recombination leave a
  characteristic scale ~150 Mpc in the matter distribution.

Public codes (CAMB, CLASS) compute T(k) given cosmological parameters.

## 5. Nonlinear Structure Formation

### 5.1 Zel'dovich approximation

Before full collapse, particles move along straight-line trajectories
(the Zel'dovich approximation), predicting pancake-like collapse.
Valid until shell crossing (δ ~ 1).

### 5.2 Spherical collapse

The simplest nonlinear model: a spherical top-hat overdensity
collapses when its linear-theory extrapolated density contrast
reaches the **critical overdensity** δ_c ≈ 1.686 (EdS; slightly
higher in ΛCDM, ~1.686–1.7 depending on Ω_m). This is the basis of
Press–Schechter theory.

### 5.3 Halo formation: Press–Schechter

The fraction of mass in halos above mass M is

    f(>M) = erfc(δ_c / sqrt(2) σ(M))

where σ(M) is the rms density fluctuation smoothed on mass scale M.
The **halo mass function** dn/dM (number density per mass interval)
is derived from this. Press–Schechter underpredicts high-mass halos;
improved fits (Sheth–Tormen, Tinker et al. 2008) match simulations.

### 5.4 Excursion set theory

The Press–Schechter approach is made rigorous by the excursion-set
formalism: a region collapses when the smoothed density field first
crosses the barrier δ_c as the smoothing scale decreases. This gives
the correct factor of 2 and motivates the Sheth–Tormen modification
with a moving barrier accounting for ellipsoidal collapse.

## 6. N-Body Simulations

Structure formation is fundamentally nonlinear; simulations are
essential. Major simulations:

- **Millennium** (Springel et al. 2005): 10¹⁰ particles in a 500 Mpc/h
  box; first simulation to resolve galaxy-mass halos and reproduce
  observed clustering.
- **Millennium-II** (2009): higher resolution, smaller box.
- **Bolshoi/Bolshoi-Planck** (Klypin et al. 2011): ~8 × 10⁹ particles,
  WMAP7/Planck cosmology.
- **IllustrisTNG** (Pillepich et al. 2018): magnetohydrodynamic
  simulation with baryons, ~10¹⁰ resolution elements; reproduces
  galaxy populations, cluster counts, and cosmic web morphology.
- **EAGLE** (Schaye et al. 2015): similar scale, calibrated feedback.
- **FLAMINGO** (Schaye et al. 2023): 10¹⁰–10¹¹ particles with
  subgrid physics; designed to calibrate baryonic effects for weak
  lensing.
- **Quijote**: thousands of simulations for covariance estimation.

These simulations confirm that ΛCDM with Planck parameters reproduces
the observed clustering on scales ≳ 1 Mpc, with baryonic feedback
modifying the small-scale power.

## 7. The Cosmic Web

The nonlinear density field organizes into a characteristic
**cosmic web**: dense knots (clusters), filaments, sheets (walls),
and voids. Quantitative descriptions include:

- **Halo model**: decomposes the matter power spectrum into 1-halo
  (within-halo) and 2-halo (between-halo) terms.
- **Minkowski functionals**: morphological statistics of the density
  field (used in SDSS/BOSS analyses).
- **Tidal tensor / velocity shear**: classification of environments
  (knots, filaments, sheets, voids) by eigenvalues of the tidal field.
- **Void statistics**: void size distribution as a cosmological probe.

## 8. Observational Tracers

- **Galaxy redshift surveys**: SDSS/BOSS/eBOSS, 2dFGRS, 6dFGRS,
  DESI, Euclid (forthcoming), LSST/Rubin. Measure the galaxy power
  spectrum, correlation function, BAO.
- **Weak gravitational lensing**: cosmic shear (KiDS, DES, HSC,
  Euclid forthcoming) probes the matter distribution directly.
- **Redshift-space distortions (RSD)**: peculiar velocities distort
  clustering along the line of sight; measure fσ₈ (growth rate ×
  σ₈).
- **Galaxy clusters**: number counts and mass function (via X-ray,
  SZ, lensing) constrain σ₈ and Ω_m.
- **Lyman-α forest**: absorption in quasar spectra traces the
  intergalactic medium at z ~ 2–6; sensitive to small-scale power.
- **21-cm intensity mapping**: forthcoming probes of high-z
  structure.

## 9. Key Observables and Tensions

### 9.1 σ₈ and S₈

σ₈ is the rms matter fluctuation on 8 Mpc/h scales today; S₈ =
σ₈ sqrt(Ω_m/0.3). Planck CMB gives σ₈ ≈ 0.811, S₈ ≈ 0.834. Weak
lensing and cluster surveys (KiDS-1000, DES-Y3) give S₈ ≈ 0.76–0.78
— the **S₈ tension** (~2–3σ). Possible explanations: baryonic
feedback suppressing small-scale power, systematic effects in weak
lensing, or new physics (CONTESTED).

### 9.2 Baryon acoustic oscillations

The BAO feature at ~150 Mpc (comoving) is a standard ruler measured
in galaxy clustering at multiple redshifts (BOSS, eBOSS, DESI). DESI
2024 results show hints of evolving dark energy (w₀, w_a) at ~2–3σ —
CONTESTED, pending confirmation.

### 9.3 Redshift-space distortions

RSD measure fσ₈(z), testing the growth rate predicted by ΛCDM.
Current data are broadly consistent but with hints of lower growth
at low z (related to S₈ tension).

## 10. Current Research

- **Baryonic feedback**: how AGN and supernova feedback redistribute
  matter on small scales; calibrating with simulations (IllustrisTNG,
  FLAMINGO) and observations.
- **Assembly bias**: halo properties beyond mass affecting clustering.
- **Galaxy–halo connection**: abundance matching, halo occupation
  distribution (HOD), empirical models (UniverseMachine, EMERGE).
- **Primordial non-Gaussianity**: scale-dependent bias could detect
  f_NL ≠ 0 with future surveys.
- **Small-scale crises**: missing satellites, too-big-to-fail, core–
  cusp — small-scale problems of ΛCDM (partially addressed by
  baryonic physics and SIDM).

## 11. Competing Theories and Alternatives

- **Warm dark matter (WDM)**: suppresses small-scale power, reducing
  satellite counts; Lyman-α forest limits m_WDM ≳ 3–5 keV (depending
  on production mechanism).
- **Self-interacting dark matter (SIDM)**: collisions thermalize halo
  cores, addressing core–cusp; constrained by cluster mergers
  (Bullet Cluster, El Gordo).
- **Fuzzy/ultralight dark matter**: wave-like DM with m ~ 10⁻²² eV;
  suppresses small-scale structure; constraints from Lyman-α and
  high-z galaxies.
- **Modified gravity**: f(R), DGP, MOND — alternative explanations for
  structure formation without dark matter; strongly constrained by
  CMB and cluster data.

## 12. Uncertainties and Limitations

- The exact mapping from dark matter halos to observed galaxies is
  empirical; different HOD models give different σ₈ inferences.
- Baryonic effects on the matter power spectrum at k ≳ 1 h/Mpc are
  uncertain at the ~10% level.
- The S₈ tension may be systematic (shear calibration, photometric
  redshifts) or physical — unresolved.
- Small-scale problems of ΛCDM (missing satellites, cores) are
  partially but not fully solved by baryonic physics.
- Assembly bias and environment effects complicate halo-based models.

## 13. Unsolved Problems

- What causes the S₈ tension — systematic or new physics?
- How do baryonic processes precisely modify the matter power
  spectrum at small scales?
- What is the nature of dark matter (cold, warm, self-interacting)?
- How do the first galaxies form (reionization-era structure)?
- Can future surveys detect primordial non-Gaussianity or other
  inflationary signatures in LSS?

## 14. Interdisciplinary Relationships

- **Inflation** (domain 352): provides initial conditions.
- **Dark matter** (domains 350, 22): the dominant clustering agent.
- **Galaxy formation** (domain 18): baryons condense into halos.
- **Cosmological parameters** (domain 356): σ₈, Ω_m from combined fits.
- **Gravitational lensing**: weak lensing probes matter directly.

## 15. Future Directions

- **Euclid** (2024–): weak lensing + spectroscopic galaxy clustering
  over ~15,000 deg².
- **LSST/Rubin Observatory** (2025–): deep wide-field imaging for
  weak lensing and galaxy clustering.
- **DESI** (2024–): BAO and RSD to z ~ 1.6, dark energy constraints.
- **CMB-S4**: lensing of CMB by LSS; cross-correlations.
- **21-cm cosmology**: intensity mapping and reionization-era
  structure.
- **Higher-order statistics**: bispectrum, peak counts, void
  statistics for non-Gaussianity and modified gravity tests.

## 16. Comprehensive Synthesis

Structure formation is the bridge between the smooth early universe
revealed by the CMB and the rich cosmic web of today. The theory of
gravitational instability — linear growth followed by nonlinear
collapse into dark matter halos — successfully explains the observed
clustering of galaxies, the halo mass function, the cosmic web
morphology, and the statistical properties of the density field.
ΛCDM with Planck parameters reproduces observations on scales ≳ 1 Mpc
once baryonic feedback is included, though tensions remain at small
scales (S₈, missing satellites) and in detailed galaxy–halo
connections. The next decade of surveys (Euclid, LSST, DESI, CMB-S4)
will test ΛCDM at percent-level precision, potentially revealing new
physics or resolving current tensions. The small-scale problems
(missing satellites, core–cusp, too-big-to-fail) may point to
non-standard dark matter or baryonic physics beyond current models —
both possibilities are actively investigated.

## 17. Detailed Physics of Gravitational Instability

### 17.1 The growth equation derivation

Starting from the Euler equation for a pressureless fluid in an
expanding universe, the linearized continuity equation gives

    δ̇ = −θ/a

where θ = ∇·v/a is the scaled velocity divergence. The Euler
equation in Fourier space gives

    θ̇ = −2Hθ + (k²/a²)Φ

Combining with the Poisson equation ∇²Φ = 4πG a² ρ̄ δ and
eliminating θ yields the growth equation

    δ̈ + 2Hδ̇ − 4πGρ̄_m δ = 0.

In an Einstein–de Sitter universe (Ω_m = 1), the growing solution is
δ ∝ a(t) ∝ t^{2/3}. In ΛCDM, the growing mode D(a) is suppressed at
late times by dark energy; numerically, D(a) ∝ a at early times and
flattens at z ≲ 0.5.

### 17.2 The growth rate and fσ₈

The growth rate f = d ln D/d ln a measures how fast structure grows.
In ΛCDM, f ≈ Ω_m(a)^γ with γ ≈ 0.55. The combination fσ₈ is measured
by redshift-space distortions:

    fσ₈(z) = f(z) × σ₈(z)

Current measurements (BOSS, eBOSS, DESI) give fσ₈(z) consistent
with ΛCDM predictions at z ~ 0.3–1.5, with mild hints of lower values
at low z (related to S₈ tension).

### 17.3 The transfer function in detail

The matter transfer function T(k) encodes the processing of
primordial fluctuations:

- **Matter–radiation equality** (z_eq ≈ 3400): modes entering the
  horizon before equality grow only logarithmically (Mészáros
  effect), suppressing small-scale power.
- **Silk damping**: before recombination, baryon-photon diffusion
  erases perturbations below the Silk scale k_S ≈ 0.1 h/Mpc.
- **BAO**: acoustic oscillations before recombination imprint
  wiggles in T(k) at k ~ 0.05–0.3 h/Mpc.
- **Neutrino free-streaming**: massive neutrinos suppress power
  below their free-streaming scale.

The turnover scale k_eq ≈ 0.01 Mpc⁻¹ corresponds to the horizon
size at matter–radiation equality and determines the shape of the
matter power spectrum.

## 18. Halo Mass Function and Halo Model

### 18.1 The halo mass function

The comoving number density of halos per unit mass is

    dn/dM = (ρ̄_m/M) f(σ) |d ln σ/dM|

where σ(M) is the rms fluctuation smoothed on mass scale M, and
f(σ) is the multiplicity function. Press–Schechter gives
f(σ) = sqrt(2/π) (δ_c/σ) exp(−δ_c²/2σ²); Sheth–Tormen modifies this
for ellipsoidal collapse:

    f(σ) = A sqrt(2a/π) [1 + (σ²/(aδ_c²))^p] (δ_c/σ) exp(−aδ_c²/2σ²)

with a ≈ 0.707, p ≈ 0.3. Tinker et al. (2008) provide an empirical
fit calibrated on simulations, accurate to ~5% for 10¹⁰–10¹⁵ M_sun/h.

### 18.2 Halo concentrations

Dark matter halos have characteristic density profiles (Navarro–
Frenk–White, Einasto) with concentration parameters c = r_vir/r_s
that depend on mass and redshift. Lower-mass halos are more
concentrated; concentrations decrease with redshift. The
concentration–mass relation is a key test of CDM vs. WDM/SIDM.

### 18.3 The halo model for P(k)

The matter power spectrum can be decomposed into contributions
from within halos (1-halo term) and between halos (2-halo term):

    P(k) = P_1h(k) + P_2h(k)

The 1-halo term dominates at small scales (k ≳ 1 h/Mpc); the 2-halo
term at large scales. The halo model connects the linear power
spectrum to the nonlinear regime and is used to interpret weak
lensing and galaxy clustering.

## 19. The Cosmic Web in Detail

### 19.1 Classification schemes

The cosmic web is classified by the eigenvalues of the tidal tensor
T_ij = ∂²Φ/∂x_i∂x_j:

- **Knots** (clusters): three positive eigenvalues.
- **Filaments**: two positive, one negative.
- **Sheets/walls**: one positive, two negative.
- **Voids**: three negative eigenvalues.

This classification (Hahn et al. 2007) is used in simulations and
observations to quantify the cosmic web morphology.

### 19.2 Void statistics

Voids are underdense regions occupying ~70–80% of the volume. Their
size distribution, shapes, and density profiles are cosmological
probes. Voids are particularly sensitive to dark energy and modified
gravity because they are in the quasi-linear regime where
predictions are robust.

### 19.3 Filaments and the intergalactic medium

Filaments contain most of the baryons in the universe (the warm-
hot intergalactic medium, WHIM). They are traced by galaxy
distributions, Lyman-α absorption, and Sunyaev–Zel'dovich
signals. Filaments are the conduits for gas accretion onto
halos and galaxies.

## 20. Small-Scale Problems of ΛCDM

### 20.1 Missing satellites

CDM simulations predict ~10³–10⁴ subhalos per Milky Way-mass halo,
but only ~10²–10³ are observed as satellite galaxies. Solutions:
- Reionization suppresses star formation in small halos.
- Baryonic feedback prevents gas accretion.
- Some subhalos may host ultra-faint galaxies below detection
  limits (LSST will find more).
- Warm/self-interacting dark matter reduces small-scale power.

### 20.2 Core–cusp problem

CDM simulations predict cuspy density profiles (ρ ∝ r⁻¹ at small
r); observations of dwarf galaxies suggest cored profiles
(ρ ≈ const). Solutions:
- Baryonic feedback can create cores (though the efficiency is
  debated).
- SIDM thermalizes cores naturally.
- Fuzzy DM wave mechanics produces cores.

### 20.3 Too-big-to-fail

The most massive subhalos in simulations are too dense to host
the observed bright satellites (which would have been too big to
fail at forming stars). Solutions involve feedback, SIDM, or WDM.

### 20.4 Status

These small-scale problems are active research areas. Baryonic
physics may resolve them without new dark matter physics, but
the quantitative predictions remain uncertain. Upcoming surveys
(LSST, Euclid) will find more ultra-faint satellites, testing the
predictions.

## Depth-Expansion Addendum (2026-11-24)

### A1. Structure formation overview

Structure formation is the process by which small primordial
fluctuations grow into galaxies, clusters, and the cosmic
web:

- **Primordial seeds**: quantum fluctuations during
  inflation; δρ/ρ ~ 10⁻⁵ at recombination.
- **Linear growth**: perturbations grow as δ ∝ a during
  matter era (Meszaros effect).
- **Nonlinear collapse**: δ ~ 1 → virialized halos.
- **Hierarchical merging**: small halos merge into larger.
- **Baryonic physics**: gas cooling, star formation,
  feedback shape galaxies.

The process is driven by gravity (dark matter dominates)
against the expanding background — a competition between
attraction and expansion.

### A2. Linear perturbation theory — detailed

In the linear regime (δ ≪ 1), perturbations evolve
independently:

**Growth equation**:

    δ̈ + 2Hδ̇ = 4πGρ_m δ

Solutions:
- Radiation era: δ grows logarithmically (Meszaros).
- Matter era: δ ∝ a (linear growth).
- Λ era: growth suppressed (expansion accelerates).

**Growth factor**: D(a) normalized to D(a₀) = 1;
D(z) ≈ a for matter era; suppressed at low z by Λ.

**Growth rate**: f = d ln D/d ln a ≈ Ω_m(z)^γ with
γ ≈ 0.55 for ΛCDM; modified gravity predicts different γ.

**Power spectrum**: P(k) = A_s k^{n_s} T²(k) —
primordial spectrum times transfer function.

### A3. The matter power spectrum

The matter power spectrum P(k) describes clustering:

- **Primordial**: P(k) ∝ k^{n_s}, n_s ≈ 0.965.
- **Transfer function**: T(k) suppresses small scales
  (Silk damping for baryons, free-streaming for HDM).
- **Turnover**: at k_eq ~ 0.01 h/Mpc — matter-radiation
  equality scale.
- **BAO wiggles**: ~5% oscillations from acoustic peaks.
- **Nonlinear**: P(k) enhanced at small scales by
  halo collapse.

Measured by galaxy surveys (SDSS, 2dFGRS, BOSS, eBOSS,
DESI) — matches ΛCDM predictions to ~1%.

### A4. Halo mass function — detailed

The Press–Schechter formalism:

    dn/dM = √(2/π) (ρ_m/M) (δ_c/σ(M)) |dlnσ/dM| 
            exp(−δ_c²/2σ²(M))

where:
- δ_c ≈ 1.686 — critical overdensity for collapse.
- σ(M) — rms variance on mass scale M.
- ρ_m — mean matter density.

Sheth–Tormen correction: accounts for ellipsoidal
collapse; better fit to simulations.

**Tinker et al.**: empirical fit to simulations;
accurate to ~5% over 10¹⁰–10¹⁵ M_☉.

The mass function predicts:
- ~10¹² M_☉ halos (galaxies): abundant.
- ~10¹⁵ M_☉ halos (clusters): rare.
- Exponential cutoff at high mass.

### A5. Halo density profiles

**NFW profile** (universal from simulations):

    ρ(r) = ρ_s / [(r/r_s)(1 + r/r_s)²]

- Inner slope: ρ ∝ r⁻¹ (cusp).
- Outer slope: ρ ∝ r⁻³.
- Concentration c = r_vir/r_s ~ 5–20.
- Anti-correlates with mass.

**Observed profiles**:
- Clusters: NFW fits well (lensing + X-ray).
- Galaxies: cores vs. cusps — "cusp-core problem."
- Dwarfs: cores favored; possible solutions SIDM,
  FDM, feedback.

### A6. Halo merger trees — hierarchical formation

CDM predicts hierarchical merging:

- Small halos form first (high z).
- Merge into larger halos over time.
- Major mergers trigger starbursts + AGN.
- Minor mergers build up halos gradually.

Simulations (Millennium, IllustrisTNG, EAGLE,
FLAMINGO) reproduce observed galaxy properties —
validating the framework.

### A7. Baryonic physics — complications

DM-only simulations don't include:

- **Gas cooling**: radiative cooling allows gas to
  collapse into halos; forms stars.
- **Star formation**: converts gas to stars; feedback.
- **Supernova feedback**: heats gas, suppresses
  star formation in small halos.
- **AGN feedback**: black hole accretion heats gas;
  suppresses star formation in massive halos.
- **Reionization**: photoionization suppresses gas
  accretion into small halos.

These baryonic effects resolve small-scale tensions
(cusp-core, missing satellites) — feedback transforms
DM-only predictions into observed galaxy properties.

### A8. Small-scale challenges

CDM predictions vs. observations:

1. **Cusp-core**: simulations predict ρ ∝ r⁻¹ cusp;
   observations favor cores in dwarfs.
   Solutions: SIDM, FDM, baryonic feedback.
2. **Missing satellites**: ~100s predicted, ~30–50
   observed. Solutions: feedback, detection limits.
3. **Too-big-to-fail**: massive subhalos should host
   luminous galaxies; appear dark.
   Solutions: feedback, SIDM, different star formation.
4. **Diversity problem**: rotation curves more diverse
   than CDM predicts.

These are active research areas — may indicate DM
physics or baryonic solutions.

### A9. Structure formation probes

Observational probes of structure formation:

- **Galaxy surveys**: clustering, redshift-space
  distortions, BAO.
- **Weak lensing**: mass maps, shear correlation.
- **CMB lensing**: projected mass to z ~ 5.
- **Cluster counts**: halo mass function.
- **21-cm**: IGM during dark ages + reionization.
- **Lyman-α forest**: small-scale power at z ~ 2–6.
- **Strong lensing**: subhalo detection, mass profiles.
- **Stellar streams**: gaps from subhalo encounters.

Each probes different aspects — together constrain
structure formation to ~1% precision.

### A10. Structure formation and tensions

Structure formation connects to tensions:

- **S₈ tension**: σ₈√Ω_m lower than CMB predicts;
  could indicate suppressed growth (SIDM, FDM,
  interacting DM, modified gravity).
- **Hubble tension**: affects expansion history →
  growth rate indirectly.
- **Small-scale problems**: may indicate DM physics.
- **BAO anomalies**: DESI hints of features in
  clustering.

Structure formation is both a success (explains cosmic
web) and a challenge (small-scale tensions).

### A11. Numerical simulations — detailed

State-of-the-art simulations:

- **Millennium**: 10¹⁰ particles, 500 Mpc box;
  DM-only; calibrated to ΛCDM.
- **IllustrisTNG**: 10¹⁰ particles, 300 Mpc; includes
  baryonic physics (gas, stars, BH).
- **EAGLE**: calibrated to reproduce galaxy properties.
- **FLAMINGO**: largest volume; cluster cosmology.
- **SIMBA**: includes AGN feedback variations.
- **COLIBRE**: new generation; dwarf galaxies.

These simulations are essential — they connect
linear theory to nonlinear structure, predict
observable properties, and test DM models.

### A12. Structure formation — timeline

Key epochs:

- **z ~ 3400**: matter-radiation equality; perturbations
  start growing.
- **z ~ 1100**: recombination; baryons decouple;
  perturbations in baryons start growing.
- **z ~ 20–30**: first stars form (Pop III).
- **z ~ 10**: galaxies begin forming.
- **z ~ 6**: reionization completes.
- **z ~ 2**: peak star formation rate.
- **z ~ 1**: peak galaxy assembly.
- **z ~ 0.5**: dark energy begins dominating.
- **z ~ 0**: present; cosmic web mature.

Each epoch has characteristic structures — the
observed universe is the frozen pattern of this
hierarchical process.

### A13. Structure formation — mathematical framework

Key equations:

- **Poisson equation**: ∇²Φ = 4πGρ.
- **Euler equation**: fluid motion in gravitational field.
- **Continuity equation**: mass conservation.
- **Growth equation**: δ̈ + 2Hδ̇ = 4πGρ_m δ.
- **Power spectrum**: P(k) = |δ_k|².
- **Halo mass function**: Press–Schechter.

These form the theoretical basis — combined with
N-body simulations for nonlinear regime.

### A14. Structure formation — open questions

1. What is the particle nature of DM? (affects small-scale)
2. How does baryonic feedback work? (affects galaxies)
3. Are there tensions beyond S₈? (small-scale problems)
4. What is the role of environment? (cluster vs. field)
5. How do AGN and supernovae regulate star formation?
6. What is the role of magnetic fields? (ISM dynamics)
7. How did first stars form? (Pop III)

These drive current research — structure formation is
the bridge between cosmology and galaxy evolution.

### A15. Structure formation — summary

Structure formation is the process by which primordial
quantum fluctuations grow into the cosmic web — galaxies,
clusters, filaments, and voids. Driven by dark matter
gravity against expansion, it successfully explains
large-scale structure to ~1% precision. Small-scale
challenges (cusp-core, missing satellites) may indicate
DM physics or baryonic solutions. Numerical simulations
are essential — they connect theory to observations and
test DM models. Structure formation is both a triumph
of ΛCDM and a frontier for new physics.
## 21. Bibliography

### Review articles
- Mo, H., van den Bosch, F. C., & White, S. 2010, *Galaxy Formation
  and Evolution* (Cambridge University Press).
- Dodelson, S., & Schmidt, F. 2020, *Modern Cosmology*, 2nd ed.
  (Academic Press).
- Springel, V. 2010, "Cosmological simulations", in *Computational
  Astrophysics and Cosmology*, arXiv:1003.4019.

### Original papers
- Press, W. H., & Schechter, P. 1974, "Formation of galaxies and
  clusters of galaxies by self-similar gravitational condensation",
  ApJ 187, 425.
- Peebles, P. J. E., White, S. D. M., & Rees, M. J. 1984, "The
  large-scale structure of the universe", Nature 310, 637.
- Sheth, R. K., & Tormen, G. 1999, "Large-scale bias and the peak
  background split", MNRAS 308, 119.
- Springel, V., et al. 2005, "Simulating the joint evolution of
  quasars, galaxies and their large-scale distribution", Nature 435,
  629.
- Tinker, J. L., et al. 2008, "Toward a halo mass function for
  precision cosmology", ApJ 688, 709.

### Data releases
- Planck Collaboration 2020, Planck 2018 results.
- DESI Collaboration 2024, DESI DR1 BAO measurements.
- KiDS Collaboration 2021, KiDS-1000 cosmology results.

## 22. Glossary

- **Density contrast δ**: δρ/ρ̄, fractional overdensity.
- **Growing mode D(t)**: the solution of the growth equation that
  increases with time.
- **Jeans length λ_J**: scale below which pressure prevents collapse.
- **Press–Schechter**: analytic model for halo mass function.
- **Excursion set**: rigorous framework for halo formation.
- **N-body simulation**: numerical integration of gravitational
  dynamics for collisionless dark matter.
- **Cosmic web**: the filamentary large-scale structure.
- **σ₈**: rms matter fluctuation on 8 Mpc/h scales.
- **S₈**: σ₈ × sqrt(Ω_m/0.3), weak-lensing amplitude parameter.
- **BAO**: baryon acoustic oscillations, ~150 Mpc standard ruler.
- **RSD**: redshift-space distortions from peculiar velocities.
- **HOD**: halo occupation distribution, galaxy–halo connection.

## 23. Equation and Symbol Index

- δ̇ + θ = 0: continuity equation [s⁻¹].
- θ̇ + 2Hθ + (k²/a²)Φ = 0: Euler equation.
- ∇²Φ = 4πG a² ρ̄ δ: Poisson equation [m⁻² s⁻²].
- δ̈ + 2Hδ̇ − 4πGρ̄_m δ = 0: growth equation.
- λ_J = c_s sqrt(π/(Gρ̄)): Jeans length [m].
- f(>M) = erfc(δ_c/(√2 σ(M))): Press–Schechter mass fraction.
- δ_c ≈ 1.686: critical linear overdensity for collapse.
- σ(M): rms density fluctuation smoothed on mass scale M [dimensionless].
- f = d ln D/d ln a ≈ Ω_m^0.55: growth rate.
- P_m(k) ∝ k^{n_s} T(k)²: matter power spectrum.
- S₈ = σ₈ sqrt(Ω_m/0.3): weak-lensing amplitude [dimensionless].

## 20. Suggested Further Study

- Mo, van den Bosch & White (2010) for galaxy formation context.
- Dodelson & Schmidt (2020) for perturbation theory derivations.
- Springel (2010) review for simulation methods.
- Tinker et al. (2008) for halo mass function fits.


## Extended Application — Structure Formation in the Universe

Structure formation is the process by which small primordial
fluctuations grow into galaxies, clusters, and the cosmic web.
It is driven by gravity and shaped by dark matter, baryons,
and dark energy.

**The initial conditions** are set by inflation: quantum
fluctuations are stretched to cosmological scales, producing
a nearly scale-invariant spectrum of density perturbations.
These fluctuations are tiny (~10^-5) but grow over time.

**The growth of structure** proceeds hierarchically: small
fluctuations collapse first, forming small halos; these merge
to form larger halos; and so on. The timescale for collapse
is the free-fall time, which depends on the density contrast.

**Dark matter halos** are the sites of galaxy formation.
They are identified in simulations as gravitationally bound
regions with overdensities ~200 times the mean density.
The halo mass function — the number density of halos as a
function of mass — is a key prediction of structure
formation theory.

**Baryonic physics** complicates the picture: gas cools
and condenses within halos, forming stars; feedback from
stars and AGN heats and expels gas; and mergers trigger
starbursts and AGN activity. These processes determine the
efficiency of star formation and the properties of galaxies.

**The cosmic web** is the large-scale structure of the
universe: filaments, walls, and voids that reflect the
initial density field and the subsequent gravitational
evolution. It is traced by galaxies, gas, and dark matter.

Structure formation is thus the bridge between the early
universe (inflation, recombination) and the present-day
universe (galaxies, clusters, cosmic web), and its study is
central to cosmology.
