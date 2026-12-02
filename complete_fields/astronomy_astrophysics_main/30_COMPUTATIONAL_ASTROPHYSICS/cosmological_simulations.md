---
domain_id: AA-30-510
title: Cosmological Simulations
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-comp30
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/cosmological_simulations.md
document_type: document
last_reviewed: 2026-11-24
---

# Cosmological Simulations

## Abstract

Cosmological simulations evolve the matter content of the universe —
dark matter, gas, stars, and black holes — from early-universe initial
conditions to the present day, solving the coupled equations of gravity,
hydrodynamics, and astrophysical source physics. They are the primary
tool for connecting ΛCDM initial conditions to observed large-scale
structure, the galaxy population, and the intergalactic medium. This
treatise covers the theoretical framework (FLRW background, linear
perturbation theory, initial conditions), the simulation methods
(dark-matter-only N-body, hydrodynamic codes, sub-grid models), the
major simulation campaigns (Millennium, Bolshoi, EAGLE, Illustris,
IllustrisTNG, SIMBA, FLAMINGO, MillenniumTNG, Astrid, CAMELS), their
observational validation, and the persistent problems — feedback
calibration, resolution convergence, and the small-scale tensions — that
define the field.

**Keywords:** ΛCDM, N-body, hydrodynamics, sub-grid physics, feedback,
halo mass function, cosmic web, large-scale structure, baryon acoustic
oscillations, reionization

## 1. Definition and Scope

A cosmological simulation follows the gravitational and hydrodynamic
evolution of matter in an expanding universe from high redshift
(z ~ 100–200, before galaxy formation) to z = 0 or beyond. Two families:

- **Dark-matter-only (DMO)** simulations: pure N-body gravity; predict
  halo/filament/void structure, merger histories, and statistics.
- **Hydrodynamic ("full physics")** simulations: add gas dynamics,
  cooling, star formation, stellar/AGN feedback, and black-hole growth;
  predict galaxies and the circumgalactic medium.

The field also includes **semi-analytic models** (e.g., L-GALAXIES,
GALFORM) that post-process DMO merger trees with analytic prescriptions,
and **empirical models** (e.g., UniverseMachine, EMERGE) that populate
halos with galaxies via abundance matching.

## 2. Theoretical Framework

### 2.1 Background cosmology

The universe is described by the FLRW metric with scale factor a(t),
Hubble parameter H = ȧ/a [s⁻¹], and energy densities Ω_m (matter),
Ω_Λ (dark energy), Ω_r (radiation). The expansion obeys the Friedmann
equation:

    H² = (8πG/3)ρ − kc²/a² + Λc²/3

The concordance ΛCDM model (Ω_m ≈ 0.315, Ω_Λ ≈ 0.685, h ≈ 0.674 —
Planck 2018; [MULTI-OBSERVATION SUPPORTED]) provides the background.

### 2.2 Linear perturbation theory

Initial conditions are set in the linear regime (z ~ 200) where density
perturbations δ = (ρ−ρ̄)/ρ̄ ≪ 1 grow as power laws. The matter power
spectrum P(k) — the Fourier transform of the two-point correlation —
is computed from Boltzmann codes (CAMB, CLASS) using the cosmological
parameters. Perturbations evolve via:

- **Dark matter:** collisionless, grows by gravitational instability;
  P(k,z) ∝ D(z)² P(k,0) with growth factor D(z).
- **Baryons:** coupled to photons before recombination (z ~ 1100),
  oscillating as acoustic waves — the baryon acoustic oscillations
  (BAO) imprinted in both CMB and matter distribution.
- **Initial conditions:** particle positions sampled from the power
  spectrum via Zel'dovich approximation or higher-order Lagrangian
  perturbation theory (2LPT, 3LPT), with displacements applied to a
  glass or grid particle distribution.

## 3. Simulation Methods

### 3.1 N-body gravity

As described in domain AA-30-509, cosmological N-body uses TreePM
(GADGET), tree (PKDGRAV3), or P³M methods. Key features:

- **Softening length** ε ~ 1–5 kpc (comoving) prevents two-body
  relaxation; must be ≪ smallest halo of interest.
- **Individual timesteps** — particles in dense regions take smaller
  steps.
- **Force accuracy** — tree opening angle θ ~ 0.5–0.7, or PM grid
  resolution setting the force resolution.

### 3.2 Hydrodynamics

Gas is evolved with:

- **SPH** (GADGET, SWIFT, ChaNGa): Lagrangian particles.
- **AMR finite-volume** (ENZO, RAMSES, ART): Eulerian grids.
- **Moving-mesh** (AREPO): Voronoi cells following the flow.

Each has different strengths for different problems (see domains 507,
508, 509).

