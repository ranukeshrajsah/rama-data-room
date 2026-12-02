---
title: "PHYSICS DOMAIN 31 — ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-Inst-12.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D31
department: "VII — Astrophysics and Cosmology"
domain_number: 31
domain_title: Astrophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "<this installment; cumulative updated in 00_metadata.json and continuity record>"
completion_status: "IN PROGRESS — Installment 12 (of 30 planned)"
academic_level: "Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level"
related_domains: "PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49"
experimental_requirements: "None assumed; astronomical instrumentation documented at survey level in Part 8"
primary_sources: "Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md"
secondary_sources: "Karttunen et al. [D31-B12]; Roy & Clarke [D31-B13]; Taylor, Carilli & Perley [D31-B480]; Thompson, Moran & Swenson [D31-B479]; Condon & Ransom [D31-B481]; Wilson, Rohlfs & Hüttemeister [D31-B482]"
known_limitations: "Installments 13–30 pending; Parts 9–15 incomplete"
next_installment: "PHYS-D31-Inst-13.md (Part 9 §§9.1–9.13: applications and technological implementations)"
---
# PHYSICS DOMAIN 31 — ASTROPHYSICS

```
DOCUMENT ID:            PHYS-D31
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          31
DOMAIN TITLE:           Astrophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      <this installment; cumulative updated in 00_metadata.json and continuity record>
COMPLETION STATUS:      IN PROGRESS — Installment 12 (of 30 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation, Maxwell's equations, thermodynamics and statistical mechanics, basic quantum mechanics, introductory general relativity; observational astronomy literacy assumed at survey level
PRIMARY SUBJECTS:       celestial mechanics, solar-system physics, interstellar and intergalactic media, galaxies and galaxy evolution, AGN phenomenology, cosmic rays, neutrino and multi-messenger astronomy, surveys and time-domain astronomy, astronomical measurement and instrumentation
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: vector and tensor calculus, differential equations, Fourier analysis, probability and statistics, radiative transfer at working level, celestial mechanics, special functions (spherical harmonics, Bessel, Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; astronomical instrumentation documented at survey level in Part 8
PRIMARY SOURCES:        Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Karttunen et al. [D31-B12]; Roy & Clarke [D31-B13]; Taylor, Carilli & Perley [D31-B480]; Thompson, Moran & Swenson [D31-B479]; Condon & Ransom [D31-B481]; Wilson, Rohlfs & Hüttemeister [D31-B482]
KNOWN LIMITATIONS:      Installments 13–30 pending; Parts 9–15 incomplete
NEXT INSTALLMENT:       PHYS-D31-Inst-13.md (Part 9 §§9.1–9.13: applications and technological implementations)
```

**Installment:** 12 · **Parts covered:** Part 8 §8.1–8.13 complete (experimental foundations and measurement — telescopes, detectors, spectrographs, space observatories, interferometry, multi-messenger observatories, time-domain infrastructure, calibration/systematics, archives, data products) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D31-Bnn] against `plan/BIBLIOGRAPHY.md`. Only bibliography entries without verification flags are cited in this installment.

**Conventions fixed for the treatise** (unchanged): distances in pc; M☉ = 1.9885×10³⁰ kg; L☉ = 3.828×10²⁶ W; magnitudes on the Pogson scale; flux densities in Jy; c = 2.9979×10⁸ m s⁻¹. Epistemic tags appear inline as (Level X; src: ...).

---

# PART 8 — EXPERIMENTAL FOUNDATIONS AND MEASUREMENT

## 8.1 Optical telescopes

### 8.1.1 Optical telescopes: apertures, mounts, adaptive optics, site selection

