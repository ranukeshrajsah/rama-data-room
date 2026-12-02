---
title: "Experimental Methods Archive — General Laboratory Practice and QA/QC (Part 5)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/09_EXPERIMENTAL_METHODS/methods_general_practice_qa.md
document_type: document
last_reviewed: 2026-11-24
---
# Experimental Methods Archive — General Laboratory Practice and QA/QC (Part 5)
- Archive ID: METHOD-
- Authoring agent: Z
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: foundational quantitative practice — weighing, volumetry,
  calibration, blanks, validation, reference materials, cleaning, records
- Companion files: `methods_titration_gravimetric.md`,
  `methods_chromatography_electrophoresis.md`,
  `methods_spectroscopy_sample_prep.md`, `methods_electrochem_thermal.md`
- These records describe practice, not individual analytical techniques.
  Terminology follows IUPAC metrology vocabulary (VIM) and ISO/IEC 17025
  quality-management concepts where applicable.

<!-- APPEND -->

### METHOD-000038 — Analytical Weighing and Balance Use

- **Category:** quantitative practice
- **Principle:** mass determined by electromagnetic force compensation
  (modern analytical balances) or knife-edge mechanical restoration
  (older); readability down to 0.01 mg (microbalance) or 0.1 mg
  (analytical); buoyancy correction for high-accuracy work:
  `m = w_reading · (1 − ρ_air/ρ_weights)/(1 − ρ_air/ρ_sample)`.
- **Reagents & samples:** analytical balance (readability 0.01–0.1 mg),
  anti-static treatment (ioniser or antistatic wipe) for powders,
  weighing paper/boat/glassware, calibration weights (E2 class or better
  for analytical work).
- **Procedure outline:** verify balance level and calibration status;
  allow warm-up; use anti-static measures; tare container; add sample by
  difference or direct weighing; close draft shield; wait for stable
  reading; record mass to correct decimals; return balance to zero.
- **Measurements:** mass (mg or g); readability; repeatability; linearity;
  environmental conditions (temperature, humidity, vibration).
- **Controls:** daily calibration check with certified weight, balance
  level check, draft-shield closure verification, environmental log.
- **Error analysis:** air buoyancy (0.1–0.5 % for low-density samples),
  electrostatic attraction of powders, temperature drift, vibration,
  sample hygroscopicity, draft effects on open-pan balances.
- **Uncertainty:** analytical balance repeatability ~±0.02–0.05 mg
  typical `(unverified)`; uncertainty budget must include calibration,
  linearity, and environmental contributions.
- **Limitations:** requires stable environment; microbalances sensitive
  to drafts and static; not for large mass ranges.
- **Applications:** all gravimetric and quantitative work; formulation;
  reference standard preparation.

### METHOD-000039 — Volumetric Glassware Handling and Use

- **Category:** quantitative practice
- **Principle:** volume delivered or contained determined by calibrated
  glassware: volumetric flasks (to-the-mark), pipettes (TD/TD), burettes
  (delivered volume), graduated cylinders (approximate). Tolerance classes
  (Class A/B) govern accuracy.
- **Reagents & samples:** Class A volumetric flasks/pipettes/burettes,
  distilled/deionised water for rinsing, sample solvent, drying oven
  (for glassware care), lint-free wipes.
- **Procedure outline:** inspect for chips/cracks; rinse with solvent
  or water then with sample solution; for flasks, fill to mark at
  specified temperature; for pipettes, fill above mark and drain to
  mark with proper drainage time; for burettes, fill above zero and
  drain to zero before use; read meniscus at eye level.
- **Measurements:** delivered/contained volume; meniscus reading;
  drainage time; temperature (Class A calibrated at 20 °C).
- **Controls:** calibration certificate check, rinse verification,
  drainage-time standardisation, temperature monitoring.
- **Error analysis:** meniscus parallax (read at eye level), temperature
  deviation from calibration (glass expansion ~0.000025/°C for borosilicate —
  approximate), drainage time variation, contamination on walls,
  tip breakage on pipettes.
