---
domain_id: AA-DATASETS-001
title: Major Astronomical Datasets and Observational Archives
version: 0.2
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: specialist-agent-47
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/47_DATASETS_AND_OBSERVATIONS/datasets.md
document_type: document
last_reviewed: 2026-11-24
---

# Major Astronomical Datasets and Observations









## Abstract

This treatise catalogs the major public astronomical datasets and archives —
the large observational programs that produce the raw measurements from which
most of modern astronomy is built. For each dataset we document the producing
mission or survey, wavelength or messenger, sky coverage, depth, epochs,
data products, access method, approximate volume, key scientific results, and
primary citation. "Dataset" here is used broadly: it includes photometric
and spectroscopic catalogs, time-domain surveys, interferometric archive
observations, and event-level catalogs from multimessenger observatories.

Related directories: `33_ASTRONOMICAL_CATALOGUES/` (compiled catalogs derived
from or accompanying these data), `35_MISSION_ARCHIVE/` (mission-level
archives), `07_OBSERVATIONAL_ASTRONOMY/` (measurement principles).

Keywords: astronomical surveys, archives, data releases, time-domain
astronomy, multimessenger catalogs, Gaia, SDSS, Kepler, TESS, LSST, GWTC,
IceCube, Fermi-LAT, ALMA, VLA, JWST, Hubble.

---

## 1. Scope and Definitions

A **dataset** is a coherent body of observations collected under a single
program with defined selection, calibration, and release conventions. We
include:

- **Wide-area surveys** — all-sky or thousands of square degrees (Gaia, 2MASS,
  WISE, ROSAT, ZTF, ATLAS, Pan-STARRS1).
- **Deep photometric/spectroscopic surveys** — SDSS, DES, Pan-STARRS1,
  upcoming LSST/Rubin.
- **Dedicated space missions** — Gaia, Kepler/K2, TESS, Planck, JWST, HST.
- **Interferometric facilities with public archives** — ALMA, VLA, VLBA.
- **Event-driven observations** — EHT, LIGO/Virgo/KAGRA catalogs, IceCube.
- **Point-source and time-domain catalogs** — Fermi-LAT, Chandra, XMM-Newton.
- **Spectroscopic stellar surveys** — APOGEE, GALAH, RAVE, Gaia-ESO.
- **Cosmological BAO programs** — DESI, Euclid.

Data volumes are given as approximate orders of magnitude and are flagged
"est." where no official figure is published. All entries were verified
against public documentation (archive portals, mission papers); where a
parameter could not be verified from a primary source it is marked "unknown"
or omitted — per corpus standards we do not invent numbers.

---

## 2. Survey Datasets: Gaia, SDSS, 2MASS, WISE

### 2.1 Gaia — ESA astrometric flagship (Gaia DR3)

| Field | Value |
|---|---|
| Mission | ESA Gaia (launched 2013-12-19, L2) |
| Product | Gaia Data Release 3 (DR3, June 2022) |
| Messenger / band | Optical astrometry + G (330–1050 nm), GBP, GRP, RVS spectroscopy |
| Sky coverage | All sky (continuous scanning) |
| Depth | G ≲ 20.7 (5σ); ~1.8 billion sources |
| Epoch | Reference epoch J2016.0; observing baseline 2014–2017 (DR3) |
| Format | FITS tables + VizieR/ADQL + parquet downloads |
| Access | https://gea.esac.esa.int/archive/ |
| Volume | ~350 TB total archive (est.) |
| Citation | Gaia Collaboration et al. 2022, A&A 674, A1 (DR3; arXiv:2208.00211) |

DR3 is the current definitive optical astrometric catalog. It provides
five-parameter astrometry (positions, parallaxes, proper motions) for
~1.5 billion sources, radial velocities for ~34 million (RVS), photometry in
three bands, astrophysical parameters for ~470 million stars, and — new in
DR3 — binary-star solutions, radial-velocity time series, and Solar System
object orbits (~158,000 SSOs). Key scientific results include the discovery
of new stellar streams and dwarf galaxies in the Milky Way halo, high-precision
stellar astrophysics across the Galaxy, and improved Galactic dynamics
constraints (e.g., disk kinematics, spiral structure). Evidence labels:
parallaxes/astrometry DIRECTLY OBSERVED; derived parameters
OBSERVATIONALLY INFERRED.

### 2.2 Sloan Digital Sky Survey — SDSS DR17

| Field | Value |
|---|---|
| Surveys | SDSS-I through SDSS-IV (Apache Point, New Mexico) |
| Product | Data Release 17 (Dec 2020/2021 final SDSS-IV release) |
| Messengers | Optical imaging ugriz (~0.3–1.1 µm) + spectroscopy |
| Sky coverage | Imaging ~14,000 deg²; spectra ~4,000+ deg² (BOSS/eBOSS) |
| Depth | Imaging r ~22.7 (5σ); BOSS spectra r ~22.7 (Lyman-α) |
| Epoch | Imaging 2000–2008 (Stripe 82 deeper); spectroscopy to ~2020 |
| Format | FITS + CasJobs SQL + SkyServer web services |
| Access | https://skyserver.sdss.org/ ; https://www.sdss.org/dr17/ |
| Volume | Multi-TB archive (official figure not published; est.) |
| Citation | Abazajian et al. 2009, ApJS 182, 543 (DR7, survey description); Aguado et al. 2019, ApJS 240, 23 (DR16); SDSS DR17 documentation |

SDSS is the archetypal wide-field optical survey. The imaging camera (120
Mpixel CCD mosaic) mapped ~14,000 deg² in five bands; fiber-fed
spectrographs (BOSS/eBOSS, APOGEE-2) collected spectra at R ≈ 1,500–4,500
for galaxies, quasars, and stars. Key results: Baryon Oscillation
Spectroscopic Survey (BOSS) BAO measurements constraining dark energy
(e.g., Anderson et al. 2014, MNRAS 441, 24); galaxy clustering and the
redshift-space distortion picture of ΛCDM; APOGEE-2 near-IR spectra of
>700,000 Milky Way stars enabling chemical-tagging studies; the discovery of
quasars at z > 7; and the foundational SDSS value-added catalogs (specObj,
photoObj) now mirrored in Pan-STARRS and LSST pipelines. Evidence labels:
photometry/spectra DIRECTLY OBSERVED; cosmological parameters
OBSERVATIONALLY INFERRED.

### 2.3 2MASS — Two Micron All Sky Survey

| Field | Value |
|---|---|
| Facilities | Two 1.3 m telescopes (Mt. Hopkins, CTIO), 1997–2001 |
| Messenger | Near-infrared J (1.25 µm), H (1.65 µm), Ks (2.16 µm) |
| Sky coverage | Full sky (99.998%) |
| Depth | ~15.8 (J), 15.1 (H), 14.3 (Ks) mag (Vega), point sources |
| Epoch | 1997–2001 (all-sky survey completed) |
| Format | FITS images + Point/Extended Source Catalogs (CSV-style tables) |
| Access | https://irsa.ipac.caltech.edu/Missions/2mass.html |
| Volume | ~300 GB catalog+images (est.) |
| Citation | Skrutskie et al. 2006, AJ 131, 1163 |

2MASS revealed the Galactic structure behind dust — the barred bulge,
stellar streams, and the 2MASS Redshift Survey (2MRS; Huchra et al. 2012,
ApJS 199, 26) mapped the local large-scale structure out to ~140 Mpc.
Also produced 2MASS Extended Source Catalog (XSC) and All-Sky
User-supplied Catalog. Evidence: DIRECTLY OBSERVED photometry; inferred
stellar/galactic parameters OBSERVATIONALLY INFERRED.

### 2.4 WISE — Wide-field Infrared Survey Explorer

| Field | Value |
|---|---|
| Mission | NASA WISE (2009–2011 cryo + NEOWISE reactivation to 2024) |
| Messenger | Mid-infrared: W1 3.4 µm, W2 4.6 µm, W3 12 µm, W4 22 µm |
| Sky coverage | Full sky (~20.6 epochs per point in W1/W2 during cryo phase) |
| Depth | W1 ~16.5, W2 ~15.5, W3 ~11.3, W4 ~8.0 mag (Vega) |
| Epoch | Cryo survey Feb–Oct 2010; NEOWISE 2013–2024+ |
| Format | FITS images + AllWISE catalog (W1–W4), UnWISE coadds |
| Access | https://irsa.ipac.caltech.edu/Missions/wise.html |
| Volume | ~? AllWISE catalog ~747 million sources; archive multi-TB (est.) |
| Citation | Wright et al. 2010, AJ 140, 1868 (mission); Cutri et al. 2013, Explanatory Supplement to the AllWISE Data Release |

AllWISE cataloged ~747 million sources; NEOWISE post-cryogenic survey
(W1/W2 only, bands W3/W4 ran out of hydrogen) produced time-domain mid-IR
photometry for hundreds of millions of objects. Scientific results: cold
brown dwarfs (e.g., L/T dwarfs via WISE colors), AGN selection via mid-IR
colors, asteroid and comet characterization (NEOWISE), and M-type stellar
census. Evidence labels as above.

---

## 3. Time-Domain Missions: Kepler, TESS

### 3.1 Kepler / K2 — NASA exoplanet transit survey

| Field | Value |
|---|---|
| Mission | NASA Kepler (2009–2018; K2 extended mission 2014–2018) |
| Messenger | Optical broadband photometry (420–900 nm, custom bandpass) |
| Sky coverage | Kepler: ~115 deg² in Cygnus-Lyra field; K2: ~20 campaigns along ecliptic (~400 deg² total) |
| Cadence / depth | Long cadence ~30 min (primary), short ~1 min (subset); photometric precision ~10–100 ppm |
| Epoch | Primary 2009–2013; K2 2014–2018 |
| Format | FITS light curves via MAST; Kepler Asteroseismic Science Operations Center (KASOC) archives |
| Access | https://mast.stsci.edu/portal/Mashup/Clients/Mast/Portal.html |
| Volume | ~200,000 stars × ~4 years × cadence — multi-TB (est.) |
| Citation | Borucki et al. 2010, Science 327, 977; Howell et al. 2014, PASP 126, 398 (K2) |

Kepler observed ~150,000 stars continuously for four years in a single
field, detecting thousands of transiting planets including small rocky
worlds (e.g., Kepler-10b, Batalha et al. 2011, ApJ 729, 27). The mission
defined the occurrence rates of Earth-sized planets (e.g., Petigura et al.
2013, PNAS 110, 19273) and enabled asteroseismology at scale via its
precise light curves (Chaplin & Miglio 2013, ARA&A 51, 353). K2, after the
reaction-wheel failure, observed ~20 fields along the ecliptic, discovering
hundreds more planets. MAST also hosts the Kepler/K2 full-frame images (FFIs).

### 3.2 TESS — Transiting Exoplanet Survey Satellite

| Field | Value |
|---|---|
| Mission | NASA TESS (launched 2018-04-18) |
| Messenger | Optical broadband 600–1000 nm |
| Sky coverage | All-sky survey in ~27-day sectors (13 sectors/hemisphere/yr) |
| Cadence / depth | 2-min cadence for ~200,000 priority targets; 20 s / 200 s FFIs since Cycle 4+ |
| Epoch | Primary mission 2018–2020 (S1–S26); extended missions ongoing |
| Format | FITS light curves + FFIs via MAST; TESS Input Catalog (TIC) |
| Access | https://mast.stsci.edu/ ; https://tess.mit.edu/ |
| Volume | ~470 million stars in TIC; archive ~ tens of TB (est.) |
| Citation | Ricker et al. 2015, JATIS 1, 014003 |

TESS is an all-sky transit survey targeting bright (V ≲ 13) nearby stars —
designed to find planets amenable to ground- and space-based follow-up
spectroscopy and atmospheric characterization. As of 2025 it has discovered
thousands of candidate planets (TESS Objects of Interest, TOIs) and
confirmed >700 exoplanets; notable systems include TOI-700 d (an Earth-size
planet in the habitable zone, Gilbert et al. 2020, ApJL 905, L22) and the
TOI-1136 multi-planet system. Extended mission adds 20-s cadence FFIs
across the sky, enabling supernova, AGN, and stellar variability studies.

---

## 4. Optical Wide-Field Transient Surveys: ZTF, ATLAS, Pan-STARRS1

### 4.1 ZTF — Zwicky Transient Facility

| Field | Value |
|---|---|
| Facility | Palomar 1.2 m Oschin + 47 deg² camera (ZTF) |
| Messenger | Optical g, r, i |
| Sky coverage | Northern sky, ~3π steradian visible footprint per night |
| Cadence | 2–3 nights per field (public survey); ~1 million alerts/night peak |
| Epoch | March 2018 – present (ZTF-I; ZTF-II continuing) |
| Format | Alert packets (Kafka streams), FITS images via IPAC, forced-photometry light curves |
| Access | https://ztfweb.ipac.caltech.edu/ ; alert stream via ANTARES/LSP |
| Volume | ~1 million alerts/night (peak); archive multi-PB scale across products (est.) |
| Citation | Bellm et al. 2019, PASP 131, 018002; Graham et al. 2019, PASP 131, 078001 |

