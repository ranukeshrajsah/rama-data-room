---
title: "D025 — Chemical Metrology and Quality Assurance"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D025_metrology_qa.md
document_type: document
last_reviewed: 2026-11-24
---
# D025 — Chemical Metrology and Quality Assurance
- Domain ID: D025
- Department: V — Analytical and Measurement Chemistry
- Version: 0.2
- Created: 2026-11-24
- Revision: 0.2 — deepening pass: full worked uncertainty budget,
  LOD/LOQ and calibration-statistics examples, Westgard rules,
  validation decision table (agent E)
- Authoring agent: E (specialist agent E, Department V)
- Status: draft
- Cross-references: D021, D022, D023, D024, D028, D034, D093, D094, D099

## 1. Definition and scope

Chemical metrology is the science of measurement in chemistry: it
defines how analytical results are expressed, how they are related to
SI units, how their uncertainty is evaluated, and how measurements
are made comparable across laboratories and time. Quality assurance
(QA) is the system of procedures — calibration, validation, quality
control, proficiency testing, documentation — that ensures analytical
data are fit for their intended purpose.

This treatise covers: metrological traceability and reference
materials; accuracy/precision/trueness definitions; calibration
design; uncertainty evaluation per the Guide to the Expression of
Uncertainty in Measurement (GUM); figures of merit (LOD/LOQ etc.);
method validation; and QA systems (GLP, GMP, ISO/IEC 17025, proficiency
testing). It is the metrological capstone of Department V; D021–D024
provide the chemical measurement context.

## 2. Historical development

- **1790s–1800s** — metric system; Berzelius's atomic weights as
  analytical measurements.
- **1875** — Metre Convention; the International Bureau of Weights
  and Measures (BIPM) founded; SI system developed through the 20th
  century.
- **1960** — SI formally adopted.
- **1970s–80s** — certified reference materials proliferate (NIST
  SRMs); ISO/IEC Guide 25 (now ISO/IEC 17025) for testing lab
  accreditation.
- **1993** — first edition of the GUM (JCGM 100:2008 is the current
  revision); uncertainty evaluation becomes a formal discipline.
- **1990s–2000s** — ICH Q2 validation guidelines harmonize pharma
  method validation across regions; Eurachem guides democratize
  uncertainty for chemistry labs.
- **2010s–present** — ICH Q2(R2) modernizes validation; data
  integrity (ALCOA+ principles) becomes a regulatory focus after
  high-profile data-fabrication cases; ISO 17025:2017 emphasizes
  risk-based thinking.

## 3. Metrological foundations

### 3.1 Traceability

**Metrological traceability** is the property of a measurement result
by which it can be related to a reference through a documented
unbroken chain of calibrations, each contributing stated uncertainties.
For chemical measurements, the chain typically runs:

SI units (kg, mol, m, K, s) → primary methods (e.g., coulometry,
weighing against primary mass standards) → certified reference
materials (CRMs) → working standards → field/lab measurements.

**Certified reference materials (CRMs)** are characterized materials
with certified values and uncertainties, produced by an accredited
body (e.g., NIST SRMs, BAM, LGC, ERM). They are used for calibration,
accuracy verification, and proficiency testing. Matrix-matched CRMs
are essential for complex samples (soils, tissues, waste waters).

**Primary reference materials** are produced by a primary method —
e.g., high-purity metals for elemental assay, sodium carbonate for
titrimetry, benzoic acid for calorimetry. Working standards are
secondary, traceable to primary standards or CRMs.

### 3.2 SI units relevant to chemistry

- Amount of substance: **mole** (mol) — one of the seven SI base
  units; defined since 2019 by fixing N_A = 6.02214076×10²³ mol⁻¹
  (exact).
- Mass: **kilogram** — defined via h, c fixed constants since 2019;
  practical realizations via Kibble/watt balances or silicon spheres
  (primary), maintained via mass standards (IPK lineage).
- Length, time, temperature (kelvin, defined via k_B), electric
  current (ampere, defined via e), luminous intensity.

Concentration is derived: mol/dm³ (molarity), mol/kg (molality),
mg/kg (mass fraction), µg/dm³ (mass concentration), etc. Always state
the quantity (what is measured), unit, and matrix.

### 3.3 Accuracy, trueness, precision, uncertainty

Per the International Vocabulary of Metrology (VIM, JCGM 200:2012):

