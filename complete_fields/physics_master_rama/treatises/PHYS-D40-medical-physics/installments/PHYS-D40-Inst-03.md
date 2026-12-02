---
title: "PHYSICS DOMAIN 40 — MEDICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D40
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 40
domain_title: Medical Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "90,000"
actual_word_count: "7,409 (this installment, verified by wc -w; cumulative in continuity record)"
completion_status: "IN PROGRESS — Installment 3"
academic_level: "Postgraduate / research monograph; assumes university physics"
prerequisite_knowledge: "Classical electromagnetism, quantum mechanics (introductory), nuclear decay,"
---
# PHYSICS DOMAIN 40 — MEDICAL PHYSICS

```
DOCUMENT ID:            PHYS-D40
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          40
DOMAIN TITLE:           Medical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      90,000
ACTUAL WORD COUNT:      7,409 (this installment, verified by wc -w; cumulative in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes university physics
PREREQUISITE KNOWLEDGE: Classical electromagnetism, quantum mechanics (introductory), nuclear decay,
                        calculus and differential equations, basic statistics and probability
PRIMARY SUBJECTS:       Radiation dosimetry, radiotherapy physics, medical imaging physics,
                        nuclear medicine physics, ultrasound physics, MRI physics,
                        radiation protection and health physics
RELATED DOMAINS:        PHYS-D11, D12, D14, D15, D20, D23, D38, D41, D42, D44, D45
MATHEMATICAL REQUIREMENTS: Exponential attenuation and decay laws; Fourier analysis;
                        Poisson statistics; variational optimization; Monte Carlo methods;
                        k-space formalism; cavity theory
EXPERIMENTAL REQUIREMENTS: None assumed; experimental and protocol material developed in Parts 8–9
PRIMARY SOURCES:        ICRU Reports 38, 60; ICRP Publications 60, 103, 116;
                        IAEA TRS-398; AAPM task-group reports
SECONDARY SOURCES:      Khan; Podgorsak (IAEA handbook); Bushberg; Cherry/Sorenson/Phelps;
                        Attix; Cember & Johnson; Hall & Giaccia; Joiner & van der Kogel;
                        Haacke; McRobbie; Kremkau; Zagzebski; ter Haar
KNOWN LIMITATIONS:      Installments 4–14 pending; Parts 4–14 incomplete;
                        Part 3 completed in full within this installment
NEXT INSTALLMENT:       PHYS-D40-Inst-04.md (Part 4 — mathematical foundations)
```

**Installment:** 03 · **Parts covered:** Part 3 (complete — §§3.1–3.11) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM §S2; sources cited as [D40-Bnn] against `plan/BIBLIOGRAPHY.md`. Continuity with Installments 1–2: Part 1 scope and Part 2 history are complete; this installment codifies the quantitative vocabulary that Parts 4–9 will develop.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

Part 3 is the vocabulary pass. Every quantity defined here will be *used* — with its units, assumptions, and limits — in Parts 4–9; the purpose of this part is to fix meanings precisely enough that no later argument depends on an ambiguous term. Three conventions govern the part. First, SI units are primary (meter, kilogram, second, joule, becquerel, gray, sievert); legacy units (centimeter, gram, roentgen, rad, rem) appear only in worked unit conversions and historical context. Second, every quantity is stated with its *operational definition* — the measurable proxy (ionization in air, energy deposition in a detector) — because medical physics is, at its core, the discipline of relating such proxies to physical quantities of interest. Third, where the field itself tolerates loose usage (kerma vs dose, activity vs dose rate), the distinction is stated explicitly and the misconception is catalogued in §3.11.

## 3.1 Radiation taxonomy

### 3.1.1 Ionizing vs non-ionizing radiation

Radiation is classified operationally by whether a single quantum or particle interaction can eject an electron from an atom with enough kinetic energy to produce further ionization. **Ionizing radiation** — photons above ~10 eV (X-rays, γ-rays, ultraviolet at the short-wavelength edge) and all energetic charged particles (electrons, α, protons, heavy ions) and neutrons — produces secondary electrons with keV–MeV kinetic energies that themselves ionize matter, creating the ionization tracks on which all dosimetry ultimately rests [D40-B67, B70, Level A]. **Non-ionizing radiation** — radiofrequency fields, microwaves, visible/IR light, ultrasound — transfers energy through mechanisms (dielectric heating, photochemical excitation, acoustic pressure) that do not, by definition, produce free electrons; its biological effects arise from bulk heating, mechanical stress, or resonance rather than from ionization tracks [D40-B83, B87, Level A].

The boundary is quantitative, not categorical. The ionization threshold in water is ~12.6 eV (the first electronic excitation/ionization gap is lower, but free-electron production requires roughly this energy); photons below it are classed non-ionizing even when their photons carry tens of eV. The clinical consequence is that "non-ionizing" does not mean "safe" — it means *safe by a different mechanism*: RF heating governed by SAR (§3.8.5), ultrasound mechanical and thermal indices (§3.9, §3.11.2). The taxonomy therefore does not partition hazards, only physics.

### 3.1.2 Particulate radiation (α, β, n, p)

Particulate radiation comprises massive projectiles classified by charge and mass:

- **α particles** are helium-4 nuclei (charge +2e, mass ~3727 MeV/c²) emitted in α-decay of heavy nuclei (Ra-226, U-238, Pu-239). Typical energies 4–9 MeV; in tissue they travel only tens of micrometers with extremely high LET (~50–200 keV/μm), producing dense ionization tracks. External α is harmless (stopped by skin/clothing); internal α is among the most hazardous radiations because of its energy deposition per unit track length [D40-B91, Level A].
- **β particles** are electrons (β⁻) or positrons (β⁺) from β-decay of radionuclides (¹⁴C, ³²P, ¹⁸F). Continuous energy spectra ending at the endpoint energy (e.g., ¹⁸F β⁺ endpoint 635 keV, mean ~250 keV); ranges in tissue are millimeters to centimeters. β⁻ and β⁺ are *directly* ionizing — they carry charge — but they are light, so their tracks are sparse and low-LET (roughly 0.2–2 keV/μm), and they produce bremsstrahlung when decelerated in high-Z media [D40-B91, Level A].
- **Neutrons** are uncharged massive particles (mass ~939.6 MeV/c²) produced in nuclear reactions — fission, (α,n), photoneutrons near high-Z shielding, and accelerator photoneutron production. Because they carry no charge, they do not directly ionize; they slow by elastic/inelastic scattering and are captured, with the *secondary charged particles* (recoil protons, α from ¹⁰B(n,α), fission fragments) doing the ionizing. Neutron dosimetry is therefore a two-step problem — fluence-to-dose conversion coefficients are tabulated per neutron energy and tissue — and is dominated by recoil protons for fast neutrons [D40-B91, Level A].
- **Protons and heavy ions** are charged hadrons used directly in therapy (proton therapy, carbon-ion therapy). They are directly ionizing with energy-dependent LET rising toward the Bragg peak (§3.6.1, Part 5) [D40-B78, B95, Level A].