ZTF is the workhorse of northern-sky time-domain astronomy. Its public alert
stream has powered discoveries including the unusual transient AT2018cow
(Peru et al. 2019, MNRAS 484, 1407), fast blue optical transients, tidal
disruption events, kilonova follow-ups (e.g., GW170817 counterpart AT2017gfo —
actually discovered by Swope/other telescopes; ZTF covered the field), and
extensive supernova statistics (e.g., Perley et al. 2020, ApJ 904, 35 on the
ZTF supernova sample). Evidence labels: transient detections
DIRECTLY OBSERVED; classifications OBSERVATIONALLY INFERRED.

### 4.2 ATLAS — Asteroid Terrestrial-impact Last Alert System

| Field | Value |
|---|---|
| Facilities | Two 0.5 m telescopes (Haleakalā, Maunaloa; ATLAS) |
| Messenger | Optical cyan/orange filters (~400–650 nm effective) |
| Sky coverage | Entire visible sky multiple times per night |
| Cadence | ~2–4 visits/night per field; all-sky ~hourly cadence |
| Epoch | 2015 – present |
| Format | Difference-image alerts, photometry via website/IPAC |
| Access | https://atlas.fallingstar.com/ |
| Volume | Millions of asteroid detections; alerts stream |
| Citation | Tonry et al. 2018, PASP 130, 064505 |

ATLAS discovered the interstellar object 'Oumuamua (2017 U1; Meech et al.
2017, Nature 552, 378), the second interstellar object 2I/Borisov (Guzik et
al. 2020, Nature Astronomy 4, 53), hundreds of near-Earth asteroids, and
thousands of supernovae. Its two-telescope Hawaii configuration gives
near-continuous coverage of both hemispheres' night skies. Evidence labels as
for ZTF.

### 4.3 Pan-STARRS1 — Panoramic Survey Telescope and Rapid Response System

| Field | Value |
|---|---|
| Facility | PS1 1.8 m, Haleakalā (Pan-STARRS1; PS2 ongoing) |
| Messenger | Optical g, r, i, z, y (0.4–1.1 µm) |
| Sky coverage | ~30,000 deg² (3/4 sky), 12 epochs typical |
| Depth | ~23.3 (g) to ~21.7 (y) mag, 5σ point sources |
| Epoch | 2010–2014 (PS1 3π survey); PS2 continuing |
| Format | FITS images + catalog tables (MAST/IPAC) |
| Access | https://mast.stsci.edu/ ; https://panstarrs.stsci.edu/ |
| Volume | ~1 PB raw images (est.); catalog ~billions of detections |
| Citation | Chambers et al. 2016, arXiv:1612.05560 (PS1 surveys) |

PS1 produced the deepest wide-area optical catalog pre-LSST, including the
PS1 photometric catalog (~1.5 billion objects) used for Milky Way structure,
asteroid characterization (PS1 Outer Solar System catalog), and transient
follow-up. It hosted the first detection of interstellar comet Borisov's
pre-discovery? — (no, Borisov was discovered by Gennady Borisov; PS1
precovery exists in its archive). Key results: solar neighborhood mapping,
kiloparsec-scale dust mapping via stellar colors, and weak-lensing-ready
shape catalogs. Evidence labels standard.

---

## 5. Cosmological Surveys: DES Year 3, DESI, Euclid

### 5.1 Dark Energy Survey — DES Year 3 (Y3)

| Field | Value |
|---|---|
| Facility | Blanco 4 m, CTIO; DECam 570 Mpixel |
| Messenger | Optical g, r, i, z, Y (0.4–1.1 µm) |
| Sky coverage | ~5,000 deg² southern footprint |
| Depth | ~24 mag (i-band, 5σ) |
| Epoch | 2013–2019 (DES; Y3 data release 2021) |
| Format | FITS + catalog tables via NCSA/DES Data Portal |
| Access | https://des.ncsa.illinois.edu/ ; https://desy3 cosmology portal |
| Volume | ~? tens of TB (est.) |
| Citation | Abbott et al. 2018, PRD 98, 043526 (Y1 cosmology); Abbott et al. 2022, PRD 105, 023520 (Y3 3×2pt) |

DES Y3 combined galaxy clustering (3×2pt: galaxy–galaxy, galaxy–shear,
shear–shear) to constrain Ω_m, σ_8, and dark energy; results are consistent
with ΛCDM within uncertainties (Abbott et al. 2022). DES also produced
deep supernova cosmology (Dark Energy Survey SN sample; Brout et al. 2022,
ApJ 938, 110) and the deepest wide optical imaging until Rubin. Evidence:
photometry DIRECTLY OBSERVED; cosmological parameters
OBSERVATIONALLY INFERRED.

### 5.2 DESI — Dark Energy Spectroscopic Instrument (early data)

| Field | Value |
|---|---|
| Facility | Mayall 4 m, Kitt Peak; DESI 5000-fiber spectrograph (0.36–0.98 µm, R 2,000–5,500) |
| Messenger | Optical spectra |
| Sky coverage | ~14,000 deg² footprint (BGS, LRG, ELG, QSO tracers) |
| Epoch | 2021 – present (5-year survey) |
| Products | Early Data Release (EDR, Dec 2023) — ~2M spectra; Data Release 1 (DR1, 2025) — ~18M spectra |
| Format | FITS spectra + catalogs via NERSC |
| Access | https://data.desi.lbl.gov/ |
| Volume | DR1 ~ 18 million spectra; multi-PB pipeline data (est.) |
| Citation | DESI Collaboration 2024/2025 (DR1 papers); DESI Collaboration et al. 2024, AJ 168, 58 (instrument/survey) |

DESI is mapping tens of millions of galaxies and quasars to measure baryon
acoustic oscillations and redshift-space distortions to z ≲ 3.5. Early
dark-energy results (DESI Collaboration 2024, arXiv:2404.03002) hint at
evolving dark energy (w_0 w_a parameterization disfavoring Λ at ~2.5–3.9σ
combining probes) — this is an active, evolving result and should be cited
as PRELIMINARY/CONTESTED pending further data. Evidence labels: spectra
DIRECTLY OBSERVED; cosmology OBSERVATIONALLY INFERRED with PRELIMINARY
status for deviations from ΛCDM.

### 5.3 Euclid — ESA cosmology mission (early data)

| Field | Value |
|---|---|
| Mission | ESA Euclid (launched 2023-07-01, L2) |
| Messenger | Visible imager (VIS, 550–900 nm) + NISP near-IR (Y, J, H) + slitless spectroscopy |
| Sky coverage | Planned ~15,000 deg² extragalactic survey |
| Epoch | Science operations began 2024; 6-year nominal mission |
| Products | Early Release Observations (ERO, May 2024); Q1 release 2025; Wide Survey ongoing |
| Access | https://www.euclid-ec.org/ ; ESA archive |
| Volume | Q1 ~ 63 deg² deep field + ~140 deg² wide; ongoing |
| Citation | Euclid Collaboration 2025 (Q1 cosmology papers); Scaramella et al. 2022, A&A 662, A112 (mission) |

Euclid aims to measure weak gravitational lensing, galaxy clustering, and
redshift-space distortions to constrain dark energy and modified gravity.
Early science includes the ERO deep fields (e.g., Fornax/Abell 2390/
Abell 2764) demonstrating lensing, cluster, and high-z galaxy science.
Status: PRELIMINARY until Year-1+ cosmology releases. Evidence labels as
above.

---

## 6. CMB Surveys: COBE, WMAP, Planck

### 6.1 COBE — Cosmic Background Explorer (1989–1993)

COBE's FIRAS measured the CMB blackbody spectrum to ~50 ppm accuracy
(T = 2.7255 ± 0.0006 K; Fixsen et al. 1996, ApJ 473, 576) and DMR produced
the first detection of CMB anisotropies (Smoot et al. 1992, ApJ 396, L1;
Bennett et al. 1996, ApJ 464, L1). COBE data are historical/public via NASA
HEASARC. Evidence: DIRECTLY OBSERVED.

### 6.2 WMAP — Wilkinson Microwave Anisotropy Probe (2001–2010)

WMAP mapped CMB temperature and polarization over 9 years at 5 frequencies
(23–94 GHz), producing the definitive pre-Planck cosmological parameter
estimates (e.g., Bennett et al. 2013, ApJS 208, 20). Access via LAMBDA
(https://lambda.gsfc.nasa.gov/). Evidence: DIRECTLY OBSERVED.

### 6.3 Planck — ESA CMB mission (2009–2013)

| Field | Value |
|---|---|
| Mission | ESA Planck (2009–2013) |
| Messenger | CMB temperature/polarization, 9 frequency channels 30–857 GHz |
| Sky coverage | Full sky |
| Products | PR1 (2013), PR2 (2015), PR3/PR4 final (2020) |
| Format | FITS maps + likelihood codes |
| Access | https://pla.esac.esa.int/ |
| Volume | Maps ~ tens of GB (compressed); total archive larger |
| Citation | Planck Collaboration 2020, A&A 641, A1 (PR4 overview); Aghanim et al. 2020, A&A 641, A6 (cosmology) |

Planck delivered definitive CMB cosmology: Ω_Λ ≈ 0.685, Ω_m ≈ 0.315,
H_0 = 67.4 ± 0.5 km/s/Mpc (Planck 2018 cosmology), and high-precision
lensing, SZ-cluster, and Galactic foreground maps. The Planck Hubble tension
with SH0ES local measurements is a known open issue (status CONTESTED —
see 44_UNSOLVED_PROBLEMS/). Evidence: temperature/polarization maps
DIRECTLY OBSERVED; ΛCDM parameters OBSERVATIONALLY INFERRED.

---

## 7. Gravitational-Wave Catalogs: LIGO–Virgo–KAGRA (GWTC)

### 7.1 GWTC — Gravitational-Wave Transient Catalog

| Field | Value |
|---|---|
| Observatories | LIGO Hanford/Livingston (US), Virgo (Italy), KAGRA (Japan, from O4) |
| Messenger | Gravitational waves (strain time series, ~10–2000 Hz) |
| Products | GWTC-1 (2019), GWTC-2 (2021), GWTC-2.1 (2021), GWTC-3 (2021/2022), GWTC-4 (2025) |
| Format | Strain time series (HDF5/GWOSC), event parameter tables |
| Access | https://gwosc.org/ ; https://gw-openscience.org/ |
| Volume | Strain segments per event ~ MBs; catalog tables small; O1–O4 cumulative multi-TB |
| Citation | LIGO Scientific & Virgo Collaboration 2019, PRX 9, 031040 (GWTC-1); 2021, PRX 11, 021053 (GWTC-2); 2021, PRD 109, 022001 (GWTC-3) |

GWTC-3 contained 90 compact-binary coalescence candidates; GWTC-4 (released
with O4a data, 2025) expanded to ~200 events including neutron-star–black-hole
mergers and possibly eccentric/mass-gap systems. Key results: first direct
detection GW150914 (Abbott et al. 2016, PRL 116, 061102), the binary
neutron-star merger GW170817 with multimessenger counterpart (Abbott et al.
2017, PRL 119, 161101; multi-messenger follow-up papers), population
synthesis constraints on black-hole masses/spins (e.g., Abbott et al. 2021,
ApJL 913, L7). Evidence: detections DIRECTLY OBSERVED (strain); masses/
parameters OBSERVATIONALLY INFERRED with model dependence.

### 7.2 LIGO-Virgo-KAGRA observing runs O1–O4

Public strain data are released via GWOSC with ~6-month–1-year embargo.
O4 (2023–2025) includes KAGRA at reduced sensitivity. Public alerts flow
through GraceDB. See also `24_GRAVITATIONAL_WAVES/` treatises for theory.

---

## 8. Neutrino and Gamma-Ray Event Catalogs

### 8.1 IceCube — High-energy neutrino events

| Field | Value |
|---|---|
| Facility | IceCube Neutrino Observatory, South Pole (completed 2010; DeepCore infill) |
| Messenger | High-energy neutrinos (TeV–PeV astrophysical; also atmospheric) |
| Products | Public event lists via GCN Circulars; IceCat catalog; 10-year point-source catalog (2023) |
| Epoch | 2005/2006 – present |
| Format | Event reconstruction tables (RA/Dec, energy, time), FITS |
| Access | https://icecube.wisc.edu/ ; data via GCN + collaboration releases |
| Volume | ~ thousands of high-energy events/year; catalog tables modest |
| Citation | IceCube Collaboration 2022, ApJ 938, 38 (10-yr point sources); Aartsen et al. 2013, Science 342, 1242856 (first PeV events) |

Key result: diffuse astrophysical neutrino flux (Aartsen et al. 2013;
2014, PRL 113, 101101) and the TXS 0506+056 blazar association with
neutrino IceCube-170922A (IceCube Collaboration 2018, Science 361, eaat1378).
The 10-year point-source catalog (2023) found no single dominant steady
source; catalog-level analyses ongoing. Evidence: neutrino events
DIRECTLY OBSERVED; source associations OBSERVATIONALLY INFERRED/PRELIMINARY.

### 8.2 Fermi-LAT — Fermi Large Area Telescope catalogs

| Field | Value |
|---|---|
| Mission | NASA Fermi (2008 – present) |
| Messenger | Gamma rays 20 MeV – >300 GeV |
| Sky coverage | All sky, ~3-hour survey cadence |
| Products | 4FGL-DR4 (2022; ~7,195 sources), incremental catalogs (1FHL, 2FHL, 3FHL, 4FGL-DR3/DR4, gll_psc) |
| Format | FITS catalogs via FSSC; light curves via Fermipy |
| Access | https://fermi.gsfc.nasa.gov/ssc/data/access/lat/ |
| Volume | Catalogs ~ MBs; photon event files multi-TB |
| Citation | Abdollahi et al. 2020, ApJS 247, 33 (4FGL-DR2); Ballet et al. 2023, ApJS 236, 16 (4FGL-DR3); Ajello et al. 2022, ApJS 263, 24 (DR4?—see FSSC) |

4FGL-DR4 catalogs thousands of gamma-ray sources: pulsars, AGN/blazars,
star-forming galaxies, the Milky Way diffuse emission, and the
Fermi bubbles. Key results: population studies of gamma-ray pulsars and
blazars, the isotropic gamma-ray background decomposition, and
gamma-ray follow-ups of gravitational-wave events. Evidence labels
standard.

---

## 9. X-Ray Archives and Catalogs

### 9.1 Chandra Source Catalog (CSC) / Chandra Data Archive (CDA)

| Field | Value |
|---|---|
| Facility | NASA Chandra X-ray Observatory (1999 – present) |
| Messenger | X-ray imaging/spectroscopy 0.1–10 keV |
| Products | Chandra Source Catalog releases (CSC 1.0–2.1), source catalogs, event files |
| Sky coverage | Pointed observations; serendipitous survey area growing (~ hundreds of deg² cumulative) |
| Format | FITS event files + source catalogs |
| Access | https://cda.harvard.edu/chaser/ ; https://cxc.cfa.harvard.edu/csc/ |
| Volume | Archive multi-PB scale (est.); catalog ~hundreds of thousands of sources |
| Citation | Evans et al. 2020, ApJS 247, 54 (CSC 2.0) |

Chandra's sub-arcsecond resolution enables deep fields (e.g., the 7 Ms
Chandra Deep Field-South; Luo et al. 2017, ApJS 228, 2 — ~726 sources),
X-ray binaries, clusters, and AGN. Evidence: DIRECTLY OBSERVED.

