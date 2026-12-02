---
title: "D035 — Bioanalytical and Clinical Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D035_bioanalytical_clinical.md
document_type: document
last_reviewed: 2026-11-25
---
# D035 — Bioanalytical and Clinical Chemistry
- Domain ID: D035
- Department: VII — Biological, Medical and Pharmaceutical Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (specialist agent G — v0.4 expansion: hepatic
  clearance/well-stirred model, Cockcroft–Gault worked example,
  diagnostic sensitivity/specificity/PPV/NPV, recovery/linearity checks)
- Authoring agent: G (specialist agent for D031–D035)
- Status: draft
- Cross-references: D031, D032, D033, D034, D022, D024, D086, D087

## 1. Definition and scope

Bioanalytical chemistry is the quantitative measurement of drugs, metabolites,
and endogenous substances in biological matrices (blood, urine, saliva, tissue)
to support drug development, therapeutic drug monitoring, and clinical
diagnosis. Clinical chemistry is the application of analytical chemistry to
the diagnosis and monitoring of human disease through laboratory testing of
body fluids and tissues.

Together they form the laboratory backbone of modern medicine: the majority
of clinical decisions are informed by laboratory results. The discipline
combines analytical chemistry (chromatography, spectrometry, electrochemistry
— see D021–D024), biochemistry (D031 — the analytes themselves),
pharmaceutical chemistry (D034 — drug products being monitored), and
clinical medicine (interpretation and reference intervals).

Scope includes:

- **Bioanalysis**: pharmacokinetic sample analysis (parent drug +
  metabolites), biomarker quantitation, anti-drug antibody detection.
- **Clinical chemistry**: routine chemistry panels (electrolytes, renal,
  hepatic, glucose, lipids), enzymes, hormones, cardiac markers.
- **Immunoassays**: ELISA, chemiluminescence, fluorescence polarization,
  lateral flow.
- **Molecular diagnostics**: PCR, qPCR, sequencing, genotyping.
- **Toxicology**: drug screening, poisoning panels, therapeutic drug
  monitoring (TDM).
- **Hematology and urinalysis**: cell counts, coagulation, urine chemistry.
- **Point-of-care testing (POCT)**: bedside/glucometer/rapid tests.
- **Quality assurance**: CLIA/CAP accreditation, QC materials, reference
  intervals, method validation.

## 2. Historical development

- **Early chemistry**: uroscopy (urine inspection) dominated medieval
  diagnostics; colorimetric urine tests for albumin/glucose emerged in the
  19th century.
- **Clinical chemistry laboratory**: Austin, Folin, and others developed
  colorimetric assays for blood constituents in the early 1900s; the Folin–
  Wu method for glucose (1919) became standard.
- **Autoanalyzers**: Skeggs' continuous-flow AutoAnalyzer (1957) automated
  high-throughput clinical chemistry, transforming laboratory medicine.
- **Immunoassay era**: radioimmunoassay (RIA, Yalow & Berson, Nobel 1977)
  enabled hormone measurement at physiological concentrations; replaced by
  enzyme immunoassays (ELISA) and chemiluminescent immunoassays for safety
  and automation.
- **Chromatography in the clinic**: HPLC for drugs and metabolites (1970s+);
  GC-MS for toxicology screening.
- **Mass spectrometry clinical**: LC-MS/MS became the gold standard for TDM
  and toxicology in the 1990s–2000s.
- **Molecular diagnostics**: PCR (Mullis, Nobel 1993) transformed infectious
  disease diagnosis; real-time qPCR, and next-generation sequencing now
  enable rapid pathogen identification and pharmacogenomic testing.
- **Point-of-care revolution**: handheld glucometers (1980s), lateral flow
  immunoassays (pregnancy tests 1970s–80s), COVID-19 rapid antigen tests.

## 3. The clinical laboratory: preanalytical, analytical, postanalytical

Every laboratory result passes through three phases; errors at any stage
can produce misleading results:

### 3.1 Preanalytical

- **Test ordering**: appropriate test selection; awareness of interfering
  factors.
- **Patient preparation**: fasting requirements, medication holds,
  diurnal variation (e.g., cortisol highest in morning).
- **Specimen collection**: correct tube type (serum vs plasma; EDTA,
  heparin, citrate, fluoride/oxalate for glucose), order of draw,
  correct fill volume.
- **Transport and storage**: temperature, light protection, stability
  limits (e.g., ammonia unstable at room temperature; potassium unstable
  in uncentrifuged samples due to cellular leakage).
- **Processing**: centrifugation conditions, aliquoting, separation of
  serum from cells within specified times.

### 3.2 Analytical

- Method selection and validation (see §7).
- Calibration, internal standards, quality control.

### 3.3 Postanalytical

- Result verification, delta checks (comparison to previous results),
  critical value reporting, interpretive comments, reference intervals.

## 4. Blood, serum, plasma, and specimen chemistry

- **Whole blood**: cells + plasma; used for hematology, blood gases, TDM
  sometimes.
- **Plasma**: blood minus cells, with anticoagulant (heparin, EDTA,
  citrate, oxalate). Contains fibrinogen and clotting factors.
- **Serum**: plasma minus clotting factors (clotted sample centrifuged);
  preferred for most chemistry assays.
- **Urine**: 24-hour collections or spot samples; creatinine normalization
  for spot urines; preserved with acid/alkali/refrigeration depending on
  analyte.
- **Cerebrospinal fluid (CSF)**: for neurological diagnostics; protein,
  glucose, cell counts, oligoclonal bands.
- **Other**: saliva, sweat, feces, tissue biopsies, amniotic fluid.

## 5. Routine clinical chemistry analytes

### 5.1 Electrolytes and acid–base

- **Sodium (Na⁺)**: major extracellular cation; reference ~136–145 mEq/L
  (unverified — varies by lab). Hyponatremia/hypernatremia reflect water
  balance; SIADH, diuretics, renal disease.
- **Potassium (K⁺)**: major intracellular cation; serum ~3.5–5.0 mEq/L;
  hyperkalemia is life-threatening (cardiac arrhythmias).
- **Chloride (Cl⁻)**: follows sodium; used in anion-gap calculation.
- **Bicarbonate (HCO₃⁻)**: metabolic acid–base status; total CO₂ measured
  by enzymatic or electrode methods.
- **Calcium (Ca²⁺)**: total vs ionized; albumin-corrected formulas
  (Payne) or direct ionized measurement preferred.
- **Magnesium (Mg²⁺)**, **phosphate (PO₄³⁻)**: metabolic bone disease,
  renal function.
- **Anion gap** = [Na⁺] − ([Cl⁻] + [HCO₃⁻]); elevated gap suggests
  lactic acidosis, ketoacidosis, toxic alcohol ingestion.

### 5.2 Renal function

- **Creatinine**: muscle metabolism product; serum creatinine + age/sex/
  race formulas estimate GFR (CKD-EPI equation). Cystatin C increasingly
  used as alternative/confirmatory marker.
- **Blood urea nitrogen (BUN)**: urea nitrogen; affected by protein intake,
  liver function, hydration.
- **Uric acid**: purine metabolism; gout, tumor lysis.
- **Urinalysis**: dipstick (pH, specific gravity, protein, glucose, ketones,
  blood, leukocyte esterase, nitrite) + microscopy.

### 5.3 Hepatic function

- **ALT (alanine aminotransferase)** and **AST (aspartate aminotransferase)**:
  hepatocellular injury markers; AST also in muscle/heart.
- **Alkaline phosphatase (ALP)**: cholestasis, bone disease.
- **Bilirubin**: total and direct/indirect; jaundice workup.
- **Albumin**: synthetic liver function, nutritional status, anion binding.
- **GGT (gamma-glutamyl transferase)**: hepatobiliary, alcohol use.
- **Prothrombin time/INR**: synthetic function (vitamin K dependent factors).

### 5.4 Glucose and metabolic

- **Glucose**: fasting plasma glucose; OGTT for diabetes diagnosis;
  HbA1c for 2–3 month glycemic control (formed by non-enzymatic glycation
  of hemoglobin).
- **Lipid panel**: total cholesterol, HDL-C, LDL-C (calculated by Friedewald
  or measured), triglycerides. LDL-C = TC − HDL-C − TG/5 (mg/dL) is the
  classic Friedewald formula.
- **Lipoprotein(a)**, **apolipoproteins A1/B**, **non-HDL-C**.
- **Insulin**, **C-peptide**, **HOMA-IR** for insulin resistance.

### 5.5 Cardiac markers

- **Troponin I/T**: highly specific cardiac injury markers; high-sensitivity
  troponin (hs-cTn) assays detect myocardial infarction at very low levels;
  0/1-hour or 0/3-hour algorithms guide rule-in/rule-out.
