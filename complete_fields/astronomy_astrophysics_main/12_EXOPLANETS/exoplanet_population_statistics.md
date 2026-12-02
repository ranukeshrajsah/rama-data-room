---
domain_id: AA-12-206
title: Exoplanet Population Statistics — Occurrence Rates, Distributions, and Demographics
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-exoplanets
keywords: [exoplanet demographics, occurrence rates, planet population, Kepler, TESS, statistical inference, planet mass function]
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/12_EXOPLANETS/exoplanet_population_statistics.md
document_type: document
last_reviewed: 2026-11-24
---

# Exoplanet Population Statistics — Occurrence Rates, Distributions, and Demographics

## Abstract

Exoplanet population statistics uses the observed distribution of planets to infer their intrinsic occurrence rates and the physics of planet formation. With over 5,700 confirmed exoplanets and thousands of candidates, the field has moved from discovery to demographics. This treatise covers the statistical framework for occurrence-rate inference (correcting for detection biases), the major demographic results (radius distribution, period distribution, multiplicity, stellar host dependence), the comparison of different detection methods' sensitivities, the planet mass function, the occurrence of habitable-zone planets (eta-Earth), and the implications for planet formation theory.

## 1. Definition and Scope

Exoplanet population statistics is the study of the distribution of exoplanets in mass, radius, orbital period, eccentricity, and stellar host properties. The goal is to infer the intrinsic occurrence rate — the number of planets per star per unit parameter space — correcting for observational selection effects.

This treatise covers the statistical methods, major demographic results, and implications for planet formation. It complements the individual detection method treatises and the formation treatise (AA-12-204).

## 2. Historical Origins

- **Early statistics:** before Kepler, statistics were based on RV detections — biased toward massive, close-in planets.
- **Kepler revolution:** Kepler provided the first large, homogeneous sample of transiting planets, enabling robust occurrence-rate measurements.
- **Radius distribution:** Fulton et al. (2017) discovered the radius valley; Petigura et al. (2013) and Hsu et al. (2019) measured occurrence rates.
- **TESS era:** TESS provides a bright-star sample complementary to Kepler's faint-star census.
- **Microlensing:** provides statistics for wide-separation planets invisible to transits/RV.

## 3. Fundamental Statistical Principles

### 3.1 Detection biases

Each detection method has selection effects:

- **Transit:** geometric bias (P_tr = R_*/a), period bias (need ≥3 transits), radius bias (depth ∝ (R_p/R_*)²).
- **RV:** mass bias (K ∝ M_p), period bias (need P < baseline), stellar jitter bias.
- **Microlensing:** event rate bias (∝ optical depth), mass function bias.
- **Direct imaging:** contrast bias (young, massive, wide-separation).
- **Astrometry:** mass bias (α ∝ M_p·a/D), period bias.

Correcting for these biases is essential for inferring intrinsic occurrence rates.

### 3.2 Occurrence rate inference

The observed number of planets dN_obs in a bin (dR, dP) is related to the intrinsic occurrence rate f(R,P) by:

dN_obs/dR dP = f(R,P) · P_tr(R,P) · η_det(R,P) · η_geo

where P_tr is transit probability, η_det is pipeline completeness, and η_geo is geometric/window function. Inverting this equation gives f(R,P).

For RV, the analogous equation involves K(R,P,M_*) and survey completeness.

### 3.3 Hierarchical Bayesian modeling

Modern occurrence-rate studies use hierarchical Bayesian models to simultaneously fit the planet population and observational selection effects. This accounts for uncertainties in stellar parameters, detection completeness, and candidate validation.

## 4. Major Demographic Results

### 4.1 Radius distribution

The radius distribution is bimodal:

- **Rocky peak:** ~1.3 R_⊕ — super-Earths.
- **Sub-Neptune peak:** ~2.4 R_⊕ — sub-Neptunes.
- **Radius valley:** deficit at ~1.8–2.0 R_⊕ separating the two populations.

The valley location depends on stellar mass and metallicity; it shifts to smaller radii for M dwarfs.

### 4.2 Period distribution

- **Hot Jupiters:** peak at ~3 days; ~1% occurrence.
- **Warm Jupiters:** ~10–100 days; ~5–10% occurrence.
- **Cold Jupiters:** >100 days; ~10–20% occurrence (from RV/microlensing).
- **Small planets:** increase toward longer periods up to ~100–300 days, then decline.

### 4.3 Multiplicity

- **Single-planet systems:** ~50–70% of systems have one detected planet.
- **Multi-planet systems:** ~30–50% have multiple planets; compact systems are common.
- **Resonant chains:** ~10–20% of compact systems are in resonant chains.

### 4.4 Stellar host dependence

