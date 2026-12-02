---
domain_id: AA-CM-085
title: Galactic Dynamics — Orbits in Galaxies and the Dark Matter Problem
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: celestial_mechanics_specialist
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/06_CELESTIAL_MECHANICS/galactic_dynamics.md
document_type: document
last_reviewed: 2026-11-24
---

# Galactic Dynamics









## Abstract

Galactic dynamics applies celestial mechanics at galactic scales:
stars and gas move in the collective gravitational potential of the
galaxy's disk, bulge, and dark matter halo. It explains the Milky Way's
rotation curve, the discovery of dark matter, the structure of spiral
arms, stellar streams, and the dynamics of globular clusters and
galactic nuclei. This treatise develops the galactic potential, the
rotation-curve equation, orbit families in axisymmetric potentials,
the epicyclic approximation, spiral structure, and the evidence for
dark matter halos.

**Keywords:** galactic dynamics, rotation curve, dark matter halo,
Milky Way potential, epicyclic approximation, spiral structure, stellar
streams, galactic center, Jeans equation.

## 1. Definition and Scope

Galactic dynamics is the study of stellar and gaseous motions within
galaxies as governed by the galaxy's collective gravitational potential.
It is the large-scale extension of celestial mechanics: instead of two
or few bodies, a galaxy contains $10^{10}$–$10^{12}$ stars orbiting in a
smooth (or lumpy) potential. This treatise covers the gravitational
potential of galaxy components, circular-orbit velocities, non-circular
orbits, spiral structure, stellar streams, and the dark-matter problem.
Galaxy formation and evolution are covered in `18_GALAXIES/`; this
file focuses on the dynamical mechanics.

## 2. Historical Origins

The dynamical study of galaxies began with Harlow Shapley's 1918 globular-
cluster distances (first hint of the large Galaxy) and Jan Oort's 1927
analysis of stellar motions (discovery of differential rotation →
evidence for Galactic rotation). Oort's 1932 "Oort constants" quantified
the local shear. Fritz Zwicky (1933) applied the virial theorem to the
Coma cluster and inferred "dunkle Materie" — dark matter — a discovery
ignored for decades. Vera Rubin and Kent Ford's 1970s rotation-curve
measurements of spiral galaxies provided the decisive evidence that
visible matter cannot account for galactic gravity. The modern framework
(Binney & Tremaine 1987, 2008) combines potential theory, stellar
dynamics, and N-body simulations.

## 3. Development of Scientific Understanding

Galactic dynamics developed through three phases. **(a) Potential theory**:
the galaxy modeled as a superposition of disk, bulge, and halo components,
each with analytic or numerical potential (e.g., Miyamoto–Nagai disk,
Hernquist bulge, Navarro–Frenk–White halo). **(b) Orbit theory**: stars
follow regular or chaotic orbits in the potential; the epicyclic
approximation describes near-circular orbits; action-angle variables
classify orbit families. **(c) Dark matter**: flat rotation curves require
extended mass distributions — dark matter halos confirmed by multiple
independent probes (rotation curves, lensing, satellite kinematics,
Bullet Cluster, CMB).

## 4. Fundamental Physical Principles

1. **Collective potential.** The galaxy's gravitational potential is
the sum of contributions from all components: $\Phi = \Phi_{\rm disk} +
\Phi_{\rm bulge} + \Phi_{\rm halo}$.
2. **Circular velocity.** For a star on a circular orbit at radius $R$:
   $v_c^2 = R\,d\Phi/dR = GM(R)/R$ where $M(R)$ is the enclosed mass.
3. **Flat rotation curves.** Observed $v_c \approx$ const out to large
   radii → $M(R) \propto R$ → extended dark matter halo.
4. **Epicyclic approximation.** Near-circular orbits oscillate about the
   guiding center with epicyclic frequency $\kappa$ and vertical
   frequency $\nu$.
5. **Jeans equations.** Moment equations of the collisionless Boltzmann
   equation relating density, velocity dispersion, and potential —
   the basis for mass modeling.
6. **Collisionless dynamics.** Stars interact via the smooth collective
   potential (plus occasional close encounters, which are rare).

## 5. Mathematical Foundations

### 5.1 The rotation curve equation

For a spherically symmetric or thin-disk galaxy, the circular velocity
at radius $R$ is

$$
v_c^2(R) = \frac{GM(R)}{R},
$$

where $M(R)$ is the total enclosed mass. For a flat rotation curve
($v_c = v_0$ = const), $M(R) = v_0^2 R/G$ — mass grows linearly with
radius, requiring an extended halo. [THEORETICALLY DERIVED]

**Worked example — Milky Way rotation curve.** At the solar radius
$R_0 \approx 8.2$ kpc, $v_c \approx 230$ km/s. The enclosed mass within
$R_0$:

$$
M(<R_0) = \frac{v_c^2 R_0}{G} = \frac{(2.3\times10^5)^2\times
8.2\times3.086\times10^{19}}{6.674\times10^{-11}}.
$$

Compute: $v_c^2 = 5.29\times10^{10}$ m²/s²; $R_0 = 2.53\times10^{20}$ m;
$v_c^2 R_0 = 1.34\times10^{31}$; divide by $G$: $M(<R_0) \approx
2.0\times10^{41}$ kg $\approx 1.0\times10^{11} M_\odot$. At $R = 50$ kpc
with $v_c$ still ~200 km/s: $M(<50\ \mathrm{kpc}) \approx
(2\times10^5)^2\times50\times3.086\times10^{19}/6.674\times10^{-11}
\approx 9\times10^{41}$ kg $\approx 4.5\times10^{11} M_\odot$ — far
exceeding the visible mass (~6×10¹⁰ M⊙ within 50 kpc) → dark matter
halo required. [THEORETICALLY DERIVED + MULTI-OBSERVATION SUPPORTED]

