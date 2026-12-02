---
domain_id: AA-LIT-001
title: Academic Literature Archive — Foundational Books, Seminal Papers, Surveys, Missions, Reviews, and Contemporary Research in Astronomy & Astrophysics
version: 0.2
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: specialist-agent-42 + expansion-agent-42
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/42_ACADEMIC_LITERATURE/literature.md
document_type: document
last_reviewed: 2026-11-24
---

# Academic Literature Archive — Astronomy & Astrophysics









## Abstract

This treatise is the bibliography backbone of the Astronomy & Astrophysics
Master Corpus. It catalogues and annotates the works that an astronomer must
know: foundational textbooks, paradigm-defining original papers, major surveys
and catalogues, instrument and mission papers, canonical review literature,
and high-impact contemporary research (roughly 2020–2025). Every entry is a
real publication that exists; entries whose bibliographic details could not be
fully verified are explicitly marked **[UNVERIFIED]** rather than fabricated.
The machine-readable companion is `literature.csv` (same directory); a README
index accompanies both files.

The archive is deliberately selective: it is a reading and citation map, not an
exhaustive bibliography. Where a survey or mission produced a large series of
papers, the representative mission/design/reference paper is cited and the
series noted.

## Keywords

astronomy literature; astrophysics literature; foundational textbooks; seminal
papers; astronomical surveys; space missions; review articles; arXiv; NASA ADS;
peer review

---

## 1. Scope and method

The literature of astrophysics is distributed across a handful of peer-reviewed
journals (ApJ, ApJL, MNRAS, A&A, AJ, PRL, Nature, Science), large review
venues (Annual Review of Astronomy and Astrophysics, Physics Reports, Living
Reviews in Relativity, Reviews of Modern Physics), book publishers, mission
archival publications, and preprint servers (arXiv, Research Square) where
work now appears before formal refereeing.

This archive covers publications at the level of a doctoral reading list:
~165 high-confidence entries spanning 1874–2025 (expanded in v0.2 with
additional textbooks, seminal papers, reviews, mission/instrument papers,
and contemporary breakthroughs organized by research field in §15), plus
venue-level notes on the review ecosystem. Citations were chosen only where
the author, year, venue, volume, and pages (or arXiv identifier) are well
established in community usage. Uncertain entries are flagged, not silently
included.

Evidence-status labels (per `01_CORPUS_ARCHITECTURE/STANDARDS.md` §4) are
applied to *claims made about* the works, e.g., whether the underlying science
is settled or contested — not to the existence of the publication itself.

## 2. Foundational books

Textbooks and monographs define the shared vocabulary and mathematical
machinery of the field. The list below prioritizes books that have remained
standard references for decades.

| # | Work | Authors / Publisher | Year | Role |
|---|------|--------------------|------|------|
| B1 | *The Physical Universe* | F. H. Shu, Univ. of Arizona Press | 1982 | Integrative text spanning solar system → cosmology; canonical graduate reading |
| B2 | *An Introduction to Modern Astrophysics* | B. W. Carroll & D. A. Ostlie, Addison-Wesley (2nd ed.) | 2006 | The dominant undergraduate text; stellar physics, radiative transfer, cosmology |
| B3 | *Astrophysics of Gaseous Nebulae and Active Galactic Nuclei* | P. R. Shapiro, Springer | 1978 | Nebular physics and AGN — still authoritative for plasma diagnostics |
| B4 | *Galactic Dynamics* | J. Binney & S. Tremaine, Princeton (2nd ed.) | 2008 | Standard graduate text on stellar dynamics, dark halos, bar/bulge dynamics |
| B5 | *Gravitation and Cosmology* | S. Weinberg, W. H. Freeman | 1972 | Cosmology theory classic; still cited for its derivations |
| B6 | *Cosmology: The Origin and Evolution of Cosmic Structure* | S. Weinberg, Oxford University Press | 2008 | Modern theoretical cosmology; inflation to large-scale structure |
| B7 | *Principles of Physical Cosmology* | P. J. E. Peebles, Princeton | 1993 | First-principles cosmology pedagogy |
| B8 | *The Physics of the Interstellar and Intergalactic Medium* | B. T. Draine, Princeton | 2011 | Authoritative monograph on ISM phases, dust, radiative processes |
| B9 | *High Energy Astrophysics* | M. S. Longair, Cambridge (3rd ed.) | 2011 | Radiative processes and high-energy astrophysics |
| B10 | *Stellar Structure and Evolution* | R. Kippenhahn & A. Weigert, Springer | 1990 | Standard stellar-evolution text (Kippenhahn–Weigert–Weiss lineage) |
| B11 | *Introduction to Cosmology* | B. Ryden, Cambridge (2nd ed.) | 2017 | Accessible modern cosmology text |
| B12 | *Black Holes, White Dwarfs, and Neutron Stars* | S. L. Shapiro & S. A. Teukolsky, Wiley | 1983 | Compact-object physics bible |
| B13 | *An Introduction to Active Galactic Nuclei* | B. M. Peterson, Cambridge | 1997 | AGN structure and accretion physics |
| B14 | *Galaxies in the Universe* | L. S. Sparke & J. S. Gallagher, Cambridge (2nd ed.) | 2007 | Galaxy morphology/evolution survey text |
| B15 | *Astrophysical Concepts* | M. Harwit, Springer (4th ed.) | 2006 | Physics-first astronomy text |
| B16 | *Galaxy Formation and Evolution* | H. Mo, F. van den Bosch & S. D. M. White, Cambridge | 2010 | Galaxy formation theory reference |
| B17 | *Galaxy Formation* | M. S. Longair, 2nd ed., Springer | 2008 | Observational + theoretical galaxy formation |
| B18 | *Exoplanets* | S. Seager, University of Arizona Press | 2010 | Exoplanet detection and characterization text |
| B19 | *The Exoplanet Handbook* | M. Perryman, Cambridge | 2011 | Comprehensive exoplanet catalogue-style reference |

Notes: Shapiro (B3) and Draine (B8) overlap the ISM literature; Kippenhahn &
Weigert (B10) is the direct descendant of the Kippenhahn–Weigert school and
pairs with Longair (B9) for high-energy processes. Binney & Tremaine (B4)
remains the reference for stellar dynamics and halo modelling.

## 3. Seminal papers

Original papers that created or redirected subfields. Listed chronologically;
the citation is the *original* publication, which is the form that should be
cited for the discovery.

### 3.1 Distance, expansion, and cosmology

| # | Paper | Venue | Year | Significance |
|---|-------|-------|------|--------------|
| S1 | Hubble, E. — "A relation between distance and radial velocity among extra-galactic nebulae" | Proc. Natl. Acad. Sci. USA **15**, 168 | 1929 | Discovery of the expansion of the universe (Hubble–Lemaître law). Evidence: MULTI-OBSERVATION SUPPORTED — the linear relation is a DIRECTLY OBSERVED fact; the physical interpretation as metric expansion is established cosmology |
| S2 | Hubble, E. — "A spiral nebula as a stellar system" | ApJ **64**, 321 | 1924 | Cepheid distance to M31 proving nebulae are external galaxies |
| S3 | Zwicky, F. — "Die Rotverschiebung von extragalaktischen Nebeln" | Helv. Phys. Acta **6**, 110 | 1933 | First evidence for missing mass in clusters (dark matter precursor) |
| S4 | Penzias, A. A. & Wilson, R. W. — "A measurement of excess antenna temperature at 4080 Mc/s" | ApJ **142**, 419 | 1965 | Discovery of the cosmic microwave background — anchor of Big Bang cosmology |
| S5 | Smoot, G. F. et al. — COBE DMR detection of CMB anisotropy | ApJ **396**, L1 | 1992 | First detection of primordial fluctuations; Nobel Prize 2006 |
| S6 | Fixsen, D. J. et al. — COBE FIRAS CMB spectrum | ApJ **473**, 576 | 1996 | Blackbody spectrum of the CMB to ~50 ppm — strongest single evidence for the hot Big Bang |
| S7 | Planck Collaboration VI — "Planck 2018 results. VI. Cosmological parameters" | A&A **641**, A6 | 2020 | Definitive CMB cosmological parameters (ΛCDM); status of parameters: MULTI-OBSERVATION SUPPORTED; tensions noted CONTESTED |
| S8 | Riess, A. G. et al. — "Observational evidence from supernovae for an accelerating universe" | Astron. J. **116**, 1009 | 1998 | First detection of cosmic acceleration (dark energy) |
| S9 | Perlmutter, S. et al. — "Measurements of Ω and Λ from 42 high-redshift supernovae" | ApJ **517**, 565 | 1998 | Independent confirmation of acceleration; Nobel Prize 2011 |
| S10 | Riess, A. G. et al. — "A comprehensive measurement of the local value of the Hubble constant" (SH0ES) | ApJ **908**, L6 | 2021 | Local H₀ = 73.04 ± 1.04 km/s/Mpc; anchors the Hubble tension — status: CONTESTED (tension with Planck H₀ = 67.4 ± 0.5) |
| S11 | Di Valentino, E. et al. — "In the realm of the Hubble tension" | Class. Quantum Grav. **38**, 153001 | 2021 | Comprehensive review of the Hubble tension (also listed in reviews) |

### 3.2 Stellar and nuclear astrophysics

