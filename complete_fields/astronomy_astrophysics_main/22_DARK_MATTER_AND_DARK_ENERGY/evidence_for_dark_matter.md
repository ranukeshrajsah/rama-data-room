---
domain_id: AA-22-379
title: Evidence for Dark Matter
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dark_sector_specialist
evidence_labels: [MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/22_DARK_MATTER_AND_DARK_ENERGY/evidence_for_dark_matter.md
document_type: document
last_reviewed: 2026-11-24
---

# Evidence for Dark Matter

## Abstract

Dark matter is the collective name for a class of non-luminous or
essentially non-baryonic gravitational sources required to explain a wide
range of observations, from the rotation curves of spiral galaxies to the
anisotropies of the cosmic microwave background. This treatise surveys the
full body of evidence — galactic dynamics, cluster dynamics, gravitational
lensing, large-scale structure formation, Big Bang nucleosynthesis
abundances, the cosmic microwave background, the Lyman-alpha forest, and
large-scale bulk flows — evaluates the strength and independence of each
line, and identifies which alternatives (modified gravity) are already
excluded by each class of observation. No single observation proves the
existence of a new matter component; rather, the convergence of multiple
independent probes, together with the failure of known baryonic physics
across a vast range of scales, establishes dark matter as the best current
explanation, while leaving its particle identity completely unknown.

**Keywords:** dark matter, rotation curves, cluster dynamics, gravitational
lensing, cosmic microwave background, baryon fraction, Bullet Cluster,
evidence taxonomy.

## 1. Definition and Scope

**Dark matter** (DM) in this corpus refers to matter that couples to
electromagnetic radiation weakly or not at all, contributes gravitationally
significantly to cosmological and galactic structure, and is distinct from
the known baryons (stars, gas, dust, planets, compact objects). The evidence
below concerns the *existence* of a gravitational mass component in excess
of the observed baryons; the particle physics of that component is treated
in domains AA-22-383 through AA-22-393.

The fundamental inference pattern is always the same: a gravitational
observable (rotation speed, lensing deflection, velocity dispersion,
clustering amplitude) implies a total mass; the luminous/baryonic mass is
measured independently; the difference is "missing mass" — dark matter.
The critical question for every line of evidence is whether the discrepancy
can be closed by unobserved or mismeasured baryons, or by modified gravity.

**Evidence label used throughout:** MULTI-OBSERVATION SUPPORTED for the
general existence of the missing-mass problem; STRONGLY SUPPORTED INCOMPLETE
for specific mass budget numbers because all mass estimates carry model
dependence.

## 2. Historical Origins

The dark matter problem emerged from three independent historical threads:

- **Stellar dynamics (early 20th century).** In 1904, Lord Kelvin argued
  that the stellar velocity dispersion in the solar neighborhood required
  the presence of unseen matter. In 1932, Jan Oort applied the same method
  to the vertical motions of stars perpendicular to the Galactic plane and
  inferred a local dark matter density of order 0.01–0.1 M☉ pc⁻³ (modern
  value ≈ 0.008–0.01 M☉ pc⁻³ ≈ 0.3–0.4 GeV cm⁻³). Oort's inference was
  subsequently challenged and refined; the modern determination of the
  local dark matter density remains an active research area (see domain
  AA-22-379.4 below and the Milky Way archive).
- **Galaxy cluster dynamics (1933).** Fritz Zwicky applied the virial
theorem to the Coma cluster (Abell 1656) and found that the velocity
dispersion of member galaxies, ~1000 km s⁻¹, implied a total mass roughly
two orders of magnitude larger than the mass of the luminous galaxies he
could see. Zwicky's "dunkle Materie" was initially dismissed as either
measurement error or uncounted faint stars.
- **Spiral galaxy rotation curves (1970s).** Vera Rubin and Kent Ford's
  optical rotation curves (Rubin & Ford 1970, ApJ 159, 379) and their
  extension to a large sample of spirals (Rubin, Ford & Thonnard 1980, ApJ
  238, 471) showed that rotation velocities remain flat out to the last
  measured point — they do not fall as $v\propto r^{-1/2}$ as required by
  Keplerian dynamics around the visible disk. Albert Bosma's 21-cm HI
  observations extended flat curves to twice the optical radius, and the
  phenomenon became universal.

Parallel historical threads: **cosmology** — the 1930s–1960s debate over
whether the universe's mean density exceeded the critical density; **the
cosmic microwave background** — theoretical work in the 1980s (Peebles,
Bond, Kaiser) showed that the baryon density alone could not produce the
observed anisotropy spectrum; and **primordial nucleosynthesis** — the
baryon density fixed by light-element abundances is far too small to close
the Universe.

## 3. Development of Scientific Understanding

- **1940s–1960s:** Zwicky's Coma result is reinterpreted; the "missing mass"
  in clusters is argued to reside in faint stars and hot gas. The X-ray
  detection of cluster gas by Uhuru (1972) showed that much of the "missing"
  mass was actually hot intracluster medium (ICM) — but the total gravitating
  mass still exceeded the gas + galaxies by a factor of several.
- **1970s–1980s:** Flat rotation curves established as a generic property
  of disk galaxies (Rubin et al. 1980; Bosma 1981 thesis). The cold dark
  matter (CDM) paradigm crystallizes: Peebles and others propose non-baryonic
  weakly interacting particles. The first numerical simulations of CDM
  structure formation begin (White 1976; Davis, Efstathiou, Frenk &
  White 1985, *ApJ* 292, 371).
- **1990s:** Cluster mass measurements via gravitational lensing confirm
  Zwicky's virial estimates. The Bullet Cluster 1E0657-558 (Markevitch et
  al. 2004, ApJ 606, 819) shows a direct gas–dark-matter separation that is
  extremely difficult to reproduce in modified-gravity theories. The first
  precision CMB anisotropy measurements (COBE 1992) constrain the baryon
  density.
