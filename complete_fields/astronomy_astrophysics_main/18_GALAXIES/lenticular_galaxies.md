---
domain_id: AA-18-303
title: Lenticular Galaxies
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: galaxies-specialist
keywords: [lenticular galaxies, S0 galaxies, transition galaxies, morphology-density relation, ram pressure stripping, gas-poor disks, bulge-dominated disks, Virgo, Coma]
evidence_labels: [MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/18_GALAXIES/lenticular_galaxies.md
document_type: document
last_reviewed: 2026-11-24
---

# Lenticular Galaxies

**Abstract.** Lenticular (S0) galaxies are the transition class
between spiral and elliptical galaxies: they possess a prominent
disk like spirals but lack significant spiral arms and are largely
devoid of cold gas and recent star formation like ellipticals [OBSERVATIONALLY INFERRED].
They are disproportionately common in dense environments
(clusters), motivating environmental transformation scenarios —
ram pressure stripping, starvation, and harassment — of infalling
spirals. This treatise covers the definition and classification of
S0s, their structural properties, formation channels, environmental
effects, and representative objects in the Virgo and Coma clusters.

**Keywords:** lenticular galaxies, S0 galaxies, transition class,
morphology–density relation, ram pressure stripping, gas stripping,
harassment, quenching, Virgo Cluster, Coma Cluster.

---

## 1. Definition and Scope

Lenticular galaxies (Hubble type S0, de Vaucouleurs notation)
occur in two broad structural forms:

- **S0 with a bulge + smooth disk:** a prominent spheroidal bulge
  and an axisymmetric disk without spiral structure. Subtypes
  S0⁻, S0⁰, S0⁺ (and SB0 for barred) grade the bulge-to-disk
  ratio.
- **Bulgeless S0 / pure disk:** some S0s have little or no bulge,
  blurring the boundary with ellipticals.

Key defining properties: a disk-dominated light distribution
(bulge + exponential disk), no organized spiral arms or strong
star formation, low gas content (HI and H2 fractions much lower
than spirals of comparable luminosity), and red colors dominated
by old stellar populations.

S0s occupy the "red sequence" and are strongly concentrated in
dense environments — clusters and groups — relative to spirals.
This environmental segregation is central to their interpretation
as transformed spirals.

## 2. Historical Origins

- **1926:** Hubble placed S0 on the tuning fork between ellipticals
  and spirals, calling them "transition" or "early-type disk"
  systems. He noted they appeared more common in clusters.
- **1950s–70s:** Photometric studies confirmed S0s have disks
  (exponential profiles) plus bulges; some contain residual dust
  and weak star formation.
- **1970s–80s:** The morphology–density relation (Dressler
  1980) quantified that S0 fraction rises and spiral fraction
  falls with local galaxy density — direct evidence for
  environmental transformation.
- **1980s–present:** Ram pressure stripping (Gunn & Gott 1972),
  starvation, and harassment emerged as candidate mechanisms;
  HI surveys (e.g., Chung et al. 2009) mapped stripped gas tails
  in clusters like Virgo and Coma.
- **1990s–present:** Integral-field spectroscopy (ATLAS3D) showed
  S0s have complex kinematics — many retain rotation, confirming
  a disk origin rather than pure elliptical ancestry.

## 3. Development of Scientific Understanding

- **Photometric era:** identification of bulge + disk structure;
  Sérsic+exponential decompositions.
- **Gas era:** HI and CO surveys showed S0s are gas-poor but not
  gas-free; some retain molecular gas and residual star formation [THEORETICALLY DERIVED].
- **Kinematic era:** stellar and ionized-gas kinematics reveal
  that many S0s are fast rotators like spirals, not slow
  pressure-supported ellipticals.
- **Environmental era:** HI deficiency, truncated gas disks,
  one-sided tails, and quenched star formation in clusters point
  to stripping processes acting on infalling spirals.

## 4. Fundamental Physical Principles

### 4.1 Ram pressure stripping

A galaxy moving through the hot intracluster medium (ICM) at
velocity v experiences a ram pressure

  P_ram = ρ_ICM v²

where ρ_ICM is the ICM mass density. This pressure can exceed the
restoring gravitational force per unit area of the galaxy's gas
disk, stripping gas beyond a truncation radius. The condition for
a gas element at radius R to be stripped is roughly

  ρ_ICM v² > 2π G Σ_* Σ_gas   (order-of-magnitude; see Gunn &
  Gott 1972 and subsequent refinements)

where Σ_* and Σ_gas are the stellar and gas surface densities.
DIRECTLY OBSERVED in Virgo and Coma (HI tails, truncated disks);
THEORETICALLY DERIVED condition.

**Worked example:** A spiral moving at v = 1000 km s⁻¹ through
ICM of density ρ = 10⁻²⁷ g cm⁻³ = 10⁻³⁰ kg m⁻³:

  P_ram = 10⁻³⁰ × (10⁶)² = 10⁻¹⁸ Pa.

This pressure, sustained for ~10⁸–10⁹ yr, can remove a large
fraction of the ISM of a Milky-Way-mass galaxy. DIMENSIONAL:
density × velocity² = pressure. ✓

### 4.2 Starvation (strangulation)

If ram pressure is insufficient to strip existing gas, the galaxy
can be "starved" of fresh accretion when its hot halo is removed
by the ICM (McCarthy et al. 2008). Star formation then declines
on the gas-consumption timescale (~1–2 Gyr), producing a gradual
quenching that preserves the disk. OBSERVATIONALLY INFERRED.

### 4.3 Harassment

High-speed encounters with other cluster galaxies and the tidal
field of the cluster potential heat stellar orbits and can
transform disks (Moore et al. 1996, 1998). Repeated impulsive
encounters can thicken disks and erase spiral structure. N-body
SIMULATIONS + OBSERVATIONS support this as a secondary channel.

### 4.4 Disk fading

Even without stripping, if star formation ceases, the disk fades
passively; the bulge (old stars) becomes relatively more
prominent, and the galaxy migrates from Sb/Sc to S0 in
appearance. This "morphological quenching" can occur after gas
removal. OBSERVATIONALLY INFERRED.

### 4.5 Virial theorem for clusters (context)

The cluster potential that drives stripping is itself governed
by the virial theorem: for a cluster of galaxies + ICM with
dispersion σ_cl and radius R_cl, M ≈ 5 σ_cl² R_cl / G. For the
Virgo Cluster σ ≈ 700–800 km s⁻¹, R ~ 1–2 Mpc gives M ~
(4–8)×10¹⁴ M_sun, consistent with X-ray and lensing mass
estimates. See 312_Galaxy Clusters for details.

## 5. Mathematical Foundations

### 5.1 Structural decomposition

S0s are fit with a Sérsic bulge + exponential disk:

  I(R) = I_b exp{−b_n[(R/R_b)^(1/n)−1]} + I_d exp(−R/h_d)

Bulge-to-total ratios B/T span ~0.2–0.9. Many S0s have n ≈ 1–4
bulges; pure-disk S0s exist. DIRECTLY OBSERVED.

### 5.2 Tully–Fisher for S0s

S0s roughly follow the Tully–Fisher relation but are offset from
spirals at fixed luminosity because their stellar populations are
older (higher M/L). This offset quantifies the fading after
star formation ceased. OBSERVATIONALLY INFERRED.

### 5.3 Gas deficiency parameter

The HI deficiency (Haynes & Giovanelli 1984):

  DEF_HI = log(M_HI_expected) − log(M_HI_observed)

where expected is from the optical diameter/luminosity for
isolated galaxies of the same type. DEF > 0.3 indicates
deficiency; Virgo spirals and S0s show DEF up to ~1. DIRECTLY
OBSERVED.

### 5.4 Star formation timescale

After stripping, star formation declines as gas is consumed:

  τ_SF ≈ M_gas / SFR ≈ Σ_gas / Σ_SFR

Typical disk gas consumption times ~1–3 Gyr, consistent with
the observed gradual transition. THEORETICALLY DERIVED.

## 6. Physical Mechanisms

### 6.1 Environmental transformation

In clusters, infalling spirals are transformed into S0s by
ram pressure, starvation, and harassment. The process preserves
the disk (rotation) while removing gas and spiral structure [MULTI-OBSERVATION SUPPORTED].
MULTI-OBSERVATION SUPPORTED.

### 6.2 Pre-processing in groups

Many S0s may form in groups before cluster infall; group-scale
tides and mergers also strip gas. OBSERVATIONALLY INFERRED.

### 6.3 Mergers and secular evolution

Some S0s form via mergers of spirals (producing bulge-dominated
disks) or via bar-driven gas consumption (secular evolution).
Minor contributors to the overall population. STRONGLY SUPPORTED
INCOMPLETE.

### 6.4 Morphological quenching

Stable disk structures (e.g., a strong bar or bulge) can stabilize
gas against collapse, suppressing star formation even when gas
remains — "morphological quenching." THEORETICALLY DERIVED;
OBSERVATIONALLY INFERRED in some systems.

## 7. Classification Systems

- **Hubble/de Vaucouleurs:** S0⁻, S0⁰, S0⁺, SB0, with S0/a as a
  transition to Sa.
- **Structural:** bulge+disk vs. pure disk; Sérsic indices.
- **Kinematic:** fast rotators (most S0s) vs. slow rotators
  (some, more elliptical-like).
- **Environmental:** cluster S0s vs. field S0s (field S0s may be
  merger products or faded spirals).
- **Gas content:** gas-poor vs. residual-gas S0s.

## 8. Observational Evidence

### 8.1 Morphology–density relation

Dressler (1980) showed S0 fraction rises from ~10% in the field
to ~50%+ in rich cluster cores, while spiral fraction falls.
Confirmed by SDSS and many cluster studies. DIRECTLY OBSERVED.

### 8.2 Gas deficiency and tails

HI imaging (VLA, ALFALFA, Westerbork) reveals truncated HI disks
and one-sided tails pointing away from cluster centers in Virgo
and Coma (e.g., Chung et al. 2007, 2009). DIRECTLY OBSERVED.

### 8.3 Kinematics

ATLAS3D found most S0s are fast rotators with rotation-dominated
kinematics, supporting a spiral origin. DIRECTLY OBSERVED.

### 8.4 Star formation and colors

S0s are red, with low specific star formation rates; a minority
show residual Hα, UV, or mid-IR emission. SDSS color–magnitude
relation places them on the red sequence. DIRECTLY OBSERVED.

### 8.5 Clustercentric trends

S0 fraction and HI deficiency increase toward cluster centers;
spirals dominate the outskirts (infalling population). DIRECTLY
OBSERVED.

## 9. Instrumentation and Measurement

- Optical imaging: SDSS, HST, VLT surveys of clusters.
- HI 21-cm: VLA, Westerbork Synthesis Radio Telescope, Arecibo
  (ALFALFA), ASKAP (WALLABY).
- Molecular gas: CO surveys (e.g., xCOLD GASS, ATLAS3D).
- IFU spectroscopy: ATLAS3D, MaNGA, SAMI.
- X-ray: Chandra, XMM-Newton for ICM density mapping.
- Hα narrowband imaging for residual star formation.

## 10. Theoretical Models

- **Ram pressure stripping models:** hydrodynamic simulations
  (e.g., Roediger & Brüggen; Steinhauser et al.) reproduce
  truncated disks and tails.
- **Starvation models:** semi-analytic and hydrodynamic sims
  show gradual quenching after hot halo removal.
- **Harassment models:** N-body simulations of repeated
  encounters (Moore et al. 1996).
- **Cosmological simulations:** IllustrisTNG, EAGLE, Magneticum
  produce realistic morphology–density relations and S0
  populations, reproducing clustercentric gradients.
  MULTI-OBSERVATION SUPPORTED.

## 11. Important Discoveries

1. **S0 classification as transition type** (Hubble 1926).
   Phenomenological model.
2. **Disk structure in S0s** — photometric decomposition.
   DIRECTLY OBSERVED.
3. **Morphology–density relation** (Dressler 1980). DIRECTLY
   OBSERVED.
4. **Ram pressure stripping** (Gunn & Gott 1972 theory; later
   direct observations of tails). THEORETICALLY DERIVED +
   DIRECTLY OBSERVED.
5. **Fast-rotator kinematics in S0s** (ATLAS3D, Emsellem et al.
   2011). DIRECTLY OBSERVED.
6. **HI deficiency in cluster spirals** (Haynes & Giovanelli
   1984). DIRECTLY OBSERVED.
7. **Residual gas and star formation in some S0s** — not all
   S0s are fully quenched. DIRECTLY OBSERVED.

## 12. Major Scientific Contributors

- Edwin Hubble — classification.
- James E. Gunn & Ivan Gott — ram pressure theory (1972).
- Alan Dressler — morphology–density relation (1980).
- Albert Bosma, Riccardo Giovanelli, Martha Haynes — HI
  deficiency.
- Erik Tinsley, Sandra Faber — S0 stellar populations.
- Françoise Combes, Gary Bower — environmental processes.
- Eric Emsellem, Michele Cappellari — ATLAS3D kinematics.
- Chris Mihos, Chris Roediger — stripping simulations.

## 13. Important Objects and Systems

- **Virgo Cluster S0s:** NGC 4382 (M85), NGC 4406 (M86), NGC
  4371, NGC 4493. M86 shows a prominent X-ray tail from
  ram-pressure-stripped gas — a textbook case.
- **Coma Cluster S0s:** NGC 4873, NGC 4860, PGC 43938; the Coma
  Cluster is rich in S0s at its core.
- **Fornax Cluster S0s:** NGC 1380, NGC 1381, NGC 1387; Fornax is
  a nearby, well-studied cluster.
- **NGC 1023:** nearby field/group S0, prototype for
  bulge+disk decomposition studies.
- **NGC 4111:** edge-on S0 with a prominent dust lane — shows
  S0s can retain dust and some gas.
- **NGC 4762:** one of the flattest known S0s (E7-like disk);
  a bulgeless S0.
- **NGC 2859:** barred S0 (SB0) in a group.
- **Centaurus Cluster:** rich in S0s; NGC 4696 is the cD
  elliptical, with many S0s around it.

## 14. Representative Case Studies

### 14.1 M86 (NGC 4406) in Virgo

M86 is a bright S0 in the Virgo Cluster with a spectacular
X-ray tail extending ~150 kpc, produced by ram-pressure
stripping of its hot gas halo as it moves through the ICM.
Its stellar body is largely undisturbed — a snapshot of
stripping in action. Chandra and XMM-Newton imaging plus VLA
radio data confirm the mechanism.

### 14.2 NGC 4111

An edge-on S0 with a thin, prominent dust lane and some residual
star formation. It demonstrates that S0s are not uniformly
gas-free: some retain molecular gas, dust, and weak star
formation, likely acquired via minor mergers or residual gas [OBSERVATIONALLY INFERRED].

### 14.3 The morphology–density relation in Coma

Dressler's original work and later SDSS analyses show that the
Coma Cluster core is dominated by S0s and ellipticals, while
spirals populate the outskirts. The transition radius marks the
region where ICM density and galaxy velocities produce efficient
stripping.

## 15. Current Research

- **Pre-processing vs. cluster stripping:** how much of the S0
  transformation happens in groups before cluster infall?
  PRELIMINARY/CONTESTED.
- **Residual gas in S0s:** origin of the small gas reservoirs
  (accretion, mergers, incomplete stripping). CONTESTED.
- **Quenching timescales:** how long does the spiral→S0
  transformation take? Studies of post-starburst and
  "green valley" galaxies constrain it to ~1–3 Gyr.
  OBSERVATIONALLY INFERRED.
- **Field S0s:** do all S0s come from clusters, or do some form
  via mergers in the field? The field S0 population is small
  and heterogeneous. CONTESTED.
- **High-z S0s:** JWST is finding massive quiescent disk galaxies
  at z > 2 that may be S0 progenitors; their formation channel
  is uncertain. PRELIMINARY.

## 16. Competing Theories

- **Ram pressure vs. starvation vs. harassment:** which dominates
  depends on galaxy mass, orbit, and ICM density; likely all
  operate. CONTESTED for individual objects.
- **Stripped spiral vs. primordial S0:** are all cluster S0s
  transformed spirals, or do some form directly as gas-poor
  disks? CONTESTED.
- **Dry vs. wet merger origin for field S0s.**

## 17. Uncertainties and Limitations

- Stripping is time-dependent and orbit-dependent; snapshots
  show a range of stages.
- The ICM density is clumpy and multiphase; simple ρv² estimates
  have large uncertainties.
- Distinguishing S0s from ellipticals at high inclination is
  hard; bulgeless S0s blur the boundary.
- Stellar population ages and metallicities of S0s are less
  constrained than for ellipticals.
- Field S0s are rare; small-number statistics limit conclusions.

## 18. Unsolved Problems

- What fraction of S0s are stripped spirals vs. merger products
  vs. primordial gas-poor disks?
- How does the transformation timescale depend on galaxy mass
  and cluster-centric radius?
- Why do some S0s retain molecular gas and dust?
- Do S0s at high redshift exist in significant numbers, and
  how did they form before clusters were mature?
- How does the morphology–density relation evolve with redshift?

## 19. Interdisciplinary Relationships

- **Spiral galaxies** (301): the likely progenitors.
- **Elliptical galaxies** (302): the other endpoint of
  transformation.
- **Galaxy clusters** (312): the environment driving stripping.
- **Galaxy evolution** (316): environmental quenching channel.
- **Interstellar medium** (16_INTERSTELLAR_MEDIUM): gas removal
  and multiphase ICM.
- **Galaxy mergers/interactions** (314, 315): alternative
  formation channels.
- **Star formation** (17_STAR_FORMATION): quenching of disk
  star formation.

## 20. Future Research Directions

- Deep HI surveys with SKA/MeerKAT/WALLABY mapping stripping in
  hundreds of clusters.
- JWST observations of high-z quiescent disks to test whether
  S0s existed early.
- Cosmological simulations with resolved ISM (e.g., TNG50, FIRE)
  to quantify stripping vs. starvation vs. harassment.
- IFU surveys mapping the kinematic transition from spiral to
  S0.
- Studies of molecular gas in S0s to understand residual star
  formation.

## 21. Comprehensive Synthesis

Lenticular galaxies are the transition population between spirals
and ellipticals: disk systems that have lost their gas and spiral
structure but retained their disks and rotation. Their strong
environmental segregation — abundant in clusters, rare in the
field — and their kinematic similarity to spirals point to an
origin as transformed spirals. The primary mechanisms are ram
pressure stripping of cold gas by the hot intracluster medium,
starvation of gas accretion, and tidal harassment. The
morphology–density relation is one of the most direct empirical
links between galaxy properties and large-scale environment.
S0s preserve a fossil record of environmental quenching: their
red colors, low gas fractions, residual molecular gas, and
truncated HI disks trace the stripping process. They are a
critical piece of the galaxy evolution puzzle, connecting the
star-forming spiral population to the quiescent elliptical
population in dense environments.

## Extended Analysis: S0 Galaxy Populations, Formation Channels, and Evolution

### The lenticular population and its place in the Hubble sequence

Lenticular galaxies — S0s in Hubble's original notation — occupy the
transition zone between ellipticals and spirals, with a prominent
bulge and a smooth, featureless disk but no spiral arms or
significant ongoing star formation. They are the most common galaxy
type in rich clusters, where they can outnumber both ellipticals and
spirals, yet they are relatively rare in the field. This strong
environmental dependence is one of the key clues to their origin:
S0s are thought to be stripped or quenched spiral galaxies whose
disks have been transformed by cluster processes, rather than a
fundamentally different type of galaxy formed through a distinct
channel.

The S0 class is heterogeneous. Some S0s have lenses — bright,
ring-like enhancements in the disk — while others do not. Some have
prominent bulges and small disks (bulge-dominated S0s), while others
have large, extended disks with small bulges (disk-dominated S0s).
Some retain small amounts of gas and show weak star formation or
LINER-like nuclear activity, while others are completely gas-free [OBSERVATIONALLY INFERRED].
This diversity suggests multiple formation paths: stripping of
spirals, merging of spirals, fading of starburst disks, and possibly
a primordial channel in which S0-like systems form directly from
hot gas in massive halos.

### Formation channels: stripping, starvation, and harassment

The dominant formation channel for cluster S0s is environmental
processing of infalling spiral galaxies. Ram pressure stripping can
remove the gas disk of a spiral moving through the intracluster
medium, quenching star formation while leaving the stellar disk
intact; over gigayears the disk fades and reddens, evolving into an
S0. Starvation (strangulation) — the removal or cutoff of the gas
supply without immediate stripping of the existing disk gas —
produces a slower transition in which star formation declines over
the gas-consumption timescale of several gigayears. Tidal harassment
by repeated high-speed encounters with other cluster galaxies can
heat the disk, thickening it and destroying spiral structure, also
producing S0-like morphology. The relative importance of these
mechanisms depends on cluster mass, galaxy orbit, and infall time,
and the observed mix of S0 properties in different clusters reflects
the competition among them.

Mergers provide a second channel. Major mergers of spirals can
destroy the disk and produce an elliptical, but mergers of smaller
systems or unequal-mass encounters can thicken and heat a disk
without destroying it, producing an S0. Gas-rich mergers can also
trigger a starburst that consumes the gas and leaves a quiescent
disk. In the field, where ram pressure is absent, S0s may form
through mergers or through the fading of starburst disks, though
their rarity in the field suggests these channels are less
efficient than environmental stripping.

### Structural properties and scaling relations

S0 galaxies follow many of the same scaling relations as ellipticals
and spirals, providing clues to their origin. Their bulges lie on
the same Fundamental Plane as ellipticals, suggesting a common
formation mechanism for the spheroidal component. Their disks follow
the Tully-Fisher relation — a correlation between rotation velocity
and luminosity — but offset from spirals toward lower luminosity at
a given rotation speed, consistent with fading of the stellar
population after star formation ceases. Their size-luminosity and
surface-brightness relations also resemble those of ellipticals,
though with a wider scatter that may reflect the diversity of
formation histories.

The stellar populations of S0s are old and metal-rich, with mean
ages of 8-12 gigayears and near-solar metallicities in the bulge.
Their disks show a range of ages, with some retaining intermediate-
age populations that record the quenching time. Spatially resolved
studies show that S0s often have older, more metal-rich bulges and
younger, more metal-poor disks — a pattern consistent with the
inside-out formation of spirals followed by outside-in quenching by
environmental stripping. The presence of lenses in some S0s may
record the location of a past star-forming ring or a resonance in
the disk potential, providing fossil evidence of the galaxy's
spiral past.

### Gas content and residual star formation

Unlike ellipticals, many S0s retain small amounts of neutral and
molecular gas, particularly in their centers and in ring-like
structures. The gas masses are typically 10^7-10^9 solar masses,
much less than in spirals but sufficient to fuel modest star
formation or nuclear activity. The gas kinematics are often
disordered or counter-rotating relative to the stars, suggesting
that the gas was accreted after the disk formed or that it is the
remnant of a merger. Some S0s show evidence for molecular gas
concentrations in their centers that may fuel low-level AGN
activity, while others have gas distributed in extended rings or
disks.

The presence of gas and residual star formation in S0s complicates
the simple picture of complete quenching. It suggests that the
transition from spiral to S0 is not always total: some galaxies
retain enough gas to form stars at low rates for gigayears after
stripping, while others may reaccrete gas from the intracluster
medium or from stellar mass loss and reignite star formation. The
diversity of S0 gas properties may therefore reflect differences in
the timing and completeness of the stripping process, as well as
in the galaxy's orbit within the cluster.

### Dynamics and dark matter halos

S0s are supported by a combination of rotation and velocity
dispersion, with the balance varying from bulge-dominated systems
(dispersion-supported) to disk-dominated systems (rotation-
supported). Their rotation curves, where measurable, are typically
rising in the inner regions and flattening at large radii, similar
to spirals, and they imply the presence of dark matter halos with
masses comparable to those of spiral galaxies of similar luminosity.
The Tully-Fisher offset — lower luminosity at a given rotation
speed — is consistent with the fading of the stellar population
after quenching, not with a different dark matter content.

The velocity dispersion profiles of S0s show a transition from
dispersion-dominated in the bulge to rotation-dominated in the
disk, with the transition radius correlating with the bulge-to-disk
ratio. Integral-field spectroscopy (ATLAS3D, CALIFA) has shown
that S0s occupy a distinct region of the lambda-R_e plane — the
plane of specific angular momentum versus ellipticity — between
fast-rotating ellipticals and spirals, consistent with their
intermediate nature. The angular momentum content of S0s is lower
than that of spirals of similar mass, suggesting that environmental
processes or mergers have removed angular momentum from the disk,
either by stripping the outer gas-rich regions or by tidal heating.

### S0s as a probe of galaxy quenching

S0 galaxies occupy a special position in the study of galaxy
evolution because they represent a snapshot of the quenching
process in action. Unlike ellipticals, which are the endpoint of
massive galaxy evolution, S0s preserve the disk structure of their
spiral progenitors while showing the cessation of star formation [OBSERVATIONALLY INFERRED].
They therefore provide a direct view of how galaxies transition
from the star-forming main sequence to the quiescent red sequence.

The quenching mechanisms that produce S0s — ram pressure stripping,
starvation, and harassment — are the same processes that operate on
galaxies in dense environments, and the efficiency and timescale of
quenching can be inferred from the properties of S0s: the gas
content, star formation history, and structural parameters of an
S0 record how long ago and how completely its star formation was
suppressed. By comparing S0s at different cluster-centric radii and
in clusters of different masses, astronomers can reconstruct the
timeline of environmental processing and test models of galaxy
quenching. The fact that S0s are most common in clusters but rare
in the field demonstrates that environment is the primary driver of
their formation, and their properties provide some of the most
direct evidence for the role of ram pressure stripping and
starvation in shaping the galaxy population.

### Future prospects

Future surveys will expand the census of S0s to higher redshifts,
where they are increasingly found in proto-clusters and groups,
providing a view of the quenching process at earlier epochs. Deep
imaging and spectroscopy with JWST and 30-meter-class telescopes
will resolve the stellar populations and dynamics of S0s in distant
clusters, testing whether the same formation channels operate at
high redshift. ALMA and ngVLA will trace the molecular gas that
survives in S0s and measure the star formation efficiencies of
residual disks. On the theory side, simulations that include
ram pressure stripping, starvation, and harassment with realistic
ICM and orbital dynamics will predict the full diversity of S0
properties and their role in the build-up of the red sequence.

### Summary

Lenticular galaxies are the transition class of the Hubble sequence,
occupying the space between ellipticals and spirals. They are
primarily found in dense environments and are thought to be stripped
or quenched spiral galaxies whose disks have been transformed by
cluster processes. Their structural properties — bulges on the
Fundamental Plane, disks offset from the Tully-Fisher relation,
and old, metal-rich stellar populations — record the signature of
their formation and evolution. As laboratories for studying galaxy
quenching and environmental processing, S0s provide essential
insights into how galaxies are transformed in dense environments
and how the star-forming population gives way to the quiescent
red sequence.

Their heterogeneity — from gas-free, quiescent systems to those
retaining molecular gas and weak star formation — reflects the range
of stripping histories and orbital configurations that produce them,
and their abundance in clusters makes them a key tracer of
environmental galaxy evolution across cosmic time.
They are a reminder that galaxy morphology is not fixed but evolves continuously under the influence of environment, gas flows, and feedback [OBSERVATIONALLY INFERRED].
## 22. Bibliography

**Reviews:**
- Kormendy & Kennicutt (2004), ARA&A 42, 603.
- Boselli & Gavazzi (2006), PASP 118, 517 — environmental
  effects in clusters.
- Cappellari (2016), ARA&A 54, 597.
- van den Bergh (2009), *Galaxy Morphology and Classification*.

**Original papers:**
- Hubble (1926), ApJ 64, 321.
- Gunn & Gott (1972), ApJ 176, 1 — ram pressure.
- Dressler (1980), ApJ 236, 351 — morphology–density.
- Moore et al. (1996), Nature 379, 613 — harassment.
- McCarthy et al. (2008), MNRAS 383, 593 — starvation.
- Haynes & Giovanelli (1984), AJ 89, 758 — HI deficiency.
- Chung et al. (2007), ApJ 659, L115; (2009), AJ 138, 1741 —
  Virgo/Coma HI tails.
- Emsellem et al. (2011), MNRAS 414, 888 — ATLAS3D.
- Roediger & Brüggen (2006), MNRAS 369, 567 — stripping
  simulations.
- van den Bosch et al. (2008), MNRAS 387, 79 — quenching models.

**Catalogues:** SDSS DR17, ATLAS3D, ALFALFA, VLA imaging of
Virgo/Coma, xCOLD GASS.

## 23. Glossary

- **HI deficiency:** shortfall of neutral hydrogen relative to
  isolated galaxies of the same type.
- **Intracluster medium (ICM):** hot, X-ray-emitting gas filling
  clusters.
- **Lenticular (S0):** disk galaxy without spiral structure,
  intermediate between spiral and elliptical.
- **Morphology–density relation:** correlation between galaxy
  type and local density.
- **Ram pressure:** ρv² pressure from motion through a medium.
- **Starvation:** cessation of gas accretion leading to gradual
  quenching.
- **Harassment:** cumulative tidal damage from repeated
  encounters.

## 24. Equation and Symbol Index

- P_ram = ρ_ICM v²: ram pressure.
- DEF_HI = log M_HI,exp − log M_HI,obs: HI deficiency.
- τ_SF ≈ M_gas/SFR: gas consumption timescale.
- Bulge+disk fit: I(R) = Sérsic bulge + exponential disk.
- Symbols: ρ_ICM (ICM density), v (galaxy velocity), Σ_* and
  Σ_gas (surface densities), M_gas (gas mass), SFR (star
  formation rate), σ_cl (cluster velocity dispersion), R_cl
  (cluster radius).

## 25. Suggested Further Study

- Kormendy & Kennicutt (2004) for S0 formation.
- Boselli & Gavazzi (2006) for environmental processes.
- Chung et al. (2009) for HI tails in Coma.
- Emsellem et al. (2011) for S0 kinematics.
- Roediger & Brüggen (2006) for stripping simulations.
- Dressler (1980) for the morphology–density relation.


## Extended Application — Lenticular Galaxies as Transition Objects

Lenticular galaxies (S0) occupy the morphological space
between spirals and ellipticals: they have disks like
spirals but lack spiral arms and contain little cold gas.
They are often found in clusters and groups, suggesting
environmental transformation.

**The formation mechanisms** are debated: (1) ram-pressure
stripping removes gas from spirals in clusters, quenching
star formation and leaving a lenticular; (2) galaxy
harassment (high-speed encounters) heats the disk and
destroys spiral structure; (3) strangulation (removal of the
gas reservoir) slowly quenches star formation; (4) major
mergers can produce lenticulars from spirals.

**The properties of lenticulars** are intermediate: they
have disks (like spirals) but old stellar populations
(like ellipticals). Their star formation rates are low
but not zero, and they retain some gas in their centers.

**The morphology–density relation** shows that lenticulars
are preferentially found in dense environments, supporting
the environmental transformation scenario. They thus serve
as evidence for the role of environment in galaxy evolution.

Lenticular galaxies thus represent a transitional stage in
galaxy evolution, formed by the transformation of spirals
through environmental processes.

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

These transitional objects thus provide crucial evidence for
the role of environment in galaxy evolution.

Their study thus illuminates the transformation of galaxies
through environmental processes.
