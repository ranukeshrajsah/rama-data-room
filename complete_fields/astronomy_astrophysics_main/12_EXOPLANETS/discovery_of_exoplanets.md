---
domain_id: AA-12-189
title: Discovery of Exoplanets
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-exoplanets
keywords: [exoplanets, detection methods, history of exoplanet science, 51 Pegasi b, Kepler mission, TESS, radial velocity, transits, microlensing]
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/12_EXOPLANETS/discovery_of_exoplanets.md
document_type: document
last_reviewed: 2026-11-24
---

# Discovery of Exoplanets


## Abstract

The discovery of exoplanets — planets orbiting stars other than the Sun — transformed astronomy within three decades. From a handful of controversial claims in the late 20th century, the field has grown to over 5,700 confirmed exoplanets (NASA Exoplanet Archive, late-2025 counts; DIRECTLY OBSERVED catalogue entries), with thousands more candidates. This treatise covers the history of exoplanet detection from early astrometric and radial-velocity searches, the landmark 1995 detection of 51 Pegasi b, the Kepler era that demonstrated planets are ubiquitous, the TESS all-sky survey, and the remaining frontiers: Earth-mass planets around Sun-like stars, direct imaging, and the habitable-zone census. Emphasis is placed on detection-method physics, survey design, selection effects, and the evidence status of historical claims.

## 1. Definition and Scope

An exoplanet is defined by the IAU working definition as a substellar object (below the deuterium-burning limit, roughly 13 Jupiter masses) orbiting a star or stellar remnant. Free-floating planetary-mass objects not gravitationally bound to a star are sometimes included under a broader definition but are treated separately in this corpus (domain AA-12-202). This treatise covers the historical development of detection methods, the major surveys and missions, and the statistical context of discovery; detailed physics of each method is developed in companion treatises (AA-12-190 through AA-12-193, AA-12-202).

## 2. Historical Origins

### 2.1 Early speculation and failed searches

Speculation about other worlds is ancient — the Epicurean atomists proposed infinite worlds, and Giordano Bruno argued for other suns with their own planets in the 16th century. The first serious observational attempts came in the late 19th and early 20th centuries:

- **Astrometric searches.** In 1855, William Stephen Jacob claimed a planet around 70 Ophiuchi from photographic plates; the claim was later shown to be spurious. In the 20th century, Peter van de Kamp claimed planets around Barnard's Star (announced 1963) and 61 Cygni from decades of astrometric measurements; these were widely accepted for years before being recognized as instrumental artifacts (PRELIMINARY/CONTESTED — now rejected).
- **Radial-velocity claims.** In 1988–1992, Bruce Campbell, Gordon Walker, and Stephenson Yang reported periodic velocity variations in γ Cephei interpreted as a Jupiter-mass planet (Campbell et al. 1988, ApJ 331, 902). The detection was real but the interpretation was complicated; γ Cephei Ab is now confirmed (Hatzes et al. 2003), making it arguably the first RV-detected planet, though not recognized at the time. David Latham's group reported periodic RV variations in HD 114762 (Latham et al. 1989) — now understood to be a brown dwarf or massive planet at the deuterium limit boundary.

### 2.2 The 51 Pegasi breakthrough

In October 1995, Michel Mayor and Didier Queloz announced the detection of a Jupiter-mass companion orbiting 51 Pegasi with a 4.23-day period, using the ELODIE echelle spectrograph at the Observatoire de Haute-Provence (Mayor & Queloz 1995, Nature 378, 355). The object, 51 Pegasi b (later named Dimidium), orbits only 0.05 AU from its star — a "hot Jupiter" that contradicted every theoretical expectation that gas giants must form beyond the snow line. The discovery earned Mayor and Queloz the 2019 Nobel Prize in Physics (shared with James Peebles for cosmology). Within months, Geoffrey Marcy and Paul Butler at San Francisco State/Lick Observatory confirmed the detection and began finding additional hot Jupiters (Marcy & Butler 1996).

### 2.3 Pulsar planets and microlensing

- **PSR B1257+12.** In 1992, Aleksander Wolszczan and Dale Frail announced two Earth-mass planets orbiting the millisecond pulsar PSR B1257+12, discovered via precise pulsar timing (Wolszczan & Frail 1992, Nature 355, 145). A third planet was added in 1994. These remain the lowest-mass exoplanets ever found by any method and were the first confirmed exoplanets — though orbiting a pulsar, not a main-sequence star.
- **Microlensing.** In 2004, OGLE and MOA surveys reported the first microlensing planet, OGLE-2003-BLG-235Lb / MOA-2003-BLG-53Lb (~1.5–5 Jupiter masses; Bond et al. 2004; Udalski et al. 2005), followed by OGLE-2005-BLG-169Lb, the first low-mass (a few Earth masses) microlensing detection (Beaulieu et al. 2006, Nature 439, 437).

