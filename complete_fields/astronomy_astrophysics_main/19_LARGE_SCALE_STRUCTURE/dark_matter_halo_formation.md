---
domain_id: AA-LSS-327
title: "Dark Matter Halo Formation"
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-lss
keywords: ["dark matter haloes", "halo mass function", " Press-Schechter", "Sheth-Tormen", "halo profiles", "NFW", "Einasto"]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/19_LARGE_SCALE_STRUCTURE/dark_matter_halo_formation.md
document_type: document
last_reviewed: 2026-11-24
---

# Dark Matter Halo Formation

## Abstract

Dark matter haloes are the gravitationally bound structures that form
the backbone of the cosmic web — the nodes that host galaxies, groups,
and clusters. They form by the hierarchical merging of smaller
haloes and the accretion of surrounding matter, governed by the
initial conditions of the Universe and the properties of dark matter [OBSERVATIONALLY INFERRED].
This treatise reviews the theory of halo formation — from the
primordial power spectrum through the excursion-set formalism to the
internal structure of haloes — including the halo mass function, halo
profiles (NFW, Einasto), halo bias, substructure, and the connection
between haloes and the galaxies they host.

**Keywords:** dark matter haloes, halo mass function, Press-Schechter,
Sheth-Tormen, NFW profile, Einasto profile, halo bias, substructure,
hierarchical merging, excursion sets

## 1. Definition and Scope

A dark matter halo is a gravitationally bound, approximately
virialized structure of dark matter — the fundamental building block
of cosmic structure. Operationally:

- **Definition:** a region where the mean density exceeds the cosmic
  mean by a factor ~200 (the virial overdensity Δ_c ≈ 200 relative
  to the critical density, or ~100 relative to the mean matter
  density).
- **Mass range:** from ~10⁶ M_sun (dwarf galaxy haloes) to
  ~10¹⁵ M_sun (rich clusters) — the largest virialized structures.
- **Size:** from ~kpc (dwarf haloes) to ~Mpc (clusters).
- **Profile:** approximately universal — the NFW or Einasto density
  profile describes the radial distribution of mass.
- **Content:** dark matter dominates (~85% of mass); baryons form
  galaxies at the center.

Halos are the fundamental units of galaxy formation: galaxies form
at the centers of haloes, and the properties of haloes (mass, spin,
formation history, environment) determine the properties of the
galaxies they host.

## 2. Historical Origins

- **1930s–1950s:** Zwicky discovered the Coma Cluster's missing
  mass — the first evidence for dark matter.
- **1970s:** Ostriker & Peebles and others showed that galaxies
  require dark matter haloes; the concept of dark matter haloes
  emerged.
- **1974:** Press & Schechter derived the first analytic halo mass
  function — predicting the abundance of collapsed structures.
- **1980s:** the cold dark matter paradigm emerged; N-body
  simulations began to model halo formation.
- **1990s:** N-body simulations (e.g., the Virgo Consortium) showed
  that haloes have universal density profiles — the NFW profile
  (Navarro, Frenk & White 1997).
- **2000s:** the halo model was developed; halo occupation
  distribution (HOD) models connected haloes to galaxies.
- **Present:** precision measurements of halo properties from
  simulations, lensing, and galaxy clustering constrain cosmology
  and galaxy formation.

## 3. Development of Scientific Understanding

### 3.1 The hierarchical formation paradigm

In the cold dark matter paradigm, haloes form hierarchically:
small haloes form first and merge to form larger ones. The most
massive haloes (clusters) form last, at z ≲ 1. This "bottom-up"
scenario is in contrast to the "top-down" scenario of hot dark
matter.

### 3.2 The excursion-set formalism

The abundance of haloes is computed by the excursion-set formalism:
a region collapses if its smoothed density contrast exceeds the
critical threshold δ_c ≈ 1.686. The mass function is the probability
that a random walk in smoothing scale crosses this threshold [THEORETICALLY DERIVED].

### 3.3 Halo profiles

N-body simulations show that haloes have approximately universal
density profiles:

- **NFW profile:** ρ(r) = ρ_s / [(r/r_s)(1 + r/r_s)²], with a
  characteristic scale radius r_s and a concentration parameter
  c = r_vir/r_s.
- **Einasto profile:** ρ(r) ∝ exp[−(2/α)((r/r_{-2})^α − 1)], with
  α ≈ 0.16–0.2 providing a better fit to simulated haloes.

The concentration parameter c depends on halo mass and redshift:
low-mass haloes are more concentrated (c ~ 10–20) than high-mass
haloes (c ~ 3–5), and concentration increases at higher redshift.

