---
domain_id: AA-18-319
title: Galaxy Luminosity Functions
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: galaxies-specialist
keywords: [luminosity function, Schechter function, galaxy counts, faint-end slope, stellar mass function, redshift evolution, faint-end, dwarf galaxies, luminosity density]
evidence_labels: [MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/18_GALAXIES/galaxy_luminosity_functions.md
document_type: document
last_reviewed: 2026-11-24
---

# Galaxy Luminosity Functions

**Abstract.** The galaxy luminosity function (LF) describes
the number density of galaxies as a function of luminosity.
It is a fundamental observable constraining galaxy formation
models, the faint-end slope testing feedback and reionization,
and the evolution with redshift tracing cosmic star formation.
This treatise covers the Schechter function, measurement
techniques, redshift evolution, the faint-end slope and its
implications, and connections to the stellar mass function.

**Keywords:** luminosity function, Schechter function, galaxy
counts, faint-end slope, stellar mass function, redshift
evolution, faint-end, dwarf galaxies, luminosity density.

---

## 1. Definition and Scope

The galaxy luminosity function φ(L) gives the comoving number
density of galaxies per unit luminosity interval:

  φ(L) dL = number density of galaxies with luminosity in [L,
  L+dL].

It is typically expressed as a function of absolute magnitude
M or luminosity L, and may be measured in different bands
(UV, optical, IR) and at different redshifts.

The luminosity function is a fundamental observable for:

- Testing galaxy formation models (abundance matching,
  semi-analytic models).
- Constraining the faint-end slope (dwarf galaxy abundance).
- Measuring the cosmic luminosity density and star formation
  history.
- Comparing different galaxy populations (by color, type,
  environment).

## 2. Historical Origins

- **1930s–50s:** early galaxy counts by Hubble and others.
- **1976:** Paul Schechter introduced the Schechter function
  — the standard parametric form for the LF.
- **1980s–90s:** large redshift surveys (CfA, 2dF) measured
  the LF to z ~ 0.3.
- **2000s:** SDSS measured the LF precisely to z ~ 0.3 and
  beyond with deeper surveys (DEEP2, VVDS, zCOSMOS).
- **2010s–present:** high-z LFs measured by HST, ALMA, and
  JWST; faint-end slope constrained by deep surveys and Local
  Group studies.

## 3. Development of Scientific Understanding

- **Schechter era:** the LF parameterized as a Schechter
  function with M*, α, φ*.
- **Faint-end era:** deep surveys and Local Group studies
  constrain α; feedback and reionization explain the slope.
- **Evolution era:** LF evolution with redshift traces star
  formation and assembly.
- **Stellar mass era:** stellar mass functions derived from
  LFs via M/L ratios.
- **Simulation era:** cosmological simulations predict LFs;
  comparisons test feedback prescriptions.

## 4. Fundamental Physical Principles

### 4.1 The Schechter function

The Schechter function is:

  φ(L) dL = φ* (L/L*)^α exp(−L/L*) d(L/L*)

or in magnitudes:

  φ(M) dM = 0.4 ln10 φ* 10^{0.4(M*−M)(α+1)}
  exp[−10^{0.4(M*−M)}] dM

where:

- φ* = normalization (number density at L*)
- L* (or M*) = characteristic luminosity (break)
- α = faint-end slope

For α ~ −1.3 to −1.5, the LF rises toward faint magnitudes.
OBSERVATIONALLY INFERRED; phenomenological model.

### 4.2 Faint-end slope and dwarf galaxies

The faint-end slope α determines the abundance of dwarf
galaxies. Steeper α (more negative) → more dwarfs. The
observed α ~ −1.3 to −1.5 for field galaxies; cluster
populations may differ. The faint-end slope is sensitive to
feedback, reionization, and the minimum halo mass for star
formation. OBSERVATIONALLY INFERRED.

### 4.3 Luminosity density

The luminosity density is the integral of L φ(L) over all L:

  ρ_L = ∫_0^∞ L φ(L) dL = φ* L* Γ(α+2)

where Γ is the gamma function. For α ~ −1.3, the integral
converges. This gives the cosmic luminosity density. OBSERVED.

### 4.4 Redshift evolution

The LF evolves with redshift: M* and φ* change, and the
faint-end slope may evolve. At high z, galaxies are more
luminous and star-forming; the LF reflects the cosmic star
formation history. OBSERVATIONALLY INFERRED.

## 5. Mathematical Foundations

### 5.1 Schechter function parameters

For the local universe (z ~ 0):

- M* ~ −20.5 to −21 (in B or r band)
- φ* ~ 0.01–0.02 h³ Mpc⁻³
- α ~ −1.2 to −1.5 (depends on band and selection)

These are empirical parameters varying by band, color, and
environment. OBSERVATIONALLY INFERRED.

### 5.2 Luminosity density

ρ_L = φ* L* Γ(α+2)

For typical values, ρ_L ~ 10⁸–10⁹ L_sun Mpc⁻³. OBSERVED.

### 5.3 Stellar mass function

The stellar mass function φ(M_*) is related to the LF via
M/L ratios. It follows a similar Schechter form with
M* ~ 10^10.5–11 M_sun and α ~ −1.2 to −1.4. OBSERVATIONALLY
INFERRED.

### 5.4 Worked example: faint-end slope

For α = −1.3, the number density of galaxies with M < −15
(dwarfs) relative to L* galaxies is:

  N(<−15)/N(>−20) ~ ∫_{-∞}^{-15} φ(M)dM / ∫_{-20}^{-∞} φ(M)dM

This is dominated by the faint end; steep α → many dwarfs.
DIMENSIONAL consistent. ✓

## 6. Physical Mechanisms

### 6.1 Hierarchical assembly

The LF reflects the halo mass function and star formation
efficiency as a function of halo mass. SIMULATED + OBSERVED.

### 6.2 Feedback

Stellar and AGN feedback suppress star formation in low-mass
halos, flattening the faint-end slope. Without feedback,
too many dwarfs would form. SIMULATED + OBSERVED.

### 6.3 Reionization

Reionization suppresses star formation in the smallest
halos, contributing to the faint-end slope. SIMULATED.

### 6.4 Mergers

Mergers build massive galaxies and reduce the number of
intermediate-mass galaxies, affecting the LF shape.
SIMULATED + OBSERVED.

### 6.5 Environment

The LF depends on environment: clusters have steeper faint-
end slopes (more dwarfs) and different M*. OBSERVED.

## 7. Classification Systems

- **By band:** UV, optical (B, V, r), IR, radio.
- **By color:** red sequence vs. blue cloud LFs.
- **By type:** early-type vs. late-type LFs.
- **By environment:** field vs. group vs. cluster.
- **By redshift:** evolution with z.
- **By stellar mass:** stellar mass functions.

## 8. Observational Evidence

### 8.1 Local universe LF

SDSS and 2dF measure the local LF precisely in multiple
bands. DIRECTLY OBSERVED.

### 8.2 High-z LFs

HST, ALMA, and JWST measure LFs at z > 1–10. PRELIMINARY.

### 8.3 Faint-end slope

Deep surveys and Local Group studies constrain α.
OBSERVATIONALLY INFERRED.

### 8.4 Stellar mass function

Derived from LFs via M/L; constrained by stellar population
models. OBSERVATIONALLY INFERRED.

### 8.5 Simulation predictions

IllustrisTNG, EAGLE, and semi-analytic models predict LFs;
comparisons test feedback. SIMULATED.

## 9. Instrumentation and Measurement

- Optical imaging: SDSS, HST, JWST, LSST, Roman.
- Spectroscopy: redshifts for LF measurements.
- IR: Spitzer, Herschel, WISE for stellar mass functions.
- Simulations: cosmological simulations.
- Local Group: resolved stellar populations.

## 10. Theoretical Models

- **Semi-analytic models:** predict LFs from halo mass
  function and SF prescriptions.
- **Hydrodynamic simulations:** IllustrisTNG, EAGLE, FIRE.
- **Abundance matching:** connects halo and galaxy mass
  functions.
- **Feedback models:** how feedback shapes the faint end.

## 11. Important Discoveries

1. **Schechter function** (1976). Phenomenological.
2. **Local LF measurements** (1980s–present). DIRECTLY
   OBSERVED.
3. **High-z LF evolution** (2000s–present). OBSERVATIONALLY
   INFERRED.
4. **Faint-end slope constraints** (2000s–present).
   OBSERVATIONALLY INFERRED.
5. **Stellar mass functions** (2000s–present). OBSERVATIONALLY
   INFERRED.
6. **JWST high-z LFs** (2022–present). PRELIMINARY.
7. **Simulation LF predictions** (2010s–present). SIMULATED.

## 12. Major Scientific Contributors

- Paul Schechter — Schechter function.
- Margaret Geller, John Huchra — CfA redshift survey.
- Shaun Cole, Carlos Frenk — 2dF LF.
- Michael Blanton, David Hogg — SDSS LF.
- Simon Driver, Luke Kelvin — GAMA LF.
  Marijn Franx, Pieter van Dokkum — high-z LFs.
- Rachel Somerville — semi-analytic predictions.
- Avishai Dekel — high-z galaxy evolution.
- James Dunlop, Ross McLure — high-z LFs.

## 13. Important Objects and Systems

- **Local LF:** SDSS, 2dF, GAMA measurements.
- **High-z LFs:** HST, ALMA, JWST surveys.
- **Faint-end slope:** Local Group dwarfs, deep surveys.
- **Stellar mass function:** SDSS, COSMOS.
- **Cluster LFs:** Coma, Virgo cluster populations.
- **Simulations:** IllustrisTNG, EAGLE predictions.

## 14. Representative Case Studies

### 14.1 The local luminosity function

SDSS measured the local LF in multiple bands. The Schechter
parameters are M* ~ −20.5, φ* ~ 0.014 h³ Mpc⁻³, α ~ −1.2 to
−1.3 in r band. The faint-end slope is constrained by deep
surveys and Local Group studies.

### 14.2 The faint-end slope and dwarfs

The faint-end slope α ~ −1.3 to −1.5 implies many dwarf
galaxies. However, the Local Group has fewer satellites than
naive predictions — the missing satellites problem. Feedback
and reionization suppress dwarf formation, reconciling
observations with CDM.

### 14.3 High-z luminosity functions

JWST is measuring LFs at z > 6–10. Early results suggest the
faint-end slope may be steep, with many faint galaxies
contributing to reionization. These are preliminary and
selection-biased.

### 14.4 Stellar mass functions

The stellar mass function is derived from LFs via M/L ratios.
It shows a similar Schechter form with M* ~ 10^10.5–11 M_sun
and α ~ −1.2 to −1.4. It constrains the buildup of stellar
mass and the role of feedback.

## 15. Current Research

- **Faint-end slope at high z:** JWST constraining α at
  z > 6. PRELIMINARY.
- **Missing satellites:** are LFs consistent with CDM +
  feedback? CONTESTED.
- **LF evolution:** how does the LF evolve with redshift?
  M*, φ*, and α change.
- **Stellar mass functions:** precise M/L and M* constraints.
- **Environment dependence:** how does the LF vary by
  environment?
- **Simulation LF predictions:** testing feedback
  prescriptions.
- **Dust and selection:** how do dust and selection affect
  LF measurements?

## 16. Competing Theories

- **Faint-end slope:** steep (α ~ −1.5+) vs. shallow
  (α ~ −1.1) depending on survey and environment. CONTESTED.
- **Missing satellites:** feedback/reionization vs. CDM
  alternatives. CONTESTED.
- **LF evolution:** whether M* or φ* evolves faster.
- **Stellar mass function:** IMF variations affect M/L and
  M*.

## 17. Uncertainties and Limitations

- LF measurements depend on completeness corrections.
- The faint-end slope is sensitive to surface brightness
  limits.
- M/L ratios have uncertainties (IMF, dust, age).
- High-z LFs are small and selection-biased.
- Environment classification affects LF measurements.
- Simulations have resolution limits for faint galaxies.

## 18. Unsolved Problems

- What is the true faint-end slope, especially at high z?
- How do feedback and reionization shape the faint end?
- Are there enough dwarfs to match CDM predictions?
- How does the LF evolve with redshift and environment?
- What is the connection between LF and stellar mass
  function?
- How do mergers affect the LF shape?

## 19. Interdisciplinary Relationships

- **Galaxy formation** (317): the LF constrains formation
  models.
- **Dwarf galaxies** (305): the faint end.
- **Cosmology** (20_COSMOLOGY): luminosity density, structure
  formation.
- **Star formation** (17_STAR_FORMATION): LF traces SF.
- **Dark matter halos** (320): abundance matching.
- **Galaxy evolution** (316): LF evolution.
- **Large-scale structure** (19_LARGE_SCALE_STRUCTURE):
  clustering of galaxies by luminosity.

## 20. Future Research Directions

- JWST for high-z LFs.
- LSST and Roman for wide-area LFs.
- ALMA for dusty galaxy LFs.
- Improved simulations for faint-end predictions.
- Local Group studies for the faintest dwarfs.
- Studies of LF by environment and type.
- Stellar mass functions with better M/L constraints.

## 21. Comprehensive Synthesis

The galaxy luminosity function describes the number density
of galaxies as a function of luminosity. The Schechter
function parameterizes it with a characteristic luminosity
M*, normalization φ*, and faint-end slope α. The LF is a
fundamental observable constraining galaxy formation models,
the faint-end slope testing feedback and reionization, and
the evolution with redshift tracing cosmic star formation.
The local LF is well measured by SDSS and 2dF; high-z LFs
are being measured by JWST and ALMA. The faint-end slope
α ~ −1.3 to −1.5 implies many dwarf galaxies, but the
missing satellites problem suggests feedback and
reionization suppress the smallest halos. The stellar mass
function, derived via M/L ratios, shows a similar Schechter
form. The LF is a cornerstone of extragalactic astronomy
and cosmology.

## 26. The Schechter Function in Depth: Form, Derivation, and Physical Meaning

### Mathematical form and parameters

The Schechter function,

φ(M) dM = 0.4 ln(10) φ* [10^{0.4(M*−M)}]^{α+1}
exp[−10^{0.4(M*−M)}] dM,

written in magnitudes (M* is the characteristic magnitude
at which the power-law faint end and exponential bright end
transition), or equivalently φ(L) dL = φ* (L/L*)^α
exp(−L/L*) dL/L in luminosity, is the workhorse of galaxy
demographics. Its three parameters each carry physical
meaning [THEORETICALLY DERIVED / MULTI-OBSERVATION
SUPPORTED]:

- **φ*** (units Mpc⁻³ mag⁻¹ or Mpc⁻³): the normalization,
  the comoving number density of galaxies near L*. It is
  the closest analog to the halo mass function's
  normalization and encodes the total abundance of
  "typical" galaxies.
- **L*** (or M*): the characteristic luminosity where the
  exponential cutoff begins. It marks the scale above
  which galaxies become exponentially rare — in practice
  close to L* ≈ 2×10¹⁰ L☉ in the B band for the local
  universe (M*_B ≈ −20.3, with band-to-band variations of
  ~1 mag) [OBSERVATIONALLY INFERRED; values are survey- and
  band-dependent].
- **α**: the faint-end slope. For the optical LF α ≈ −1.1
  to −1.3 (i.e., number density rises toward faint
  magnitudes but slowly); for the near-IR and stellar mass
  function α ≈ −1.2 to −1.3 at intermediate masses, with a
  turnover/flattening below ~10⁹ M☉ [MULTI-OBSERVATION
  SUPPORTED]. The exact value of α is one of the most
  contested and consequential numbers in extragalactic
  astronomy because it controls whether the universe is
  dominated by faint galaxies.

### Where the Schechter shape comes from

The Schechter form is not arbitrary — it has a physical
motivation analogous to the Press–Schechter halo mass
function. The exponential bright end reflects the
exponential rarity of the most massive collapsed objects:
the halo mass function has an exponential cutoff at high
mass, and since galaxy luminosity correlates tightly with
halo mass (via abundance matching), the galaxy LF inherits
an exponential bright end. The power-law faint end reflects
the power-law behavior of low-mass halos combined with a
mass-to-light ratio that varies slowly with mass at the
faint end. The characteristic scale L* then corresponds
roughly to the halo mass scale (~10¹² M☉) where star
formation efficiency peaks — the same scale that produces
the knee in the stellar mass function and the break in the
specific star formation rate relation. This is why the LF
is sometimes called a "filtered" or "biased" view of the
halo mass function: it is the halo mass function smoothed
by the stochastic, mass-dependent mapping from halo mass
to galaxy luminosity [THEORETICALLY DERIVED; STRONGLY
SUPPORTED INCOMPLETE as a precise mapping].

### Double Schechter fits and departures from single Schechter

A single Schechter function is an approximation. Deep
surveys show that the faint end often steepens below
~0.1 L*, requiring a **double Schechter** form — two
Schechter components with different α and φ* (e.g., Baldry
et al. 2012 for the stellar mass function; similar fits
exist for luminosity functions). The upturn at the faint
end is physically associated with the population of low-
mass, gas-rich, star-forming dwarfs whose abundance is
set by the low-mass halo mass function and feedback
physics. At the very faint end, the LF may turn over or
flatten entirely because reionization and feedback
suppress star formation in the smallest halos — the
predicted "flattening" or "turnover" of the dwarf LF is
a key test of feedback models and of the minimum mass
for galaxy formation [STRONGLY SUPPORTED INCOMPLETE;
the turnover mass is still being pinned down by surveys
of the Local Group and nearby fields].

### Luminosity density and its integral

The LF integrates to the **luminosity density** j
(erg s⁻¹ Mpc⁻³ or L☉ Mpc⁻³), a fundamental cosmological
observable. For a Schechter function, j = φ* L* Γ(α+2)
(where Γ is the gamma function), provided α > −2 so the
integral converges. For α ≈ −1.2, Γ(0.8) ≈ 1.16, so
j ≈ 1.16 φ* L*. The luminosity density measures the total
light output per unit volume and, combined with a mean
mass-to-light ratio, constrains the total stellar mass
density of the universe. The cosmic luminosity density is
the time integral of the cosmic star formation rate
density (modulo the fading of stellar populations), and
the two are consistent with a mean stellar mass-to-light
ratio that depends on star formation history — an
important consistency check between LF and SFRD studies
[MULTI-OBSERVATION SUPPORTED].

## 27. Luminosity Functions Across Environments and Populations

The LF is not universal — it depends on environment,
morphology, wavelength, and cosmic time, and each
dependence is a probe of physics.

### Field versus cluster

Cluster luminosity functions differ systematically from
the field. Rich clusters like Coma have LFs with similar
L* to the field but often steeper faint-end slopes
(α ≈ −1.3 to −1.8 depending on radius and band) because
they host abundant dwarf spheroidals and because the
cluster environment preserves or strips galaxies without
destroying them entirely. The faint-end slope in clusters
can be measured out to very faint magnitudes (M_r ~ −11
or fainter in Coma and Virgo) and is a key constraint on
the dwarf galaxy population and on tidal disruption
processes. Conversely, the very bright end of cluster LFs
is relatively flat — clusters contain proportionally more
bright galaxies than the field — reflecting accelerated
early assembly in dense regions and the preferential
location of massive ellipticals in clusters
[OBSERVATIONALLY INFERRED].

The **morphology-dependent luminosity function** goes
further: early-type galaxies have LFs best fit by
Schechter functions with L* near the field value but with
different α, while spiral/late-type LFs have lower L* and
steeper faint ends. Binggeli, Sandage & Tammann (1988)
showed that cluster LFs decompose into a Gaussian
component for ellipticals plus an exponential component
for spirals — a morphological decomposition of the total
LF that presaged the modern color-dependent LF analyses.
Today, color–magnitude diagrams show that the red
sequence and blue cloud have distinct LFs: red galaxies
dominate at high luminosity, blue galaxies dominate at
low luminosity, and the faint end is overwhelmingly blue
— a direct consequence of the mass-dependent quenching
that shapes the LF [MULTI-OBSERVATION SUPPORTED].

### Dwarf galaxies and the faint-end slope

The faint-end slope α is the single most consequential
parameter because it determines whether low-mass galaxies
dominate the number density and possibly the mass budget.
Different environments give different α:

- **Field/void:** α ≈ −1.1 to −1.3 in optical bands; the
  steepest claims come from surveys pushing to very faint
  magnitudes, but surface-brightness selection effects
  make the true faint-end slope uncertain [CONTESTED].
- **Clusters:** α ≈ −1.3 to −1.8; clusters are the best
  laboratories for faint-end measurements because distance
  is known and membership is well-defined.
- **Local Group:** the satellite LF around the Milky Way
  and M31 is steep (α ~ −1.5 or steeper when including
  ultra-faint dwarfs), and the census of ultra-faint
  satellites (M_V > −8) discovered in SDSS, DES, and
  deeper surveys directly probes the low-mass end of the
  halo mass function [MULTI-OBSERVATION SUPPORTED].

The ultra-faint dwarfs (UFDs) — galaxies with only
hundreds to thousands of stars, M_V ~ −3 to −8, stellar
masses ~10³–10⁵ M☉ — are the faintest known galaxies and
the most dark-matter-dominated. Their luminosity function,
bias-corrected for survey detection limits, is a direct
count of the lowest-mass halos that could form stars,
and it is the key observable for the "missing satellites"
and "too-big-to-fail" problems (see
galactic_dark_matter_halos.md). The number of UFDs found
in the Local Group (~50–100 depending on survey depth)
is still far below the thousands predicted by CDM for
the lowest-mass halos, implying either that most
low-mass halos never formed stars (reionization and
feedback suppression) or that the survey volume is still
too small [STRONGLY SUPPORTED INCOMPLETE].

### Other populations: HI, AGN, and cluster LFs

The LF formalism applies beyond optical light. The
**HI mass function** (from ALFALFA and similar surveys)
has a Schechter-like form with α ≈ −1.3 and a turnover at
low HI mass, tracing the neutral gas reservoir rather
than stars. The **AGN/quasar luminosity function** has a
characteristic double power-law shape (not Schechter)
with a break at L* ~ 10^46 erg s⁻¹ and different slopes
above and below, and it evolves strongly with redshift.
The **radio luminosity function** and **X-ray luminosity
function** similarly have Schechter-like or double
power-law forms. **Cluster luminosity functions** are
used as standard-candle tools: the shape of the cluster
LF is roughly universal, so measuring the apparent
magnitude of the LF break gives a distance estimate
independent of the Hubble flow — a classical method that
predates modern distance indicators and is still used
for nearby clusters where peculiar velocities dominate
[MULTI-OBSERVATION SUPPORTED].

### Satellite luminosity functions

The LF of satellites around Milky Way–mass hosts is a
growing precision observable. Surveys like SAGA, ELVES,
and GHOSTS now measure the satellite LF around dozens of
nearby hosts out to ~40 Mpc, finding that the satellite
LF is roughly consistent with a Schechter form with
α ~ −1.2 to −1.4 but with significant host-to-host
scatter, and that the MW itself may be somewhat deficient
in bright satellites compared to typical hosts — though
the statistical significance is debated [PRELIMINARY].
The satellite LF is the cleanest test of abundance
matching at the low-mass end because satellites are
selected by proximity to a known host, minimizing
background contamination.

## 28. Measuring the LF: Estimators, Biases, and Evolution

### Estimators

The classical **1/Vmax** method (Schmidt 1968) weights
each galaxy by the volume within which it could have been
detected; it is simple and robust for well-defined
samples but sensitive to large-scale structure (cosmic
variance) and to the assumed selection function. The
**stepwise maximum likelihood (SWML)** and **STY**
(Sandage, Tammann & Yahil 1979) estimators fit the LF
parametrically while marginalizing over the radial
distribution, reducing sensitivity to large-scale
structure. Modern surveys (SDSS, GAMA, DESI) use a
combination: parametric fits (Schechter or double
Schechter) to binned LFs, maximum-likelihood fits to
unbinned data, and careful treatment of selection
effects. For photometric-redshift surveys, the LF must
be inferred statistically because individual distances
are uncertain — a growing source of systematic error.

### Selection biases

Four biases dominate LF measurement:

1. **Malmquist bias:** flux-limited samples over-represent
   intrinsically luminous objects near the flux limit.
2. **Eddington bias:** photometric errors scatter objects
   preferentially into brighter bins near steep parts of
   the LF; it steepens the measured faint end if
   uncorrected.
3. **Surface-brightness bias (Disney 1976):** low-surface-
   brightness galaxies are missed even when their total
   flux exceeds the limit; this can truncate the faint end
   of the LF and is the leading systematic in dwarf
   galaxy censuses [OBSERVATIONALLY INFERRED].
4. **Cosmic variance:** the LF is measured in a finite
   volume; large-scale structure causes field-to-field
   scatter, especially for rare bright galaxies. At the
   bright end, a single rich cluster can dominate the
   counts; at the faint end, voids can empty them.
   Cosmic variance is now the dominant uncertainty for
   high-z LF measurements where survey volumes are small
   [MULTI-OBSERVATION SUPPORTED].

### Evolution with redshift

The LF evolves strongly with cosmic time. At z ~ 0 the LF
is roughly Schechter with the parameters above; at z ~ 1
the characteristic luminosity L* is higher (galaxies were
brighter) and the faint-end slope may be steeper; at
z ~ 2–3 L* continues to rise and the bright end extends
to very luminous star-forming galaxies (submillimeter
galaxies, LIRGs/ULIRGs) that are rare or absent today.
The evolution is usually parametrized as pure luminosity
evolution (L* shifts, shape fixed), pure density evolution
(φ* shifts), or a combination; modern data favor a
luminosity-dependent evolution where bright galaxies
evolve faster (downsizing) [OBSERVATIONALLY INFERRED].

The **stellar mass function** (SMF) is the mass-weighted
analog of the LF, derived by fitting SEDs to photometry
and converting luminosity to mass via mass-to-light
ratios. The SMF has a similar Schechter-like form with a
characteristic mass M* ~ 5×10¹⁰ M☉ and a faint-end slope
α ~ −1.2 to −1.3, with a turnover below ~10⁹ M☉. The
SMF evolves less dramatically than the LF because mass
accumulates monotonically while light fades — the SMF is
therefore a more direct probe of the integrated assembly
history. Comparing the SMF at different redshifts
constrains the growth of structure and the efficiency of
star formation as a function of halo mass and epoch
[STRONGLY SUPPORTED INCOMPLETE for the highest-z
measurements].

### Future prospects

The Vera C. Rubin Observatory (LSST) will image ~10⁹
galaxies over 10 years, enabling LF measurements across
cosmic time with unprecedented statistics — but also
requiring new methods to handle billions of objects and
the resulting cosmic-variance-limited regime at the faint
end. JWST extends the rest-frame optical LF to z > 6,
where the first galaxies' LF is beginning to be measured
and is already constraining the abundance of the earliest
star-forming systems. The combination of deep, wide, and
multi-wavelength surveys will turn the LF from a
statistical summary into a precision cosmological probe,
but only if the selection biases — especially surface
brightness and cosmic variance — are controlled to the
percent level.

## 29. The Luminosity Function as a Cosmological and Galaxy-Formation Probe

### LF and the halo mass function

The galaxy LF is the most direct observable consequence of
the halo mass function combined with the galaxy–halo
connection. In the simplest picture (abundance matching),
galaxies are assigned to halos by matching the cumulative
number densities: the most luminous galaxy occupies the
most massive halo, and so on down the ranking. This
procedure reproduces the observed LF remarkably well when
the halo mass function is taken from N-body simulations
and the star formation efficiency as a function of halo
mass is allowed to vary smoothly [STRONGLY SUPPORTED
INCOMPLETE — the mapping is calibrated, not predicted].
The peak of star formation efficiency at halo masses
~10¹² M☉ — where the LF's L* sits — explains why L* is so
stable across cosmic time: it is set by the physics of
gas cooling and feedback at the halo scale where atomic
cooling is efficient and AGN feedback begins to matter.

The faint-end slope α is therefore a probe of low-mass
halo abundance and of feedback: if feedback is efficient
at suppressing star formation in low-mass halos, α
flattens; if feedback is weak, α steepens toward the
halo mass function's low-mass slope. The observed α ~
−1.2 to −1.3 implies substantial but not total suppression
of dwarf galaxy formation — consistent with reionization
heating and supernova feedback reducing but not
eliminating star formation in halos of ~10⁹–10¹⁰ M☉
[MULTI-OBSERVATION SUPPORTED].

### LF and cosmic star formation history

The cosmic luminosity density j(z), obtained by
integrating the LF at each redshift, traces the total
light output of the universe. Converting j(z) to a star
formation rate density requires a population-synthesis
model that maps star formation history to luminosity —
a model-dependent step that introduces systematic
uncertainties of ~0.2–0.3 dex. The resulting SFRD(z) peaks
at z ~ 1.5–2.5 ("cosmic noon") at ~0.1–0.2 M☉ yr⁻¹
Mpc⁻³ and declines toward both higher and lower redshift.
The consistency between the LF-integrated SFRD and
direct SFR indicators (UV, IR, Hα) is a non-trivial
consistency check on both the LF and the stellar
population models [MULTI-OBSERVATION SUPPORTED].

At high redshift (z > 4), the rest-frame UV LF probed by
HST and JWST shows a steep faint-end slope (α ~ −2 or
steeper in some analyses) and a rapid decline in the
bright end — the first galaxies were numerous but faint.
The contribution of these early galaxies to reionization
depends on the extrapolation of the LF below the detection
limit, the escape fraction of ionizing photons, and the
stellar populations' ionizing efficiency — all uncertain
[STRONGLY SUPPORTED INCOMPLETE]. If the faint-end slope
is as steep as some measurements suggest, low-luminosity
galaxies dominate the ionizing photon budget and drive
reionization; if it flattens, brighter galaxies or AGN
must contribute more [CONTESTED].

### LF in the local volume: the most complete census

The local universe offers the most complete LF
measurement because distances are known geometrically
(for nearby galaxies) or via redshift-independent methods,
and because surveys can reach extremely low surface
brightnesses. The Local Volume (D < ~11 Mpc) LF, built
from surveys like the Local Volume Galaxy Survey and
amateur/professional compilations, extends to M_B ~
−5 or fainter and includes the ultra-faint dwarfs that
dominate the number count but contribute negligibly to
the luminosity density. The luminosity density is
dominated by L* galaxies; the number density is
dominated by dwarfs; the stellar mass density is
dominated by intermediate-mass galaxies — three
different answers to "what does the typical galaxy
look like," all derivable from the same LF.

The local LF also anchors the normalization of the SMF
and the halo mass function at z = 0, providing the
boundary condition for all models of galaxy evolution.
Any successful galaxy formation model must reproduce
the observed LF — its normalization, slope, and
characteristic scale — across all environments and
wavelengths. The LF is thus not just a description of
galaxies but a quantitative summary of the entire
hierarchical assembly process, compressed into three
numbers per band per epoch.
## 22. Bibliography

**Reviews:**
- Schechter (1976), ApJ 203, 297 — Schechter function.
- Blanton & Moustakas (2009), ARA&A 47, 159 — LF review.
- Driver et al. (2016), ApJ 827, 108 — GAMA LF.
- Fumagalli et al. (2018), ARA&A 56, 101 — stellar mass
  function.
- Conselice (2014), ARA&A 52, 291 — galaxy evolution.

**Original papers:**
- Schechter (1976), ApJ 203, 297.
- Felten (1977), AJ 82, 861 — LF parameters.
- Marzke et al. (1994), AJ 108, 437 — 2dF LF.
- Blanton et al. (2003), ApJ 592, 819 — SDSS LF.
- Driver et al. (2012), MNRAS 427, 3244 — GAMA LF.
- Ilbert et al. (2013), A&A 556, A55 — COSMOS LF.
- Bowler et al. (2020), MNRAS 493, 2059 — high-z LF.
- Stefanon et al. (2019), ApJ 883, 99 — JWST LF.

**Catalogues:** SDSS, 2dFGRS, GAMA, CANDELS, COSMOS,
IllustrisTNG.

## 23. Glossary

- **Luminosity function (LF):** number density vs. luminosity.
- **Schechter function:** parametric form of the LF.
- **Faint-end slope (α):** slope of LF at faint magnitudes.
- **Characteristic luminosity (L*/M*):** break in LF.
- **Normalization (φ*):** number density at L*.
- **Luminosity density:** integral of Lφ(L).
- **Stellar mass function:** number density vs. stellar mass.
- **Missing satellites:** shortage of observed dwarfs.

## 24. Equation and Symbol Index

- φ(L)dL = φ*(L/L*)^α exp(−L/L*)d(L/L*): Schechter function.
- φ(M)dM = 0.4ln10 φ*10^{0.4(M*−M)(α+1)}
  exp[−10^{0.4(M*−M)}]dM.
- ρ_L = φ*L*Γ(α+2): luminosity density.
- Symbols: φ(L) (number density), L (luminosity), L* (characteristic
  luminosity), M* (characteristic magnitude), φ* (normalization),
  α (faint-end slope), ρ_L (luminosity density), Γ (gamma
  function).

## 25. Suggested Further Study

- Schechter (1976) for the original paper.
- Blanton & Moustakas (2009) for LF review.
- Driver et al. (2016) for GAMA LF.
- Fumagalli et al. (2018) for stellar mass functions.
- SDSS and CANDELS survey papers.
- IllustrisTNG LF predictions.

---