- **CK-MB**: creatine kinase MB isoenzyme; largely superseded by troponin.
- **BNP/NT-proBNP**: heart failure markers.
- **Myoglobin**: early but nonspecific marker.
- **Lactate**: tissue hypoperfusion, sepsis; also in exercise physiology.

### 5.6 Enzymes

- **Amylase/lipase**: pancreatitis.
- **LDH (lactate dehydrogenase)**: tissue damage, hemolysis.
- **Creatine kinase (CK)**: muscle injury, statin myopathy.
- **ACP/PSA**: prostate cancer markers (PSA screening controversial).
- **ACE**: sarcoidosis, Gaucher disease.

### 5.7 Hormones and proteins

- **Thyroid**: TSH, free T4, free T3; TSH is most sensitive for primary
  hypothyroidism; TSH has log-linear relationship to free T4.
- **Reproductive**: hCG (pregnancy), FSH/LH, estradiol, progesterone,
  testosterone, prolactin, AMH.
- **Adrenal**: cortisol (diurnal), ACTH, aldosterone, renin, metanephrines.
- **Glycated hemoglobin**: HbA1c (see glucose).
- **Protein electrophoresis**: serum/urine protein electrophoresis for
  monoclonal gammopathies (multiple myeloma); immunofixation; free light
  chains (κ/λ ratio).

### 5.8 Worked clinical-chemistry calculations

**Anion gap.** A patient has Na⁺ = 140 mEq/L, Cl⁻ = 100 mEq/L,
HCO₃⁻ = 12 mEq/L. Anion gap = 140 − (100 + 12) = 28 mEq/L — markedly
elevated (normal ≈ 8–12 mEq/L, unverified lab-specific). With a
concomitant pH of 7.15 this indicates a high-anion-gap metabolic acidosis;
the differential includes lactic acidosis, ketoacidosis (DKA), renal
failure, and toxic alcohol ingestion (methanol, ethylene glycol — their
metabolites glycoaldehyde/glycolate and oxalate are unmeasured anions).
A *normal*-anion-gap acidosis (e.g., diarrhea) points to GI bicarbonate
loss or renal tubular acidosis instead.

**Friedewald LDL-C.** A lipid panel gives TC = 220 mg/dL, HDL-C = 45
mg/dL, TG = 150 mg/dL. LDL-C = 220 − 45 − 150/5 = 220 − 45 − 30 = 145
mg/dL. Friedewald is invalid when TG > 400 mg/dL (chylomicron
interference), in non-fasting samples with severe hypertriglyceridemia,
or in type III dyslipoproteinemia — labs then measure LDL-C directly
(β-quantification or homogeneous assays).

**eGFR (CKD-EPI 2021 race-free).** For a 55-year-old woman with
creatinine 1.2 mg/dL:
eGFR = 142 × min(Scr/κ, 1)^α × max(Scr/κ, 1)^(−1.200) × 0.9938^Age ×
(1.012 if female), where κ = 0.7 (female), α = −0.241 (female).
Scr/κ = 1.2/0.7 = 1.71 (>1), so min term = 1^−0.241 = 1, max term =
1.71^(−1.200) ≈ 0.52. eGFR ≈ 142 × 0.52 × 0.9938^55 × 1.012
≈ 142 × 0.52 × 0.712 × 1.012 ≈ 53 mL/min/1.73m² — consistent with
stage 3a CKD. Drug-dosing decisions for renally cleared drugs (metformin
contraindicated below ~30, dose-adjusted antibiotics, DOACs) key off this
number.

**Corrected calcium (Payne formula — use with caution).** Total Ca = 7.0
mg/dL with albumin 2.0 g/dL (normal albumin ≈ 4.0). Corrected Ca =
measured Ca + 0.8 × (4.0 − albumin) = 7.0 + 0.8 × 2.0 = 8.6 mg/dL —
still low, suggesting true hypocalcemia rather than hypoalbuminemia
alone. Ionized calcium measurement is preferred whenever precise Ca
status matters (critical care, parathyroid evaluation).

**Osmolal gap — detecting toxic alcohols.** Serum osmolality measures
total dissolved solute; the calculated osmolality approximates it from
routine analytes:

Calculated osmolality (mOsm/kg) ≈ 2·[Na⁺] + glucose/18 + BUN/2.8
(+ ethanol/3.7 if ethanol measured — ethanol term optional/assay-
dependent; ethanol itself contributes to measured osmolality).

Worked example: Na⁺ = 140, glucose = 90 mg/dL, BUN = 14 mg/dL,
ethanol not detected. Calculated = 2×140 + 90/18 + 14/2.8 = 280 + 5 +
5 = 290 mOsm/kg. Measured osmolality (freezing-point depression) =
320 mOsm/kg → osmolal gap = 30 mOsm/kg — markedly elevated. With a
high-anion-gap metabolic acidosis and altered mental status, the
differential is toxic-alcohol ingestion (methanol, ethylene glycol,
isopropanol). Isopropanol elevates osmolality but causes ketosis
without acidosis; methanol/ethylene glycol cause both osmolal gap
(early, parent alcohol) and high anion gap (late, toxic metabolites).
The gap is transient — as the parent alcohol is metabolized, the gap
closes while the anion gap rises; timing determines which is
abnormal. Fomepizole (ADH inhibitor) blocks toxic metabolite
formation while dialysis clears the parent compound — the toxicology
analogue of mechanism-based antidote design (see D033 prodrug/
metabolism discussion).

**Fractional excretion of sodium (FENa) — prerenal vs intrinsic AKI.**
In acute kidney injury, FENa distinguishes prerenal azotemia (kidney
hypoperfusion, intact tubular function → avid Na⁺ reabsorption → low
FENa) from intrinsic renal failure (tubular damage → Na⁺ wasting → high
FENa):

FENa (%) = (U_Na × P_Cr) / (P_Na × U_Cr) × 100

Worked example: urine Na⁺ = 15 mEq/L, serum Na⁺ = 140 mEq/L, urine
creatinine = 80 mg/dL, serum creatinine = 3.0 mg/dL.
FENa = (15 × 3.0)/(140 × 80) × 100 = 45/11200 × 100 ≈ 0.40% — low
(<1%), consistent with prerenal azotemia (volume depletion, heart
failure). FENa >2% suggests intrinsic AKI (ATN, obstruction). Caveats:
FENa is unreliable with diuretic use (furosemide raises urine Na⁺ even
in prerenal states — use FEUrea instead: (U_Urea × P_Cr)/(P_Urea ×
U_Cr) × 100, with FEUrea <35% suggesting prerenal), in CKD baseline,
and in contrast-induced or pigment nephropathy.

**Free water deficit — hypernatremia management.** When serum Na⁺ is
high due to water loss, the free water deficit estimates the volume
needed to normalize sodium:

FWD (L) = TBW × (Na_current/Na_desired − 1), where TBW ≈ 0.6 × weight
(men) or 0.5 × weight (women, elderly — verify standard fractions).

Worked example: 70-kg man, Na⁺ = 160 mEq/L, target 140:
TBW = 0.6 × 70 = 42 L; FWD = 42 × (160/140 − 1) = 42 × 0.143 ≈ 6.0 L.
Correction must be gradual (~0.5 mEq/L/h max, slower in chronic
hypernatremia) to avoid cerebral edema from rapid osmotic shifts —
the rate limit reflects brain-cell volume regulation kinetics, not a
pharmacokinetic parameter. The same osmolality logic underlies the
use of hypertonic saline in hyponatremia and mannitol in cerebral
edema — tonicity, not just concentration, determines water movement.

**HbA1c → estimated mean glucose (ADAG study).** The relationship
between HbA1c and mean plasma glucose (ADAG, ~2,700 measurements in
507 participants) is approximately linear:

Mean glucose (mg/dL) ≈ 28.7 × HbA1c(%) − 46.7

Worked example: HbA1c = 7.0% → mean glucose ≈ 28.7×7 − 46.7 ≈ 154 mg/dL
(8.6 mmol/L). HbA1c = 8.0% → ≈ 183 mg/dL. This linearity justifies
reporting HbA1c alongside estimated average glucose (eAG) to patients;
it assumes stable red-cell lifespan (hemolysis, recent transfusion,
hemoglobinopathies distort HbA1c — flagged as assay limitations).
Fructosamine (glycated albumin, reflects ~2–3 weeks) is the alternative
when red-cell turnover is abnormal.

## 6. Immunoassays

Immunoassays exploit antibody–antigen specificity; formats:

- **Direct ELISA**: antigen immobilized, enzyme-labeled antibody detects
  it; signal ∝ analyte.
