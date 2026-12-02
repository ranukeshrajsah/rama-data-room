---
domain_id: AA-07-100
title: Survey Astronomy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-07
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/07_OBSERVATIONAL_ASTRONOMY/survey_astronomy.md
document_type: document
last_reviewed: 2026-11-24
---

# Survey Astronomy

## Abstract

Survey astronomy is the systematic observation of large regions of the sky (or large samples of objects) to build statistical samples for scientific analysis. Unlike pointed observations of individual objects, surveys prioritize coverage, uniformity, and depth over depth-per-object, enabling population studies, discovery of rare objects, and constraints on cosmological parameters. This treatise covers the design and execution of astronomical surveys (optical, infrared, radio, X-ray, time-domain), the major surveys that have transformed astronomy (Sloan Digital Sky Survey, 2MASS, WISE, Gaia, Pan-STARRS, ATLAS, ZTF, VLA Sky Survey, ROSAT, eROSITA, Planck), the data processing pipelines and calibration challenges, the statistical methods for analyzing survey data (selection functions, completeness, Malmquist bias), and the scientific programs that surveys enable — from the large-scale structure of the universe to the demographics of exoplanets and variable stars.

## Keywords

survey astronomy, Sloan Digital Sky Survey, 2MASS, WISE, Gaia, Pan-STARRS, ZTF, VLA Sky Survey, ROSAT, eROSITA, Planck, LSST, selection function, completeness, large-scale structure

## 1. Definition and Scope

Survey astronomy is defined by its statistical approach: rather than studying individual objects in depth, surveys observe large samples uniformly to enable population-level inference. Surveys can be:

- **Imaging surveys:** map sky brightness over large areas (optical, IR, radio, X-ray).
- **Spectroscopic surveys:** measure spectra for large samples (SDSS, DESI, 4MOST, WEAVE).
- **Time-domain surveys:** repeated imaging for variability/transients (ZTF, ATLAS, TESS, LSST).
- **All-sky surveys:** cover the entire celestial sphere (2MASS, WISE, Gaia, ROSAT, eROSITA, Planck).
- **Deep pencil-beam surveys:** observe small fields to great depth (HDF, HUDF, COSMOS, GOODS).

This treatise covers the survey *methodology* — design, execution, data processing, and statistical analysis. Specific surveys are cross-referenced to their science domains; the Rubin Observatory's LSST is detailed in AA-07-098 (time-domain).

## 2. Historical Origins

Survey astronomy has ancient roots: Hipparchus's star catalogue (~129 BCE); Ptolemy's Almagest; Ulugh Beg's Zij-i-Sultani; and the systematic sky surveys of the nineteenth century (Bonner Durchmusterung, 1859–1862; Harvard College Observatory; Carte du Ciel, 1887–1966). The photographic era enabled the first large-scale surveys: the Harvard Plate Stacks (~500,000 plates), the Palomar Observatory Sky Survey (POSS, 1948–1958), and the ESO/SERC Southern Sky Survey.

The digital era transformed surveys: the Sloan Digital Sky Survey (SDSS, 2000–present) became the model for modern survey astronomy — a dedicated 2.5 m telescope, a 120-fiber spectrograph, a 120-megapixel camera, and a data archive serving the entire community. Subsequent surveys adopted this model: 2MASS (all-sky IR), WISE (all-sky mid-IR), Gaia (all-sky astrometry/photometry), Pan-STARRS (optical), VLA Sky Survey (radio), ROSAT/eROSITA (X-ray), and Planck (CMB). The Vera C. Rubin Observatory's LSST (first light ~2025) represents the current frontier: ~20 billion detections over 10 years.

## 3. Fundamental Principles

### 3.1 Survey design trade-offs

Surveys balance three competing parameters:

- **Area:** how much of the sky is covered (all-sky vs. deep fields).
- **Depth:** how faint sources can be detected (limiting magnitude, flux density).
- **Resolution:** angular resolution (seeing-limited for ground, diffraction-limited for space).

The survey speed $\Omega \times A_{eff} / t_{exp}$ (field of view × collecting area / exposure time) determines how quickly a survey covers its footprint. Wide-shallow surveys discover rare bright objects; deep-narrow surveys probe faint populations; all-sky surveys enable complete samples.

### 3.2 Selection functions and completeness

Every survey has a selection function $S(m, z, \theta, ...)$ describing the probability of detecting an object as a function of its properties. Completeness — the fraction of true sources detected — varies with magnitude, surface brightness, color, and position. Malmquist bias (flux-limited samples over-represent intrinsically luminous objects at greater distances) must be corrected for population studies.

### 3.3 Calibration and systematics

Surveys require uniform photometric calibration (zeropoints, extinction, color terms), astrometric calibration (to sub-arcsecond or better), and characterization of systematic effects (chip gaps, scattered light, detector artifacts). Modern surveys use overlapping scans, standard stars, and internal cross-calibration to achieve uniformity.

### 3.4 Data volume and pipelines