- **Uncertainty:** Class A volumetric flask ~±0.02–0.1 mL per 100 mL
  (tolerance-dependent); pipette ~±0.01–0.03 mL for 25 mL `(unverified)`.
- **Limitations:** requires careful technique; temperature must be
  controlled; viscous or volatile liquids need special handling.
- **Applications:** all solution preparation and titrimetric analysis;
  standard solution preparation; teaching labs.

### METHOD-000040 — Preparation of Standard Solutions and Calibration Curves

- **Category:** quantitative practice
- **Principle:** known concentrations prepared by weighing primary
  standard and diluting to volume; calibration curve relates instrument
  response to concentration; linear regression with weighting or
  bracketing standards used for quantitation.
- **Reagents & samples:** primary standard (e.g., KHP for NaOH,
  CaCO₃ for EDTA, K₂Cr₂O₇ for redox), analytical balance, volumetric
  flasks, pipettes, solvent, CRM secondary standard.
- **Procedure outline:** dry primary standard if required (105 °C
  typical); weigh accurately; dissolve and dilute to mark; prepare
  serial dilutions; measure response at each level; plot response vs
  concentration; verify linearity and residuals; use curve for unknowns.
- **Measurements:** standard concentration (mol/L or mg/L), instrument
  response (absorbance, area, current), R², residual pattern.
- **Controls:** blank, replicate standards, CRM check, matrix-matched
  standards for complex samples.
- **Error analysis:** weighing error, dilution error (propagates through
  serial dilutions), volumetric glassware tolerance, instrument drift
  during calibration, matrix mismatch between standards and samples.
- **Uncertainty:** calibration uncertainty contributes ~1–5 % to final
  result typical `(unverified)`; must be included in uncertainty budget.
- **Limitations:** assumes linear response; extrapolation beyond
  calibration range invalid; matrix effects require matching.
- **Applications:** all quantitative analysis; method validation;
  reference material preparation.

### METHOD-000041 — Blanks, Controls, and Spike Recovery

- **Category:** quality assurance
- **Principle:** blanks measure contamination/background; controls
  verify method performance; spike recovery tests accuracy on real
  matrices by adding known amount of analyte to sample.
- **Reagents & samples:** reagent blank (all reagents, no analyte),
  matrix blank (sample matrix without analyte), spiked sample (sample
  + known analyte), CRM.
- **Procedure outline:** run reagent blank through full method;
  run matrix blank; spike sample at 2–5× expected concentration;
  analyse all; compute recovery = (spiked − unspiked)/added × 100 %.
- **Measurements:** blank signal, spiked recovery %, control results.
- **Controls:** all of the above plus replicate analysis.
- **Error analysis:** contamination detected by blanks; matrix effects
  detected by recovery deviation; control charting over time.
- **Uncertainty:** spike recovery typically 80–120 % acceptance
  criterion `(unverified)`; outside this range indicates matrix effect
  or method bias.
- **Limitations:** single spike may not reveal all matrix effects;
  recovery can vary with concentration level.
- **Applications:** method validation; routine QC; troubleshooting;
  regulatory compliance (ISO 17025, GLP/GMP).

### METHOD-000042 — Method Validation: Accuracy, Precision, LOD/LOQ

- **Category:** quality assurance
- **Principle:** validation demonstrates method fitness for purpose;
  accuracy (closeness to true value) via CRM or spike recovery;
  precision (repeatability/reproducibility) via replicate analysis;
  detection limit (LOD) and quantitation limit (LOQ) via blank or
  low-level standard deviation.
- **Reagents & samples:** CRM, spiked samples, replicate samples,
  low-level standards, blank.
- **Procedure outline:** analyse CRM or spike recoveries (≥6
  determinations); analyse replicates for precision (repeatability:
  same operator/day; reproducibility: different days/operators);
  analyse blanks/low standards for LOD/LOQ; compute statistics.
- **Measurements:** mean, SD, %RSD, bias %, recovery %, LOD, LOQ,
  linearity (R², residuals), specificity/selectivity.
- **Controls:** all validation samples plus ongoing QC samples.
- **Error analysis:** insufficient replicates underestimate variance;
  single-day precision overestimates reproducibility; LOD/LOQ
  definitions vary by guideline (IUPAC, EPA, pharmacopeia).