- **2000s–2010s:** WMAP (2003–2010) and Planck (2013–2018) establish the
  ΛCDM concordance model: Ω_m ≈ 0.315, of which baryons ≈ 0.049 and cold
  dark matter ≈ 0.265 (Planck Collaboration 2018, A&A 641, A6). Large-scale
  weak-lensing surveys (CFHTLenS, DES, KiDS, HSC) map the dark matter
  distribution directly. The Lyman-alpha forest (SDSS/BOSS, eBOSS) probes
  the dark matter power spectrum at small scales and high redshift.
- **2020s:** Tensions emerge — the Hubble tension (local vs. CMB
  H₀), the S8 tension (weak-lensing vs. CMB σ8·Ωm^0.5), and small-scale
  challenges to vanilla CDM (core-cusp, too-big-to-fail). Dark sector
  physics remains unresolved.

## 4. The Virial and Dynamical Argument (Quantitative)

For a self-gravitating system in equilibrium, the virial theorem relates
kinetic and potential energy: $2\langle K\rangle = -\langle U\rangle$.
For galaxies, the simplest observable is the circular velocity $v_c(r)$:

$$v_c^2(r) = \frac{GM(r)}{r}$$

where $M(r)$ is the total enclosed mass and $G = 6.674\times10^{-11}$
m³ kg⁻¹ s⁻². The luminous mass can be estimated from the stellar
mass-to-light ratio $\Upsilon_\star$ (calibrated on stellar populations and
dynamics of the inner disk) plus the gas mass. The discrepancy is

$$\frac{M_{dyn}}{M_{lum}} \approx 5\text{–}10$$

for typical spirals at the last measured radius, and ≫10 for ellipticals
and clusters. For the Milky Way, the local dark matter density near the Sun
is measured by stellar kinematics and tidal streams to be
$\rho_{DM,\odot} \approx 0.008$–$0.012$ M☉ pc⁻³ ≈ 0.3–0.45 GeV cm⁻³
(McMillan 2017, MNRAS 465, 76; read off from the vertical force law).

**Worked example (Coma, Zwicky 1933):** dispersion $\sigma \approx 1000$ km
s⁻¹ at radius $r \approx 1$ Mpc gives $M \approx 3\sigma^2 r/G \approx
2\times10^{15}$ M☉ (for $H_0 \approx 70$ km s⁻¹ Mpc⁻¹), versus a luminous
mass of order $10^{13}$–$10^{14}$ M☉ — a factor ~10–100 shortfall.

## 5. Independent Lines of Evidence

### 5.1 Galactic rotation curves — DIRECTLY OBSERVED