The optical telescope's fundamental parameters are **aperture** D (collecting area ∝ D², diffraction limit θ ~ 1.22λ/D) and **focal ratio** f/# (plate scale, exposure time trade-off) (Level A; src: [D31-B12]). Modern facilities: the **VLT** (4×8.2 m + 4×1.8 m, Paranal), **Gemini** (2×8.1 m), **Keck** (2×10 m, Mauna Kea), **Subaru** (8.2 m), **LBT** (2×8.4 m), and survey telescopes — **VST** (2.6 m), **PS1** (1.8 m, Pan-STARRS [D31-B293]–[D31-B295]), **Blanco/DECam** (4 m, DES [D31-B290]), **Mayall** (4 m, DESI [D31-B284]–[D31-B289]) (Level A; src: [D31-B12], [D31-B284]–[D31-B295]).

**Mounts**: equatorial (polar-aligned, sidereal tracking) vs alt-azimuth (modern, requires field de-rotation); **adaptive optics** (AO) corrects atmospheric turbulence in real time using deformable mirrors and laser guide stars — achieving near-diffraction-limited imaging (θ ~ λ/D) in the near-IR on 8–10 m telescopes, though with limited field of view and wavelength coverage (Level A; src: [D31-B12], [D31-B331], [D31-B332]). **Site selection** balances seeing (atmospheric turbulence), water vapor (IR transparency), light pollution, and infrastructure — the reason major observatories sit on Mauna Kea, Paranal, La Palma, and the Atacama (ALMA [D31-B469]) (Level A; src: [D31-B12]).

## 8.2 Detectors

### 8.2.1 Detectors: CCDs, IR arrays, photon-counting; QE, noise, dynamic range

Modern optical/IR astronomy uses (Level A; src: [D31-B12]): **CCDs** (charge-coupled devices) — the dominant optical detector, ~90% QE, linear response over ~16-bit dynamic range, read noise ~2–5 e⁻ rms; **IR arrays** (HgCdTe, InSb) for 1–5 μm, cooled to ~77 K to suppress thermal background; **EMCCDs** (electron-multiplying) and **MKIDs**/transition-edge sensors for photon-counting and time-resolution at the cost of dynamic range; **CMOS** detectors emerging for fast-cadence surveys. The key metrics — quantum efficiency QE, read noise, dark current, full-well capacity, and linearity — determine the signal-to-noise ratio S/N = S·QE·t / √(S·QE·t + N_sky + N_read²) that sets all exposure-time calculations (Level A; src: [D31-B12]).

**Worked example.** For a faint source delivering S = 1 photon/s/pixel over t = 100 s with sky background N_sky = 10 photons/s/pixel and read noise σ_r = 3 e⁻: S/N = 100/√(100 + 1000 + 9) = 100/33.3 ≈ 3.0 — the source is barely detected; doubling the exposure to 400 s gives S/N = 400/√(400+4000+9) ≈ 6.0 — the √t scaling of background-limited photometry (Level A; src: [D31-B12]; arithmetic verified; unit check: photons / √photons = √photons ~ dimensionless S/N ✓).

## 8.3 Spectrographs

### 8.3.1 Spectrographs: slit vs fiber vs echelle; resolution, throughput, calibration

Spectrographs disperse light into spectra; the design trade-offs are (Level A; src: [D31-B12], [D31-B13]): **slit spectrographs** (long-slit for extended sources, multi-slit for multiplexed faint objects); **fiber-fed** systems (thousands of fibers patrol the focal plane — SDSS/BOSS [D31-B281], [D31-B284], DESI [D31-B288]); **echelle spectrographs** (high resolution R = λ/Δλ ~ 10⁴–10⁵ via cross-dispersed orders — UVES, ESPRESSO [D31-B328], HIRES, PEPSI) for precision radial velocities and detailed abundance work. The key parameters — resolving power R, wavelength coverage, throughput, and stability (for RV precision ~1 m/s requiring <1 m/s instrumental drift) — determine the science enabled (Level A; src: [D31-B12], [D31-B328]).

## 8.4 Space observatories

### 8.4.1 Space observatories: HST, JWST, Spitzer, WISE, GALEX, Herschel, Euclid, Roman — instruments and data products

Space observatories bypass the atmosphere entirely, opening wavelength regimes inaccessible from the ground (Level A; src: [D31-B333]–[D31-B338], [D31-B303]–[D31-B308]):

