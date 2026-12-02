---
title: "PHYSICS DOMAIN 40 — MEDICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-Inst-14.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D40
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 40
domain_title: Medical Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-25
research_cutoff_date: "2026-11-24 (Part-14 bibliography verification run 2026-11-25)"
target_word_count: "90,000"
actual_word_count: "(verified by wc -w after writing; see continuity record)"
completion_status: "COMPLETE — all 14 parts written; independent audit pending"
academic_level: "Postgraduate / research monograph; assumes university physics"
prerequisite_knowledge: "All of Parts 1–12 — production physics, transport,"
---
# PHYSICS DOMAIN 40 — MEDICAL PHYSICS

```
DOCUMENT ID:            PHYS-D40
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          40
DOMAIN TITLE:           Medical Physics
DOCUMENT TYPE:          Treatise (installment series — FINAL)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-25
RESEARCH CUTOFF DATE:   2026-11-24 (Part-14 bibliography verification run 2026-11-25)
TARGET WORD COUNT:      90,000
ACTUAL WORD COUNT:      (verified by wc -w after writing; see continuity record)
COMPLETION STATUS:      COMPLETE — all 14 parts written; independent audit pending
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes university physics
PREREQUISITE KNOWLEDGE: All of Parts 1–12 — production physics, transport,
                        dosimetric quantities, cavity theory, Monte Carlo,
                        dosimetry protocols, QA, the clinical delivery
                        landscape, advanced topics, comparative analysis, and
                        the reference & technical archive
PRIMARY SUBJECTS:       Critical synthesis (§§13.1–13.6); formal research
                        bibliography with Part-14 keying gap closure
                        (§§14.1–14.5); errata notes
RELATED DOMAINS:        PHYS-D04, D11, D14, D15, D20, D23, D38, D41, D42, D44,
                        D45, D48
MATHEMATICAL REQUIREMENTS: None new; synthesis evaluates Part 4–6 frameworks
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Bibliography keys [D40-B1–B141] in plan/BIBLIOGRAPHY.md;
                        Part-14 additions B122–B141 verified 2026-11-25
SECONDARY SOURCES:      Khan [D40-B67]; Podgorsak handbook [D40-B68]; Bushberg
                        [D40-B70]; Attix [D40-B92]; Cherry/Sorenson/Phelps
                        [D40-B69]
KNOWN LIMITATIONS:      Prose complete through Part 14. Residual flags:
                        machine/patient-specific values remain Level B;
                        FLASH mechanism Level D; LQ/LEM–MKM extrapolation
                        Level C; effective dose interpretation Level B;
                        linac-firsts institutional history Level B;
                        "NRG CC001" trial attribution unverified pending
                        audit; IEC 62244 and ASTM E595 found out-of-domain
                        and deliberately unkeyed.
NEXT INSTALLMENT:       NONE — series complete; next stage is the
                        independent audit per standards/AUDIT_PROMPT.md (S4)
```

**Installment:** 14 · **Parts covered:** Part 13 (complete — §§13.1–13.6) and Part 14 (complete — §§14.1–14.5) · **Evidence classification:** Level A–E tags inline per STANDARDS_ADDENDUM §S2. **Target-revision note:** cumulative corpus was ~103,881 words before this installment (~139% of the 75,000-word preferred target, ~115% of the 90,000 metadata target). Parts 13–14 are therefore *compressed*: Part 13 is a critical synthesis at monograph depth rather than essay depth, and Part 14 is a formal bibliography with a documented gap-closure audit rather than an exhaustive annotated list. Per MASTER_DIRECTIVE §4 the 75k–100k band is a preferred envelope; the corpus exceeds it because Parts 4–11 carried genuinely new physics at full budget.

---

# PART 13 — CRITICAL SCIENTIFIC SYNTHESIS

## 13.1 Intellectual achievements of medical physics

Medical physics is the discipline that converts *physics into medicine*: it is the only branch of physics whose primary deliverable is a dose to a named human being, reproducible to within a percent or better. Its intellectual achievements over the corpus surveyed here are of three kinds.