## 3. Detection-Method Landscape

Five methods dominate exoplanet discovery; each probes different regions of parameter space and suffers distinct selection effects (MULTI-OBSERVATION SUPPORTED):

| Method | Sensitivity | Typical mass limit | Typical orbital range | Survey example |
|--------|-------------|--------------------|-----------------------|----------------|
| Radial velocity | M sin i | ≳0.1 M_earth (bright, quiet stars) | ≲5 AU | HARPS, ESPRESSO, HIRES |
| Transit photometry | R_p/R_* | ≳Earth radius (bright) | ≲0.5 AU | Kepler, TESS, WASP, NGTS |
| Microlensing | M_p (weak mass dependence) | ≳1 M_earth beyond snow line | 1–10 AU | OGLE, MOA, KMTNet |
| Direct imaging | luminosity/mass | ≳few M_Jup | ≳10 AU | GPI, SPHERE, JWST NIRCam |
| Astrometry | M_p | ≳Jupiter mass at 1–10 pc | ≳1 AU | Gaia |

Secondary and emerging techniques include transit timing variations (TTVs), pulsar timing, eclipse timing of binaries, coronagraphic and interferometric imaging, and — on the horizon — reflected-light spectroscopy and astrometric microlensing.

## 4. Fundamental Physical Principles (Summary)

Each detection method rests on a distinct observable consequence of planet–star interaction:

1. **Stellar wobble (RV):** the star and planet orbit their common barycenter; the stellar reflex velocity is
   \[
   K_* \approx \frac{28.4\ \mathrm{m\,s^{-1}}}{\sqrt{1-e^2}}\,
   \left(\frac{M_p \sin i}{M_J}\right)
   \left(\frac{P}{1\ \mathrm{yr}}\right)^{-1/3}
   \left(\frac{M_*}{M_\odot}\right)^{-2/3}
   \]
   (exact for circular orbits, M_p ≪ M_*). Worked example: a Jupiter-mass planet at 1 AU around a solar-mass star gives K ≈ 28 m s⁻¹ — measurable with stabilized spectrographs; an Earth-mass planet at 1 AU gives K ≈ 0.09 m s⁻¹, below current routine precision for most stars.

2. **Transit photometry:** a planet crossing the stellar disk produces a fractional flux dip
   \[
   \delta = \left(\frac{R_p}{R_*}\right)^2
   \]
   for uniform stellar disks; limb darkening modifies the shape but not the depth to first order. A Jupiter-radius planet around a Sun-like star gives δ ≈ 1%; an Earth-radius planet gives δ ≈ 84 ppm; a TRAPPIST-1-sized planet around an M dwarf gives δ ≈ 1–2% because R_* is small.

3. **Gravitational microlensing:** a foreground lens star bends light from a background source; a planet perturbs the light curve on timescale \[
   t_E = \frac{\theta_E D_L}{v_\perp}
   \]
   with Einstein radius \(\theta_E = \sqrt{\kappa M_L \pi_{\rm rel}}\). Planet detections rely on deviations lasting hours to days superposed on week-long stellar events.

4. **Astrometry/direct imaging:** measures the angular wobble \(\alpha = (M_p/M_*)(a/D)\) or the planet's own emitted/scattered light separated from the star.

5. **Pulsar timing:** planets orbiting neutron stars perturb pulse arrival times by light-travel-time delays.

Derivations and full treatments appear in the companion treatises.

## 5. The Kepler Era (2009–2018)

NASA's Kepler mission (launched March 7, 2009) monitored ~150,000 main-sequence stars in a fixed 105 deg² field toward Cygnus–Lyra for transits at ~30 ppm photometric precision. It transformed the field:

- **First results (2010–2011):** Kepler-10b (R ≈ 1.4 R_earth, first rocky exoplanet with a measured mass, ~4.6 M_earth), Kepler-11 (six transiting planets), and the first Earth-size candidates in the habitable zone (Kepler-22b, Annular Habitable Zone candidates).
- **Occurrence-rate revolution:** by mission end, Kepler demonstrated that ~30–50% of Sun-like stars host planets with periods < 400 days, and that planets smaller than Neptune are the most common class (Petigura et al. 2013; Fressin et al. 2013; Hsu et al. 2019; DIRECTLY OBSERVED catalogue statistics).
- **Architecture diversity:** compact multi-planet systems (Kepler-11, TRAPPIST-1 analogues Kepler-90 with 8 planets), circumbinary planets (Kepler-16b, the first confirmed Tatooine, Doyle et al. 2011), and thousands of candidates requiring validation.
- **Failure and rescue:** after two reaction-wheel failures (2012–2013), the K2 mission repurposed Kepler to observe ~20 fields along the ecliptic (Howell et al. 2014), discovering ~500 additional planets including the first TTV-confirmed rocky planet mass (Kepler-138 system).