### 3.3 Sub-grid physics

The resolution limits (typical cosmological runs resolve ~100 pc–1 kpc)
mean critical processes must be parameterized:

- **Star formation**: gas above a density threshold (n_H ~ 0.1–1 cm⁻³)
  forms stars at a rate following a Schmidt law Ṁ_* = ε_SF ρ_gas/t_dyn
  with efficiency ε_SF ~ 0.01–0.1.
- **Stellar feedback**: supernovae inject thermal energy/momentum
  (typically delayed-cooling or kinetic wind models); stellar winds
  and radiation pressure included in some models.
- **AGN feedback**: black holes accrete via Bondi–Hoyle or torque-limited
  prescriptions; feedback implemented as thermal (energy injection)
  or kinetic (jets/outflows) modes.
- **Cooling**: radiative cooling tables (e.g., from CLOUDY or
  precomputed CIE curves) down to ~10⁴ K, with photoionization heating
  during reionization.
- **Chemistry**: metal enrichment tracked via stellar yields;
  primordial vs. enriched gas distinguished.

## 4. Initial Conditions and Numerical Parameters

**Power spectrum:** CAMB/CLASS output at z ~ 200, normalized to σ_8
(the rms density fluctuation in 8 Mpc/h spheres, ~0.81 in Planck 2018).

**Box size vs. resolution trade-off:**

| Simulation | Box size | Particles | Mass resolution |
|---|---|---|---|
| Millennium | 500 Mpc/h | 2160³ ≈ 10¹⁰ | ~10⁹ M☉/particle |
| EAGLE | 100 Mpc | 1504³ ≈ 3.4×10⁹ | ~10⁶ M☉ baryonic |
| IllustrisTNG-300 | 300 Mpc | 2500³ ≈ 1.6×10¹⁰ | ~10⁷ M☉ |
| SIMBA | 147 Mpc | 1024³ | ~10⁷ M☉ |
| FLAMINGO | 1 Gpc | 5040³ | ~10⁹ M☉ |
| CAMELS | 25 Mpc | 256³ | ~10⁷ M☉ |

**Resolution convergence:** results must be shown to converge under
box-size and mass-resolution changes; the "convergence radius" of
halos is typically ~5–10× the force softening.

## 5. Major Simulation Campaigns

### 5.1 Dark-matter-only benchmarks

- **Millennium Simulation** (Springel et al. 2005): 2160³ particles in
  500 Mpc/h box; defined the ΛCDM halo mass function and merger-tree
  statistics; basis for the Guo et al. semi-analytic galaxy formation.
- **Bolshoi/Bolshoi-Planck** (Klypin et al. 2011; Rodríguez-Puebla et
  al. 2016): 2048³ in 250 h⁻¹ Mpc; resolved galactic halos with
  ~10⁹ M☉ particles.
- **Via Lactea II/III** (Diemand et al. 2008; Kuhlen et al. 2012):
  Milky Way-mass halos at ultra-high resolution; predicted thousands
  of subhalos.
- **EAGLE DMO, IllustrisTNG-DMO** — matched DMO counterparts for
  hydro comparisons.

### 5.2 Full-physics galaxy formation

- **EAGLE** (Schaye et al. 2015; Crain et al. 2015): 100 Mpc box,
  SPH (GADGET-3 variant); calibrated to z=0.1 galaxy stellar mass
  function and disk sizes; predicted galaxy colors, metallicities,
  and CGM properties in broad agreement with observations.
- **Illustris** (Vogelsberger et al. 2014; Springel et al. 2018):
  106.5 Mpc box, moving-mesh AREPO; first simulation to produce
  realistic Hubble-type morphological mix.
- **IllustrisTNG** (Springel et al. 2018; Nelson et al. 2019):
  300 Mpc flagship + 50/100 Mpc boxes; improved feedback model
  producing better match to quenched fraction, colors, and
  circumgalactic medium.
- **SIMBA** (Dave et al. 2019): 147 Mpc, GIZMO meshless-finite-mass;
  novel black-hole feedback (jet + radiative) reproducing quenched
  massive galaxies.
- **FIRE-2** (Hopkins et al. 2018): zoom-in simulations resolving
  giant molecular clouds; star formation and feedback emergent rather
  than calibrated; produces realistic dwarf-galaxy diversity.
- **Auriga** (Grand et al. 2017): 30 Milky Way-mass zoom-ins with
  AREPO; detailed comparisons to Gaia data on streams and halo.
- **Horizon-AGN** (Dubois et al. 2014): RAMSES AMR, 100 Mpc;
  focused on black-hole-galaxy co-evolution.
- **COLIBRE** (Villaescusa-Navarro et al. 2021): pressure-entropy
  SPH in GIZMO; massive-neutrino and high-z focus.

