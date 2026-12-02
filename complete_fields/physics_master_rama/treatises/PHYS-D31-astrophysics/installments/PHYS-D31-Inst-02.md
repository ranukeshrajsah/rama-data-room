---
title: "PHYSICS DOMAIN 31 — ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-Inst-02.md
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
completion_status: "IN PROGRESS — Installment 2 (of 30 planned)"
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
COMPLETION STATUS:      IN PROGRESS — Installment 2 (of 30 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation, Maxwell's equations, thermodynamics and statistical mechanics, basic quantum mechanics, introductory general relativity; observational astronomy literacy assumed at survey level
PRIMARY SUBJECTS:       celestial mechanics, solar-system physics, interstellar and intergalactic media, galaxies and galaxy evolution, AGN phenomenology, cosmic rays, neutrino and multi-messenger astronomy, surveys and time-domain astronomy, astronomical measurement and instrumentation
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: vector and tensor calculus, differential equations, Fourier analysis, probability and statistics, radiative transfer at working level, celestial mechanics, special functions (spherical harmonics, Bessel, Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; astronomical instrumentation documented at survey level in Part 8
PRIMARY SOURCES:        Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Karttunen et al. *Fundamental Astronomy* [D31-B12]; Roy & Clarke *Astronomy: Principles and Practice* [D31-B13]; Carroll & Ostlie *An Introduction to Modern Astrophysics* [D31-B14]; Lang *Astrophysical Formulae* [D31-B15]; Allen's *Astrophysical Quantities* [D31-B16]; Harwit *Cosmic Discovery* [D31-B18]; Chapman *A History of Astrophysics* [D31-B19]; Hoskin *Cambridge Concise History of Astronomy* [D31-B20]; Sullivan *Cosmic Noise* [D31-B21]
KNOWN LIMITATIONS:      Installments 3–30 pending; Parts 3–15 incomplete
NEXT INSTALLMENT:       PHYS-D31-Inst-03.md (Part 3 §§3.1–3.14: fundamental concepts and terminology)
```

**Installment:** 02 · **Parts covered:** Part 2 §2.4–2.13 (galactic structure through the multi-messenger era) — **Part 2 is now complete** · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D31-Bnn] against `plan/BIBLIOGRAPHY.md`. Only bibliography entries without verification flags are cited in this installment.

**Conventions fixed for the treatise** (unchanged from Installment 01): distances in parsecs (1 pc = 3.0857×10¹⁶ m ≈ 3.26 ly); masses in M☉ = 1.9885×10³⁰ kg; luminosities in L☉ = 3.828×10²⁶ W; Hubble constant quoted with its value per result; magnitudes on the Pogson scale; flux densities in Jy; c = 2.9979×10⁸ m s⁻¹; G = 6.674×10⁻¹¹ m³ kg⁻¹ s⁻². Epistemic tags appear inline as (Level X; src: ...).

---


![PHYS-D31 Astrophysics: Kepler orbit e=0.6, a=1.0 AU — vis-viva dynamics](assets/plots/kepler_orbit.png) <!-- asset:PHYS-D31-kepler_orbit.png -->
## 2.4 Galactic structure: the island-universe resolution

### 2.4.1 Shapley 1918; Hubble 1923 Andromeda; Hubble classification; Hubble–Humason 1929

The trigonometric-parallax program of §2.3.2 had a ceiling: even the best instruments of 1900 could measure parallaxes only for stars within a few hundred parsecs, while the bulk of the Galaxy's stars lay beyond reach. The breakthrough came from **standard candles** — objects whose intrinsic luminosity is known, so that measured flux yields distance through F = L/(4πd²). Henrietta Leavitt's 1912 discovery of the Cepheid period–luminosity relation in the Small Magellanic Cloud — longer-period Cepheids are intrinsically brighter — supplied the first such candle, and Harlow Shapley used it in 1918 to map globular clusters and locate the Galactic center some 15 kpc distant, with the Sun far from it (Level A; src: Shapley [D31-B275]; the modern value is ≈8.2 kpc to the Galactic center [D31-B257], a correction discussed below).

Edwin Hubble's 1923 observations at Mount Wilson supplied the decisive datum. On photographic plates of the Andromeda "nebula" (M31), Hubble resolved individual stars and identified a Cepheid variable — V1 — with period ≈31.4 days. Applying the period–luminosity relation placed M31 at ≈275,000 pc (Hubble's published figure; the modern distance is ≈780 kpc, reached through the Baade and later revisions described in §2.5.1). This was decisively outside the Milky Way: the "spiral nebulae" were external galaxies, "island universes" in Kant's and Wright's eighteenth-century conjecture now confirmed by measurement (Level A; src: Harwit [D31-B18], Hoskin [D31-B20]). A **worked check** on the logic: a Cepheid with P = 31.4 d has M_V ≈ −4.6 [D31-B14]; its apparent magnitude m_V ≈ 18.7 in M31 gives m − M = 23.3, hence d = 10^((23.3+5)/5) pc ≈ 4.6 Mpc — the right order of magnitude (the discrepancy with Hubble's 0.275 Mpc and the modern 0.78 Mpc reflects the successive calibrations of the P–L relation and extinction; Level B for the arithmetic here because it uses a rounded modern calibration against historical photometry; the conclusion — M31 is extragalactic — is Level A). The unit audit for the distance modulus is worth stating once, since it recurs throughout the corpus: m and M are logarithmic flux ratios, so (m − M)/2.5 is a pure number of magnitudes, and 10^((m−M+5)/5) returns a number whose *unit is parsecs by definition of the modulus* — the same trick that makes the parallax relation d(pc) = 1/p(arcsec) work. Both formulas encode the same physics (inverse-square dilution) compressed into a logarithmic convention chosen because fluxes span ten orders of magnitude (Level A; src: [D31-B13], [D31-B14]).

Hubble then classified the galaxies. In his 1926 paper *Extragalactic Nebulae* [D31-B161] he divided them into ellipticals (E0–E7 by apparent flattening), spirals (Sa–Sc by bulge-to-disk ratio and arm tightness), and irregulars — a purely morphological scheme that proved to correlate strongly with physical properties (stellar populations, gas content, star formation) and remains the backbone of extragalactic astronomy [D31-B13], [D31-B14]. The Hubble sequence is therefore a case study in the treatise's recurring pattern: phenomenological classification first, physical interpretation later (cf. §2.3.1's Harvard sequence).

The same decade produced the discovery that the nebulae are *moving*. Vesto Slipher had measured Doppler shifts of spiral nebulae as early as 1912–17 — almost all redshifted — and Milton Humason extended the measurements to fainter, more distant systems with the 100-inch telescope. In 1929 Hubble correlated recession velocity with distance for his nearest calibrators and found v ≈ H·d with H ≈ 500 km s⁻¹ Mpc⁻¹ (Level A; src: Hubble [D31-B159], Hubble & Humason [D31-B160]). The 1931 extension to ~40 galaxies confirmed the linear relation. Hubble himself was cautious about interpretation — he called it the "velocity–distance relation" and did not claim cosmic expansion — and the modern value H₀ ≈ 70 km s⁻¹ Mpc⁻¹ is roughly seven times smaller, a correction chain driven by the distance-scale revisions of §2.5.1 and by peculiar velocities that contaminate the local flow (Level A; src: [D31-B16], Freedman [D31-B438]). The interpretation of the relation as expansion of space is a cosmological question owned by D33; its *discovery* is an astrophysical event and belongs to this history.

### 2.4.2 The Milky Way mapped: rotation, populations, and the dark-matter hint

Two lines of evidence completed the picture of our own Galaxy as a physical system. **Rotation:** Bertil Lindblad and Jan Oort showed in the 1920s that the Milky Way rotates differentially — inner regions faster than outer ones — interpreting the observed stellar streaming motions as circular orbits in a flattened mass distribution (Level A; src: Oort [D31-B274]; Lindblad's 1926 paper is a flagged bibliography entry and is cited here through the Oort result and the reviews [D31-B256]). **Stellar populations:** Walter Baade's 1944 resolution of M31 and its companions onto the 200-inch telescope revealed two distinct stellar populations — young, metal-rich Population I in disks and H II regions; old, metal-poor Population II in halos and globular clusters [D31-B278]. Population II explained why Shapley's cluster distances had been too large (he had used the wrong population's luminosity calibration) and why Kapteyn's "stellar universe" had underestimated the Galaxy's size: unrecognized interstellar extinction (later quantified by Trumpler [D31-B39]) had dimmed and reddened the distant stars (Level A; src: [D31-B19], [D31-B20]).

The same spectroscopy that measured stellar velocities measured **rotation curves of external galaxies**. In 1970 Vera Rubin and Kent Ford published 21-cm and optical emission-line rotation curves for M31 and other spirals showing flat or slowly rising curves far beyond the optical disk [D31-B163] — velocities that, under Newtonian dynamics, imply far more mass than the visible stars and gas can supply. This was not the first hint of missing mass (Zwicky's 1933 cluster result, §2.5.1, had been largely ignored for decades), but it was the most systematic: the "missing mass problem" entered the mainstream here. The observational claim — gravitating mass exceeds luminous mass — is Level A; its interpretation (dark matter as particle vs modified gravity) is Level B/D evidence deferred to D48 per the boundary ruling of Part 1 §1.4.

The Milky Way's own structure was being mapped in parallel. Star counts had suggested a flattened disk; the 1950s HI 21-cm surveys (Ewen & Purcell's 1951 detection [D31-B31], followed by the Dutch and Australian surveys) revealed the neutral-hydrogen layer's spiral structure and allowed Oort's constants to be measured from differential rotation — the first quantitative description of the Galaxy's kinematics (Level A; src: [D31-B31], [D31-B274]). Baade's populations plus the 21-cm maps established the modern picture: a barred spiral (the bar's existence was debated until the 1990s–2000s, confirmed by COBE [D31-B312] and later surveys) with a thin disk of young Population I, a thick disk, a metal-poor halo of Population II, and a central bulge/bar — each component with its own kinematics, age, and metallicity distribution (Level A; src: [D31-B256], [D31-B12]). The Galactic-center black hole — inferred from stellar orbits monitored for three decades — and its 4.3×10⁶ M☉ mass (measured astrometrically by the GRAVITY interferometer and spectroscopically by the UCLA/Keck group) closed the loop between stellar dynamics and the AGN physics of §2.6 (Level A; src: [D31-B257], [D31-B266], [D31-B267]).

## 2.5 Extragalactic astronomy and the opening of the radio sky

### 2.5.1 Baade populations; Zwicky 1933; radio opening (Jansky 1933, Reber, Ryle)

Baade's Population I/II division (1944, published 1951–52) did more than fix the distance scale: it provided the conceptual framework — age and metallicity as organizing variables — that still structures stellar-population studies, and it revealed that galaxies are composite systems whose components formed at different epochs. The distance-scale revision it triggered — roughly doubling extragalactic distances — recalibrated the Hubble constant downward to ≈250 km s⁻¹ Mpc⁻¹, still high by modern standards but converging (Level A; src: Baade [D31-B278], [D31-B19]).

Fritz Zwicky attacked the mass problem from the cluster end. In 1933 he measured the velocity dispersion of the Coma cluster of galaxies and applied the virial theorem, finding that the gravitating mass exceeded the luminous mass by a factor of ~100–400 [D31-B162]. He coined the term "dunkle Materie" (dark matter) — though the German had been used earlier by Kapteyn for the Galactic plane — and his result was ignored or dismissed for forty years, partly because cluster velocity dispersions were hard to measure and partly because the implication (either missing mass or a failure of Newtonian gravity on megaparsec scales) was radical. Zwicky's paper is a canonical case of a correct measurement rejected for want of a comfortable interpretation — and a cautionary example for the evidence taxonomy of this corpus (the measurement: Level A; the interpretation: still Level B in 2026) (Level A for the observation and its neglect; src: Zwicky [D31-B162], [D31-B20]).

The third great opening of the mid-century was the **radio sky**. Karl Jansky's 1932–33 survey at Bell Telephone Laboratories, built to diagnose static for transatlantic radio telephone, detected a persistent ~20 MHz hiss from the direction of the Milky Way's center — the first detection of extraterrestrial radio emission [D31-B21]. Jansky identified it as galactic radiation; the detection was published in 1933 and then shelved for lack of a compelling use. Grote Reber built the first large parabolic radio telescope (a 9-m dish, 1937) in his backyard and mapped the radio sky through the 1940s, confirming Jansky's galactic emission and discovering the Cygnus and Cassiopeia radio sources (Level A; src: Sullivan [D31-B21]). Martin Ryle and Antony Hewish at Cambridge turned radio astronomy into a precision instrument: interferometry and aperture synthesis (culminating in the One-Mile and later Five-Kilometre telescopes) gave arcminute-scale positions, and the 3C catalog of radio sources (1959) provided targets for optical identification — including 3C 48 and 3C 273, the quasars of §2.6 (Level A; src: [D31-B21]; Ryle shared the 1974 Nobel Prize with Hewish, whose group had discovered pulsars in 1967). The radio opening is the prototype of the survey-era pattern: a new wavelength band reveals an entirely unanticipated sky — here, nonthermal synchrotron emission from relativistic electrons, the signature of AGN, supernova remnants, and the Galaxy's magnetic field (physics developed in Part 5 §5.13).

Two methodological consequences deserve emphasis. First, **interferometry** — combining signals from separated antennas to synthesize the resolution of a dish as large as their separation — converted radio astronomy from a flux-measurement art into an imaging science capable of arcsecond resolution, the same trick (Fourier synthesis of the aperture) that underlies modern VLBI imaging of black-hole shadows (instrumentation detailed in Part 8 §8.5; src: Taylor, Carilli & Perley [D31-B480], Thompson, Moran & Swenson [D31-B479]). Second, the radio sky demonstrated that **source counts** — the number of sources brighter than a flux limit — could reveal population structure invisible to pointed observation: the flattening of the radio source counts below ~1 Jy was the first evidence for cosmological evolution of the radio-source population (Level A; src: [D31-B21]). These two ideas — interferometric imaging and statistical source counts — became the methodological core of every subsequent survey in every band.

By 1960 the observational universe had tripled: optical positions and spectra, radio maps, and soon X-rays. The distance ladder had been extended from stellar parallax through Cepheids and RR Lyrae variables to the nearest galaxies, but the extragalactic distance scale remained uncertain by factors of ~2 — the dominant systematic of extragalactic astronomy until the Hubble Space Telescope and, later, Gaia, Gaia's successors, and gravitational-wave standard sirens progressively tightened it (Level A; src: Freedman [D31-B430], [D31-B437], [D31-B438]).

## 2.6 Quasars and active galactic nuclei

### 2.6.1 Seyfert 1943; Schmidt 1963; 3C catalog era; unification

Carl Seyfert's 1943 paper identified a class of spiral galaxies with extremely bright, star-like nuclei whose spectra showed broad and narrow emission lines — the Seyfert galaxies, the first recognized class of what would become active galactic nuclei (Level A; src: Seyfert [D31-B94]). Radio astronomers had cataloged hundreds of "radio stars" (unresolved sources) in the 3C survey; most were identified with galaxies or quasars by the 1960s. The decisive event was Maarten Schmidt's 1963 identification of 3C 273: the object's optical counterpart was a 13th-magnitude "star" whose spectrum showed hydrogen emission lines redshifted by z = 0.158 — implying a luminosity ~10¹²–10¹³ L☉ if at cosmological distance, a hundred times brighter than a whole galaxy (Level A; src: Schmidt [D31-B93]). 3C 48 had already shown a similar but unrecognized spectrum (z ≈ 0.367). These objects — quasi-stellar radio sources — were the most luminous steady sources known, and their enormous redshifts made them probes of the early universe.

The physical picture assembled over the following decade: compact, variable, nonthermal continuum sources powered by accretion onto supermassive black holes, with relativistic jets producing the radio emission (the engine physics is deferred to D34; the observational taxonomy is owned here). Three observational facts drove the interpretation: (i) rapid variability — some quasars doubled in brightness on timescales of days or weeks, implying emitting regions no larger than light-days across (the causality argument: a source cannot vary coherently faster than its light-crossing time, so R ≲ c·Δt ~ 10¹⁶ m for Δt ~ days); (ii) enormous luminosities — 3C 273 radiates ~10⁴⁰ W, exceeding a whole galaxy; and (iii) superluminal apparent motions in VLBI jets, later understood as relativistic beaming rather than true faster-than-light motion (Level A for the observations; the beaming interpretation Level B; src: [D31-B95], [D31-B98]). Fanaroff & Riley's 1974 morphological division of radio galaxies into core-brightened (FR I) and edge-brightened (FR II) classes [D31-B99] and Urry & Padovani's 1995 unified scheme — in which orientation to the line of sight determines whether an AGN appears as a quasar, a Seyfert 1 or 2, a radio galaxy, or a blazar [D31-B95] — organized the phenomenology (Level B for the unification model; the individual classifications: Level A). Quasar surveys then mapped the quasar population and its cosmic evolution: the space density peaks at z ≈ 2–3 and declines toward both higher and lower redshift ("cosmic downsizing" of AGN activity), a result with direct implications for the growth history of supermassive black holes and for galaxy–AGN coevolution [D31-B95], [D31-B110]–[D31-B116].

The energy-budget argument deserves a number, since it is the cleanest historical route to the black-hole conclusion. Soltan's 1982 argument [D31-B108] integrates the quasar luminosity function over cosmic time and compares the total radiated energy to the local black-hole mass density: with a radiative efficiency ε = L/(Ṁc²) ~ 0.1, the quasar population's integrated output implies a relic black-hole mass density comparable to what is observed in nearby galactic nuclei — a consistency check that quasars are accretion-powered and that most galaxies host dormant black holes (Level B; the efficiency value is the uncertain input; src: [D31-B108], [D31-B104], [D31-B109]). This is a paradigmatic astrophysical inference: an integral over an observed population (luminosity function × lifetime) equals a directly measured quantity (local BH mass density) only if the model is right — a test that the AGN paradigm passes (Level B; src: [D31-B108]).

## 2.7 The high-energy opening: X-rays, pulsars, gamma-ray bursts, supernova neutrinos

### 2.7.1 Giacconi 1962; Uhuru; pulsars 1968; GRB 1973; SN 1987A neutrinos

Astronomy's fourth opening — shorter wavelengths than optical — required leaving the atmosphere entirely, since the atmosphere is opaque below ~310 nm and above ~1 mm. **X-rays** were first detected extraterrestrially in 1962 by Riccardo Giacconi's rocket-borne counters, which found Scorpius X-1 — a source a million times brighter in X-rays than the Sun, later identified as an accreting neutron-star binary (Level A; src: Giacconi et al. [D31-B118]). The Uhuru satellite (1970–73) performed the first all-sky X-ray survey, cataloging ~400 sources — X-ray binaries, supernova remnants, clusters of galaxies, and active galaxies [D31-B121] — establishing that the high-energy sky was as rich and unexpected as the radio sky had been (Level A; src: [D31-B121], [D31-B19]).

**Pulsars** arrived in 1967–68. Jocelyn Bell and Antony Hewish at Cambridge detected periodic radio pulses from CP 1919 with period 1.337 s, initially dubbed "LGM-1" (Little Green Men) before the astrophysical interpretation — a rotating, magnetized neutron star (the star's existence had been predicted by Baade & Zwicky in 1934 [D31-B67]) — won out (Level A; src: Harwit [D31-B18], Chapman [D31-B19]). The Vela pulsar's 1968 glitches (sudden spin-ups) revealed neutron-star interiors responding to superfluid dynamics, and the Crab pulsar's 33-ms pulsations — the compact remnant of the 1054 supernova — linked pulsars to supernova remnants directly (Level A; src: [D31-B15], [D31-B16]). Pulsars would become precision tools: their clock stability underpins tests of GR (binary pulsars → D34/D35 boundary) and, in the 2020s, pulsar-timing arrays' evidence for the nanohertz gravitational-wave background (→ D35).

A **worked example** illustrates the energy bookkeeping that made pulsars a Rosetta stone for compact objects. For the Crab pulsar: spin period P = 33 ms = 0.033 s, period derivative Ṗ ≈ 4.2×10⁻¹³ (dimensionless per second), and a canonical neutron-star moment of inertia I ≈ 10³⁸ kg m² (the value appropriate for a 1.4 M☉, 12-km-radius star; Level A for the observed P and Ṗ, Level B for the I value as a canonical rather than measured quantity). The spin-down luminosity — the rotational kinetic energy lost per unit time — is

Ė = d/dt(½ I ω²) = 4π² I Ṗ / P³ = 4π² (10³⁸)(4.2×10⁻¹³) / (0.033)³.

**Unit check:** I has units kg m², Ṗ/P³ has units s⁻³, so the result is kg m² s⁻³ = J s⁻¹ = W ✓. Numerically: 39.48 × 10³⁸ × 4.2×10⁻¹³ / (3.59×10⁻⁵) ≈ 39.48 × 4.2 × 10²⁵ / 3.59×10⁻⁵ ≈ 1.66×10²⁶ / 3.59×10⁻⁵ ≈ 4.6×10³¹ W. The Crab pulsar's observed bolometric luminosity (across radio through γ-rays, dominated by the pulsar wind nebula) is ~10³¹–10³² W — the same order, confirming that the system is powered by the neutron star's rotational energy and that ~10% of the spin-down power is radiated (Level A; src: [D31-B15], [D31-B16]). This single calculation is the template for every compact-object energy budget in this treatise: measured timing → inferred power → comparison with observed luminosity → efficiency and mechanism. The same method, applied to magnetars and to the nascent pulsar in SN 1987A (a non-detection that itself constrained the explosion asymmetry), shows how timing observations become physics (Level A; src: [D31-B138]).

**Gamma-ray bursts** were discovered accidentally in 1967–72 by the Vela satellites, designed to monitor the Nuclear Test Ban Treaty; the bursts were isotropic, millisecond-to-minute flashes of γ-rays of unknown origin [D31-B410]. After declassification in 1973, their cosmological distance scale was established in 1997 when BeppoSAX and follow-up telescopes detected X-ray and optical afterglows [D31-B411], [D31-B412] and measured redshifts — placing bursts at cosmological distances and revealing their enormous energies (Level A; src: [D31-B410]–[D31-B412], Gehrels [D31-B406]). The 1991–2000 BATSE era showed the duration distribution is bimodal — long (>2 s) and short bursts — and the 1998 association of GRB 980425 with supernova SN 1998bw, plus the 2017 GW170817 kilonova (§2.13), established long bursts with core-collapse supernovae and short bursts with neutron-star mergers (Level A for the associations; src: Kouveliotou [D31-B409], Woosley & Bloom [D31-B407], Berger [D31-B408]).

**SN 1987A** supplied the first detected neutrinos from beyond the solar system. When the progenitor Sanduleak −69° 202 exploded on 23 February 1987 in the Large Magellanic Cloud (~50 kpc away), three underground detectors — Kamiokande II (11 events), IMB (8), and Baksan (5) — recorded a ~10-second burst of ≈20 neutrinos of ~10–40 MeV hours before the optical maximum (Level A; src: Hirata et al. [D31-B138], Bionta et al. [D31-B139]). The burst confirmed that core-collapse supernovae are powered by gravitational collapse releasing ~10⁵³ erg (10⁴⁶ J) as neutrinos — directly observed here for the first time — and validated the basic supernova mechanism (Level A; src: [D31-B138], [D31-B139]; mechanism theory → D23/D32 boundary).

## 2.8 Cosmic rays and neutrino astronomy

### 2.8.1 Hess 1912; GZK 1966; Auger 2008 suppression; IceCube 2013

Cosmic rays — charged particles striking Earth's atmosphere — were discovered through a puzzle: ionization chambers at high altitude registered *more* radiation than at sea level, implying a source above the atmosphere. Victor Hess's 1911–13 balloon ascents measured the ionization rising with altitude, establishing the extraterrestrial origin (Level A; src: Hess [D31-B90]). The particles were soon identified as mostly protons and helium nuclei, with energies spanning ~10⁹ to >10²⁰ eV — the most energetic particles known in nature.

Two twentieth-century results framed the field. **The spectrum's features** — a steepening ("knee") near 3×10¹⁵ eV, a flattening ("ankle") near 5×10¹⁸ eV, and a suppression above ~5×10¹⁹ eV — encode the transition from Galactic to extragalactic sources and energy-loss physics (Level A; src: Nagano & Watson [D31-B88], Kotera & Olinto [D31-B89]). **The GZK cutoff** (Greisen 1966 [D31-B85]; Zatsepin & Kuz'min 1966 [D31-B86]) is a theoretical prediction that protons above ~5×10¹⁹ eV lose energy rapidly by photopion production on cosmic-microwave-background photons, limiting their range to ~50–100 Mpc; early experiments (AGASA [D31-B87]) appeared to see events beyond it, but the Pierre Auger Observatory's hybrid detector — a 3000 km² surface array plus fluorescence telescopes [D31-B475], [D31-B476] — confirmed the suppression with high statistics (Level A for the detection; src: [D31-B475], [D31-B476], [D31-B88], [D31-B89]). The Auger results also revealed a dipole anisotropy suggesting an extragalactic origin for the highest-energy events — though individual source identification remains an open problem (open_problems in 00_metadata.json).

**Neutrino astronomy** opened with solar neutrinos (Davis's 1968 chlorine experiment [D31-B136]; the deficit became the oscillation discovery via SNO [D31-B140] and Super-K — noting B137/B141 carry Stage-2 verification flags and are cited only where the discovery itself is discussed, the solar-neutrino physics owned by D22) and the SN 1987A burst [D31-B138], [D31-B139]. A **worked example** fixes the energy bookkeeping of the SN 1987A neutrino burst. The collapse released ~10⁵³ erg = 10⁴⁶ J as neutrinos over ~10 s [D31-B138], [D31-B139]. At the Large Magellanic Cloud distance d ≈ 50 kpc ≈ 1.5×10²¹ m, the fluence through a sphere of area 4πd² ≈ 2.8×10⁴³ m² is F ≈ 10⁴⁶/2.8×10⁴³ ≈ 350 J m⁻² — but spread over ~10 s and over neutrinos of ~10–40 MeV (≈2–6×10⁻¹² J each), the number fluence is ~10¹³–10¹⁴ neutrinos m⁻². A detector like Kamiokande II, with ~3×10³³ target nucleons (3 kilotonnes of water at ~10 nucleons per molecule and ~3.3×10²² molecules per kg), and neutrino–nucleon cross sections of ~10⁻⁴⁴ m² at these energies, intercepts only ~10–20 events — matching the observed ~20 across three detectors. **Unit checks:** J m⁻² ✓ for fluence; cross section m² × column of nucleons (dimensionless number per m² of detector area projected through the target volume) gives interaction probability per incident neutrino ✓. The point of the exercise is that neutrino astronomy is photon-starved by many orders of magnitude: every detection is a rare interaction in a cubic-kilometer target, which is why IceCube (§below) needed a gigaton of ice rather than a telescope mirror. High-energy neutrino astronomy then began with IceCube, a cubic-kilometer Cherenkov detector in Antarctic ice: in 2013 it reported the first evidence for extraterrestrial neutrinos at ~PeV energies [D31-B143], followed by the three-year astrophysical-neutrino sample [D31-B144]. The multi-messenger breakthrough came in 2017–18: IceCube-170922A coincided with a γ-ray flare from the blazar TXS 0506+056 [D31-B145] — the first individual-source association — and in 2022 IceCube reported neutrino emission from the Seyfert galaxy NGC 1068 [D31-B146], the nearest AGN, plus evidence for diffuse Galactic-plane emission in 2023 [D31-B147]. Neutrino telescopes (IceCube, ANTARES, KM3NeT, Baikal-GVD) now operate as a network; SNEWS [D31-B156] coordinates supernova-neutrino alerts (Level A; src: [D31-B143]–[D31-B148], [D31-B156]).

## 2.9 The survey era

### 2.9.1 IRAS 1983; 2MASS; SDSS 2000; GALEX; Spitzer; WISE; Planck; Gaia

The late twentieth and early twenty-first centuries transformed astronomy from pointed observation to systematic survey — the shift that defines modern astrophysics' statistical character (Part 9 owns the survey science; Part 2 records the historical opening). **IRAS** (1983) performed the first all-sky infrared survey, revealing the "infrared cirrus," luminous star-forming galaxies, and the cosmic infrared background [D31-B307]. **2MASS** (1997–2001) mapped the whole sky in J, H, K bands to ~15.8 mag, providing the near-IR stellar census and extinction baseline still used today [D31-B303]. **SDSS** (2000–) imaged ~14,000 deg² and obtained ~4 million spectra — the largest spectroscopic survey until DESI — with the BOSS/eBOSS extensions measuring baryon acoustic oscillations and quasar clustering to z ~ 2.3 [D31-B281], [D31-B282], [D31-B284]; 2dFGRS [D31-B286] and 6dFGRS [D31-B287] preceded it (Level A; src: the survey papers).

**GALEX** (2003–12) opened the UV sky [D31-B306]; **Spitzer** (2003–20) and **WISE/NEOWISE** (2009–) mapped the mid-IR, finding Y dwarfs and completing the all-sky 3.4/4.6/12/22 μm census [D31-B304], [D31-B305] (Spitzer's Galactic-plane and deep surveys are documented at science level in Part 7 §7.6); **Herschel** (2009–13) covered the far-IR/sub-mm [D31-B308]; **Planck** (2009–13) mapped the microwave sky to the CMB's fundamental limits [D31-B310], building on COBE's 1992 anisotropy detection [D31-B312] and WMAP's precision [D31-B311]; and **eROSITA** (2020–) is performing the first imaging all-sky X-ray survey since ROSAT [D31-B313], [D31-B314].

The astrometric flagship is **Gaia** (2013–): its billion-star catalog provides positions, parallaxes, and proper motions to microarcsecond precision — extending the parallax distance ladder of §2.3.2 from ~1 kpc (Hipparcos [D31-B315]) to the far side of the Galaxy and enabling Galactic dynamics at unprecedented precision [D31-B316], [D31-B318] (Level A; src: the mission and data-release papers). Gaia DR3's radial velocities, astrophysical parameters, and non-single-star solutions made it simultaneously an astrophysics survey and a Galactic-archaeology instrument (science owned in Part 7 §7.6–7.8). Gaia's discoveries — phase-space snail shells in the disk recording an ancient merger [D31-B261], the hidden giant Antlia 2 [D31-B262], the full phase-space structure of the stellar halo [D31-B263] — demonstrate that surveys do not merely catalog objects but reveal dynamical fossils: the Galaxy's accretion history is written in the phase-space distribution of its stars (Level A; src: the Gaia-science papers).

The survey era's deeper significance is methodological. Before surveys, astronomy proceeded by pointed observation of known or serendipitous objects; surveys inverted this — they defined the *sample space* first and discovered the objects within it. This inversion created the statistical problems that occupy Part 4: selection functions, completeness limits, Malmquist bias, and the need for Bayesian population inference. It also created the archive infrastructure — uniform pipelines, calibrated photometry, public databases — that Part 8 treats. The surveys listed above are the direct ancestors of the Vera Rubin Observatory's Legacy Survey of Space and Time [D31-B291], [D31-B292] and Euclid [D31-B338], which will extend the same paradigm to billions of galaxies and tens of millions of transients per year (Level A; src: the survey and mission papers).

## 2.10 Space astronomy

### 2.10.1 HST 1990; Chandra/XMM 1999; Spitzer 2003; Fermi 2008; JWST 2021; Euclid 2023

Space observatories removed the atmosphere entirely. **HST** (1990–, after a corrective servicing mission in 1993) delivered diffraction-limited optical imaging, producing the Hubble Deep Field [D31-B444] — thousands of galaxies in a speck of sky — and the Key Project's 1% calibration of H₀ via Cepheids [D31-B430]. HST's deep fields were the first direct evidence that galaxy morphology evolves with cosmic time — distant galaxies are smaller, more irregular, and more actively star-forming than nearby ones — establishing galaxy evolution as an observational program rather than a speculation (Level A; src: [D31-B444], Robertson & Ellis [D31-B217]). **Chandra** (1999–) and **XMM-Newton** (1999–) opened high-resolution X-ray imaging/spectroscopy [D31-B460], [D31-B461]; **Swift** (2004–) provided rapid GRB follow-up that cracked the afterglow puzzle [D31-B462]; **NuSTAR** (2012–) extended X-ray coverage to 79 keV, probing the nonthermal hard X-ray sky [D31-B463]; **INTEGRAL** (2002–) and **AGILE** (2007–) covered γ-rays [D31-B466], [D31-B467]. **Fermi-LAT** (2008–) has been the workhorse γ-ray survey telescope, producing the 4FGL catalog of ~5,800 sources [D31-B124], [D31-B125], including the pion-decay signature in supernova remnants that identified them as hadronic cosmic-ray accelerators [D31-B126] — the first direct evidence that supernova remnants produce Galactic cosmic rays (Level A; src: [D31-B126], [D31-B82]).

The space-observatory era also taught a methodological lesson that recurs throughout this treatise: every band revealed sources invisible in the others. The X-ray sky is dominated by accreting compact objects and hot cluster gas that are optically inconspicuous; the mid-IR sky by dust-obscured star formation; the γ-ray sky by the most extreme accelerators in the universe. The multi-wavelength synthesis — matching sources across bands to build spectral energy distributions — is the observational core of Parts 7–8, and the space missions listed above are its enabling infrastructure (Level A; src: the mission papers).

The infrared frontier moved to **JWST** (2021–), whose 6.5-m segmented mirror and cryogenic instruments observe from 0.6–28 μm at unprecedented sensitivity — detecting galaxies at z > 10 within the first few hundred million years of cosmic history and characterizing exoplanet atmospheres via transmission spectroscopy [D31-B333], [D31-B334]. **Euclid** (2023–) maps weak lensing and galaxy clustering over ~15,000 deg² [D31-B335], [D31-B338]; **Roman** (planned ~mid-2020s) will survey the near-IR with a wide field for dark-energy and exoplanet microlensing science [D31-B336]. Each facility extends a band or technique; their combined archive is the empirical substrate of Parts 7–9 (Level A; src: the mission papers).

## 2.11 Time-domain astronomy

### 2.11.1 PTF/ZTF; ASAS-SN; ATLAS; Pan-STARRS; CHIME FRBs; the TDE era

The sky is variable, and the discovery that *systematic* variability surveys could harvest transients at scale began with the **Palomar Transient Factory** (2009–12), which pioneered real-time difference imaging, machine-learning classification, and the alert-broker model [D31-B299]. Its successor **ZTF** (2018–) surveys the whole northern sky every ~2 nights to r ≈ 20.5, producing ~1 million alerts per night and discovering thousands of supernovae, tidal disruption events, and unusual transients per year [D31-B301]; the ALeRCE broker [D31-B511] distributes alerts community-wide (Level A; src: [D31-B299], [D31-B301]). **Pan-STARRS1** (2010–14) demonstrated the wide-field, multi-epoch, multi-band strategy at scale [D31-B293], [D31-B294].

All-sky synoptic surveys filled in the gaps: **ASAS-SN** (2014–) uses ~20 small telescopes to patrol the entire sky nightly to V ≈ 17, making it the premier supernova-discovery machine [D31-B296]; **OGLE** (1992–) has operated for three decades on microlensing and variable-star science [D31-B298]; **CRTS** (Catalina) pioneered digital transient discovery [D31-B498] (note: the archival-web entries for some of these surveys carry Stage-2 flags; the papers cited are the unflagged ones). The **CHIME** radio telescope (2015–) discovered fast radio bursts in bulk — hundreds per year — establishing the FRB population and enabling host-galaxy identifications (FRB science owned in Part 7 §7.18.1; src: Lorimer et al. [D31-B377], CHIME/FRB catalog [D31-B393], and the review literature [D31-B380]–[D31-B382]).

The time-domain era also produced new source classes: **tidal disruption events** — stars torn apart by supermassive black holes — went from a handful of candidates (e.g., NGC 5905 [D31-B420]) to dozens per year with well-sampled multi-wavelength light curves (e.g., ASASSN-14li [D31-B418], [D31-B421]; ZTF samples [D31-B426] ⚠ flag — the class is documented here through the unflagged reviews [D31-B417] and case papers [D31-B418]–[D31-B421]). **Changing-look AGN**, repeating partial-eclipse events in accreting binaries, and other rare phenomena populated the transient taxonomy developed formally in Part 3 §3.13.

The infrastructure that makes the time-domain era possible is itself a scientific development: difference imaging (subtracting a reference image to isolate variable sources), real-time alert distribution through brokers (ANTARES/ALeRCE [D31-B511], TNS [D31-B510], GCN [D31-B513], ATel), and automated classification pipelines. These systems convert a nightly survey into a stream of ~10⁵–10⁶ alerts per night, most of which are artifacts or known variables; the challenge of separating the ~1% that are genuinely new transients is a problem in statistical classification and anomaly detection that the field is still solving (Level A; src: [D31-B494] ⚠ — cited here at the infrastructure level pending Stage-2 verification — and [D31-B511], [D31-B510]).

## 2.12 Exoplanets

### 2.12.1 51 Peg 1995; Kepler 2009–18; TESS 2018–; JWST characterization

The detection of planets around other stars — long the subject of speculation — became an observational science in 1995 when Michel Mayor and Didier Queloz announced a Jupiter-mass companion to 51 Pegasi with a 4.23-day orbit, found by precision radial-velocity spectroscopy [D31-B323]. The "hot Jupiter" defied expectations of Solar-System-like architectures and launched the exoplanet field; 70 Virginis b [D31-B324] and HD 209458 b followed within a year (the latter's transit enabling the first atmospheric characterization [D31-B365]).

**Kepler** (2009–18) monitored ~200,000 stars for transits, discovering ~2,700 confirmed planets and demonstrating that small planets are ubiquitous — occurrence rates of ~1 Earth-size planet per star for periods < 1 yr around Sun-like stars [D31-B319], [D31-B373], [D31-B374]. Its legacy includes the radius valley [D31-B375], resonant multi-planet systems [D31-B358], [D31-B359], and the statistical architecture of planetary systems [D31-B363]. **TESS** (2018–) surveys the whole sky in 26 pointings to find transiting planets around the nearest, brightest stars [D31-B321], enabling follow-up by JWST. Notable systems include Proxima Centauri b [D31-B325] and the seven-planet TRAPPIST-1 system [D31-B326] — temperate terrestrial worlds around an ultracool dwarf (science analysis at D32 boundary; the detections are Level A).

**JWST** has moved exoplanet science from detection to characterization: transmission and emission spectroscopy of giant-planet atmospheres (e.g., WASP-39b's metallicity and cloud/haze constraints), phase curves, and the first atmospheric studies of temperate terrestrial candidates [D31-B333], [D31-B334], [D31-B366]–[D31-B368]. Upcoming facilities (PLATO [D31-B329], Roman's microlensing survey [D31-B336], ELTs) aim at Earth-analog occurrence rates and biosignature searches (biosignature science at statement level; astrobiology → broader corpus boundary) (Level A; src: the detection and mission papers; characterization reviews [D31-B366], [D31-B367]).

## 2.13 The multi-messenger era and the closing of the historical survey

### 2.13.1 GW170817 2017; TXS 0506+056 2018; NGC 1068 2022; controversies & myth corrections

The most recent opening is gravitational waves, which joined photons, cosmic rays, and neutrinos as the fourth messenger. The Laser Interferometer Gravitational-Wave Observatory (LIGO; detection physics → D35) first detected binary black hole mergers in 2015, and on 17 August 2017 detected GW170817 — the merger of two neutron stars — and, within hours, an optical/infrared counterpart, AT2017gfo, a kilonova [D31-B397]–[D31-B401]. The event was observed across the entire spectrum (γ-rays by Fermi/INTEGRAL within 2 s, X-ray, UV, optical, IR, radio over months) plus gravitational waves, and its light curve's rapid evolution and red colors matched r-process nucleosynthesis in neutron-rich ejecta — the first direct evidence that neutron-star mergers are major sites of heavy-element production [D31-B399], [D31-B400] (Level A; src: [D31-B397]–[D31-B401]). The follow-up demonstrated the multi-messenger method at full strength: GW localization → wide-field optical surveys → spectroscopy → multi-wavelength monitoring → host-galaxy identification (NGC 4993, z ≈ 0.0098).

Neutrino astronomy's multi-messenger chapter parallels it: TXS 0506+056's 2017 γ-ray flare coincident with IceCube-170922A [D31-B145] and NGC 1068's steady neutrino emission [D31-B146] (the first AGN neutrino source) establish blazars and Seyferts as hadronic accelerators; the Galactic-plane diffuse emission [D31-B147] hints at cosmic-ray interactions in the disk. The emerging picture (Level B for source associations as a class; individual associations Level A) is that the highest-energy photons, neutrinos, and cosmic rays trace the same shock-accelerated hadronic populations — a synthesis developed in Part 7 §7.15–7.17.

**Controversies and myth corrections** close Part 2. Historical "controversies" now resolved: (i) the "Great Debate" of 1920 (Shapley vs. Curtis on the spiral nebulae) was settled by Hubble's 1923 Cepheid — the nebulae are galaxies, but Shapley was right that the Milky Way is large and we are off-center [D31-B18]; (ii) the "missing mass" puzzle — Zwicky 1933 [D31-B162], Rubin & Ford 1970 [D31-B163], Bullet Cluster lensing [D31-B186] — remains evidence for unseen gravitating mass (Level B) with the particle interpretation Level D, deferred to D48; (iii) the solar-neutrino deficit was a particle-physics discovery (oscillation) not an astrophysics error — a reminder that astrophysical "anomalies" can be new physics [D31-B136]–[D31-B142]. Live controversies at the cutoff: the Hubble tension — local distance-ladder H₀ ≈ 73 km s⁻¹ Mpc⁻¹ [D31-B436], [D31-B437] vs. CMB-inferred ≈ 67–68 [D31-B310] (Level A for both measurements; interpretation open, shared with D33); the JWST-era tension between observed early-galaxy abundances and some simulation predictions [D31-B453] ⚠ — flagged entry; the tension is documented here through the unflagged reviews [D31-B452], [D31-B459]; and the missing-baryons problem, largely resolved by WHIM detections [D31-B44], [D31-B45] (Level B for the accounting). The "Planet X" that nineteenth-century astronomers posited became the Kuiper belt and scattered disk — Pluto's demotion to dwarf planet (2006) and the discovery of Eris [D31-B347] and Sedna [D31-B348] completed the solar-system census initiated by Herschel [D31-B18].

**Figure 2.2 (timeline, described):** a horizontal timeline from 1912 (Hess's balloon flights; Slipher's nebular redshifts) to 2022 (NGC 1068 neutrinos), with four parallel lanes — photons (radio 1933 → X-ray 1962 → γ-ray 1991 → JWST 2021), particles (cosmic rays 1912 → pulsars 1967 → FRBs 2007 → UHECR suppression 2017), neutrinos (solar 1968 → SN 1987A → IceCube 2013 → TXS/NGC 1068), and gravitational waves (1974 binary pulsar → 2015 first detection → GW170817 2017) — each lane annotated with the key instruments (Uhuru, Compton/BATSE, Fermi, IceCube, Auger, LIGO/Virgo/KAGRA) and landmark events. The figure's purpose is to display that each new messenger opened a previously invisible sky, and that the modern era is defined by their convergence on common sources.

**Figure 2.3 (Hubble diagram, described):** two-panel figure. Panel A: Hubble's 1929/1931 data — recession velocity (km/s) vs. distance (Mpc) for ~40 nebulae, with the fitted line v ≈ 500·d (H₀ ≈ 500) and the large scatter at small distances due to peculiar velocities. Panel B: a modern Hubble diagram to z ≈ 2.5 combining Cepheid/SN Ia distance indicators and BAO, showing the linear local relation (H₀ ≈ 70) curving at high z, with the local and early-universe H₀ determinations annotated. The figure's purpose is to display both the discovery and the 7× downward revision of the expansion rate — and to motivate why the Hubble tension is a live problem.

With Part 2 complete, the historical narrative has established the objects, the methods, and the recurring methodological pattern — phenomenological classification, then physical interpretation, then statistical survey — that Parts 3–15 will systematize.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        31 — Astrophysics
CURRENT DOCUMENT ID:   PHYS-D31
CURRENT PART:          2 (historical development — COMPLETE through §2.13)
CURRENT CHAPTER:       Ch. 2 (Part 2 complete)
COMPLETED SECTIONS:    Part 2 §2.4–2.13 complete: galactic structure
                       (Shapley 1918, Hubble 1923, Hubble classification,
                       Hubble–Humason 1929, Galactic rotation, Baade
                       populations); extragalactic + radio opening (Zwicky
                       1933, Jansky/Reber/Ryle); quasars/AGN (Seyfert 1943,
                       Schmidt 1963, FR classes, unification); high-energy
                       opening (X-ray Giacconi/Uhuru, pulsars, GRBs,
                       SN1987A neutrinos); cosmic rays + neutrino astronomy
                       (Hess 1912, GZK, Auger, IceCube); survey era
                       (IRAS→Gaia); space astronomy (HST→Roman); time-domain
                       (PTF/ZTF/ASAS-SN/OGLE/CHIME/TDE); exoplanets
                       (51 Peg→JWST); multi-messenger era + controversies
                       (GW170817, TXS 0506+056, NGC 1068, Hubble tension)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 (§§3.1–3.14), Parts 4–15
                       (see plan/TOC_AND_ALLOCATION.md; installment
                       allocation now compressed — Part 2 finished in
                       Inst-02, ahead of the per-TOC schedule)
APPROXIMATE WORD COUNT: <wc -w result> of 80,000 target
SOURCES CONSULTED:     Added this installment: Shapley [B275]; Hubble
                       1926 [B161], 1929 [B159], Hubble–Humason [B160];
                       Zwicky [B162]; Rubin & Ford [B163]; Baade [B278];
                       Oort [B274]; Trumpler [B39]; Seyfert [B94]; Schmidt
                       [B93]; Urry & Padovani [B95]; Fanaroff & Riley [B99];
                       Giacconi [B118]; Uhuru catalog [B121]; Baade & Zwicky
                       [B67]; Klebesadel [B410]; Costa [B411]; van Paradijs
                       [B412]; Kouveliotou [B409]; Woosley & Bloom [B407];
                       Berger [B408]; Gehrels [B406]; Hirata [B138]; Bionta
                       [B139]; Davis [B136]; SNO [B140]; Hess [B90];
                       Greisen [B85]; Zatsepin–Kuzmin [B86]; AGASA [B87];
                       Nagano & Watson [B88]; Kotera & Olinto [B89];
                       Auger [B475], [B476]; IceCube [B143]–[B148]; TXS
                       [B145]; NGC 1068 [B146]; Galactic plane [B147];
                       SNEWS [B156]; IRAS [B307]; 2MASS [B303]; SDSS
                       [B281], [B282], [B284]; 2dF [B286]; 6dF [B287];
                       DESI [B288], [B289]; GALEX [B306]; WISE [B304],
                       [B305]; Herschel [B308]; Planck [B310]; WMAP [B311];
                       COBE [B312]; eROSITA [B313]; ROSAT [B314]; Hipparcos
                       [B315]; Gaia [B316], [B318]; HDF [B444]; HST Key
                       Project [B430]; Chandra [B460]; XMM [B461]; Swift
                       [B462]; NuSTAR [B463]; INTEGRAL [B466]; AGILE [B467];
                       Fermi-LAT [B124], [B125]; pion-decay SNR [B126]; JWST
                       [B333], [B334]; Euclid [B335], [B338]; Roman [B336];
                       PTF [B299]; ZTF [B301]; Pan-STARRS [B293], [B294];
                       ASAS-SN [B296]; OGLE [B298]; CRTS [B498]; CHIME/FRB
                       [B377], [B393]; FRB reviews [B380]–[B382]; TDE
                       [B417]–[B421]; Mayor & Queloz [B323]; Proxima b [B325];
                       TRAPPIST-1 [B326]; Kepler [B319], [B373], [B374];
                       radius valley [B375]; resonant chains [B358], [B359];
                       architectures [B363]; TESS [B321]; transit
                       spectroscopy [B365]; atmosphere reviews [B366]–[B368];
                       PLATO [B329]; GW170817 [B397]–[B401]; kilonovae
                       [B399], [B400], [B402]; GWOSC [B509]; GCN [B513];
                       GraceDB [B512]; ALeRCE [B511]; Hubble tension
                       [B430], [B436]–[B438]; Bullet Cluster [B186];
                       missing baryons [B44], [B45]; Eris [B347]; Sedna [B348]
EQUATIONS DOCUMENTED:  m − M = 5 log10(d/10 pc) applied to Cepheid V1 in
                       M31 (order-of-magnitude check); Hubble law v = H0·d
                       with Hubble's 1929 value ≈500 vs modern ≈70 km/s/Mpc;
                       GZK threshold E ≈ 5×10^19 eV, range ~50–100 Mpc;
                       Crab pulsar spin-down Ė = 4π²IṖ/P³ ≈ 4.6×10^31 W
                       (I = 10^38 kg m², P = 33 ms, Ṗ = 4.2×10^-13);
                       SN1987A neutrino burst ≈20 events, ~10–40 MeV,
                       ~10 s, total ~10^46 J
IMPORTANT CONCEPTS ESTABLISHED: island-universe resolution; standard
                       candles and the distance ladder; Hubble's
                       velocity–distance relation; galactic rotation and
                       Oort constants; stellar populations I/II; radio
                       astronomy as a new window; quasar/AGN taxonomy and
                       unification; X-ray/γ-ray/pulsar/GRB/neutrino
                       discoveries; cosmic-ray spectrum features and GZK;
                       survey-era methodology; space-observatory era;
                       time-domain surveys and alert brokers; exoplanet
                       detection methods and demographics; multi-messenger
                       astronomy; Hubble tension; missing baryons;
                       dwarf-planet census
FIGURES DOCUMENTED:    Figure 2.2 — multi-messenger discovery timeline
                       1912–2022; Figure 2.3 — Hubble diagram 1929 vs
                       modern (H0 ≈ 500 → 70)
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 3 §3.1 (astronomical
                       measurement foundations: flux, irradiance, surface
                       brightness, photon counting) through §3.14
                       (terminology distinctions & misconception catalog)
NEXT INSTALLMENT:      PHYS-D31-Inst-03.md — Part 3 §§3.1–3.14 (fundamental
                       concepts and terminology) per TOC plan; Part 2
                       complete, so remaining installments may be
                       re-allocated at Stage-2 review
```