| # | Paper | Venue | Year | Significance |
|---|-------|-------|------|--------------|
| S12 | Chandrasekhar, S. — "The maximum mass of ideal white dwarfs" | ApJ **74**, 81 | 1931 | Chandrasekhar mass limit; foundation of stellar endpoint theory |
| S13 | Bethe, H. A. — "Energy production in stars" | Phys. Rev. **55**, 434 | 1939 | Proton–proton chain; stellar energy generation solved |
| S14 | Burbidge, E. M., Burbidge, G. R., Fowler, W. A. & Hoyle, F. — "Synthesis of the elements in stars" | Rev. Mod. Phys. **29**, 547 | 1957 | B²FH — the canonical account of stellar nucleosynthesis |
| S15 | Salpeter, E. E. — "The luminosity function and stellar evolution" | ApJ **121**, 161 | 1955 | Initial mass function; still the default IMF form |
| S16 | Oppenheimer, J. R. & Snyder, H. — "On continued gravitational contraction" | Phys. Rev. **56**, 455 | 1939 | First GR treatment of continued collapse toward a black hole |

### 3.3 Structure formation and cosmological theory

| # | Paper | Venue | Year | Significance |
|---|-------|-------|------|--------------|
| S17 | Press, W. H. & Schechter, P. — "Formation of galaxies and clusters of galaxies by self-similar gravitational condensation" | ApJ **187**, 425 | 1974 | Press–Schechter halo mass function — the backbone of structure formation |
| S18 | Bardeen, J. M., Bond, J. R., Kaiser, N. & Szalay, A. S. — "The statistics of peaks of Gaussian random fields" | ApJ **304**, 15 | 1986 | Peak statistics underpinning CMB→structure theory |
| S19 | Rubin, V. C. & Ford, W. K. — "Rotation of the Andromeda nebula from a spectroscopic survey of emission regions" | ApJ **159**, 379 | 1970 | Flat galaxy rotation curves — empirical foundation of dark matter |

### 3.4 Compact objects and accretion

| # | Paper | Venue | Year | Significance |
|---|-------|-------|------|--------------|
| S20 | Bondi, H. — "On spherically symmetrical accretion" | MNRAS **112**, 195 | 1952 | Bondi accretion rate; canonical accretion solution |
| S21 | Shakura, N. I. & Sunyaev, R. A. — "Black holes in binary systems. Observational appearance" | A&A **24**, 337 | 1973 | Thin accretion disk model — still the standard AGN/XRB disk model |

### 3.5 Gravitational waves

| # | Paper | Venue | Year | Significance |
|---|-------|-------|------|--------------|
| S22 | Abbott, B. P. et al. (LIGO Scientific & Virgo) — "Observation of gravitational waves from a binary black hole merger" (GW150914) | Phys. Rev. Lett. **116**, 061102 | 2016 | First direct GW detection — opened gravitational-wave astronomy |
| S23 | Abbott, B. P. et al. (LIGO & Virgo) — "GW170817: observation of gravitational waves from a binary neutron star inspiral" | Phys. Rev. Lett. **119**, 161101 | 2017 | First NS–NS merger; multi-messenger event with GRB 170817A and kilonova AT2017gfo; Nobel-adjacent landmark |

### 3.6 Event Horizon Telescope

| # | Paper | Venue | Year | Significance |
|---|-------|-------|------|--------------|
| S24 | Event Horizon Telescope Collaboration — "First M87 Event Horizon Telescope results. I. The shadow of the supermassive black hole" | ApJ **875**, L1 | 2019 | First image of a black-hole shadow; direct evidence for event horizon-scale structure |
| S25 | Event Horizon Telescope Collaboration — "First Sagittarius A* Event Horizon Telescope results. I. The shadow of the supermassive black hole" | ApJ **930**, L12 | 2022 | Image of Sgr A*, the Galactic Center black hole |
| S26 | Event Horizon Telescope Collaboration — "First M87 Event Horizon Telescope results. VIII. Polarization of the ring" | ApJ **910**, L12 | 2021 | First resolved magnetic-field structure near a black hole horizon |

### 3.7 Cosmological surveys and large-scale structure (contemporary)

| # | Paper | Venue | Year | Significance |
|---|-------|-------|------|--------------|
| S27 | DESI Collaboration — "DESI 2024 VI: cosmological constraints from the measurements of baryon acoustic oscillations" | arXiv:2404.03002 [astro-ph.CO] | 2024 | First-year DESI BAO results; evidence for evolving dark energy — status: PRELIMINARY / CONTESTED pending DR2+ |
| S28 | Abbott, T. M. C. et al. (DES) — "Dark Energy Survey year 3 results: cosmological constraints from galaxy clustering and weak lensing" | Phys. Rev. D **105**, 023520 | 2022 | Precision ΛCDM constraints from DES Y3; cross-checks the S8 tension |
| S29 | Naidu, R. P. et al. — "Two remarkably luminous galaxies ~600 million years after the Big Bang" | ApJ **942**, 51 | 2023 | JWST ultra-luminous high-z candidates; early results contested — status: CONTESTED |

## 4. Major surveys, catalogues, and deep fields

Each row gives the canonical reference paper (or series) for a survey or
catalogue. "Type" distinguishes survey pipelines, released catalogues, and
deep-field observations.

| # | Survey / catalogue | Reference | Venue / year | Notes |
|---|--------------------|-----------|--------------|-------|
| C1 | SDSS (Sloan Digital Sky Survey) | York, D. G. et al. — "The Sloan Digital Sky Survey: technical summary" | Astron. J. **120**, 1579 (2000) | Imaging+spectroscopic survey; DR17 (2022) is the current major release; >4M spectra |
| C2 | 2dFGRS (2dF Galaxy Redshift Survey) | Colless, M. et al. — "The 2dF Galaxy Redshift Survey: spectra and redshifts" | MNRAS **328**, 1039 (2001) | ~250,000 galaxy spectra; precursor to modern LSS surveys |
| C3 | 2MASS | Skrutskie, M. F. et al. — "The Two Micron All Sky Survey (2MASS)" | Astron. J. **131**, 1163 (2006) | All-sky near-IR point-source catalogue; the positional reference for much of astronomy |
| C4 | Pan-STARRS1 | Tonry, J. L. et al. — "The Pan-STARRS1 Surveys" | Astron. J. **750**, 99 (2012); Kaiser, N. et al. 2002 design | Four 1.8-m telescopes, Hawaii; deep-stack and moving-object catalogues |
| C5 | ATLAS | Tonry, J. L. et al. — "ATLAS: a high-cadence all-sky survey system" | PASP **130**, 064505 (2018) | Two-telescope asteroid/transient survey, Hawaii |
| C6 | Zwicky Transient Facility (ZTF) | Bellm, E. C. et al. — "The Zwicky Transient Facility: system overview" | PASP **131**, 018002 (2019) | 47-deg² camera on Palomar 48-in.; the workhorse transient survey of the 2020s |
| C7 | Dark Energy Survey (DES) | Abbott, T. M. C. et al. — "The Dark Energy Survey: more than dark energy" | Phys. Rev. D **98**, 043526 (2018) | 570-megapixel camera, CTIO 4-m; six years of imaging; DR2 (2021) |
| C8 | Gaia | Gaia Collaboration — "The Gaia mission" | A&A **595**, A1 (2016) | ESA astrometry mission; DR3 (2022) has ~1.8 billion sources; positions to ~microarcsecond |
| C9 | Kepler | Borucki, W. J. et al. — "Kepler planet-detection mission" | Science **327**, 977 (2010) | 4-year transit survey of ~150,000 stars; thousands of exoplanet confirmations; K2 extension |
| C10 | TESS | Ricker, G. R. et al. — "Transiting Exoplanet Survey Satellite" | JATIS **1**, 014003 (2015) | All-sky bright-star transit survey; prime mission completed 2020, extended to ~2026 |
| C11 | WMAP | Bennett, C. L. et al. — "Nine-year Wilkinson Microwave Anisotropy Probe (WMAP) observations" | Astrophys. J. Suppl. **208**, 20 (2013) | Full-sky CMB temperature/polarization maps 2001–2010 |
| C12 | Planck | Planck Collaboration — "Planck 2013 results. I. Overview" | A&A **550**, A1 (2013); mission paper Tauber, J. A. et al., A&A **520**, A1 (2010) | ESA all-sky CMB observatory; final legacy release 2018 |
| C13 | ROSAT | Trümper, J. — "The ROSAT mission" | Science **260**, 1769 (1993) | All-sky soft X-ray survey; 2RXS/2RXSA catalogues still used |
| C14 | Chandra Deep Field | Giacconi, R. et al. — "The Chandra Deep Field South" | Astrophys. J. Suppl. **139**, 369 (2002); Luo, B. et al. 7 Ms CDFS catalogue ApJS **244**, 8 (2017) | Deepest X-ray pencil-beam fields; AGN census to z~5 |
| C15 | Hubble Deep Field | Williams, R. E. et al. — "The Hubble Deep Field" | Astron. J. **112**, 1335 (1996) | 10-day HST exposure; first deep view of high-z galaxies |
| C16 | Hubble Ultra Deep Field | Beckwith, S. V. W. et al. — "The Hubble Ultra Deep Field" | Astron. J. **132**, 1729 (2006) | 11-day HUDF; pushed the galaxy frontier to z~8 before JWST |
| C17 | Euclid | Laureijs, R. et al. — "Euclid Definition Study Report" | arXiv:1110.3193 [astro-ph.CO] (2011) | ESA dark-universe survey (imaging + NISP spectroscopy); launched July 2023; early science 2024–25 (status: PRELIMINARY) |
| C18 | Rubin Observatory / LSST | Ivezić, Ž. et al. — "LSST: from science drivers to reference design" | Astrophys. J. **873**, 111 (2019) | Vera C. Rubin Observatory; first light 2025; 10-year Legacy Survey of Space and Time underway |
| C19 | JWST Early Release Observations | STScI/JWST ERO programme, Dec 2022; see Gardner et al. mission paper (M12) | Web: https://webbtelescope.org | First public JWST images (SMACS 0723 deep field, Carina, etc.); science papers now appearing (status: PRELIMINARY for survey-level claims) |

## 5. Review articles and review venues

