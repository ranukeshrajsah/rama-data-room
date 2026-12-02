---
title: "PHYSICS DOMAIN 31 — ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-Inst-09.md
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
completion_status: "IN PROGRESS — Installment 9 (of 30 planned)"
academic_level: "Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level"
related_domains: "PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49"
experimental_requirements: "None assumed; astronomical instrumentation documented at survey level in Part 8"
primary_sources: "Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md"
secondary_sources: "Draine [D31-B09]; Shu [D31-B02]; Binney & Merrifield [D31-B06]; Sparke & Gallagher [D31-B07]; Binney & Tremaine [D31-B05]; Mo, van den Bosch & White [D31-B08]; Kormendy & Ho [D31-B104]"
known_limitations: "Installments 10–30 pending; Part 7 §§7.10–7.22 incomplete"
next_installment: "PHYS-D31-Inst-10.md (Part 7 §7.10–7.14: star formation, quenching, mergers, clusters, galaxy luminosity functions, AGN classes)"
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
COMPLETION STATUS:      IN PROGRESS — Installment 9 (of 30 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation, Maxwell's equations, thermodynamics and statistical mechanics, basic quantum mechanics, introductory general relativity; observational astronomy literacy assumed at survey level
PRIMARY SUBJECTS:       celestial mechanics, solar-system physics, interstellar and intergalactic media, galaxies and galaxy evolution, AGN phenomenology, cosmic rays, neutrino and multi-messenger astronomy, surveys and time-domain astronomy, astronomical measurement and instrumentation
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: vector and tensor calculus, differential equations, Fourier analysis, probability and statistics, radiative transfer at working level, celestial mechanics, special functions (spherical harmonics, Bessel, Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; astronomical instrumentation documented at survey level in Part 8
PRIMARY SOURCES:        Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Draine [D31-B09]; Shu [D31-B02]; Binney & Merrifield [D31-B06]; Sparke & Gallagher [D31-B07]; Binney & Tremaine [D31-B05]; Mo, van den Bosch & White [D31-B08]; Kormendy & Ho [D31-B104]
KNOWN LIMITATIONS:      Installments 10–30 pending; Part 7 §§7.10–7.22 incomplete
NEXT INSTALLMENT:       PHYS-D31-Inst-10.md (Part 7 §7.10–7.14: star formation, quenching, mergers, clusters, galaxy luminosity functions, AGN classes)
```

**Installment:** 09 · **Parts covered:** Part 7 §7.6–7.9 (ISM phases, H I/molecular gas, dust, masers, H II regions/PDRs, supernova remnants; IGM/Lyα forest/WHIM; galaxy classification, structure, stellar populations in galaxies) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D31-Bnn] against `plan/BIBLIOGRAPHY.md`. Only bibliography entries without verification flags are cited in this installment.

**Conventions fixed for the treatise** (unchanged): distances in pc; M☉ = 1.9885×10³⁰ kg; L☉ = 3.828×10²⁶ W; H₀ quoted per result; magnitudes on the Pogson scale; flux densities in Jy; c = 2.9979×10⁸ m s⁻¹; G = 6.674×10⁻¹¹ m³ kg⁻¹ s⁻². Epistemic tags appear inline as (Level X; src: ...).

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (II): THE INTERSTELLAR MEDIUM, THE INTERGALACTIC MEDIUM, AND GALAXIES

## 7.6 The interstellar medium

### 7.6.1 ISM phases: cold/warm neutral, warm ionized, hot ionized; filling factors

The ISM's multiphase structure (§6.4.1) is quantified by filling factors and observed column densities (Level A; src: [D31-B9], [D31-B34], [D31-B224]):

- **Cold neutral medium (CNM)**: T ~ 50–200 K, n ~ 10–100 cm⁻³, traced by 21-cm absorption and CO emission; occupies ~1–5% of the volume but contains ~30–50% of the mass (Level A; src: [D31-B9], [D31-B242]).
- **Warm neutral medium (WNM)**: T ~ 5000–8000 K, n ~ 0.2–0.5 cm⁻³, traced by 21-cm emission; the dominant phase by volume in the solar neighborhood (Level A; src: [D31-B9], [D31-B250]).
- **Warm ionized medium (WIM)**: T ~ 8000 K, n ~ 0.1–1 cm⁻³, the Reynolds layer extending ~1–2 kpc above the plane; traced by Hα and pulsar dispersion measures (Level A; src: [D31-B9]).
- **Hot ionized medium (HIM)**: T ~ 10⁶ K, n ~ 10⁻³–10⁻² cm⁻³, filled by supernova blast waves; occupies ~50–70% of the volume but <1% of the mass (Level A; src: [D31-B34], [D31-B9]).
- **Molecular gas**: T ~ 10–50 K, n ~ 10²–10⁶ cm⁻³, in giant molecular clouds (GMCs) and dense cores; the site of star formation (Level A; src: [D31-B9], [D31-B226]).

The phase balance is maintained by heating (photoelectric effect, cosmic rays, photoionization) and cooling (fine-structure lines, recombination, dust emission) with supernova blast waves as the primary driver of the hot phase (Level A; src: [D31-B33], [D31-B34]).

### 7.6.2 H I 21-cm emission: Galaxy mapping, rotation curves, high-velocity clouds

The 21-cm line (§5.12) is the primary tracer of neutral hydrogen; its all-sky surveys (HI4PI [D31-B250], GALFA-HI, GASS, EBHIS) map the Galaxy's HI distribution, spiral structure, and high-velocity clouds (HVCs) — gas accreting onto the Galaxy from the halo and Magellanic Stream (Level A; src: [D31-B250], [D31-B251], [D31-B252], [D31-B253]). In external galaxies, HI linewidths measure rotation velocities (Tully–Fisher, §4.14) and HI masses measure the gas reservoir available for star formation (Level A; src: [D31-B242], [D31-B441]).

**Worked example.** The Milky Way's HI mass: the integrated 21-cm flux gives M_HI ≈ 4.5×10⁹ M☉ — about 10% of the stellar mass, concentrated in a layer ~100 pc thick within the solar circle (Level A; src: [D31-B9], [D31-B250]). The column density toward the Galactic center reaches N_HI ~ 10²²–10²³ cm⁻² in molecular clouds, vs ~10²⁰–10²¹ cm⁻² in the diffuse disk (Level A; src: [D31-B250]).

### 7.6.3 Molecular gas: CO tracers, giant molecular clouds, dense cores

Molecular hydrogen (H₂) lacks a permanent dipole and emits weakly at low temperatures; **CO** is the standard tracer, with the CO-to-H₂ conversion factor X_CO ≈ 2×10²⁰ cm⁻² (K km s⁻¹)⁻¹ in the Milky Way (rising in low-metallicity environments) (Level A; src: [D31-B226], [D31-B228]). **Giant molecular clouds** (GMCs) are the star-forming units: masses 10⁴–10⁶ M☉, sizes ~10–100 pc, surface densities ~100 M☉ pc⁻² — mapped by CO surveys (Dame et al. [D31-B228], THRILL, ATLASGAL [D31-B230], Hi-GAL [D31-B231]) (Level A; src: [D31-B226]–[D31-B231]). **Dense cores** within GMCs — the direct precursors of stars — are mapped by dust continuum and dense-gas tracers (Level A; src: [D31-B232]–[D31-B236]).

### 7.6.4 Dust: extinction, emission, PAHs, dust temperature

Interstellar dust comprises ~1% of the ISM mass in grains ~0.005–0.25 μm: silicates, carbonaceous material, and **polycyclic aromatic hydrocarbons (PAHs)** that produce the mid-IR emission features at 3.3, 6.2, 7.7, 8.6, 11.3 μm [D31-B37], [D31-B38]. Dust **extinction** (§4.8) reddens and dims starlight; dust **emission** in the far-IR/submm traces the reprocessed stellar radiation and is the primary coolant of dense gas (Level A; src: [D31-B237], [D31-B238], [D31-B241]). The dust size distribution follows the MRN power law [D31-B35] modified by processing in different environments (Level A; src: [D31-B35], [D31-B237]).

**Worked example.** The dust-to-gas ratio in the Milky Way: ~1% by mass, so a GMC of 10⁵ M☉ contains ~10³ M☉ of dust; the visual extinction through a typical GMC is A_V ~ 1–10 mag, rising to A_V ~ 100 in dense cores — the reason star-forming regions are dark in optical light (Level A; src: [D31-B9], [D31-B237]).

### 7.6.5 Masers: OH, H₂O, methanol, SiO; masing physics at working level

**Masers** (microwave amplification by stimulated emission of radiation) occur where molecular level populations are inverted — pumped by far-IR radiation, collisions, or chemical processes — producing intense, narrow spectral lines (Level A; src: [D31-B9], [D31-B32]). The first interstellar maser was OH at 1665/1667 MHz [D31-B32]; H₂O masers at 22 GHz trace star-forming regions and evolved-star envelopes; methanol masers trace early high-mass star formation; SiO masers probe stellar atmospheres (Level A; src: [D31-B9]). The masing physics — population inversion, saturation, beaming — is treated at working level; full radiative-transfer detail → D36 boundary (Level A; src: [D31-B9]).

### 7.6.6 H II regions and photodissociation regions

**H II regions** are ionized gas around hot (O/B) stars: the Strömgren sphere radius R_S = [3Q/(4πα_B n_e²)]^{1/3} marks the boundary where ionizations balance recombinations; Q is the ionizing photon rate, α_B the case-B recombination coefficient (Level A; src: [D31-B9], [D31-B14]). **Photodissociation regions (PDRs)** lie at the boundary between ionized and molecular gas, where FUV radiation (6–13.6 eV) dissociates molecules and heats the gas to ~100–1000 K — traced by [C II] 158 μm, [O I] 63/145 μm, and H₂ lines (Level A; src: [D31-B9]).

**Worked example.** An O5 star emits Q ≈ 10⁴⁹ ionizing photons/s; in gas of n_e = 100 cm⁻³ with α_B ≈ 2.6e-13 cm³/s: R_S = [3e49/(4π×2.6e-13×10⁴)]^{1/3} = [3e49/(3.27e-8)]^{1/3} = (9.2e56)^{1/3} ≈ 9.7e18 cm ≈ 3.1 pc — a typical compact H II region (Level A; src: [D31-B9]; arithmetic: 4παn² = 12.57×2.6e-13×1e4 = 3.27e-8; 3Q/that = 9.17e56; cube root = 9.71e18 cm; /3.086e18 = 3.1 pc ✓; unit check: (photons/s)/(cm³/s×cm⁻⁶) = cm³ → ^(1/3) = cm ✓).

### 7.6.7 Supernova remnants: shock physics, particle acceleration, TeV emission, ejecta

**Supernova remnants (SNRs)** are the expanding blast waves of supernova explosions: the forward shock sweeps up ISM gas to T ~ 10⁶–10⁷ K (X-ray emitting), while the reverse shock heats the ejecta; Rayleigh–Taylor and other instabilities fragment the shell (Level A; src: [D31-B9], [D31-B126]). SNRs are the primary candidate sources of Galactic cosmic rays — the detection of pion-decay γ-rays from SNRs [D31-B126] confirms hadronic acceleration to at least ~100 TeV (Level A; src: [D31-B126]). The evolution has free-expansion, Sedov–Taylor (energy-conserving), and radiative phases on timescales of ~10³–10⁵ yr (Level A; src: [D31-B9]).

## 7.7 The intergalactic medium

### 7.7.1 IGM: Lyα forest, Gunn–Peterson trough, Lyman-limit systems, metals

The IGM is the diffuse gas between galaxies, probed by absorption in quasar spectra (Level A; src: [D31-B9], [D31-B40]–[D31-B42], [D31-B215]):

- **Lyα forest**: the dense forest of H I Lyα absorption lines blueward of quasar Lyα emission, produced by mildly overdense IGM filaments at z ~ 2–6; its flux power spectrum measures the matter power spectrum and the ionizing background (Level A; src: [D31-B40], [D31-B215], [D31-B214]).
- **Gunn–Peterson trough**: complete absorption blueward of Lyα at z ≳ 6, indicating the epoch of reionization when the IGM was still substantially neutral [D31-B42], [D31-B447], [D31-B448] (Level A; src: [D31-B447], [D31-B448]).
- **Lyman-limit systems**: absorbers with N_HI ≳ 10¹⁷ cm⁻² that are optically thick at the Lyman limit (912 Å); they regulate the ionizing photon budget (Level A; src: [D31-B9]).
- **Metals**: CIV, O VI, and other metal lines in the Lyα forest trace enrichment by galactic winds — the IGM is not primordial but polluted by galaxy feedback (Level A; src: [D31-B9], [D31-B216]).

### 7.7.2 WHIM and missing baryons: O VII/O VIII absorption, SZ cross-checks

The **warm-hot intergalactic medium (WHIM)** at T ~ 10⁵–10⁷ K is predicted to contain ~30–50% of the baryons at z < 1 — the "missing baryons" detected through O VII/O VIII absorption in UV/X-ray spectra of bright background sources [D31-B44], [D31-B45] and through the thermal SZ effect in stacked groups (Level A; src: [D31-B44], [D31-B45], [D31-B177]). The missing-baryon problem — that the census of stars, gas, and hot ICM falls short of the CMB-inferred baryon density Ω_b h² ≈ 0.0224 — is largely resolved by WHIM detections, though the exact fraction remains uncertain (Level B; src: [D31-B44], [D31-B45], [D31-B310]).

## 7.8 Galaxy classification and structure

### 7.8.1 Galaxy classification: Hubble sequence, de Vaucouleurs, Sérsic profiles, Freeman disks

Galaxies are classified morphologically (§2.4.1 Hubble sequence) and structurally by their light profiles (Level A; src: [D31-B12], [D31-B164]–[D31-B166]):

- **de Vaucouleurs classification**: extends Hubble with bars (SB), rings, and stages 0–7 along the sequence — the standard for nearby-galaxy catalogs (RC3 [D31-B279]) (Level A; src: [D31-B164], [D31-B279]).
- **Sérsic profile**: I(R) = I_e exp{−b[(R/R_e)^{1/n} − 1]} — a generalization of the de Vaucouleurs r^{1/4} law (n = 4) and exponential disk (n = 1); n correlates with galaxy type (ellipticals n ~ 4, disks n ~ 1–2) (Level A; src: [D31-B165]).
- **Freeman disks**: spiral disks have a near-universal central surface brightness μ₀ ≈ 21.65 B-mag/arcsec² — the Freeman law, evidence for self-regulated disk formation (Level A; src: [D31-B166]).

### 7.8.2 Galaxy structure: bulges, disks, bars, spiral arms, rings, halos

Galaxy structure decomposes into components (Level A; src: [D31-B7], [D31-B12], [D31-B6]): **bulges** (spheroidal, old stars, high velocity dispersion); **disks** (rotationally supported, exponential, ongoing or recent star formation); **bars** (non-axisymmetric instabilities funneling gas to the center — ~2/3 of spirals are barred [D31-B270], [D31-B271]); **spiral arms** (density waves or transient shearing features — the Lin–Shu density-wave theory [D31-B168], [D31-B169] vs modern views); **rings** (resonant features at Lindblad resonances); **halos** (dark-matter dominated, detected through dynamics and lensing → D48 for the particle physics) (Level A; src: [D31-B5], [D31-B6], [D31-B7]).

### 7.9 Stellar populations in galaxies

### 7.9.1 Stellar populations: old/young, metallicity gradients, IMF variations debate

Galaxies host composite stellar populations (§4.13): disks are young and metal-rich, bulges and halos old and metal-poor, with radial metallicity gradients reflecting inside-out formation (Level A; src: [D31-B6], [D31-B7], [D31-B171]). **IMF variations** — the debate over whether the IMF is universal or varies with environment (top-heavy in starbursts/ellipticals, bottom-heavy in massive galaxies) — is unresolved; the evidence is mixed and the systematic uncertainties (age–metallicity–IMF degeneracy) are severe (Level B; src: [D31-B51], [D31-B52], [D31-B458]). The IMF question directly affects mass-to-light ratios and hence dynamical mass estimates — one reason it remains open (Level A; src: [D31-B51], [D31-B458]).

**Worked example.** A galaxy's mass-to-light ratio M/L_V: for a Salpeter IMF and old stellar population M/L_V ≈ 5–8 (solar units); for a bottom-heavy IMF M/L_V can reach ~10–15 — a factor-of-two uncertainty in dynamical masses from IMF alone (Level B; src: [D31-B51], [D31-B458]). This propagates directly into rotation-curve mass decompositions (§10.1) and cluster mass estimates (Level A; src: [D31-B5], [D31-B6]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        31 — Astrophysics
CURRENT DOCUMENT ID:   PHYS-D31
CURRENT PART:          7 (phenomena — §7.6–7.9 complete)
CURRENT CHAPTER:       Ch. 7 (Part 7 second installment)
COMPLETED SECTIONS:    Part 7 §7.6–7.9 complete: ISM phases +
                       filling factors; 21-cm Galaxy mapping +
                       rotation curves + HVCs; molecular gas (CO
                       tracer, GMCs, dense cores); dust (extinction,
                       emission, PAHs, MRN); masers (OH, H2O, CH3OH,
                       SiO); H II regions (Strömgren sphere worked
                       example) + PDRs; SNRs (shock physics,
                       acceleration, TeV, pion-decay evidence);
                       IGM (Lyα forest, Gunn–Peterson, LLS, metals);
                       WHIM/missing baryons (O VII/VIII, SZ
                       cross-check); galaxy classification
                       (Hubble/de Vaucouleurs/Sérsic/Freeman);
                       galaxy structure (bulges, disks, bars,
                       arms, rings, halos); stellar populations in
                       galaxies (gradients, IMF debate, M/L)
SECTIONS IN PROGRESS:  Part 7 §7.10–7.22 remaining (star formation
                       laws, quenching, mergers, clusters, LF,
                       AGN, cosmic rays, neutrinos, gamma/X/radio,
                       transients, remnants)
REMAINING SECTIONS:    Part 7 (§§7.10–7.22), Parts 8–15 per TOC plan
APPROXIMATE WORD COUNT: <wc -w result> of 80,000 target (cumulative
                       41,634 + this installment)
SOURCES CONSULTED:     [D31-B9], [D31-B2], [D31-B5]–[D31-B7],
                       [D31-B30]–[D31-B38], [D31-B40]–[D31-B45],
                       [D31-B104], [D31-B126], [D31-B164]–[D31-B171],
                       [D31-B214]–[D31-B216], [D31-B224], [D31-B226]–
                       [D31-B242], [D31-B250]–[D31-B253],
                       [D31-B270], [D31-B271], [D31-B279],
                       [D31-B441], [D31-B447], [D31-B448],
                       [D31-B458]
EQUATIONS DOCUMENTED:  ISM phase table extension; N_HI formula
                       applied; X_CO conversion; Strömgren radius
                       R_S = [3Q/(4πα_B n_e²)]^{1/3} worked example
                       (3.1 pc); Sérsic profile; Freeman law μ₀;
                       M/L IMF dependence
FIGURES DOCUMENTED:    ISM phase/filling-factor description;
                       Lyα forest/Gunn–Peterson description
IMPORTANT CONCEPTS ESTABLISHED: ISM multiphase quantitative
                       structure; 21-cm as Galaxy mapper; CO as H₂
                       tracer; dust extinction/emission/PAH roles;
                       maser population inversion; Strömgren sphere;
                       PDR interface physics; SNR evolution +
                       hadronic acceleration evidence; Lyα forest as
                       IGM probe; WHIM as missing-baryon reservoir;
                       galaxy classification taxonomy; IMF
                       universality debate
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 7 §7.10 (star formation
                       laws) through §7.14 (AGN unification) per TOC
                       plan
NEXT INSTALLMENT:      PHYS-D31-Inst-10.md — Part 7 §7.10–7.14
                       (star formation, quenching/environment,
                       mergers, clusters, luminosity functions, AGN
                       classes/accretion/jets/unification/feedback)
```