Modern surveys produce terabytes to petabytes of data per night: LSST will produce ~20 TB/night; ZTF ~1-2 TB/night; VLA Sky Survey ~1 PB total. Data pipelines perform real-time processing (image subtraction, source detection, classification) and produce alerts for follow-up. Machine learning is essential for classification and anomaly detection.

## 4. Major Surveys

### 4.1 Optical surveys

- **Sloan Digital Sky Survey (SDSS, 2000–present):** 2.5 m telescope at Apache Point; five-band ugriz imaging to r~22.5; spectroscopy of ~4 million galaxies, quasars, and stars; defined the modern survey model; DR17 is the final data release.
- **Pan-STARRS1 (PS1, 2010–2014):** 1.4 gigapixel camera; g,r,i,z,y bands; ~3/4 sky coverage; PS1/MDS and 3π surveys; discovered thousands of transients.
- **Zwicky Transient Facility (ZTF, 2018–present):** 47 deg² field; g,r,i bands; ~2-day cadence; ~1 million alerts/night; premier optical time-domain survey.
- **Vera C. Rubin Observatory/LSST (under construction, first light ~2025):** 8.4 m telescope; 3.2 gigapixel camera; ~9.6 deg² field; ~800 visits per field over 10 years; will produce ~20 TB/night and tens of billions of alerts.
- **DES (Dark Energy Survey, 2013–2019):** 4 m Blanco telescope; grizY bands; ~5000 deg²; weak lensing and supernova cosmology.
- **Euclid (ESA, launched 2023):** 1.2 m telescope; visible + near-IR imaging/spectroscopy of ~15,000 deg²; weak lensing and galaxy clustering.

### 4.2 Infrared surveys

- **2MASS (Two Micron All Sky Survey, 1997–2001):** J,H,K bands (1.2, 1.6, 2.2 μm); ~300 million sources; the standard all-sky IR reference.
- **WISE/NEOWISE (2010–present):** 3.4, 4.6, 12, 22 μm; all-sky; CatWISE2020 has ~1.9 billion sources; NEOWISE for asteroids.
- **UKIDSS, VISTA/VHS, VISTA/VIKING:** deeper near-IR surveys of selected regions.
- **Spitzer surveys:** SEIP, GOODS, SERVS, S-COSMOS (legacy IR imaging).
- **Herschel surveys:** HerMES, HerS, H-ATLAS (far-IR).

### 4.3 Radio surveys

- **VLA Sky Survey (VLASS, 2017–present):** 2-4 GHz continuum survey of the whole northern sky; ~3 epochs; ~2.5 million sources.
- **FIRST (Faint Images of the Radio Sky at Twenty-cm, 1993–2011):** 1.4 GHz; ~800,000 sources; high-resolution northern survey.
- **NVSS (NRAO VLA Sky Survey, 1998):** 1.4 GHz; ~1.8 million sources; lower resolution but complete.
- **EMU (Evolutionary Map of the Universe, ASKAP):** ~30 deg² field; will survey the southern sky at ~1 GHz.
- **LOFAR surveys:** LoTSS (120–168 MHz) and other low-frequency surveys.
- **CHIME/FRB:** all-sky FRB survey; thousands of bursts.

### 4.4 X-ray surveys

- **ROSAT All-Sky Survey (1990–1991):** 0.1–2.4 keV; ~100,000 sources; defined the X-ray sky.
- **SRG/eROSITA (2019–present):** 0.2–8 keV; ~900,000 sources; deepest all-sky X-ray survey.
- **Swift/BAT (2004–present):** 15–150 keV; ~1000 hard X-ray sources.
- **INTEGRAL/IBIS:** all-sky hard X-ray survey.

### 4.5 CMB surveys

- **COBE (1989–1993):** first CMB anisotropy detection (1992).
- **WMAP (2001–2010):** full-sky CMB maps; precision cosmology.
- **Planck (2009–2013):** definitive CMB maps; nine frequency bands; precision cosmological parameters.
- **ACT, SPT, BICEP/Keck:** ground-based CMB experiments probing smaller scales and polarization.

## 5. Mathematical Foundations

### 5.1 Survey depth and source counts

The number of sources brighter than flux S follows a power law $N(>S) \propto S^{-\alpha}$. For a uniform Euclidean universe, $\alpha = 1.5$; deviations reveal cosmological evolution or non-uniform distributions. The "log N – log S" relation is a fundamental survey diagnostic.

**Worked example:** For a survey reaching limiting magnitude m=22 in the r-band, the flux limit is

$$m = -2.5\log_{10}(F/F_0) \implies F = F_0 \times 10^{-0.4m}$$

For AB zeropoint $F_0 = 3631$ Jy, $F_{lim} = 3631 \times 10^{-8.8} \approx 5.8\times10^{-9}$ Jy = 5.8 nJy. A galaxy with absolute magnitude M=-20 at z=0.5 has apparent magnitude m ≈ M + 5log10(d_L/10pc) + K-correction ≈ -20 + 42.7 ≈ 22.7 — near the detection limit.

