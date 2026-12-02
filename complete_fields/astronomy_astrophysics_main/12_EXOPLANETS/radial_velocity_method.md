---
domain_id: AA-12-191
title: The Radial Velocity Method — Measuring Stellar Wobble to Detect Exoplanets
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-exoplanets
keywords: [radial velocity, Doppler spectroscopy, stellar wobble, exoplanet mass, HARPS, ESPRESSO, spectrograph, reflex motion]
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/12_EXOPLANETS/radial_velocity_method.md
document_type: document
last_reviewed: 2026-11-24
---

# The Radial Velocity Method — Measuring Stellar Wobble to Detect Exoplanets

## Abstract

The radial velocity (RV) method detects exoplanets by measuring the periodic Doppler shift of a host star's spectrum as it wobbles around the star–planet barycenter. It produced the first exoplanet around a Sun-like star (51 Pegasi b, 1995), remains the primary route to planet masses, and is the only method capable of finding long-period planets invisible to transits. This treatise derives the reflex-velocity equation, develops the two-body problem and orbital-element extraction, describes spectrograph design and the dominant noise sources (stellar jitter, instrumental drift, telluric contamination), catalogs major surveys and instruments, and discusses the mass–inclination degeneracy, activity-induced false positives, and the path toward Earth-mass precision (~10 cm/s).

## 1. Definition and Scope

Radial velocity measures the line-of-sight component of a star's velocity. A planet's gravitational pull makes the star orbit the common barycenter; because the star is much more massive, its orbital speed is small but measurable with high-resolution spectroscopy. RV yields the minimum mass M_p sin i (degenerate with orbital inclination) and full orbital elements (period, eccentricity, argument of periastron, time of periastron). This treatise covers the physical basis, the mathematics of the two-body problem, spectroscopic techniques (iodine cell, simultaneous ThAr/laser frequency comb, telluric correction), noise sources, major instruments and surveys, landmark detections, and the frontier of sub-m/s precision. Transit-detected planets' masses and atmospheric work are treated in companion domains.

## 2. Historical Origins

The RV method descends from classical spectroscopy and the Doppler effect (Christian Doppler, 1842). Early attempts to find stellar companions via RV date to the early 20th century: W. W. Campbell at Lick Observatory measured stellar RVs to ~300 m/s precision in the 1910s–1920s using photographic plates, and claimed possible planetary companions (later shown spurious). The technique matured with photoelectric spectrometers and, crucially, with high-resolution echelle spectrographs and digital detectors.

The decisive advances came in the 1980s–1990s:

- **Bruce Campbell, Gordon Walker, Stephenson Yang (CFHT, 1988):** first claimed planetary RV detection around γ Cephei using a hydrogen fluoride (HF) absorption cell as a wavelength reference (Campbell et al. 1988, ApJ 331, 902). The signal was real but the mass was initially overestimated; γ Cephei Ab was confirmed in 2003 (Hatzes et al. 2003, ApJ 594, 395).
- **David Latham (Harvard–Smithsonian, 1988–1992):** developed precise RV measurement with an iodine cell; found periodic variations in HD 114762 (Latham et al. 1989, Nature 339, 38) — a companion at the star–brown-dwarf boundary (M sin i ≈ 11 M_J), now classified as a brown dwarf.
- **Michel Mayor & Didier Queloz (1995):** ELODIE spectrograph at Observatoire de Haute-Provence detected 51 Pegasi b with K ≈ 55 m/s and P = 4.23 d (Mayor & Queloz 1995, Nature 378, 355).
- **Geoffrey Marcy & Paul Butler (Lick/Keck HIRES, 1996–):** confirmed 51 Peg b and discovered dozens of hot Jupiters and long-period giants (Marcy & Butler 1996; Marcy & Butler 1998; Butler et al. 1997).

The RV method thus produced the first two classes of exoplanets: hot Jupiters (short-period, massive) and cold Jupiters (long-period, massive), and remains the only technique yielding precise masses for non-transiting planets.

## 3. Fundamental Physical Principles

### 3.1 The two-body problem and reflex velocity

A planet of mass M_p orbits a star of mass M_*; both revolve about the barycenter. The star's orbital speed is

v_* = (M_p / (M_* + M_p)) · v_rel

where v_rel is the relative orbital speed. For M_p ≪ M_*, the star's semimajor axis a_* = a·(M_p/M_*) and its velocity amplitude

K_* = (2π a_* sin i)/(P √(1 − e²))

Combining with Kepler's third law (P² = 4π² a³/(G(M_*+M_p)) ≈ 4π²a³/(GM_*)) gives the standard form:

K_* = ( (2πG)^{1/3} / √(1 − e²) ) · M_p sin i · P^{−1/3} · M_*^{−2/3}