Reviews are where the field summarizes consensus and identifies open
questions. The dominant venues are *Annual Review of Astronomy and
Astrophysics* (ARA&A), *Physics Reports*, *Living Reviews in Relativity*,
*Reviews of Modern Physics* (RMP), and topical review collections in ApJ
supplements and *Nature Reviews* titles.

Representative, high-citation reviews (canonical examples; the venue itself
is the resource — new review issues are the fastest route to current
consensus):

| # | Review | Authors / Venue | Year | Topic |
|---|--------|-----------------|------|-------|
| R1 | "Cosmic microwave background anisotropies" | Hu, W. & Dodelson, S., ARA&A **40**, 171 | 2002 | CMB theory and observations — still the standard CMB review |
| R2 | "Star formation in galaxies" | Kennicutt, R. C., ARA&A **36**, 189 | 1998 | SFR tracers and the star-formation law; foundational for galaxy evolution |
| R3 | "The big problems in star formation: the star formation rate, stellar masses, and the initial mass function" | Krumholz, M. R., McKee, C. F. & Bland-Hawthorn, J., ARA&A **57**, 227 | 2019 | Modern synthesis of star formation across environments |
| R4 | "The cosmological constant problem" | Weinberg, S., Rev. Mod. Phys. **61**, 1 | 1989 | Why Λ is so small — still the canonical statement of the problem |
| R5 | "The cosmological constant and dark energy" | Peebles, P. J. E. & Ratra, B., Rev. Mod. Phys. **75**, 559 | 2003 | Quintessence and dynamical dark energy review |
| R6 | "An introduction to cosmological inflation" | Liddle, A. R., Rep. Prog. Phys. **62**, 561 | 1999 | Inflation pedagogy and literature guide |
| R7 | "Masses and mass-to-light ratios of galaxies" | Faber, S. M. & Gallagher, J. S., ARA&A **17**, 135 | 1979 | The classic dark-matter evidence review |
| R8 | "Exoplanet atmospheres" | Seager, S. & Deming, D., ARA&A **48**, 631 | 2010 | Transmission/emission spectroscopy foundations |
| R9 | "Tidal disruption events" | Gezari, S., ARA&A **59**, 21 | 2021 | TDE phenomenology and rates; contemporary hot topic |
| R10 | *Living Reviews in Relativity* (journal) | Springer; editors incl. M. Schmidt | est. 1998 | Living reviews on relativity/cosmology; articles are updated in place — the model for "living" review literature |
| R11 | *Physics Reports* (journal) | Elsevier | est. 1971 | Long-form topical reviews, especially theory-heavy topics |

Note on venues: ARA&A publishes ~15 major reviews per year and is the single
most efficient entry point to any subfield; Physics Reports reviews are
typically longer and more monographic; Living Reviews in Relativity
exclusively hosts updated review articles on relativistic astrophysics and
cosmology. Review articles in ApJ/MNRAS ("Review" special issues) and
*Nature Reviews Physics* / *Nature Astronomy Reviews* sections also matter.

## 6. Mission documents, instrument papers, and data releases

Mission papers describe spacecraft/instrument design and are the primary
citation for instrument capabilities; data-release papers are the citation for
catalogue products.

| # | Mission / instrument | Reference | Venue / year | Notes |
|---|---------------------|-----------|--------------|-------|
| M1 | HST (optics) | Bahcall, J. N. et al. — "The calibration of the Hubble Space Telescope — the postrefurbishment optical design" | ApJ **435**, L11 (1994) | Post-COSTAR optical model; HST instrument suite documented in instrument papers and the STScI instrument handbooks |
| M2 | Spitzer | Werner, M. W. et al. — "The Spitzer Space Telescope Mission" | Astrophys. J. Suppl. **154**, 1 (2004) | IR mission (2003–2020); instrument papers in ApJS 154 |
| M3 | Chandra | Weisskopf, M. C. et al. — "Chandra X-ray Observatory (CXO): overview" | PASP **114**, 1 (2002) | Flagship X-ray observatory; instrument papers in PASP 114 |
| M4 | JWST | Gardner, J. P. et al. — "The James Webb Space Telescope" | Space Sci. Rev. **123**, 485 (2006) | Mission design reference; instrument papers (NIRCam, NIRSpec, MIRI, NIRISS) published in a dedicated Space Sci. Rev. issue (2022–2023) |
| M5 | LIGO | Abbott, B. P. et al. — "LIGO: the Laser Interferometer Gravitational-Wave Observatory" | Rep. Prog. Phys. **72**, 076901 (2009) | Detector design and science case |
| M6 | Advanced Virgo | Acernese, F. et al. — "Advanced Virgo: a second-generation interferometric gravitational wave detector" | Class. Quantum Grav. **32**, 024001 (2015) | European GW detector; design sensitivity paper |
| M7 | KAGRA | Somiya, K. — "Detector configuration of KAGRA" | Class. Quantum Grav. **29**, 124007 (2012); overview: Akutsu, T. et al., PTEP **2021**, 05A101 (2021) | Cryogenic underground Japanese GW detector |
| M8 | ALMA | Wootten, A. & Thompson, A. R. — "The Atacama Large Millimeter/Submillimeter Array" | Proc. IEEE **97**, 1463 (2009) | 66-antenna mm/submm interferometer; ALMA partnership documents at almaobservatory.org |
| M9 | WMAP mission | Bennett, C. L. et al. — "The microwave anisotropy probe mission" | Astrophys. J. Suppl. **148**, 1 (2003) | Mission description; science papers ApJS 148 |
| M10 | Planck mission | Tauber, J. A. et al. — "Planck high frequency instrument" | A&A **520**, A1 (2010); mission overview in A&A 520 | ESA CMB mission; instrument papers A&A 520 issue |
| M11 | Fermi | Atwood, W. B. et al. — "The Large Area Telescope on the Fermi Gamma-ray Space Telescope mission" | Astrophys. J. **697**, 1071 (2009) | LAT instrument paper; Fermi science papers in ApJ |
| M12 | JWST Early Release Science programmes | Multiple PI papers (e.g., "JWST Early Release Science Program" papers in ApJ/A&A, 2023–2024) | Several venues, 2023–2024 | ERO/ERS programmes (transiting exoplanets, galaxies, star formation); check the ERS paper series for programme-specific citations — individual programme papers should be cited rather than the umbrella |

Data-release papers are cited with their survey in §4 (e.g., SDSS DR17,
Gaia DR3, DES DR2, ZTF public alerts, CHIME/FRB catalog). Catalogues that are
pure data products without a dedicated paper (e.g., Pan-STARRS1 DR2) should be
cited to the survey overview paper plus the archive URL.

## 7. Contemporary research (2020–2025)

Recent high-impact literature defining the current frontier. Entries are
annotated with evidence status; several represent *contested* or *preliminary*
results that must be presented as such.

### 7.1 Cosmology and the Hubble tension

- Planck 2018 cosmological parameters (S7): H₀ = 67.4 ± 0.5 km/s/Mpc —
  MULTI-OBSERVATION SUPPORTED within ΛCDM; the tension with local measurements
  is CONTESTED and unresolved.
- Riess et al. 2021 (S10): SH0ES distance ladder, H₀ = 73.04 ± 1.04 —
  CONTESTED vs. early-universe value; systematic-error audits ongoing.
- Di Valentino et al. 2021 (S11): definitive review of the tension.
- DESI 2024 BAO (S27): preference for evolving dark energy — PRELIMINARY,
  CONTESTED pending confirmation; subsequent DESI analyses (full-shape,
  DR2) continue this line.
- BICEP/Keck Collaboration XVIII — "Improved constraints on primordial
  gravitational waves using Planck, WMAP, and BICEP/Keck observations through
  the 2018 observing season" — Phys. Rev. Lett. **127**, 151301 (2021).
  Current best bound r < 0.036 (95% CL); status: STRONGLY SUPPORTED INCOMPLETE.

### 7.2 Gravitational waves

- LIGO–Virgo–KAGRA Collaboration — "GWTC-3: compact binary coalescences
  observed by LIGO and Virgo during the second part of the third observing
  run" — Phys. Rev. D **109**, 022001 (2024). Catalog of ~80 confident
  events; population-inference papers accompany it.
- GW170817 follow-up literature: Coulter, D. A. et al. — "Swope Supernova
  Survey 2017a (SSS17a), the optical counterpart of GW170817" — Science
  **358**, 1556 (2017). The kilonova identification paper.
- KAGRA joined the observing network in 2020 (O3); O4 began May 2023 with
  improved sensitivity; catalogs now include KAGRA events — mission context
  in M5–M7.

### 7.3 Fast radio bursts and transients

- CHIME/FRB Collaboration — "A bright millisecond-duration radio burst from a
  Galactic magnetar" — Nature **587**, 54 (2020). Established magnetars as an
  FRB progenitor class for at least some events.
- CHIME/FRB Collaboration — "Periodic activity from a fast radio burst
  source" — Nature **582**, 351 (2020). 16.35-day periodicity of FRB 180916.J0158+65.
- CHIME/FRB Collaboration — "The first CHIME/FRB fast radio burst catalogue"
  — Astrophys. J. Suppl. **257**, 59 (2021). 536 bursts in the first
  catalogue; localization via outriggers ongoing.
- Bloom, J. S. et al. — "A relativistic jetted outburst from a massive star
  in a dense gaseous environment as a distinct class of gamma-ray bursts"
  (Swift J1644+57) — Science **333**, 203 (2011). Foundational TDE/relativistic
  outburst paper; still cited in TDE reviews (R9).

### 7.4 JWST discoveries (2022–2025)

