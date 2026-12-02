---
domain_id: AA-LSS-336
title: "Structure Formation Simulations"
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-lss
keywords: ["N-body simulations", "Millennium", "IllustrisTNG", "EAGLE", "Illustris", "FLAMINGO", "cosmological simulations"]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/19_LARGE_SCALE_STRUCTURE/structure_formation_simulations.md
document_type: document
last_reviewed: 2026-11-24
---

# Structure Formation Simulations

## Abstract

Structure formation simulations are the computational tools used to
model the growth of cosmic structure from primordial fluctuations to
the present day. They are essential for understanding the nonlinear
regime of structure formation — the regime where perturbation theory
breaks down and the cosmic web emerges. This treatise reviews the
theory and practice of structure formation simulations — from N-body
dynamics through hydrodynamics and galaxy formation — including the
major simulation projects (Millennium, Bolshoi, Illustris, EAGLE,
IllustrisTNG, FLAMINGO, SIMBA), their methods, their predictions, and
their role in testing cosmological models and galaxy formation
physics.

**Keywords:** N-body simulations, Millennium, IllustrisTNG, EAGLE,
Illustris, FLAMINGO, SIMBA, cosmological simulations, structure
formation, hydrodynamics, galaxy formation

## 1. Definition and Scope

Structure formation simulations are computational models that evolve
the matter distribution in an expanding universe from early times to
the present day. They encompass:

- **N-body simulations:** simulate the gravitational dynamics of
  dark matter particles — the backbone of all structure formation
  simulations.
- **Hydrodynamical simulations:** add gas dynamics, star formation,
  and feedback — modeling the baryonic component.
- **Semi-analytic models:** apply analytic prescriptions for galaxy
  formation to N-body halo catalogs.
- **Emulators:** neural-network or analytic emulators that predict
  observables from simulations orders of magnitude faster.

Simulations are essential because:
- The nonlinear regime of structure formation cannot be solved
  analytically.
- Simulations make predictions that can be compared to observations.
- Simulations test cosmological models and galaxy formation physics.

## 2. Historical Origins

- **1970s–1980s:** the first N-body simulations modeled gravitational
  clustering with ~10³–10⁴ particles.
- **1980s–1990s:** simulations grew to ~10⁵–10⁶ particles; the first
  realistic cosmological simulations were performed.
- **1990s:** the Virgo Consortium simulations modeled the cosmic web
  with ~10⁷ particles.
- **2000s:** the Millennium Simulation (2005) modeled ~10¹⁰ particles
  in a ~500 Mpc box — the first simulation large enough to reproduce
  the cosmic web.
- **2010s:** Illustris (2014) added hydrodynamics and galaxy
  formation; EAGLE (2015) refined the prescriptions.
- **2020s:** IllustrisTNG (2018), SIMBA (2019), and FLAMINGO (2024)
  represent the state of the art.

## 3. Development of Scientific Understanding

### 3.1 N-body dynamics

N-body simulations solve the gravitational equations of motion for a
set of particles representing dark matter:

  d²**x**_i/dt² = −∇Φ_i,

where Φ_i is the gravitational potential at particle i's position [OBSERVATIONALLY INFERRED].
The potential is computed from all other particles using fast
algorithms (tree codes, particle-mesh, or hybrid methods).

### 3.2 The Millennium Simulation

The Millennium Simulation (Springel et al. 2005) modeled 10¹⁰
particles in a 500 Mpc/h box — the first simulation large enough to
reproduce the cosmic web. It predicted the abundance of haloes, the
galaxy distribution, and the large-scale structure in detail.

### 3.3 Hydrodynamical simulations

Hydrodynamical simulations add gas dynamics, star formation, and
feedback:

- **Gas dynamics:** solve the Euler equations for the gas.
- **Star formation:** convert gas into stars based on local
  conditions.
- **Feedback:** model the energy and momentum injected by stars and
  AGN — crucial for regulating galaxy formation.

### 3.4 Semi-analytic models

Semi-analytic models apply analytic prescriptions for galaxy
formation to N-body halo catalogs — faster than hydrodynamical
simulations but less detailed.

### 3.5 Emulators

Neural-network emulators predict observables from simulations
orders of magnitude faster, enabling Bayesian inference.

## 4. Fundamental Physical Principles

### 4.1 N-body dynamics

N-body simulations solve the gravitational equations of motion for
a set of particles representing dark matter. The equations are
Newton's laws in an expanding universe:

  d²**x**/dt² + 2H d**x**/dt = −∇Φ/a²,

where **x** is the comoving position, H is the Hubble parameter,
and Φ is the gravitational potential.

### 4.2 The Poisson equation

The gravitational potential is related to the density field by the
Poisson equation:

  ∇²Φ = 4πG a² ρ̄_m δ,