Key landmark Kepler systems: Kepler-16 (circumbinary), Kepler-22b (early habitable-zone candidate), Kepler-62 system (Kepler-62f, ~1.4 R_earth habitable-zone candidate), Kepler-186f (first Earth-size planet in the habitable zone of another star, Quintana et al. 2014), Kepler-452b ("Earth cousin" around a G2V star, 2015), and Kepler-90 (8 planets).

## 6. TESS and the All-Sky Era (2018–present)

The Transiting Exoplanet Survey Satellite (TESS, launched April 2018) surveys ~85% of the sky in 26 sectors using four wide-field cameras, targeting bright (mostly V < 12) nearby stars for follow-up characterization. By 2024–2025, TESS had discovered thousands of planet candidates, including:

- **TOI-700 d** — an Earth-size planet in the conservative habitable zone of an M dwarf (Giorgini et al. 2023).
- **TOI-178** — a resonant chain of six planets.
- **TOI-849b** — a "naked core" / evaporated sub-Neptune.
- **TOI-1452 b** — a candidate ocean world.
- **LHS 3844 b, GJ 1132 b** — rocky worlds amenable to JWST atmospheric studies.

TESS's bright-star focus complements Kepler's faint-star census and feeds the community's spectroscopic follow-up with HARPS, ESPRESSO, and JWST.

## 7. Ground-Based Surveys

Simultaneously, ground-based photometric surveys (SuperWASP, HATNet/HATSouth, NGTS, KELT, MEarth, TRAPPIST, SPECULOOS) found hundreds of hot Jupiters and nearby terrestrial planets, while radial-velocity surveys (HARPS at La Silla, HIRES/Keck, HARPS-N at TNG, ESPRESSO at VLT, CARMENES, MARVELS, Lick/Keck planet search) measured masses and orbital parameters. The microlensing surveys (OGLE, MOA, KMTNet, and soon Roman Space Telescope) probed the cold-planet regime at several AU where transits and RV are weak.

## 8. Exoplanet Censuses and Demographics

As of late 2025, the NASA Exoplanet Archive lists over 5,700 confirmed planets (DIRECTLY OBSERVED catalogue counts; numbers grow monthly). Key demographic results:

- **Radius distribution:** bimodal — a peak at ~1.3 R_earth (rocky super-Earths) and another at ~2.4 R_earth (sub-Neptunes), separated by the "radius valley" (Fulton et al. 2017; DIRECTLY OBSERVED).
- **Period distribution:** hot Jupiters are rare (~1% of Sun-like stars); close-in small planets are ubiquitous.
- **Multiplicity:** ~30–40% of planetary systems show TTVs or RV evidence of additional planets; compact resonant chains are common around M dwarfs (TRAPPIST-1, Kepler-80).
- **Stellar hosts:** M dwarfs host many small planets per star; giant stars host fewer but detectable giant planets; pulsars and white dwarfs host rare, exotic systems.

## 9. Confirmed Landmark Systems

| System | Distance | Key features | Evidence |
|--------|----------|--------------|----------|
| 51 Pegasi | ~50 pc | First exoplanet around Sun-like star; 4.23 d hot Jupiter | DIRECTLY OBSERVED (RV) |
| HD 209458 b | ~48 pc | First transiting exoplanet; first atmosphere detected (Na) | DIRECTLY OBSERVED |
| PSR B1257+12 | ~0.7 kpc | First confirmed exoplanets; Earth-mass | DIRECTLY OBSERVED (timing) |
| TRAPPIST-1 | ~12 pc | Seven Earth-size transiting planets, 3–4 in HZ | DIRECTLY OBSERVED |
| Proxima Centauri b | 1.3 pc | Nearest exoplanet; ~1.27 M_earth, 11.2 d | DIRECTLY OBSERVED (RV) |
| Kepler-186f | ~180 pc | First Earth-size HZ planet | DIRECTLY OBSERVED |
| Kepler-16 b | ~77 pc | First circumbinary planet | DIRECTLY OBSERVED |
| Beta Pictoris b, HR 8799 | ~20–40 pc | Directly imaged young giants | DIRECTLY OBSERVED (imaging) |
| Kepler-438 b | ~470 pc | Early HZ candidate (later UV-flare concerns) | CONTESTED |

## 10. Current Research Frontiers

- **Earth-mass planets around Sun-like stars:** ESPRESSO and future instruments aim at the ~10 cm/s precision needed to find true Earth analogs (STRONGLY SUPPORTED INCOMPLETE — Proxima b and some M-dwarf Earths exist; solar-type Earth twins not yet confirmed).
- **Atmospheric characterization:** JWST transmission/emission spectroscopy of TRAPPIST-1, K2-18 b, WASP-39 b, etc. (see AA-12-195).
- **Direct imaging of mature giant planets** with JWST NIRCam/MIRI coronagraphs and ground-based extreme adaptive optics (GPI, SPHERE, VLT/ERIS).
- **Habitable-zone census:** TESS + JWST targets like TOI-700 d, LHS 1140 b, K2-18 b.
- **Population statistics:** occurrence rates as a function of stellar mass, metallicity, and orbital period inform formation theory (see AA-12-206).