HI 21-cm synthesis maps (THINGS, LITTLE THINGS, VLA surveys) and optical
Hα rotation curves show flat or slowly rising $v_c(r)$ to the outermost
measured radii, often beyond the stellar disk where the baryonic surface
density is negligible. The dark matter fraction inside the optical radius
rises with galaxy luminosity: dwarf galaxies are dark-matter dominated at
all radii (e.g., the Draco and Ursa Minor dSphs have mass-to-light ratios
of order 100–1000 in V-band), while massive spirals and ellipticals have
substantial dark halos but luminous-dominated centers.

**Alternative explanations and their status:**
- Modified Newtonian dynamics (MOND, Milgrom 1983) fits many rotation
  curves with one parameter $a_0 \approx 1.2\times10^{-10}$ m s⁻², but fails
  for galaxy clusters without additional dark matter, and has no consistent
  relativistic extension that reproduces CMB + structure formation
  (TeVeS fails cluster lensing and CMB; see domain AA-22-393).
- Unseen baryonic components (MACHOs, cold gas, dust) are constrained by
  microlensing surveys (EROS, MACHO, OGLE) to contribute only a small
  fraction of the halo mass, and by BBN to be a small fraction of the
  cosmic baryon budget.

### 5.2 Galaxy cluster dynamics and X-ray gas — DIRECTLY OBSERVED

X-ray emission from the hot ICM (Chandra, XMM-Newton) traces the
thermalized baryons; the gas mass is measured directly from the X-ray
luminosity and temperature via hydrostatic equilibrium
$M_{tot}(<r) = -\frac{kT_g r}{G\mu m_p}\left(\frac{d\ln\rho_g}{d\ln r} +
\frac{d\ln T_g}{d\ln r}\right)$. Clusters require $\Omega_m \sim 0.3$ to
avoid the "missing baryons" problem and to match the observed mass
function. The ICM mass fraction $f_{gas} \approx 0.12$–$0.15$ of the total
is consistent with the cosmic baryon fraction $\Omega_b/\Omega_m
\approx 0.155$ measured by Planck — a consistency check that independently
supports the dark matter interpretation.

### 5.3 Gravitational lensing — DIRECTLY OBSERVED

Strong lensing (arcs, Einstein rings) and weak lensing (shear maps) measure
the total projected mass distribution with no assumptions about the dynamical
state or composition of the lens. The Bullet Cluster 1E0657-558 is the
canonical case: weak-lensing mass maps (Clowe et al. 2006, ApJ 648, L109)
show the dominant mass concentration coincident with the galaxy
distribution, offset from the X-ray-emitting gas that has been slowed by
the cluster merger collision. The separation is direct evidence that most
of the gravitating mass is collisionless — i.e., not the gas. This is the
cleanest single-image demonstration of dark matter's particle-like,
collisionless behavior. Statistical weak lensing (cosmic shear) maps the
large-scale dark matter distribution and is the basis of the S8 tension
discussion (domain AA-22-400).

### 5.4 Cosmic microwave background — DIRECTLY OBSERVED

The CMB temperature anisotropies encode the primordial density field at
$z \approx 1100$. The positions and heights of the acoustic peaks depend
sensitively on the total matter density $\Omega_m$, the baryon density
$\Omega_b h^2$, and the dark energy density $\Omega_\Lambda$. Planck 2018
results (Planck Collaboration 2018, A&A 641, A6):

- $\Omega_b h^2 = 0.02237 \pm 0.00015$
- $\Omega_c h^2 = 0.1200 \pm 0.0012$ (cold dark matter)
- $\Omega_m = 0.315 \pm 0.007$, $\Omega_\Lambda = 0.685 \pm 0.007$, $h = 0.674 \pm 0.005$

The baryon density is independently confirmed by Big Bang nucleosynthesis
(D/H and ⁴He abundances): $\Omega_b h^2 \approx 0.022$–$0.024$. The ratio
$\Omega_b/\Omega_m \approx 0.155$ means that ~85% of the matter is
non-baryonic. The CMB alone does not *require* the non-baryonic component
to be particle dark matter — it could in principle be a modification of
gravity — but modified-gravity theories struggle to reproduce the acoustic
peak structure and the growth of structure simultaneously.

### 5.5 Big Bang nucleosynthesis — EXPERIMENTALLY ESTABLISHED