- **Stellar mass:** small planets are more common around M dwarfs; giant planets are more common around F/G stars.
- **Metallicity:** giant planets correlate strongly with stellar metallicity; small planets show weaker correlation.
- **Stellar age:** young stars may have more planets (still forming); old stars may have lost planets.

### 4.5 Eccentricity distribution

- **Hot Jupiters:** e ≈ 0 (tidal circularization).
- **Warm/cold giants:** e ~ 0.1–0.3 (scattering).
- **Small planets:** e ~ 0.05–0.2 (dynamical excitation).

## 5. Occurrence Rates by Planet Type

| Planet type | Radius/Mass | Period | Occurrence rate | Method |
|---|---|---|---|---|
| Hot Jupiter | >0.3 M_J | <10 d | ~1% | RV, transit |
| Warm Jupiter | >0.3 M_J | 10–100 d | ~5–10% | RV |
| Cold Jupiter | >0.3 M_J | >100 d | ~10–20% | RV, microlensing |
| Super-Earth | 1–1.5 R_⊕ | <400 d | ~10–20% | transit |
| Sub-Neptune | 1.5–4 R_⊕ | <400 d | ~20–30% | transit |
| Earth analog | ~1 R_⊕ | HZ | ~10–50%? | transit, RV |
| Free-floating | <13 M_J | — | ~1 per star? | microlensing |

## 6. The Planet Mass Function

The planet mass function dN/dM describes the distribution of planet masses. Key features:

- **Rising toward low masses:** more small planets than large.
- **Break at ~10–30 M_⊕:** transition from rocky/icy planets to gas giants.
- **Brown dwarf desert:** deficit of objects at ~13–80 M_J — the boundary between planets and brown dwarfs.
- **Wide-separation planets:** microlensing suggests a different mass function at 1–10 AU.

## 7. Eta-Earth: The Occurrence of Habitable Planets

Eta-Earth (η⊕) is the occurrence rate of Earth-size planets in the habitable zone. Estimates:

- **Kepler:** η⊕ ≈ 0.1–0.5 for G dwarfs (Petigura et al. 2013; Hsu et al. 2019).
- **TESS:** preliminary estimates similar but with larger uncertainties.
- **RV:** upper limits suggest <~20% for solar-type stars.

The uncertainty is factor-of-2; better statistics needed.

## 8. Comparison of Detection Methods

Different methods probe different regions of parameter space:

- **Transit:** best for close-in small planets; biased toward small stars.
- **RV:** best for massive planets at 0.1–5 AU; biased toward bright stars.
- **Microlensing:** best for planets at 1–10 AU around all stellar types.
- **Direct imaging:** best for young, massive, wide-separation planets.
- **Astrometry:** best for massive planets at 1–10 AU around nearby stars.

Combining methods is essential for a complete census.

## 9. Current Research and Future Directions

- **TESS:** completing all-sky survey; refining occurrence rates for bright stars.
- **Gaia DR4/DR5:** astrometric planet detections.
- **Roman Space Telescope:** microlensing census of cold planets.
- **PLATO:** HZ planet census around bright stars.
- **Statistical methods:** hierarchical Bayesian models, machine learning for candidate vetting.

## 10. Unsolved Problems

- The true occurrence rate of Earth analogs — UNKNOWN.
- The planet mass function at wide separations — STRONGLY SUPPORTED INCOMPLETE.
- The occurrence of free-floating planets — UNKNOWN.
- The 3D architecture (inclinations, eccentricities) of most systems — UNKNOWN.

## 11. Interdisciplinary Relationships

Population statistics connects to all detection methods, planet formation (demographics constrain formation models), stellar astrophysics (host-star properties), and statistics (Bayesian inference, selection effects). It is the synthesis of the entire exoplanet field.

## 12. Statistical Methods in Detail

### 12.1 Detection biases by method

- **Transit:** geometric bias (P_tr = R_*/a), period bias (need ≥3 transits), radius bias (depth ∝ (R_p/R_*)²), stellar radius bias.
- **RV:** mass bias (K ∝ M_p), period bias (need P < baseline), stellar jitter bias, magnitude bias.
- **Microlensing:** event rate bias (∝ optical depth), mass function bias, blending bias.
- **Direct imaging:** contrast bias (young, massive, wide-separation), age bias.
- **Astrometry:** mass bias (α ∝ M_p·a/D), period bias, magnitude bias.

### 12.2 Occurrence-rate inversion

The observed number of planets dN_obs in a bin (dR, dP) is:

dN_obs/dR dP = f(R,P) · P_tr(R,P) · η_det(R,P) · η_geo

where f is the intrinsic occurrence rate, P_tr is transit probability, η_det is pipeline completeness, and η_geo is the window function.

### 12.3 Completeness estimation