- **HST** (1990–): 2.4 m, UV–NIR (115–2500 nm); WFC3, ACS, COS, STIS; the diffraction-limited workhorse for three decades [D31-B333] (note: JWST is the successor; HST entry in bibliography via [D31-B333] context — the HST Key Project [D31-B430] and HDF [D31-B444] document its science).
- **JWST** (2021–): 6.5 m segmented beryllium, 0.6–28.5 μm; NIRCam, NIRSpec, MIRI, NIRISS; the premier IR observatory for high-z galaxies, exoplanet atmospheres, and solar-system science [D31-B333], [D31-B334].
- **Spitzer** (2003–2020): 0.85 m, 3.6–160 μm; cryogenic then warm mission; the IR workhorse for nearby galaxies and exoplanets [D31-B308 context].
- **WISE/NEOWISE** (2009–): 40 cm, 3.4–22 μm all-sky; the mid-IR survey that discovered Y-dwarfs and many TNOs [D31-B304], [D31-B305].
- **GALEX** (2003–2013): 50 cm, 135–280 nm UV; the only all-sky UV survey [D31-B306].
- **Herschel** (2009–2013): 3.5 m, 55–672 μm far-IR/submm; mapped cold dust in the Galaxy and high-z galaxies [D31-B308], [D31-B309].
- **Euclid** (2023–): 1.2 m, visible + NIR; weak lensing + BAO + galaxy clustering [D31-B335], [D31-B338].
- **Roman** (planned ~2027): 2.4 m, wide-field NIR; microlensing + dark energy + exoplanets [D31-B336], [D31-B337].

The data products — calibrated images, spectra, catalogs — feed the archives of Part 8 §8.12 [D31-B501]–[D31-B508].

## 8.5 Radio interferometry

### 8.5.1 Radio interferometry: aperture synthesis, VLBI, ALMA, VLA, MeerKAT, ASKAP, LOFAR, FAST, SKA

Radio interferometry combines signals from separated antennas to synthesize the resolution of a dish as large as their separation — the Fourier-synthesis technique that made radio astronomy an imaging science (Level A; src: [D31-B21], [D31-B479], [D31-B480]):

- **VLA** (Karl G. Jansky Very Large Array): 27×25 m dishes in Y-configuration, 1–50 GHz; upgraded to EVLA [D31-B468]; the workhorse of centimeter-wave astronomy.
- **ALMA** (Atacama Large Millimeter/Submillimeter Array): 66×12 m + 7 m dishes, 84–950 GHz; the premier mm/submm interferometer for star formation, protoplanetary disks, and high-z galaxies [D31-B469].
- **MeerKAT** (64×13.5 m, South Africa): precursor to SKA-Mid [D31-B472].
- **ASKAP** (36×12 m, Australia): SKA pathfinder with phased-array feeds [D31-B474].
- **LOFAR** (Low-Frequency Array): ~20,000 dipoles, 10–240 MHz; the largest low-frequency interferometer [D31-B470].
- **FAST** (Five-hundred-meter Aperture Spherical Telescope): 500 m single dish, 70 MHz–3 GHz; the most sensitive single-dish radio telescope [D31-B471].
- **SKA** (Square Kilometre Array): under construction, ~1 km² collecting area across SKA-Low/Mid in Australia/South Africa [D31-B473].
- **VLBI**: very-long-baseline interferometry links telescopes across continents (and to space — RadioAstron, EHT) achieving microarcsecond resolution; the Event Horizon Telescope imaged the M87 and Sgr A* black-hole shadows [D31-B266] (Level A; src: [D31-B479], [D31-B480], [D31-B331], [D31-B332]).

### 8.5.2 Radio single-dish and survey instruments: continuum, spectral line backends

Single-dish telescopes (FAST [D31-B471], GBT, Effelsberg, Parkes) complement interferometers for large-scale diffuse emission and spectral-line surveys; modern backends provide thousands of frequency channels for HI, OH, and molecular-line mapping (Level A; src: [D31-B481], [D31-B482]).