### 5.2 Disk potential — Miyamoto–Nagai

For a thin disk with surface density $\Sigma(R) = \Sigma_0(1+R/a)^{-3}$,
the Miyamoto–Nagai potential is

$$
\Phi(R,z) = -\frac{GM_d}{\sqrt{R^2 + \left(a+\sqrt{z^2+b^2}\right)^2}},
$$

where $M_d$ is disk mass, $a$ scale length, $b$ scale height. For
$b\to0$ this reduces to the Kuzmin disk. [THEORETICALLY DERIVED]

### 5.3 Epicyclic approximation

For a nearly circular orbit, the guiding-center radius $R_g$ oscillates
with epicyclic frequency

$$
\kappa^2 = R\frac{d\Omega^2}{dR} + 4\Omega^2
= \frac{d\Omega^2}{d\ln R} + 4\Omega^2,
$$

where $\Omega = v_c/R$ is the angular frequency. For a flat rotation
curve ($v_c$ = const), $\kappa = \sqrt{2}\,\Omega$ — epicycles have
period $\sqrt2$ times the orbital period. The vertical frequency
$\nu$ describes oscillations perpendicular to the disk. [THEORETICALLY
DERIVED]

**Worked example — solar epicyclic motion.** At $R_0 = 8.2$ kpc,
$v_c = 230$ km/s → $\Omega = v_c/R_0 = 2.3\times10^5/2.53\times10^{20}
= 9.1\times10^{-16}$ s⁻¹ → orbital period $T = 2\pi/\Omega \approx
2.2\times10^{15}$ s $\approx 70$ Myr. Epicyclic frequency $\kappa =
\sqrt2\Omega$ → epicyclic period $\approx 50$ Myr. The Sun's epicyclic
amplitude ~0.1 kpc, period ~50 Myr — consistent with the ~64 Myr cycle
in biodiversity/extinction periodicity claims (CONTESTED — the claimed
periodicity is debated). [THEORETICALLY DERIVED]

### 5.4 Oort constants

The local shear and vorticity of Galactic rotation:

$$
A = -\frac{R_0}{2}\frac{d\Omega}{dR}\bigg|_{R_0},\quad
B = -\frac{R_0}{2}\frac{d\Omega}{dR}\bigg|_{R_0} - \Omega_0.
$$

Measured: $A \approx 15$ km/s/kpc, $B \approx -12$ km/s/kpc →
$v_c/R_0 \approx A - B \approx 27$ km/s/kpc, and $d\Omega/dR < 0$
(flat rotation curve → $A \approx B/2$... actually $A\approx -B/2$ for
flat curve: $A - B = v_c/R$, $A + B = R\,d\Omega/dR/...$). Standard
values give $v_c \approx 220$ km/s. [MULTI-OBSERVATION SUPPORTED]

### 5.5 Jeans equation (radial)

For a steady-state axisymmetric disk:

$$
\frac{\partial(\nu\overline{v_R^2})}{\partial R}
+ \frac{\partial(\nu\overline{v_Rv_z})}{\partial z}
+ \nu\left(\frac{\overline{v_R^2}-\overline{v_\phi^2}}{R}\right)
+ \nu\frac{\partial\Phi}{\partial R} = 0,
$$

where $\nu$ is stellar density, $\overline{v_i^2}$ velocity dispersions,
$\overline{v_\phi^2} = \overline{v_\phi}^2 + \sigma_\phi^2$. This
relates observable kinematics to the potential — the basis for dark-
matter mass modeling. [THEORETICALLY DERIVED]

### 5.6 Additional worked examples — local density, streams, bar dynamics

**Local dark-matter density.** From stellar kinematics near the Sun
(Bovy & Tremaine 2012; Garbari et al. 2012), the local dark-matter
density is $\rho_{\rm DM} \approx 0.3$–$0.4$ GeV/cm³ ($\approx 5$–
$7\times10^{-22}$ kg/m³). This is the target density for direct-
detection experiments; uncertainties are ~20–30% due to the disk's
non-equilibrium structure and baryonic mass modeling [MULTI-OBSERVATION
SUPPORTED].

**GD-1 stream gap.** The GD-1 stream shows a gap that has been
interpreted as a perturbation by a dark-matter subhalo ($\sim10^6$–
$10^7 M_\odot$). Alternative explanations: baryonic perturbers (a
globular cluster, a giant molecular cloud), or stream-internal
dynamics. The dark-matter interpretation is PRELIMINARY — other
streams show similar features with no dark-matter explanation needed
[CONTESTED].

**Galactic bar pattern speed.** The Milky Way's central bar has a
pattern speed $\Omega_b \approx 30$–$40$ km/s/kpc, placing corotation
at $R_{\rm CR} \approx 4$–$6$ kpc. Its resonances (inner Lindblad,
corotation, outer Lindblad) drive radial migration of stars and
redistribute angular momentum — a key mechanism for disk heating and
the formation of the solar neighborhood's stellar populations [MULTI-
OBSERVATION SUPPORTED for pattern speed; mechanism well-established].