### 3.1.3 Photon radiation (X-rays, γ-rays)

Photons are the workhorse of diagnostic and most therapeutic radiation. The distinction between **X-rays** and **γ-rays** is historical, not physical: convention assigns "X-ray" to photons produced by electronic transitions or bremsstrahlung outside the nucleus (Coolidge tube, linac target) and "γ-ray" to photons from nuclear transitions (radioactive decay). The distinction matters administratively — regulatory frameworks treat machine-produced and accelerator-produced photons identically but name them differently — and is sometimes blurred when electron-capture or pair-annihilation photons (511 keV) are involved. Physically, both are massless quanta characterized by energy E = hν; for 100 keV photons ν ≈ 2.4×10¹⁶ Hz [Level A].

The photon interaction mechanisms with matter are photoelectric absorption, Compton scattering, pair production, and Rayleigh (coherent) scattering, with dominance determined by photon energy and absorber Z — the quantitative machinery is Part 4, §4.2. At diagnostic energies (20–150 keV), photoelectric and Compton dominate; at therapy energies (1–25 MeV), Compton dominates until pair production opens above 1.022 MeV; at 511 keV annihilation photons, Compton dominates overwhelmingly, which is why PET attenuation correction uses 511-keV coefficients [D40-B67, B69, Level A].

### 3.1.4 Directly vs indirectly ionizing radiation

A **directly ionizing** particle is one that carries electric charge and therefore interacts with atomic electrons via the Coulomb force at every step along its path — α, β, p, heavy ions, and recoil nuclei. Its energy loss per unit path length (stopping power) is continuous and large, producing a characteristic track with a Bragg-curve-like depth-dose profile [Level A]. An **indirectly ionizing** particle is neutral — photons and neutrons — which transfer energy in discrete interactions (photoelectric absorption, Compton scatter, pair production; neutron scattering and capture) that *create* secondary charged particles which then do the ionizing. The depth-dose profile of indirectly ionizing radiation is qualitatively different: photons attenuate exponentially (no Bragg peak), and the dose at depth is dominated by secondary-electron buildup followed by exponential falloff (Part 4, §4.4). This distinction — continuous energy loss vs discrete energy-transfer events — is the deepest structural difference in radiation dosimetry and explains why photon and particle therapy require different planning paradigms (Part 9).

## 3.2 Dosimetric quantities

Dosimetry is the quantitative estimation of energy deposition. The quantities form a hierarchy from *incident* energy (fluence) through *transferred* energy (kerma) to *absorbed* energy (dose), with each step adding an interaction coefficient and an assumption. The definitions below follow ICRU Report 60 conventions [D40-B37, Level A].

### 3.2.1 Fluence Φ and fluence rate

**Fluence** Φ is the number of particles (or photons) crossing a sphere of unit cross-sectional area: Φ = ∫ φ(r⃗,Ω) dΩ integrated over all directions, with units m⁻² (or cm⁻² in legacy literature). Fluence is directionally integrated — it does not depend on beam direction and is well-defined in scattered fields where a planar fluence rate would be ambiguous. The **fluence rate** φ̇ (or Ė-style notation varies; we write dΦ/dt) has units m⁻² s⁻¹. For a parallel beam, fluence equals planar fluence; for isotropic fields the distinction matters and the spherical definition is the correct one [D40-B92, Level A].

### 3.2.2 Energy fluence Ψ

**Energy fluence** Ψ is the fluence weighted by particle energy: Ψ = ∫ E φ(E) dE, with units J m⁻². It is the first quantity that connects "how many particles" to "how much energy arrives." For monoenergetic photons, Ψ = E·Φ. Energy fluence is the bridge between particle fluence and energy deposition: kerma and dose are both obtained by multiplying Ψ by an interaction coefficient [Level A].

### 3.2.3 Kerma K

**Kerma** (kinetic energy released per unit mass) K is the energy transferred from the uncharged primary radiation to charged secondary particles, per unit mass of medium: K = Ψ · (μ_tr/ρ), where μ_tr/ρ is the mass energy-transfer coefficient of the medium for the primary radiation. Units: J kg⁻¹ = gray. Kerma is defined at a *point* for uncharged primary radiation and represents energy *released*, not necessarily *absorbed* — the distinction between release and absorption is exactly the buildup effect: kerma is maximal where fluence is maximal, while dose is lower at the surface because secondary electrons have not yet been created in equilibrium [D40-B92, B67, Level A].

### 3.2.4 Absorbed dose D

**Absorbed dose** D is the fundamental dosimetric quantity: the mean energy imparted to matter per unit mass at a point, D = dε̄/dm, units J kg⁻¹ = gray (1 Gy = 1 J/kg = 100 rad). Dose is defined for *any* radiation — charged or uncharged — and includes all energy deposited locally, including that carried away by bremsstrahlung and Auger electrons (the mass energy-*absorption* coefficient μ_en/ρ excludes escaping radiative energy; dose under charged-particle equilibrium equals collision kerma K_col = Ψ·(μ_en/ρ) [Level A]). The distinction D vs K_col matters wherever CPE fails — in the buildup region of megavoltage photon beams, in the distal falloff of proton beams, and in small-field dosimetry where lateral electron equilibrium is lost (Part 4, §4.6; Part 8, §8.5) [D40-B92, B70, Level A].

### 3.2.5 Exposure X

