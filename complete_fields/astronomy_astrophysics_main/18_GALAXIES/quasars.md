---
domain_id: AA-18-309
title: Quasars
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: galaxies-specialist
keywords: [quasars, QSOs, supermassive black holes, high-redshift, luminosity function, accretion, Eddington, reionization, JWST, 3C 273]
evidence_labels: [MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/18_GALAXIES/quasars.md
document_type: document
last_reviewed: 2026-11-24
---

# Quasars

**Abstract.** Quasars (quasi-stellar objects, QSOs) are the most
luminous class of active galactic nuclei, powered by accretion
onto supermassive black holes of ~10⁸–10¹⁰ M_sun. They outshine
their host galaxies by orders of magnitude and are observed from
the local universe to z > 7. Quasars are crucial probes of
black hole growth, galaxy evolution, and the epoch of
reionization. This treatise covers quasar physics, the
luminosity function, high-redshift quasars, black hole mass
estimation, and their role in cosmic history.

**Keywords:** quasars, QSOs, supermassive black holes, high-
redshift, luminosity function, accretion, Eddington limit,
reionization, JWST, 3C 273, quasar hosts.

---

## 1. Definition and Scope

Quasars are AGN with bolometric luminosities L_bol ≳ 10⁴⁵–10⁴⁶
erg s⁻¹ (absolute magnitudes M_B ≲ −23 to −26), typically
powered by SMBHs of ~10⁸–10¹⁰ M_sun accreting at significant
fractions of the Eddington limit. They appear star-like in
optical images because their nuclei outshine the host galaxy by
factors of 10–1000.

Quasars include:

- **Optically selected QSOs:** found by blue color and emission
  lines (e.g., SDSS quasars).
- **Radio-loud quasars:** with relativistic jets; include flat-
  spectrum radio quasars (FSRQs) and steep-spectrum radio
  quasars.
- **Broad absorption line (BAL) quasars:** showing blueshifted
  absorption troughs from outflowing gas.
- **High-redshift quasars:** z > 6, probing early black hole
  growth and reionization.

## 2. Historical Origins

- **1960:** Thomas Matthews and Allan Sandage identified 3C 48
  as a star-like radio source; its optical spectrum was
  initially mysterious.
- **1963:** Maarten Schmidt identified 3C 273's emission lines
  as redshifted hydrogen Balmer lines at z = 0.158, proving it
  was enormously luminous and distant — the first quasar.
- **1960s:** many quasars discovered; the term "quasi-stellar
  radio source" evolved to "quasi-stellar object" (QSO).
- **1970s–80s:** host galaxies of nearby quasars resolved by
  HST; accretion disk models developed.
- **1990s–present:** SDSS discovered ~500,000 quasars; high-
  redshift quasars found at z > 6; JWST is finding z > 7.

## 3. Development of Scientific Understanding

- **Accretion era:** Shakura–Sunyaev disks and AGN unified
  models applied to quasars.
- **Host galaxy era:** HST resolved quasar hosts; found them to
  be massive ellipticals or interacting systems.
- **High-z era:** quasars at z > 6–7 constrain early SMBH
  formation; their abundance implies massive seeds or rapid
  growth.
- **Feedback era:** quasar outflows and jets are major drivers
  of galaxy quenching and ICM heating.
- **Reionization era:** quasars contribute to (but probably do
  not dominate) cosmic reionization; their abundance constrains
  early black hole growth.

## 4. Fundamental Physical Principles

### 4.1 Accretion and the Eddington limit

Quasars are powered by accretion onto SMBHs. The Eddington
luminosity is

  L_Edd = 1.26×10³⁸ (M_BH/M_sun) erg s⁻¹.

For M_BH = 10⁹ M_sun, L_Edd ≈ 1.26×10⁴⁷ erg s⁻¹. Quasars
typically radiate at 0.01–1 L_Edd. OBSERVATIONALLY ESTABLISHED.

### 4.2 Thin disk emission

For a geometrically thin, optically thick disk, the effective
temperature at radius R is

  T(R) ≈ [3 G M_BH Ṁ / (8π σ R³)]^{1/4}.

For a 10⁹ M_sun black hole accreting at 0.1 L_Edd, the disk
peaks in the EUV/soft X-ray. The "big blue bump" in quasar SEDs
is attributed to the disk. THEORETICALLY DERIVED; MULTI-
OBSERVATION SUPPORTED.

### 4.3 Black hole mass estimation

Methods include:

- **Reverberation mapping** (Type 1): M_BH = f R_BLR ΔV²/G.
- **Single-epoch virial estimates** using continuum luminosity
  and line width with calibrated relations.
- **M–σ relation** for host spheroids.
- **Dynamical measurements** for nearby AGN (stellar/gas
  kinematics).

For high-z quasars, single-epoch estimates dominate and carry
~0.3–0.5 dex uncertainty. OBSERVATIONALLY ESTABLISHED
methodology; mass values OBSERVATIONALLY INFERRED.

### 4.4 Quasar luminosity function

The comoving number density of quasars as a function of
luminosity and redshift is described by a luminosity function
Φ(L,z). It peaks at z ~ 2–3 for luminous quasars — the "quasar
era" — declining toward both low and high z. This evolution
traces the growth of SMBHs and is linked to galaxy evolution.
OBSERVATIONALLY INFERRED.

## 5. Mathematical Foundations

### 5.1 Eddington accretion rate

For radiative efficiency η ~ 0.1:

  Ṁ_Edd = L_Edd/(η c²) ≈ 22 (M_BH/10⁹ M_sun) M_sun yr⁻¹.

To grow a 10⁹ M_sun black hole from a 10³ M_sun seed in
<1 Gyr requires sustained near-Eddington accretion
(t_Edd = ησ_T c/(4πGm_p) ≈ 4.5×10⁷ η⁻¹ yr ≈ 4.5×10⁸ yr for
η=0.1). THEORETICALLY DERIVED.

### 5.2 Growth time

The e-folding time for black hole mass growth at Eddington rate
is

  t_Edd = σ_T c/(4π G m_p) × (η/(1−η)) ≈ 4.5×10⁷ yr × (η/0.1)⁻¹

For η = 0.1, t_Edd ≈ 4.5×10⁸ yr — so ~10 e-folds (~4.5 Gyr)
are needed to grow from 10³ to 10⁹ M_sun. This is a challenge
for the earliest quasars at z > 7. THEORETICALLY DERIVED.

### 5.3 Worked example: 3C 273

3C 273 at z = 0.158 has M_B ≈ −27. For H0 = 70 km/s/Mpc,
luminosity distance ~750 Mpc, giving L_Bol ≈ 10⁴⁶ erg s⁻¹.
If radiating at ~0.1–0.5 L_Edd, M_BH ≈ 10⁹–10¹⁰ M_sun.
Observed estimates ~5–10×10⁸ M_sun. Consistent.

### 5.4 Quasar number counts

The cumulative surface density of quasars brighter than
apparent magnitude m follows power-law counts N(>m) ∝ 10^{αm}
with α ~ 0.8–1.0 for bright quasars. SDSS has catalogued
~500,000 quasars. OBSERVATIONALLY INFERRED.

## 6. Physical Mechanisms

### 6.1 Radiatively efficient accretion

Most quasars accrete via thin disks at significant fractions
of Eddington, producing the big blue bump and high ionizing
luminosity. THEORETICALLY DERIVED + OBSERVED.

### 6.2 Relativistic jets

~10% of quasars are radio-loud, launching jets that can extend
Mpc scales. FSRQs are beamed quasars; their jets produce
superluminal motion and gamma-ray emission. DIRECTLY OBSERVED.

### 6.3 Outflows and feedback

Quasar-driven outflows (winds at ~0.01–0.1c, BAL troughs,
molecular outflows) deposit energy and momentum into the host
galaxy and IGM, quenching star formation. X-ray cavities and
radio jets heat the ICM. MULTI-OBSERVATION SUPPORTED.

### 6.4 Black hole growth and co-evolution

Quasars are the most luminous phase of SMBH growth. The
M–σ relation implies the black hole and spheroid co-evolve;
quasar feedback may establish this relation. STRONGLY SUPPORTED
INCOMPLETE.

## 7. Classification Systems

- **By luminosity:** QSOs vs. Seyferts (boundary ~M_B = −23).
- **By radio:** radio-loud vs. radio-quiet.
- **By spectrum:** Type 1 (broad lines) vs. Type 2 (narrow
  lines, rare for luminous quasars); BAL quasars; red quasars.
- **By redshift:** low-z (z < 1), intermediate (1 < z < 3),
  high-z (z > 3), and the earliest (z > 6).
- **By selection:** optically selected (SDSS), X-ray selected
  (Chandra, XMM), radio selected (FIRST, VLASS), IR selected
  (WISE).

## 8. Observational Evidence

### 8.1 Optical spectroscopy

Emission lines (Lyα, C IV, Mg II, Hβ) give redshifts and black
hole masses; BAL troughs reveal outflows. DIRECTLY OBSERVED.

### 8.2 Host galaxies

HST and adaptive optics resolve quasar hosts at low z; they are
massive ellipticals or mergers. At high z, hosts are faint and
only recently detected by JWST. DIRECTLY OBSERVED.

### 8.3 Multi-wavelength SEDs

Radio to gamma-ray emission traces jets, disk, torus, and
corona. DIRECTLY OBSERVED.

### 8.4 Clustering

Quasars cluster like massive galaxies, tracing large-scale
structure. DIRECTLY OBSERVED.

### 8.5 High-redshift discoveries

SDSS, Pan-STARRS, DES, and JWST have found quasars at z > 7,
with black hole masses ~10⁸–10⁹ M_sun only ~500–700 Myr after
the Big Bang. PRELIMINARY (small samples, selection effects) [PRELIMINARY].

## 9. Instrumentation and Measurement

- Optical: SDSS, DES, Pan-STARRS, LSST, VLT, Keck, HST, JWST.
- X-ray: Chandra, XMM-Newton, NuSTAR, eROSITA.
- Radio: VLA, VLBI, LOFAR, SKA (future).
- IR: Spitzer, Herschel, WISE, JWST.
- Gamma-ray: Fermi-LAT.
- Time-domain: ZTF, LSST for variability.

## 10. Theoretical Models

- **Accretion disk models:** Shakura–Sunyaev, slim disks for
  super-Eddington.
- **SMBH seed models:** Population III remnants, direct
  collapse, runaway mergers.
- **Co-evolution models:** AGN feedback regulating galaxy
  growth; IllustrisTNG, EAGLE, Horizon-AGN.
- **Reionization models:** quasar contribution to IGM
  ionization.

## 11. Important Discoveries

1. **3C 273 redshift** (Schmidt 1963). DIRECTLY OBSERVED.
2. **Quasar luminosity function** (1960s–present). OBSER-
   VATIONALLY INFERRED.
3. **Host galaxies of quasars** (HST, 1990s). DIRECTLY
   OBSERVED.
4. **High-redshift quasars at z > 6** (SDSS, 2000s). DIRECTLY
   OBSERVED.
5. **JWST quasars at z > 7** (2022–present). PRELIMINARY.
6. **Quasar outflows and feedback** (2000s–present). MULTI-
   OBSERVATION SUPPORTED.
7. **Super-Eddington accretion** evidence in some quasars.
   CONTESTED.

## 12. Major Scientific Contributors

- Maarten Schmidt — first quasar redshift.
- Thomas Matthews, Allan Sandage — 3C 48.
- Geoffrey Burbidge, Fred Hoyle — early quasar theory.
- Roger Blandford — accretion and jet theory.
  Donnald Lynden-Bell — accretion disk physics.
- Paul Hewett, Michael Strauss — quasar surveys.
- Xiaohui Fan, Michael Strauss — high-z quasars.
- Bram Venemans, Fabian Walter — ALMA high-z quasars.
  Marta Volonteri — SMBH formation theory.
- Robert Becker, George Becker — reionization.

## 13. Important Objects and Systems

- **3C 273:** first identified quasar; z = 0.158; archetype.
- **3C 48:** second quasar discovered; z = 0.367.
- **TON 618:** one of the most luminous/massive quasars known;
  M_BH ~ 6.6×10¹⁰ M_sun.
- **SDSS J0100+2802:** z = 6.3 quasar with M_BH ~ 1.2×10¹⁰
  M_sun.
- **ULAS J1342+0928:** z = 7.54 quasar; one of the most distant.
- **J0313−1806:** z = 7.64 quasar; currently the most distant
  known (as of ~2021; JWST may have found farther).
- **PDS 456:** nearby quasar with powerful outflows.
- **Mrk 231:** nearest quasar (z = 0.04); ULIRG + quasar.
- **APM 08279+5255:** lensed quasar with extreme luminosity.

## 14. Representative Case Studies

### 14.1 3C 273

The first quasar identified by Schmidt (1963). At z = 0.158 it
is relatively nearby and has been studied across all wavelengths.
Its optical variability, radio jet with superluminal motion,
and well-characterized SED make it the prototype quasar.

### 14.2 ULAS J1342+0928

At z = 7.54 (observed ~700 Myr after the Big Bang), it hosts a
black hole of ~8×10⁸ M_sun. Its existence implies either very
massive seeds or sustained super-Eddington accretion — a major
challenge to black hole formation models.

### 14.3 PDS 456

A nearby (z = 0.18) quasar with one of the most powerful
observed outflows, reaching ~0.3c and carrying significant
kinetic luminosity. It is a prototype for quasar feedback and
has been studied in X-rays, UV, and mm.

## 15. Current Research

- **Early black hole formation:** how did ~10⁹ M_sun black
  holes exist at z > 7? Seeds, accretion rates, or both?
  CONTESTED.
- **JWST discoveries:** quasars at z > 7 with surprisingly
  massive black holes; small samples. PRELIMINARY.
- **Quasar hosts at high z:** JWST is beginning to resolve host
  galaxies; are they compact, merging, or extended?
- **Outflows and feedback:** quantifying the impact of quasar
  winds on star formation and the IGM.
- **Reionization:** the contribution of quasars vs. galaxies
  to cosmic reionization.
- **BAL quasar demographics:** how common are outflows, and
  what triggers them?

## 16. Competing Theories

- **SMBH seed models:** Population III remnants (~10² M_sun)
  vs. direct collapse (~10⁴–10⁶ M_sun) vs. runaway stellar
  mergers. CONTESTED.
- **Super-Eddington vs. sustained Eddington accretion** for
  early growth.
- **Quasar vs. galaxy dominance of reionization.**
- **Radio-loud fraction evolution:** does it change with z?

## 17. Uncertainties and Limitations

- Black hole masses at high z rely on single-epoch virial
  estimates with ~0.3–0.5 dex systematic uncertainty.
- Quasar selection is biased toward the most luminous and
  unobscured objects.
- Host galaxy properties are hard to measure at high z due to
  contrast with the bright nucleus.
- Bolometric corrections and Eddington ratios are uncertain.
- The contribution of obscured quasars is poorly constrained.

## 18. Unsolved Problems

- How did the first SMBHs form and grow so quickly?
- What is the exact contribution of quasars to reionization?
- How do quasar outflows couple to the ISM and IGM?
- Do quasar hosts at high z differ from those at low z?
- What triggers radio-loud vs. radio-quiet quasars?
- How does the M–σ relation evolve with redshift?

## 19. Interdisciplinary Relationships

- **Active Galactic Nuclei** (307): quasars are the luminous
  AGN class.
- **Blazars and radio galaxies** (310, 311): jet subclasses.
- **Galaxy evolution** (316): quasar feedback and co-evolution.
- **Cosmology** (20_COSMOLOGY): quasar luminosity function,
  reionization, large-scale structure.
- **Supermassive black holes** (15_COMPACT_OBJECTS): the
  central engines.
- **Star formation** (17_STAR_FORMATION): quasar feedback
  suppresses star formation.
- **Relativistic astrophysics** (21_RELATIVISTIC_ASTROPHYSICS):
  GR, jets, accretion.

## 20. Future Research Directions

- JWST spectroscopy of z > 7 quasars for black hole masses,
  metallicities, and host properties.
- LSST and Roman Space Telescope surveys for high-z quasars.
- Athena X-ray observatory for obscured quasars and outflows.
- SKA radio surveys for high-z radio-loud quasars.
- Gravitational wave constraints on SMBH merger rates.
- Deep imaging of quasar hosts with JWST and ELTs.

## 21. Comprehensive Synthesis

Quasars are the most luminous objects in the universe, powered
by accretion onto supermassive black holes. They are the most
energetic phase of black hole growth and play a crucial role in
galaxy evolution through feedback. Quasars trace the growth of
SMBHs from the local universe to z > 7, providing unique
constraints on early black hole formation, accretion physics,
and the epoch of reionization. Their luminosity function peaks
at z ~ 2–3, the "quasar era," coinciding with peak cosmic star
formation. High-redshift quasars with billion-solar-mass black
holes only hundreds of Myr after the Big Bang challenge our
understanding of black hole seeding and growth. Quasars remain
one of the most important tools for studying extreme physics,
galaxy evolution, and the early universe.

## Extended Analysis: Demographics and Population Statistics

### Quasar luminosity function evolution

The quasar luminosity function (QLF) describes the comoving number
density of quasars per unit luminosity interval and per unit comoving
volume, and it is one of the best-measured functions in extragalactic
astronomy. Optical surveys such as the Sloan Digital Sky Survey (SDSS),
2dF, and 6dF established that the QLF is well described by a double
power law: flat or slowly rising at low luminosities and steeply
falling at high luminosities, with a characteristic break luminosity
L* that evolves strongly with redshift. At z ≈ 2, L* corresponds to
bolometric luminosities near 10^46 erg s^-1, and the space density of
quasars brighter than that break peaks around z ≈ 2-3 — the so-called
"quasar epoch" — before declining by more than an order of magnitude
by z = 0 and again declining steeply toward z > 6. This evolution is
direct evidence that black hole accretion was most vigorous when the
universe was roughly 2-4 billion years old, and it provides a key
empirical constraint on models of black hole growth and galaxy
formation. The faint-end slope of the QLF is shallower than the
bright-end slope, implying that the total accretion density is
contributed substantially by moderate-luminosity quasars rather than
the rare, extremely luminous ones.

A crucial subtlety is that the optical QLF measures only the unobscured
population. Hard X-ray surveys (Swift/BAT, NuSTAR, Chandra deep
fields), mid-infrared surveys with WISE, and radio surveys each recover
different subsets of the quasar population, and the true bolometric
luminosity function is substantially higher than the optical one at
high luminosities and high redshifts because of dust obscuration [OBSERVATIONALLY INFERRED].
Radiative transfer models of the dusty torus suggest that a large
fraction — plausibly the majority at z > 1 — of accreting supermassive
black holes are hidden from optical selection, and only multi-wavelength
surveys can assemble a complete census.

### Black hole mass demographics and the M-sigma relation

Virial black hole mass estimates from broad emission lines
(H-beta, Mg II, C IV) applied to tens of thousands of SDSS quasars
show that quasar host black holes span roughly 10^6 to 10^10 solar
masses, with the distribution peaking near a few times 10^8 solar
masses at z ≈ 2. The masses of the most luminous quasars approach and
occasionally appear to exceed the Eddington-limited mass for their
luminosity, implying either super-Eddington accretion episodes or that
virial mass estimates are systematically biased high at high luminosity
— a known systematic because the C IV line is affected by outflows and
non-virial gas. Reverberation mapping campaigns have calibrated the
radius-luminosity relation for H-beta with a scatter of roughly 0.2-0.3
dex, and modern single-epoch virial estimates inherit additional
scatter from the unknown geometry factor f.

Comparing quasar black hole masses to their host galaxy stellar masses
shows that quasars at z ≈ 2 already lie near the local M_BH-sigma
relation within the substantial scatter, suggesting that black holes
and galaxies co-evolved early. However, samples are biased toward the
most luminous, most massive systems, and deeper JWST and ALMA
observations of fainter high-redshift quasars are beginning to probe
whether the relation holds or evolves at z > 4, where black holes
appear to be "overmassive" relative to their hosts — a result that
remains debated because host-galaxy mass measurements at those epochs
are extremely difficult.

### The radio-loud fraction and jet demographics

Only a minority of quasars — historically estimated at roughly 10-15
percent — are radio loud, meaning their radio luminosity exceeds the
roughly L_1.4 GHz ~ 10^25 W Hz^-1 sr^-1 boundary that separates
radio-loud from radio-quiet AGN. Radio surveys (FIRST, NVSS, LoTSS,
VLASS) show that the radio-loud fraction depends on optical luminosity,
black hole mass, and possibly Eddington ratio: more massive black holes
and lower-Eddington-ratio systems are more likely to launch powerful
jets. This is consistent with theoretical models in which jets are
powered by the spin of the black hole and/or the magnetic flux
accumulated on the horizon, both of which favor massive, slowly
accreting systems over small, rapidly accreting ones.

Radio-loud quasars themselves split into flat-spectrum, core-dominated
sources (the beamed population overlapping with blazars) and steep-
spectrum, lobe-dominated sources (the unbeamed parent population).
Deep radio surveys are revealing that even "radio-quiet" quasars often
host faint, compact radio cores and star-formation-related radio
emission, blurring the traditional dichotomy. At high redshift, the
radio-loud fraction appears to rise, possibly reflecting stronger
magnetic fields or different accretion modes in the early universe,
although selection effects and small-number statistics make this
result tentative.

### High-redshift quasars and early black hole seeds

The discovery of quasars at z > 6 by wide-field optical/NIR surveys
(SDSS, Pan-STARRS, DES, UKIDSS, and later DESI and Euclid) has
transformed the field. Objects such as J0313-1806 at z = 7.64,
ULAS J1342+0928 at z = 7.54, and a growing population at z > 6.5
demonstrate that billion-solar-mass black holes existed when the
universe was less than a billion years old. JWST spectroscopy has
since pushed the frontier to z ~ 10-13 candidates, though several of
the earliest claims have been revised downward as better data became
available; the current consensus places the most secure quasars around
z ~ 7-8 with black hole masses of a few times 10^8 solar masses [MULTI-OBSERVATION SUPPORTED].

The existence of these objects poses the "seed problem": growing a
10^9 solar-mass black hole in under a billion years requires either
very massive initial seeds (10^4-10^5 solar masses, perhaps from
supermassive Population III stars or direct-collapse black holes in
atomic-cooling halos) or sustained near-Eddington accretion onto
stellar-mass seeds with radiative efficiency low enough to permit
rapid growth. JWST observations of little red dots and broad-line
AGN candidates at z > 7 suggest that black hole growth was widespread
and perhaps dominated the earliest luminous galaxy population, though
the interpretation of these faint sources remains contested.

### Quasar clustering and environment

Quasars are biased tracers of the underlying dark matter distribution [THEORETICALLY DERIVED].
Their two-point correlation function shows that quasars at z ~ 2-3
inhabit dark matter halos of roughly 10^12-10^13 solar masses —
comparable to group-scale environments — and that the clustering
strength declines toward lower redshift as quasars become rarer and
more isolated. Cross-correlation with galaxy surveys shows that quasar
hosts are typically massive, evolved galaxies with stellar masses
near or above 10^11 solar masses at z < 2, consistent with the idea
that luminous quasar activity requires substantial pre-existing
stellar mass. At high redshift, quasar environments appear overdense,
consistent with them marking the progenitors of present-day clusters
and superclusters.

The duty cycle — the fraction of time a typical massive black hole
spends in a luminous quasar phase — is constrained by comparing the
space density of quasars to the space density of their host galaxies
and to the integrated accretion history required to build the local
black hole mass function. Estimates converge on duty cycles of order
a few percent, implying that a given black hole is observable as a
luminous quasar for only tens of millions of years at a time, with
the total accretion spread over many episodes across cosmic history.

### Selection effects and future surveys

Every quasar census is shaped by selection: flux limits, color
selection (which can miss reddened or unusual objects), spectroscopic
incompleteness, and the finite areal coverage of surveys. Modern
analysis increasingly uses forward modeling — injecting simulated
quasars into imaging data and measuring recovery fractions — to
correct luminosity functions and demographics for these effects.
The Vera C. Rubin Observatory's Legacy Survey of Space and Time
(LSST) and Euclid's wide survey are expected to discover millions of
new quasars out to z ~ 7, while the Nancy Grace Roman Space Telescope
will probe the faint quasar population that dominates the accretion
budget. ALMA and JWST will measure obscured quasar populations and
host-galaxy properties at epochs inaccessible to optical surveys [DIRECTLY OBSERVED].
These datasets will test whether the double power-law QLF persists to
z > 7, whether the obscured fraction evolves, and whether the earliest
quasars require exotic black hole seed channels.

### Quasar spectral energy distributions and accretion states

The spectral energy distribution (SED) of a quasar spans more than
ten decades in frequency, from radio to gamma rays, and its shape
encodes the physics of each emitting component. In the radio band,
a minority of quasars show strong synchrotron emission from jets;
the radio-quiet majority often show faint, compact cores and
star-formation-related emission at sub-mJy levels. In the infrared,
the hot dust of the obscuring torus reprocesses roughly a third of
the accretion luminosity into thermal emission peaking near 10-20
microns, providing an orientation-independent proxy for bolometric
luminosity used in WISE-based quasar selection. In the optical/UV,
the big blue bump is thermal emission from the accretion disk,
peaking in the extreme ultraviolet for typical black hole masses and
accretion rates, and modified by the Lyman-alpha forest at high
redshift and by intrinsic dust extinction within the host galaxy.
In X-rays, a power-law component with photon index ~1.8-2 arises
from Comptonization of disk photons in a hot corona, with a high-
energy cutoff near 100-300 keV that varies with Eddington ratio;
reflection features from the disk and torus, including the Fe K-alpha
line at 6.4 keV, diagnose the geometry and ionization state of the
inner accretion flow. In gamma rays, the subset of quasars with
jets aligned toward us — the blazar population — dominate the
extragalactic gamma-ray sky.

The relative strengths of these components correlate with physical
parameters. The X-ray-to-optical flux ratio (alpha_ox) steepens with
increasing UV luminosity and Eddington ratio, reflecting changes in
the corona-to-disk energy partition. The infrared-to-bolometric
ratio traces the covering factor of the torus, which appears to
decrease with luminosity — the so-called receding-torus or
dust-sublimation scenario — though the evidence is mixed. The
radio-loudness parameter R = f_5GHz/f_opt spans several orders of
magnitude across the population and may reflect black hole spin,
magnetic flux, or environment rather than a single physical switch [OBSERVATIONALLY INFERRED].
Understanding these correlations is essential for converting observed
fluxes into bolometric luminosities and accretion rates, which are
the inputs to models of cosmic black hole growth.

### Obscured accretion and the cosmic X-ray background

A major result of extragalactic X-ray astronomy is that the cosmic
X-ray background (CXB) — the integrated emission of all accreting
black holes — is dominated by obscured AGN, many of which are
Compton-thick with absorbing columns exceeding 10^24 cm^-2. Chandra
and XMM-Newton deep surveys resolved most of the CXB into discrete
sources and showed that the surface density of AGN peaks at z ~ 1-2
and that obscured sources outnumber unobscured ones by roughly two
to one at moderate luminosities. NuSTAR extended this census to
harder X-rays, confirming that a substantial population of heavily
obscured, high-luminosity quasars exists at z ~ 1-3 that was missed
by softer X-ray and optical surveys.

The synthesis of the CXB spectrum requires that the total accreted
mass density in black holes be dominated by radiatively efficient
accretion with a mean radiative efficiency of order 0.1, consistent
with accretion onto Schwarzschild or moderately spinning black holes
through thin disks. Integrating the bolometric luminosity function of
all AGN over cosmic time yields a total black hole mass density that
matches — within uncertainties of order 50 percent — the local black
hole mass density inferred from galaxy velocity dispersions. This
remarkable agreement is one of the strongest arguments that luminous
AGN phases, though brief, account for most of the mass growth of
supermassive black holes, with radiatively inefficient accretion
(ADAF-like flows) contributing a minority of the mass but possibly a
majority of the energy in low-luminosity systems.
## 22. Bibliography

**Reviews:**
- Netzer (2015), ARA&A 53, 365 — AGN review.
- Kormendy & Ho (2013), ARA&A 51, 511 — co-evolution.
- Shen (2013), in *The Physics of Feinschmecker...* — quasar
  review.
- Volonteri (2010), A&ARv 18, 279 — SMBH formation.
- Fan et al. (2023), ARA&A — high-z quasars review.

**Original papers:**
- Schmidt (1963), Nature 197, 1040 — 3C 273.
- Matthews & Sandage (1963), ApJ 138, 30 — 3C 48.
- Lynden-Bell (1969), Nature 223, 690 — accretion disk.
- Shakura & Sunyaev (1973), A&A 24, 337.
- Ferrarese & Merritt (2000), ApJ 539, L9 — M–σ.
- Fan et al. (2006), AJ 132, 117 — high-z quasars.
- Mortlock et al. (2011), Nature 474, 616 — ULAS J1342.
- Wang et al. (2021), ApJ 907, L1 — J0313−1806.
- Yang et al. (2021), ApJ 923, 262 — PDS 456 outflow.

**Catalogues:** SDSS DR17 quasar catalog, 2MASS, FIRST, VLASS,
WISE, Fermi-LAT.

## 23. Glossary

- **QSO:** quasi-stellar object; synonymous with quasar.
- **Broad absorption line (BAL) quasar:** shows blueshifted
  absorption troughs.
- **Eddington luminosity:** maximum radiative luminosity.
- **Reverberation mapping:** technique for BLR size and black
  hole mass.
- **Single-epoch virial mass:** black hole mass estimate from
  continuum luminosity and line width.
- **Quasar luminosity function:** comoving number density vs.
  luminosity and redshift.
- **Radio-loud quasar:** quasar with relativistic jets.
- **Super-Eddington accretion:** accretion above Eddington rate.

## 24. Equation and Symbol Index

- L_Edd = 1.26×10³⁸ (M_BH/M_sun) erg s⁻¹.
- Ṁ_Edd = L_Edd/(ηc²).
- t_Edd = σ_T c/(4πGm_p) × η/(1−η) ≈ 4.5×10⁷ η⁻¹ yr.
- T(R) = [3GM_BHṀ/(8πσR³)]^{1/4}.
- M_BH = f R_BLR ΔV²/G.
- Symbols: M_BH (black hole mass), L_Edd (Eddington luminosity),
  Ṁ (accretion rate), η (efficiency), τ (time delay), ΔV
  (line width), z (redshift), Φ (luminosity function).

## 25. Suggested Further Study

- Netzer (2015) for AGN physics.
- Kormendy & Ho (2013) for co-evolution.
- Fan et al. (2023) for high-z quasars.
- Volonteri (2010) for SMBH formation.
- SDSS quasar catalog papers for demographics.
- JWST high-z quasar papers.


## Extended Application — Quasars as Cosmic Beacons

Quasars are the most luminous objects in the universe,
powering active galactic nuclei with luminosities up to
10^13–10^14 L_sun. They are powered by accretion onto
supermassive black holes (10^6–10^10 M_sun) and serve as
beacons for studying the early universe.

**The quasar epoch** peaked at z ~ 2–3, when the universe
was ~2–3 Gyr old. The decline in quasar activity at lower
redshift reflects the exhaustion of gas supply and the
shutdown of accretion as black holes grew.

**Quasar spectra** show broad emission lines (from the BLR)
and narrow lines (from the NLR), with redshifts up to z ~ 7.
The Lyman-α forest — absorption lines from intervening
neutral hydrogen — traces the intergalactic medium and
provides constraints on reionization.

**Quasar clustering** reveals the large-scale structure of
the early universe and the bias of quasars as tracers of
dark matter halos. The clustering amplitude decreases with
redshift, reflecting the growth of structure.

**Quasar feedback** — the energy injected by accretion and
jets — may regulate star formation in the host galaxy,
providing a mechanism for quenching star formation in
massive galaxies.

Quasars thus serve as both laboratories for studying black
hole accretion and beacons for probing the early universe
and the growth of structure.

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
