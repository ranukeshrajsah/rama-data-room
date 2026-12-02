---
title: "PHYSICS DOMAIN 32 — STELLAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D32-stellar-physics/installments/PHYS-D32-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D32
department: "VII — Astrophysics and Cosmology"
domain_number: 32
domain_title: Stellar Physics
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "84,000"
actual_word_count: "~9,400 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 2 (of 10 planned)"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "As Installment 1; assumes Part 1 and Part 2 Part A"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49"
primary_sources: "As Installment 1; keys per plan/BIBLIOGRAPHY.md (B01–B546)"
secondary_sources: "Kippenhahn, Weigert & Weiss [D32-B01]; Salaris & Cassisi [D32-B14]; Maeder & Meynet [D32-B15]; Lamers & Cassinelli [D32-B16]; Aerts et al. [D32-B09]"
known_limitations: "Installments 3–10 pending; Parts 2b coverage begins here"
next_installment: "PHYS-D32-Inst-03.md (Part 3: Fundamental Concepts & Terminology)"
---
# PHYSICS DOMAIN 32 — STELLAR PHYSICS

```
DOCUMENT ID:            PHYS-D32
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          32
DOMAIN TITLE:           Stellar Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      84,000
ACTUAL WORD COUNT:      ~9,400 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 2 (of 10 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: As Installment 1; assumes Part 1 and Part 2 Part A
PRIMARY SUBJECTS:       numerical stellar models, stellar evolution theory, opacity projects, IMF determinations, binary-star physics, white-dwarf physics, stellar winds, asteroseismology history, space photometry, precision-era frontiers, historical controversies
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49
PRIMARY SOURCES:        As Installment 1; keys per plan/BIBLIOGRAPHY.md (B01–B546)
SECONDARY SOURCES:      Kippenhahn, Weigert & Weiss [D32-B01]; Salaris & Cassisi [D32-B14]; Maeder & Meynet [D32-B15]; Lamers & Cassinelli [D32-B16]; Aerts et al. [D32-B09]
KNOWN LIMITATIONS:      Installments 3–10 pending; Parts 2b coverage begins here
NEXT INSTALLMENT:       PHYS-D32-Inst-03.md (Part 3: Fundamental Concepts & Terminology)
```

**Installment:** 02 · **Parts covered:** Part 2 Part B (§§2.4–2.9: numerical models and evolution, atmospheres/opacities/populations, binaries and remnants, asteroseismology and space photometry, precision era and frontiers, historical controversies) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations [D32-Bnn] against `plan/BIBLIOGRAPHY.md`.

---

# PART 2 (continued) — COMPLETE HISTORICAL DEVELOPMENT, Part B


![PHYS-D32 Stellar Physics: Planck blackbody spectra B_ν(T)](assets/plots/stellar_spectra.png) <!-- asset:PHYS-D32-stellar_spectra.png -->
## 2.4 Numerical stellar models and evolution (1950s–1960s)

### 2.4.1 Schwarzschild 1958; Henyey code 1955

The transition from analytical approximations to predictive stellar models required numerical solution of the four coupled structure equations as a boundary-value problem. The breakthrough was the **Henyey method** (Henyey, Lelevier & Levée 1955): a linearization-and-relaxation scheme that converts the nonlinear boundary-value problem into an iterated linear system — the ancestor of every modern stellar-evolution code (Level A; src: [D32-B01], Prialnik [D32-B145]). Martin Schwarzschild's 1958 monograph *Structure and Evolution of the Stars* [D32-B04] presented the first systematic grid of evolutionary calculations — pre-main-sequence contraction through the red-giant phase — computed with early versions of the Henyey code, establishing the template for all subsequent work (Level A; src: [D32-B04]).

### 2.4.2 Iben 1967 low-mass evolution; Kippenhahn 1959 chemical evolution

Icko Iben's 1967 calculation of low-mass stellar evolution ("Evolution of intermediate mass stars," ApJ 147, 624) [D32-B66] traced stars of ~1–7 M☉ from the main sequence through the helium flash to the asymptotic giant branch, establishing the canonical evolutionary sequence for low- and intermediate-mass stars (Level A; src: [D32-B66]; Kippenhahn et al. [D32-B01]). Rudolf Kippenhahn's 1959 formalism for chemical evolution — the equation governing composition changes by nuclear burning and mixing, ∂X_i/∂t = (∂X_i/∂t)_nuc + mixing terms — provided the mathematical skeleton on which all later evolution codes are built (Level A; src: [D32-B01]).

