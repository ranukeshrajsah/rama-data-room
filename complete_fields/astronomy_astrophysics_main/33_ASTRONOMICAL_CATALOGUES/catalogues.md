---
domain_id: AA-CATALOGUES-001
title: Major Astronomical Catalogues and Surveys
version: 0.2
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: specialist-agent-33
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, MULTI-OBSERVATION SUPPORTED, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/33_ASTRONOMICAL_CATALOGUES/catalogues.md
document_type: document
last_reviewed: 2026-11-24
---

# Major Astronomical Catalogues and Surveys









## Abstract

Astronomical catalogues and surveys are the structured, machine-usable
record of nearly everything astronomy has measured. This treatise documents
the major public catalogues, surveys, databases, and event archives that
constitute the observational backbone of the field: from the visual object
lists of the 18th century (Messier, NGC, IC) through photographic
classification (Henry Draper), space astrometry (Hipparcos, Tycho-2, Gaia),
all-sky infrared photometry (2MASS), the great optical imaging and
spectroscopic surveys (SDSS, Pan-STARRS, DES, DESI, Euclid, Rubin/LSST), the
time-domain facilities (ZTF, ATLAS, Kepler/K2, TESS), the metadata services
that index the literature (SIMBAD, VizieR, NED), the high-energy all-sky
surveys (ROSAT, Fermi, Planck, Chandra, XMM-Newton), the radio surveys and
pulsar catalogue (ATNF, LOFAR, MeerKAT, ASKAP), the sub-millimetre archive
(ALMA), the multimessenger event catalogs (LIGO/Virgo/KAGRA GWTC, IceCube),
and the mission archives that preserve the raw data (Hubble Legacy Archive,
MAST/JWST, NASA Exoplanet Archive).

An expansion pass added a second tier of catalogues: ground-based
astrometric and photographic surveys (UCAC, USNO-A/B, NOMAD, GCVS),
space infrared surveys (WISE/NEOWISE, AKARI), additional optical
programs (SkyMapper SMSS, DESI Legacy Imaging Surveys, J-PAS, S-PLUS),
exoplanet candidate pipelines (Kepler KOI, TESS TOI/CTL), community
exoplanet databases (Open Exoplanet Catalogue, Extrasolar Planets
Encyclopaedia), the major archive portals (HEASARC, MAST, IRSA, CADC,
NOIRLab Astro Data Archive), the Transient Name Server, high-energy and
radio survey products (eROSITA eRASS, Swift BAT, VLASS, NVSS/FIRST,
Planck compact sources, ground-based VHE catalogs, Fermi 3FHL, GLEAM),
additional multimessenger facilities (ANTARES/KM3NeT, Pierre Auger), and
the real-time alert networks (GCN, ATel, VOEvents).

For each entry we document purpose, wavelength coverage or messenger,
object types, instruments, observation period, sky coverage, depth/limits,
data format, access method, selection effects, completeness, known
limitations, documentation, and important scientific uses. Where figures
are approximate or evolving (e.g., data-release counts), they are stated as
approximate and flagged.

Related directories: `32_CELESTELIAL_OBJECT_DATABASE/` (object-level
database design), `47_DATASETS_AND_OBSERVATIONS/` (survey-level datasets),
`35_MISSION_ARCHIVE/` (mission archives), `25_TRANSIENT_ASTRONOMY/`,
`24_GRAVITATIONAL_WAVES/`, `23_PARTICLE_ASTROPHYSICS/`.

Keywords: astronomical catalogue, survey, database, astrometry, photometry,
all-sky survey, data release, SIMBAD, VizieR, NED, Gaia, SDSS, time-domain
survey, multimessenger catalog.

======================================================================
1. SCOPE AND METHOD
======================================================================

A "catalogue" here means any published, organized table of celestial
objects or measurements: object lists (Messier, NGC), classification
catalogues (Henry Draper), astrometric/photometric surveys (Hipparcos,
Tycho-2, Gaia, 2MASS), imaging surveys (SDSS, Pan-STARRS, DES, ZTF, ATLAS,
Euclid, LSST), spectroscopic surveys (SDSS-III/IV/V, DESI), mission event
catalogues (Kepler, TESS, Fermi), database services that aggregate or index
catalogues (SIMBAD, VizieR, NED), single-object-type catalogues (ATNF
pulsars), high-energy survey products (ROSAT, Chandra, XMM, Planck), radio
survey programs (LOFAR, MeerKAT, ASKAP), interferometric archive (ALMA),
mission archives (HLA, MAST/JWST), multimessenger event catalogs
(GWTC, IceCube), and the expanded second tier: astrometric/photographic
surveys (UCAC, USNO, NOMAD), space IR surveys (WISE, AKARI), optical
programs (SkyMapper, Legacy Surveys, J-PAS, S-PLUS), exoplanet
pipelines (KOI, TOI/CTL), community exoplanet databases, archive
portals (HEASARC, MAST, IRSA, CADC, NOIRLab), TNS, high-energy/radio
products (eROSITA, BAT, VLASS, NVSS/FIRST, PCCS, VHE, 3FHL, GLEAM),
multimessenger facilities (ANTARES/KM3NeT, Auger), and alert networks
(GCN, ATel).

Every catalogue is subject to selection effects — sky coverage, flux or
magnitude limits, cadence, resolution, and detection algorithms — that
determine what is in it and, equally important, what is missing. These are
documented per entry because almost all scientific misuse of catalogues
arises from ignoring them.

======================================================================
PART I — HISTORICAL AND VISUAL CATALOGUES
======================================================================

---------------------------------------------------------------------
1.1 Messier Catalogue (M 1–110)
---------------------------------------------------------------------

- **Purpose.** A list of "nebulae and clusters of stars" compiled by Charles
  Messier to help comet hunters avoid non-comet fuzzy objects that could be
  mistaken for comets. Ironically it became the first canonical catalogue of
  deep-sky objects.
- **Wavelength coverage.** Visual, roughly 400–700 nm (human eye).
- **Object types.** Galaxies (~40), nebulae (emission, planetary,
  supernova remnants ~10), open and globular star clusters (~60).
- **Instruments.** Small refractors (~3.5–9 cm aperture), notably the
  3.5 cm telescope at the Hôtel de Cluny, Paris.
- **Observation period.** Catalogues published 1774, 1780, and 1781;
  compiled during the 1760s–1780s.
- **Sky coverage.** Northern hemisphere and equatorial sky; essentially no
  far-southern objects (limited by Paris latitude ~48.9° N and comet-hunter
  targets).
- **Depth/limits.** Only the brightest deep-sky objects visible in small
  telescopes — roughly to ~mag 10–11 integrated, highly heterogeneous.
- **Data format.** Originally a printed table (position, description);
  now distributed as digitized tables (e.g., CDS/VizieR VII/62, VII/216).
- **Access.** Printed books, planetarium software, CDS/VizieR tables,
  Wikipedia/Messier databases.
- **Selection effects.** Strong comet-hunter bias: objects near the ecliptic
  and comet-search regions are over-represented; only objects resolvable as
  "fuzzy" to the naked-eye-through-small-telescope are included; no
  completeness criterion of any kind.
- **Completeness.** Not a survey — a convenience list of ~110 famous
  objects. Many brighter objects (e.g., the Double Cluster) are absent.
- **Known limitations.** Positions predate accurate astrometry (modern
  positions differ by arcminutes in some cases); descriptions are
  qualitative; some entries are asterisms or single stars; classification
  of several objects changed with modern data.
- **Documentation.** Messier's original "Catalogue des Nébuleuses et des
  Amas d'Étoiles" (Connaissance des Temps, 1781); modern annotated versions
  (e.g., Jones 2005).
- **Scientific uses.** Teaching and outreach standard list; historical
  benchmark for amateur/professional comparison; anchor identifiers (M31 =
  NGC 224 = Andromeda Galaxy) still used ubiquitously.

Evidence status: DIRECTLY OBSERVED (positions/descriptions); object
classifications largely MULTI-OBSERVATION SUPPORTED.

---------------------------------------------------------------------
1.2 New General Catalogue of Nebulae and Clusters of Stars (NGC)
---------------------------------------------------------------------

- **Purpose.** First comprehensive catalogue of nebulae and star clusters,
  consolidating William Herschel's sweeps plus later observers' lists.
- **Object types.** Galaxies, emission/reflection nebulae, planetary
  nebulae, supernova remnants, open and globular clusters, and some
  asterisms/duplicate entries.
- **Instruments.** Visual observations (Herschel's 18.7/48-inch reflectors
  and smaller refractors), supplemented by Birr Castle (Lord Rosse,
  72-inch "Leviathan") and early photography.
- **Observation period.** Compiled 1870s; published 1888 by John Louis Emil
  Dreyer in the *New General Catalogue*.
- **Sky coverage.** Both hemispheres nominally, but depth and homogeneity
  fall sharply toward the south.
- **Depth/limits.** Visual/photographic, heterogeneous; effective limit
  varies with object type and observer.
- **Data format.** Tables of ~7,840 entries with positions (epoch 1860.0),
  descriptions, and cross-references to earlier catalogues (H = Herschel,
  GC = General Catalogue, h = h-number).
- **Access.** Digitized via CDS/VizieR (VII/118, VII/227); bundled with all
  planetarium software.
- **Selection effects.** Strong observer and instrument bias (Herschel's
  northern sweep dominates); objects noted only if extended or notable;
  duplicates and non-existent entries exist (~hundreds of questionable
  entries, mostly plate defects or asterisms).
- **Completeness.** No defined completeness; a union catalogue, not a
  survey. Superseded in depth by photographic surveys of the 20th century.
- **Known limitations.** Positions to arcminute–arcsecond accuracy at best
  (heterogeneous); descriptions qualitative; some entries are galaxies
  misclassified as nebulae; NGC numbering has known duplicates/errors.
- **Documentation.** Dreyer (1888), *Memoirs of the Royal Astronomical
  Society* 49, 1; Sinnott (1988) historical review.
- **Scientific uses.** Still the standard identifier namespace for bright
  extended objects; used to cross-match modern surveys; historical anchor
  for galaxy studies.

---------------------------------------------------------------------
1.3 Index Catalogue (IC)
---------------------------------------------------------------------

- **Purpose.** Continuation/supplement of the NGC, published in two
  instalments (IC I, 1895; IC II, 1908) by Dreyer.
- **Object types.** Same classes as NGC: galaxies, nebulae, clusters.
- **Instruments.** Visual and early photographic observations (e.g., the
  28-inch/42-cm refractor at the Royal Observatory, Edinburgh/Blackford
  Hill era; contributed lists).
- **Observation period.** ~1888–1908.
- **Sky coverage.** Both hemispheres; IC II improved southern coverage.
- **Depth/limits.** Slightly deeper and fainter than NGC on average.
- **Data format.** Same tabular format as NGC; ~5,386 objects total
  (IC I ~1,520; IC II ~3,866).
- **Access.** CDS/VizieR (VII/119, VII/220); planetarium software.
- **Selection effects.** Same union-catalogue biases as NGC plus increased
  photographic-plate artifacts (ghost images, plate defects catalogued as
  objects — e.g., several IC entries are photographic artifacts).
- **Completeness.** No completeness claim; numbering IC 1–5,386 with gaps
  (numbers reserved/unused).
- **Known limitations.** Photographic-era coordinates and classification
  errors; some IC objects confirmed nonexistent on modern plates.
- **Scientific uses.** Identifier namespace for fainter extended objects;
  cross-match key for historical literature.

======================================================================
PART II — STELLAR ASTROMETRY AND PHOTOMETRY
======================================================================

---------------------------------------------------------------------
2.1 Henry Draper Catalogue (HD, HDE)
---------------------------------------------------------------------

- **Purpose.** First large-scale stellar spectral classification catalogue;
  classified ~225,300 stars by objective-prism spectra obtained at Harvard
  College Observatory.
- **Wavelength coverage.** Photographic spectra, ~380–500 nm (objective
  prism, ~8.5° prism angle era plates).
- **Object types.** Stars (essentially all types, mostly dwarfs).
- **Instruments.** Harvard 8-inch/13-inch/24-inch/28-inch refractors with
  objective prisms; later Bache 11-inch/Prism cameras; women "computers"
  (Cannon, Fleming, Maury) performed classifications.
- **Observation period.** Plates ~1885–1924; catalogue published 1918–1924
  (Annals of Harvard College Observatory, vols. 91–99); Henry Draper
  Extension (HDE) published 1925–1936 (~46,000+ additional stars, mostly
  southern).
- **Sky coverage.** Nearly all sky north of declination ~−25° (HDE extends
  south); completeness to photographic magnitude ~9–10.
- **Depth/limits.** Spectra for stars roughly brighter than mag 9–10;
  HD numbers run 1–225,300.
- **Data format.** Printed volumes; digitized tables (VizieR III/135,
  III/182); spectra themselves largely not digitized.
- **Access.** VizieR/CDS; SIMBAD cross-matches; STScI/HST spectral-type
  lookups use HD/HDE identifiers.
- **Selection effects.** Bright-star (volume-limited) sample; photographic
  plate sensitivity; classification by eye (with known systematic errors —
  e.g., later-type dwarfs misclassified).
- **Completeness.** Roughly complete for stars to ~mag 9–10 over most of
  the sky; sparse below.
- **Known limitations.** Photographic magnitudes (nonstandard system);
  spectral types are 19th/early-20th-century classification, partly
  superseded by MK/Morgan–Keenan revisions; some duplicate/confused
  classifications.
- **Scientific uses.** Still the canonical stellar spectral-type reference;
  HD/HDE numbers are used pervasively (e.g., "HD 209458"); basis for early
  HR diagram work; input to many later surveys.

---------------------------------------------------------------------
2.2 Hipparcos Catalogue
---------------------------------------------------------------------

- **Purpose.** First space astrometry mission: precise positions,
  parallaxes, and proper motions for a magnitude-limited stellar sample.
- **Wavelength coverage.** Two broad optical bands (~400–800 nm,
  "Hipparcos" + "Tycho" channels, effectively B_T/V_T-like).
- **Object types.** Stars and compact objects to ~mag 12.4.
- **Instruments.** ESA Hipparcos satellite (1989–1993), 29 cm telescope,
  modulating grid + image dissector; 3.4-year baseline.
- **Observation period.** December 1989 – August 1993; catalogue epoch
  J1991.25.
- **Sky coverage.** All sky (uniform scanning law).
- **Depth/limits.** Complete to V ≈ 7.3–9.0 (depending on spectral type);
  limiting magnitude ~12.4 with degraded precision; parallax precision
  ~1 mas at V<10, degrading to ~10+ mas at faint end.
- **Data format.** Published tables + FITS/ASCII files via ESA Hipparcos
  archive and VizieR (I/239).
- **Access.** ESA Gaia/ Hipparcos archive, VizieR, CDS.
- **Selection effects.** Magnitude-limited (selection on brightness);
  non-uniform completeness by spectral type; known issues with bright-star
  saturation, double stars, and some spurious solutions.
- **Completeness.** ~118,218 sources in the main Hipparcos Catalogue;
  essentially complete to its stated magnitude limit.
- **Known limitations.** Single-epoch (no multi-epoch astrometric series);
  chromaticity/colour terms; binary-star astrometric noise (flagged via
  stochastic/acceleration solutions); superseded by Gaia for almost all
  uses.
- **Scientific uses.** Foundation of the modern distance scale (Cepheid
  and RR Lyrae parallaxes); Galactic structure kinematics; calibration of
  the cosmic distance ladder; standard for testing Gaia.

---------------------------------------------------------------------
2.3 Tycho-2 Catalogue
---------------------------------------------------------------------

- **Purpose.** Extension of Hipparcos astrometry to ~2.5 million stars
  using the Tycho star mapper data plus ground-based catalogues.
- **Wavelength coverage.** Two passbands B_T and V_T (~420–530 nm and
  ~530–630 nm approximations of Johnson B/V).
- **Object types.** Stars to V_T ≈ 11.5.
- **Instruments.** Hipparcos satellite Tycho star mapper; combined with
  Astrographic Catalogue, USNO-A, and 2MASS for proper-motion baseline.
- **Observation period.** Satellite data 1989–1993; catalogue published
  2000.
- **Sky coverage.** All sky.
- **Depth/limits.** V_T ≲ 11.5; positions to ~25 mas at bright end,
  degrading to ~100 mas at faint end; proper motions ~2–3 mas/yr.
- **Data format.** Tabular catalogue (VizieR I/259); ~2,539,913 sources.
- **Access.** VizieR/CDS; ESA archive.
- **Selection effects.** Magnitude-limited; proper-motion solutions
  depend on heterogeneous ground-catalogue quality; crowded regions degraded.
- **Completeness.** Approximately complete to V_T ≈ 11–11.5.
- **Known limitations.** Lower precision than Gaia by ~2 orders of
  magnitude; superseded; retained value as an independent-epoch check.
- **Scientific uses.** Wide-area astrometric reference frame (Tycho-2
  was the ICRF-adjacent optical frame pre-Gaia); kinematics of nearby
  stars; input catalogues for ground surveys.

---------------------------------------------------------------------
2.4 Gaia (Data Releases 1–3)
---------------------------------------------------------------------

- **Purpose.** ESA's flagship astrometry mission: positions, parallaxes,
  proper motions, photometry, low-resolution spectra, and astrophysical
  parameters for ~1.8 billion sources.
- **Wavelength coverage.** Broadband G (330–1050 nm), plus BP (330–680 nm)
  and RP (640–1050 nm) low-resolution spectra, plus RVS spectra
  (845–872 nm) for the brightest subset.
- **Object types.** Stars, quasars, galaxies, solar-system objects, and
  other point/extended sources to G ≈ 20.7.
- **Instruments.** Gaia spacecraft (launched 19 Dec 2013, L2 orbit):
  two 1.45 m × 0.5 m telescopes, 106 CCDs, astrometric field, photometric
  field, RVS; ~40 observations per source over the mission.
- **Observation period.** Science operations 25 July 2014 – 15 Jan 2025
  (nominal mission ended; possible extension); DR1 2016, DR2 2018, EDR3
  2020, DR3 June 2022, DR4 expected ~2026.
- **Sky coverage.** All sky; uniform scanning law (~1 arcsec instantaneous
  FOV swept by precession).