**Exposure** X is a legacy quantity retained for radiation-protection and some calibration contexts: the ionization produced in air by photons (or neutrons in some conventions) per unit mass of air, X = dQ/dm_air, units C kg⁻¹ (modern) or roentgens (1 R = 2.58×10⁻⁴ C kg⁻¹, defined by ICRU 1928/38 convention [D40-B32, Level A]). Exposure is *not* a dose: it measures ionization in air, not energy deposition in tissue, and it is defined only for indirectly ionizing radiation (photons, neutrons). The conversion X → dose requires the W-value of air (mean energy per ion pair, 33.97 J C⁻¹, a CODATA-grade constant [Level A]) and a tissue-to-air ratio that depends on photon energy and tissue composition. **Worked Example 3.1** below executes this conversion with unit checks.

### 3.2.6 Relationships and limits of each quantity

The chain Φ → Ψ → K → D (for uncharged radiation, under CPE) and Φ → D (directly for charged particles, where "fluence-to-dose" coefficients already integrate stopping power) is summarized in Table 3.1 of §3.10. Each link has a domain of validity: fluence is always defined but rarely measurable directly; Ψ requires energy-resolved fluence measurement; K requires knowledge of μ_tr/ρ and is only meaningful for uncharged primaries; D is the quantity that matters clinically but is the hardest to measure absolutely — it requires calibrated detectors, correction factors (temperature, pressure, humidity, electrometer calibration, recombination, polarity, field-size, energy dependence — Part 8, §8.2), and traceability to primary standards (free-air chambers for photons, calorimeters for protons/heavy ions) [D40-B38, B51, Level A]. The practical discipline of converting a measured detector reading to absorbed dose — the AAPM TG-51 protocol for photons and TG-51-style protocols for electrons (TG-51, TG-106) and protons — is the operational core of clinical dosimetry [D40-B39, B43, Level A]. A further subtlety deserves emphasis at this vocabulary stage: the quantities above are *point* quantities — defined in the limit of vanishing detector volume — whereas every real measurement averages over a finite detector, finite time, and finite beam area. The formal apparatus for relating the two is Bragg–Gray cavity theory (§3.10 context; full treatment in Part 5, §5.3 and Part 8, §8.1), which derives the ratio of dose in medium to dose in the cavity from the ratio of mass energy-absorption coefficients and the cavity-size restriction. The Spencer–Attix extension (Attix 2004 [D40-B92, Level A]) refines this by separating "slow" secondary electrons (tracked explicitly) from "fast" δ-rays (treated as escaping). For the terminology layer, the essential point is that *every* reported dose is a cavity-theory output: "absorbed dose to water" is an inference from "ionization measured in an air cavity," justified by theory and calibrated against primary standards — a chain of inference, not a direct readout.

**Worked Example 3.1 — exposure to absorbed dose with unit checks.** A calibration laboratory reports an X-ray beam quality in terms of exposure. Compute the corresponding absorbed dose to water at the reference point, stating every assumption. *Setup:* exposure X = 1.00 R = 2.58×10⁻⁴ C kg⁻¹ of air; W_air = 33.97 J C⁻¹ (mean energy imparted per unit charge released in air). *Step 1 — kerma in air:* energy released per unit mass of air = X·W_air = 2.58×10⁻⁴ × 33.97 = 8.77×10⁻³ J kg⁻¹ = 8.77 mGy. This is the collision kerma in air (≈ dose in air under CPE). *Step 2 — tissue conversion:* dose in water at the same point for low-energy photons is approximately the air kerma multiplied by a mass energy-absorption coefficient ratio (μ_en/ρ)_water/(μ_en/ρ)_air ≈ 1.0–1.1 for 60–150 kVp beams [Level B — the exact ratio is tabulated in TG-51 and ICRU 37; the ratio approaches 1 at higher energies]. Adopting ≈1.05 gives D_water ≈ 9.2 mGy for 1 R under these assumptions — the classic "1 R ≈ 10 mGy" rule of thumb, which holds only for low-energy photons and breaks down above ~1 MeV where Compton dominance makes the ratio → electron-density-weighted values near 1.0 and below where photoelectric Z-dependence makes the ratio energy- and tissue-specific [Level A for the physics; Level B for the numeric factor]. *Unit check:* C kg⁻¹ × J C⁻¹ = J kg⁻¹ = Gy ✓; the result is in mGy, consistent with diagnostic-dose magnitudes. *Caveat:* modern calibration bypasses exposure entirely — TG-51 measures absorbed dose to water directly in a water phantom — so exposure is now primarily a protection-quantity concept (§3.4) [D40-B39, B60, Level A].

## 3.3 Dose descriptors in therapy

### 3.3.1 Physical dose vs biologically effective dose

The **physical dose** D (Gy) is the energy-deposition quantity of §3.2.4 — it knows nothing about fractionation, dose rate, tissue type, or oxygenation. The **biologically effective dose** (BED) is a phenomenological construct that maps a fractionated regimen onto an equivalent total dose delivered in infinitely small fractions: BED = nd(1 + d/(α/β)) for n fractions of dose d, where α/β is the tissue-specific parameter of the linear-quadratic model (§3.6.4, Part 6 §6.6). BED has units of Gy but is *not* a physical dose — it is a biological-effect index used for plan comparison, isoeffect calculations, and normalization of heterogeneous fractionation schemes. The **equivalent dose in 2 Gy fractions** (EQD2) rescales BED to the standard fraction size: EQD2 = BED/(1 + 2/(α/β)). Both descriptors require an assumed α/β — which is itself uncertain within ~±30–50% for most tissues — so they are comparison tools, not predictions [D40-B26, B27, B79, Level A for the LQ framework; Level B for typical α/β values].

### 3.3.2 Dose-volume histograms (DVH)

The **differential dose-volume histogram** gives the fractional volume of a structure receiving at least dose D (cumulative) or exactly dose D (differential): V(D) = volume fraction with dose ≥ D. The DVH compresses a three-dimensional dose distribution into a one-dimensional function that is directly comparable across plans and is the standard input to normal-tissue complication probability (NTCP) models (§3.4, Part 9 §9.6). Its limitations are structural: the DVH discards spatial information — two plans with identical DVHs can have very different dose distributions — so DVH-based metrics (D95, Dmax, V20Gy) must be interpreted with awareness of what the histogram cannot see [D40-B103, B104, Level A].

### 3.3.3 Conformality indices