### 5.3 Next-generation campaigns

- **FLAMINGO** (Kugel et al. 2023): 1 Gpc boxes at 5040³ and beyond;
  calibrated to cluster gas fractions and SZ power; probes
  baryonic-feedback uncertainty in cosmological constraints.
- **MillenniumTNG** (Pakmor et al. 2023; Hernquist et al. 2023):
  740 Mpc AREPO-MHD boxes at ~10¹⁰ particles; full physics + MHD.
- **Astrid** (Bird et al. 2022): 250 Mpc, MP-Gadget; focused on
  black-hole demographics and high-z quasars.
- **TNG-Cluster** (Nelson et al. 2024): 1.5 Gpc volume with
  cluster-resolved zooms.
- **CAMELS** (Villaescusa-Navarro et al. 2021): 1000+ 25 Mpc
  simulations varying feedback parameters — designed for
  machine-learning emulation and parameter-constraint studies.

## 6. Observational Validation

Cosmological simulations are validated against:

- **Galaxy stellar mass function** (z=0–8): the primary calibration
  target; all modern simulations match it by construction or close.
- **Galaxy colors / star formation rates**: quenched fraction vs.
  stellar mass, specific SFR distribution, color-magnitude diagram.
- **Size-mass relation**: disk scale lengths vs. stellar mass.
- **Metallicities**: mass-metallicity relation, [α/Fe] ratios.
- **Gas content**: HI/H2 masses, molecular-gas fractions.
- **CGM/IGM**: Lyα forest, O VI/OVII absorption, SZ signals,
  X-ray emission from clusters.
- **Large-scale structure**: galaxy clustering (2PCF), BAO scale,
  void statistics, cosmic-web classification.
- **High-z probes**: Lyman-break galaxies, quasar host halos, cosmic
  reionization morphology.
- **Internal dynamics**: rotation curves, velocity dispersions,
  Tully–Fisher relation.

**Synthetic observations** — forward modeling through instrument
response, selection functions, and noise — are essential because raw
simulation outputs are not directly comparable to telescope data
(e.g., the "3D-HST" and "SDSS-IV MaNGA" mock catalogs).

## 7. Sub-grid Model Uncertainties

The dominant uncertainty in full-physics cosmological simulations is
the sub-grid model (see domain 506 §8). Key issues:

- **Feedback implementation is not unique**: thermal dumping (EAGLE),
  kinetic winds (IllustrisTNG), delayed cooling (original Illustris),
  and jet+radiative (SIMBA) produce different CGM thermodynamics
  even when tuned to the same z=0 stellar mass function.
- **Calibration degeneracy**: multiple parameter combinations can
  reproduce the same observables while differing in predictions for
  untested regimes.
- **Missing physics**: magnetic fields (now in TNG/MillenniumTNG),
  cosmic rays, dust, non-equilibrium chemistry, radiation transport
  beyond optically thin limits.
- **Resolution dependence**: AGORA project showed systematic offsets
  between codes at fixed resolution; results shift with resolution
  even when calibrated.

## 8. Statistical and Machine-Learning Applications

Cosmological simulations are increasingly used as training sets:

- **Emulators**: neural networks trained on CAMELS/other suites
  predict matter power spectrum, halo mass function, and galaxy
  properties as functions of cosmological+feedback parameters;
  enable likelihood-free inference from survey data (e.g., DES,
  LSST DESC).
- **Simulation-based inference (SBI)**: normalizing flows and
  neural posterior estimation learn p(θ|x) from simulations without
  explicit likelihoods.
- **Field-level inference**: differentiable simulators + gradient-
  based optimization for constrained realizations (e.g., BORG,
  ELUCID).

## 9. Major Scientific Contributors

- **Volker Springel** — GADGET, AREPO, Millennium, IllustrisTNG.
- **Joop Schaye / Richard Bower / Carlos Frenk** — EAGLE, galaxy
  formation theory.
- **Lars Hernquist / Mark Vogelsberger / Dylan Nelson** — Illustris,
  TNG.
- **Romain Teyssier / Sijing Shen** — RAMSES, Horizon-AGN.
- **Aurel Schneider, Rüdiger Pakmor** — AREPO-MHD, TNG.
- **Philip Hopkins** — FIRE, meshless methods.
- **Rachel Somerville, Romeel Davé** — semi-analytic and SIMBA.
- **Francisco Villaescusa-Navarro** — CAMELS, ML cosmology.
- **Klaus Dolag** — magnetic fields in cosmology.

## 10. Representative Case Studies

- **Millennium vs. SDSS** [MULTI-OBSERVATION SUPPORTED]: halo
  statistics match observations; semi-analytic galaxies reproduce
  luminosity function and clustering.