- **Indirect/sandwich ELISA**: capture antibody immobilized, analyte bound,
  enzyme-labeled detection antibody; most common for proteins/hormones;
  highest specificity.
- **Competitive ELISA**: unlabeled analyte competes with labeled analyte
  for limited antibody; signal inversely proportional to analyte — used
  for small molecules (drugs, haptens) that can't be sandwiched.
- **Chemiluminescent immunoassay (CLIA)**: acridinium ester or ruthenium
  labels; light emission measured; higher sensitivity than colorimetric.
- **Fluorescence polarization immunoassay (FPIA)**: fluorescent tracer
  changes polarization when bound; homogeneous (no wash) format.
- **Lateral flow immunoassays**: paper-based, point-of-care (pregnancy,
  rapid antigen tests, drug screens).
- **Immunonephelometry/turbidimetry**: measures antigen–antibody complex
  scattering for proteins like CRP, ASO, immunoglobulins.

Key performance characteristics: sensitivity (LoD/LoQ), specificity
(cross-reactivity), linearity, hook effect (prozone phenomenon at very
high analyte concentrations), heterophile antibody interference.

### 6.1 Worked example — the hook (prozone) effect

In a sandwich immunoassay, signal normally rises with analyte
concentration. At extremely high analyte concentrations, each antibody
binding site is occupied by separate analyte molecules, so no
antibody–analyte–antibody sandwich can form and signal *decreases* — a
falsely low result in a dangerously high sample. Example: a troponin or
β-hCG sandwich assay might report 2 IU/mL for a sample whose true value is
>500,000 IU/mL (hydatidiform mole, some germ-cell tumors). Laboratories
manage this by automatic on-board dilution/repeat at a higher dilution
when the result falls below a delta-check or clinical-implausibility
threshold; assay manufacturers include "hook-check" protocols (e.g.,
reporting a flag if the low-dilution and high-dilution results disagree
beyond a factor). The same phenomenon appears in competitive assays as
the "infinite-dose hook" when tracer is saturated. Heterophile antibodies
(human anti-mouse antibodies, HAMA, in patients previously exposed to
mouse monoclonals) cause the opposite pattern — falsely *high* sandwich
results bridged across capture and detection antibodies — and are managed
by heterophile-blocking reagents, IgG-depletion pretreatment, or
non-murine antibody pairs.

### 6.2 Worked example — quantitative competitive immunoassay

Small molecules (drugs, hormones like cortisol/T3) are measured by
competitive immunoassay: a fixed amount of enzyme- or fluorophore-labeled
analyte (tracer) and a fixed amount of antibody are added to the sample;
free analyte in the sample competes with tracer for the limited antibody
binding sites. Signal is **inversely** proportional to analyte
concentration — the opposite of a sandwich assay.

Quantitation uses a calibration curve of signal vs known concentrations
plotted on log–log or logit–log axes (4PL — four-parameter logistic —
fit: signal = bottom + (top − bottom)/(1 + (C/EC₅₀)^Hill)).

Worked example: a competitive cortisol assay gives signals (relative
light units, RLU):

| Cortisol (µg/dL) | Signal (RLU) |
|---|---|
| 0 (zero calibrator) | 95000 |
| 1 | 62000 |
| 5 | 41000 |
| 20 | 18000 |
| 50 | 8000 |

An unknown sample gives 35000 RLU. On the log–log calibration, this
falls between the 5 and 20 µg/dL standards — interpolating in log
space gives ≈ 8–9 µg/dL (a typical morning value; the diurnal variation
of cortisol — highest ~8 AM, lowest ~midnight — is why reference
intervals are time-of-day dependent). The imprecision of the
interpolation illustrates why immunoassays report a *range* with
confidence limits rather than a point estimate, and why samples near
the curve extremes (very high or very low) are re-run at dilution —
the same hook-effect logic as §6.1 but on the low end (signal
saturation at zero analyte).

Cross-reactivity is the systematic-error counterpart: a cortisol assay
whose antibody also binds prednisolone (a cortisol analog drug) will
overestimate cortisol in patients taking prednisolone — the assay
"sees" the drug as analyte. Manufacturers characterize cross-
reactivity against structurally related compounds; clinical labs flag
results when the patient is on a cross-reacting medication.

## 7. Molecular diagnostics and pharmacogenomics

- **PCR**: amplifies target DNA/RNA sequences; endpoint or real-time
  (qPCR) detection via SYBR Green or TaqMan probes; used for infectious
  diseases, genetic disorders, minimal residual disease.
- **Multiplex PCR/NAAT**: simultaneous detection of multiple pathogens.
- **Sanger and next-generation sequencing (NGS)**: rare disease diagnosis,
  cancer genomics (tumor mutational profiling), non-invasive prenatal
  testing (cell-free DNA).
- **Pharmacogenomics**: genotyping CYP2D6, CYP2C19, CYP2C9, TPMT, DPYD,
  HLA-B*57:01 (abacavir hypersensitivity), HLA-B*15:02 (carbamazepine
  SJS) to guide drug selection and dosing.
- **Liquid biopsy**: circulating tumor DNA (ctDNA), CTCs for cancer
  monitoring.

## 8. Mass spectrometry in bioanalysis

LC-MS/MS is the gold standard for quantitative bioanalysis:

- **Triple quadrupole (QqQ)**: precursor ion selection → collision-induced
  dissociation → product ion detection; MRM/SRM transitions provide
  specificity and sensitivity.
- **High-resolution MS (Orbitrap, TOF)**: full-scan accurate-mass
  analysis for metabolite ID, unknown screening.
- **Sample prep**: protein precipitation, liquid-liquid extraction,
  solid-phase extraction (SPE), dilute-and-shoot.
- **Stable isotope-labeled internal standards**: compensate for matrix
  effects and recovery variability.
- **Dried blood spots (DBS)**: microsampling technique for TDM and
  newborn screening.

## 9. Therapeutic drug monitoring (TDM) and toxicology

- **TDM**: measure drug concentrations to individualize dosing — drugs
  with narrow therapeutic index (digoxin, lithium, phenytoin, warfarin,
  vancomycin, aminoglycosides, immunosuppressants like tacrolimus).
  Timing matters (trough levels for most; peak for aminoglycosides).
- **Toxicology screening**: immunoassay panels for drugs of abuse (opiates,
  cocaine, amphetamines, benzodiazepines, cannabinoids, PCP, methadone)
  confirmed by GC-MS or LC-MS/MS; forensic toxicology follows chain of
  custody.
- **Poisoning panels**: acetaminophen, salicylates, ethylene glycol,
  methanol, ethanol, lithium, digoxin, tricyclic antidepressants.
- **Newborn screening**: dried blood spot tandem MS screens for ~30–50
  metabolic disorders (phenylketonuria, medium-chain acyl-CoA dehydrogenase
  deficiency, etc.).

### 9.1 Worked example — vancomycin TDM

Vancomycin has a narrow therapeutic index; trough concentrations guide
dosing. A 70-kg patient on vancomycin 1 g IV q12h has a measured trough
of 8 mg/L (drawn 30 min before the next dose); target trough for serious
MRSA infection is 15–20 mg/L (institution-specific, unverified).

- k estimation: if a peak (1 h post-infusion) of 28 mg/L and the 12-h
  trough of 8 mg/L are both measured, k = ln(28/8)/11 ≈ 1.253/11 ≈
  0.114 h⁻¹ → t½ ≈ 6.1 h.
- Daily exposure AUC₂₄ ≈ (daily dose)/(CL). Without a measured CL, the
  Bayesian approach (using population PK priors + the measured trough) is
  standard; a common rule targets AUC₂₄/MIC ≥ 400 (assuming MIC = 1 mg/L,
  AUC₂₄ ≥ 400 mg·h/L). The measured trough of 8 mg/L is subtherapeutic —
  dose should be increased (e.g., to 1.5 g q12h or extended/continuous
  infusion) and rechecked after ~3–5 half-lives (steady state).
- Toxicity monitoring: troughs >20 mg/L raise nephrotoxicity risk;
  supratherapeutic levels prompt holding doses and checking renal
  function. The clinical decision is always trough-concentration + renal
  function + clinical status, never the number alone.

### 9.2 Worked example — aminoglycoside peak/trough monitoring

Gentamicin/tobramycin require *peak* and *trough* monitoring because of
concentration-dependent killing and concentration-dependent toxicity:

- **Peak** (30 min after end of infusion, or per protocol): high peak
  relative to MIC drives bacterial killing (C_max/MIC target ≥8–10 for
  aminoglycosides, unverified institution-specific).
- **Trough** (just before next dose): must stay low (<1 mg/L for
  gentamicin once daily; <2 mg/L traditional q8h) to avoid nephro- and
  ototoxicity from sustained exposure.