Because physical dose is a distribution, not a number, therapy planning requires scalar quality metrics. The **conformality index** CI = V_prescription/V_PTV measures how tightly the prescription isodose conforms to the planning target volume (CI = 1 ideal); the **homogeneity index** HI = (D_max − D_min)/D_prescription quantifies dose uniformity within the target; the **gradient index** GI = V_50%/V_prescription measures falloff sharpness (crucial for radiosurgery and SRS/SBRT). These indices encode the therapeutic ratio — tumor coverage versus normal-tissue sparing — and their formal optimization is the subject of Part 9, §9.4 [D40-B9, B10, Level B as formal definitions; Level C for clinical threshold values].

## 3.4 Equivalent and effective dose

### 3.4.1 Equivalent dose H_T = Σ w_R·D_T

**Equivalent dose** H_T to organ/tissue T is the absorbed dose weighted by radiation type: H_T = Σ_R w_R · D_{T,R}, where D_{T,R} is the absorbed dose from radiation type R and w_R is the radiation weighting factor. Current ICRP 103 values: w_R = 1 for photons (X, γ), electrons, muons, and β⁻/β⁺; w_R = 2 for protons and charged pions; w_R = 20 for α particles, fission fragments, and heavy ions; for neutrons, w_R is a continuous function of neutron energy ranging from ~2.5 (epithermal/low-energy neutrons) to ~20 (fast neutrons), rather than a single value [D40-B57, ICRP 103, Level A]. Units: sievert (Sv); for photons/electrons H_T = D_T numerically, so the sievert is operationally the gray for low-LET radiation — a fact that generates the misconception catalogued in §3.11.3.

### 3.4.2 Effective dose E = Σ w_T·H_T

**Effective dose** E = Σ_T w_T · H_T sums equivalent doses over organs weighted by radiosensitivity: E = Σ_T w_T Σ_R w_R D_{T,R}. The tissue weighting factors w_T (ICRP 103, 2007) sum to unity and reflect population-averaged detriment — fatal cancer + non-fatal cancer + heritable effects — not individual risk: bone marrow, colon, lung, stomach, breast each w_T = 0.12; bladder, esophagus, liver, thyroid each 0.04; skin, bone surface, brain, salivary glands each 0.01; remainder tissues 0.12; gonads 0.08 [D40-B57, Level A]. E is expressed in sieverts and is the currency of radiation protection and population dose comparison — it is *not* appropriate for individual clinical dose assessment, where organ doses and NTCP models are used instead (Level B for this boundary; see §3.11).

### 3.4.3 ICRP tissue weighting evolution

The tissue weighting factors have evolved through three ICRP recommendations: ICRP 26 (1977) introduced effective dose with w_T based on a reference population; ICRP 60 (1990) revised w_T using updated detriment models — notably raising breast to 0.05 and colon/lung/red-marrow to 0.12, gonads to 0.20; ICRP 103 (2007) added brain and salivary glands, split "remainder" into defined tissues, and set gonads to 0.08 [D40-B56, B57, Level A]. The evolution is not cosmetic: each revision changed regulatory dose limits' effective meaning, illustrating that even the most "fundamental" protection quantity is a living convention tied to epidemiological evidence. For medical physics, the practical content is that E is a *policy* quantity — useful for comparing procedures and populations, misleading if applied to an individual's clinical management [Level B].

**Worked Example 3.2 — equivalent dose for mixed radiation.** A worker receives 0.5 Gy absorbed dose from α particles and 0.5 Gy from photons uniformly to the lung (w_T,lung = 0.12). Equivalent dose to lung: H_T = (20)(0.5) + (1)(0.5) = 20×0.5 + 1×0.5 = 10.0 + 0.5 = 10.5 Sv. If this were the only irradiated tissue and we crudely assign effective dose E ≈ w_T·H_T = 0.12 × 10.5 = 1.26 Sv — recognizing that real effective dose requires organ-by-organ H_T across all organs and that this toy calculation violates uniform-whole-body assumptions. *Unit check:* Gy × dimensionless w_R = Sv ✓. *Lesson:* a modest physical dose of high-LET radiation produces an order-of-magnitude larger equivalent dose — the reason α-emitters dominate internal-hazard inventories despite small activities [D40-B57, B91, Level A].

## 3.5 Radioactivity quantities

### 3.5.1 Activity A and specific activity

**Activity** A = λN is the decay rate of a radionuclide sample, measured in becquerels (1 Bq = 1 s⁻¹; the legacy unit curie, 1 Ci = 3.7×10¹⁰ Bq, persists in clinical practice — e.g., Tc-99m doses are still ordered in mCi). λ = ln2/T½. **Specific activity** is activity per unit mass of the element (Bq g⁻¹) or per mole — it quantifies how "hot" a radionuclide preparation is and determines achievable specific activity in radiopharmaceutical synthesis; carrier-free vs carrier-added production is a nuclear-medicine supply-chain concern developed in Part 7, §7.9 [D40-B69, Level A].

### 3.5.2 Cumulated activity Ã

**Cumulated activity** Ã = ∫₀^∞ A(t) dt is the time-integral of activity in a source organ — the total number of decays that will ever occur there (units Bq·s = number of disintegrations). For a source with physical decay constant λ_p and biological elimination λ_b, effective λ_eff = λ_p + λ_b, and Ã = A₀/λ_eff (if uptake is instantaneous). Ã is the input to the MIRD dosimetry formalism (Part 7, §7.10): organ absorbed dose D(r_T) = Σ_S Ã_S · Σ Δ_i φ_i(r_T←r_S)/m_T — cumulated activity times equilibrium dose constant times absorbed fraction, divided by mass [D40-B64, B65, Level A].

### 3.5.3 Time-integrated activity coefficient

The **time-integrated activity coefficient** ã = Ã/A₀ (units s, or hours in clinical practice) normalizes cumulated activity to administered activity, removing dependence on the administered amount. It is the quantity actually tabulated in MIRD phantom dose tables and is what makes patient-specific dosimetry transferable: measure the patient's time-activity curve, compute ã, look up S-values. The distinction between Ã (absolute, patient-specific) and ã (normalized, phantom-based) parallels the distinction between organ dose (patient-specific) and S-value (reference-phantom) — the two sides of the MIRD equation [D40-B64, Level A].

## 3.6 Radiobiological concepts (physics level)