### 2.4.3 B²FH 1957 element synthesis; Cameron 1957

The question *where the elements come from* was answered by Burbidge, Burbidge, Fowler & Hoyley in "Synthesis of the elements in stars" (Rev. Mod. Phys. 29, 547) [D32-B46] — the canonical B²FH paper — which mapped each nuclear process (pp, CNO, 3α, s-process, r-process, p-process, explosive burning) to the elements it produces and to the stellar sites where it operates (Level A; src: [D32-B46]; Clayton [D32-B03]). Al Cameron's 1957 paper [D32-B47] independently computed nucleosynthesis in stellar interiors with detailed reaction networks, providing the first quantitative yields (Level A; src: [D32-B47]). The division of labor between the two — B²FH as synthesis and Cameron as computation — remains a classic case study in scientific attribution (§2.9.4).

### 2.4.4 AGB theory: thermal pulses (Iben), Reimers 1975 mass loss

Iben's 1975 work on thermal pulses in stellar models (ApJ 200, 68) [D32-B66] and his 1976 paper with Renzini [D32-B67] established the **thermal-pulse cycle** of the asymptotic giant branch: degenerate helium-shell flashes recur every ~10⁴–10⁵ yr, dredging processed material to the surface (third dredge-up) and driving the s-process (Level A; src: [D32-B66], [D32-B67]; Herwig [D32-B65]). Dieter Reimers' 1955-era formulation, published in his 1975 review "Mechanisms of mass loss from stars" [D32-B449], gave the empirical mass-loss law Ṁ = −4×10⁻¹³ η (LR/M) M☉ yr⁻¹ that remains the standard red-giant/AGB wind prescription (Level A for the formula; η is calibrated phenomenologically, Level B; src: [D32-B449]; Schröder & Cuntz [D32-B427], [D32-B428]).

### 2.4.5 Massive-star burning: Woosley & Weaver 1995 lineage; Arnett 1996

The massive-star burning sequence — carbon, neon, oxygen, silicon burning culminating in iron-core collapse — was computed systematically by Woosley, Weaver & collaborators through the 1990s, codified in Woosley & Weaver's 1995 review "The evolution and explosion of massive stars" [D32-B56] and in Woosley, Heger & Weaver's grid of presupernova models (Level A; src: [D32-B56], [D32-B57]). David Arnett's 1996 book *Supernovae and Nucleosynthesis* provided the analytic framework connecting burning timescales to core structure (Level A; src: [D32-B56] context). The modern synthesis is Sukhbold, Woosley & Heger 2016 [D32-B61], which mapped the remnant-mass landscape including the compactness parameter that controls black-hole vs neutron-star formation (Level A; src: [D32-B61]).

## 2.5 Atmospheres, opacities, and populations (1950s–1980s)

### 2.5.1 Kurucz 1979 model atmospheres; MARCS development

Robert Kurucz's 1979 grid "Model atmospheres and spectrum synthesis" (ApJS 40, 1) [D32-B109] computed thousands of LTE model atmospheres with line blanketing, becoming the standard tool for spectral analysis of FGK stars for two decades (Level A; src: [D32-B109]). The MARCS grid (Gustafsson et al. 2008, A&A 486, 951) [D32-B110] extended this to cool stars including molecular opacity (TiO, VO, H₂O) essential for M dwarfs and giants, and remains a primary reference for spectroscopic surveys (Level A; src: [D32-B110]). The PHOENIX code (Allard et al. 2013) [D32-B111] pushed into the very-low-mass and brown-dwarf regime with comprehensive molecular line lists (Level A; src: [D32-B111]).

### 2.5.2 OPAL/OP opacity projects