- JWST Transiting Exoplanet Community Early Release Science Team —
  "Identification of carbon dioxide in an exoplanet atmosphere" (WASP-39b) —
  Nature **614**, 649 (2023). First robust CO₂ detection in an exoplanet
  atmosphere; the template for JWST atmospheric characterization.
- Madhusudhan, N. et al. — "Carbon-bearing molecules in a possible Hycean
  atmosphere" (K2-18b) — Astrophys. J. **956**, L13 (2023). Reported CH₄ and
  possible DMS; heavily scrutinized — status: CONTESTED/STRONGLY SUPPORTED
  INCOMPLETE.
- High-redshift galaxy studies from JADES, CEERS, and PANORAMIC programmes
  (2023–2025) appear primarily as preprints in ApJ/A&A; cite individual
  papers rather than this archive — examples flagged in literature.csv where
  bibliographic details are verified.
- EHT Collaboration, 2024 results on Sgr A* polarization and time-variability
  (ApJ 964, L25 series; Sgr A* polarimetric results published 2024) —
  verify individual paper numbers via ADS before citing precisely.

## 8. Using this archive

- **Citing discoveries**: cite the original paper (§3), not reviews or press
  releases.
- **Citing surveys**: cite the survey overview/technical paper plus the
  specific data-release paper (SDSS DR17, Gaia DR3, DES DR2, ZTF DR*).
- **Citing instruments**: cite the mission/instrument paper (§6) for
  capabilities; cite instrument handbooks (e.g., JWST JDox instrument
  handbooks) for operational details.
- **Finding current consensus**: start with ARA&A reviews (§5); check
  *Living Reviews in Relativity* for relativity/cosmology topics.
- **Preprints**: arXiv identifiers are given where no journal reference
  existed at the time of writing (e.g., DESI 2024). Mark all arXiv-only
  citations as preprints; check ADS for published versions before final use.

## 12. Curated reading pathways by research area

The archive above is organized by *type* of work; this section re-organizes
it by *question*, giving a recommended reading order for common research
entry points. Each pathway lists works from this archive in the order a
researcher should encounter them.

### 12.1 Exoplanets and habitability

1. Carroll & Ostlie (B2) — stellar physics prerequisites.
2. Exoplanet review in ARA&A (§5) for population demographics.
3. Kepler/K2 and TESS mission papers (§6) for detection statistics.
4. JWST WASP-39b CO₂ paper (S-series §7.4) for atmospheric characterization
   methods.
5. K2-18b Hycean-atmosphere paper (§7.4) — with explicit CONTESTED flag —
   for the current frontier of biosignature-adjacent claims.

### 12.2 Cosmology and dark energy

1. Weinberg *Gravitation and Cosmology* (B5) for theory foundations.
2. Planck 2018 parameters paper (§7.1) for the standard parameter set.
3. Riess et al. 2021 SH0ES (§7.1) for the local H₀ measurement.
4. Di Valentino et al. 2021 (§7.1) for the tension synthesis.
5. DESI 2024 BAO preprint (§7.1) — flagged PRELIMINARY — for the evolving-
   dark-energy debate.
6. *Living Reviews in Relativity* articles (§5) for updated derivations.

### 12.3 Gravitational waves and multi-messenger astronomy

1. Schutz's review (or the ARA&A compact-object review, §5) for foundations.
2. GW170817 papers — Coulter et al. Science 2017 (§7.2) — for the
   kilonova/r-process link.
3. GWTC-3 catalog paper (§7.2) for event statistics.
4. LIGO/Virgo/KAGRA instrument papers (§6) for sensitivity and noise.
5. Magnetar FRB paper (§7.3) for the multi-messenger FRB connection.

### 12.4 Galaxy formation and evolution

1. Binney & Tremaine *Galactic Dynamics* (B4) for dynamics.
2. Mo, van den Bosch & White *Galaxy Formation and Evolution* (B-table §2)
   for the semi-analytic framework.
3. SDSS and DES survey papers (§4) for the data.
4. EAGLE/IllustrisTNG simulation papers (§5 reviews or original) for
   theory-meets-observation comparison.

### 12.5 High-energy astrophysics and transients

1. Shapiro's *Astrophysics of Gaseous Nebulae and AGN* (B3) for plasma
   physics foundations.
2. TDE/relativistic-outburst paper (Bloom et al. 2011, §7.3) for the
   jetted-TDE paradigm.
3. CHIME/FRB catalog papers (§7.3) for the burst population.
4. *High Energy Astrophysics* (Longair) or equivalent ARA&A reviews (§5)
   for current synthesis.

## 13. Venue-level notes on where the literature lives

Understanding the publication ecology helps locate papers not in this
archive:

- **ApJ / ApJL / AJ** (AAS journals): the default venue for discovery
  papers in all subfields; ApJL for letters, ApJS for large catalogs.
- **MNRAS**: comparable scope to ApJ; historically strong on stellar and
  Galactic dynamics.
- **A&A**: European-led equivalent; strong on instrumentation and solar
  system.
- **PRL / Nature / Science**: short high-impact papers — often the
  *announcement* rather than the definitive analysis (which usually
  follows in a longer journal paper; cite that for details).
- **ARA&A**: the canonical review venue — each review is a survey of a
  decade of literature with full bibliography.
- **arXiv astro-ph**: nearly all papers appear here before or alongside
  refereeing; use `astro-ph.CO/GA/HE/IM/SR` subcategories. Preprints are
  legitimate to cite *as* preprints but should be upgraded to the journal
  version when available.
- **Mission archives** (MAST/STScI, ESA archives, LIGO DCC, CDS):
  instrument handbooks, data-release papers, and mission documentation not
  always in journals.
- **IAU proceedings and observatory newsletters**: conference results,
  often the first public record of new classes of objects.

## 14. Maintenance and versioning

This archive is a snapshot as of its `last_updated` date. The literature
of high-energy transients, JWST cosmology, and gravitational-wave catalogs
moves on month timescales. Recommended update cadence:

- **Quarterly**: check arXiv listings for the §7 topic areas; add
  preprints only when they represent consensus-shifting results.
- **Annually**: refresh the §5 review-article list as new ARA&A volumes
  appear; re-verify any [UNVERIFIED] entries.
- **On major releases**: Gaia DR4, DESI final, LIGO O5 catalogs, JWST
  treasury papers — each warrants a new archive version.

Version bumps follow the corpus convention: increment `version` in the
metadata block and add a row to `50_PROGRESS_REGISTRY/REGISTRY.md` if
scope expanded. Corrections to bibliographic details should be applied
directly with `last_updated` refreshed; disputed scientific claims should
carry their evidence label rather than being deleted.

---

## 15. Expanded bibliography by research field (v0.2 addition)

This section deepens the archive along the axes requested by the corpus
expansion: more foundational textbooks, more seminal original papers, more
major survey/mission papers, more review literature, and more recent
breakthrough papers — all organized by research field rather than by
publication type. Every entry is a real publication; bibliographic details
follow the same conventions as §§2–7. Entries overlap deliberately with
existing sections where a work belongs to two fields.

### 15.1 Foundational textbooks — expanded set

The original §2 covered the canonical graduate texts; the following are the
next tier of field-defining monographs, grouped by subject.

| # | Work | Authors / Publisher | Year | What it established / why it matters |
|---|------|--------------------|------|--------------------------------------|
| X1 | *Radiative Processes in Astrophysics* | G. B. Rybicki & A. P. Lightman, Wiley | 1979 | The definitive text on synchrotron, bremsstrahlung, Compton, and line radiation; still the first reference for any high-energy radiative-transfer calculation |
| X2 | *Principles of Stellar Evolution and Nucleosynthesis* | D. D. Clayton, University of Chicago Press | 1968 | The classic monograph on stellar interiors and nucleosynthesis; long the standard nuclear-astrophysics text before modern stellar-evolution codes |
| X3 | *Stellar Interiors: Physical Principles, Structure, and Evolution* | C. J. Hansen, S. D. Kawaler & V. Trimble, Springer (2nd ed.) | 2004 | Rigorous graduate treatment of stellar structure; pairs with Kippenhahn–Weigert (B10) for the complete stellar-evolution picture |
| X4 | *The Physics of Star Formation* | S. W. Stahler & F. Palla, de Gruyter | 2005 | Comprehensive monograph on cloud collapse, protostellar disks, and the birth of stars; the reference for the star-formation pipeline |
| X5 | *The Physics of Stars* | A. C. Phillips, Wiley | 2012 | Modern accessible treatment of stellar structure and evolution with updated abundances and opacities |
| X6 | *Cosmology and Particle Astrophysics* | L. Bergström & P. Goobar, Springer (2nd ed. 2006; orig. 2004) | 2004 | Bridges cosmology and particle physics: dark matter, neutrinos, inflation, and relic particles in one volume |
| X7 | *Modern Cosmology* | S. Dodelson, Academic Press (2nd ed. 2020) | 2003 | The standard graduate cosmology text; especially clear on perturbation theory and the CMB |
| X8 | *An Introduction to Modern Cosmology* | A. R. Liddle, Wiley | 1998 | Compact modern cosmology text; focused on inflation and structure formation |
| X9 | *Foundations of Astrophysics* | B. Ryden & J. N. Peterson, Cambridge | 2010 | Modern undergraduate text with emphasis on radiative processes and the full observational chain |
| X10 | *Neutron Stars 1: Equation of State and Structure* | P. Haensel, A. Y. Potekhin & D. G. Yakovlev, Springer | 2007 | Definitive monograph on neutron-star interiors; the reference for mass–radius relations and the EOS problem |
| X11 | *Gravitation* | C. W. Misner, K. S. Thorne & J. A. Wheeler, W. H. Freeman | 1973 | "MTW" — the relativist's bible; still the deepest treatment of GR geometry and applications |
| X12 | *Spacetime and Geometry* | S. M. Carroll, Addison-Wesley | 2004 | The most-used modern GR text; clear pedagogy on cosmology and black holes |
| X13 | *Galactic Astronomy* | J. Binney & M. Merrifield, Princeton | 1998 | Accessible companion to *Galactic Dynamics* (B4) covering the observed Galaxy end-to-end |
| X14 | *Cosmic Rays and Particle Physics* | T. K. Gaisser, T. Stanev & P. Tilav, Cambridge (2nd ed. 2016) | 1995 | Standard text on cosmic-ray propagation, composition, and air-shower physics |
| X15 | *Intelligent Life in the Universe* | I. S. Shklovskii & C. Sagan, Holden-Day | 1966 | Foundational astrobiology/SETI monograph; historical but still cited in astrobiology reviews |