The physics–biology interface is deep; this treatise owns the *physical* layer — the dose descriptors and interaction parameters — while the molecular biology of DNA repair belongs to D38. What follows are the physics-level concepts.

### 3.6.1 LET (linear energy transfer)

**Linear energy transfer** L is the energy transferred per unit track length, L = dE/dx, conventionally in keV μm⁻¹ (restricted LET L_Δ excludes energy transfers above Δ, usually 100 eV, to separate "local" from "penumbra" dose). LET is the primary physical correlate of biological effectiveness: low-LET radiation (X-rays, γ, β; L ~0.2–3 keV/μm) produces sparse ionization along the track; high-LET radiation (α, neutrons, carbon ions near the Bragg peak; L ~50–200+ keV/μm) produces dense, clustered damage that is harder to repair. LET varies along a charged particle's track — rising toward the end of range (the Bragg curve) — so a single "LET" for a therapy beam is a spectrum, not a number [D40-B79, B92, Level A]. Two further qualifications are essential. First, LET is defined for *charged* particles; for photons and neutrons the operative quantity is the LET of the *secondary* charged particles they produce — which is why photon LET is usually quoted as an effective or spectrum-averaged value. Second, the biological-relevance boundary is not sharp: the transition from "low-LET" to "high-LET" behavior in repairability occurs over a broad LET range (~10–100 keV/μm) rather than at a single threshold, and the exact position depends on the biological endpoint — a subtlety that Part 6 develops quantitatively [D40-B79, Level B].

### 3.6.2 RBE (relative biological effectiveness)

**RBE** is the ratio of doses producing equal biological effect: RBE = D_reference/D_test at a specified effect level (e.g., 10% survival). For photons as reference, RBE ranges from ~1 (low-LET photons at high dose per fraction) to ~3–4 (photons at very low dose per fraction — the "low-dose RBE" is debated, Level B) to ~20–100 for α particles at high LET. RBE is *not* a constant: it depends on dose level, dose rate, fractionation, tissue type, and oxygenation — which is why it cannot be collapsed into a single number like w_R (§3.4). Clinical proton therapy uses a generic RBE of 1.1 — an approximation whose validity is actively contested (Part 9, §9.7; Level B for the approximation, Level C for its clinical adequacy) [D40-B95, B96, Level B].

### 3.6.3 OER (oxygen enhancement ratio)

**OER** = (dose required under hypoxia)/(dose required under normoxia) for equal effect. For low-LET radiation, OER ≈ 2.5–3 (tumor hypoxia roughly triples the dose needed); for high-LET radiation (α, carbon at Bragg peak), OER → 1 because dense ionization produces damage that does not require oxygen fixation. OER is the physical basis for combining radiotherapy with hypoxia-modifying agents and for the rationale that high-LET therapy may be advantageous in hypoxic tumors — a hypothesis with mixed clinical evidence (Level B) [D40-B79, Level A for the physics; Level C for clinical magnitude].

### 3.6.4 α/β ratio as phenomenological parameter

The **α/β ratio** is the dose at which linear (αD) and quadratic (βD²) components of the LQ survival model contribute equally: S = exp(−αD − βD²). It is determined experimentally from fractionation studies — splitting a dose into two fractions separated by complete repair and measuring the "shoulder" of the survival curve. Typical values: tumors ~10 Gy (head/neck, cervix), prostate ~1.5 Gy (debated, Level B), late-responding normal tissues ~2–4 Gy (spinal cord ~2, lung ~4, kidney ~2.5). The α/β is not a fundamental constant — it is a fit parameter of a phenomenological model — but it is the single most-used parameter in fractionation design (§3.3.1) [D40-B26, B27, B79, Level B].

### 3.6.5 Repair halftime

**Repair halftime** T½_rep is the time for half of sublethal damage to be repaired between fractions. For most tissues it is ~0.5–2 hours; incomplete repair occurs when fraction intervals are shorter than ~4–6 T½_rep, requiring incomplete-repair corrections in BED calculations (Thames 1985 model [D40-B26, Level A]). The halftime is a physical-chemical parameter — it reflects enzymatic repair kinetics — but it enters dosimetry through the time structure of the treatment course: overall treatment time, interfraction interval, and dose rate all modulate biological effect independently of physical dose [D40-B79, Level B].

## 3.7 Imaging terminology

Imaging physics shares dosimetric quantities but adds a vocabulary of resolution and noise. The four canonical metrics — spatial, contrast, noise resolution and the MTF/DQE formalism — are developed for radiography and CT in Part 4, §4.7 and applied to each modality in Parts 7–10.

### 3.7.1 Spatial resolution

**Spatial resolution** is the minimum separation at which two point objects are distinguishable. It is quantified by the **modulation transfer function** (MTF): MTF(f) = modulation of a sinusoidal test pattern of spatial frequency f, normalized to 1 at f = 0. MTF is the Fourier transform of the point-spread function (PSF) and is the standard way to specify imaging-system blur. Limiting resolution (the frequency at which MTF falls to a threshold, e.g., 5% or 10%) is the familiar "line pairs per mm" figure; in CT it is expressed as the modulation transfer at a given slice thickness and reconstruction kernel [D40-B70, Level A].

### 3.7.2 Contrast resolution

**Contrast resolution** is the minimum difference in subject contrast (attenuation, signal intensity) detectable above noise. It is limited by noise and by the system's contrast-transfer behavior — two objects with different attenuation but similar size may be indistinguishable if noise swamps the difference. Contrast resolution is what makes low-contrast lesions (liver metastases, small pulmonary nodules) the limiting factor in CT and radiography, and it is the quantity that dose reduction degrades [Level B].

### 3.7.3 Noise resolution

**Noise resolution** is the ability to distinguish signal from statistical fluctuation. In radiography and CT, quantum noise dominates — the Poisson statistics of photon counting — and noise resolution improves as the square root of photon fluence (SNR ∝ √N). This square-root law is the fundamental constraint on dose reduction: halving dose reduces SNR by √2 ≈ 0.71, and iterative reconstruction can partially recover SNR at the cost of resolution and potential bias [D40-B70, Level A].

### 3.7.4 Modulation transfer function (MTF)