- **IllustrisTNG quenching** [MULTI-OBSERVATION SUPPORTED]: TNG
  reproduces quenched fraction vs. mass and the color bimodality;
  identifies AGN feedback as primary quenching mechanism at high mass.
- **EAGLE vs. ATLAS3D/MaNGA** [MULTI-OBSERVATION SUPPORTED]:
  galaxy sizes, colors, and metallicity gradients broadly consistent.
- **BAO in simulations** [MULTI-OBSERVATION SUPPORTED]: matter and
  galaxy power spectra show the acoustic peak at the observed scale.
- **High-z tension** [CONTESTED]: some simulations overpredict
  massive galaxies at z > 5 relative to JWST early data; feedback
  model uncertainties and observational selection effects both
  implicated.

## 11. Current Research Frontiers

- **Exascale runs** — FLAMINGO, TNG-Cluster, Astrid-2 approaching
  (Gpc)³ volumes at resolved galactic scales.
- **Radiation-hydrodynamic reionization** — coupled RT+hydro
  (e.g., THESAN, CoDa, SPHINX) modeling cosmic dawn.
- **Massive neutrinos** — now standard in modern suites.
- **Machine-learning sub-grid models** — learned closures replacing
  analytic prescriptions.
- **Digital-twin surveys** — end-to-end mocks for LSST/Rubin, Euclid,
  Roman, SKA.

## 12. Uncertainties and Limitations

- All full-physics results depend on calibrated sub-grid models;
  predictions outside the calibration manifold are extrapolations.
- Halo mass function at low masses (~10⁸–10¹⁰ M☉) remains uncertain
  due to baryonic effects and resolution.
- Assembly bias and environment dependence are model-sensitive.
- Comparison with observations requires forward modeling; naive
  comparisons can be misleading.

## 13. Unsolved Problems

- First-principles star formation and feedback efficiency.
- The nature of dark matter (CDM vs. WDM vs. SIDM vs. fuzzy DM) —
  simulations provide testable predictions for each.
- Reionization topology and timing vs. CMB/21cm constraints.
- The origin of ultra-massive black holes at z > 6.
- Small-scale tensions (cusp-core, missing satellites, too-big-to-fail).

## A.1 Power spectrum to particle displacements

1. Compute the linear matter power spectrum P(k) at z_init using
   CAMB/CLASS, normalized to σ₈ and n_s.
2. Generate Gaussian random phases and amplitudes on a k-space grid.
3. Displace particles from a uniform (glass or grid) distribution
   using the Zel'dovich approximation:

       x(q, t) = q + D(t) ∇_q φ(q),

   where q is the Lagrangian (initial) position, D(t) the linear
   growth factor, and φ the gravitational potential from Poisson's
   equation ∇²φ = δ (in comoving coordinates with appropriate
   factors of 2πGρ̄).

4. Assign velocities v = a·f·H·∇φ (the linear-theory peculiar
   velocity), where f = dlnD/dlna is the growth rate.

The glass (quiet-start) configuration minimizes initial Poisson
noise compared to a simple grid; codes like 2LPTic, MUSIC, and
grafic-2 implement this with second-order Lagrangian perturbation
theory (2LPT) corrections that reduce transient errors from
nonlinear evolution before z_init.

## A.2 Resolution and box-size trade-offs

The fundamental constraint is mass resolution: a simulation with N
particles in a box of side L has particle mass

    m_p = Ω_m ρ_crit,0 L³ / N.

For a (100 Mpc/h)³ box with 1024³ particles, m_p ≈ 10⁸ M_⊙/h —
barely enough to resolve a Milky Way-mass halo (M ~ 10¹² M_⊙/h
contains ~10⁴ particles, marginal for internal structure). Larger
boxes (1 Gpc/h) capture rare massive clusters but sacrifice
resolution; zoom-in (nested) simulations refine a region of interest
to higher resolution while keeping the large-scale tidal field from
the parent box.

======================================================================
APPENDIX B — THE HYDRODYNAMICS COUPLING
======================================================================

Dark matter is collisionless (N-body); baryons are collisional gas
(hydro). The coupling strategies:

- **Eulerian AMR:** RAMSES, ENZO, ART — gas on a static/adaptive
  Cartesian grid, refined where density or gradients exceed
  thresholds. Excellent shock capturing; refinement criteria must
  be tuned to avoid over/under-refinement.
- **Lagrangian mesh-free:** GIZMO (SPH or meshless finite-mass),
  AREPO moving-mesh — gas particles move with the flow, avoiding
  advection errors. AREPO's Voronoi tessellation gives it
  quasi-Lagrangian geometry with Eulerian shock-capturing.
