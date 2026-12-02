---
domain_id: AA-22-392
title: Dark Matter Simulations
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dark_sector_gapfill_agent
evidence_labels: [MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/22_DARK_MATTER_AND_DARK_ENERGY/dark_matter_simulations.md
document_type: document
last_reviewed: 2026-11-24
---

# Dark Matter Simulations

## Abstract

Dark matter simulations are computational models that follow the
gravitational evolution of dark matter and baryons in the expanding
universe. They are essential for testing cosmological models, predicting
galaxy and halo properties, and interpreting observations. Simulations
range from pure dark-matter N-body runs to full hydrodynamical models
that include gas, stars, and feedback. Major simulations include the
Millennium Simulation, Illustris, EAGLE, Via Lactea, Aquarius, and
modern zoom-in simulations. They have established the cold-dark-matter
paradigm, revealed small-scale tensions, and provided the framework for
galaxy formation. Dark matter simulations are UNCONFIRMED as complete
models because they depend on assumptions about dark-matter physics,
baryonic feedback, and numerical resolution.

**Keywords:** dark matter simulation, N-body simulation, cosmological
simulation, halo formation, Millennium Simulation, Illustris, EAGLE,
Via Lactea, Aquarius, feedback, halo profile.

## 1. Definition and Scope

Dark matter simulations use numerical methods to solve the equations of
gravity and, in some cases, hydrodynamics. They follow the evolution of
dark matter particles, gas, stars, and black holes in an expanding
universe. The goal is to predict the distribution and properties of
halos, galaxies, and large-scale structure.

This file covers:

- The role of simulations in dark-matter research;
- N-body methods and cosmological initial conditions;
- Major simulation projects and their results;
- Predictions for halo profiles, substructure, and galaxy formation;
- Small-scale tensions and baryonic feedback;
- Limitations and future directions.

Simulations are models, not direct observations. Their predictions are
STRONGLY SUPPORTED INCOMPLETE because they depend on assumptions and
numerical resolution.

## 2. Historical Development

The first cosmological simulations were performed in the 1970s–1980s
using simple N-body methods. Early simulations showed that dark matter
could form halos and large-scale structure through hierarchical
merging.

The 1990s saw the development of more sophisticated simulations and the
formulation of the cold-dark-matter paradigm. The Millennium Simulation
(2005) was a landmark project that simulated a large cosmological volume
with high resolution, providing a detailed picture of halo formation
and galaxy clustering.

In the 2010s, hydrodynamical simulations such as Illustris and EAGLE
included gas, star formation, and feedback, producing realistic galaxy
populations. High-resolution zoom-in simulations such as Via Lactea and
Aquarius resolved the internal structure of Milky Way–mass halos.

Modern simulations continue to improve resolution and physics, but they
remain limited by computational resources and uncertainties in baryonic
feedback.

## 3. Physical Principles

### 3.1 N-body methods

N-body simulations represent dark matter as a set of particles that
interact through gravity. The equations of motion are solved using
tree codes, particle–mesh methods, or adaptive mesh refinement.

The gravitational force is softened on small scales to avoid numerical
divergences. The softening length is chosen to resolve the smallest
structures of interest while maintaining computational efficiency.

### 3.2 Initial conditions

Initial conditions are generated from the primordial power spectrum,
which is predicted by inflation and constrained by the CMB. The power
spectrum depends on cosmological parameters such as $\Omega_m$,
$\Omega_\Lambda$, $h$, and $\sigma_8$.

Simulations start at high redshift ($z\sim100$) and evolve to the
present day. The initial conditions include density fluctuations and
velocity fields consistent with the chosen cosmology.

### 3.3 Halo finding

Halos are identified in simulations using algorithms such as Friends-of-
Friends (FoF) or spherical overdensity (SO). The halo mass function,
concentration, and substructure are measured from the simulation
output.

### 3.4 Hydrodynamics and feedback

Hydrodynamical simulations include gas dynamics, radiative cooling,
star formation, and feedback from supernovae and active galactic nuclei.
These processes affect the distribution of baryons and can alter the
dark-matter distribution through gravitational coupling.

## 4. Major Simulation Projects

### 4.1 Millennium Simulation

The Millennium Simulation (Springel et al. 2005) simulated a cosmological
volume of $500\,h^{-1}$ Mpc on a side with $2160^3$ dark-matter particles.
It provided a detailed picture of halo formation, galaxy clustering,
and the large-scale structure of the universe.

### 4.2 Illustris

Illustris (Vogelsberger et al. 2014) was a hydrodynamical simulation that
included gas, star formation, and feedback. It produced realistic galaxy
populations and matched many observed properties of galaxies.

### 4.3 EAGLE

EAGLE (Schaye et al. 2015) was another hydrodynamical simulation that
used a different feedback model. It produced realistic galaxy populations
and matched observations of galaxy masses, sizes, and star-formation
rates.

### 4.4 Via Lactea and Aquarius

Via Lactea and Aquarius were high-resolution zoom-in simulations of
Milky Way–mass halos. They resolved the internal structure of halos,
including subhalos and density profiles, providing tests of the
cold-dark-matter paradigm.

### 4.5 Modern simulations

Modern simulations such as IllustrisTNG, EAGLE-XL, and others continue
to improve resolution and physics. They are used to study galaxy
formation, black-hole growth, and the effects of feedback.

## 5. Predictions and Results

### 5.1 Halo profiles

CDM simulations predict cuspy halo profiles described by the NFW
profile. However, the inner regions of halos are sensitive to resolution
and baryonic physics. Observations of dwarf galaxies often show cored
profiles, producing the core–cusp tension.

### 5.2 Substructure

CDM simulations predict abundant subhalos. The number and distribution
of subhalos depend on the halo mass and resolution. The missing-
satellites problem arises because the predicted number of subhalos
exceeds the observed number of satellite galaxies.

### 5.3 Galaxy formation

Hydrodynamical simulations predict the formation of galaxies through
gas cooling, star formation, and feedback. The resulting galaxy
populations match many observed properties, but discrepancies remain,
especially for dwarf galaxies and low-mass halos.

### 5.4 Large-scale structure

CDM simulations reproduce the observed large-scale structure, including
filaments, sheets, and voids. The clustering of galaxies and the
matter power spectrum are consistent with observations.

## 6. Small-Scale Tensions

### 6.1 Core–cusp

CDM predicts cuspy halo profiles, but observations often show cored
profiles. Baryonic feedback can produce cores, but the magnitude of the
effect is uncertain.

### 6.2 Missing satellites

CDM predicts more subhalos than observed satellite galaxies. The
missing-satellites problem may be resolved by suppression of star
formation in low-mass halos or by observational selection effects.

### 6.3 Too-big-to-fail

The most massive subhalos in CDM simulations are denser than the
observed dwarf galaxies. This is the too-big-to-fail problem. It may be
resolved by baryonic feedback or by modifications to the dark-matter
model.

## 7. Limitations

### 7.1 Resolution

Simulations are limited by computational resources. Higher resolution
requires more particles and smaller time steps, which is computationally
expensive. The smallest resolved structures are typically of order
kiloparsecs.

### 7.2 Baryonic physics

Baryonic feedback is uncertain. Different feedback models predict
different outcomes, and the true feedback physics is not well known.
This affects the distribution of baryons and the dark-matter profile.

### 7.3 Dark-matter physics

Simulations assume a specific dark-matter model, usually cold dark
matter. If dark matter is warm, self-interacting, or ultralight, the
predictions change. Simulations of alternative dark-matter models are
less mature than CDM simulations.

## 8. Future Directions

Future simulations will improve resolution, physics, and statistics.
They will include more realistic feedback, magnetic fields, and cosmic
rays. They will also simulate alternative dark-matter models to test
their predictions.

The next generation of simulations will be used to interpret data from
JWST, Rubin/LSST, Euclid, and Roman, providing a framework for testing
the dark-matter paradigm.

## 9. Current Status

Dark matter simulations are essential tools for testing cosmological
models and interpreting observations. They have established the CDM
paradigm and revealed small-scale tensions. They remain models, not
direct observations, and their predictions depend on assumptions.

## 10. Unsolved Problems

- The particle identity of dark matter remains unknown.
- The small-scale tensions are not fully resolved.
- The role of baryonic feedback is uncertain.
- The abundance of low-mass subhalos is uncertain.
- The connection between simulations and observations is incomplete.

## 11. Interdisciplinary Connections

Dark matter simulations connect to:

- **Cosmology:** structure formation, CMB, large-scale structure;
- **Astrophysics:** galaxy formation, halo profiles, clusters;
- **Particle physics:** dark-matter candidates, self-interactions;
- **Computational physics:** N-body methods, hydrodynamics, feedback.

## 12. Synthesis

Dark matter simulations are essential tools for testing the CDM paradigm
and interpreting observations. They have established the standard model
of structure formation and revealed small-scale tensions. They remain
models with uncertainties, but they are indispensable for understanding
the universe.

## Appendix A — Expanded Coverage (2026-11-24 depth pass)

### A1. N-body algorithms in detail

Cosmological N-body integration solves

$$\ddot{\mathbf{x}}_i = -\nabla\Phi(\mathbf{x}_i) =
-\sum_{j\neq i} Gm_j\frac{\mathbf{x}_i-\mathbf{x}_j}
{|\mathbf{x}_i-\mathbf{x}_j|^3+\epsilon^2_{\rm soft}}$$

with a Plummer-softened denominator $\epsilon_{\rm soft}$ chosen at
roughly the mean interparticle separation in the densest regions of
interest. State-of-the-art codes (GADGET-4, AREPO, PKDGRAV3,
SWIFT, ChaNGa, HACC) split the force into a long-range particle–mesh
(PM) or multipole (tree) component and a short-range direct-sum
component: PM handles modes smoother than the grid cell, the tree
or fast multipole method handles intermediate scales, and direct
summation (often GPU-accelerated, e.g., in PKDGRAV3's ``FMM'' or in
GADGET's ``TreePM'') handles close encounters (THEORETICALLY DERIVED;
standard algorithmic cosmology). Time stepping is hierarchical:
particles in dense regions take steps as small as
$\sim10^{-3}$ of the Hubble time while void particles take steps of
order the Hubble time, with criteria based on the local dynamical
time $t_{\rm dyn}=1/\sqrt{G\rho}$ and on acceleration. Force
accuracy is typically controlled to <1% by opening-angle criteria in
the tree (MULTI-OBSERVATION SUPPORTED as a numerical-standard
statement — the accuracy claims are verified by convergence tests,
not by observation).

The particle-mass resolution sets the smallest halo that can be
trusted: a rule of thumb requires ≥100–1000 particles per halo for
a converged $V_{\rm max}$ and ≥10,000 for a converged density
profile inside the scale radius. For a $10^{12}\,M_\odot$ halo in a
$L=100$ Mpc/h box with $N=2048^3$ particles, $m_{\rm p}\approx
4\times10^7\,M_\odot$, so halos below $\sim10^{10}\,M_\odot$ are
under-resolved (THEORETICALLY DERIVED estimate). This is why
cosmological boxes and zoom-in re-simulations coexist in the field:
the former calibrate large-scale statistics, the latter resolve
individual galaxies.

### A2. Initial conditions

Initial conditions are generated at $z_{\rm ini}\sim50$–$200$ by
displacing particles from a uniform grid or glass-like distribution
according to the linear density field extrapolated forward by
second-order Lagrangian perturbation theory (2LPT), which captures
mode coupling that first-order Zel'dovich displacements miss
(THEORETICALLY DERIVED; codes include 2LPTic, MUSIC, and
MonofonIC). The input power spectrum is computed with Boltzmann
codes (CAMB, CLASS) for the chosen cosmology, including massive
neutrinos and dark-energy perturbations where relevant. The same
random-phase Gaussian field must be used consistently between
different physics variants if one wants to isolate the effect of,
say, self-interacting dark matter — a practice called "paired"
simulations, which reduces cosmic variance in comparisons by
factors of several (MULTI-OBSERVATION SUPPORTED as standard
practice in modern comparison projects such as the CAMELS
suite).

### A3. Halo finding and substructure

Halos are identified either by friends-of-friends (FOF) linking
particles within $b=0.2$ times the mean interparticle separation,
or by spherical-overdensity (SO) finders that grow spheres until
the mean interior density reaches $\Delta\times\rho_{\rm crit}$
(e.g., $\Delta_{200}\approx200$ for $M_{200}$). Modern pipelines
run both and cross-check: FOF is fast and finds irregular
progenitors, SO gives clean masses for comparison with
observations. Subhalos are found with SUBFIND (which identifies
local overdensities in the FOF group) or Rockstar (which uses
6-D phase-space information and is more robust for tidally
stripped systems). The distinction matters: a subhalo's bound
mass can be an order of magnitude smaller than the mass of its
FOF parent, and using the wrong definition biases comparisons
with lensing and stellar-kinematic masses (MULTI-OBSERVATION
SUPPORTED as a methodological consensus).

### A4. Hydrodynamics and galaxy formation

Baryonic simulations add gas dynamics (smoothed-particle
hydrodynamics in GADGET/EAGLE, moving-mesh in AREPO/IllustrisTNG,
or mesh-free Godunov schemes in FIRE/PKDGRAV-based codes) coupled
to radiative cooling, star formation, and feedback. The
computational cost of adding baryons is roughly an order of
magnitude over gravity alone, and the physical cost is far higher:
the star-formation law, initial mass function, and feedback
couplings are calibrated or tuned to reproduce the stellar mass
function and galaxy sizes, which means predictions for the
*internal* structure of dwarfs carry substantial modeling
uncertainty (STRONGLY SUPPORTED INCOMPLETE). Modern simulations
resolve the multiphase ISM only down to $
ho\sim10^{-3}$–
$10^{-1}$ cm$^{-3}$; the molecular cloud scale ($\rho\gtrsim
10^2$ cm$^{-3}$) is unresolved even in FIRE-2 zoom-ins, which
reach $
m pc$-scale force resolution in the densest regions.

### A5. The major projects, quantified

- **Millennium Simulation** (2005): $N=2160^3\approx10^{10}$
  particles in $L=500\,h^{-1}$Mpc, $m_p\approx8.6\times10^8\,M_\odot$,
  pure N-body. Established the modern halo merger-tree paradigm
  and showed CDM predicts abundant substructure.
- **Millennium-II** (2010): $L=100\,h^{-1}$Mpc, $N=2160^3$,
  $m_p\approx6.9\times10^6\,M_\odot$ — resolved dwarf-galaxy halos.
- **Via Lactea I/II** (2008): zoom-in re-simulations of a
  Milky-Way-mass halo with $m_p\approx10^3$–$4\times10^4\,M_\odot$;
  produced the canonical subhalo catalogs used in the
  missing-satellites debate.
- **Aquarius** (2012): six independent realizations of a
  $M_{200}\approx1.7$–$2.0\times10^{12}\,M_\odot$ halo at
  $m_p\sim10^3\,M_\odot$ resolution; showed halo-to-halo scatter
  in substructure is significant and that $V_{\rm max}$-selected
  subhalo counts vary by ~30% between realizations (DIRECTLY
  OBSERVED within the simulation program).
- **EAGLE** (2015): $L=100$ Mpc, $N=1504^3$ baryon+DM particles,
  calibrated to reproduce the galaxy stellar mass function and
  sizes; predicted cored profiles in dwarfs only with strong
  feedback.
- **IllustrisTNG** (2017–2018): $L=300$ Mpc boxes at multiple
  resolution levels with updated galaxy-formation model;
  predicted diverse dwarf-galaxy kinematics and a realistic
  stellar-to-halo mass relation.
- **FIRE-2** (2018–): zoom-in simulations with explicit
  multiphase ISM and stellar feedback; produced some of the
  first simulated galaxies with central dark-matter cores of
  the observed sizes, though the efficiency required is at the
  high end of observational constraints.
- **CAMELS** (2021–): 2,184+ small-box hydrodynamic simulations
  varying six cosmological and astrophysical parameters, designed
  for machine-learning emulation of the parameter space
  (MULTI-OBSERVATION SUPPORTED as a real dataset, PRELIMINARY for
  ML-based inference results).

### A6. Resolution, convergence, and the trustworthy regime

A simulation is trustworthy only inside its convergence radius,
defined where the two-body relaxation time exceeds the Hubble time:
$r_{\rm conv}\sim(0.05$–$0.1)\,r_{\rm vir}$ for typical cosmological
boxes, smaller for higher resolution (THEORETICALLY DERIVED).
Below $r_{\rm conv}$, numerical heating artificially puffs up the
inner profile and can mimic or mask a core. The community's
standard check is convergence testing: rerun the same object at
two or more resolutions and verify that the quantity of interest
(e.g., $V_{\rm max}$, $\rho(<1$ kpc$)$) changes by less than the
claimed error. Most published claims about dwarf-galaxy halo
structure rely on zoom-in simulations that satisfy this test, but
the baryonic-physics uncertainty dwarfs the numerical one
(MULTI-OBSERVATION SUPPORTED as methodology).

### A7. Beyond CDM in simulations

Simulation codes now support a zoo of non-CDM variants: warm dark
matter (rescaled transfer functions, or particle realizations with
thermal velocities), self-interacting dark matter (Monte-Carlo
scattering with velocity-dependent cross sections, e.g., in
GADGET-4 SIDM modules), fuzzy/ultralight dark matter (Schrödinger–
Poisson solvers such as AX-GADGET, PyUltraLight, and
Arepo-based wave-hydrodynamic schemes), and interacting dark-sector
models (e.g., dark acoustic oscillations). Each variant requires
its own convergence study because the physical softening scale —
de Broglie wavelength, mean free path, or acoustic scale — replaces
the numerical one. Published comparisons typically use matched
initial conditions and paired phases to isolate the physics effect;
this is the methodology of the "Beyond-$\Lambda$CDM" comparison
programs and of suites like COLIBRE and DM-Einstein suites
(MULTI-OBSERVATION SUPPORTED as methodology; SPECULATIVE for the
interpretation of any single small-scale discrepancy).

### A8. Future: exascale and beyond

The next generation — ExaFEL-class codes running on GPU-accelerated
supercomputers, and machine-learning-accelerated emulators — targets
(1) $10^{12}$-particle boxes at $m_p\sim10^4\,M_\odot$ to resolve
MW-mass halos self-consistently, (2) sub-pc resolution in the
star-forming regions of zoom-in galaxies, and (3) real-time
parameter inference by emulating simulation outputs rather than
running a grid of models (THEORETICALLY DERIVED roadmap; PRELIMINARY
for ML emulators such as those trained on CAMELS, which already show
percent-level recovery of cosmological parameters from summary
statistics in blind tests). The decisive test will be whether
feedback-resolved simulations can simultaneously reproduce the
galaxy stellar mass function, the Tully–Fisher relation, dwarf
rotation-curve cores, and the satellite luminosity function — a
multi-objective target no current simulation fully meets
(STRONGLY SUPPORTED INCOMPLETE).

## Appendix B — Depth-expansion addendum: numerical fidelity, physics fidelity, and inference

### B1. The hierarchy of simulation problems

Dark-matter simulations operate at several distinct levels of physical
fidelity. Gravity-only N-body runs establish the collisionless halo
population: mass functions, merger trees, density profiles,
concentrations, and substructure statistics. Hydrodynamical simulations
add gas dynamics, radiative cooling, star formation, and feedback; they
are required for galaxy observables but depend on subgrid models for
processes below the resolution scale. Beyond-$\Lambda$CDM simulations
then modify the dark sector—warm velocities, self-interaction
cross sections, wave dynamics, or dark-sector drag—and test how those
changes propagate into halos and galaxies (MULTI-OBSERVATION
SUPPORTED as a methodology; the level of baryonic fidelity remains the
largest uncertainty).

A simulation result is meaningful only when its numerical errors are
smaller than the physical effect being tested. For example, an
apparent core produced by insufficient force resolution may be
indistinguishable from feedback or SIDM unless convergence tests show
that the density profile is stable under refinement. Similarly, a
predicted satellite count depends on both the dark-matter subhalo
population and the minimum halo mass capable of forming stars after
reionization. This is why modern studies report resolution studies,
paired initial conditions, and multiple feedback prescriptions rather
than a single “best” simulation (STRONGLY SUPPORTED INCOMPLETE as a
standard; individual suites differ in implementation).

### B2. Numerical methods and their characteristic errors

Collisionless N-body integration conserves phase-space structure only
approximately. Two-body relaxation, artificial two-body heating,
force softening, and time-stepping errors can alter the inner density
profile of low-mass halos. Tree codes, fast multipole methods, and
grid-based Poisson solvers trade speed against force accuracy; adaptive
refinement improves resolution in dense regions but can introduce
refinement-boundary artifacts if not carefully tested. Hydrodynamic
schemes—smoothed-particle hydrodynamics, moving-mesh methods, and
finite-volume/finite-element codes—have different dissipation,
mixing, and shock-capturing properties, so agreement between methods
is itself evidence for robustness (MULTI-OBSERVATION SUPPORTED as a
numerical methodology).

Subgrid models are the dominant systematic. Star formation is usually
implemented through a density threshold and efficiency calibrated to
reproduce the stellar mass function; feedback is represented by
kinetic winds, thermal energy, radiation pressure, cosmic rays,
magnetic fields, or combinations thereof. Because these prescriptions
are calibrated on the same observations they are meant to predict,
overfitting is a risk. The most persuasive tests are therefore
out-of-sample predictions: faint satellites, low-surface-brightness
galaxies, dwarf-galaxy kinematics, or cluster gas profiles that were
not used to tune the model (STRONGLY SUPPORTED INCOMPLETE; exact
robustness depends on the suite).

### B3. Emulators, machine learning, and the limits of acceleration

Simulation grids are too expensive to run densely across cosmological
and dark-sector parameter spaces. Emulators—Gaussian processes,
neural networks, and polynomial chaos expansions—interpolate between
simulations to predict summary statistics such as the matter power
spectrum, halo mass function, or galaxy clustering. Public efforts
including CAMELS and related suites have demonstrated that emulators
can recover parameters from synthetic observables, but their accuracy
degrades outside the training manifold and they may smooth over rare
features such as strong feedback episodes or unusual merger histories
(PRELIMINARY for precision cosmology; THEORETICALLY DERIVED as a
method).

Machine learning also changes the workflow: normalizing flows and
score-based models can generate fast mock universes, while neural
networks can infer halo properties from merger trees or identify
substructure in projected images. These tools are powerful for
searching large parameter spaces, but they are not replacements for
physical simulations. A learned surrogate inherits the assumptions and
biases of its training simulations, so claims about dark-matter
microphysics require checking that the emulator remains accurate in
the relevant regime and that its uncertainties are propagated honestly
(MULTI-OBSERVATION SUPPORTED methodological caution; SPECULATIVE for
any claim that ML has replaced simulation).

### B4. Mock observations and forward modeling

A simulation is tested against data only after being converted into an
observable. This forward-modeling step includes projection, extinction,
selection functions, instrumental noise, point-spread functions,
spectroscopic fiber assignment, and survey masks. For weak lensing, it
requires intrinsic alignments and photometric-redshift distributions;
for spectroscopy, it requires fiber collisions and redshift failures;
for 21-cm intensity mapping, it requires foreground removal and beam
convolution. Errors at this stage can be as important as errors in the
simulation itself (MULTI-OBSERVATION SUPPORTED as a survey practice).

Public mock catalogs are therefore a critical bridge between theory
and observation. They allow pipelines to be blinded, systematics to be
injected, and selection effects to be measured. A healthy comparison
program should publish not only the best-fit model but also the range
of plausible mocks and the sensitivity of conclusions to subgrid
choices. This is particularly important for dark-sector claims because
many proposed signals—subhalo gaps in streams, cores in dwarfs, or
deviations in the matter power spectrum—are close to current
observational and numerical systematics (STRONGLY SUPPORTED INCOMPLETE
for current sensitivity).

### B5. What simulations can and cannot decide

Simulations are excellent at testing consistency: given a dark-matter
model and a feedback prescription, they predict many observables that
can be compared with data. They are less decisive when the answer
depends on unresolved microphysics. For example, SIDM simulations can
show that a given cross section produces cores, but they cannot prove
that the required cross section is physically plausible or unique.
Fuzzy-dark-matter simulations can demonstrate wave interference and
soliton formation, but the mapping from particle mass to halo profile
requires assumptions about production and self-interactions.
Similarly, interacting dark-sector models can produce distinctive
clustering, but the predicted signal depends on the coupling history
through recombination and reionization (THEORETICALLY DERIVED limits;
PRELIMINARY for many specific predictions).

The most useful role of simulations in the next decade is therefore
discriminatory rather than confirmatory. They should identify the
smallest set of observables that separates baryonic feedback from
non-CDM dark matter, then quantify how survey noise and modeling
uncertainty affect that separation. If the predicted signal remains
below the joint systematics floor, the correct conclusion is not that
the model is wrong but that the test is inconclusive. This epistemic
discipline prevents simulations from becoming elaborate generators of
apparent evidence for whichever hypothesis their authors prefer
(MULTI-OBSERVATION SUPPORTED methodological standard).
## 13. Bibliography

### Reviews

- Vogelsberger, M., Marinacci, F., Torrey, P., & Puchwein, E. (2020).
  "Cosmological simulations of galaxy formation." *Nature Reviews
  Physics*, 2, 42–66.
- Crain, R. A., & van de Voort, F. (2023). "Ambiguous origins for the
  diffuse gas in galaxies." *Annual Review of Astronomy and
  Astrophysics*, 61, 473–515. [UNVERIFIED relevance to dark matter
  should be checked]
- Schaye, J., et al. (2015). "The EAGLE project: simulating the
  evolution and assembly of galaxies and their environments." *Monthly
  Notices of the Royal Astronomical Society*, 446, 521–554.

### Original papers

- Springel, V., et al. (2005). "Simulating the joint evolution of the
  large-scale structure and galaxies." *Nature*, 435, 629–636.
- Vogelsberger, M., et al. (2014). "Introducing the Illustris project:
simulating the coevolution of dark and visible matter." *Monthly
  Notices of the Royal Astronomical Society*, 444, 1518–1547.
- Schaye, J., et al. (2015). "The EAGLE project: simulating the
  evolution and assembly of galaxies and their environments." *Monthly
  Notices of the Royal Astronomical Society*, 446, 521–554.
- Diemand, J., Kuhlen, M., & Madau, P. (2007). "Formation and
  evolution of galaxy dark matter halos and their substructure." *The
  Astrophysical Journal*, 667, 859–877.
- Springel, V., et al. (2008). "The Aquarius Project: simulating the
  formation of the Milky Way." *Monthly Notices of the Royal
  Astronomical Society*, 391, 1685–1711.

### Simulation resources

- Millennium Simulation, Illustris, IllustrisTNG, EAGLE, Via Lactea,
  Aquarius, and other cosmological simulations.
- Public data releases and halo catalogs.

## 14. Glossary

- **N-body simulation:** simulation that follows the gravitational
  evolution of particles.
- **Hydrodynamical simulation:** simulation that includes gas dynamics.
- **Halo:** gravitationally bound structure formed by dark matter.
- **Subhalo:** smaller halo within a larger halo.
- **Feedback:** energy injected by stars and AGN that affects galaxy
  formation.
- **Resolution:** smallest scale resolved by the simulation.
- **Power spectrum:** statistical description of density fluctuations.
- **Halo mass function:** abundance of halos as a function of mass.

## 15. Equation and Symbol Index

- $N$: number of particles.
- $m_p$: particle mass, $M_\odot$.
- $\epsilon$: softening length, kpc.
- $z$: redshift.
- $M_{\rm halo}$: halo mass, $M_\odot$.
- $r_s$: scale radius, kpc.
- $\rho(r)$: density profile, $M_\odot$ pc$^{-3}$.
- $P(k)$: matter power spectrum.
- $\sigma_8$: rms matter fluctuation amplitude.
- $\Omega_m$: matter density parameter.

## 16. Suggested Further Study

- Read the companion files on cold dark matter, warm dark matter,
  self-interacting dark matter, and dark matter detection.
- Review the Millennium, Illustris, and EAGLE simulation papers.
- Study high-resolution halo simulations such as Via Lactea and
  Aquarius.
- Examine the effects of baryonic feedback on halo profiles.
- Compare simulation predictions with observations of dwarf galaxies
  and clusters.

---