**Halo mass estimate.** Combining rotation curve + satellite kinematics
+ globular-cluster dynamics + stellar halo + Local Group timing,
estimates of the Milky Way's total mass range $\sim5\times10^{11}$–
$2\times10^{12} M_\odot$ — uncertain at factor ~2–3 due to the halo's
extended, low-density profile [OBSERVATIONALLY INFERRED].

## 6. Governing Equations — Summary

| Quantity | Equation | Status |
|----------|----------|--------|
| Circular velocity | $v_c^2 = GM(R)/R$ | exact for spherical; approx for disk |
| Enclosed mass | $M(R) = v_c^2R/G$ | derived |
| Miyamoto–Nagai | $\Phi = -GM_d/\sqrt{R^2+(a+\sqrt{z^2+b^2})^2}$ | analytic model |
| Epicyclic freq | $\kappa^2 = d\Omega^2/d\ln R + 4\Omega^2$ | exact for axisymmetric |
| Oort constants | $A = -(R_0/2)d\Omega/dR$, $B = A - \Omega_0$ | local kinematics |
| Radial Jeans | $\partial(\nu\sigma_R^2)/\partial R + \nu(\sigma_R^2-\overline{v_\phi}^2)/R + \nu\partial\Phi/\partial R = 0$ | moment equation |

## 7. Physical Mechanisms

- **Dark matter halo**: extended mass distribution keeps $v_c$ flat;
  NFW profile from cosmological simulations.
- **Spiral structure**: density waves (Lin–Shu theory) or transient
  swing-amplified spirals; corotation and Lindblad resonances.
- **Stellar streams**: tidal debris from disrupted satellites on
  near-circular orbits (GD-1, Palomar 5, Orphan stream).
- **Bar dynamics**: central bar drives resonances, redistributes angular
  momentum, affects disk heating.
- **Bulge and thick disk**: old, hot populations on eccentric/inclined
  orbits.
- **Galactic center**: Sgr A* black hole dominates within ~1 pc; nuclear
  star cluster dynamics.

## 8. Classification Systems

- **Galaxy types**: spiral (Sa–Sd), elliptical (E0–E7), irregular,
  lenticular (S0), barred vs. unbarred.
- **Orbit types**: circular, eccentric, box, tube, chaotic (in triaxial
  potentials).
- **Stellar populations**: thin disk (young, metal-rich, cold), thick
  disk (old, hot), halo (oldest, metal-poor), bulge.
- **Halo profiles**: NFW ($\rho\propto r^{-1}(1+r/r_s)^{-2}$), Burkert
  (cored), Einasto.

## 9. Observational Evidence

- Flat rotation curves of spiral galaxies (HI 21-cm, Hα, CO) —
  MULTI-OBSERVATION SUPPORTED + DIRECTLY OBSERVED.
- Milky Way rotation curve from masers, HI, stellar kinematics [DIRECTLY
  OBSERVED].
- Gravitational lensing (strong + weak) → total mass maps [DIRECTLY
  OBSERVED].
- Bullet Cluster (1E0657-558): lensing mass offset from gas — direct
  evidence for collisionless dark matter [DIRECTLY OBSERVED].
- Stellar streams (GD-1, Pal 5) — tidal debris on orbits [DIRECTLY
  OBSERVED].
- Gaia proper motions + radial velocities → 6D phase space → orbit
  reconstruction [DIRECTLY OBSERVED].
- Sgr A* stellar orbits → central black hole mass [DIRECTLY OBSERVED].

## 10. Experimental Methods

- 21-cm HI line → rotation curves of gas.
- Hα and CO emission → molecular/ionized gas kinematics.
- Stellar spectroscopy → radial velocities + metallicities.
- Proper motions (Gaia) → tangential velocities.
- Gravitational lensing → mass maps independent of dynamics.
- N-body simulations → galaxy formation/evolution.
- Schwarzschild orbit-superposition modeling → triaxial potentials.

## 11. Instrumentation and Measurement

- Gaia (astrometry, ~1 billion stars).
- ALMA (CO, molecular gas kinematics).
- VLA/MeerKAT/ASKAP (HI 21-cm).
- HST, JWST (lensing, stellar populations).
- Large spectroscopic surveys (SDSS, APOGEE, GALAH, WEAVE, 4MOST).
- Numerical codes: GADGET, AREPO, RAMSES, AGAMA, galpy.

## 12. Theoretical Models

- **Axisymmetric potentials**: disk + bulge + halo (Miyamoto–Nagai,
  Hernquist, NFW, logarithmic halo).
- **Epicyclic approximation**: near-circular orbits.
- **Action-angle variables**: orbit classification (box, tube, chaotic).
- **Jeans modeling**: mass profiles from kinematics.
- **N-body simulations**: galaxy formation (Illustris, EAGLE, FIRE).
- **Schwarzschild method**: triaxial orbit libraries.
- **Made-to-measure models**: fit N-body models to observations.

## 13. Important Discoveries

- Oort (1927): Galactic rotation from stellar motions.
- Shapley (1918): large Galaxy size from globular clusters.
- Zwicky (1933): Coma cluster dark matter (virial theorem).
- Oort constants (1932): local Galactic kinematics.
- Rubin & Ford (1970s): flat spiral-galaxy rotation curves.
- Bullet Cluster (2006): direct dark-matter evidence.
- Gaia (2013–present): 6D phase space for ~1 billion stars.
- Sgr A* monitoring: central supermassive black hole.