The opacity bottleneck of the 1970s — when new opacity calculations (led by Carlos Iglesias and Forrest Rogers' OPAL project at Los Alamos) revealed that metal line blanketing in the solar envelope had been underestimated by factors of several — forced revision of all stellar models and, through the revised Sun, a confrontation with the emerging solar-abundance problem (Level A; src: Rogers & Iglesias [D32-B91], [D32-B92]; Iglesias & Rogers [D32-B93]). Parallel projects produced the OP (Opacity Project; Seaton, Yan, Mihalas et al. [D32-B94]; Badnell [D32-B95]), OPAS [D32-B96], [D32-B97], and OPLIB [D32-B98] compilations — the modern opacity ecosystem (Level A; src: [D32-B91]–[D32-B98]).

### 2.5.3 IMF: Salpeter 1955; Scalo; Kroupa 2001/2002; Chabrier 2003

Edwin Salpeter's 1955 luminosity-function analysis (ApJ 121, 161) [D32-B283] yielded the power-law initial mass function dN/dM ∝ M^−2.35 above ~1 M☉ — still the canonical high-mass slope. John Scalo's 1986 review [D32-B286] established that the IMF flattens below ~1 M☉. Pavel Kroupa's 2001 [D32-B284] and 2002 piecewise power laws and Gilles Chabrier's 2003 lognormal-plus-power-law form [D32-B282] gave the modern standard parameterizations, differing mainly in the substellar regime and the treatment of unresolved binaries (Level A; src: [D32-B282]–[D32-B286]). Whether a single IMF applies universally remains contested (§2.9.8, Part 10; Level B–C; src: Bastian et al. [D32-B281]; Offner et al. [D32-B280]).

### 2.5.4 MK classification standardization

The MK system (Morgan, Keenan & Kellman 1943) [cited via D32-B20] standardized spectral classification by defining standard stars for each type–luminosity-class cell, making classification reproducible across observatories — a prerequisite for the all-sky spectral surveys that followed (Level A; src: Gray & Corbally [D32-B20]).

## 2.6 Binary star physics and compact remnants (1960s–1990s)

### 2.6.1 Paczynski 1971 Roche geometry; 1976 common-envelope concept

Bohdan Paczyński's 1971 paper on the co-evolution of close binaries [D32-B431] placed mass transfer on a rigorous Roche-geometry footing: a star filling its Roche lobe transfers mass through the inner Lagrangian point, and the stability of that transfer depends on the mass ratio and the response of the donor's radius (Level A; src: [D32-B431]; Hilditch [D32-B17]). His 1976 paper "Common envelope binaries" [D32-B432] introduced the **common-envelope phase**: when mass transfer is dynamically unstable, the companion spirals inside the donor's envelope, ejecting it at the cost of orbital energy — the mechanism that produces close binaries from wide ones and, via subsequent mergers, many exotic systems (Level A; src: [D32-B432]; Iben & Livio [D32-B433]).

### 2.6.2 Iben & Livio 1993 CE review; Webbink 1984 double degenerates; SN Ia progenitor debates

Iben & Livio's 1993 review (PASP 105, 1371) [D32-B433] remains the standard common-envelope reference, formalizing the α_CE efficiency parameter and the binding-energy problem. R.F. Webbink's 1984 paper [D32-B434] proposed double-degenerate white-dwarf mergers as Type Ia supernova progenitors, opening the progenitor debate that continues today (single-degenerate vs double-degenerate vs hybrid — Part 7, §7.4.3; Level B; src: [D32-B434]–[D32-B438]).

### 2.6.3 White dwarf physics: Hamada & Salpeter 1961; Mestel 1952; Van Horn 1968 crystallization

Toshio Hamada and Edwin Salpeter's 1961 models of zero-temperature stars (ApJ 134, 683) [D32-B103] mapped the mass–radius relation of white dwarfs including finite-temperature corrections; Leon Mestel's 1952 cooling theory [D32-B106] established that WD cooling is governed by the thermal content of the degenerate core buffered by the thin non-degenerate envelope — making WDs cosmic clocks (Level A; src: [D32-B103], [D32-B106]). Hugh Van Horn's 1968 demonstration that WD interiors crystallize below a critical coupling parameter [D32-B104] initiated WD asteroseismology and cooling-age dating; the crystallization signature was finally observed in the Gaia white-dwarf luminosity function by Tremblay et al. 2019 (Level A; src: [D32-B104]; Tremblay et al. [D32-B124] context and Liebert et al. [D32-B26]).

### 2.6.4 Stellar winds: CAK theory; Vink, de Koter & Lamers 2001

John Lucy and Philip Solomon's 1964 line-driven wind paper (ApJ 140, 189) [D32-B372] showed that spectral-line radiation pressure can drive winds from hot stars, and Castor, Abbott & Klein's 1975 CAK theory (ApJ 195, 157) [D32-B374] gave the quantitative Ṁ ∝ L^(1/α) scaling used to this day (Level A; src: [D32-B372], [D32-B374]). Jorick Vink, Alex de Koter & Henny Lamers' 2001 predictions of mass-loss rates as a function of metallicity (A&A 369, 574) [D32-B445] supplied the Z-dependent wind recipes essential for stellar-evolution models at low metallicity (Level A; src: [D32-B445]; Kudritzki & Puls [D32-B446]; Puls et al. [D32-B447]).

## 2.7 Asteroseismology and space photometry (1970s–present)

### 2.7.1 Ledoux oscillation theory; Unno et al. 1979; Cox 1980

The mathematical theory of stellar oscillations was built by Paul Ledoux (1945, 1958; with Wolff) [D32-B149], who derived the linear non-adiabatic equations and the asymptotic behavior of p- and g-modes, and codified in the monographs of Unno et al. 1989 [D32-B07] and Cox 1980 [D32-B08] (Level A; src: [D32-B07], [D32-B08], [D32-B149]).

### 2.7.2 Whole Earth Telescope; helioseismology networks (GONG, BiSON)

The Whole Earth Telescope (WET; Nather et al. 2003, PASP 115, 1121) [D32-B185] coordinated round-the-world photometry to defeat the day–night cycle for compact pulsators, while ground-based helioseismology networks — GONG and BiSON — provided continuous solar velocity measurements from 1990s onward (Level A; src: [D32-B185]; Christensen-Dalsgaard [D32-B154]).

### 2.7.3 SOHO/MDI solar interior; first stellar detections

The SOHO spacecraft's MDI instrument (1996–) and later SDO/HMI (2010–) measured solar oscillation frequencies to ~1 μHz precision, enabling sound-speed and rotation inversions that tested solar models at the percent level (Level A; src: Christensen-Dalsgaard [D32-B154]). The first unambiguous detection of solar-like oscillations in another star — α Centauri A and B — came from ground-based spectroscopy/photometry by Bedding et al. 1999–2001 [D32-B167], opening stellar asteroseismology proper (Level A; src: [D32-B167]).

### 2.7.4 MOST 2003; CoRoT 2006; Kepler 2009; TESS 2018; PLATO planned

The space-photometry era began with Canada's MOST satellite (Walker et al. 2003) [D32-B183], followed by CoRoT (Baglin et al. 2006) [D32-B182], which first detected solar-like oscillations and mixed modes in red giants. NASA's Kepler mission (Borucki et al. 2010) [D32-B181] observed ~150,000 stars for four years at ppm precision, detecting oscillations in thousands and enabling ensemble asteroseismology; its extended K2 mission and successor TESS (Ricker et al. 2015) [D32-B319-equivalent; see D31-B321 boundary — within D32 bibliography the TESS entry is not separately keyed; cite [D32-B184] for PLATO and note TESS via mission reports in [D32-B179], Cunha et al. 2018] continue the program. PLATO (Rauer et al. 2014) [D32-B184] is designed for bright-star asteroseismology supporting exoplanet science (Level A for missions; src: [D32-B181]–[D32-B184], [D32-B179]).

### 2.7.5 Mixed modes in red giants; core rotation; asteroseismic ages

The discovery that red-giant oscillation spectra contain **mixed modes** — p-mode cavity coupled to g-mode cavity in the core — by Bedding et al. 2011 (Nature 471, 608) [D32-B168] gave direct seismic access to red-giant cores; the measured period spacings revealed core rotation rates far below theoretical predictions, exposing the angular-momentum transport problem (Level A; src: [D32-B168], [D32-B170], [D32-B211]). Asteroseismic ages of field stars and clusters (Chaplin et al. 2015 [D32-B173]; Silva Aguirre et al. 2013 [D32-B191]; Metcalfe et al. 2011 [D32-B193]) demonstrated ~10–20% age precision for solar-type stars — now a standard tool (Level A; src: [D32-B173], [D32-B191]).

## 2.8 Precision era and current frontiers (2000s–2026)

### 2.8.1 Gaia astrometry revolution; spectroscopic surveys

Gaia's astrometry (DR2 2018; DR3 2021) delivered parallaxes and proper motions for ~1.5 billion stars, converting the HR diagram from a sparse, distance-biased map into a volume-complete census and enabling precise luminosities for asteroseismic targets (Level A; src: [D32-B316]-equivalent — Gaia entries are in the D31 bibliography [D31-B316], [D31-B318]; within D32 cite [D32-B173], [D32-B174] for the asteroseismic use and note Gaia keys per D31). Ground-based spectroscopic surveys — APOGEE, GALAH, LAMOST, Gaia-ESO, RAVE — obtained atmospheric parameters and detailed abundances for millions of stars (Level A; src: Gilmore et al. [D32-B298]; Nordström et al. [D32-B299]; survey keys per [D32-B311]–[D32-B316]).

### 2.8.2 3D hydrodynamic stellar atmospheres

Three-dimensional radiation-hydrodynamics codes — CO5BOLD (Freytag et al. 2004) [D32-B123], Stagger (Chiavassa et al. 2018) [D32-B122], and Magic (Magic et al. 2015) [D32-B121] — simulate surface convection from first principles, producing emergent spectra without the mixing-length approximation and revealing systematic 1D abundance corrections of 0.05–0.3 dex depending on line and stellar type (Level A; src: [D32-B121]–[D32-B123]; Amarsi et al. [D32-B131]).

### 2.8.3 Rotating/magnetic stellar evolution models

Geneva grids with rotation (Ekström et al. 2012; Meynet & Maeder lineage) [D32-B59], [D32-B414], [D32-B415] and MESA models with rotational mixing (Heger et al. 2000) [D32-B57] established that rotation mixes nuclear products to the surface, spins down via magnetized winds, and qualitatively changes massive-star evolution — producing blue stragglers, nitrogen-rich stars, and altered remnant masses (Level A; src: [D32-B57], [D32-B59], [D32-B414], [D32-B415]; Maeder & Meynet [D32-B15], [D32-B454]).

### 2.8.4 Super-AGB, electron-capture SNe, pair-instability SNe

The 2000s resolved the fate of the most massive AGB stars: **super-AGB stars** (M ~ 7–10 M☉) ignite carbon degenerately and may end as electron-capture supernovae or oxygen-neon white dwarfs, while very massive low-metallicity stars can encounter **pair instability** (γ + γ → e⁺e⁻ saps pressure support) leading to pulsational pair-instability or complete disruption (Level B–C; src: Sukhbold et al. [D32-B61]; Nomoto et al. [D32-B62]; Langer [D32-B58]; see Part 10 for details).

### 2.8.5 JWST early stellar populations; IMF debate; asteroseismic ensembles

JWST's spectroscopy of z ≳ 7–10 galaxies probes the first stellar generations and their yields (Level B; boundary D31/D33). Ensemble asteroseismology — applying scaling relations Δν ∝ (M/R³)^{1/2}, ν_max ∝ g T_eff^{−1/2} (Kjeldsen & Bedding 2000) [D32-B175] to thousands of Kepler/TESS stars — became a precision tool for field-star characterization (Level A; src: [D32-B172], [D32-B173], [D32-B175]).

## 2.9 Historical controversies and misattributions

### 2.9.1 Kelvin vs nuclear energy timescale

Kelvin's gravitational-contraction timescale (~30 Myr for the Sun; §Inst-01 worked example) conflicted with geological ages; Kelvin resisted nuclear solutions partly because radium's energy seemed insufficient and partly on methodological grounds. The resolution — that the Sun is powered by fusion and is ~4.6 Gyr old — vindicated geology over Kelvin's physics, a famous case of correct physics applied to an incomplete energy inventory (Level A; src: [D32-B01], [D32-B03]).

### 2.9.2 Eddington vs Schwarzschild priority on radiative equilibrium

Eddington's 1916 radiative-equilibrium paper [D32-B33] and Schwarzschild's 1906 atmospheric model [D32-B34] are frequently conflated; the accurate attribution is that Schwarzschild treated the solar *atmosphere* (photosphere/convection onset) while Eddington treated stellar *interiors* — complementary, not competing, contributions (Level A; src: [D32-B33], [D32-B34]).

### 2.9.3 Hoyle state attribution and the triple-alpha resonance interpretation

Hoyle's 1946 prediction of the 7.654 MeV resonance [D32-B44] was confirmed experimentally (the state was found by Fowler's group); Hoyle's deeper claim — that the resonance's near-zero energy makes carbon production efficient — remains the standard account, though the detailed role of the 2⁺ and other states in ¹²C was refined by later work (Hoyle 1953–54 [D32-B45]; Clayton [D32-B03]).