In convenient units (M_p in Jupiter masses, P in years, M_* in solar masses, K_* in m/s):

K_* ≈ 28.4 · (M_p sin i / M_J) · (P / 1 yr)^{−1/3} · (M_* / M_⊙)^{−2/3} · (1 − e²)^{−1/2}

Derivation sketch: the star's reflex velocity amplitude for a circular orbit is K_* = 2π a_*/P with a_* = (M_p/M_*)a. Substituting a from Kepler's law and simplifying yields the expression above. Dimensional check: (G)^{1/3}·M^{1}·P^{−1/3}·M^{−2/3} → (m³ kg⁻¹ s⁻²)^{1/3}·kg^{1/3}·s^{−1/3}·kg^{−2/3}·kg^{2/3}... = m s⁻¹ ✓.

### 3.2 Worked numerical examples

**Example 1 — 51 Pegasi b:** M_p sin i ≈ 0.47 M_J, P = 4.2308 d = 0.01158 yr, M_* = 1.11 M_⊙, e ≈ 0.
K_* = 28.4 × 0.47 × (0.01158)^{−1/3} × (1.11)^{−2/3} = 28.4 × 0.47 × 4.42 × 0.933 ≈ 55 m/s ✓ (observed K ≈ 55.9 m/s).

**Example 2 — Jupiter around the Sun at 1 AU:** M_p = 1 M_J, P = 1 yr, M_* = 1 M_⊙: K_* = 28.4 m/s — easily measurable.

**Example 3 — Earth at 1 AU around the Sun:** M_p = 3.0×10⁻⁶ M_J: K_* = 28.4 × 3.0×10⁻⁶ ≈ 8.5×10⁻⁵ m/s = 0.085 m/s = 8.5 cm/s — at the frontier of current instruments for the quietest stars; for a Sun-like star with ~1 m/s jitter this is undetectable in practice.

**Example 4 — Proxima Centauri b:** M_p sin i ≈ 1.27 M_⊕ = 4.0×10⁻³ M_J, P = 11.186 d = 0.03063 yr, M_* = 0.122 M_⊙:
K_* = 28.4 × 4.0×10⁻³ × (0.03063)^{−1/3} × (0.122)^{−2/3} = 28.4 × 4.0×10⁻³ × 3.20 × 4.04 ≈ 1.47 m/s ✓ (observed ~1.38 m/s).

**Example 5 — Neptune-mass planet at 1 AU around M dwarf:** M_p = 17 M_⊕ = 0.054 M_J, M_* = 0.3 M_⊙, P = 1 yr: K_* = 28.4 × 0.054 × 1 × (0.3)^{−2/3} = 28.4 × 0.054 × 2.23 ≈ 3.4 m/s — detectable around quiet M dwarfs.

### 3.3 The mass–inclination degeneracy

RV measures K_* ∝ M_p sin i. Without independent knowledge of i, only M_p sin i (the minimum mass) is determined. For transiting planets, i ≈ 90° and sin i ≈ 1, so M_p ≈ M_p sin i; for non-transiting planets, the true mass is unknown and could be arbitrarily larger (brown dwarfs, stellar companions). Statistical deprojection using the assumption of isotropic inclinations yields a most-probable mass M_p ≈ (π/2)·M_p sin i for randomly oriented orbits, but this is model-dependent. This degeneracy is the fundamental limitation of RV-only detections and is broken by transits, astrometry, or microlensing.

### 3.4 Orbital elements from RV curves

A Keplerian RV curve is parameterized by: period P, semi-amplitude K, eccentricity e, argument of periastron ω, and time of periastron T_0 (or mean longitude at epoch). For circular orbits (e ≈ 0), only P, K, T_0 (or phase) are needed. The full Keplerian form:

v_r(t) = γ + K [cos(ν(t) + ω) + e cos ω]

where ν is the true anomaly and γ is the systemic velocity. Multi-planet systems require fitting multiple Keplerians or N-body models; near-resonant systems show anti-correlated residuals that require dynamical fitting.

## 4. Spectroscopic Measurement of Radial Velocity

### 4.1 Doppler shift and precision requirement

The Doppler shift Δλ/λ = v_r/c. At optical wavelengths (λ ≈ 550 nm), 1 m/s corresponds to Δλ ≈ 1.8×10⁻⁶ nm = 1.8 femtometers — an extraordinarily small shift, requiring resolving power R = λ/Δλ ≈ c/Δv ≈ 3×10⁵ for m/s precision and photon-limited signal-to-noise. High-resolution echelle spectrographs achieve R ≈ 100,000–150,000 with wavelength calibration stable to ~1 m/s over years.

### 4.2 Wavelength calibration techniques