## 14. Major Scientific Contributors

Harlow Shapley; Jan Oort; Fritz Zwicky; Vera Rubin; Kent Ford;
James Binney; Scott Tremaine; David Spergel; Juntai Shen; Ortwin
Gerhard; Puragra GuhaThakurta; Andrea Ghez; Reinhard Genzel;
numerical simulators worldwide.

## 15. Important Objects and Systems

Milky Way (disk, bulge, halo, bar); Andromeda (M31); nearby spirals
(M33, M81); elliptical galaxies; dwarf spheroidals (dark-matter
dominated); globular clusters; stellar streams; Galactic center (Sgr A*);
Magellanic Clouds; Local Group dynamics.

## 16. Representative Case Studies

**Case 1 — The Milky Way rotation curve.** Flat $v_c \approx 230$ km/s
from $R_0$ to >50 kpc → dark matter halo. The local dark-matter density
~0.4 GeV/cm³ (from stellar kinematics) — the target for direct-detection
experiments (see `22_DARK_MATTER_AND_DARK_ENERGY/`).

**Case 2 — GD-1 stellar stream.** A narrow stream of tidally stripped
stars from a disrupted globular cluster, orbiting the Galaxy — probes
the Milky Way's potential and dark-matter substructure (a gap in GD-1
has been interpreted as a dark-matter subhalo encounter — PRELIMINARY).

**Case 3 — Sgr A* stellar orbits.** Stars orbiting the Galactic center
(S2 star, period 16 yr, pericenter ~120 AU) → central mass
$4.3\times10^6 M_\odot$ within ~100 AU → supermassive black hole
[DIRECTLY OBSERVED + GR confirmed].

## 17. Current Research

- Gaia DR3/DR4 → detailed Milky Way potential mapping.
- Dark-matter substructure searches via stellar streams.
- Galactic bar dynamics and its effect on the disk.
- Dwarf-galaxy dynamics → small-scale dark-matter tests.
- Galactic center: Sgr A* flares, star formation, relativistic orbits.
- Spiral structure: transient vs. density-wave debate.
- Stellar halo archaeology → accretion history.

**Additional current research: the Galactic bar and disk evolution.**
The Milky Way's central bar (length ~5 kpc, pattern speed ~35 km/s/kpc)
drives radial migration and disk heating; its resonances shape the
solar neighborhood's stellar populations. Gaia data show the bar's
chemical and kinematic signatures — a living record of disk evolution
[MULTI-OBSERVATION SUPPORTED].

**Additional current research: stellar halo and accretion history.**
The stellar halo's metallicity distribution and kinematics record the
Galaxy's accretion history — the Gaia–Enceladus merger (~10 Gyr ago)
is the most recent major accretion event. Chemodynamical tagging of
halo stars reconstructs the merger tree [MULTI-OBSERVATION SUPPORTED].

**Additional current research: dwarf galaxies as dark-matter tests.**
Dwarf spheroidal galaxies are the most dark-matter-dominated systems;
their velocity dispersions and mass profiles test dark-matter models
on small scales. The missing-satellites and too-big-to-fail problems
center on these systems [CONTESTED].

**Additional current research: the Galactic center.** Sgr A*'s stellar
cluster provides a precision laboratory for strong-field GR (S-stars)
and dense-star-cluster dynamics (mass segregation, resonant relaxation).
The nuclear star cluster's structure constrains black-hole growth and
galaxy evolution [DIRECTLY OBSERVED + MULTI-OBSERVATION SUPPORTED].

## 18. Competing Theories

- Dark matter vs. modified gravity (MOND): rotation curves can be fit
  by either; Bullet Cluster and CMB strongly favor dark matter
  [MULTI-OBSERVATION SUPPORTED for DM, CONTESTED overall].
- Spiral structure: density-wave theory vs. transient swing-amplified
  spirals — likely both operate at different scales.
- NFW vs. cored dark-matter profiles: simulations predict NFW cusps;
  some dwarf galaxies show cores — the "core–cusp problem"
  [CONTESTED].

### 18.1 Detailed discussion of dark-matter debates

**Core–cusp problem.** Dark-matter-only simulations predict NFW cusps
($\rho \propto r^{-1}$ at center); observations of dwarf galaxies
show cores (constant-density centers). Baryonic feedback (supernova
ejecta, gas outflows) can transform cusps into cores — "baryonic
feedback solution." Whether this fully resolves the discrepancy for
the smallest dwarfs is debated; some ultra-faint dwarfs may retain
cusps [CONTESTED].

**Too-big-to-fail.** Simulations predict more massive subhalos than
observed luminous satellites — the most massive subhalos should host
bright galaxies but don't. Solutions: feedback suppresses star
formation in low-mass halos, or the missing satellites are dark
[CONTESTED].

**Satellite-plane problem.** The Milky Way's bright satellites are
co-planar (the "plane of satellites"); cosmological simulations
predict isotropic distributions. This may indicate satellites formed
in a tidal filament or were accreted as a group — tension with
standard ΛCDM [CONTESTED].

**MOND vs. dark matter.** Modified Newtonian Dynamics can fit
rotation curves without dark matter, but fails on cluster scales
(Bullet Cluster, Coma) and CMB anisotropies. Dark matter remains the
favored explanation [MULTI-OBSERVATION SUPPORTED for DM; MOND
CONTESTED].