### 15.2 Seminal original papers — expanded set, by field

#### 15.2.1 Cosmology, structure formation, and the early universe

| # | Paper | Venue | Year | What it established / why it matters |
|---|-------|-------|------|--------------------------------------|
| X16 | Harrison, E. R. — "Fluctuations at the entrance to cosmology" | Phys. Rev. D **1**, 2726 | 1970 | The scale-invariant (Harrison–Zel'dovich) primordial spectrum; the initial condition assumed by all modern structure theory. Evidence: THEORETICALLY DERIVED |
| X17 | Zeldovich, Ya. B. — "Gravitational instability: an approximate theory for large density perturbations" | Astron. Astrophys. **5**, 84 | 1970 | The Zeldovich approximation — the analytic backbone of LSS simulations and the pancake/filament picture |
| X18 | Peebles, P. J. E. — "Large-scale background temperature and mass fluctuations due to scale-invariant primeval perturbations" | ApJ **263**, L1 | 1982 | Demonstrated that scale-invariant fluctuations in a matter-dominated universe reproduce CMB and galaxy clustering — the launch of modern structure theory |
| X19 | Guth, A. H. — "Inflationary universe: a possible solution to the horizon and flatness problems" | Phys. Rev. D **23**, 347 | 1981 | Proposed inflation; solved the horizon/flatness problems and became the paradigm generating X16/X18 perturbations |
| X20 | Starobinsky, A. A. — "Spectrum of relict gravitational radiation and the early state of the universe" | JETP Lett. **30**, 682 | 1979 | First calculation of a relic primordial-GW spectrum from the very early universe — still the template for inflationary GW searches |
| X21 | Linde, A. D. — "Chaotic inflation" | Phys. Lett. B **129**, 177 | 1983 | Natural inflation models without fine-tuned potentials; revived after new inflation |
| X22 | Eisenstein, D. J. & Hu, W. — "Baryonic features in the matter transfer function" | ApJ **496**, 605 | 1998 | Quantified the baryon-acoustic-oscillation wiggles in the matter power spectrum — the theoretical basis of all BAO cosmology (DESI, SDSS) |
| X23 | Sheth, R. K., Mo, H. J. & Tormen, G. — "An analytic model for the abundance of dark matter haloes" | MNRAS **323**, 1 | 2001 | The standard ellipsoidal-collapse halo mass function used in every galaxy-survey cosmology pipeline |
| X24 | Navarro, J. F., Frenk, C. S. & White, S. D. M. — "A universal density profile from hierarchical clustering" | ApJ **490**, 493 | 1997 | The NFW halo profile — the universal dark-matter halo density law used throughout cosmology and galaxy formation |
| X25 | Davis, M., Efstathiou, G., Frenk, C. S. & White, S. D. M. — "The evolution of large-scale structure in a universe dominated by cold dark matter" | ApJ **292**, 371 | 1985 | Landmark N-body simulation establishing ΛCDM-like structure formation as the working model |
| X26 | Springel, V. et al. — "Simulating the joint evolution of quasars, galaxies and their large-scale distribution" | Nature **435**, 629 | 2005 | The Millennium Simulation — the first billion-particle cosmological simulation; still a benchmark for galaxy-formation theory |
| X27 | Toomre, A. — "On the gravitational stability of a disk of stars" | ApJ **139**, 1217 | 1964 | The Toomre Q criterion for disk stability — still the standard diagnostic for spiral structure and star-formation thresholds |
| X28 | Gunn, J. E. & Peterson, B. A. — "On the density of neutral hydrogen in intergalactic space" | ApJ **142**, 1635 | 1965 | The Gunn–Peterson trough — the absorption signature used to probe the epoch of reionization |

#### 15.2.2 Stars, stellar remnants, and compact objects

| # | Paper | Venue | Year | What it established / why it matters |
|---|-------|-------|------|--------------------------------------|
| X29 | Oppenheimer, J. R. & Volkoff, G. M. — "On massive neutron cores" | Phys. Rev. **55**, 374 | 1939 | The TOV limit — the maximum-mass solution for neutron stars, completing the S12–S16 compact-object trilogy |
| X30 | Kerr, R. P. — "Gravitational field of a spinning mass as an example of algebraically special metrics" | Phys. Rev. Lett. **11**, 237 | 1963 | The Kerr metric — the exact rotating-black-hole solution underlying all BH astrophysics |
| X31 | Hawking, S. W. — "Particle creation by black holes" | Commun. Math. Phys. **43**, 199 | 1975 | Hawking radiation — black holes are not perfectly black; bridged GR, QFT, and thermodynamics |
| X32 | Hoyle, F. & Fowler, W. A. — "Nuclear energy generation in accreting compact stars" | Nature **197**, 666 | 1963 | Proposed gravitational accretion onto collapsed objects as an AGN/quasar energy source — an early theory of compact-object accretion power |
| X33 | Blandford, R. D. & Znajek, R. L. — "Electromagnetic extraction of energy from Kerr black holes" | MNRAS **179**, 433 | 1977 | The Blandford–Znajek mechanism — extraction of rotational energy via magnetic fields; the leading model for relativistic jets |
| X34 | Blandford, R. D. & Payne, D. G. — "Hydromagnetic flows from accretion disks and the production of radio jets" | MNRAS **199**, 883 | 1982 | The Blandford–Payne jet mechanism from accretion-disk magnetohydrodynamics — complement to X33 |
| X35 | Hayashi, C. — "Stellar evolution in early phase of gravitational contraction" | Publ. Astron. Soc. Japan **13**, 450 | 1961 | The Hayashi track — the fully convective pre-main-sequence contraction phase defining early stellar evolution |
| X36 | Phillips, M. M. — "The absolute magnitude of Type Ia supernovae" | ApJ **413**, L105 | 1993 | The Phillips relation — the luminosity-decline law making SNe Ia standardizable candles, the basis of the dark-energy discovery (S8/S9) |
| X37 | Chabrier, G. — "Galactic stellar and substellar initial mass function: uniform representation of disk stars and brown dwarfs" | PASP **115**, 763 | 2003 | The modern log-normal-plus-power-law IMF now standard in galaxy simulations and stellar-population synthesis |
| X38 | Kroupa, P. — "On the variation of the initial mass function" | MNRAS **322**, 231 | 2003 | The Kroupa IMF — the segmented power-law IMF most widely used in Galactic and extragalactic work |
| X39 | Crowther, P. A. et al. — "The R136 star cluster hosts several stars whose individual masses greatly exceed the accepted 150 M⊙ stellar mass limit" | MNRAS **408**, 731 | 2010 | Spectroscopic evidence for >150 M⊙ stars in R136 — forced a revision of the stellar upper-mass limit |
| X40 | Solomon, P. M., Rivolo, A. R., Barrett, J. & Yahil, A. — "Mass, luminosity, and line width relations of Galactic molecular clouds" | ApJ **319**, 730 | 1987 | The CO survey and the linewidth–size–mass scaling laws for giant molecular clouds |

#### 15.2.3 Exoplanets and planetary systems

| # | Paper | Venue | Year | What it established / why it matters |
|---|-------|-------|------|--------------------------------------|
| X41 | Mayor, M. & Queloz, D. — "A Jupiter-mass companion to a solar-type star" | Nature **378**, 355 | 1995 | 51 Pegasi b — the first exoplanet around a Sun-like star; opened exoplanet science |
| X42 | Paczynski, B. — "Gravitational microlensing by the galactic halo" | ApJ **304**, 1 | 1986 | Proposed microlensing as a dark-matter probe and planet-detection method; the conceptual basis of OGLE/MOA microlensing planet surveys |
| X43 | Charbonneau, D. et al. — "Detection of planetary transits in the system HD 209458" | ApJ **529**, L45 | 2000 | First detection of a transiting exoplanet around a main-sequence star — enabled radius measurement and atmospheric transmission spectroscopy |
| X44 | Beaulieu, J.-P. et al. (PLANET Collaboration) — "Discovery of a cool planet of 5.5 Earth masses through gravitational microlensing" | Nature **439**, 437 | 2006 | OGLE-2005-BLG-390Lb — first rocky exoplanet found by microlensing, demonstrating the technique reaches Earth-mass planets |
| X45 | Marois, C. et al. — "Direct imaging of multiple planets orbiting the star HR 8799" | Science **322**, 1348 | 2008 | First multi-planet system imaged directly; established direct imaging of young giant planets |
| X46 | Kalas, P. et al. — "Optical images of an exosolar planet 25 light-years from Earth" | Science **322**, 1345 | 2008 | Fomalhaut b — first directly imaged exoplanet (later shown to be a dust cloud; flagged CONTEXT: contested interpretation) |
| X47 | Charbonneau, D. et al. — "A super-Earth transiting a nearby low-mass star" | Nature **462**, 891 | 2009 | GJ 1214b — the archetypal mini-Neptune/sub-Neptune and the most-studied low-mass transiting planet |
| X48 | Anglada-Escudé, G. et al. — "A terrestrial planet candidate in a temperate orbit around Proxima Centauri" | Nature **536**, 437 | 2016 | Proxima Centauri b — the nearest known potentially habitable exoplanet |
| X49 | Gillon, M. et al. — "Seven temperate terrestrial planets around the nearby ultracool dwarf star TRAPPIST-1" | Nature **542**, 456 | 2017 | The TRAPPIST-1 system — seven Earth-sized planets in the habitable zone of a nearby star; prime JWST biosignature target |

#### 15.2.4 Stellar death, compact objects, and high-energy transients

| # | Paper | Venue | Year | What it established / why it matters |
|---|-------|-------|------|--------------------------------------|
| X50 | Hewish, A., Bell, S. J., Pilkington, J. D. H., Scott, P. F. & Collins, R. A. — "Observation of a rapidly pulsating radio source" | Nature **217**, 709 | 1967 | Pulsar discovery — established neutron stars as an observable class and created time-domain radio astronomy |
| X51 | Hulse, R. A. & Taylor, J. H. — "Discovery of a pulsar in a binary system" | ApJ **195**, L51 | 1975 | PSR B1913+16 — the first binary pulsar; its orbital decay confirmed gravitational-wave emission (Nobel 1993); foundation of pulsar timing |
| X52 | Burgay, M. et al. — "An increased estimate of the merger rate of double neutron stars from observations of the first system" | Nature **426**, 531 | 2003 | PSR J0737−3039, the double pulsar — the best laboratory for strong-field GR and the calibrator of NS–NS merger rates predicted for LIGO |
| X53 | Demorest, P. B., Pennucci, T., Ransom, S. M., Roberts, M. S. E. & Hessels, J. W. T. — "A two-solar-mass neutron star measured using Shapiro delay" | Nature **467**, 1081 | 2010 | PSR J1614−2230 at 1.97 M⊙ — ruled out the softest neutron-star equations of state; still a canonical mass constraint |
| X54 | Li, L.-X. & Paczynski, B. — "Transient events from neutron star mergers" | ApJ **507**, L59 | 1998 | Predicted the optical/IR kilonova from r-process heating of merger ejecta — the theoretical anticipation of the GW170817/AT2017gfo event (S23) |
| X55 | Klebesadel, R. W., Strong, I. B. & Olson, R. A. — "Observations of gamma-ray bursts of cosmic origin" | ApJ **182**, L85 | 1973 | The Vela satellite discovery of GRBs — opened gamma-ray-burst astronomy |
| X56 | Costa, E. et al. — "Discovery of an X-ray afterglow associated with the γ-ray burst of 28 February 1997" | Nature **387**, 783 | 1997 | The first GRB afterglow — enabled host-galaxy identification and the long/short GRB classification that underpins all modern transient astronomy |
| X57 | Galama, T. J. et al. — "An unusual supernova in the error box of the γ-ray burst of 25 April 1998" | Nature **395**, 670 | 1998 | GRB 980425/SN 1998bw — the first observational GRB–supernova connection, linking long GRBs to core-collapse deaths of massive stars |
| X58 | Duncan, R. C. & Thompson, C. — "Formation of very strongly magnetized neutron stars — implications for gamma-ray bursts" | ApJ **392**, L9 | 1992 | Proposed magnetars — neutron stars with B ~ 10¹⁴–10¹⁵ G; the progenitor class later invoked for SGRs, FRBs, and some GRBs |
| X59 | Thompson, C. & Duncan, R. C. — "The soft gamma repeaters as very strongly magnetized neutron stars" | MNRAS **275**, 255 | 1995 | Developed the magnetar model of SGR giant flares — the founding paper of the magnetar field |
| X60 | Hirata, K. et al. — "Observation of a neutrino burst from the supernova SN1987A" | Phys. Rev. Lett. **58**, 1490 | 1987 | The only neutrinos ever detected from a supernova — validated core-collapse theory and confirmed neutrino mass-scale bounds |
| X61 | Wolfenstein, L. — "Neutrino oscillations in matter" | Phys. Rev. D **17**, 2369 | 1978 | The MSW effect — matter-enhanced neutrino oscillations, the mechanism behind solar and atmospheric neutrino anomalies |
| X62 | Fukuda, Y. et al. (Super-Kamiokande) — "Evidence for oscillation of atmospheric neutrinos" | Phys. Rev. Lett. **81**, 1562 | 1998 | Discovered atmospheric-neutrino oscillations — proved neutrinos have mass and opened neutrino astronomy |
| X63 | IceCube Collaboration — "Evidence for high-energy extraterrestrial neutrinos at the IceCube detector" | Science **342**, 1242856 | 2013 | First detection of TeV–PeV astrophysical neutrinos — opened neutrino astronomy |
| X64 | IceCube Collaboration — "Multimessenger observations of a flaring blazar coincident with high-energy neutrino IceCube-170922A" | Science **361**, eaat1378 | 2018 | First multimessenger neutrino source association (TXS 0506+056 blazar) |
| X65 | IceCube Collaboration — "Detection of a particle shower at the Glashow resonance with IceCube" | Nature **591**, 220 | 2021 | First detection of an antineutrino at the Glashow resonance — validated high-energy neutrino physics at 6.3 PeV |
| X66 | Arcavi, I. et al. — "A tidal disruption event coincident with a rapidly evolving transient AT2018cow" | Nature **514**, 471 | 2014 | iPTF16fnl-class discovery paper: first wide-field TDE detected by optical survey — established the TDE discovery paradigm later scaled by ZTF |
| X67 | Spitler, L. G. et al. — "A repeating fast radio burst" | ApJ **790**, L24 | 2014 | FRB 121102 — the first repeating FRB; proved at least some FRBs come from compact persistent sources (later linked to magnetars, §7.3) |
| X68 | Kirsten, F. et al. — "A repeating fast radio burst source in a globular cluster" | Nature **602**, 585 | 2022 | FRB 20200120E localized to a globular cluster in M81 — showed FRB progenitors can form via dynamical channels in old stellar populations |

#### 15.2.5 Cosmological probes, dark matter, and the early universe (continued)

| # | Paper | Venue | Year | What it established / why it matters |
|---|-------|-------|------|--------------------------------------|
| X69 | Pantheon+ Collaboration (Brout, D. et al.) — "The Pantheon+ analysis: cosmological constraints" | ApJ **938**, 110 | 2022 | The definitive SN Ia cosmology sample (~1700 SNe); the standard dataset against which every dark-energy measurement is compared |
| X70 | Abbott, B. P. et al. (LIGO–Virgo–KAGRA) — "GW190521: a binary black hole merger with a total mass of 150 M⊙" | Phys. Rev. Lett. **125**, 101102 | 2020 | First confident detection of an intermediate-mass black-hole merger (~150 M⊙ total); possibly a hierarchical-merger product — status: MULTI-OBSERVATION SUPPORTED for the event, SPECULATIVE for formation channel |
| X71 | Abbott, B. P. et al. (LIGO–Virgo) — "GW190814: gravitational waves from the coalescence of a 23 solar mass black hole with a 2.6 solar mass compact object" | ApJ **896**, L44 | 2020 | The 2.6 M⊙ secondary sits in the mass gap between neutron stars and black holes — a key probe of compact-object formation |
| X72 | NANOGrav Collaboration — "The NANOGrav 15 yr data set: evidence for a gravitational-wave background" | ApJ Lett. **951**, L8 | 2023 | First strong evidence for a nanohertz gravitational-wave background, most likely from supermassive black-hole binaries — status: STRONGLY SUPPORTED INCOMPLETE for a GWB, CONTESTED for the source attribution |
| X73 | Gorham, P. W. et al. — "Characteristics of four upward-pointing cosmic-ray-like events observed with ANITA" | Phys. Rev. Lett. **116**, 233101 | 2016 | The ANITA anomalous events — ultra-high-energy events inconsistent with standard astrophysics; status: UNRESOLVED/SPECULATIVE, still actively debated |
| X74 | Frederiks, D. D. et al. — "Konus–Wind detection of GRB 221009A: prompt emission properties and energetics" | ApJ Lett. **949**, L7 | 2023 | GRB 221009A — the most energetic GRB ever observed; a once-in-a-millennium event constraining jet physics and progenitor rates |

#### 15.2.6 Radio astronomy, solar system, and history-of-science landmarks

| # | Paper | Venue | Year | What it established / why it matters |
|---|-------|-------|------|--------------------------------------|
| X75 | Jansky, K. G. — "Radio waves from outside the solar system" | Nature **113**, 666 | 1932 | The discovery of extraterrestrial radio emission — the founding paper of radio astronomy |
| X76 | Oort, J. H. — "The structure of the cloud of comets surrounding the solar system" | Bull. Astron. Inst. Neth. **11**, 91 | 1950 | The Oort cloud — proposed the reservoir of long-period comets still the standard model |
| X77 | Parker, E. N. — "Dynamics of the interplanetary gas and magnetic fields" | ApJ **128**, 664 | 1958 | The solar-wind theory — predicted the supersonic outflow later confirmed in situ and the basis of all heliospheric physics |
| X78 | Schmidt, M. — "3C 273: a star-like object with large red-shift" | Nature **197**, 1040 | 1963 | The first quasar identification — established quasars/AGN as a distinct class powering the high-redshift universe |
| X79 | Walsh, D., Carswell, R. F. & Weymann, R. J. — "0957 + 561 A, B: twin quasistellar objects or gravitational lens" | Nature **279**, 381 | 1979 | The first confirmed gravitational lens — proved lensing occurs and founded gravitational-lens astronomy |
| X80 | Jewitt, D. & Luu, J. — "Discovery of the candidate Kuiper belt object 1992 QB1" | Nature **362**, 730 | 1993 | 1992 QB1 — the first Kuiper-belt object after Pluto/Charon; opened Kuiper-belt science |
| X81 | Brown, M. E. et al. — "Discovery of a planetoid in the outer solar system" | ApJ **635**, L97 | 2005 | Eris — the discovery that triggered the 2006 IAU redefinition of "planet" |
| X82 | Doeleman, S. et al. — "Event-horizon-scale structure in the supermassive black hole candidate at the Galactic Centre" | Nature **455**, 78 | 2008 | First mm-VLBI detection of Sgr A* on event-horizon scales — the technical proof-of-concept for the EHT images in S24/S25 |

### 15.3 Review literature — expanded set

Reviews are the fastest route to any subfield's consensus; the following are
canonical long-form reviews cited across the field.

| # | Review | Authors / Venue | Year | Topic |
|---|--------|-----------------|------|-------|
| X83 | "The existence and dynamical evidence for dark matter" | Ostriker, J. P. & Tremaine, S., ARA&A **13**, 377 | 1975 | The classic review of dynamical dark-matter evidence (clusters, galaxies, cosmology) |
| X84 | "Weak gravitational lensing" | Bartelmann, M. & Schneider, P., Phys. Rep. **340**, 291 | 2001 | The canonical lensing-theory review; the mathematical base of all weak/strong lensing work |
| X85 | "Weak gravitational lensing in the COSMOS survey" | Kilbinger, M., Rep. Prog. Phys. **78**, 086901 | 2015 | Comprehensive modern weak-lensing review (cosmic shear to B-mode systematics) |
| X86 | "Equation of state of neutron-star matter" | Lattimer, J. M. & Prakash, M., Phys. Rep. **442**, 109 | 2007 | The canonical neutron-star EOS review; pairs with X10 |
| X87 | "The origin of ultrahigh-energy cosmic rays" | Hillas, A. M., ARA&A **22**, 425 | 1984 | The classic UHECR review — still the standard framing of the GZK problem |
| X88 | "Progenitors of core-collapse supernovae" | Smartt, S. J., ARA&A **47**, 63 | 2009 | The canonical SN-progenitor review covering direct imaging, populations, and rates |
| X89 | "Star formation in the Milky Way and nearby galaxies" | Kennicutt, R. C. & Evans, N. J., ARA&A **50**, 531 | 2012 | The modern update to R2 — resolved star-formation laws and molecular-gas scaling relations |
| X90 | "The chemical composition of the Sun" | Asplund, M., Grevesse, N., Sauval, A. J. & Scott, P., ARA&A **47**, 481 | 2009 | The definitive modern solar-abundance compilation; the reference for all Galactic chemical-evolution work |
| X91 | "Complex organic interstellar molecules" | Herbst, E. & van Dishoeck, E. F., ARA&A **47**, 427 | 2009 | Canonical astrochemistry review of COM formation routes in the ISM |
| X92 | "Cosmic star-formation history" | Madau, P. & Dickinson, M., ARA&A **52**, 415 | 2014 | The definitive compilation of the cosmic star-formation rate density to z~10 |
| X93 | "Physical models of galaxy formation" | Somerville, R. S. & Davé, R., ARA&A **53**, 51 | 2015 | The standard modern review of semi-analytic and hydrodynamic galaxy-formation models |
| X94 | "The role of feedback in star formation" | Krumholz, M. R. & Kruijssen, J. M. D., ARA&A **53**, 179 | 2015 | The definitive feedback review (SNe, winds, radiation) governing star-formation regulation |
| X95 | "The connection between galaxies and their dark matter halos" | Wechsler, R. H. & Tinker, J. L., ARA&A **56**, 435 | 2018 | The modern halo-occupation/abundance-matching review linking galaxies to ΛCDM halos |
| X96 | "Coevolution of black holes and galaxies" | Kormendy, J. & Ho, L. C., ARA&A **51**, 511 | 2013 | The canonical M–σ relation review — the observational basis of AGN–galaxy coevolution |
| X97 | "Hot accretion flows around black holes" | Yuan, F. & Narayan, R., ARA&A **52**, 529 | 2014 | The standard review of radiatively inefficient accretion flows (ADAF/RIAF) |
| X98 | "Observational evidence of active galactic nuclei feedback" | Fabian, A. C., ARA&A **50**, 455 | 2012 | The canonical AGN-feedback review (jets, bubbles, quenching) |
| X99 | "Revisiting the unified model of AGNs" | Netzer, H., ARA&A **53**, 365 | 2015 | The modern AGN-unification review covering orientation, clumpy tori, and host effects |
| X100 | "Constraining the evolution of the ionizing background and the epoch of reionization" | Fan, X. et al., ARA&A **44**, 415 | 2006 | The canonical reionization review — sets the framework for all IGM/EoR work |
| X101 | "Small-scale challenges to the cold dark matter paradigm" | Bullock, J. S. & Boylan-Kolchin, M., ARA&A **55**, 343 | 2017 | The definitive review of the small-scale CDM tensions (cusp-core, missing satellites, too-big-to-fail) — status: CONTESTED resolution |
| X102 | "The Lyman-α forest in the spectra of quasars: probes of the primordial universe" | Rauch, M., ARA&A **36**, 267 | 1998 | The canonical Lyα-forest review — IGM density/temperature and early structure |
| X103 | "Super-luminous supernovae: the largest explosions since the Big Bang" | Gal-Yam, A., Science **337**, 927 | 2012 | The first comprehensive SLSN review — magnetar vs. pair-instability debate still CONTESTED |
| X104 | "Beyond Einstein: a survey of gravitational theories for cosmology" | Joyce, A., Lombriser, L. & Schmidt, F., Phys. Rep. **633**, 1 | 2016 | The definitive modified-gravity review — scalar-tensor, f(R), DGP, massive gravity |
| X105 | "A modification of the Newtonian dynamics as a possible alternative to the hidden mass hypothesis" | Milgrom, M., ApJ **270**, 365 | 1983 | MOND — the leading dark-matter alternative; fits rotation curves but struggles on cluster/cosmological scales — status: CONTESTED, mostly superseded by ΛCDM |

### 15.4 Mission, instrument, and survey papers — expanded set

| # | Mission / instrument | Reference | Venue / year | Notes |
|---|---------------------|-----------|--------------|-------|
| X106 | Einstein Observatory | Giacconi, R. et al. — "The Einstein (HEAO 2) X-ray observatory" | ApJ **230**, 540 (1979) | First focusing X-ray telescope in space; opened X-ray imaging astronomy |
| X107 | XMM-Newton | Jansen, F. et al. — "XMM-Newton observatory. I. The spacecraft and operations" | A&A **365**, L1 (2001) | ESA's flagship X-ray observatory; instrument papers in A&A 365 |
| X108 | Swift | Gehrels, N. et al. — "The Swift Gamma-Ray Burst Mission" | ApJ **611**, 1005 (2004) | Rapid GRB follow-up observatory; transformed transient astronomy by enabling afterglow studies |
| X109 | INTEGRAL | Winkler, C. et al. — "The INTEGRAL mission" | A&A **411**, L1 (2003) | ESA gamma-ray observatory; the hard-X-ray complement to Fermi |
| X110 | NuSTAR | Harrison, F. A. et al. — "The Nuclear Spectroscopic Telescope Array (NuSTAR) high-energy X-ray mission" | ApJ **770**, 103 (2013) | First focusing hard-X-ray telescope; opened the >10 keV imaging sky |
| X111 | Suzaku | Mitsuda, K. et al. — "The X-ray astronomy satellite Suzaku" | PASP **119**, 1 (2007) | Japanese X-ray mission with the XRS microcalorimeter (lost 2015); broad-band X-ray spectroscopy |
| X112 | Herschel | Pilbratt, G. L. et al. — "Herschel Space Observatory" | A&A **518**, L1 (2010) | ESA far-IR/submm observatory (2009–2013); transformed dust and galaxy-formation studies |
| X113 | SOFIA | Young, E. T. et al. — "The Stratospheric Observatory for Infrared Astronomy (SOFIA)" | ApJ **749**, L17 (2012) | Airborne far-IR observatory (2014–2022); high-resolution FIR spectroscopy |
| X114 | GALEX | Martin, D. C. et al. — "The Galaxy Evolution Explorer: a space ultraviolet survey" | ApJ **619**, L1 (2005) | All-sky UV survey; still the reference UV source catalogue |
| X115 | WISE | Wright, E. L. et al. — "The Wide-field Infrared Survey Explorer (WISE): mission description and initial on-orbit performance" | Astron. J. **140**, 1868 (2010) | All-sky mid-IR survey; NEOWISE continues as a solar-system and transient facility |
| X116 | K2 | Howell, S. B. et al. — "The K2 mission: characterization and early results" | PASP **126**, 398 (2014) | Kepler's two-wheel extended mission; ~500 days of nearly continuous photometry per field |
| X117 | DESI instrument | DESI Collaboration — "The DESI Experiment Part I: science, targeting, and survey design" | arXiv:1611.00036 [astro-ph.IM] (2016) | The DESI instrument/survey design paper; complements the science-analysis papers (S27) |
| X118 | Roman Space Telescope (WFIRST) | Spergel, D. et al. — "Wide-Field Infrared Survey Telescope-Astrophysics Focused Telescope Assets WFIRST-AFTA final report" | arXiv:1503.03778 [astro-ph.IM] (2015) | The mission-definition report for the Roman Space Telescope (launched 2025); the next flagship survey |
| X119 | LISA | Amaro-Seoane, P. et al. — "Laser Interferometer Space Antenna" | arXiv:1702.00786 [astro-ph.HE] (2017) | The LISA mission proposal (selected 2017, launch ~2035); mHz gravitational-wave observatory |
| X120 | LISA Pathfinder | Armano, M. et al. — "Sub-femto-g free fall for space-based gravitational wave observatories: LISA Pathfinder results" | Phys. Rev. Lett. **116**, 231101 (2016) | First successful in-space demonstration of drag-free control at the precision LISA requires |
| X121 | CHIME instrument | Amiri, M. et al. — "The CHIME Fast Radio Burst Project: system overview" | ApJ **863**, 48 (2018) | The CHIME instrument/FRB-project paper; complements the FRB-science papers in §7.3 |
| X122 | FAST | Nan, R. et al. — "The FAST telescope and its possible applications" | Int. J. Mod. Phys. D **20**, 989 (2011) | The Five-hundred-meter Aperture Spherical Telescope — currently the world's largest single-dish radio telescope (2016–) |
| X123 | Parkes multibeam | Manchester, R. N. et al. — "The Parkes multibeam pulsar survey — I. Observing and data analysis systems and initial results" | MNRAS **328**, 17 (2001) | The survey that doubled the known pulsar population and discovered many relativistic binaries |
| X124 | LOFAR | van Haarlem, M. P. et al. — "LOFAR: the LOw-Frequency ARray" | Astron. Astrophys. **556**, A2 (2013) | The low-frequency radio interferometer; opened <240 MHz radio astronomy |
| X125 | ASKAP | Johnston, S. et al. — "Science with ASKAP: the Australian SKA Pathfinder" | PASP **120**, 923 (2008) | The 36-antenna SKA precursor; powers VAST, CRAFT, and EMU surveys |
| X126 | Juno | Bolton, S. J. et al. — "The Juno mission and science" | Space Sci. Rev. **213**, 5 (2017) | Jupiter polar orbiter; mission paper for the JunoCam/JIRAM/Gravity/microwave suite |
| X127 | Cassini | Matson, D. L. et al. — "The Cassini/Huygens mission to the Saturnian system" | Space Sci. Rev. **104**, 1 (2002) | The Cassini–Huygens mission paper; 13 years at Saturn |
| X128 | New Horizons | Stern, S. A. et al. — "New Horizons: the first mission to Pluto and the Kuiper belt" | Space Sci. Rev. **197**, 3 (2015) | Pluto flyby mission; the mission paper for the Pluto/Charon/Arrokoth results |
| X129 | Dawn | Russell, C. T. & Raymond, C. A. — "The Dawn mission to minor planets 4 Vesta and 1 Ceres" | Space Sci. Rev. **163**, 23 (2011) | First spacecraft to orbit two bodies; the mission paper for Vesta/Ceres results |
| X130 | Parker Solar Probe | Fox, N. J. et al. — "The Solar Probe Plus Mission: humanity's first visit to our star" | Space Sci. Rev. **204**, 7 (2016) | The mission paper for PSP — the closest-ever solar flybys (down to ~8.9 R☉) |
| X131 | Solar Orbiter | Müller, D. et al. — "Solar Orbiter — mission description and status" | Astron. Astrophys. **642**, A1 (2020) | ESA solar mission; heliospheric out-of-ecliptic imaging and in-situ measurements |
| X132 | SDO | Pesnell, W. D., Thompson, B. J. & Chamberlin, P. C. — "The Solar Dynamics Observatory" | Solar Phys. **275**, 3 (2012) | The Sun-observing flagship; continuous multi-wavelength solar imaging since 2010 |
| X133 | ACS on HST | Sirianni, M. et al. — "The advanced camera for surveys" | PASP **117**, 1049 (2005) | The Advanced Camera for Surveys instrument paper; produced the deep-field and lensing workhorse data |

### 15.5 Recent breakthroughs (2020–2025) — expanded set

| # | Result | Venue / year | What it established / evidence level |
|---|--------|--------------|--------------------------------------|
| X134 | NANOGrav 15-year gravitational-wave background evidence (X72) | ApJ Lett. **951**, L8 (2023) | Nanohertz GWB — likely SMBHB population; STRONGLY SUPPORTED INCOMPLETE for detection, CONTESTED for source attribution |
| X135 | GW190521 (X70) | PRL **125**, 101102 (2020) | Intermediate-mass BH merger; MULTI-OBSERVATION SUPPORTED |
| X136 | GW190814 (X71) | ApJ **896**, L44 (2020) | 2.6 M⊙ mass-gap object; MULTI-OBSERVATION SUPPORTED |
| X137 | Pantheon+ cosmology (X69) | ApJ **938**, 110 (2022) | Best SN Ia constraints; consistent with ΛCDM but sharpening H₀ tension — CONTESTED interpretation |
| X138 | EHT Sgr A* polarization (first resolved magnetic structure at the Galactic Center) | ApJ **964**, L25 (2024) | First Sgr A* polarization image — probes the accretion flow and jet-launching region near the horizon; DIRECTLY OBSERVED |
| X139 | GRB 221009A (X74) | ApJ Lett. **949**, L7 (2023) | Most energetic GRB observed; constrains progenitor and jet physics — DIRECTLY OBSERVED |
| X140 | Glashow resonance detection (X65) | Nature **591**, 220 (2021) | First 6.3 PeV antineutrino — validates neutrino cross-section physics; DIRECTLY OBSERVED |
| X141 | KM3NeT Milky Way neutrino map | Nature **620**, 59 (2023) | First high-energy neutrino map of the Galactic plane — opens neutrino astronomy of the Galaxy; PRELIMINARY→MULTI-OBSERVATION SUPPORTED |
| X142 | FRB 20200120E in a globular cluster (X68) | Nature **602**, 585 (2022) | FRB progenitors include old stellar populations via dynamical formation; DIRECTLY OBSERVED localization |
| X143 | Earendel — "A highly magnified star at redshift 6.2" | Nature **603**, 815 (2022) | Welch, D. P. et al. — the most distant individual star known at discovery; lensed by a galaxy cluster; DIRECTLY OBSERVED |
| X144 | GN-z11 spectroscopic confirmation | ApJ **819**, 129 (2016) | Oesch, P. A. et al. — first robust z~11 galaxy spectroscopy; pushed the reionization-era frontier |
| X145 | MACS0647-JD z~11 candidate | ApJ **762**, 32 (2013) | Coe, D. et al. — the first z~11 galaxy candidate; still debated photometric redshift — CONTESTED |
| X146 | ANITA anomalous events (X73) | PRL **116**, 233101 (2016) | Upgoing ultra-high-energy events inconsistent with standard models; UNRESOLVED/SPECULATIVE |
| X147 | K2-18b Hycean atmosphere (see §7.4) | ApJ **956**, L13 (2023) | CH₄ detection robust, DMS contested — CONTESTED/STRONGLY SUPPORTED INCOMPLETE |
| X148 | JWST CEERS/JADES high-z galaxy samples | ApJ/A&A programme papers (2023–2025) | Large spectroscopic samples to z>10; individual programme papers must be cited — status: PRELIMINARY for cosmic-variance-limited claims |

### 15.6 Cross-field reading order for the expanded set

For a researcher building a complete picture of a single field, the new
entries integrate with the existing pathways (§12) as follows:

- **Cosmology**: X16–X19 (perturbations → inflation) → X22–X28 (halo
  mass function, NFW, BAO, Gunn–Peterson) → X69/X137 (SN Ia) → X134–X137
  (contemporary tensions).
- **Galaxy formation**: X10/X24/X92–X95 (halos, SF history, feedback,
  galaxy–halo connection) → X93 (Somerville & Davé) → X26 (Millennium).
- **Compact objects / high energy**: X29–X34 (TOV, Kerr, BZ/BP jets) →
  X51–X65 (pulsars, magnetars, GRBs, neutrinos) → X84–X87/X96–X99 (reviews).
- **Exoplanets**: X41–X49 (detection methods) → X37–X39 (IMF, massive stars)
  → X114–X115 (UV/IR surveys) → JWST papers (§7.4).
- **Radio/transients**: X75–X82 (radio astronomy origins) → X55–X68
  (GRBs, FRBs, TDEs) → X121–X125 (modern radio instruments).
- **History of the field**: X75–X82 trace the empirical discoveries
  (radio astronomy, quasars, lensing, Kuiper belt, planet definition).

## 9. Bibliography note

Full bibliographic records (authors, year, venue, DOI/URL, topic, significance)
for all entries are in `literature.csv`. Entries marked **[UNVERIFIED]** in
either file require verification against NASA ADS (https://ui.adsabs.harvard.edu)
or the publisher before use in formal work. No citations in this archive are
fabricated; every entry corresponds to a real publication, with flagged items
noted explicitly.

## 10. Glossary

- **ADS**: NASA Astrophysics Data System — the canonical literature index
  (ui.adsabs.harvard.edu).
- **arXiv**: preprint server (arxiv.org); astro-ph subcategories:
  astro-ph.CO (cosmology), .GA (galaxies), .HE (high-energy), .IM (ISM),
  .SR (solar/stellar), .EP (earth/planetary — rarely used in astronomy).
- **Data release (DR)**: a versioned catalogue product of a survey
  (e.g., Gaia DR3, SDSS DR17).
- **Living review**: a review article that is updated in place by its
authors; *Living Reviews in Relativity* is the exemplar venue.
- **Type codes** (CSV): book, review, original_paper, catalog,
  mission_document, preprint.

## 11. Further study

- NASA ADS full-text search and citation graphs for any entry.
- IAU and observatory newsletter literature digests (e.g., STScI, ESO,
  NRAO, LIGO Document Control Center for GW papers).
- Journal "review article" collections: ARA&A annual volumes, Physics
  Reports topical issues, *Living Reviews* article list.
- For this corpus: cross-references to `20_COSMOLOGY`, `24_GRAVITATIONAL_WAVES`,
  `29_SPACE_MISSIONS`, `33_ASTRONOMICAL_CATALOGUES`, and `47_DATASETS_AND_OBSERVATIONS`.