Pipeline completeness η_det is estimated by:
- Injecting synthetic transits into real light curves.
- Measuring recovery rates as a function of depth, duration, and stellar noise.
- For RV: injection-recovery tests with synthetic Keplerian signals.

### 12.4 Hierarchical Bayesian modeling

Modern occurrence-rate studies use hierarchical Bayesian models to simultaneously fit:
- The planet population (occurrence rates, distributions).
- Observational selection effects (completeness, biases).
- Stellar parameters (radii, masses, activity).

This accounts for uncertainties and correlations that simpler methods miss.

## 13. Major Demographic Results in Detail

### 13.1 Radius distribution

The radius distribution is bimodal:
- **Rocky peak:** ~1.3 R_⊕ — super-Earths.
- **Sub-Neptune peak:** ~2.4 R_⊕ — sub-Neptunes.
- **Radius valley:** deficit at ~1.8–2.0 R_⊕.

The valley location depends on stellar mass and metallicity; it shifts to smaller radii for M dwarfs.

### 13.2 Period distribution

- **Hot Jupiters:** peak at ~3 days; ~1% occurrence.
- **Warm Jupiters:** ~10–100 days; ~5–10% occurrence.
- **Cold Jupiters:** >100 days; ~10–20% occurrence.
- **Small planets:** increase toward longer periods up to ~100–300 days, then decline.

### 13.3 Multiplicity

- **Single-planet systems:** ~50–70% of systems have one detected planet.
- **Multi-planet systems:** ~30–50% have multiple planets.
- **Resonant chains:** ~10–20% of compact systems are in resonant chains.

### 13.4 Stellar host dependence

- **Stellar mass:** small planets more common around M dwarfs; giants around F/G stars.
- **Metallicity:** giants correlate with metallicity; small planets weaker correlation.
- **Stellar age:** young stars may have more planets; old stars may have lost planets.

### 13.5 Eccentricity distribution

- **Hot Jupiters:** e ≈ 0 (tidal circularization).
- **Warm/cold giants:** e ~ 0.1–0.3.
- **Small planets:** e ~ 0.05–0.2.

## 17. Bibliography

### Reviews
- Winn, J. N., & Fabrycky, D. C. 2015, ARA&A, 53, 409 — "The Occurrence and Architecture of Exoplanetary Systems"
- Howard, A. W., et al. 2012, ApJS, 201, 15 — "Planet occurrence rates"
- Petigura, E. A., et al. 2013, PNAS, 110, 19273 — eta-Earth
- Hsu, D. C., et al. 2019, AJ, 158, 109 — Kepler occurrence rates
- Fulton, B. J., et al. 2017, AJ, 154, 109 — radius valley

### Original papers
- Petigura, E. A., et al. 2013, PNAS, 110, 19273
- Howard, A. W., et al. 2012, ApJS, 201, 15
- Fressin, F., et al. 2013, ApJ, 766, 81 — Kepler occurrence rates
- Hsu, D. C., et al. 2019, AJ, 158, 109
- Fulton, B. J., et al. 2017, AJ, 154, 109
- Suzuki, D., et al. 2016, ApJ, 833, 145 — microlensing mass function
- Sumi, T., et al. 2010, ApJ, 710, 1641 — microlensing occurrence

### Data/catalogs
- NASA Exoplanet Archive; Kepler DR25; TESS TOI lists; ExoFOP

## 18. Glossary

- **Occurrence rate:** planets per star per unit parameter space.
- **Selection effect:** observational bias affecting detected sample.
- **Completeness:** fraction of planets detected.
- **Radius valley:** deficit at ~1.8–2.0 R_⊕.
- **Eta-Earth:** occurrence of Earth-like planets in HZ.
- **Planet mass function:** distribution of planet masses.
- **Brown dwarf desert:** deficit at ~13–80 M_J.

## 19. Equation and Symbol Index

- dN_obs/dR dP = f(R,P) · P_tr · η_det · η_geo — occurrence rate relation
- P_tr = R_*/a — transit probability
- K_* = 28.4(M_p sin i/M_J)(P/1yr)^{-1/3}(M_*/M_⊙)^{-2/3} — RV amplitude
- η⊕ — eta-Earth
- f(R,P) — occurrence rate function

## 20. Suggested Further Study

- Winn & Fabrycky (2015) for comprehensive review; Petigura et al. (2013) for eta-Earth.
- Companion treatises: all detection method treatises; AA-12-204 (Formation); AA-12-205 (Habitability).

======================================================================
21. DEEP DIVE — THE OCCURRENCE-RATE FORMALISM
======================================================================