- **Moving-mesh (AREPO):** the mesh moves with the fluid velocity,
  so the Riemann problem is solved in the local rest frame —
  dramatically reducing advection errors for bulk flows.
- **SPH:** smoothed-particle hydrodynamics — entirely Lagrangian,
  no grid; suffers from tensile instability and poor shock
  resolution without modern fixes (pressure-entropy formulation,
  artificial conductivity). GADGET's SPH mode and GIZMO's SPH
  mode implement these corrections.

## B.1 Radiative cooling and heating

Gas cooling is implemented via lookup tables or on-the-fly
calculations: at each timestep the code interpolates cooling rate
Λ(T, Z, n_H) from precomputed tables (e.g., CLOUDY, MAPPINGS) or
integrates a simplified network. Photo-heating from the UV
background (Haardt & Madau 2012 model) is applied as a heating
term. The cooling implementation strongly affects galaxy properties
— overly efficient cooling produces too many stars; the standard
fix is feedback (below).

======================================================================
APPENDIX C — SUB-GRID PHYSICS: THE "MESSY" PART
======================================================================

Cosmological volumes cannot resolve the scales where star formation,
supernovae, and AGN feedback operate. Sub-grid prescriptions
parametrize these processes:

## C.1 Star formation

The Kennicutt–Schmidt law relates star formation rate surface
density to gas surface density: Σ_SFR ∝ Σ_gas^1.4. In simulations
this is implemented as a probabilistic conversion of gas particles
into star particles when gas density exceeds a threshold
(n ~ 0.1–1 cm⁻³) and the gas is self-gravitating/Jeans-unstable.
The star particle inherits the gas particle's mass and metallicity.

## C.2 Stellar feedback

- **Supernovae:** deposit thermal energy and metals into the ISM.
  The "blastwave" or "kinetic" feedback schemes prevent immediate
  radiative losses by either delaying cooling or injecting momentum.
  Without feedback, simulated galaxies are far too massive and
  compact.
- **Stellar winds:** continuous mass/energy/momentum injection
  from massive stars.
- **AGS/AGN feedback:** black hole accretion and jets; implemented
  via Bondi-Hoyle accretion or torque-limited models, with energy
  injected thermally or kinetically. Critical for quenching star
  formation in massive galaxies.

## C.3 Chemical enrichment

Stars produce and eject metals (C, N, O, Fe, etc.); the simulation
tracks multiple species through stellar yields (e.g., Nomoto et al.
SN yields, AGB yields). The metallicity affects cooling rates and
hence star formation — a coupled feedback loop that must be
integrated self-consistently.

======================================================================
APPENDIX D — HALO FINDING AND MERGER TREES
======================================================================

## D.1 Friends-of-friends (FoF)

The standard halo finder links particles separated by less than
b × mean interparticle separation (b = 0.2 typical). FoF is fast
(O(N log N) with a KD-tree) but can link separate halos through
filaments; the linking length choice trades completeness vs purity.

## D.2 SUBFIND and phase-space finders

SUBFIND identifies gravitationally bound substructures within FoF
halos using an iterative unbinding procedure: remove particles with
positive total energy, recompute the potential, repeat until
convergence. This finds satellite galaxies and subhalos. Phase-space
finders (VELOCIraptor, ROCKSTAR) use positions + velocities and
handle unrelaxed/multimodal systems better.

## D.3 Merger trees

Linking halos across snapshots by particle ID membership builds
the merger history — essential for semi-analytic models and for
comparing to observed galaxy evolution. The main halo in each FoF
group is the most massive; subhalos are tracked through accretion
and stripping.

======================================================================
APPENDIX E — ANALYSIS AND COMPARISON TO OBSERVATIONS
======================================================================

- **Halo mass function:** compare the abundance of halos vs mass to
  analytic predictions (Press–Schechter, Tinker et al. 2008 fit).
- **Galaxy stellar mass function:** requires mock catalogs — populate
  halos with galaxies via abundance matching or semi-analytic models.
- **Clustering:** compute the two-point correlation function of
  halos/galaxies and compare to SDSS/eBOSS/DESI measurements.
- **Scaling relations:** Tully–Fisher, Faber–Jackson, mass–metallicity,
  size–mass — these are the key tests of feedback prescriptions.
- **Synthetic observations:** project simulation data into mock
  images/spectra (e.g., with SKIRT for dust radiative transfer,
  or simple stellar population synthesis) for direct comparison to
  surveys.

The CAMELS project (25 cosmological simulations varying Ω_m, σ₈,
and feedback parameters) provides a training set for machine-learning
emulators that predict observables from simulation parameters —
the current state-of-the-art for simulation-based inference.