- **Iodine absorption cell:** a cell of molecular iodine vapor placed in the beam superimposes a dense forest of narrow absorption lines onto the stellar spectrum; the iodine lines provide a wavelength reference and also the instrumental profile (used to deconvolve the spectrograph response). This was the method of Marcy & Butler (HIRES) and Lick/Keck. Limitation: iodine lines only cover ~5000–6200 Å, and the deconvolution adds noise.
- **Thorium-argon (ThAr) hollow-cathode lamps:** provide thousands of sharp emission lines across the optical; used simultaneously with the stellar exposure (e.g., HARPS) to track instrumental drift. ThAr lines are somewhat sparse and can be affected by lamp aging.
- **Laser frequency combs (LFC):** provide a uniform grid of lines spaced by the laser repetition rate, enabling cm/s-level calibration stability. First demonstrated on HARPS (Wilken et al. 2012), now standard on ESPRESSO, EXPRES, NEID, and HARPS-3/ESPRESSO successors.
- **Telluric lines:** atmospheric absorption lines serve as a secondary reference and must be modeled/removed; they also introduce RV noise from telluric variability.
- **Fabry–Pérot et alalons:** emerging as ultra-stable calibration sources.

### 4.3 Cross-correlation and line-profile analysis

The standard RV extraction uses cross-correlation with a binary mask or template spectrum (Baranne et al. 1996) or full spectral modeling (e.g., SERVAL,-template-matching). The cross-correlation function (CCF) yields a velocity and a contrast/width diagnostic. Line-profile variations (bisector span, full-width at half-maximum, line asymmetry) diagnose stellar activity: spots and granulation distort spectral lines and can masquerade as RV signals, especially at periods equal to the stellar rotation period.

### 4.4 Sources of error and noise

1. **Photon noise:** σ_RV ≈ (c/R)·(1/SNR)·(1/√N_lines)·f(line contrast) — fundamental limit; bright stars reach cm/s, faint stars m/s.
2. **Stellar jitter:** convective granulation, oscillations, magnetic activity produce intrinsic RV noise of ~0.5–5 m/s for Sun-like stars, worse for young/active stars; M dwarfs can have ~1–10 m/s jitter. This is now the dominant noise floor for Earth-mass detection around solar-type stars.
3. **Instrumental drift:** thermal and mechanical stability; controlled by vacuum enclosures, temperature stabilization (mK), and simultaneous calibration.
4. **Telluric contamination:** variable atmospheric absorption; corrected by modeling or avoided by choosing clean wavelength regions.
5. **Barycentric correction:** Earth's motion must be removed to ~cm/s using precise ephemerides (e.g., JPL DE440, ERFA).
6. **Stellar oscillations and granulation:** solar-like oscillations produce RV variations of ~0.5 m/s on ~5-min timescales; granulation produces ~1 m/s on hour–day timescales; mitigated by exposure time averaging and activity indicators.

## 5. Major Instruments and Surveys

| Instrument | Telescope | Precision | Status | Key results |
|---|---|---|---|---|
| ELODIE | OHP 1.9m | ~10 m/s | 1993–2006 | 51 Peg b |
| CORALIE | Euler 1.2m | ~3 m/s | 1998– | hundreds of planets |
| HARPS | ESO 3.6m La Silla | ~0.8 m/s | 2003– | Proxima b, dozens of super-Earths |
| HARPS-N | TNG 3.6m La Palma | ~0.8 m/s | 2012– | GJ 581 system refinement |
| HIRES/Keck I | Keck 10m | ~1 m/s (iodine) | 1994– | many RV planets |
| APF/Levy | Lick 2.4m | ~1 m/s | 2014– | M-dwarf planets |
| CARMENES | Calar Alto 3.5m | ~1 m/s optical + NIR | 2016– | M-dwarf planets |
| ESPRESSO | VLT UTs (4×8.2m) | ~0.25 m/s | 2018– | sub-Earth candidates, Proxima c |
| NEID | WIYN 3.5m | ~0.3 m/s | 2021– | precision RV survey |
| EXPRES | Lowell Discovery 4.3m | ~0.3 m/s | 2019– | activity–RV disentangling |
| MARVELS | SDSS 2.5m | ~10–30 m/s | 2008–2014 | brown dwarfs, giant planets |
| Gaia | space astrometry | astrometric, not RV | 2013– | astrometric planets (complementary) |

Major surveys: HARPS GTO and guaranteed-time programs, the HARPS M-dwarf program, the Lick–Carnegie–Anglo-Australian planet search (Butler et al.), the Anglo-Australian Planet Search (AAPS), the Magellan Planet Search, Keck Planet Finder (KPF, 2022), and the Terra Hunting Experiment (TNG/INT) targeting ~20,000 stars for ~1 m/s long-term stability. TESS follow-up networks (TFOP: SG1 photometry, SG2 recon, SG3 spectroscopy, SG4 imaging) use HARPS, ESPRESSO, NEID, and KPF to measure masses of TESS planets.