### 3.4 Halo bias

Halos are biased tracers of the matter field — they cluster more
strongly than the underlying dark matter. The bias b(M) depends on
halo mass: massive haloes are more biased (cluster more strongly)
than low-mass haloes. This is the origin of galaxy bias.

## 4. Fundamental Physical Principles

### 4.1 Gravitational collapse and virialization

A region collapses when its mean overdensity exceeds δ_c ≈ 1.686
(spherical collapse). The collapsed region virializes — reaching
dynamical equilibrium with a characteristic density ~200 times the
critical density. The virial radius r_vir encloses this overdensity.

### 4.2 The spherical collapse model

The spherical collapse model describes the collapse of a uniform
tophat overdensity. It predicts:
- The critical overdensity δ_c ≈ 1.686 for collapse.
- The virial overdensity Δ_c ≈ 200 (for Ω_m = 1; ≈ 100–200 for
  ΛCDM).
- The relationship between the turnaround radius and the virial
  radius (r_vir ≈ r_ta/2).

### 4.3 The NFW profile

The NFW profile is an empirical fit to simulated haloes:

  ρ(r) = ρ_s / [(r/r_s)(1 + r/r_s)²].

It has a central cusp (ρ ∝ r⁻¹) and falls as r⁻³ at large radii.
The concentration parameter c = r_vir/r_s characterizes the
profile's steepness.

### 4.4 Halo bias

The bias of haloes is described by the peak-background split:
halves form preferentially in overdense regions, so they cluster
more strongly than the matter field. The bias b(M) increases with
halo mass and is related to the halo mass function and the matter
power spectrum.

## 5. Mathematical Foundations

### 5.1 The halo mass function

The number density of haloes of mass M is

  dn/dM = (ρ̄_m/M) f(σ) |d ln σ/dM|,

where σ(M) is the rms density fluctuation on mass scale M and f(σ)
is the multiplicity function. Press–Schechter used
f(σ) = √(2/π) (δ_c/σ) exp(−δ_c²/2σ²); Sheth–Tormen improved this
with a better fit to simulations.

### 5.2 The NFW profile

The NFW density profile is

  ρ(r) = ρ_s / [(r/r_s)(1 + r/r_s)²],

where ρ_s is the characteristic density and r_s the scale radius [MULTI-OBSERVATION SUPPORTED].
The enclosed mass is

  M(<r) = 4πρ_s r_s³ [ln(1 + r/r_s) − r/(r_s + r)].

The concentration c = r_vir/r_s.

### 5.3 The Einasto profile

The Einasto profile is

  ρ(r) = ρ_{-2} exp{−(2/α)[(r/r_{-2})^α − 1]},

with α ≈ 0.16–0.2 providing a better fit to simulated haloes than
NFW. The scale radius r_{-2} is where the logarithmic slope is −2.

### 5.4 Halo bias

The halo bias is described by the peak-background split:

  b(M) = 1 + (ν² − 1)/δ_c,

where ν = δ_c/σ(M) is the peak height. More massive haloes (higher ν)
are more biased.

### 5.5 Worked numerical example: NFW mass profile

For a cluster halo with M_vir = 10¹⁵ M_sun, r_vir ≈ 2 Mpc, and c = 5:
r_s = r_vir/c = 0.4 Mpc. The characteristic density is

  ρ_s = M_vir / [4π r_s³ (ln(1+c) − c/(1+c))]
      = 10¹⁵ / [4π (0.4)³ (ln 6 − 5/6)]
      ≈ 10¹⁵ / [4π × 0.064 × 0.79]
      ≈ 1.6 × 10¹⁶ M_sun/Mpc³.

At r = r_s = 0.4 Mpc, ρ = ρ_s/4 ≈ 4 × 10¹⁵ M_sun/Mpc³ — about
100,000 times the mean matter density, consistent with the dense
core of a cluster.

## 6. Physical Mechanisms

1. **Primordial fluctuations:** nearly scale-invariant Gaussian
   random field from inflation.
2. **Gravitational amplification:** overdensities grow ∝ D(a).
3. **Nonlinear collapse:** overdense regions collapse, virialize
   into haloes.
4. **Hierarchical merging:** small haloes merge to form larger ones.
5. **Accretion:** haloes grow by accreting surrounding matter and
   smaller haloes.
6. **Tidal stripping:** subhaloes are stripped by tidal forces as
   they orbit within larger haloes.
7. **Concentration evolution:** haloes are more concentrated at
   high redshift and for low masses.