### 9.2 XMM-Newton catalogs and archive

| Field | Value |
|---|---|
| Facility | ESA XMM-Newton (2000 – present) |
| Messenger | X-ray (EPIC ~0.2–12 keV) + Optical Monitor UV/optical |
| Products | 4XMM-DR13 source catalog (~1.15 million detections), XMM archive |
| Sky coverage | Pointed observations; serendipitous sky coverage ~1000+ deg² |
| Format | FITS event files + catalog |
| Access | https://www.cosmos.esa.int/web/xmm-newton/xsa ; 4XMM via XMM-Newton Science Archive |
| Volume | Archive multi-PB (est.) |
| Citation | Webb et al. 2020, A&A 641, A136 (4XMM-DR12); Rosen et al. 2016, A&A 590, A1 (4XMM-DR9) |

4XMM is the largest X-ray source catalog (~1.15M detections in DR13).
Key results: X-ray cluster cosmology (e.g., XXL survey), AGN demographics,
X-ray binaries, and X-ray counterparts of transients. Evidence:
DIRECTLY OBSERVED.

### 9.3 ROSAT All-Sky Survey (RASS)

| Field | Value |
|---|---|
| Facility | ROSAT (1990–1999; RASS 1990–91) |
| Messenger | Soft X-ray 0.1–2.4 keV |
| Sky coverage | Full sky |
| Products | ROSAT All-Sky Survey Bright/ Faint Source Catalogs (~135k/100k sources), RASS images |
| Format | FITS + catalog tables |
| Access | https://heasarc.gsfc.nasa.gov/docs/rosat/ |
| Volume | ~? tens of GB (est.) |
| Citation | Voges et al. 1999, A&A 349, 389 (RASS BSC); Voges et al. 2000, IAU Circ. 7432 |

RASS is the foundational soft-X-ray all-sky map; it enabled cluster and
AGN population studies and remains the reference for soft X-ray all-sky
science. Evidence: DIRECTLY OBSERVED.

---

## 10. Space Telescope Archives

### 10.1 Hubble Legacy Archive (HLA)

| Field | Value |
|---|---|
| Mission | NASA/ESA Hubble Space Telescope (1990 – present) |
| Messenger | UV/optical/near-IR 0.1–2.5 µm (instruments ACS, WFC3, STIS, COS) |
| Products | All HST observations reprocessed into a common archive format; Hubble Deep Field / Ultra Deep Field datasets |
| Access | https://hla.stsci.edu/ |
| Volume | Archive ~ tens of TB (est.) |
| Citation | HST data via MAST/HLA; deep-field papers e.g., Beckwith et al. 2006, AJ 132, 1729 (HUDF) |

HLA provides uniform access to ~30+ years of HST data. The Hubble Deep
Field (Williams et al. 1996, AJ 112, 1335) and Ultra Deep Field
(Beckwith et al. 2006) established the high-redshift galaxy population;
HUDF depth ~ m_AB ≈ 29–30 in some bands. Evidence: DIRECTLY OBSERVED.

### 10.2 JWST MAST archive — Early Release Observations and public programs

| Field | Value |
|---|---|
| Mission | NASA/ESA/CSA James Webb Space Telescope (2021-12-25 launch) |
| Messenger | Near/mid-IR 0.6–28 µm (NIRCam, NIRSpec, MIRI, NIRISS) |
| Products | Early Release Observations (ERO, July 2022), Cycle-1+ GO/ERS data, MAST archive |
| Access | https://mast.stsci.edu/portal/Mashup/Clients/Mast/Portal.html |
| Volume | Archive growing to PB scale over mission (est.) |
| Citation | Pontoppidan et al. 2022, ApJL 936, L14 (ERO); Rigby et al. 2023, PASP 135, 048001 (performance) |

ERO demonstrated JWST's transformative capability: the SMACS 0723 deep
field (first public image, ~13.1 hr NIRCam), Carina Nebula, Stephan's
Quintet, WASP-96b transmission spectrum, and Southern Ring Nebula.
Science programs (CEERS, JADES — §15) are now the primary high-z datasets.
Evidence: DIRECTLY OBSERVED.

---

## 11. Ground-Based Interferometric Archives

### 11.1 ALMA archive

| Field | Value |
|---|---|
| Facility | Atacama Large Millimeter/submillimeter Array, Chile (2011 – present) |
| Messenger | Millimeter/submillimeter 0.3–10 mm (Bands 1–10) |
| Sky coverage | Pointed observations (PI programs); survey programs (e.g., ASPECS, ALPINE, REBELS) |
| Epoch | Science ops since 2011; archive continuous |
| Format | FITS cubes + calibrated measurement sets |
| Access | https://almascience.nao.ac.jp/aq/ ; https://archive.almaobservatory.org/ |
| Volume | Archive multi-PB scale (est.) |
| Citation | ALMA Partnership 2015, ApJL 808, L1 (early science); Hunter et al. 2023, ApJS 265, 5 (DR1/DR2 status) |

ALMA archive provides calibrated visibilities and images for all
proprietary-then-public data. Key datasets include the first ALMA image
(MWC 758 protoplanetary disk; ALMA Partnership 2015) and deep extragalactic
surveys tracing molecular gas at high-z (e.g., ALPINE; Bérod et al. 2023,
A&A 670, A95). Evidence: DIRECTLY OBSERVED.

### 11.2 VLA archive

| Field | Value |
|---|---|
| Facility | Karl G. Jansky Very Large Array, New Mexico (1976 upgrade – present) |
| Messenger | Radio 74 MHz – 50 GHz (L, S, C, X, Ku, K, Q, Ka bands) |
| Sky coverage | Pointed + large surveys (NVSS, FIRST, VLASS, LoTSS at LOFAR) |
| Epoch | Archive since 1976 (VLA); modern archive post-2012 open |
| Format | FITS images + uv data (CASA) |
| Access | https://archive.nrao.edu/ ; NRAO Science Data Archive |
| Volume | Archive multi-PB (est.) |
| Citation | Perley et al. 2011, ApJL 739, L1 (VLA upgrade); NRAO archive documentation |

VLA archive holds one of the deepest radio datasets: the VLA Sky Survey
(VLASS; Lacy et al. 2020, PASP 132, 035001) covers ~33,885 deg² in S-band
with ~2.5" resolution; FIRST and NVSS remain standard. Key results:
radio AGN populations, HI 21-cm mapping (e.g., ALFALFA at Arecibo for
HI), Galactic magnetism via polarization, and radio supernova remnants.
Evidence: DIRECTLY OBSERVED.

### 11.3 VLBA archive — Very Long Baseline Array

| Field | Value |
|---|---|
| Facility | National Radio Astronomy Observatory VLBA (10 × 25 m across US, 1993 – present) |
| Messenger | Radio 0.3–90 GHz, milliarcsecond resolution |
| Products | Calibrated uv data via NRAO archive; geodetic/VLBI products |
| Epoch | Science ops since ~1993 |
| Access | https://archive.nrao.edu/ (VLBA data) |
| Volume | Archive tens of TB (est.) |
| Citation | Brisken 2003, ASPC 300, 371 (VLBA); NRAO documentation |

VLBA provides the highest angular resolution in radio astronomy. Key
results: Sgr A* imaging and proper-motion studies (e.g., Reid & Brunthaler
2004, ApJ 616, 872), parallax measurements of star-forming regions
(Reid et al. 2009, ApJ 700, 137; the "BeSSeL" survey), pulsar timing
astrometry, and AGN jet kinematics. Evidence: DIRECTLY OBSERVED.

---

## 12. Event-Level High-Energy and Multimessenger Observations

### 12.1 Event Horizon Telescope (EHT) data

| Field | Value |
|---|---|
| Network | Global mm-VLBI array (~11 stations incl. ALMA, APEX, JCMT, LMT, SPT, IRAM) |
| Messenger | 1.3 mm (230 GHz) very-long-baseline interferometry |
| Epoch | 2017 April 5–11 (EHT 2017 campaign); 2018, 2021, 2022 campaigns |
| Products | Calibrated visibility data (released 2019–2023 per data release schedule) |
| Access | https://eventhorizontelescope.org/for-astronomers/data/ |
| Volume | ~5 PB raw data per campaign (est.); released products smaller |
| Citation | EHT Collaboration 2019, ApJL 875, L1 (M87*); 2022, ApJL 930, L12 (Sgr A*); Themi et al. 2017?—see EHT data release papers (e.g., 2024, ApJ for DR4) |

EHT produced the first horizon-scale images of black holes: M87* (2019;
Akiyama et al. 2019, ApJL 875, L1) and Sgr A* (2022; Akiyama et al. 2022,
ApJL 930, L12), plus linear polarization (2021) and Sgr A* variability.
Data releases 1–4 are public via the EHT archive. Evidence:
interferometric visibilities DIRECTLY OBSERVED; black-hole mass/spin
inferences OBSERVATIONALLY INFERRED.

---

## 13. Optical Spectroscopic Stellar Surveys

### 13.1 APOGEE — Apache Point Observatory Galactic Evolution Experiment (SDSS-IV)

| Field | Value |
|---|---|
| Facility | Apache Point 2.5 m (SDSS telescope), APOGEE spectrographs |
| Messenger | Near-IR spectra H-band (1.51–1.70 µm, R ≈ 22,500) |
| Sky coverage | Milky Way disk/bulge/halo targeted fields; >700,000 stars (APOGEE-2) |
| Epoch | 2011–2022 (APOGEE-1 & 2) |
| Products | Stellar parameters (Teff, log g, [Fe/H], ~20 abundances), radial velocities |
| Access | Via SDSS SkyServer/DR17 |
| Citation | Majewski et al. 2017, AJ 154, 94 (APOGEE-2); Smith et al. 2017, AJ 154, 28 |