BBN predicts the primordial abundances of D, ³He, ⁴He, and ⁷Li as a
function of $\eta = n_b/n_\gamma$ (equivalently $\Omega_b h^2$). The
observed D/H ratio ($\approx 2.5\times10^{-5}$), the primordial helium
mass fraction ($Y_p \approx 0.245$–$0.25$), and the lithium abundance
(the "lithium problem" is a residual tension) together pin
$\Omega_b h^2 \approx 0.022$. Since $\Omega_m \approx 0.315$ from CMB +
lensing + BAO, the baryons can supply at most ~16% of the gravitating
matter.

### 5.6 Large-scale structure and the Lyman-alpha forest — MULTI-OBSERVATION SUPPORTED

The clustering of galaxies, galaxy clusters, and the cosmic web on scales
from ~100 kpc to ~1 Gpc is consistent with a nearly scale-invariant
primordial power spectrum processed by CDM. The Lyman-alpha forest
(absorption by neutral hydrogen along quasar sightlines) probes the
matter power spectrum at $z \approx 2$–$5$ on scales $k \sim 0.1$–$10$
h Mpc⁻¹. Warm dark matter (thermal relic mass ≲ 3–4 keV) would erase small-
scale power and is constrained by the forest; cold dark matter with a
free-streaming length much smaller than observed structures is favored.
Baryon acoustic oscillation measurements (SDSS/BOSS/eBOSS) confirm the
standard expansion history and the matter density.

### 5.7 Bulk flows and the Local Group — OBSERVATIONALLY INFERRED

Peculiar velocities of galaxies (measured via distance indicators and
Tully-Fisher-like relations) trace the gravitational potential of the local
supercluster and beyond. The observed bulk flows on scales of ~100–300 Mpc
are consistent with the mass distribution inferred from redshift surveys
(2M++, Cosmicflows-4), but some analyses report flows larger than expected
from the observed galaxy distribution — a possible indicator of either
systematic distance errors or additional mass in the local universe. This
line is less decisive than the others.

### 5.8 The bullet-like clusters and merging systems — MULTI-OBSERVATION SUPPORTED

Beyond 1E0657-558, other merging clusters (e.g., the "El Gordo" cluster
ACT-CL J0102-4915 at z≈0.87, the Bullet's southern counterpart; the
"Musket Ball" DLSCL J0916.2+2951; the "Train Wreck" CIZA J2242.8+5301)
show similar gas–dark-matter separations, though their interpretation
varies. These systems provide some of the strongest constraints on
self-interacting dark matter (domain AA-22-388) because the dark matter
halos' survival through the merger bounds the self-interaction cross
section.

## 6. What the Evidence Rules Out

- **Pure baryonic dark matter in known forms:** microlensing excludes
  compact halo objects as the dominant component; hot gas would be visible
  in X-rays; cold molecular gas is constrained by CO and dust observations
  and by the cosmic baryon budget.
- **Modified gravity alone (MOND, TeVeS):** rotation-curve fits are good
  but cluster dynamics and lensing require additional mass; CMB anisotropies
  and the growth of structure are not reproduced without dark matter.
  f(R) and related theories that attempt to mimic dark energy also need
  dark matter for structure formation.
- **Hot dark matter (massive neutrinos) alone:** neutrinos free-stream and
  erase small-scale structure; the observed Lyman-alpha forest and dwarf
  galaxy abundance require most of the dark matter to be cold.

## 7. Remaining Uncertainties

- **Total mass budget:** Ω_m is measured to ~2% precision by Planck, but
  the split between dark matter and baryons relies on BBN and CMB
  degeneracies; small shifts in $\Omega_b$ affect the inferred dark matter
  density.
- **Halo mass function:** the number density of halos as a function of
  mass is sensitive to σ8 and Ωm; tensions with weak-lensing S8 may indicate
  either systematic errors or new physics.
- **Small-scale crisis:** CDM predicts cuspy density profiles and many
  subhalos; observations of dwarf galaxies show cored profiles and fewer
  satellites than predicted — though baryonic feedback may resolve some of
  this (see domains AA-22-392, AA-22-400).
- **Particle identity:** all evidence so far constrains the gravitational
  and clustering properties of dark matter; the particle physics is
  completely unconstrained by these observations alone.

## 8. Competing Explanations

1. **Cold dark matter particle** (WIMP, axion, sterile neutrino, primordial
   black hole, etc.) — best current fit to all data.
2. **Modified gravity** (MOND, f(R), DGP, emergent gravity) — fails cluster
   lensing and CMB, but remains an active research area for the dark
   *energy* problem (domain AA-22-397).