- **Uncertainty:** LOD typically 3× SD of blank; LOQ 10× SD `(unverified)`
  — confirm per applicable guideline.
- **Limitations:** validation is method- and matrix-specific; cannot
  extrapolate to different matrices without verification.
- **Applications:** regulatory submissions (pharma, environmental);
  method transfer; ongoing method verification.

### METHOD-000043 — Cleaning of Glassware for Trace Analysis

- **Category:** quality practice
- **Principle:** trace-level analysis requires glassware free of
  contaminants; cleaning sequence: detergent wash, acid rinse
  (HNO₃ or HCl for metals), ultrapure water rinse, final solvent rinse;
  baking for volatile-free glassware.
- **Reagents & samples:** laboratory detergent, dilute HNO₃ or HCl
  (trace-metal grade), ultrapure water (18.2 MΩ·cm), acetone or
  methanol for final rinse, muffle furnace for baking.
- **Procedure outline:** wash with detergent; rinse thoroughly;
  acid soak (1–10 % v/v, hours); rinse with ultrapure water;
  final solvent rinse; air-dry or oven-dry; store in clean container;
  handle with clean gloves.
- **Measurements:** blank analysis of cleaned glassware (should be
  below LOD); visual inspection.
- **Controls:** method blank through cleaned glassware; periodic
  re-cleaning verification.
- **Error analysis:** incomplete rinsing leaves acid residue; detergent
  residue adds contamination; fingerprints add organics; storage
  contamination.
- **Uncertainty:** cleaning verification by blank analysis; document
  cleaning SOP.
- **Limitations:** some analytes adsorb to glass (e.g., Hg, some
  organics) — need silanised or plastic ware.
- **Applications:** trace metal analysis, pesticide residue,
  pharmaceutical impurities, forensic trace evidence.

### METHOD-000044 — Reference Materials and Certified Reference Materials (CRM)

- **Category:** metrology / quality
- **Principle:** CRM has certified property values with stated
  uncertainty and traceability to SI units; used to calibrate
  instruments, validate methods, and demonstrate measurement
  traceability.
- **Reagents & samples:** CRM from accredited provider (NIST, BCR,
  LGC, in-house prepared reference), certificate with certified value,
  uncertainty, expiry date.
- **Procedure outline:** verify CRM certificate and expiry; prepare
  CRM solution/sample per certificate instructions; analyse alongside
  unknowns; compare result to certified value; document deviation.
- **Measurements:** certified value, measurement result, deviation,
  z-score (deviation / combined uncertainty).
- **Controls:** CRM analysed regularly; control charts for CRM results
  over time; second CRM for verification.
- **Error analysis:** expired CRM, improper storage, matrix mismatch,
  handling contamination, instrument drift between CRM analyses.
- **Uncertainty:** CRM uncertainty must be included in measurement
  uncertainty budget; z-score within ±2 indicates acceptable performance.
- **Limitations:** CRM cost; limited availability for some matrices;
  certificate conditions must be followed exactly.
- **Applications:** method validation, instrument calibration,
  proficiency testing, regulatory compliance.

### METHOD-000045 — Documentation, Records, and Data Integrity

- **Category:** quality management
- **Principle:** analytical results must be traceable and reproducible;
  raw data, calculations, and approvals must be documented contemporaneously;
  data integrity principles (ALCOA+: Attributable, Legible, Contemporaneous,
  Original, Accurate, plus Complete, Consistent, Enduring, Available).
- **Reagents & samples:** bound laboratory notebook or validated LIMS/ELN,
  instrument printouts, calibration records, sample log.
- **Procedure outline:** record sample ID, method, analyst, date/time;
  record raw data immediately; calculate results with documented
  formulae; review and sign; archive per retention policy.
- **Measurements:** completeness of records, audit trail entries,
  signature dates.
- **Controls:** periodic record review, audit trail verification,
  backup/archival checks.
- **Error analysis:** backdating, undocumented changes, transcription
  errors, missing approvals — all compromise data integrity.