- **Extended-interval dosing** exploits the same principle: a single
  daily dose of e.g., gentamicin 5–7 mg/kg achieves a high peak with a
  long sub-therapeutic trough, often eliminating routine levels except in
  renal impairment, extremes of weight/age, or critical illness.
- **Nomogram-based dosing** (e.g., Sawchuk–Zaske) uses measured peak and
  trough to solve for the patient's individual V_d and k:
  k = ln(C_peak/C_trough)/Δt between samples, then
  V_d = Dose/(C_peak − C_trough·e^(−k·t′)) after infusion — adjusting the
  next dose to hit target peak/trough rather than using population
  averages. This is individualized PK in clinical practice.

Contrast with vancomycin: efficacy correlates with *time-dependent*
exposure (AUC/MIC or %fT>MIC), so troughs (or Bayesian AUC estimation)
suffice; aminoglycosides correlate with *concentration-dependent*
exposure (C_max/MIC), so peaks matter. Knowing which PK/PD index drives
efficacy determines which sample times matter — a core TDM principle.

### 9.3 Worked example — phenytoin: nonlinear (saturable) pharmacokinetics

Phenytoin is the classic drug with dose-dependent (nonlinear)
pharmacokinetics: at therapeutic concentrations its hepatic metabolism
(by CYP2C9/CYP2C19) approaches saturation, so clearance decreases as
concentration rises — small dose increases produce disproportionate
concentration increases, and toxicity emerges abruptly.

Model: metabolism follows Michaelis–Menten kinetics:
dC/dt = −V_max·C/(K_m + C), where V_max ≈ 500 mg/day (typical adult;
unverified — varies widely) and K_m ≈ 4–10 mg/L (≈15–40 µmol/L;
verify). The steady-state average concentration for a daily dose D is
approximately:

C_ss,avg ≈ D / CL_eff, where CL_eff = V_max/(K_m + C_ss)

Worked example: dose 300 mg/day, K_m = 4 mg/L.
- Guess C_ss ≈ 10 mg/L → CL_eff = 500/(4+10) = 35.7 mg/day per mg/L →
  C_ss = 300/35.7 ≈ 8.4 mg/L. Re-iterate: CL_eff = 500/(4+8.4) =
  40.3 → C_ss = 300/40.3 ≈ 7.4 mg/L; again CL_eff = 500/11.4 = 43.9 →
  C_ss ≈ 6.8; converges near ~6.5–7 mg/L (subtherapeutic — target is
  10–20 mg/L total, ~1–2 mg/L free).
- Increase to 400 mg/day: CL_eff at C=12: 500/16 = 31.25 → C_ss =
  400/31.25 = 12.8; iterate → ~11–12 mg/L — therapeutic. Note the
  nonlinear jump: +33% dose produced ~70% concentration increase.
- At 500 mg/day the same iteration can converge near ~20–25 mg/L —
  approaching the toxic range (>20 mg/L → nystagmus, ataxia, confusion;
  >30 → coma). This is why phenytoin dosing requires TDM after every
  dose change and why the "one-compartment linear" formulas of §10.1
  do NOT apply — a warning embedded in clinical pharmacology practice.

**Albumin binding correction (Sheiner–Tozer).** Phenytoin is ~90%
protein-bound; in hypoalbuminemia (ICU, burns, nephrotic syndrome,
pregnancy, elderly) the free fraction rises, so a "low" total can mask
a therapeutic or toxic free level. The Sheiner–Tozer equation estimates
the concentration that would be read if albumin were normal:

Corrected total = measured total / (0.2·[albumin] + 0.1)

(albumin in g/dL; denominator = 0.9 at albumin 4.0 g/dL — the equation
is normalized so a normal-albumin patient is essentially unchanged;
derivative variants use different albumin coefficients for ICU/elderly/
renal-failure populations — verify institutional formula).

Worked example: measured total 8.5 mg/L, albumin 2.4 g/dL →
denominator = 0.2×2.4 + 0.1 = 0.58 → corrected = 8.5/0.58 ≈ 14.7 mg/L.
The "subtherapeutic" 8.5 is actually a therapeutic-equivalent level —
the dose does not need increasing. Conversely a measured 15 mg/L at
albumin 2.0 gives corrected ≈ 15/0.5 = 30 mg/L — toxic-equivalent.
The correction is biased and imprecise in critical illness (other
displacers: uremia, competing drugs) and performs poorly in ICU
populations — direct free-phenytoin measurement by equilibrium
dialysis or ultrafiltration (therapeutic range ~1–2 mg/L) is preferred
whenever available. This is the general problem of protein-binding
correction: formulas are approximations; direct free-drug measurement
is the definitive answer.

### 9.4 Worked example — digoxin and lithium TDM

**Digoxin.** Narrow therapeutic index (target trough ~0.5–0.9 ng/mL
for heart failure — lower than the old 1.0–2.0 range after DIG-trial
analysis showed no benefit and more toxicity at higher levels;
verify current guidelines). Digoxin is ~25% renally cleared, ~60–80%
protein-bound, and distributes into a large V_d (~7 L/kg — it binds
the Na⁺/K⁺-ATPase in muscle and other tissues). Toxicity (nausea,
visual changes — xanthopsia, arrhythmias) correlates with level but is
potentiated by hypokalemia — hypokalemia sensitizes the Na⁺/K⁺-ATPase
to digoxin's inhibition, so a "therapeutic" level in hypokalemia can
be toxic. Digoxin immune Fab (antibody fragments) is the antidote for
severe toxicity — it binds digoxin and enhances renal clearance of the
complex. Timing: trough (≥6 h post-dose, typically before the next
dose) is standard because distribution is slow; a level drawn too
early after dosing reflects the distribution phase, not steady state.

**Lithium.** Narrow index (target ~0.6–1.2 mEq/L for bipolar disorder;
verify current ranges). Lithium is cleared almost entirely by renal
filtration — no metabolism, no protein binding — so renal function
directly sets clearance. Toxicity (tremor, confusion, seizures, renal
failure) correlates with level but is potentiated by dehydration,
NSAIDs (reduce renal clearance), and ACE inhibitors/ARBs (same
mechanism). Monitoring: trough levels, renal function, thyroid
function (lithium inhibits thyroid hormone release → hypothyroidism
in a substantial fraction of long-term users — verify rate), and
calcium (hyperparathyroidism association). The PK is deceptively
simple (no protein binding, no metabolism) but clinical management
is complex because toxicity is potentiated by factors unrelated to
the drug level itself — the level is necessary but not sufficient
information.

**General TDM principle**: the therapeutic range is a population
statistic; individual patients may respond or toxify outside it
(pharmacogenomics, drug interactions, organ dysfunction). TDM is a
*decision support* tool — the level informs but does not dictate
dosing; clinical status always takes precedence. This is why TDM
interpretation requires the full clinical context: indication, dose,
timing of last dose, interacting drugs, renal/hepatic function, and
concurrent illness.

## 10. Pharmacokinetics in bioanalysis

Bioanalytical data support PK calculations:

- **Concentration–time profile**: C_max (peak concentration), T_max (time to
  peak), AUC (area under curve = total exposure), t½ (half-life), CL
  (clearance), V_d (volume of distribution).
- **First-order kinetics**: C(t) = C₀·e^(−kt); linear PK when clearance is
  constant.
- **Bioavailability (F)**: fraction reaching systemic circulation;
  F = AUC_oral/AUC_iv × (dose_iv/dose_oral).
- **Clearance**: CL = Dose/AUC; hepatic (CL_h) and renal (CL_r) components.
- **Protein binding**: only unbound drug is pharmacologically active;
  fu = 1 − bound fraction.

### 10.1 Worked PK calculation from a concentration–time dataset

A drug is given 500 mg orally once; plasma concentrations (LC-MS/MS) are
measured at 0, 1, 2, 4, 8, 12, 24 h:

| t (h) | C (mg/L) |
|---|---|
| 0 | 0 |
| 1 | 4.2 |
| 2 | 6.8 (C_max, T_max ≈ 2 h) |
| 4 | 5.9 |
| 8 | 4.1 |
| 12 | 2.9 |
| 24 | 0.8 |

**AUC by linear trapezoidal rule:**
- 0–1 h: (0+4.2)/2 × 1 = 2.10
- 1–2 h: (4.2+6.8)/2 × 1 = 5.50
- 2–4 h: (6.8+5.9)/2 × 2 = 12.70
- 4–8 h: (5.9+4.1)/2 × 4 = 20.00
- 8–12 h: (4.1+2.9)/2 × 4 = 14.00
- 12–24 h: (2.9+0.8)/2 × 12 = 22.20
- **AUC₀₋₂₄ ≈ 76.5 mg·h/L** (log-trapezoidal gives slightly less on the
down-slope; ~75 mg·h/L — method differences are small for smooth curves)