## 7. Classification Systems

- **By mass:** dwarf haloes (~10⁶ M_sun) to clusters (~10¹⁵ M_sun).
- **By redshift:** high-z (forming) to low-z (virialized).
- **By profile:** NFW, Einasto, or other empirical profiles.
- **By environment:** isolated, group, cluster, filament, void.
- **By formation history:** early-forming (concentrated) vs.
  late-forming (less concentrated).

## 8. Observational Evidence

- **Galaxy rotation curves:** flat rotation curves indicate dark
  matter haloes — DIRECTLY OBSERVED.
- **Cluster dynamics:** galaxy velocity dispersions and X-ray
  temperatures indicate massive haloes — DIRECTLY OBSERVED.
- **Weak lensing:** cosmic shear maps trace the matter distribution
  in haloes — DIRECTLY OBSERVED.
- **Strong lensing:** arcs and multiple images probe halo mass
  profiles — DIRECTLY OBSERVED.
- **Galaxy clustering:** the halo model describes the observed
  clustering — DIRECTLY OBSERVED.
- **Simulations:** N-body simulations (Millennium, IllustrisTNG,
  EAGLE) reproduce halo properties — MULTI-OBSERVATION SUPPORTED.

## 9. Experimental Methods

- **N-body simulations:** Millennium, Bolshoi, IllustrisTNG, EAGLE
  model halo formation.
- **Galaxy surveys:** measure the halo mass function through galaxy
  clustering and HOD modeling.
- **Weak lensing:** cosmic shear maps trace the matter distribution.
- **Strong lensing:** arcs and multiple images probe halo profiles.
- **Cluster surveys:** X-ray, SZ, and optical surveys measure the
  cluster mass function.
- **Peculiar velocity surveys:** measure the velocity field around
  haloes.

## 10. Instrumentation and Measurement

Key instruments: SDSS, 2dF, 6dFGS, DESI, VLT, Subaru/HSC, Dark Energy
Camera, XMM-Newton, Chandra, eROSITA, Planck, ACT, SPT, LOFAR [OBSERVATIONALLY INFERRED].
The main challenges: halo mass estimates are uncertain; halo
profiles are degenerate with baryonic effects; survey incompleteness
creates artificial haloes; redshift-space distortions smear
structure.

## 11. Theoretical Models

- **ΛCDM:** the standard model — Gaussian initial conditions, cold
  dark matter, cosmological constant.
- **Modified gravity:** f(R), DGP, scalar-tensor theories alter halo
  formation and profiles.
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  predicts different halo profiles and mass functions.
- **Self-interacting dark matter:** alters halo profiles and
  substructure.
- **Baryonic physics:** feedback affects halo profiles and galaxy
  content.

## 12. Important Discoveries

1. **Zwicky's missing mass (1933):** first evidence for dark matter
   in clusters.
2. **Galaxy rotation curves (1970s):** flat rotation curves indicate
   dark matter haloes.
3. **Press–Schechter (1974):** first analytic halo mass function.
4. **NFW profile (1997):** universal density profile from N-body
   simulations.
5. **Millennium Simulation (2005):** first simulation large enough
   to reproduce the cosmic web.
6. **Weak-lensing halo profiles (2010s–present):** direct map of
   halo mass profiles.
7. **Halo occupation distribution (2000s):** connection between
   haloes and galaxies.
8. **Assembly bias (2010s–present):** haloes of the same mass
   cluster differently depending on formation history.

## 13. Major Scientific Contributors

- **Fritz Zwicky** — Coma Cluster missing mass.
- **Jérémie Ostriker, P. James E. Peebles** — dark matter haloes.
- **William Press, Paul Schechter** — Press–Schechter mass function.
- **Julio Navarro, Carlos Frenk, Simon White** — NFW profile.
- **Volker Springel, Carlos Frenk, Simon White** — Millennium and
  successor simulations.
- **Risa Wechsler, Andrew Hearin** — halo occupation distribution.
- **Uroš Seljak, Martin White** — halo model, power spectrum.
- **Noam I. Libeskind, Yehuda Hoffman** — halo dynamics.

## 14. Important Objects and Systems

- **Dark matter haloes:** the fundamental building blocks of cosmic
  structure.
- **Galaxy clusters:** the most massive virialized haloes.
- **Galaxy groups:** intermediate-mass haloes.
- **Dwarf galaxy haloes:** the smallest haloes that host galaxies.
- **Subhaloes:** haloes within larger haloes.
- **The NFW profile:** the universal density profile.
- **The Einasto profile:** an improved fit to simulated haloes.