### 5.2 Volume and completeness

The comoving volume surveyed to redshift z is

$$V(z) = \frac{4\pi}{3}\int_0^z \frac{dV_c}{dz'}dz'$$

For a survey covering solid angle Ω, the surveyed volume is $V_{survey} = \Omega/4\pi \times V(z_{max})$. Completeness corrections account for sources missed due to selection effects.

### 5.3 Clustering statistics

Galaxy surveys measure large-scale structure via the two-point correlation function $\xi(r)$ or its Fourier transform, the power spectrum $P(k)$. The BAO (baryon acoustic oscillation) feature at ~150 Mpc provides a standard ruler for cosmology.

## 6. Scientific Programs

Surveys enable:

- **Cosmology:** baryon acoustic oscillations (SDSS, DESI), weak lensing (DES, Euclid, LSST), supernova cosmology (DES, LSST), CMB (Planck, ACT, SPT). [DIRECTLY OBSERVED]
- **Galaxy evolution:** demographics of galaxies across cosmic time; star formation histories; AGN populations; environmental effects. [DIRECTLY OBSERVED]
- **Stellar astronomy:** Galactic structure (Gaia), stellar populations, variable stars, exoplanet demographics (Kepler, TESS, LSST). [DIRECTLY OBSERVED]
- **Time-domain:** transient discovery (ZTF, LSST), variable star catalogs, AGN variability. [DIRECTLY OBSERVED]
- **Multi-messenger:** survey alerts trigger follow-up of GW/neutrino events.

## 7. Current Research and Unsolved Problems

- **LSST preparation:** data management, real-time classification, and community access are active areas.
- **Systematics in precision cosmology:** photometric calibration, redshift errors, and selection effects limit weak lensing and BAO measurements.
- **Rare object discovery:** surveys discover new classes (ultra-diffuse galaxies, changing-look AGN, fast transients).
- **Data deluge:** the volume of survey data exceeds human analysis capacity; machine learning and citizen science are essential.
- **Unsolved:** the nature of dark matter and dark energy; the physics of galaxy quenching; the demographics of compact objects; the origin of fast radio bursts.

## 8. Interdisciplinary Relationships

Survey astronomy intersects statistics (selection functions, clustering), computer science (data pipelines, machine learning), cosmology (large-scale structure), and all astronomical domains (each survey serves multiple science cases). It is the foundation of modern "big data" astronomy.

## 9. Future Directions

- **LSST/Rubin:** will dominate optical surveys for a decade.
- **DESI, 4MOST, WEAVE:** next-generation spectroscopic surveys for BAO and galaxy evolution.
- **Euclid, Roman:** space-based imaging surveys for weak lensing and dark energy.
- **SKA surveys:** radio continuum and spectral-line surveys.
- **LSST + Rubin + Roman + Euclid:** combined multi-wavelength surveys.

## Extended Coverage (depth-expansion pass)

### 11. Survey Design and Methodology

#### 11.1 Survey footprint and tiling

A survey's footprint is defined by its sky coverage (in deg² or fraction of sky), Galactic latitude range (to avoid extinction and stellar confusion), and observing constraints (declination limits, moon avoidance, weather). Tiling divides the footprint into pointings optimized for: uniform depth (equal exposure time per pointing), efficient overlap (dithering pattern to fill gaps between detectors), and minimal redundancy (overlapping pointings for calibration and cosmic-ray rejection). Modern surveys use sophisticated tiling algorithms (e.g., the 'tiler' for DES, the 'rubin/lsst' survey strategy optimizer) to maximize science return given fixed observing time.

#### 11.2 Depth vs area trade-off

Survey design balances depth (limiting magnitude) vs area (sky coverage): deeper surveys detect fainter objects but cover less sky; wider surveys cover more sky but detect only brighter objects. The optimal balance depends on the science goals: for rare objects (e.g., high-redshift quasars, strong lenses), wide-area shallow surveys are preferred; for statistical samples (e.g., galaxy evolution, weak lensing), deeper surveys are needed. Modern surveys often have multiple components: wide-area shallow (e.g., SDSS main galaxy sample) + deep fields (e.g., SDSS Stripe 82, DES deep fields) + targeted programs.

#### 11.3 Cadence and time-domain strategy

Time-domain surveys require specific cadences: fast cadence (minutes to hours) for transients (supernovae, tidal disruption events, fast radio bursts, stellar flares); moderate cadence (days) for variable stars, eclipsing binaries, and exoplanet transits; slow cadence (months to years) for proper motions, parallax, and slow variables. Modern surveys (e.g., LSST, ZTF, ATLAS, TESS) have optimized cadence strategies to balance multiple science goals. LSST's 'baseline' strategy visits each field ~800 times over 10 years in ugrizy filters, with ~2 visits per night in different filters — optimized for both static and time-domain science.

#### 11.4 Filter systems and photometric calibration

Survey filters are defined to optimize for specific science goals: broad bands (ugrizy) for photometric redshifts and spectral energy distribution fitting; narrow bands (e.g., J-PAS 56 narrow bands, S-PLUS 12 bands) for improved photometric redshifts and emission-line detection; medium bands (e.g., HSC's 'medium' bands) for balancing resolution and throughput. Photometric calibration requires: standard stars observed regularly, 'ubercalibration' techniques that solve for per-exposure zeropoints across overlapping fields, and careful color-term corrections. Modern surveys achieve ~1% photometric precision (relative) and ~0.5–1% absolute zeropoint accuracy.

### 12. Major Surveys in Detail

#### 12.1 Optical imaging surveys

- **SDSS (Sloan Digital Sky Survey; Apache Point, New Mexico):** 2.5 m telescope, 30 CCD mosaic camera, ugriz filters, ~14,000 deg² to r~22.5 (imaging) + spectroscopy to r~17.7 (galaxies) and r~19 (quasars). Data releases: DR1 (2003) through DR17 (2020) — ~5 million spectra, ~1 billion photometric objects. The definitive optical survey of the northern sky.
- **Pan-STARRS1 (PS1; Haleakala, Hawaii):** 1.8 m telescope, 1.4 gigapixel camera, grizy filters, ~30,000 deg² to r~23 (3π steradians). Data release: DR2 (2020) — ~3 billion objects. The deepest wide-area optical survey before LSST.
- **DES (Dark Energy Survey; Blanco 4 m, Chile):** 570 Mpix DECam, grizY filters, ~5000 deg² to i~24. Data releases: Y1 (2018), Y3 (2021) — used for weak-lensing and galaxy-clustering cosmology, discovered ~10,000 strong lenses.
- **HSC/SSP (Hyper Suprime-Cam Subaru Strategic Program; Subaru 8.2 m, Hawaii):** 870 Mpix camera, grizy filters, ~300 deg² deep (i~26) + ~1400 deg² wide (i~25). Used for: weak lensing, high-redshift galaxies, strong lenses, and the first HSC weak-lensing cosmology results.
- **KiDS (Kilo-Degree Survey; VLT Survey Telescope, Chile):** 268 Mpix OmegaCAM, ugri filters, ~1350 deg² to r~25. Used for: weak lensing and galaxy evolution.
- **J-PAS (Javalambre Physics of the Accelerating Universe Survey; Tersenghi 2.55 m, Spain):** 56 narrow-band filters (400–900 nm) + 5 broad bands, ~8500 deg² to r~23.5. Used for: photometric redshifts with σ_z/(1+z) ~ 0.003 (the best photometric redshifts), emission-line galaxies, and cosmology.
- **S-PLUS (Southern Photometric Local Universe Survey; CTIO, Chile):** 12 filters (7 narrow + 5 broad), ~9300 deg² to r~21. Used for: nearby galaxy evolution, star formation, and photometric redshifts.
- **LSST (Vera C. Rubin Observatory; Chile):** 8.4 m telescope, 3.2 gigapixel camera, ugrizy filters, ~18,000 deg² to r~27.5 over 10 years. First light ~2025; will produce ~20 billion objects and ~10 million transient alerts per night — the largest astronomical survey ever.
- **Euclid (ESA; space):** 1.2 m telescope, VIS (optical, 550–900 nm) + NISP (near-IR, 1.1–2.0 μm), ~15,000 deg² to H~24 (NISP) and VIS~24.5. Launched 2023; will produce weak-lensing and galaxy-clustering cosmology + slitless spectroscopy of ~50 million galaxies.
- **Roman (NASA; space):** 2.4 m telescope, WFI (wide-field imager, 0.48–2.3 μm) + coronagraph, ~2000 deg² high-latitude survey to H~26 + slitless grism spectroscopy. Launch ~2027; will produce weak-lensing cosmology + exoplanet microlensing + slitless spectroscopy.

#### 12.2 Near-IR surveys

- **2MASS (Two Micron All Sky Survey; 1997–2001):** 1.3 m telescopes (CTIO + Mt. Hopkins), JHK_s filters, all-sky to J~15.8, H~15.1, K_s~14.3. ~471 million sources — the definitive near-IR all-sky survey.
- **UKIDSS (UKIRT Infrared Deep Sky Survey; UKIRT 3.8 m, Hawaii):** ZYJHK filters + narrow bands, ~7500 deg² to K~18–21 (depending on sub-survey). Used for: high-redshift galaxies, brown dwarfs, and Galactic structure.
- **VHS/VIKING/UltraVISTA (VISTA 4.1 m, Chile):** YJHK_s filters, ~20,000 deg² (VHS) to K~20–22 (VIKING/UltraVISTA). Used for: southern-sky near-IR coverage, high-redshift galaxies, and brown dwarfs.
- **WISE/NEOWISE (NASA; space):** 4 bands (3.4, 4.6, 12, 22 μm), all-sky to W1~16.5, W2~15.5, W3~11.2, W4~8.0. ~747 million sources — the definitive mid-IR all-sky survey; NEOWISE continues for time-domain observations.
- **Spitzer surveys (NASA; space, 2003–2020):** IRAC (3.6–8.0 μm) + MIPS (24–160 μm), various deep fields (e.g., GOODS, SERVS, SWIRE). Used for: high-redshift galaxies, AGN, and protoplanetary disks.
- **Herschel surveys (ESA; space, 2009–2013):** PACS (70–160 μm) + SPIRE (250–500 μm), various surveys (e.g., HerMES, HerS, ATLAS). Used for: far-IR galaxies, star formation, and the cosmic infrared background.

#### 12.3 Radio surveys

- **NVSS (NRAO VLA Sky Survey; VLA):** 1.4 GHz, all-sky (δ > −40°), ~2.5 arcsec resolution, ~350 μJy rms. ~1.8 million sources — the definitive northern-sky radio survey.
- **FIRST (Faint Images of the Radio Sky at Twenty-cm; VLA):** 1.4 GHz, ~10,000 deg², ~5 arcsec resolution, ~1 mJy rms. ~1 million sources — used for: AGN, star-forming galaxies, and radio-loud quasars.
- **VLASS (VLA Sky Survey; VLA):** 2–4 GHz, all-sky (δ > −40°), ~2.5 arcsec resolution, ~120 μJy rms. Three epochs (2017–2024) — time-domain radio survey.
- **TGSS (TIFR GMRT Sky Survey; GMRT, India):** 150 MHz, all-sky, ~25 arcsec resolution, ~5 mJy rms. ~600,000 sources — low-frequency radio survey.
- **LoTSS (LOFAR Two-metre Sky Survey; LOFAR):** 120–168 MHz, ~5700 deg² (DR2), ~6 arcsec resolution, ~100 μJy rms. Used for: radio galaxies, AGN, and star-forming galaxies.
- **RACS (Rapid ASKAP Continuum Survey; ASKAP):** 0.7–1.8 GHz, all-sky, ~10 arcsec resolution, ~250 μJy rms. ~2.1 million sources — the fastest radio survey ever.
- **EMU (Evolutionary Map of the Universe; ASKAP):** 0.7–1.8 GHz, ~30,000 deg², ~10 arcsec resolution, ~25 μJy rms. ~70 million sources expected — the deepest wide-area radio survey.
- **MIGHTEE (MeerKAT International GHz Tiered Extragalactic Exploration; MeerKAT):** 0.9–1.7 GHz, ~20 deg² deep fields, ~2–5 arcsec resolution, ~1–5 μJy rms. Used for: faint radio sources, AGN, and star formation at high redshift.

#### 12.4 Sub-mm/mm surveys

- **Planck (ESA; space, 2009–2013):** 9 bands (30–857 GHz), all-sky, ~5 arcmin resolution at 857 GHz, ~μK sensitivity. Used for: CMB anisotropies, foregrounds (dust, synchrotron, free-free), and the cosmic infrared background.
- **ACT (Atacama Cosmology Telescope; Chile):** 6 m telescope, 90–220 GHz, ~2 deg² deep fields, ~1 arcmin resolution, ~μK sensitivity. Used for: CMB anisotropies, galaxy clusters (via Sunyaev–Zel'dovich effect), and the cosmic infrared background.
- **SPT (South Pole Telescope; Antarctica):** 10 m telescope, 95–220 GHz, ~2500 deg², ~1 arcmin resolution, ~μK sensitivity. Used for: CMB anisotropies, galaxy clusters (SZ), and the cosmic infrared background.
- **Herschel-ATLAS (ESA; space):** PACS+SPIRE, ~550 deg², ~12–36 arcsec resolution, ~10–30 mJy rms. ~100,000 far-IR sources — used for: dusty star-forming galaxies, AGN, and the cosmic infrared background.
- **SCUBA-2 surveys (JCMT, Hawaii):** 850 μm + 450 μm, various fields (e.g., S2CLS, CLS), ~14 arcsec resolution, ~1–3 mJy rms. Used for: sub-mm galaxies, star formation, and the cosmic infrared background.

#### 12.5 X-ray surveys

- **ROSAT All-Sky Survey (1990–1991):** 0.1–2.4 keV, all-sky, ~25 arcsec resolution, ~10⁻¹³ erg s⁻¹ cm⁻² (0.5–2 keV). ~100,000 sources — the first all-sky X-ray survey.
- **eROSITA (SRG/eROSITA; space, 2019–):** 0.2–10 keV, all-sky (first scan complete 2020), ~15–30 arcsec resolution, ~10⁻¹⁴ erg s⁻¹ cm⁻² (0.5–2 keV). ~3 million sources expected — the deepest all-sky X-ray survey.
- **Chandra Deep Fields (CDF-N, CDF-S):** 2 Ms + 7 Ms exposures, ~0.5 arcsec resolution, ~10⁻¹⁷ erg s⁻¹ cm⁻² (0.5–2 keV). ~700 + ~1000 sources — the deepest X-ray surveys, probing AGN and star formation at high redshift.
- **XMM-Newton serendipitous survey:** Slew + pointed observations, ~6 arcsec resolution, ~10⁻¹⁵ erg s⁻¹ cm⁻². ~600,000 sources — the largest X-ray source catalog.

#### 12.6 UV surveys

- **GALEX (Galaxy Evolution Explorer; NASA, space, 2003–2013):** FUV (152 nm) + NUV (230 nm), all-sky (AIS) + deep fields (MIS, DIS), ~5 arcsec resolution, ~20–25 mag. ~200 million sources — the definitive UV all-sky survey.
- **Swift/UVOT:** Targeted UV-optical observations of GRBs, SNe, and AGN — not a survey but provides UV photometry for transients.

#### 12.7 Time-domain surveys

- **ZTF (Zwicky Transient Facility; Palomar 48 inch):** 47 deg² FOV, g/r/i filters, 3-day cadence, ~20.5 mag. ~1 million transient alerts per night — the fastest optical time-domain survey.
- **ATLAS (Asteroid Terrestrial-impact Last Alert System; Haleakala + Siding Spring):** 2×0.5 m telescopes, c/o filters, ~1 day cadence, ~19.5 mag, all-sky. ~10,000 alerts per night — optimized for near-Earth asteroid detection and supernova discovery.
- **ASAS-SN (All-Sky Automated Survey for Supernovae; Las Cumbres + other):** V/g filters, ~1 day cadence, ~17 mag, all-sky. ~1000 supernovae per year — the most prolific supernova discovery survey.
- **Pan-STARRS1 (PS1):** 3-day cadence in g/r/i/z/y, ~19.5–23 mag — provides time-domain coverage of the northern sky.
- **Gaia:** ~80-epoch all-sky photometry over 10 years, G~20.7 — provides time-domain coverage for ~1.8 billion sources (variables, transients, solar-system objects).
- **TESS (Transiting Exoplanet Survey Satellite; NASA, space):** 24°×96° FOV, ~30-min cadence (2-min for targets), ~13 mag (full frame) / ~16 mag (targeted). ~400 million light curves — the definitive exoplanet transit survey.
- **Kepler/K2 (NASA, space):** 105 deg² FOV, ~30-min cadence, ~19 mag. ~200,000 stars with ~4 years of continuous photometry — the definitive transit + asteroseismology survey.
- **LSST/Rubin:** ~800 visits per field over 10 years in ugrizy, ~24.5 mag single-visit, ~27.5 mag coadded — will produce ~10 million transient alerts per night, the largest time-domain survey ever.

### 13. Survey Data Products and Archives

Modern surveys produce enormous data volumes: SDSS DR17 has ~150 TB of imaging + spectroscopy; Gaia DR3 has ~2 PB of raw data + ~500 GB of catalogs; LSST will produce ~60 PB over 10 years. Data are processed by dedicated pipelines (e.g., the LSST Science Pipelines, the SDSS Photo pipeline, the Gaia DPAC) and archived in public databases (e.g., SDSS SkyServer, Gaia Archive, NOIRLab Astro Data Archive, Rubin Data Preview). Data products include: calibrated images, catalogs (positions, photometry, astrometry), spectra, light curves, and derived quantities (photometric redshifts, stellar parameters, galaxy morphologies). Machine-learning classification (e.g., for stars vs galaxies, quasar identification, transient classification) is increasingly integrated into survey pipelines.

### 14. Survey Science Programs

Major survey science programs include: galaxy evolution and large-scale structure (weak lensing, galaxy clustering, baryon acoustic oscillations); dark energy and cosmology (Type Ia supernovae, cluster counts, CMB); galaxy formation and evolution (stellar populations, star formation histories, chemical enrichment); black holes and AGN (luminosity functions, accretion history); stars and stellar populations (Milky Way structure, stellar streams, exoplanets); solar-system objects (asteroids, comets, Kuiper Belt objects); and time-domain astronomy (transients, variables, exoplanet transits). Surveys have produced: the largest galaxy catalogs (SDSS, DES, HSC, LSST), the most precise cosmological parameters (Planck, DES, KiDS, HSC weak lensing), the discovery of thousands of exoplanets (Kepler, TESS), the mapping of the Milky Way's structure (Gaia, 2MASS, WISE), and the discovery of tens of thousands of transients (ZTF, ATLAS, ASAS-SN).

### 15. Systematics and Calibration Challenges

Survey systematics are the dominant uncertainty for precision cosmology and astrophysics: photometric zeropoint errors (even ~1% can bias weak-lensing shear and photometric redshifts); astrometric distortions (must be <~10 mas for weak lensing); seeing variations (affect source detection and photometry); blending and deblending errors (in crowded fields); and calibration transfer across the survey footprint. Modern surveys invest heavily in calibration: repeated observations of standard-star fields, 'ubercalibration' algorithms, and end-to-end simulations (e.g., the LSST DESC simulations, the DES Y3 weak-lensing analysis). The key challenge is achieving sub-percent systematic control across ~10⁴–10⁵ deg² — a factor of ~10–100 better than current surveys.

### 16. Future Surveys and Directions

Future surveys include: LSST/Rubin (first light ~2025, 10-year survey), Euclid (operating, 6-year survey), Roman (launch ~2027, 5-year survey), SKA (construction, ~2030 first light, ~50% sky coverage at radio wavelengths), ngVLA (construction, ~2030 first light), and the proposed space missions (e.g., LISA for gravitational waves, Habitable Worlds Observatory for exoplanet imaging). The key trends are: larger etendue (survey speed), deeper imaging, wider wavelength coverage (from radio to gamma-ray), and better time-domain cadence. Machine learning is increasingly used for: source detection and classification, photometric redshifts, transient classification, and anomaly detection. Surveys remain the primary discovery engine of astronomy — they provide the statistical samples needed for precision cosmology, galaxy evolution, and the census of celestial objects — and their scale and precision continue to improve by orders of magnitude with each generation.

### 17. Survey Data Products and Analysis

#### 17.1 Image processing pipelines

Survey images are processed by dedicated pipelines that: calibrate (bias, dark, flat-field), astrometrically solve (positions), photometrically calibrate (zeropoints, color terms), detect sources (source extraction), measure photometry (aperture, PSF, or model fitting), deblend (separate overlapping sources), and classify (stars vs galaxies, quasars, etc.). Examples: the SDSS Photo pipeline, the DES pipeline, the HSC pipeline, the LSST Science Pipelines, the Pan-STARRS pipeline, and the Gaia DPAC. These pipelines produce: calibrated images, source catalogs, and derived quantities (photometric redshifts, stellar parameters, galaxy morphologies).

#### 17.2 Catalogs and databases

Survey catalogs are stored in public databases: SDSS SkyServer, DES data portal, HSC data archive, Pan-STARRS data archive, Gaia Archive, NOIRLab Astro Data Archive, and the Rubin Data Preview. Catalogs include: positions (RA, Dec), photometry (magnitudes in multiple bands), astrometry (parallax, proper motion), spectroscopy (redshifts, spectral classifications), and derived quantities (photometric redshifts, stellar parameters, galaxy morphologies). Modern catalogs are queryable via SQL (e.g., SDSS CasJobs, Gaia Archive) and accessible via virtual observatory protocols (e.g., TAP, VOEvent).

#### 17.3 Machine learning in surveys

Machine learning is increasingly used for: source detection (deep-learning source finders), classification (stars vs galaxies, quasar identification, transient classification), photometric redshifts (neural-network and gradient-boosting methods), and anomaly detection (discovering unusual objects). Examples: the 'Galaxy Zoo' project (crowdsourced galaxy classification), the 'SPHEREx' machine-learning pipeline, and the 'LSST DESC' machine-learning framework. Machine learning improves survey efficiency and enables new science (e.g., discovering rare objects, classifying transients in real time).

### 18. Survey Science Highlights

#### 18.1 Cosmology

Surveys have provided the most precise cosmological parameters: Planck CMB measurements (Ω_m ~ 0.315, Ω_Λ ~ 0.685, H₀ ~ 67 km/s/Mpc), DES weak-lensing and galaxy-clustering (Ω_m ~ 0.30, σ_8 ~ 0.80), KiDS weak-lensing (Ω_m ~ 0.25, σ_8 ~ 0.75), HSC weak-lensing (Ω_m ~ 0.30, σ_8 ~ 0.78), and SDSS BOSS/eBOSS baryon acoustic oscillations (D_A, H(z)). Surveys have also discovered: dark energy (via Type Ia supernovae — Riess et al. 1998; Perlmutter et al. 1999), the accelerating universe (via supernovae + CMB + large-scale structure), and the cosmic web (via galaxy surveys).

#### 18.2 Galaxy evolution

Surveys have mapped galaxy evolution from z~0 to z~6+: SDSS, DES, HSC, and LSST have measured galaxy luminosity functions, stellar mass functions, star formation histories, and morphological evolution. Surveys have discovered: the peak of cosmic star formation at z~2, the decline of star formation at z<1, the buildup of stellar mass in galaxies, and the role of environment in galaxy evolution. Surveys have also mapped: the cosmic web (filaments, voids, clusters), galaxy clusters (via weak lensing, SZ, X-ray), and the large-scale structure of the universe.

#### 18.3 Stellar populations and Milky Way

Gaia, 2MASS, WISE, and ground-based surveys have mapped the Milky Way's structure: the Galactic disk (spiral arms, bar, warp), the stellar halo (streams, dwarf galaxies), the bulge (boxy/peanut structure), and the globular cluster system. Gaia revealed: the detailed morphology of the Galactic disk, stellar streams from disrupted satellites, the phase-space structure of the halo, and the kinematics of the bulge. Surveys have also discovered: new dwarf galaxies, stellar streams, hypervelocity stars, and the 'Gaia phase space' view of the Milky Way.

#### 18.4 Exoplanets

Kepler, K2, TESS, and ground-based surveys have discovered ~5000 exoplanets — the most productive exoplanet detection method. Surveys have revealed: the diversity of planetary systems (hot Jupiters, super-Earths, sub-Neptunes, gas giants), the occurrence rates of planets around different stellar types, and the demographics of planetary systems (orbital periods, eccentricities, multiplicities). Surveys have also enabled: transit spectroscopy (measuring exoplanet atmospheres), asteroseismology (measuring stellar properties), and the search for habitable worlds.

#### 18.5 Transients

ZTF, ATLAS, ASAS-SN, Pan-STARRS, Gaia, and TESS have discovered ~100,000 transients — including supernovae, tidal disruption events, fast radio bursts, gamma-ray bursts, novae, dwarf novae, stellar flares, microlensing events, and exoplanet transits. Surveys have enabled: real-time transient classification, rapid follow-up, and the discovery of new classes of transients (e.g., FBOTs, calcium-rich SNe). The Rubin Observatory will increase the transient discovery rate by ~10–100×.

### 19. Survey Limitations and Systematics

Survey limitations include: depth (limiting magnitude), area (sky coverage), cadence (time sampling), and wavelength coverage (filter set). Systematics include: photometric calibration errors, astrometric distortions, seeing variations, blending and deblending errors, and calibration transfer across the survey footprint. For precision cosmology (weak lensing, galaxy clustering), these systematics must be controlled to sub-percent levels — a major technical challenge. Surveys also suffer from: selection effects (bias toward bright, nearby, or fast events), incompleteness (missing faint or unusual objects), and contamination (misclassified objects). The key to mitigating these is: careful survey design, rigorous calibration, extensive simulations, and cross-survey validation.

### 20. Surveys in Multi-Wavelength Context

Surveys complement other observational techniques: they provide the statistical samples needed for precision cosmology, galaxy evolution, and the census of celestial objects. In multi-wavelength astronomy, surveys of: galaxies (combining optical, near-IR, mid-IR, far-IR, sub-mm, radio, X-ray, and UV surveys), stars (combining optical, near-IR, and UV surveys), solar-system objects (combining optical, near-IR, and radio surveys), and transients (combining optical, near-IR, X-ray, UV, radio, and gamma-ray surveys) provide the most complete picture of celestial objects. Surveys are also essential for: measuring the Hubble constant (via standard candles — Type Ia supernovae — and standard sirens — gravitational-wave events with EM counterparts), testing general relativity (via strong-lensing surveys), and searching for biosignatures (via atmospheric spectroscopy of exoplanets). The combination of surveys with other techniques (spectroscopy, astrometry, polarimetry, interferometry) provides the most complete picture of celestial objects.
## 10. Bibliography

*Books:* Ivezic et al., *Statistics, Data Mining, and Machine Learning in Astronomy*; LSST Science Book.

*Reviews:* ARAA articles on surveys; SDSS overview (York et al. 2000, AJ 120, 1579); Gaia overview (Gaia Collaboration 2016, A&A 595, A1); LSST overview (Ivezić et al. 2019, ApJ 876, 154); 2MASS (Skrutskie et al. 2006, AJ 131, 1163); WISE (Wright et al. 2010, AJ 140, 1868); Planck (Planck Collaboration 2016, A&A 594, A1).

*Original papers:* SDSS DR17 (Abdurro'uf et al. 2022, ApJS 259, 35); Gaia DR3 (Gaia Collaboration 2023, A&A 674, A1); DES Y3 cosmology (DES Collaboration 2022, PRD 105, 023520); eROSITA all-sky (Predehl et al. 2021, A&A 647, A1); VLASS (Lacy et al. 2020, PASP 132, 035001).

*Catalogues:* SDSS DR17; Gaia DR3; 2MASS; AllWISE/CatWISE2020; Pan-STARRS1; ZTF; VLASS; eROSITA; Planck.

## 11. Glossary

- **Survey:** systematic observation of large sky area or sample.
- **Selection function:** probability of detecting an object given its properties.
- **Completeness:** fraction of true sources detected.
- **Malmquist bias:** flux-limited samples over-represent luminous objects.
- **BAO:** baryon acoustic oscillations; standard ruler for cosmology.
- **Weak lensing:** distortion of galaxy shapes by foreground mass.
- **Log N – log S:** source counts vs. flux relation.
- **LSST:** Legacy Survey of Space and Time; Rubin Observatory's survey.
- **DESI:** Dark Energy Spectroscopic Instrument.
- **Alert broker:** system distributing and classifying survey alerts.

## 12. Equation and Symbol Index

- $N(>S) \propto S^{-\alpha}$ — source counts.
- $m = -2.5\log_{10}(F/F_0)$ — magnitude–flux.
- $V(z) = \frac{4\pi}{3}\int_0^z (dV_c/dz')dz'$ — comoving volume.
- $\xi(r)$, $P(k)$ — correlation function and power spectrum.