MTF is defined formally above (§3.7.1) and deserves separate treatment because it is the canonical measure of imaging-system performance: MTF(f) = |FT{PSF}| normalized to unity at zero frequency. A perfect system has MTF = 1 for all f; real systems show MTF falling with f, with the rate of falloff determined by focal-spot size (radiography), detector element size (CT), slice thickness (CT z-axis), and reconstruction kernel (CT). MTF is measured with bar-pattern or edge techniques and is the quantity that treatment-planning-system commissioning uses to specify CT scanner performance for radiotherapy [D40-B70, B49, Level A].

### 3.7.5 Detective quantum efficiency (DQE)

**DQE** = (SNR_out/SNR_in)² at the same incident quanta — the fraction of incident photons' information that survives the detection chain. DQE ranges from ~0.3–0.8 for modern flat-panel detectors, ~0.9 for photon-counting detectors (ideal), and is the figure of merit for comparing detector technologies. DQE is the product of quantum efficiency (fraction of photons absorbed) and the information-preservation efficiency of the readout chain; it is why photon-counting CT is pursued — it approaches the quantum limit that energy-integrating detectors cannot [D40-B70, Level A for definition; Level B for typical values].

### 3.7.6 Contrast-to-noise ratio

**CNR** = (S_target − S_background)/σ_noise is the clinical figure of merit: it combines contrast resolution and noise resolution into a single detectability metric. CNR ≥ ~3–5 is the conventional threshold for reliable lesion detection (task-dependent, Level B). CNR is what the radiologist actually perceives, and it is the quantity that AI-based lesion detection algorithms optimize — making it the bridge between physics metrics and clinical outcomes [Level B]. The four metrics are not independent: dose reduction trades SNR (and hence CNR) against patient risk; reconstruction algorithms trade resolution against noise; detector technology trades DQE against cost and complexity. The medical physicist's role in imaging QA is to measure each metric separately — because a system can have excellent MTF but poor DQE, or high DQE but poor CNR for a specific task — and to report them in the units and conventions of the relevant standard (AAPM Report 233 for CT, IEC standards for fluoroscopy, ACR accreditation criteria for radiography) [D40-B49, Level A].

## 3.8 MRI terminology

MRI physics is a distinct vocabulary built on nuclear magnetic resonance, Fourier encoding, and relaxation. The terms below are prerequisites for Parts 5 and 10.

### 3.8.1 T1, T2, T2*, PD relaxation times

**T1** (spin-lattice or longitudinal relaxation) is the time constant for recovery of longitudinal magnetization M_z toward equilibrium after RF excitation — typically 300–2000 ms in tissues at 1.5T, shorter at higher field. **T2** (spin-spin or transverse relaxation) is the decay of transverse magnetization M_xy due to spin-spin interactions — typically 30–150 ms, roughly 10× shorter than T1. **T2*** includes additional dephasing from magnetic-field inhomogeneity (T2* ≤ T2 always). **Proton density** (PD) weighting reflects the concentration of mobile protons — the third contrast mechanism. These relaxation times are the tissue-contrast parameters of MRI: T1-weighting highlights fat (short T1), T2-weighting highlights fluid/edema (long T2), PD-weighting highlights anatomy [D40-B81, B83, Level A].

### 3.8.2 k-space

**k-space** is the Fourier-domain representation of the image: each point in k-space encodes a spatial-frequency component of the object, and the image is obtained by inverse Fourier transformation. k-space coordinates k_x, k_y are determined by gradient amplitude and duration; the center of k-space encodes contrast (low spatial frequencies), the periphery encodes resolution (high spatial frequencies). Filling k-space is the acquisition problem — Cartesian, radial, spiral trajectories each have different motion sensitivity and coverage speed; undersampling k-space (parallel imaging, compressed sensing) is the acceleration strategy [D40-B82, B30, B31, Level A].

### 3.8.3 TR/TE/TI parameters

**TR** (repetition time) is the time between successive RF excitations of the same slice; it controls T1 weighting (short TR → T1 contrast). **TE** (echo time) is the time between excitation and signal readout; it controls T2/T2* weighting (long TE → T2 contrast). **TI** (inversion time) is the delay after a 180° inversion pulse before readout; it controls inversion-recovery contrast (used for FLAIR, STIR, MPRAGE). These three parameters are the knobs of sequence design: by choosing TR/TE/TI and flip angle, the sequence designer selects which tissue properties dominate contrast [D40-B83, Level A].

### 3.8.4 Flip angle α

**Flip angle** α is the angle through which the net magnetization vector is rotated by the RF pulse about the transverse axis. α = 90° tips M_z fully into the transverse plane (maximum signal, full saturation); α < 90° leaves residual longitudinal magnetization, enabling steady-state sequences (GRE, bSSFP) and reducing SAR. α = 180° inverts M_z (used in inversion recovery). Flip angle is the fourth contrast knob alongside TR/TE/TI and is the primary SAR-control parameter (§3.8.5) [D40-B83, Level A].

### 3.8.5 SAR (specific absorption rate)

**SAR** is the RF power absorbed per unit mass of tissue, in W kg⁻¹ — the MRI safety quantity governing heating. Whole-body SAR limits (IEC 60601-2-33): normal mode ≤ 2 W/kg averaged over 6 min, first level ≤ 4 W/kg; local SAR (head/torso/extremities) has separate limits. SAR ∝ B₁²·f²·(tissue conductivity) — it scales with field strength squared, which is why 3T and 7T systems have much tighter SAR constraints and why parallel transmission and variable-rate pulses are active research areas [D40-B83, B66-adjacent, Level A for definition; Level B for limits].

### 3.8.6 Parallel imaging factor

**Parallel imaging** uses multiple receiver coils to undersample k-space by a factor R (the acceleration/parallel-imaging factor): instead of N phase-encoding steps, only N/R are acquired, and the missing data are reconstructed using coil sensitivity profiles. R = 2 is routine; R = 4–8 is possible but degrades SNR (∝ √(R−1)/R penalty, roughly) and can amplify artifacts. The technique — SENSE [D40-B30] and GRAPPA [D40-B31] are the two canonical reconstructions — is the dominant MRI acceleration method and is essential for real-time and high-resolution applications [Level A].

## 3.9 Ultrasound terminology

Ultrasound physics is acoustic, not electromagnetic; its terminology reflects wave propagation, impedance matching, and Doppler shift.

### 3.9.1 Acoustic impedance Z = ρc