- **Uncertainty:** documentation errors contribute to measurement
  uncertainty; audit findings drive corrective actions.
- **Limitations:** paper records can be lost/damaged; electronic
  systems need validation and backup.
- **Applications:** GLP/GMP compliance, ISO 17025 accreditation,
  forensic chain of custody, regulatory submissions.

### METHOD-000046 — Sampling Plans and Sample Handling

- **Category:** quality practice
- **Principle:** analytical result is only as good as the sample;
  sampling plan defines population, sampling points, frequency, and
  preservation; chain of custody ensures integrity from field to
  laboratory.
- **Reagents & samples:** sampling containers (appropriate material
  for analyte — glass for organics, plastic for metals, amber for
  light-sensitive), preservatives, coolers, chain-of-custody forms,
  field blanks.
- **Procedure outline:** define sampling objective and population;
  select sampling points and frequency; collect samples in clean
  containers; preserve per method (cool, acidify, add preservative);
  complete chain-of-custody; transport to lab under specified conditions.
- **Measurements:** sample mass/volume, temperature during transport,
  holding time, field blank results.
- **Controls:** field blanks, duplicate samples, trip blanks,
  chain-of-custody verification.
- **Error analysis:** unrepresentative sampling (spatial/temporal
  variability), container contamination, preservative interference,
  holding-time exceedance, temperature excursion.
- **Uncertainty:** sampling uncertainty often dominates total
  uncertainty for heterogeneous matrices; document sampling protocol
  and calculate sampling uncertainty where required.
- **Limitations:** cannot fix unrepresentative sampling at lab stage;
  requires trained personnel and proper equipment.
- **Applications:** environmental monitoring, food safety, forensic
  investigation, industrial QC, clinical trials.

### METHOD-000047 — Safety Data Sheets and Hazard Communication

- **Category:** safety practice
- **Principle:** Safety Data Sheets (SDS, formerly MSDS) provide
  standardised hazard information for chemicals; GHS classification
  system provides consistent hazard communication; lab must maintain
  SDS for all chemicals and train personnel.
- **Reagents & samples:** SDS for each chemical used, GHS labels on
  containers, chemical inventory, hazard assessment records.
- **Procedure outline:** obtain SDS before first use; review sections
  (hazards, PPE, first aid, storage, disposal); label secondary
  containers; train personnel; update SDS when new version issued.
- **Measurements:** completeness of SDS inventory, training records,
  hazard assessment documentation.
- **Controls:** annual SDS review, chemical inventory audit, training
  verification.
- **Error analysis:** outdated SDS, missing secondary labels, improper
  storage incompatible chemicals, inadequate PPE.
- **Uncertainty:** safety documentation errors can lead to incidents;
  audit findings drive corrective actions.
- **Limitations:** SDS provides general information; site-specific
  risk assessment still required; not a substitute for training.
- **Applications:** all laboratory operations; regulatory compliance
  (OSHA, REACH, CLP); emergency response planning.

### METHOD-000048 — Waste Handling and Environmental Compliance

- **Category:** safety / environmental practice
- **Principle:** chemical waste must be segregated, labelled, and
disposed of per regulations; incompatible wastes must not be mixed;
  waste minimisation preferred over treatment.
- **Reagents & samples:** waste containers (compatible with waste type),
  labels, waste accumulation area, disposal contractor, waste manifest.
- **Procedure outline:** identify waste type and hazards; consult SDS
  and disposal regulations; segregate compatible wastes; label with
  contents and hazards; store in designated area; arrange disposal
  through licensed contractor; maintain waste records.
- **Measurements:** waste volume, composition, disposal frequency,
  manifest numbers.
- **Controls:** waste audit, container inspection, contractor
  certification verification.
- **Error analysis:** mixing incompatible wastes (fire/explosion
  risk), unlabelled containers, improper storage, illegal disposal.
- **Uncertainty:** regulatory compliance requires accurate records;
  audit findings drive corrective actions.
- **Limitations:** requires training and proper facilities; some
  wastes need special handling (e.g., reactive, infectious).
- **Applications:** all laboratory operations; regulatory compliance
  (EPA, RCRA, local regulations); sustainability goals.