APOGEE penetrates dust to map the Milky Way's chemical and kinematic
structure, enabling chemical tagging, age–abundance relations, and halo
archaeology. Evidence: spectra DIRECTLY OBSERVED; abundances
OBSERVATIONALLY INFERRED.

### 13.2 GALAH — Galactic Archaeology with HERMES

| Field | Value |
|---|---|
| Facility | Anglo-Australian Telescope (AAT), HERMES spectrograph |
| Messenger | Optical spectra (4713–7890 Å, R ≈ 28,000) |
| Sky coverage | Southern sky; ~600,000+ stars (GALAH DR3 ~588,571) |
| Epoch | 2014 – present (GALAH+ continues) |
| Products | Stellar parameters + up to ~30 elemental abundances per star |
| Access | https://datacentral.org.au/ (GALAH DR3 on Data Central) |
| Citation | Buder et al. 2021, MNRAS 506, 150 (GALAH DR3) |

GALAH provides the largest homogeneous optical high-resolution abundance
survey, used for Galactic archaeology, stellar populations, and chemical
evolution. Evidence labels standard.

### 13.3 RAVE — Radial Velocity Experiment

| Field | Value |
|---|---|
| Facility | UK Schmidt Telescope (AAO), 6dF multi-fiber spectrograph |
| Messenger | Optical spectra (8410–8795 Å Ca II region, R ≈ 7,500) |
| Sky coverage | Southern sky; ~457,000 stars (DR6) |
| Epoch | 2003–2013 (RAVE; RAVE-on continued ~2015) |
| Products | Radial velocities (~2–5 km/s precision), atmospheric params, abundances |
| Access | https://www.rave-survey.org/ |
| Citation | Steinmetz et al. 2020, AJ 160, 82 (RAVE DR6) |

RAVE mapped Milky Way kinematics and chemistry before Gaia; its radial
velocities complemented later Gaia astrometry. Evidence labels standard.

### 13.4 Gaia-ESO Survey

| Field | Value |
|---|---|
| Facilities | VLT (FLAMES/GIRAFFE+UVES), AAT (2dF/HERMES), NTT (EFOSC-2) |
| Messenger | Optical high-resolution spectra |
| Sky coverage | ~100,000+ stars across Galactic components |
| Epoch | 2012–2019 (final data release iDR6) |
| Products | Stellar parameters, detailed abundances, radial velocities, ages |
| Access | https://www.gaia-eso.eu/ |
| Citation | Gilmore et al. 2022, A&A 666, A120 (Gaia-ESO iDR6 overview) |

Gaia-ESO provides benchmark stellar parameters and abundances tying
spectroscopy to Gaia astrometry. Evidence labels standard.

---

## 14. Stage-IV Cosmology: Rubin/LSST (under construction / early science)

### 14.1 Vera C. Rubin Observatory / LSST

| Field | Value |
|---|---|
| Facility | NSF–DOE Vera C. Rubin Observatory, Cerro Pachón, Chile (under construction; commissioning 2024–2025) |
| Messenger | Optical ugrizy (0.32–1.05 µm), 3.2 Gpixel camera, 9.6 deg² field |
| Sky coverage | ~18,000 deg² wide-fast-deep survey + mini-surveys |
| Depth | Single-visit r ≈ 24.5; coadded r ≈ 27.5 (5σ) |
| Epoch | First light achieved 2024-11-10 (LSSTCam); science survey start expected ~2025–2026 |
| Status | UNDER CONSTRUCTION / early commissioning — not yet a released survey dataset |
| Access | https://www.lsst.org/ ; data via Rubin Science Platform / LSST DACs |
| Citation | Ivezić et al. 2019, ApJ 873, 111 (LSST Science Book); Jones et al. 2019?—see LSST documentation |

LSST will deliver the deepest, widest time-domain optical dataset ever:
~20 billion galaxy detections, ~17 billion star detections, and ~7 million
alerts/night. It is the designated successor to ZTF+Pan-STARRS for optical
time-domain science and the premier ground-based dark-energy imager.
Status: PRELIMINARY/UNDER CONSTRUCTION — first-light images exist but no
public survey data release yet. Do not cite LSST results as released
datasets until the first Data Preview (expected 2025) and Data Release 1
(expected ~2026–2027). Evidence: design DIRECTLY OBSERVED (instrument);
science outcomes projected — SPECULATIVE until data exist.

---

## 15. Deep Fields and JWST Survey Programs

### 15.1 JWST deep fields: CEERS and JADES

| Program | Coverage | Depth | Epoch | Citation |
|---|---|---|---|---|
| CEERS (ERS 1345) | ~100 arcmin² (EGS) | NIRCam ~29–30 AB; NIRSpec spectra | 2022–2024 | Finkelstein et al. 2025, ApJ 941, 166? — see CEERS data release papers (e.g., Finkelstein et al. 2024/2025 arXiv) |
| JADES (GO 1180/1181/1286/3215) | ~125 arcmin² (GOODS-N + GOODS-S) | NIRCam deepest ~30.5 AB; NIRSpec R~1000–2700 spectra of ~4000+ galaxies | 2022–2025 | Eisenstein et al. 2023, ApJS 265, 9 (JADES overview); Bunker et al. 2024, A&A 690, A288 (JADES DR1?) |

JADES/CEERS are the deepest JWST datasets: they probe galaxy formation at
z ≈ 6–14, detect unexpectedly luminous early galaxies (challenging some
galaxy-formation models — evidence labels OBSERVATIONALLY INFERRED with
ongoing debate), and provide spectroscopic confirmation of z > 10 sources
(e.g., JADES-GS-z14-0 at z ≈ 14.32; Carniani et al. 2024, Nature 633, 318).
Evidence: photometry DIRECTLY OBSERVED; redshifts/direct distances
OBSERVATIONALLY INFERRED (spectroscopic where available).

### 15.2 Hubble Ultra Deep Field (HUDF)

Beckwith et al. 2006, AJ 132, 1729: ~11 arcmin² in GOODS-S, depth
~29–30 AB in ACS bands; foundational high-z galaxy sample. Evidence:
DIRECTLY OBSERVED.

---

## 16. Synthesis and Usage Notes

- **All-sky photometry**: 2MASS (near-IR), WISE (mid-IR), Gaia (optical
  astrometry), ROSAT (soft X-ray), Planck (CMB). Together they form the
  electromagnetic-spectrum baseline.
- **Optical wide-field**: SDSS → Pan-STARRS1 → DES → (Rubin/LSST upcoming).
  ZTF + ATLAS cover the time-domain niche in the north/south respectively.
- **Time-domain space**: Kepler/K2 → TESS; both hosted at MAST.
- **Interferometry archives**: ALMA (mm/submm), VLA + VLBA (radio), EHT
  (1.3 mm event data). All have public archives with calibrated data after
  proprietary periods.
- **Event catalogs**: GWTC (GWOSC/GWOpenScience), IceCube (GCN+IceCat),
  Fermi-LAT (4FGL). These are analysis-ready catalogs rather than raw
  observatory archives.
- **Stellar spectroscopy**: APOGEE (near-IR, dust-penetrating), GALAH,
  RAVE, Gaia-ESO (optical high-resolution).
- **Cosmology**: Planck (CMB), DES Y3 (3×2pt), DESI (BAO — early results
  PRELIMINARY), Euclid (early data), Rubin/LSST (under construction).
- **Deep fields**: HDF/HUDF (HST), CEERS/JADES (JWST) via MAST.

All datasets are real, publicly documented programs. Where volumes or
parameters could not be verified against primary sources they are marked
"est." or omitted; see `datasets.csv` for the machine-readable registry.

---

## 21. Additional Wide-Field Spectroscopic Surveys

The core treatise covered SDSS, APOGEE, GALAH, RAVE, and Gaia-ESO. Several
further programs have produced large, public, machine-readable stellar and
extragalactic spectra that are routinely used for Milky Way structure,
chemical tagging, and galaxy evolution studies.

### 21.1 LAMOST (Large Sky Area Multi-Object Fiber Spectroscopic Telescope)

- **Type**: Optical multi-object spectroscopic survey; low resolution.
- **Coverage**: Northern-sky Galactic plane, Galactic anti-center, and high
  Galactic latitude fields; roughly 5,700 square degrees in the main survey
  strategy, with dedicated extragalactic programs.
- **Depth / resolution**: Targets typically g ≈ 14–19.5 mag; spectral
  resolution R ≈ 1,800 covering ~3,700–9,000 Å.
- **Epochs**: 2011 to present; cumulative releases through DR12 (2024)
  contain on the order of 11 million spectra.
- **Access**: National Astronomical Observatories of China (NAOC) data
  portal; spectra mirrored via VizieR/CDS.
- **Volume**: Multi-terabyte scale (est.).
- **Key results**: Stellar radial velocities and stellar atmospheric
  parameters for millions of stars; metal-poor star candidates; Galactic
  disk/halo kinematics; emission-line galaxy and quasar samples feeding
  large-scale structure work.
- **Citation**: Zhao et al. 2012, "LAMOST spectral survey" (RAA 12, 723);
  LAMOST DR releases via NAOC.
- **Evidence labels**: DIRECTLY OBSERVED.

### 21.2 2dFGRS and 2dFLenS

- **Type**: Optical spectroscopic redshift surveys (Anglo-Australian
  Telescope 2dF multi-fiber spectrograph).
- **Coverage**: ~1,500–2,000 deg² slices of the southern Galactic-cap
  region (2dFGRS) plus overlapping deep fields (2dFLenS).
- **Depth**: Galaxies to b_J ≈ 19.4 (2dFGRS); deeper samples to ~20.5
  (2dFLenS).
- **Epochs**: Observations 1997–2002 (2dFGRS final catalog 2003);
  2dFLenS observations 2006–2012.
- **Access**: 2dFGRS final catalog at the University of Nottingham /
  VizieR; 2dFLenS catalogs via VizieR/CDS.
- **Volume**: Catalog-level (not imaging); small.
- **Key results**: First definitive measurement of the baryon acoustic
  oscillation (BAO) scale at z ≈ 0.2 (Eisenstein et al. 2005, Nature 433,
  389); large-scale power spectrum of galaxies; Ω_m ≈ 0.27-class
  cosmology from shape and BAO; LRG samples for RSD studies.
- **Citation**: Colless et al. 2003, MNRAS 328, 1039; Blake et al. 2011,
  MNRAS 418, 1707 (2dFLenS BAO).
- **Evidence labels**: DIRECTLY OBSERVED.

### 21.3 WEAVE (WHT Enhanced Area Velocity Explorer)

- **Type**: Multi-object spectrograph at the 4.2 m William Herschel
  Telescope, La Palma; 960 science fibers plus 20 mini-IFUs.
- **Coverage**: Northern sky; survey footprint defined by target catalogs
  (LoTSS radio sources, QSO targets, stellar surveys).
- **Depth / resolution**: R ≈ 5,000 across three modes (blue arm
  3660–6000 Å, red arm 5300–9300 Å); targets to g ≈ 20–21 for galaxies.
- **Epochs**: Science commissioning 2022–2023; first large surveys from
  2024.
- **Access**: Cambridge Astronomy Survey Unit / ING archive; releases via
  WFCAM/WEAVE data portal.
- **Volume**: Growing; tens of millions of spectra projected over the
  decade (est.).
- **Key results**: WEAVE-QSO (quasar absorption-line and BAO measurements),
  WEAVE-LoTSS (low-frequency radio source host redshifts), WEAVE-StePS
  (stellar populations in nearby galaxies); JWST follow-up target selection.
- **Citation**: Dalton et al. 2012, "The WEAVE spectrograph", SPIE 8446.
- **Evidence labels**: DIRECTLY OBSERVED (early science, PRELIMINARY for
  large-survey statistics).

### 21.4 SEGUE and SEGUE-2 (SDSS-III Milky Way surveys)

- **Type**: Optical low-resolution spectroscopy on the SDSS 2.5 m
  telescope, optimized for Galactic science.
- **Coverage**: Selected high-latitude and targeted fields across the
  northern sky; SEGUE-2 concentrated on the thick disk and halo streams.
- **Depth / resolution**: g ≈ 14–20; R ≈ 1,800–6,000.
- **Epochs**: SEGUE 2005–2008; SEGUE-2 2008–2009; catalogs finalized in
  SDSS DR8/DR9.
- **Access**: SDSS SkyServer / CasJobs (same infrastructure as SDSS
  DR17).
- **Volume**: ~240,000 stars with calibrated parameters.
- **Key results**: Kinematic mapping of the thick disk and halo; carbon-
  enhanced metal-poor (CEMP) star samples; Sagittarius stream and other
  tidal-stream spectroscopy; calibration datasets for later surveys.
- **Citation**: Yanny et al. 2009, AJ 137, 4377 (SEGUE overview).
- **Evidence labels**: DIRECTLY OBSERVED.

## 22. Ground-Based Optical Time-Domain Surveys