- **Depth/limits.** G ≈ 3–20.7; bright-star saturation issues below G≈3–4;
  parallax precision ~0.02–0.04 mas at G<15, ~0.5 mas at G≈20.
- **Data format.** FITS + Gaia archive tables; ADQL queries via TAP at
  gea.esac.esa.int; ~350 TB in DR3 archive; also mirrored via VizieR,
  astrophysical parameters tables (Apsis/FLAME/MSC/GSP).
- **Access.** Gaia Archive (ESA ESAC), VizieR, CDS TAP, TOPCAT.
- **Selection effects.** Scanning-law-dependent (sources near ecliptic
  poles get more transits); crowding/blending in dense regions (Galactic
  centre, bulge, globular clusters) biases completeness; unresolved
  binaries produce biased astrometry/photometry; RVS limited to G_RVS≲14.
- **Completeness.** ~1.8 billion sources in DR3; completeness excellent
  for isolated stars G≲20.7, degrades in crowded fields.
- **Known limitations.** Unresolved binaries (~majority of stars) have
  biased parallaxes/proper motions; variable sources get averaged
  astrometry; extended-source handling imperfect; DR3 lacks full orbital
  binary solutions (DR4 will improve).
- **Documentation.** Gaia DR3 documentation (gea.esac.esa.int), A&A Gaia
  DR3 special issue, Vallenari et al. 2023.
- **Scientific uses.** Milky Way structure/kinematics; distance ladder
  anchor; stellar astrophysics at scale; exoplanet host properties;
  Solar-System small bodies; quasar astrometry; discovery of billions of
  new objects.

---------------------------------------------------------------------
2.5 2MASS (Two Micron All Sky Survey)
---------------------------------------------------------------------

- **Purpose.** First digital all-sky near-infrared survey; point-source
  and extended-source catalogues in J, H, Ks bands.
- **Wavelength coverage.** Near-IR: J ≈ 1.25 µm, H ≈ 1.65 µm, Ks ≈ 2.16 µm.
- **Object types.** Stars (dominant), galaxies, star clusters, nebulae,
  asteroids.
- **Instruments.** Two 1.3 m telescopes — one at Mt. Hopkins, Arizona
  (2MASS-Az) and one at CTIO, Chile (2MASS-Cam) — each with three
  256×256 HgCdTe arrays.
- **Observation period.** 1997–2001 (full operations June 1997 – Feb
  2001).
- **Sky coverage.** Entire sky, both hemispheres.
- **Depth/limits.** 5σ point-source limits approximately J ≈ 15.8, H ≈ 15.1,
  Ks ≈ 14.3 (2″ seeing); ~471 million sources in the Point Source
  Catalogue; ~1.9 million in Extended Source Catalogue.
- **Data format.** FITS images + ASCII catalog tables; accessible via IRSA
  (irsa.ipac.caltech.edu/Missions/2mass.html).
- **Access.** IRSA/IPAC archive; VizieR mirrors; `astroquery.ipac.irsa`.
- **Selection effects.** Shallow compared to optical surveys; severe
  source confusion in the Galactic plane and bulge; saturation for very
  bright stars; extended-source classification imperfect for large
  galaxies.
- **Completeness.** High completeness for isolated point sources above
  stated limits away from the plane.
- **Known limitations.** No time-domain (single epoch); confusion-limited
  in the plane; Ks-depth is the shallowest of the three bands.
- **Documentation.** Skrutskie et al. 2006 (AJ 131, 1163); Explanatory
  Supplement at IRSA.
- **Scientific uses.** Near-IR baseline for all-sky astronomy; Galactic
  bar/bulge mapping; 2MASS Redshift Survey (2MRS) local large-scale
  structure; brown dwarf and embedded-cluster searches; astrometric
  cross-matching anchor for ground surveys.

---------------------------------------------------------------------
2.6 UCAC (U.S. Naval Observatory CCD Astrograph Catalogue)
---------------------------------------------------------------------

- **Purpose.** Deep optical astrometric catalogue produced by the USNO
  CCD Astrograph (Flagstaff, Arizona) and CTIO, designed to densify the
  astrometric reference frame between Tycho-2 and faint surveys.
- **Wavelength coverage.** Optical imaging, roughly 500–800 nm (no
  standard filter set; single broad band plus a second epoch for
  proper motions).
- **Object types.** Stars and compact extragalactic sources.
- **Instruments.** 0.9 m CCD Astrograph (U.S. Naval Observatory),
  Flagstaff Station AZ and Cerro Tololo, Chile (dual-hemisphere coverage).
- **Observation period.** Observations ~1998–2004; releases UCAC1
  (2000) through UCAC5 (2017).
- **Sky coverage.** All sky (north and south covered by the two sites).
- **Depth/limits.** UCAC5 covers ~134 million sources, roughly 8th–16th
  magnitude; positions accurate to ~20–70 mas depending on magnitude;
  proper motions ~1–10 mas/yr.
- **Data format.** ASCII/FITS tables distributed via CDS/VizieR and the
  USNO website.
- **Key columns. ** 2MASS-style identifiers, RA/Dec (J2000), UCAC
  magnitudes, proper motions (pmRA/pmDec), error flags.
- **Access.** CDS/VizieR (catalogue numbers I/340 etc.); USNO pages.
- **Selection effects.** Magnitude- and density-limited; astrometric
  noise in crowded fields; two-epoch proper motions limited by ~5–7 yr
  baseline.
- **Completeness.** High for isolated stars to ~R≈16; degrades toward
  the plane.
- **Known limitations.** Superseded for high-precision astrometry by
  Gaia; proper motions less accurate than Tycho-2 for bright stars.
- **Documentation.** Zacharias et al. 2013 (UCAC5); CDS ReadMe files.
- **Scientific uses.** Pre-Gaia astrometric reference; input catalogue
  for telescope pointing and survey target selection; proper-motion
  studies of faint nearby stars.

---------------------------------------------------------------------
2.7 USNO-A2.0 / USNO-B1.0
---------------------------------------------------------------------

- **Purpose.** Photographic-scan astrometric catalogues from digitized
  Palomar and UK Schmidt plates; USNO-B1.0 added proper motions and
  red/blue photometry.
- **Wavelength coverage.** Blue (IIIa-J ~390–510 nm) and red (IIIa-F +
  103a-E ~580–680 / ~630–690 nm) photographic bands.
- **Object types.** ~1 billion sources: stars, compact galaxies,
  unresolved blends.
- **Instruments.** Digitized POSS-I/II (Palomar 48-inch Oschin Schmidt)
  and UK Schmidt Telescope plates.
- **Observation period.** Plate epochs ~1950–2000 (median ~1975–1995);
  catalogues released 1998 (A2.0) and 2003 (B1.0).
- **Sky coverage.** All sky (POSS-I + UKST coverage; some gaps and
  duplicate overlap zones).
- **Depth/limits.** R≈20–21 photographic; positions ~0.2–0.5″
  (USNO-B1.0); proper motions ~5–15 mas/yr.
- **Data format.** Compressed binary tables; distributed via CDS and
  USNO servers.
- **Key columns. ** RA/Dec (J2000, epoch-tagged), B1/R1/B2/R2
  magnitudes, proper motions, object class flags, plate provenance.
- **Access.** CDS/VizieR (I/252 USNO-A2.0, I/284 USNO-B1.0); USNO FTP.
- **Selection effects.** Plate-limited; stellar/galaxy separation
  unreliable at faint magnitudes; photographic nonlinearity; blended
  sources common in crowded fields.
- **Completeness.** Very deep but heterogeneous; not a uniform survey.
- **Known limitations.** Star/galaxy classification poor below ~R≈18;
  proper motions noisy for faint sources; superseded by Gaia for
  astrometry but still useful for photographic-color baseline.
- **Documentation.** Monet et al. 2003 (USNO-B1.0); CDS ReadMe.
- **Scientific uses.** Guide-star catalogue (GSC-II basis); proper-
  motion-selected samples of nearby/faint stars; historical plate
  epoch baseline for high-PM objects.

---------------------------------------------------------------------
2.8 NOMAD (Naval Observatory Merged Astrometric Dataset)
---------------------------------------------------------------------

- **Purpose.** Homogeneous merger of ~1 billion astrometric/photometric
  measurements from ~10 major catalogues (USNO-A/B, UCAC, Tycho-2,
  2MASS, CMC14, etc.) — a unified "first-guess" catalogue.
- **Wavelength coverage.** Optical (B,V,R bands) plus near-IR J,H,Ks
  where available.
- **Object types.** ~1.045 billion objects (2004 version): stars,
  compact galaxies, blends.
- **Instruments.** N/A — merged catalogue.
- **Observation period.** Source epochs span 1950s–2000s; catalogue
  released 2004–2005.
- **Sky coverage.** All sky.
- **Depth/limits.** Heterogeneous — per-source errors range from
  mas-level (Tycho-2 bright stars) to ~arcsec (faint photographic).
- **Data format.** Binary/FITS tables; CDS distribution.
- **Key columns. ** NOMAD identifier, RA/Dec (J2000), B/V/R/J/H/Ks
  magnitudes (with source tags), proper motions, epoch tags.
- **Access.** CDS/VizieR (I/297); USNO.
- **Selection effects.** Inherits all component-catalogue biases; not a
  survey; duplicates resolved only partially.
- **Completeness.** Broad but shallow-quality-mixed; one of the densest
  pre-Gaia catalogues.
- **Known limitations.** Superseded by Gaia in essentially all respects;
  retained value: JHKs-augmented optical lists and epoch diversity.
- **Documentation.** Zacharias et al. 2004 (AJ 127, 3043).
- **Scientific uses.** Historical target lists, cross-matching, and
  training data for star/galaxy classifiers.

---------------------------------------------------------------------
2.9 WISE / NEOWISE / ALLWISE
---------------------------------------------------------------------

- **Purpose.** NASA's Wide-field Infrared Survey Explorer mapped the
  whole sky at 3.4–22 µm; NEOWISE continues the 3.4/4.6 µm mission;
  ALLWISE is the coadded 2010–2011 data release.
- **Wavelength coverage.** W1 ≈ 3.4 µm, W2 ≈ 4.6 µm, W3 ≈ 12 µm,
  W4 ≈ 22 µm.
- **Object types.** Stars, galaxies, AGN, asteroids (NEOWISE), brown
  dwarfs, star-forming regions.
- **Instruments.** WISE spacecraft (0.4 m telescope, four HgCdTe/Si:As
  arrays), launched Dec 2009.
- **Observation period.** WISE cryogenic survey Jan 2010 – Feb 2011;
  NEOWISE reactivated Sept 2013 (hibernation gaps; currently operating
  in 2-band mode).
- **Sky coverage.** Entire sky, multiple epochs (6-month coverage
  intervals).
- **Depth/limits.** ALLWISE 5σ ≈ W1 16.9, W2 15.9, W3 11.6, W4 8.3 mag;
  ~747 million sources in ALLWISE.
- **Data format.** FITS images + ASCII/FITS catalog tables; IRSA.
- **Key columns. ** AllWISE designation (JHHMMSS.ss±DDMMSS.s),
  ra/dec, w1mag–w4mag, w1snr–w4snr, w1rchi2, contamination flags,
  moon_lev.
- **Access.** IRSA (irsa.ipac.caltech.edu/Missions/wise.html); CDS
  mirrors; `astroquery.ipac.irsa`.
- **Selection effects.** Confusion-limited in the Galactic plane;
  saturation for very bright sources; W3/W4 shallower; W4 sensitivity
  degraded after cryogen exhaustion (NEOWISE is 2-band only).
- **Completeness.** Excellent for isolated sources above stated limits;
  ~10 epochs enable variability selection.
- **Known limitations.** Single-epoch coadds are shallow vs. the
  multi-epoch NEOWISE stacks; artifacts flagged but not perfectly
  removed.
- **Documentation.** Cutri et al. 2021 (NEOWISE); Wright et al. 2010
  (WISE); ALLWISE Explanatory Supplement.
- **Scientific uses.** Mid-IR reference frame; quasar/AGN selection
  (WISE colors); YSO and debris-disk searches; NEOWISE asteroid
  characterization and NEO discovery; galaxy photometric redshifts.

---------------------------------------------------------------------
2.10 AKARI All-Sky Survey
---------------------------------------------------------------------

- **Purpose.** JAXA's AKARI (ASTRO-F) infrared astronomical satellite
  performed the first all-sky mid/far-IR survey since IRAS.
- **Wavelength coverage.** IRC (near/mid-IR): 9 and 18 µm all-sky;
  FIS (far-IR): 65, 90, 140, 160 µm (mostly pointed, partial sky).
- **Object types.** Stars, galaxies, star-forming regions, planetary
  nebulae, asteroids.
- **Instruments.** AKARI spacecraft: 68.5 cm cooled telescope with IRC
  and FIS instruments; cryogen-cooled.
- **Observation period.** Launch Feb 2006; all-sky survey May 2006 –
  Aug 2007; mission ended Nov 2011.
- **Sky coverage.** IRC all-sky (9/18 µm); FIS coverage ~94% of sky at
  90 µm (partial at 140/160 µm).
- **Depth/limits.** IRC ~2.7M point sources order of magnitude at 9 µm
  to ~18.5 mag; FIS point-source catalog ~400k+ sources at 90 µm.
- **Data format.** FITS images + catalog tables; DARTS archive.
- **Key columns. ** AKARI designations, RA/Dec (J2000), fluxes at
  9/18/65/90/140/160 µm, quality flags, extended-source flags.
- **Access.** DARTS (darts.isas.jaxa.jp); VizieR mirrors.
- **Selection effects.** Confusion-limited toward Galactic plane;
  scan-pattern artifacts; FIS coverage non-uniform near ecliptic
  boundaries.
- **Completeness.** Good for isolated mid-IR sources; superseded for
  many purposes by WISE depth but unique far-IR coverage.
- **Known limitations.** Far-IR beam ~30–60″ → poor source separation;
  calibration improved in later releases (versioned catalogs).
- **Documentation.** Ishihara et al. 2010 (AKARI IRC); Yamamura et al.
  2010 (FIS); DARTS documentation.
- **Scientific uses.** Galactic dust and star-formation mapping;
  far-IR photometry for IRAS-faint sources; comparison baseline for
  SPICA-era planning; extragalactic FIR source counts.

---------------------------------------------------------------------
2.11 GCVS (General Catalogue of Variable Stars)
---------------------------------------------------------------------

- **Purpose.** IAU-sanctioned catalogue of confirmed variable stars with
  designations, variability types, and finding charts.
- **Wavelength coverage.** Multi-band photometry as published per
  variable (visual through near-IR).
- **Object types.** ~81,000+ confirmed variable stars: pulsating,
  eruptive, eclipsing, rotating, cataclysmic, and other variables.
- **Instruments.** N/A — compiled from literature photometry.
- **Observation period.** First edition 1948; updated irregularly
  (GCVS4/5 ~2009–2017; newer online GCVS via VSX/CDS).
- **Sky coverage.** All sky.
- **Depth/limits.** Heterogeneous — includes objects from naked-eye to
  ~mag 20+; no uniform limit.
- **Data format.** Printed volumes + CDS/VizieR tables (II/250, II/281
  for GCVS4/5); machine-readable online version.
- **Key columns. ** GCVS designation (e.g., R Aqr), variability type
  code, max/min magnitudes, period, spectral type, coordinates, finding
  chart reference.
- **Access.** CDS/VizieR; VSX (American Association of Variable Star
  Observers) as community extension.
- **Selection effects.** Discovery bias toward bright/easy variables;
  historically under-sampled in southern sky and crowded fields;
  classification evolves with better data.
- **Completeness.** Not complete — only confirmed variables; millions
  of variables remain uncatalogued.
- **Known limitations.** Periods/magnitudes epoch-dependent; type codes
  occasionally outdated; duplicates between GCVS and survey-specific
  variable catalogs common.
- **Documentation.** Samus et al. 2017 (GCVS5); CDS documentation.
- **Scientific uses.** Canonical variable-star identifiers; target
  lists for time-domain surveys (ZTF, LSST); stellar pulsation and
  binary studies.

======================================================================
PART III — OPTICAL IMAGING AND SPECTROSCOPIC SURVEYS
======================================================================

---------------------------------------------------------------------
3.1 Sloan Digital Sky Survey (SDSS)
---------------------------------------------------------------------

- **Purpose.** The flagship ground-based optical imaging and
  spectroscopic survey; produced multi-band imaging and millions of
  spectra of stars, galaxies, and quasars.
- **Wavelength coverage.** Imaging: ugriz ≈ 300–1000 nm. Spectra:
  ~380–920 nm (BOSS/eBOSS/APOGEE variants differ).
- **Object types.** Galaxies, quasars, stars (SEGUE, APOGEE), supernovae,
  strong lenses, variable sources.
- **Instruments.** Apache Point Observatory 2.5 m telescope (New Mexico),
  drift-scan mosaic camera; multi-object fiber spectrographs (SDSS,
  BOSS, eBOSS, APOGEE, MaNGA).
- **Observation period.** SDSS-I/II 2000–2008; SDSS-III 2008–2014;
  SDSS-IV 2014–2020; SDSS-V 2020–2026 (in progress).
- **Sky coverage.** Imaging ~14,000 deg²; spectroscopy ~4,000–5,000 deg²
  (magnitude- and target-selected); northern Galactic cap primarily.
- **Depth/limits.** Imaging ~r ≈ 22.7 (5σ, 1.4″ seeing); spectra
  typically r ≲ 17–21 depending on program (BOSS r<22.2 for LRGs/QSOs;
  eBOSS fainter).
- **Data format.** FITS frames + SQL-queryable catalog databases; served
  via SkyServer (CasJobs), Science Archive Server, AWS Open Data.