- **Accuracy**: closeness of agreement between a measured quantity
  value and a true quantity value — includes both trueness and
  precision. True values are often unknowable; accuracy is estimated
  via trueness + uncertainty.
- **Trueness**: closeness of agreement between the average of
  (infinite) measurement results and a reference value. Quantified by
  **bias** = measured − reference.
- **Precision**: closeness of agreement between replicate
  measurements — quantified by standard deviation s or RSD.
- **Measurement uncertainty**: non-negative parameter characterizing
  the dispersion of the quantity values attributed to a measurand —
  expressed as standard uncertainty u or expanded uncertainty U =
  k·u_c (coverage factor k, typically k = 2 for ~95 %).

These are distinct: a method can be precise but biased (inaccurate),
or accurate on average but imprecise (large uncertainty). The GUM
treats all errors — systematic and random — within the uncertainty
framework.

## 4. Calibration

### 4.1 Calibration hierarchy and types

**Calibration** is the operation that establishes, under specified
conditions, the relation between quantity values provided by
standards and corresponding indications. For chemical methods:

- **Direct calibration (external standards)**: measure standards of
  known concentration, plot signal vs. c, interpolate unknowns.
- **Internal standard**: add known amount of a different but similar
  analyte (isotopologue, deuterated analog, homolog) before
  injection/analysis; ratio analyte/IS signal corrects for injection,
  ionization, or recovery variability.
- **Standard additions**: spike the sample with known increments;
  extrapolate to zero signal. Corrects for matrix effects on signal
  generation; statistically less efficient than external calibration
  and carries larger uncertainty.
- **Isotope dilution**: add known amount of isotopically labelled
  analyte; the ratio of natural to labelled signal gives absolute
  amount independent of recovery and ionization efficiency — the
  primary-ratio method for MS quantitation.
- **Single-point / bracketing**: routine checks against one or two
  standards within a batch; assumes linearity verified previously.
- **Method of additions for titration**: e.g., Karl Fischer uses
  coulometric generation calibrated against primary water standards.

### 4.2 Calibration design and statistics

A calibration curve S = a + b·c (or nonlinear equivalent) is fit by
weighted or unweighted least squares; residuals must be examined for
linearity, heteroscedasticity (variance changing with concentration
— weighting by 1/c² or 1/S² often needed), and outliers (e.g.,
studentized residual tests). The inverse prediction c = (S − a)/b
propagates uncertainty from both slope and intercept — the GUM
treatment of calibration is essential for trace analysis; see Eurachem
and ICH Q2(R2) for prescribed approaches.

The standard error of an inverse-predicted concentration x₀ from a
linear calibration (n points, residual standard deviation s_{y/x},
m replicate readings of the unknown) is:

s_{x0} = (s_{y/x}/b) · √[ 1/m + 1/n + (ȳ − y₀)² / (b²·Σ(xᵢ − x̄)²) ]

The third term grows as x₀ approaches the calibration extremes —
quantifying why bracketing standards are preferred over
extrapolation. For nonlinear calibrations the GUM Supplement 1
(JCGM 101) Monte Carlo approach propagates distributions through the
fitted function directly and is often simpler than analytic
propagation; it is the recommended route when the model is strongly
nonlinear or inputs are non-Gaussian.

Calibration must be **verified** at intervals: control charts of
calibration slope, blank levels, and QC sample results detect drift
before samples are compromised. Bracketing standards around the
expected concentration reduces extrapolation bias.

### 4.3 Matrix effects and their control

**Matrix effects** are changes in analytical signal caused by the
sample matrix rather than the analyte: ion suppression/enhancement
in ESI-MS, viscosity effects in GC injection, complexation in
UV-Vis, salt effects on ISEs. Controls: matrix-matched standards,
standard additions, internal standards, sample dilution (which
reduces but does not eliminate the effect), and method of standard
additions for final verification.

## 5. Uncertainty evaluation (GUM framework)

### 5.1 The measurement model

The measurand Y (e.g., mass fraction of analyte, mol/dm³
concentration) is expressed as a function of input quantities X₁…Xₙ:

Y = f(X₁, X₂, …, Xₙ)

Example: for titration, w = (c_titrant·V_titrant·M_analyte·ν) /
(m_sample·1000) — the model propagates uncertainty in c, V, M, m,
and any dilution factors.

### 5.2 Standard uncertainty