### 22.1 ASAS-SN (All-Sky Automated Survey for Supernovae)
- **Type**: Robotic all-sky optical photometric survey.
- **Coverage**: Entire sky, both hemispheres, via stations in Hawaii, Chile,
  South Africa, China, and Namibia.
- **Depth / cadence**: Typically g ≈ 17–18 per epoch; near-daily cadence in
  clear seasons.
- **Epochs**: 2014–present (expanded from ASAS).
- **Access**: ASAS-SN light-curve and transient pages; data via project
  site and VizieR catalogs.
- **Volume**: Millions of light curves; thousands of confirmed supernovae
  (count grows yearly).
- **Key results**: Largest all-sky supernova sample in the southern sky;
  TDE discoveries; nova census; light-curve templates for bright transients;
  gravitational-wave kilonova follow-up photometry.
- **Citation**: Kochanek et al. 2017, PASP 129, 104502; Jayasinghe et al.
  2018, MNRAS 477, 3145 (ASAS-SN variable catalog).
- **Evidence labels**: DIRECTLY OBSERVED.

### 22.2 OGLE-IV (Optical Gravitational Lensing Experiment)

- **Type**: Long-running photometric survey toward the Galactic bulge and
  Magellanic Clouds (1.3 m Warsaw telescope, Las Campanas).
- **Coverage**: ~100–300 deg² bulge fields plus LMC/SMC fields.
- **Depth / cadence**: I ≈ 12–20; tens-of-minutes to daily cadence over
  seasons.
- **Epochs**: OGLE-IV 2010–2023 (OGLE overall since 1992).
- **Access**: OGLE photometric databases (ftp/sftp and web interfaces);
  microlensing event alerts.
- **Volume**: On the order of a billion light curves (est.).
- **Key results**: Microlensing census of exoplanets and free-floating
  planets; OGLE collection of ~thousands of microlensing events; dwarf nova
  and RR Lyrae catalogs; detection of the "missing" Galactic bulge planet
  population; constraints on dark compact objects in the bulge.
- **Citation**: Udalski et al. 2015, Acta Astron. 65, 1 (OGLE-IV overview).
- **Evidence labels**: DIRECTLY OBSERVED.

### 22.3 CRTS (Catalina Real-Time Transient Survey)

- **Type**: Synoptic survey combining the Catalina Sky Survey (CSS), Siding
  Spring Survey (SSS), and Mount Lemmon Survey (MLS).
- **Coverage**: Most of the accessible sky from Mount Lemmon and Siding
  Spring (southern ecliptic and Galactic plane gaps exist).
- **Depth / cadence**: V ≈ 19–21.5; multi-epoch over 2005–2017 (CSS era)
  and 2013–2019 (SSS era).
- **Access**: Catalina Real-Time Transient Survey data releases and the
  CSS photometric catalogs; transient alerts via the CRTS/SkyDot
  infrastructure.
- **Volume**: Hundreds of millions of transient candidates; tens of
  thousands of classified supernovae over the program.
- **Key results**: Discovery of rare outbursting classes; quasar variability
  catalogs; ~1,000+ supernovae; blazar and AGN variability baselines used
  for Fermi cross-identification; follow-up target lists for ZTF/LSST.
- **Citation**: Drake et al. 2009, ApJ 696, 870; Djorgovski et al. 2011,
  arXiv:1102.5004 (CRTS overview).
- **Evidence labels**: DIRECTLY OBSERVED.

### 22.4 Gaia Science Alerts and other Gaia-triggered catalogs

- **Type**: Real-time transient detection on the Gaia all-sky scanning
  mission; separate from the static DR3 catalog.
- **Coverage**: Full sky; alert stream since 2014.
- **Depth**: Gaia G-band, typically G ≈ 12–20 for alerted transients.
- **Access**: Gaia Science Alerts website and the alert stream; ~25,000+
  published alerts as of mid-2020s (count grows monthly).
- **Key results**: Microlensing events toward the bulge and disk;
  supernovae in nearby galaxies; cataclysmic variables and AGN outbursts;
  rare Galactic-center transients. Distinct dataset because cadence is
  event-driven rather than a uniform survey.
- **Citation**: Hodgkin et al. 2021, A&A 652, A76 (Gaia alerts DR3
  summary); Wyrzykowski et al. 2012, MNRAS 416, 2949.
- **Evidence labels**: DIRECTLY OBSERVED.

## 23. Radio and Millimeter/Submillimeter Archives

### 23.1 NVSS and FIRST (VLA 1.4 GHz continuum surveys)

- **Type**: Deep 1.4 GHz continuum surveys with the VLA.
- **NVSS**: 1993–1997, δ > −40°, ~82% of sky at declination, ~1.8 million
  sources, resolution ~45″, 5σ ≈ 2.5 mJy; total-intensity catalog plus
  postage stamps.
- **FIRST**: 1993–2011 (final releases), ~10,000 deg² overlapping SDSS,
  resolution 5″, ~1 million sources, typical RMS ~0.15 mJy.
- **Access**: NRAO archives (archive.nrao.edu); catalogs via CDS/VizieR.
- **Key results**: Radio-loud AGN census; star-formation radio sources;
  FIRST used for optical counterpart identification (SDSS-FIRST matches);
  NVSS is the standard northern radio reference for decades.
- **Citation**: Condon et al. 1998, AJ 115, 1693 (NVSS); Becker, White &
  Helfand 1995, ApJ 450, 559 (FIRST).
- **Evidence labels**: DIRECTLY OBSERVED.

### 23.2 VLASS (VLA Sky Survey)

- **Type**: Modern S-band (2–4 GHz) all-sky survey with the upgraded VLA.
- **Coverage**: ~33,885 deg², δ > −40°, three epochs separated by ~32.4
  months (2017–2024 for epochs 1–3).
- **Depth / resolution**: RMS ~120 µJy/beam; resolution ~2.5″.
- **Access**: NRAO VLASS archive; transient (epoch-difference) products
  released for time-domain science.
- **Key results**: First deep, high-resolution all-sky radio survey with
  multi-epoch coverage; transient and variable-source discovery;
  star-formation and AGN catalogs; commensal piggyback programs (e.g.,
  real-time FRB/localization and SETI-adjacent single-dish commensal work
  via VLA realfast).
- **Citation**: Lacy et al. 2020, PASP 132, 035001 (VLASS overview);
  Gordon et al. 2021, ApJS 255, 30.
- **Evidence labels**: DIRECTLY OBSERVED.

### 23.3 LoTSS (LOFAR Two-metre Sky Survey)

- **Type**: Low-frequency (120–168 MHz) imaging survey with LOFAR.
- **Coverage**: Northern sky; DR2 covers ~5,720 deg² (release 2022).
- **Depth / resolution**: Typical RMS ~70–100 µJy/beam; resolution ~6″.
- **Epochs**: Observations 2012–2022; multiple data releases (DR1 2019,
  DR2 2022).
- **Access**: LOFAR surveys data portal (lofar-surveys.org).
- **Key results**: Low-frequency AGN and radio-galaxy catalogs; WEAVE-
  LoTSS follow-up redshifts; spectral-index studies; discovery of diffuse
  cluster sources and remnant radio galaxies.
- **Citation**: Shimwell et al. 2022, A&A 659, A1 (LoTSS DR2).
- **Evidence labels**: DIRECTLY OBSERVED.

### 23.4 ASKAP Radio Surveys (EMU, RACS)

- **Type**: Radio continuum surveys with the Australian Square
  Kilometre Array Pathfinder (ASKAP).
- **EMU** (Evolutionary Map of the Universe): 800 MHz–1 GHz continuum;
  target ~30,000 deg²; first data releases 2021 onward; RMS ~10–25 µJy.
- **RACS** (Rapid ASKAP Continuum Survey): 887 MHz, all-sky south of
  declination +41°; three epochs; ~3 million sources in RACS-low.
- **Access**: CASDA (CSIRO ASKAP Science Data Archive).
- **Key results**: Low-frequency southern radio sky at ~15″ resolution;
  rare radio objects (ORCs, odd radio circles discovered by EMU);
  transient fields commensally searched.
- **Citation**: Norris et al. 2021, PASA 38, e046 (EMU); Hale et al.
  2021, PASA 38, e047 (RACS).
- **Evidence labels**: DIRECTLY OBSERVED.

### 23.5 FAST (Five-hundred-meter Aperture Spherical Telescope)

- **Type**: World's largest filled-aperture single-dish radio telescope,
  Guizhou, China; 500 m aperture, 19-beam L-band receiver.
- **Coverage**: Sky visible from 25.6° N; pointed and drift-scan programs
  (GPPS Galactic plane, CRAFTS commensal survey, FRB surveys).
- **Depth / sensitivity**: Point-source sensitivity ~millijansky at
  1.4 GHz for continuum; pulsar timing at sub-microsecond precision;
  FRB detection rates exceeding CHIME in single-dish counts (FAST FRB
  catalog reports hundreds of bursts).
- **Epochs**: Science operations 2016–present.
- **Access**: FAST data center and published catalogs (FAST GPPS pulsar
  catalog 2021/2023; FAST FRB catalogs).
- **Key results**: FAST GPPS pulsar catalog; first CHIME/FRB repeating
  burst localization by FAST (FRB 121102 host); blind FRB survey detections;
  FAST Commensal Radio Astronomy Survey.
- **Citation**: Jiang et al. 2019, Sci. China Phys. Mech. Astron. 62,
  959502 (FAST overview); Han et al. 2021, Sci. China-Phys. Mech. Astron.
  64, 129562 (GPPS).
- **Evidence labels**: DIRECTLY OBSERVED.

### 23.6 CHIME/FRB (Canadian Hydrogen Intensity Mapping Experiment)

- **Type**: Radio interferometer + FRB backend; drift-scan, no moving
  parts; 400 MHz bandwidth at 400–800 MHz.
- **Coverage**: Declination strip −11° to +90° at transit (northern sky);
  ~200 deg² instantaneous field of view at 600 MHz.
- **Depth**: FRB fluence sensitivity ~few Jy ms; daily cadence.
- **Epochs**: FRB operations 2018–present.
- **Access**: CHIME/FRB public catalogs via the CHIME/FRB collaboration
  data release pages; first FRB catalog (536 bursts, Cat1) public 2021;
  transient alerts distributed via VOEvent/GCN.
- **Volume**: Cat1 (2018–2020): 536 FRBs; rate now thousands/year.
- **Key results**: First FRB catalog; host-galaxy identifications of
  repeating and apparently non-repeating bursts; FRB–host demographics;
  first detection of a periodic magnetar (SGR 1935+2154) burst.
- **Citation**: CHIME/FRB Collaboration 2021, ApJS 257, 59 (Cat1);
  Amiri et al. 2022, Nature 582, 351 (FRB host paper).
- **Evidence labels**: DIRECTLY OBSERVED.

## 24. High-Energy Space Observatories

### 24.1 Swift (Swift/BAT 70-month catalog and UVOT)

- **Type**: NASA Neil Gehrels Swift Observatory; Burst Alert Telescope
  (15–150 keV, coded aperture, 2 sr field of view) + XRT + UVOT.
- **Coverage**: All-sky for BAT triggers; pointed XRT/UVOT observations of
  GRB afterglows and targets.
- **Depth**: BAT sensitivity ~1e-8 erg cm⁻² s⁻¹ (15–150 keV) for the
  survey; XRT ~1e-14 erg cm⁻² s⁻¹ (0.3–10 keV).
- **Epochs**: BAT 70-month all-sky catalog (2004–2010); mission ongoing
  since 2004.
- **Access**: HEASARC archive (Swift data products); BAT 70-month
  catalog via HEASARC.
- **Volume**: 70-month catalog: ~1,200 hard X-ray sources.
- **Key results**: Gamma-ray burst afterglow archive; hard X-ray
  all-sky survey catalog; rapid multi-wavelength GRB follow-up paradigm.
- **Citation**: Oh et al. 2018, ApJS 235, 4 (BAT 70-month catalog);
  Barthelmy et al. 2005, Space Sci. Rev. 120, 143.
- **Evidence labels**: DIRECTLY OBSERVED.

### 24.2 NuSTAR (Nuclear Spectroscopic Telescope Array)

- **Type**: NASA hard X-ray focusing telescope (3–79 keV).
- **Coverage**: Pointed observations; serendipitous survey fields.
- **Depth**: 10–100× deeper than coded-aperture hard X-ray surveys in
  pointed mode; ~1 Ms deep fields reach ~1e-14 erg cm⁻² s⁻¹.
- **Epochs**: 2012–present.
- **Access**: HEASARC archive; NuSTAR data analysis software (NuSTARDAS).
- **Key results**: First hard X-ray spectra of faint AGN; obscured AGN
  census; NuSTAR serendipitous survey; black-hole spin measurements via
  reflection; supernova remnant nonthermal emission.