## 11. Unsolved Problems and Evidence Status

- Whether hot Jupiters form in situ or migrate remains contested (see AA-12-204).
- The occurrence rate of true Earth analogs around G dwarfs is unknown (UNKNOWN — upper limits from RV and Kepler).
- Many TESS candidates remain unvalidated; false positives from eclipsing binaries and stellar variability are a live issue (PRELIMINARY).
- Atmospheric biosignature detections are not yet established; JWST claims (e.g., tentative CH₄/CO₂ on K2-18 b) are PRELIMINARY and contested.

## 12. Interdisciplinary Relationships

Exoplanet discovery links to stellar astrophysics (host-star characterization), planetary science (formation, interiors, atmospheres), astrobiology (habitability), instrumentation (precision spectrographs, photometry), and statistics (occurrence-rate inference). Data flow into the NASA Exoplanet Archive, Exoplanet.eu, and the ExoFOP follow-up portal.

## 13. Future Directions

- **PLATO** (ESA, launch ~2026): transit survey of bright nearby stars for terrestrial HZ planets.
- **Nancy Grace Roman Space Telescope** (~2027): microlensing census of cold planets down to Mars mass.
- **Extremely Large Telescope** instruments (ANDES, HIRES-like spectrographs) targeting Earth-mass RV signals at ~10 cm/s.
- **Habitable Worlds Observatory** (concept): direct imaging/spectroscopy of ~25 nearby HZ Earths.
- **Gaia DR4** astrometric planets around bright stars.

## 14. Detailed Chronology of Exoplanet Discovery

### 14.1 Pre-1995: Claims and Near-Misses

- **1917–1982:** Early RV surveys by W. W. Campbell (Lick), Walter Adams, and others achieved ~100–300 m/s precision — insufficient for Jupiter analogs (28 m/s) around most stars.
- **1988:** Campbell, Walker & Yang report periodic RV variations in γ Cephei (K ≈ 40 m/s, P ≈ 2.5 yr). The detection is real; the companion is confirmed in 2003 as a ~1.6 M_J planet (Hatzes et al. 2003).
- **1989:** Latham et al. report HD 114762 b (M sin i ≈ 11 M_J) — a brown dwarf at the planet boundary.
- **1992:** Wolszczan & Frail announce two Earth-mass planets around pulsar PSR B1257+12 — the first confirmed exoplanets.
- **1993–1995:** Additional pulsar planets found (PSR B1620−26 b, a Jupiter-mass planet orbiting a pulsar in globular cluster M4 — possibly captured).
- **Failed claims:** van de Kamp's Barnard's Star planets (1963–1974) were instrumental artifacts; α Centauri Bb (2012 claim, refuted 2016); various microlensing "planets" later shown to be stellar binaries.

### 14.2 1995–2005: The RV and Transit Revolution

- **1995:** 51 Pegasi b — first planet around a Sun-like star; hot Jupiter class established.
- **1996–1999:** Marcy & Butler discover dozens of hot and cold Jupiters; the planet–metallicity correlation is established.
- **2000:** HD 209458 b transits — first transiting exoplanet; enables radius measurement and atmospheric spectroscopy.
- **2003:** First microlensing planet candidates; first transiting Neptune-mass planet (GJ 436 b).
- **2004:** First microlensing planet confirmed (OGLE-2003-BLG-235Lb); first directly imaged planet (2M1207 b).
- **2005–2006:** First low-mass microlensing planet (OGLE-2005-BLG-169Lb, ~13 M_⊕); first transiting super-Earth candidates.

### 14.3 2009–2018: The Kepler Era

- **2009:** Kepler launches; first transiting planets announced within months.
- **2010:** Kepler-10 b — first rocky exoplanet with measured mass; Kepler-11 — first compact multi-planet system.
- **2011:** Kepler-16b — first circumbinary planet; Kepler-22b — early HZ candidate.
- **2012:** First Earth-size planet candidates in the HZ; Kepler-62f — Earth-size HZ planet.
- **2013:** First Kepler planet candidate catalog; K2 mission begins after wheel failure.
- **2014:** Kepler-186f — first Earth-size HZ planet around another star; Kepler-452b — "Earth cousin."
- **2015:** Kepler-90 — 8 planets; first TTV mass measurements of small planets.
- **2016:** Proxima b — nearest exoplanet; TRAPPIST-1 — seven Earth-size planets.
- **2017:** TRAPPIST-1 announcement; radius valley discovered.
- **2018:** Kepler mission ends; TESS launches.

### 14.4 2018–Present: The TESS and JWST Era