3. **Primordial black holes** — constrained by microlensing and CMB
   accretion limits but not entirely excluded in narrow mass windows.
4. **Dark sector with strong self-interactions** — viable on cluster scales
   but constrained by Bullet Cluster and halo shapes.

## 9. Representative Case Studies

- **Milky Way rotation curve:** flat $v_c \approx 220$–$240$ km s⁻¹ out to
  ~20 kpc; local DM density ~0.3–0.4 GeV cm⁻³.
- **Bullet Cluster 1E0657-558:** DM–gas separation ~100 kpc; lensing mass
  map vs. X-ray map (Clowe et al. 2006).
- **Planck CMB:** acoustic peak heights give Ω_c h² ≈ 0.12, Ω_b h² ≈ 0.022.
- **SDSS/BOSS Lyman-alpha forest:** matter power spectrum at z~2–5,
  constrains warm dark matter mass.
- **DES Y3 / KiDS-1000 cosmic shear:** S8 ≈ 0.76–0.78 vs Planck 0.83 —
  the S8 tension.

## 10. Future Directions

- Next-generation CMB (CMB-S4, Simons Observatory) and lensing surveys
  (Euclid, LSST/Rubin, Roman) will tighten S8 and test whether the tension
  is systematic or physical.
- Direct detection experiments (XENONnT, LZ, PandaX-4T, DARWIN) and
  axion haloscopes (ADMX, DMRadio) may identify the particle.
- 21-cm cosmology (HERA, SKA) and line-intensity mapping will probe the
  dark ages and reionization, extending the matter power spectrum to higher
  redshift and smaller scales.
- Simulations with baryonic physics (IllustrisTNG, EAGLE, FIRE-2) will
  test whether small-scale CDM tensions are resolved by feedback.

## 11. Synthesis

The existence of dark matter is supported by at least five independent
lines of evidence — galactic dynamics, cluster dynamics, gravitational
lensing, CMB anisotropies, and large-scale structure — each of which is
difficult to reconcile with known baryonic physics or modified gravity
alone. The convergence of these probes, and the failure of alternatives
to reproduce the full suite of observations, makes dark matter the
strongest current explanation for the missing mass problem. However, the
particle identity of dark matter remains completely unknown, and several
tensions (S8, small-scale structure) suggest that the simplest CDM model
may be incomplete. The problem is therefore best described as
**STRONGLY SUPPORTED INCOMPLETE**: the phenomenon is well established,
but its fundamental nature is an open question at the frontier of
physics.

## Appendix A — Depth-expansion addendum: consistency tests and alternative explanations

### A1. Why the evidence is cumulative rather than a single proof

No single observation proves that dark matter exists as a particle or
that modified gravity is wrong. The case rests on the convergence of
independent probes: stellar and gas kinematics in galaxies, hot gas and
galaxy motions in clusters, weak and strong gravitational lensing, the
CMB power spectrum, big-bang nucleosynthesis, large-scale structure,
and the growth rate of cosmic structure. Each channel has different
systematics and different model dependencies, so agreement across them
is much stronger than any one measurement alone. The correct statement
is therefore not “dark matter is proven” but “a gravitating,
non-baryonic component is required by multiple independent lines of
evidence” (MULTI-OBSERVATION SUPPORTED; the particle identity remains
UNKNOWN).

This distinction matters because alternatives such as modified gravity
can fit some observables while failing others. MOND can reproduce many
rotation curves but struggles to explain cluster lensing without
additional mass, the CMB acoustic peaks without a dark component, and
large-scale structure growth without fine-tuned initial conditions.
Conversely, CDM can explain the cosmic web but leaves small-scale
questions unresolved. The strongest scientific position is therefore a
comparative one: whichever model explains the most independent
observations with the fewest adjustable parameters is favored, while
all surviving models remain subject to falsification
(STRONGLY SUPPORTED INCOMPLETE; CONTESTED for the final interpretation).

### A2. Quantitative consistency across scales

The most impressive feature of the dark-matter hypothesis is that a
single cosmic matter density, determined by CMB and large-scale
structure, also fits the baryon fraction, cluster masses, galaxy halo
masses, and lensing amplitudes. In cluster cores and outskirts,
X-ray hydrostatic masses, galaxy velocity dispersions, strong-lens
models, and weak-lens shear maps generally agree within the expected
systematic uncertainties. This consistency is not trivial: it requires
that the same dark-matter distribution produces both the gravitational
potential traced by galaxies and the lensing deflection of background
light (MULTI-OBSERVATION SUPPORTED; residual tensions remain in the
detailed mass profiles).