## 15. Representative Case Studies

**Case study 1 — The Coma Cluster.** One of the richest nearby
clusters, at ~100 Mpc. Its mass (~1–2 × 10¹⁵ M_sun) and density
profile are well measured through galaxy dynamics, X-ray, and
lensing — a benchmark for halo studies.

**Case study 2 — The Bullet Cluster.** A cluster-cluster merger at
z ~ 0.3. Its mass distribution (from lensing) is offset from its
gas distribution (from X-ray) — direct evidence for dark matter
haloes.

**Case study 3 — Dwarf galaxy haloes.** The smallest haloes that
host galaxies (~10⁶–10⁹ M_sun) are challenging to detect but crucial
for testing small-scale structure and warm dark matter.

**Case study 4 — The Local Group.** The Milky Way and Andromeda
are in a ~10¹² M_sun halo; their merger will produce a new
elliptical galaxy — a nearby example of hierarchical clustering.

## 16. Current Research

- **Stage-IV surveys:** DESI, Euclid, Rubin/LSST will map haloes at
  z ~ 0–2 with unprecedented precision.
- **Weak-lensing halo profiles:** cosmic shear surveys will map
  halo mass profiles directly.
- **Cluster cosmology:** cluster counts and masses will constrain
  cosmological parameters.
- **Neutrino mass:** halo formation suppresses small-scale power —
  constrains Σ m_ν.
- **Modified gravity:** halo formation and profiles test GR on
  cosmological scales.
- **Baryonic effects:** feedback effects on halo profiles are being
  mapped through simulations and observations.
- **Assembly bias:** understanding why haloes of the same mass
  cluster differently.
- **Machine learning:** neural-network emulators of N-body
  simulations enable Bayesian inference.

## 17. Competing Theories

The ΛCDM paradigm is strongly supported. Alternatives:

- **Modified gravity:** f(R), DGP, scalar-tensor theories alter halo
  formation and profiles — constrained but not excluded.
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  predicts different halo profiles and mass functions.
- **Self-interacting dark matter:** alters halo profiles and
  substructure — constrained by observations.
- **Massive neutrinos:** suppress small-scale power — affects halo
  formation on small scales.
- **Baryonic physics:** feedback affects halo profiles — being
  mapped through simulations and observations.

No serious alternative to ΛCDM currently reproduces the full halo
phenomenology as well.

## 18. Uncertainties and Observational Limitations

- **Halo mass estimates:** uncertain because haloes are not directly
  observable; mass estimates depend on the tracer and the model.
- **Halo profiles:** degenerate with baryonic effects; the inner
  profile is difficult to constrain.
- **Substructure:** difficult to detect and characterize.
- **Assembly bias:** the physical origin is unclear.
- **Baryonic effects:** feedback alters halo profiles and galaxy
  content.
- **Cosmic variance:** the observable Universe is one realization;
  statistics on the largest scales are limited.
- **Nonlinear modeling:** perturbation theory and halo models have
  limited accuracy on small scales.

## 19. Unsolved Problems

- **The nature of dark matter:** particle identity, self-interaction,
  warm vs. cold.
- **Halo profiles:** the inner profile (cusp vs. core) and the
  effects of baryons.
- **Substructure:** the abundance and properties of subhaloes.
- **Assembly bias:** the physical origin of assembly bias.
- **The missing satellites problem:** the discrepancy between the
  predicted and observed number of dwarf galaxies.
- **The cusp-core problem:** the discrepancy between predicted and
  observed inner halo profiles.
- **The too-big-to-fail problem:** the discrepancy between predicted
  and observed dwarf galaxy properties.
- **Neutrino mass:** the absolute mass scale and hierarchy.

## 20. Interdisciplinary Relationships

Dark matter halo formation connects to: cosmology (dark energy,
neutrinos, inflation), particle physics (dark matter, neutrinos),
plasma physics (21-cm, magnetic fields), galaxy formation (halo
occupation, feedback), statistics (random fields, excursion sets),
computer science (N-body algorithms, machine learning), and
philosophy of science (the emergence of structure from simple
initial conditions).

## 21. Future Research Directions

- **Stage-IV surveys:** DESI, Euclid, Rubin/LSST will map haloes at
  z ~ 0–2 with unprecedented precision.
- **Weak-lensing halo profiles:** cosmic shear surveys will map
  halo mass profiles directly.
- **Cluster cosmology:** cluster counts and masses will constrain
  cosmological parameters.