## 19. Uncertainties and Observational Limitations

- The dark-matter distribution in the inner Galaxy is uncertain
  (baryon–dark-matter degeneracy).
- The total mass of the Milky Way halo is uncertain (estimates
  $5\times10^{11}$–$2\times10^{12} M_\odot$).
- Distance uncertainties propagate into mass models.
- Non-equilibrium features (streams, disequilibrium) complicate
  steady-state Jeans modeling.
- The nature of dark matter (particle vs. modified gravity) remains
  unknown.

## 20. Unsolved Problems

- The core–cusp problem in dwarf galaxies.
- The too-big-to-fail problem (missing massive satellites).
- The satellite-plane problem (co-planar satellites).
- The nature of dark matter.
- The Galactic bar's pattern speed and its effect on the disk.
- The total mass and extent of the Milky Way halo.
- Whether the Galaxy is in dynamical equilibrium.

## 21. Interdisciplinary Relationships

- **Galaxies:** formation, evolution, structure (see
  `18_GALAXIES/`).
- **Dark matter:** halo profiles, direct detection (see
  `22_DARK_MATTER_AND_DARK_ENERGY/`).
- **Cosmology:** large-scale structure, CMB (see `20_COSMOLOGY/`).
- **Celestial mechanics:** orbits, resonances, chaos (this department).
- **Stellar dynamics:** relaxation, mass segregation, streams.
- **Relativistic astrophysics:** Sgr A*, black-hole dynamics (see
  `15_COMPACT_OBJECTS/`).

## 22. Future Research Directions

- Gaia DR4/DR5 + spectroscopic surveys → precision mass models.
- Stellar-stream perturbation mapping → dark-matter substructure.
- Dwarf-galaxy kinematics → small-scale dark-matter tests.
- Sgr A* monitoring → black-hole physics + Galactic potential.
- N-body simulations with baryonic feedback → core–cusp resolution.
- 30-m class telescopes → resolved stellar kinematics in nearby galaxies.

## 23. Comprehensive Synthesis

Galactic dynamics is celestial mechanics at its largest scale: stars
orbit in the collective potential of disks, bulges, and dark-matter
halos. It explains flat rotation curves (→ dark matter), spiral
structure, stellar streams, and the dynamics of the Galactic center.
The theory — from Oort's local kinematics to Zwicky's virial theorem to
Rubin's rotation curves to Gaia's 6D phase space — has become one of
the most precisely constrained areas of astrophysics. Its central
mystery is the nature of the dark matter that dominates the mass, and
its frontier is mapping the Galaxy's potential in unprecedented detail.

The significance of galactic dynamics is that it is celestial mechanics
at its largest scale — the study of $10^{10}$–$10^{12}$ stars moving in
a collective gravitational potential. It explains the Milky Way's
rotation curve (flat → dark matter), the structure of spiral galaxies
(density waves, bars), the dynamics of star clusters and streams, and
the mass distribution of galaxies on all scales.

For cosmology, galactic dynamics provides the evidence for dark matter:
flat rotation curves, gravitational lensing, satellite kinematics, and
the Bullet Cluster all point to invisible mass. The nature of this
matter — particle vs. modified gravity — is one of the deepest
unsolved problems in physics.

For Galactic archaeology, stellar kinematics and chemistry reconstruct
the Milky Way's accretion history: the Gaia–Enceladus merger, the
Sagittarius stream, and the stellar halo's metallicity distribution
record the Galaxy's assembly over 10 Gyr.

For the Galactic center, dynamics reveals Sgr A* — a $4\times10^6
M_\odot$ black hole — and the dense star cluster around it. Stellar
orbits near Sgr A* test strong-field GR and constrain black-hole
properties — a unique laboratory where celestial mechanics meets
relativistic astrophysics.

Several methodological approaches complement the potential-theory
framework. **Action-angle variables** classify orbits in axisymmetric
potentials: tube orbits (near-circular, rotating), box orbits
(eccentric, filling a box), and chaotic orbits (in triaxial or
non-axisymmetric potentials). **Schwarzschild orbit-superposition**
models fit triaxial galaxies by superposing orbit libraries — the
standard for elliptical-galaxy dynamics. **Jeans modeling** relates
observable kinematics (velocity dispersions, proper motions) to the
mass distribution — the workhorse for dark-matter mass estimates.
**N-body simulations** (GADGET, AREPO, RAMSES) model galaxy formation
and evolution with baryonic physics — the frontier for understanding
how galaxies acquire their structure.

The observational revolution of the last decade — Gaia's billion-star
astrometry, ALMA's disk imaging, JWST's deep fields, and large
spectroscopic surveys (SDSS, APOGEE, GALAH) — has transformed galactic
dynamics from a theoretical exercise into a precision observational
science. The Milky Way's potential is now mapped in detail; external
galaxies are resolved star-by-star with JWST; streams and substructure
reveal accretion history. The field stands at the intersection of
celestial mechanics, observational astronomy, and cosmology — a
unique position where the largest-scale dynamics meet the smallest-
scale physics.

Galactic dynamics also provides the framework for understanding
galaxy formation and evolution. The same orbital mechanics that
describes stars in the Milky Way applies to galaxies in clusters —
dynamical friction, tidal stripping, and mergers shape the galaxy
population. The morphology–density relation (ellipticals in clusters,
spirals in field) reflects the dynamical history of each environment.
Stellar streams and substructure in galactic halos are the debris of
accretion events — a record of the hierarchical assembly predicted by
ΛCDM.