On smaller scales, the agreement is less clean. Dwarf galaxies show
high mass-to-light ratios and sometimes cored profiles; ultra-faint
dwarfs are dark-matter dominated; and the Milky Way’s satellite
population can be compared with simulated subhalo counts. These tests
are powerful but sensitive to feedback, completeness, and halo-to-halo
variance. A model that fits the CMB but fails the satellite luminosity
function has not succeeded; a model that fits dwarfs but fails cluster
lensing has not succeeded either. The goal is therefore a single
framework that spans at least eight orders of magnitude in mass and
scale (STRONGLY SUPPORTED INCOMPLETE for the full reconciliation).

### A3. Alternative explanations and their failure modes

Modified gravity is the leading alternative because it avoids a new
particle while altering the force law. On galactic scales, MOND-like
relations can fit rotation curves remarkably well, but the same
acceleration scale does not automatically explain cluster lensing,
CMB anisotropies, or the detailed morphology of the Bullet Cluster.
Relativistic extensions such as TeVeS introduce additional fields and
parameters, which can restore some cosmological successes but often at
the cost of fine-tuning or conflicts with gravitational-wave and
Solar-System constraints (CONTESTED; STRONGLY SUPPORTED INCOMPLETE for
all proposed completions).

Other alternatives include massive neutrinos, primordial black holes,
topological defects, and emergent-gravity ideas. Massive neutrinos
contribute to the matter budget but cannot account for the full dark
matter density without violating structure-formation or phase-space
bounds; their role is better treated as a subcomponent. Primordial
black holes are constrained by microlensing, dynamical heating,
accretion, and gravitational-wave merger rates, though some mass
windows remain open. Topological defects can seed structure but do not
naturally reproduce the observed Gaussian, adiabatic perturbation
spectrum. Emergent-gravity proposals are intriguing but lack a
complete relativistic implementation that survives all tests
(MULTI-OBSERVATION SUPPORTED constraints; SPECULATIVE for exotic
alternatives).

### A4. Systematic uncertainties that remain important

Even the strongest evidence has caveats. Stellar mass-to-light ratios
are uncertain because of initial mass function variations, stellar
population synthesis, and dust extinction. Gas masses depend on CO-to-
H$_2$ conversion factors and X-ray temperature–metallicity modeling.
Velocity dispersions can be biased by orbital anisotropy, non-equilibrium
structures, and small-number statistics. Lensing masses depend on the
assumed mass profile, line-of-sight structure, and the mass-sheet
degeneracy. CMB parameter inference depends on the assumed model for
reionization, lensing, and foregrounds. None of these effects is large
enough to erase the dark-matter signal on cluster or cosmological
scales, but they matter for detailed halo-profile and small-scale
tests (MULTI-OBSERVATION SUPPORTED as recognized systematics;
quantitative impact varies by dataset).

A useful way to evaluate evidence is to ask whether the discrepancy is
robust to plausible variations in the nuisance parameters. For example,
a rotation-curve discrepancy that disappears when the stellar mass is
allowed to vary within its uncertainties is weaker than one that
persists across all reasonable mass-to-light ratios. A cluster mass
discrepancy that appears only in unrelaxed systems may reflect
non-equilibrium dynamics rather than missing mass. This is why the
most reliable evidence comes from relaxed clusters, statistically
large lensing samples, and multiple tracers of the same potential
(STRONGLY SUPPORTED INCOMPLETE as a standard; exact robustness depends
on the system).

### A5. What would change the conclusion?

The dark-matter interpretation would be weakened by a coherent
alternative that reproduces all of the following: flat or slowly
declining rotation curves without invisible mass, cluster lensing and
X-ray gas fractions without dark matter, CMB acoustic peaks and
polarization without a cold component, and the observed large-scale
structure and growth rate. No current model does this. Conversely, the
dark-matter interpretation would be strengthened by a direct detection
of a particle whose properties match the relic abundance, or by an
astrophysical observation that uniquely requires a massive compact
halo population.