The fundamental quantity of exoplanet demographics is the intrinsic
occurrence rate f(R, P, ...) — the mean number of planets per star in a
bin of radius, orbital period (and optionally mass, eccentricity, stellar
type). The observed yield in a survey is:

    N_det = N_stars · ∫∫ f(R,P) · P_tr(R,P) · η_det(R,P) · η_geo dR dP

where P_tr = R_*/a ≈ 0.005·(R_*/R_⊙)·(P/1 yr)^{-2/3}·(M_*/M_⊙)^{-1/3}
is the geometric transit probability for circular orbits (for eccentric
orbits the probability is enhanced: P_tr = (R_*/a)·(1+e sin ω)/(1−e²)),
η_det is the pipeline detection efficiency (recoverable fraction given
S/N thresholds, which is estimated by injection-and-recovery tests),
and η_geo accounts for additional geometric factors such as mutual
inclinations for multi-planet systems. In practice surveys discretize
into bins and solve:

    f_bin = N_det,bin / (N_stars · P_tr · η_det)_bin

with Poisson or beta-binomial likelihoods; hierarchical Bayesian models
(e.g., the widely used HBM framework of foreman-mackey/Huber-style
occurrence pipelines, and the "Kepler DR25" completeness products from
the Kepler team) propagate uncertainties in stellar parameters,
detection efficiency, and the choice of binning (STRONGLY SUPPORTED
INCOMPLETE — methodology settled, results model-sensitive).

Critical subtleties:
- Survey completeness is a function of stellar magnitude, crowding,
  effective temperature, and the pipeline version; treating it as a
  single number biases occurrence rates at the few-to-ten-percent level
  and can create or erase demographic features near detection thresholds.
- The radius valley and other sharp features can be artifacts of
  detection-efficiency discontinuities; independent confirmation by
  different pipelines (e.g., TESS vs Kepler) is essential.
- Stellar radius uncertainties (especially for M dwarfs) propagate
  directly into planet radius errors and can smear intrinsic demographic
  structure by ~5–10% in radius.

======================================================================
22. THE OCCURRENCE RATE AS A FUNCTION OF PLANET RADIUS — THE FULTON GAP
======================================================================

The most famous demographic result of the Kepler era is the "radius gap"
or "radius valley" identified by Fulton et al. (2017, AJ): the occurrence
rate of planets per log-radius bin shows a deficit centered near
1.7–1.8 R_⊕ between two peaks — a population of rocky super-Earths below
~1.5 R_⊕ and a population of sub-Neptunes above ~2 R_⊕. Quantitatively,
the occurrence per star in the period range ~10–400 d is roughly:

- 0.5–1 R_⊕: rising toward smaller radii; occurrence ~0.2–0.5 per star
  per log bin (detection-limited at the small end)
- ~1.0–1.5 R_⊕: peak ~0.4–0.8 planets/star/log-bin
- ~1.8 R_⊕: minimum, ~0.2 planets/star/log-bin
- 2–3 R_⊕: second peak ~0.5–0.8 planets/star/log-bin
- >4 R_⊕: declining steeply; giant planets ~1% of stars at P<~10 yr

(Numbers approximate; see Petigura et al. 2013, Fulton et al. 2017,
Van Eylen et al. 2018, Hsu et al. 2019, Bryson et al. 2021 for detailed
rates; OBSERVATIONALLY INFERRED with completeness corrections).

The leading explanation is atmospheric loss: planets that accreted
H/He envelopes either lose them entirely via photoevaporation or core-
powered mass loss, leaving bare rocky cores below the gap; those that
retain envelopes sit above it. The valley's location shifts to smaller
radii for planets around lower-mass stars (stronger XUV flux relative to
bolometric) and with orbital period, both consistent with photoevaporation
scaling (Owen & Wu 2017; Jin & Mordasini 2018). An alternative or
complementary channel is core-powered mass loss (Ginzburg et al. 2018),
which operates on longer timescales and may dominate at larger separations
(STRONGLY SUPPORTED INCOMPLETE — both channels likely operate).

======================================================================
23. OCCURRENCE VS STELLAR TYPE AND METALLICITY
======================================================================

Occurrence rates depend strongly on the host star:

- M dwarfs host more small planets per star than FGK stars at fixed
  radius and period: occurrence of 1–4 R_⊕ planets within ~100 d is
  ~2–4× higher around M dwarfs than around G dwarfs (Dressing &
  Charbonneau 2015; Hardegree-Ullman et al. 2019). The M-dwarf habitable
  zone is also ~3× closer in, so geometric transit probabilities are
  correspondingly higher, partially compensating for the smaller stellar
  sample.