======================================================================
APPENDIX F — TIME STEPPING AND DYNAMICAL RANGE
======================================================================

Cosmological simulations span ~10 orders of magnitude in timescale:

- The Hubble time t_H ~ 13.8 Gyr sets the total evolution time.
- Halo dynamical times t_dyn ~ 1/√(Gρ̄) ~ 100 Myr for galaxies,
  ~10 Myr for clusters.
- Gas cooling times can be ≪ 1 Myr in dense regions.
- Star formation and feedback operate on ~10⁴–10⁶ yr timescales.

The CFL condition for hydro sets Δt ~ Δx/c_s, which for kpc-resolution
gas at T ~ 10⁴ K gives Δt ~ 10⁴–10⁵ yr — meaning a 10 Gyr simulation
needs ~10⁵–10⁶ hydro steps. This is why sub-grid models are
*statistical*: they represent unresolved processes as probabilities
or rates rather than resolving them explicitly.

Dark matter N-body timesteps are typically ~10⁷–10⁸ yr (a small
fraction of the local dynamical time), much longer than hydro steps.
Codes use individual or block timesteps for DM particles to avoid
wasting computation on particles in voids.

## F.1 Refinement criteria

AMR codes refine based on:

- **Density thresholds** — refine where ρ_gas > n_thresh.
- **Jeans length** — refine so that Δx < λ_J/4–10 (Truelove criterion)
  to resolve gravitational fragmentation.
- **Gradient/shock detectors** — refine where ∇·v or pressure jumps
  are large.
- **Lagrangian region** — refine a fixed Lagrangian volume (zoom-in).

The refinement must be aggressive enough to resolve the physics but
not so aggressive that the timestep collapses. Most codes limit the
maximum refinement level (e.g., 10–15 levels → Δx_min ~ 100 pc–1 kpc
in a 100 Mpc box) and the total cell count.

======================================================================
APPENDIX G — PUBLIC SIMULATION SUITES AND DATA RELEASES
======================================================================

- **IllustrisTNG** (TNG50, TNG100, TNG300): AREPO moving-mesh,
  ~10⁹–10¹⁰ particles, public data release with halo/galaxy catalogs
  and merger trees.
- **EAGLE** (RefL100, RefL050, Recal): SPH GADGET variant,
  calibrated to reproduce the galaxy stellar mass function and
  size–mass relation.
- **SIMBA** (m100, m50): GIZMO meshless finite-mass, includes
  dust physics and black hole feedback.
- **FIRE-2**: feedback-dominated zoom-in simulations of individual
  galaxies, resolving the ISM down to ~1 pc.
- **MillenniumTNG**: updated Millennium simulation with TNG physics.
- **FLAMINGO**: large-volume (up to 2.8 Gpc) simulations for cluster
  cosmology.
- **CAMELS**: 25 small boxes designed for ML emulation.

Each suite makes different trade-offs between volume, resolution,
and sub-grid physics; cross-comparisons (e.g., the nIFTy cluster
comparison project) reveal how sensitive results are to code and
prescription choices.

## G.1 Data formats and access

Most suites provide halo catalogs (FoF + SUBFIND) in HDF5, merger
trees in separate files, and (for some) particle data. The `yt`
and `pynbody` packages read these formats; dedicated APIs exist for
TNG (`tng_api`) and EAGLE (`EAGLE database`). Data volumes range
from ~TB (TNG100) to ~PB (particle-level access) — most users work
with halo/galaxy catalogs, not raw particles.

======================================================================
APPENDIX H — CONVERGENCE AND RESOLUTION TESTS
======================================================================

A cosmological simulation is "converged" when the quantities of
interest are insensitive to further increases in resolution. Standard
tests:

- **Resolution study:** run the same initial conditions at 2–3
  resolution levels (e.g., 512³, 1024³, 2048³ particles) and compare
  halo mass function, galaxy stellar mass function, and star formation
  history. Convergence is typically achieved for halos resolved with
  >~500–1000 particles; below this, two-body relaxation and
  discreteness effects dominate.
- **Box-size study:** compare different box sizes to check that
  missing large-scale power doesn't bias small-scale results. The
  standard result is that boxes ≳100 Mpc/h are needed for unbiased
  galaxy statistics; smaller boxes miss cluster-scale tides.
- **Sub-grid sensitivity:** vary feedback parameters (e.g., wind
  velocity, AGN heating efficiency) and measure the spread in
  observables. This is not "convergence" in the numerical sense but
  quantifies model uncertainty — the dominant uncertainty in
  modern cosmological simulations.
- **Code comparison:** run the same problem with different codes
  (AREPO vs GADGET-SPH vs RAMSES) and compare. The AGORA project
  and the nIFTy cluster comparison found agreement at the ~10–20%
  level for global quantities but larger differences in internal
  structure — highlighting that "convergence" is code-dependent.