A more modest but still important advance would be a resolution of
the small-scale tensions. If high-resolution simulations with realistic
feedback reproduce dwarf cores, satellite counts, and stellar masses
without modifying the dark matter, the case for CDM would be
strengthened. If they cannot, even after exhausting plausible feedback
models, the pressure for SIDM, WDM, fuzzy dark matter, or modified
gravity would increase. The evidence therefore points strongly to a
non-baryonic gravitating component while leaving open the possibility
that its microphysics differs from the simplest collisionless-particle
picture (MULTI-OBSERVATION SUPPORTED for the existence of the
component; STRONGLY SUPPORTED INCOMPLETE for its identity).
## 12. Bibliography

### Original papers
- Oort, J. H. 1932, Bull. Astron. Inst. Netherlands, 6, 249.
- Zwicky, F. 1933, Helv. Phys. Acta, 6, 110.
- Rubin, V. C., & Ford, W. K. 1970, ApJ, 159, 379.
- Rubin, V. C., Ford, W. K., & Thonnard, N. 1980, ApJ, 238, 471.
- Bosma, A. 1981, PhD thesis, Groningen.
- Markevitch, M., et al. 2004, ApJ, 606, 819.
- Clowe, D., et al. 2006, ApJ, 648, L109.
- Peebles, P. J. E. 1982, ApJ, 263, L1.
- Davis, M., Efstathiou, G., Frenk, C. S., & White, S. D. M. 1985, ApJ,
  292, 371.
- Milgrom, M. 1983, ApJ, 270, 365.
- Planck Collaboration 2018, A&A, 641, A6.
- BOSS Collaboration 2017, MNRAS, 470, 2617 (BAO).
- DES Collaboration 2022, Phys. Rev. D, 105, 023520 (cosmic shear).

### Review articles
- Bertone, G., Hooper, D., & Silk, J. 2005, Phys. Rept., 405, 279.
- Ostriker, J. P., & Steinhardt, P. J. 1995, Nature, 377, 600.
- Bullock, J. S., & Boylan-Kolchin, M. 2017, ARA&A, 55, 343.
- Sellwood, J. A., & Kosowsky, A. 2001, in *Probing Galaxies through
  Quasar Absorption Lines*, eds. Brewin et al., Springer.

### Data releases and catalogues
- Planck 2018 cosmological parameters (ESA Planck Legacy Archive).
- SDSS DR16 (Lyman-alpha forest, BOSS/eBOSS).
- DES Y3 weak lensing data release.
- Cosmicflows-4 (Tully et al. 2023, ApJ 944, 94).

## 13. Glossary

- **Dark matter:** non-baryonic, weakly interacting matter inferred from
  gravitational effects; particle identity unknown.
- **Virial theorem:** relation between kinetic and potential energy in a
  self-gravitating system.
- **Rotation curve:** circular velocity vs. radius for a galaxy.
- **Bullet Cluster:** 1E0657-558, a merging cluster showing DM–gas
  separation.
- **Weak lensing:** distortion of background galaxy shapes by foreground
  mass; measures total projected mass.
- **S8:** parameter $\sigma_8(\Omega_m/0.3)^{0.5}$ quantifying matter
  clustering amplitude.
- **MOND:** Modified Newtonian Dynamics; alternative to dark matter.

## 14. Equation and Symbol Index

- $v_c^2 = GM(r)/r$ — circular velocity, enclosed mass.
- $M = 3\sigma^2 r/G$ — virial mass estimate.
- $\rho_{DM,\odot} \approx 0.008$–$0.012$ M☉ pc⁻³ — local DM density.
- $\Omega_m = 0.315$, $\Omega_b = 0.049$, $\Omega_c = 0.265$,
  $\Omega_\Lambda = 0.685$ (Planck 2018).
- $f_{gas} \approx 0.12$–$0.15$ — cluster gas mass fraction.
- $\sigma_8 \approx 0.81$ (Planck), $S_8 \approx 0.83$ vs weak lensing
  $\approx 0.76$–$0.78$.

## 15. Suggested Further Study

- Read Rubin & Ford (1970) and Rubin et al. (1980) for the original
  rotation-curve evidence.
- Read Clowe et al. (2006) for the Bullet Cluster weak-lensing analysis.
- Read Planck Collaboration (2018) A&A 641, A6 for CMB parameter
  constraints.
- Read Bullock & Boylan-Kolchin (2017) ARA&A 55, 343 for the small-scale
  CDM challenges.
- Compare with domain AA-22-400 (open problems) for the full list of
  unresolved issues.