The field's ultimate goal is a complete dynamical model of the
Universe: dark-matter halos hosting galaxies, galaxies clustering
into groups and clusters, clusters merging into superclusters, and
the whole embedded in the expanding cosmological background. Each
scale involves different physics — gravity at all scales, gas
dynamics in galaxies, dark energy at the largest scales — but the
dynamical principles are unified by celestial mechanics.

## Appendix A — Additional Derivations and Worked Examples

### A.1 Circular velocity from the potential (derivation)

For an axisymmetric potential $\Phi(R,z)$, a circular orbit at radius
$R$ in the plane $z=0$ satisfies the centripetal balance

$$
\frac{v_c^2}{R}=\frac{\partial\Phi}{\partial R}\bigg|_{z=0},
\qquad\text{so}\qquad
v_c(R)=\sqrt{R\,\frac{\partial\Phi}{\partial R}} .
$$

For a spherical system this reduces to the familiar
$v_c^2=GM(r)/r$ by Gauss's theorem. For a thin disk the relation is
more subtle: the vertical force vanishes at $z=0$ by symmetry, but the
radial force includes contributions from all mass, including material
at other radii — hence the need for full disk potentials (e.g.,
Miyamoto–Nagai) or numerical evaluation (MULTI-OBSERVATION SUPPORTED
as a method; DIRECTLY OBSERVED that real galaxies show approximately
flat rotation curves).

**Worked example — point-mass plus halo.** Model the Milky Way interior
to the Sun as a point mass $M_{\rm enc}=1.0\times10^{11}\,M_\odot$ inside
$R_0=8.2$ kpc (an order-of-magnitude estimate; the true enclosed mass
within the solar circle is $\sim6\times10^{10}\,M_\odot$ from
rotation-curve fits — use $6\times10^{10}$ for a better estimate).
Then

$$
v_c=\sqrt{\frac{GM}{R}}
=\sqrt{\frac{(6.674\times10^{-11})(6\times10^{10}\times1.989\times10^{30})}
{8.2\times3.086\times10^{19}\ \mathrm{m}}}
$$

$$
=\sqrt{\frac{7.97\times10^{30}}{2.53\times10^{20}}}
=\sqrt{3.15\times10^{10}}\approx1.78\times10^5\ \mathrm{m\,s^{-1}}
\approx178\ \mathrm{km\,s^{-1}} .
$$

The observed solar circular speed is $v_c\approx220$–$240$ km s$^{-1}$
(STRONGLY SUPPORTED INCOMPLETE — the exact value is debated, with
different tracers giving 220–250 km s$^{-1}$). The deficit
($\sim40$–$60$ km s$^{-1}$) is precisely the evidence for dark matter:
the visible disk alone cannot supply the required centripetal
acceleration (MULTI-OBSERVATION SUPPORTED for the discrepancy;
the dark-matter interpretation is STRONGLY SUPPORTED INCOMPLETE
pending alternative-gravity tests — see `22_DARK_MATTER_AND_DARK_ENERGY/`).

### A.2 Epicyclic frequency derivation

For small radial oscillations about a circular orbit, write
$R(t)=R_0+\delta R(t)$ with $\delta R\ll R_0$. Expand the radial
equation of motion
$\ddot R-R\dot\phi^2=-\partial\Phi/\partial R$ together with angular-
momentum conservation $R^2\dot\phi=J_z=\mathrm{const}$. Linearizing:

$$
\delta\ddot R+\left[\frac{3}{R_0}\frac{\partial\Phi}{\partial R}
+\frac{\partial^2\Phi}{\partial R^2}\right]\delta R=0 .
$$

Using $v_c^2/R_0=\partial\Phi/\partial R$ and defining
$\kappa^2=\partial^2\Phi/\partial R^2+3v_c^2/R_0^2$, the epicyclic
frequency is

$$
\kappa^2=\frac{d\Omega^2}{d\ln R}+4\Omega^2
=\frac{v_c^2}{R^2}\left(4+\frac{d\ln v_c^2}{d\ln R}\right) ,
$$

where $\Omega=v_c/R$ is the circular frequency. For a flat rotation
curve ($v_c=\mathrm{const}$), $d\ln v_c^2/d\ln R=0$ and
$\kappa^2=2\Omega^2$, so $\kappa=\sqrt2\,\Omega$ — radial oscillations
are faster than orbital motion. For a Keplerian potential
($v_c^2\propto1/R$), $\kappa=\Omega$ — the epicycle degenerates into the
orbital ellipse. For solid-body rotation ($v_c\propto R$), $\kappa=2\Omega$.
These three limits bracket real galaxies: the Milky Way's inner disk
has $\kappa/\Omega\approx\sqrt2$–$2$, while the outer halo approaches
the flat-curve value (THEORETICALLY DERIVED; the flat-curve result is
used to estimate disk heating rates and the width of the stellar
distribution — MULTI-OBSERVATION SUPPORTED).

### A.3 Oort constants: explicit evaluation

The Oort constants are

$$
A=\frac12\left(\frac{v_c}{R}-\frac{dv_c}{dR}\right)_{R_0},\qquad
B=-\frac12\left(\frac{v_c}{R}+\frac{dv_c}{dR}\right)_{R_0},
$$