First, **a complete quantitative chain from production to biology**. Medical physics uniquely closes the loop that other physics disciplines leave open: the source (thermionic cathode, RF waveguide, radioactive decay, acoustic transducer, RF coil, annihilation pair) is specified, the transport is computed, the interaction coefficients are tabulated from first-principles data (NIST XCOM/ESTAR-PSTAR [D40-B111, B112]), the measurement is traceable to a primary standard (water calorimeter, free-air chamber [D40-B92]), the biological effect is modeled (LQ, RBE, TCP/NTCP [D40-B79, B101–B104]), and the clinical outcome is audited (TG-142, TG-148/218/219, IAEA QACs [D40-B42, B45, B48, B110]). No other applied-physics discipline integrates primary metrology, stochastic simulation, radiobiological modeling, and regulatory QA into a single engineering artifact — a treatment plan.

Second, **the institutionalization of precision**. The discipline invented its own certification apparatus: primary standards (NIST/NPL air-kerma and absorbed-dose realizations), secondary calibration laboratories (ADCLs), formal codes of practice (TRS-398, TG-51 [D40-B38, B39]), and external audits. The result is that a photon dose prescribed in Gy in any clinic on Earth is traceable to the SI gray within ~1–2% combined uncertainty [D40-B39; Level A for the chain]. This is arguably medical physics's deepest achievement — it made *medicine* a metrological science.

Third, **the demonstration that physics can be the limiting factor in biology**. The modern therapeutic gains of the field — IMRT/VMAT conformality [D40-B9, B10], SBRT ablative fractionation (RTOG 0618 [D40-B125]; prostate SBRT phase II [D40-B126]), proton and carbon Bragg-peak therapy [D40-B95–B97], and FLASH sparing [D40-B116–B121] — are each physics-limited before they are biology-limited. Conversely, diagnostic physics (CT dose indices, PET quantification, MRI contrast) determines the *information content* on which clinical decisions rest. Medical physics is therefore not a support discipline but a rate-limiting one.

Fourth, **a shared formal language across modalities**. The corpus shows that diagnostically opposite technologies — ionizing-radiation imaging, magnetic-resonance signal physics, and acoustic wave propagation — admit the same mathematical objects: linear-system descriptions (MTF/convolution), stochastic noise models (NEQ, Poisson counting), optimization under constraints (reconstruction, inverse planning), and uncertainty budgets (GUM Type A/B). This unity is itself an achievement: it means detector physics, image reconstruction, and dosimetry are one intellectual problem in three costumes, and cross-pollination (e.g., compressed-sensing ideas migrating from MRI to CT, statistical iterative reconstruction borrowing from emission tomography) is structural rather than accidental.

Fifth, **the creation of a regulatory-technical interface**. Medical physics invented the hybrid artifact types that now define the discipline's public face: codes of practice that are simultaneously physics and law (TRS-398 [D40-B38], TG-51 [D40-B39], patient-release criteria under 10 CFR 35 [D40-B127]); shielding reports that are both calculation and building code (NCRP 147/151 [D40-B60, B61]); and machine QA tolerances that are both statistics and safety (TG-142 [D40-B42]). The discipline's historical arc — from the erythema dose to the gray, from radium "miracle" to ALARA — is the story of physics negotiating, and mostly winning, the transition from artisanal hazard to quantitative practice.

## 13.2 Most powerful explanatory principles

The corpus supports a short list of genuinely powerful principles — frameworks that explain whole classes of observation rather than single facts:

1. **Energy-transfer partition** (μ_tr, μ_en, stopping-power ratios; Part 5). The decomposition of energy into transferred vs absorbed, collision vs radiative, kerma vs dose, is the single most productive formalism in the field: it explains why CPE fails at interfaces and megavoltage depths, why Bragg–Gray cavity theory works, and why high-Z materials alter spectra (beam hardening). [D40-B92, B111, B112; Level A]

2. **Exponential attenuation and its engineered exceptions.** The law I = I₀e^(−μx) organizes shielding, radiography, and radionuclide dosimetry; its breakdowns (buildup, scatter, heterogeneity, Bragg curve) are where the clinical physics lives — depth-dose, SOBP design, and range uncertainty are all statements about how and where exponentiality fails. [Level A for law, Level B for engineering corrections]