- **Neutrino mass:** halo formation will constrain Σ m_ν.
- **Modified gravity:** halo formation and profiles will test GR on
  cosmological scales.
- **Baryonic effects:** feedback effects on halo profiles will be
  mapped through simulations and observations.
- **Assembly bias:** understanding the physical origin of assembly
  bias.
- **Machine learning:** neural-network emulators will enable
  Bayesian inference.

## 21a. Halo Physics in Depth

### 21a.1 The spherical collapse model

The spherical collapse model describes the collapse of a uniform
tophat overdensity. It predicts:

- **Critical overdensity:** δ_c ≈ 1.686 for collapse — the density
  contrast at which a region decouples from the Hubble expansion
  and collapses.
- **Virial overdensity:** Δ_c ≈ 200 for Ω_m = 1; ≈ 100–200 for
  ΛCDM — the density contrast at virialization.
- **Turnaround radius:** the radius at which the region reaches
  maximum expansion before collapsing; r_ta ≈ 2 r_vir.
- **Collapse time:** the time from turnaround to virialization is
  ~half the free-fall time.

The spherical collapse model is the foundation of the excursion-set
formalism and the Press–Schechter/Sheth–Tormen mass functions [THEORETICALLY DERIVED].

### 21a.2 The NFW profile in detail

The NFW profile is

  ρ(r) = ρ_s / [(r/r_s)(1 + r/r_s)²],

where ρ_s is the characteristic density and r_s the scale radius.
It has a central cusp (ρ ∝ r⁻¹) and falls as r⁻³ at large radii.
The concentration parameter c = r_vir/r_s characterizes the
profile's steepness.

The NFW profile is an empirical fit to simulated haloes — it is
not derived from first principles. The Einasto profile provides
a better fit:

  ρ(r) = ρ_{-2} exp{−(2/α)[(r/r_{-2})^α − 1]},

with α ≈ 0.16–0.2. The Einasto profile has a shallower inner
profile than NFW and is preferred by modern simulations.

### 21a.3 Halo concentration

The concentration parameter c depends on halo mass and redshift:

- **Mass dependence:** low-mass haloes are more concentrated (c ~
  10–20) than high-mass haloes (c ~ 3–5). This is because low-mass
  haloes form earlier, when the Universe was denser.
- **Redshift dependence:** concentration increases at higher
  redshift because haloes form when the Universe is denser.
- **Environment dependence:** haloes in dense environments are
  more concentrated than haloes in voids.

The concentration–mass relation is a key prediction of ΛCDM and
a probe of structure formation.

### 21a.4 Halo bias in detail

The halo bias is described by the peak-background split: haloes
form preferentially in overdense regions, so they cluster more
strongly than the matter field. The bias b(M) increases with halo
mass — massive haloes are more biased than low-mass haloes.

The bias is related to the halo mass function and the matter power
spectrum by the peak-background split formalism. On large scales,
the halo bias is approximately

  b(M) = 1 + (ν² − 1)/δ_c,

where ν = δ_c/σ(M) is the peak height. This formula is accurate to
~10% for typical haloes.

### 21a.5 Substructure

Halos contain subhaloes — smaller haloes that have been accreted
and are orbiting within the larger halo. Subhaloes are stripped
by tidal forces as they orbit, losing mass and eventually
dissolving. The subhalo mass function is a prediction of ΛCDM and
a test of dark matter — the "missing satellites problem" is the
discrepancy between the predicted and observed number of dwarf
galaxies.

### 21a.6 Assembly bias

Halos of the same mass can cluster differently depending on their
formation history and environment — a phenomenon called assembly
bias. Early-forming haloes are more concentrated and more
clustered than late-forming haloes of the same mass. This
challenges the simple picture that halo mass alone determines
halo properties and is an active area of research.

### 21a.7 The connection to galaxies

Galaxies form at the centers of haloes. The properties of haloes
(mass, spin, formation history, environment) determine the
properties of the galaxies they host:

- **Stellar mass:** correlates with halo mass.
- **Star formation rate:** depends on halo mass and environment.
- **Morphology:** depends on halo mass and merger history.
- **Gas content:** depends on halo mass and feedback.
- **Metallicity:** depends on star formation history.

The halo occupation distribution (HOD) formalism describes this
connection statistically.

## 21b. Halo Formation and Cosmology

### 21b.1 The halo mass function

The halo mass function is the number density of haloes as a
function of mass — one of the most robust predictions of ΛCDM [THEORETICALLY DERIVED].
It is described by the Press–Schechter or Sheth–Tormen formula:

  dn/dM = (ρ̄_m/M) f(σ) |d ln σ/dM|,