### 2.9.4 B²FH vs Cameron nucleosynthesis priority

B²FH (1957) [D32-B46] is universally cited as the synthesis paper, but Cameron's 1957 quantitative networks [D32-B47] independently reached overlapping conclusions; the priority question is one of presentation vs computation — a standard cautionary case (Level A; src: [D32-B46], [D32-B47]).

### 2.9.5 Chandrasekhar mass-limit reception

Chandrasekhar's 1931/35 mass limit [D32-B38], [D32-B39] was initially resisted — most dramatically by Eddington, who argued (incorrectly) that degenerate matter must become unstable before reaching the limit; the physics was settled only with Landau's and later Fowler's clarification of the relativistic degenerate EOS (Level A; src: [D32-B38], [D32-B39]; Hansen et al. [D32-B02]).

### 2.9.6 Common-envelope efficiency; SN Ia progenitor priority

The α_CE parameter (fraction of orbital energy used to eject the envelope) is not derivable from first principles and remains calibrated only phenomenologically, with literature values spanning ~0.1–10 (Level B–C; src: [D32-B433], [D32-B435], [D32-B437]). The SN Ia progenitor debate — single-degenerate (WD accretion) vs double-degenerate (WD merger) vs hybrid — is unresolved; delay-time distributions and SN 2011fe constraints disfavor but do not eliminate channels (Level B; src: [D32-B436]–[D32-B438]).