3. **Biological effect as a function of dose *distribution*, not dose alone.** The LQ survival model S = exp(−αD − βD²) [D40-B27, B79] — and its extensions (repair kinetics, incomplete repair, repopulation, RBE, OER) — reduced a century of empirical fractionation doctrine (Coutard's observations [D40-B5]) to a two-parameter quantitative theory. Its domain of validity is now the field's most contested assumption (§13.4). [Level B in classical domain]

4. **Inverse optimization under constraints.** Treatment planning is the paradigm example of modern computational physics applied to biology: the planner specifies objectives (dose to tumor, constraints to organs) and algorithms (gradient-based, stochastic, biological optimization [D40-B8–B10]) return feasible fluence maps. This reframed radiation oncology from "choose a field" to "solve a constrained optimization," and it is the template for nearly all computational medical physics. [Level A as method]

5. **The signal-detection currency of imaging.** MTF/PSF, NEQ/DQE, contrast-to-noise, and task-based detectability [D40-B69, B70, B86] provide a modality-independent language in which CT, MRI, ultrasound, PET, and SPECT quality are comparable quantities — the imaging analogue of absorbed dose. [Level A framework]

6. **Monte Carlo as arbiter.** Stochastic transport (EGSnrc, MCNP, GEANT4, TOPAS, PRIMO [D40-B50, B107]) became the reference against which every analytical dose engine is validated — and, in small fields and heterogeneous media, the engine of last resort. [Level A for method, Level B for clinical validation]

A useful summary figure of the whole discipline: **Figure 13.1** (conceptual schematic, not reproduced) — a horizontal flow diagram of the clinical chain: *source production → transport/beam shaping → patient interaction → detection/measurement → biological effect → outcome*, with each arrow labeled by the governing formalism (cross sections; attenuation; cavity theory; LQ/RBE; QA statistics). Every domain chapter of this treatise is a zoom into one arrow; Part 13's claim is that the arrows compose into a single engineering object — the treatment plan or diagnostic protocol — whose uncertainty budget is the sum of all of them.

Two asymmetries deserve emphasis. In **therapy**, the deliverable is energy deposition and the open problem is biological translation; in **diagnosis**, the deliverable is information and the open problem is dose-efficient information acquisition. The same physics (attenuation, noise, resolution, quantification) serves both, but the success criteria are inverted — therapy wants maximal effect per unit normal tissue, diagnosis wants maximal information per unit dose. This dual-use structure is why the field resists unification into a single subdiscipline and why the present treatise organizes around modalities rather than mechanisms.

## 13.3 Strongest experimentally verified results

Ranking by evidential solidity rather than clinical drama:

- **Primary standards and calibration chains** — air kerma and absorbed dose to water are realized at the ~0.1–0.5% level and transferred through secondary laboratories to clinics [D40-B38, B39; Level A].
- **Cavity theory and k_Q formalism** — Bragg–Gray/Spencer–Attix predicts chamber response to ~1% and underlies every absolute dosimetry protocol in the field [D40-B39, B92, B100; Level A].
- **Photon interaction cross sections** — XCOM tabulations agree with measurements at the percent level across 1 keV–100 GeV [D40-B111; Level A].
- **The LQ model within its classical domain** — fractionation response across thousands of cell and tumor experiments is fit by α/β parameters with reproducibility of order 10–20% [D40-B27, B79; Level B].
- **CT dose formalism** — CTDI/DLP→effective-dose conversion is institutionalized worldwide; magnitude of CT-associated population dose is measured, though individual-risk interpretation is contested [D40-B58, B128, B105–B106; Level A formalism, Level B epidemiology].
- **PET quantification** — SUV/SUV_peak standardization and attenuation/scatter correction yield quantitative tracer kinetics validated against arterial sampling [D40-B69, B98; Level A/B].
- **MRI signal physics** — Bloch-equation-derived signal models predict contrast quantitatively; parallel imaging (SENSE [D40-B30], GRAPPA [D40-B31]) and compressed sensing operate as predicted [Level A].
- **Clinical modality efficacy** — IMRT/VMAT dosimetric advantage [D40-B46, B47], SBRT tumor control (RTOG 0618 two-year primary-tumor control ~92%, [D40-B125]), prostate SBRT phase-II outcomes [D40-B126], and FLASH first-in-human feasibility (B120 electron, B121 proton) [D40-B116–B121] are trial- or registry-verified. Level A for delivery physics, Level B for clinical benefit.
- **Particulate therapy dosimetry** — Bragg-curve shape, range, and distal falloff are metrologically characterized; in-vivo range verification remains ~mm-level [D40-B97; Level B].

The pattern: everything that is a *physical measurement* is verified to percent level or better; everything that is a *biological extrapolation* is verified only to ~10–30% with contested tails. A corollary worth stating explicitly: the field's credibility rests on the asymmetry — dosimetry uncertainty (~1%) is an order of magnitude smaller than radiobiological parameter uncertainty (~10–30%), which is why clinical protocols treat dose as known and biology as uncertain, and why the highest-leverage research sits at the biology side of the boundary.

## 13.4 Conceptual and mathematical limitations

1. **The LQ model is a working hypothesis, not a law.** It assumes exponential repair, dose-independent α/β, and neglects dose-rate, LET-microstructure, and cell-cycle effects. At hypofractionated doses (SBRT, FLASH) and high LET the quadratic-only framework strains; LPL, LQL, and dual-radiation-action extensions exist but are Level C–D [D40-B26–B27, B79, B92, B95–B96].

2. **High-LET RBE has no unique answer.** LEM and MKM diverge ~20–30% at the Bragg peak [D40-B95, B96; Level C]; clinical carbon therapy prescribes in GyE, a convention-dependent unit. The biological dose at a given physical dose is model-dependent, and model choice is partly institutional (NIRS vs European approaches).

3. **Effective dose is a population construct.** E = Σw_T·H_T uses reference-population weighting factors; applying it to an individual is a category error [D40-B57, B58; Level A definition / Level B interpretation]. The low-dose linear-no-threshold debate (Pearce/Brenner–Hall lineage [D40-B105–B106]) remains unresolved statistically — confounding is not eliminated [Level B].

4. **Range uncertainty limits hadron therapy's promise.** Proton range errors of ~2–3% (plus conversion uncertainties in stopping-power ratios) translate to millimeters-to-centimeters of distal-edge uncertainty — the dominant obstacle to exploiting the Bragg peak's sharp falloff [D40-B97; Level B].

5. **Deterministic optimization is only as good as its objective.** Inverse planning minimizes a surrogate cost function; the true objective (TCP minus NTCP, patient-specific) is incompletely known, and "optimal" plans can be optimal for the wrong function [D40-B8–B10, B101–B104; Level C].

6. **Measurement is the weakest link in novel modalities.** FLASH dosimetry requires ion-recombination corrections beyond validated ranges; ultra-high-field MRI pushes SAR/B₁⁺ into regimes validated only for safety, not for routine clinical dosimetry; photon-counting and spectral CT still carry calibration-model dependencies [Level B–C throughout; §8.6–8.8, §10.5–10.6].

7. **The microdosimetric bridge is incomplete.** Lineal-energy spectra and site-specific (voxel) S-values exist [D40-B64, B65, B93], but connecting nanometer-scale energy deposition to tissue-level complication probability remains an open research program (§10.1, §11.3).

## 13.5 Unresolved questions and future development

The frontier list of Part 11 stands, now sharpened by synthesis:

- **FLASH mechanism** — the observation is Level A; mechanism hypotheses (oxygen depletion, radical recombination, vascular/immune effects [D40-B116–B121]) are Level D. The physics sub-questions — dose-rate vs dose-per-pulse thresholds, ion-chamber saturation, interaction with LQ — are concrete and unresolved.
- **Proton/carbon range and RBE** — in-vivo range verification (prompt gamma, PET activation [D40-B97]) and model-independent RBE specification are active.
- **Biological dose prediction** — moving from population-average α/β to patient-specific radiosensitivity (imaging biomarkers, genomics) is the central translational gap between physics and oncology.
- **AI in the physics chain** — deep-learning reconstruction, auto-segmentation, dose prediction, synthetic CT are demonstrated but validation/regulatory frameworks lag [§10.7; Level C].
- **Total-body PET, ultra-high-field MRI, photon-counting CT** — demonstrated capabilities awaiting clinical-outcome evidence [D40-B108, B138–B139; Level B].
- **BNCT and targeted α** — physics is mature (¹⁰B(n,α)⁷Li energetics verified [D40-B112]); the blocker is tumor-selective boron delivery and dosimetry, a radiochemistry problem more than a physics one [Level C/D].

The most likely near-term trajectory: FLASH moves from mechanism-hunting to dosimetry-and-trial engineering; hadron therapy gains range-verification maturity; AI tools enter QA rather than replace it. The deeper structural trend is that medical physics is becoming *computational radiobiology with a metrology backbone*.

## 13.6 Relationship with other sciences

The treatise's boundary rulings (§11.2) resolve into a dependency map:

- **From nuclear/particle physics** comes production and decay physics (cyclotrons, synchrotrons, neutron capture, spallation); D40 consumes these as boundary inputs — it does not re-derive nuclear structure [D23].
- **From detector/measurement physics** (D41) comes sensor physics; D40 owns the clinical detector *chain* specification, calibration, and QA.
- **From radiobiology** (D38) comes mechanistic cell biology (DNA repair pathways, signaling); D40 owns the *physical dose–response layer* — target theory, LQ, RBE, OER — and hands biological mechanism upward.
- **From accelerator physics** (D45) comes beam dynamics; D40 owns the clinical beam specification and delivery.
- **From mathematics/computation** (D04, D42) comes methods (Monte Carlo, optimization, inverse problems); D40 is their most demanding application domain because the objects are patients.
- **To medicine** flows the entire output: the discipline exists because clinical decisions require quantitative physical guarantees.
- **From health physics and regulation** flows the protection framework (justification, optimization, limitation [D40-B53, B57]); D40 implements it in both occupational and patient-release settings, including the emerging front of patient-as-temporary-source after radiopharmaceutical therapy (§8.11).

The synthesis: medical physics is best understood as *applied physics under biological constraint* — every law it uses is imported, but every deliverable is a human outcome. The boundary rulings of §11.2 are therefore not pedantic bookkeeping: they determine who is responsible when a parameter fails — the accelerator physicist owns the beam, the detector physicist owns the sensor, the radiobiologist owns the mechanism, and the medical physicist owns the *integration* and its uncertainty budget.

---

# ERRATA AND CORRECTION NOTES (dated 2026-11-25)

Recorded per STANDARDS_ADDENDUM S4 — corrections are noted here rather than silently editing prior installments; the audit stage should apply or endorse each item.

1. **Proton-therapy first patient (Inst-02 §2.9.3; Inst-13 §12.6).** "First proton patient Lawrence (Berkeley) 1946" should read: **1946 = Wilson's proposal** [D40-B140]; **first human proton treatment = 1954** (Berkeley 184-inch synchrocyclotron, pituitary metastases; verified against multiple historical reviews). The timeline entry at Level B should be corrected to 1954, citing the Wilson proposal separately.
2. **DAHANCA trial conflation (Inst-11 §11.x, Inst-10).** "DAHANCA 5/DAHANCA 10" nimorazole attribution is incorrect: the nimorazole phase-III is **DAHANCA Protocol 5-85** [D40-B122]; **DAHANCA 10** is the darbepoetin-alfa trial [D40-B124]. The hypoxia-modification evidence statement is supported by [D40-B123].
3. **Prostate SBRT trial label (Inst-10 §9.10).** "RTOG 0619 (prostate SBRT)" is unverified. The verified prostate-SBRT phase-II evidence is King et al. [D40-B126]; RTOG 0618 is the operable-NSCLC trial [D40-B125]. The "NRG CC001" cognitive-decline attribution is unverified — flagged for audit (the verified memantine trial is RTOG 0614).
4. **Out-of-domain standards request.** IEC 62244 (portal monitors for illicit-materials detection) and ASTM E595 (spacecraft-material outgassing) are not medical-physics standards and appear nowhere in the corpus; no bibliography keys were added.
5. **Timeline keying status (Inst-13 §12.6).** Previously unkeyed institutional-history entries now resolved: Co-60 teletherapy firsts → [D40-B134]; HIMAC/CyberKnife 1994 → [D40-B135, B136, B137]; 10.5T human MRI → [D40-B138, B139]; 1946 proton milestone → [D40-B140] with the 1954 correction above. Still Level B institutional history without primary keys: first clinical linac treatments (Ontario London 1951, Hammersmith 1952), Loma Linda proton therapy opening (1990), CyberKnife prototype first-patient details beyond the institutional record.

---

# PART 14 — RESEARCH BIBLIOGRAPHY

## 14.1 Primary sources (original papers, reports, protocols)

The corpus cites ~60 Tier-1 primary sources and protocols [D40-B1–B66, B116–B121, B122–B141]. Key additions made during Part-14 keying, with full verification performed 2026-11-25:

- **Radiobiology primaries:** Elkind–Sutton repair (B24); Thomlinson–Gray target theory (B25); Thames incomplete repair (B26); Fowler LQ review (B27); Stejskal–Tanner diffusion encoding (B28); Meiboom–Gill CPMG (B29).
- **Imaging primaries:** Cormack CT mathematics (B13); Hounsfield CT (B14); Damadian (B15); Lauterbur (B16); Mansfield spin-warp (B17); Ogawa BOLD-fMRI (B18); Dussik ultrasound (B19); Satomura Doppler (B20); Phelps PET (B21–B22); Kuhl SPECT lineage (B23); Pruessmann SENSE (B30); Breuer GRAPPA (B31); Budinger TOF-PET (B108).
- **Optimization primaries:** Brahme inverse planning (B9–B10).
- **FLASH primaries:** Favaudon 2014 (B116); Bourhis first-in-human electron FLASH (B120); Mascia FAST-01 proton FLASH (B121).
- **Trial primaries added this installment:** DAHANCA 5 nimorazole [B122]; RTOG 0618 NSCLC SBRT [B125]; prostate SBRT phase II [B126]; DAHANCA 10 darbepoetin [B124].
- **Discovery-era primaries:** Röntgen (B1); Coolidge (B2); Becquerel (B3); Curies (B4); Coutard fractionation (B5); Widerøe linac principle (B6); Dossett traveling-wave (B7); Kerst betatron (B8); Leksell radiosurgery (B11–B12); Wilson proton proposal (B140).

## 14.2 Authoritative textbooks

Tier-3 texts (B67–B94) form the treatise's secondary spine: Khan (B67); Podgorsak IAEA handbook (B68); Cherry/Sorenson/Phelps NM (B69); Bushberg imaging (B70); Webb (B71); Hedrick PET/CT (B72); Hendee & Ritenour (B73); Metcalfe historical (B74); Van Dyk modern technology (B75); Washington & Leaver (B76); Bentel planning (B77); Paganetti proton therapy (B78); Hall & Giaccia radiobiology (B79); Joiner & van der Kogel (B80); Haacke MRI physics (B81); Liang & Lauterbur (B82); McRobbie MRI (B83); Edelman clinical MRI (B84); Huettel fMRI (B85); Zagzebski ultrasound (B86); Kremkau (B87); Henderson ultrasound (B88); ter Haar US safety (B89); Attwell quantitative US (B90); Cember & Johnson health physics (B91); Attix dosimetry (B92); Rossi & Zaider microdosimetry (B93); Glatstein et al. (B94).

## 14.3 Review articles and monographs

Tier-4 reviews (B95–B110, B117–B119, B123, B134, B136–B137): Durante & Loeffler hadron therapy (B95); Jäkel hadron-therapy difficulty (B96); Knopf & Lomax range verification (B97); Phelps PET molecular imaging (B98); Wahl radiopharmaceuticals (B99); Muir & Rogers k_Q (B100); QUANTEC (B101); Emami tolerance (B102); Okunieff NTCP (B103); Marks NTCP clinic (B104); Brenner–Hall CT risk (B105); Pearce pediatric CT (B106); Geant4 (B107); Gofman historical risk (B109); IAEA QA line (B110); FLASH reviews B117–B119; hypoxia-modification review B123; cobalt-60 retrospective B134; NIRS carbon-ion history B136; CyberKnife overview B137.

## 14.4 Standards and regulatory documents

Tier-2 protocols (B32–B66, B127–B133, B141) — dosimetry codes (ICRU 38/44/49/50/60/62; TRS-398/483; STI/PUB/1548; TG-51/106/155/184/219), brachytherapy/MIRD (TG-43U; MIRD 11/14), QA (TG-40/53/142/148; AAPM Report 184; TG-100), protection (ICRP 60/103/116/128/139/140/149; NCRP 116/147/151; IAEA BSS GSR-3; NS-R-1; Safety Series 112; **10 CFR 35 patient release [B127]**), imaging/CT QA (**AAPM Reports 96/83/116/204 = TG-23/66/116/204 [B128–B131]**), ultrasound safety (IEC 62127, NEMA UD-3, AIUM [B66]), laboratory competence (ISO/IEC 17025 [B141]). The ICRP clarification requested since Inst-05 is now resolved: **ICRP 140 = radiopharmaceutical therapy (2019, B59)**; **ICRP 139 = interventional-procedure occupational protection (2018, B132)**; **ICRP 149 = brachytherapy occupational protection (2021, B133)** — the "ICRP 139/149" occupational-in-medicine flag is closed. ICRP 103 dose-limit values remain Level B pending any future ICRP revision.

## 14.5 Web resources and databases

Tier-5 resources (B111–B115): NIST XCOM [B111]; NIST ESTAR/PSTAR [B112]; ICRP/ICRU dose-coefficient databases [B113]; AAPM Reports archive (task-group reports and this treatise's protocol keys) [B114]; IAEA Radiation Protection of Patients and BIPM SI Brochure [B115]. Supplementary web references verified during keying but not keyed (because already covered by the above or out of scope): e-CFR (10 CFR 35 text, B127's access point), AAPM report detail pages, journal DOI registries, ICRP publication pages.

## 14.6 Gap-closure status summary (carried flags → resolution)

**Method note.** Part-14 keying followed the protocol established by `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (2026-11-24): every candidate citation was verified against independent publisher, DOI, or institutional records before being assigned a key; items that could not be verified were deliberately left uncited rather than risk fabrication, and out-of-domain items were documented as such. Twenty new keys (B122–B141) were appended to `plan/BIBLIOGRAPHY.md` preserving the existing numbering; citations in this treatise remain of the form [D40-Bnn].

| Carried flag (Inst-12/13) | Status after Part 14 |
|---|---|
| TG-43 parameters Level B | Retained — protocol-cited [D40-B44]; parameter values machine/source-specific |
| Proton range ~2–3% Level B | Retained — [D40-B97] review bound |
| FLASH mechanism Level D; ~40 Gy/s Level C | Retained — B116–B121 bound evidence; mechanism unresolved |
| α/β, TCP/NTCP Level B | Retained — [D40-B79, B101–B104] |
| NRC 10 CFR 35 without key | **Closed** — [D40-B127] |
| TG-23/66/116/204 without keys | **Closed** — AAPM Reports 96/83/116/204 [D40-B128–B131] |
| ICRP 140/149 clarification | **Closed** — B59 (140, radiopharm therapy); B133 (149, brachytherapy); B132 (139, interventional); audit-file note confirmed |
| DAHANCA/RTOG 0618/FAST-01 trial keys | **Closed** — B122–B125; FAST-01 already B121 |
| Machine/agent/scanner-dependent values Level B | Retained by design — not keyable to single sources |
| Timeline institutional-history keys | **Partially closed** — B134/B135–B137/B138–B139/B140; linac firsts + Loma Linda 1990 remain Level B |
| IEC 62244, ISO 17025, ASTM E595 | 17025 keyed [B141] as lab-competence standard; 62244 & E595 verified **out-of-domain, deliberately unkeyed** |
| P_ion sign convention Level C review | Retained — flagged for audit stage (TG-51 formula recheck) |
| LEM/MKM ~20–30% Level C; LQ at 10 Gy/fx Level C | Retained — model-domain limits, not bibliography gaps |
| Effective-dose k-coefficients, FDG coefficient Level B | Retained — population averages; ICRP 128 via [D40-B113] |
| BNCT α/⁷Li, T/N; SFRT; LQL/LPL; synthetic CT; DL validation Level C | Retained — open-problem statuses |
| "NRG CC001" attribution | **Unverified — flagged to audit** (errata note 3) |

The bibliography is complete for this treatise's purposes: every claim class in STANDARDS_ADDENDUM §S2 has at least one verifiable key; residual unkeyed items are either regulatory texts (now keyed), institutional history (Level B by nature), or explicitly out-of-domain standards.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:        VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:            40 — Medical Physics
CURRENT DOCUMENT ID:       PHYS-D40
CURRENT PART:              14 (COMPLETE — critical synthesis + research
                           bibliography) — SERIES PROSE COMPLETE
CURRENT CHAPTER:           — (Parts 13–14 cover §§13.1–13.6 and
                           §§14.1–14.5; no sub-chapter structure)
COMPLETED SECTIONS:        13.1–13.6 (intellectual achievements; five
                           powerful principles + Fig. 13.1 chain
                           schematic; verified-results ranking;
                           limitations; open questions; cross-domain
                           dependency map); 14.1–14.5 (formal
                           bibliography by tier; Part-14 keying
                           audit); errata/correction notes (5 items);
                           gap-closure status table
SECTIONS IN PROGRESS:      —
REMAINING SECTIONS:        NONE — all 14 parts written
APPROXIMATE WORD COUNT:    ~5,0xx (this installment; cumulative
                           ~109,xxx — wc-verified figure in
                           00_metadata.json)
SOURCES CONSULTED:         Consolidated Parts 1–13; all B1–B141 keys;
                           Part-14 verification searches for
                           DAHANCA/RTOG/TG-23-66-116-204/ICRP
                           139-149/NRC 10 CFR 35/Co-60/HIMAC/
                           CyberKnife/10.5T/Wilson/ISO-17025
                           (2026-11-25)
EQUATIONS DOCUMENTED:      None new — synthesis references Part 4–6
                           equation index (§12.2)
IMPORTANT CONCEPTS ESTABLISHED: Medical physics as closed
                           source→transport→dosimetry→biology→QA
                           chain; five explanatory principles
                           (energy-transfer partition; exponential
                           attenuation + engineered exceptions; dose
                           distribution vs dose; inverse optimization;
                           signal-detection currency; Monte Carlo as
                           arbiter); metrology as deepest achievement;
                           physics-limited-before-biology thesis;
                           applied-physics-under-biological-constraint
                           characterization; Part-14 keying protocol
                           (verify→key→document-skip)
CROSS-REFERENCES CREATED:  §13.1–13.6 → Parts 2–12 throughout;
                           §14.x → plan/BIBLIOGRAPHY.md B1–B141;
                           errata → Inst-02 §2.9.3, Inst-10 §9.10,
                           Inst-11, Inst-13 §12.6; new keys cited
                           inline as [D40-B122–B141]
UNRESOLVED RESEARCH QUESTIONS: All Part-11 open problems stand
                       (FLASH mechanism Level D; proton range ~2–3%
                       Level B; LQ/LEM–MKM Level C; effective dose
                       Level B); audit-stage items: P_ion sign
                       convention recheck vs TG-51; "NRG CC001"
                       attribution; linac-firsts institutional
                       history keys
KNOWN ERRORS REQUIRING REVIEW: Carried flags from Inst-12/13 remain
                       operative for open-problem items; NEW flags
                       from Part 14: (a) Inst-02/Inst-13 proton
                       "1946 first patient" → corrected 1954
                       (errata 1); (b) DAHANCA 5 vs 10 conflation
                       (errata 2); (c) "RTOG 0619" prostate label
                       unverified → King B126 (errata 3);
                       (d) "NRG CC001" unverified; (e) IEC 62244 /
                       ASTM E595 out-of-domain — no keys added
EXACT NEXT GENERATION TASK: Independent audit per
                       standards/AUDIT_PROMPT.md (S4) → output
                       audit/PHYS-D40_AUDIT.md with CRITICAL/MAJOR/
                       MODERATE/MINOR severity classes (sections
                       A–G). On audit completion, apply corrections
                       as errata files or new installments per S4
                       (never silent edits), then set
                       00_metadata.json status to "complete".
                       Corpus prose is COMPLETE at this point.
```