$$
C=-\frac12\left(\frac{\partial v_\phi}{\partial z}\right)_{R_0,0},\qquad
K=\frac12\left(\frac{\partial v_R}{\partial R}
ight)_{R_0,0}.
$$

For a flat rotation curve $dv_c/dR=0$:

$$
A=\frac{v_c}{2R_0}=\frac{220\ \mathrm{km\,s^{-1}}}{2\times8.2\ \mathrm{kpc}}
\approx13.4\ \mathrm{km\,s^{-1}\,kpc^{-1}},\qquad B=-A\approx-13.4 .
$$

The measured values are $A\approx15$ km s$^{-1}$ kpc$^{-1}$,
$B\approx-12$ km s$^{-1}$ kpc$^{-1}$ (Hipparcos/Gaia determinations;
the non-flat curve implies $dv_c/dR\neq0$ and hence $A\neq-B$).
The combination $A-B=v_c/R_0=\Omega_0\approx27$–$29$ km s$^{-1}$
kpc$^{-1}$ sets the local angular rotation rate, while $A+B=-dv_c/dR$
measures the rotation-curve slope — a direct probe of the local mass
distribution (DIRECTLY OBSERVED; the interpretation depends on the
adopted $R_0$, $v_c$ pair, which remain debated — CONTESTED in detail).

### A.4 Jeans equation: disk scale-height estimate

The vertical Jeans equation for a tracer population with vertical
velocity dispersion $\sigma_z$ in a disk with vertical gravitational
acceleration $g_z$ gives the density profile

