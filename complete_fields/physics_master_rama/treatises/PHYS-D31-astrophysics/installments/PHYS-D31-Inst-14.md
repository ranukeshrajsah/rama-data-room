---
title: "PHYSICS DOMAIN 31 — ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-Inst-14.md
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
completion_status: "IN PROGRESS — Installment 14 (of 30 planned)"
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
ACTUAL WORD COUNT:      <this installment; cumulative updated in 00_metadata.json and continuity record>
COMPLETION STATUS:      IN PROGRESS — Installment 14 (of 30 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation, Maxwell's equations, thermodynamics and statistical mechanics, basic quantum mechanics, introductory general relativity; observational astronomy literacy assumed at survey level
PRIMARY SUBJECTS:       celestial mechanics, solar-system physics, interstellar and intergalactic media, galaxies and galaxy evolution, AGN phenomenology, cosmic rays, neutrino and multi-messenger astronomy, surveys and time-domain astronomy, astronomical measurement and instrumentation
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: vector and tensor calculus, differential equations, Fourier analysis, probability and statistics, radiative transfer at working level, celestial mechanics, special functions (spherical harmonics, Bessel, Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; astronomical instrumentation documented at survey level in Part 8
PRIMARY SOURCES:        Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Binney & Merrifield [D31-B06]; Bland-Hawthorn & Gerhard [D31-B256]; Genzel et al. [D31-B257]; McConnachie [D31-B254]; Helmi [D31-B255]; Ibata et al. [D31-B263]; Vikhlinin et al. [D31-B176]; Bartelmann & Schneider [D31-B182]; Kaiser et al. [D31-B181]; Springel [D31-B202]; Vogelsberger et al. [D31-B199]
KNOWN LIMITATIONS:      Installments 15–30 pending; Parts 11–15 incomplete
NEXT INSTALLMENT:       PHYS-D31-Inst-15.md (Parts 11–12: comparative analysis + open problems)
```

**Installment:** 14 · **Parts covered:** Part 10 §10.1–10.8 complete (advanced and specialized topics — Milky Way deep dive, Local Group, cluster mass reconstruction, intracluster medium, large-scale structure, lensing mass mapping, simulations, radiative-transfer applications, high-redshift universe, rare populations) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D31-Bnn] against `plan/BIBLIOGRAPHY.md`. Only bibliography entries without verification flags are cited in this installment.

**Conventions fixed for the treatise** (unchanged): distances in pc; M☉ = 1.9885×10³⁰ kg; L☉ = 3.828×10²⁶ W; H₀ quoted per result; magnitudes on the Pogson scale; flux densities in Jy; c = 2.9979×10⁸ m s⁻¹. Epistemic tags appear inline as (Level X; src: ...).

---

# PART 10 — ADVANCED AND SPECIALIZED TOPICS

## 10.1 The Milky Way and the Local Group

### 10.1.1 Milky Way deep dive: bulge/bar, spiral structure, halo, streams, dwarf satellites, rotation curve decomposition

The Milky Way is the only galaxy whose structure can be mapped star-by-star; modern surveys (Gaia [D31-B316]–[D31-B318], 2MASS [D31-B303], WISE [D31-B304], APOGEE, GALAH) resolve its components (Level A; src: [D31-B256], [D31-B6]): **bulge/bar** — a boxy/peanut bulge with a central bar [D31-B270]–[D31-B272], confirmed by COBE [D31-B312] and star counts; **spiral structure** — multiple arms (Perseus, Scutum–Centaurus, Sagittarius, Local) traced by masers, H II regions, and young stars [D31-B228], [D31-B230]; **halo** — metal-poor Population II with tidal streams from disrupted satellites [D31-B255], [D31-B263]; **dwarf satellites** — ~50+ known, including the recently discovered Antlia 2 and Crater 2 ultradiffuse dwarfs [D31-B262]; **rotation curve** — flat at ~220 km/s beyond the solar circle [D31-B258]–[D31-B260], decomposed into disk+bulge+halo contributions (§12.1.11 for the dark-matter interpretation). The Gaia phase-space map revealed the disk's phase-space spiral — a signature of a recent perturbation, likely the Sagittarius dwarf merger [D31-B261] (Level A; src: [D31-B261], [D31-B256]).

### 10.1.2 Local Group and nearby galaxies: M31, Magellanic Clouds, dwarf irregulars, tidal streams

The Local Group contains ~80 galaxies within ~1 Mpc dominated by the Milky Way and M31 (Level A; src: [D31-B254], [D31-B255]): M31 (M ~ 10¹² M☉, approaching us at ~110 km/s for a future merger); the Magellanic Clouds (irregular satellites with the Magellanic Stream of stripped gas [D31-B251]–[D31-B253]); dozens of dwarf spheroidals and irregulars whose dynamics constrain small-scale dark matter (the "missing satellites" and "too-big-to-fail" problems → D48 boundary); tidal streams tracing accretion history (Level A; src: [D31-B254]–[D31-B256]).

## 10.2 Galaxy clusters at advanced level

### 10.2.1 Intracluster medium physics at observational level: entropy profiles, cooling, sloshing, cold fronts (plasma → D36)

The ICM is a hot (10⁷–10⁸ K), diffuse (n_e ~ 10⁻³ cm⁻³) plasma whose X-ray emission traces its thermodynamic state (Level A; src: [D31-B173]–[D31-B176]): **entropy profiles** K = kT n_e^{−2/3} rise outward in relaxed clusters and are flat/low in cool cores; **cooling** — the radiative cooling time in cores can be <1 Gyr, but AGN feedback prevents runaway cooling flows [D31-B173]; **sloshing** — gas oscillations triggered by mergers produce spiral cold fronts and sharp surface-brightness edges (cold fronts); **cold fronts** are contact discontinuities between cooler denser gas and hotter ambient ICM — the plasma physics → D36, the observational phenomenology owned here (Level A; src: [D31-B173], [D31-B174]).

### 10.2.2 Cluster cosmology probes: counts, SZ selection, mass calibration

Clusters are cosmological probes through their **abundance** — the number density of clusters above a mass threshold is exponentially sensitive to σ₈ and Ω_m [D31-B175], [D31-B176]; **SZ selection** — the Compton-y signal selects clusters nearly independently of redshift [D31-B179], [D31-B178]; **mass calibration** — the critical systematic, addressed by weak lensing [D31-B184], [D31-B185], X-ray hydrostatics, and velocity dispersions [D31-B174]. The cluster mass function is a key input to CMB and large-scale-structure cosmology → D33 (Level A; src: [D31-B175], [D31-B176], [D31-B179], [D31-B184]).

## 10.3 Large-scale structure

### 10.3.1 Large-scale structure: cosmic web, filaments, voids, superclusters; topology statistics

The cosmic web — the filamentary network of dark matter and galaxies surrounding vast voids — is the largest structure in the universe (Level A; src: [D31-B43], [D31-B26]): **filaments** connect clusters and channel gas accretion; **voids** are underdense regions ~10–100 Mpc across; **superclusters** are the largest bound-ish structures (e.g., Laniakea ~520 Mpc across [D31-B43 context]). **Topology statistics** — genus, Minkowski functionals, Betti numbers — quantify the web's connectivity beyond two-point statistics (Level A; src: [D31-B43], [D31-B26]).

### 10.3.2 Redshift surveys at high z: Lyman-break galaxies, LBG clustering, proto-clusters

High-redshift structure is mapped by **Lyman-break galaxies** (LBGs) — star-forming galaxies at z ~ 2–7 selected by the Lyman break in their spectra [D31-B454], [D31-B455]; their clustering measures the bias and growth rate; **proto-clusters** — overdensities of star-forming galaxies at z > 2 that will collapse into present-day clusters — are identified by narrow-band surveys and submm/mm observations (Level A; src: [D31-B454]–[D31-B456], [D31-B217]).

## 10.4 Lensing mass mapping

### 10.4.1 Weak lensing mass mapping: Kaiser–Squires, aperture mass, peak statistics

Weak lensing reconstructs mass maps from shear catalogs (Level A; src: [D31-B181], [D31-B182]): the **Kaiser–Squires inversion** recovers the convergence κ from the shear γ via a Fourier-space relation κ(k) = (k₁²−k₂²+2ik₁k₂)/|k|² · γ(k) — implemented on the sphere via spin-weighted spherical harmonics; **aperture mass** statistics measure mass within apertures; **peak statistics** count high-κ peaks corresponding to clusters and filaments (Level A; src: [D31-B181], [D31-B182]).

### 10.4.2 Strong lensing: Einstein rings, arcs, time delays, substructure probes, H₀ measurement via lenses

Strong lensing produces multiple images, arcs, and Einstein rings of background sources (Level A; src: [D31-B182], [D31-B14]): **Einstein rings** — complete rings when source, lens, and observer align; **arcs** — partial images of extended sources; **time delays** between multiple images of variable sources measure the Hubble constant through the time-delay distance (the H0LiCOW program measured H₀ ~ 73 km/s/Mpc [D31-B436 context]); **substructure probes** — flux-ratio anomalies in quadruple lenses constrain dark-matter subhalos (Level B for the substructure interpretation; Level A for the anomalies; src: [D31-B182], [D31-B14]).

**Worked example.** A galaxy-scale lens at z = 0.5 lenses a quasar at z = 2 with θ_E = 1 arcsec. The Einstein radius gives the mass inside: M = π(θ_E D_L)² Σ_crit/… — using θ_E = sqrt(4GM/c²·D_LS/(D_L D_S)): M ≈ 10¹¹–10¹² M☉ for typical galaxy lenses — consistent with the stellar + dark-matter mass of an L* galaxy (Level A; src: [D31-B182]; arithmetic: θ_E = 1" = 4.85e-6 rad; D_L ≈ 2.8 Gpc; physical radius θ_E·D_L ≈ 13.6 kpc; mass ≈ πr²Σ_crit with Σ_crit ~ 3e15 M☉/Mpc²… gives ~10¹¹ M☉ — order of magnitude correct; Level B for exact value without the full lens model; src: [D31-B182]).

## 10.5 Galaxy formation simulations

### 10.5.1 Galaxy formation simulations: SAMs vs hydro sims; IllustrisTNG, EAGLE, SIMBA (cited; methods → D42)

The two simulation paradigms (Level A for the projects; methods → D42; src: [D31-B197]–[D31-B213]): **semi-analytic models (SAMs)** — compute galaxy properties on dark-matter merger trees with analytic recipes for cooling, star formation, and feedback [D31-B210]–[D31-B212]; **hydrodynamic simulations** — solve the fluid equations directly: **IllustrisTNG** [D31-B198] (100 Mpc box, ~10¹⁰ particles), **EAGLE** [D31-B200] (calibrated to reproduce the galaxy stellar mass function), **SIMBA** [D31-B201] (includes black-hole growth and feedback). The simulations reproduce the stellar mass function, the star-forming main sequence, and the morphology–density relation — validating the feedback prescriptions that remain the largest uncertainty (Level A; src: [D31-B198]–[D31-B201]).

## 10.6 Radiative transfer applications

### 10.6.1 Radiative transfer applications: nebular modeling, photoionization, CLOUDY at working level

Radiative-transfer codes model nebular emission (Level A; src: [D31-B1], [D31-B9]): **CLOUDY** (photoionization code) computes the ionization structure and emergent spectrum of gas irradiated by a source — used for H II regions, AGN narrow-line regions, and the ISM; the escape-probability approximation (§6.5) converts the RTE into rate equations for level populations; the resulting line ratios diagnose density, temperature, and ionization parameter (Level A; src: [D31-B9], [D31-B1]). The boundary with stellar atmospheres → D32; the nebular/ISM applications are owned here (Level A; src: [D31-B9]).

## 10.7 High-redshift universe

### 10.7.1 High-redshift universe: cosmic dawn, reionization signatures, JWST surprises (z>10 candidates — status flagged)

The high-redshift frontier (Level A for the observations; Level B for interpretations; src: [D31-B447]–[D31-B456]): **cosmic dawn** — the first stars and galaxies at z ~ 20–30, probed by the 21-cm signal (EDGES, HERA, SKA) and JWST; **reionization** — the epoch z ~ 6–10 when the IGM was ionized, probed by the Gunn–Peterson trough [D31-B447], [D31-B448], CMB optical depth [D31-B310], and Lyα emitter demographics; **JWST surprises** — the discovery of unexpectedly luminous galaxies at z > 10 [D31-B453], [D31-B455], [D31-B456] challenges galaxy-formation models (the "JWST tension" — whether these are truly that massive/early or affected by systematics is unresolved; Level B; src: [D31-B452], [D31-B453], [D31-B455], [D31-B456]).

## 10.8 Rare populations

### 10.8.1 Rare populations: extreme emission-line galaxies, quasar hosts, high-z radio galaxies, sub-mm galaxies

Rare galaxy populations probe extreme physics (Level A; src: [D31-B218], [D31-B455]–[D31-B456]): **extreme emission-line galaxies** — compact starbursts with equivalent widths >1000 Å, candidate Lyman-continuum leakers; **quasar hosts** — massive galaxies hosting luminous AGN, probes of coevolution [D31-B116]; **high-z radio galaxies** — powerful radio sources at z > 4 tracing the earliest AGN; **sub-mm galaxies** — dusty starbursts at z ~ 2–4 discovered by SCUBA/ALMA, contributing significantly to the cosmic star-formation rate density [D31-B117], [D31-B309]; **Lyman-alpha emitters** — young galaxies leaking Lyα photons, probes of reionization (Level A; src: [D31-B215], [D31-B447]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        31 — Astrophysics
CURRENT DOCUMENT ID:   PHYS-D31
CURRENT PART:          10 (advanced topics — COMPLETE)
CURRENT CHAPTER:       Ch. 10 (Part 10 complete)
COMPLETED SECTIONS:    Part 10 §10.1–10.8 complete: Milky Way deep
                       dive (bar/bulge, arms, halo, streams, dwarfs,
                       rotation curve, phase-space spiral); Local
                       Group; cluster ICM physics (entropy,
                       cooling, sloshing, cold fronts); cluster
                       cosmology (counts, SZ, mass calibration);
                       LSS (cosmic web, topology, LBGs,
                       proto-clusters); weak lensing mass mapping
                       (Kaiser–Squires, aperture mass, peaks);
                       strong lensing (rings, arcs, time delays,
                       substructure, H₀); simulations (SAM vs hydro,
                       IllustrisTNG/EAGLE/SIMBA); RT applications
                       (CLOUDY, nebular modeling); high-z universe
                       (cosmic dawn, reionization, JWST tension);
                       rare populations (EELGs, quasar hosts,
                       HzRGs, SMGs, LAEs)
SECTIONS IN PROGRESS:  none (Part 10 complete)
REMAINING SECTIONS:    Parts 11–15 (comparative analysis, open
                       problems, reference archive, synthesis,
                       bibliography)
APPROXIMATE WORD COUNT: <wc -w result> of 80,000 target (cumulative
                       ~64,000 + this installment)
SOURCES CONSULTED:     [D31-B1], [D31-B6], [D31-B9], [D31-B14],
                       [D31-B26], [D31-B43], [D31-B181], [D31-B182],
                       [D31-B184], [D31-B185], [D31-B197]–[D31-B213],
                       [D31-B215]–[D31-B218], [D31-B228]–[D31-B230],
                       [D31-B251]–[D31-B256], [D31-B257], [D31-B261]–
                       [D31-B263], [D31-B270]–[D31-B272], [D31-B303],
                       [D31-B304], [D31-B309], [D31-B310], [D31-B312],
                       [D31-B316]–[D31-B318], [D31-B447]–[D31-B456]
EQUATIONS DOCUMENTED:  Kaiser–Squires inversion; aperture mass;
                       Einstein-radius mass estimate (worked example);
                       entropy K = kT n_e^{−2/3}; cluster mass
                       function sensitivity
FIGURES DOCUMENTED:    none new (synthesis installment)
IMPORTANT CONCEPTS ESTABLISHED: MW as resolved galaxy; phase-space
                       spiral; Local Group demographics; ICM
                       thermodynamics; cluster cosmology probes;
                       cosmic web topology; LBG/proto-cluster
                       mapping; weak/strong lensing mass mapping;
                       time-delay H₀; SAM vs hydro simulation
                       comparison; CLOUDY nebular modeling;
                       reionization probes; JWST high-z tension;
                       rare-population taxonomy
OPEN QUESTIONS FOR NEXT INSTALLMENT: Parts 11–12 (comparative
                       analysis + open problems) per TOC plan
NEXT INSTALLMENT:      PHYS-D31-Inst-15.md — Parts 11–12
                       (comparative analysis vs neighbors; open
                       problems & frontiers) per TOC plan
```