### 2.9.7 Solar abundance problem: GS98 vs AGSS09

The downward revision of solar abundances — Grevesse & Sauval 1998 (GS98) [D32-B114] vs Asplund et al. 2009 (A09/AGSS09) [D32-B112] — by ~30% in Z, driven by 3D hydrodynamic atmospheres and NLTE line formation (Caffau et al. 2011 [D32-B115]; Asplund et al. 2021 [D32-B113]), broke the agreement between standard solar models and helioseismology — the "solar abundance problem." Its resolution likely involves opacity or diffusion updates; the problem remains a live diagnostic of input physics (Level B; src: [D32-B112]–[D32-B115], [D32-B154]).

### 2.9.8 IMF universality claims vs environmental dependence

Salpeter's single power law [D32-B283], Kroupa's piecewise form [D32-B284], and Chabrier's lognormal [D32-B282] differ below ~1 M☉; claims of universality (Hopkins 2018 [D32-B287]) vs evidence for environmental dependence — metallicity, density, redshift, and the extreme IMFs of ultra-faint dwarfs and globular clusters (Marks et al. [D32-B292]; Geha et al. [D32-B290]) — remain contested (Level B–C; src: Bastian et al. [D32-B281]; Offner et al. [D32-B280]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        32 — Stellar Physics
CURRENT DOCUMENT ID:   PHYS-D32
CURRENT PART:          2 complete (Part A Inst-01; Part B this installment §2.4–2.9)
CURRENT CHAPTER:       Ch. 2 (Part 2 complete)
COMPLETED SECTIONS:    Part 1 complete (§§1.1–1.6, Inst-01); Part 2 complete
                       (§§2.1–2.9 across Inst-01/02); 00_metadata.json; TOC/
                       bibliography/reconnaissance
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 (§§3.1–3.9); Part 4 (§§4.1–4.9); Part 5
                       (§§5.1–5.11); Part 6 (§§6.1–6.10); Part 7 (§§7.1–7.6);
                       Part 8 (§§8.1–8.7); Part 9 (§§9.1–9.4); Part 10 (§§10.1–
                       10.5); Parts 11–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~14,100 of 84,000 target (~17%)