$$
\frac{d\ln\nu}{dz}=-\frac{g_z}{\sigma_z^2}\cdot\frac{\nu}{\nu}
\;\Rightarrow\;\nu(z)\propto\exp\left(-\int_0^z\frac{g_z(z')}{\sigma_z^2}dz'\right).
$$

For an isothermal population ($\sigma_z$ constant) embedded in the
vertical field of an infinite sheet, Gauss's law gives
$g_z=2\pi G\Sigma\,\mathrm{sgn}(z)$, and the Jeans equation integrates
to an exponential profile

$$
\nu(z)=\nu_0\exp\left(-\frac{|z|}{h}\right),\qquad
h=\frac{\sigma_z^2}{2\pi G\Sigma},
$$

where $\Sigma$ is the total surface density of the disk (all components).
For the solar neighborhood, $\sigma_z\approx20$ km s$^{-1}$ for old
disk stars and $\Sigma\approx50\,M_\odot$ pc$^{-2}$. Converting:
$1\,M_\odot$ pc$^{-2}=1.989\times10^{30}/(3.086\times10^{16})^2
\approx2.09\times10^{-3}$ kg m$^{-2}$, so
$\Sigma\approx50\times2.09\times10^{-3}\approx0.104$ kg m$^{-2}$.
Then

$$
G\Sigma=(6.674\times10^{-11})(0.104)\approx6.94\times10^{-12}\ \mathrm{m\,s^{-2}},
$$

$$
h=\frac{\sigma_z^2}{2\pi G\Sigma}
=\frac{(20\times10^3\ \mathrm{m\,s^{-1}})^2}{2\pi(6.94\times10^{-12}\ \mathrm{m\,s^{-2}})}
=\frac{4.0\times10^8}{4.36\times10^{-11}}
\approx9.2\times10^{18}\ \mathrm{m}\approx300\ \mathrm{pc}.
$$

Dimensional check: $\sigma_z^2$ has units m$^2$ s$^{-2}$; $G\Sigma$ has
units (m$^3$ kg$^{-1}$ s$^{-2}$)(kg m$^{-2}$) = m s$^{-2}$; the ratio is
m — consistent. This $\sim300$ pc scale height matches the observed
thin-disk scale height for old stars (DIRECTLY OBSERVED; the simple
isothermal-sheet model captures the exponential form but not the
multi-component thin/thick disk structure — STRONGLY SUPPORTED
INCOMPLETE as a quantitative model).

### A.5 Tidal radius of a satellite galaxy

A satellite of mass $m$ orbiting a host of mass $M$ at distance $d$ is
tidally stripped beyond the Jacobi/tidal radius where the host's tidal
field balances the satellite's self-gravity:

$$
r_t\approx d\left(\frac{m}{3M}\right)^{1/3}.
$$

This is the same Hill-radius formula applied to galaxies. For the
Large Magellanic Cloud ($m\sim2\times10^{10}\,M_\odot$) orbiting the
Milky Way ($M_{\rm enc}\sim5\times10^{11}\,M_\odot$ within its orbit)
at $d\sim50$ kpc:

$$
r_t\approx50\ \mathrm{kpc}\times\left(\frac{2\times10^{10}}{3\times5\times10^{11}}\right)^{1/3}
=50\ \mathrm{kpc}\times(0.0133)^{1/3}\approx50\times0.237\approx12\ \mathrm{kpc}.
$$

The LMC's stellar disk extends to $\sim5$ kpc and its dark halo to
$\sim10$–$15$ kpc, so it is indeed near its tidal boundary — consistent
with the observed tidal tails and the ongoing Magellanic Stream
formation (MULTI-OBSERVATION SUPPORTED). This tidal-radius formula
underlies all models of galaxy harassment, tidal stripping in clusters,
and the survival of dwarf satellites (see `18_GALAXIES/`).

### A.6 Escape velocity and the local dark-matter density

The local escape velocity from the solar position follows from energy
conservation. For a spherical halo of total mass $M(<r)$, a particle at
$R_0$ escapes with speed

$$
v_{\rm esc}^2=v_c^2(R_0)+2\int_{R_0}^{\infty}\frac{GM(r)}{r^2}\,dr .
$$

For an isothermal ($v_c=\mathrm{const}$) halo extending to $r_{\rm max}$,
the integral gives $v_{\rm esc}^2=v_c^2[1+2\ln(r_{\rm max}/R_0)]$. With
$v_c=220$ km s$^{-1}$, $R_0=8.2$ kpc, and $r_{\rm max}\sim200$ kpc
(a plausible virial radius for the Milky Way),

$$
v_{\rm esc}\approx220\sqrt{1+2\ln(200/8.2)}
\approx220\sqrt{1+2\times3.19}
\approx220\times2.72\approx600\ \mathrm{km\,s^{-1}} .
$$

The measured local escape speed is $\sim500$–$550$ km s$^{-1}$
(Directly observed via high-velocity star kinematics; the exact value
depends on the halo mass model — CONTESTED in detail). The difference
between the naive estimate and observation illustrates that the Milky
Way's halo is not a perfect isothermal sphere: the rotation curve falls
at large radii, and the mass distribution is constrained by both the
rotation curve and the escape-velocity measurements (MULTI-OBSERVATION
SUPPORTED). This quantity also sets the velocity scale for unbound
hypervelocity stars and for the Local Group's escape dynamics. In
practice, $v_{\rm esc}$ is best estimated by fitting the full Galactic
potential (bulge + disk + halo) to all kinematic tracers simultaneously
rather than by any single-component formula (STRONGLY SUPPORTED
INCOMPLETE as a precision quantity; the methodology is standard in
galactic dynamics).
## 24. Bibliography

**Books**
- Binney, J., & Tremaine, S. *Galactic Dynamics* (2008), 2nd ed.,
  Princeton Univ. Press. [VERIFIED — standard reference]
- Sparke, L. S., & Gallagher, J. S. *Galaxies in the Universe*
  (2007), Cambridge Univ. Press. [VERIFIED]
- Mo, H., van den Bosch, F., & White, S. *Galaxy Formation and
  Evolution* (2010), Cambridge Univ. Press. [VERIFIED]

**Review articles / original papers**
- Oort, J. H. (1927), "Observational evidence confirming Lindblad's
  hypothesis of a rotation of the Galactic system," Bull. Astron. Inst.
  Netherlands 3, 275. [VERIFIED]
- Zwicky, F. (1933), "Die Rotverschiebung von extragalaktischen
  Nebeln," Helv. Phys. Acta 6, 110. [VERIFIED]
- Rubin, V. C., & Ford, W. K. (1970), "Rotation of the Andromeda
  nebula from a spectroscopic survey of emission regions," ApJ 159, 379.
  [VERIFIED]
- Navarro, J. F., Frenk, C. S., & White, S. D. M. (1996), "The
  structure of cold dark matter halos," ApJ 462, 563. [VERIFIED]
- Bovy, J. (2015), "Dynamical models of the Milky Way," ARA&A 53, 411.
  [VERIFIED — review]
- Gaia Collaboration (2016), "Gaia Data Release 1," A&A 595, A1.
  [VERIFIED]

**Catalogue/data**
- Gaia DR3 (astrometry, ~1.5 billion sources). [VERIFIED]
- ALMA, VLA/HI surveys; SDSS, APOGEE spectroscopic surveys. [VERIFIED]

**Mission documents**
- Gaia mission documentation; ALMA; HST/JWST lensing programs. [VERIFIED]

## 25. Glossary

- **Rotation curve** — circular velocity vs. galactocentric radius.
- **Dark matter halo** — extended invisible mass component.
- **Epicyclic frequency** — oscillation frequency of near-circular orbits.
- **Oort constants** — local Galactic shear/vorticity parameters.
- **Jeans equation** — moment equation relating kinematics to potential.
- **Stellar stream** — tidally stripped debris on an orbit.
- **Action-angle variables** — orbit classification coordinates.
- **NFW profile** — standard dark-matter halo density profile.
- **Lindblad resonance** — orbital resonance with spiral pattern.
- **Sgr A*** — Milky Way's central supermassive black hole.

## 26. Equation and Symbol Index

| Equation | Symbols |
|----------|---------|
| $v_c^2 = GM(R)/R$ | $v_c$: circular velocity [m s⁻¹]; $M(R)$: enclosed mass [kg]; $R$: radius [m] |
| $M(R) = v_c^2R/G$ | enclosed mass from flat rotation curve |
| $\Phi_{\rm MN} = -GM_d/\sqrt{R^2+(a+\sqrt{z^2+b^2})^2}$ | Miyamoto–Nagai disk potential [m² s⁻²]; $a,b$: scale lengths [m] |
| $\kappa^2 = d\Omega^2/d\ln R + 4\Omega^2$ | epicyclic frequency squared [s⁻²] |
| $A = -(R_0/2)d\Omega/dR$, $B = A-\Omega_0$ | Oort constants [km s⁻¹ kpc⁻¹] |
| Radial Jeans equation | see §5.5 for full form |

## 27. Suggested Further Study

- Binney & Tremaine (2008) — the standard textbook.
- Bovy (2015) review for Milky Way dynamics.
- `22_DARK_MATTER_AND_DARK_ENERGY/` for halo physics.
- `18_GALAXIES/` for formation and evolution.

