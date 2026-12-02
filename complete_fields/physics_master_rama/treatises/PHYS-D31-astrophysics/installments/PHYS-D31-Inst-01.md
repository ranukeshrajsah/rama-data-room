---
title: "PHYSICS DOMAIN 31 — ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-Inst-01.md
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
actual_word_count: "7,021 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 (of 30 planned)"
academic_level: "Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level"
related_domains: "PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49"
experimental_requirements: "None assumed; astronomical instrumentation documented at survey level in Part 8"
primary_sources: "Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md"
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
ACTUAL WORD COUNT:      7,021 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 (of 30 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation, Maxwell's equations, thermodynamics and statistical mechanics, basic quantum mechanics, introductory general relativity; observational astronomy literacy assumed at survey level
PRIMARY SUBJECTS:       celestial mechanics, solar-system physics, interstellar and intergalactic media, galaxies and galaxy evolution, AGN phenomenology, cosmic rays, neutrino and multi-messenger astronomy, surveys and time-domain astronomy, astronomical measurement and instrumentation
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: vector and tensor calculus, differential equations, Fourier analysis, probability and statistics, radiative transfer at working level, celestial mechanics, special functions (spherical harmonics, Bessel, Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; astronomical instrumentation documented at survey level in Part 8
PRIMARY SOURCES:        Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Karttunen et al. *Fundamental Astronomy* [D31-B12]; Roy & Clarke *Astronomy: Principles and Practice* [D31-B13]; Carroll & Ostlie *An Introduction to Modern Astrophysics* [D31-B14]; Lang *Astrophysical Formulae* [D31-B15]; Allen's *Astrophysical Quantities* [D31-B16]; Harwit *Cosmic Discovery* [D31-B18]; Chapman *A History of Astrophysics* [D31-B19]; Hoskin *Cambridge Concise History of Astronomy* [D31-B20]; Sullivan *Cosmic Noise* [D31-B21]
KNOWN LIMITATIONS:      Installments 2–30 pending; Parts 2–15 incomplete beyond the opening sections of Part 2
NEXT INSTALLMENT:       PHYS-D31-Inst-02.md (Part 1 §1.5–1.8 remainder + Part 2 §§2.1–2.3 continued: Copernican–Newtonian era into spectroscopy)
```

**Installment:** 01 · **Parts covered:** Part 1 complete (§§1.1–1.8), Part 2 §§2.1–2.3 (opening: antiquity through the birth of astrophysics as a spectral science) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D31-Bnn] against `plan/BIBLIOGRAPHY.md`.

**Conventions fixed for the treatise** (per plan/RECONNAISSANCE.md and TOC_AND_ALLOCATION.md): distances in parsecs (pc; 1 pc = 3.0857×10¹⁶ m ≈ 3.26 ly) with AU (1.49598×10¹¹ m) used inside the solar system; masses in solar masses M☉ = 1.9885×10³⁰ kg; luminosities in L☉ = 3.828×10²⁶ W; Hubble constant H₀ ≈ 70 km s⁻¹ Mpc⁻¹ quoted with its value per result when precision matters; magnitudes on the Pogson scale, m = −2.5 log₁₀ F + const, with AB vs Vega systems distinguished where relevant; flux densities in Jy (10⁻²⁶ W m⁻² Hz⁻¹); angles in arcsec/arcmin/degree with radians stated for equations; c = 2.9979×10⁸ m s⁻¹; G = 6.674×10⁻¹¹ m³ kg⁻¹ s⁻². Epistemic tags appear inline as (Level X; src: ...). Coordinate systems: equatorial (RA/Dec, J2000/ICRS), galactic, ecliptic introduced in Part 3. Event naming follows IAU conventions (SN YYYYletter, GRB YYMMDD, FRB yyyymmdd, AT names). Units: SI values are given wherever a dimensional check is performed, and every worked example carries an explicit unit audit.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D31 Astrophysics: Kepler orbit e=0.6, a=1.0 AU — vis-viva dynamics](assets/plots/kepler_orbit.png) <!-- asset:PHYS-D31-kepler_orbit.png -->
## 1.1 Formal definition and etymology

**Astrophysics** is the branch of physics that studies the objects, processes, and structure of the observable universe through the application of physical law to astronomical observation. Its etymology is transparent: *astron* (Greek ἄστρον, "star") and *physikos* (φυσικός, "of nature") — the physics of the stars and, by extension, of everything the telescope reaches (Level A; src: Karttunen et al. [D31-B12], Roy & Clarke [D31-B13]). The word entered scientific usage in the late nineteenth century, when spectroscopy, photography, and precision measurement converted astronomy from a geometric science of positions into an experimental science of radiation and matter (Level A; src: Chapman [D31-B19], Harwit [D31-B18]).

The distinction between **astronomy** and **astrophysics** is real but porous, and this treatise fixes it as follows. Astronomy is the broader observational and positional enterprise: it includes celestial mechanics as practiced for calendars, navigation, and ephemerides; astrometry; timekeeping; and the description of sky phenomena without necessarily reducing them to physical mechanism. Astrophysics is the reduction of astronomical observation to physical theory: the interpretation of starlight as blackbody and line radiation, of orbital motion as gravitation, of cosmic rays as particle physics, of galaxy images as gravitating gas and stars (Level A; src: [D31-B12], [D31-B13]). In modern practice the boundary is largely historical — professional astronomers do astrophysics, and amateur and navigational astronomy persist — but the conceptual boundary matters for the corpus because it determines what belongs to D31 and what belongs to neighboring domains.

Two structural features distinguish astrophysics from laboratory physics and define its methodological character throughout this treatise. First, **the experiment is not repeatable**: we cannot vary the mass of a galaxy, rerun a supernova, or place a star in a different gravitational field; we observe a single universe at a single epoch, and inference must proceed through models that connect observable quantities (photons, arrival times, particle energies) to unobservable parameters (Level A; src: Carroll & Ostlie [D31-B14]). Second, **the observational channel is fixed**: almost all information arrives as electromagnetic radiation (with the now-established additions of cosmic rays, neutrinos, and gravitational waves), filtered through a wavelength-dependent atmospheric and instrumental response, and subject to selection effects that bias every sample (Level A; src: [D31-B12], [D31-B14]). These two facts — a single realization and an indirect channel — are the sources of both the discipline's distinctive statistical methods (Part 4) and its characteristic systematic-error problems (Parts 8–9).

Astrophysics is also the most explicitly **multi-scale** branch of physics. Its domain spans roughly twenty orders of magnitude in length (from ~10⁶ m solar-system bodies to ~10²⁶ m cosmological distances) and thirty in density (from the intergalactic medium at ~10⁻²⁷ g cm⁻³ to neutron-star interiors at ~10¹⁵ g cm⁻³) (Level A; src: Allen's Astrophysical Quantities [D31-B16], Lang [D31-B15]). No single physical regime dominates; the same gravitational constant that binds asteroid orbits shapes galaxy rotation curves, and the same inverse-square law that dilutes sunlight governs the flux of the most distant quasar. This scale invariance of the governing laws is what makes a unified treatise possible, and what makes astrophysics a natural testing ground for physics itself (Level A; src: [D31-B14]).

## 1.2 Objects of study

The objects of astrophysics, ordered roughly from the near to the far and from the mundane to the extreme, are:

1. **Solar-system bodies** — the Sun, planets, dwarf planets, moons, asteroids, comets, meteoroids, and the small-body populations of the Kuiper belt and Oort cloud, studied as gravitating, radiating, and sometimes active bodies (Level A; src: [D31-B12], [D31-B13]).
2. **The Sun as a star** — its structure, activity, wind, and variability provide the nearest and best-resolved stellar laboratory, and its space-weather influence on Earth is treated at observational level with geophysical consequences deferred to D37 (Level A; src: [D31-B12]).
3. **Stars and stellar populations** — as *observed objects*: photometry, spectroscopy, variability, multiplicity, and populations in clusters and galaxies. Their interiors, evolution, and nucleosynthesis are deferred to D32 (Level A for observational content; boundary per plan/RECONNAISSANCE.md §3).
4. **Interstellar medium (ISM)** — the gas, dust, plasma, and magnetic fields between stars: neutral and ionized phases, molecular clouds, H II regions, supernova remnants, masers, and the 21-cm sky (Level A; src: Draine-adjacent treatments deferred to Part 7; [D31-B12], [D31-B13]).
5. **The intergalactic medium (IGM) and cosmic web** — the diffuse gas between galaxies, the Lyα forest, the warm-hot intergalactic medium, and the large-scale distribution of matter (Level A; src: [D31-B14], [D31-B13]).
6. **Galaxies and clusters** — morphology, structure, stellar and gas content, dynamics, star formation, quenching, mergers, groups and clusters with their intracluster medium (Level A; src: Binney & Merrifield-adjacent survey level; [D31-B12], [D31-B13]).
7. **Active galactic nuclei** — Seyfert galaxies, quasars, radio galaxies, blazars, LINERs: accretion-powered sources whose phenomenology is owned here, whose central-engine physics is deferred to D34 (Level B for unification schemes; src: Urry & Padovani [D31-B95]).
8. **Cosmic rays** — the charged-particle flux from ~GeV to >10²⁰ eV, its spectrum, composition, anisotropy, and detection (Level A; src: Gaisser et al. [D31-B17], Hess [D31-B90]).
9. **High-energy photons** — X-ray, γ-ray, and TeV astronomy: thermal and nonthermal sources, background radiation, telescope classes (Level A; src: Longair [D31-B03], Giacconi et al. [D31-B118]).
10. **Neutrinos** — solar, atmospheric, supernova, and astrophysical neutrinos detected by underground and under-ice observatories (Level A; src: [D31-B136]–[D31-B145]).
11. **Gravitational waves** — treated strictly as astronomical *sources and messengers* in the multi-messenger sense; detection physics, waveform modeling, and parameter estimation belong to D35 (Level A for the multi-messenger program; boundary per recon §3).
12. **Transients and variables** — supernovae, tidal disruption events, gamma-ray bursts, fast radio bursts, novae, flares, microlensing events, and the time-domain sky (Level A; src: [D31-B377]–[D31-B434]).
13. **Exoplanets and planetary systems** — detection methods, demographics, architectures, and atmospheric characterization (Level A; src: Mayor & Queloz [D31-B323], Kepler [D31-B319], TESS [D31-B321], JWST results [D31-B333]).

This list is deliberately inclusive of *messengers* as well as *objects*: modern astrophysics studies not only what is out there but through which channels information arrives, and Parts 7–8 of this treatise treat each messenger's detection physics at survey level.

## 1.3 Central questions

The central questions of astrophysics organize into six families, each corresponding to a program of measurement and theory developed in later parts:

- **How do cosmic objects work physically?** What are the mechanisms of stellar energy generation, of accretion onto compact objects, of jet launching, of particle acceleration to 10²⁰ eV, of maser emission, of supernova explosions? (Parts 6–7; theoretical foundations where stellar interiors → D32, black holes → D34, plasma → D36.)
- **How is the universe structured on all scales?** From asteroid belts through planetary systems, stellar clusters, galaxies, clusters of galaxies, to the cosmic web and its voids? (Parts 6, 7, 10.)
- **What are the energetics and the energy transport?** How does radiation carry energy through plasma, dust, and vacuum; how do magnetic fields, turbulence, and cosmic rays mediate it? (Parts 4, 5, 7.)
- **How did the universe and its contents evolve?** From planetary-system formation through star formation histories, galaxy assembly, and AGN activity to the present-day sky? (Parts 2, 7, 10.)
- **What are the fundamental parameters of the cosmic contents?** The Hubble constant, the dark-matter distribution on galactic scales, the baryon budget, the neutrino mass scale, the equation of state of dark energy — questions shared with cosmology (D33) but answered here through distance ladders, rotation curves, lensing, and cluster masses (Parts 9–10; boundary: model-level cosmology → D33).
- **What is the sky as a time-variable, multi-wavelength, multi-messenger system?** How do transient rates, survey selection functions, and alert networks convert the sky into a statistical dataset? (Parts 8–9.)

A worked illustration of why the first question is non-trivial: **the Sun's flux at Earth**. The Sun's luminosity is L☉ = 3.828×10²⁶ W [D31-B16] and the mean Earth–Sun distance is 1 AU = 1.496×10¹¹ m. The flux is F = L/(4πd²) = 3.828×10²⁶ / (4π × (1.496×10¹¹)²) = 3.828×10²⁶ / (2.812×10²³) ≈ 1.361×10³ W m⁻² — the solar constant, matching the measured ~1361 W m⁻² [D31-B16]. **Unit check:** W m⁻² = J s⁻¹ m⁻²; denominator m², so W/m² ✓. This elementary relation, the inverse-square law, is simultaneously (i) the reason we can detect galaxies at all, (ii) the origin of the distance modulus and all distance indicators of Part 5, and (iii) the reason surface brightness is conserved along the line of sight — a fact that makes surface-brightness dimming a clean cosmological probe (D33 boundary; Level A; src: [D31-B14]). The same equation evaluated for Sirius (L ≈ 25.4 L☉, d ≈ 2.64 pc) gives F ≈ 1.1×10⁻⁷ W m⁻², about 8×10⁻¹¹ of the solar flux — which is why the sky is dark at night and why photon counting, not energy flux, is the operative currency of optical astronomy (Level A; src: [D31-B16], [D31-B13]).

## 1.4 Scope boundaries

Astrophysics sits at the center of a ring of neighboring physics domains. The boundaries fixed in plan/RECONNAISSANCE.md §3 and BLUEPRINT §4 are:

The full boundary table is:

| Neighbor | Owns | D31 boundary |
|---|---|---|
| **D01 Classical Mechanics** | Newtonian Lagrangian/Hamiltonian mechanics, basic orbital mechanics as physics | D31 owns celestial mechanics *as applied to real systems*: perturbation theory, resonances, ephemerides, three-body problems at astronomical scale |
| **D16 Special Relativity** | Lorentz kinematics, relativistic dynamics | D31 uses SR for Doppler shifts, beaming, and cosmic-ray kinematics at working level; no SR foundations re-derived |
| **D17 General Relativity** | Field equations, spacetime geometry, relativistic solutions | D31 owns *observational* GR tests at cosmic scale (lensing, Shapiro delay, orbital precession) as astronomical measurements; derivations of GR belong to D17 |
| **D22 Particle Physics** | Standard Model, neutrino oscillations, accelerator physics | D31 owns neutrinos and cosmic rays *as astronomical messengers*; interaction theory → D22 |
| **D23 Nuclear Physics** | Nuclear structure, reaction theory | D31 owns nucleosynthesis *as observed* (SN yields, r-process evidence); reaction rates → D23 (with D32 for stellar context) |
| **D32 Stellar Physics** | Stellar structure, evolution, atmospheres, nucleosynthesis | D31 owns stars as observed objects and stellar populations phenomenologically; asteroseismology theory → D32 |
| **D33 Cosmology** | FLRW models, CMB, inflation, BBN, dark energy | D31 owns observational LSS, distance ladders, lensing as measurements; model-level cosmology → D33 |
| **D34 Black Hole Physics** | Horizons, singularities, accretion theory, jet MHD | D31 owns AGN/jet phenomenology and BH demographics as observed; engine physics → D34 |
| **D35 Gravitational Physics & GW** | GW detection, waveforms, parameter estimation, LISA/PTA science | D31 owns multi-messenger *coordination* and GW sources as astronomical objects; detector physics → D35 |
| **D36 Plasma Physics** | MHD, kinetic theory, reconnection | D31 uses plasma concepts at ISM/ICM/jet observational level |
| **D37 Geophysics** | Earth's interior, space weather Earth-impact | D31 owns solar physics as stellar physics and space weather at observational level only |
| **D41/D44/D45** | Detector physics, AMO experimental methods, accelerator physics | D31 owns astronomical instruments and surveys at the science level |
| **D42 Computational Physics** | Numerical methods, simulation techniques | D31 cites simulations (IllustrisTNG, EAGLE, SIMBA [D31-B199]–[D31-B201]) as evidence, not method |
| **D48 Dark Sector** | DM/DE candidate physics, modified gravity | D31 documents the observational evidence (rotation curves [D31-B163], lensing [D31-B186], cluster masses) and defers candidate physics |
| **D49 Nonlinear Dynamics** | Chaos, nonlinear systems theory | D31 treats chaotic orbital dynamics (restricted three-body, Kozai) at application level |

Two rulings deserve emphasis. **AGN unification** is a co-owned problem: D31 owns the observational taxonomy and orientation-dependent phenomenology (Level B; src: Urry & Padovani [D31-B95]), D34 owns the engine physics that would justify it. **"Dark matter"** is evidence here, hypothesis there: D31 presents rotation curves, lensing, and cluster dynamics as Level-A observations implying missing mass, but the particle interpretation is Level C/D and lives in D48 (Level B for missing mass, Level D for candidates; src: Rubin & Ford [D31-B163], Clowe et al. [D31-B186]).

## 1.5 Neighboring-field map

Figure 1.1 (described): a radial map placing astrophysics at the center with spokes to its principal neighbors. Left hemisphere (physics foundations): classical mechanics → celestial mechanics; electromagnetism → radiation processes; thermodynamics/stat mech → radiative transfer and ISM phases; quantum mechanics → atomic spectroscopy, atomic physics of plasmas; GR → lensing, dynamics, cosmological context. Right hemisphere (frontier physics): particle physics → cosmic rays and neutrinos; nuclear physics → nucleosynthesis; plasma physics → ISM/ICM; GW physics → multi-messenger. Bottom (methodology): computational physics → simulations; detector/AMO → instrumentation. Top (phenomena): cosmology → distance scale and LSS; stellar physics → stellar populations; BH physics → AGN engines. The figure's purpose is to display that astrophysics is the *consumer* of nearly every other domain's physics, applied under conditions no laboratory reproduces.

The practical consequence of this map is methodological: D31 is a **consumer domain**. It imports solved physics (Maxwell's equations, the Boltzmann equation, the Jeans equations, the Friedmann equations) and specializes it to astronomical boundary conditions — optically thin plasma, collisionless stellar systems, cosmological distances. The intellectual work of the discipline is therefore threefold: (i) identifying which physics applies under which conditions (e.g., LTE vs non-LTE line formation, collisional vs radiative equilibrium); (ii) developing the statistical machinery to extract parameters from biased, incomplete, single-realization data; and (iii) building and operating the instruments that define the observable sky. Parts 4–5 develop (i), Parts 8–9 develop (ii)–(iii), and Parts 6–7 develop the domain-specific synthesis.

## 1.6 Why astrophysics matters

Astrophysics matters for physics in three distinct ways that recur throughout the treatise:

1. **Cosmic laboratories.** The universe provides physical regimes inaccessible on Earth: magnetic fields up to 10¹⁵ G in magnetars, densities up to nuclear saturation in neutron stars, energies up to 10²⁰ eV in cosmic rays, time scales from milliseconds (pulsars) to gigayears (galaxy evolution), and gravitational fields from the solar system's weak field to near-horizon compact objects. Each regime tests the extrapolation of known physics — or reveals its breakdown, as the solar-neutrino deficit did for the Standard Model (resolved as neutrino oscillation; Level A; src: Bahcall & Davis [D31-B137], SNO [D31-B140], Super-K [D31-B141]).
2. **Cosmic history.** Astronomy is the only science that directly observes deep time: stellar populations encode galactic star-formation histories, the fossil record of nucleosynthesis encodes the history of element production, and the extragalactic sky at high redshift is a time machine — JWST now routinely observes galaxies within the first few hundred million years after the Big Bang (Level A; src: [D31-B333], Robertson & Ellis [D31-B217]). Astrophysics is therefore the empirical backbone of any cosmic history, including the parts owned by D33.
3. **Fundamental constants and precision tests.** Astronomical measurements provide the most precise tests of physical law at scale: the constancy of α and μ over cosmic time (quasar absorption systems), tests of GR through lensing and binary pulsars, Lorentz-invariance tests with UHECRs [D31-B92], and the most precise clock in nature (millisecond pulsars) [boundary: timing science → D35].

Beyond physics, astrophysics has produced transformative technology (CCDs, IR arrays, adaptive optics, TDI sensors — detailed in Part 9 §9.4), a uniquely effective public-science interface, and operational applications from satellite navigation (VLBI astrometry) to planetary defense (NEO surveys [D31-B339]–[D31-B342]).

## 1.7 Branches and subdisciplines

The internal structure of astrophysics is most cleanly organized by observational band and by physical scale:

- **Celestial mechanics and solar-system astronomy** — orbits, ephemerides, small bodies, planetary systems, dynamics (Parts 5, 7).
- **Stellar astronomy** — photometry, spectroscopy, variability, stellar populations (observational; structure/evolution → D32).
- **Interstellar and intergalactic medium** — gas, dust, plasmas, cosmic rays in situ.
- **Galactic astronomy** — the Milky Way's structure, dynamics, and populations.
- **Extragalactic astronomy** — galaxies, clusters, large-scale structure, distance scale.
- **High-energy astrophysics** — X-ray, γ-ray, TeV sources and backgrounds.
- **Particle astrophysics** — cosmic rays and neutrinos as messengers.
- **Time-domain astronomy** — transients, variables, surveys, alert networks.
- **Exoplanet science** — detection, demographics, atmospheres.
- **Astronomical instrumentation and surveys** — telescopes, detectors, archives, virtual observatories.

These branches are not isolated: the same object is routinely studied across bands and techniques (a supernova is simultaneously a stellar-explosion problem, a nucleosynthesis site, a cosmological probe, and a transient-survey discovery). The treatise's Part 7 is organized by object class precisely to preserve this multi-messenger unity, while Parts 8–9 treat the instrumental and survey infrastructure that makes it possible.

It is also worth stating what astrophysics is *not*, since the discipline's breadth invites confusion. It is not a catalog of objects — a field guide to the sky — though cataloging is its substrate. It is not applied astronomy in the navigational sense, though astrometry underpins the distance scale. And it is not merely observational: since the mid-twentieth century its deepest results come from the *interpretation* of observation through physical theory — the spectrum as a plasma diagnostic, the rotation curve as a gravitational measurement, the light curve as a hydrodynamic simulation's test. The object catalog is the laboratory bench; the physics is the experiment (Level A; src: [D31-B13], [D31-B14]).

## 1.8 Contemporary relevance

Astrophysics in the 2020s is defined by three concurrent revolutions, all documented in the historical survey of Part 2 and the facility survey of Part 8:

1. **The survey era** — all-sky or large-area surveys in every band: Gaia's billion-star astrometric census [D31-B316]–[D31-B318], SDSS/eBOSS spectroscopy [D31-B281]–[D31-B285], 2MASS/WISE infrared [D31-B303]–[D31-B305], GALEX UV [D31-B306], IRAS/Herschel far-IR [D31-B307]–[D31-B309], Planck CMB [D31-B310], and the coming Vera Rubin Observatory's Legacy Survey of Space and Time [D31-B291]–[D31-B292], Euclid [D31-B338], and Roman [D31-B336]. The limiting factor has shifted from photon collection to data analysis and systematics.
2. **The time-domain era** — high-cadence surveys (ZTF [D31-B300]–[D31-B302], ATLAS [D31-B295], ASAS-SN [D31-B296], Pan-STARRS [D31-B293]–[D31-B294], OGLE [D31-B298], PTF [D31-B299]) plus space missions (Kepler [D31-B319], TESS [D31-B321]) have made the variable sky a statistical dataset, with alert brokers (ANTARES/ALeRCE [D31-B527]) and follow-up networks as community infrastructure.
3. **The multi-messenger era** — established definitively by GW170817's kilonova AT2017gfo [D31-B397]–[D31-B401], the TXS 0506+056 neutrino–γ-ray association [D31-B145], NGC 1068 neutrino emission, and the SN1987A neutrino burst [D31-B138]–[D31-B139]. Astrophysics is now explicitly a multi-channel discipline: photons, neutrinos, cosmic rays, and gravitational waves from the same sources.

These revolutions make D31 simultaneously more important and more dependent on its neighbors: the science yield of Rubin/Euclid/Roman depends on cosmological interpretation (D33), the GW counterpart program depends on D35's detector physics, and the dark-matter evidence chain depends on D48's candidate landscape. The treatise is written at this interface.

---

# PART 2 — HISTORICAL DEVELOPMENT

*Part 2 covers §§2.1–2.13 per plan/TOC_AND_ALLOCATION.md. This installment opens it with §§2.1–2.3 (antiquity through the spectroscopic and distance-revolution era); §§2.4–2.13 continue in Installments 2–4.*

## 2.1 Antiquity: the first astronomy

### 2.1.1 Babylonian records, Greek astronomy, Aristarchus, Hipparchus, Ptolemy

Astronomy is the oldest science, predating physics as a discipline by millennia. Babylonian astronomers of the second millennium BCE maintained systematic observational records — eclipse predictions, planetary ephemerides, the Saros cycle — and developed the sexagesimal arithmetic that still structures our units of time and angle (Level A; src: Hoskin [D31-B20]). Their astronomy was predictive and computational but not physical: it described *where* bodies would be, not *why*.

Greek astronomy transformed prediction into geometry. Aristarchus of Samos (3rd century BCE) proposed a heliocentric system with the Earth rotating and revolving around the Sun — the first known heliocentric hypothesis — but it was rejected, plausibly because it predicted no stellar parallax (the nearest stars being too far for the precision of ancient instruments; the physical reasoning was sound, the technology inadequate) and because it conflicted with the prevailing physics of natural motion (Level B; src: Hoskin [D31-B20], Harwit [D31-B18]). Hipparchus (~190–120 BCE) compiled the first great star catalog (~850 stars with coordinates), discovered precession, and developed the geometric machinery — chords, epicycles, eccentrics — for predicting planetary positions; his *Commentary on Aratus* and lost star catalog survive through later quotation (Level A; src: [D31-B20]). Claudius Ptolemy's *Almagest* (~150 CE) synthesized this tradition into a complete geocentric mathematical system — deferents, epicycles, equants — that predicted planetary positions to within the accuracy of naked-eye observation and remained the standard for fourteen centuries (Level A; src: [D31-B20]).

The critical point for a physics treatise is what antiquity *lacked*: a physics. Celestial bodies moved on circles because circles were perfect; there was no concept of a force, no dynamics, no concept that the same laws govern sky and Earth. The Aristotelian dichotomy — perfect unchanging heavens vs corruptible Earth — was the explicit obstacle that the Scientific Revolution would dismantle. The legacy that matters for D31 is the *data*: the Babylonian records and Hipparchus's catalog were the empirical substrate on which Kepler and Newton would later build, and the discovery of precession was the first measured effect of Earth's rotation — an early case of astronomy measuring a physical fact about the planet (Level A; src: [D31-B18], [D31-B20]).

## 2.2 The Copernican–Newtonian synthesis

### 2.2.1 Copernicus 1543; Tycho 1570s–1601; Kepler 1609/1619; Galileo 1609–10

Nicolaus Copernicus's *De revolutionibus orbium coelestium* (1543) proposed a heliocentric arrangement in which Earth and planets orbit the Sun. Its immediate scientific merit was geometric: by placing the Sun near the center, Copernicus eliminated the need for the equant's violation of uniform circular motion and reduced the number of independent epicycles needed for planetary longitude predictions (Level A; src: [D31-B20], [D31-B18]). Its deeper consequence was conceptual: Earth became one planet among several, and the "center of the universe" migrated from a privileged point to a calculational convenience — the first step toward the cosmological principle that underlies modern astrophysics (Level B; src: [D31-B20]). Copernicus retained circular orbits and epicycles; the heliocentric geometry was right, the dynamics still missing.

Tycho Brahe (1546–1601) supplied the data that would break the circle. His Uraniborg observatory produced pre-telescopic positional measurements of unprecedented precision — roughly 1–2 arcminutes, an order of magnitude better than his predecessors — accumulated over two decades of systematic nightly observation (Level A; src: [D31-B20]). Tycho's own cosmology was geoheliocentric (Sun orbits Earth, planets orbit Sun), but his data were neutral: they recorded positions, not theories. When Kepler inherited them after Tycho's death in 1601, he had the most accurate planetary dataset in history and a conviction that the heliocentric arrangement was correct.

Johannes Kepler spent years trying to fit Tycho's Mars data to circular orbits and failed. The discrepancy — up to 8 arcminutes, far outside Tycho's error bars — forced him to abandon circles. In *Astronomia nova* (1609) he announced the first two laws: orbits are ellipses with the Sun at a focus, and the line from Sun to planet sweeps equal areas in equal times (Level A; src: [D31-B20], [D31-B18]). In *Harmonices Mundi* (1619) the third law: the square of the period is proportional to the cube of the semi-major axis, P² ∝ a³ — the first quantitative regularity in celestial motion, later derived from inverse-square gravitation (Level A; src: [D31-B20]). Kepler's laws are the first physical laws of astrophysics in the modern sense: precise, quantitative, predictive, and — as Newton would show — derivable from a single dynamical principle.

Galileo Galilei's telescopic observations (1609–10) supplied the empirical demolition of the Aristotelian dichotomy: the Moon's mountains and craters (a imperfect, Earth-like body), Jupiter's four moons (a center of motion other than Earth), the phases of Venus (impossible in the Ptolemaic system, natural in the Copernican), sunspots (the Sun itself imperfect and rotating), and the resolution of the Milky Way into stars (Level A; src: [D31-B20], [D31-B18]). His *Sidereus Nuncius* (1610) and *Dialogo* (1632) made the new astronomy public; his trial (1633) made the conflict with authority famous. For physics, Galileo's deeper contribution was the methodological one: he insisted that celestial and terrestrial phenomena obey the same mathematics — the pendulum's isochronism on Earth and the Moon's orbit in the sky are the same physics (Level B; src: [D31-B20]).

### 2.2.2 Newton *Principia* 1687; Halley's comet; Herschel Uranus 1781; Olbers' paradox

Isaac Newton's *Philosophiæ Naturalis Principia Mathematica* (1687) supplied the dynamics. The inverse-square law of gravitation, combined with the calculus he invented for the purpose, derives Kepler's three laws as consequences: ellipses are the bound orbits of a 1/r² force, equal areas follow from angular-momentum conservation, and P² ∝ a³ follows from dimensional analysis of G·M·P²/a³ = const (Level A; src: [D31-B20], Danby [D31-B24]). The *Principia* unified celestial and terrestrial mechanics into a single physics — the definitive resolution of the Aristotelian dichotomy — and its methods (the two-body problem, perturbation theory, lunar theory) remain the foundation of celestial mechanics developed in Part 5.

Edmond Halley's 1705 prediction that the comet of 1682 would return in 1758 — and its observed return — was the first dramatic public confirmation of Newtonian gravitation applied to a specific object (the return was posthumous to Halley but vindicated his physics; Level A; src: [D31-B20]). Eighteenth-century celestial mechanics flourished: Euler, Clairaut, d'Alembert, and Lagrange developed perturbation theory; Laplace's nebular hypothesis (1796) proposed that the solar system condensed from a rotating cloud — the first physical theory of planetary-system formation, speculative but prescient (Level B; src: [D31-B20]).

William Herschel transformed astronomy from positions to objects. His systematic sweeps with large telescopes (from 1781) discovered Uranus — the first planet found in recorded history — hundreds of double stars and star clusters, and cataloged thousands of "nebulae"; his 1785 model of the Milky Way as a flattened disk of stars (from star counts) was the first physical model of the Galaxy (Level A; src: [D31-B20], [D31-B18]). Herschel's nebulae would later be resolved into galaxies — the conceptual leap of the "island universe" hypothesis, argued by Kant (1755) and Wright (1750) but not proven until Hubble's Cepheid distance to Andromeda in 1923 (§2.4, pending).

Heinrich Olbers's paradox (formulated 1823, though noted earlier by Halley and de Chéseaux) asked why the night sky is dark if the universe is infinite, eternal, and uniformly filled with stars: every line of sight should terminate on a stellar surface, and the integrated starlight should make the sky as bright as a stellar surface (~10⁴–10⁵ K blackbody) (Level A; src: [D31-B20], [D31-B18]). The paradox was not resolved until the twentieth century — first by the finite age of the universe (light hasn't had time to arrive from beyond the horizon) and then fully by expansion (redshift dims distant light) and by the discrete nature of stars and galaxies — but its formulation was a profound early recognition that cosmological observation constrains cosmological theory. Olbers's paradox is the archetype of the "astronomy constrains physics" argument that runs through this treatise.

The Newtonian era thus established the framework astrophysics still uses: gravitation as the universal force, celestial mechanics as applied physics, the telescope as the defining instrument, and the discovery that the "fixed stars" are suns with their own physics — the direct ancestor of astrophysics proper.

Two further nineteenth-century developments complete the physical picture. **Stellar parallax aside**, the recognition that stars are physical bodies with measurable proper motions — first detected by Halley for Sirius and Arcturus in 1718, and systematized by Bessel, Argelander, and others through the nineteenth century — showed that the "fixed" stars move, and that their space motions could be measured and interpreted dynamically (Level A; src: [D31-B18], [D31-B20]). Proper motion plus radial velocity gives the full space velocity, the input to every dynamical study from Kapteyn's stellar streams to modern Galactic archaeology (Level A; src: [D31-B12]). And **photometry** — the quantitative measurement of brightness, standardized through the magnitude scale formalized by Pogson in 1856 (a difference of 5 magnitudes = a factor of 100 in flux) — provided the second axis of the HR diagram and the basis of all survey photometry (Level A; src: [D31-B13], [D31-B16]). The magnitude system's logarithmic compression of the enormous dynamic range of astronomical fluxes (from Sirius at m = −1.46 to the faintest detected sources at m ~ 30) is itself a case study in measurement design: linear flux scales are unusable over ten orders of magnitude, and the logarithmic scale is not a convenience but a necessity (Level A; src: [D31-B13]).

## 2.3 The birth of astrophysics: spectroscopy and distance

### 2.3.1 Spectroscopy: Fraunhofer 1814; Kirchhoff–Bunsen 1859; Huggins 1868; stellar classification

The decisive transformation of astronomy into astrophysics came through the spectrum. Joseph von Fraunhofer's 1814–17 mapping of the solar spectrum revealed hundreds of dark absorption lines — the Fraunhofer lines — whose origin was unknown but whose existence proved that starlight carries chemical information (Level A; src: Fraunhofer [D31-B29]). In 1859 Kirchhoff and Bunsen demonstrated that these lines are fingerprints of chemical elements: each element emits and absorbs at characteristic wavelengths, and the Sun's spectrum could be read as a chemical analysis of the Sun (Level A; src: Kirchhoff & Bunsen [D31-B28]). This was the founding insight of astrophysics: the spectrum is a spectrum in the physics sense — a measurable, interpretable signal carrying quantitative information about the source's composition, temperature, density, and motion.

William Huggins applied spectroscopy to the stars in the 1860s: stellar spectra showed the same absorption-line patterns as the Sun (stars are suns), and the Doppler shifts of lines in binary stars yielded the first stellar radial velocities — the first measurement of stellar motion through the spectrum (Level A; src: [D31-B20], [D31-B18]). The Doppler effect, first measured for light by Fizeau and applied astronomically by Huggins and Secchi, converted the spectrum into a velocity meter — the foundation of all astronomical kinematics (Level A; src: [D31-B18]).

The Harvard classification (Cannon, Pickering, 1880s–1920s) organized stellar spectra into the sequence O–B–A–F–G–K–M — originally an empirical temperature sequence, later understood physically as a sequence in effective temperature and atmospheric ionization state (Level A; src: [D31-B13], [D31-B14]). The Henry Draper Catalogue (nine volumes, ~225,000 stars) was the first great spectroscopic census — a template for the survey science of Part 9. The physics behind the sequence is itself a lesson in astrophysical methodology: the Harvard letters were assigned by the *appearance* of spectra (the relative strengths of hydrogen and metal lines), and only later — through Saha's ionization equation applied to stellar atmospheres (D32 boundary; statement level here) — was the sequence recognized as a temperature sequence, with the non-monotonic hydrogen-line strength along the sequence explained by ionization balance rather than composition (Level A; src: [D31-B14]). This pattern — phenomenological classification first, physical interpretation later — recurs throughout astrophysics (galaxy morphology, AGN types, supernova classes) and is a recurring theme of the misconception catalog in Part 3 §3.14.

Two further spectroscopic developments of the era deserve note. First, the **Balmer series** of hydrogen — the discrete set of absorption lines in the visible whose wavelengths obey the Rydberg formula — connected stellar spectra directly to atomic physics: the same quantum mechanics developed in the laboratory explained the lines of distant suns, the first large-scale verification of quantum theory (Level A; src: [D31-B28], [D31-B14]). Second, **photographic spectroscopy** (Huggins, Vogel, Secchi from the 1870s) replaced visual observation with permanent, measurable records — spectra could be compared quantitatively, archived, and searched — establishing the archive-driven, survey-based character of modern astrophysics (Level A; src: [D31-B19], [D31-B20]). By 1900 the spectrum was established as the primary diagnostic of astrophysics: it yields temperature (continuum shape and line ratios), composition (line strengths), velocity (Doppler shift), magnetic field (Zeeman splitting), rotation (line broadening), and — through polarization — magnetic geometry. Stellar spectroscopy thus converted astronomy's raw material (positions and brightnesses) into physical diagnostics (Level A; src: [D31-B14]).

### 2.3.2 Distance: Bessel/Henderson/Struve parallax 1838–39; Hertzsprung 1905; Russell 1913; Kapteyn

The second founding problem was distance. Until the nineteenth century, stellar distances were unknown — the "fixed stars" might be nearby or infinitely far. The solution was trigonometric parallax: as Earth orbits the Sun, a nearby star appears to shift against distant background stars by a tiny angle p; the distance is d = 1/p (with p in arcseconds giving d in parsecs, defined so that 1 AU subtends 1 arcsec at 1 pc) (Level A; src: [D31-B13], [D31-B14]). In 1838–39 three astronomers announced parallaxes almost simultaneously: Friedrich Bessel for 61 Cygni (p ≈ 0.31″, d ≈ 3.2 pc), Thomas Henderson for α Centauri (p ≈ 0.75″, d ≈ 1.3 pc), and Friedrich Struve for Vega (p ≈ 0.13″, d ≈ 7.7 pc — later revised) (Level A; src: [D31-B20], [D31-B18]). The parsec was defined to make this relation clean: 1 pc = 206265 AU ≈ 3.26 light-years.

Parallax immediately gave the first real stellar distances and, combined with apparent brightness, the first stellar luminosities — revealing that stars are suns like our own, at distances of light-years (Level A; src: [D31-B18]). Jacobus Kapteyn's "stellar universe" model (1906, published analysis 1922 [D31-B276]) used star counts and proper motions to map the Galaxy's structure — the first physical model of the Milky Way's size and shape, though limited by unrecognized interstellar extinction (Level B; src: [D31-B276], [D31-B20]).

Ejnar Hertzsprung (1905) and Henry Norris Russell (1913) independently plotted absolute magnitude (derived from parallax) against spectral type — the Hertzsprung–Russell diagram — revealing that stars are not a uniform sequence but divide into distinct populations: the main sequence, giants, and (as white dwarfs were identified by Adams and others in the 1910s) a faint degenerate class (Level A; src: [D31-B13], [D31-B14]). The HR diagram is the fundamental diagnostic of stellar astronomy — a two-dimensional projection of the stellar mass–luminosity–temperature–age space — and remains the organizing diagram for stellar populations throughout this treatise.

The distance program then exploded. Harlow Shapley's 1918 study of globular clusters — using the period–luminosity relation of Cepheid variables (discovered by Henrietta Leavitt in 1912) calibrated by parallax — placed the Galactic center ~15 kpc away in Sagittarius and the Sun far off-center, overthrowing the Kapteyn "small universe" (Level A; src: Shapley [D31-B275], [D31-B20]). Harlow Shapley's distances were systematically too large (he underestimated extinction and the cluster luminosities), but the qualitative result — a large Galaxy with an off-center Sun — was correct (Level A; src: [D31-B20]).

The decisive step was Edwin Hubble's 1923 identification of Cepheid variables in the Andromeda "nebula" (M31), giving it a distance of ~300 kpc — far beyond the Milky Way's edge — proving that the nebulae are external galaxies, "island universes," and transforming the nebulae into galaxies (Level A; src: [D31-B18], [D31-B20]). Hubble's distance used Leavitt's period–luminosity law calibrated by Shapley's (erroneous) zero point; Baade's 1952 resolution of M31's stellar populations showed that there are two Cepheid populations with different calibrations, doubling the distance to ~700 kpc and revising the whole extragalactic distance scale — the first major distance-scale revolution (Level A; src: Baade [D31-B278], [D31-B20]).

By 1930 the distance ladder existed in outline: parallax for nearby stars, Cepheid and RR Lyrae variables for Local Group galaxies, and (after Hubble & Humason 1929–31 [D31-B159]–[D31-B160]) redshift as the distance indicator for the expanding universe — whose interpretation as expansion belongs to D33, though its discovery is an astrophysical event documented in §2.4 (pending).

A worked example fixes the parallax-distance machinery: **61 Cygni**. Bessel measured p = 0.314″ (modern value 0.286″; Bessel's 1838 value 0.31″ is used here). Distance d = 1/p = 1/0.314 = 3.18 pc = 10.4 ly. **Unit check:** p in arcsec → d in pc by definition; converting, 3.18 pc × 3.086×10¹⁶ m/pc = 9.8×10¹⁶ m ✓. The distance modulus m − M = 5 log₁₀(d/10 pc) = 5 log₁₀(0.318) = 5 × (−0.497) = −2.49, so a star with apparent magnitude m = 5.2 has absolute magnitude M = m − (m−M) = 5.2 + 2.49 ≈ 7.7 — a K-dwarf, consistent with 61 Cygni's known spectral type (Level A; src: [D31-B13], [D31-B16]). The parallax method's limit is geometric: p ∝ 1/d, so ground-based precision (~0.01″) reaches ~100 pc, Hipparcos (~0.001″) reached ~1 kpc, and Gaia (~0.02 mas for bright stars [D31-B316]–[D31-B318]) reaches tens of kpc across the Galaxy — the boundary where statistical distance indicators (Cepheids, TRGB, SNe Ia) take over (Level A; src: [D31-B12], [D31-B316]).

**Figure 2.1 (schematic, described):** A two-panel figure illustrating the spectroscopic and distance revolutions. Panel A: a schematic stellar spectrum showing a smooth continuum with absorption lines labeled by element (Ca II H&K, Hα, Na D, Mg b) and a Doppler-shifted comparison spectrum, with annotations connecting line position → element identification, line depth → temperature/abundance, line shift → radial velocity. Panel B: the distance ladder as a vertical schematic — trigonometric parallax (Hipparcos/Gaia precision bars), Cepheid/RR Lyrae period–luminosity, tip of the red giant branch, surface brightness fluctuations, Tully–Fisher/Faber–Jackson, Type Ia supernovae — each rung labeled with its approximate reach in Mpc, showing the chain from 10⁻³ pc to cosmological distances. The figure's purpose is to display that all distance measurement in astrophysics is a chain of *calibrated standard candles and geometric methods*, each rung bootstrapped from the one below — the same logical structure as the cosmic distance ladder owned at cosmological level by D33.

The significance of §§2.3.1–2.3.2 for the treatise is foundational: spectroscopy made stars into physical objects (compositions, temperatures, velocities measurable), and parallax made them into located objects (distances, luminosities, energies measurable). Together they created astrophysics as a quantitative physics of the stars — the discipline this treatise systematizes.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        31 — Astrophysics
CURRENT DOCUMENT ID:   PHYS-D31
CURRENT PART:          2 (historical development, through §2.3.2)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2 opening)
COMPLETED SECTIONS:    Blueprint; D31 reconnaissance; TOC/allocation (80k, 30 installments);
                       bibliography (~130+ entries); 00_metadata.json;
                       Part 1 complete (§§1.1–1.8);
                       Part 2 §§2.1–2.3.2 (antiquity → Copernicus/Kepler/Galileo →
                       Newton/Herschel/Olbers → spectroscopy → distance/parallax)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.4–2.13 (~5,000 w remaining of 8,500); Parts 3–15
                       (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,021 of 80,000 target (~8.8%)
SOURCES CONSULTED:     Karttunen [B12]; Roy & Clarke [B13]; Carroll & Ostlie [B14];
                       Lang [B15]; Allen's [B16]; Harwit [B18]; Chapman [B19];
                       Hoskin [B20]; Sullivan [B21]; Murray & Dermott [B22];
                       Morbidelli [B23]; Danby [B24]; Fraunhofer [B29];
                       Kirchhoff–Bunsen [B28]; Shapley [B275]; Kapteyn [B276];
                       Baade [B278]; Hubble 1929 [B159]; Hubble–Humason [B160];
                       Hubble classification [B161]; Zwicky [B162];
                       Rubin & Ford [B163]; de Vaucouleurs [B164];
                       Freeman [B166]; Urry & Padovani [B95]; Clowe [B186];
                       solar neutrino papers [B136]–[B142]; IceCube [B143]–[B145];
                       TXS 0506+056 [B145]; GW170817 [B397]–[B401];
                       surveys [B281]–[B342]; FRB [B377]–[B396];
                       GRB [B404]–[B415]; TDE [B417]–[B421]; SNe Ia [B427]–[B434]
EQUATIONS DOCUMENTED:  F = L/(4πd²) with solar-constant check (1361 W/m²);
                       m − M = 5 log₁0(d/10 pc) with 61 Cygni check;
                       d(pc) = 1/p(arcsec) parallax relation; P² ∝ a³ (Kepler III,
                       statement level); inverse-square gravitation (statement level)
IMPORTANT CONCEPTS ESTABLISHED: astronomy vs astrophysics distinction;
                       single-realization and indirect-channel methodology;
                       multi-scale domain (10⁶–10²⁶ m); six families of central
                       questions; scope-boundary table vs 15 neighbors;
                       consumer-domain methodology; three contemporary revolutions
                       (survey/time-domain/multi-messenger); Babylonian→Greek
                       astronomy; Copernican revolution; Tycho's data; Kepler's
                       three laws; Galileo's telescopic demolition of the
                       Aristotelian dichotomy; Newton's Principia and the
                       unification of celestial/terrestrial mechanics; Halley's
                       comet; Herschel's nebulae and star counts; Olbers' paradox;
                       Fraunhofer lines; Kirchhoff–Bunsen spectral analysis;
                       Huggins stellar spectroscopy and Doppler velocities;
                       Harvard classification; trigonometric parallax and the
                       parsec; Kapteyn's stellar universe; Hertzsprung–Russell
                       diagram; Shapley's globular clusters; Hubble's Andromeda
                       Cepheids; Baade's population revision; distance ladder
                       concept
FIGURES DOCUMENTED:    Figure 1.1 — radial neighbor map of astrophysics;
                       Figure 2.1 — spectroscopy + distance-ladder schematic
OPEN QUESTIONS FOR NEXT INSTALLMENT: continue Part 2 §2.4 (galactic
                       structure: Shapley, Hubble 1923, Hubble classification,
                       Hubble–Humason) through §2.13 (multi-messenger era)
NEXT INSTALLMENT:      PHYS-D31-Inst-02.md — Part 2 §§2.4–2.7 (galactic distances,
                       extragalactic, radio opening, quasars) per TOC plan
```