where δ is the density contrast. This is solved numerically using
tree codes, particle-mesh methods, or hybrid approaches.

### 4.3 Hydrodynamics

Hydrodynamical simulations solve the Euler equations for the gas:

  ∂ρ/∂t + ∇·(ρ**v**) = 0,
  ∂(ρ**v**)/∂t + ∇·(ρ**v** **v**) = −∇P − ρ∇Φ,
  ∂E/∂t + ∇·[(E+P)**v**] = −ρ**v**·∇Φ,

where ρ is the gas density, **v** is the velocity, P is the pressure,
and E is the energy density.

### 4.4 Star formation and feedback

Star formation converts gas into stars based on local conditions
(e.g., gas density, temperature). Feedback models the energy and
momentum injected by stars and AGN — crucial for regulating galaxy
formation.

## 5. Mathematical Foundations

### 5.1 The N-body equations

The N-body equations are

  d²**x**_i/dt² + 2H d**x**_i/dt = −∇Φ_i/a²,

where **x**_i is the comoving position of particle i, H is the
Hubble parameter, and Φ_i is the gravitational potential at
particle i's position.

### 5.2 The Poisson equation

The gravitational potential is related to the density field by

  ∇²Φ = 4πG a² ρ̄_m δ,

where δ is the density contrast. This is solved numerically [THEORETICALLY DERIVED].

### 5.3 The halo mass function

The halo mass function is

  dn/dM = (ρ̄_m/M) f(σ) |d ln σ/dM|,

where σ(M) is the rms density fluctuation on mass scale M and f(σ)
is the multiplicity function. This is a key prediction of
simulations.

### 5.4 The power spectrum

The matter power spectrum is

  P(k) = ∫ d³r e^{ik·r} ξ(r),

where ξ(r) is the two-point correlation function. This is a key
prediction of simulations.

### 5.5 Worked numerical example: Millennium Simulation

The Millennium Simulation modeled 10¹⁰ particles in a 500 Mpc/h box
with a particle mass of ~8.6×10⁸ h⁻¹ M_sun. It predicted the
abundance of haloes, the galaxy distribution, and the large-scale
structure in detail — matching observations remarkably well.

## 6. Physical Mechanisms

1. **Primordial fluctuations:** nearly scale-invariant Gaussian
   random field from inflation.
2. **Gravitational amplification:** overdensities grow ∝ D(a).
3. **Nonlinear collapse:** overdense regions collapse, virialize
   into haloes.
4. **Hierarchical merging:** small haloes merge to form larger ones.
5. **Gas dynamics:** gas falls into haloes, cools, and forms stars.
6. **Feedback:** stars and AGN inject energy and momentum,
   regulating galaxy formation.
7. **Tidal fields:** the large-scale tidal tensor shapes the
   cosmic web.

## 7. Classification Systems

- **By method:** N-body, hydrodynamical, semi-analytic, emulator.
- **By resolution:** particle mass and force resolution.
- **By volume:** box size.
- **By physics:** dark matter only, hydrodynamics, galaxy formation.
- **By code:** GADGET, AREPO, RAMSES, ENZO, etc.

## 8. Observational Evidence

- **Galaxy surveys:** 2dFGRS, SDSS, 6dFGS, 2M++, DES, KiDS, HSC
  measured galaxy clustering — DIRECTLY OBSERVED.
- **Weak lensing:** DES, KiDS, HSC measured the matter power
  spectrum — DIRECTLY OBSERVED.
- **Cluster surveys:** Abell, Zwicky, MCXC, Planck SZ measured the
  cluster mass function — DIRECTLY OBSERVED.
- **Peculiar velocities:** Cosmicflows, 2M++ measured the velocity
  field — DIRECTLY OBSERVED.
- **Simulations:** Millennium, IllustrisTNG, EAGLE, SIMBA,
  FLAMINGO reproduce the observed structure — MULTI-OBSERVATION
  SUPPORTED.

## 9. Experimental Methods

- **N-body simulations:** Millennium, Bolshoi, IllustrisTNG, EAGLE
  model structure formation.
- **Hydrodynamical simulations:** Illustris, EAGLE, SIMBA, FLAMINGO
  add gas dynamics and galaxy formation.
- **Semi-analytic models:** apply analytic prescriptions to N-body
  halo catalogs.
- **Emulators:** neural-network emulators predict observables.
- **Observations:** galaxy surveys, weak lensing, cluster surveys,
  peculiar velocity surveys.

## 10. Instrumentation and Measurement

Key instruments: supercomputers (Fermi, Piz Daint, Cosma, etc.)
for simulations; SDSS, 2dF, DESI, VLT, Subaru/HSC, Dark Energy
Camera for observations. The main challenges: computational cost;
resolution vs. volume trade-off; baryonic physics is uncertain;
comparison to observations requires forward modeling.