- Giant planets are strongly suppressed around M dwarfs (~5–10× lower
  occurrence than around FGK; Johnson et al. 2010; Bonfils et al. 2013;
  Sabotta et al. 2021) and enhanced around metal-rich stars: giant-planet
  occurrence scales approximately as dN ∝ 10^{1.2–1.8·[Fe/H]} in the
  range −0.5 < [Fe/H] < +0.5 (Fischer & Valenti 2005; Ghezzi et al.
  2018). This metallicity correlation is a cornerstone constraint on
  core-accretion formation — it reflects the availability of solids for
  core growth — and is much weaker or absent for small rocky planets
  (Buchhave et al. 2012; Mulders et al. 2016), which can form even in
  metal-poor disks (OBSERVATIONALLY INFERRED; mechanism THEORETICALLY
  DERIVED via core accretion).
- Binary stars suppress planet occurrence: S-type planets in close
  binaries (<~100 AU separation) occur at ~0.2–0.3× the single-star rate
  (Kraus et al. 2016; Fontanive et al. 2019), likely due to disk
  truncation and dynamical perturbations; wide binaries (>~300–1000 AU)
  show rates approaching single stars.

Habitable-zone occurrence rates: η_⊕ — the fraction of Sun-like stars
hosting Earth-size planets in the habitable zone — is the most quoted
demographic number. Kepler-based estimates:
- Petigura, Howard & Marcy (2013): η_⊕ ≈ 0.22 ± 0.05 for FGK stars
  (0.75–1.5 R_⊕, 200–400 d).
- Bryson et al. (2021, AJ): η_⊕ ≈ 0.37 +0.58/−0.21 (Bayesian, broad
  priors) — the large upward uncertainty reflects extrapolation below
  detection limits.
- Dressing & Charbonneau (2015): for M dwarfs, ~1 planet per star in the
  optimistic HZ, ~0.16–0.5 per star for conservative HZ.
- Gallego et al. / Bryson et al. (2020): ~0.5+0.5/−0.3 Earth-size HZ
  planets per M dwarf.

These values carry factors of ~2–3 systematic uncertainty from
completeness extrapolation, stellar radius systematics, and HZ boundary
definition (PRELIMINARY-to-STRONGLY SUPPORTED INCOMPLETE; the true value
is plausibly 0.1–0.8 for Sun-like stars).

======================================================================
24. PERIOD AND ECCENTRICITY DISTRIBUTIONS
======================================================================

The orbital period distribution of Kepler planets peaks at ~10–30 days
and declines toward longer periods, while the occurrence per log-period
bin is roughly flat out to ~100 d for small planets — a distribution
that cannot be produced by in-situ formation alone and requires migration
(see AA-12-204). Eccentricity distributions differ by planet class:
- Small planets (R < 4 R_⊕): Rayleigh-like distribution with
  σ_e ≈ 0.05–0.1, nearly circular at short periods; eccentricities rise
  modestly with period (Van Eylen & Albrecht 2015; Hadden & Lithwick
  2017).
- Giant planets: broad eccentricity distribution extending to e ~ 0.7,
  well-fit by a Beta distribution or mixture of low-e (disk-migrated)
  and high-e (scattered) populations (Kipping 2013; Butler et al. 2006;
  Jones et al. 2006).
- The eccentricity distribution encodes formation+scattering history and
  is a key diagnostic separating migration channels.

======================================================================
25. MULTIPLICITY, PERIOD RATIOS, AND SYSTEM ARCHITECTURE STATISTICS
======================================================================

Kepler revealed that small planets are predominantly found in compact
multi-planet systems: ~30–40% of planet-hosting stars host 2+ transiting
planets, and the underlying multiplicity is higher still (many systems
are non-coplanar or have non-transiting members). Statistical measures:

- Period-ratio distribution: strong peaks just wide of first-order
  resonances (3:2, 2:1) and a deficit at exact commensurability ("resonant
  repulsion" or capture-then-dispersal; Lithwick & Wu 2012; Fabrycky et
  al. 2014). Typical period ratios cluster at 1.5–3.
- "Peas-in-a-pod" / intra-system uniformity: planets within a system have
  correlated sizes and regular spacing; the spacing in units of mutual
  Hill radii has a characteristic minimum Δ ≈ 10–30 R_H,m with a pile-up
  near ~20 R_H (Fang & Margot 2012; Weiss et al. 2018; He et al. 2019).
  This regularity constrains formation and migration models — systems
  assemble through convergent migration then stabilize at marginal
  packing.
- Mutual inclinations: typical mutual inclination ~1–2° for Kepler
  multis (Fang & Margot 2012; Zhu et al. 2018), much flatter than the
  Solar System's terrestrial planets (~several degrees) but comparable
  to the giant planets; the inclination distribution encodes the damping
  history in the protoplanetary disk.