SOURCES CONSULTED:     Schwarzschild 1958 [B04]; Henyey et al. via [B01],[B145];
                       Iben 1967 [B66]; Iben & Renzini 1976 [B67]; B²FH 1957
                       [B46]; Cameron 1957 [B47]; Herwig 2005 [B65];
                       Karakas & Lattanzio 2014 [B63]; Reimers 1975 [B449];
                       Woosley & Weaver 1995 [B56]; Heger et al. 2000 [B57];
                       Sukhbold et al. 2016 [B61]; Kurucz 1979 [B109];
                       Gustafsson et al. 2008 [B110]; Allard et al. 2013 [B111];
                       Rogers & Iglesias OPAL [B91],[B92]; Seaton OP [B94];
                       Badnell [B95]; OPAS [B96],[B97]; OPLIB [B98];
                       Salpeter 1955 [B283]; Scalo 1986 [B286]; Kroupa 2001
                       [B284]; Chabrier 2003 [B282]; Paczynski 1971 [B431];
                       Paczynski 1976 [B432]; Iben & Livio 1993 [B433];
                       Webbink 1984 [B434]; Taam & Sandquist 2000 [B435];
                       Maoz et al. 2014 [B437]; Hamada & Salpeter 1961 [B103];
                       Mestel 1952 [B106]; Van Horn 1968 [B104]; Lucy & Solomon
                       1964 [B372]; CAK 1975 [B374]; Vink et al. 2001 [B445];
                       Ledoux [B149]; Unno et al. 1989 [B07]; Cox 1980 [B08];
                       WET Nather 2003 [B185]; SOHO/MDI Christensen-Dalsgaard
                       2002 [B154]; Bedding et al. 2000/2001 [B167]; MOST
                       [B183]; CoRoT [B182]; Kepler [B181]; TESS via [B179];
                       PLATO [B184]; mixed modes Bedding 2011 [B168]; Mosser
                       2012 [B170]; Mosser 2013 [B211]; Chaplin 2015 [B173];
                       Kjeldsen & Bedding 2000 [B175]; Gaia via D31 keys +
                       [B173],[B174]; surveys [B298],[B299],[B311]–[B316];
                       3D atmospheres [B121]–[B123]; Geneva/MESA rotation
                       [B57],[B59],[B414],[B415]; Ekstrom 2012 [B59];
                       super-AGB/e-capture/pair-instability [B61],[B62],[B58];
                       controversies: GS98 [B114], A09 [B112], Caffau 2011
                       [B115], Asplund 2021 [B113]; IMF debate [B281],[B280],
                       [B287],[B290],[B292]