## 8.6 X-ray telescopes

### 8.6.1 X-ray telescopes: grazing-incidence optics, Chandra, XMM, Swift, NuSTAR, eROSITA, XRISM, Athena

X-ray telescopes require grazing-incidence optics (Wolter I/II) because X-rays are absorbed by normal-incidence mirrors; the observatories are (Level A; src: [D31-B460]–[D31-B466], [D31-B120], [D31-B313]):

- **Chandra** (1999–): 0.1–10 keV, sub-arcsecond resolution — the highest angular resolution X-ray observatory [D31-B460].
- **XMM-Newton** (1999–): 0.1–12 keV, large effective area, RGS spectrometer [D31-B461].
- **Swift** (2004–): 0.2–150 keV, rapid slewing for GRB follow-up [D31-B462].
- **NuSTAR** (2012–): 3–79 keV, first focusing hard-X-ray telescope [D31-B463].
- **eROSITA** (2019–): all-sky X-ray surveyor on Spektr-RG [D31-B313].
- **XRISM** (2023–): high-resolution X-ray spectrometer (Resolve) [D31-B464].
- **Athena** (planned ~2030s): the next-generation X-ray observatory [D31-B465].
- **INTEGRAL** (2002–): γ-ray + X-ray, coded-mask imaging [D31-B466].
- **ROSAT** (1990–1999): the soft X-ray all-sky survey [D31-B314], [D31-B120].

## 8.7 Gamma-ray telescopes

### 8.7.1 Gamma-ray telescopes: pair-conversion trackers, Compton telescopes, air-Cherenkov (H.E.S.S., MAGIC, VERITAS, CTA), Fermi-LAT, LHAASO, HAWC

Gamma-ray detection spans three techniques (Level A; src: [D31-B124]–[D31-B135], [D31-B91]): **pair-conversion trackers** — Fermi-LAT [D31-B124], [D31-B125] tracks e⁺e⁻ pairs in silicon; **Compton telescopes** — for ~MeV energies; **air-Cherenkov telescopes** — H.E.S.S. [D31-B128], [D31-B129], MAGIC [D31-B132], [D31-B133], VERITAS image the Cherenkov light from air showers at TeV energies; **water/ice Cherenkov** — HAWC [D31-B135], LHAASO [D31-B91] survey the TeV–PeV sky; **CTA** (Cherenkov Telescope Array) is the next-generation facility [D31-B134].

## 8.8 Neutrino and cosmic-ray observatories

### 8.8.1 Neutrino telescopes: Cherenkov-in-ice/water, IceCube, KM3NeT, ANTARES, Baikal, Super-K as neutrino detector

Neutrino telescopes detect Cherenkov light from secondary charged particles in transparent media (Level A; src: [D31-B148], [D31-B154], [D31-B155]): **IceCube** (km³ Antarctic ice [D31-B148]), **ANTARES** (Mediterranean [D31-B154]), **KM3NeT** (under construction [D31-B155]), **Baikal-GVD** (Lake Baikal), **P-ONE** (Pacific), **TRIDENT** (South China Sea), and **Super-Kamiokande** for solar/atmospheric/SN neutrinos [D31-B136]–[D31-B142].

### 8.8.2 Cosmic-ray observatories: Auger, Telescope Array, HAWC, LHAASO; fluorescence vs surface

UHECR observatories combine surface particle detectors with fluorescence telescopes (Level A; src: [D31-B475]–[D31-B477], [D31-B135], [D31-B91]): **Pierre Auger Observatory** (3000 km² Argentina [D31-B475], [D31-B476]), **Telescope Array** (Utah [D31-B477]), **HAWC** (Mexico [D31-B135]), **LHAASO** (China [D31-B91]). The fluorescence technique provides calorimetric energy; the surface array provides duty cycle and aperture; together they measure spectrum, composition, and arrival direction (Level A; src: [D31-B475]–[D31-B477]).

## 8.9 Time-domain infrastructure