- **Access.** skyserver.sdss.org; data.sdss.org; astroquery.sdss.
- **Selection effects.** Magnitude-limited samples; fiber-collision
  incompleteness (fibers can't be placed closer than ~55″);
  target-selection algorithms (LRG/QSO cuts) are complex and non-trivial
  to invert; northern sky only.
- **Completeness.** Well-characterized but program-dependent; imaging
  essentially complete to stated depth over footprint.
- **Known limitations.** Southern sky uncovered; photometric calibration
  ~1–2% level; known photometric offsets across runs; spectroscopic
  S/N varies with fiber position/conditions.
- **Documentation.** SDSS Data Releases (DR7–DR18+), survey papers
  (York et al. 2000; Smee et al. 2013), SkyServer schema docs.
- **Scientific uses.** Galaxy large-scale structure and BAO; quasar
  luminosity function; stellar populations (SEGUE, APOGEE); supernova
  cosmology (SNe from Stripe 82); reference catalogue for virtually all
  northern-sky transient follow-up; training sets for ML astronomy.

---------------------------------------------------------------------
3.2 Pan-STARRS1 (PS1)
---------------------------------------------------------------------

- **Purpose.** 3π steradian optical survey providing deep, multi-epoch
  imaging of the northern sky.
- **Wavelength coverage.** grizy ≈ 400–1000 nm.
- **Object types.** Stars, galaxies, solar-system bodies, transients.
- **Instruments.** Pan-STARRS1 1.8 m telescope, Haleakala, Hawaii; 1.4
  gigapixel camera; PS2 partially operational.
- **Observation period.** 3π survey 2010–2014; ongoing time-domain
  programs since.
- **Sky coverage.** ~30,000 deg² northern sky (declination ≳ −30°).
- **Depth/limits.** Stack depths roughly g ≈ 23.3, r ≈ 23.2, i ≈ 22.7,
  z ≈ 22.1, y ≈ 21.4 (5σ); ~12 epochs per filter.
- **Data format.** FITS images + catalog tables; Data Releases 1 (2016)
  and 2 (2020); mirrored at MAST/STScI and CADC.
- **Access.** panstarrs.stsci.edu; MAST; CADC.
- **Selection effects.** Declination-limited; time sampling irregular;
  moving-object processing separate from stationary catalogues.
- **Completeness.** Deep, uniform over footprint; good for faint solar-
  system objects and Milky Way structure.
- **Known limitations.** Shallower than DES in overlap region at red;
  no all-sky coverage; calibration zero-points vary slightly between
  filters/fields.
- **Documentation.** Chambers et al. 2016; PS1 DR1/DR2 papers.
- **Scientific uses.** Pre-LSST reference catalog; Milky Way halo and
  substructure; near-Earth asteroid discovery (several impactors);
  variable-star and quasar variability studies; weak-lensing precursor.

---------------------------------------------------------------------
3.3 Dark Energy Survey (DES)
---------------------------------------------------------------------

- **Purpose.** 5000 deg² deep southern-sky imaging survey for dark-energy
  science (weak lensing, galaxy clusters, SNe Ia); telescope later hosts
  DESI spectrograph.
- **Wavelength coverage.** grizY ≈ 400–1100 nm.
- **Object types.** Galaxies, clusters, SNe Ia, stars, asteroids.
- **Instruments.** Blanco 4 m telescope, CTIO, Chile; DECam 570-megapixel
  camera; later DESI spectrograph (same telescope).
- **Observation period.** DES Science Verification 2012–2013; main survey
  2013–2019 (6 seasons).
- **Sky coverage.** ~5,000 deg² southern Galactic cap.
- **Depth/limits.** 10σ depths roughly g ≈ 24.3, r ≈ 24.1, i ≈ 23.5,
  z ≈ 22.7, Y ≈ 21.7; ~35 epochs per band over 6 years.
- **Data format.** FITS + SQL catalogs; Data Releases DR1 (2018),
  DR2 (2021); NCSA/NOIRLab archive.
- **Access.** des.ncsa.illinois.edu; NOIRLab Astro Data Archive.
- **Selection effects.** Southern-cap footprint only; weak-lensing shape
  measurements require strict quality cuts; photometric redshift
  calibration limited by spectroscopic training samples.
- **Completeness.** Deep uniform coverage; photometric catalogs well
  characterized.
- **Known limitations.** Small footprint (weak cosmological leverage vs
  all-sky); photometric redshift systematics dominate several analyses;
  PSF modeling challenging in worst seeing.
- **Documentation.** Abbott et al. 2018 (DES Y1); DES DR2 release notes.
- **Scientific uses.** First 3σ+ detection of dark energy from weak
  lensing; SNe Ia Hubble diagram to z≈1.1; cluster cosmology; strong
  lensing time delays (H0LiCOW); calibration science for LSST/DESI.

---------------------------------------------------------------------
3.4 Zwicky Transient Facility (ZTF)
---------------------------------------------------------------------

- **Purpose.** Optical time-domain survey for transients and variables,
  successor to PTF/iPTF.
- **Wavelength coverage.** g, r, i (≈ 400–800 nm).
- **Object types.** Supernovae, tidal disruption events, kilonovae,
  AGN flares, asteroids, variable stars.
- **Instruments.** Palomar 48-inch Samuel Oschin Schmidt telescope,
  ZTF 47 deg² mosaic camera.
- **Observation period.** Public survey from March 2018 to present;
  partnership survey (Caltech/Weizmann/IIT/UK/HiPACC) and Caltech
  surveys.
- **Sky coverage.** Northern sky, ~2/3 of accessible sky per night;
  ~47 deg² per field.
- **Depth/limits.** 30 s exposures to g/r/i ≈ 20.5–21; ~1–2 million
  alerts/night; cadence ~3 days in public survey.
- **Data format.** FITS image cutouts + Kafka alert packets (Avro) via
  ZTF Alert Archive; photometry via Forced Photometry Service.
- **Access.** ztfweb.ipac.caltech.edu; IRSA; alert stream requires
  partnership or public archive.
- **Selection effects.** Northern-sky only; cadence depends on field
  (some fields more frequent); moon/season gaps; Galactic plane
  crowding.
- **Completeness.** Well-characterized for supernova-like transients;
  completeness functions published per season.
- **Known limitations.** Single-site weather; limited to g/r/i; no
  spectroscopic capability (relies on follow-up); southern sky absent.
- **Documentation.** Bellm et al. 2019; Graham et al. 2019; IRSA ZTF docs.
- **Scientific uses.** SN Ia rate and demographics; TDE discoveries;
  kilonova GW170817 follow-up; AGN variability; fast blue optical
  transients; NEO detection; large public data releases for ML.

---------------------------------------------------------------------
3.5 ATLAS (Asteroid Terrestrial-impact Last Alert System)
---------------------------------------------------------------------

- **Purpose.** All-sky, high-cadence optical survey for near-Earth
  asteroids and transients; public alert system.
- **Wavelength coverage.** Two broad optical filters: "cyan" (≈
  420–650 nm) and "orange" (≈ 560–820 nm).
- **Object types.** Asteroids/NEOs, comets, supernovae, variable stars.
- **Instruments.** Four 0.5 m Wright-style telescopes — Haleakala (Hawaii,
  two), El Sauce (Chile), South Africa (Sutherland); later expanded.
- **Observation period.** 2015–present (ATLAS project; University of
  Hawaii / Las Cumbres Observatory).
- **Sky coverage.** Entire sky visible from its sites (effectively all
  sky across the network), ~nightly cadence.
- **Depth/limits.** ~19–20 mag per exposure; ~30 s exposures; image
  subtraction detects changes to ~19.5.
- **Data format.** Difference-image alerts + photometry; public web
  interface and alert streams.
- **Access.** fallingstar.com / atlas.fallingstar.com; public photometry
  queries.
- **Selection effects.** Weather/site-dependent; lunar interference;
  saturation near bright sources; small aperture → shallow for distant
  transients.
- **Completeness.** Good for NEOs >~100 m and bright transients;
  completeness for faint transients lower than ZTF.
- **Known limitations.** Shallow depth; two-color photometry only;
  reference-image quality varies.
- **Documentation.** Tonry et al. 2018 (PASP); ATLAS survey papers.
- **Scientific uses.** NEO discovery and impact monitoring (several
  impactors detected hours before entry); discovery of 'Oumuamua (1I) and
  2I/Borisov; SN discoveries; public outreach.

---------------------------------------------------------------------
3.6 Kepler / K2 Mission Catalogues
---------------------------------------------------------------------

- **Purpose.** Space photometric survey for transiting exoplanets and
  stellar variability; K2 was the extended mission after reaction-wheel
  failure.
- **Wavelength coverage.** Broadband optical ≈ 420–900 nm (single band).
- **Object types.** Exoplanet host stars, eclipsing binaries, pulsators,
  AGN, solar-system bodies.
- **Instruments.** Kepler space telescope: 0.95 m Schmidt, 42 CCDs,
  105 deg² field of view toward Cygnus/Lyra.
- **Observation period.** Kepler prime: May 2009 – May 2013 (4 years,
  one field); K2: 2014–2018 (80+ campaigns along ecliptic).
- **Sky coverage.** Prime: ~115 deg² single field; K2: ~20 different
  fields along ecliptic.
- **Depth/limits.** V ≈ 9–15 typical targets; photometric precision
  ~10–100 ppm for quiet stars; cadences 1 min / 29.4 min.
- **Data format.** FITS light curves + target pixel files + full-frame
  images; served by MAST.
- **Access.** mast.stsci.edu (MAST); Kepler/K2 archives.
- **Selection effects.** Fixed field(s); preselected stellar sample
  (not all-sky); crowding and contamination in dense field; K2 pointing
  drift reduces precision; detection efficiency depends on stellar
  variability and pipeline completeness.
- **Completeness.** Kepler candidate catalogs (KOI, K2-validated) have
  published completeness estimates; TCE pipeline recovery ~70–90%
  depending on period/amplitude.
- **Known limitations.** Long-cadence only for most stars; stellar noise
  limits Earth-size detection to quiet dwarfs; no spectroscopy (needs
  ground follow-up); field no longer observable.
- **Documentation.** Borucki et al. 2010; Thompson et al. 2018 (DR25);
  MAST Kepler/K2 archive docs.
- **Scientific uses.** Statistical occurrence rates of planets
  (η⊕); first rocky-planet detections (Kepler-10b, Kepler-452b);
  asteroseismology of thousands of stars; eclipsing-binary and stellar
  physics; stellar rotation and activity cycles.

---------------------------------------------------------------------
3.7 TESS (Transiting Exoplanet Survey Satellite)
---------------------------------------------------------------------

- **Purpose.** All-sky space photometric survey for transiting
  exoplanets around bright, nearby stars; also stellar astrophysics.
- **Wavelength coverage.** Red-optical ≈ 600–1000 nm (4 cameras).
- **Object types.** Exoplanet hosts, binaries, pulsators, flaring stars,
  comets/asteroids.
- **Instruments.** TESS spacecraft: 4 wide-field cameras (16.8° × 24°
  each), 2-minute cadence for ~200,000 preselected stars + 30/10-min
  full-frame images.
- **Observation period.** Launch April 2018; operations ongoing; each
  sky sector observed ~27 days.
- **Sky coverage.** All sky over 26 sectors in primary mission
  (2018–2020); extended missions continue; southern ecliptic poles
  get ~351 days of coverage across sectors.
- **Depth/limits.** Bright stars I ≲ 13 for 2-min cadence; FFI limit
  ~I ≈ 15–16; photometric precision ~few hundred ppm for bright stars.
- **Data format.** FITS light curves + target pixel files + FFIs; MAST.
- **Access.** mast.stsci.edu; TESS portal; ExoFOP-TESS.
- **Selection effects.** 27-day baseline per sector limits sensitivity
  to long-period planets; two hemispheres overlap at ecliptic poles
  giving longer baseline; scattered light from Earth/Moon affects some
  orbits; preselection of 2-min targets introduces target-selection bias.
- **Completeness.** TOI catalogs have published vetting completeness;
  detection efficiency varies with stellar brightness, crowding, and
  period.
- **Known limitations.** Short baseline → only short-period planets
  (≲35 d for most sectors); red-optical band → poor for late M dwarfs?
  (actually good for cool stars, but contaminated by stellar activity);
  no RV capability.
- **Documentation.** Ricker et al. 2015; Jenkins et al. 2016; MAST TESS
  archive; TOI release notes.
- **Scientific uses.** >700 confirmed planets (as of mid-2020s); dozens
  of habitable-zone candidates (TOI-700 d, LHS 1140 b analogues);
  asteroseismology of bright stars; eclipsing binaries; supernova
  shock breakout; asteroids.

---------------------------------------------------------------------
3.8 NASA Exoplanet Archive
---------------------------------------------------------------------

- **Purpose.** Curated, heterogeneous database of exoplanet measurements
  and derived parameters, run by Caltech/IPAC for NASA.
- **Wavelength coverage.** N/A — it aggregates data from radial velocity,
  transit, microlensing, direct imaging, astrometry.
- **Object types.** Confirmed planets, Kepler/K2/TESS Objects of
  Interest (TOIs), candidate planets, stellar and planetary parameters,
  occurrence-rate tables.
- **Instruments.** None itself; aggregates Kepler, TESS, ground surveys
  (HARPS, Keck, etc.), microlensing surveys (OGLE, MOA), direct imaging.
- **Observation period.** Archive operational 2011–present; continuous
  updates.
- **Sky coverage.** All sky (as contributed by source surveys).
- **Depth/limits.** N/A — completeness depends on source surveys;
  inclusion criteria are published.
- **Data format.** Relational tables (planetary systems, TOIs, stellar
  parameters, Kepler light-curve metadata); TAP/PSQL interfaces; CSV
  bulk downloads.
- **Access.** exoplanetarchive.ipac.caltech.edu; TAP API; astroquery.
- **Selection effects.** Inherits all biases of source surveys;
  "confirmed planet" status depends on community follow-up; completeness
  varies by detection method (transit biased to short periods, RV to
  massive close-in, microlensing to wide orbits, imaging to young
  self-luminous planets).
- **Completeness.** Best available consolidated list; not a uniform
  survey — treat statistical samples carefully.
- **Known limitations.** Parameters from different sources can conflict
  (updated continuously); some parameters are model-dependent
  (e.g., masses from mass–radius relations); nomenclature updates.
- **Documentation.** Akeson et al. 2013; archive documentation and table
  descriptions.
- **Scientific uses.** Standard reference for exoplanet demographics,
  occurrence rates, and follow-up target selection; TAP queries for
  machine-readable access; composite-parameter tables.

---------------------------------------------------------------------
3.9 SkyMapper Southern Sky Survey (SMSS)
---------------------------------------------------------------------

- **Purpose.** Six-band optical survey of the entire southern sky with
  the SkyMapper 1.3 m telescope at Siding Spring Observatory, Australia.
- **Wavelength coverage.** Six filters u, v, g, r, i, z spanning
  ≈ 350–1000 nm (the v band is a unique intermediate blue filter).
- **Object types.** Stars, galaxies, star clusters, asteroids, minor
  planets.
- **Instruments.** SkyMapper 1.3 m telescope, ANU Siding Spring; 32-CCD
  mosaic camera, ~5.7 deg² FOV.
- **Observation period.** Survey 2014–2021 (shut down 2024); data
  releases DR1 (2018), DR2 (2020), DR3 (2021), DR4 (2021).
- **Sky coverage.** Entire southern sky (δ < +10° nominally; ~21,000
  deg² effective).
- **Depth/limits.** Single-epoch ~u 18.5–19, v 18.7, g 19.2, r 19.2,
  i 19.0, z 18.8; deeper in overlap regions; catalog ~several hundred
  million sources (order of magnitude).
- **Data format.** FITS images + SQL/CSV catalogs; Data Central /
  ANU archive.
- **Key columns.** Object IDs, RA/Dec (J2000), six-band magnitudes +
  errors, sharpness/flags, extended-source flags.
- **Access.** datacentral.org.au (Data Central); CASDA/ANU archives.
- **Selection effects.** Southern-sky only; single-epoch depth is
  shallow vs. stacked surveys; Galactic plane crowding; Moon-avoidance
  and weather gaps.
- **Completeness.** Good for bright–moderate stars and galaxies; not
  competitive for deep extragalactic work vs. DES/LSST.
- **Known limitations.** Single-epoch (little time-domain); calibration
  refined across releases; u/v bands affected by atmospheric extinction.
- **Documentation.** Wolf et al. 2018 (SMSS DR1); SkyMapper DR2/DR3/DR4
  papers.
- **Scientific uses.** Stellar astrophysics and metallicity studies
  (v-band is a powerful metallicity diagnostic); Galactic archaeology;
  southern-sky photometric reference; local dwarf-galaxy searches.

---------------------------------------------------------------------
3.10 DESI Legacy Imaging Surveys (DECaLS / BASS / MzLS)
---------------------------------------------------------------------

- **Purpose.** Wide-area optical imaging produced specifically as the
  photometric target-selection base for the DESI spectroscopic survey;
  also a standalone science dataset.
- **Wavelength coverage.** g, r, z, i (DECaLS); g, r, z (BASS/MzLS);
  plus WISE W1/W2 forced photometry; ≈ 400–1000 nm.
- **Object types.** Galaxies, stars, quasars, asteroids.
- **Instruments.** Dark Energy Camera on the Blanco 4 m (CTIO,
  DECaLS); Bok 2.3 m (BASS); Mayall 4 m (MzLS); Mayall z-band camera.
- **Observation period.** DECaLS 2014–2019; BASS 2015–2017; MzLS
  2013–2016; public releases through ~2021+.
- **Sky coverage.** ~14,000 deg² north Galactic cap footprint matching
  DESI targeting.
- **Depth/limits.** ~5σ depths g ≈ 24.0, r ≈ 23.4, z ≈ 22.5, i ≈ 23.4
  (AB); ~3–5 epochs per band.
- **Data format.** FITS + Tractor catalogs (FITS/Parquet); NOIRLab
  Astro Data Archive and Legacy Surveys site.
- **Key columns.** Source IDs, RA/Dec, griz fluxes (nanomaggy), shape
  parameters, WISE forced-photometry fluxes, masks.
- **Access.** legacy-spectroscopy.org; NOIRLab archive; `astroquery`
  services.
- **Selection effects.** Northern-cap footprint; target-selection
  motivated survey design; WISE deblending approximations in crowded
  regions.
- **Completeness.** Deep and uniform over footprint; Tractor catalogs
  well characterized.
- **Known limitations.** Northern sky only; shallower than LSST will be;
  forced photometry model-dependent in crowded fields.
- **Documentation.** Dey et al. 2019 (DECaLS); Legacy Surveys data
  release papers.
- **Scientific uses.** DESI target selection (LRG/ELG/QSO samples);
  photometric redshifts; Milky Way studies; imaging-based large-scale
  structure; LSST-era calibration cross-checks.

---------------------------------------------------------------------
3.11 J-PAS (Javalambre Physics of the Accelerating Universe
    Astrophysical Survey)
---------------------------------------------------------------------

- **Purpose.** 54-filter narrow-band optical survey designed for
  photometric-redshift precision rivaling low-resolution spectroscopy.
- **Wavelength coverage.** ~54 narrow-band filters ≈ 400–900 nm plus
  u, g, r, i, z broad bands (J-PAS filter system).
- **Object types.** Galaxies, stars, quasars; designed primarily for
  extragalactic science.
- **Instruments.** JAST/T80 and JST/T250 telescopes at Observatorio
  Astrofísico de Javalambre, Spain; large-format mosaic cameras.
- **Observation period.** Survey operations from ~2017; data releases
  DR1 (2023) onward.
- **Sky coverage.** Planned ~8,500 deg²; early releases cover a subset.
- **Depth/limits.** ~AB 22–23 per band; catalog depth driven by narrow-
  band exposure times.
- **Data format.** FITS images + catalogs via J-PAS archive and
  CEFCA.
- **Key columns.** Object IDs, RA/Dec, 54 narrow-band + 5 broad-band
  magnitudes, photo-z estimates, morphological parameters.
- **Access.** j-pas.org / CEFCA archive; CDS/VizieR release tables.
- **Selection effects.** Northern hemisphere; narrow-band depth limits
  surface-brightness sensitivity; survey still completing footprint.
- **Completeness.** Improving with each release; photometric system
  stable and well calibrated.
- **Known limitations.** Narrow-band imaging is shallower than broad-
  band equivalents; early data releases cover limited area.
- **Documentation.** Bonoli et al. 2021 (J-PAS overview); data release
  papers.
- **Scientific uses.** High-precision photometric redshifts (σ_z ~0.003
  for bright galaxies); baryon acoustic oscillations without
  spectroscopy; galaxy evolution; stellar parameter estimation.

---------------------------------------------------------------------
3.12 S-PLUS (Southern Photometric Local Universe Survey)
---------------------------------------------------------------------

- **Purpose.** 12-filter optical survey of the southern sky optimized
  for nearby-galaxy and resolved-stellar-population science.
- **Wavelength coverage.** u, g, r, i, z broad bands + 7 narrow bands
  (J0378, J0395, J0410, J0430, J0515, J0660, J0861 ≈ 378–861 nm).
- **Object types.** Galaxies (especially nearby), stars, star clusters.
- **Instruments.** T80-South telescope, Cerro Tololo (NOIRLab); 9k×9k
  CCD mosaic.
- **Observation period.** Survey 2017–present.
- **Sky coverage.** Southern sky, ~9,300 deg² planned.
- **Depth/limits.** ~AB 20–21 per band typical; designed for bright-
  source resolved studies rather than extreme depth.
- **Data format.** FITS images + catalogs via NOIRLab/CTIO and S-PLUS
  portal.
- **Key columns.** Object IDs, RA/Dec, 12-band photometry, photo-z,
  flags.
- **Access.** plus-survey.org; NOIRLab archive.
- **Selection effects.** Southern sky; survey area overlaps Stripe 82-
  like equatorial strips; narrow-band filters chosen for specific
  science cases.
- **Completeness.** Good for its magnitude range; shallow vs. deep
  surveys by design.
- **Known limitations.** Smaller area and shallower than LSST/Euclid;
  still accumulating area.
- **Documentation.** Mendes de Oliveira et al. 2019 (S-PLUS DR1).
- **Scientific uses.** Nearby galaxy properties (star formation,
  metallicity via narrow bands); resolved stellar populations; Milky
  Way structure; calibration for southern surveys.

---------------------------------------------------------------------
3.13 Kepler Objects of Interest (KOI / KIC Catalogues)
---------------------------------------------------------------------

- **Purpose.** Candidate-transiting-object catalogues produced by the
  Kepler/K2 pipeline — the parent list from which confirmed exoplanets
  are vetted.
- **Wavelength coverage.** Kepler broadband optical ≈ 420–900 nm.
- **Object types.** ~200,000+ Kepler targets; tens of thousands of
  Threshold Crossing Events (TCEs) and KOIs; eclipsing binaries,
  stellar variability, instrumental false positives.
- **Instruments.** Kepler spacecraft (prime field) and K2 campaigns.
- **Observation period.** DR1 (2010), Q1–Q17 data releases, final
  cumulative KOI tables ~2018.
- **Sky coverage.** Kepler field (~115 deg²); K2 ecliptic fields.
- **Depth/limits.** V ≈ 9–16 targets; detection threshold set by
  transit S/N; completeness published (e.g., DR25 recovery rates).
- **Data format.** FITS light curves + candidate tables; MAST.
- **Key columns.** KOI/KIC IDs, RA/Dec, ephemeris (period, epoch,
  duration, depth), stellar parameters, disposition flags
  (CONFIRMED/CANDIDATE/FALSE POSITIVE).
- **Access.** MAST (mast.stsci.edu); NASA Exoplanet Archive mirrors;
  VizieR (J/ApJS).
- **Selection effects.** Preselected stellar sample; detection
  efficiency varies with orbital period, transit depth, stellar noise;
  false-positive rate high for single-transit candidates.
- **Completeness.** Published per-release completeness functions;
  ~2,300+ confirmed planets emerged from KOIs.
- **Known limitations.** Candidates require ground-based follow-up;
  pipeline completeness drops for long-period and small planets;
  instrumental systematics (safe modes, thermal drift) create
  correlated noise.
- **Documentation.** Thompson et al. 2018 (DR25); KOI disposition
  papers.
- **Scientific uses.** Exoplanet occurrence-rate studies; false-
  positive rate calibration; target lists for RV follow-up; eclipsing-
  binary and variability mining.

---------------------------------------------------------------------
3.14 TESS Objects of Interest (TOI) and Candidate Target List (CTL)
---------------------------------------------------------------------

- **Purpose.** TOI catalogues list transit-like signals detected in
  TESS full-frame images; the CTL ranks ~10^6+ stars by expected
  planet-detection yield for the 2-minute-cadence target list.
- **Wavelength coverage.** TESS red-optical ≈ 600–1000 nm.
- **Object types.** Planet candidates, eclipsing binaries, stellar
  variability; CTL is a target-prioritization list, not a detection
  catalog.
- **Instruments.** TESS spacecraft (4 cameras).
- **Observation period.** TOI releases ~monthly since 2018;
  CTLv8+ with each sector/extended mission.
- **Sky coverage.** All sky across sectors; ecliptic poles get longest
  baselines.
- **Depth/limits.** TOI detection to ~I ≈ 16 in FFIs; CTL ranks down
  to T ≈ 16–17.
- **Data format.** FITS light curves + TOI/CTL tables; MAST + ExoFOP-
  TESS.
- **Key columns.** TIC IDs, RA/Dec, TOI number, ephemeris (period,
  depth, duration), stellar parameters, vetting disposition; CTL
  ranks/priors.
- **Access.** MAST; ExoFOP-TESS (exofop.ipac.caltech.edu); NASA
  Exoplanet Archive.
- **Selection effects.** TOIs are algorithm+vetting products —
  completeness varies with sector depth and crowding; CTL priority
  reflects 27-day baseline limitation.
- **Completeness.** >7,000 TOIs; >700 confirmed planets; many TOIs are
  false positives resolved by follow-up.
- **Known limitations.** Short baselines → period/aliasing ambiguities;
  crowding in FFI photometry; vetting is partly human/automated hybrid.
- **Documentation.** Guerrero et al. 2021 (TOI catalog); Stassun et
  al. 2018 (CTL); MAST TESS docs.
- **Scientific uses.** Bright-star exoplanet discovery; follow-up
  target selection; TTV and multi-planet system studies; stellar
  astrophysics from FFI light curves.

======================================================================
PART IV — DATABASE AND LITERATURE SERVICES
======================================================================

---------------------------------------------------------------------
4.1 SIMBAD (Set of Identifications, Measurements, and Bibliography for
    Astronomical Data)
---------------------------------------------------------------------

- **Purpose.** Object database of the CDS: cross-identifications,
  basic measurements, and bibliographic references for essentially all
  named astronomical objects.
- **Wavelength coverage.** N/A — metadata aggregator.
- **Object types.** Stars, galaxies, nebulae, clusters, quasars,
  solar-system bodies, instruments, publications-related objects.
- **Instruments.** None — built from literature ingestion and
  cross-matching.
- **Observation period.** Operational since 1981; continuously updated.
- **Sky coverage.** All sky.
- **Depth/limits.** ~20+ million objects (order of magnitude; grows
  continuously).
- **Data format.** Relational database; web queries, TAP/VOTable
  services, scripting via astroquery.
- **Access.** simbad.cds.unistra.fr; CDS TAP; VOTable output.
- **Selection effects.** Inherits literature biases; objects only appear
  once named in publications; coordinate precision heterogeneous;
  quality control relies on human/automated curation.
- **Completeness.** Excellent for named/observed objects; poor for
  uncatalogued faint sources.
- **Known limitations.** Historical heterogeneity (early data entered
  from print catalogues); duplicate handling improved but not perfect;
  photometric measurements are sparse and nonuniform.
- **Documentation.** SIMBAD documentation; CDS help pages; papers by
  Wenger et al. (2000) and updates.
- **Scientific uses.** Universal first stop for object lookup, cross-
  identification, and literature search; coordinates for telescope
  pointing; reference counts for impact metrics.

---------------------------------------------------------------------
4.2 VizieR
---------------------------------------------------------------------

- **Purpose.** CDS repository for published astronomical catalogues —
  the "catalogue of catalogues"; hosts tables from papers and surveys.
- **Wavelength coverage.** All wavelengths (whatever the source
  catalogues cover).
- **Object types.** Any tabulated astronomical data.
- **Instruments.** None — storage/aggregation service.
- **Observation period.** Operational since ~1990s; continuous additions.
- **Sky coverage.** All sky (as sources).
- **Depth/limits.** ~20,000+ catalogues hosted (order of magnitude).
- **Data format.** Machine-readable tables (ASCII/FITS/VOTable) with
  ReadMe documentation per catalogue; queries via web, FTP, TAP.
- **Access.** vizier.cds.unistra.fr; FTP mirrors; astroquery.vizier.
- **Selection effects.** Inherits source-catalogue biases; catalogues
  may be superseded but remain accessible (versioned).
- **Completeness.** Very broad; depends entirely on published catalogues.
- **Known limitations.** Quality control varies — relies on publisher
  curation; some catalogues stale or superseded without deprecation
  flags; unit/coordinate-convention quirks per catalogue.
- **Documentation.** VizieR documentation; ReadMe files per catalogue;
  Ochsenbein & Dubois 2000.
- **Scientific uses.** Standard distribution channel for most published
  catalogues (including HD, Hipparcos, Tycho-2, Chandra, XMM, Fermi, etc.);
  reproducibility backbone for papers.

---------------------------------------------------------------------
4.3 NASA/IPAC Extragalactic Database (NED)
---------------------------------------------------------------------

- **Purpose.** Extragalactic object database: positions, redshifts,
  photometry, spectra, images, distances, and literature for galaxies
  and extragalactic sources.
- **Wavelength coverage.** N/A — aggregates all bands.
- **Object types.** Galaxies, quasars, galaxy clusters, supernovae,
  other extragalactic sources.
- **Instruments.** None — literature/data aggregator.
- **Observation period.** Operational since 1990; continuously updated.
- **Sky coverage.** All sky.
- **Depth/limits.** >300 million objects (order of magnitude); includes
  faint photometric-only objects.
- **Data format.** Relational database; web, TAP/CAOM APIs.
- **Access.** ned.ipac.caltech.edu; TAP services.
- **Selection effects.** Extragalactic-only (Galactic objects excluded
  or minimal); includes objects with only photometric redshifts or even
  no redshift; literature-driven completeness.
- **Completeness.** Very large for extragalactic objects; quality varies.
- **Known limitations.** Distance estimates model-dependent (Hubble-law
  redshift distances for z≈0 objects are flagged); heterogeneous
  parameter provenance; occasional duplicates.
- **Documentation.** NED documentation; Helou et al. 1991; updates.
- **Scientific uses.** First stop for extragalactic object research;
  redshift compilation; SED building; cross-identification with other
  surveys; spectrum/image retrieval links.

---------------------------------------------------------------------
4.4 HEASARC (High Energy Astrophysics Science Archive Research
    Center)
---------------------------------------------------------------------

- **Purpose.** NASA's archive for high-energy astrophysics missions —
  X-ray, gamma-ray, and extreme-UV missions — plus their catalog
  products.
- **Wavelength coverage.** Hosts missions spanning X-ray (Chandra,
  XMM mirrors via HEASARC indexes, NICER, Swift, NuSTAR, RXTE,
  Einstein, ROSAT pointed), gamma-ray (Fermi, CGRO/EGRET, INTEGRAL,
  Swift-BAT), EUV/UV (EUVE, GALEX via MAST), and neutrino-adjacent
  products.
- **Object types.** Observation-level data (events, spectra, images)
  plus mission catalogs (2RXS, 105-month BAT, Fermi catalogs, etc.).
- **Instruments.** N/A — archive service.
- **Observation period.** Operational since ~1990; continuously updated.
- **Sky coverage.** As per hosted missions (all-sky for survey
  missions; pointed for observatories).
- **Depth/limits.** N/A — inherits mission sensitivities.
- **Data format.** FITS event files, spectra, images; standardized
  OGIP/FITS formats; catalog tables.
- **Key services/columns.** Observation search by coordinates/time/
  target; catalog tables (e.g., 2RXS, BAT105); `heasoft` software suite;
  TAP/VO services.
- **Access.** heasarc.gsfc.nasa.gov; `astroquery.heasarc`.
- **Selection effects.** Archive is complete for public mission data;
  proprietary periods apply to recent observations.
- **Completeness.** Complete for executed public observations.
- **Known limitations.** Heterogeneous legacy formats; calibration
  pipelines differ per mission; some pre-1990s data poorly indexed.
- **Documentation.** HEASARC archive documentation; OGIP standards.
- **Scientific uses.** Uniform access point for all NASA high-energy
  missions; catalog hosting (ROSAT, BAT, Fermi, INTEGRAL); spectral
  analysis with XSPEC/HEASoft.

---------------------------------------------------------------------
4.5 MAST (Mikulski Archive for Space Telescopes)
---------------------------------------------------------------------

- **Purpose.** NASA's multi-mission archive for space-telescope data —
  the primary access point for HST, JWST, Kepler/K2, TESS, GALEX,
  IUE, FUSE, TESS, Swift-UVOT, and ground-based survey mirrors.
- **Wavelength coverage.** UV/optical/IR ≈ 100 nm–28.5 µm across hosted
  missions; mission-specific.
- **Object types.** Any observed target — galaxies, stars, planets,
  solar-system bodies.
- **Instruments.** N/A — archive service.
- **Observation period.** Operational since ~1997; continuously updated.
- **Sky coverage.** Pointed observations (non-uniform) plus all-sky
  survey products (GALEX, Pan-STARRS1 mirror).
- **Depth/limits.** N/A — mission-dependent.
- **Data format.** FITS products (calibrated images, spectra, light
  curves); searchable via MAST portal; astroquery.mast.
- **Key services/columns.** Observation metadata (coordinates, filters,
  exposure times, proposal IDs); HLSP high-level science products;
  bulk-download interfaces.
- **Access.** mast.stsci.edu; MAST APIs; astroquery.
- **Selection effects.** Proposal-driven pointing distribution;
  proprietary-period exclusions until public.
- **Completeness.** Complete for public data of hosted missions.
- **Known limitations.** Heterogeneous product quality across missions
  and instruments; legacy data formats require mission-specific
  knowledge.
- **Documentation.** MAST documentation; mission-specific handbooks.
- **Scientific uses.** Unified access to space-telescope data;
  exoplanet light curves (Kepler/TESS); UV surveys (GALEX); HST/JWST
  deep fields; HLSP catalogs.

---------------------------------------------------------------------
4.6 IRSA (NASA/IPAC Infrared Science Archive)
---------------------------------------------------------------------

- **Purpose.** IPAC archive for infrared and sub-mm missions — 2MASS,
  WISE/NEOWISE, Spitzer, Herschel, Planck, IRAS, Akari mirrors, and
  survey data products.
- **Wavelength coverage.** ~1 µm–1 mm (near-IR through sub-mm).
- **Object types.** Any infrared-detected source; survey catalogs and
  images.
- **Instruments.** N/A — archive service.
- **Observation period.** Operational since ~1990s; continuous.
- **Sky coverage.** As per hosted missions (all-sky for 2MASS/WISE/
  IRAS; pointed for Spitzer/Herschel).
- **Depth/limits.** N/A — mission-dependent.
- **Data format.** FITS images + ASCII/FITS catalogs; IRSA services;
  `astroquery.ipac.irsa`.
- **Key services/columns.** Catalog tables (2MASS PSC, AllWISE,
  IRAS PSC/FSC, AKARI), image cutout services, cross-match tools.
- **Access.** irsa.ipac.caltech.edu.
- **Selection effects.** Inherits mission biases (confusion, depth,
  coverage).
- **Completeness.** Complete for public mission data.
- **Known limitations.** Heterogeneous mission formats; some legacy
  catalog quirks (IRAS quality flags).
- **Documentation.** IRSA documentation; mission Explanatory
  Supplements.
- **Scientific uses.** Primary access for 2MASS/WISE catalogs; Spitzer
  and Herschel data; sub-mm surveys; cross-mission SED building.

---------------------------------------------------------------------
4.7 CADC (Canadian Astronomy Data Centre)
---------------------------------------------------------------------

- **Purpose.** National archive for Canadian and partner observatories —
  CFHT, VLA/VLBA, Gemini (GSA), JCMT, ALMA mirror products, and survey
  archives.
- **Wavelength coverage.** Optical/IR (CFHT, Gemini) through radio
  (VLA/VLBA) — CADC is wavelength-agnostic.
- **Object types.** Any observed target.
- **Instruments.** N/A — archive service.
- **Observation period.** Operational since ~1980s; continuous.
- **Sky coverage.** Pointed fields (non-uniform); survey products
  (e.g., CFHTLS) cover large contiguous areas.
- **Depth/limits.** N/A — facility-dependent.
- **Data format.** FITS images/spectra/visibilities; CADC archive
  interfaces.
- **Key services/columns.** Observation metadata, program IDs,
  calibration status; search by coordinates/time/instrument.
- **Access.** cadc-ccda.hia-iha.nrc-cnrc.gc.ca.
- **Selection effects.** Proposal-driven; proprietary periods.
- **Completeness.** Complete for public data of hosted facilities.
- **Known limitations.** Smaller user base than NASA archives →
  sometimes less discoverable; legacy formats.
- **Documentation.** CADC documentation; facility handbooks.
- **Scientific uses.** CFHT Legacy Survey access; Gemini Observatory
  Archive (GSA); VLA/VLBA data access; JCMT/SCUBA-2 archive.

---------------------------------------------------------------------
4.8 NOIRLab Astro Data Archive
---------------------------------------------------------------------

- **Purpose.** Archive for NOIRLab (US ground-based optical/IR) —
  CTIO, KPNO, Gemini (shared with CADC), DECam surveys, and public
  survey data products.
- **Wavelength coverage.** Optical/IR ≈ 300–2500 nm.
- **Object types.** Any observed target; survey catalogs.
- **Instruments.** N/A — archive service.
- **Observation period.** Operational since ~2010s (merging earlier
  NOAO archives); continuous.
- **Sky coverage.** Pointed fields + survey footprints (DES, DESI
  Legacy Imaging Surveys).
- **Depth/limits.** N/A — facility-dependent.
- **Data format.** FITS images/spectra; Astro Data Archive portal;
  `astroquery` support.
- **Key services/columns.** Observation metadata; quick-look and
  science-ready products; survey data releases.
- **Access.** astroarchive.noirlab.edu.
- **Selection effects.** Proposal-driven; survey footprints
  non-uniform.
- **Completeness.** Complete for public data.
- **Known limitations.** Catalog discovery sometimes easier via survey
  portals than the archive.
- **Documentation.** NOIRLab archive documentation.
- **Scientific uses.** DES/DESI data products; DECam archival data;
  public survey access for the US ground-based community.

---------------------------------------------------------------------
4.9 Transient Name Server (TNS)
---------------------------------------------------------------------

- **Purpose.** IAU-sanctioned platform for reporting, naming, and
  classifying transient astronomical events (supernovae, TDEs,
  novae, kilonovae, etc.).
- **Wavelength coverage.** N/A — metadata/classification service.
- **Object types.** >100,000 transients with names (SN YYYYxxx,
  AT YYYYxxxx, etc.), classifications, and redshifts.
- **Instruments.** N/A — reports ingest discovery-stream data.
- **Observation period.** Operational since 2016; continuous.
- **Sky coverage.** All sky.
- **Depth/limits.** N/A — completeness depends on discovery surveys.
- **Data format.** Web interface + API; classifications and metadata.
- **Key columns.** TNS name, coordinates, discovery date/magnitude,
  classification, redshift, host galaxy, references.
- **Access.** wis-tns.org.
- **Selection effects.** Inherits discovery-survey biases (ZTF, ATLAS,
  amateur surveys); classification completeness variable.
- **Completeness.** Good for bright/recent transients; historical
  supernovae partially covered.
- **Known limitations.** Reporting depends on discoverer submission;
  classification lag for faint events; duplicates across streams.
- **Documentation.** TNS documentation; IAU transient-naming protocol.
- **Scientific uses.** Canonical transient naming and classification;
  follow-up coordination; supernova rate studies; gravitational-wave
  counterpart naming (e.g., GW170817/AT2017gfo).

---------------------------------------------------------------------
4.10 Open Exoplanet Catalogue (OEC)
---------------------------------------------------------------------

- **Purpose.** Community-maintained, open-source compilation of all
  confirmed exoplanets and candidate signals with full provenance.
- **Wavelength coverage.** N/A — aggregates all detection methods.
- **Object types.** Confirmed planets, unconfirmed candidates, stellar
  and planetary parameters, discovery references.
- **Instruments.** N/A — aggregated catalog.
- **Observation period.** Operational ~2011–present.
- **Sky coverage.** All sky.
- **Depth/limits.** N/A — includes all published detections.
- **Data format.** YAML/JSON database files on GitHub; web interface;
  downloadable tables.
- **Key columns.** Planet name/designation, host star, orbital
  parameters (period, semi-major axis, eccentricity), masses/radii,
  discovery method, discovery reference, data provenance flags.
- **Access.** openexoplanetcatalogue.com; GitHub repository.
- **Selection effects.** Literature-driven; includes candidates at
  varying confidence; not a uniform survey.
- **Completeness.** Broad coverage; sometimes lags newest
  announcements; duplicates possible between naming systems.
- **Known limitations.** Parameter provenance heterogeneous; community
  curation; superseded in many respects by NASA Exoplanet Archive for
  vetted parameters.
- **Documentation.** Rein 2012; repository documentation.
- **Scientific uses.** Open reproducible exoplanet dataset; quick
  lookups; ML training sets; community corrections.

---------------------------------------------------------------------
4.11 Extrasolar Planets Encyclopaedia (exoplanet.eu / EPE)
---------------------------------------------------------------------

- **Purpose.** Paris Observatory-hosted catalogue of confirmed
  exoplanets and their host stars, updated with literature values.
- **Wavelength coverage.** N/A — aggregated catalog.
- **Object types.** Confirmed exoplanets, stellar parameters, orbital
  parameters, discovery references.
- **Instruments.** N/A — compiled catalog.
- **Observation period.** Operational ~1995–present.
- **Sky coverage.** All sky.
- **Depth/limits.** N/A.
- **Data format.** Web database + downloadable tables (VOTable/FITS).
- **Key columns.** Planet designations, host-star parameters, orbital
  elements, masses/radii/temperatures, discovery facility/year.
- **Access.** exoplanet.eu.
- **Selection effects.** Confirmed-planet focus; literature-driven.
- **Completeness.** Good for published confirmed planets; candidate
  planets not systematically included.
- **Known limitations.** Update cadence can lag; some parameters not
  updated after re-analysis papers.
- **Documentation.** Schneider et al.; exoplanet.eu documentation.
- **Scientific uses.** Long-running reference for exoplanet parameters;
  orbital-architecture studies; habitability-zone assessments.

======================================================================
PART V — HIGH-ENERGY AND RADIO SURVEYS
======================================================================

---------------------------------------------------------------------
5.1 ATNF Pulsar Catalogue
---------------------------------------------------------------------

- **Purpose.** Authoritative catalogue of known pulsars maintained by the
  Australia Telescope National Facility.
- **Wavelength coverage.** Radio (mostly ~400 MHz–3 GHz timing;
  catalogue parameters are timing-derived, not image photometry).
- **Object types.** Pulsars (normal, millisecond, magnetars-in-pulsar-
  mode), including some candidates.
- **Instruments.** Compiled from pulsar timing observations worldwide
  (Parkes, Jodrell Bank, Arecibo, FAST, etc.).
- **Observation period.** Catalogue initiated ~1990s; updated roughly
  annually.
- **Sky coverage.** All sky (declination-limited by contributing
  telescopes' latitude — southern pulsars historically under-sampled).
- **Depth/limits.** ~3,000+ pulsars (order of magnitude, ~3,300 as of
  mid-2020s); flux limits vary; faint pulsars missing.
- **Data format.** Published tables (monthly/arXiv updates); web
  interface; VizieR mirrors.
- **Access.** www.atnf.csiro.au/research/pulsar/psrcat; VizieR.
- **Selection effects.** Strong beaming and luminosity-function bias;
  dispersion smearing hides distant/high-DM pulsars; acceleration
  searches needed for binaries; survey sensitivity varies by telescope.
- **Completeness.** Good for bright/nearby pulsars; incomplete for
  faint, high-DM, or heavily scattered pulsars.
- **Known limitations.** Timing parameters epoch-dependent; some
  "pulsars" are candidates awaiting confirmation; flux densities at
  reference frequencies only.
- **Documentation.** Manchester et al. 2005 (AJ 129, 1993); catalogue
  papers and online docs.
- **Scientific uses.** Pulsar timing-array (PTA) target lists; tests of
  GR (binary pulsars); Galactic electron-density modeling; population
  synthesis; magnetar studies.

---------------------------------------------------------------------
5.2 ROSAT All-Sky Survey (RASS) Catalogues
---------------------------------------------------------------------

- **Purpose.** First imaging all-sky X-ray survey; catalogues of X-ray
  sources detected by ROSAT.
- **Wavelength coverage.** Soft X-ray 0.1–2.4 keV (PSPC), some HRI
  pointed data.
- **Object types.** AGN/quasars, stars (coronal emitters), clusters of
  galaxies, supernova remnants, X-ray binaries.
- **Instruments.** ROSAT satellite (1990–1999), PSPC imaging detector.
- **Observation period.** All-sky survey August 1990 – February 1991;
  pointed phase 1991–1999.
- **Sky coverage.** Entire sky.
- **Depth/limits.** Typical exposure ~400–600 s per sky position
  (longer near ecliptic poles); limiting count rates ~0.01–0.05 cts/s
  (~10^-13 erg/cm²/s in 0.1–2.4 keV depending on spectrum).
- **Data format.** Source catalogs: 1RXS (bright, ~18,800 sources),
  2RXS (faint, ~135,000), 2RXF (faint survey), RASS-BSC; FITS +
  tables.
- **Access.** HEASARC (heasarc.gsfc.nasa.gov); MPE ROSAT archive;
  VizieR.
- **Selection effects.** Soft-band biased (misses heavily absorbed
  sources); angular resolution ~30–60″ → confusion in crowded fields;
  exposure non-uniform (ecliptic poles deep); variability between scans.
- **Completeness.** ~137,000 sources in 2RXS; complete to stated flux
  limit for point sources away from confusion.
- **Known limitations.** Large positional errors (~10–30″ typical);
  no spectral resolution; superseded by XMM/eROSITA for most purposes.
- **Documentation.** Voges et al. 1999 (1RXS); Boller et al. 2016 (2RXS).
- **Scientific uses.** X-ray AGN selection; cluster surveys; coronal
  star studies; precursor science for eROSITA.

---------------------------------------------------------------------
5.3 Chandra Source Catalog
---------------------------------------------------------------------

- **Purpose.** Uniformly processed catalogue of X-ray sources detected in
  Chandra observations.
- **Wavelength coverage.** X-ray 0.5–7 keV (ACIS), some HRC data.
- **Object types.** AGN, stars, X-ray binaries, clusters, SNRs, diffuse
  emission peaks.
- **Instruments.** Chandra X-ray Observatory (ACIS-I, ACIS-S, HRC).
- **Observation period.** Catalog releases: CSC 1.0 (2010), 1.1, 1.2,
  2.0 (2020), 2.1 (2024); covers observations 1999–present.
- **Sky coverage.** Non-uniform — follows Chandra pointing distribution
  (~10,000+ observations, deep pencil-beam fields).
- **Depth/limits.** Flux limits ~10^-16–10^-15 erg/cm²/s in deepest
  fields; hundreds of thousands of sources (order of 300k–800k+
  detections across releases; treat counts as release-specific).
- **Data format.** FITS tables + catalog files; served by Chandra X-ray
  Center (CXC) and VO services.
- **Access.** cxc.harvard.edu/csc; CIAO tools; VizieR.
- **Selection effects.** Extremely non-uniform coverage (pencil beams);
  detection depends on exposure, off-axis angle, and local background;
  pileup for bright sources; source-finding algorithm biases.
- **Completeness.** Well-characterized per-observation; no all-sky
  completeness.
- **Known limitations.** Small total sky area (~hundreds of deg²);
  positions excellent (<1″ on-axis) but degrade off-axis; variability
  flags epoch-dependent.
- **Documentation.** Evans et al. 2010 (CSC 1.x); CSC 2.x release notes.
- **Scientific uses.** Deep X-ray source populations; AGN absorption
  studies; X-ray binary populations; cluster member identification;
  counterparts for other wavelengths.

---------------------------------------------------------------------
5.4 XMM-Newton Serendipitous Source Catalogues
---------------------------------------------------------------------

- **Purpose.** Catalogue of sources serendipitously detected in XMM-Newton
  pointed observations.
- **Wavelength coverage.** X-ray 0.2–12 keV (EPIC pn/MOS), UV/optical
  (OM) for some.
- **Object types.** AGN, stars, clusters, SNRs, X-ray binaries.
- **Instruments.** XMM-Newton (EPIC cameras, RGS spectrometers, OM).
- **Observation period.** Mission since 1999; catalog releases
  3XMM, 4XMM-DR9 through DR12/DR13 (2020s).
- **Sky coverage.** Non-uniform pointed fields; ~1,000+ deg² effective
  over thousands of observations.
- **Depth/limits. ** ~1 million sources (order of magnitude; 4XMM-DR12
  ~1.1M); flux limits ~10^-15–10^-16 erg/cm²/s in deepest fields.
- **Data format.** FITS + ASCII tables; 4XMM-DRs distributed via XMM
  Science Archive and VizieR.
- **Access.** xmm.esac.esa.int; VizieR.
- **Selection effects.** Serendipitous (targets excluded); exposure and
  background non-uniform; EPIC PSF broadens off-axis; soft-band bias.
- **Completeness.** Well-documented per release; flux-limited within
  each field.
- **Known limitations.** Source confusion in deep fields; position
  accuracy ~2–5″; variability across epochs.
- **Documentation.** Rosen et al. 2016 (3XMM-DR5); 4XMM release papers.
- **Scientific uses.** X-ray AGN luminosity functions; cluster surveys
  (XXL); stellar coronal emission; source populations complementary to
  Chandra (wider area, less deep).

---------------------------------------------------------------------
5.5 Fermi LAT Catalogues (1FGL–4FGL)
---------------------------------------------------------------------

- **Purpose.** Catalogues of gamma-ray point sources detected by the
  Fermi Large Area Telescope.
- **Wavelength coverage.** Gamma rays ~20 MeV – 300 GeV (4FGL); higher-
  energy catalogs (3FHL ~10 GeV–2 TeV).
- **Object types.** Blazars/AGN, pulsars, pulsar wind nebulae, SNRs,
  star-forming galaxies, the Galactic centre/diffuse emission.
- **Instruments.** Fermi Gamma-ray Space Telescope (LAT), launched 2008.
- **Observation period.** Mission 2008–present; catalogs: 1FGL (2010),
  2FGL (2012), 3FGL (2015), 4FGL (2020), 4FGL-DR2/DR3 (2022–2023),
  4FGL-DR4 (~2024–25, preliminary).
- **Sky coverage.** All sky.
- **Depth/limits.** Point-source sensitivity ~few × 10^-12 erg/cm²/s
  (100 MeV–100 GeV, 10 yr); 4FGL ~5,065 sources.
- **Data format.** FITS/ASCII tables; FSSC/HEASARC archives.
- **Access.** fermi.gsfc.nasa.gov; HEASARC; VizieR.
- **Selection effects.** Source confusion severe in Galactic plane;
  variability means catalog membership epoch-dependent; diffuse Galactic
  emission complicates faint-source detection.
- **Completeness.** Well-characterized; completeness drops near Galactic
  plane and for faint/variable sources.
- **Known limitations.** Angular resolution ~0.1–1° depending on energy;
  many sources remain unassociated; spectral parameters covariant with
  diffuse model.
- **Documentation.** Abdollahi et al. 2020 (4FGL); FSSC documentation.
- **Scientific uses.** Blazar physics and variability; pulsar population
  studies; Galactic diffuse emission; multimessenger counterparts (e.g.,
  TXS 0506+056 neutrino association); dark-matter searches (dwarf
  galaxies).

---------------------------------------------------------------------
5.6 Planck CMB Data Products
---------------------------------------------------------------------

- **Purpose.** ESA CMB mission producing full-sky maps at nine
  frequencies, component-separated CMB maps, cosmological parameter
  products, and object catalogs (clusters, compact sources, lensing).
- **Wavelength coverage.** Microwave/sub-mm 30–857 GHz (nine bands:
  30, 44, 70, 100, 143, 217, 353, 545, 857 GHz).
- **Object types.** CMB anisotropies, Galactic foregrounds (dust, synch,
  free-free, CO), galaxy clusters (SZ), compact sources (radio/IR/
  dusty galaxies), gravitational lensing.
- **Instruments.** Planck satellite (2009–2013): LFI radiometers (30–70
  GHz) and HFI bolometers (100–857 GHz), 1.5 m telescope.
- **Observation period.** Science operations Aug 2009 – Oct 2013.
- **Sky coverage.** All sky, multiple scans per pointing.
- **Depth/limits.** CMB temperature anisotropy ~10^-6 K sensitivity;
  angular resolution ~5–33 arcmin depending on frequency.
- **Data format.** HEALPix FITS maps; power spectra; likelihoods;
  catalogs; served by ESA Planck Legacy Archive.
- **Access.** pla.esac.esa.int; LAMBDA (NASA); HEASARC.
- **Selection effects.** Beam size limits cluster compactness; SZ
  selection function complex; foreground removal affects large scales.
- **Completeness.** PR3/PR4 (Planck Legacy) products; SZ catalog PSZ2
  ~1,653 clusters; compact-source catalogs PCCS/PCCS2.
- **Known limitations.** Instrumental systematics at large angular
  scales; foreground degeneracy; polarization systematics at low
  frequencies.
- **Documentation.** Planck 2018 results papers; Aghanim et al. 2020;
  archive documentation.
- **Scientific uses.** Precision cosmology (ΛCDM parameters); CMB
  lensing; cluster cosmology via SZ; Galactic science; calibration for
  other CMB experiments (ACT, SPT, Simons Observatory).

---------------------------------------------------------------------
5.7 Hubble Legacy Archive (HLA)
---------------------------------------------------------------------

- **Purpose.** STScI archive for Hubble Space Telescope observations,
  providing enhanced data products and a single access point.
- **Wavelength coverage.** UV/optical/NIR ≈ 100–2500 nm (HST instruments:
  WFPC2, ACS, WFC3, STIS, COS, NICMOS, FOS, GHRS).
- **Object types.** Any observed target — galaxies, stars, nebulae,
  planets, clusters.
- **Instruments.** HST (launched 1990), all instruments.
- **Observation period.** Archive covers all HST observations 1990–
  present (HST still operating).
- **Sky coverage.** Pointed fields only — ~tens of thousands of pointings,
  highly non-uniform.
- **Depth/limits.** Depends on instrument/exposure; WFC3/ACS reach
  AB mag ~29–30 in deep fields.
- **Data format.** FITS images, spectra, enhanced products (drizzled,
  combined); searchable via HLA web interface.
- **Access.**hla.stsci.edu; also via MAST.
- **Selection effects.** Proposal-driven (PI science); non-uniform sky;
  many small fields; target-of-opportunity biases.
- **Completeness.** Complete for executed HST observations; not a survey.
- **Known limitations.** Dithered small fields; cosmic-ray artifacts in
  some products; proprietary-period data excluded until public.
- **Documentation.** HLA documentation; HST instrument handbooks.
- **Scientific uses.** Deep-field astronomy (HUDF, GOODS, CLASH);
  resolved stellar populations; high-z galaxies; exoplanet transit
  spectroscopy; time-domain monitoring.

---------------------------------------------------------------------
5.8 JWST Public Archive (MAST)
---------------------------------------------------------------------

- **Purpose.** NASA archive for James Webb Space Telescope public data
  (and other missions — MAST hosts Kepler, TESS, HST, etc.).
- **Wavelength coverage.** JWST ≈ 0.6–28.5 µm (NIRCam, NIRSpec, MIRI,
  NIRISS, FGS/NIRCam).
- **Object types.** Galaxies, exoplanets, stars, solar-system bodies,
  protostars.
- **Instruments.** JWST (launched 25 Dec 2021); all instruments.
- **Observation period.** Commissioning 2022; science from July 2022;
  12-month proprietary period for most programs.
- **Sky coverage.** Pointed observations; thousands of pointings.
- **Depth/limits.** NIRCam reaches AB ~29–30 in deep imaging;
  spectroscopic sensitivity far exceeds HST at IR wavelengths.
- **Data format.** FITS products via MAST portal; astroquery.mast access.
- **Access.** mast.stsci.edu; JWST archive within MAST.
- **Selection effects.** Proposal-driven; GO/GTO/ERS/ERS biases;
  wavelength-dependent resolution.
- **Completeness.** Complete for public JWST observations after
  proprietary period.
- **Known limitations.** Small fields; detector artifacts (snowballs,
  persistence); saturation limits for bright sources.
- **Documentation.** JWST documentation; JDox; MAST JWST pages.
- **Scientific uses.** First-light galaxies at z>10; exoplanet
  atmospheres; protoplanetary disks; resolved stellar populations in
  Local Group; AGN feedback.

---------------------------------------------------------------------
5.9 ALMA Science Archive (ASA)
---------------------------------------------------------------------

- **Purpose.** Archive of raw and processed Atacama Large Millimeter/
  submillimeter Array observations.
- **Wavelength coverage.** Millimetre/sub-mm ≈ 0.3–9.6 mm (84–950 GHz,
  Bands 3–10).
- **Object types.** Protostars, molecular clouds, galaxies (CO, dust
  continuum), AGN, protoplanetary disks.
- **Instruments.** ALMA interferometer: 66 antennas, Chilean Altiplano.
- **Observation period. ** Full operations 2011–present.
- **Sky coverage.** Pointed mosaic fields; highly non-uniform.
- **Depth/limits.** Sensitivity ~tens of µJy/beam continuum, line
  sensitivities ~mJy/beam·km/s depending on config/time.
- **Data format.** FITS measurement sets (visibilities) + calibrated
  images; ALMA Science Portal.
- **Access. ** science.nrao.edu / alma-archive; ALMA Science Portal.
- **Selection effects.** Proposal-driven; configuration-dependent
  resolution/sensitivity trade-off; atmospheric phase noise in Band 10.
- **Completeness.** Complete for executed ALMA observations.
- **Known limitations.** Small instantaneous field of view (mosaicking
  needed); largest angular scales filtered out (missing short spacings);
  calibration pipeline assumptions.
- **Documentation.** ALMA proposer's guide; archive documentation.
- **Scientific uses.** ALMA surveys (ASPECS, GOODS-ALMA, PHANGS,
  DSHARP); galaxy gas/dust at high-z; planet formation; black hole
  environments; astrochemistry.

---------------------------------------------------------------------
5.10 LOFAR Surveys (LoTSS)
---------------------------------------------------------------------

- **Purpose.** Low-Frequency Array surveys of the northern sky at
  metre wavelengths.
- **Wavelength coverage.** 10–240 MHz (LoTSS uses 120–168 MHz HBA).
- **Object types.** Radio galaxies, AGN jets, pulsars, star-forming
  galaxies, clusters (radio halos/relics), transients.
- **Instruments. ** LOFAR interferometer (NL core + remote stations,
  Europe-wide baselines).
- **Observation period.** LoTSS DR1 (2022), DR2 (2024); observations
  ~2014–present.
- **Sky coverage.** Northern sky dec >~ +20–30° (HBA); LoTSS DR2 ~5,700
  deg².
- **Depth/limits. ** ~80–100 µJy/beam rms typical; ~6″ resolution.
- **Data format.** FITS images + source catalogs; LOFAR Surveys site.
- **Access.** surveys.strw.leidenuniv.nl / lofar-surveys.org.
- **Selection effects.** Ionospheric phase corruption (direction-
  dependent); bright-source sidelobes; low-declination coverage poor;
  resolution limited by baseline distribution.
- **Completeness.** Good for steep-spectrum sources; completeness
  functions published.
- **Known limitations.** Direction-dependent calibration residuals;
  limited frequency coverage per pointing; southern sky absent.
- **Documentation.** Shimwell et al. 2017 (LoTSS DR1); DR2 papers.
- **Scientific uses.** Radio AGN evolution; cluster radio halos;
  star-formation history; pulsar searches; transient follow-up.

---------------------------------------------------------------------
5.11 MeerKAT Surveys (MIGHTEE et al.)
---------------------------------------------------------------------

- **Purpose.** Deep radio surveys with the MeerKAT telescope —
  MIGHTEE (deep fields), plus LADUMA (HI), ThunderKAT (transients),
  MIGHTEE-HI.
- **Wavelength coverage.** L-band ~0.9–1.67 GHz primarily; some
  UHF/S-band.
- **Object types. ** Star-forming galaxies, AGN, HI gas, pulsars,
  transients.
- **Instruments.** MeerKAT: 64 × 13.5 m dishes, South Africa.
- **Observation period.** Science ops ~2018–present; MIGHTEE ~1,000 hr.
- **Sky coverage.** Five deep fields (COSMOS, XMM-LSS, ECDFS, ELAIS-S1,
  XMM-VIDEO) totaling ~20 deg² for continuum.
- **Depth/limits. ** Continuum ~1–2 µJy/beam rms (deepest fields);
  HI sensitivity ~few×10^19 cm^-2 per channel.
- **Data format.** FITS images + catalogs; SARAO archive.
- **Access. ** sarao.ac.za; MeerKAT science archive.
- **Selection effects.** Small-area deep survey; confusion limit in
  deepest fields; RFI environment.
- **Completeness.** Well-characterized per field.
- **Known limitations.** Limited sky area; frequency coverage narrow per
  band; calibration pipeline maturity evolving.
- **Documentation. ** MIGHTEE survey papers (Jarvis et al. 2016);
  SARAO documentation.
- **Scientific uses.** Faint radio source counts; HI mass function at
  intermediate z; AGN feedback; transient discovery.

---------------------------------------------------------------------
5.12 ASKAP Surveys (EMU, WALLABY, etc.)
---------------------------------------------------------------------

- **Purpose.** Australian SKA Pathfinder surveys of the southern sky.
- **Wavelength coverage.** ~0.7–1.8 GHz (with gaps for RFI/protected
  bands).
- **Object types.** Radio galaxies, star-forming galaxies, HI sources,
  pulsars, transients (VAST), fast transients (CRAFT), OH masers (FLASH).
- **Instruments.** ASKAP: 36 × 12 m antennas with phased-array feeds,
  ~30 deg² instantaneous field of view.
- **Observation period.** Early science 2019; survey operations ongoing.
- **Sky coverage.** EMU: ~30,000 deg² southern sky; WALLABY: ~30,000
  deg² HI; VAST: time-domain.
- **Depth/limits. ** EMU ~20–30 µJy/beam rms; WALLABY HI ~few×10^19
  cm^-2.
- **Data format.** FITS images + catalogs; CASDA archive.
- **Access. ** data.csiro.au (CASDA); survey pages.
- **Selection effects.** Southern-sky only; frequency coverage has
  gaps; sidelobe/RFI issues; source confusion near plane.
- **Completeness.** EMU/WALLABY completeness functions published as
  surveys complete.
- **Known limitations.** Pipeline calibration still maturing; limited
  frequency agility; early data releases may have issues.
- **Documentation. ** Norris et al. 2011 (EMU); Koribalski et al. 2020
  (WALLABY); ASKAP documentation.
- **Scientific uses.** All-sky southern radio continuum; HI mass
  function; radio transients; Galactic plane studies.

---------------------------------------------------------------------
5.13 DESI (Dark Energy Spectroscopic Instrument)
---------------------------------------------------------------------

- **Purpose.** 5000-fiber spectroscopic survey on the Mayall 4 m for
  dark-energy science (BAO, RSD) and galactic science.
- **Wavelength coverage.** Optical spectra ~360–980 nm, R ~2000–5500.
- **Object types.** Luminous red galaxies, emission-line galaxies,
  quasars, Milky Way stars (MWS).
- **Instruments.** DESI spectrograph: 5000 robotic fiber positioners,
  3.2° field of view.
- **Observation period. ** Survey 2020–2026 (5 years); Early Data Release
  June 2023; DR1 ~2025 (planned).
- **Sky coverage.** ~14,000 deg² overlapping DESI Legacy Imaging
  Surveys footprint.
- **Depth/limits. ** Targets r ≲ 23 for ELGs; ~40 million spectra
  planned.
- **Data format.** FITS spectra + catalogs; DESI Data Releases via
  NERSC/SDSS-style interfaces.
- **Access. ** data.desi.lbl.gov; NOIRLab archive.
- **Selection effects.** Fiber-assignment completeness; target
  selection cuts (LRG/ELG/QSO); imaging-based preselection.
- **Completeness.** Published per target class; fiber collisions
  (~5000 fibers over 3.2°) limit dense regions.
- **Known limitations. ** Spectroscopic throughput varies with fiber
  position; calibration systematics; survey still in progress.
- **Documentation. ** DESI collaboration papers; EDR documentation.
- **Scientific uses. ** Precision BAO measurements to z~1.6; RSD and
  growth-rate constraints; quasar Lyman-α forest; Milky Way stellar
  kinematics/chemistry; dark energy equation of state.

---------------------------------------------------------------------
5.14 Euclid (Early Data Release)
---------------------------------------------------------------------

- **Purpose.** ESA wide-field space survey for dark energy and galaxy
  evolution (weak lensing, galaxy clustering).
- **Wavelength coverage.** VIS optical 550–900 nm (1 deg²... actually
  VIS FOV); NISP near-IR Y, J, H (920–2000 nm).
- **Object types.** Galaxies (shape + photometry + slitless spectra),
  stars, solar-system objects.
- **Instruments.** Euclid spacecraft: 1.2 m telescope, VIS CCD mosaic
  (~600 Mpix), NISP HgCdTe arrays (grism slitless spectroscopy).
- **Observation period.** Launched 1 July 2023; commissioning 2023–24;
  survey operations from ~2024; EDR released March 2025 (~63 deg²
  reference fields, ~26 million sources).
- **Sky coverage.** Planned ~15,000 deg² extragalactic sky.
- **Depth/limits.** VIS ~24.5 AB; NISP YJH ~24; spectroscopic
  completeness for emission-line galaxies.
- **Data format.** FITS images + catalogs + spectra; ESA Euclid
  Archive.
- **Access. ** cosmos.esa.int (Euclid archive); early data via
  archive.
- **Selection effects.** Slitless spectroscopy suffers spectral
  confusion/crowding; shape measurement requires strict quality cuts;
  reference-field EDR not representative of full survey.
- **Completeness.** EDR is a reference-field demonstration, not the
  full survey.
- **Known limitations.** Instrument systematics still being characterized;
  spectroscopic contamination by overlapping sources; bright-star
  persistence effects.
- **Documentation. ** Euclid EDR papers (March 2025); ESA documentation.
- **Scientific uses. ** Weak-lensing cosmology; galaxy clustering;
  high-redshift galaxy evolution; solar-system object detection.

---------------------------------------------------------------------
5.15 Rubin Observatory / LSST (UNDER CONSTRUCTION)
---------------------------------------------------------------------

- **Purpose.** Vera C. Rubin Observatory's Legacy Survey of Space and
  Time — the largest optical survey ever planned.
- **Wavelength coverage.** ugrizy ≈ 320–1050 nm.
- **Object types.** Everything from asteroids to high-z galaxies;
  designed for time-domain + static science.
- **Instruments.** Simonyi Survey Telescope 8.4 m, Chile; LSST Camera
  3.2 gigapixel, ~9.6 deg² FOV.
- **Observation period. ** Under construction; first light expected
  ~2025; 10-year survey ~2025–2035 (dates may shift).
- **Sky coverage.** ~20,000 deg² (≈ half the sky), ~800 visits per
  field over 10 years.
- **Depth/limits.** Single-visit r ~24.5; coadded r ~27.5; ~10 million
  alerts/night.
- **Data format.** FITS images + alert packets (Kafka) + catalogs;
  Rubin Science Platform (LSST Science Pipelines).
- **Access. ** data.lsst.cloud / Rubin Science Platform (planned).
- **Selection effects.** Cadence strategy-defined; weather; seeing
  distribution; crowding in Galactic plane.
- **Completeness.** Will be unprecedented; completeness functions will
  be published per data release.
- **Known limitations.** Not yet operational — all specs are design
  targets; actual performance to be determined.
- **Documentation. ** LSST Science Requirements Document; Ivezic et
  al. 2019 (LSST overview paper).
- **Scientific uses. ** Weak lensing, dark energy, near-Earth asteroid
  discovery (goal: 90% of >140 m NEOs), Milky Way structure, transient
  astronomy at scale, Solar System cartography.

---------------------------------------------------------------------
5.16 eROSITA All-Sky Survey (eRASS)
---------------------------------------------------------------------

- **Purpose.** First imaging all-sky X-ray survey since ROSAT — the
  primary science goal of the eROSITA telescope aboard the
  Spectrum-Roentgen-Gamma (SRG) observatory.
- **Wavelength coverage.** X-ray 0.2–10 keV (7 telescope modules,
  Wolter-1 optics, pnCCD detectors).
- **Object types.** AGN/quasars, galaxy clusters (thousands expected),
  stars, X-ray binaries, SNRs.
- **Instruments.** eROSITA: 7 co-aligned X-ray telescopes on the
  Russian-German SRG spacecraft (L2 orbit).
- **Observation period.** Launch July 2019; all-sky survey scans
  Oct 2019 – Dec 2020; 4-year survey completed ~4 full-sky passes;
  releases DR1 (2024, eRASS1).
- **Sky coverage.** Entire sky (uniform scanning strategy).
- **Depth/limits.** eRASS1 ~0.5–1 Ms total exposure per sky position
  distributed; ~900,000 sources in eRASS1; flux limits ~10^-14
  erg/cm²/s typical (position-dependent).
- **Data format.** FITS event files + catalog tables; eROSITA-DE
  archive and HEASARC mirrors.
- **Key columns.** Source ID, RA/Dec (J2000), counts in bands
  (0.2–0.6, 0.6–2.3, 2.3–5, 5–10 keV), fluxes, hardness ratios,
  extent/likelihood parameters.
- **Access.** eROSITA-DE (erosita.mpg.de); HEASARC; VizieV mirrors.
- **Selection effects.** Ecliptic-pole deepening from scanning law;
  source confusion toward Galactic plane; survey depth ~30× ROSAT.
- **Completeness.** Well-characterized per-sky-position exposure;
  eRASS1 flux-limited.
- **Known limitations.** Angular resolution ~15–30″ (HEW) limits
  crowded-field source separation; particle background events
  flagged; early data release calibration still improving.
- **Documentation.** Predehl et al. 2021 (eROSITA instrument);
  eRASS1 catalog papers (Merloni et al. 2024).
- **Scientific uses.** Cluster cosmology (thousands of new clusters);
  AGN luminosity function to z~6; Galactic X-ray source populations;
  all-sky X-ray reference for transient cross-matching.

---------------------------------------------------------------------
5.17 Swift Burst Alert Telescope (BAT) All-Sky Survey
---------------------------------------------------------------------

- **Purpose.** Continuous all-sky hard X-ray monitoring with the Swift
  BAT; produces coded-mask survey catalogs of persistent sources.
- **Wavelength coverage.** Hard X-ray/gamma-ray 15–150 keV.
- **Object types.** AGN (dominant), X-ray binaries, pulsars, SNRs,
  cataclysmic variables, GRBs.
- **Instruments.** Swift Burst Alert Telescope (coded-aperture mask +
  32,768 CdZnTe detectors).
- **Observation period.** Mission since Nov 2004; catalogs: 9-month,
  22-month, 58-month, 70-month, 105-month (2018) releases.
- **Sky coverage.** All sky (continuous scanning as Swift slews).
- **Depth/limits.** 105-month catalog ~1,632 sources; sensitivity
  ~1 mCrab (≈ 2×10^-11 erg/cm²/s) in 15–150 keV over full mission.
- **Data format.** FITS sky maps + source catalogs; HEASARC.
- **Key columns.** BAT name, RA/Dec, 15–150 keV flux, significance,
  hardness ratios, variability flags, counterpart identifications.
- **Access.** HEASARC (heasarc.gsfc.nasa.gov); BAT transient monitor
  pages.
- **Selection effects.** Persistent-source selection (transients
  excluded or flagged); coded-mask angular resolution ~22′ limits
  confusion; sensitivity varies with exposure map.
- **Completeness.** ~Complete for persistent sources above ~1 mCrab.
- **Known limitations.** Low angular resolution → heavy reliance on
  counterpart matching; variable sources have epoch-dependent fluxes;
  diffuse Galactic emission complicates plane sources.
- **Documentation.** Oh et al. 2018 (105-month BAT catalog);
  Baumgartner et al. 2013 (70-month).
- **Scientific uses.** Unbiased hard-X-ray AGN census (obscured AGN
  selection); X-ray binary populations; GRB afterglow triggers;
  cross-matching with softer X-ray catalogs.

---------------------------------------------------------------------
5.18 VLA Sky Survey (VLASS)
---------------------------------------------------------------------

- **Purpose.** Karl G. Jansky Very Large Array all-sky radio continuum
  survey at S-band, successor to FIRST/NVSS at higher frequency.
- **Wavelength coverage.** 2–4 GHz (centered ~3 GHz, S-band).
- **Object types.** Radio galaxies/AGN, star-forming galaxies, pulsars,
  transients, Galactic sources.
- **Instruments.** VLA in B/C/D configurations (New Mexico), 27 ×
  25 m dishes.
- **Observation period.** Survey epochs ~2017–2024 (three epochs
  planned); data releases DR1 (2021), DR2 (2024).
- **Sky coverage.** ~33,885 deg² (δ > −40°, |b| > 2.5° primary;
  Galactic plane extension ongoing).
- **Depth/limits.** ~120–140 µJy/beam rms per epoch; ~2.5″ resolution;
  ~millions of sources (order 10^7 detections across epochs).
- **Data format.** FITS images + component catalogs; NRAO archive;
  quick-look products.
- **Key columns.** Source IDs, RA/Dec, peak/integrated flux densities,
  Gaussian component parameters, flags.
- **Access.** NRAO archive (archive.nrao.edu); VLA/VLASS pages;
  CADC mirrors.
- **Selection effects.** Declination- and latitude-limited primary
  coverage; time-domain via epoch differencing; resolved-out extended
  emission at long baselines.
- **Completeness.** Well-characterized per epoch; multi-epoch
  variability possible.
- **Known limitations.** Galactic plane initially excluded; RFI
  environment; dynamic range near bright sources.
- **Documentation.** Lacy et al. 2020 (VLASS overview); DR papers.
- **Scientific uses.** High-frequency radio source counts; AGN jet
  physics; transient and variable-source discovery; polarization
  science; Galactic plane HII regions and SNRs (extension).

---------------------------------------------------------------------
5.19 NVSS and FIRST (1.4 GHz VLA Surveys)
---------------------------------------------------------------------

- **Purpose.** Two complementary 1.4 GHz Very Large Array surveys that
  together form the standard northern-sky radio reference:
  NVSS (all-sky-ish, shallow, low-resolution) and FIRST (northern,
  deeper, high-resolution).
- **Wavelength coverage.** 1.4 GHz (20 cm), narrowband continuum.
- **Object types.** Radio galaxies/AGN, star-forming galaxies,
  Galactic sources, pulsars.
- **Instruments.** VLA (NRAO, New Mexico), D/C configurations.
- **Observation period.** NVSS ~1993–1997 (published 1998);
  FIRST ~1993–2004+ (ongoing deeper strips).
- **Sky coverage.** NVSS: ~33,000 deg² north of δ ≈ −40° (full VLA
  sky); FIRST: ~10,000+ deg² north Galactic cap at high galactic
  latitude.
- **Depth/limits.** NVSS ~2.5 mJy/beam rms, 45″ resolution, ~2M
  sources; FIRST ~1 mJy/beam rms, 5″ resolution, ~1M sources.
- **Data format.** FITS images + component catalogs; NRAO archive;
  CDS/VizieR.
- **Key columns.** Source/component IDs, RA/Dec, peak flux, integrated
  flux, major/minor axis, position angle, flags.
- **Access.** skyview/NRAO archive; CDS/VizieR (VIII/65 NVSS,
  VIII/92 FIRST); `astroquery.nrao`.
- **Selection effects.** NVSS resolution blends close pairs;
  FIRST resolves structure but resolves out diffuse emission; both
  snapshot-survey uv-coverage limits.
- **Completeness.** NVSS ~complete above ~2.5 mJy at |b|>… (varies
  with confusion); FIRST ~complete above ~1–2 mJy over its area.
- **Known limitations.** Single-frequency (no spectral index);
  snapshot uv coverage limits extended-source fidelity; FIRST area
  limited to north.
- **Documentation.** Condon et al. 1998 (NVSS); Becker, White &
  Helfand 1995 (FIRST).
- **Scientific uses.** Radio-loud AGN selection; star-formation rate
  proxies; optical-radio cross-matching standard; pulsar follow-up;
  polarization studies (NVSS polarization catalog).

---------------------------------------------------------------------
5.20 Planck Compact Source Catalogs (PCCS / PCCS2)
---------------------------------------------------------------------

- **Purpose.** Catalogs of compact (point-source-like) objects
  detected in Planck's nine frequency bands — dusty galaxies, radio
  sources, Galactic compact objects.
- **Wavelength coverage.** 30–857 GHz microwave/sub-mm.
- **Object types.** Dusty star-forming galaxies, radio-loud AGN,
  Galactic HII regions, planetary nebulae, stars with dust.
- **Instruments.** Planck LFI+HFI (same mission as CMB products).
- **Observation period.** Mission 2009–2013; catalogs from PR1 (2013)
  and PR2/PR3 (2015–2020).
- **Sky coverage.** All sky.
- **Depth/limits.** Detection limits frequency-dependent (~100s of
  mJy at 857 GHz to ~Jy at 30 GHz); PCCS2 lists ~45,000+ sources
  across bands.
- **Data format.** FITS tables + images; ESA Planck Legacy Archive;
  LAMBDA.
- **Key columns.** Source ID, position, flux densities per band,
  significance, spectral-index estimates, reliability flags.
- **Access.** pla.esac.esa.int; lambda.gsfc.nasa.gov.
- **Selection effects.** Beam size ~5–33′ limits confusion and source
  separation; Galactic plane dominated by diffuse emission; color
  selection function complex.
- **Completeness.** Frequency- and position-dependent; well-documented
  per band.
- **Known limitations.** Large beams → many sources are blends;
  component separation affects faint-source fluxes; single-epoch
  variability not addressed.
- **Documentation.** Planck 2014 results papers (A&A Planck series).
- **Scientific uses.** Extragalactic source counts at mm/sub-mm;
  dusty-galaxy and AGN samples; Galactic compact-source studies;
  calibration for ground-based mm surveys.

---------------------------------------------------------------------
5.21 Ground-Based VHE Gamma-Ray Source Catalogs
    (H.E.S.S., VERITAS, MAGIC)
---------------------------------------------------------------------

- **Purpose.** Catalogs of very-high-energy (TeV) gamma-ray sources
  detected by imaging atmospheric Cherenkov telescopes (IACTs).
- **Wavelength coverage.** Gamma rays ~50 GeV – ~100 TeV.
- **Object types.** Pulsar wind nebulae, supernova remnants, AGN
  (blazars, radio galaxies), star-forming regions, binaries, the
  Galactic centre.
- **Instruments.** H.E.S.S. (Namibia, 4×12 m + 28 m CT5); VERITAS
  (Arizona, 4×12 m); MAGIC (La Palma, 2×17 m); FACT (single 9 m).
- **Observation period.** H.E.S.S. ~2002–present; VERITAS ~2007–
  present; MAGIC ~2004–present; FACT ~2011–2023.
- **Sky coverage.** Northern (VERITAS, MAGIC) and southern (H.E.S.S.)
  hemispheres; non-uniform pointed observations.
- **Depth/limits.** Typical sensitivity ~1% Crab above ~1 TeV in ~25 h;
  catalogs: HGPS (H.E.S.S. Galactic Plane Survey, ~78 sources,
  ~1000 hr), VERITAS TeV catalog (~dozens of sources), MAGIC catalogs.
- **Data format.** Source lists in papers + FITS sky maps; per-
  observatory archives.
- **Key columns.** Source name, position, flux above energy threshold,
  spectral index, variability classification, association.
- **Access.** Observatory websites; CDS/VizieR for published catalogs;
  open data via observatory policies (H.E.S.S. DR1 2023 open).
- **Selection effects.** Pointed observations → non-uniform coverage;
  Galactic-plane vs. extragalactic survey strategies; sensitivity
  strongly exposure-dependent.
- **Completeness.** No all-sky completeness; catalog membership depends
  on survey strategy and detection significance.
- **Known limitations.** Angular resolution ~0.05–0.1° (IACT PSF);
  energy-dependent sensitivity; extended-source morphology hard to
  characterize.
- **Documentation.** H.E.S.S. collaboration HGPS paper (Abdalla et al.
  2018); VERITAS and MAGIC catalog papers; open-data releases.
- **Scientific uses.** TeV source population studies; PWN/SNR physics;
  AGN jet studies; multimessenger counterpart searches; EBL
  constraints from blazar spectra.

---------------------------------------------------------------------
5.22 Fermi-LAT High-Energy Catalogs (3FHL and successors)
---------------------------------------------------------------------

- **Purpose.** High-energy (>10 GeV) point-source catalogs from Fermi
  LAT, complementing the broader 4FGL catalog with better sensitivity
  to hard-spectrum sources.
- **Wavelength coverage.** Gamma rays ~10 GeV – 2 TeV (3FHL); 4FGL-DR4
  extends coverage.
- **Object types.** Hard-spectrum AGN/blazars, pulsars, pulsar wind
  nebulae, SNRs, starburst galaxies.
- **Instruments.** Fermi Large Area Telescope (same as 4FGL).
- **Observation period.** 3FHL used 7 yr of data (2015 release);
  successors via 4FGL-DR series.
- **Sky coverage.** All sky.
- **Depth/limits.** 3FHL ~1,556 sources; flux limits ~few×10^-12
  erg/cm²/s above 10 GeV; harder spectra favored.
- **Data format.** FITS/ASCII tables; FSSC/HEASARC.
- **Key columns.** Source name, RA/Dec, >10 GeV flux, spectral index,
  significance, association flags.
- **Access.** fermi.gsfc.nasa.gov; HEASARC; VizieR.
- **Selection effects.** Hard-spectrum selection bias; Galactic-plane
  confusion; epoch-dependent variability.
- **Completeness.** Well-characterized for hard sources; softer
  sources better served by 4FGL.
- **Known limitations.** Angular resolution worsens at high energies
  (though still ~0.1–1°); source confusion in plane; association
  incompleteness.
- **Documentation.** Ajello et al. 2017 (3FHL); FSSC documentation.
- **Scientific uses.** TeV-bright source selection (VHE follow-up);
  extreme particle acceleration studies; EBL/IGRB constraints;
  hard-source population studies.

---------------------------------------------------------------------
5.23 GLEAM (GaLactic and Extragalactic All-sky MWA Survey)
---------------------------------------------------------------------

- **Purpose.** Low-frequency radio survey with the Murchison Widefield
  Array covering the entire southern sky in 20 sub-bands.
- **Wavelength coverage.** ~72–231 MHz (20 sub-bands, ~8 MHz wide).
- **Object types.** Radio galaxies/AGN, star-forming galaxies, pulsars,
  Galactic HII regions, SNRs.
- **Instruments.** MWA: 4,096 dipole antennas, Murchison Radio-
  Observatory, Western Australia; ~30 deg² instantaneous FoV.
- **Observation period.** GLEAM survey 2013–2015; releases GLEAM
  (2017), GLEAM-X (2022).
- **Sky coverage.** Entire sky south of δ ≈ +30° (GLEAM); GLEAM-X
  southern sky ~20,000 deg² deeper.
- **Depth/limits.** GLEAM ~5–10 mJy/beam at ~2–4′ resolution;
  GLEAM-X ~1–5 mJy/beam at ~25–45″.
- **Data format.** FITS images + catalogs; ICRAR/MWA archive; CDS.
- **Key columns.** Source ID, RA/Dec, flux density per sub-band,
  spectral index, flags, polarization where available.
- **Access.** asvo.mwatelescope.org; CDS/VizieR.
- **Selection effects.** Southern-sky declination limit; ionospheric
  distortion at low frequencies; resolution/sensitivity trade-off per
  sub-band.
- **Completeness.** Good for steep-spectrum sources; completeness
  functions published.
- **Known limitations.** Limited northern coverage; calibration
  evolving across releases; confusion near Galactic plane.
- **Documentation.** Hurley-Walker et al. 2017 (GLEAM); Wayth et al.
  2015 (MWA); GLEAM-X papers (2022).
- **Scientific uses.** Low-frequency source counts; AGN spectral
  energy distributions; Galactic plane studies; pulsar searches;
  precursor science for SKA-low.

======================================================================
PART VI — MULTIMESSENGER CATALOGUES
======================================================================

---------------------------------------------------------------------
6.1 LIGO/Virgo/KAGRA GWTC Catalogues
---------------------------------------------------------------------

- **Purpose.** Gravitational-wave transient catalogs from the LIGO
  Scientific, Virgo, and KAGRA collaborations.
- **Wavelength coverage.** Gravitational waves, ~10–2000 Hz.
- **Object types.** Compact-binary mergers: BBH, BNS, NSBH, possibly
  BH-NS, eccentric, sub-solar, etc.
- **Instruments.** LIGO Hanford/Livingston (US), Virgo (Italy), KAGRA
  (Japan) interferometers.
- **Observation period.** O1 (2015–16), O2 (2016–17), O3 (2019–20),
  O4 (2023–25); catalogs: GWTC-1 (11 events, 2018), GWTC-2 (39, 2020),
  GWTC-2.1 (2021), GWTC-3 (90, 2023), GWTC-4.0 (2024, O4a; preliminary).
- **Sky coverage.** All-sky (network antenna pattern; localization
  improves with more detectors).
- **Depth/limits.** Detection horizon depends on mass/chirp mass and
  detector sensitivity (~few Gpc for stellar-mass BBH); SNR threshold
  ~8–11 depending on pipeline.
- **Data format.** FITS strain data + parameter estimation posterior
  samples (HDF5); Gravitational Wave Open Science Center.
- **Access. ** gwosc.org; GWOSC APIs; astroquery.gravitational_wave.
- **Selection effects.** Detector sensitivity varies with frequency,
  antenna pattern, duty cycle; mass-dependent horizon; waveform
  systematics; selection function published per catalog.
- **Completeness.** Not complete — catalogs include only confident
  detections; sensitivity evolves between runs.
- **Known limitations.** Parameter estimation depends on waveform
  models; glitches/non-Gaussian noise; sky localization tens–hundreds
  of deg² for 2-detector events.
- **Documentation. ** GWTC catalog papers (Abbott et al. 2019, 2021,
  2023, 2024); GWOSC documentation.
- **Scientific uses. ** BBH mass function and formation channels; BNS
  merger rate and kilonova connection; tests of GR; neutron-star
  equation of state (GW170817); population inference.

---------------------------------------------------------------------
6.2 IceCube Neutrino Catalogues
---------------------------------------------------------------------

- **Purpose.** Catalogues of high-energy neutrino events and point-source
  searches from the IceCube Neutrino Observatory.
- **Wavelength coverage.** Neutrinos, ~10 GeV – few PeV (track events
  ~100 GeV+; cascades lower threshold).
- **Object types.** Astrophysical neutrino events, candidate point
  sources (blazars, AGN, TXS 0506+056 association), atmospheric
  backgrounds.
- **Instruments. ** IceCube: 5,160 digital optical modules in 1 km³ of
  Antarctic ice, South Pole.
- **Observation period. ** Operations 2010–present; catalogs include
  7.5-yr HESE (2015), 8-yr point-source (2019), 10-yr point-source
  (2023), EHE catalogs.
- **Sky coverage.** All sky (via Earth as filter for upward events).
- **Depth/limits. ** Point-source sensitivity ~few×10^-12 TeV/cm²/s
  (depends on declination); event catalogs: ~60–100 HESE events;
  ~100k+ through-going muon events.
- **Data format. ** FITS event lists + skymaps + spectra; IceCube
  public data releases.
- **Access. ** icecube.wisc.edu; data releases via IceCube data portal.
- **Selection effects. ** Declination-dependent (upward vs downward
  events); energy threshold varies by event topology; atmospheric
  backgrounds dominate at lower energies; absorption by Earth for
  upward high-energy events.
- **Completeness. ** Not a complete catalog — includes only high-
  significance events or full event lists with known backgrounds.
- **Known limitations. ** Angular resolution ~0.3–1° for tracks, worse
  for cascades; limited event statistics; source identification
  challenging due to backgrounds.
- **Documentation. ** Aartsen et al. catalog papers; IceCube data
  releases.
- **Scientific uses. ** First evidence of astrophysical neutrinos
  (2013); TXS 0506+056 multimessenger association; diffuse astrophysical
  flux measurement; point-source searches (no strong persistent
  sources yet); constraints on cosmic-ray sources.

---------------------------------------------------------------------
6.3 ANTARES and KM3NeT Neutrino Telescopes
---------------------------------------------------------------------

- **Purpose.** Underwater/under-ice Cherenkov neutrino observatories in
  the Mediterranean — ANTARES (completed) and KM3NeT (under
  construction/early operation) — searching for high-energy neutrino
  point sources and diffuse flux.
- **Wavelength coverage.** Neutrinos ~100 GeV – few PeV (optical
  Cherenkov detection).
- **Object types.** Astrophysical neutrino events, candidate sources
  (Galactic plane, AGN, microquasars), atmospheric backgrounds.
- **Instruments.** ANTARES: optical-module lines at 2,475 m depth off
  Toulon, France (operated 2006–2022); KM3NeT: ARCA (high-energy,
  ~1 km³ planned) and ORCA (low-energy oscillation) at two
  Mediterranean sites.
- **Observation period.** ANTARES data-taking 2006–2022; KM3NeT ORCA
  prototype lines since 2019; ARCA/ORCA construction ongoing.
- **Sky coverage.** Southern sky / Galactic centre region favored
  (complementary to IceCube's northern sensitivity).
- **Depth/limits.** ANTARES point-source sensitivity ~few×10^-12
  TeV/cm²/s; KM3NeT will improve with full detector volume.
- **Data format.** Event lists, skymaps, upper limits; collaboration
  publications and limited public data releases.
- **Key columns.** Event time, direction, energy proxy, topology
  (track/cascade), quality cuts.
- **Access.** antares.in2p3.fr; km3net.org; data via collaboration
  policy.
- **Selection effects.** Earth-absorption for upward events;
  atmospheric muon background; detector geometry favors certain
  declinations.
- **Completeness.** Not a complete catalog — significance-threshold
  events and upper-limit analyses.
- **Known limitations.** Smaller effective volume than IceCube →
  lower statistics; KM3NeT still being built out.
- **Documentation.** ANTARES collaboration papers; KM3NeT technical
  design reports.
- **Scientific uses.** Southern-sky neutrino source searches; Galactic
  centre neutrino emission tests; multi-messenger follow-up with
  gamma-ray and gravitational-wave alerts; proof of concept for
  cubic-kilometer Mediterranean neutrino astronomy.

---------------------------------------------------------------------
6.4 Pierre Auger Observatory (UHECR Catalogs)
---------------------------------------------------------------------

- **Purpose.** Ultra-high-energy cosmic-ray observatory producing
  catalogs of events above ~10^18 eV with energy, arrival direction,
  and mass-composition proxies.
- **Wavelength coverage.** Cosmic rays ~10^17–10^20 eV (charged
  particles; detected via extensive air showers).
- **Object types.** Ultra-high-energy cosmic-ray events (protons,
  nuclei; possibly photons/neutrinos at the highest energies).
- **Instruments.** Pierre Auger Observatory, Malargüe, Argentina:
  1,600+ water-Cherenkov surface detectors over ~3,000 km² + 27
  fluorescence telescopes (hybrid detection).
- **Observation period.** Operations 2004–present; periodic catalog
  releases with growing exposure.
- **Sky coverage.** Southern sky (roughly δ < +25°; northern
  counterpart Telescope Array covers the north).
- **Depth/limits.** Full efficiency above ~10^18.5 eV for the surface
  detector; tens of thousands of events accumulated; flux ~1
  km^-2 century^-1 sr^-1 at 10^19 eV.
- **Data format.** Event tables + skymaps + spectra; Auger open-data
  releases (fractional samples since 2021).
- **Key columns.** Event ID, energy (EeV), arrival direction
  (RA/Dec), zenith angle, hybrid quality flags, mass-proxy (Xmax) for
  hybrid events.
- **Access.** auger.org; open-data portal; published catalog tables.
- **Selection effects.** Detector acceptance varies with zenith
  angle and energy; hybrid events (fluorescence) have better
  resolution but lower duty cycle.
- **Completeness.** Exposure well-characterized; catalog includes all
  events above threshold in open samples.
- **Known limitations.** Charged particles deflected by Galactic and
  extragalactic fields → source astronomy indirect; composition
  inference model-dependent.
- **Documentation.** Auger collaboration spectrum/composition papers;
  open-data documentation.
- **Scientific uses.** Cosmic-ray energy spectrum and ankle/suppression
  features; composition evolution with energy; large-scale anisotropy
  (dipole, hotspot); GZK cutoff measurements; multimessenger
  constraints on source classes.

---------------------------------------------------------------------
6.5 Transient Alert Networks (GCN, ATel, VOEvents)
---------------------------------------------------------------------

- **Purpose.** Real-time/community alert services distributing
  detections of transient events (gamma-ray bursts, supernovae,
  gravitational waves, neutrinos, TDEs) to enable rapid follow-up.
- **Wavelength coverage.** All messengers — GCN carries satellite and
  ground alerts; ATel carries discovery announcements.
- **Object types.** GRBs, supernovae, kilonovae, TDEs, neutrino
  alerts (IceCube, ANTARES, KM3NeT), GW alerts (LVK notices).
- **Instruments.** N/A — services operated by NASA GSFC (GCN) and the
  Astronomer's Telegram board.
- **Observation period.** GCN since ~1990s; ATel since 1997; both
  active.
- **Sky coverage.** All sky (as events occur).
- **Depth/limits.** N/A — event-driven, not survey-limited.
- **Data format.** Email/notices, VOEvents, Kafka streams, web pages.
- **Key fields.** Alert ID, coordinates/localization, time, energy
  range, significance, false-alarm rate, instrument, references.
- **Access.** gcn.nasa.gov; astronomerstelegram.org; VOEvent brokers;
  filtering services (e.g., AMPEL).
- **Selection effects.** Alert-threshold dependent; some alerts are
  retracted; latency varies by facility.
- **Completeness.** Includes only events meeting alert thresholds;
  sub-threshold events often absent.
- **Known limitations.** Localization quality varies (GW events can be
  tens–hundreds of deg²); human curation delays; duplicate/false
  alerts possible.
- **Documentation.** GCN documentation; ATel editorial policy; LVK
  public-alert documentation.
- **Scientific uses.** Rapid multi-wavelength follow-up of transients;
  multimessenger coordination (GW170817, TXS 0506+056); community
  discovery announcement; trigger for Target-of-Opportunity
  observations.

======================================================================
PART VII — SYNTHESIS
======================================================================

## Catalogue Ecosystem

The modern catalogue ecosystem is layered:

1. **Observational catalogues** (Gaia, SDSS, ZTF, etc.) — produced
   directly from telescope data.
2. **Compiled/classification catalogues** (Messier, NGC, HD) — historical
   foundations, still used as identifier namespaces.
3. **Database services** (SIMBAD, VizieR, NED) — aggregate, cross-
   identify, and index catalogues and literature.
4. **Mission archives** (HLA, MAST, ALMA archive) — preserve raw and
   reduced observational data.
5. **Multimessenger catalogs** (GWTC, IceCube) — event-level records
   from non-photon messengers.

Most published astronomical tables are distributed through VizieR;
most object-level queries route through SIMBAD (all-sky), NED
(extragalactic), or the NASA Exoplanet Archive (planets). Master
catalogues like Gaia DR3 are effectively the reference frame for
optical/IR astrometry and photometry for the coming decade.

## Cross-Cutting Issues

- **Selection effects are the single most important caveat.** Every
  catalogue has a non-trivial selection function; users must understand
  whether the catalogue is magnitude-limited, flux-limited, target-
  selected, or event-selected, and whether that selection is uniform
  over the sky and time.
- **Completeness claims vary.** Space surveys (Gaia, Kepler, TESS) have
  well-defined detection pipelines and published completeness
  estimates; pointed observatories (Chandra, XMM, ALMA) have no global
  completeness — only per-observation sensitivity.
- **Data formats are heterogeneous.** FITS remains the standard for
  images and spectra; catalog tables appear as ASCII, VOTable, FITS
  binary tables, and SQL databases. VizieR normalizes publication
  tables; mission archives use FITS + web portals.
- **Versioning matters.** Catalogues evolve: Gaia DR1→DR4, Chandra
  CSC 1.x→2.x, Fermi 1FGL→4FGL-DR4, GWTC-1→4.0. Users must cite the
  specific release.
- **Reference epochs matter.** Positions are epoch-dependent
  (J1991.25 Hipparcos, J2016.0 Gaia DR3); high-proper-motion stars
  require epoch propagation.

## Unsolved Problems

- Producing a truly uniform all-sky catalog across all wavelengths
  remains impossible with current facilities (Galactic plane crowding,
  extinction, declination limits).
- Source cross-matching across catalogues is non-trivial due to
  resolution, astrometric errors, and source confusion.
- Time-domain completeness: detecting rare/transient events requires
  continuous monitoring that no single facility provides.
- Multimessenger counterpart identification remains limited by angular
  resolution and background contamination.
- LSST will generate ~10 million alerts/night — infrastructure for
  real-time classification is still being built.

======================================================================
BIBLIOGRAPHY
======================================================================

## Review articles and overviews
- Ivezic, Z. et al. 2019, ApJ, 873, 111 — LSST overview.
- Gaia Collaboration, Vallenari et al. 2023, A&A, 674, A1 — Gaia DR3.
- Skrutskie, M. F. et al. 2006, AJ, 131, 1163 — 2MASS.
- York, D. G. et al. 2000, AJ, 120, 1579 — SDSS.
- Smee, S. A. et al. 2013, AJ, 146, 32 — BOSS spectrograph.
- Chambers, K. C. et al. 2016, arXiv:1612.05560 — Pan-STARRS1.
- Abbott, T. M. C. et al. 2018, ApJS, 239, 18 — DES Y1.
- Bellm, E. C. et al. 2019, PASP, 131, 018002 — ZTF.
- Tonry, J. L. et al. 2018, PASP, 130, 064505 — ATLAS.
- Borucki, W. J. et al. 2010, Science, 327, 977 — Kepler.
- Thompson, S. E. et al. 2018, ApJS, 235, 38 — Kepler DR25.
- Ricker, G. R. et al. 2015, JATIS, 1, 014003 — TESS.
- Akeson, R. L. et al. 2013, PASP, 125, 989 — NASA Exoplanet Archive.
- Wenger, M. et al. 2000, A&AS, 143, 9 — SIMBAD.
- Ochsenbein, F. & Dubois, P. 2000, A&AS, 143, 23 — VizieR.
- Helou, G. et al. 1991, in *Databases and On-line Data in Astronomy*, 89 — NED.
- Manchester, R. N. et al. 2005, AJ, 129, 1993 — ATNF pulsar catalogue.
- Voges, W. et al. 1999, A&A, 349, 389 — 1RXS.
- Boller, T. et al. 2016, A&A, 588, A103 — 2RXS.
- Evans, I. N. et al. 2010, ApJS, 189, 37 — CSC 1.x.
- Rosen, S. R. et al. 2016, A&A, 590, A1 — 3XMM-DR5.
- Abdollahi, S. et al. 2020, ApJS, 247, 33 — 4FGL.
- Aghanim, N. et al. 2020, A&A, 641, A1 — Planck 2018 results.
- Abbott, B. P. et al. 2019, PRX, 9, 031040 — GWTC-1.
- Abbott, R. et al. 2023, PRX, 13, 041039 — GWTC-3.
- Aartsen, M. G. et al. 2017, Science, 361, eaan4880 — IceCube diffuse.
- Shimwell, T. W. et al. 2017, A&A, 598, A104 — LoTSS DR1.
- Norris, R. P. et al. 2011, PASA, 28, 215 — EMU.
- Koribalski, B. S. et al. 2020, Ap&SS, 365, 118 — WALLABY.
- Jarvis, M. J. et al. 2016, Proc. SF2A — MIGHTEE.

## Original catalogue papers
- Messier, C. 1781, Connaissance des Temps — Messier Catalogue.
- Dreyer, J. L. E. 1888, MNRAS, 49, 1 — NGC.
- Dreyer, J. L. E. 1895, MNRAS, 51, 185 — IC I.
- Dreyer, J. L. E. 1908, MNRAS, 59, 105 — IC II.
- Cannon, A. J. & Pickering, E. C. 1918–1924, Annals Harvard College Obs. — HD.
- ESA 1997, The Hipparcos and Tycho Catalogues, ESA SP-1200 — Hipparcos/Tycho-2.

## Expansion-pass catalogue papers (second tier)
- Zacharias, N. et al. 2013, AJ, 145, 44 — UCAC5.
- Zacharias, N. et al. 2004, AJ, 127, 3043 — NOMAD.
- Monet, D. et al. 2003, AJ, 125, 984 — USNO-B1.0.
- Wright, E. L. et al. 2010, AJ, 140, 1868 — WISE.
- Cutri, R. M. et al. 2021, ApJS, 253, 2 — NEOWISE.
- Ishihara, D. et al. 2010, A&A, 514, A1 — AKARI IRC all-sky survey.
- Yamamura, I. et al. 2010, PASJ, 62, 371 — AKARI FIS Bright Source.
- Samus, N. N. et al. 2017, Astron. Rep., 61, 80 — GCVS5.
- Wolf, C. et al. 2018, PASA, 35, e010 — SkyMapper DR1.
- Dey, A. et al. 2019, AJ, 157, 168 — DESI Legacy Imaging Surveys.
- Bonoli, S. et al. 2021, A&A, 653, A31 — J-PAS overview.
- Mendes de Oliveira, C. et al. 2019, MNRAS, 489, 241 — S-PLUS DR1.
- Guerrero, N. M. et al. 2021, ApJS, 254, 39 — TESS TOI catalog.
- Stassun, K. G. et al. 2018, AJ, 156, 102 — TESS CTL.
- Merloni, A. et al. 2024, A&A, 682, A34 — eROSITA eRASS1 catalog.
- Predehl, P. et al. 2021, A&A, 647, A1 — eROSITA instrument.
- Oh, K. et al. 2018, ApJS, 235, 4 — Swift BAT 105-month catalog.
- Lacy, M. et al. 2020, PASP, 132, 035001 — VLASS overview.
- Condon, J. J. et al. 1998, AJ, 115, 1693 — NVSS.
- Becker, R. H., White, R. L. & Helfand, D. J. 1995, ApJ, 450, 559 — FIRST.
- Hurley-Walker, N. et al. 2017, MNRAS, 464, 1146 — GLEAM.
- Abdalla, H. et al. 2018, A&A, 612, A1 — H.E.S.S. Galactic Plane Survey.
- Ajello, M. et al. 2017, ApJS, 232, 18 — Fermi 3FHL.
- Auger Collaboration 2020, ApJ, 891, 32 — Pierre Auger spectrum.
- ANTARES & KM3NeT collaboration papers — Mediterranean neutrino telescopes.

## Mission documents and archives
- Gaia DR3 documentation (gea.esac.esa.int).
- SDSS Data Release documentation (skyserver.sdss.org).
- ZTF documentation (ztfweb.ipac.caltech.edu).
- MAST archive documentation (mast.stsci.edu).
- JWST documentation (jwst-docs.stsci.edu).
- ALMA Science Portal documentation.
- Euclid EDR documentation (cosmos.esa.int).
- DESI Data Release documentation.
- GWOSC documentation (gwosc.org).
- IceCube data releases (icecube.wisc.edu).
- Planck Legacy Archive documentation (pla.esac.esa.int).

## Web resources
- SIMBAD: https://simbad.cds.unistra.fr
- VizieR: https://vizier.cds.unistra.fr
- NED: https://ned.ipac.caltech.edu
- NASA Exoplanet Archive: https://exoplanetarchive.ipac.caltech.edu
- ATNF Pulsar Catalogue: https://www.atnf.csiro.au/research/pulsar/psrcat
- HEASARC: https://heasarc.gsfc.nasa.gov
- IRSA: https://irsa.ipac.caltech.edu
- FSSC: https://fermi.gsfc.nasa.gov
- CXC: https://cxc.harvard.edu
- XMM-Newton Science Archive: https://xmm.esac.esa.int
- LOFAR Surveys: https://lofar-surveys.org
- CASDA: https://data.csiro.au
- HLA: https://hla.stsci.edu
- MAST: https://mast.stsci.edu
- ALMA Science Portal: https://almascience.nrao.edu
- GWOSC: https://gwosc.org
- Rubin/LSST: https://www.lsst.org
- eROSITA-DE: https://erosita.mpg.de
- DARTS (AKARI): https://darts.isas.jaxa.jp
- Data Central (SkyMapper): https://datacentral.org.au
- J-PAS: https://www.j-pas.org
- S-PLUS: https://www.splus-survey.org
- Open Exoplanet Catalogue: https://www.openexoplanetcatalogue.com
- Extrasolar Planets Encyclopaedia: https://exoplanet.eu
- Transient Name Server: https://www.wis-tns.org
- HEASARC catalog services: https://heasarc.gsfc.nasa.gov
- CADC: https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca
- NOIRLab Astro Data Archive: https://astroarchive.noirlab.edu
- VLASS: https://science.nrao.edu/vlass
- Pierre Auger Observatory: https://www.auger.org
- GCN: https://gcn.nasa.gov
- Astronomer's Telegram: https://www.astronomerstelegram.org

======================================================================
GLOSSARY
======================================================================

- **Astrometry** — measurement of positions, parallaxes, and proper
  motions.
- **Photometry** — measurement of brightness in defined passbands.
- **Selection effect** — bias introduced by how objects are chosen for
  inclusion in a catalogue.
- **Completeness** — fraction of objects in the sky above a given
  threshold that actually appear in the catalogue.
- **Depth/limiting magnitude** — faintest detectable object.
- **FITS** — Flexible Image Transport System, standard astronomical data
  format.
- **VOTable** — XML-based table format for astronomical data exchange.
- **TAP** — Table Access Protocol, standard query interface for
  catalogues.
- **HEALPix** — hierarchical equal-area pixelization of the sphere.
- **Point spread function (PSF)** — image of a point source, determines
  resolution.
- **Magnitude-limited sample** — all objects brighter than a threshold
  are included.
- **Flux-limited sample** — all objects brighter than a flux threshold
  (similar concept across wavelengths).
- **Proper motion** — angular velocity of a star across the sky.
- **Parallax** — apparent shift in position due to Earth's orbit,
  used to measure distance.
- **Multi-epoch** — observations at multiple times, enabling variability
  and proper-motion measurements.

======================================================================
EQUATION AND SYMBOL INDEX
======================================================================

No governing equations are required for this reference treatise. Key
quantities referenced:

- Magnitude: m = −2.5 log10(F/F0)
- Parallax-distance relation: d(pc) = 1/p(arcsec)
- Flux-density units: Jy = 10^-26 W m^-2 Hz^-1
- Sensitivity: typically expressed as rms noise per beam or per pixel.

======================================================================
SUGGESTED FURTHER STUDY
======================================================================

- Read the release papers for each major catalogue cited above.
- Practice querying SIMBAD, VizieR, and NED for the same object to
  understand cross-identification.
- Download a small subset of Gaia DR3 or SDSS data and reproduce a
  simple color-magnitude diagram.
- Study selection functions in a specific survey paper (e.g., Kepler
  DR25 completeness).
- Explore the Gravitational Wave Open Science Center event browser.