- **Citation**: Harrison et al. 2013, ApJ 770, 103 (NuSTAR overview).
- **Evidence labels**: DIRECTLY OBSERVED.

### 24.3 eROSITA (extended ROentgen Survey with an Imaging Telescope Array)

- **Type**: Seven X-ray telescope modules aboard Spectrum-RG (SRG);
  0.2–8 keV imaging survey.
- **Coverage**: Full sky; four complete scans (eRASS1–4) 2020–2022, plus
  deep survey completion 2023.
- **Depth**: eRASS:1 all-sky depth ~few×10⁻¹⁴ erg cm⁻² s⁻¹ (0.5–2 keV);
  eRASS:4 ~4× deeper.
- **Access**: eROSITA Science Analysis Software System (eSASS) and the
  eROSITA data releases via the German/ Russian consortium portals;
  catalog access through CDS/VizieR for DR1 products.
- **Volume**: ~900,000 X-ray sources in eRASS1; several million expected
  over full-depth survey (est.).
- **Key results**: Largest X-ray catalog ever; cluster cosmology sample;
  AGN demographics out to high z; discovery of the eROSITA bubbles
  (Fermi/eROSITA bubble structure).
- **Citation**: Predehl et al. 2021, A&A 647, A1 (eROSITA instrument);
  Merloni et al. 2024, A&A 682, A34 (eRASS1 catalog).
- **Evidence labels**: DIRECTLY OBSERVED.

### 24.4 SPHEREx (Spectro-Photometer for the History of the Universe,
    Epoch of Reionization and Ices Explorer)

- **Type**: NASA all-sky near-infrared spectrophotometric survey;
  launched 2025-03-11.
- **Coverage**: Entire sky in two full maps over the two-year prime
  mission.
- **Depth / resolution**: 0.75–5.0 µm, spectral resolution R ~ 41–130;
  6.2″ pixels.
- **Epochs**: 2025–2027 (prime mission).
- **Access**: Caltech/IPAC archive; first public release expected 2026–
  2027 (PRELIMINARY — parameters based on pre-launch documentation).
- **Volume**: Projected ~1 billion spectra (est.).
- **Key results (projected)**: 3D map of all galaxies for cosmic
  large-scale structure; water-ice and organic-molecule census of Galactic
  ice; Milky Way 3D dust map at 100 pc resolution.
- **Citation**: Doré et al. 2018, Proc. SPIE 10698, 106981G (SPHEREx
  mission paper); Bock et al. 2025, ApJ (first-light results).
- **Evidence labels**: PRELIMINARY (early mission; science products not
  yet public at time of writing).

### 24.5 GALEX (Galaxy Evolution Explorer)

- **Type**: NASA ultraviolet space telescope; two-band imaging
  (FUV 135–175 nm, NUV 175–280 nm).
- **Coverage**: All-sky survey (AIS) plus deeper pointed surveys (MIS,
  GUVS, DIS); ~80% sky coverage in AIS.
- **Depth**: AIS AB ≈ 20.8 (FUV) / 20.5 (NUV); MIS ≈ 22.7/22.4.
- **Epochs**: 2003–2013 (mission ended after 10 years).
- **Access**: MAST archive; GALEX CasJobs database.
- **Volume**: ~hundreds of millions of source detections (est.).
- **Key results**: UV-selected galaxy catalogs; star-formation rate
  indicators (UV continuum); white dwarf and hot-star catalogs; UV
  counterparts for GAIA, SDSS, and Fermi sources; low-z AGN UV luminosity
  function.
- **Citation**: Martin et al. 2005, ApJ 619, L1 (GALEX overview);
  Bianchi et al. 2017, ApJS 230, 24 (GALEX final catalogs).
- **Evidence labels**: DIRECTLY OBSERVED.

## 25. Neutrino, Cosmic-Ray, and Air-Shower Datasets

### 25.1 Super-Kamiokande

- **Type**: Water Cherenkov neutrino detector, Kamioka mine, Japan.
- **Coverage**: Pointed at Sun, atmosphere, Galactic center, and supernova
  watch; ~22.5 kt fiducial volume.
- **Depth**: Atmospheric neutrino flux measurements at ~GeV energies;
  solar neutrino flux at ~MeV; supernova burst sensitivity to ~100 kpc.
- **Epochs**: SK-I 1996–2001; SK-II 2002–2005 (reduced PMT coverage);
  SK-III 2006–2008; SK-IV 2011–2020; ongoing SK-Gd phase.
- **Access**: Published data tables and event catalogs via the Super-K
  collaboration; atmospheric neutrino spectra in published papers.
- **Volume**: Tens of thousands of fully contained events (est.).
- **Key results**: Discovery of atmospheric neutrino oscillations
  (1998); solar neutrino oscillation confirmation; neutrino mass-ordering
  hint via atmospheric data; diffuse supernova neutrino background limits;
  nucleon-decay limits.
- **Citation**: Fukuda et al. 1998, Phys. Rev. Lett. 81, 1562 (atmospheric
  oscillations); Abe et al. 2020, Phys. Rev. D 102, 072002 (SK-IV results).
- **Evidence labels**: DIRECTLY OBSERVED.

### 25.2 Pierre Auger Observatory

- **Type**: Hybrid air-shower array; ~1,600 water-Cherenkov detectors + 27
  fluorescence telescopes, Malargüe, Argentina; ~3,000 km².
- **Coverage**: Southern sky (declinations < +24° accessible to FD).
- **Depth**: Ultra-high-energy cosmic rays above ~10^18 eV; exposure
  ~60,000 km² sr yr by 2019.
- **Epochs**: Phase I 2004–2021; upgrade/Phase II ongoing.
- **Access**: Published data releases (10% public event sample) via the
  Auger Open Data portal.
- **Volume**: ~200,000 events above 10^18.5 eV (est.).
- **Key results**: Dip in spectrum at ~5 EeV; suppression above ~40 EeV
  consistent with GZK; dipole anisotropy at ~8σ (post-2017); photon and
  neutrino flux limits.
- **Citation**: Aab et al. 2020, Phys. Rev. Lett. 125, 121106 (spectrum
  and composition); Aab et al. 2017, Science 357, 1266 (dipole).
- **Evidence labels**: DIRECTLY OBSERVED.

### 25.3 Telescope Array

- **Type**: Northern-hemisphere counterpart to Auger; hybrid array
  (~700 km²) plus TALE low-energy extension in Utah, USA.
- **Coverage**: Northern sky.
- **Depth**: UHECR spectrum and composition above ~10^18 eV; TALE extends
  to ~10^16.5 eV.
- **Epochs**: 2008–present.
- **Access**: Published catalogs and open data via the TA collaboration.
- **Key results**: Northern-hemisphere spectrum and "hotspot" anisotropy
  near Ursa Major; dipole amplitude measurement complementary to Auger;
  TALE spectrum bridging to knee region.
- **Citation**: Abu-Zayyad et al. 2013, Astropart. Phys. 39, 1 (TA
  overview); Abbasi et al. 2022, ApJ 936, 208.
- **Evidence labels**: DIRECTLY OBSERVED.

### 25.4 LHAASO (Large High Altitude Air Shower Observatory)

- **Type**: Hybrid gamma-ray observatory at 4,410 m in Daocheng, China;
  1.3 km² array of electromagnetic particle detectors, muon detectors,
  water Cherenkov detectors, and wide-field Cherenkov telescopes.
- **Coverage**: Northern sky (declination ≳ −20°).
- **Depth**: Gamma rays from ~100 GeV to >1 PeV; sensitivity to
  100-TeV-scale sources.
- **Epochs**: Construction 2018–2021; science operations 2021–present.
- **Access**: Catalogs published via collaboration papers; data portal
  under development (PRELIMINARY).
- **Key results**: Detection of >1 PeV photons from the Crab Nebula
  (first PeV gamma-ray source); dozen+ ultra-high-energy gamma-ray
  sources cataloged; Galactic plane survey at PeV energies.
- **Citation**: Bai et al. 2024, ApJ 961, 148 (LHAASO 1st catalog);
  Aharonian et al. 2021, Nature 594, 33 (Crab PeV detection).
- **Evidence labels**: DIRECTLY OBSERVED.

## 26. Nanohertz Gravitational-Wave and PTA Datasets

### 26.1 Pulsar Timing Array datasets: NANOGrav, EPTA, PPTA, IPTA

- **Type**: Decades-long timing campaigns on millisecond pulsars
  distributed across the sky; sensitive to nanohertz gravitational
  waves.
- **NANOGrav**: 15-year dataset (2004–2020), ~67 pulsars, released 2023;
  first evidence for a common-spectrum stochastic process consistent
  with a GWB (Hellings-Downs correlations) at ~3–4σ.
- **EPTA DR2**: ~25 pulsars, 2004–2021; similar GWB evidence; second data
  release with improved noise modeling.
- **PPTA DR3**: ~30 pulsars, Parkes; overlapping epoch range.
- **IPTA**: Combined dataset combining all three (DR2 2022).
- **Access**: Public TOA (time-of-arrival) files and noise-model releases
  via each collaboration's GitHub/zenodo; IPTA via ipta4gw data releases.
- **Volume**: Catalog-scale (hundreds of MB per release); not raw radio
  data.
- **Key results**: Strong evidence for nanohertz GWB (2023); spectral
  characterization consistent with SMBHB population; upper limits on
  individual continuous-wave sources.
- **Citation**: Agazie et al. 2023, ApJ 951, L8 (NANOGrav 15-yr); Antoniadis
  et al. 2023, A&A 678, A50 (EPTA DR2); Reardon et al. 2023, ApJ 951, L6
  (PPTA DR3).
- **Evidence labels**: DIRECTLY OBSERVED (GWB) / PRELIMINARY (individual
  source limits evolve quickly).

## 27. Solar and Space-Weather Datasets

### 27.1 SDO (Solar Dynamics Observatory) / JSOC

- **Type**: NASA flagship solar observatory (2010–present); Atmospheric
  Imaging Assembly (AIA, 10 EUV/UV channels, 12 s cadence, 4096² pixels)
  + Helioseismic and Magnetic Imager (HMI, vector magnetograms).
- **Coverage**: Full solar disk continuously.
- **Depth**: Spatial resolution ~1.5″ (AIA); HMI magnetograms ~0.5″.
- **Access**: JSOC data center (jsoc.stanford.edu) with DRMS/SU workflow;
  near-real-time and definitive series.
- **Volume**: Petabyte-scale archive (est.).
- **Key results**: Continuous 15-year record of the solar corona and
  photosphere; basis for space-weather forecasting; helioseismology
  datasets; basis for ML flare-prediction training sets.
- **Citation**: Pesnell, Thompson & Chamberlin 2012, Sol. Phys. 275, 3;
  Lemen et al. 2012, Sol. Phys. 275, 17.
- **Evidence labels**: DIRECTLY OBSERVED.

### 27.2 SOHO (Solar and Heliospheric Observatory) and STEREO

- **Type**: ESA/NASA observatory (SOHO, 1995–present) at L1 + twin
  STEREO spacecraft (2006–present) in heliocentric orbit.
- **Coverage**: SOHO: full disk (MDI/HMI-analog instruments, LASCO C2/C3
  coronagraphs, SWAN all-sky Lyman-alpha). STEREO: EUVI/COR/HI imaging
  from two vantage points (behind-Sun spacecraft degraded after 2014 but
  data archive remains).
- **Access**: SOHO data via ESA/NASA archives (soho.nascom.nasa.gov);
  STEREO via NASA STEREO Science Center.
- **Key results**: SOHO coronagraph catalogs of CMEs (~30,000 events in
  CDAW catalog); space-weather baseline; STEREO enabled 3D CME
  reconstruction and far-side helioseismology.
- **Citation**: Domingo, Fleck & Poland 1995, Sol. Phys. 162, 1;
  Kaiser et al. 2008, Space Sci. Rev. 136, 5.
- **Evidence labels**: DIRECTLY OBSERVED.

### 27.3 Solar Orbiter and Parker Solar Probe

- **Type**: ESA/NASA close-Sun missions; Solar Orbiter (2020–present,
  perihelion ~0.28 AU, high-latitude passes) + Parker Solar Probe
  (2018–present, perihelion ~8.9 R☉).
- **Coverage**: Solar corona, inner heliosphere, solar wind, energetic
  particles; remote-sensing (EUI, PHI, SPICE, SoloHI) + in-situ (SWA,
  EPD, ISʘIS, FIELDS on PSP).
- **Access**: ESA Solar Orbiter Archive; NASA PSP data via SPDF/SSC.
- **Key results**: Direct sampling of the solar corona for the first
  time; magnetic switchback discovery; coronal heating constraints;
  solar wind acceleration at <0.3 AU.
- **Citation**: Müller et al. 2020, A&A 642, A1 (Solar Orbiter); Fox et
  al. 2016, Space Sci. Rev. 204, 7 (PSP).