**Terminal half-life:** on the log-linear terminal phase (8–24 h),
ln C declines from ln 4.1 = 1.411 to ln 0.8 = −0.223 over 16 h:
k = (1.411 − (−0.223))/16 = 1.634/16 ≈ 0.102 h⁻¹ → t½ ≈ 6.8 h.

**Clearance:** CL = F·Dose/AUC. For an oral dose, F is unknown; if an IV
study gives AUC_iv = 50 mg·h/L for 500 mg IV, then F = AUC_oral/AUC_iv ×
(dose_iv/dose_oral) = 76.5/50 × (500/500) ≈ 1.5 — impossible (>1), which
flags either assay nonlinearity, a formulation effect, or a study error;
in practice F must be ≤1 and such discrepancies trigger investigation.
If F = 0.6 were established separately, CL = 0.6 × 500/76.5 ≈ 3.9 L/h.

**Volume of distribution:** V_d = Dose/(k·AUC) for IV, or
V_d = CL/k. With CL = 3.9 L/h and k = 0.102 h⁻¹:
V_d = 3.9/0.102 ≈ 38 L ≈ 0.55 L/kg for a 70-kg subject — consistent with
distribution mainly into extracellular fluid with limited tissue binding.

**Dosing interval design:** to keep C_ss,avg = 10 mg/L with CL = 3.9 L/h
and F = 0.6: dose rate = CL·C_ss/F = 3.9 × 10/0.6 = 65 mg/h → e.g.,
390 mg q6h. Peak–trough fluctuation at steady state depends on k and τ:
with t½ ≈ 6.8 h and τ = 6 h, fluctuation is moderate; a q12h regimen
would produce larger swings.

### 10.2 Additional PK modeling examples

**Multiple-dose accumulation.** For first-order elimination, the
accumulation factor at steady state is R_ac = 1/(1 − e^(−kτ)) =
1/(1 − 2^(−τ/t½)). Worked example: t½ = 12 h, τ = 12 h → e^(−kτ) =
e^(−0.0578×12) = e^(−0.693) = 0.5 → R_ac = 2 — the steady-state peak is
~2× the first-dose peak. For t½ = 24 h, τ = 12 h: 2^(−0.5) = 0.707 →
R_ac ≈ 3.4 — steady state needs ~5 days (≈5 half-lives) before
concentrations stabilize, which is why TDM samples are drawn only after
≥4–5 half-lives of consistent dosing. The fraction of steady state
reached after n doses = 1 − e^(−nkτ) = 1 − 2^(−nτ/t½); for n = 4 doses at
τ = t½, fraction = 1 − 2^(−4) = 0.94 — the "4 half-lives to steady
state" rule.

**Two-compartment biexponential decline.** After IV bolus, a drug
distributing into a peripheral compartment shows:
C(t) = A·e^(−αt) + B·e^(−βt), where α (distribution) ≫ β (terminal
elimination). Worked example: C(t) = 10·e^(−0.8t) + 4·e^(−0.05t) mg/L.
At t = 1 h: 10·e^(−0.8) + 4·e^(−0.05) ≈ 4.49 + 3.80 = 8.3 mg/L; at
t = 24 h the α term is gone (10·e^(−19.2) ≈ 0) leaving 4·e^(−1.2) ≈
1.2 mg/L — terminal t½ = ln2/0.05 ≈ 13.9 h. If a single-exponential
fit were applied to all data points, the early distribution phase would
be misinterpreted as rapid elimination, underestimating AUC and
overestimating clearance — the classic bioanalytical pitfall of
fitting a two-compartment profile to a one-compartment model.

**Continuous infusion.** For an IV infusion at rate R₀ (mg/h) into a
one-compartment system: Css = R₀/CL. Worked example: CL = 4 L/h,
target Css = 8 mg/L → R₀ = 32 mg/h. Time to steady state is again
~4–5 half-lives; loading dose D_L = V_d·C_target/F can be given as an
IV bolus to reach target immediately, then the infusion maintains it.
This is the standard approach for drugs with narrow therapeutic index
that benefit from smooth concentrations (e.g., some vasopressors,
chemo regimens) — it eliminates peak–trough fluctuation entirely.

**Renal clearance and dosing in renal impairment.** For a drug cleared
primarily by glomerular filtration, CL_r ≈ fu·GFR (filtration clears
only unbound drug). Worked example: fu = 0.3, GFR = 100 mL/min =
6 L/h → CL_r ≈ 1.8 L/h. If total CL = 3.6 L/h (half renal), then in a
patient with GFR = 30 mL/min (1.8 L/h): CL_r = 0.3×1.8 = 0.54 L/h, total
CL = 0.54 + 1.8 = 2.34 L/h — a 35% clearance reduction, requiring
dose reduction or interval extension. The Cockcroft–Gault equation
(older, still used in drug labeling) or CKD-EPI eGFR (§5.8) estimates
the needed adjustment; FDA labeling increasingly uses eGFR thresholds
rather than Cockcroft–Gault (transition ongoing — verify specific
label). This is the quantitative basis for renal dose adjustment —
the clinical application of clearance concepts.

### 10.3 Worked example — hepatic clearance, extraction ratio, and first-pass effect

The well-stirred model relates hepatic clearance CL_h to intrinsic
clearance CL_int and hepatic blood flow Q_h:

CL_h = Q_h · f_u · CL_int / (Q_h + f_u · CL_int)

Extraction ratio E = CL_h/Q_h = f_u·CL_int/(Q_h + f_u·CL_int).
Oral bioavailability F = f_a·f_g·(1 − E_h) — the (1 − E_h) term is the
first-pass hepatic extraction.

**Worked calculation.** Drug with f_u = 0.02, CL_int = 1000 mL/min,
Q_h ≈ 90 L/h = 1500 mL/min (hepatic blood flow ~90 L/h/70 kg).
f_u·CL_int = 20 mL/min → E = 20/(1500+20) = 0.013 — low extraction,
CL_h ≈ 19.7 mL/min. First-pass loss ≈ 1.3 % — negligible. Now a
high-extraction drug: f_u = 0.5, CL_int = 2000 mL/min →
f_u·CL_int = 1000 → E = 1000/2500 = 0.40 — 40 % extracted on first
pass; oral F is capped at ~0.6 even with perfect absorption. For a
drug with f_u·CL_int ≫ Q_h (E → 1), hepatic clearance ≈ Q_h ≈
90 L/h — clearance becomes flow-limited, insensitive to enzyme
induction/inhibition (why high-extraction drugs like propofol,
lidocaine, morphine show less PK variability from CYP changes).

### 10.4 Worked example — Cockcroft–Gault creatinine clearance

Renal function estimation for drug dosing historically uses
Cockcroft–Gault:

CL_Cr = [(140 − age) × weight(kg) × (0.85 if female)] / (72 × S_Cr)

with S_Cr in mg/dL, giving mL/min.

**Worked calculation.** 70-year-old woman, 65 kg, S_Cr = 1.4 mg/dL:
CL_Cr = (140−70) × 65 × 0.85 / (72 × 1.4) = 70×65×0.85/100.8
= 3867.5/100.8 ≈ 38.4 mL/min — moderate renal impairment (30–59),
triggering dose reduction for renally-cleared drugs. At 82 years,
50 kg, S_Cr 1.8: (58×50×0.85)/(72×1.8) = 2465/129.6 ≈ 19.0 mL/min —
severe impairment (<30), where many drugs require contraindication or
major dose adjustment. Note the equation uses actual body weight in
the original form but is often adjusted (IBW/AdjBW) for obesity —
a known source of systematic error that is why modern labeling is
transitioning to eGFR equations (CKD-EPI) which normalize to
1.73 m² BSA.

### 10.5 Worked example — diagnostic sensitivity, specificity, PPV, NPV

For a binary test with a 2×2 table:

|                | Disease+ | Disease− |
|----------------|----------|----------|
| Test+          | TP       | FP       |
| Test−          | FN       | TN       |

Sensitivity = TP/(TP+FN); Specificity = TN/(TN+FP);
PPV = TP/(TP+FP); NPV = TN/(TN+FN).

**Worked calculation.** A cardiac troponin assay with sensitivity 95 %
and specificity 98 % applied to chest-pain patients with 10 % pretest
probability (prevalence). In 10,000 patients: 1000 diseased → 950 TP,
50 FN; 9000 non-diseased → 8820 TN, 180 FP.
PPV = 950/(950+180) = 84 %; NPV = 8820/(8820+50) = 99.4 %.
Now apply the same test to screening (prevalence 0.1 %, e.g., a rare
cancer marker): in 10,000 → 10 diseased (9.5 TP, 0.5 FN), 9990
non-diseased → 9790 TN, 200 FP → PPV = 9.5/209.5 ≈ 4.5 %. **Same test,
same sensitivity/specificity — PPV collapses 20-fold because
prevalence fell 100-fold.** This is Bayes' theorem working in clinical
laboratory medicine and why screening programs require confirmatory
testing or much higher-specificity assays.