**Acoustic impedance** Z = ρc (density × speed of sound) determines how much of an incident wave is reflected at an interface: reflection coefficient R = ((Z₂−Z₁)/(Z₂+Z₁))² for normal incidence. Soft tissue has Z ≈ 1.5 MRayl (megareyls, 10⁶ kg m⁻² s⁻¹); air has Z ≈ 0.0004 MRayl — the huge impedance mismatch is why air cannot be imaged directly and why gel/stand-off is required. Bone (Z ≈ 6–7 MRayl) strongly reflects, shadowing deeper structures. Impedance is the fundamental contrast mechanism of B-mode ultrasound [D40-B86, B87, Level A].

### 3.9.2 Attenuation coefficient

**Attenuation** in tissue combines absorption and scattering, conventionally expressed in dB cm⁻¹ MHz⁻¹ — approximately 0.5–1.0 for soft tissue, rising with frequency. The frequency dependence creates the fundamental trade-off of ultrasound: higher frequency gives better resolution (shorter wavelength λ = c/f) but faster attenuation (less penetration). This is why cardiac imaging uses 2–4 MHz (deep penetration, moderate resolution) while superficial structures use 7–15 MHz (high resolution, shallow depth) [D40-B86, Level A].

### 3.9.3 Harmonic imaging

**Harmonic imaging** transmits at fundamental frequency f₀ but receives at 2f₀ (or higher). Tissue nonlinearity generates harmonics as the wave propagates; since harmonic generation is stronger in regions of higher pressure (near-field artifacts, clutter), receiving at 2f₀ suppresses near-field clutter and improves contrast resolution in technically difficult patients (obesity, lung-adjacent). It is the standard mode for abdominal and cardiac imaging and is a Level B clinical-maturity claim [D40-B86, Level B].

### 3.9.4 Doppler angle correction

**Doppler ultrasound** measures blood velocity via frequency shift Δf = 2v·f₀·cosθ/c (for a moving scatterer). The cosθ dependence means velocity is only measured along the beam axis; the machine applies an **angle correction** assuming the vessel direction, and errors in θ produce errors in v (a 20° error → ~6% velocity error; 60° error → 50% error). This is why Doppler angle must be kept <60° and why spectral Doppler is operator-dependent — the physics is exact but the geometry is estimated [D40-B86, Level A].

### 3.9.5 Frame rate

**Frame rate** (frames per second, fps) is the temporal resolution of real-time ultrasound — typically 30–60 fps for B-mode, lower for Doppler and 3D/4D. Frame rate is limited by the time-of-flight of the deepest imaged structure (the pulse must return before the next is sent) and by the number of scan lines per frame: frame rate = c/(2·depth·N_lines). Reducing depth or using fewer lines (sector vs linear) increases frame rate; harmonic imaging and compound imaging decrease it. Frame rate is the temporal-resolution parameter analogous to TR/TE in MRI and exposure time in radiography [D40-B86, Level A].

## 3.10 Distinctions table

The table below collects the most-confused quantity pairs with their definitions, units, and the error each distinction prevents. (Table 3.1 — see markdown rendering below.)

| Pair | Quantity A | Quantity B | Key distinction |
|---|---|---|---|
| 3.10.1 | **Kerma K** (J kg⁻¹) | **Absorbed dose D** (J kg⁻¹) | K = energy *released* to charged secondaries; D = energy *imparted* (absorbed). Equal only under charged-particle equilibrium; differ in buildup regions, at interfaces, and in small fields. |
| 3.10.1 | **Exposure X** (C kg⁻¹ air) | **Kerma/Dose** (J kg⁻¹) | X measures *ionization in air*, not energy deposition; defined only for photons/neutrons; requires W-value and tissue conversion to reach dose. |
| 3.10.2 | **Equivalent dose H_T** (Sv) | **Effective dose E** (Sv) | H_T is organ/tissue dose weighted by radiation type (w_R); E sums H_T over organs weighted by radiosensitivity (w_T). H_T is clinical; E is population/protection. |
| 3.10.3 | **LET** (keV μm⁻¹) | **RBE** (dimensionless) | LET is a physical track parameter; RBE is a biological-effect ratio that depends on LET *and* dose, dose rate, fractionation, tissue, oxygenation. High LET does not guarantee high RBE at all dose levels. |
| 3.10.3 | **RBE** (dimensionless) | **OER** (dimensionless) | RBE compares radiation *types* at equal effect; OER compares *oxygenation states* for the same radiation. Both modulate effectiveness but are independent parameters. |
| 3.10.4 | **Activity A** (Bq = s⁻¹) | **Dose rate Ḋ** (Gy s⁻¹) | A counts decays per second in a source; Ḋ is energy deposited per mass per second in tissue. A determines the *maximum possible* dose rate via geometry and attenuation, but dose rate also depends on uptake, biodistribution, and time-activity — two patients with identical administered activity can have very different dose rates. |
| 3.10.5 | **T1** (ms) | **T2** (ms) | T1 is longitudinal recovery (spin-lattice); T2 is transverse decay (spin-spin). T1 ~ 10× T2; T2* ≤ T2 due to field inhomogeneity. Weighting is controlled by TR/TE, not by the relaxation times themselves. |
| 3.10.6 | **Dose** (Gy, J kg⁻¹) | **Fluence** (m⁻²) | Dose is energy per mass *absorbed*; fluence is particle count per area *incident*. Dose = fluence × energy × interaction coefficient; same fluence gives different dose in different materials. |

## 3.11 Common misconceptions catalog

### 3.11.1 "Rad-safe" claims debunked

The historical "radium water," "radium cosmetics," and "radium-laced patent medicines" of the early 20th century (§2.10.3) rested on the misconception that *natural* radiation is safe and that *small* doses are harmless. Both are false: natural background radiation is ~2–3 mSv/yr [Level A], but "natural" does not imply "safe" — the radium dial painters ingested microgram quantities and developed fatal cancers. "Rad-safe" marketing also conflated *external* safety (sealed sources are safe at distance) with *internal* hazard (ingested/inhaled α-emitters are catastrophic). Modern radiopharmaceuticals are safe *because* of quantitative dosimetry (§3.5, Part 7 §7.10), not because the radiation is "safe" — every administered activity deposits dose that must be justified and optimized [D40-B91, B64, Level A].

### 3.11.2 MRI "no ionizing radiation = no hazard" oversimplification