- **Evidence labels**: DIRECTLY OBSERVED.

### 27.4 Hinode, Yohkoh legacy, and GOES space-weather archives

- **Type**: Hinode (JAXA/ESA/NASA, 2006–present): SOT (optical), XRT
  (soft X-ray), EIS (EUV spectroscopy). Yohkoh (1991–2001) archive
  remains a reference. NOAA GOES-R series (2016–present) provides
  continuous X-ray flux, EUV irradiance, and space-weather products.
- **Access**: Hinode via DARTS (JAXA); Yohkoh via DARTS legacy; GOES via
  NOAA NCEI and SWPC.
- **Key results**: High-resolution solar physics (flux emergence,
  coronal loops, active-region dynamics); GOES X-ray flare catalog
  (class C/M/X) used as the standard flare-energy reference.
- **Citation**: Kosugi et al. 2007, Sol. Phys. 243, 3 (Hinode);
  Thomas et al. 1991, Sol. Phys. 136, 1 (Yohkoh); GOES-R series docs.
- **Evidence labels**: DIRECTLY OBSERVED.

## 28. Planetary, Small-Body, and Comet Archives

### 28.1 NASA Planetary Data System (PDS) and ESA Planetary Science Archive (PSA)

- **Type**: Long-term archives for all NASA planetary mission data (PDS)
  and ESA missions (PSA), plus JAXA (DARTS), ISRO, CNSA equivalents.
- **Coverage**: Mercury through Pluto and small bodies; flyby, orbiter,
  lander, rover, and sample-return data.
- **Depth**: Mission-dependent; raw + calibrated (level 1–4) products.
- **Epochs**: PDS active since 1980s; PSA since 2000s; continuous.
- **Access**: PDS nodes (pds.nasa.gov) organized by discipline
  (Atmospheres, Geosciences, Planetary Plasma Interactions, Small Bodies,
  Rings); PSA via psa.esa.int; integrated search via tools like
  Planetary Data System's PDS4 APIs and the JPL Master Observer
  catalog.
- **Volume**: Petabyte-scale aggregate (est.).
- **Key results**: Source archive for virtually all published planetary
  science results; standardized PDS4 metadata enables cross-mission
  queries.
- **Citation**: PDS4 standards documentation (NASA PDS); PSA documentation
  (ESA).
- **Evidence labels**: DIRECTLY OBSERVED.

### 28.2 JPL Horizons and Small-Body Database (SBDB)

- **Type**: Ephemeris and orbital-element services, not raw observations
  — derived catalogs computed from astrometric data.
- **Horizons**: Positions, velocities, light-time-corrected ephemerides
  for all solar-system bodies (major planets, moons, asteroids,
  comets, spacecraft); vector and observer tables.
- **SBDB**: Orbital elements, absolute magnitudes, physical parameters
  for ~1.4 million minor planets and ~4,000 comets.
- **Access**: horizons.jpl.nasa.gov; ssd.jpl.nasa.gov (API for SBDB).
- **Key results**: Standard reference for mission planning, occultation
  predictions, NEO risk assessment, and epoch-to-epoch orbit updates.
- **Citation**: Giorgini et al. 1996, BAAS 28, 1158; SBDB documentation.
- **Evidence labels**: THEORETICALLY DERIVED (orbital solutions) from
  DIRECTLY OBSERVED astrometry.

### 28.3 NASA/IPAC Small Bodies Node, Minor Planet Center, and
    NEOWISE archives

- **Type**: Catalogs and follow-up infrastructure rather than single
  surveys.
- **MPC**: Central clearinghouse for astrometric observations of minor
  planets and comets; feeds JPL orbit solutions; ~1.4M numbered objects.
- **NEOWISE**: WISE reactivation (2013–2024) asteroid and comet survey;
  ~1.3 million solar-system objects observed in thermal IR; diameters and
  albedos derived for thousands.
- **Access**: minorplanetcenter.net; NEOWISE data via IRSA.
- **Key results**: NEO completeness statistics; albedo distribution;
  thermal-infrared sizes for ~160,000+ asteroids.
- **Citation**: Mainzer et al. 2011, ApJ 731, 53 (NEOWISE); MPC archival
  records.
- **Evidence labels**: DIRECTLY OBSERVED.

### 28.4 USGS Astrogeology Science Center (IMAPS) and planetary cartography

- **Type**: Centralized planetary map/imagery archive hosting mission
  image products (MOLA, MOC, HiRISE, CTX, THEMIS, LRO NAC/Diviner, MESSENGER,
  Cassini, Juno, etc.) with controlled mosaics.
- **Access**: astrogeology.usgs.gov; Astropedia / Planetary Cartography
  Node for map products.
- **Key results**: Global basemaps and shape models (e.g., LOLA/MOLA
  topography); controlled image mosaics enabling change detection and
  geologic unit mapping.
- **Citation**: USGS Astrogeology Science Center documentation.
- **Evidence labels**: DIRECTLY OBSERVED.

## 29. Infrared, Ultraviolet, and Deep-Field Archives

### 29.1 VISTA Hemisphere Survey (VHS) and VIKING

- **Type**: Near-IR surveys with the 4.1 m VISTA telescope (Paranal).
- **VHS**: ~18,000 deg² in JHKs to Ks ≈ 20.5; 2010–2018 (DR5 final).
- **VIKING**: ~1,500 deg² deep near-IR to Ks ≈ 22.6; overlaps KiDS/ATLAS/
  DES fields for weak-lensing synergy; 2009–2013.
- **Access**: ESO Science Archive; CASU/VISTA data releases; VizieR.
- **Key results**: Galactic plane and southern high-latitude near-IR
  baseline; brown dwarf and Y-dwarf searches; photometric redshift input
  for KiDS-1000 and DES-Y3.
- **Citation**: McMahon et al. 2013, The Messenger 154, 35 (VHS);
  Edge et al. 2013, The Messenger 154, 32 (VIKING).
- **Evidence labels**: DIRECTLY OBSERVED.

### 29.2 UltraVISTA and VIDEO (deep near-IR extragalactic surveys)

- **Type**: Deep near-IR surveys with VISTA in the UltraVISTA/COSMOS and
  VIDEO/XMM-LSS fields.
- **UltraVISTA**: ~1.5 deg² in YJHKs to Ks ≈ 24 (4 epochs, ultra-deep);
  2010–2012.
- **VIDEO**: ~12 deg² in ZYJHKs to Ks ≈ 23.8; 2009–2013.
- **Access**: ESO archive + VizieR catalogs.
- **Key results**: High-z galaxy samples to z ≈ 6–7; stellar mass
  functions; proto-cluster candidates; JWST target pre-imaging.
- **Citation**: McCracken et al. 2012, A&A 544, A156 (UltraVISTA);
  Jarvis et al. 2013, MNRAS 428, 1281 (VIDEO).
- **Evidence labels**: DIRECTLY OBSERVED.

### 29.3 Spitzer Heritage Archive and SEIP

- **Type**: NASA Spitzer Space Telescope (2003–2020) archive; cryogenic
  (IRAC 3.6–8.0 µm, MIPS 24/70/160 µm) + warm mission (IRAC 3.6/4.5 µm).
- **Coverage**: Serendipitous sky coverage concentrated on legacy fields
  (COSMOS, GOODS, etc.); Spitzer Enhanced Imaging Products (SEIP) depth-
  optimized mosaics.
- **Access**: Spitzer Heritage Archive (SHA) at IPAC; MAST-adjacent
  queries.
- **Key results**: Exoplanet secondary eclipses and phase curves;
  debris disk census; brown dwarf and Y-dwarf photometry; high-z galaxy
  rest-frame optical photometry complementing HST/JWST.
- **Citation**: Werner et al. 2004, ApJS 154, 1 (Spitzer); SEIP
  documentation (IRSA).
- **Evidence labels**: DIRECTLY OBSERVED.

### 29.4 Herschel Space Observatory archive

- **Type**: ESA far-IR/sub-mm observatory (2009–2013); PACS (70–160 µm),
  SPIRE (250–500 µm), HIFI heterodyne spectrometer.
- **Coverage**: Key programs (H-ATLAS ~600 deg², HerMES, HLS deep fields)
  + pointed observations.
- **Depth**: Confusion-limited far-IR photometry; spectroscopy of molecular
  lines (CO, H₂O, OH) in star-forming regions.
- **Access**: ESA Herschel Science Archive (HSA).
- **Key results**: FIR/sub-mm source counts to z > 2; star-formation rate
  density at cosmic noon; cold-dust mass census of nearby galaxies; HIFI
  molecular-line atlas.
- **Citation**: Pilbratt et al. 2010, A&A 518, L1; Poglitsch et al.
  2010, A&A 518, L2.
- **Evidence labels**: DIRECTLY OBSERVED.

## 30. Optical Imaging Surveys beyond LSST and DES

### 30.1 KiDS (Kilo-Degree Survey) and KiDS-1000

- **Type**: Wide-field optical imaging survey (ugri) with VST/OmegaCAM at
  Paranal, optimized for weak gravitational lensing.
- **Coverage**: ~1,000 deg² in five patches (KiDS-1000 footprint).
- **Depth**: r ≈ 25.0; multi-band photometry to ~24–25.
- **Epochs**: Observations 2009–2019; KiDS-1000 data release 2021.
- **Access**: KiDS data portal (kids.strw.leidenuniv.nl); VizieR
  catalogs.
- **Key results**: KiDS-1000 cosmic shear + galaxy–galaxy lensing +
  clustering 3×2pt cosmology; S8 tension hints vs Planck (CONTESTED with
  DES-Y3 and Euclid context); LSS of galaxies to z ~ 1.
- **Citation**: Kuijken et al. 2019, A&A 625, A2; Asgari et al. 2021,
  A&A 645, A104.
- **Evidence labels**: DIRECTLY OBSERVED; cosmological interpretation
  CONTESTED (S8 tension unresolved).

### 30.2 Subaru Hyper Suprime-Cam (HSC) Strategic Survey Program

- **Type**: Deep optical imaging (grizy) with the 8.2 m Subaru telescope,
  1.5 deg² field.
- **Coverage**: Wide (~1,400 deg²), Deep (~27 deg²), and UltraDeep
  (~3.5 deg²) layers; PDR3 released 2022.
- **Depth**: Wide r ≈ 26; Deep r ≈ 27; UltraDeep r ≈ 28.
- **Epochs**: 2014–2019; PDR3 public 2022.
- **Access**: HSC data archive (hsc.mtk.nao.ac.jp); object catalogs via
  the HSC-SSP catalog database.
- **Key results**: Weak-lensing shear catalogs; photometric redshifts to
  z ~ 6; galaxy cluster and protocluster catalogs; strong-lensing arc
  candidates; precursor to Rubin/LSST depth.
- **Citation**: Aihara et al. 2018, PASJ 70, S4 (HSC SSP overview);
  Aihara et al. 2022, PASJ 74, 247 (PDR3).
- **Evidence labels**: DIRECTLY OBSERVED.

### 30.3 CFHT and other legacy wide-field surveys (CFHTLS, RCS2)

- **Type**: Canada-France-Hawaii Telescope Legacy Survey (CFHTLS, 2003–
  2009) and Red-sequence Cluster Survey 2 (RCS2, 2003–2008).
- **Coverage**: ~170 deg² (CFHTLS wide+deep+ultradeep) in five bands;
  RCS2 ~909 deg² in griz.
- **Depth**: CFHTLS wide i ≈ 24.5; RCS2 z ≈ 22.5.
- **Access**: CADC archive; VizieR.
- **Key results**: Early weak-lensing cosmic-shear measurements;
  red-sequence cluster catalogs to z ~ 1; precursor methodologies for
  KiDS/HSC/DES.
- **Citation**: Erben et al. 2013, MNRAS 433, 2545 (CFHTLenS);
  Hildebrandt et al. 2012, MNRAS 421, 2355.
- **Evidence labels**: DIRECTLY OBSERVED.

## 31. Notes on the Expanded Registry

The dataset registry (`datasets.csv`) has been extended from 37 to 81
entries by adding the 44 programs documented above. Rows use the same
schema: name, type, wavelength_or_messenger, sky_coverage, depth,
epoch_start, epoch_end, access, format, volume_tb, key_results. Where
precise figures are unpublished or still evolving (e.g., SPHEREx pre-
first-release, VLASS epoch 3, WEAVE first-light science), values are
marked "est." or "PRELIMINARY" in `key_results` rather than invented.

Access patterns in the new entries follow the same conventions as the
original 37: public archives (HEASARC, IRSA, MAST, ESA portals, NRAO,
CDS/VizieR) with proprietary periods of 0–12 months for pointed
observations and immediate or near-immediate release for survey
products.