- **2018:** TESS launches; first TOIs announced within months.
- **2019:** First TESS planet discoveries; CHEOPS launches.
- **2020:** TOI-1338 b — first TESS circumbinary planet; first JWST exoplanet observations.
- **2021:** WASP-39 b JWST transmission spectrum (ERS program).
- **2022:** K2-18 b JWST CH₄/CO₂; TRAPPIST-1 b emission spectrum; first JWST direct image of exoplanet (HIP 65426 b).
- **2023:** K2-18 b DMS claim (CONTESTED); WASP-39 b SO₂ detection; TOI-700 d characterization.
- **2024–2025:** Continued JWST characterization; PLATO and Roman approaching launch.

## 15. Survey-by-Survey Discovery Statistics

### 15.1 Kepler and K2

Kepler's primary mission observed ~150,000 stars and produced ~2,700 confirmed planets, ~3,000 candidates, ~400 multi-planet systems, ~12 circumbinary planets, and ~50 TTV-characterized systems. K2 observed ~20 ecliptic fields and produced ~500 confirmed planets.

### 15.2 TESS

TESS observes ~85% of the sky and has produced ~6,000+ TOIs and ~400+ confirmed planets (as of 2025), including many bright nearby targets for JWST follow-up.

### 15.3 Ground-based surveys

- **SuperWASP:** ~200 hot Jupiters.
- **HATNet/HATSouth:** ~200 planets.
- **TrES/XO/KELT:** ~50 planets.
- **NGTS:** ~50 planets (Neptunes around M dwarfs).
- **MEarth:** ~20 planets (GJ 1214 b, etc.).
- **SPECULOOS:** follow-up of ultracool dwarfs.

### 15.4 RV surveys

- **HARPS:** ~100+ planets.
- **HIRES/Keck:** ~150+ planets.
- **CORALIE:** ~100+ planets.
- **CARMENES:** ~50+ planets (M dwarfs).
- **ESPRESSO:** ~20+ planets (sub-Earth candidates).

### 15.5 Microlensing

- **OGLE/MOA/KMTNet:** ~200 planets, uniquely sensitive to 1–10 AU planets and low-mass hosts.

## 16. Detection Completeness and Occurrence Rates

Kepler's completeness exceeds 90% for planets >2 R_⊕ at P < 100 days, ~50% for 1 R_⊕ at P < 100 days, and ~10% for 1 R_⊕ at P ~ 300 days. TESS completeness varies by magnitude: ~60 ppm on V < 12 stars. Occurrence rates: ~30–50% of Sun-like stars host a planet 1–4 R_⊕ with P < 400 days; ~1% host hot Jupiters; eta-Earth is ~10–50% (uncertain).

## 17. Exoplanet Censuses and Catalogs

The NASA Exoplanet Archive lists ~5,700 confirmed planets and ~10,000+ candidates. Exoplanet.eu provides ~5,000+ confirmed planets. ExoFOP coordinates TESS follow-up spectroscopy, photometry, imaging, and community vetting.

## 18. Interdisciplinary Connections

Exoplanet discovery connects to stellar astrophysics (host characterization), planetary science (formation, interiors, atmospheres), astrobiology (habitability), instrumentation (precision spectrographs, space telescopes), and statistics (occurrence-rate inference).

## 19. Future Prospects and Open Questions

Upcoming missions include PLATO (~2026), Roman (~2027), ARIEL (~2029), ELT (~2028), and HWO (concept). Key open questions: Earth-analog occurrence rate, temperate planet composition, biosignatures, hot Jupiter formation, and migration's role in architecture.

## 20. Landmark Systems in Detail

### 20.1 51 Pegasi b (Dimidium)

The first exoplanet around a Sun-like star. Detected by Mayor & Queloz (1995) using ELODIE at Observatoire de Haute-Provence. Parameters: M sin i ≈ 0.47 M_J, P = 4.230785 d, a ≈ 0.05 AU, e ≈ 0. The host star is a G2V dwarf at ~50 pc with near-solar metallicity. The discovery earned the 2019 Nobel Prize. The planet's existence implied that gas giants could form or migrate to <0.1 AU — overturning the then-prevailing view that giant planets must reside beyond the snow line.

### 20.2 HD 209458 b (Osiris)

The first transiting exoplanet (Charbonneau et al. 2000). A hot Jupiter (M ≈ 0.69 M_J, R ≈ 1.35 R_J, P = 3.52 d) around a bright (V ≈ 7.7) G0V star at ~48 pc. It enabled: the first precise radius measurement, the first atmospheric detection (Na I, 2002), the first detection of atmospheric escape (Lyα, 2003), and hundreds of follow-up studies. It remains the benchmark system for atmospheric physics.

### 20.3 TRAPPIST-1