where σ(M) is the rms density fluctuation on mass scale M and f(σ)
is the multiplicity function. The mass function is exponentially
suppressed at high masses (rare peaks) and at low masses (small
scales are erased by free-streaming or suppressed by feedback).

### 21b.2 Halo profiles

Haloes have approximately universal density profiles — the NFW or
Einasto profile. The NFW profile is

  ρ(r) = ρ_s / [(r/r_s)(1 + r/r_s)²],

with a central cusp (ρ ∝ r⁻¹) and an r⁻³ outer profile. The Einasto
profile provides a better fit with a shallower inner profile. The
concentration parameter c = r_vir/r_s depends on mass and
redshift — low-mass haloes are more concentrated than high-mass
haloes.

### 21b.3 Halo bias

Haloes are biased tracers of the matter field — they cluster more
strongly than the underlying dark matter. The bias b(M) increases
with halo mass — massive haloes are more biased than low-mass
haloes. This is the origin of galaxy bias — galaxies inherit the
bias of their host haloes.

### 21b.4 Substructure

Haloes contain subhaloes — smaller haloes that have been accreted
and are orbiting within the larger halo. Subhaloes are stripped
by tidal forces as they orbit, losing mass and eventually
dissolving. The subhalo mass function is a prediction of ΛCDM and
a test of dark matter — the "missing satellites problem" is the
discrepancy between the predicted and observed number of dwarf
galaxies.

### 21b.5 Assembly bias

Haloes of the same mass can cluster differently depending on their
formation history and environment — a phenomenon called assembly
bias. Early-forming haloes are more concentrated and more
clustered than late-forming haloes of the same mass. This
challenges the simple picture that halo mass alone determines
halo properties.

## 21c. Halo Formation Cosmology

### 21c.1 The halo mass function

The halo mass function is the number density of haloes as a
function of mass — one of the most robust predictions of ΛCDM.
It is described by the Press–Schechter or Sheth–Tormen formula
and agrees with N-body simulations to ~10% over a huge range of
masses and redshifts.

### 21c.2 Halo profiles

Haloes have approximately universal density profiles — the NFW or
Einasto profile. The concentration parameter depends on mass and
redshift — low-mass haloes are more concentrated than high-mass
haloes.

### 21c.3 Halo bias

Haloes are biased tracers of the matter field — they cluster more
strongly than the underlying dark matter. The bias b(M) increases
with halo mass — massive haloes are more biased than low-mass
haloes. This is the origin of galaxy bias.

### 21c.4 Substructure

Haloes contain subhaloes — smaller haloes that have been accreted
and are orbiting within the larger halo. Subhaloes are stripped
by tidal forces as they orbit, losing mass and eventually
dissolving. The subhalo mass function is a prediction of ΛCDM and
a test of dark matter.

### 21c.5 Assembly bias

Haloes of the same mass can cluster differently depending on their
formation history and environment — a phenomenon called assembly
bias. Early-forming haloes are more concentrated and more
clustered than late-forming haloes of the same mass.

## 21d. Halo Formation and Galaxy Connection

### 21d.1 The galaxy–halo connection

Galaxies form at the centers of dark matter haloes. The properties
of haloes (mass, spin, formation history, environment) determine
the properties of the galaxies they host:

- **Stellar mass:** correlates with halo mass — more massive
  haloes host more massive galaxies.
- **Star formation rate:** depends on halo mass and environment —
  massive haloes host quenched galaxies; low-mass haloes host
  star-forming galaxies.
- **Morphology:** depends on halo mass and merger history —
  massive haloes host ellipticals; low-mass haloes host spirals.
- **Gas content:** depends on halo mass and feedback — massive
  haloes have less gas; low-mass haloes have more gas.
- **Metallicity:** depends on star formation history — more
  massive galaxies are more metal-rich.

The halo occupation distribution (HOD) formalism describes this
connection statistically — it specifies the probability that a
halo of mass M hosts N galaxies of a given type.

### 21d.2 The missing satellites problem

ΛCDM predicts far more low-mass haloes than observed dwarf
galaxies — the "missing satellites problem." Possible solutions
include:

- **Feedback:** supernova feedback prevents star formation in
  low-mass haloes — they remain dark.
- **Reionization:** the UV background after reionization prevents
  gas accretion into low-mass haloes.
- **Warm dark matter:** free-streaming erases small-scale power —
  fewer low-mass haloes.
- **Observational incompleteness:** dwarf galaxies are faint and
  difficult to detect.