## 11. Theoretical Models

- **ΛCDM:** the standard model — Gaussian initial conditions, cold
  dark matter, cosmological constant.
- **Modified gravity:** f(R), DGP, scalar-tensor theories alter the
  growth rate and structure formation.
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  predicts different structure formation.
- **Massive neutrinos:** suppress small-scale power — affects
  structure formation.
- **Dynamical dark energy:** evolves with time — affects structure
  formation.
- **Baryonic physics:** feedback models are uncertain — affect
  galaxy formation.

## 12. Important Discoveries

1. **First N-body simulations (1970s–1980s):** modeled
   gravitational clustering with ~10³–10⁴ particles.
2. **Virgo Consortium (1990s):** simulations with ~10⁷ particles.
3. **Millennium Simulation (2005):** first simulation large enough
   to reproduce the cosmic web.
4. **Bolshoi Simulation (2011):** higher-resolution version of
   Millennium.
5. **Illustris (2014):** first large hydrodynamical simulation with
   galaxy formation.
6. **EAGLE (2015):** refined hydrodynamical simulation.
7. **IllustrisTNG (2018):** state-of-the-art hydrodynamical
   simulation.
8. **SIMBA (2019):** alternative galaxy formation model.
9. **FLAMINGO (2024):** state-of-the-art large-volume simulation.

## 13. Major Scientific Contributors

- **Volker Springel** — GADGET code, Millennium, Illustris,
  IllustrisTNG.
- **Carlos Frenk** — Virgo Consortium, Millennium, EAGLE.
- **Simon White** — Virgo Consortium, Millennium, EAGLE.
- **Mark Vogelsberger** — Illustris, IllustrisTNG.
- **Dylan Nelson** — IllustrisTNG.
- **Annalisa Pillepich** — IllustrisTNG.
- **Robert Feldmann** — SIMBA.
- **Joop Schaye** — EAGLE.
- **Ian McCarthy** — FLAMINGO.
- **Risa Wechsler, Andrew Hearin** — halo occupation distribution.

## 14. Important Objects and Systems

- **Millennium Simulation:** 10¹⁰ particles in a 500 Mpc/h box —
  the first simulation large enough to reproduce the cosmic web.
- **Bolshoi Simulation:** higher-resolution version of Millennium.
- **Illustris:** first large hydrodynamical simulation with galaxy
  formation.
- **EAGLE:** refined hydrodynamical simulation.
- **IllustrisTNG:** state-of-the-art hydrodynamical simulation.
- **SIMBA:** alternative galaxy formation model.
- **FLAMINGO:** state-of-the-art large-volume simulation.
- **GADGET:** the standard N-body code.
- **AREPO:** the moving-mesh hydrodynamics code.
- **RAMSES:** the adaptive mesh refinement code.
- **ENZO:** the adaptive mesh refinement code.

## 15. Representative Case Studies

**Case study 1 — The Millennium Simulation.** The Millennium
Simulation (2005) modeled 10¹⁰ particles in a 500 Mpc/h box — the
first simulation large enough to reproduce the cosmic web. It
predicted the abundance of haloes, the galaxy distribution, and
the large-scale structure in detail — matching observations
remarkably well.

**Case study 2 — IllustrisTNG.** IllustrisTNG (2018) is the
state-of-the-art hydrodynamical simulation, modeling galaxy
formation with detailed baryonic physics. It reproduces the
observed galaxy population, the cosmic web, and the large-scale
structure.

**Case study 3 — EAGLE.** EAGLE (2015) is a refined hydrodynamical
simulation that reproduces the observed galaxy population and the
large-scale structure with a different set of subgrid physics [MULTI-OBSERVATION SUPPORTED].

**Case study 4 — FLAMINGO.** FLAMINGO (2024) is the state-of-the-art
large-volume simulation, modeling structure formation at
unprecedented volume and resolution.

## 15a. Simulation Methodology in Depth

### 15a.1 Force computation algorithms

The gravitational force in an N-body simulation must be computed for
N particles, which is O(N²) by direct summation — infeasible for
N ~ 10¹⁰. Modern codes use hierarchical or mesh-based methods:

