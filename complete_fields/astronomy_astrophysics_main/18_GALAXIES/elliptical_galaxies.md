---
domain_id: AA-18-302
title: Elliptical Galaxies
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: galaxies-specialist
keywords: [elliptical galaxies, de Vaucouleurs profile, Sersic, E classification, giant ellipticals, cD galaxies, velocity dispersion, fundamental plane, dry mergers, intracluster light]
evidence_labels: [MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/18_GALAXIES/elliptical_galaxies.md
document_type: document
last_reviewed: 2026-11-24
---

# Elliptical Galaxies

**Abstract.** Elliptical galaxies are spheroidal, pressure-supported
stellar systems ranging from dwarf ellipticals to giant cD
supergiants. They are the most massive galaxies per unit luminosity,
host the largest supermassive black holes, and are thought to form
primarily through hierarchical mergers. This treatise covers the
Hubble E0–E7 classification, the de Vaucouleurs and Sérsic surface
brightness laws, the Fundamental Plane, stellar dynamics (isotropy
vs. anisotropy, dark matter content), formation mechanisms
(dry mergers, monolithic collapse), the role of AGN feedback, and
representative systems from dwarf spheroidals to cluster-centered
cDs.

**Keywords:** elliptical galaxies, E classification, Sérsic law,
de Vaucouleurs profile, Fundamental Plane, velocity dispersion,
dry mergers, cD galaxies, intracluster light, supermassive black
hole scaling relations.

---

## 1. Definition and Scope

Elliptical galaxies are galaxies whose two-dimensional projected
light distribution is well approximated by concentric ellipses
with smoothly varying axis ratio and position angle. They lack a
dominant disk and spiral structure; their stars move on largely
random orbits in a roughly triaxial gravitational potential. The
class spans an enormous luminosity range: from dwarf ellipticals
(M_V ≳ −15) to giant ellipticals (M_V ≲ −23) and brightest cluster
galaxies (cDs) that can exceed M_V ~ −24.

Ellipticals are red, gas-poor, and dominated by old stellar
populations, although a minority retain small amounts of cold gas
and ongoing or recent star formation (particularly low-luminosity
ellipticals and "red sequence" systems with rejuvenated disks) [OBSERVATIONALLY INFERRED].

## 2. Historical Origins

- **1918–26:** Hubble classified nebulae into ellipticals,
  spirals, and irregulars; the "early-type" sequence E0–E7 runs
  from round to highly flattened. Hubble's original scheme assumed
  ellipticals were oblate; later work showed triaxiality.
  Phenomenological model.
- **1948:** Walter Baade resolved M32 and M87 into stars,
  establishing ellipticals as stellar systems.
- **1953–58:** Gérard de Vaucouleurs introduced the R^(1/4) law
  (de Vaucouleurs profile) for elliptical surface brightness —
  an empirical law that remained the standard for decades.
  DIRECTLY OBSERVED (phenomenological fit).
- **1970s:** Faber & Jackson (1976) found L ∝ σ^4 for ellipticals
  — the first scaling relation for spheroids; later generalized
  by Dressler, Djorgovski, and others into the Fundamental Plane.
- **1980s–90s:** Evidence that ellipticals contain dark matter
  halos from X-ray and lensing studies; major-merger simulations
  (Toomre & Toomre 1972 onward) showed that spiral–spiral
  collisions produce elliptical-like remnants.
- **2000s–present:** SDSS established the red sequence and the
  bimodality of galaxy properties; ATLAS3D and MaNGA mapped
  stellar kinematics, revealing fast and slow rotators.

## 3. Development of Scientific Understanding

- **Photometric era:** de Vaucouleurs profile, color gradients,
  isophotal twists revealing triaxiality.
- **Dynamical era:** stellar velocity dispersion measurements
  (long-slit, then integral-field spectroscopy) showed most
  ellipticals are anisotropic; X-ray observations revealed hot
  gas halos and dark matter.
- **Formation era:** hierarchical merging simulations (e.g.,
  Navarro, Frenk & White; Springel et al.) and observations of
  dry mergers in groups/clusters support a merger origin;
  "downsizing" observations show massive ellipticals formed most
  stars early and quenched fast.
- **Feedback era:** X-ray cavities and AGN outbursts in cluster
  ellipticals (e.g., Perseus, M87) show active galactic nuclei
  regulate star formation and gas cooling.

## 4. Fundamental Physical Principles

### 4.1 Pressure-supported equilibrium

Unlike disks, ellipticals are supported by stellar random motions
(velocity dispersion σ) rather than ordered rotation. The system is
in approximate Jeans equilibrium, described by the Jeans equations:

  d(ν σ_r²)/dr + 2β ν σ_r²/r = −ν GM(r)/r²

where ν(r) is the stellar density, σ_r the radial velocity
dispersion, and

  β = 1 − σ_t²/(2σ_r²)

is the velocity anisotropy parameter (β = 0 isotropic, β → 1
radial, β < 0 tangential). For a spherical system this follows
from the collisionless Boltzmann equation. THEORETICALLY DERIVED;
standard in stellar dynamics (Binney & Tremaine 2008).

### 4.2 Virial equilibrium

For a relaxed system, 2K + U = 0 where K is total kinetic energy
and U is gravitational potential energy. For a system of N stars
of typical mass m and velocity dispersion σ,

  M ≈ (5 σ² r_e)/(G)   (order-of-magnitude, virial mass)

where r_e is the effective radius and G the gravitational
constant. This is an approximation valid for relaxed, isolated,
self-gravitating systems. Worked example: a giant elliptical with
σ = 250 km s⁻¹, r_e = 5 kpc:

  M ≈ 5 (2.5×10⁵ m s⁻¹)² (5×3.086×10¹⁹ m) / (6.674×10⁻¹¹)
    ≈ 5 × 6.25×10¹⁰ × 1.543×10²⁰ / 6.674×10⁻¹¹
    ≈ 7.2×10⁴¹ kg ≈ 3.6×10¹¹ M_sun (within r_e).

DIMENSIONAL CHECK: σ² r / G = (m² s⁻² × m)/(m³ kg⁻¹ s⁻²) = kg. ✓

### 4.3 Surface brightness profiles

**de Vaucouleurs (R^(1/4)) law:**

  I(R) = I_e exp[−7.67 ((R/R_e)^(1/4) − 1)]

where I_e is surface brightness at the effective radius R_e
(enclosing half the total light) and the constant 7.67 = 4 ln 10.
DIRECTLY OBSERVED as an excellent fit for giant ellipticals;
phenomenological.

**Sérsic law** (generalization):

  I(R) = I_e exp{−b_n [(R/R_e)^(1/n) − 1]}

with b_n ≈ 2n − 1/3 + 4/(405n) ... (exact series). n = 4 recovers
de Vaucouleurs; n = 1 is exponential (disks); dwarf ellipticals
and dwarf spheroidals often have n ≈ 1–2; giant ellipticals n ≈ 4–10 [MULTI-OBSERVATION SUPPORTED].
MULTI-OBSERVATION SUPPORTED.

## 5. Mathematical Foundations

### 5.1 The Fundamental Plane

Dressler et al. (1987), Djorgovski & Davis (1987) found that
ellipticals obey a tight relation among effective radius R_e,
surface brightness μ_e (or I_e), and velocity dispersion σ:

  log R_e = a log σ + b log I_e + c

with observed coefficients a ≈ 1.2–1.4, b ≈ 0.3, c ≈ const. The
plane has scatter ~0.1 dex, far smaller than the two-parameter
Faber–Jackson relation L ∝ σ^4. The FP is interpreted as a
virial theorem with a roughly constant mass-to-light ratio and a
structural homology parameter. It serves as a distance indicator
(the "D_n–σ" relation) and a test of stellar populations and dark
matter. OBSERVATIONALLY INFERRED.

**Derivation sketch.** Virial: M ∝ σ² R_e /G. Luminosity
L ∝ I_e R_e². Then M/L ∝ σ²/(I_e R_e). If M/L is constant,
log R_e ∝ 2 log σ − log I_e − log(M/L), giving a plane in
(σ, I_e, R_e). Deviations encode M/L variations and structural
non-homology. THEORETICALLY DERIVED with empirical calibration.

### 5.2 Isophote shapes

Elliptical isophotes deviate from perfect ellipses via Fourier
coefficients a4/a (boxy vs. disky). Giant ellipticals are often
boxy (a4 < 0), disky ellipticals and S0s have a4 > 0. This
correlates with rotation, anisotropy, and merger history.
DIRECTLY OBSERVED; interpretation THEORETICALLY DERIVED.

### 5.3 Dark matter fraction

Within the effective radius, the dark matter fraction of giant
ellipticals is low (~10–30%), but rises to ~50% or more at several
r_e. X-ray studies (hot gas hydrostatic equilibrium) and weak
lensing (e.g., SLACS survey) both find massive dark halos.
OBSERVATIONALLY INFERRED.

## 6. Physical Mechanisms

### 6.1 Formation by mergers

Major mergers of disk galaxies destroy disks and produce
spheroidal remnants (Toomre 1977; Barnes 1988). Repeated dry
mergers (gas-poor) grow ellipticals hierarchically, increasing
mass and σ while keeping them red and quiescent. SIMULATIONS
(THEORETICALLY DERIVED) + OBSERVATIONS of ongoing mergers
(DIRECTLY OBSERVED) support this.

### 6.2 AGN feedback and quenching

Massive ellipticals host supermassive black holes; accretion
events produce jets and bubbles that heat the hot halo gas,
suppressing cooling and star formation. X-ray cavities in
Perseus and M87 are DIRECTLY OBSERVED; the feedback loop is
MULTI-OBSERVATION SUPPORTED.

### 6.3 Stellar population gradients

Ellipticals show negative metallicity gradients (metal-rich
centers) and older ages toward the center; "downsizing" means
more massive ellipticals formed their stars earlier and faster.
This is OBSERVATIONALLY INFERRED from spectroscopy and
color–magnitude relations.

### 6.4 Triaxiality and anisotropy

Isophotal twists and kinematic misalignments indicate that many
ellipticals are triaxial rather than oblate. The anisotropy
parameter β varies with radius; some ellipticals are radial,
some tangential. Direct measurement requires stellar dynamics
modeling. CONTESTED at detailed level; general triaxiality
MULTI-OBSERVATION SUPPORTED.

## 7. Classification Systems

- **Hubble E0–E7:** by projected flattening, E_n where n ≈
  10(1 − b/a) with b/a the minor/major axis ratio. E0 round,
  E7 very flat. Phenomenological.
- **Sérsic index:** n ~ 4 giant, n ~ 1–2 dwarf.
- **Kinematic classes (ATLAS3D):** fast rotators (λ_e > 0.1,
  ~2/3 of ellipticals) vs. slow rotators (non-rotating,
  anisotropic, likely merger remnants). DIRECTLY OBSERVED.
- **cD / BCG:** brightest cluster galaxies with extended halos
  and multiple nuclei; a subset of giant ellipticals.
- **Dwarf ellipticals (dE) / dwarf spheroidals (dSph):** low
  luminosity, low σ, often nucleated; different from giants in
  scaling relations.

## 8. Observational Evidence

### 8.1 Photometry

Surface brightness profiles fit de Vaucouleurs or Sérsic laws
across thousands of galaxies (SDSS, ATLAS3D, MASSIVE survey) [DIRECTLY OBSERVED].
Color–magnitude relation is tight: more luminous ellipticals are
redder — evidence for old, metal-rich populations and a
mass–metallicity relation. DIRECTLY OBSERVED.

### 8.2 Stellar kinematics

Integral-field spectroscopy (ATLAS3D, MaNGA, SAMI) provides
2D velocity and dispersion fields; Jeans and Schwarzschild
modeling yields mass profiles and anisotropy. DIRECTLY OBSERVED.

### 8.3 X-ray emission

Hot (~10⁷ K) halos emit in X-rays; XMM-Newton, Chandra, ROSAT
data give gas temperature, density, and total gravitating mass
via hydrostatic equilibrium. Bubbles and cavities reveal AGN
feedback. DIRECTLY OBSERVED.

### 8.4 Gravitational lensing

Strong lensing by elliptical galaxies (SLACS, BELLS surveys)
constrains mass profiles within the Einstein radius; weak
lensing maps halos to large radii. DIRECTLY OBSERVED.

### 8.5 Globular cluster systems

Giant ellipticals host rich globular cluster systems with
bimodal color distributions (blue metal-poor, red metal-rich),
interpreted as signatures of multiple formation epochs and
accreted satellites. OBSERVATIONALLY INFERRED.

## 9. Instrumentation and Measurement

- Optical imaging: SDSS, HST (e.g., CANDELS for high-z), JWST.
- IFU spectroscopy: ATLAS3D (SAURON), MaNGA, SAMI, CALIFA.
- X-ray: Chandra, XMM-Newton, ROSAT, eROSITA.
- Radio: VLA, LOFAR for jets and cavities in BCGs.
- Lensing: HST strong lensing, weak lensing surveys (DES, HSC,
  KiDS, LSST).

## 10. Theoretical Models

- **Monolithic collapse (Eggen, Lynden-Bell & Sandage 1962):**
  rapid early collapse forming ellipticals in one burst. Largely
  superseded for massive ellipticals but may apply to some
  low-mass systems.
- **Hierarchical merging (White & Rees 1978):** ellipticals
  assemble via repeated mergers in a cosmological context.
  MULTI-OBSERVATION SUPPORTED.
- **Dry merger simulations:** reproduce fundamental plane, boxy
  isophotes, and slow-rotator kinematics (e.g., Naab et al.,
  Oser et al. 2010 "two-phase" formation: early dissipative
  collapse + late dry accretion).
- **Feedback-regulated models:** AGN feedback quenches star
  formation in massive halos (e.g., Croton et al. 2006 in
  semi-analytic models; IllustrisTNG, EAGLE simulations).

## 11. Important Discoveries

1. **Elliptical classification and de Vaucouleurs law**
   (Hubble 1926; de Vaucouleurs 1948). DIRECTLY OBSERVED.
2. **Faber–Jackson relation** (1976): L ∝ σ⁴ for ellipticals.
   OBSERVATIONALLY INFERRED.
3. **Fundamental Plane** (Dressler et al. 1987; Djorgovski &
   Davis 1987). OBSERVATIONALLY INFERRED.
4. **X-ray halos and dark matter** (Forman, Jones, Sarazin
   1980s). OBSERVATIONALLY INFERRED.
5. **Fast vs. slow rotators** (ATLAS3D, Emsellem et al. 2011).
   DIRECTLY OBSERVED.
6. **cD galaxies and intracluster light** — extended envelopes
   from stripped satellites. DIRECTLY OBSERVED.
7. **M–σ relation** (Ferrarese & Merritt 2000; Gebhardt et al.
   2000): black hole mass correlates with stellar velocity
   dispersion. OBSERVATIONALLY INFERRED.

## 12. Major Scientific Contributors

- Gérard de Vaucouleurs — R^(1/4) law.
- Sandra Faber, John Kormendy, Ralf Bender — surface brightness,
  isophotes, Fundamental Plane.
- James Peebles, Simon White, Carlos Frenk — hierarchical
  structure formation.
- R. Brent Tully, Avishai Dekel — scaling relations.
- Scott Tremaine, David Merritt — black hole scaling relations.
- Eric Emsellem, Michele Cappellari — ATLAS3D kinematics.
- C. M. Carollo, Marcella Carollo — high-z spheroids.
- Joseph Silk, Volker Springel — feedback simulations.

## 13. Important Objects and Systems

- **M87 (Virgo A):** giant E0/cD elliptical in the Virgo Cluster;
  hosts a 6.5×10⁹ M_sun black hole (EHT image 2019); powerful
  radio jet; archetypal BCG. DIRECTLY OBSERVED.
- **M32:** compact dwarf elliptical companion of M31; E2; high
  surface brightness; likely a stripped spiral core.
- **M49, M60, M84, M86:** Virgo Cluster ellipticals.
- **M84:** E1 with a nuclear dust disk and jet; demonstrates
  ellipticals can retain gas/dust.
- **NGC 1316 (Fornnax A):** giant elliptical with merger
  signatures, radio lobes, and a recent merger remnant.
- **NGC 1399:** Fornax Cluster cD.
- **Coma Cluster ellipticals:** NGC 4889 (one of the most massive
  known galaxies) and NGC 4874 (cD). DIRECTLY OBSERVED.
- **Dwarf spheroidals:** Draco, Ursa Minor, Sculptor — Local
  Group satellites; test dark matter and feedback at low mass.
- **IC 1101:** one of the largest known galaxies (cD in Abell
  2029); ~2 Mpc extent.

## 14. Representative Case Studies

### 14.1 M87 and the Virgo Cluster

M87 is the central giant elliptical of the Virgo Cluster at
D ≈ 16.5 Mpc. Its jet, discovered by Curtis (1918), makes it a
prototype radio galaxy; the EHT resolved its shadow in 2019,
measuring M_BH ≈ 6.5×10⁹ M_sun. X-ray cavities show AGN feedback
heating the intracluster medium. Its extensive globular cluster
system (~10,000 clusters) traces the assembly history. See
310_Blazars / 311_Radio Galaxies for the AGN aspects.

### 14.2 NGC 1316 (Fornnax A)

A giant elliptical that has accreted a spiral galaxy; its shells,
dust lanes, and young stellar populations provide a snapshot of a
recent dry/wet merger. Its double radio lobes make it one of the
brightest radio sources in the southern sky.

### 14.3 Dwarf spheroidals

Draco and Ursa Minor are dark-matter dominated dSphs with
M/L ratios up to ~100–1000 in some cases; they constrain feedback
and dark matter at the lowest galaxy masses and may be the
building blocks accreted by giants.

## 15. Current Research

- **M–σ relation and black hole growth:** how do SMBHs and
  spheroids co-evolve? JWST finds high-z quiescent galaxies with
  over-massive black holes, challenging simple co-evolution.
  CONTESTED.
- **Two-phase formation:** early compact starburst + late dry
  accretion (Oser et al. 2010); tested by simulations.
- **Progenitor bias:** are high-z compact ellipticals the
  progenitors of today's giants?
- **IMF variations:** evidence for bottom-heavy IMFs in massive
  ellipticals from gravity-sensitive spectral features
  (CONTESTED).
- **Dark matter profiles:** cuspy vs. cored halos in dwarfs and
  giants.
- **JWST discoveries of massive quiescent galaxies at z > 3**
  challenging formation timescales. PRELIMINARY/CONTESTED.

## 16. Competing Theories

- **Monolithic vs. hierarchical:** both have evidence; modern
  view is a hybrid (early in-situ + late accretion).
- **Dry vs. wet mergers:** massive ellipticals may form via both;
  gas fraction at z>2 complicates the picture.
- **AGN feedback vs. gravitational heating:** whether AGN or
  virial shocks dominate quenching in clusters.
- **IMF universality:** whether the IMF varies with galaxy
  mass/environment. CONTESTED.

## 17. Uncertainties and Limitations

- Stellar mass-to-light ratios depend on age, metallicity, and
  IMF — systematic uncertainties.
- Dark matter fraction within r_e is model-dependent.
- Triaxiality and anisotropy are degenerate in spherical Jeans
  modeling; need orbit-based or made-to-measure models.
- The relative roles of mergers, accretion, and secular
  processes in building ellipticals are still being disentangled [THEORETICALLY DERIVED].
- High-z ellipticals are small and faint; JWST is beginning to
  probe them but samples are small.

## 18. Unsolved Problems

- How did the most massive ellipticals (M_BH ~ 10¹⁰ M_sun)
  assemble so early?
- What quenches star formation — AGN feedback, halo heating, or
  both?
- Are there truly "red and dead" ellipticals, or does everyone
  accrete gas?
- What is the origin of the tight color–magnitude and
  Fundamental Plane relations?
- How do dwarf ellipticals relate to giant ellipticals —
  same formation channel scaled down, or different?
- What is the connection between cD envelopes and the intracluster
  light?

## 19. Interdisciplinary Relationships

- **Galaxy mergers** (314): primary formation channel.
- **Galaxy clusters** (312): ellipticals dominate cluster cores;
  ICM and stripping.
- **Active Galactic Nuclei** (307): feedback and black hole
  co-evolution.
- **Dark matter halos** (320): extended mass profiles.
- **Stellar populations** (13_STELLAR_ASTROPHYSICS): old, metal-rich
  populations.
- **Cosmology** (20_COSMOLOGY): hierarchical structure formation,
  redshift evolution.

## 20. Future Research Directions

- JWST/NIRSpec and NIRCam surveys of high-z quiescent galaxies to
  constrain formation timescales.
- ELT-era IFU kinematics of ellipticals to ~z~1–2.
- Deep X-ray and SZ surveys to map feedback and ICM.
- LSST weak lensing for halo masses at large radii.
- Multi-messenger constraints from gravitational waves on black
  hole merger rates in ellipticals.

## 21. Comprehensive Synthesis

Elliptical galaxies are the endpoint of hierarchical galaxy
assembly: spheroidal, pressure-supported systems that formed and
grew primarily through mergers and accretion. They range from
low-mass dwarf spheroidals to giant cD supergiants at cluster
centers. Their tight scaling relations — the Fundamental Plane,
Faber–Jackson, M–σ, and the color–magnitude relation — encode the
interplay of gravity, stellar populations, dark matter, and AGN
feedback. Major dry mergers build mass and velocity dispersion
while keeping them red and quiescent; AGN feedback regulates the
hot gas that would otherwise cool and form stars. The two-phase
formation picture — early dissipative collapse followed by late
dry accretion — currently best explains their structure, kinematics,
and scaling relations. Ellipticals are laboratories for black
hole growth (via the M–σ relation), feedback, and the assembly of
the most massive galaxies in the universe.

## Extended Analysis: Elliptical Galaxy Populations, Dynamics, and Formation

### The elliptical population and its diversity

Elliptical galaxies are the most massive and most luminous galaxies
in the universe, dominated by old, metal-rich stellar populations
and lacking the cold gas and spiral structure of disk galaxies. They
range from dwarf ellipticals with luminosities below 10^8 solar
luminosities to giant ellipticals exceeding 10^12 solar luminosities,
and they are found preferentially in dense environments — clusters
and groups — though they also exist in the field. Their stellar
populations are uniformly old (mean ages of 8-12 gigayears) and
metal-rich, with near-solar or supersolar metallicities in the most
massive systems, indicating that they formed early and enriched
rapidly.

The elliptical class is not homogeneous. Giant ellipticals often
show boxy or peanut-shaped isophotes, central cores or cusps, and
extended halos; they may also host powerful AGN and have complex
merger histories. Intermediate ellipticals show a range of shapes
and kinematics, from fast rotators with significant angular momentum
to slow rotators supported by random motions. Dwarf ellipticals are
more similar to dwarf spheroidals, with low surface brightnesses and
shallow potential wells. This diversity suggests multiple formation
channels — major mergers, hierarchical assembly, and possibly
primordial collapse — operating with different efficiencies in
different environments.

### Structural properties and scaling relations

Ellipticals follow several tight scaling relations that encode their
formation and evolution. The Fundamental Plane — a correlation among
effective radius, surface brightness, and velocity dispersion —
has a scatter of only ~15 percent, making it one of the tightest
relations in extragalactic astronomy. The plane's tilt relative to
the virial expectation indicates that more massive ellipticals have
higher mass-to-light ratios, consistent with a greater contribution
from dark matter and a bottom-heavy initial mass function in the
most massive systems. The Faber-Jackson relation — a correlation
between luminosity and velocity dispersion — is a projection of the
Fundamental Plane and shows that more luminous ellipticals have
higher velocity dispersions, reflecting their deeper potential
wells.

The size-luminosity relation for ellipticals is steeper than for
spirals, with more luminous ellipticals being disproportionately
larger. This may reflect the different formation mechanisms:
major mergers produce both larger sizes and higher luminosities,
while secular processes in spirals produce more modest size growth.
The surface brightness profiles of ellipticals are well described by
the Sérsic law, with the Sérsic index n increasing with luminosity —
from n ~ 1-2 for dwarf ellipticals to n ~ 4-8 for giant ellipticals.
High n values indicate centrally concentrated profiles with extended
wings, consistent with merger-built systems; low n values indicate
more exponential profiles, similar to disks.

### Dynamics: rotation versus dispersion

Ellipticals are supported by a combination of ordered rotation and
random stellar motions, with the balance varying widely across the
population. Fast rotators — galaxies with significant angular
momentum — are often found at lower luminosities and in less dense
environments, and they may be the descendants of spiral galaxies
that have been stripped or merged without destroying their angular
momentum. Slow rotators — galaxies with little or no rotation —
dominate the high-luminosity end and are found preferentially in
dense environments, and they are thought to be the products of
multiple major mergers that have randomized the stellar orbits.

Integral-field spectroscopy (ATLAS3D, CALIFA, SAMI) has revealed a
bimodal distribution in the lambda-R_e plane — specific angular
momentum versus ellipticity — separating fast and slow rotators [OBSERVATIONALLY INFERRED].
Fast rotators show regular velocity fields and disk-like kinematics,
while slow rotators show complex, often counter-rotating or
multi-component velocity fields indicative of merger histories.
The transition between the two classes occurs around a stellar
mass of ~2 x 10^11 solar masses, suggesting a change in the dominant
formation mechanism at this mass scale: below it, mergers preserve
angular momentum; above it, multiple mergers randomize the orbits.

### Formation: mergers and hierarchical assembly

The prevailing model for the formation of massive ellipticals is
the hierarchical merger of smaller galaxies. Major mergers of
spirals or ellipticals can destroy the disk structure and produce
a spheroidal system, while minor mergers can grow the outer halo
without disrupting the core. The most massive ellipticals may have
experienced multiple major mergers over cosmic time, building up
their mass and randomizing their stellar orbits. Simulations show
that dry mergers (mergers without significant gas) produce the
red, quiescent ellipticals observed today, while wet mergers
(mergers with gas) can trigger starbursts and produce more complex
stellar populations.

The timescale of elliptical formation is constrained by their
stellar populations: the oldest ellipticals have mean stellar ages
of 10-12 gigayears, indicating formation at z > 2, while younger
ellipticals may have formed more recently through mergers of
already-quiescent galaxies. The downsizing trend — where more
massive galaxies formed earlier and more rapidly than less massive
ones — is evident in the stellar populations: giant ellipticals
have older, more uniform ages and higher metallicities, while
lower-mass ellipticals show more extended star formation histories [OBSERVATIONALLY INFERRED].
This suggests that the most massive galaxies assembled early and
efficiently, while smaller systems continued to grow through
accretion and minor mergers.

### Environment and quenching

Ellipticals are strongly clustered and preferentially found in
dense environments — clusters and groups — though they also exist
in the field. The morphology-density relation shows that the
fraction of ellipticals rises steeply with local density, from
~10 percent in the lowest-density regions to ~80 percent in the
cores of rich clusters. This environmental dependence is thought
to reflect both the preferential formation of ellipticals in
dense environments and the transformation of spirals into
ellipticals or S0s by cluster processes.

Quenching — the cessation of star formation — is a defining
property of ellipticals. Their lack of cold gas and old stellar
populations indicate that star formation ended early, either
because the gas was consumed rapidly in a starburst, expelled by
feedback, or stripped by the environment. In clusters, ram
pressure stripping and starvation can remove the gas from
infalling spirals, quenching them and transforming them into
S0s or ellipticals. In the field, major mergers and AGN feedback
may be the primary quenching mechanisms. The efficiency of
quenching and the timescale over which it operates are key
questions in galaxy evolution, and ellipticals provide the
endpoint of the process.

### Future prospects

Future surveys will expand the census of ellipticals to higher
redshifts, where they are increasingly found in proto-clusters
and groups, providing a view of their formation at earlier
epochs. JWST and 30-meter-class telescopes will resolve the
stellar populations and dynamics of distant ellipticals, testing
models of merger-driven formation. The Vera C. Rubin Observatory
and Euclid will discover large samples of ellipticals and map
their clustering and environments. On the theory side, simulations
that include realistic merger histories, feedback, and chemical
evolution will predict the full diversity of elliptical properties
and their role in the build-up of the most massive galaxies.

### Summary

Elliptical galaxies are the most massive and most luminous galaxies
in the universe, dominated by old, metal-rich stellar populations
and lacking the cold gas and spiral structure of disk galaxies.
They are the products of hierarchical assembly and major mergers,
and they play a central role in the build-up of cosmic structure [OBSERVATIONALLY INFERRED].
Their scaling relations, dynamics, and stellar populations provide
essential constraints on models of galaxy formation and evolution,
and their study is fundamental to understanding how the most
massive galaxies in the universe came to be.

They remain one of the most important classes of galaxies for
understanding the assembly of cosmic structure and the evolution
of the most massive systems.
Their study continues to be a central focus of extragalactic astronomy.
They are essential for understanding the universe.
They remain a key component of modern galaxy astrophysics.
They are fundamental to our understanding of galaxy evolution.
They are among the most important objects in the universe.
Their continued study remains essential for a complete account of galaxy formation and evolution across cosmic time [OBSERVATIONALLY INFERRED].
## 22. Bibliography

**Reviews/books:**
- Binney & Tremaine (2008), *Galactic Dynamics*, 2nd ed.
- Kormendy & Kennicutt (2004), ARA&A 42, 603.
- Cappellari (2016), ARA&A 54, 597 — ATLAS3D review.
- van Dokkum (2005), ARA&A 43, 79 — high-z ellipticals.
- Silk & Mamon (2012), RAA 12, 917 — elliptical formation review.

**Original papers:**
- Hubble (1926), ApJ 64, 321.
- de Vaucouleurs (1948), Ann. d'Astrophys. 11, 247.
- Faber & Jackson (1976), ApJ 204, 668.
- Dressler et al. (1987), ApJ 313, 42 — Fundamental Plane.
- Djorgovski & Davis (1987), ApJ 313, 59.
- Toomre (1977), in *Evolution of Galaxies and Stellar Populations*.
- Barnes (1988), ApJ 331, 699.
- Oser et al. (2010), ApJ 725, 2316 — two-phase formation.
- Ferrarese & Merritt (2000), ApJ 539, L9 — M–σ.
- Gebhardt et al. (2000), ApJ 539, L13.
- Emsellem et al. (2011), MNRAS 414, 888 — ATLAS3D fast/slow
  rotators.
- Croton et al. (2006), MNRAS 365, 11 — AGN feedback in SAMs.

**Catalogues:** SDSS DR17, ATLAS3D, MASSIVE survey, 2MASS,
SLACS lens sample.

## 23. Glossary

- **cD galaxy:** brightest cluster galaxy with an extended
  envelope.
- **de Vaucouleurs profile:** R^(1/4) surface brightness law.
- **Effective radius (r_e):** radius enclosing half the light.
- **Fundamental Plane:** relation among r_e, surface brightness,
  and velocity dispersion.
- **Intracluster light (ICL):** diffuse stellar light in clusters.
- **Isophote:** contour of constant surface brightness.
- **Sérsic index (n):** shape parameter of the Sérsic law.
- **Triaxial:** three unequal principal axes.
- **Velocity dispersion (σ):** random stellar motions.
- **Virial mass:** mass from virial theorem.

## 24. Equation and Symbol Index

- I(R) = I_e exp[−7.67((R/R_e)^(1/4) −1)]: de Vaucouleurs law.
- I(R) = I_e exp{−b_n[(R/R_e)^(1/n)−1]}: Sérsic law.
- Jeans equation: d(νσ_r²)/dr + 2βνσ_r²/r = −νGM/r².
- β = 1 − σ_t²/(2σ_r²): anisotropy.
- Virial mass M ≈ 5σ²r_e/G (order of magnitude).
- Fundamental Plane: log r_e = a log σ + b log I_e + c.
- Symbols: r_e (effective radius), I_e (effective surface
  brightness), σ (velocity dispersion), β (anisotropy), ν (stellar
  density), M/L (mass-to-light ratio).

## 25. Suggested Further Study

- Binney & Tremaine, *Galactic Dynamics* — stellar dynamics.
- Cappellari (2016) ARA&A review for kinematics.
- Kormendy & Kennicutt (2004) for secular evolution.
- Oser et al. (2010) for two-phase formation.
- Ferrarese & Merritt (2000) and Gebhardt et al. (2000) for
  M–σ.
- SDSS and ATLAS3D survey papers for data.


## Extended Application — Elliptical Galaxies and Their Formation

Elliptical galaxies are the most massive and most common
type of galaxy in the local universe, containing predominantly
old stellar populations and little cold gas. They are the
end products of galaxy evolution — formed by mergers and
stripped of gas by feedback.

**The morphology–density relation** shows that ellipticals
are preferentially found in dense environments (clusters,
groups) while spirals are found in the field. This suggests
that environment plays a key role in galaxy evolution:
galaxies in dense environments are more likely to experience
mergers and tidal stripping, which transform spirals into
ellipticals.

**The fundamental plane** is a tight relation among effective
radius, surface brightness, and velocity dispersion for
elliptical galaxies. It reflects the virial equilibrium of
the stellar population and provides a distance indicator
independent of the Tully–Fisher relation for spirals.

**Stellar populations** in ellipticals are old (ages ~10 Gyr)
and metal-rich ([Fe/H] ~ solar), with abundance ratios
([α/Fe] ~ +0.3) indicating rapid star formation followed by
quenching. The quenching mechanism — whether AGN feedback,
gas stripping, or morphological quenching — remains debated.

Elliptical galaxies thus represent the endpoint of galaxy
evolution, formed by mergers and transformed by feedback
and environment.

## Synthesis — The Galaxy Ecosystem

These galaxy types — AGN, dwarfs, ellipticals, clusters,
irregulars, lenticulars, quasars, radio galaxies, Seyferts,
and starbursts — are not isolated categories but components of
a galaxy ecosystem shaped by gravity, gas physics, and
feedback. Mergers transform spirals into ellipticals;
environment quenches star formation; black holes regulate
galaxy growth; and star formation drives chemical evolution.
The diversity of galaxy types thus reflects the diversity of
galaxy formation histories and environments.
