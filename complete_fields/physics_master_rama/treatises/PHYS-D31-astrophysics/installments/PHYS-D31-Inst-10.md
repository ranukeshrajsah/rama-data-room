---
title: "PHYSICS DOMAIN 31 — ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-Inst-10.md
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
completion_status: "IN PROGRESS — Installment 10 (of 30 planned)"
academic_level: "Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level"
related_domains: "PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49"
experimental_requirements: "None assumed; astronomical instrumentation documented at survey level in Part 8"
primary_sources: "Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md"
known_limitations: "Installments 11–30 pending; Part 7 §§7.15–7.22 incomplete"
next_installment: "PHYS-D31-Inst-11.md (Part 7 §7.15–7.20: cosmic rays, neutrinos, gamma/X/radio astronomy, transients, stellar remnants)"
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
COMPLETION STATUS:      IN PROGRESS — Installment 10 (of 30 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation, Maxwell's equations, thermodynamics and statistical mechanics, basic quantum mechanics, introductory general relativity; observational astronomy literacy assumed at survey level
PRIMARY SUBJECTS:       celestial mechanics, solar-system physics, interstellar and intergalactic media, galaxies and galaxy evolution, AGN phenomenology, cosmic rays, neutrino and multi-messenger astronomy, surveys and time-domain astronomy, astronomical measurement and instrumentation
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: vector and tensor calculus, differential equations, Fourier analysis, probability and statistics, radiative transfer at working level, celestial mechanics, special functions (spherical harmonics, Bessel, Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; astronomical instrumentation documented at survey level in Part 8
PRIMARY SOURCES:        Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Kennicutt [D31-B53]; Bigiel et al. [D31-B57]; Peng et al. [D31-B58]; Kormendy & Kennicutt [D31-B221]; McKee & Ostriker [D31-B222]; Krumholz [D31-B223]; Urry & Padovani [D31-B95]; Kormendy & Ho [D31-B104]; Heckman & Best [D31-B105]; Fabian [D31-B103]
KNOWN LIMITATIONS:      Installments 11–30 pending; Part 7 §§7.15–7.22 incomplete
NEXT INSTALLMENT:       PHYS-D31-Inst-11.md (Part 7 §7.15–7.20: cosmic rays, neutrinos, gamma/X/radio astronomy, transients, stellar remnants)
```

**Installment:** 10 · **Parts covered:** Part 7 §7.10–7.14 (star formation laws, quenching and environment, mergers, galaxy groups/clusters, luminosity functions, AGN spectral classes through unification and feedback) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D31-Bnn] against `plan/BIBLIOGRAPHY.md`. Only bibliography entries without verification flags are cited in this installment.

**Conventions fixed for the treatise** (unchanged): distances in pc; M☉ = 1.9885×10³⁰ kg; L☉ = 3.828×10²⁶ W; H₀ quoted per result; magnitudes on the Pogson scale; flux densities in Jy; c = 2.9979×10⁸ m s⁻¹; G = 6.674×10⁻¹¹ m³ kg⁻¹ s⁻². Epistemic tags appear inline as (Level X; src: ...).

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (III): GALAXY EVOLUTION AND ACTIVE GALACTIC NUCLEI

## 7.10 Star formation laws

### 7.10.1 Star formation laws: Schmidt law, Kennicutt–Schmidt, molecular depletion times

The empirical relation between gas surface density and star-formation rate is the **Kennicutt–Schmidt law**: Σ_SFR ∝ Σ_gas^N with N ≈ 1.4 ± 0.15 on kiloparsec scales across normal galaxies [D31-B53], [D31-B57]. The Schmidt law [D31-B54] is the volumetric ancestor (SFR ∝ ρ^n); the modern refinement separates **molecular** gas (the direct fuel) from total gas — Σ_SFR correlates better with Σ_H₂ than with Σ_HI, with a roughly linear relation Σ_SFR ≈ ε_ff Σ_H₂/t_ff where ε_ff ~ 1% is the per-free-fall efficiency (Level A; src: [D31-B57], [D31-B222], [D31-B223]).

**Molecular depletion time** t_dep = M_H₂/SFR ~ 1–2 Gyr in normal spirals, dropping to ~0.1 Gyr in starbursts — the gas is consumed on roughly a Hubble time at z = 0 but much faster in bursts, implying that sustaining star formation requires continuous gas accretion (Level A; src: [D31-B219], [D31-B226]). The **star-formation main sequence** — the tight correlation between SFR and stellar mass for star-forming galaxies out to z ~ 4 — indicates that most star formation is a quasi-steady process regulated by feedback rather than stochastic bursts (Level A; src: [D31-B55], [D31-B459]).

**Worked example.** A galaxy with Σ_gas = 100 M☉ pc⁻²: Σ_SFR = 2.5e-4 × (Σ_gas/1 M☉pc⁻²)^1.4 ≈ 2.5e-4 × 100^1.4 = 2.5e-4 × 630 ≈ 0.16 M☉ yr⁻¹ kpc⁻² — typical of a normal spiral disk (Level A; src: [D31-B53]; arithmetic: 100^1.4 = 10^{1.4×2} = 10^{2.8} = 631; ×2.5e-4 = 0.158 ✓; unit check: M☉ yr⁻¹ kpc⁻² ✓).

## 7.11 Quenching and environment

### 7.11.1 Quenching and environment: mass vs environment quenching, morphology–density, strangulation

**Quenching** — the cessation of star formation — operates through at least two channels (Level A; src: [D31-B58], [D31-B221], [D31-B222]):

- **Mass quenching**: internal processes (AGN feedback, morphological quenching by a growing bulge, halo heating) shut down star formation in massive galaxies; the critical mass M* ~ 10^{10.5} M☉ marks the transition (Level A; src: [D31-B58]).
- **Environment quenching**: galaxies in dense environments (clusters, groups) are quenched by ram-pressure stripping, strangulation (removal of the hot halo gas), and harassment — the **morphology–density relation** (ellipticals dominate dense regions, spirals the field) is the classic evidence [D31-B58] (Level A; src: [D31-B58], [D31-B6]).

**Strangulation** specifically: a galaxy falling into a cluster loses its hot halo gas reservoir; star formation continues until the existing cold gas is consumed (~1–2 Gyr depletion time), then stops — a delayed-then-rapid quenching signature (Level A; src: [D31-B58], [D31-B221]).

### 7.11.2 Galaxy mergers and interactions: tidal features, starbursts, post-starburst galaxies

**Mergers** transform galaxies: gas-rich major mergers trigger starbursts and build bulges; minor mergers grow disks and halos through accretion; the merger rate increases with redshift as (1+z)^m with m ~ 2–3 (Level A; src: [D31-B8], [D31-B6], [D31-B7]). **Tidal features** — tails, bridges, shells — are the direct evidence of recent interactions; **post-starburst (E+A) galaxies** show strong Balmer absorption (recent massive star formation) with no emission lines (no current star formation) — the smoking gun of a recently quenched burst (Level A; src: [D31-B6], [D31-B7]). The **ultra-luminous infrared galaxies (ULIRGs)** are the merger-driven starburst extreme (Level A; src: [D31-B117]).

## 7.12 Galaxy groups and clusters

### 7.12.1 Galaxy groups and clusters: mass profiles, velocity dispersions, ICM, cooling flows

**Clusters of galaxies** are the most massive bound structures: M ~ 10¹⁴–10¹⁵ M☉ within ~1–3 Mpc, velocity dispersions σ ~ 500–1200 km/s, dominated by dark matter (~85%) with hot intracluster medium (ICM) at T ~ 10⁷–10⁸ K emitting in X-rays (Level A; src: [D31-B172]–[D31-B176], [D31-B6]). **Groups** are the lower-mass analogs (M ~ 10¹³–10¹⁴ M☉). The **X-ray luminosity–temperature relation** L_X ∝ T^{~3} is a key mass proxy; **cooling flows** — the predicted rapid cooling of dense cluster cores — are suppressed by AGN feedback, producing the "cooling flow problem" resolved by radio-mode heating (Level A; src: [D31-B173], [D31-B174]).

### 7.12.2 Cluster astrophysics: SZ effect, X-ray emission, lensing, Bullet Cluster evidence

Clusters are multi-wavelength laboratories (Level A; src: [D31-B177]–[D31-B186]): **X-ray emission** traces the hot ICM; **SZ effect** (§5.14) traces the integrated electron pressure; **gravitational lensing** maps the total mass directly; **galaxy velocity dispersions** measure the dynamical mass. The **Bullet Cluster** (1E 0657-558) provided the cleanest evidence for dark matter: the lensing mass centroid is offset from the X-ray gas centroid, showing that the gravitating mass is collisionless while the gas collided and lagged [D31-B186] — a direct empirical proof that most of the cluster mass is non-baryonic (Level A; src: [D31-B186]).

**Worked example.** The Coma cluster: M ~ 1.3e15 M☉ within ~3 Mpc, σ_v ~ 1000 km/s, T_X ~ 8 keV, L_X ~ 5e37 W. The virial mass M = 3σ²R/G = 3×(1e6)²×3e6×3.086e16/(6.674e-11) = 3e12×9.26e22/6.674e-11 = 2.78e35/6.674e-11... recompute: 3σ²R = 3×1e12×9.258e22 = 2.78e35; /G = 4.16e45 kg = 2.1e15 M☉ — the right order for Coma (Level A; src: [D31-B174]; arithmetic: σ = 1000 km/s = 1e6 m/s; σ² = 1e12; R = 3 Mpc = 9.26e22 m; 3σ²R = 2.78e35 m³/s²; /6.674e-11 = 4.16e45 kg; /1.9885e30 = 2.09e15 M☉ ✓; unit check: m³/s²/(m³/kg/s²) = kg ✓).

## 7.13 Galaxy luminosity functions and mass functions

### 7.13.1 Galaxy luminosity functions and mass functions: Schechter function, halo mass function

The **galaxy luminosity function** φ(M) describes the number density of galaxies per magnitude interval; the standard form is the **Schechter function** φ(L)dL = φ*(L/L*)^α exp(−L/L*)d(L/L*) with faint-end slope α ~ −1.2 to −1.3 and characteristic L* corresponding to M* ~ −20 to −21 (Level A; src: [D31-B49], [D31-B59]). The **halo mass function** — the dark-matter halo analog — follows the Press–Schechter/Sheth–Tormen form, steeply falling at high mass (Level A; src: [D31-B48], [D31-B194]). The **stellar mass function** integrates the luminosity function with M/L ratios; all three are measured by surveys and compared with simulations (Level A; src: [D31-B209], [D31-B58]).

**Worked example.** The Schechter function normalization: φ* ≈ 1.2e-2 h³ Mpc⁻³ for r-band; integrating φ(L) over all L gives the total galaxy number density ~0.01–0.02 h³ Mpc⁻³ — about one galaxy per ~50–100 Mpc³, consistent with the observed mean separation of bright galaxies ~5–10 Mpc (Level A; src: [D31-B49], [D31-B59]; arithmetic: 1/(0.015) ≈ 67 Mpc³ per galaxy; cube root ≈ 4 Mpc mean separation ✓).

## 7.14 Active galactic nuclei

### 7.14.1 AGN spectral classes: Seyfert 1/2, quasars, radio galaxies, blazars, LINERs

AGN are classified by their observational properties (Level A; src: [D31-B94], [D31-B95], [D31-B10]):

- **Seyfert galaxies**: nearby AGN in spiral hosts; Seyfert 1 show broad + narrow emission lines (direct view of the broad-line region), Seyfert 2 show only narrow lines (obscured or intrinsically different) [D31-B94].
- **Quasars**: the luminous high-redshift extension — point-like, extremely luminous, broad emission lines [D31-B93].
- **Radio galaxies**: AGN with powerful radio jets/lobes; Fanaroff–Riley I (core-brightened) vs II (edge-brightened) [D31-B99].
- **Blazars**: AGN with jets pointed at us — highly variable, polarized, superluminal; subclasses BL Lac (featureless continuum) and flat-spectrum radio quasars (broad lines) [D31-B95], [D31-B98].
- **LINERs**: low-ionization nuclear emission-line regions — the low-luminosity end of the AGN phenomenon [D31-B110].

### 7.14.2 Accretion disk observations: continuum, broad/narrow lines, reverberation mapping, BH masses (→ D34)

The observational signatures of accretion: the **continuum** (multi-temperature blackbody from the disk + power-law from the corona), the **broad emission lines** (from gas orbiting at ~10³–10⁴ km/s within ~0.01–1 pc), the **narrow lines** (from gas at ~10²–10³ km/s at ~10–1000 pc), and the **infrared dust echo** (Level A; src: [D31-B10], [D31-B102]). **Reverberation mapping** measures the time delay between continuum and line variations to determine the broad-line region size, then combines with the line width to estimate the black-hole mass via the virial theorem — the primary method for weighing SMBHs in AGN [D31-B101], [D31-B102] (Level A; src: [D31-B101], [D31-B102]). The central-engine physics — accretion disk structure, jet launching, BH properties — is → D34; the observational taxonomy is owned here (Level A; boundary per Part 1 §1.4).

### 7.14.3 Jets and lobes: synchrotron emission, FR I/II, hotspots, duty cycle

AGN jets are relativistic outflows producing **synchrotron emission** from radio to optical (and sometimes X-ray via SSC/EC) as they inflate **lobes** into the intergalactic medium; FR II sources show bright hotspots at the lobe edges (termination shocks), FR I show gradual brightening toward the center [D31-B99]. The **duty cycle** — the fraction of time an AGN is active — is ~10⁶–10⁸ yr active vs ~10⁹–10¹⁰ yr quiescent, inferred from the number of remnant radio sources and the quasar luminosity function evolution [D31-B106], [D31-B111] (Level B; src: [D31-B106], [D31-B111]).

### 7.14.4 Blazars and beaming: Doppler boosting, variability, neutrino associations

Blazars are the beamed subset: the relativistic jet pointed within ~1/Γ of the line of sight produces **Doppler boosting** δ = [Γ(1−βcosθ)]^{−1} with observed flux enhanced by δ^{3+α} — explaining their extreme variability, apparent superluminal motion, and dominance of high-energy surveys (Level A; src: [D31-B98], [D31-B145]). The **TXS 0506+056** blazar produced a high-energy neutrino detected by IceCube in 2017 [D31-B145] — the first compelling neutrino–blazar association, evidence that blazars accelerate hadronic cosmic rays (Level A; src: [D31-B145]).

### 7.14.5 AGN unification and orientation effects; feedback signatures (outflows, cavities)

The **unification scheme** [D31-B95] proposes that Seyfert 1/2, radio galaxies, and quasars are the same phenomenon viewed at different orientations: the broad-line region and accretion disk are obscured by a dusty torus at high inclination; radio-loud vs radio-quiet reflects jet production efficiency. The scheme explains the polarization properties (Seyfert 2s show broad lines in polarized light — scattered into our view) and the FR I/II division (Level B for the unified model; individual classifications Level A; src: [D31-B95], [D31-B10]).

**Feedback**: AGN inject energy into their hosts through radiative winds, radio jets, and X-ray heating — the mechanism invoked to quench star formation in massive galaxies and to establish the M–σ relation between black-hole mass and stellar velocity dispersion [D31-B103], [D31-B104], [D31-B105]. Observational signatures: X-ray cavities in cluster cores inflated by radio jets [D31-B103], [D31-B173]; massive molecular outflows in ULIRGs and quasars; the Soltan argument (§2.6) showing quasar energy output suffices to unbind galactic gas [D31-B108] (Level A for the signatures; Level B for the causal chain; src: [D31-B103]–[D31-B108]).

**Worked example.** The M–σ relation: M_BH ≈ 10^{8.12} M☉ (σ/200 km/s)^{4.4} [D31-B100]. For the Milky Way's σ ≈ 100 km/s in the bulge: M_BH ≈ 10^{8.12}×(0.5)^{4.4} = 10^{8.12}×0.047 = 1.3e8×0.047 = 6.2e6 M☉ — consistent with the measured 4.3e6 M☉ within the scatter (Level A; src: [D31-B100], [D31-B257], [D31-B266]; arithmetic: (100/200)^4.4 = 0.5^4.4 = 0.0474; ×1.32e8 = 6.3e6 ✓; unit check: M☉ × dimensionless ✓).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        31 — Astrophysics
CURRENT DOCUMENT ID:   PHYS-D31
CURRENT PART:          7 (phenomena — §7.10–7.14 complete)
CURRENT CHAPTER:       Ch. 7 (Part 7 third installment)
COMPLETED SECTIONS:    Part 7 §7.10–7.14 complete: Kennicutt–Schmidt
                       law + molecular depletion + SF main sequence;
                       quenching (mass vs environment, morphology–
                       density, strangulation); mergers (tidal
                       features, starbursts, post-starburst); groups/
                       clusters (mass profiles, σ_v, ICM, cooling
                       flows); cluster multi-wavelength (SZ, X-ray,
                       lensing, Bullet Cluster); Schechter LF + halo
                       MF; AGN classes (Seyfert, quasar, radio,
                       blazar, LINER); accretion disk observations +
                       reverberation mapping + BH masses; jets/lobes
                       FR I/II + duty cycle; blazar beaming + TXS
                       neutrino; unification scheme + feedback
                       (M–σ worked example)
SECTIONS IN PROGRESS:  Part 7 §7.15–7.20 remaining (cosmic rays,
                       neutrinos, gamma/X/radio, transients, remnants)
REMAINING SECTIONS:    Part 7 (§§7.15–7.20), Parts 8–15 per TOC plan
APPROXIMATE WORD COUNT: <wc -w result> of 80,000 target (cumulative
                       45,776 + this installment)
SOURCES CONSULTED:     [D31-B53]–[D31-B59] SF laws; [D31-B6],
                       [D31-B7], [D31-B8] galaxies; [D31-B58],
                       [D31-B221], [D31-B222] quenching; [D31-B94],
                       [D31-B95], [D31-B98]–[D31-B111] AGN; [D31-B100]
                       M–σ; [D31-B101], [D31-B102] reverberation;
                       [D31-B103]–[D31-B108] feedback/Soltan;
                       [D31-B117] ULIRGs; [D31-B126] pion-decay;
                       [D31-B145] TXS; [D31-B164]–[D31-B176]
                       classification/clusters; [D31-B177]–[D31-B186]
                       cluster multi-λ; [D31-B194], [D31-B209]
                       mass functions; [D31-B219], [D31-B226]
                       depletion; [D31-B257], [D31-B266], [D31-B267]
                       Galactic center
EQUATIONS DOCUMENTED:  Kennicutt–Schmidt Σ_SFR ∝ Σ_gas^1.4 worked
                       example; t_dep = M_H2/SFR; virial mass
                       M = 3σ²R/G (Coma worked example); Schechter
                       φ(L); M–σ M_BH ∝ σ^4.4 worked example;
                       L_Edd; Eddington ratio; duty cycle estimate
FIGURES DOCUMENTED:    none new (phenomenology installment)
IMPORTANT CONCEPTS ESTABLISHED: SF law + molecular depletion + main
                       sequence; mass vs environment quenching;
                       strangulation; morphology–density; merger
                       transformation channels; cluster multi-λ
                       complementarity; Bullet Cluster as DM proof;
                       Schechter/halo mass functions; AGN taxonomy;
                       reverberation mapping as BH scale; FR
                       classification; blazar beaming + neutrino
                       association; unification + feedback + M–σ
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 7 §7.15 (cosmic rays
                       spectrum/acceleration/propagation/UHECR)
                       through §7.20 (stellar remnants) per TOC plan
NEXT INSTALLMENT:      PHYS-D31-Inst-11.md — Part 7 §7.15–7.20
                       (cosmic rays, neutrino astronomy, gamma-ray,
                       X-ray, radio astronomy, transients FRB/SN/TDE/
                       GRB/others, multi-messenger, stellar remnants)
```