## H.1 Resolution requirements by science goal

| Science goal | Required mass resolution | Box size | Example |
|--------------|------------------------|----------|---------|
| Cluster cosmology | ~10⁹ M_⊙/h | 1–3 Gpc/h | FLAMINGO, TNG-Cluster |
| Galaxy formation | ~10⁶–10⁷ M_⊙/h | 50–100 Mpc/h | TNG100, EAGLE |
| Dwarf galaxies | ~10⁴–10⁵ M_⊙/h | 10–25 Mpc/h | FIRE, Auriga |
| Reionization | ~10⁵–10⁶ M_⊙/h | 50–200 Mpc/h | CoDa, THESAN |
| Cosmic web / LSS | ~10⁹–10¹⁰ M_⊙/h | 1–5 Gpc/h | MillenniumTNG |

The mass resolution determines the smallest halo that can be
resolved; the box size determines the largest scale and the number
of rare objects. These are in tension — larger boxes sacrifice
resolution for fixed particle count.

======================================================================
APPENDIX I — WORKED EXAMPLE: ZOOM-IN INITIAL CONDITIONS WITH MUSIC
======================================================================

A typical zoom-in workflow using the MUSIC code (Hahn & Abel 2011):

    # 1. Generate the full-box linear density field at z_init
    music -i param.txt
    
    # 2. param.txt specifies:
    #    - Box size and particle count for the coarse grid
    #    - Lagrangian region (center + radius) to refine
    #    - Number of refinement levels (typically 2-3)
    #    - Output: particle positions, velocities, masses
    
    # 3. MUSIC produces a hierarchy of nested grids; the refined
    #    region has higher mass resolution but the same large-scale
    #    tidal field as the parent box
    
    # 4. Convert to GADGET/AREPO format and run

The key advantage of MUSIC over simpler methods is that it uses
second-order Lagrangian perturbation theory (2LPT), which reduces
transient errors from the Zel'dovich approximation by ~an order of
magnitude — important because the initial conditions are set at
z ~ 50–100 where nonlinear evolution is still modest but not
negligible.

## I.1 Zoom region selection

The Lagrangian region must be large enough to contain the target
halo at z = 0 *plus* its surrounding large-scale structure. A
common rule of thumb is to select a region ~5–10× the expected
virial radius of the target halo at z_init. If the region is too
small, tidal forces from outside are under-resolved and the halo's
mass assembly history is biased. The MUSIC documentation recommends
checking that the Lagrangian region doesn't cross periodic
boundaries and that the coarse grid resolves the region with at
least ~32³ cells.
## 14. Bibliography

### Books and reviews
- Mo, H., van den Bosch, F. C., & White, S. D. M. (2010). *Galaxy
  Formation and Evolution*. Cambridge University Press.
- Vogelsberger, M., et al. (2020). Cosmological simulations of galaxy
  formation. *Nature Reviews Physics*, 2, 42–66.
- Kravtsov, A., & Borgani, S. (2012). Formation of galaxy clusters.
  *ARA&A*, 50, 353–411.

### Original papers (selected)
- Springel, V., et al. (2005). Simulating the joint evolution of the
  black holes and galaxies. *Nature*, 435, 629–636 (Millennium).
- Schaye, J., et al. (2015). The EAGLE project. *MNRAS*, 446, 521–554.
- Crain, R. A., et al. (2015). The EAGLE simulations of galaxy
  formation. *MNRAS*, 450, 1937–1960.
- Vogelsberger, M., et al. (2014). Introducing the Illustris Project.
  *MNRAS*, 444, 1518–1547.
- Springel, V., et al. (2018). First results from the IllustrisTNG
  simulations. *MNRAS*, 475, 676–698.
- Nelson, D., et al. (2019). The IllustrisTNG simulations: Public data
  release. *Computational Astrophysics and Cosmology*, 6, 2.
- Dave, R., et al. (2019). SIMBA: Cosmological simulations with black
  hole feedback. *MNRAS*, 486, 2827–2861.
- Hopkins, P. F., et al. (2018). FIRE-2 simulations. *MNRAS*, 480,
  800–863.
- Grand, R. J. J., et al. (2017). The Auriga Project. *MNRAS*, 467,
  1791–1819.
- Dubois, Y., et al. (2014). Horizon-AGN. *MNRAS*, 444, 1453–1468.
- Villaescusa-Navarro, F., et al. (2021). CAMELS. *ApJ*, 915, 71.
- Kugel, R., et al. (2023). The FLAMINGO project. *MNRAS*, 526, 6103–6127.
- Pakmor, R., et al. (2023). The MillenniumTNG Project. *MNRAS*, 524,
  2539–2560.
