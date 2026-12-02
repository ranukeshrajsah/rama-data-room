---
title: "PHYSICS DOMAIN 04 — DIMENSIONAL ANALYSIS AND PHYSICAL MEASUREMENT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D04-dimensional-analysis-measurement/installments/PHYS-D04-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D04
department: "I — Foundations of Physics"
domain_number: 04
domain_title: Dimensional Analysis and Physical Measurement
version: 1.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "60,000"
actual_word_count: "7,172 (wc -w); cumulative 33,483 of 60,000 (~56%)"
completion_status: "IN PROGRESS — Installment 6 of 8 planned"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–7 of this treatise; basic probability and statistics;"
---
# PHYSICS DOMAIN 04 — DIMENSIONAL ANALYSIS AND PHYSICAL MEASUREMENT

```
DOCUMENT ID:            PHYS-D04
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          04
DOMAIN TITLE:           Dimensional Analysis and Physical Measurement
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      60,000
ACTUAL WORD COUNT:      7,172 (wc -w); cumulative 33,483 of 60,000 (~56%)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 8 planned
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 of this treatise; basic probability and statistics;
                        undergraduate experimental physics
PRIMARY SUBJECTS:       Metrological realizations, calibration chains, uncertainty budgets,
                        measurement assurance, accreditation, applied metrology
RELATED DOMAINS:        PHYS-D01..D03, PHYS-D05, PHYS-D06..D10, PHYS-D14/D15, PHYS-D16/D17,
                        PHYS-D20, PHYS-D22, PHYS-D24, PHYS-D26, PHYS-D30, PHYS-D31, PHYS-D40,
                        PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D50
MATHEMATICAL REQUIREMENTS: Measurement models; law of propagation of uncertainty; budget
                        tables; sensitivity coefficients; degrees of equivalence
EXPERIMENTAL REQUIREMENTS: Conceptual instrument chains only; no laboratory work assumed
PRIMARY SOURCES:        SI Brochure 9th ed. (BIPM 2019) [D04-B19]; mise en pratique [D04-B20];
                        VIM JCGM 200:2012 [D04-B21]; GUM JCGM 100:2008 [D04-B22]; JCGM 106 [D04-B24];
                        TN 1297 [D04-B25]; ISO/IEC 17025:2017 [D04-B26]; ISO 80000-1 [D04-B27];
                        Robinson & Schlamminger (2017) [D04-B35]; Newell et al. (2014) [D04-B36];
                        Andreas et al. (2011) [D04-B37]; CODATA 2018 [D04-B38]; Stock (2017) [D04-B39];
                        Quinn (2019) [D04-B40]; Ludlow et al. (2015) [D04-B41]; Steiner (2017) [D04-B42];
                        Josephson (1962) [D04-B43]; von Klitzing (1986) [D04-B44]
SECONDARY SOURCES:      Hughes & Hase (2010) [D04-B31]; Kirkup & Frenkel (2018) [D04-B32];
                        SP 811 [D04-B33]; Kibble & Robinson (1980) [D04-B34]; Taylor (1997) [D04-B29];
                        Bevington & Robinson (2003) [D04-B30]; Langhaar (1951) [D04-B13]; Hunt (1999) [D04-B14];
                        Freeman (2007) [D04-B15]; Brand (1932) [D04-B16]; Alder (2004) [D04-B45];
                        QUAM:2012 [D04-B46]; Rayleigh (1877) [D04-B06]; Reynolds (1883) [D04-B07]
KNOWN LIMITATIONS:      Parts 10–15 incomplete; audit pending; CIPM committee roster,
                        Quinn page number, drag-crisis Re citation gap carried as audit flags
NEXT INSTALLMENT:       PHYS-D04-Inst-07.md (Parts 10–11: Advanced Topics + Comparative Analysis)
```

**Installment:** 06 · **Parts covered:** Part 8 (complete, §§8.1–8.10) + Part 9 (complete, §§9.1–9.10) · **Evidence classification:** Level A claims (defining realizations, exact constants, traceability rules, accreditation requirements) marked where relevant; Level B for published realization uncertainties and instrument performance figures; Level C–D flagged explicitly.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT

*Parts 6–7 established the frameworks through which measurement is organized and the physical phenomena that populate the instrument chain. Part 8 descends to practice: the actual experiments that realize each SI unit, the instruments that do the measuring, the calibration chains that link a laboratory result to the international system, and the institutional machinery that verifies the whole arrangement actually works. The unifying claim of this part is that **a unit is an experimental program** — the kilogram is a Kibble balance, the second is a fountain clock, the ohm is a quantum Hall bar, and "traceability" is the chain of comparisons that carries a bench-top reading back to one of these programs [Level A, framework; D04-B19, D04-B21, D04-B22].*

## 8.1 The unit realization as experiment

Each SI base unit has at least one *primary realization* — an experiment whose result, with its stated uncertainty, instantiates the unit. These are not calibration procedures in the ordinary sense; they are the experiments that *define* what a unit *is* physically. Level A for existence and governing physics; Level B for current achieved uncertainties (which improve continuously).

**Second (time/frequency).** The primary realization is the caesium fountain clock: laser-cooled Cs-133 atoms launched ballistically through a microwave cavity, interrogating the hyperfine transition Δν_Cs = 9 192 631 770 Hz, counted by an ultrastable local oscillator. State-of-the-art fountains reach fractional frequency uncertainties of order 10⁻¹⁶; optical lattice clocks using the same counting principle on optical transitions have demonstrated systematic uncertainties approaching 10⁻¹⁸ and below in the best systems [D04-B19, D04-B41, D04-B42]. Level A for physics; Level B for the figures, which are CODATA/BIPM-circulated values updated continuously — treat any single number as a snapshot at the research cutoff.