- Resonant fraction: ~10–20% of Kepler multi-planet systems are in or
  near mean-motion resonance, with chains (TRAPPIST-1, Kepler-223,
  Kepler-80, Kepler-60) representing the most ordered subset; most
  systems are near-resonant but not locked, consistent with migration
  capture followed by partial escape via disk dispersal or tides
  (Luger et al. 2017; Delisle et al. 2014; OBSERVATIONALLY INFERRED).

======================================================================
26. THE BROWN DWARF DESERT AND THE GIANT-PLANET MASS FUNCTION
======================================================================

The companion mass function shows two notable features:
- The brown dwarf desert: a deficit of companions at ~13–80 M_J at small
  separations (<~5 AU), most evident in RV and direct-imaging samples.
  RV surveys find almost no brown dwarfs within ~5 AU of solar-type stars
  (Halbwachs et al. 2000; Sahlmann et al. 2011; Grieves et al. 2017),
  while direct imaging finds them at wide separations. This suggests
  brown dwarfs form as stars (via cloud fragmentation) but their inner
  orbits are dynamically cleared or they rarely migrate inward as
  planets do — two formation channels with distinct orbital distributions
  (STRONGLY SUPPORTED INCOMPLETE; the desert is less pronounced at wide
  separations and around low-mass stars).
- The giant-planet mass function rises steeply toward lower masses
  within the giant regime (dN/dM ∝ M^{-α}, α ~ 1–2 depending on sample
  and separation), consistent with core accretion producing a continuum
  from Neptunes to Jupiters rather than a sharp boundary (Cumming et al.
  2008; Fernandes et al. 2019).

======================================================================
27. BEYOND THE TRANSIT METHOD — COMPLEMENTARY DEMOGRAPHIC CONSTRAINTS
======================================================================

Transit surveys miss systems with unfavorable inclinations and are biased
toward short periods. Complementary demographics come from:

- Radial velocity: nearly complete for giant planets at P <~ 10 yr around
  bright stars; the canonical occurrence: ~10–20% of Sun-like stars host
  a giant planet within ~3 AU; hot Jupiters ~0.5–1% (Cumming et al.
  2008; Mayor et al. 2011; Wittenmyer et al. 2020).
- Microlensing: sensitive to planets at a few AU around stars
  throughout the Galaxy, including low-mass hosts; Suzuki et al. (2016)
  found the planet frequency beyond the snow line is roughly
  mass-independent (~1 planet per star per dex in mass for
  0.01–10 M_J at ~1–10 AU) — a striking contrast to the stellar IMF and
  a major constraint on formation (STRONGLY SUPPORTED INCOMPLETE).
- Direct imaging: wide-orbit giant planets and brown dwarfs; occurrence
  of >5 M_J planets at >30 AU is ~1–5% for A stars, lower for solar-type
  (Vigan et al. 2017, 2021; Nielsen et al. 2019).
- Astrometry (Gaia): emerging constraints on giant planets at several
  AU around nearby stars; first population results published ~2023–2024
  (Kervella et al.; PRELIMINARY as occurrence measurement).
- TTV: yields masses and confirms multiplicity for compact systems;
  the Hadden & Lithwick (2014, 2017) catalogs provide the definitive
  TTV-based mass-radius-period dataset.

Combining these surveys into a unified occurrence function across all
separations and masses remains an active effort; the emerging picture is
a "broken" mass function: rising occurrence toward lower masses down to
~Earth masses, a peak in the super-Earth/sub-Neptune regime, and a
separate giant-planet population whose occurrence correlates with
stellar metallicity (OBSERVATIONALLY INFERRED synthesis).

======================================================================
28. SURVEYS AND DATASETS THAT DEFINE THE FIELD
======================================================================

- Kepler prime mission (2009–2013): ~150,000 stars, 4 yr baseline;
  DR25 planet candidate catalog (Thompson et al. 2018) with ~8,000
  candidates; completeness products enable occurrence studies.
- K2 (2014–2018): ~100,000+ stars along ecliptic; extended parameter
  space, found systems like K2-18 b, K2-72, K2-3.
- TESS (2018–present): all-sky, 2-min cadence for ~200,000 preselected
  stars plus 20-s FFI mode; hundreds of thousands of TOIs; prime mission
  complete, extended mission ongoing; finds bright, nearby systems ideal
  for follow-up (Barclay et al. 2018).
- PLATO (planned, ESA ~2026 launch): 24 telescopes, long-baseline
  transit photometry for bright stars; will deliver precise radii and
  enable asteroseismic stellar characterization for demographics
  (Rauer et al. 2014; PRELIMINARY).
- Gaia DR3 astrometry: ~1.8 billion stars; exoplanet detections via
  photocenter wobble for giant planets at ~1–10 AU; population studies
  emerging.
- Microlensing surveys: OGLE-IV, MOA-II, KMTNet — thousands of events;
  planet detections compiled in the microlensing planet catalog.