- Bird, S., et al. (2022). The Astrid Simulation. *MNRAS*, 512,
  3703–3723.
- Klypin, A., et al. (2011). The Bolshoi simulation. *ApJ*, 740, 102.
- Diemand, J., et al. (2008). The Via Lactea simulation. *Nature*,
  454, 735–738.
- Navarro, J. F., Frenk, C. S., & White, S. D. M. (1996). The structure
  of cold dark matter halos. *ApJ*, 462, 563–575.
- Planck Collaboration (2020). Planck 2018 results. *A&A*, 641, A6.
- Springel, V. (2010). E pur si muove. *MNRAS*, 401, 791–851.

### Catalogues/data releases
- IllustrisTNG public data (Nelson et al. 2019); EAGLE database;
  SIMBA data release; CAMELS suite (camels.readthedocs.io); FLAMINGO
  data release.

## 15. Glossary

- **ΛCDM** — Lambda cold dark matter concordance cosmology.
- **N-body** — particle gravity simulation.
- **Sub-grid model** — unresolved-physics prescription.
- **Feedback** — energy/momentum injection from stars/AGN.
- **Merger tree** — halo assembly history extracted from snapshots.
- **Power spectrum P(k)** — statistical description of density
  fluctuations.
- **σ₈** — rms density fluctuation on 8 Mpc/h scales.
- **BAO** — baryon acoustic oscillations.
- **CGM** — circumgalactic medium.
- **Synthetic observation** — simulated telescope data product.
- **Emulator** — fast surrogate model of simulation outputs.
- **Zoom simulation** — high-resolution region embedded in large box.
- **Glass initial conditions** — perturbed glass particle distribution.

## 16. Equation and Symbol Index

- Friedmann: H² = (8πG/3)ρ − kc²/a² + Λc²/3.
- Poisson (comoving): ∇²_x Φ = 4πG a²(ρ−ρ̄).
- Growth: δ ∝ D(z); P(k,z) ∝ D²(z)P(k,0).
- Schmidt law: Ṁ_* = ε_SF ρ_gas/t_dyn.
- Bondi accretion: Ṁ_B = 4πλ(GM)²ρ/c_s³.
- Hubble parameter: H = ȧ/a [s⁻¹].
- Scale factor: a(t), normalized to 1 today.

## 17. Suggested Further Study

- Mo, van den Bosch & White (2010) for galaxy formation theory.
- Vogelsberger et al. (2020) for a comprehensive review.
- The IllustrisTNG and EAGLE methods papers for detailed sub-grid
  prescriptions.
- CAMELS papers for the simulation+ML paradigm.
- The FLAMINGO and TNG-Cluster papers for next-generation practice.

======================================================================
APPENDIX A — INITIAL CONDITIONS GENERATION
======================================================================

Cosmological simulations start from a Gaussian random field of
density fluctuations extrapolated to the initial redshift (typically
z ~ 100–200 for N-body, lower for hydro). The standard pipeline:


## Extended Application — Cosmological Simulations in Practice

Cosmological simulations are essential for understanding
structure formation, galaxy evolution, and the large-scale
structure of the universe. They solve the coupled equations
of gravity, hydrodynamics, and galaxy formation.

**The methods** include: (1) N-body simulations (dark matter
only); (2) hydrodynamic simulations (gas + dark matter);
and (3) semi-analytic models (analytic prescriptions for
galaxy formation on top of N-body simulations).

**The major simulations** include: Millennium (2005),
Illustris (2014), EAGLE (2015), IllustrisTNG (2018), and
FLAMINGO (2023). Each has different resolutions, physics,
and scientific goals.

**The physics** includes: gravity (Newtonian or relativistic),
hydrodynamics (SPH or grid-based), radiative cooling, star
formation, feedback (stellar and AGN), and chemical evolution.
The implementation of these processes is a major source of
uncertainty.

**The applications** include: (1) testing cosmological models;
(2) predicting galaxy properties; (3) interpreting
observations; and (4) generating mock catalogs for survey
design.

Cosmological simulations thus provide the theoretical
framework for understanding structure formation and galaxy
evolution, complementing analytical theory and observations.

## Synthesis — The Computational Frontier

These computational methods — Bayesian inference, numerical
relativity, cosmological simulations, MHD, N-body, hydrodynamics,
radiation transport, and stellar evolution — are not isolated
tools but components of an integrated computational framework
for astrophysics. They enable simulations of systems that
cannot be studied analytically, provide the theoretical
foundation for interpreting observations, and drive the
frontier of astrophysical research. The future of computational
astrophysics lies in combining these methods with machine
learning and exascale computing to tackle the most complex
problems in the field.