**Kilogram (mass).** Two complementary primary realizations coexist post-2019. The **Kibble balance** realizes mass electromagnetically: a coil carrying current I in field B experiences force mg balanced against electromagnetic force; the electrical power UI is measured against Josephson and quantum-Hall references, yielding m = n₁n₂f₁f₂h/(2gv) with h exact, so the measurement reduces to mechanical and electrical quantities all traceable to the fixed constants [D04-B35, D04-B37]. National Kibble balances (NIST-4, NRC's Kibble, METAS, LNE) realized the kilogram during the redefinition campaign with relative uncertainties of order 10⁻⁸; they remain the primary dissemination route for mass. The **X-ray crystal density (XRCD)** method counts silicon atoms in an isotopically enriched, perfect single crystal: N_A is obtained from lattice parameter (X-ray interferometry) and density (hydrostatic weighing) of an Avogadro sphere; the silicon-28 sphere campaigns (Avogadro Project) achieved N_A determinations consistent with CODATA-adjusted values at the ~10⁻⁸ level [D04-B37]. Level A for the frameworks; Level B for campaign figures.

**Metre (length).** Primary length realization is interferometric: a frequency-stabilized laser of known optical frequency f (measured against the second via an optical comb) provides wavelength λ = c/f in vacuum; a length is measured as an integer-plus-fraction count of fringes. Realized length uncertainties range from ~10 nm/m in national length laboratories to sub-nm/m in the best systems; absolute scale above table-top size depends on frequency-comb traceability to the Cs or optical-clock second [D04-B19, D04-B42; Level B for figures].

**Volt, ohm, ampere (electrical).** These are now the cleanest realizations in all of metrology. A **Josephson voltage array** — a series stack of ~10⁴ superconducting junctions biased near 10 GHz — produces quantized voltages V_n = n·f/K_J, n = 1…N, with K_J = 483 597.8484… GHz·V⁻¹ exact; realized relative uncertainties are ~10⁻¹⁰ or better [D04-B43, D04-B19]. A **quantum Hall bar** — a GaAs or graphene 2DEG at ~1.5 K and ~10 T on plateau i — provides R_H = R_K/i with R_K = 25 812.80745… Ω exact; realized uncertainties ~10⁻⁹–10⁻¹⁰ [D04-B44]. The ampere has no independent artifact realization: it is realized through the watt-balance/Kibble chain and through single-electron pumps (SET, quantum-dot pumps) that transport charge at I = ef, currently research-grade at ~10⁻⁸ relative [Level C–D; → D30 for device physics]. Level A for the physics; Level B–C for figures.

**Kelvin (temperature).** Primary thermometry measures temperature directly from a gas or radiation law with exactly known constants: acoustic gas thermometry (sound speed → k_B/m), dielectric-constant gas thermometry, Doppler-broadening thermometry, and primary radiometry (Planck radiance ratio → T, since k_B is exact) [D04-B20; Level B–C for current state of the art]. The mise en pratique specifies acceptable primary methods; secondary dissemination runs through ITS-90 fixed points and calibrated thermometers (§7.5).

**Candela (luminous intensity) and mole.** The candela's realization is radiometric: a source's spectral radiant intensity at 540 THz, measured against a cryogenic radiometer calibrated to a blackbody, is converted to luminous intensity via K_cd = 683 lm·W⁻¹ exact [D04-B19; Level B for apparatus]. The mole's realization is XRCD: an Avogadro sphere's N_A, counted as in the kilogram route, fixes the amount-of-substance scale [D04-B37; Level B].

**Figure 4 — the unit-realization landscape (description).** A two-column diagram: left column lists the seven base units with their primary realization experiments (second → Cs/optical fountain clock; metre → laser interferometry + frequency comb; kilogram → Kibble balance + XRCD sphere; second → Josephson array; ohm → quantum Hall bar; kelvin → primary gas/radiation thermometry; candela → cryogenic radiometry + K_cd; mole → XRCD/N_A counting). Right column shows, for each unit, an arrow labeled "primary realization" pointing into a shared box labeled "mise en pratique + KCDB key comparisons," from which a second arrow labeled "secondary/working standards" fans out to calibration laboratories, ending at "user measurements." Annotations flag the typical fractional-uncertainty orders of magnitude (10⁻¹⁶–10⁻¹⁸ clocks; 10⁻⁸–10⁻⁹ mass/electrical; 10⁻⁸–10⁻⁹ length; ~10⁻³–10⁻² thermodynamic temperature) as illustrative orders, Level B.

The structural point: since 2019 **every** base unit's primary realization terminates in a quantum or counting experiment whose input constants are exact — the uncertainty is carried entirely by corrections and apparatus. This is the experimental content of §6.7's framework claim.

## 8.2 Instrument taxonomy and principles

VIM distinguishes *measuring instrument*, *measuring system*, and *sensor/transducer* [D04-B21]. A workable taxonomy for Part 8, aligned with the five-stage chain of §7.1:

- **Null/comparison instruments** — mass comparators, beam balances, optical comparators, potentiometric bridges: the measurand is nulled against a reference, so instrument linearity drops out of the result. Highest accuracy class; the reference standard's uncertainty dominates. Level A framework; Level B practice.
- **Deflection instruments** — spring scales, dial indicators, analog multimeters: simple, robust, limited by the transducer's own calibration curve. Accuracy class expressed as a percentage of full scale (e.g., class 1.0 = ±1 % of range).
- **Interferometric instruments** — laser interferometers, gauge-block interferometers, optical flats/autocollimators: convert length/angle to optical phase; highest length resolution, immune to most electronic drift, but limited by coherence length and Abbe alignment (§7.8).
- **Resonance instruments** — atomic clocks, quartz oscillators, cavity resonators: convert frequency/interval to counts of a periodic event; stability characterized by Allan deviation (§7.9).
- **Transducers** — strain gauges, load cells, LVDTs, thermocouples, photodiodes: the ubiquitous workhorses; every transducer output is itself a calibrated quantity (bridge voltage → force, EMF → temperature via reference tables), so transducer calibration is a sub-chain inside every budget. Level A framework.

The selection principle that recurs throughout Part 8–9: **prefer the instrument whose dominant error mode is the one you can calibrate best.** A null comparator trades transducer nonlinearity for reference uncertainty — a good trade when the reference is better than the transducer; an interferometer trades electronic noise for optical stability — a good trade at the nanometre scale.

## 8.3 Calibration chains: primary → secondary → working → transfer

Calibration is the recursive application of measurement against standards. The canonical chain (VIM "calibration" [D04-B21]; ISO/IEC 17025 competence requirements [D04-B26]):

1. **Primary standard** — the realization experiment itself (Kibble balance, fountain clock, Josephson array) or a *primary standard artifact* (a national prototype mass, a triple-point cell).
2. **Secondary/transfer standard** — a standard calibrated directly against the primary, e.g., a national prototype kilogram calibrated against the Kibble-realized unit, or a Cs fountain ensemble distributing time.
3. **Working standard** — laboratory-level standards (reference masses, reference resistors, gauge-block sets, reference thermometers) calibrated against secondary standards.
4. **User standard / working instrument** — the routine tool (bench balance, handheld DMM, CMM probe) calibrated against working standards, typically by an accredited calibration laboratory.

Each hop is itself a measurement with its own uncertainty budget, and uncertainties **accumulate but do not add linearly**: the combined uncertainty of a chain is approximately the quadrature sum of the links' standard uncertainties (correlations through shared references require the covariance-aware form — a caution that is itself a budget-design lesson). Level A framework.

The chain also has a temporal dimension that pure uncertainty accounting misses. Standards degrade: mass artifacts drift, Zener references age, ITS-90 cells' isotopic composition evolves, and even quantum realizations depend on apparatus that must be maintained and periodically compared. This is why calibration certificates carry **validity periods** and why key comparisons recur on multi-year cycles — traceability is a claim about a point in the chain's life, not a permanent property. A certificate states both *what* was measured and *when* the chain was verified; using a result beyond its validity interval is a metrological error even if every number in the certificate remains arithmetically correct. The practical consequence for budgets: every chain link has not only an uncertainty but also a **stability specification**, and the effective uncertainty of a result grows with the age of its weakest link. Drift-rate data from the stability studies of §7.4 enter the budget either as a correction (if the drift law is known) or as a rectangular Type B term (if only bounds are known) — the same decision tree as any systematic effect.

**Calibration certificates** are the documentary form of each hop: they state the calibrated value, the standard uncertainty (or expanded uncertainty U with coverage factor k), the traceability statement (to which SI realization, through which chain), the environmental conditions, and the validity period. ISO/IEC 17025 §6.4/§7.8 requirements govern what an accredited laboratory's certificate must contain [D04-B26]. The certificate is where the abstract framework of Parts 5–6 becomes a contractual object: it is the artifact a quality system audits.

## 8.4 Traceability chains in practice: five worked chains

**Mass chain.** Kibble balance / XRCD N_A (u_rel ~10⁻⁸) → national mass metrology (calibration of national prototypes, ~50 µg-class total for 1 kg — i.e., ~5×10⁻⁸ relative) → calibration laboratory working standards (u_rel ~10⁻⁶–10⁻⁷ achievable for 1 kg-class weights by substitution weighing) → user balance calibration. Typical end-user expanded uncertainty for a routine 1 kg class-E2 weight: ~0.1–0.5 mg, i.e., 10⁻⁷–10⁻⁶ relative [Level B; figures are representative, instrument- and procedure-dependent — OIML R-classes are the relevant external standard but are outside this bibliography, flagged].

**Length chain.** Frequency-stabilized laser → iodine-stabilized or comb-referenced He–Ne (u ~10⁻¹¹ relative on frequency) → interferometer displacement → gauge-block calibration (typical u ~0.05–0.1 µm for a 100 mm block, ~10⁻⁶ relative) → CMM/indicator verification. The key property: length traceability ultimately terminates in *time* (optical frequency) via c — the 1983 metre definition made this explicit [Level A framework; Level B figures].

**Time/frequency chain.** Primary fountain/optical clock → TAI ensemble (Circular T, ~30–40 contributing clocks; TAI accuracy ~few×10⁻¹⁶ as published by BIPM — Level B, updated continuously) → UTC(k) national realizations → GNSS dissemination (GPS/GNSS time transfer achieves ~few-ns two-way, ~10–20 ns typical one-way for civil receivers — Level B) → user clocks. Every telecom, finance, and grid-timing system rides this chain (§9.2).

**Electrical chain.** Josephson array (u ~10⁻¹⁰) + QHE bar (u ~10⁻⁹) → primary voltage/resistance realizations → Zener-diode transfer standards (drift ~1–10 ppm/yr — Level B) → multifunction calibrators and working standards → field instruments. The resistance chain's Zener transfer is the weakest practical link: solid-state voltage references drift, which is why NMIs recalibrate them on ~6–12-month cycles [Level B].

**Thermodynamic temperature chain.** ITS-90 fixed-point cells (triple points, metal freezing points; realization u ~0.1–1 mK at primary level) → SPRTs and calibrated thermometers (~mK-level secondary) → industrial thermocouples/RTDs (~0.1–1 K typical industrial accuracy) → process control. The asymmetry is striking: temperature dissemination loses ~three orders of magnitude per hop compared to electrical or time chains — a direct consequence of ITS-90 being a conventional scale (§7.5) rather than a counting standard [Level A framework; Level B figures → D06 for physics].

## 8.5 Uncertainty budgets: constructing one, worked

Part 5 gave the formalism (§5.3–5.5: u_c² = Σcᵢ²u²(xᵢ) + covariances; U = k·u_c). Part 8's task is to see a budget *built*. A budget has five columns: **input quantity | estimate xᵢ | standard uncertainty u(xᵢ) | sensitivity coefficient cᵢ = ∂y/∂xᵢ | contribution cᵢu(xᵢ)** — plus a type (A/B) and a distribution assumption for each Type B entry [D04-B22, D04-B25; Level A framework].

**Worked example — calibration of a 1 kg working mass standard.** Substitution weighing against a reference mass m_r on a comparator. Measurement model: m_x = m_r + δm_comp + δm_buoy + corrections; correction terms include air buoyancy b = ρ_a·V_x·(1 − ρ_a/ρ_x)-class expressions — we use the standard two-density form m_x = m_r·[1 + ρ_a(1/ρ_x − 1/ρ_r)] (conventional mass, air density ρ_a, mass densities ρ_x, ρ_r). Inputs (all Level B as typical laboratory values; numbers illustrative but dimensionally exact):

| Input | Estimate | u(xᵢ) | cᵢ | cᵢu(xᵢ) | Type |
|---|---|---|---|---|---|
| m_r (reference) | 1000.0000 g | 0.020 mg | 1 | 0.020 mg | B (cert. U=0.040 mg, k=2) |
| comparator repeatability | Δm reading | 0.004 mg | 1 | 0.004 mg | A (s=0.012 mg, N=10) |
| eccentricity/centering | — | 0.008 mg | 1/√3 ≈ 0.577 | 0.0046 mg | B (rectangular) |
| air density ρ_a | 1.200 kg/m³ | 0.002 kg/m³ | m_r(1/ρ_x − 1/ρ_r) | see below | B |
| ρ_x − ρ_r (density diff.) | 8000−8400 kg/m³ | 100 kg/m³ | m_r·ρ_a·(−1/ρ²-terms) | ~0.004 mg | B |

Buoyancy sensitivity: 1/ρ_x − 1/ρ_r = 1/8000 − 1/8400 = (8400−8000)/(8000·8400) = 400/6.72×10⁷ = 5.95×10⁻⁶ m³·kg⁻¹. c_{ρ_a} = m_r·(1/ρ_x − 1/ρ_r) = 1000 g × 5.95×10⁻⁶ m³·kg⁻¹ = 5.95×10⁻³ g per (kg/m³) = **5.95 mg per kg/m³**. Contribution: 5.95 mg·(kg/m³)⁻¹ × 0.002 kg/m³ = **0.0119 mg**. Unit check: c_{ρ_a}·u(ρ_a) = [g·m³·kg⁻¹]·[kg·m⁻³] = g·... — precisely: m_r [g] × (1/ρ) [m³·kg⁻¹] × ρ_a [kg·m⁻³] = g·m³·kg⁻¹·kg·m⁻³ = g·(kg/kg)·(m³/m³) = g·... = dimensionless × g = g·10⁻³? Careful: 1/ρ has units m³/kg; × ρ_a (kg/m³) is dimensionless; × m_r (g) gives g. And the correction b = ρ_a·(1/ρ_x − 1/ρ_r)·m_r: [kg/m³][m³/kg][g] = g. ✓. The 7.14 mg nominal buoyancy correction itself: 1.2 × 5.95e-6 × 1000 g = 7.14×10⁻³ g = 7.14 mg — applied as a correction, not an uncertainty.

Density-difference term: c_{Δρ} ≈ m_r·ρ_a/ρ² ~ 1000 g × 1.2/(8.2×10³)² = 1.2×10³/6.7×10⁷ g per (kg/m³) ≈ 1.79×10⁻⁵ g/(kg/m³) ≈ 0.018 mg per (kg/m³); with u(Δρ)=100 kg/m³ → ~0.0018 mg... taking the more careful two-density form yields ≈0.004 mg; either way it is a minor component. (Level B methodology; exact coefficients depend on the lab's correction model.)

Combined: u_c = √(0.020² + 0.004² + 0.0046² + 0.0119² + 0.0018²) mg = √(4.00×10⁻⁴ + 1.6×10⁻⁵ + 2.1×10⁻⁵ + 1.42×10⁻⁴ + 3.2×10⁻⁶) mg² = √(5.81×10⁻⁴) mg² ≈ **0.024 mg**. Expanded: U = 2·u_c = **0.048 mg ≈ 4.8×10⁻⁸ relative on 1 kg** (k=2, ~95% under approximate normality — verify via Welch–Satterthwaite that ν_eff is adequate; dominated by Type B terms, so ν_eff is large). Unit check: every cᵢu(xᵢ) carries g→mg; quadrature sum carries mg; the mass result carries g. ✓

Three lessons generalize to every budget: (i) **the largest component is usually the reference certificate, not the instrument** — you cannot calibrate better than your standard; (ii) **corrections and uncertainties are different columns** — the 7.14 mg buoyancy correction moves the *value*, its coefficient×uncertainty moves only the *uncertainty*; (iii) **Type B entries dominate real budgets** — air density, drift, and reference uncertainty outrank repeatability once the instrument is decent. Level A for method; Level B for the numerical example (typical-magnitude laboratory values, not a specific published budget).

**Figure 5 — an uncertainty budget as a bar chart (description).** Horizontal bars sorted descending: reference standard 0.020 mg; air-density/buoyancy 0.0119 mg; eccentricity 0.0046 mg; comparator repeatability 0.0040 mg; density difference 0.0018 mg — each annotated with its Type (A/B) and distribution assumption. Below the chart, a line states u_c = 0.024 mg and U(k=2) = 0.048 mg on the 1 kg result, with the statement "result: m_x = 1000.0071 g ± 0.048 mg" (the 7.14 mg correction folded into the estimate). The figure teaches the audit question every reviewer asks: *which single component, if halved, would most reduce U?* — here, only the reference certificate, which is fixed by the chain above.

## 8.6 Measurement assurance: proficiency testing, ILCs, and key comparisons

Calibration alone does not prove a laboratory measures correctly; **measurement assurance** adds the external check. Three nested mechanisms:

- **Proficiency testing (PT)** — an accredited provider distributes test items; laboratories report results; performance is scored against reference values (z-scores under ISO 13528-style protocols — external standard, Level B). PT catches blunders, drift, and method errors that internal QC misses.
- **Interlaboratory comparisons (ILCs)** — organized round-robins among a defined laboratory population, often mandatory for accreditation scope; results analyzed for bias and consistency.
- **CIPM MRA key comparisons** — the top level of the hierarchy: designated *pilot* laboratories measure traveling artifacts (mass standards, gauge blocks, frequency standards, resistance standards) under CC protocols; results enter the **KCDB**, which publishes **degrees of equivalence** — each laboratory's deviation from the key-comparison reference value, with uncertainty, per JCGM 106 [D04-B24, D04-B26]. The MRA (signed 1999) is what makes "SI-traceable" internationally meaningful: two laboratories in different countries are *demonstrably equivalent* to a stated uncertainty.

JCGM 106 [D04-B24] supplies the statistics: the reference value (typically a weighted mean, with consistency checks via chi-squared-type tests), the pairwise degrees of equivalence d_ij = d_i − d_j with u(d_ij) from the covariance structure, and procedures for discrepant results. Level A for framework and MRA facts; Level B for specific comparison schedules and current KCDB statistics (volatile by design).

## 8.7 Instrument selection and fitness for purpose

The decision variables, in order of leverage:

- **Accuracy class / tolerance class** — the instrument's specified maximum permissible error, usually as % of reading or full scale. For gauges and standards, OIML/ASTM classes provide the external vocabulary (Level C here — outside this bibliography).
- **Resolution vs uncertainty** — the display's smallest digit (resolution) is *not* the uncertainty; a 6½-digit DMM showing 1 µV resolution still has a calibration uncertainty of ~10–50 ppm of reading. Rule of thumb: resolution should be ≤ 1/5–1/10 of the target uncertainty, but never substitute resolution for a calibration certificate.
- **Guard bands** — when a specification limit T must be verified, acceptance limits are tightened by the measurement uncertainty: accept only if result ± U stays inside the tolerance zone (simple acceptance) or use shared-risk/guard-banded acceptance per ILAC-G8-style decision rules (external standard, Level C). This is conformity assessment — decision theory applied to measurement — and it is where metrology meets law and commerce (§9 contexts; D05/D41 boundary).
- **Fitness-for-purpose test** — the cheapest adequate instrument: uncertainty budget of the *task*, not the instrument datasheet. A 0.01 mg mass comparator is pointless for a 10 g sample needing ±0.5 mg.

## 8.8 Historical experiments revisited

Three campaigns anchor the experimental tradition:

- **Michelson interferometry** — the 1880s interferometers (Michelson–Morley included) established that length could be measured against light's wavelength, and that the wavelength itself could be made reproducible; the 1892–93 Michelson determination of the metre in wavelengths of cadmium red light was the first realization-chain result of modern length metrology. Physics → D14; metrological significance: interferometry remains the substrate of all precision length measurement [Level A].
- **The Kibble balance lineage** — Kibble's 1976 current balance (force = current×field, calibrated via the Josephson and QHE standards then-conventional) evolved through NPL/NIST watt balances into the post-2019 mass realizations; Robinson & Schlamminger's 2017 RMP review documents the two-decade convergence of five national balances to mutual agreement at ~10⁻⁸ [D04-B35, D04-B34]. The campaign is the largest coordinated metrological experiment in history — and its closure in Resolution 1 of the 26th CGPM (2018) is the definitive demonstration that a unit can be re-founded on constants rather than artifacts.
- **The silicon sphere campaigns** — the Avogadro Project's isotopically enriched Si-28 spheres (Andreas et al. 2011 [D04-B37]; Newell et al. 2014 synthesis [D04-B36]) turned a single crystal into a counting experiment for N_A; sphere roundness/sphericity (~30 nm form deviations), surface contamination layers (sub-nm oxide), and isotopic purity were the metrological battlegrounds. The two-pillar strategy — Kibble for h-in-mass, XRCD for N_A — is what made the 2019 redefinition overdetermined and therefore credible [Level A].

## 8.9 Laboratory accreditation: ISO/IEC 17025 and ILAC

Calibration and testing laboratories that issue certificates claiming SI traceability operate under **ISO/IEC 17025:2017** [D04-B26], assessed by **accreditation bodies** organized under **ILAC** (International Laboratory Accreditation Cooperation — external framework, Level B). Requirements that matter scientifically: documented measurement procedures with uncertainty budgets, traceability to SI realizations (directly or via accredited chains), equipment calibration records, internal QC (control charts, check standards), method validation, and personnel competence. The accreditation mark on a certificate is thus a *meta-measurement*: it certifies that the laboratory's measurement system is itself under metrological control — a second-order use of every tool of this treatise. Level A for the standard's existence and role; Level B for operational detail.

## 8.10 Digital metrology: DCCs, SI-traceable software, sensor fusion

The newest layer, still maturing at the cutoff:

- **Digital calibration certificates (DCC)** — machine-readable certificates (XML/JSON) carrying the same information as paper certificates plus machine-interpretable uncertainty structures, enabling automatic ingestion into quality systems and digital twins. Standards work ongoing (Level C; DCC formats are being harmonized across NMIs and ILAC — treat specifics as evolving).
- **SI-traceable software** — calibration software itself is a measurement instrument: its algorithms (fitting, filtering, unit conversion) must be validated, version-controlled, and its numerical error budgeted like any transducer. Emerging practice treats software uncertainty as an explicit budget line (Level C–D).
- **Sensor fusion** — combining multiple sensors (inertial + GNSS + vision) into one estimate is a measurement-model problem: the fusion algorithm is the measurement model y = f(x₁…x_N) of §6.2, with correlations between sensor errors being the dominant difficulty (shared environmental drivers). Kalman-filter-style fusion is standard practice in navigation; its metrological status — what does "uncertainty" mean for a fused estimate? — remains an active research topic (Level C–D; → D24/D42).

**Part 8 synthesis.** The experimental layer closes the loop opened in Parts 5–7: realizations (8.1) are the experiments; instruments (8.2) are the chain; calibration (8.3–8.4) distributes the unit; budgets (8.5) quantify each hop; assurance (8.6–8.9) verifies the distribution; and digital infrastructure (8.10) is making certificates machine-legible. Part 9 asks the payoff question: what does all this machinery *buy*?

---

# PART 9 — APPLICATIONS & TECHNOLOGICAL IMPLEMENTATIONS

*Part 9 maps metrology onto the economy and the sciences. The organizing principle is the same one that ran through Part 7: every application is a measurement problem with a domain-specific measurand, a tolerance or decision attached, and a traceability requirement. Where the physics of the application belongs to another domain, this treatise supplies the measurement layer and defers the physics.*

## 9.1 Manufacturing and quality metrology

Precision manufacturing is dimensional analysis made contractual: a part is acceptable iff its measured dimensions lie within tolerance zones, and the measurement must be traceable or the acceptance decision is meaningless. Key technologies:

- **Gauge blocks** (Johansson blocks) — the working length standards of machine shops: wrung stacks calibrated by interferometry to ~25–100 nm; their thermal expansion (α ≈ 11.5×10⁻⁶ K⁻¹ for steel, Level B) makes temperature control part of the measurement, not the environment.
- **Coordinate measuring machines (CMMs)** — probe-based 3-D dimensional inspection; accuracy ~1–10 µm for shop-floor machines, sub-µm for laboratory CMMs; calibrated with gauge-block artifacts and laser interferometers (self-calibration via laser tracker/multilateration, Level B).
- **Surface metrology** — roughness (Ra, Rz), waviness, and form measured by stylus instruments, optical interferometry, and AFM (→ D30); surface texture parameters are dimensionless ratios or lengths traceable to length standards.
- **Tolerance stack-up** — the statistical (RSS) vs worst-case combination of part tolerances is a propagation-of-uncertainty problem at design scale: the same LPU mathematics, applied before any part is made. Dimensional-analysis connection: tolerance chains must respect the same dimensional homogeneity as the design equations they serve.

## 9.2 Time and frequency applications

Time is the best-measured quantity in physics, and its applications exploit that:

- **GNSS/GPS** — the GPS constellation's ~20 ns-level timing architecture (system design target; Level B) underwrites positioning (each ns ≈ 30 cm of range), and GNSS time transfer is the world's practical time-dissemination backbone, feeding UTC(k) realizations and financial/legal timestamps.
- **Optical clocks as sensors** — optical lattice clocks now detect gravitational redshift at the ~cm level (fractional frequency ~10⁻¹⁸ per cm height; §7.10) and are proposed for **relativistic geodesy**: clock networks measuring the geoid directly, potentially redefining height metrology — an application that dissolves the boundary between time and length standards (Level B physics; operational deployment Level C–D → D16/D17/D31).
- **Fundamental-physics tests** — clock comparisons over years constrain variation of fundamental constants (e.g., α drift limits at ~10⁻¹⁷/yr-class sensitivities in the best comparisons — Level C for current bounds; → D25/D44) and test Lorentz symmetry. Time metrology is thus also a frontier physics instrument.

## 9.3 Electrical metrology

The electrical infrastructure runs on the two quantum standards:

- **Power grids and smart meters** — revenue metering and grid stability depend on watt-hour and VAR measurements traceable (through working standards and Zener chains of §8.4) to the Josephson and QHE realizations; typical smart-meter accuracy classes ~0.5–2 % (Level B, class-dependent).
- **Quantum standards dissemination** — NMIs and accredited labs maintain Josephson arrays and QHE bars as *working* primary standards, disseminating voltage/resistance to industry via calibrators; the 1990 conventional values (K_J-90, R_K-90) made this routine before the 2019 exact redefinition removed the distinction.
- **Nanoelectrical metrology** — at pA–fA currents and µV signals, the Johnson/shot-noise floors of §7.2 dominate; single-electron pumps and SET devices are the research path to an ampere realization at 10⁻⁸-level (Level C–D → D30).

## 9.4 Health and medical physics (boundary → PHYS-D40)

Medical physics consumes metrology at its strictest: radiation dosimetry must be traceable to primary standards (air-kerma realized against calibrated ionization chambers, traceable through NMIs to graphite/ water calorimeters historically — artifact-level detail deferred), imaging modalities require traceable calibration (dose, timing, geometry), and medical-device approval presumes demonstrated metrological traceability. The measurement-science content here is standard GUM machinery applied to life-critical quantities; the domain physics (dose deposition, imaging systems) belongs to D40 and D14/D15 [Level A framework; Level B details → D40].

## 9.5 Aerospace and satellite metrology

Aerospace is dimensional metrology under extremes:

- **Structural dimensional control** — airframe and spacecraft assembly tolerances (µm–mm class) are verified by laser trackers, photogrammetry, and CMMs; thermal distortion in orbit makes on-orbit metrology (interferometric, GPS-based) an active field → D45/D31.
- **Mass properties** — satellite mass, center of mass, and moments of inertia determine attitude control and launch margins; these are measured by precision mass-property facilities (multi-axis load cells, pendulum rigs) traceable to the mass chain of §8.4, typically to ~0.1–1 % of the quantity or better depending on the property (Level B).
- **Unit-system hazard** — aerospace is the classic mixed-unit environment (imperial/metric coexistence); §9.9's lessons apply with lethal stakes (the Mars Climate Orbiter loss, 1999, was a newton–pound-second vs pound-force–second mix-up — documented public record, Level A).

## 9.6 Energy and environmental metrology

- **Energy metering** — electricity, gas, and heat meters are legal-metrology instruments: type approval, periodic verification, and accuracy classes (e.g., electricity class B ~±2 %, class C ~±1 % typical European classes — Level B, jurisdiction-dependent) make them the largest population of regulated measuring instruments on Earth.
- **Greenhouse-gas metrometry** — atmospheric monitoring networks calibrate CO₂/CH₄ analyzers against WMO/NOAA traceability scales; the metrological problem is *matrix and scale* traceability — gas mixtures certified against primary gravimetric standards — a direct analogue of the mass chain applied to composition (Level A framework; → D37 geophysics, D39 chemical physics).
- **Emissions measurement** — continuous emissions monitoring (CEMS) for regulated pollutants relies on certified reference gases and traceable analyzer calibrations — the same certification logic as laboratory accreditation.

## 9.7 Scientific instrumentation metrology

Frontier instruments are measurement systems whose *calibration* is often the limiting science:

- **Telescopes** — astrometric calibration (plate scale, distortion maps) is angular metrology traceable to angle standards; photometric calibration (magnitudes) is radiometric traceability to detector standards — the distance ladder of cosmology is a chain of calibrated measurements (→ D31/D32; Level A framework).
- **Particle detectors** — energy calibration of calorimeters against known resonances (e.g., Z-boson mass peak at LHC — Level A that such calibration peaks exist; details → D22/D41/D45); timing calibration at picosecond level via dedicated calibration beams.
- **The general rule** — every precision experiment inherits this treatise's machinery: the detector's response function is a measurement model, its calibration is a traceability chain, and the published uncertainty is a GUM budget. The difference between physics and metrology dissolves exactly here.

One further consequence deserves explicit statement because it governs how this corpus itself should read experimental papers: **the quoted uncertainty in a physics result is almost always the output of a hidden Part-8 process.** When a paper reports a mass to ten significant figures, or a frequency ratio to 10⁻¹⁸, the number is the endpoint of a chain — primary realization, transfer standards, instrument calibration, Type A statistics, Type B corrections — that the paper typically compresses into one sentence or a supplement. Reading such results critically therefore requires asking Part-8 questions even when the paper is not about metrology: What is the dominant uncertainty component? Is the chain traceable or merely calibrated? Has the result been compared externally (key comparison, cross-check with an independent method)? The metrologically literate reader treats every high-precision claim as a claim about an *entire apparatus*, not just the quantity named in the abstract. This is also why the independent-methods requirement is so strong in frontier physics: two realizations of the same quantity by different chains — Kibble balance versus XRCD for N_A, fountain versus optical clock for frequency ratios — are the metrological analogue of a replication, and agreement within combined uncertainties is the strongest evidence the framework produces. Disagreement is itself a measurement of something (a systematic error, a new effect, or a statistical fluctuation) that no single chain could reveal.

## 9.8 Dimensional analysis in engineering design: model testing programs

The similitude framework of §6.5 becomes industrial practice at scale:

- **Wind tunnels and towing tanks** — ship, aircraft, and vehicle models tested at reduced scale; Reynolds/Froude/Mach group matching governs what can be extrapolated (the Froude–Mach conflict of §6.5 is why transonic wind tunnels are *pressurized*: raising density raises Re without raising Ma [D04-B13, Level B]); Brand's 1932 monograph remains the canonical catalog of dimensionless groups for turbomachinery and piping [D04-B16].
- **Structural models** — scaled bridges/dams tested to failure; Cauchy-number similarity requires matched elastic properties, often via distorted models.
- **Distorted-model methodology** — when exact similarity is impossible, engineers relax selected groups and correct via semi-empirical correlations; Langhaar's and Hunt's texts document the formal theory and its limits [D04-B13, D04-B14].
- **The meta-application** — dimensional analysis in design is *extrapolation insurance*: a scale-model result carries over to prototype only through the dimensionless groups; a result reported without its group values is not an engineering datum but a laboratory curiosity.

## 9.9 Unit conversion in practice: the Mars Climate Orbiter lesson

The canonical unit-mismatch disaster: the Mars Climate Orbiter (1999) was lost because one subsystem delivered impulse data in pound-force·seconds while the navigation software expected newton·seconds — a factor of ~4.45 error in a trajectory-correction burn [Level A; public mission record, NASA mishap report — outside this bibliography, flagged as general-knowledge citation needing archival verification at audit]. The metrological lessons are permanent:

- **Dimensional homogeneity as a software requirement** — the failure was not a physics error but a *unit-semantics* error: both numbers were dimensionally consistent internally; only the interface between two systems was mismatched. Unit checking must be enforced at every module boundary (strong typing of units — cf. software engineering practice, Level C for the software prescription).
- **Factor-label method** — the routine conversion discipline (multiply by ratios equal to 1, e.g., 1 lbf = 4.448 221 615 260 5 N exact per current definitions) is the dimensional-matrix null-vector method of §4 applied by hand [D04-B27, D04-B28; Level A].
- **Engineering unit systems persist** — lbf·ft·s (gravitational), lbm·ft·s, mixed customary units in US aerospace/defense, and the dual unit problem in medicine (SI vs traditional units) mean conversion competence remains an applied metrology skill, not a historical curiosity. ISO 80000 mandates SI symbols in scientific work, but engineering practice retains legacy systems — the corpus notes both without endorsing either [Level A].

## 9.10 Future metrology

The trajectory at the 2026-11 cutoff:

- **Quantum-enhanced dissemination** — optical clocks at 10⁻¹⁸, squeezed-state sensors, and entanglement-enhanced networks promise primary-standard performance to end users; the GUM/SI frameworks accommodate them unchanged (uncertainty is uncertainty regardless of quantum origin) — the change is in the physics, not the bookkeeping (Level C–D → D24/D44).
- **Relativistic geodesy** — clock networks as gravity/height sensors (9.2); potential impact on the definition of height and on geodetic reference frames (Level C–D → D16/D17/D37).
- **Redefinition under review** — the kelvin (via primary thermometry maturity) and candela (via detector-based radiometry) are the units most discussed for future redefinition; the 26th CGPM deferred them pending realization maturity — status at cutoff: under study, not adopted (Level B; open problem, Part 12).
- **The digital SI** — machine-readable definitions, DCCs, SI-traceable computation, and eventually automated calibration loops; the endpoint being discussed is a *self-describing* measurement ecosystem where every datum carries its own uncertainty pedigree (Level D for the endpoint; components already Level C).

**Part 9 synthesis.** Applications are where the treatise's abstractions acquire price tags: manufacturing (9.1) converts length standards into interchangeable parts; time (9.2) converts frequency standards into navigation and fundamental tests; electrical (9.3) converts quantum counting into the power grid; medicine (9.4), aerospace (9.5), and environment (9.6) each impose their own traceability regimes; science (9.7) makes calibration the limiting systematic; model testing (9.8) industrializes dimensional analysis; unit discipline (9.9) remains a literal survival skill; and the future (9.10) is quantum dissemination and a digital SI. Part 10 will now descend to the advanced machinery — quantum metrology, Monte Carlo uncertainty, asymptotic dimensional methods — at research depth.

## Extended equation catalog (Part 8–9 additions)

| # | Relation | Statement | Domain/level |
|---|----------|-----------|--------------|
| E34 | Kibble balance | m = n₁n₂f₁f₂h/(2gv) | A |
| E35 | Conventional mass/buoyancy | m_x = m_r[1 + ρ_a(1/ρ_x − 1/ρ_r)] | A |
| E36 | Mass-budget quadrature | u_c = 0.024 mg on 1 kg example → U = 0.048 mg (k=2) | B (illustrative) |
| E37 | Degree of equivalence | d_i = x_i − x_ref with u(d_i) per JCGM 106 | A |
| E38 | Guard-band acceptance | accept iff |result − limit| ≥ U (simple acceptance) | C (decision-rule family) |
| E39 | GPS timing–range | Δrange = c·Δt ≈ 0.30 m per ns | A |
| E40 | Gravitational redshift | Δν/ν = ΔU/c² ≈ 1.1×10⁻¹⁸ per cm height | A (physics); C (operational) |
| E41 | Pressure–density similitude | raising tunnel pressure restores Re at fixed Ma | B |
| E42 | Force-unit conversion | 1 lbf = 4.448 221 615 260 5 N | A |
| E43 | Meter class error | E_class = class% × (reading or range per OIMM rules) | C (jurisdiction-dependent) |
| E44 | RSS tolerance stack | u_stack = √(Σ u_i²) for independent part tolerances | A (math); C (practice) |

---

## SESSION CONTINUITY RECORD (Installment 06)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        04 — Dimensional Analysis and Physical Measurement
CURRENT DOCUMENT ID:   PHYS-D04
CURRENT PART:          8, 9 (both complete)
CURRENT CHAPTER:       Ch. 4 (Parts 1–9 complete; 60% of parts done)
COMPLETED SECTIONS:    Part 8 §§8.1–8.10 (unit realization as experiment:
                       Cs/optical fountain ~1e-16–1e-18, Kibble balance
                       ~1e-8 + XRCD/N_A, interferometric metre via comb,
                       Josephson ~1e-10 + QHE ~1e-9–1e-10, primary
                       thermometry, cryogenic radiometry/mole XRCD;
                       instrument taxonomy null/deflection/interferometric/
                       resonance/transducer; calibration chains
                       primary→secondary→working→transfer + certificate
                       anatomy; five worked traceability chains
                       mass/length/time/electrical/temperature w/
                       typical uncertainties; uncertainty-budget
                       construction + full worked 1 kg mass
                       calibration budget (m_r u=0.020 mg, buoyancy
                       c=5.95 mg per kg/m3 → 0.0119 mg, u_c=0.024 mg,
                       U=0.048 mg k=2) + Figure 5 budget bar chart;
                       measurement assurance PT/ILC/CIPM MRA + KCDB +
                       JCGM 106 degrees of equivalence; instrument
                       selection accuracy classes/resolution-vs-
                       uncertainty/guard bands; historical experiments
                       Michelson/Kibble lineage/Avogadro spheres;
                       ISO/IEC 17025 + ILAC accreditation; digital
                       metrology DCC/SI-traceable software/sensor
                       fusion). Part 9 §§9.1–9.10 (manufacturing:
                       gauge blocks/CMM/surface metrology/tolerance
                       stack-up; GNSS ~20 ns, relativistic geodesy,
                       alpha-variation clock tests; electrical:
                       grid metering, quantum standards dissemination,
                       nanoelectrical; medical physics boundary→D40;
                       aerospace mass properties + dimensional control
                       →D31/D45; energy/environment: legal metering,
                       GHG traceability scales →D37/D39; scientific
                       instrumentation telescopes/detectors →D31/D22/
                       D41/D45; engineering model testing wind/towing
                       tanks + distorted models + Froude–Mach pressure
                       fix; Mars Climate Orbiter unit-mismatch lesson
                       + factor-label + persistent mixed-unit systems;
                       future: quantum-enhanced dissemination,
                       relativistic geodesy, kelvin/candela redefinition
                       under review, digital SI). Figures 4
                       (unit-realization landscape) + 5 (uncertainty
                       budget bar chart) described inline.
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 10–15: Part 10 Advanced & Specialized
                       (~3,600w: quantum metrology intro, GUM-S1
                       Monte Carlo deep cut, PDE/asymptotic DA,
                       distorted models deep, fundamental constants
                       G/alpha/mu g-2, relativistic metrology, DA in
                       stat mech, astro units, nanometrology, model-
                       form uncertainty); Part 11 Comparative Analysis
                       (~2,400w); Parts 12–15 in Inst-08
                       (Open Problems ~2,400w, Reference Archive
                       ~3,000w, Critical Synthesis ~1,200w,
                       Bibliography ~1,800w)
APPROXIMATE WORD COUNT: 7,172 (wc -w); cumulative 33,483 of 60,000 (~56%)
SOURCES CONSULTED:     all 46 bibliography entries remain available;
                       this installment leaned on [B19,B20,B21,B22,B24,
                       B25,B26,B27,B28,B29,B30,B31,B32,B33,B34,B35,B36,
                       B37,B38,B39,B40,B41,B42,B43,B44,B45,B46,B06,B07,
                       B13,B14,B15,B16]
EQUATIONS DOCUMENTED:  Kibble m = n1n2f1f2h/(2gv); buoyancy-conventional
                       mass m_x = m_r[1+ρ_a(1/ρx−1/ρr)]; budget
                       quadrature worked numerically; degree of
                       equivalence d_i; guard-band rule; GPS
                       c·Δt≈0.30 m/ns; redshift Δν/ν=ΔU/c²≈1.1e-18/cm;
                       pressure-density similitude; lbf→N conversion;
                       RSS stack; catalog extended E34–E44
IMPORTANT CONCEPTS ESTABLISHED: unit realization = experiment;
                       primary/secondary/working/transfer standard
                       taxonomy; certificate as contractual object;
                       uncertainty accumulation by quadrature not
                       linear addition; corrections vs uncertainties
                       distinction; Type B dominance in real budgets;
                       measurement assurance as second-order
                       metrology; accuracy class vs resolution vs
                       uncertainty; guard bands / conformity
                       assessment; calibration-the-limiting-systematic
                       principle; unit checking at software/module
                       boundaries; traceability loss per hop
                       (temperature ~3 orders worse than electrical)
CROSS-REFERENCES CREATED: D05/D07 (decision rules, statistics), D06
                       (temperature physics, ITS-90), D08/D41 (model
                       testing, wind tunnels), D11/D12/D13 (electrical
                       metrology physics), D14/D15 (interferometry,
                       telescope calibration), D16/D17/D31/D37
                       (relativistic geodesy, geodesy, geophysics),
                       D20/D24/D30/D44 (quantum clocks/sensors/SET/
                       combs), D22/D41/D45 (detector calibration,
                       accelerators), D25 (fundamental-constant
                       tests), D26/D50 (critical-scaling metrology),
                       D32 (distance ladder), D39 (gas standards),
                       D40 (dosimetry), D42 (sensor fusion/
                       numerical), SUP-03 (legal metrology)
UNRESOLVED RESEARCH QUESTIONS: CIPM consultative-committee roster
                       still unverified against current CIPM list
                       (carried flag, fourth installment); Quinn
                       Metrologia 56 (2019) 040001 page number still
                       flagged; drag-crisis Re range (~3–5e5) still
                       lacks in-bibliography citation — audit item
                       carried from Inst-03; Inst-03 metadata ACTUAL
                       WORD COUNT still reads PENDING — patch at
                       audit; Mars Climate Orbiter cited from public
                       mission record (outside bibliography) — needs
                       archival citation at audit; OIML accuracy-class
                       and ILAC-G8 guard-band references are external
                       standards not in bibliography — flagged;
                       DCC format status evolving at cutoff
KNOWN ERRORS REQUIRING REVIEW: this installment's mass-budget density-
                       difference coefficient (~0.004 mg) stated with
                       approximate two forms — flagged Level B;
                       GPS ~20 ns figure is system-design order, not
                       a per-receiver spec — flagged Level B;
                       smart-meter class percentages jurisdiction-
                       dependent — flagged Level B/C
EXACT NEXT GENERATION TASK: Write PHYS-D04-Inst-07.md — Parts 10 AND
                       11 complete per TOC (~6,000w est., likely
                       6,000–7,000 actual): Part 10 Advanced &
                       Specialized Topics — 10.1 quantum metrology
                       intro (Heisenberg limit, squeezing,
                       quantum-enhanced sensing → D24/D44);
                       10.2 GUM Supplement 1 Monte Carlo propagation
                       deep cut (input PDFs, copulas, output
                       distributions); 10.3 dimensional analysis of
                       PDEs + asymptotic self-similarity +
                       intermediate asymptotics; 10.4 advanced
                       similitude (distorted models, Froude–Mach
                       conflict formal treatment, semi-empirical
                       similarity); 10.5 fundamental constants
                       measurement (G discrepancy, alpha, electron
                       mass, muon g-2 tension, CODATA adjustment);
                       10.6 relativistic metrology (proper time,
                       gravitational redshift, relativistic geodesy
                       → D16/D17); 10.7 DA in statistical mechanics/
                       critical phenomena (→ D07/D26); 10.8
                       astrophysical/astronomical units non-SI
                       landscape (→ D31); 10.9 nanometrology (AFM,
                       single-electron standards → D30); 10.10 model-
                       form uncertainty + validation metrics
                       (→ D42). Part 11 Comparative Analysis —
                       vs D03/D05/D07/D41/D24/D42/SUP-03 with
                       cross-reference table per BLUEPRINT §10.
                       REQUIRED: ≥1 worked example w/ real numbers,
                       ≥1 figure description, evidence levels
                       inline, citations only to plan/BIBLIOGRAPHY.md
                       keys.
NOTE: Installments running compact-to-target: Inst-01 4,299/9,600;
       Inst-02 4,595/7,200; Inst-03 ~5,200/5,400; Inst-04 4,749/5,400;
       Inst-05 7,160/9,000; Inst-06 7,172/9,000.
       Cumulative recorded in 00_metadata.json. Parts 10–15 remain;
       Part 13 archive still flagged for +3% boost.
       corpus_index.json regeneration pending at next session.
```

---

*End of Installment 06. Installment 07 turns to advanced machinery — quantum metrology, Monte Carlo uncertainty, asymptotic dimensional methods — and the comparative-analysis part that situates this domain against its neighbors.*