MRI's lack of ionizing radiation is real but does not make it hazard-free. The hazards are thermal (SAR-induced heating, §3.8.5 — a 7T system can deposit several W/kg, enough to raise core temperature measurably), mechanical (projectile effect of ferromagnetic objects — the most common serious MRI accident), acoustic (gradient-coil noise >100 dB, requiring hearing protection), and implant-related (pacemaker quenching, implant heating). The misconception is *category error*: "no ionization" eliminates the radiation-cancer risk pathway but not the thermal/mechanical/acoustic pathways, which have their own dose metrics (SAR, dB, force) and their own limits (IEC 60601-2-33, FDA guidance) [D40-B83, B85, Level A].

### 3.11.3 Dose vs kerma confusion

The most common dosimetric error is treating kerma and dose as interchangeable. They are equal *only* under charged-particle equilibrium — a condition that fails in the buildup region of megavoltage photon beams (where D < K because secondary electrons haven't yet been created in equilibrium), in the distal falloff of proton beams (where D drops faster than K because of range straggling), and in small fields (where lateral electron equilibrium is lost). The clinical consequence is real: a treatment plan normalized to kerma rather than dose would overestimate dose in buildup regions and misestimate dose at field edges. Modern TPS algorithms compute dose directly (collapsed-cone, Monte Carlo), but the conceptual distinction remains essential for understanding *why* dose ≠ kerma and for correctly interpreting calibration protocols that report one or the other [D40-B92, B51, Level A].

**Figure 3.1 (described)** — *The dosimetric quantity hierarchy.* A vertical cascade diagram: at top, particle fluence Φ (m⁻²) and energy fluence Ψ (J m⁻²); middle, kerma K (J kg⁻¹) for uncharged radiation via μ_tr/ρ, and directly absorbed dose D for charged particles; bottom, absorbed dose D (J kg⁻¹ = Gy) under charged-particle equilibrium, then equivalent dose H_T (Sv) via w_R, then effective dose E (Sv) via w_T. Side annotations mark where each assumption enters: CPE for K→D, tissue weighting for H_T→E. The figure's pedagogical point is that each arrow is a *modeling step* — a multiplication by an interaction coefficient or a weighting factor — and that the quantity's name changes precisely when the assumption changes.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        40 — Medical Physics
CURRENT DOCUMENT ID:   PHYS-D40
CURRENT PART:          3 (fundamental concepts & terminology — COMPLETE)
CURRENT CHAPTER:       Ch. 3 (Part 3 complete)
COMPLETED SECTIONS:    Part 1 complete (§§1.1–1.6, Inst-01); Part 2 complete
                       (§§2.1–2.11, Inst-01+02); Part 3 complete
                       (§§3.1–3.11: all subsections this installment)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 4–14 (see TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:     7,409 (this installment, wc -w; cumulative ~23,622)
SOURCES CONSULTED:     BIBLIOGRAPHY.md entries [D40-B9, B10, B15–B17, B26–B31,
                       B37, B39, B43, B49, B51, B56–B57, B60, B64–B66,
                       B67, B69, B70, B78, B79, B81–B83, B85–B87, B91–B92,
                       B95–B96, B103–B104, B111]
EQUATIONS DOCUMENTED:  A = λN; λ = ln2/T½; Ã = A₀/λ_eff; ã = Ã/A₀;
                       H_T = Σ w_R D_T,R; E = Σ w_T H_T; EQD2 = BED/(1+2/(α/β));
                       BED = nd(1+d/(α/β)); S = exp(−αD − βD²);
                       Z = ρc; Δf = 2v·f₀·cosθ/c; DQE = (SNR_out/SNR_in)²;
                       CNR = (S_target − S_bg)/σ; MTF = |FT{PSF}|
FIGURES DESCRIBED:     Figure 3.1 — dosimetric quantity hierarchy cascade
                       (fluence → Ψ → kerma → dose → H_T → E)
IMPORTANT CONCEPTS ESTABLISHED: radiation taxonomy (ionizing/non-ionizing,
                       particulate/photon, direct/indirect); dosimetric quantity
                       chain (Φ→Ψ→K→D, X→dose); BED/EQD2/DVH/conformality;
                       equivalent vs effective dose and ICRP w_T evolution;
                       activity/cumulated activity/time-integrated coefficient;
                       LET/RBE/OER/α-β/repair halftime; imaging metrics
                       (MTF/DQE/CNR); MRI vocabulary (T1/T2/T2*/k-space/TR-TE-TI/
                       flip angle/SAR/parallel imaging); ultrasound vocabulary
                       (impedance/attenuation/harmonic/Doppler/frame rate);
                       distinctions table; misconceptions catalog
WORKED EXAMPLES:       Example 3.1 — exposure→dose unit conversion (1 R →
                       ~8.8 mGy air → ~9.2 mGy water, unit checks);
                       Example 3.2 — equivalent dose for mixed α+γ lung exposure
                       (0.5 Gy α + 0.5 Gy γ → H_T = 10.5 Sv)
CROSS-REFERENCES CREATED: D38 (radiobiology depth), D41 (detectors), D42
                       (computational), D45 (accelerators), Part 4 §4.x
                       (attenuation/MTF), Part 5 (Bragg-Gray/LET), Part 6
                       (LQ model), Part 7 §7.9–7.10 (radiopharmaceuticals/MIRD),
                       Part 8 §8.x (dosimetry protocols), Part 9 §9.x (therapy
                       planning/NTCP), Part 10 (MRI/US detail)
UNRESOLVED RESEARCH QUESTIONS: FLASH mechanism (Level D); proton RBE
                       validity; MRI safety-limit biology; AI validation
KNOWN ERRORS REQUIRING REVIEW: none identified; all numerical values either
                       SI-definition exact or flagged Level B/C where
                       tissue- or protocol-specific
EXACT NEXT GENERATION TASK: Write PHYS-D40-Inst-04.md — Part 4 (mathematical
                       foundations, §§4.1–4.11): attenuation laws, photon
                       interactions, electron transport, charged-particle
                       stopping, cavity theory, small-field dosimetry,
                       imaging-system mathematics (MTF/DQE formalism),
                       statistical methods, Monte Carlo methods, inverse
                       problems, uncertainty quantification. Target ~8,000
                       words per TOC.
```