Each input Xᵢ has a standard uncertainty u(xᵢ). Sources are classified
as Type A (evaluated by statistical analysis of repeated observations)
or Type B (evaluated by other means: certificates, calibration data,
manufacturer specs, resolution of instruments, experience).

- Type A: u(x̄) = s/√n for the mean of n observations; pooled
  standard deviations across days/instruments give robust estimates.
- Type B: rectangular (uniform) distribution for resolution ±a →
  u = a/√3; triangular → u = a/√6; normal → u = σ directly. For a
  digital readout with resolution δx, u = δx/(2√3) if rounding is
  uniform (standard practice; verify convention in the GUM).

### 5.3 Combined standard uncertainty

For independent inputs, the combined standard uncertainty u_c(y)
is:

u_c²(y) = Σ (∂f/∂xᵢ)²·u²(xᵢ)

(the law of propagation of uncertainty; sensitivity coefficients
cᵢ = ∂f/∂xᵢ evaluated at the estimate). For correlated inputs, a
covariance term ΣΣ cᵢcⱼu(xᵢ,xⱼ) must be added — most analytical
models treat inputs as independent, but shared calibration standards
introduce correlations that must be handled (the GUM Supplement 1
treats multivariate models).

### 5.4 Expanded uncertainty

Expanded uncertainty U = k·u_c, with coverage factor k chosen from
the effective degrees of freedom ν_eff (Welch–Satterthwaite):

ν_eff = u_c⁴ / Σ (cᵢ⁴u⁴(xᵢ)/νᵢ)

For large ν_eff, k = 2 gives ~95 % coverage. Report as
"result ± U" with units and confidence level, e.g.,
(12.34 ± 0.35) mg/kg, k = 2.

### 5.5 Practical uncertainty budgets

A typical analytical uncertainty budget lists each component:
weighing (balance calibration + repeatability), volumetric glassware
(calibration tolerance + temperature + meniscus reading), titrant
concentration (standardization + stability), sample homogeneity,
instrument calibration (CRM uncertainty), repeatability (Type A
from replicates), and any uncorrected bias. The dominant component
usually controls the achievable uncertainty — identifying it guides
improvement (e.g., more replicates for random, better CRM for
systematic).

**Uncertainty of a mean of n replicates** scales as 1/√n only for
the random component; systematic components do not reduce with
replication — the single most misunderstood point in analytical
uncertainty.