- **Tree codes (e.g., GADGET's TREE-PM):** particles are grouped into
tree nodes; distant groups are approximated by their multipole
  expansions, nearby particles are summed directly. The opening angle
  θ controls accuracy vs. speed. GADGET uses a binary tree with
  monopole and quadrupole terms.
- **Particle-mesh (PM) methods:** the density field is interpolated
  onto a grid, the Poisson equation is solved by FFT, and forces are
  interpolated back to particles. PM is fast but limited resolution
  by grid spacing — hence TREE-PM hybrids.
- **Adaptive mesh refinement (AMR):** RAMSES and ENZO refine the
  mesh in high-density regions, achieving high resolution where it
  matters while keeping the volume affordable.
- **Moving-mesh methods:** AREPO (used in IllustrisTNG) moves mesh
  cells with the flow, combining the advantages of grid and
  particle methods and reducing advection errors.
- **Fast multipole methods (FMM):** used in some modern codes for
  O(N) force computation with controlled accuracy.

### 15a.2 Time integration

Simulations use individual particle timesteps: particles in dense
regions (small dynamical times) take smaller steps than particles
in voids. Typical timesteps range from ~10⁵ years (in cluster cores)
to ~10⁷–10⁸ years (in voids). The total number of timesteps for a
cosmological simulation is ~10⁴–10⁵.

### 15a.3 Initial conditions

Initial conditions are generated by displacing particles from a
uniform grid (or glass-like distribution) according to the linear
theory displacement field at some early redshift (z ~ 50–200,
depending on the simulation). The displacement field is computed
from the matter power spectrum using second-order Lagrangian
perturbation theory (2LPT) or higher, which reduces transient
errors compared to Zel'dovich initial conditions.

### 15a.4 Force softening

To prevent numerical divergences in close encounters, forces are
softened below a scale ε (typically ~0.5–5 kpc/h for galaxy-scale
simulations). The Plummer softening replaces 1/r² with
1/(r²+ε²) at small r.

### 15a.5 Subgrid physics (hydrodynamical simulations)

Hydrodynamical simulations cannot resolve star formation and
feedback directly (the scales are ~pc vs. ~kpc resolution), so
they use subgrid prescriptions:

- **Star formation:** gas above a density threshold forms stars at
  a rate proportional to the gas density (Schmidt law).
- **Stellar feedback:** supernovae inject thermal energy and
  momentum; stellar winds and radiation pressure are modeled.
- **AGN feedback:** black holes accrete gas and inject energy —
  either as thermal heating (quasar mode) or kinetic outflows
  (radio mode). This is crucial for quenching star formation in
  massive galaxies.
- **Chemical enrichment:** metals produced by stars are tracked
  and affect cooling rates.
- **Radiative cooling:** gas cools via atomic and molecular
  transitions; the cooling rate depends on metallicity and the
  UV background.

The subgrid prescriptions are calibrated to reproduce observed
galaxy properties (stellar mass function, star formation rates,
colors) — this is both a strength (predictive power) and a
weakness (uncertainty in the physics).

## 16. Current Research

- **Stage-IV surveys:** DESI, Euclid, Rubin/LSST will map structure
  at z ~ 0–2 with unprecedented precision.
- **Next-generation simulations:** FLAMINGO, MillenniumTNG, and
  other simulations will model structure formation at unprecedented
  volume and resolution.
- **Baryonic physics:** understanding the effects of feedback on
  galaxy formation.
- **Neutrino mass:** simulations will constrain Σ m_ν.
- **Modified gravity:** simulations will test GR on cosmological
  scales.
- **Machine learning:** neural-network emulators will enable
  Bayesian inference.
- **Cross-correlation cosmology:** correlating LSS with CMB
  lensing, gamma rays, and gravitational waves.

### 16a. Major simulation projects in detail

**Millennium Simulation (2005):** 10¹⁰ particles in a 500 Mpc/h
box, particle mass 8.6×10⁸ h⁻¹ M_sun, force resolution ~5 kpc/h.
It was the first simulation large enough to contain realistic
superclusters and voids. It predicted the halo mass function, the
galaxy distribution (via semi-analytic models), and the large-scale
structure in remarkable agreement with observations.

**Bolshoi Simulation (2011):** a higher-resolution version of
Millennium in a smaller box (250 Mpc/h), with particle mass
~1.4×10⁸ h⁻¹ M_sun — resolving smaller haloes and enabling dwarf
galaxy studies.

**Illustris (2014):** the first large hydrodynamical simulation
with galaxy formation — 6×10⁹ particles (dark matter + gas) in a
106.5 Mpc box. It reproduced the observed galaxy population,
including the stellar mass function, galaxy colors, and the
morphology-density relation — a landmark result.

**EAGLE (2015):** a suite of hydrodynamical simulations with
varied box sizes and resolutions. The reference simulation
(100 Mpc box, ~2×10³ Mpc⁻³... ) reproduced the observed galaxy
population with a different set of subgrid physics than Illustris —
demonstrating that multiple feedback models can match observations [DIRECTLY OBSERVED].

**IllustrisTNG (2018):** the state-of-the-art hydrodynamical
simulation suite, with three box sizes (50, 100, 300 Mpc) and
~10¹⁰ particles. It includes updated feedback models, magnetic
fields, and chemical enrichment — reproducing the observed galaxy
population, the cosmic web, and the large-scale structure.

**SIMBA (2019):** an alternative galaxy formation model with
different feedback prescriptions — reproduces the observed galaxy
population with a different set of assumptions.

**FLAMINGO (2024):** the state-of-the-art large-volume simulation,
modeling structure formation at unprecedented volume (~2.8 Gpc)
and resolution. It includes new feedback models calibrated to
match observed cluster gas fractions — a key test of baryonic
physics.

**MillenniumTNG (2024):** a new generation of large-volume
simulations combining the volume of Millennium with the baryonic
physics of IllustrisTNG.

### 16b. Comparison to observations

Simulations are compared to observations through forward modeling:
simulated galaxies are "observed" by applying the same selection
functions, photometric redshift errors, and survey masks as real
surveys. This requires:

- **Light-cone construction:** placing the observer at a random
  position in the simulation box and extracting the past light
  cone.
- **Galaxy catalogs:** identifying galaxies in simulations using
  halo finders (SUBFIND, Rockstar, Amiga Halo Finder) and
  assigning stellar masses, colors, and other properties.
- **Synthetic observations:** applying survey selection functions
  and observational systematics to produce mock catalogs.
- **Statistical comparison:** comparing clustering statistics,
  mass functions, and other observables between simulations and
  observations.

This process is essential for interpreting observations — without
simulations, we cannot know what the observed statistics should be
for a given cosmological model.

### 16c. The role of simulations in cosmology

Simulations serve several roles in cosmology:

1. **Testing cosmological models:** simulations predict the
   observed structure for a given cosmology; comparing to
   observations tests the model.
2. **Calibrating observables:** simulations calibrate the relation
   between observed quantities (e.g., galaxy clustering) and
   underlying parameters (e.g., σ8, Ω_m).
3. **Understanding systematics:** simulations reveal the effects of
   survey incompleteness, redshift-space distortions, and other
   observational systematics.
4. **Guiding observations:** simulations predict what should be
   observable with future surveys.
5. **Testing galaxy formation physics:** hydrodynamical
   simulations test our understanding of star formation and
   feedback.

Without simulations, modern cosmology would be impossible — they
are the bridge between theory and observation.

### 16g. Resolution, volume, and the dynamic range problem

A fundamental challenge in cosmological simulations is the enormous
dynamic range: from the ~Gpc scale of the observable Universe to the
~pc scale of star formation — a factor of ~10¹². No single simulation
can resolve all scales simultaneously. The major simulations make
different trade-offs:

- **Large-volume, low-resolution:** Millennium (500 Mpc, ~10⁹ M_sun
  particles) resolves cluster-mass haloes but not dwarf galaxies.
- **Small-volume, high-resolution:** zoom-in simulations resolve
  dwarf galaxies but not the large-scale environment.
- **Hydrodynamical:** IllustrisTNG (300 Mpc) balances volume and
  resolution but still cannot resolve individual stars.

This is why semi-analytic models and emulators are essential —
they bridge the gap between the resolved scales and the observable
scales.

### 16h. The calibration problem

Hydrodynamical simulations contain subgrid prescriptions with free
parameters that must be calibrated to reproduce observed galaxy
properties. This calibration is both a strength (predictive power)
and a weakness (uncertainty in the physics). Different simulation
projects (IllustrisTNG, EAGLE, SIMBA) use different subgrid models
and calibrations — and they make different predictions for
observables not used in the calibration. Comparing these predictions
to observations tests the robustness of our understanding of galaxy
formation.

A key example is the stellar mass function: all major simulations
are calibrated to reproduce it, but they make different predictions
for the star formation rates, gas fractions, and metallicities of
galaxies — which are being tested by current surveys.

### 16i. Machine learning and emulators

Neural-network emulators are transforming the use of simulations.
Traditional simulations are too expensive to run for every point in
parameter space — a single IllustrisTNG run takes ~months on
thousands of cores. Emulators learn the mapping from cosmological
parameters to observables from a suite of simulations, then predict
observables orders of magnitude faster.

Key emulator projects:

- **CosmicEmu:** emulates the matter power spectrum.
- **Aemulus:** emulates galaxy clustering and weak lensing.
- **BACCO:** emulates the matter power spectrum and halo mass
  function.
- **EuclidEmulator:** emulates the matter power spectrum for
  Euclid cosmology.

Emulators enable Bayesian inference — we can now constrain
cosmological parameters from simulations in hours rather than
years.

### 16j. The future of simulations

The next generation of simulations will push to larger volumes and
higher resolution:

- **MillenniumTNG:** combines the volume of Millennium with the
  baryonic physics of IllustrisTNG.
- **FLAMINGO:** models structure formation at ~3 Gpc volume with
  new feedback models.
- **Rubin/LSST and Euclid simulations:** mock catalogs for the
  upcoming surveys.
- **21-cm simulations:** modeling the high-redshift Universe for
  intensity mapping surveys.
- **Machine-learning simulations:** neural-network surrogates that
  predict the matter field directly.

The goal is to match the precision of upcoming surveys — which will
deliver percent-level constraints on cosmological parameters [OBSERVATIONALLY INFERRED].

## 17. Competing Theories

The ΛCDM paradigm is strongly supported. Alternatives:

- **Modified gravity:** f(R), DGP, scalar-tensor theories alter the
  growth rate and structure formation — constrained but not
  excluded.
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  predicts different structure formation.
- **Massive neutrinos:** suppress small-scale power — affects
  structure formation.
- **Dynamical dark energy:** evolves with time — affects structure
  formation.
- **Baryonic physics:** feedback models are uncertain — affect
  galaxy formation.

No serious alternative to ΛCDM currently reproduces the structure
formation phenomenology as well.

## 18. Uncertainties and Observational Limitations

- **Baryonic physics:** feedback models are uncertain — affect
  galaxy formation.
- **Resolution vs. volume:** simulations must balance resolution
  and volume.
- **Computational cost:** simulations are expensive.
- **Comparison to observations:** requires forward modeling.
- **Cosmic variance:** the observable Universe is one realization;
  statistics on the largest scales are limited.
- **Systematic errors:** observational systematics affect the
  comparison.

## 19. Unsolved Problems

- **The nature of dark matter:** particle identity, self-interaction,
  warm vs. cold.
- **The nature of dark energy:** cosmological constant vs. dynamical
  field vs. modified gravity.
- **Neutrino mass:** the absolute mass scale and hierarchy.
- **Baryonic feedback:** how AGN and supernova feedback affect
  galaxy formation.
- **The first stars and galaxies:** how did the first structures
  form?
- **The Hubble tension:** the discrepancy between early- and
  late-Universe measurements of H₀.
- **The S8 tension:** the mild discrepancy between CMB and lensing
  measurements of σ8.
- **Subgrid physics:** the uncertain physics of star formation and
  feedback.

## 20. Interdisciplinary Relationships

Structure formation simulations connect to: cosmology (dark energy,
neutrinos, inflation), particle physics (dark matter, neutrinos),
plasma physics (21-cm, magnetic fields), galaxy formation (feedback,
environment), statistics (random fields, point processes), computer
science (N-body algorithms, machine learning), and philosophy of
science (the emergence of structure from simple initial conditions).

## 21. Future Research Directions

- **Next-generation simulations:** FLAMINGO, MillenniumTNG, and
  other simulations will model structure formation at unprecedented
  volume and resolution.
- **Baryonic physics:** understanding the effects of feedback on
  galaxy formation.
- **Neutrino mass:** simulations will constrain Σ m_ν.
- **Modified gravity:** simulations will test GR on cosmological
  scales.
- **Machine learning:** neural-network emulators will enable
  Bayesian inference.
- **Cross-correlation cosmology:** correlating LSS with CMB
  lensing, gamma rays, and gravitational waves.
- **AI-driven discovery:** machine-learning classifiers for
  structure and environment.

## 21a. Key Simulation Results and Predictions

The major simulations have produced a wealth of results that have
transformed our understanding of structure formation:

### 21a.1 The halo mass function

Simulations measure the halo mass function — the number density of
haloes as a function of mass — with unprecedented precision. The
results agree with the Sheth–Tormen analytic fit to ~5–10% over a
huge range of masses (10⁹–10¹⁵ M_sun) and redshifts (z = 0–10) [MULTI-OBSERVATION SUPPORTED].
This is one of the most robust predictions of ΛCDM.

### 21a.2 Halo profiles and concentrations

Simulations show that haloes have approximately universal density
profiles (NFW or Einasto), with a concentration parameter that
depends on mass and redshift. Low-mass haloes are more concentrated
than high-mass haloes, and concentration increases at higher
redshift. This is a robust prediction that has been confirmed by
weak lensing and strong lensing observations.

### 21a.3 The cosmic web

Simulations reproduce the cosmic web — the network of filaments,
walls, clusters, and voids — in remarkable detail. The filament
length and width distributions, the void size function, and the
galaxy content of different environments all match observations.

### 21a.4 Galaxy formation

Hydrodynamical simulations (Illustris, EAGLE, IllustrisTNG, SIMBA)
reproduce the observed galaxy population:

- **Stellar mass function:** the number density of galaxies as a
  function of stellar mass — matched by calibration.
- **Star formation rates:** the distribution of star formation
  rates as a function of stellar mass and redshift — matched.
- **Galaxy colors:** the bimodal distribution of galaxy colors
  (red sequence and blue cloud) — reproduced.
- **Morphology-density relation:** the dependence of galaxy
  morphology on environment — reproduced.
- **Gas fractions:** the gas content of galaxies as a function of
  mass and redshift — reproduced.

### 21a.5 Cluster physics

Simulations model cluster physics — the hot gas, galaxies, and dark
matter in clusters — including:

- **Cluster mass function:** the abundance of clusters as a
  function of mass — matched.
- **Cluster gas fractions:** the hot gas content of clusters —
  sensitive to feedback models.
- **Cluster merging:** the dynamics of cluster-cluster mergers —
  producing shock fronts, radio relics, and disturbed galaxies.
- **Intracluster light:** the diffuse light from stripped stars —
  predicted by simulations.

### 21a.6 High-redshift structure

Simulations predict the high-redshift Universe — the first stars,
galaxies, and black holes — providing targets for upcoming 21-cm
and high-z galaxy surveys.

### 21a.7 Neutrino effects

Simulations with massive neutrinos predict the suppression of
small-scale power — a key test of neutrino mass. The suppression
is scale-dependent and affects the halo mass function, the matter
power spectrum, and the galaxy distribution.

### 21a.8 Modified gravity

Simulations with modified gravity (f(R), DGP, etc.) predict
different growth rates and structure formation — providing tests
of GR on cosmological scales.

## 22b. Simulation Cosmology

### 22b.1 The halo mass function

The halo mass function is the number density of haloes as a
function of mass — one of the most robust predictions of ΛCDM [THEORETICALLY DERIVED].
It is described by the Press–Schechter or Sheth–Tormen formula
and agrees with N-body simulations to ~10% over a huge range of
masses and redshifts.

### 22b.2 Halo profiles

Haloes have approximately universal density profiles — the NFW or
Einasto profile. The concentration parameter depends on mass and
redshift — low-mass haloes are more concentrated than high-mass
haloes.

### 22b.3 Galaxy formation

Hydrodynamical simulations (Illustris, EAGLE, IllustrisTNG, SIMBA)
reproduce the observed galaxy population — the stellar mass
function, star formation rates, galaxy colors, and the
morphology-density relation.

### 22b.4 Cluster physics

Simulations model cluster physics — the hot gas, galaxies, and
dark matter in clusters — including cluster merging, shock
fronts, and radio relics.

## 23. Comprehensive Synthesis

Structure formation simulations are the computational tools used to
model the growth of cosmic structure from primordial fluctuations to
the present day. They are essential for understanding the nonlinear
regime of structure formation — the regime where perturbation theory
breaks down and the cosmic web emerges. From the first N-body
simulations of the 1970s to the state-of-the-art hydrodynamical
simulations of today (IllustrisTNG, EAGLE, SIMBA, FLAMINGO),
simulations have revolutionized our understanding of structure
formation. They make predictions that can be compared to
observations, test cosmological models and galaxy formation physics,
and provide the theoretical framework for interpreting the
observed cosmic web. Every major cosmological probe — galaxy
clustering, weak lensing, redshift-space distortions, peculiar
velocities — is interpreted through the lens of simulations [THEORETICALLY DERIVED].
Simulations are simultaneously the most powerful and most
challenging tool in cosmology: powerful because they can model the
full nonlinear evolution of structure; challenging because they
require enormous computational resources and uncertain subgrid
physics. They remain the cornerstone of modern cosmology.

## 23. Bibliography

### Books and reviews
- Springel, V., Frenk, C. S., & White, S. D. M. 2006, Nature 440,
  1137 (Millennium review).
- Vogelsberger, M., et al. 2020, Nature Rev. Phys. 2, 42 (simulation
  review).
- Crain, R. A., & van de Voort, F. 2023, ARA&A 61, 473 (galaxy
  formation simulations review).

### Original papers
- Springel, V., et al. 2005, Nature 435, 629 (Millennium).
- Kuhlen, M., Vogelsberger, M., & Angulo, R. 2012, Physics of the
  Dark Universe 1, 50 (Bolshoi).
- Vogelsberger, M., et al. 2014, Nature 509, 177 (Illustris).
- Schaye, J., et al. 2015, MNRAS 446, 521 (EAGLE).
- Pillepich, A., et al. 2018, MNRAS 475, 648 (IllustrisTNG).
- Dave, R., et al. 2019, MNRAS 486, 2827 (SIMBA).
- Schaye, J., et al. 2023, MNRAS 526, 4978 (FLAMINGO).
- Springel, V. 2005, MNRAS 364, 1105 (GADGET).
- Vogelsberger, M., et al. 2010, MNRAS 405, 1918 (AREPO).
- Teyssier, R. 2002, A&A 385, 337 (RAMSES).
- Bryan, G. L., et al. 2014, ApJS 211, 19 (ENZO).

### Catalogues / data releases
- Millennium; Bolshoi; Illustris; EAGLE; IllustrisTNG; SIMBA;
  FLAMINGO; public data releases.

## 24. Glossary

- **N-body simulation:** simulates the gravitational dynamics of
  dark matter particles.
- **Hydrodynamical simulation:** adds gas dynamics, star formation,
  and feedback.
- **Semi-analytic model:** applies analytic prescriptions for
  galaxy formation to N-body halo catalogs.
- **Emulator:** neural-network or analytic emulator that predicts
  observables from simulations.
- **Millennium Simulation:** 10¹⁰ particles in a 500 Mpc/h box.
- **IllustrisTNG:** state-of-the-art hydrodynamical simulation.
- **EAGLE:** refined hydrodynamical simulation.
- **SIMBA:** alternative galaxy formation model.
- **FLAMINGO:** state-of-the-art large-volume simulation.
- **GADGET:** the standard N-body code.
- **AREPO:** the moving-mesh hydrodynamics code.
- **Subgrid physics:** the uncertain physics of star formation and
  feedback.

## 25. Equation and Symbol Index

- d²**x**/dt² + 2H d**x**/dt = −∇Φ/a² — N-body equations.
- ∇²Φ = 4πG a² ρ̄_m δ — Poisson equation.
- ∂ρ/∂t + ∇·(ρ**v**) = 0 — continuity equation.
- ∂(ρ**v**)/∂t + ∇·(ρ**v** **v**) = −∇P − ρ∇Φ — Euler equation.
- ∂E/∂t + ∇·[(E+P)**v**] = −ρ**v**·∇Φ — energy equation.
- dn/dM = (ρ̄_m/M)f(σ)|d ln σ/dM| — halo mass function.
- P(k) = ∫ d³r e^{ik·r}ξ(r) — power spectrum.
- δ = ρ/ρ̄ − 1 — density contrast.
- f = d ln D/d ln a — growth rate.

## 26. Suggested Further Study

- Springel, Frenk & White (2006) for the Millennium review.
- Vogelsberger et al. (2020) for the simulation review.
- Crain & van de Voort (2023) for the galaxy formation simulations
  review.
- Springel et al. (2005), Vogelsberger et al. (2014), Pillepich et
  al. (2018), Schaye et al. (2015), Dave et al. (2019), Schaye et
  al. (2023) for the major simulations.
- DESI and Euclid documentation for upcoming surveys.

## 27. The small-scale crisis and baryonic solutions

The cold dark matter (CDM) paradigm makes precise predictions for the
abundance and structure of dark-matter halos on small scales —
dwarf-galaxy-mass halos, subhalos within larger halos, and the
central density profiles of halos — that are now being tested by
detailed observations of the Local Group and nearby galaxies. The
"small-scale crisis" encompasses several related tensions: the
missing-satellite problem (fewer observed dwarf galaxies than CDM
predicts), the cusp-core problem (observed dark-matter density
profiles are shallower than the predicted NFW cusps), and the
too-big-to-fail problem (the most massive predicted subhalos appear
more massive than the observed dwarf galaxies). While some of these
tensions have been alleviated by improved observational completeness
and by recognizing that not all subhalos host observable galaxies,
the cusp-core problem remains a significant challenge for pure CDM
[CONTESTED].

Baryonic physics — the cooling, star formation, and feedback processes
that govern the visible component of galaxies — is now recognized as
the leading candidate for resolving these tensions. Hydrodynamical
simulations that include star formation and supernova feedback show
that repeated episodes of gas expulsion can "heat" the central
regions of dwarf galaxies, transforming cuspy NFW profiles into
cored profiles on kiloparsec scales, and can suppress star formation
in low-mass halos, reducing the number of observable satellites. The
FIRE, EAGLE, and IllustrisTNG simulations all produce dwarf-galaxy
populations with mass functions and density profiles that are more
consistent with observations than dark-matter-only simulations
[MULTI-OBSERVATION SUPPORTED]. However, the required feedback
efficiency and the detailed implementation of baryonic physics remain
uncertain, and different simulations make different predictions for
the detailed structure of dwarf galaxies.

Alternative dark-matter models — warm dark matter (WDM), self-
interacting dark matter (SIDM), and fuzzy dark matter — have been
proposed to resolve the small-scale crisis by suppressing the
formation of low-mass halos (WDM), creating cores through elastic
scattering (SIDM), or through quantum pressure on de Broglie scales
(fuzzy dark matter). Each model makes distinct predictions for the
matter power spectrum, halo mass function, and halo density profiles
that are being tested by Lyman-α forest observations, strong-lensing
substructure, and dwarf-galaxy dynamics. The combination of improved
simulations, more complete observational surveys of dwarf galaxies,
and precision measurements of the matter power spectrum on small
scales will determine whether baryonic physics alone can resolve the
small-scale crisis or whether new dark-matter physics is required.