- RV surveys: HARPS, HARPS-N, Keck/HIRES, ESPRESSO, NEID, KPF, EXPRES,
  CARMENES, MINERVA, APF — collectively thousands of stars monitored
  for a decade+.
- Direct imaging: SPHERE/VLT, GPI/Gemini, SCExAO/Subaru, Keck/NIRC2,
  JWST/NIRCam+MIRI — hundreds of substellar companions imaged.

======================================================================
29. SYNTHESIS — WHAT THE DEMOGRAPHICS TELL US
======================================================================

The exoplanet population is dominated numerically by small planets
(1–4 R_⊕) at periods <~100 d around all stellar types, with occurrence
rates of order unity per star when all periods and inclinations are
accounted for. The Solar System's architecture — terrestrial planets
inside 1.5 AU and giants beyond 5 AU — is statistically uncommon:
most systems are far more compact, with multiple super-Earths packed
within ~1 AU. The occurrence function's features — the radius valley,
the brown dwarf desert, the metallicity correlation for giants, the
suppression in binaries — collectively encode the physics of core
accretion, migration, and atmospheric loss. Disagreements between
surveys (e.g., η_⊕ values differing by factors of ~2) reflect genuine
systematics in completeness correction, not flaws in the underlying
picture; the field's trajectory is toward percent-level occurrence
measurements for Earth-size HZ planets by the mid-2030s with PLATO,
Roman microlensing, and Gaia astrometry combined (STRONGLY SUPPORTED
INCOMPLETE synthesis; predictions PRELIMINARY).

======================================================================
30. OPEN QUESTIONS AND FUTURE DIRECTIONS
======================================================================

1. What is η_⊕ to ±20% precision? Requires PLATO + better completeness
   modeling + improved stellar radii. (UNKNOWN within factor ~2.)
2. Does the planet mass function keep rising below Earth mass? Roman
   microlensing and extreme-precision RV around nearby M dwarfs will
   test this. (UNKNOWN.)
3. How do occurrence rates depend on stellar age, activity, and
   multiplicity beyond binaries? (PARTIALLY KNOWN.)
4. What is the 3-D occurrence function f(M, P, e, i) — the full joint
   distribution needed to initialize population synthesis? (IN
   PROGRESS; TTV+RV+transit joint analyses ongoing.)
5. How does occurrence vary with Galactic location/metallicity
   gradient? (EARLY CONSTRAINTS from microlensing; PRELIMINARY.)
6. Can we measure the occurrence of habitable-zone planets around
   M dwarfs precisely enough to prioritize biosignature targets?
   (IN PROGRESS; TESS+JWST era.)
7. What is the free-floating planet contribution to the total planet
   mass budget? (See AA-12-202; CONTESTED normalization.)

======================================================================
31. STATISTICAL METHODOLOGY — INJECTION-RECOVERY, BAYESIAN MODELS, AND BIASES
======================================================================

Modern occurrence-rate work is a statistical inference problem, and its
systematics deserve explicit treatment:

(a) Injection–recovery (a.k.a. transit injection) is the standard
completeness estimator. Synthetic transits of known depth, duration,
and period are injected into real light curves at random phases and
processed through the identical detection pipeline. The recoverable
fraction η_det(R, P, S/N) is then measured empirically rather than
assumed. Key pitfalls: injections must sample the full range of stellar
noise properties (CDPP, crowding, duty cycle); pipeline versions change
between data releases and can shift η_det discontinuously; and "completeness"
for multi-planet systems is coupled because detection of one planet
modifies the detectability of others (planet–planet transit overlap).

(b) Hierarchical Bayesian occurrence models replace the binned estimator
with a continuous parametric f(θ; R, P, M_*) — typically a broken power
law in radius and period with a logistic transition at the radius gap —
and infer the population parameters jointly with per-planet posteriors.
Advantages: no binning bias, natural propagation of stellar-parameter
uncertainties, and principled treatment of non-detections via the
likelihood's completeness term. Disadvantages: results depend on the
chosen parametric family (e.g., does the radius function have one break
or two?), and different published η_⊕ values often differ mainly in
prior choices and extrapolation assumptions, not in the data
(MULTI-OBSERVATION SUPPORTED methodology; CONTESTED normalization).

(c) Malmquist and Eddington-type biases: magnitude-limited samples
(e.g., bright-star RV surveys, TESS 2-min targets) are not
representative of the Galactic stellar population; occurrence rates
derived from them apply to the sampled stellar mix, not to "stars in
general." Correct demographic statements must specify the stellar
population (spectral type, metallicity range, age) to which they apply.

