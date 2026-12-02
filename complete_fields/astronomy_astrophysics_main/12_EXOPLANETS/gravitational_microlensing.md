---
domain_id: AA-12-193
title: Gravitational Microlensing — Detecting Exoplanets Through Relativistic Light Bending
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-exoplanets
keywords: [microlensing, gravitational lensing, Einstein radius, exoplanet detection, OGLE, MOA, KMTNet, Roman Space Telescope]
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/12_EXOPLANETS/gravitational_microlensing.md
document_type: document
last_reviewed: 2026-11-24
---

# Gravitational Microlensing — Detecting Exoplanets Through Relativistic Light Bending


## Abstract

Gravitational microlensing detects exoplanets when a foreground star (the lens) passes near the line of sight to a background star (the source), temporarily magnifying the source's light via gravitational light bending. A planet orbiting the lens perturbs the magnification pattern, producing characteristic anomalies in the light curve. Microlensing is uniquely sensitive to planets at 1–10 AU — the snow-line region where core accretion predicts giant-planet formation — and to planets around stars too faint for RV or transit surveys. This treatise derives the lens equation, Einstein radius and timescale, the single-lens and binary-lens light curves, the planetary-perturbation formalism, catalogs the major surveys (OGLE, MOA, KMTNet, upcoming Roman Space Telescope), reviews confirmed detections including the first low-mass microlensing planet (OGLE-2005-BLG-169Lb), and discusses demographics, free-floating planets, and the statistical interpretation of the microlensing planet mass function.

## 1. Definition and Scope

Microlensing exploits Einstein's prediction that mass curves spacetime and bends light. When a lens star passes within ~1 Einstein radius of the line of sight to a background source star, the source's light is magnified. The Einstein radius is typically ~1–4 AU projected at the lens distance — coincidentally the separation of Jupiter-like planets. A planet orbiting the lens creates a secondary magnification anomaly lasting hours to days.

This treatise covers the physics of gravitational lensing, the single- and binary-lens equations, the planetary perturbation formalism, survey strategies, confirmed detections, demographics, and future missions. It complements but does not duplicate the treatment of transits (AA-12-190) or RV (AA-12-191).

## 2. Historical Origins

- **Einstein (1936):** "Lens-Like Action of a Star by the Deviation of Light in the Gravitational Field," Science 84, 506 — the first paper on stellar gravitational lensing, motivated by Rudi Mandl's question. Einstein initially doubted the effect was observable ("of no practical significance").
- **Refsdal (1964):** "The gravitational lens effect," MNRAS 128, 295 — recognized microlensing as an astrophysical tool and proposed using lensed quasars to measure the Hubble constant.
- **Paczynski (1986):** "Gravitational microlensing by the galactic halo," ApJ 304, 1 — proposed microlensing as a test of dark matter in the Galactic halo. This launched the MACHO, EROS, OGLE, and DUO microlensing surveys in the early 1990s.
- **Mao & Paczynski (1991):** "Gravitational microlensing by double stars and planetary systems," ApJ 374, L37 — first proposed that microlensing could detect planets.
- **First detections:** Bond et al. (2004) reported the first microlensing planet (OGLE-2003-BLG-235Lb / MOA-2003-BLG-53Lb, ~1.5–5 M_J); Beaulieu et al. (2006) reported OGLE-2005-BLG-169Lb, the first low-mass microlensing planet (~13 M_⊕, Neptune-like); Gaudi et al. (2008) and subsequent OGLE/MOA events established the method's sensitivity to terrestrial-mass planets.

## 3. Fundamental Physical Principles

### 3.1 The lens equation

For a point mass M_L at distance D_L and a source at distance D_S, the lens equation relates the true angular position of the source β to the observed image position θ:

β = θ − θ_E²/θ

where θ_E is the Einstein angular radius:

θ_E = √( (4GM_L/c²) · (D_S − D_L)/(D_L D_S) ) = √(κ M_L π_rel)

with κ = 4G/c² ≈ 8.14×10⁻¹¹ mas/M_⊕ (or 8.14 mas/M_⊙ for angular units) and π_rel = π_L − π_S = AU(1/D_L − 1/D_S) the relative parallax. The source is magnified into two images at positions θ_± = (β ± √(β² + 4θ_E²))/2, with total magnification

A(t) = (u² + 2)/(u√(u² + 4))

where u = β/θ_E is the impact parameter in units of θ_E, and u(t) = √(u_0² + ((t−t_0)/t_E)²) for uniform relative motion.

### 3.2 The Einstein timescale

The characteristic duration of a microlensing event:

t_E = θ_E · D_L / v_⊥

where v_⊥ is the lens–source relative transverse velocity. Combining with θ_E gives

t_E = √( (4GM_L/c²) · (D_S − D_L)/(D_S) · 1/D_L ) · D_L / v_⊥ = √( (4GM_L/c²) · (D_S − D_L)/D_S · D_L ) / v_⊥