## 6. Landmark Detections and Systems

- **51 Pegasi b** (Dimidium): K ≈ 55.9 m/s, P = 4.230785 d, M_p sin i = 0.47 M_J — the first exoplanet around a Sun-like star; confirmed the hot-Jupiter class.
- **55 Cancri system:** multiple planets including a Jupiter at 5.9 yr (Butler et al. 1997) and later super-Earths (55 Cnc e, ~8 M_⊕, P = 0.74 d).
- **GJ 876:** first M-dwarf planetary system with multiple planets; first 2:1 mean-motion resonance in exoplanets (Marcy et al. 1998, 2001).
- **GJ 581:** super-Earth candidates including GJ 581 d and g in the habitable zone (Vogt et al. 2010 — later analysis CONTESTED the existence of g and d as planets; RV signals partly attributed to stellar activity).
- **HD 40307:** three super-Earths including HD 40307 g (K ↓ below 1 m/s; Mayor et al. 2009).
- **Proxima Centauri b:** M_p sin i = 1.27 M_⊕, P = 11.186 d, K = 1.38 m/s (Anglada-Escudé et al. 2016, Nature 536, 437); Proxima c candidate at ~1.9 yr (P ≈ 5.2 m/s).
- **TRAPPIST-1:** RV + TTV masses for all seven planets.
- **LHS 1140 b:** temperate super-Earth with K ≈ 2.7 m/s (Dittmann et al. 2017).
- **K2-18 b:** K ≈ 3.5 m/s; mass ~8.6 M_⊕ with radius ~2.6 R_⊕ (Cloutier et al. 2019).

## 7. Stellar Activity and False Positives

Stellar magnetic activity is the dominant source of RV false positives and noise. Starspots and plages modulate the flux-weighted line profiles, producing apparent RV shifts at the stellar rotation period and its harmonics. Diagnostics:

- **Activity indicators:** Ca II H&K (log R'HK), Hα, Na D, He I D3, and the full-width-at-half-maximum and bisector span of the CCF.
- **Period analysis:** activity-driven signals appear at P_rot and harmonics; planetary signals must be distinguished via phase coherence, multi-instrument consistency, and the absence of correlation with activity indicators.
- **Line-profile modeling:** techniques like FIESTA, SOAP, and Gaussian-process regression disentangle activity from planetary signals.
- **Notable cases:** GJ 581 d/g (CONTESTED — activity), α Centauri Bb (claimed 2012, refuted 2016 — activity), HD 20794's candidate super-Earths (multiple claimed, some confirmed), Kapteyn's star b (claimed 2014, later CONTESTED), and the "Proxima c" candidate.

## 8. Current Research and the Push to Earth-Mass Precision

The frontier is detecting Earth-mass planets around Sun-like stars, requiring K ≈ 0.1–0.5 m/s against stellar jitter of ~1 m/s. Strategies:

1. **Better instruments:** ESPRESSO, NEID, EXPRES, KPF, HARPS-3 (La Palma), and future instruments (ANDES on ELT, G-CLEF on GMT) target ~10 cm/s stability with LFC calibration.
2. **Better target selection:** old, quiet, slowly rotating G/K dwarfs; M dwarfs offer larger K for a given planet mass but have stronger activity.
3. **Activity mitigation:** simultaneous photometry (TESS, ground-based), Gaussian processes, line-by-line RV extraction, and spectral-line-shape diagnostics.
4. **Long baselines:** detecting long-period planets requires decades of data; archival Lick/Keck/HIRES data now span ~30 years.
5. **Synergy with transits:** TESS finds transiting planets; RV confirms masses and measures obliquities via Rossiter–McLaughlin.

Recent results: ESPRESSO has detected sub-Earth-mass candidates around Proxima (Proxima d, ~0.26 M_⊕, Anglada-Escudé et al. 2022) and candidate Earth-mass planets around other M dwarfs; the Terra Hunting Experiment aims for 10 cm/s on ~20 quiet stars.

## 9. Companion Methods and Synergies

- **Transit + RV:** joint fits yield absolute masses and radii → densities → compositions (see AA-12-196).
- **Astrometry + RV:** breaks the sin i degeneracy for non-transiting systems (Gaia DR3/DR4).
- **TTV + RV:** dynamical masses for compact systems.
- **Direct imaging + RV:** RV detects close-in planets; imaging finds wide-separation companions.

## 10. Unsolved Problems

- The occurrence rate of Earth-mass planets around Sun-like stars at HZ distances — UNKNOWN; RV upper limits suggest <~20% but with large uncertainty.
- Separating planetary signals from stellar activity at the cm/s level — STRONGLY SUPPORTED INCOMPLETE.
- The mass distribution of planets at 1–10 AU (RV and microlensing disagree at the factor-of-2 level — CONTESTED).
- Whether the RV jitter floor can be beaten for solar-type stars — UNKNOWN.

## 11. Interdisciplinary Relationships

RV connects to spectroscopy (atomic/molecular physics of line formation), stellar astrophysics (activity, oscillations, granulation), celestial mechanics (Keplerian dynamics, N-body fitting), instrumentation (precision optics, frequency combs, vacuum systems), and statistics (periodogram false-alarm probabilities, Gaussian processes). It is the primary source of exoplanet masses and, with transits, densities.

## 12. Spectrograph Design and Calibration in Detail

### 12.1 Echelle spectrograph optics

High-resolution spectrographs use echelle gratings to achieve R ~ 100,000–150,000. Key design elements:

- **Echelle grating:** high line density (e.g., 31.6 lines/mm) with high blaze angle; disperses light into orders.
- **Cross-disperser:** separates orders spatially on the detector.
- **Slit or fiber feed:** delivers starlight to spectrograph; fiber-fed designs (HARPS, ESPRESSO) reduce guiding errors.
- **Vacuum enclosure:** eliminates refractive index variations from air pressure and temperature.
- **Temperature stabilization:** mK-level control of optics and detector.
- **Detector:** large-format CCD or CMOS with high quantum efficiency and low read noise.

### 12.2 Wavelength calibration sources

- **Iodine cell:** molecular iodine vapor provides ~10,000 absorption lines in 5000–6200 Å; used by HIRES, Lick, and Keck. The iodine lines also encode the instrumental profile, enabling deconvolution.
- **ThAr lamp:** hollow-cathode lamp with thorium and argon emission lines; thousands of lines across the optical; used by HARPS, CORALIE, SOPHIE.
- **Laser frequency comb:** mode-locked laser providing a uniform grid of lines spaced by the repetition rate (~250–1000 MHz); the gold standard for cm/s precision; used by ESPRESSO, NEID, EXPRES, HARPS-3.
- **Fabry–Pérot etalon:** provides a dense grid of interference fringes; emerging as a calibration source.
- **Telluric lines:** atmospheric absorption lines serve as a secondary reference; must be modeled and removed.

### 12.3 Radial-velocity extraction methods

- **Cross-correlation function (CCF):** correlate the observed spectrum with a binary mask or template; fit a Gaussian to the CCF peak to measure velocity. Used by HARPS, CORALIE, ESPRESSO.
- **Template matching:** model the full spectrum with a stellar template and instrumental profile; used by SERVAL, TODCOR.
- **Line-by-line:** measure RV from individual spectral lines; useful for activity diagnostics.
- **Least-squares deconvolution:** extract the stellar line profile from the observed spectrum and iodine cell.

### 12.4 Stability and systematic errors

The dominant systematic errors are:

- **Instrumental drift:** thermal and mechanical instability; controlled by vacuum, temperature stabilization, and simultaneous calibration.
- **Guiding errors:** fiber-fed spectrographs are less sensitive to guiding than slit spectrographs.
- **Detector effects:** charge transfer inefficiency, cosmic rays, and persistence.
- **Barycentric correction:** Earth's motion must be removed to ~cm/s using precise ephemerides (JPL DE440, ERFA).
- **Telluric contamination:** variable atmospheric absorption; corrected by modeling or avoided by choosing clean regions.

## 13. Stellar Activity and RV Signals in Detail

### 13.1 Sources of stellar RV noise

- **Convective granulation:** hot rising and cool sinking gas produces RV variations of ~0.5–1 m/s on ~5-min timescales; averages out over longer exposures.
- **Oscillations:** solar-like oscillations produce RV variations of ~0.5 m/s on ~5-min periods.
- **Magnetic activity:** starspots and plages distort spectral lines, producing RV shifts at the rotation period and harmonics; amplitude ~1–10 m/s for active stars.
- **Long-term activity cycles:** magnetic cycles produce RV trends over years.

### 13.2 Activity indicators

- **Ca II H&K:** chromospheric emission lines; log R'HK measures activity level.
- **Hα:** hydrogen Balmer line; traces chromospheric activity.
- **Na D:** sodium doublet; traces activity in cooler stars.
- **He I D3:** helium line; traces activity in hot stars.
- **CCF parameters:** full-width at half-maximum (FWHM), bisector span (BIS), and contrast diagnose line-profile changes.

### 13.3 Disentangling activity from planets

Techniques to separate planetary signals from activity:

- **Period analysis:** activity signals appear at P_rot and harmonics; planetary signals must be distinguished via phase coherence and multi-instrument consistency.
- **Line-profile modeling:** SOAP, FIESTA, and Gaussian processes model activity-induced line-profile changes.
- **Simultaneous photometry:** TESS and ground-based photometry correlate RV variations with brightness changes.
- **Multi-wavelength RV:** different spectral lines respond differently to activity; comparing RVs from different wavelength regions can separate activity from planets.

### 13.4 Notable activity–RV cases

- **GJ 581 d/g:** claimed habitable-zone super-Earths; later analysis showed signals are likely stellar activity (CONTESTED).
- **α Centauri Bb:** claimed Earth-mass planet; refuted in 2016 as activity artifact.
- **HD 20794:** multiple candidate super-Earths; some confirmed, some contested.
- **Kapteyn's star b:** claimed super-Earth; later shown to be activity.

## 14. Major RV Surveys and Instruments in Detail

### 14.1 HARPS (High Accuracy Radial velocity Planet Searcher)

- **Telescope:** ESO 3.6m at La Silla Observatory.
- **Precision:** ~0.8 m/s; upgraded to ~0.5 m/s with HARPS-3.
- **Status:** operating since 2003; discovered ~100+ planets including Proxima b, GJ 581 system, HD 40307.
- **Key results:** first M-dwarf planet survey; confirmed Proxima b; discovered dozens of super-Earths.

### 14.2 ESPRESSO (Echelle SPectrograph for Rocky Exoplanets and Stable Spectroscopic Observations)

- **Telescope:** VLT (4 × 8.2m UTs can be combined for light-collecting power equivalent to a 16m telescope).
- **Precision:** ~0.25 m/s; targeting ~10 cm/s.
- **Status:** operating since 2018.
- **Key results:** Proxima d (~0.26 M_⊕); candidate Earth-mass planets around M dwarfs; precise masses for TESS planets.

### 14.3 HIRES/Keck

- **Telescope:** Keck I 10m.
- **Precision:** ~1 m/s (iodine cell).
- **Status:** operating since 1994; discovered ~150+ planets including 51 Peg b confirmation, 55 Cancri system.

### 14.4 NEID

- **Telescope:** WIYN 3.5m.
- **Precision:** ~0.3 m/s.
- **Status:** operating since 2021; targeting Earth-mass planets.

### 14.5 EXPRES

- **Telescope:** Lowell Discovery 4.3m.
- **Precision:** ~0.3 m/s.
- **Status:** operating since 2019; focused on activity–RV disentangling.

### 14.6 KPF (Keck Planet Finder)

- **Telescope:** Keck II 10m.
- **Precision:** ~0.3 m/s.
- **Status:** operating since 2022; next-generation precision RV.

### 14.7 CARMENES

- **Telescope:** Calar Alto 3.5m.
- **Precision:** ~1 m/s (optical + near-IR).
- **Status:** operating since 2016; M-dwarf planet survey.

## 15. RV Planet Discoveries: Landmark Systems

### 15.1 51 Pegasi b

The first exoplanet around a Sun-like star (Mayor & Queloz 1995). M sin i ≈ 0.47 M_J, P = 4.23 d, K ≈ 55.9 m/s. The discovery earned the 2019 Nobel Prize.

### 15.2 55 Cancri system

Five planets including a Jupiter at 5.9 yr (Butler et al. 1997) and super-Earths (55 Cnc e, ~8 M_⊕, P = 0.74 d). The system demonstrates that diverse planetary systems exist.

### 15.3 GJ 876

First M-dwarf planetary system with multiple planets; first 2:1 mean-motion resonance in exoplanets (Marcy et al. 1998, 2001).

### 15.4 GJ 581

Super-Earth candidates including GJ 581 d and g in the habitable zone (Vogt et al. 2010 — later analysis CONTESTED the existence of g and d as planets; RV signals partly attributed to stellar activity).

### 15.5 HD 40307

Three super-Earths including HD 40307 g (K ↓ below 1 m/s; Mayor et al. 2009).

### 15.6 Proxima Centauri

Proxima b (M_p sin i ≈ 1.27 M_⊕, P = 11.186 d, K = 1.38 m/s; Anglada-Escudé et al. 2016); Proxima c candidate (~1.9 yr, ~5.2 m/s); Proxima d (~0.26 M_⊕, P = 5.12 d, K = 0.39 m/s; Anglada-Escudé et al. 2022).

### 15.7 TRAPPIST-1

RV + TTV masses for all seven planets; RV detects the stellar reflex motion from the planetary system.

### 15.8 LHS 1140 b

Temperate super-Earth (M sin i ≈ 7.0 M_⊕, P = 24.7 d, K ≈ 2.7 m/s; Dittmann et al. 2017).

### 15.9 K2-18 b

Sub-Neptune (M sin i ≈ 8.6 M_⊕, P = 33 d, K ≈ 3.5 m/s; Cloutier et al. 2019).

## 16. RV Data Analysis and Orbital Fitting

### 16.1 Periodogram analysis

The standard tool for detecting periodic signals in unevenly sampled RV data is the Lomb–Scargle periodogram, which computes the power spectrum of the data as a function of frequency. The false-alarm probability (FAP) is estimated by bootstrap or analytical methods; signals with FAP < 0.1% are considered significant.

### 16.2 Keplerian fitting

For a single planet, the RV curve is fit with a Keplerian model:

v_r(t) = γ + K [cos(ν(t) + ω) + e cos ω]

where γ is systemic velocity, K is semi-amplitude, e is eccentricity, ω is argument of periastron, and ν is true anomaly. For circular orbits (e ≈ 0), the model simplifies to a sinusoid.

### 16.3 Multi-planet fitting

For multi-planet systems, multiple Keplerians are fit simultaneously. Near-resonant systems show anti-correlated residuals that require N-body integration rather than independent Keplerians.

### 16.4 Gaussian-process regression

Gaussian processes (GPs) are used to model correlated noise from stellar activity. The GP kernel includes terms for rotation period, activity cycle, and granulation. GP regression can disentangle activity from planetary signals but requires careful kernel selection to avoid absorbing planetary signals.

### 16.5 Detection thresholds

The detection threshold depends on:
- Number of observations N
- Time baseline T
- RV precision σ
- Stellar jitter σ_jit
- Planet signal K

A common criterion is K/σ_tot > 5–10, where σ_tot = √(σ² + σ_jit²). For Earth-mass planets around Sun-like stars (K ~ 0.1 m/s), this requires σ_tot ~ 0.02–0.05 m/s — currently achievable only for the quietest stars with the best instruments.

## 30. Radial Velocity Surveys and Planet Yield

### 30.1 Major RV surveys

- **HARPS** (ESO 3.6m, La Silla): high-precision RV survey of nearby solar-type stars; discovered 51 Peg b (Mayor & Queloz 1995), hundreds of planets. Precision ~1 m/s. [DIRECTLY OBSERVED]
- **HARPS-N** (TNG, La Palma): northern-hemisphere counterpart; precision ~1 m/s. [DIRECTLY OBSERVED]
- **ESPRESSO** (VLT, 8m): ultra-high precision ~10 cm/s; targets Earth-mass planets around Sun-like stars. [DIRECTLY OBSERVED]
- **NEID** (WIYN 3.5m): ~50 cm/s precision; precision RV survey. [DIRECTLY OBSERVED]
- **EXPRES** (LDT 4.3m): ~30 cm/s precision; extreme precision RV. [DIRECTLY OBSERVED]
- **KPF** (Keck): ~50 cm/s precision; precision RV. [DIRECTLY OBSERVED]
- **CARMENES** (Calar Alto 3.5m): two-channel spectrograph optimized for M dwarfs; precision ~1 m/s. [DIRECTLY OBSERVED]
- **MAROON-X** (Gemini North): ~1 m/s precision; M-dwarf planets. [DIRECTLY OBSERVED]
- **HPF** (HET): near-IR RV for M dwarfs; precision ~1 m/s. [DIRECTLY OBSERVED]

[ALL DIRECTLY OBSERVED]

### 30.2 Planet yield and occurrence rates

RV surveys have discovered ~1,000+ confirmed planets, predominantly giant planets at separations <5 AU. [MULTI-OBSERVATION SUPPORTED] The RV planet occurrence rate for Jupiter-mass planets within 5 AU is ~10-15% for Sun-like stars; for Neptune-mass planets ~30-50%; for super-Earths ~50-70%. The occurrence rate declines with planet mass below Neptune mass due to detection limits, though the true occurrence may be higher. [MULTI-OBSERVATION SUPPORTED]

### 30.3 The RV mass function

The RV mass function f(M) = (M_p sin i)^3 / (M_star + M_p)^2 * (1/P) * (1-e^2)^{-3/2} describes the distribution of minimum masses. [THEORETICALLY DERIVED] The observed mass function rises toward lower masses, consistent with core accretion predictions. The "brown dwarf desert" - the deficit of companions with masses 10-80 M_J at separations <5 AU - is a well-established feature of the RV mass function, though its origin remains debated (formation vs. migration vs. detection bias). [MULTI-OBSERVATION SUPPORTED]

## 31. RV Follow-up of Transit Planets

### 31.1 Mass measurement for transiting planets

RV follow-up of transiting planets measures the planet's mass (combined with the transit-derived radius gives density and composition). [DIRECTLY OBSERVED] For hot Jupiters, RV signals are large (K ~ 100-500 m/s) and easily measured. For super-Earths and sub-Neptunes, K ~ 1-10 m/s requires high-precision spectrographs. For Earth-mass planets, K ~ 0.1-1 m/s requires ESPRESSO-class instruments. [MULTI-OBSERVATION SUPPORTED]

### 31.2 The Rossiter-McLaughlin effect

During transit, the planet blocks part of the rotating stellar surface, causing an RV anomaly that reveals the spin-orbit angle lambda. [DIRECTLY OBSERVED] RM measurements show that hot Jupiters have a wide range of obliquities, from aligned (lambda ~ 0) to retrograde (lambda ~ 180), constraining migration theories. The RM effect is strongest for rapidly rotating stars and large planets; it is measurable for many hot Jupiters and some smaller planets. [MULTI-OBSERVATION SUPPORTED]

### 31.3 Atmospheric characterization via high-resolution RV

High-resolution spectrographs can detect molecular absorption in the planet's atmosphere by cross-correlating the observed spectrum with molecular templates, exploiting the planet's Doppler shift during orbit. [DIRECTLY OBSERVED] This technique has detected H2O, CO, CH4, and atomic species in several hot Jupiters; see companion treatise AA-12-195 for details. [MULTI-OBSERVATION SUPPORTED]

## 32. Summary of Expansion Additions (2026-11-24 depth-expansion pass)

This expansion added: (i) major RV survey instruments and their precisions; (ii) planet yield and occurrence rates; (iii) RV mass function and brown dwarf desert; (iv) RV follow-up of transiting planets including RM effect and atmospheric characterization. No existing content was rewritten.
## 17. Bibliography

### Reviews
- Lovis, C., & Fischer, D. 2010, "Radial Velocity Techniques for Exoplanets," in Exoplanets, arXiv:1008.3444
- Fischer, D. A., et al. 2016, PASP, 128, 066001 — extreme precision RV
- Pepe, F., et al. 2014, Nature, 513, 358 — ESPRESSO
- Wright, J. T., & Eastman, J. D. 2016, PASP, 128, 094501 — RV exoplanet handbook

### Original papers
- Campbell, B. G., Walker, G. A. H., & Yang, S. 1988, ApJ, 331, 902 — first claimed RV planet
- Latham, D. W., et al. 1989, Nature, 339, 38 — HD 114762
- Mayor, M., & Queloz, D. 1995, Nature, 378, 355 — 51 Peg b
- Marcy, G. W., & Butler, R. P. 1996, ApJ, 464, L147 — confirmation
- Butler, R. P., et al. 1997, ApJ, 474, L115 — 55 Cnc system
- Marcy, G. W., et al. 1998, ApJ, 505, L147 — GJ 876
- Mayor, M., et al. 2009, A&A, 493, 639 — HD 40307
- Vogt, S. S., et al. 2010, ApJ, 723, 954 — GJ 581 (CONTESTED)
- Anglada-Escudé, G., et al. 2016, Nature, 536, 437 — Proxima b
- Anglada-Escudé, G., et al. 2022, A&A, 657, L4 — Proxima d
- Hatzes, A. P., et al. 2003, ApJ, 594, 395 — γ Cephei b confirmation
- Pepe, F., et al. 2010, MNRAS, 402, 1828 — HARPS planet discoveries

### Instruments/missions
- ESPRESSO: ESO/VLT; NEID: WIYN; EXPRES: Lowell; KPF: Keck; HARPS: ESO 3.6m

## 18. Glossary

- **Radial velocity:** line-of-sight velocity component measured via Doppler shift.
- **Reflex motion:** the star's orbit about the star–planet barycenter.
- **Semi-amplitude K:** peak-to-systemic RV of the stellar orbit.
- **Minimum mass:** M_p sin i, the RV-derived lower bound on planet mass.
- **Stellar jitter:** intrinsic RV noise from stellar activity and oscillations.
- **Iodine cell:** absorption reference for wavelength calibration and instrumental profile.
- **Laser frequency comb:** ultra-stable wavelength calibration source.
- **Rossiter–McLaughlin effect:** anomalous RV during transit revealing spin–orbit angle.
- **Bisector span:** line-profile asymmetry diagnostic for activity.

## 19. Equation and Symbol Index

- K_* = (2πG)^{1/3}/√(1−e²) · M_p sin i · P^{−1/3} · M_*^{−2/3} — RV semi-amplitude
- v_r(t) = γ + K[cos(ν+ω) + e cos ω] — Keplerian RV curve
- Δλ/λ = v_r/c — Doppler relation
- a_* = (M_p/M_*)a — stellar orbital radius
- sin i — inclination factor (mass degeneracy)

## 20. Suggested Further Study

- Lovis & Fischer (2010) for technique review; Wright & Eastman (2016) for practical RV analysis.
- Companion treatises: AA-12-190 (Transit Photometry), AA-12-192 (Astrometry), AA-12-203 (System Architecture).
- ESPRESSO and NEID instrument papers for state-of-the-art precision.