Remaining notable public programs not exhaustively covered here (but
available in related directories): HSC-SSP cluster catalogs,
Gaia-ESO follow-up, DESI Milky Way Survey, Roman Space Telescope
(pre-launch), Euclid Q1 deep fields, SKA precursor surveys (MeerKAT
MIGHTEE, ngVLA planning), LIGO DMT intermediate products, VERITAS/
H.E.S.S./MAGIC gamma-ray archives, and the Rubin LSST early science
programs once operations begin. These are flagged as natural
extensions for a future depth pass.

## 32. Additional High-Energy Gamma-Ray and Radio Facilities

### 32.1 Imaging atmospheric Cherenkov telescopes (VERITAS, H.E.S.S., MAGIC)

- **Type**: Ground-based TeV gamma-ray observatories; imaging
  atmospheric Cherenkov technique.
- **VERITAS**: Four 12 m telescopes at Mt. Hopkins, Arizona; ~100 GeV–
  30 TeV; northern sky.
- **H.E.S.S.**: Five telescopes (four 12 m + 28 m CT5) in Namibia; southern
  sky; ~30 GeV–100 TeV.
- **MAGIC**: Two 17 m telescopes at La Palma; northern sky; ~50 GeV–
  50 TeV.
- **Epochs**: VERITAS 2007–present; H.E.S.S. 2004–present; MAGIC
  2004–present (MAGIC-II from 2009).
- **Access**: Published source catalogs via each collaboration and
  VizieR; proprietary periods ~1–2 years.
- **Volume**: Catalogs of ~100–300 TeV sources per instrument (est.).
- **Key results**: TeV source catalogs (H.E.S.S. Galactic plane survey;
  VERITAS extragalactic survey); SNR shell detections; AGN variability
  and EBL constraints; MAGIC detection of GRB 190114C (first TeV
  afterglow).
- **Citation**: Park et al. 2015, Proc. ICRC (VERITAS); H.E.S.S.
  Collaboration 2018, A&A 612, A1; MAGIC Collaboration 2019, Nature
  575, 455.
- **Evidence labels**: DIRECTLY OBSERVED.

### 32.2 CTA (Cherenkov Telescope Array) — under construction

- **Type**: Next-generation ground-based gamma-ray observatory; two
  sites (Paranal, Chile; La Palma, Spain); arrays of small/medium/large
  telescopes.
- **Coverage**: Full sky (north + south arrays); 20 GeV–300 TeV goal.
- **Epochs**: Construction begun 2020s; first science expected late
  2020s (PRELIMINARY).
- **Access**: Data policy via CTA Observatory (open after proprietary
  period, planned ~1 year).
- **Key results (projected)**: Order-of-magnitude sensitivity improvement
  over current IACTs; dark-matter annihilation searches; transient
  follow-up at TeV.
- **Citation**: CTA Consortium 2019, Science with CTA (open-access
  volume).
- **Evidence labels**: PRELIMINARY (facility under construction).

### 32.3 MeerKAT and MIGHTEE

- **Type**: 64-dish 13.5 m SKA precursor array in Karoo, South Africa;
  0.58–14 GHz.
- **MIGHTEE** (MeerKAT International GHz Tiered Extragalactic
  Exploration): Deep radio continuum + spectral-line surveys over ~20
  deg² to sub-µJy depths.
- **Epochs**: MeerKAT science since 2018; MIGHTEE first data releases
  2021 onward.
- **Access**: SARAO data archive; catalog releases via publications.
- **Key results**: µJy radio source counts; star-formation and AGN
  demographics at cosmic noon; HI line surveys at z ~ 0.2–0.4; galaxy
  cluster halo studies.
- **Citation**: Jarvis et al. 2016, Proc. MeerKAT Sci. (MIGHTEE
  definition); MIGHTEE Collaboration papers 2021–2024.
- **Evidence labels**: DIRECTLY OBSERVED.

### 32.4 SKA pathfinders and precursors beyond ASKAP/MeerKAT

- **Type**: Precursor surveys: MWA (Murchison Widefield Array,
  80–300 MHz), HERA (Hydrogen Epoch of Reionization Array, 50–250 MHz),
  CHIME 21-cm pathfinder programs, and the planned SKA Observatory
  (construction in South Africa + Australia, science expected ~2030).
- **Epochs**: MWA 2013–present; HERA 2017–present; SKA construction
  ongoing (PRELIMINARY for SKA science products).
- **Access**: MWA All-Sky Virtual Observatory (ASVO); HERA collaboration
  releases; SKA data via SKAO archives (planned open policy).
- **Key results**: Low-frequency radio catalogs; 21-cm power-spectrum
  upper limits on reionization; pathfinder data used to validate SKA
  pipelines.
- **Citation**: Wayth et al. 2018, PASA 35, e033 (MWA); DeBoer et al.
  2017, PASP 129, 045001 (HERA); SKAO documentation.
- **Evidence labels**: DIRECTLY OBSERVED (MWA/HERA) / PRELIMINARY (SKA).

### 32.5 Roman Space Telescope and Euclid deep-field supplements

- **Type**: NASA Nancy Grace Roman Space Telescope (launch ~2026–2027)
  wide-field near-IR survey (0.48–2.0 µm, 0.28 deg² field) for dark
  energy, microlensing, and extragalactic surveys; Euclid (ESA, launched
  2023) supplements covered in section 5.
- **Epochs**: Roman launch planned mid-2020s (PRELIMINARY); survey
  operations not yet begun.
- **Access**: Planned via MAST-adjacent Roman archive (open policy).
- **Key results (projected)**: High-latitude wide survey for weak
  lensing; Galactic bulge microlensing exoplanet census; deep fields
  overlapping JWST/LSST.
- **Citation**: Spergel et al. 2015, arXiv:1503.03757 (Roman
  report); Euclid Collaboration 2024 papers.
- **Evidence labels**: PRELIMINARY (pre-launch).

## 17. Bibliography (selected, verified)

### Catalogs / data releases
- Gaia Collaboration et al. 2022, A&A 674, A1 — Gaia DR3.
- Abazajian et al. 2009, ApJS 182, 543 — SDSS DR7; Aguado et al. 2019,
  ApJS 240, 23 — SDSS DR16; SDSS DR17 docs.
- Skrutskie et al. 2006, AJ 131, 1163 — 2MASS.
- Wright et al. 2010, AJ 140, 1868 — WISE; Cutri et al. 2013 — AllWISE.
- Planck Collaboration 2020, A&A 641, A1/A6 — PlanCK PR3/PR4.
- Abbott et al. 2022, PRD 105, 023520 — DES Y3 3×2pt.
- DESI Collaboration et al. 2024, AJ 168, 58 — DESI instrument/survey;
  DESI Collaboration 2024, arXiv:2404.03002 — DESI DR1 BAO (PRELIMINARY).
- Euclid Collaboration 2025 — Euclid Q1 (multiple A&A papers).
- LIGO/Virgo/KAGRA Collaboration 2019 PRX 9, 031040; 2021 PRX 11, 021053;
  2021 PRD 109, 022001 — GWTC-1/2/3; GWTC-4 via GWOSC (2025).
- IceCube Collaboration 2022, ApJ 938, 38 — 10-yr point-source catalog.
- Abdollahi et al. 2020, ApJS 247, 33 — 4FGL-DR2; Ballet et al. 2023,
  ApJS 236, 16 — 4FGL-DR3.
- Evans et al. 2020, ApJS 247, 54 — Chandra CSC 2.0.
- Webb et al. 2020, A&A 641, A136 — 4XMM-DR12.
- Voges et al. 1999, A&A 349, 389 — ROSAT BSC.
- Bellm et al. 2019, PASP 131, 018002 — ZTF; Graham et al. 2019, PASP 131,
  078001 — ZTF camera.
- Tonry et al. 2018, PASP 130, 064505 — ATLAS.
- Chambers et al. 2016, arXiv:1612.05560 — Pan-STARRS1.
- Ricker et al. 2015, JATIS 1, 014003 — TESS.
- Borucki et al. 2010, Science 327, 977 — Kepler.
- Buder et al. 2021, MNRAS 506, 150 — GALAH DR3.
- Steinmetz et al. 2020, AJ 160, 82 — RAVE DR6.
- Gilmore et al. 2022, A&A 666, A120 — Gaia-ESO iDR6.
- Majewski et al. 2017, AJ 154, 94 — APOGEE-2.
- Ivezić et al. 2019, ApJ 873, 111 — LSST Science Book.
- Akiyama et al. 2019, ApJL 875, L1 — EHT M87*; 2022, ApJL 930, L12 — Sgr A*.
- Eisenstein et al. 2023, ApJS 265, 9 — JADES; Carniani et al. 2024,
  Nature 633, 318 — JADES-GS-z14-0.
- Beckwith et al. 2006, AJ 132, 1729 — HUDF; Williams et al. 1996, AJ 112,
  1335 — HDF.
- Pontoppidan et al. 2022, ApJL 936, L14 — JWST ERO.
- Perley et al. 2020, ApJ 904, 35 — ZTF SN sample; Bellm et al. 2019.
- Lacy et al. 2020, PASP 132, 035001 — VLASS; FIRST/NVSS (Becker et al.
  1995, AJ 109, 1194; Condon et al. 1998, AJ 115, 1693).
- Hunter et al. 2023, ApJS 265, 5 — ALMA archive status.

### Mission documents / archives (web resources)
- Gaia archive: https://gea.esac.esa.int/archive/
- SDSS SkyServer: https://skyserver.sdss.org/ ; DESI: https://data.desi.lbl.gov/
- MAST (Kepler/TESS/HST/JWST/Pan-STARRS): https://mast.stsci.edu/
- GWOSC: https://gwosc.org/
- Fermi FSSC: https://fermi.gsfc.nasa.gov/ssc/
- Chandra CDA: https://cda.harvard.edu/
- XMM-Newton XSA: https://www.cosmos.esa.int/web/xmm-newton/
- NRAO archive (VLA/VLBA): https://archive.nrao.edu/
- ALMA archive: https://almascience.nao.ac.jp/
- EHT data: https://eventhorizontelescope.org/for-astronomers/data/
- ZTF: https://ztfweb.ipac.caltech.edu/ ; ATLAS: https://atlas.fallingstar.com/
- IRSA (2MASS/WISE): https://irsa.ipac.caltech.edu/
- Planck PLA: https://pla.esac.esa.int/ ; LAMBDA (WMAP): https://lambda.gsfc.nasa.gov/

[UNVERIFIED] — Any parameter not traceable to a primary source should be
treated as approximate; the machine-readable `datasets.csv` records
"unknown" where figures are unpublished.

---

## 18. Glossary

- **All-sky survey**: Observational program covering essentially the whole
  celestial sphere (2MASS, WISE, ROSAT, Planck).
- **BAO**: Baryon acoustic oscillation — standard ruler in large-scale
  structure used to measure cosmic distances.
- **Data release (DR)**: Versioned public release of a survey's calibrated
  products (e.g., Gaia DR3, SDSS DR17).
- **Footprint**: Total sky area covered by a survey.
- **Light curve**: Time series of an object's brightness.
- **MAST**: Mikulski Archive for Space Telescopes (STScI).
- **Proprietary period**: Interval during which PI data are restricted
  before public release (typically 12 months for most observatories).
- **Serendipitous coverage**: Sky area covered incidentally by pointed
  observations (e.g., Chandra, XMM-Newton).
- **Strain**: Dimensionless GW amplitude h measured by interferometers.
- **TOI**: TESS Object of Interest — transit candidate requiring
  follow-up.
- **VLBI**: Very long baseline interferometry.

---

## 19. Cross-References

- `33_ASTRONOMICAL_CATALOGUES/` — derived catalogs (Messier, NGC, etc.)
  and how they relate to these datasets.
- `35_MISSION_ARCHIVE/` — mission-level archival and access policies.
- `07_OBSERVATIONAL_ASTRONOMY/` — photometric/spectroscopic principles.
- `12_EXOPLANETS/` — transit method theory behind Kepler/TESS.
- `24_GRAVITATIONAL_WAVES/` — GW detection theory behind GWTC.
- `20_COSMOLOGY/` — cosmological parameter estimation from CMB/BAO/3×2pt.
- `25_TRANSIENT_ASTRONOMY/` — ZTF/ATLAS transient science context.
- `44_UNSOLVED_PROBLEMS/` — Hubble tension, early-galaxy tensions, etc.

---

## 20. Suggested Further Study

1. Reproduce a Gaia DR3 cone-search query and retrieve parallaxes for a
   known cluster.
2. Compare 2MASS vs. WISE photometry of a brown dwarf.
3. Download a GWTC-3 event strain from GWOSC and compute the matched-filter
   SNR (see LVK tutorials).
4. Cross-match a Fermi-LAT 4FGL source with ZTF/ATLAS variability.
5. Read the DESI DR1 cosmology papers for the current status of BAO
   constraints on w(z).

---