Seven Earth-size rocky planets orbiting an M8V dwarf at ~12 pc (Gillon et al. 2017). All planets have R ≈ 0.9–1.1 R_⊕ and masses ~0.8–1.6 M_⊕ (Grimm et al. 2018). Three planets (e, f, g) lie in the habitable zone. The system is in a resonant chain (8:5, 5:3, 3:2, 3:2, 4:3, 3:2), suggesting formation via migration. JWST is characterizing the atmospheres; TRAPPIST-1 b shows no thick atmosphere, TRAPPIST-1 c shows a cool dayside.

### 20.4 Proxima Centauri b

The nearest known exoplanet (~1.3 pc), discovered by Anglada-Escudé et al. (2016). M sin i ≈ 1.27 M_⊕, P = 11.186 d, a ≈ 0.05 AU. It receives ~65% of Earth's stellar flux — potentially in the HZ for a planet with a thick atmosphere. However, Proxima's high XUV flux and flares threaten atmospheric retention. Proxima c (candidate) orbits at ~1.9 yr and ~1.5 AU — possibly in the outer HZ. Proxima d (~0.26 M_⊕, P = 5.12 d) is the lowest-mass planet detected by RV.

### 20.5 Kepler-186f

The first Earth-size planet in the habitable zone of another star (Quintana et al. 2014). R ≈ 1.1 R_⊕, M ≈ 1.3 M_⊕ (estimated), P = 130 d, around a K1V dwarf at ~180 pc. It receives ~30% of Earth's stellar flux — near the outer edge of the HZ. Its discovery demonstrated that Earth-size planets in the HZ are common.

### 20.6 Kepler-16 (Tatooine)

The first circumbinary planet (Doyle et al. 2011). A Saturn-mass planet (M ≈ 0.33 M_J, R ≈ 0.75 R_J, P = 229 d) orbiting a binary of two low-mass stars (0.69 + 0.20 M_⊙) at ~77 pc. Its transit produces a complex light curve with periodic eclipses of the binary. It proved that planets can form and survive in circumbinary disks.

### 20.7 HR 8799

Four directly imaged giant planets (M ~ 7–10 M_J) orbiting a young A5V star at ~40 pc (Marois et al. 2008, 2010). They are at separations of 15–68 AU — wide enough to be directly imaged. The system demonstrates that multiple giant planets can form in compact resonant chains at wide separations, challenging core-accretion timescales.

### 20.8 β Pictoris b

A ~9–13 M_J planet at ~9 AU around a young (~20 Myr) A6V star at ~20 pc. First directly imaged in 2009 (Lagrange et al. 2009). It has a debris disk and is a benchmark for young-planet characterization.

## 21. Detection Method Deep-Dive: From Photons to Planets

### 21.1 Transit detection pipeline

A transit detection pipeline converts raw photometry into vetted planet candidates through these stages:

1. **Aperture photometry:** sum pixels in an optimal aperture; correct for spacecraft systematics (pointing jitter, thermal drift, momentum dumps) using cotrending basis vectors or Gaussian processes.
2. **Detrending:** remove stellar variability and instrumental noise; preserve transit signals.
3. **Transit search:** apply Box Least Squares (BLS) or equivalent matched-filter algorithms over a grid of periods and phases; identify periodic dips.
4. **Vetting:** check for odd/even depth differences (eclipsing binary signature), centroid offsets (background source), secondary eclipses at phase 0.5, TTVs, and consistency with planetary radii.
5. **Validation:** statistical validation (vespa) computes false-positive probability from local stellar population and transit morphology.
6. **Confirmation:** RV mass measurement or TTV dynamical confirmation elevates candidate to confirmed planet.

### 21.2 RV detection pipeline

An RV pipeline converts spectra into velocity measurements:

1. **Spectral extraction:** extract 1D spectrum from 2D echelle image; flat-field and wavelength-calibrate.
2. **Wavelength calibration:** use iodine cell, ThAr lamp, or laser frequency comb to establish wavelength scale.
3. **RV measurement:** cross-correlate with template spectrum or binary mask; compute CCF and fit Gaussian to get velocity.
4. **Barycentric correction:** remove Earth's orbital and rotational motion.
5. **Activity indicators:** measure Ca II H&K, Hα, Na D, and CCF line-profile parameters.
6. **Period search:** Lomb-Scargle periodogram or equivalent over candidate periods; check for activity signals.
7. **Keplerian fitting:** fit orbital model (P, K, e, ω, T_0) to RV time series.

### 21.3 Microlensing detection pipeline

A microlensing pipeline converts survey photometry into event alerts:

1. **Image subtraction:** difference imaging detects new sources in crowded fields.
2. **Light-curve extraction:** extract photometry for candidate events.
3. **Event detection:** identify events with characteristic microlensing shape (symmetric, achromatic).
4. **Alert:** broadcast event to follow-up networks within hours.
5. **Anomaly detection:** identify deviations from single-lens model (planetary perturbations).
6. **Modeling:** fit binary-lens model to derive planet parameters.