### 8.9.1 Time-domain infrastructure: alert brokers (ANTARES/ALeRCE), GCN/ATel, TNS, follow-up networks

The time-domain ecosystem coordinates detection → classification → follow-up (Level A; src: [D31-B494], [D31-B509]–[D31-B514]): **alert brokers** — ALeRCE [D31-B511], ANTARES, Lasair, Fink — ingest alert streams (ZTF, LSST) and classify candidates by machine learning; **GCN** [D31-B513] distributes γ-ray burst and GW alerts; **ATel** [D31-B514] for rapid astronomical telegrams; **TNS** [D31-B510] for transient naming and classification; **GraceDB** [D31-B512] for GW event metadata; **GWOSC** [D31-B509] for public GW data. The infrastructure is the enabling technology of the multi-messenger era (§7.19) (Level A; src: [D31-B494], [D31-B509]–[D31-B514]).

## 8.10 Calibration and photometric systems

### 8.10.1 Calibration and photometric systems: standard stars, zero points, color terms

Photometric calibration ties instrumental magnitudes to standard systems (Level A; src: [D31-B12], [D31-B489]): **standard stars** — networks of stars with precisely known magnitudes (Landolt standards for optical, 2MASS for IR [D31-B303], spectrophotometric standards); **zero points** — the magnitude corresponding to unit flux; **color terms** — corrections for the mismatch between the instrumental and standard bandpasses. The **AB magnitude system** (§3.7) is the modern standard for surveys; the **Vega system** persists in some contexts; **synthetic photometry** (§4.7) computes magnitudes from spectra convolved with filter responses (Level A; src: [D31-B14], [D31-B489]).

## 8.11 Systematics

### 8.11.1 Systematics: extinction, seeing, crowding, saturation, red leaks, persistence

The dominant systematic errors in astronomical photometry (Level A; src: [D31-B12], [D31-B14]): **extinction** — atmospheric and interstellar dimming/reddening (§4.8); **seeing** — atmospheric blurring that merges sources and broadens PSFs; **crowding** — source confusion in dense fields (galactic plane, clusters); **saturation** — detector nonlinearity at high flux; **red leaks** — unintended transmission at wrong wavelengths; **persistence** — residual signal from previous exposures (IR arrays); **fringing** — thin-film interference in CCDs; **scattered light** — optical ghosts and stray light. Each is corrected by calibration, dithering, masking, or modeling — and each leaves residuals that propagate into scientific results (Level A; src: [D31-B12]).

## 8.12 Data archives and virtual observatories

### 8.12.1 Data archives and virtual observatories: CDS/VizieR, NED, SIMBAD, SkyServer, Gaia Archive, IRSA, HEASARC, FSSC, MAST

Astronomical data are preserved in public archives enabling reproducibility and new science (Level A; src: [D31-B501]–[D31-B508]): **CDS/VizieR** [D31-B501] — catalog archive; **SIMBAD** [D31-B502] — object database; **NED** [D31-B503] — extragalactic database; **SDSS SkyServer** [D31-B504]; **Gaia Archive** [D31-B505]; **IRSA** [D31-B506] — IR data; **HEASARC** [D31-B507] — high-energy data; **FSSC** [D31-B508] — Fermi data; **MAST** — HST/JWST data; **GWOSC** [D31-B509] — gravitational-wave data. The **virtual observatory** concept — interoperability standards (IVOA) enabling cross-archive queries — is the infrastructure layer (Level A; src: [D31-B501]–[D31-B509]).

## 8.13 Survey data products

### 8.13.1 Survey data products: catalogs, cutouts, spectra, light curves; quality flags, masks