(d) Eccentricity and inclination biases: transit-derived radii assume
circular orbits for the transit probability; the true geometric
probability is P_tr = (R_*/a)·(1+e sin ω)/(1−e²), which for e~0.1–0.3
raises occurrence estimates by ~5–15% for eccentric populations. Mutual
inclination distributions further reduce the effective transit
probability for multi-planet systems — planets in a system are not
independently inclined.

(e) False-positive contamination: even vetted catalogs carry ~5–15%
false positives among small-planet candidates (mostly bound eclipsing
binaries and blended stellar eclipses); occurrence rates are typically
computed on planet-confirmed or high-reliability subsets, and residual
contamination biases low-occurrence bins upward. Vetting metrics
(e.g., vespa, TRICERATOPS) and follow-up spectroscopy set the floor.

Worked example — η_⊕ estimation sketch: suppose a completeness-corrected
survey detects N_det = 42 Earth-size (0.75–1.5 R_⊕) candidates in the
HZ period window around N_stars = 40,000 quiet FGK stars, with mean
effective P_tr·η_det ≈ 0.012 (P_tr ~ 0.01 at P~300 d, η_det ~ 0.8–1.0
after pipeline recovery for the brightest half of the sample). Then

    η_⊕ ≈ 42 / (40,000 × 0.012) ≈ 0.088 per star

— i.e., ~9% of Sun-like stars host a detectable Earth-size HZ planet,
corresponding to ~0.09–0.5 planets/star once the full radius range and
multiple planets per system are folded in. This illustrates both the
power of the formalism and why published values span a factor of ~3:
every input (P_tr assumptions, η_det calibration, stellar radius
errors, HZ width) enters linearly and each carries ~20–50% uncertainty
(illustrative calculation, THEORETICALLY DERIVED).

======================================================================
32. DEMOGRAPHIC CONNECTIONS TO FORMATION AND MIGRATION THEORY
======================================================================

Occurrence statistics are not just catalog counts — they are the primary
testbed for planet formation models:

- The radius valley tests atmospheric-loss physics: its location,
  slope in period, and dependence on stellar mass are predicted by
  photoevaporation models (Owen & Wu 2017) and core-powered mass loss
  (Ginzburg et al. 2018); matching the observed valley requires tuning
  the envelope accretion efficiency and loss timescales, directly
  constraining disk-planet interactions.
- The brown dwarf desert constrains the boundary between star and planet
  formation: if brown dwarfs formed like stars, their absence at small
  separations means either they do not migrate inward via disk torques
  (Type I/II require a disk and a bound core) or their formation sites
  are dynamically hostile to close-in orbits.
- The metallicity correlation for giants vs its absence for small
  planets tests whether giant cores require metal-rich disks to reach
  the critical mass before disk dispersal — a direct probe of core
  accretion timescales vs disk lifetimes (see AA-12-204).
- Period-ratio and spacing distributions test migration: convergent
  migration naturally produces near-resonant, regularly-spaced systems;
  the observed pile-up just outside resonances and the minimum Hill
  spacing are quantitative predictions of disk-driven migration
  followed by dynamical relaxation.
- The eccentricity bimodality (cold vs hot giant populations) tests the
  relative importance of disk migration vs high-eccentricity channels
  (planet-planet scattering, Kozai-Lidov) — see AA-12-198.
- Occurrence around M dwarfs vs FGK stars tests the solid-surface-density
  scaling of core accretion: protoplanetary disk masses scale roughly
  with stellar mass (M_disk ∝ M_*^{1–1.5}), predicting fewer giant cores
  around low-mass stars — matching the observed giant-planet suppression
  while rocky-planet occurrence stays high or rises.

======================================================================
33. DATA PRODUCTS AND CATALOGS FOR DEMOGRAPHIC WORK
======================================================================

- NASA Exoplanet Archive (exoplanetarchive.ipac.caltech.edu): confirmed
  planets and Kepler/TESS candidate tables with uniform stellar and
  planet parameters — the standard input for population studies.
- Kepler DR25 stellar properties (Mathur et al. 2017) and the Kepler
  completeness products (Burke et al.; Christiansen 2017).
- TESS Objects of Interest (TOI) catalog and the TESS Input Catalog
  (Stassun et al. 2019; Paegert et al. 2021).
- Hadden & Lithwick TTV catalogs (2014, 2017, 2018) — masses and
  eccentricities for compact multi-planet systems.
- NASA Exoplanet Follow-up Observing Program (ExoFOP) — follow-up
  spectroscopy/photometry status for TOIs.
- Gaia DR3 astrometric orbit solutions and the emerging exoplanet
  candidate list from photocenter motion.
- Microlensing planet catalog maintained by the Microlensing Follow-Up
  Network (MicroFUN), RoboNet, and the KMTNet/OGLE collaborations.