### 10.6 Worked example — recovery and linearity in bioanalytical method validation

**Recovery** (extraction efficiency) is assessed by comparing
pre-extraction spike to post-extraction spike:

%Recovery = (mean response of extracted QCs / mean response of
neat-spiked QCs) × 100

**Worked calculation.** LLOQ QC at 1 ng/mL: extracted samples give
mean area 1250; post-extraction (neat) spikes give 2500 →
recovery = 50 %. Absolute recovery need not be 100 % — it must be
**consistent** (precision ≤15 % CV across QC levels) and **free of
matrix effects**. Matrix effect is assessed separately by
post-extraction spike vs neat solution: ME% = (post-extraction spike /
neat solution) × 100 = 2500/neat-solution-mean; values 85–115 % are
acceptable, indicating ion suppression/enhancement is controlled.

**Linearity** is assessed over the calibration range (e.g., 1–1000
ng/mL) by fitting response vs concentration; acceptance requires ≥75 %
of calibration standards within ±15 % of nominal (±20 % at LLOQ),
with ≥6 of 8 standards passing for a run to be accepted. The LLOQ is
the lowest standard meeting ±20 % accuracy and ≤20 % precision —
the quantitative floor of the assay. These acceptance criteria are
fixed by ICH M10 / FDA 2018 bioanalytical guidance; the calculations
above are the arithmetic the validation report performs.

### 10.7 Worked example — reference intervals and the reference-change value

A **reference interval** is typically mean ± 2 SD of a healthy
population (covering ~95 % if Gaussian). CLSI EP28/EP34 require ≥120
reference individuals per partition (age/sex), nonparametric
percentiles (2.5th and 97.5th) when distribution is skewed.
**Worked calculation.** Serum sodium in 120 healthy adults:
mean 140 mmol/L, SD 2 → reference interval 136–144 mmol/L. A result
of 135 is "low" by the interval but may be analytically and
biologically insignificant — which is why the **reference change
value (RCV)** exists:

RCV = √2 · Z · √(CV_a² + CV_i²)

with Z = 1.96 (95 %), CV_a = analytical CV (e.g., 1.5 %),
CV_i = within-subject biological CV (e.g., 0.7 % for sodium).
RCV = 1.414 × 1.96 × √(1.5² + 0.7²) = 2.77 × √(2.25+0.49)
= 2.77 × 1.66 ≈ 4.6 % — a change in an individual's sodium must
exceed ~4.6 % (~6.4 mmol/L) to be statistically significant, far
larger than the population reference width would suggest. For
analytes with high CV_i (e.g., triglycerides CV_i ~20 %), the RCV
is ~60 % — explaining why lipid results need fasting and repeat
testing before clinical action. This is the quantitative basis of
delta-checking and serial-result interpretation in laboratory
medicine.

### 10.8 Worked example — method comparison and Passing–Bablok regression

When a laboratory changes methods, comparability is assessed by
regression of new (y) vs old (x) method on patient samples across
the measuring interval. **Ordinary least squares is inappropriate**
because both methods have error; **Deming regression** (accounts for
error in both) or **Passing–Bablok** (nonparametric, robust to
outliers) are used. Acceptance per CLSI EP09/EP35: slope 95 % CI
should include 1.0 and intercept CI include 0 for "comparable"
methods; otherwise bias must be clinically acceptable.

**Worked calculation.** 40 patient samples compared: new method =
1.03 × old + 0.8 (slope 95 % CI 0.99–1.07 includes 1.0; intercept
CI −1.2 to +2.8 includes 0) → methods comparable at medical
decision levels. If slope CI excluded 1.0 (e.g., 1.05–1.11), the
new method reads ~8 % high at high concentrations — clinically
significant for narrow-therapeutic-index drugs like digoxin or
phenytoin, requiring re-baselining of reference intervals or
therapeutic ranges. The bias at the medical decision point (e.g.,
the troponin 99th-percentile cutoff) is the clinically decisive
number: even a statistically significant small bias can matter if it
crosses a decision threshold.

### 10.9 Worked example — hemolysis interference: potassium as a quantitative case

Erythrocyte lysis releases intracellular analytes; hemolysis index
(HI, measured photometrically at ~460–570 nm) quantifies severity.
**Worked calculation.** Intracellular K⁺ ≈ 105 mmol/L vs serum
~4 mmol/L. If 1 % of RBCs lyse in a sample with hematocrit 45 %:
released K⁺ = 0.01 × 0.45 L RBC/L blood × 105 mmol/L ≈
0.47 mmol/L added to serum 4 mmol/L → measured 4.47 mmol/L —
a **12 % false elevation**, clinically significant. For a 5 % hemolyzed
sample: +2.36 mmol/L → 6.36 mmol/L, a 59 % error. This is why
hyperkalemia workups require a clean recollect when HI is high, and
why pseudohyperkalemia (in-vitro hemolysis, fist clenching during
draw raising local K⁺) is a classic preanalytical pitfall.

The same physics applies to lactate dehydrogenase, AST, and
phosphate (intracellular concentrations far exceed serum), while
sodium is diluted by RBC water (intracellular Na⁺ only ~10 mmol/L,
hyposmotic to plasma → mild hyponatremia artifact). Direction of
bias is analyte-specific and predictable from intracellular
concentration and water content — the quantitative basis of
hemolysis-acceptance criteria (typically HI < 100–300 mg/dL Hb
equivalent for most assays, analyte-dependent).

### 10.10 Worked example — dilution integrity and reportable range

When an analyte exceeds the calibration range, samples are diluted
and re-assayed; **dIL (dilution integrity)** must be demonstrated:
measured concentration after dilution within ±15 % of nominal.
**Worked calculation.** TDM assay range 1–20 mg/L. Patient vancomycin
trough reads >20 (off-scale) → dilute 1:5 → reads 4.2 mg/L →
report 21 mg/L. Dilution integrity: spike a 100 mg/L sample, dilute
1:10 → measured 10.1 mg/L (nominal 10) → 101 % recovery ✓.
However, if the diluent contains matrix components that interfere
(e.g., saline diluting away the protein matrix changes recovery),
the lab must use validated diluent (usually the assay's own zero
calibrator or blank matrix). **Hook-effect/prozone analogs** in
competitive assays and **signal saturation** in enzyme assays both
produce falsely low results at high concentration — dilution is the
universal check, which is why "dilute and re-assay" is mandated for
any result above range in bioanalytical validation (parallelism
testing) and clinical reporting.

### 10.11 Worked example — urine albumin/creatinine ratio and CKD staging

The **albumin-to-creatinine ratio (ACR)** normalizes spot-urine
albumin for hydration: ACR (mg/g) = urine albumin (mg/L) /
urine creatinine (g/L). **Worked calculation.** Spot urine:
albumin 30 mg/L, creatinine 1.0 g/L → ACR = 30 mg/g — the
threshold for "moderately increased" albuminuria (30–300 mg/g);
≥300 mg/g is "severely increased." Because creatinine excretion
scales with muscle mass, ACR corrects for concentration: a first-
morning void with albumin 60 mg/L and creatinine 2.0 g/L gives the
same ACR = 30 mg/g as the dilute sample — demonstrating why ACR,
not absolute albumin concentration, is reported. **CKD staging**
combines GFR category (G1 ≥90, G2 60–89, G3a 45–59, G3b 30–44,
G4 15–29, G5 <15 mL/min/1.73m²) with albuminuria category
(A1 <30, A2 30–300, A3 >300 mg/g): a patient with eGFR 50 (G3a)
and ACR 250 (A2) is stage G3aA2 — prognosis and monitoring
intervals depend on the combined stage. The ACR calculation is
the simplest example of ratio-normalized clinical chemistry: the
denominator (creatinine) is itself an analyte with its own
analytical and biological variation, so ACR inherits uncertainty
from both measurements — propagated error is why borderline ACR
results are confirmed on a first-morning specimen or 24-h
collection.

### 10.12 Worked example — urine creatinine normalization in toxicology