**Sampling uncertainty** is often the dominant term in environmental
and geological analysis and is frequently omitted from uncertainty
budgets. The fundamental sampling error (Gy's theory, D021 §4)
scales with particle size cubed and inversely with sample mass;
EURACHEM's *Measurement uncertainty arising from sampling* provides
a practical framework for including it. A result quoted without its
sampling uncertainty can be precise to 0.1 % in the laboratory yet
carry 20 % uncertainty from the field — the budget must cover the
whole measurement process, not just the instrumental step.

## 6. Figures of merit

Defined formally per ICH Q2(R2) and analytical chemistry texts:

- **Sensitivity**: slope of the calibration curve (signal units per
  concentration unit) — not a LOD proxy.
- **Selectivity/specificity**: ability to measure the analyte in the
  presence of expected interferents — demonstrated by spiked
  interferent studies.
- **Linearity**: proportionality of signal to concentration over the
  range; assessed by regression statistics, residual plots, or
  orthogonal polynomial tests.
- **Range**: interval between upper and lower concentration limits
  within which accuracy/precision/linearity are demonstrated.
- **Limit of detection (LOD)**: lowest amount detectable but not
  necessarily quantifiable. Common definitions:
  - 3.3·σ_blank/slope (ICH Q2 traditional signal-to-noise
    formulation), or
  - 3·s_blank/slope (3σ criterion), or
  - based on the standard deviation of the response and slope.
  ICH Q2(R2) allows multiple approaches; state which was used.
- **Limit of quantification (LOQ)**: lowest amount quantifiable with
  acceptable accuracy/precision; typically 10·σ_blank/slope (10σ
  criterion) or demonstrated by precision/accuracy at the LOQ level.
- **Accuracy/trueness**: closeness to reference value; assessed by
  recovery of spiked samples, comparison with reference methods, or
  CRMs. Acceptance criteria are method- and matrix-dependent
  (e.g., 98–102 % recovery for assay, wider for trace).
- **Precision**: repeatability (same analyst/day/instrument),
  intermediate precision (different days/analysts/instruments),
  reproducibility (different labs — proficiency testing).
  Expressed as %RSD or confidence interval; acceptance criteria
  typically RSD ≤ 2 % for assay, ≤ 15–20 % for impurities at LOQ.
- **Robustness/ruggedness**: insensitivity to deliberate small
  variations in method parameters (pH ±0.1, temperature ±5 °C,
  organic ±2 %, column lot, analyst).

These definitions are harmonized across ICH Q2(R2), USP <1225>,
Ph. Eur. 5.3, and FDA guidance; always cite the specific framework
used in a validation report.

**Worked example — LOD/LOQ from calibration data.** An LC–UV method
gives slope b = 980 mAU·s per ng/mL and blank standard deviation
s_blank = 0.75 mAU·s (10 blank injections):

- LOD = 3·s_blank/b = 3(0.75)/980 = **2.3×10⁻³ ng/mL ≈ 2.3 pg/mL**.
- LOQ = 10·s_blank/b = **7.7×10⁻³ ng/mL ≈ 7.7 pg/mL**.

Self-consistency check: at the LOQ the signal is ~7.5 mAU·s, i.e.
S/N ≈ 10, which corresponds to ~10 % RSD — consistent with the usual
LOQ precision criterion. If the method must report at a regulatory
threshold (e.g., an ICH M7 impurity limit), the LOQ must sit
comfortably *below* that threshold, typically ≤ 50 % of it, and the
reported LOQ must be demonstrated with actual precision/accuracy data
at that level — the σ/slope formula alone is not sufficient evidence.

## 7. Method validation

### 7.1 Validation vs. verification

- **Validation**: establishing, by laboratory investigation, that a
  method is suitable for its intended purpose — required for new
  methods, pharmacopeial methods modified, and non-compendial
  methods.
- **Verification**: confirming that a pharmacopeial/standard method
  performs acceptably in the user's lab — fewer experiments required
  (specificity, linearity, accuracy on a few levels, precision).

### 7.2 Validation parameters (ICH Q2(R2) framework)

For a quantitative assay: specificity, linearity, range, accuracy,
precision (repeatability, intermediate precision), LOD (if
relevant), LOQ, and robustness. For impurity methods: LOD/LOQ are
essential. For identity tests: specificity only. ICH Q2(R2) organizes
parameters by intended use and provides decision trees; the analyst
must justify which parameters apply.

### 7.3 Acceptance criteria

Criteria are set prospectively based on the method's purpose:
assay methods ~98–102 % recovery and RSD ≤ 2 % are typical;
impurity methods at LOQ allow RSD ≤ 20 % and recovery 80–120 %
(approximate ranges — always use the governing guideline's table or
the validated acceptance criteria agreed with the client). The key
principle: criteria must be justified by the method's intended use,
not copied blindly.

**Worked example — accuracy by spike recovery.** An LC–UV assay for
an API in a tablet extract is validated at three spike levels
(80 %, 100 %, 120 % of label claim). At the 100 % level, six
independent spiked samples give mean recovery 98.7 % with
RSD = 1.1 % — inside a pre-set 98.0–102.0 % recovery / RSD ≤ 2.0 %
criterion. The measured result for an unspiked batch is corrected
for endogenous content:

%Rec = 100 × (found − endogenous)/spiked

and the batch result is reported as label claim × (measured/spike
recovery only if the protocol prescribes recovery correction — most
assay validations do *not* correct routine results, using recovery
to demonstrate trueness instead). Precision is decomposed into
repeatability (one analyst, one day: RSD 1.1 %) and intermediate
precision (three analysts, three days, two columns: RSD 1.8 %) — the
larger intermediate value defines the routine uncertainty budget.

**Robustness example.** Deliberate small perturbations — mobile
phase organic ±2 %, column temperature ±5 °C, flow ±0.1 mL/min,
different column lots — must each leave assay results within the
acceptance interval; a factor that shifts results by more than the
precision budget signals an uncontrolled parameter that must be fixed
in the method or narrowed in the specification.

### Choosing validation parameters by intended use

| Intended use | Parameters typically required (ICH Q2(R2) logic) |
|---|---|
| Assay of drug substance / product | Specificity, linearity, range, accuracy, precision (repeatability + intermediate), robustness |
| Content uniformity / dissolution | As assay, plus demonstrated range across the specification interval |
| Impurity / degradation product | Specificity, LOD, LOQ, accuracy (recovery), precision at LOQ, range around reporting threshold |
| Cleaning validation (carryover) | LOD/LOQ relative to the acceptance limit; recovery from surfaces |
| Identity test | Specificity only |
| Limit test | Specificity + demonstrated detection at the limit |

The analyst documents the decision rationale in the validation
protocol *before* experiments begin — choosing parameters after
seeing the data is a data-integrity violation, not a shortcut.

### 7.4 Validation lifecycle

Method development → validation → routine use → ongoing verification
(control charts, QC samples, periodic revalidation) → change control
for modifications → retirement. Ph. Eur./USP require revalidation or
verification after significant changes; GMP requires documented
change control (see D094 for regulation context).

## 8. Quality assurance systems

### 8.1 Laboratory quality systems

- **ISO/IEC 17025**: international standard for testing and
  calibration laboratories — competence, impartiality, consistent
  operation; includes metrological traceability requirements.
- **GLP (Good Laboratory Practice)**: OECD/US EPA framework for
  nonclinical safety studies — data integrity, study director,
  QA unit, archives.
- **GMP/GxP**: pharmaceutical manufacturing — validated methods,
  change control, data integrity (ALCOA+: Attributable, Legible,
  Contemporaneous, Original, Accurate + Complete, Consistent,
  Enduring, Available).
- **ISO 15189**: medical laboratories.
- **ISO 9001**: general quality management (not lab-specific but
  foundational).

### 8.2 Internal quality control

- **Control charts**: Levey–Jennings charts for assay control
  samples; Westgard rules for acceptance/rejection.
- **Westgard multirule logic** (for a control measured once or twice
  per run against a target with standard deviation σ): 1₃s — one
  point beyond ±3σ → reject run; 2₂s — two consecutive points beyond
  ±2σ on the same side → reject; R₄s — the range between two control
  levels in one run exceeds 4σ → reject (random error); 4₁s — four
  consecutive points beyond ±1σ on the same side → reject (systematic
  shift); 10x — ten consecutive points on the same side of the mean →
  reject (bias). 1₂s alone is a warning that triggers inspection, not
  rejection. Rules are applied hierarchically and the specific
  multirule set is defined in the laboratory's QC procedure.
- **Blank controls**: detect contamination and carryover.
- **Duplicate analyses**: monitor repeatability.
- **Spiked recovery samples**: monitor accuracy in the matrix.
- **Certified reference materials** run as unknowns: monitor trueness.
- **Proficiency testing / interlaboratory comparisons**: external
  blind samples; performance judged against peer consensus or
  reference values; ISO 17043 governs PT providers.

**Worked example — En number for CRM verification.** A lab measures a
CRM with certified value 10.00 ± 0.15 mg/kg (u_CRM = 0.15) and obtains
10.42 mg/kg with its own combined standard uncertainty u_lab = 0.10
mg/kg. The En (error number) is:

En = (x_lab − x_CRM) / √(u_lab² + u_CRM²)
= (10.42 − 10.00)/√(0.10² + 0.15²) = 0.42/0.180 ≈ **2.3**

|En| > 1 signals a statistically significant discrepancy at ~95 %
confidence — the lab must investigate (bias, CRM handling, method
problem) before releasing results traceable to that measurement.
This single-number criterion is the standard PT/CRM acceptance test
in ISO/IEC 17025 practice.

### 8.3 Measurement assurance

Periodic verification of balances (internal calibration masses,
external calibration with certified weights), pipettes/burettes
(gravimetric calibration), pH meters (buffers), spectrophotometers
(wavelength accuracy with holmium oxide filter, absorbance accuracy
with CRM filters), balances traceable to national mass standards.
Intervals are risk-based; documentation is mandatory.

**Worked example — gravimetric pipette calibration.** A 1.000 mL
pipette delivers water weighed on a calibrated balance at 20 °C:
10 replicate deliveries give mean mass 0.9982 g with s = 0.0004 g.
Water density at 20 °C is 0.9982 g/cm³ (verify current value), so the
delivered volume is V = m/ρ = 0.9982/0.9982 = 1.0000 cm³ with
u(V) ≈ 0.0004 cm³ ≈ 0.04 % — far better than the Class A tolerance
(±0.006 mL ≈ 0.6 % for a 1 mL pipette): tolerance is an acceptance
limit, not the uncertainty. Temperature correction matters: at 25 °C
ρ = 0.9970 g/cm³, a ~0.12 % bias if uncorrected — the reason
gravimetric calibrations record water temperature. The balance
certificate's stated uncertainty is a Type B input to u(V).

## 9. Data integrity and documentation

Raw data must be attributable, contemporaneous, original, accurate,
and enduring (ALCOA+). Electronic records require audit trails,
access controls, backup, and protection against tampering; FDA 21
CFR Part 11 governs electronic records in US-regulated contexts.
Method SOPs, validation reports, calibration certificates, and
maintenance logs form the audit trail. Data integrity failures are
the leading cause of regulatory action in analytical laboratories —
see D094 for the regulatory framework.

## 10. Uncertainty in practice — worked budget

### 10.1 Measurement model

Titrimetric assay of an acid analyte HA (1:1 with NaOH, no dilution):

w = c(NaOH)·V(NaOH)·M(HA) / m(sample)

Nominal values: c = 0.10000 mol/dm³, V = 25.000 cm³ = 0.025000 dm³,
M = 180.16 g/mol (illustrative acid), m = 1.0000 g →
w = 0.4504 g/g = **45.04 %**.

### 10.2 Uncertainty budget

Relative standard uncertainties (sensitivity coefficients ≈ 1 for
this multiplicative model — verified by the propagation formula):

| Input | Estimate | Standard uncertainty u | Rel. u | Evaluation |
|---|---|---|---|---|
| c(NaOH) | 0.10000 mol/dm³ | 0.00020 mol/dm³ | 0.20 % | Type A (n = 6 standardizations, s/√n) + purity of primary standard |
| V(NaOH) | 25.000 cm³ | 0.029 cm³ | 0.12 % | Type B: Class A burette tolerance ±0.05 cm³ → 0.05/√3 = 0.029 cm³ |
| m(sample) | 1.0000 g | 0.00010 g | 0.01 % | Type B: balance calibration/linearity at this mass |
| M(HA) | 180.16 g/mol | 0.002 g/mol | 0.001 % | negligible |
| Repeatability | — | — | 0.15 % | Type A: RSD of 6 independent titrations |
| Blank/carryover | — | — | 0.05 % | Type B estimate from reagent blanks |

Combined relative standard uncertainty:

u_c,rel = √(0.20² + 0.12² + 0.01² + 0.001² + 0.15² + 0.05²) %
= √0.0795 % ≈ **0.28 %**

Absolute: u_c(w) = 0.28 % × 45.04 % ≈ 0.13 % (w/w).
Expanded: U = k·u_c with k = 2 (ν_eff is large — all components have
many degrees of freedom or are Type B) → U ≈ 0.25 %.

**Report**: w = (45.04 ± 0.25) % at ~95 % confidence (k = 2).

### 10.3 Reading the budget

The dominant component is titrant standardization (0.20 % relative).
Improvement options follow directly: more standardization replicates
(∝ 1/√n on the Type A part), a higher-purity or better-characterized
primary standard (Type B part), or a CRM-verified titrant. Note what
does *not* help: repeating the sample titration 100 times reduces only
the 0.15 % repeatability term, which is already minor — a classic
misallocation of effort that uncertainty budgets are designed to
prevent. If a dilution factor f_dilution were applied, its relative
uncertainty would enter as an additional term; all volumetric glassware
contributions are correlated through shared calibration certificates
in principle — the GUM treats them as independent only when certified
individually; a full covariance treatment is in JCGM 101 for
critical applications.

## 11. Applications

- **Pharmaceutical QC**: assay/impurity methods validated per ICH;
  batch release decisions depend on validated uncertainty.
- **Environmental monitoring**: accreditation to ISO 17025 required
  for regulatory reporting; uncertainty reported with results.
- **Clinical laboratories**: ISO 15189; measurement uncertainty for
  quantitative tests reported to clinicians where relevant.
- **Forensic science**: ISO 17025 accreditation increasingly required;
  measurement uncertainty reported for quantitative results.
- **Reference material producers**: BAM, NIST, LGC produce CRMs
  whose certified values carry GUM-compliant uncertainties.
- **Legal metrology**: OIML recommendations for pre-packaged goods,
  fuel dispensers, weighing instruments — see D094.

## 12. Safety

Metrology and QA involve records and reference materials, not
hazardous synthesis; the safety content is in the underlying
analytical methods (D093). Reference materials containing toxic
substances (e.g., heavy-metal CRMs) must be handled per SDS; waste
segregation applies. Data integrity requirements are not safety
issues but are legally enforceable; falsification carries regulatory
and criminal consequences under GMP/GLP frameworks.

## 13. Frontier research

- **Digital metrology / SI redefinition aftermath**: practical
  realizations of the kilogram, kelvin, ampere post-2019 — how
  chemical measurements reference the new SI.
- **Uncertainty machine learning**: ML models for uncertainty
  propagation and Bayesian calibration.
- **Autonomous laboratory QA**: self-validating methods, continuous
  verification via digital twins — see D099.
- **Metrology for emerging materials**: reference materials for
  nanomaterials, cell therapies, gene therapies (D038, D031).
- **Blockchain/LIMS data integrity**: tamper-evident records for
  regulated data.

## 14. Cross-disciplinary connections

- D021–D024: the chemical measurements being controlled.
- D028: electrochemical measurement uncertainty (ISE calibration,
  potentiostat calibration).
- D093: laboratory safety feeds into QA (SDS management, chemical
  inventory).
- D094: regulatory frameworks (GMP, GLP, ISO 17025, FDA/EMA/ICH).
- D099: autonomous labs require automated QA/QC.

## 15. Key equations summary

| Equation | Form | Units | Notes |
|---|---|---|---|
| Combined standard uncertainty | u_c² = Σ cᵢ²u²(xᵢ) | unit² of y | GUM law of propagation |
| Expanded uncertainty | U = k·u_c | same as y | k≈2 for ~95 % |
| Welch–Satterthwaite | ν_eff = u_c⁴/Σ(cᵢ⁴u⁴/νᵢ) | dimensionless | effective dof |
| Standard uncertainty (rectangular) | u = a/√3 | same as x | half-width a |
| Type A (mean) | u(x̄) = s/√n | same as x | n replicates |
| LOD (3σ/slope) | LOD = 3·s_blank/b | concentration | s_blank response units |
| LOQ (10σ/slope) | LOQ = 10·s_blank/b | concentration | or precision-based |
| RSD | RSD = 100·s/x̄ | % | precision metric |
| Recovery | %Rec = 100·(found − endogenous)/spiked | % | accuracy check |
| Titration result | w = c·V·M·ν/(m·1000) | g/g | example model |

## 16. Glossary

- **Accuracy**: closeness to true value (includes bias + precision).
- **Bias**: systematic difference measured − reference.
- **CRM**: certified reference material.
- **Expanded uncertainty U**: k·u_c, reported with confidence level.
- **GUM**: JCGM 100:2008 Guide to the Expression of Uncertainty.
- **LOD/LOQ**: limit of detection / limit of quantification.
- **Metrological traceability**: documented chain to SI units.
- **Primary method**: method of highest metrological quality
  establishing a reference value.
- **Proficiency testing**: external blind-sample comparison.
- **Standard uncertainty u**: uncertainty as one standard deviation.
- **Validation**: demonstrated fitness for intended purpose.
- **Verification**: confirmation a standard method works in-house.

## 17. Bibliography (core sources; verify editions before citing)

- JCGM 100:2008, *Evaluation of measurement data — Guide to the
  Expression of Uncertainty in Measurement* (GUM); JCGM 200:2012 VIM;
  JCGM 101:2008 (Monte Carlo supplement); Eurachem/CITAC guides
  (*Quantifying Uncertainty in Analytical Measurement*, 3rd ed.,
  2012 — verify edition).
- ICH Q2(R2) *Validation of Analytical Procedures* (2023/2024 —
  verify current version); ICH Q14 *Analytical Procedure
  Development*.
- USP General Chapter <1225> Validation of Compendial Procedures;
  <1226> Verification of Compendial Procedures.
- Ph. Eur. 5.3 *Validation of Analytical Procedures*; 1.11
  *Reference Standards*.
- ISO/IEC 17025:2017 *General requirements for the competence of
  testing and calibration laboratories*.
- ISO 15189 (medical labs); ISO 17043 (PT providers); OECD GLP
  principles; FDA 21 CFR Part 211 (cGMP) and Part 11 (electronic
  records).
- EURACHEM *Fitness for Purpose of Analytical Methods* and
  *Measurement uncertainty arising from sampling*.
- NIST Technical Note 1297 *Guidelines for Evaluating and Expressing
  the Uncertainty of NIST Measurement Results*.