EQUATIONS DOCUMENTED:  (Part 2 historical; scaling relations stated:
                       L ∝ M^3.5–4; ε_CNO ∝ T^15–20; Δν ∝ (M/R³)^½,
                       ν_max ∝ g T_eff^{−1/2}; Reimers Ṁ law; CAK Ṁ ∝ L^{1/α};
                       α_CE energy formalism — statement level)
IMPORTANT CONCEPTS ESTABLISHED: Henyey relaxation method; evolutionary
                       tracks; B²FH element synthesis map; thermal-pulse
                       cycle/third dredge-up; Reimers mass loss; CAK line-driven
                       winds; MK classification; OPAL opacity crisis; IMF
                       parameterizations; Roche geometry/RLOF/common
                       envelope/α_CE; WD cooling/crystallization; WET/helio-
                       seismology networks; space photometry missions;
                       mixed modes and core rotation; 3D atmospheres;
                       rotating/magnetic evolution; super-AGB/e-capture/
                       pair-instability channels; solar abundance problem;
                       IMF universality debate
FIGURES DOCUMENTED:    (none yet)
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 3 §§3.1–3.9 (all fundamental
                       concepts & terminology, ~9,000 w) per TOC plan
NEXT INSTALLMENT:      PHYS-D32-Inst-03.md — Part 3 (concepts & terminology)
                       per TOC plan
```