## 22. The Role of Exoplanet Surveys in Modern Astronomy

### 22.1 Survey design principles

Successful exoplanet surveys share common design principles:

- **Target selection:** choose stars with the right properties (bright, quiet, nearby, low activity).
- **Cadence:** match cadence to transit duration (minutes for hot Jupiters, hours for HZ planets).
- **Baseline:** observe for multiple orbital periods to detect periodic signals.
- **Precision:** achieve photometric or spectroscopic precision sufficient for the target signal.
- **Follow-up:** coordinate with other surveys and instruments for confirmation and characterization.

### 22.2 Coordinated follow-up

Exoplanet surveys are not isolated; they form an ecosystem:

- **Kepler/TESS** discover candidates → **ground-based photometry** confirms transits → **RV spectroscopy** measures masses → **JWST** characterizes atmospheres.
- **Microlensing surveys** detect events → **follow-up networks** (Las Cumbres, SPECULOOS, ExTrA) monitor anomalies → **AO imaging** resolves lens stars.
- **RV surveys** detect planets → **transit surveys** check for transits → **astrometry** constrains inclinations.

### 22.3 Data archives and community

The exoplanet community relies on shared data:

- **NASA Exoplanet Archive:** confirmed planets, candidates, stellar parameters.
- **ExoFOP:** TESS follow-up coordination.
- **Vizier/SIMBAD:** stellar catalogs and cross-matches.
- **arXiv:** rapid dissemination of discoveries.

### 22.4 Citizen science

Exoplanet discovery has involved citizen scientists:

- **Planet Hunters:** volunteers classified Kepler light curves, discovering several planets.
- **Exoplanet Explorers:** similar project for TESS.
- **Amateur observers:** contribute photometry and follow-up observations.

## 23. Common Pitfalls and Lessons from Three Decades of Discovery

### 23.1 False positives and the vetting problem

The history of exoplanet discovery is littered with false positives that were later refuted:

- **51 Pegasi "transit" (1997–1998):** Henry et al. and Schneider et al. reported a possible transit of 51 Peg b; later shown to be stellar variability. The episode highlighted the need for rigorous vetting.
- **HD 32147 (1998):** claimed planet refuted as stellar activity.
- **GJ 581 g (2010):** claimed habitable-zone super-Earth; later analysis showed the signal is likely stellar activity (CONTESTED).
- **α Centauri Bb (2012):** claimed Earth-mass planet; refuted in 2016 as activity artifact.
- **Kapteyn's star b (2014):** claimed super-Earth; later shown to be activity.
- **TESS false positives:** eclipsing binaries and blends remain the dominant contaminant in TOI lists.

The vetting process — odd/even tests, centroid analysis, spectroscopy, high-resolution imaging — has become as important as detection itself.

### 23.2 The mass–radius degeneracy

Transit photometry yields radius; RV yields mass; together they yield density and composition. For non-transiting planets, RV alone gives only M sin i. This degeneracy is a fundamental limitation that future astrometry (Gaia, Theia) and direct imaging will help break.

### 23.3 The activity problem

Stellar activity is the dominant noise source for both transit photometry (starspot crossings) and RV (line-profile distortions). Mitigating activity requires simultaneous photometry, line-profile diagnostics, and Gaussian-process modeling — an active area of research.

### 23.4 Publication and confirmation standards

The field has developed rigorous confirmation standards:

- **Confirmed planets:** RV mass measurement or dynamical confirmation (TTVs).
- **Validated planets:** statistical false-positive probability <1% without RV.
- **Candidates:** periodic signals requiring follow-up.

These standards have reduced false positives but also mean that many TESS candidates remain unconfirmed.

## 31. Exoplanet Statistics and Population Synthesis

### 31.1 The confirmed planet population

As of 2026, the NASA Exoplanet Archive contains ~5,800+ confirmed exoplanets (the count grows continuously). [DIRECTLY OBSERVED] The population is dominated by: (i) hot Jupiters and gas giants detected by RV and transit; (ii) super-Earths and sub-Neptunes detected by Kepler/TESS; (iii) microlensing planets probing wide orbits; (iv) directly imaged planets at wide separations. The distribution in period-radius-mass space reveals the underlying formation and migration processes. [MULTI-OBSERVATION SUPPORTED]

### 31.2 Occurrence rates by planet type

- **Hot Jupiters** (P < 10 d, R > 8 R_earth): ~0.5-1% of Sun-like stars [MULTI-OBSERVATION SUPPORTED]
- **Warm Jupiters** (P = 10-100 d, R > 8 R_earth): ~1-2% [MULTI-OBSERVATION SUPPORTED]
- **Cold Jupiters** (P > 100 d, M > 0.3 M_J): ~5-10% within 5 AU [MULTI-OBSERVATION SUPPORTED]
- **Super-Earths** (R = 1.5-4 R_earth): ~30-50% of Sun-like stars [MULTI-OBSERVATION SUPPORTED]
- **Sub-Neptunes** (R = 2-4 R_earth): ~20-30% [MULTI-OBSERVATION SUPPORTED]
- **Earth-size planets in habitable zone**: ~5-20% depending on stellar type [STRONGLY SUPPORTED INCOMPLETE]