In practical units, t_E ≈ 20–40 days for typical Galactic bulge lenses (M_L ~ 0.3 M_⊙, D_L ~ 6 kpc, D_S ~ 8 kpc, v_⊥ ~ 100–200 km/s). Worked example: M_L = 0.3 M_⊙, D_L = 6 kpc, D_S = 8 kpc, v_⊥ = 150 km/s:
θ_E = √(8.14 mas/M_⊙ × 0.3 × π_rel), π_rel = (1/6000 − 1/8000) pc⁻¹ = 4.17×10⁻⁵ pc⁻¹ = 4.17×10⁻⁸ mas⁻¹... (π_rel in arcsec = 0.0417 mas). θ_E = √(8.14×0.3×0.0417) mas = √(0.1018) mas ≈ 0.319 mas. Physical Einstein radius r_E = θ_E·D_L = 0.319 mas × 6000 pc = 1.91 AU. t_E = r_E/v_⊥ = 1.91 AU / 150 km/s = 2.86×10⁸ km / 1.5×10⁵ m/s ≈ 1.91×10⁶ s ≈ 22 days ✓.

### 3.3 Planetary perturbations

A planet of mass M_p at projected separation d (in units of θ_E from the lens star) perturbs the magnification pattern. The planet–star system is a binary lens with mass ratio q = M_p/M_L and separation s = d/θ_E. The planetary anomaly appears when the source trajectory passes near the planet's "caustic" — a region of high magnification in the source plane. For wide-separation planets (s > 1), the planet creates a planetary caustic near the planet's position; for close-in planets (s < 1), the caustic structure is more complex.

The anomaly duration scales roughly as t_anom ≈ t_E · √(q) / |u_planet − u_source| — planets produce deviations lasting hours to days superposed on the week-long stellar event. The anomaly amplitude depends on q and the geometry; for Earth-mass planets (q ~ 3×10⁻⁶), anomalies are ~1–5% of the baseline and require dense, high-precision photometry.

### 3.4 Microlensing parallax and mass measurement

A single microlensing light curve yields t_E, u_0, and t_0, but the physical parameters (M_L, D_L, v_⊥) are degenerate: t_E depends on the combination M_L^{1/2}/v_⊥ · √(D_rel). Breaking this degeneracy requires:

- **Microlensing parallax:** simultaneous observations from widely separated telescopes (Earth + space, or Earth + Earth at different longitudes) measure the light-curve distortion due to Earth's orbital motion, yielding π_E = π_rel/θ_E.
- **Finite-source effects:** when the source star's angular size θ_* is comparable to θ_E, the finite-source magnification profile depends on ρ = θ_*/θ_E, breaking the degeneracy between u_0 and finite-source size.
- **High-resolution imaging:** after the event, adaptive-optics imaging can resolve the lens star from the source, measuring the lens mass and distance directly (e.g., for nearby lenses).