Survey data products are the deliverables of the pipeline (§6.9.1): **catalogs** (source positions, photometry, morphology, redshifts — SDSS [D31-B282], Gaia [D31-B317], DESI [D31-B285]); **cutouts** (image stamps around sources); **spectra** (1D/2D extracted spectra); **light curves** (time-series photometry for variables/transients). **Quality flags** indicate saturation, blending, artifacts; **masks** exclude bad pixels/regions — the metadata that makes catalogs usable for statistical analysis (Level A; src: [D31-B281]–[D31-B289], [D31-B316], [D31-B317], [D31-B494]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        31 — Astrophysics
CURRENT DOCUMENT ID:   PHYS-D31
CURRENT PART:          8 (experimental foundations — COMPLETE)
CURRENT CHAPTER:       Ch. 8 (Part 8 complete)
COMPLETED SECTIONS:    Part 8 §8.1–8.13 complete: optical telescopes
                       (aperture, mounts, AO, sites); detectors
                       (CCD/IR/EMCCD/MKID/CMOS, S/N formula worked
                       example); spectrographs (slit/fiber/echelle,
                       R, throughput); space observatories (HST,
                       JWST, Spitzer, WISE, GALEX, Herschel, Euclid,
                       Roman); radio interferometry (VLA, ALMA,
                       MeerKAT, ASKAP, LOFAR, FAST, SKA, VLBI/EHT);
                       single-dish; X-ray telescopes (Chandra, XMM,
                       Swift, NuSTAR, eROSITA, XRISM, Athena,
                       INTEGRAL, ROSAT); γ-ray (Fermi-LAT, H.E.S.S.,
                       MAGIC, VERITAS, CTA, HAWC, LHAASO); neutrino
                       telescopes; CR observatories (Auger, TA);
                       time-domain infrastructure (ALeRCE, GCN, ATel,
                       TNS, GraceDB, GWOSC); calibration/photometric
                       systems; systematics catalog; archives/VO
                       (VizieR, SIMBAD, NED, SkyServer, Gaia, IRSA,
                       HEASARC, FSSC, MAST); survey data products
SECTIONS IN PROGRESS:  none (Part 8 complete)
REMAINING SECTIONS:    Part 9 (§§9.1–9.13 applications), Part 10
                       (§§10.1–10.8 advanced), Parts 11–15
APPROXIMATE WORD COUNT: <wc -w result> of 80,000 target (cumulative
                       54,000 + this installment)
SOURCES CONSULTED:     [D31-B12]–[D31-B13] instrumentation texts;
                       [D31-B21] radio history; [D31-B284]–[D31-B295]
                       surveys; [D31-B303]–[D31-B309] space surveys;
                       [D31-B313]–[D31-B316] X-ray/astrometry;
                       [D31-B328], [D31-B331]–[D31-B338] instruments;
                       [D31-B333]–[D31-B338] observatories;
                       [D31-B460]–[D31-B466] X-ray; [D31-B468]–
                       [D31-B480] radio; [D31-B481]–[D31-B482]
                       radio texts; [D31-B483]–[D31-B494] software/
                       systematics; [D31-B501]–[D31-B514] archives
EQUATIONS DOCUMENTED:  telescope S/N formula worked example;
                       diffraction limit θ~1.22λ/D; AO correction;
                       spectrograph R = λ/Δλ; grazing-incidence optics;
                       VLBI resolution; data-product quality flags
FIGURES DOCUMENTED:    observatory capability table (implicit);
                       systematics catalog
IMPORTANT CONCEPTS ESTABLISHED: aperture/focal-ratio/diffraction
                       fundamentals; AO as turbulence correction;
                       detector QE/noise/dynamic-range metrics; S/N
                       exposure-time scaling; spectrograph classes;
                       space-observatory wavelength coverage; radio
                       interferometry as Fourier synthesis; VLBI/
                       EHT as resolution frontier; multi-messenger
                       observatory classes; time-domain alert
                       infrastructure; photometric calibration chain;
                       systematic-error taxonomy; virtual observatory
                       concept; survey data-product metadata
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 9 §9.1 (fundamental
                       physics from astronomy) through §9.13
                       (multi-messenger follow-up as operational
                       science) per TOC plan
NEXT INSTALLMENT:      PHYS-D31-Inst-13.md — Part 9 §§9.1–9.13
                       (applications and technological
                       implementations) per TOC plan
```