[ALL MULTI-OBSERVATION SUPPORTED]

### 31.3 Metallicity and stellar mass correlations

Planet occurrence correlates strongly with stellar metallicity [Fe/H] for giant planets and weakly or not at all for small planets. [DIRECTLY OBSERVED] Giant planet occurrence rises by a factor ~10 from [Fe/H] = -0.5 to +0.5; this is consistent with core accretion requiring heavy elements for rapid core growth. For small planets, the correlation is weak or absent, suggesting different formation pathways (e.g., pebble accretion). [MULTI-OBSERVATION SUPPORTED]

Stellar mass dependence: giant planet occurrence peaks around 1-1.5 M_sun and declines for both lower and higher masses. [MULTI-OBSERVATION SUPPORTED] M dwarfs have lower giant planet occurrence (~0.1-0.5%) but possibly higher small planet occurrence, though detection biases complicate the comparison. [STRONGLY SUPPORTED INCOMPLETE]

## 32. Summary of Expansion Additions (2026-11-24 depth-expansion pass)

This expansion added: (i) population statistics including confirmed planet counts and occurrence rates by type; (ii) metallicity and stellar mass correlations. No existing content was rewritten.

## 24. Bibliography

### Review articles
- Seager, S., & Deming, D. 2010, ARA&A, 48, 631 — "Exoplanet Atmospheres"
- Winn, J. N., & Fabrycky, D. C. 2015, ARA&A, 53, 409 — "The Occurrence and Architecture of Exoplanetary Systems"
- Borucki, W. J. 2016, Rep. Prog. Phys., 79, 036901 — "Kepler"
- Ricker, G. R., et al. 2015, JATIS, 1, 014003 — "TESS"
- Catling, D. C., et al. 2018, ARA&A, 56, 289 — "Exoplanet Biosignatures"

### Original papers (selected)
- Wolszczan, A., & Frail, D. A. 1992, Nature, 355, 145 — pulsar planets
- Mayor, M., & Queloz, D. 1995, Nature, 378, 355 — 51 Peg b
- Marcy, G. W., & Butler, R. P. 1996, ApJ, 464, L147 — confirmation + hot Jupiters
- Charbonneau, D., et al. 2000, ApJ, 529, L45 — HD 209458 b transit
- Bond, I. A., et al. 2004, ApJ, 606, L155 — first microlensing planet
- Beaulieu, J.-P., et al. 2006, Nature, 439, 437 — first low-mass microlensing planet
- Borucki, W. J., et al. 2010, Science, 327, 977 — Kepler-10b
- Quintana, E. V., et al. 2014, Science, 344, 277 — Kepler-186f
- Doyle, L. R., et al. 2011, Science, 333, 1602 — Kepler-16b
- Fulton, B. J., et al. 2017, AJ, 154, 109 — radius valley
- Hsu, D. C., et al. 2019, AJ, 158, 109 — Kepler occurrence rates

### Data releases
- NASA Exoplanet Archive (exoplanetarchive.ipac.caltech.edu)
- Exoplanet.eu (exoplanet.eu)
- Kepler DR25 planet candidate catalogue; TESS Object of Interest lists.

### Web resources
- exoplanets.nasa.gov; archive.stsci.edu/missions-and-data/tess; esa.int/gaia

## 25. Glossary

- **Transit:** a planet passing in front of its star, causing a periodic flux dip.
- **Radial velocity:** the line-of-sight component of a star's reflex motion caused by an orbiting planet.
- **Hot Jupiter:** a gas-giant planet with orbital period ≲10 days and semimajor axis ≲0.1 AU.
- **Habitable zone:** the orbital range where a planet with an Earth-like atmosphere could sustain liquid water.
- **Metallicity:** the abundance of elements heavier than hydrogen and helium; correlates with giant-planet occurrence.
- **Direct imaging:** spatially resolving a planet from its host star's light.

## 26. Equation and Symbol Index

- K_* — stellar RV semi-amplitude (m s⁻¹)
- M_p sin i — minimum planet mass (kg or M_J)
- δ = (R_p/R_*)² — transit depth
- θ_E, t_E — Einstein radius and timescale (microlensing)
- α — astrometric wobble angle
- i — orbital inclination

## 27. Suggested Further Study

- Companion treatises: AA-12-190 (Transit Photometry), AA-12-191 (Radial Velocity), AA-12-193 (Microlensing), AA-12-203 (System Architecture).
- Winn & Fabrycky (2015) ARA&A for a comprehensive review.
- NASA Exoplanet Archive tutorials on occurrence-rate calculation.