This is an active area of research — upcoming surveys (LSST,
Euclid) will find more dwarf galaxies and test these solutions [OBSERVATIONALLY INFERRED].

### 21d.3 The cusp-core problem

ΛCDM predicts that dark matter haloes have a central cusp (ρ ∝
r⁻¹) — the NFW profile. However, observations of dwarf galaxies
and low-surface-brightness galaxies suggest a shallower inner
profile (a "core"). This is the "cusp-core problem." Possible
solutions include:

- **Baryonic feedback:** gas outflows flatten the inner profile.
- **Self-interacting dark matter:** dark matter self-interactions
  produce cores.
- **Warm dark matter:** free-streaming produces cores.
- **Observational systematics:** the inner profile is difficult
  to measure.

This is an active area of research — strong lensing and galaxy
dynamics are testing the inner halo profile.

## 21e. Halo Mass Function Calibrations and Cluster Counts

### 21e.1 Analytic fitting functions

The Press–Schechter and Sheth–Tormen mass functions are analytic
approximations that capture the qualitative shape of the halo
mass function but deviate from N-body results at the few-percent
level. More accurate fitting functions have been calibrated
against large simulations:

- **Tinker et al. (2008)**: provides a fitting function for the
  mass function as a function of overdensity Δ = 200, 300, or
  1600, with parameters that depend on both mass and redshift.
  The Tinker function is accurate to ~5% over 0 < z < 2.5 for
  10^10 < M < 10^15 M☉/h.
- **Watson et al. (2013)**: extends the Tinker calibration with
  an explicit redshift-dependent correction, improving accuracy
  at z > 1.
- **Bhattacharya et al. (2011)**: provides a separate
  calibration based on the Warren et al. (2006) ellipsoidal
  collapse model, useful for comparison.
- **Angulo et al. (2012) / Bocquet et al. (2016)**: calibrations
  for SO masses at higher overdensities, relevant for cluster
  cosmology.

These calibrations are essential for converting observed cluster
counts into cosmological parameter constraints, since the
mass function's exponential cutoff at high mass makes cluster
counts extremely sensitive to σ8 and Ω_m.

### 21e.2 Mass definition and conversion

Halo masses are convention-dependent: M200m uses 200× the mean
matter density, M200c uses 200× the critical density, and
Mvir uses the Bryan–Norman virial overdensity (~Δc ≈ 100–200
depending on cosmology and redshift). Converting between
definitions requires the concentration parameter, since the
mass enclosed within a given overdensity radius depends on the
halo's density profile. For a typical NFW halo with c ≈ 5–10,
M200c is ~10–30% larger than M200m at z = 0, with the
conversion factor evolving with redshift. Consistency in mass
definition is critical when comparing simulation predictions to
observational mass estimates from X-ray, SZ, or lensing.

### 21e.3 Cluster counts as cosmological probes

Galaxy clusters are the most massive halos and their space
density is exponentially sensitive to cosmological parameters.
The Planck mission's SZ catalog (PSZ2) contains ~1,600
clusters, and the counts as a function of mass and redshift
constrain σ8 and Ω_m at the ~5% level when combined with CMB
primary anisotropies. eROSITA is expected to detect ~100,000
clusters over the full sky, dramatically improving the
statistical power of cluster cosmology. Next-generation surveys
(SPT-3G, ACT, Simons Observatory) will push to higher
redshifts and lower masses, probing the mass function's
exponential tail where the cosmological sensitivity is greatest [OBSERVATIONALLY INFERRED].

### 21e.4 Local benchmarks

Nearby halos provide direct tests of the mass function's
normalization:

- **Milky Way**: M200 ≈ 0.8–1.5 × 10^12 M☉ (estimates vary
  with method and tracer population).
- **Andromeda (M31)**: M200 ≈ 1–2 × 10^12 M☉.
- **Virgo Cluster**: M200 ≈ 1–4 × 10^14 M☉, depending on
  whether the full cluster or just the core is considered.
- **Coma Cluster**: M200 ≈ 10^15 M☉, one of the most massive
  nearby clusters.

These local benchmarks are consistent with the halo mass
function extrapolated to low masses, though the Milky Way's
position at the low-mass end means it is subject to significant
cosmic variance and baryonic effects that complicate direct
comparison.

## 22. Comprehensive Synthesis

