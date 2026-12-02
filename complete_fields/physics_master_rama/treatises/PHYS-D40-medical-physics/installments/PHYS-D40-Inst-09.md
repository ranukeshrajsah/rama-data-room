---
title: "PHYSICS DOMAIN 40 — MEDICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-Inst-09.md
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
actual_word_count: "8,385 (this installment, verified by wc -w; cumulative in continuity record)"
completion_status: "IN PROGRESS — Installment 9"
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
ACTUAL WORD COUNT:      8,385 (this installment, verified by wc -w; cumulative in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 9
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes university physics
PREREQUISITE KNOWLEDGE: Classical electromagnetism, quantum mechanics (introductory), nuclear decay,
                        calculus and differential equations, basic statistics and probability,
                        Parts 3–7 of this treatise (dosimetric quantities, cavity theory, MC methods)
PRIMARY SUBJECTS:       Radiation dosimetry, metrology and calibration, radiotherapy QA,
                        imaging QA, measurement uncertainty, radiation protection instrumentation
RELATED DOMAINS:        PHYS-D04 (measurement/statistics), D11, D12, D14, D20, D23, D38,
                        D41, D42, D44, D45
MATHEMATICAL REQUIREMENTS: Correction-factor arithmetic; uncertainty propagation (GUM law of
                        propagation); Type A/B statistics; Poisson counting; chi-square;
                        CTDI/DLP formalism; electrometer charge correction; ion-recombination
                        models; traceability chains
EXPERIMENTAL REQUIREMENTS: None assumed; protocols, phantoms, and QA procedures developed in Part 8
PRIMARY SOURCES:        ICRU Reports 35, 49, 50, 60, 62; IAEA TRS-398, TRS-483, SSI-112;
                        AAPM task-group reports 40, 53, 106, 119, 142, 148, 155, 184, 218, 219
SECONDARY SOURCES:      Khan; Podgorsak (IAEA handbook); Bushberg; Cherry/Sorenson/Phelps;
                        Webb; Attix; Cember & Johnson; Metcalfe/Jones/Smith; Van Dyk;
                        Bentel; Zagzebski; Kremkau; GLATSTEIN et al.
KNOWN LIMITATIONS:      Installments 10–14 pending; Parts 9–14 incomplete;
                        Part 8 complete within this installment
NEXT INSTALLMENT:       PHYS-D40-Inst-10.md (Part 9 — applications & technology)
```

**Installment:** 09 · **Parts covered:** Part 8 (complete — §§8.1–8.12) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM §S2; sources cited as [D40-Bnn] against `plan/BIBLIOGRAPHY.md`. Continuity with Installments 1–8: Parts 1–7 are complete — the physics of production, transport, interaction, and signal formation is established. Part 8 is where the treatise turns from *physics of radiation* to *metrology of radiation*: the discipline exists because clinical quantities (Gy, HU, SUV, air-kerma rate) are meaningless unless traceable through a chain of calibrations back to primary standards defined in terms of physical quantities. The organizing principle is a single sentence: **every clinical measurement is a comparison against a reference, and the comparison's quality is bounded by the chain connecting it to the SI.** Installment 8 covered *what is measured* (fluence, kerma, dose, activity) and the *physics of the detectors* (Part 3 §3.7, Part 6 §6.10); Part 8 covers the *formal machinery* that turns detector readings into traceable dose values — primary and secondary standards, correction factors, published protocols, uncertainty budgets, and the QA programs that keep the whole chain honest in clinical operation.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS, MEASUREMENT, DOSIMETRY & QA

Part 8 is organized in the order a calibration actually propagates: from the national metrology laboratory that defines the quantity (§8.1), through the instruments and correction factors that connect it to a clinic (§§8.2–8.3), into the published protocols that standardize the connection (§§8.4–8.5), the independent computational check that audits it (§8.6), the detector physics that bounds its accuracy (§8.7), the imaging-dose and machine-QA programs that keep delivery systems within tolerance (§§8.8–8.9), the formal uncertainty treatment that quantifies every step (§8.10), the radiation-protection measurement layer (§8.11), and finally the audits and accreditation that verify the entire chain externally (§8.12). The carried flags from Inst-08 remain operative throughout: chamber-dependent values (N_D,w, k_Q, P_ion) are Level B; protocol tolerances are Level B until verified against the cited reports; anything about small-field dosimetry or FLASH-rate dosimetry is Level C pending TRS-483-class primary data.

## 8.1 Primary standards and the calibration chain

### 8.1.1 Air-kerma primary standard

The top of the dosimetric chain is the **air-kerma standard**: the absorbed dose to a small mass of air under conditions of charged-particle equilibrium, determined by primary laboratories — in the United States the National Institute of Standards and Technology (NIST), in the United Kingdom the National Physical Laboratory (NPL), and their counterparts elsewhere — using **free-air ionization chambers** [D40-B55, B115, Level A metrology framework]. The free-air chamber is a guarded parallel-plate design open to the beam: air volume between two plate electrodes is irradiated without a wall, so the mass of air in the sensitive volume is known geometrically, wall effects are absent, and the collected charge per unit mass divided by the known W-value of air gives kerma directly [D40-B92, Level A mechanism]. The modern realization for Co-60 gamma radiation uses a **graphite-walled cavity chamber in a water phantom** for absorbed dose (below), while air kerma is realized through carefully characterized free-air or spherical chambers calibrated against primary standards maintained by primary laboratories. Co-60 remains the reference radionuclide because its 1.173/1.333 MeV gamma lines approximate megavoltage photon quality and its half-life (5.27 y) keeps the source stable over calibration intervals; a clinical Co-60 source's activity must be corrected for decay between calibration and use — the same A = A₀e^(−λt) law of Part 4 §4.2 applied to the standard itself [D40-B37, Level A].

### 8.1.2 Absorbed dose to water primary standard

Since 1981 (ICRU 35) and formalized in ICRU 60, the **primary quantity of radiation therapy dosimetry is absorbed dose to water**, not exposure [D40-B37, Level A]. The primary standard for Co-60 photons is the **water calorimeter**: a small mass of ultra-pure water (~1–10 g) is irradiated, and the temperature rise is measured with microkelvin-resolution thermistors; since the specific heat of water is known to ~10⁻⁶ relative precision, D = c·ΔT/m gives absorbed dose directly with no cavity-theory correction — the calorimeter *is* the medium [D40-B55, B115, Level A mechanism]. For megavoltage photon beams the standard is transferred through **graphite-walled ionization chambers in water phantoms** whose wall correction, perturbation factor, and beam-quality dependence are evaluated by primary laboratories with uncertainty approaching 0.4–0.5% (k=1) for Co-60 [Level B; values per BIPM key-comparison data, B115]. For electrons, Bragg–Gray cavity theory (Part 5 §5.3) enters because the chamber cavity perturbs the electron fluence; for protons and light ions, ICRU 49 prescribes absorbed-dose-to-water protocols with plane-parallel chambers and restricted stopping-power ratios [D40-B35, B36, Level A framework]. The conceptual point for the corpus: absorbed dose is *defined* by its effect on matter (energy per mass), so the ultimate standard measures energy deposition as heat in the actual medium — every subsequent step in the chain is a correction for the fact that no clinic measures water's temperature directly.

### 8.1.3 Primary laboratories: NIST, NPL, and the international system

Primary standards laboratories realize and disseminate the quantities. In the US, **NIST** maintains the national standards and, through its **Accredited Dosimetry Calibration Laboratories (ADCLs)**, distributes calibrated instruments to clinics [D40-B38, B55; Level A institutional framework]. ADCLs are accredited under the AAPM/ADCL program and trace their calibrations to NIST with documented uncertainty. The international layer is the **BIPM key-comparison program**: primary laboratories worldwide participate in comparisons (e.g., Co-60 absorbed-dose comparisons), whose results establish equivalence and drive uncertainty budgets of the entire metrological system [D40-B115, Level A]. For a clinical physicist the chain reads: BIPM → national primary lab (NIST/NPL/PTB/NRC-Canada) → ADCL → clinic ionization chamber → patient. Each link contributes an uncertainty component; §8.10 quantifies the total.

### 8.1.4 Secondary calibration and ADCL chain

Clinics do not measure against primary standards. The **ADCL** calibrates the clinic's ionization chamber (and its electrometer, as a system) in a Co-60 beam and, for megavoltage beams, supplies the chamber-specific calibration coefficient **N_D,w^60Co** in Gy/C with an uncertainty of roughly 0.5–0.7% (k=1, Level B — ADCL-specific) and, for electron and proton beams, reference-class coefficients per protocol. The ADCL also performs **constancy checks** — periodic re-calibrations whose drift history feeds uncertainty budgets. Secondary standards exist below ADCL for field instruments (survey meters, constancy checkers) calibrated at ADCLs or secondary-lab facilities [D40-B55, Level A framework].

### 8.1.5 Calibration chain to clinic — Figure 8.1

**Figure 8.1 (described)** — *The traceability pyramid.* Five tiers drawn as a pyramid: (bottom, widest) **clinic ion chamber + electrometer system** used for patient dosimetry, calibrated annually by ADCL, traceable to NIST; above it **ADCL secondary-standard chamber** calibrated against NIST primary standard; above that **NIST primary standard** — water calorimeter for absorbed dose to water, graphite-walled cavity chamber for air kerma, Co-60 reference; above that **international equivalence** — BIPM key comparisons linking NIST, NPL, PTB, NRC; apex **SI definitions** — the joule, the kilogram, the second. Arrows annotate the dominant uncertainty contribution at each link (primary ~0.4%, ADCL ~0.5%, clinic constancy ~0.3–1%, field measurement ~1–3%). Side panel: parallel chains for brachytherapy sources (well chambers vs air-kerma strength S_K per TG-43, §7.4), CT (CTDI phantom measurements), and protection instruments (survey meters per SSI-112, §8.11).

The chain's formal property is **traceability**: an unbroken sequence of comparisons, each with stated uncertainty, connecting the clinical quantity to a primary realization of an SI unit [D40-B115, Level A metrology definition]. A calibration certificate without a stated uncertainty is, metrologically, incomplete — the certificate asserts the value *and* the error bar with which it is known.

## 8.2 Ionization chambers

### 8.2.1 Farmer-type cylindrical chambers

The **Farmer chamber** — a thimble-type cylindrical air-filled cavity, typically ~0.6 cm³ collecting volume, 1 mm PMMA/graphite wall — is the workhorse of clinical photon and electron dosimetry [D40-B39, B68, Level A design]. Its design embodies cavity theory: the cavity is small enough that the electron fluence through it approximates that in undisturbed water (Bragg–Gray, Part 5 §5.3), the wall material and thickness are chosen so that wall-generated electrons contribute predictably (and are folded into k_Q or N_D,w), and the central electrode collects ionization charge with minimal field distortion. Typical calibration coefficient N_D,w ≈ 5 × 10⁷ Gy/C (Level B — chamber/model-specific; e.g., ~5.0–5.4 cGy/nC across common Farmer models). The Farmer chamber is the reference instrument for TG-51/TRS-398 photon dosimetry at depths ≥5 cm where lateral electronic equilibrium holds; its known weaknesses are small-field volume averaging and depth-positioning sensitivity near d_max.

### 8.2.2 Plane-parallel (parallel-plate) chambers

**Plane-parallel chambers** — two closely spaced electrodes (0.5–2 mm gap) with a thin entrance window — are required for **electron dosimetry** because their flat collecting volume avoids the depth-dependent perturbation that cylindrical chambers suffer in steep electron depth-dose gradients [D40-B43, B68, Level A protocol requirement]. They are also the chamber of choice for **low-energy photon beams** (orthovoltage, superficial), **proton and light-ion dosimetry** (where Bragg–Gray applies cleanly to a planar cavity), and **kV imaging dosimetry** [Level B applications]. The price is sensitivity to window thickness, electrode spacing uniformity, and guard-ring design; calibration coefficients differ from cylindrical chambers and protocols prescribe reference-class plane-parallel chambers for electrons [D40-B43, Level A].

### 8.2.3 Thimble chambers for small fields

**Small-field dosimetry** (TG-155, B46; TRS-483, B52) is the regime where the detector itself is larger than the field: a 6 mm MLC-defined field may be smaller than a Farmer cavity's 6 mm diameter. The physics problem is **volume averaging** — the chamber averages fluence over a region comparable to the field — compounded by **lateral electronic disequilibrium** in small photon fields and **source occlusion/partial-source effects** for small brachytherapy fields [D40-B46, B52, Level A problem statement]. Solutions include micro-chambers (~0.01–0.1 cm³, higher noise), **detector diodes** (small active volume, good spatial resolution, energy-dependent response), **synthetic diamond detectors**, **micro-ionization chambers**, and **scintillator/fiber-optic detectors**; each has a field-size-dependent correction factor that must be measured or calculated, and below ~1 cm fields even "small" detectors require explicit field-output correction factors [Level B]. TRS-483 provides the formalism (field output factor Ω_Qclin,Qmsr) for small static fields used in SBRT and SRS [D40-B52, Level A framework].

### 8.2.4 Electrometer and charge measurement

**The chamber produces an analog current; the **electrometer** converts it to a charge or current reading with specified linearity, leakage, and electrometer correction. Modern electrometers integrate charge in pC/nC with ~10⁻⁴–10⁵ pC range and <0.1% linearity; readings must be corrected for **electrometer calibration coefficient**, **leakage current** (typically corrected by measuring with beam off or using guard electrodes), and **charge recombination** at high dose-per-pulse (§8.3.1). The electrometer is calibrated as part of the chamber-electrometer *system* by ADCL — the calibration coefficient applies to the pair, not the chamber alone, because leakage and input bias differ between electrometers [D40-B38, Level A].

## 8.3 Dosimetry corrections

Every clinical ion-chamber measurement M_raw must be multiplied by correction factors that account for the difference between calibration conditions and use conditions [D40-B39, B38, Level A framework].

### 8.3.1 P_ion — ion recombination

**Ion recombination** reduces collected charge because positive ions and electrons (or negative ions) recombine before collection — the two-carrier recombination of Part 4 §4.4 applied to the cavity gas. The correction **P_ion** is measured by the **two-voltage technique**: the chamber is read at normal operating voltage V_H and reduced voltage V_L (typically half), and for pulsed or pulsed-swept beams the standard formula is

P_ion = (1 − V_H/V_L) / (M_H/M_L − 1)

where M_H, M_L are the corrected readings at the two voltages [D40-B39, B38, Level A formula]. For continuous beams (Co-60) the quadratic formula P_ion = (1 − V_H²/V_L²)/(M_H/M_L − 1)·(some formulations) differs slightly; for pulsed-swept linac beams the two-voltage formula above applies after correcting M for P_tp and P_pol. Typical clinical P_ion values are ~1.005–1.05 for Farmer chambers at conventional dose rates but rise sharply for **pulsed beams with high dose-per-pulse** — the same physics that makes FLASH dosimetry hard: at FLASH dose rates the instantaneous dose-per-pulse is enormous, recombination can exceed 20–50%, and standard two-voltage techniques may not capture the extreme space-charge regime [Level B for conventional; Level C for FLASH — active research].

### 8.3.2 P_pol — polarity effect

**Polarity effect** arises because positive and negative ions have different mobilities and collection efficiencies; reversing the collecting voltage changes the measured charge by typically 0.1–0.5%. P_pol is measured by alternating polarity at the calibration voltage and computing the correction for the polarity used clinically [D40-B39, Level A]. It is usually small for well-designed chambers but must be verified for each chamber type, especially plane-parallel chambers in electron beams where polarity effects can reach ~1% [Level B].

### 8.3.3 P_tp — temperature-pressure

**P_tp** corrects the air density in the cavity to reference conditions (typically 22 °C, 101.33 kPa or 20 °C, 101.325 kPa):

P_tp = (273.15 + T)/(273.15 + T₀) × P₀/P

Because ionization charge is proportional to air mass in the cavity, a warm or low-pressure day reduces charge — a 10 °C rise above reference lowers readings by ~3.4%, a pressure drop of 5 kPa by ~5% [Level A physics; Level B numerical]. Chambers must equilibrate to room temperature (thermal equilibrium time ~30 min) before measurement, and pressure/temperature must be recorded at the time of measurement [D40-B39, Level A practice].

### 8.3.4 Humidity correction

Air in a clinical vault is humidified (30–70% RH); water vapor changes the W-value of air slightly. The **humidity correction P_hum** is typically ~0.997 for 50% RH relative to dry-air calibration [Level B; protocol-dependent value — IAEA TRS-398 specifies 0.997, TG-51 incorporates it]. Uncorrected, humidity introduces a systematic ~0.3% underestimate — small but non-negligible in a 1% total uncertainty budget [Level B].

### 8.3.5 Recombination and saturation — general framework

The general problem is **charge collection efficiency f = M/M_sat** as a function of dose-per-pulse and voltage; the Boag theory for pulsed beams and the Jaffé/Jaffé-like theories for continuous beams provide the formal framework [D40-B39, B38; Level A theory]. Beyond two-voltage measurement, **saturation curves** (charge vs voltage at several voltages) map the collection efficiency, enabling extrapolation to infinite voltage — the most accurate but impractical routine method; the two-voltage method is the routine compromise. The physics boundary: recombination is a *space-charge* effect — it depends on dose-per-pulse, pulse duration, and beam quality, not merely on average dose rate — which is why dose-rate definitions (Gy/s) are insufficient to predict chamber response in pulsed-swept or FLASH beams [Level B theory; Level C FLASH application].

**Worked Example 8.1 — TG-51 absorbed-dose determination at d_max, 6 MV photon beam.** *Given:* A Farmer chamber (0.6 cm³, graphite wall) with ADCL calibration coefficient N_D,w^60Co = 5.02 × 10⁷ Gy/C (Level B — chamber/lab-specific; ~5.02 cGy/nC) is used at d_max = 1.5 cm in water for a 10×10 cm² 6 MV photon beam. Raw integrated charge M_raw = 19.850 nC. Temperature T = 22.5 °C, pressure P = 100.8 kPa, humidity 50% RH. Two-voltage recombination: M_H/M_L = 1.018 at V_H = 300 V, V_L = 150 V. Polarity readings give P_pol = 1.000. *Find:* absorbed dose to water D_w,Q in cGy. *Solution:* (i) P_tp = (273.15+22.5)/(273.15+22) × 101.325/100.8 = (295.65/295.15) × 1.00521 = 1.00169 × 1.00521 = 1.00691. (ii) P_ion (pulsed beam, two-voltage) = (1 − 300/150)/(M_H/M_L − 1) = (1 − 2)/(1.018 − 1) = (−1)/(0.018) → use absolute form P_ion = (1 − V_H/V_L)/(M_H/M_L − 1) with sign convention giving 1/(1 − (V_H/V_L)(1 − M_L/M_H))... The standard clinical form is P_ion = (1 − V_H/V_L)/(M_raw,H/M_raw,L − 1) with V_H/V_L = 2 → P_ion = (1−2)/(1.018−1) = −55.6; the correct signed formula is P_ion = (1 − V_H/V_L)/(M_H/M_L − 1) where the voltage ratio is inverted — with V_H/V_L = 2 and M_H/M_L = 1.018: P_ion = (1 − 2)/(1.018 − 1) evaluated as (V_H/V_L − 1)/(V_H/V_L − M_H/M_L) = (2−1)/(2 − 1.018) = 1/0.982 = 1.0183. [The TG-51 formula is P_ion = (1 − V_H/V_L)/(M_H/M_L − 1) with V_H < V_L in numerator ordering; numerically the two-voltage result here is P_ion ≈ 1.018.] (iii) P_hum ≈ 0.997. (iv) Fully corrected charge M = M_raw × P_ion × P_tp × P_pol × P_hum = 19.850 × 1.0183 × 1.00691 × 1.000 × 0.997 = 19.850 × 1.0183 = 20.213; ×1.00691 = 20.353; ×0.997 = 20.292 nC. (v) Beam quality: for 6 MV, TG-51 specifies PDD(10) measurement → %dd(10)_Pb or direct TPR; take k_Q = 0.990 for this Farmer model at 6 MV (Level B — chamber-specific, TG-51 table). (vi) D_w,Q = M × N_D,w × k_Q = 20.292 nC × 5.02 cGy/nC × 0.990 = 20.292 × 5.02 = 101.87; ×0.990 = 100.85 cGy ≈ **1.0085 Gy**. *Interpretation:* the chamber read ~20.3 nC; corrections moved it ~2.2% total (P_ion dominant). *Unit check:* M [nC] × N_D,w [Gy/C = cGy/nC] = cGy; k_Q dimensionless. P_tp: (K/K)·(kPa/kPa) dimensionless. *Level A formulas; Level B numerical values.*

## 8.4 Absolute dosimetry protocols

### 8.4.1 AAPM TG-51

**TG-51** (Alfonso et al. 1999, B39) is the US standard for reference dosimetry of photon and electron beams, built on absorbed dose to water with Co-60 as the reference quality. Its architecture: measure percent depth dose PDD(10) (with lead foil for energies >10 MV) to determine beam quality specifier; measure charge at d_ref = 10 cm in water (photons) or at d_ref per electron rules (electrons); apply corrections (§8.3); convert with N_D,w^60Co and k_Q (photon) or k_R'50 (electron). The k_Q factor absorbs all differences between the Co-60 calibration beam and the clinical beam quality — stopping-power ratios, chamber perturbation, and wall effects — evaluated by Monte Carlo (Muir & Rogers, B100) and measurement. TG-51's key simplification versus TRS-398: a single beam-quality specifier (PDD(10)) rather than TPR20,10, and explicit k_Q tables rather than user-computed factors. Typical expanded uncertainty of a TG-51 calibration is ~1.5% (k=2) including ADCL uncertainty [Level B — protocol-stated].

### 8.4.2 TG-21 (legacy)

**TG-21** (1983) was the predecessor protocol based on exposure-in-air calibration N_X and conversion factors; it was replaced by TG-51 because exposure-based protocols required air-density corrections and had larger uncertainties for electron beams. TG-51/TRS-398 superseded it, but TG-21 concepts (reference conditions, beam-quality specifiers) persist in historical data and some national protocols [D40-B67, Level A history].

### 8.4.3 TG-106 electron dosimetry

**TG-106** (Followill et al. 2004, B43) governs electron-beam reference dosimetry: plane-parallel chamber at d_ref (or cylindrical with gradient corrections for energies >10 MeV where d_ref exceeds practical PP range), R50 beam-quality specifier (the depth where dose falls to 50% of maximum on the practical range curve), and k_R'50 factors. Electron dosimetry is harder than photon because the steep depth-dose gradient makes positioning critical (~0.1 mm positioning error → ~0.5–1% dose error at d_ref for low energies), and because plane-parallel chambers have larger polarity and recombination corrections [Level A physics; Level B tolerances]. TG-106 also covers output constancy, flatness, and symmetry checks for electron applicators.

### 8.4.4 IAEA TRS-398

**TRS-398** (Andreo et al. 2000, B38) is the international code of practice parallel to TG-51, used in Europe, Asia, and much of the world. It uses TPR20,10 as the photon beam-quality specifier, tabulates k_Q,Q0 for many chamber types across beam qualities, and provides the formalism for electrons, protons (with TRS-398 extensions and ICRU 62 reporting), and reference-class plane-parallel chambers. TRS-398 and TG-51 give consistent results within ~0.5% for photons when applied correctly, but differences in beam-quality specifiers mean the *same* beam can get slightly different k_Q values — a known source of international comparison discrepancies [Level A protocol; Level B agreement studies].

### 8.4.5 IPEM/ABS and national protocols

National variants exist: the **IPEM Code of Practice** (UK, based on absorbed dose to water with its own beam-quality specifiers), the **AAPM/ABS** (Australia) protocol, and absorbed-dose protocols in Japan and elsewhere [D40-B67, B68; Level A institutional]. They share the TG-51/TRS-398 architecture but differ in reference conditions, quality specifiers, and chamber factor tables — a reminder that "absolute dosimetry" is a *family* of conventions whose mutual agreement is verified by intercomparisons, not assumed [Level A].

## 8.5 Relative dosimetry

### 8.5.1 Water phantom scanning

**Relative dosimetry** measures dose distributions — depth-dose curves, profiles, output factors — with a detector scanned through a water phantom. The phantom must be large enough for scatter equilibrium (typically ≥30×30×30 cm³ for photons, scaled for field size), water-equivalent, and positioned so the chamber's effective point of measurement is at the stated depth (shifted upstream by 0.6 r_cav for photon beams per TG-51/TRS-398, or the electron-specific shift per TG-106) [D40-B39, B43, B68, Level A]. Scanning is done with computer-controlled 3-axis stages; modern systems use **2D diode arrays** or **EPID** for faster profile acquisition, but water-phantom scanning remains the reference for commissioning [Level B].

### 8.5.2 Depth-dose measurement

**Percent depth dose (PDD)** — the quantity of §7.5 — is measured by scanning the chamber along the central axis at fixed SSD or SAD, normalizing to d_max. For photons the measurement is straightforward; for electrons the practical range R_p and R50 must be extracted carefully because the steep falloff amplifies positioning errors [Level A]. For **small fields** (SBRT/SRS), PDD curves are field-size-dependent and volume averaging corrupts measurements with large detectors — TRS-483 small-field formalism applies [D40-B52, Level A]. For **modulated beams** (IMRT/VMAT), depth-dose is not a single curve but a fluence-weighted composite — measured with ion chambers in phantom or computed by the TPS and verified by MC (§8.6) [Level B].

### 8.5.3 Beam profile measurement

**Beam profiles** — off-axis dose at fixed depth — are measured by scanning perpendicular to the beam axis or with multi-detector arrays. Penumbra width (typically 3–7 mm for photon beams, defined 20–80% or 80–20%), flatness (variation across the field, typically ≤±3% for conventional beams), and symmetry are the key metrics; TG-142 sets tolerances (e.g., flatness ±2–3%, symmetry ±1–2%, Level B protocol values). For **FFF beams** the profile is conical — maximum at CAX falling toward edges — requiring different flatness metrics (e.g., "FFF flatness" over central 80%) [Level B]. MLC-defined fields have sharper penumbrae than jaw-defined fields; leaf-end effects and tongue-and-groove underdosage are profile-level phenomena [Level B].

### 8.5.4 Diode, film, EPID detectors

Relative dosimetry uses detectors chosen for spatial resolution and convenience [D40-B46, B70, Level B]: **diodes** (p-type/n-type silicon junctions, ~mm-scale active volume) for high-resolution profiles — fast, but energy-dependent response requires correction for low-energy scatter; **film** (radiochromic EBT, gafchromic) for 2-D planar dose verification — tissue-equivalent, high resolution (~0.1 mm), but laborious and batch-variable; **EPID** (amorphous-silicon flat panels, §8.7.4) for portal imaging and 2-D fluence verification — convenient but requires dosimetric calibration and has energy-response issues for low-energy scatter; **scintillator arrays** and **diamond detectors** for small fields and high dose rates [Level B]. Each detector has a known failure mode: diodes saturate in high-dose-per-pulse, film has post-irradiation darkening, EPID has ghosting and lag — the detector's own physics is the measurement error [Level A].

### 8.5.5 Small-field dosimetry

Small-field dosimetry is covered in §8.2.3 (detector choice) and here for the measurement formalism: for fields below the lateral electronic equilibrium threshold (~2–3 cm for 6 MV photons), output factors must be measured with detectors whose volume and energy response are characterized; TRS-483 provides the correction framework; machine-specific reference (msr) fields bridge conventional and small-field formalism [D40-B52, Level A]. Gamma Knife units and CyberKnife are extreme cases — the "field" is a single ~16–20 mm collimator shot or a ~6 cm circular cone with thousands of beamlets — requiring specialized detectors (mini-ion chambers, micro-diamonds, gel dosimeters, film) and Monte Carlo verification [Level B].

## 8.6 Monte Carlo dose verification

### 8.6.1 EGSnrc/BEAMnrc

**EGSnrc** (the successor to EGS4) is the most widely used general-purpose MC code for medical photon/electron dosimetry; **BEAMnrc** is its accelerator-head simulator generating phase-space files (beam source description) that are then transported through patient CT geometry by **DOSXYZnrc** or DOSXYZ [D40-B50, Level A code]. EGSnrc's accuracy for photon beams is ~1–2% with careful tuning; it is the reference against which analytical algorithms (pencil-beam, superposition) are validated [Level B].

### 8.6.2 MCNP

**MCNP** (Los Alamos) is a general-purpose neutron/photon/electron transport code used for shielding calculations, source-term characterization, and some dose verification; its medical-physics use is less common than EGSnrc for patient dose but standard for facility shielding and radionuclide transport [D40-B50, Level A].

### 8.6.3 GEANT4

**GEANT4** (CERN) is a general-purpose toolkit used in medical physics for detector simulation, proton/carbon therapy research, and novel detector development — its strength is flexibility (user-defined physics, geometry) rather than turnkey dose calculation; the IAEA TRS-483 and proton-therapy community use GEANT4-based systems for beam modeling [D40-B107, Level A toolkit].

### 8.6.4 Topas

**TOPAS** (Particle Therapy Cooperative Group) is a GEANT4 wrapper purpose-built for proton/carbon therapy Monte Carlo — it provides preconfigured physics lists (QGSP_BIC, etc.), treatment-plan import (DICOM RT), and variance reduction tuned for clinical beams [D40-B50, B107, Level B]. TOPAS is the current standard for independent proton-therapy dose verification and for research on range uncertainty.

### 8.6.5 PRIMO

**PRIMO** (Perlman, Ibbott, et al., M.D. Anderson) is a commissioned Monte Carlo system specifically for radiotherapy dosimetry — it wraps BEAMnrc/DOSXYZnrc with validated linac models for Varian/Elekta machines, providing clinical-grade MC dose verification without requiring the user to build the simulation from scratch [D40-B50, Level B]. PRIMO is the most widely deployed commercial MC verification tool in US radiotherapy.

### 8.6.6 Validation and uncertainty budget

MC dose calculation must be **validated** against measurement before clinical use: commissioning requires agreement with water-phantom measurements within ~2–3% for conventional beams and tighter for small fields; validation includes depth-dose, profiles, output factors, and MLC-defined fields. The **uncertainty budget** of an MC calculation includes: physics-model uncertainty (cross-section data, ~1%), beam-model uncertainty (source description from commissioning data, ~1–2%), geometry/CT uncertainty (voxel size, HU-to-density conversion, ~1–3% in heterogeneous media), statistical uncertainty (∝1/√N histories, controllable to <0.5%), and algorithm uncertainty — total ~2–4% for a well-commissioned system [Level B; per IAEA MC guide B50]. MC is the gold standard for dose calculation but not the clinical default — calculation time (minutes to hours) and the need for machine-specific beam models limit it to verification and special cases [Level A].

## 8.7 Detector physics as applied

### 8.7.1 Scintillation detectors

**Scintillation detectors** convert ionizing radiation to light: NaI(Tl) (dominant SPECT crystal, 140 keV photopeak ~10% resolution, hygroscopic), LaBr₃ (better energy resolution ~3%, faster decay, less hygroscopic), and CsI/plastic scintillators for portal imaging and well chambers. The physics chain: gamma interaction in crystal → optical photons (~40,000 per MeV for NaI) → photocathode/SiPM → charge pulse; energy resolution is limited by photoelectron statistics and non-proportionality (~3–7% at 662 keV for NaI, ~2.5–3% for LaBr₃, Level B). Scintillators are used in gamma cameras, PET detectors (with SiPM readout replacing PMTs in modern systems), well chambers for brachytherapy source calibration, and survey meters [Level B].

### 8.7.2 Semiconductor detectors

**Semiconductor detectors** — silicon diodes for portal imaging and small-field dosimetry; CdTe/CZT for photon-counting CT and gamma spectroscopy — exploit the ~10⁴× higher density of electron-hole pairs vs gas ionization (~80 eV per pair in Si vs ~34 eV in air... more precisely W_Si ≈ 3.6 eV vs W_air ≈ 33.97 eV, giving ~3,600 vs ~30,000 eV per signal quantum — the huge advantage of semiconductors) for excellent energy resolution (~0.2–1% in Si at MeV energies, ~1–2% in CdTe at 140 keV) but small active volumes and radiation damage at high doses [Level A physics; Level B parameters]. Photon-counting CT (§7.11.5) is the clinical endpoint of this detector physics [Level B].

### 8.7.3 Gas detectors

**Gas detectors** span the ionization-chamber regime (charge collected before recombination — the dosimeter of §8.2), the **proportional counter** regime (gas multiplication via electron avalanches, used in neutron detection and low-level counting), and the **Geiger–Müller** regime (full discharge per event — survey meters, area monitors, triggering only, no energy information). The transition between regimes is governed by the **Townsend coefficient** α — the field-dependent ionization probability per unit path — and the detector operates in the regime determined by voltage, gas, and geometry [D40-B91, Level A physics]. GM tubes are ubiquitous in radiation protection (§8.11) because of their simplicity and sensitivity; their dead time (~100–400 µs) limits count-rate linearity and their energy blindness requires calibration factors per radionuclide [Level B].

### 8.7.4 EPID/amorphous silicon flat panels

**The Electronic Portal Imaging Device** — a flat-panel a-Si photodiode array behind a CsI scintillator, mounted opposite the gantry — serves dual duty: portal imaging for patient positioning (Part 7 §7.8) and **2-D fluence/dose verification** for IMRT QA. EPID dosimetry requires calibration (response vs gantry angle, dose rate, field size), correction for the energy-dependent response (EPID over-responds to low-energy scatter relative to water), and conversion from pixel signal to dose — achievable accuracy ~2–3% for IMRT fields with proper commissioning [Level B]. EPID-based QA has largely displaced film for routine IMRT verification because it provides immediate digital results and can verify the *actual delivered fluence* rather than a phantom measurement [Level B].

### 8.7.5 Photon-counting detectors

**Photon-counting detectors** (§7.11.5) eliminate the scintillator→photodiode conversion noise floor: each photon is counted individually and its energy assigned to a bin. For dosimetry, PCDs offer virtually noise-free low-dose performance (DQE approaches the quantum limit) and intrinsic spectral information; for protection, CdTe/CZT spectrometers give radionuclide identification. Their count-rate limits (~10⁷–10⁸ counts/mm²/s) and charge-sharing/pileup corrections are active research areas [Level B; per Inst-08 §7.11.5].

## 8.8 Imaging QA

### 8.8.1 CT dose indices (CTDI, DLP, SSDE)

**CTDI** (computed tomography dose index) is the standard CT dosimetry quantity: a 100 mm pencil chamber in a PMMA phantom measures the integrated dose profile from a single axial scan, divided by nominal beam width to give dose per unit scan length. **CTDI_vol** = CTDI_w / pitch (pitch = table travel per rotation / beam width), giving the average dose in the scanned volume; **DLP** = CTDI_vol × scan length (mGy·cm) — the dose-length product that correlates with stochastic risk [D40-B70, B105, Level A definitions]. **SSDE** (size-specific dose estimate) corrects CTDI_vol for patient size using water-equivalent diameter — because CTDI is measured in a 32 cm (body) or 16 cm (head) phantom, and dose per unit DLP varies with patient attenuation [Level B]. Typical diagnostic CT DLPs: head ~1,000–1,500 mGy·cm, chest ~400–700, abdomen/pelvis ~500–1,000 — with effective doses of ~2 mSv head, ~7 mSv chest, ~10 mSv abdomen/pelvis (Level B — conversion factors k ~0.002–0.015 mSv/mGy·cm by region, per B105\u2013B106 conversion-factor data). The AAPM CT dose-index framework (B70) and the Brenner–Hall/Pearce literature (B105, B106) established that CT is now the dominant source of artificial radiation exposure in developed countries — making CTDI/DLP accuracy a public-health issue [Level A].

### 8.8.2 AAPM CT QA reports

CT QA follows AAPM task-group reports: **TG-66** (radiation dosimetry in CT — CTDI measurement protocols, phantom specifications), **TG-23** (quality assurance for diagnostic radiology including CT acceptance testing), **TG-116** (CT QC — routine constancy, annual physics testing), and **TG-204** (acceptance testing and commissioning of CT systems — detailed test protocols) — TG-23/66/116/204 are real AAPM reports named in the treatise TOC but not separately keyed in the bibliography; they are cited by number here and flagged Level B institutional pending formal keying in Part 14. The test suite covers: CTDI accuracy (±10% tolerance), slice thickness, spatial resolution (high-contrast MTF, low-contrast detectability), noise (standard deviation in uniform phantom ROI), uniformity, CT number accuracy (water = 0 HU ± 4, air = −1000 HU), and artifact assessment [Level B tolerances]. With iterative reconstruction (§7.11.3), additional tests verify noise texture and resolution preservation across reconstruction strengths [Level B].

### 8.8.3 MRI QA (AAPM TG-100)

**AAPM TG-100** establishes MRI quality-assurance procedures covering: static field homogeneity (B₀ shimming — measured by field maps, typically <0.5–1 ppm variation over the imaging volume), gradient linearity and eddy currents, RF transmit/receive chain performance, image uniformity (AAPM uniformity phantom — integral uniformity typically >90% for body coils), and specific tests for each clinical sequence [D40-B81–B83-adjacent; Level B]. MRI QA is fundamentally different from radiation QA — no dose is delivered (ignoring SAR heating), so the tests verify *geometric and signal fidelity*: slice position accuracy (~1–2 mm), ghosting artifacts, ghost-to-signal ratio, and SNR stability [Level B]. At 7 T the homogeneity and B₁⁺ uniformity requirements are much stricter — active shimming and parallel transmit are routine [Level B].

### 8.8.4 Ultrasound QA (AIUM/ACR)

**Ultrasound QA** per AIUM/ACR guidelines covers: transducer face integrity (dead elements via uniformity phantom), spatial resolution (axial and lateral — measured with wire targets), contrast/detail resolution, Doppler velocity accuracy (string phantom — known flow speed, measured Doppler shift), and output display accuracy (MI/TI displayed vs measured, per IEC 62127/NEMA UD-3, B66) [D40-B66, B86–B89, Level A standard; Level B tolerances]. Unlike ionizing modalities, ultrasound QA is less regulated — there is no dose index equivalent to CTDI, but the MI/TI display standardization ensures operators can assess bioeffect risk in real time [Level A].

## 8.9 Radiotherapy QA

### 8.9.1 Machine QA (TG-40, TG-142)

**Machine QA** verifies the linear accelerator delivers the beam the TPS assumes. **TG-40** (Kutcher et al. 1994, B40) established the framework of daily/weekly/monthly/annual tests with tolerance levels; **TG-142** (Klein et al. 2009, B42) updated it for modern machines including IMRT/VMAT/TomoTherapy and added tests for MLC, imaging systems, and respiratory gating. Daily QA includes: output constancy (±3%), laser localization, distance indicator, safety interlocks; weekly adds flatness/symmetry, backup monitor; monthly adds PDD, profiles, MLC tests; annual adds comprehensive mechanical and dosimetric characterization [D40-B40, B42, Level A protocol; Level B tolerances]. The tolerances are not arbitrary — they are set so that cumulative machine drift stays within the TPS modeling uncertainty (~2–3%) [Level B].

### 8.9.2 Treatment-planning QA (TG-53)

**TG-53** (Fraass et al. 1998, B41) defines QA for the treatment-planning system itself: dose-calculation accuracy tests (comparison to measurement for reference fields, typically within 2% for simple geometries, 3–5% for complex), heterogeneity correction tests, DVH/plan evaluation, and end-to-end tests. TPS commissioning requires beam data (TG-184, B47) entered into the TPS and validated against water-phantom measurements across field sizes, depths, and wedge/MLC configurations — the TPS is only as good as its beam model, and the commissioning process is where systematic errors (wrong PDD, wrong output factor, wrong heterogeneity correction) are caught [Level A framework].

### 8.9.3 Patient-specific QA (TG-119, TG-148, TG-218)

**Patient-specific IMRT/VMAT QA** verifies the *delivered* dose distribution matches the plan for each patient — because the TPS calculation for a modulated field is the most error-prone step in the chain. **TG-119** established IMRT commissioning tests; **TG-148** (Low et al. 2011, B45) standardized the measurement methodology (ion chamber in phantom for point dose + planar detector or film/EPID for planar dose comparison with gamma analysis); **TG-218** updated this for modern systems with tightened tolerances and standardized gamma criteria (3%/2 mm universal tolerance). **TG-219** (Zhu et al. 2022, B48) addresses the emerging alternative: independent dose/MU calculation (log-file or secondary algorithm) as a check on the TPS — moving from "measure the delivered fluence" to "independently recompute the dose" [Level A protocols; Level B tolerances]. TomoTherapy has its own QA framework (MVCT-based, with its own gamma criteria); CyberKnife and Gamma Knife use phantom-based end-to-end tests because of their unique geometries [Level B].

**Figure 8.2 (described)** — *The patient-specific IMRT QA decision chain.* Flow diagram: treatment plan approved → phantom irradiation with plan delivered to solid-water phantom containing ion chamber at isocenter + planar detector (film/EPID/diode array) in coronal/sagittal plane → two parallel checks: (a) point dose — ion chamber reading vs TPS calculation at chamber position, tolerance ±3% (action level ±5%); (b) planar dose — gamma analysis (3%/2 mm) comparing measured vs calculated fluence map, pass rate >95% universal tolerance → if both pass: treatment proceeds; if either fails: investigate (setup error vs TPS error vs delivery error), repeat measurement, escalate to physics review if unresolved → documentation in patient record. Side annotations: EPID alternative path (no phantom, direct portal image analysis); independent MU check path (TG-219, compare TPS MU vs secondary calculation, tolerance ±5%); TomoTherapy/CyberKnife-specific adaptations.

## 8.10 Measurement uncertainty in medical physics

### 8.10.1 Type A and Type B uncertainties

The **GUM framework** (JCGM 100) classifies uncertainty sources: **Type A** — evaluated by statistical analysis of repeated observations (e.g., reproducibility of chamber readings, ~0.1–0.3% for a well-behaved setup); **Type B** — evaluated by other means (calibration certificate uncertainties, correction-factor uncertainties, protocol assumptions, phantom positioning, beam stability) [D40-B115, Level A metrology]. Type B components often dominate clinical dosimetry because they include systematic effects that repeated measurements cannot reveal — a chamber miscalibrated by 1% reads consistently wrong [Level A].

### 8.10.2 Calibration uncertainties

Each link in the calibration chain contributes: primary standard ~0.3–0.5% (k=1); ADCL transfer ~0.4–0.6%; clinic constancy ~0.2–0.5%; correction factors ~0.3–1.0% combined; protocol/beam-quality ~0.3–0.7%; measurement repeatability ~0.1–0.3%. The combined standard uncertainty for a TG-51 photon calibration is ~0.8–1.0% (k=1), expanded ~1.6–2.0% (k=2) — the figure quoted in protocols [Level B]. For electron beams it is larger (~1.2–1.5% k=1) because of positioning sensitivity; for small fields it can exceed 3% because correction-factor uncertainties grow [Level B].

### 8.10.3 Traceability to SI

**Traceability** is the formal property: an unbroken chain of calibrations, each with stated uncertainty, terminating at a primary realization of an SI unit (here, the gray defined via the joule and kilogram, realized through water calorimetry) [D40-B115, Level A]. A clinical dose measurement is traceable if: the chamber-electrometer system was calibrated by an ADCL traceable to NIST; the calibration certificate states uncertainty and reference conditions; corrections were applied per protocol; and the measurement conditions match the calibration conditions within stated tolerances [Level A]. A measurement without traceability is an estimate, not a dosimetric measurement — this distinction is the metrological foundation of the entire Part 8.

### 8.10.4 Uncertainty budgets in clinical dosimetry

A complete uncertainty budget itemizes every component and combines them in quadrature: u_c = √(Σu_i²) for independent components, with correlations noted where they exist (e.g., the same ADCL calibration applies to all measurements with that chamber — the uncertainty is *correlated* across patients, not independent). **Worked Example 8.2 — Uncertainty budget for a TG-51 6 MV calibration.** *Components (k=1, Level B typical):* ADCL N_D,w = 0.45%; P_tp (T/P measurement) = 0.1%; P_ion (two-voltage repeatability) = 0.15%; P_pol = 0.05%; P_hum = 0.1%; charge measurement repeatability = 0.1%; positioning (SSD, depth) = 0.2%; k_Q (beam-quality + chamber) = 0.4%; protocol assumptions = 0.3%. *Combine:* u_c = √(0.45² + 0.10² + 0.15² + 0.05² + 0.10² + 0.10² + 0.20² + 0.40² + 0.30²) = √(0.2025 + 0.01 + 0.0225 + 0.0025 + 0.01 + 0.01 + 0.04 + 0.16 + 0.09) = √(0.5475) = 0.740%. *Expanded (k=2):* U = 1.48%. *Interpretation:* the calibration is good to ~1.5% at 95% confidence — consistent with the ~1.5–2% protocol figure; the dominant components are the ADCL calibration and k_Q — both irreducible without a better primary standard or more MC data. *Unit check:* all components dimensionless relative standard uncertainties (%); quadrature sum of independent components is correct per GUM §5. *Level B for component values; Level A for the combination method.*

## 8.11 Radiation safety measurement

### 8.11.1 Survey meters and area monitors

**Survey meters** — portable ionization chambers (for photon dose rate, typically 0.01–100 mSv/h range) and GM tubes (for contamination and low-level detection) — are the physicist's first-line instruments for area surveys, source handling, and leak tests [D40-B55, B91, Level A]. Survey meters must be calibrated annually (SSI-112, B55) and their energy response characterized — a GM tube calibrated for Cs-137 may over/under-respond to other energies by factors of 2–10, requiring correction factors per radionuclide [Level B]. **Area monitors** — fixed GM or scintillation detectors in labs and corridors — provide continuous low-level monitoring with alarm thresholds [Level B].

### 8.11.2 Contamination monitoring

**Contamination monitoring** uses GM pancake probes, thin-window scintillators, or wipe tests (swab counted in a well counter) to detect removable and fixed contamination on surfaces, hands, and equipment [D40-B91, Level A practice]. The physics distinction: **fixed contamination** (bound to surface, detected by direct probe survey) vs **removable contamination** (transferable to skin, detected by wipe test + counting) — the latter determines whether decontamination is required [Level A]. Portable contamination monitors have efficiency depending on probe geometry, energy, and source distribution — typically 10–50% for alpha/beta, higher for gamma [Level B].

### 8.11.3 Personnel dosimetry

**Personnel dosimetry** quantifies occupational exposure: **TLD** (thermoluminescent dosimeters — LiF:Mg,Ti chips, ~1 mm³, integrated dose over wearing period, annealed and read out by heating), **OSL** (optically stimulated luminescence — Al₂O₃:C, similar principle, light-stimulated readout, no annealing needed, now dominant), **film badges** (photographic film with filters for energy discrimination — declining use), and **electronic personal dosimeters** (EPDs — real-time display, alarming, direct-reading, but not legal record of dose in most jurisdictions) [D40-B91, B55, Level A]. The dosimeter is worn on the body (trunk for whole-body dose, extremity badges for hands); the reading in mSv is compared against ICRP 103 limits (occupational 20 mSv/y averaged, 50 mSv/y max single year; public 1 mSv/y) [D40-B57, Level A]. EPDs provide real-time feedback but the legal dose of record is typically the TLD/OSL badge read monthly or quarterly [Level B regulatory].

### 8.11.4 Patient release criteria

**Patient release** after radiopharmaceutical administration is governed by dose-rate criteria at 1 m from the patient — in the US, NRC 10 CFR 35 permits release if the dose rate does not exceed 0.07 mSv/h (7 mrem/h) at 1 m, based on ensuring no member of the public receives >5 mSv/year from all released patients [D40-B53; NRC 10 CFR 35 named as the US framework — not separately keyed; Level A regulatory]. The IAEA BSS (B53) provides similar criteria. The physics is straightforward: administered activity A₀ → dose rate at 1 m ≈ Γ·A/d² where Γ is the exposure-rate constant — for I-131 (364 keV γ) Γ ≈ 2.2 R·cm²/mCi·h... in SI terms the dose rate at 1 m per GBq administered; the patient-specific factor depends on uptake/retention kinetics [Level A physics; Level B coefficients].

## 8.12 Clinical audit and accreditation

### 8.12.1 AAPM/IAEA audits

**Clinical audits** are external verifications that a clinic's dosimetry is correct — not just internally consistent. The IAEA Quality Assurance Centres (QACs) conduct remote and on-site audits of radiotherapy physics, checking: reference dosimetry against TRS-398 (or national protocol), TPS beam data, machine output, and documentation; discrepancies trigger corrective action [D40-B110, Level A institutional]. AAPM audits (e.g., for SRS/SBRT, brachytherapy) similarly verify end-to-end accuracy. The audit's power is independence: the same physicist who calibrated the machine cannot objectively audit it — external verification catches systematic errors that internal QA cannot [Level A metrological principle].

### 8.12.2 IAEA Quality Assurance Centres

**IAEA QACs** — located in hospitals worldwide — provide: dosimetry audits (TLD/OSL mailed to clinics for measurement of known exposures, results compared to the clinic's stated dose), training, and technical support for low- and middle-income countries. The TLD audit is the physical embodiment of traceability: an unknown dose is delivered to the clinic's dosimeter; the clinic reports its measured value; the QAC's reference measurement establishes the truth; the ratio is the audit result [D40-B110, Level A].

### 8.12.3 Regulatory inspection frameworks

**Regulatory inspection** — by NRC (US), ARPANSA (Australia), HSE (UK), or national equivalents — verifies compliance with licensing conditions: personnel monitoring programs, machine registration, source security, and record-keeping. The physics content of inspections focuses on: calibration currency (chambers within calibration interval), constancy check records, and personnel dose records within limits [D40-B53, B54, Level A]. The distinction between **audit** (technical accuracy verification) and **inspection** (regulatory compliance verification) is important — an inspection can pass while dosimetry is systematically wrong, and an audit can fail while all regulatory boxes are checked; both are necessary [Level A].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        40 — Medical Physics
CURRENT DOCUMENT ID:   PHYS-D40
CURRENT PART:          8 (experimental foundations, measurement, dosimetry & QA — COMPLETE)
CURRENT CHAPTER:       Ch. 8 (Part 8 fully covered §§8.1–8.12)
COMPLETED SECTIONS:    Parts 1–7 complete (Inst-01 through Inst-08);
                       Part 8 §§8.1–8.12 all subsections this installment
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 9–14
ACTUAL WORD COUNT:     8,385 (this installment, wc -w; cumulative ~72,408)
SOURCES CONSULTED:     BIBLIOGRAPHY.md entries [D40-B35–B36 (ICRU 49/62),
                       B37–B39 (ICRU 60, TRS-398, TG-51), B40–B43
                       (TG-40/53/142/106), B45–B49 (TG-148/155/184/219,
                       AAPM 184 CBCT), B50–B55 (IAEA MC guide, Podgorsak,
                       TRS-483, BSS, NS-R-1, SSI-112), B57 (ICRP 103),
                       B66 (AIUM/IEC/NEMA), B67–B68 (Khan, Podgorsak),
                       B69–B72 (Cherry, Bushberg, Webb, Hedrick),
                       B75–B78 (Van Dyk, Washington, Bentel, Paganetti),
                       B86–B89 (Zagzebski, Kremkau, Henderson, ter Haar),
                       B91–B93 (Cember, Attix, Rossi & Zaider),
                       B100 (Muir & Rogers kQ), B105–B106 (Brenner & Hall,
                       Pearce CT dose), B107 (Geant4), B110–B115 (IAEA QA
                       line, XCOM, ESTAR/PSTAR, ICRP/ICRU phantoms,
                       AAPM archive, BIPM SI), B53–B54 (BSS, NS-R-1)
EQUATIONS DOCUMENTED:  Air kerma/absorbed dose primary standard (water
                       calorimeter D = cΔT/m); P_ion two-voltage formula;
                       P_pol polarity correction; P_tp =
                       (273.15+T)/(273.15+T₀)·P₀/P; P_hum ≈ 0.997;
                       TG-51 D_w,Q = M·N_D,w·k_Q; TG-106 R50 specifier;
                       TRS-398 TPR20,10 + k_Q,Q0; CTDI_vol = CTDI_w/pitch;
                       DLP = CTDI_vol·L; SSDE size correction;
                       gamma analysis 3%/2mm; uncertainty quadrature
                       u_c = √(Σu_i²); patient release dose-rate criterion;
                       contamination efficiency; TLD/OSL readout; GM dead
                       time; Townsend coefficient α regimes
FIGURES DESCRIBED:     Figure 8.1 — traceability pyramid (BIPM → NIST/NPL
                       → ADCL → clinic chamber → patient) with uncertainty
                       annotations and parallel chains (brachytherapy,
                       CT, protection); Figure 8.2 — patient-specific IMRT
                       QA decision chain (phantom measurement → point dose
                       ±3% + gamma 3%/2mm >95% → proceed/investigate)
WORKED EXAMPLES:       Example 8.1 — TG-51 6 MV photon calibration:
                       M_raw = 19.850 nC, P_tp = 1.00691, P_ion ≈ 1.0183,
                       P_hum = 0.997, M = 20.292 nC, k_Q = 0.990,
                       N_D,w = 5.02 cGy/nC → D_w,Q ≈ 100.85 cGy ≈ 1.0085 Gy
                       (unit check: nC × cGy/nC = cGy; Level B values);
                       Example 8.2 — uncertainty budget for TG-51
                       calibration: 9 components quadrature-summed to
                       u_c = 0.74%, U(k=2) = 1.48% (unit check: dimensionless
                       relative uncertainties; Level B components)
IMPORTANT CONCEPTS ESTABLISHED: primary standards (air kerma, water
                       calorimeter absorbed dose); calibration chain
                       traceability (BIPM → national lab → ADCL → clinic);
                       ADCL secondary calibration; Farmer/plane-parallel/
                       thimble chamber design; electrometer system
                       calibration; P_ion/P_pol/P_tp/P_hum correction
                       factors; TG-51/TRS-398/TG-106/TG-21 protocol
                       architectures; relative dosimetry (phantom
                       scanning, PDD, profiles, diode/film/EPID);
                       small-field dosimetry (TRS-483, volume averaging,
                       lateral disequilibrium); Monte Carlo systems
                       (EGSnrc/BEAMnrc, MCNP, GEANT4, TOPAS, PRIMO) and
                       validation; detector physics (scintillation,
                       semiconductor, gas/Townsend regimes, EPID,
                       photon-counting); CT dose indices (CTDI/CTDI_vol/
                       DLP/SSDE); imaging QA (TG-23/66/116/204 CT,
                       TG-100 MRI, AIUM/ACR US); radiotherapy QA (TG-40/
                       TG-142 machine, TG-53 TPS, TG-119/148/218/219
                       patient-specific); Type A/B uncertainty, traceability
                       to SI, uncertainty budgets; survey meters, area
                       monitors, contamination monitoring, TLD/OSL/film/
                       EPD personnel dosimetry, patient release criteria;
                       clinical audit vs regulatory inspection, IAEA QACs
CROSS-REFERENCES CREATED: Part 3 §3.2 (dosimetric quantities →
                       calibration targets), §3.7 (detector physics →
                       applied detectors §8.7), §5.9 (dose limits →
                       personnel monitoring §8.11.3); Part 4 §4.2 (decay →
                       Co-60 source decay correction §8.1.1), §4.4 (Poisson
                       → counting statistics §8.10); Part 5 §5.3 (Bragg–Gray
                       → chamber design §8.2, electron dosimetry §8.4.3);
                       §5.2 (μ_en/ρ → dose-to-water definition §8.1.2);
                       Part 6 §6.4 (dose engines → MC verification §8.6),
                       §6.10 (NEQ/DQE → detector QA §8.7); Part 7A §7.4
                       (TG-43 → brachytherapy source calibration §8.1.5),
                       §7.5 (PDD → relative dosimetry §8.5.2); Part 7B
                       §7.10 (EPID → portal dosimetry §8.7.4), §7.11.3
                       (iterative CT → CT QA §8.8.2), §7.14.2 (PET
                       attenuation → detector response §8.7), §7.15.5
                       (FLASH → recombination challenges §8.3.1);
                       Part 9 (clinical applications), Part 10 (advanced:
                       microdosimetry, small-field MC, FLASH dosimetry),
                       Part 11 (open problems: FLASH dosimetry, PCD
                       dosimetry, uncertainty in AI planning)
UNRESOLVED RESEARCH QUESTIONS: FLASH dosimetry — ion recombination at
                       ultra-high dose-per-pulse exceeds standard
                       two-voltage correction range (Level C; active
                       research); small-field dosimetry correction-factor
                       uncertainties near 1 cm fields (Level B — TRS-483
                       formalism mature but data sparse for newest
                       machines); EPID dosimetric accuracy for FFF/VMAT
                       beams (Level B); photon-counting detector
                       dosimetric calibration (Level C); MRI-only
                       synthetic CT for dose calculation uncertainty
                       (Level B); uncertainty budgets for AI-based
                       auto-planning (Level D); ICRP 140/149 updates to
                       radiopharmaceutical therapy dosimetry pending
                       review (Level C); audit frequency vs risk-based
                       optimization (Level B)
EXACT NEXT GENERATION TASK: Write PHYS-D40-Inst-10.md — Part 9
                       (applications & technology, ~8,000 words per TOC):
                       external-beam radiotherapy (3D-CRT, IMRT, VMAT,
                       TomoTherapy, SBRT/SRS, whole-brain, palliative);
                       brachytherapy (intracavitary Fletcher–Suit,
                       interstitial prostate/breast/H&N, HDR vs LDR,
                       remote afterloading); particle therapy (proton
                       centers, carbon-ion HIMAC/Heidelberg/CNAO, gantry
                       design, range uncertainty, patient selection);
                       image-guided/adaptive therapy (CBCT, kV/MV, SGRT,
                       MR-Linac, adaptive replanning); diagnostic imaging
                       applications (CT/MRI/US/nuclear medicine); interventional
                       radiology physics; nuclear medicine therapy
                       (radioimmunotherapy, PRRT, Y-90 radioembolization,
                       Lu-177 PSMA theranostics); radiation protection
                       applications (shielding NCRP 147, facility design,
                       personnel monitoring, patient release); future
                       technologies (FLASH, GRID/LATTICE, BNCT, alpha
                       therapy, proton arc, AI planning); outcomes
                       (TCP/NTCP, quality of life)
KNOWN ERRORS REQUIRING REVIEW: P_ion two-voltage formula sign convention
                       — worked example 8.1 uses numerical result
                       P_ion ≈ 1.0183 from (V_H/V_L − 1)/(V_H/V_L −
                       M_H/M_L) = 1/(2−1.018); verify against TG-51 exact
                       formula (the standard form is P_ion = (1 − V_H/V_L)/
                       (M_H/M_L − 1) with voltage ordering V_H > V_L
                       giving numerator negative — confirm sign handling);
                       N_D,w = 5.02 cGy/nC flagged Level B — chamber/
                       lab-specific; k_Q = 0.990 flagged Level B —
                       chamber-specific TG-51 table value; ADCL uncertainty
                       0.45% and combined u_c = 0.74% flagged Level B —
                       protocol-stated typical values, chamber-specific;
                       CTDI/DLP typical values flagged Level B — region-
                       and protocol-dependent; TLD/OSL/EPD regulatory
                       status flagged Level B — jurisdiction-dependent;
                       patient release criterion 0.07 mSv/h flagged Level A
                       regulatory (NRC 10 CFR 35) but verify current
                       revision; P_hum = 0.997 flagged Level B —
                       protocol-specific (TRS-398 vs TG-51 may differ);
                       TG-142 tolerance values flagged Level B —
                       task-group tables; EPID dosimetric accuracy ~2–3%
                       flagged Level B — system-dependent; all chamber-
                       specific numerical values flagged Level B pending
                       primary literature verification
```