Spot-urine drug concentrations vary with hydration; **creatinine
normalization** corrects for this. **Worked calculation.** A urine
sample contains cocaine metabolite BE at 150 ng/mL and creatinine
at 100 mg/dL (1.0 g/L): BE/creatinine = 150 ng/mL / 100 mg/dL
= 1.5 ng/mg creatinine — the reported "normalized" value.
A dilute specimen (BE 80 ng/mL, creatinine 40 mg/dL) gives 200 ng/mg
— *not* equal, indicating the two specimens differ in actual exposure
or timing, not just dilution. (Derivation: ng/mL ÷ mg/dL × 100 =
ng/mg, since 1 mg/dL = 10 mg/L.) This
normalization assumes creatinine excretion is constant (~15–25
mg/kg/day in adults, lower in women/elderly/low-muscle-mass
patients) — which fails in renal impairment, extremes of muscle
mass, and during vigorous exercise, producing falsely high or low
ratios. Immunoassay cutoffs for workplace drug testing are set in
ng/mg creatinine precisely because of this normalization, and
specimens are rejected when creatinine is outside ~20–400 mg/dL
(adulteration or non-representative hydration).

### 10.13 Worked example — likelihood ratios and Bayesian updating

Likelihood ratios express how a test result changes the probability
of disease independent of prevalence. **LR+** = sensitivity/(1 −
specificity); **LR−** = (1 − sensitivity)/specificity. **Worked
calculation.** A D-dimer assay for VTE: sensitivity 95 %,
specificity 40 % → LR+ = 0.95/0.60 = 1.58; LR− = 0.05/0.40 = 0.125.
A positive result multiplies the odds of disease by 1.58 — weak
evidence (consistent with D-dimer's role as a rule-*out* test);
a negative result divides odds by 8 — strong evidence against
VTE. **Odds form of Bayes**: post-test odds = pre-test odds × LR.
Pre-test probability 10 % → odds 0.111; positive D-dimer →
0.111 × 1.58 = 0.176 → post-test probability ≈ 15 %. For a
high-specificity test (sensitivity 90 %, specificity 99 %):
LR+ = 90 — a positive result on a 1 % pre-test probability gives
odds 0.0101 × 90 = 0.91 → probability ~48 %, which is why even
excellent tests need confirmatory testing in low-prevalence
settings. Likelihood ratios are prevalence-independent, which is
why they are preferred over PPV/NPV for comparing tests across
populations — the same LR applies in an ED and a screening clinic,
whereas PPV differs by orders of magnitude.

### 10.14 Worked example — albumin/globulin ratio and calculated parameters

Clinical panels often report **calculated** quantities whose
uncertainty is inherited from measured inputs. The albumin/globulin
ratio A/G = albumin/(total protein − albumin): **worked example**
albumin 40 g/L, total protein 70 g/L → globulin = 30 g/L →
A/G = 40/30 = 1.33 (reference ~1.2–2.2; inverted A/G <1 suggests
chronic inflammation, paraproteinemia, or liver synthetic failure).
The calculation is only as good as both measurements — a 5 %
error in total protein propagates asymmetrically because globulin
is a *difference*: at low albumin (20 g/L, TP 60) globulin = 40,
A/G = 0.5; a ±3 g/L error in TP swings globulin to 37–43 → A/G
0.47–0.54 — a 15 % relative swing from a small analytical error.
This illustrates why calculated indices in laboratory medicine
carry propagated uncertainty that should be reported or at least
understood when values sit near decision thresholds.

## 11. Quality assurance and regulation

- **CLIA** (Clinical Laboratory Improvement Amendments, US) and **CAP**
  (College of American Pathologists) accreditation require validated
  methods, QC procedures, personnel competency, and proficiency testing.
- **QC materials**: control samples at low/normal/high levels run with
  each batch; Levey-Jennings charts track performance; Westgard rules
  define acceptance/rejection criteria.
- **Reference intervals**: typically central 95% of a healthy reference
  population; must be established or verified for each population/lab.
- **Method validation**: accuracy, precision (within-run, between-run),
  linearity, LoD/LoQ, specificity/interference, recovery, stability —
  per CLIA, FDA bioanalytical guidance (2018/2022), or ICH M10.
- **External quality assessment (EQA)**: proficiency testing programs
  (CAP, UK NEQAS, RIQAS) compare lab results across institutions.
- **Critical values**: results requiring immediate notification (e.g.,
  K⁺ > 6.5 mmol/L, glucose < 40 mg/dL).

### 11.1 Worked example — bioanalytical method validation (ICH M10 / FDA 2018)

For a quantitative LC-MS/MS assay of a drug in plasma, validation must
demonstrate:

- **Selectivity**: ≥6 individual lots of control matrix (e.g., plasma from
  different donors) show no interfering peaks >20% of LLOQ signal and
  >5% of IS signal at the analyte/IS retention times.
- **Calibration curve**: ≥6 non-zero standards plus blank; LLOQ defined
  as the lowest standard meeting precision ≤20% CV and accuracy within
  ±20%; other levels ≤15% CV and ±15%.
- **Accuracy and precision**: at LLOQ, QC samples within ±20% and CV ≤20%;
  at low/mid/high QC levels (typically 3× LLOQ, mid-range, near ULOQ)
  within ±15% and CV ≤15%, with ≥5 replicates per run over ≥3 runs
  (within-run, between-run, and total precision).
- **Recovery and matrix effect**: extraction recovery need not be 100%
  but must be consistent and reproducible; matrix effect assessed by
  post-extraction spike vs neat solution (IS-normalized matrix factor
  CV ≤15%).
- **Carryover**: injection of ULOQ followed by blank must show carryover
  ≤20% of LLOQ and ≤5% of IS.
- **Stability**: freeze–thaw (≥3 cycles), short-term (room temperature
  and processed-sample extract), long-term frozen, and stock-solution
  stability all within ±15% of nominal.
- **Dilution integrity**: samples above ULOQ diluted into range remain
  within ±15% after correcting for dilution factor.
- **Incurred sample reanalysis (ISR)**: a subset (~10%) of study samples
  reanalyzed; ≥2/3 of repeats must be within ±20% of the original
  result — detects drift or batch effects in real study samples that QC
  materials might miss.

Worked precision example: six LLOQ QCs assayed 4.8, 5.1, 5.3, 4.9, 5.2,
5.0 ng/mL (nominal 5.0). Mean = 5.05, SD = 0.18, CV = 3.6%, accuracy =
+1.0% — passes LLOQ criteria (≤20%). Six high QCs (nominal 400) give
mean 398, CV = 4.2%, accuracy −0.5% — passes ≤15% criteria.

**Levey–Jennings in routine QC**: daily control means are plotted on a
chart with mean ±2SD (warning) and ±3SD (rejection) limits; Westgard
rules flag systematic error (e.g., 2 consecutive controls >2SD on the
same side → systematic shift; one control >3SD → random error/reject
run). This is how analytical drift — calibrator degradation, column
aging, lamp intensity loss — is caught before patient results are
released.

## 12. Point-of-care testing (POCT)

- **Glucose meters**: electrochemical (glucose oxidase or GDH) strips;
  capillary blood; ISO 15197 accuracy requirements.
- **Blood gas analyzers**: pH, pCO₂, pO₂, electrolytes, lactate, HbO₂/
  carboxyhemoglobin — used in emergency/ICU.
- **Coagulation meters**: INR for warfarin monitoring.
- **Lateral flow**: pregnancy (hCG), infectious disease rapid tests,
  drug screens.
- **Challenges**: operator variability, environmental conditions,
  connectivity to LIS, regulatory oversight (CLIA-waived vs moderate/
  high complexity).

## 13. Safety and preanalytical pitfalls

- **Hemolysis**: releases intracellular analytes (K⁺, LDH, AST, phosphate)
  → falsely elevated results; lipemia and icterus interfere with
  spectrophotometric assays.
- **Contamination**: IV fluid contamination, carryover between samples.
- **Tube errors**: wrong anticoagulant (e.g., EDTA vs heparin for
  different assays), underfilling (citrate tubes require exact fill for
  coagulation tests).
- **Biological hazards**: bloodborne pathogens (HIV, HBV, HCV); universal
  precautions, sharps safety, biosafety cabinets for aerosol-generating
  procedures.
- **Chemical hazards**: strong acids/bases for urine preservation,
  cyanide in some assays, methanol/acetonitrile in LC-MS.
- **Result interpretation**: never interpret a number without clinical
  context; delta checks and critical values protocols protect patients.

### 13.1 Worked example — preanalytical error cascade

Most laboratory errors are preanalytical (~60–70% of total lab errors
in published studies — unverified; estimates vary by study). A
worked cascade shows how a single collection error propagates:

- **Scenario**: a potassium result of 6.8 mmol/L triggers a critical-
  value call for a patient with no cardiac history. Workback reveals
  the sample was collected in a serum-separator tube but sat at room
  temperature for 6 h before centrifugation.
- **Mechanism**: erythrocytes leak K⁺ during storage; each hour of
  delay at room temperature raises serum K⁺ by ~0.1–0.3 mmol/L
  (unverified rate; temperature-dependent). A true K⁺ of 5.5 can
  appear as 6.8 — a false hyperkalemia that could trigger unnecessary
  treatment.
- **Detection**: the delta check (comparison to the patient's
  previous K⁺ of 4.2 drawn 3 months earlier) flags the discrepancy;
  hemolysis index on the analyzer is normal (no hemolysis — the
  error is delayed centrifugation, not hemolysis).
- **Resolution**: recollect with correct handling (centrifuge within
  1–2 h, or use plasma-separator tube); the repeat K⁺ is 5.4 — still
  elevated but not critical.
- **System fix**: the phlebotomy protocol is revised (time-to-
  centrifugation limit), and the analyzer's delta-check threshold is
  reviewed.

This illustrates that the *analytical* measurement (K⁺ by ISE) was
perfectly accurate — the error was entirely in specimen handling.
The laboratory's quality system exists to catch these errors before
they reach the clinician; when they do reach the clinician, the
delta check and clinical context are the last line of defense.

## 14. Frontier and emerging areas

- **High-sensitivity cardiac troponin**: 0/1-hour algorithms enable rapid
  rule-out of MI in emergency departments.
- **Mass spectrometry imaging**: MALDI imaging of tissue sections for
  drug distribution and biomarker localization.
- **Single-cell analysis**: mass cytometry (CyTOF), single-cell RNA-seq,
  single-cell metabolomics.
- **Multi-omics integration**: genomics + proteomics + metabolomics for
  precision medicine.
- **Digital pathology and AI**: machine learning for morphological and
  molecular diagnostics.
- **Wearable/continuous monitoring**: continuous glucose monitors (CGM),
  wearable ECG, non-invasive bilirubin/hemoglobin devices.
- **Lab-on-a-chip**: microfluidic devices integrating sample prep and
  detection for decentralized testing.
- **CRISPR-based diagnostics**: SHERLOCK/DETECTR for rapid pathogen and
  variant detection.

### 14.1 Worked example — POCT glucose-meter accuracy (ISO 15197)

ISO 15197:2013 requires that 95% of glucose-meter results on fresh
capillary blood fall within ±15% of a reference (YSI) method at
concentrations ≥100 mg/dL, and within ±15 mg/dL absolute below 100 mg/dL.
Worked example: a meter reads 92 mg/dL when the reference is 105 mg/dL —
absolute difference 13 mg/dL, which passes (<15 mg/dL tolerance in the
low range even though the % difference is ~12.4%). A second reading of
180 mg/dL vs reference 150 mg/dL gives a 20% difference — fails the ±15%
criterion. This asymmetry (absolute tolerance at low glucose, relative at
high) reflects clinical risk: at hypoglycemic concentrations a 15 mg/dL
error can miss a dangerous low, while at hyperglycemic concentrations
relative error matters more. Hematocrit extremes, hypotension, and
oxygenation all bias electrochemical glucose strips — a known limitation
that drives continuous glucose monitors (CGM) and laboratory plasma
glucose confirmation in critical decisions.

### 14.2 Worked examples — dried blood spots and qPCR quantitation

**Dried blood spot (DBS) analysis.** A few drops of blood are spotted
on filter paper, dried, and shipped at ambient temperature — critical
for newborn screening (phenylketonuria, MCAD deficiency) and for TDM
in remote settings. Analytical workflow: a punch of defined diameter
(e.g., 3.2 mm ≈ 3.1 µL blood) is extracted; the extract is analyzed by
LC-MS/MS or immunoassay. Advantages: minimal sample volume, ambient-
temperature stability of most analytes on the card, easy transport.
Limitations: hematocrit affects spot volume and analyte distribution
(high hematocrit → smaller spots, higher analyte per punch — a known
bias for some analytes); analyte stability on the card varies (some
drugs degrade within days — stability must be validated per analyte);
and the punching/extraction step adds imprecision vs liquid samples.
For newborn screening, tandem MS measures amino acids and acylcarnitines
whose patterns diagnose ~30–50 metabolic disorders — a multiplexed
class assay that has prevented many cases of intellectual disability
through early dietary intervention (exact count varies by program).

**qPCR quantitation (Ct method).** Real-time PCR amplifies target DNA
with fluorescence reported each cycle; the cycle threshold Ct is the
cycle at which signal exceeds background. Assuming ~100% efficiency,
product doubles each cycle: N = N₀·2^Ct. A standard curve of known
standards gives Ct vs log₁₀(concentration); unknowns interpolate.

Worked example: standards of 10⁶, 10⁵, 10⁴, 10³ copies give Cts of
20.1, 23.4, 26.7, 30.0. Slope ≈ (30.0 − 20.1)/(3 − 6) = 9.9/(−3) ≈
−3.3 per log₁₀ — efficiency E = 10^(−1/slope) − 1 = 10^(0.303) − 1
≈ 1.01 → ~101%, near-ideal. An unknown gives Ct = 28.0, between the
10⁴ (Ct 26.7) and 10³ (Ct 30.0) standards: fraction = (28.0 − 26.7)/
(30.0 − 26.7) = 1.3/3.3 ≈ 0.39 → log₁₀ conc ≈ 4 − 0.39 ≈ 3.6 →
~4,000 copies.
Applications: viral load monitoring (HIV, HBV, SARS-CoV-2 — viral load
predicts treatment response and resistance), minimal residual disease
in leukemia (PCR negativity predicts relapse risk), and gene-
expression analysis (ΔΔCt method comparing target to a reference gene).

The analytical-chemistry connection: qPCR is ultimately a fluorescence-
intensity measurement over cycles — the same Beer–Lambert/fluorescence
principles as the spectrophotometric assays in §5, applied to amplified
nucleic acid rather than a chemical analyte.

## 15. Cross-disciplinary connections

Bioanalytical/clinical chemistry integrates: analytical chemistry
(D021–D024, D086–D090) — the measurement technologies; biochemistry
(D031) — the analytes and their biology; pharmaceutical chemistry (D034) —
the drugs being monitored; medicinal chemistry (D033) — drug design
informing TDM; clinical medicine — diagnosis and treatment; toxicology —
poisoning and drug safety.

## 16. Major equations and formulas

- Anion gap = [Na⁺] − ([Cl⁻] + [HCO₃⁻])
- Friedewald LDL-C = TC − HDL-C − TG/5 (mg/dL)
- Henderson–Hasselbalch: pH = pKa + log([A⁻]/[HA])
- Beer–Lambert: A = εbc
- First-order elimination: C(t) = C₀·e^(−kt); t½ = ln2/k
- Clearance: CL = Dose/AUC
- Bioavailability: F = AUC_oral/AUC_iv × (dose_iv/dose_oral)
- CKD-EPI eGFR equation (race-free 2021 version)
- Michaelis–Menten (for enzyme activity assays): v = V_max[S]/(K_m + [S])
- Levey-Jennings control charts for QC monitoring

## 17. Glossary

- **CLIA**: Clinical Laboratory Improvement Amendments; US lab regulation.
- **EQA**: external quality assessment / proficiency testing.
- **hs-cTn**: high-sensitivity cardiac troponin.
- **LOQ/LOD**: limit of quantitation / limit of detection.
- **MRM/SRM**: multiple/single reaction monitoring in mass spectrometry.
- **POCT**: point-of-care testing.
- **QC**: quality control materials and procedures.
- **Reference interval**: normal range for a healthy population.
- **TDM**: therapeutic drug monitoring.
- **TAT**: turnaround time for laboratory results.

## 18. Bibliography and authoritative sources

- Burtis, C.A., Ashwood, E.R., Bruns, D.E. (eds.), *Tietz Fundamentals of
  Clinical Chemistry and Molecular Diagnostics*, 8th ed., Elsevier (2019).
- Kaplan, L.A. & Pesce, A.J., *Clinical Chemistry: Theory, Analysis,
  Correlation*, 5th ed., Mosby (2010).
- Tietz Textbook of Clinical Chemistry and Molecular Diagnostics.
- FDA Guidance for Industry: "Bioanalytical Method Validation" (2018),
  "Bioanalytical Method Validation for Industry" (2022 draft).
- ICH M10: Bioanalytical Method Validation and Study Conduct.
- CLSI guidelines (C28-A3 reference intervals, EP15 precision, EP17 LoB/LoD/
  LoQ).
- WHO Laboratory Quality Management System handbook.
- CAP Laboratory Accreditation Program checklists.
- Henry's Clinical Diagnosis and Management by Laboratory Methods
  (McPherson & Pincus, eds.).
- Tietz, N.W., *Clinical Guide to Laboratory Tests*, 4th ed., Saunders.