Dark matter halo formation is the process by which gravitationally
bound structures of dark matter form and evolve — the fundamental
building blocks of cosmic structure. Halos form hierarchically by
the merging of smaller haloes and the accretion of surrounding
matter, governed by the initial conditions of the Universe and the
properties of dark matter. They have approximately universal
density profiles (NFW or Einasto), a mass function described by the
excursion-set formalism, and a bias that increases with mass. Every
galaxy forms at the center of a halo, and the properties of haloes
determine the properties of the galaxies they host. Halo formation
is simultaneously the simplest and most complex problem in
cosmology: simple because its statistics are well described by the
excursion-set formalism and the halo model; complex because its
internal structure — the density profile, substructure, and
formation history — emerges from the nonlinear regime and is shaped
by baryonic physics. Every major cosmological probe — galaxy
clustering, weak lensing, cluster counts, redshift-space
distortions — is, at root, a probe of halo formation. Its
quantitative agreement with ΛCDM predictions is one of the
strongest tests of the standard cosmological model.

## 23. Bibliography

### Books and reviews
- Coles, P., & Lucchin, F. 2002, *Cosmology* (Wiley).
- Mo, H., van den Bosch, F. C., & White, S. D. M. 2010, *Galaxy
  Formation and Evolution* (Cambridge).
- Dodelson, S., & Schmidt, F. 2020, *Modern Cosmology* (Academic
  Press).
- Navarro, J. F., Frenk, C. S., & White, S. D. M. 1997, ApJ 490,
  493 (NFW profile).
- Cooray, A., & Sheth, R. 2002, Phys. Rep. 372, 1 (halo model
  review).

### Original papers
- Zwicky, F. 1933, Helvetica Physica Acta 6, 110 (Coma missing
  mass).
- Ostriker, J. P., & Peebles, P. J. E. 1973, ApJ 186, 467.
- Press, W. H., & Schechter, P. 1974, ApJ 187, 425.
- Navarro, J. F., Frenk, C. S., & White, S. D. M. 1997, ApJ 490,
  493 (NFW).
- Sheth, R. K., & Tormen, G. 1999, MNRAS 308, 119 (Sheth–Tormen).
- Springel, V., et al. 2005, Nature 435, 629 (Millennium).
- Vogelsberger, M., et al. 2014, Nature 509, 177 (Illustris).
- Pillepich, A., et al. 2018, MNRAS 475, 648 (IllustrisTNG).
- Schaye, J., et al. 2015, MNRAS 446, 521 (EAGLE).
- Einasto, J. 1965, Trudy Inst. Astrofiz. Alma-Ata 51, 87 (Einasto
  profile).

### Catalogues / data releases
- SDSS DR17; 2dFGRS; DES Y3; KiDS-1000; HSC Y3; Planck 2018;
  eBOSS; DESI; MCXC; Planck SZ cluster catalog.

## 24. Glossary

- **Dark matter halo:** gravitationally bound structure of dark
  matter.
- **Virial radius:** radius enclosing the virial overdensity.
- **Virial mass:** mass within the virial radius.
- **Concentration:** c = r_vir/r_s, characterizes the profile.
- **NFW profile:** universal density profile ρ ∝ 1/[(r/r_s)(1+r/r_s)²].
- **Einasto profile:** improved fit to simulated haloes.
- **Press–Schechter:** analytic halo mass function.
- **Sheth–Tormen:** improved halo mass function.
- **Halo bias:** ratio of halo to matter clustering.
- **Subhalo:** halo within a larger halo.
- **Assembly bias:** haloes of the same mass cluster differently.

## 25. Equation and Symbol Index

- dn/dM = (ρ̄_m/M)f(σ)|d ln σ/dM| — halo mass function.
- ρ(r) = ρ_s/[(r/r_s)(1+r/r_s)²] — NFW profile.
- M(<r) = 4πρ_s r_s³[ln(1+r/r_s) − r/(r_s+r)] — NFW mass.
- ρ(r) = ρ_{-2}exp{−(2/α)[(r/r_{-2})^α−1]} — Einasto profile.
- b(M) = 1 + (ν²−1)/δ_c — halo bias.
- δ_c ≈ 1.686 — critical overdensity.
- σ(M) — rms density fluctuation.
- c = r_vir/r_s — concentration.
- Δ_c ≈ 200 — virial overdensity.

## 26. Suggested Further Study

- Mo, van den Bosch & White, *Galaxy Formation and Evolution*.
- Navarro, Frenk & White (1997) for the NFW profile.
- Cooray & Sheth (2002) for the halo model review.
- Springel et al. (2005) and Vogelsberger et al. (2014) for
  simulations.
- DESI and Euclid documentation for upcoming surveys.