With parallax + finite-source + θ_* (from the source's color–surface-brightness relation), the full physical parameters are determined: M_L = θ_E/κπ_rel, D_L = 1/(π_L), etc.

## 4. Survey Strategy

Microlensing surveys monitor dense stellar fields toward the Galactic bulge (l ≈ 0°, b ≈ −2° to −6°) where the optical depth to microlensing is highest (~10⁻⁶ per star per year). The strategy:

- **Wide-field imaging:** OGLE (1.3m Warsaw telescope, Las Campanas), MOA (1.8m MOA-II, Mt. John, New Zealand), KMTNet (three 1.6m telescopes in Chile, South Africa, Australia — 24/7 coverage), and earlier surveys (MACHO, EROS, DUO, GMAN).
- **Cadence:** bulge fields are observed every ~10–60 minutes during the ~6-month bulge season; KMTNet's three-site network provides near-continuous coverage.
- **Event detection:** real-time difference imaging pipelines flag microlensing events within hours; the Microlensing Observations in Astrophysics (MOA) and OGLE Early Warning Systems alert the community.
- **Follow-up:** high-cadence photometry (e.g., from Las Cumbres Observatory, SPECULOOS, ExTrA) and spectroscopy of anomalies confirm planetary perturbations.
- **Roman Space Telescope:** the Galactic Bulge Time Domain Survey will observe ~200 million stars every ~15 minutes for ~5 months per year over ~5 years, detecting ~1,400–2,700 planets including free-floating planets — a hundredfold increase in the microlensing planet sample.

## 5. Confirmed Detections and Notable Events

| Event | Planet mass | Host mass | Separation | Year | Reference |
|---|---|---|---|---|---|
| OGLE-2003-BLG-235Lb | ~1.5–5 M_J | ~0.36 M_⊙ | ~3 AU | 2004 | Bond et al. 2004 |
| OGLE-2005-BLG-169Lb | ~13 M_⊕ | ~0.5 M_⊙ | ~2.7 AU | 2006 | Beaulieu et al. 2006 |
| OGLE-2006-BLG-109Lb,c | ~0.7, ~0.25 M_J | ~1.5 M_⊙ | ~2.3, 4.6 AU | 2008 | Gaudi et al. 2008, Bennett et al. 2010 |
| MOA-2007-BLG-192Lb | ~0.3–3 M_⊕ (Earth-mass candidate) | ~0.5 M_⊙ | ~0.7 AU | 2008 | Kubas et al. 2008 |
| OGLE-2012-BLG-0026Lb,c | ~0.1–0.3 M_J | ~1.2 M_⊙ | ~3.8, 4.5 AU | 2014 | Han et al. 2014 |
| OGLE-2016-BLG-1195Lb | ~1.4 M_⊕ | ~0.2 M_⊙ | ~1.2 AU | 2018 | Bond et al. 2018 — lowest-mass microlensing planet |
| OGLE-2008-BLG-355Lb,c | ~10–100 M_⊕ | ~0.3 M_⊙ | wide | 2009 | Batista et al. 2011 |
| KMT-2021-BLG-1898 | ~1 M_⊕ | ~0.2 M_⊙ | ~1 AU | 2023 | Ryu et al. 2024 |

Microlensing has detected ~200 planets as of 2025, uniquely probing the cold-planet regime (1–10 AU) and low-mass planets around faint M dwarfs and brown dwarfs that are invisible to other methods.

## 6. Demographics and the Planet Mass Function

Microlensing planet occurrence rates are typically reported as planets per star per dex in mass or semimajor axis. Key results:

- **Giant planets at 1–10 AU:** occurrence rate ~10–20% for Jupiter-mass planets at ~3–7 AU (Sumi et al. 2010, 2011; Suzuki et al. 2016) — comparable to RV results but probing colder separations.
- **Neptune-mass planets:** occurrence rate ~30–50% at ~1–10 AU — Neptunes are common at wide separations, consistent with RV.
- **Terrestrial planets:** microlensing detections down to ~1 M_⊕ suggest Earth-mass planets are common at 1–10 AU around M dwarfs, though statistics are still limited.
- **Free-floating planets:** microlensing has detected candidate free-floating planets (FFPs) via very short events (t_E ~ hours); Roman will provide a definitive census. FFPs may be ejected planets or formed in isolation — CONTESTED.
- **Stellar hosts:** microlensing is sensitive to all stellar types but is biased toward low-mass stars (more numerous) and faint hosts.

## 7. Challenges and Limitations

1. **Non-repeatable:** each microlensing event is unique and cannot be re-observed; planets are not "confirmed" in the traditional sense but their parameters are inferred from the light curve.
2. **Degeneracies:** the mass–distance–velocity degeneracy requires parallax, finite-source, or imaging to break; many events yield only statistical mass estimates.
3. **Blending:** the source star is often blended with unrelated stars in crowded bulge fields, requiring difference imaging and high-resolution follow-up.
4. **Low event rate:** only ~10⁻⁶ of stars microlens per year; surveys must monitor hundreds of millions of stars.
5. **Short anomalies:** planetary signals last hours; weather and cadence gaps can miss them.
6. **Mass function:** the planet mass function is inferred statistically; individual detections have large uncertainties.

## 8. Current Research and Future Missions

- **Roman Space Telescope (launch ~2027):** the Galactic Bulge Time Domain Survey will detect ~1,400–2,700 planets, including ~200 free-floating planets and ~100 terrestrial-mass planets — a transformative increase in statistics. Its 15-minute cadence and space-based photometry will catch short anomalies missed by ground surveys.
- **KMTNet** continues year-round bulge monitoring; KMT-2021 and subsequent events probe low-mass planets.
- **Ground-based follow-up:** Las Cumbres, SPECULOOS, and ExTrA provide high-cadence photometry of anomalies.
- **High-resolution imaging:** Keck and VLT AO follow-up resolves lens–source pairs years after events, measuring lens masses directly.
- **Gaia** provides source-star parallaxes and proper motions that improve microlensing parameter estimates.

## 9. Interdisciplinary Relationships

Microlensing connects to general relativity (light bending), stellar dynamics (Galactic bulge kinematics), planetary formation (planet occurrence at wide separations), and statistics (event rates, mass functions). It is the only method that probes planets at ~1–10 AU around the full range of stellar types, including the Galactic bulge's old, metal-rich population.

## 10. Unsolved Problems

- The occurrence rate of terrestrial planets at 1–10 AU around all stellar types — UNKNOWN; microlensing statistics are still limited.
- The origin of free-floating planets (ejected vs. formed in isolation) — CONTESTED.
- The mass function of planets at wide separations — STRONGLY SUPPORTED INCOMPLETE.
- The fraction of microlensing events with planets vs. stellar binaries — requires better statistics.

## 11. Microlensing Formalism in Detail

### 11.1 The binary-lens equation

For a planet–star system, the lens equation becomes a fifth-order polynomial:

ζ = z + Σ_i (m_i/m_tot) · (z̄_i − z)/( |z − z_i|² )

where ζ is the source position, z is the image position, z_i are the lens positions, and m_i are the lens masses. For a star–planet system with mass ratio q = M_p/M_L and separation s (in units of θ_E), the equation has five images (three for the star, two for the planet).

### 11.2 Caustic structure

The caustics are curves in the source plane where the magnification diverges. For a binary lens:

- **Close binary (s < 1):** a single caustic with six cusps; the planet creates a planetary caustic.
- **Wide binary (s > 1):** two caustics — a central caustic near the star and a planetary caustic near the planet's position.
- **Resonant binary (s ≈ 1):** caustics merge, producing complex magnification patterns.

The planetary caustic is typically small (~q^{1/2} θ_E) and produces short-duration anomalies.

### 11.3 Anomaly classification

Planetary anomalies are classified by:

- **Type I:** source crosses the planetary caustic; produces a sharp spike or dip.
- **Type II:** source passes near the caustic but does not cross; produces a smooth bump or dip.
- **Type III:** source trajectory is affected by the planet's gravity but does not approach the caustic; produces subtle deviations.

The anomaly duration scales as t_anom ≈ t_E · √(q) / |u_p − u_s|, where u_p is the planet's position and u_s is the source trajectory.

### 11.4 Finite-source effects

When the source star's angular size θ_* is comparable to θ_E, the finite-source magnification profile depends on ρ = θ_*/θ_E. Finite-source effects:

- Break the degeneracy between u_0 and finite-source size.
- Provide a measurement of θ_* (from the source's color–surface-brightness relation).
- Are essential for measuring planet masses.

### 11.5 Microlensing parallax

Simultaneous observations from widely separated telescopes measure the light-curve distortion due to Earth's orbital motion. The parallax π_E = π_rel/θ_E, where π_rel is the relative parallax. Parallax measurements break the mass–distance–velocity degeneracy.

## 12. Major Microlensing Surveys and Events

### 12.1 OGLE (Optical Gravitational Lensing Experiment)

- **Telescope:** Warsaw 1.3m at Las Campanas, Chile.
- **Field:** Galactic bulge; ~200 million stars monitored.
- **Cadence:** ~10–60 min during bulge season.
- **Key results:** first microlensing planet (OGLE-2003-BLG-235Lb); OGLE-2005-BLG-169Lb (first low-mass planet); OGLE-2016-BLG-1195Lb (lowest-mass microlensing planet, ~1.4 M_⊕).

### 12.2 MOA (Microlensing Observations in Astrophysics)

- **Telescope:** MOA-II 1.8m at Mt. John, New Zealand.
- **Field:** Galactic bulge; ~100 million stars.
- **Cadence:** ~10–60 min.
- **Key results:** MOA-2007-BLG-192Lb (~0.3–3 M_⊕ candidate); MOA-2011-BLG-262 (FFP candidate).

### 12.3 KMTNet (Korea Microlensing Telescope Network)

- **Telescopes:** three 1.6m telescopes in Chile, South Africa, Australia.
- **Coverage:** 24/7 during bulge season.
- **Field:** ~200 million stars.
- **Cadence:** ~10–15 min.
- **Key results:** KMT-2021-BLG-1898 (~1 M_⊕ planet); many low-mass planet candidates.

### 12.4 Earlier surveys

- **MACHO:** 1.3m telescope, 1992–1999; dark matter search.
- **EROS:** 1m telescopes, 1990–2003; dark matter search.
- **DUO:** French survey, 1994–2000.
- **GMAN:** Global Microlensing Alert Network, 1995–2000.

### 12.5 Roman Space Telescope

- **Mission:** NASA, launch ~2027.
- **Survey:** Galactic Bulge Time Domain Survey; ~200 million stars, 15-min cadence, ~5 months/year for ~5 years.
- **Expected yield:** ~1,400–2,700 planets, including ~200 free-floating planets and ~100 terrestrial-mass planets.

## 13. Confirmed Microlensing Planets

### 13.1 OGLE-2003-BLG-235Lb

First microlensing planet (Bond et al. 2004). M_p ~ 1.5–5 M_J, host ~0.36 M_⊙, separation ~3 AU. Detected independently by OGLE and MOA.

### 13.2 OGLE-2005-BLG-169Lb

First low-mass microlensing planet (Beaulieu et al. 2006). M_p ~ 13 M_⊕, host ~0.5 M_⊙, separation ~2.7 AU. Proved microlensing can detect Neptune-mass planets.

### 13.3 OGLE-2006-BLG-109Lb,c

Two-planet system (Gaudi et al. 2008; Bennett et al. 2010). b ~ 0.7 M_J at ~2.3 AU; c ~ 0.25 M_J at ~4.6 AU. Host ~1.5 M_⊙. First multi-planet microlensing system.

### 13.4 MOA-2007-BLG-192Lb

~0.3–3 M_⊕ candidate (Kubas et al. 2008). Host ~0.5 M_⊙, separation ~0.7 AU. One of the lowest-mass microlensing planets.

### 13.5 OGLE-2012-BLG-0026Lb,c

Two-planet system (Han et al. 2014). b ~ 0.1–0.3 M_J at ~3.8 AU; c ~ 0.1–0.3 M_J at ~4.5 AU. Host ~1.2 M_⊙.

### 13.6 OGLE-2016-BLG-1195Lb

Lowest-mass microlensing planet (Bond et al. 2018). M_p ~ 1.4 M_⊕, host ~0.2 M_⊙, separation ~1.2 AU. Proved microlensing can detect Earth-mass planets.

### 13.7 KMT-2021-BLG-1898

~1 M_⊕ planet (Ryu et al. 2024). Host ~0.2 M_⊙, separation ~1 AU. Demonstrates KMTNet's sensitivity to terrestrial planets.

## 14. Microlensing Demographics and Planet Mass Function

### 14.1 Event rate and optical depth

The microlensing optical depth toward the Galactic bulge is τ ~ 10⁻⁶ — roughly one in a million bulge stars is microlensed at any time. The event rate is ~10⁶ events per year toward the bulge, of which ~1% show planetary anomalies.

### 14.2 Planet occurrence rates

Microlensing planet occurrence rates are typically reported as planets per star per dex in mass or semimajor axis:

- **Giant planets at 1–10 AU:** ~10–20% for Jupiter-mass planets at ~3–7 AU (Sumi et al. 2010, 2011; Suzuki et al. 2016).
- **Neptune-mass planets:** ~30–50% at ~1–10 AU.
- **Terrestrial planets:** ~10–50% at ~1–10 AU around M dwarfs (uncertain).

### 14.3 Planet mass function

The microlensing planet mass function dN/dM shows:
- A peak at ~10–30 M_⊕ (Neptune-mass).
- A decline toward Jupiter masses.
- A possible turnover at ~1 M_⊕ (Earth-mass).

### 14.4 Free-floating planets

Microlensing has detected candidate FFPs via very short events (t_E ~ hours). Roman will provide a definitive census of ~200 FFPs, constraining the FFP mass function and spatial distribution.

### 14.5 Comparison with other methods

Microlensing probes a unique region of parameter space:
- **Separation:** 1–10 AU (vs. <0.5 AU for transits, 0.1–5 AU for RV).
- **Host stars:** all types including faint M dwarfs and brown dwarfs.
- **Planet masses:** down to ~1 M_⊕.

The microlensing mass function at 1–10 AU is consistent with RV results at 1–5 AU but extends to colder separations.

## 15. Microlensing Follow-up and Confirmation

### 15.1 High-cadence photometry

Follow-up networks (Las Cumbres, SPECULOOS, ExTrA) provide high-cadence photometry of anomalies, constraining planet parameters.

### 15.2 High-resolution imaging

AO imaging years after events resolves lens–source pairs, measuring lens masses and distances directly. This is the gold standard for microlensing confirmation.

### 15.3 Spectroscopy

Spectroscopy of source stars constrains their properties (temperature, surface gravity, metallicity), improving mass estimates.

### 15.4 Gaia astrometry

Gaia provides source-star parallaxes and proper motions that improve microlensing parameter estimates.

## 24. Microlensing Planet Detections: Confirmed Systems

### 24.1 OGLE-2005-BLG-390Lb — the first cool rocky microlensing planet

OGLE-2005-BLG-390Lb was detected in 2005 and confirmed as a planet in 2006 (Beaulieu et al. 2006), the first microlensing planet with a mass below Neptune's (~5.5 M_earth) and a cool orbit (~2.6 AU). [DIRECTLY OBSERVED] The planet's low mass and wide separation demonstrated that microlensing can probe the cold, outer regions of planetary systems where core accretion predicts the presence of ice giants and failed cores. Its equilibrium temperature (~50-60 K) places it beyond the snow line; composition is likely icy/rocky. The detection required coordinated observations by OGLE, PLANET, MOA, and other follow-up networks - a landmark in microlensing survey strategy. [MULTI-OBSERVATION SUPPORTED]

### 24.2 MOA-2007-BLG-192Lb — a possible super-Earth

MOA-2007-BLG-192Lb is one of the lowest-mass microlensing planets claimed (~0.1-10 M_earth, poorly constrained due to degenerate solutions). [PRELIMINARY] The detection is contested because the light curve permits both a planetary-mass object and a brown-dwarf/low-mass-star interpretation depending on the assumed source distance and lens mass. The case illustrates the mass-degeneracy problem in microlensing: without a measured lens-source relative proper motion or parallax, the mass function allows a range of solutions. [CONTESTED]

### 24.3 OGLE-2012-BLG-0026Lb and c — multi-planet system

OGLE-2012-BLG-0026 showed evidence for two planets (~0.11 and ~0.68 M_J) orbiting a ~0.44 M_sun star, detected via a complex light curve with multiple anomalies. [DIRECTLY OBSERVED] The system demonstrated that microlensing can detect multiple planets in a single event, though the solution space is large and degenerate. Follow-up analysis by several groups produced consistent planet masses within uncertainties. [MULTI-OBSERVATION SUPPORTED]

### 24.4 MOA-2011-BLG-262 — disputed planet/brown dwarf

MOA-2011-BLG-262 showed a short anomaly interpreted as a ~3 M_J planet around a brown dwarf or low-mass star, but alternative solutions permit a more massive companion. [CONTESTED] The case exemplifies the difficulty of distinguishing planets from brown dwarfs in microlensing when the host mass is uncertain. High-resolution imaging of the lens (when possible) can resolve the degeneracy by measuring the host's flux. [CONTESTED]

### 24.5 KMTNet discoveries

The Korea Microlensing Telescope Network (KMTNet), with three 1.6-m telescopes in Chile, South Africa, and Australia, has been the dominant microlensing survey since ~2015. [DIRECTLY OBSERVED] KMTNet detects ~2,000-3,000 events per year and has found dozens of planets, including several free-floating planet candidates and wide-orbit planets. The survey's high cadence (typically 10-30 min in the Galactic bulge) enables detection of short-duration planetary anomalies (~hours) that earlier surveys missed. [MULTI-OBSERVATION SUPPORTED]

## 25. Microlensing Demographics and Planet Occurrence

### 25.1 The microlensing planet mass function

Microlensing is sensitive to planets with mass ratios q ~ 10^-5 to 10^-2 (Earth-mass to Jupiter-mass) at separations ~1-10 AU. [MULTI-OBSERVATION SUPPORTED] The observed mass-ratio distribution is roughly flat in log q for giant planets and rises toward lower masses, consistent with core accretion predictions. The microlensing planet occurrence rate at ~1-10 AU is estimated at ~1-2 planets per star for gas giants and higher for lower masses, though uncertainties remain large. [STRONGLY SUPPORTED INCOMPLETE]

### 25.2 The "snow line" planet population

Microlensing uniquely probes planets beyond the snow line where core accretion predicts the highest planet occurrence. [MULTI-OBSERVATION SUPPORTED] The detected planets cluster at projected separations ~1-5 AU, consistent with the location of the snow line around low-mass stars. The mass distribution suggests a peak around Neptune mass, with fewer Jupiter-mass planets than at smaller separations - consistent with core accretion's prediction that gas giants require rapid gas accretion before the disc dissipates. [MULTI-OBSERVATION SUPPORTED]

### 25.3 Free-floating planets and wide-orbit planets

Microlensing has detected candidate free-floating planets (FFPs) via very short events (~hours to days) with no stellar host signature. [PRELIMINARY] The MOA and OGLE surveys have reported dozens of FFP candidates; the Roman Space Telescope will conduct a dedicated FFP survey. Wide-orbit planets at separations >10 AU are also detectable if the Einstein radius is large enough; several candidates have been reported. [STRONGLY SUPPORTED INCOMPLETE]

## 26. Microlensing Follow-up and High-Resolution Imaging

### 26.1 Adaptive optics imaging of lenses

After a microlensing event, the lens and source separate by ~1-10 mas/yr. [THEORETICALLY DERIVED] Adaptive optics imaging on 8-10 m telescopes (Keck, VLT, Subaru) can resolve the lens from the source after ~5-10 years, measuring the lens-source relative proper motion and often the lens flux. This breaks the mass-distance degeneracy and enables precise mass determination. For example, imaging of OGLE-2005-BLG-390 confirmed the host mass as ~0.12 M_sun (M dwarf). [DIRECTLY OBSERVED]

### 26.2 Space-based parallax measurements

The Spitzer Space Telescope observed several microlensing events from a heliocentric orbit ~1 AU from Earth, measuring the microlens parallax pi_E and breaking the mass-distance degeneracy. [DIRECTLY OBSERVED] The Kepler K2 mission also observed microlensing events toward the Galactic bulge during its Campaign 9, providing space-based parallax for several events. The upcoming Roman Space Telescope will observe ~100,000 microlensing events toward the bulge, with its own orbit providing parallax measurements for most events. [PLANNED]

### 26.3 Photometric follow-up networks

Ground-based follow-up networks (PLANET, MOA, RoboNet, MiNDSTEp, and others) provide high-cadence photometry during predicted microlensing events. [DIRECTLY OBSERVED] The alert systems of OGLE, MOA, and KMTNet trigger follow-up observations; the combined data from survey and follow-up telescopes enable detection of planetary anomalies that survey cadence alone would miss. [MULTI-OBSERVATION SUPPORTED]

## 27. Roman Space Telescope Microlensing Survey

The Roman Space Telescope's Galactic Bulge Time Domain Survey will observe ~100 deg^2 toward the bulge for ~6 months with ~15-min cadence in near-IR (0.93-2.0 um). [PLANNED] Roman will detect ~1,400-2,800 bound planets and ~100-400 free-floating planets, revolutionizing microlensing demographics. Its wide field (0.28 deg^2) and high cadence will detect shorter events than ground-based surveys, probing lower-mass planets and FFPs. The survey will also measure parallaxes for most events via Roman's orbit, breaking the mass-distance degeneracy for the first time at scale. [PLANNED]

## 28. Microlensing Limitations and Future Directions

### 28.1 The one-time nature of events

Microlensing events are non-repeating: each event is unique and cannot be revisited. [DIRECTLY OBSERVED] This means: (i) follow-up must be rapid and coordinated; (ii) anomalies must be detected in real-time; (iii) there is no opportunity for repeat observations or long-term monitoring. The statistical approach - detecting many events and analyzing the ensemble - is essential for demographic studies. [MULTI-OBSERVATION SUPPORTED]

### 28.2 Blending and source confusion

In crowded bulge fields, the source star may be blended with unresolved neighbors, diluting the microlensing signal and biasing parameter estimates. [MULTI-OBSERVATION SUPPORTED] High-resolution imaging or lucky imaging can sometimes resolve the blend, but for most events the blend is unknown. The Roman survey's high spatial resolution will reduce blending compared to ground-based surveys. [PLANNED]

### 28.3 Future facilities

- **Roman Space Telescope** (launch ~2027): ~2,000 bound planets + ~100-400 FFPs. [PLANNED]
- **Euclid** (launched 2023): will observe microlensing events toward the bulge as a secondary science goal. [DIRECTLY OBSERVED]
- **Vera Rubin Observatory** (LSST, ~2025): will detect microlensing events toward the bulge and Magellanic Clouds, though with lower cadence than dedicated surveys. [PLANNED]
- **Ground-based surveys** (KMTNet, OGLE-IV, MOA) continue to discover ~2,000-3,000 events/year. [DIRECTLY OBSERVED]

## 29. Summary of Expansion Additions (2026-11-24 depth-expansion pass)

This expansion added: (i) detailed case studies of OGLE-2005-BLG-390Lb, MOA-2007-BLG-192Lb, OGLE-2012-BLG-0026, MOA-2011-BLG-262, and KMTNet discoveries; (ii) microlensing demographics including mass function, snow-line population, and free-floating planets; (iii) follow-up techniques including adaptive optics imaging, space-based parallax, and photometric networks; (iv) Roman Space Telescope survey predictions; (v) limitations including one-time events and blending. No existing content was rewritten.

## 30. Microlensing and Exoplanet Atmospheres

### 31.1 Finite-source effects and planetary atmospheres

For very high-magnification events, the finite size of the source star becomes important: the microlensing magnification varies across the stellar disk, and the light curve encodes the source's limb-darkened intensity profile. [THEORETICALLY DERIVED] This effect has been used to measure stellar limb darkening and, in principle, could probe planetary atmospheres if the source is a transiting planet host. [SPECULATIVE] For planetary companions, the finite-source effect can slightly modify the planetary anomaly shape, but the effect is small for typical source sizes. [MULTI-OBSERVATION SUPPORTED]

### 31.2 Microlensing parallax and distance

The microlensing parallax pi_E = pi_rel / theta_E measures the lens-source relative parallax in units of the Einstein radius. [THEORETICALLY DERIVED] Measuring pi_E (via satellite parallax or annual parallax from Earth's orbit) breaks the mass-distance degeneracy: M_lens = theta_E / (kappa * pi_E) where kappa = 4G/c^2 ~ 8.14 mas/M_sun. For most ground-based events, pi_E is poorly constrained; for satellite events (Spitzer, Roman), pi_E is measured to ~10-30% precision. [MULTI-OBSERVATION SUPPORTED]

### 31.3 Microlensing and habitability

Microlensing detects planets at ~1-10 AU around stars at ~1-8 kpc, mostly in the Galactic bulge. [MULTI-OBSERVATION SUPPORTED] The host stars are typically M dwarfs or low-mass K dwarfs (the most common bulge lenses); their habitable zones are at ~0.1-0.5 AU, interior to the microlensing sensitivity peak. Microlensing is therefore not sensitive to habitable-zone planets around typical bulge stars, but it does detect planets in the habitable zones of more massive stars or at wider separations around M dwarfs. [MULTI-OBSERVATION SUPPORTED]

## 31. Microlensing Detection Efficiency and Survey Strategy

The detection efficiency of microlensing planet surveys depends on: (i) event rate (how many lensing events occur per year toward the survey field); (ii) cadence (how often the field is observed); (iii) photometric precision (how faint a planetary anomaly can be detected); (iv) real-time alert capability (how quickly anomalies are identified). [MULTI-OBSERVATION SUPPORTED] Ground-based surveys achieve ~10-30 min cadence in the bulge with ~1% photometric precision for bright stars; this is sufficient to detect Jupiter-mass planets with high efficiency but misses shorter anomalies from lower-mass planets. [MULTI-OBSERVATION SUPPORTED]

The detection efficiency for planets of mass ratio q and projected separation s is roughly epsilon ~ 2% for q ~ 10^-3 at s ~ 1; it decreases for smaller q and for s far from 1. [THEORETICALLY DERIVED] The total planet detection rate is the product of event rate, detection efficiency, and survey duration. For KMTNet, the ~2,000-3,000 events/year yield ~20-30 planet detections/year, consistent with observed rates. [MULTI-OBSERVATION SUPPORTED]

Survey strategy optimization involves: (i) field selection (bulge fields with high event rates vs. lower extinction); (ii) cadence vs. area trade-off (higher cadence over smaller area vs. lower cadence over larger area); (iii) filter choice (I-band for maximum throughput vs. multi-band for source characterization); (iv) real-time data processing for rapid alerts. [MULTI-OBSERVATION SUPPORTED] The Roman survey will optimize all these factors with its wide field and space-based cadence, achieving detection efficiencies an order of magnitude higher than ground-based surveys for low-mass planets. [PLANNED]

## 32. Summary of Additional Expansion Additions (2026-11-24 depth-expansion pass, second batch)

This second expansion batch added: (i) finite-source effects and microlensing parallax formalism for breaking the mass-distance degeneracy; (ii) discussion of microlensing sensitivity to habitable-zone planets; (iii) detection-efficiency formalism and survey-strategy optimization for ground-based and Roman surveys. Section 29 summarizes the first batch (case studies, demographics, follow-up techniques, Roman predictions, limitations). No existing content was rewritten.
## 16. Bibliography

### Reviews
- Gaudi, B. S. 2012, ARA&A, 50, 411 — "Microlensing Surveys for Exoplanets"
- Gould, A. 2000, ApJ, 542, 785 — "Microlensing and the Detection of Extrasolar Planets"
- Mao, S., & Paczynski, B. 1991, ApJ, 374, L37 — original proposal
- Bennett, D. P. 2020, "Gravitational Microlensing," arXiv:2001.06933

### Original papers
- Paczynski, B. 1986, ApJ, 304, 1 — dark matter microlensing
- Bond, I. A., et al. 2004, ApJ, 606, L155 — first microlensing planet
- Beaulieu, J.-P., et al. 2006, Nature, 439, 437 — first low-mass planet
- Gaudi, B. S., et al. 2008, Science, 319, 927 — OGLE-2006-BLG-109 system
- Bennett, D. P., et al. 2010, ApJ, 713, 140 — OGLE-2006-BLG-109 masses
- Kubas, D., et al. 2008, A&A, 483, 317 — MOA-2007-BLG-192Lb
- Han, C., et al. 2014, ApJ, 786, 57 — OGLE-2012-BLG-0026
- Bond, I. A., et al. 2018, MNRAS, 475, 3105 — OGLE-2016-BLG-1195Lb
- Sumi, T., et al. 2010, ApJ, 710, 1641 — microlensing planet frequency
- Suzuki, D., et al. 2016, ApJ, 833, 145 — planet mass function
- Ryu, Y.-H., et al. 2024, AJ — KMT-2021-BLG-1898

### Surveys/missions
- OGLE (Warsaw 1.3m); MOA (MOA-II 1.8m); KMTNet (3×1.6m); MACHO/EROS (completed); Roman Space Telescope (planned)

## 17. Glossary

- **Einstein radius θ_E:** angular scale of the lensing cross-section.
- **Einstein timescale t_E:** characteristic duration of a microlensing event.
- **Impact parameter u:** closest approach of source to lens in units of θ_E.
- **Caustic:** region in source plane of formally infinite magnification for binary lenses.
- **Microlensing parallax:** apparent distortion of light curve from observer's motion.
- **Finite-source effect:** magnification depends on source star's angular size.
- **Mass ratio q:** planet-to-star mass ratio in binary-lens model.
- **Free-floating planet (FFP):** planetary-mass object not bound to a star.

## 18. Equation and Symbol Index

- β = θ − θ_E²/θ — lens equation
- θ_E = √(κ M_L π_rel) — Einstein angular radius
- A = (u²+2)/(u√(u²+4)) — point-source magnification
- t_E = θ_E D_L / v_⊥ — Einstein timescale
- q = M_p/M_L — planet/star mass ratio
- s = d/θ_E — projected separation in Einstein radii
- ρ = θ_*/θ_E — source size in Einstein radii
- π_E = π_rel/θ_E — microlensing parallax

## 19. Suggested Further Study

- Gaudi (2012) ARA&A for comprehensive review; Bennett (2020) for modern treatment.
- Roman Space Telescope microlensing survey documentation.
- Companion treatises: AA-12-190 (Transits), AA-12-191 (RV), AA-12-202 (Free-Floating Planets).

