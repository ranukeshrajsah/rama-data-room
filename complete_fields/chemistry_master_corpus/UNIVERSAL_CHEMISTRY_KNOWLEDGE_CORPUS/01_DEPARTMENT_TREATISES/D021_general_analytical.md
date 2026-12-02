---
title: "D021 — General Analytical Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D021_general_analytical.md
document_type: document
last_reviewed: 2026-11-24
---
# D021 — General Analytical Chemistry
- Domain ID: D021
- Department: V — Analytical and Measurement Chemistry
- Version: 0.2
- Created: 2026-11-24
- Revision: 0.2 — deepening pass: worked titration/gravimetry/statistics
  examples, conditional-constant treatment, titration-method comparison
  table (agent E)
- Authoring agent: E (specialist agent E, Department V)
- Status: draft
- Cross-references: D022, D023, D024, D025, D004, D005, D028, D093

![Acid–base titration curve (weak acid + strong base)](assets/titration.png) <!-- asset:chemistry_master_corpus-titration.png -->






## 1. Definition and scope

Analytical chemistry is the branch of chemistry concerned with identifying
chemical substances (qualitative analysis), determining their amounts
(quantitative analysis), and characterizing their structure and properties.
It provides the quantitative foundation of chemistry: every measurement of
concentration, purity, structure, or composition reported in the scientific
literature is ultimately an analytical measurement subject to error, and
every other department of chemistry depends on it.

Scope of this treatise: the logical and chemical framework of analysis —
sampling, sample preparation, error theory, titrimetric (classical)
methods, qualitative systematic analysis, and the analytical use of
chemical equilibrium. Instrument-specific methods are treated in D022;
electroanalytical instruments in D023; separations in D024; metrology,
calibration, and quality assurance in D025. This file deliberately treats
methods in enough depth to make the later treatises intelligible, not as a
substitute for them.

![Arrhenius rate constant vs temperature](assets/arrhenius.png) <!-- asset:chemistry_master_corpus-arrhenius.png -->

### 1.1 The analytical workflow

A complete analysis proceeds through stages that must be documented as a
whole, because error introduced at one stage cannot be removed at later
stages:

1. **Problem definition** — what analyte(s), in what matrix, at what
   expected concentration, with what required uncertainty and
   selectivity?
2. **Sampling and subsampling** — obtaining a representative portion of
   the material under study (see §4).
3. **Sample preservation and preparation** — dissolution, digestion,
   extraction, derivatization, or separation of the analyte from
   interferents.
4. **Measurement** — instrument readout or titration endpoint.
5. **Calibration** — relating signal to concentration (see D025).
6. **Calculation and reporting** — applying stoichiometry, applying
   dilution factors, and reporting with uncertainty.
7. **Quality control** — blanks, standards, replicates, control charts
   (see D025).

The *analytical signal* is the quantity actually measured (absorbance,
electrode potential, current, peak area, titrant volume). The
*figures of merit* — sensitivity, selectivity, limit of detection,
limit of quantification, dynamic range, precision, accuracy — characterize
a method and are defined formally in D025.

## 2. History and development

- **Antiquity–17th c.** — qualitative observations: fire tests, precipitate
  colours, taste/odour tests (the latter abandoned for safety, cf. D093).
- **Lavoisier (late 18th c.)** — gravimetric determination of the
  composition of air and water; established quantitative weighing as the
  arbiter of composition.
- **Berzelius (early 19th c.)** — systematic gravimetric analysis; mineral
  analysis; atomic weights measured analytically.
- **Gay-Lussac and others (early 19th c.)** — volumetric (titrimetric)
  analysis; volumetric burettes and standardized solutions replaced
  many gravimetric procedures because they were faster.
- **Mohr (late 19th c.)** — argentometric (chloride) titration with
  chromate indicator; systematic qualitative analysis schemes (cations
  into groups by H₂S solubility).
- **Volhard, Fajans, adsorption indicators (early 20th c.)** —
  refinements of precipitation titrations.
- **Eriochrome Black T and complexometric titrimetry (mid-20th c.)** —
  EDTA as a nearly universal complexing titrant; masked-interference
  schemes.
- **Instrumental revolution (mid-20th c. onward)** — flame photometry,
  atomic absorption (Walsh, 1955), gas chromatography, UV-Vis and IR
  spectrophotometry displaced most gravimetric and titrimetric work in
  research and industry. See D022 for the instrumental half of this
  history.
- **Electroanalytical methods** — potentiometry became routine with the
  glass pH electrode (Crown glass electrodes matured mid-20th c.;
  details in D023). See D023.

Classical analysis survives where it remains the reference method
(e.g., acid–base titration for assay of weak acids/bases, Karl Fischer
coulometric water determination, complexometric determination of Ca²⁺
and Mg²⁺ in water hardness).

## 3. Measurement and error theory

### 3.1 Types of error

- **Gross (blunders)** — excluded by careful technique, replication,
  and control samples; never averaged into results.
- **Systematic (determinate)** — bias from calibration error, reagent
  impurity, incomplete reaction, matrix effects, instrument drift;
  estimated by blanks, spikes, certified reference materials (CRM),
  or method comparison (see D025).
- **Random (indeterminate)** — scatter from thermal noise, reading
  precision, heterogeneous samples; characterized statistically and
  reduced only by replication.

Total error is the combination of systematic and random components;
accuracy (closeness to the true value) and precision (reproducibility)
are distinct quantities. Accuracy is assessed against reference values;
precision by replicate measurements.

### 3.2 Central statistics

For n replicate measurements x₁…xₙ with mean x̄:

- Sample standard deviation: s = sqrt[ Σ(xᵢ − x̄)² / (n−1) ]  (same units as xᵢ)
- Standard error of the mean: s_x̄ = s / √n  (units of xᵢ)
- Confidence interval (Student t, two-sided, 95%):
  x̄ ± t(n−1, 0.975) · s_x̄   (units of xᵢ)
- Relative standard deviation: RSD = (s / x̄) × 100 %.

Replicate measurements reduce the *random* uncertainty of the mean as
1/√n but do not remove systematic error — a key distinction emphasized
throughout analytical chemistry and formalized in D025.

### 3.3 Significant figures and reporting

Report results to a number of significant figures consistent with the
uncertainty (typically 2 significant digits in the uncertainty itself).
Example: (12.34 ± 0.08) mg/dm³, not 12.3 ± 0.08 or 12.3457.

### 3.4 Worked example — replicate statistics on a titre

Five burette readings for the same titration endpoint:
24.98, 25.02, 25.00, 24.96, 25.04 cm³.

- Mean: x̄ = 125.00/5 = **25.000 cm³**.
- Deviations dᵢ = −0.02, +0.02, 0.00, −0.04, +0.04 cm³;
  Σdᵢ² = 0.0016 cm⁶ (cm³ squared summed).
- s = √(0.0016/(5−1)) = √0.0004 = **0.0200 cm³**.
- s_x̄ = 0.0200/√5 = **0.0089 cm³**.
- 95 % CI (t(4, 0.975) = 2.776): 25.000 ± 0.0248 ≈ **25.00 ± 0.02 cm³**.
- RSD = (0.0200/25.000)×100 = **0.08 %** — typical of a careful manual
  titration.

**Outlier screening (Dixon Q test).** For replicate data, a suspected
outlier x_q is tested by Q = |x_q − x_nearest| / range. Critical values
(95 %, two-sided) depend on n: n = 5 → Q_crit ≈ 0.710, n = 7 → ≈ 0.568
(verify tables). Example: titres 24.98, 25.02, 25.00, 24.96, **26.50**
cm³ — the last is a suspected transcription error; range = 26.50 −
24.96 = 1.54, gap = 26.50 − 25.02 = 1.48 → Q = 0.961 > 0.710 → reject
as a blunder (document the rejection — never silently discard data).
Q between critical values → retain and investigate.

Two caveats illustrated by this example: (i) the observed scatter is
comparable to the calibration tolerance of a Class A 50 cm³ burette
(≈ ±0.05 cm³), so burette calibration uncertainty belongs in a full
budget (D025); (ii) five replicates reduce only the *random* component —
a wrongly standardized titrant shifts all five readings together and
replication cannot detect it.

## 4. Sampling

The analytical result is only as good as the sample. Sampling error often
dominates total error in environmental, geological, and biological
analysis and cannot be corrected downstream.

- **Representativeness** — the sample must reflect the heterogeneity of
  the lot/batch/population. For heterogeneous materials (soils, ores,
  foodstuffs), sampling protocols (incremental sampling, quartering,
  coning-and-quartering) matter as much as the measurement.
- **Sample size** — must be sufficient for all planned analyses plus
  archive; too small a sample increases sampling variance.
- **Chain of custody** — documented transfer of custody for legal,
  forensic, and regulated analyses.
- **Preservation** — acidification, refrigeration, headspace-free
  containers, light exclusion, stabilizers; each choice can introduce
  bias and must be recorded.
- **Homogenization and subsampling** — after transport, samples are
  homogenized and reduced; contamination from grinding media (e.g.,
  trace metals from agate vs. steel mortars) must be controlled.

Reference sampling theory (Gy's sampling theory; Pierre Gy, *Sampling
of Particulate Materials*, Elsevier, 1979 — bibliographic details
unverified) treats the fundamental sampling error FSE =
C·d³/M_sample etc.; consult the primary source before quoting formulas.

## 5. Chemical equilibrium in analysis

Almost every analytical reaction is an equilibrium. The relevant
equilibria and their constants (298.15 K, ideal dilute solution, units
dm³/mol unless noted) include:

- **Acid–base**: for HA ⇌ H⁺ + A⁻, Ka = a(H⁺)a(A⁻)/a(HA).
  pH = −log₁₀ a(H⁺) = −log₁₀[γ(H⁺)·c(H⁺)/c°] where γ is the activity
  coefficient and c° = 1 mol/dm³ (dimensionless activity convention).
  At I → 0, pH → −log₁₀ c(H⁺) with c in mol/dm³.
- **Complex formation**: ML_n formation constants βₙ; see
  c(M) free vs. total metal — critical in EDTA titrations.
- **Precipitation**: Ksp = Π aᵢ^(νᵢ) (dimensionless form; activities of
  dissolved species relative to 1 mol/dm³ standard state). Applies to
  gravimetry, argentometry, and solubility rules.
- **Redox**: electrode potential E (V) vs. reference; Nernst equation
  E = E° − (RT/nF)·ln Q for reduction Ox + ne⁻ ⇌ Red, with R =
  8.314462618 J·mol⁻¹·K⁻¹, F = 96485.33212 C·mol⁻¹. At 298.15 K,
  RT/F = 0.025693 V, so E = E° − (0.05916/n)·log₁₀ Q (V).
- **Distribution**: for a solute partitioned between two immiscible
  phases, the distribution (partition) ratio D = c₂/c₁ (dimensionless)
  and the distribution coefficient K_D = a₂/a₁. D is what matters
  analytically because concentrations include all species in each phase
  (e.g., associated vs. monomeric acid in solvent extraction).
- **Adsorption**: Freundlich isotherm q = k·c^(1/n) and Langmuir
  isotherm q = q_m·K·c/(1+K·c) govern solid-phase extraction and
  chromatography retention; see D024 for their chromatographic use.
- **Gas–liquid equilibria**: Henry's law c = H·p (H in mol·dm⁻³·Pa⁻¹,
  p in Pa) governs dissolved gases and stripping.

**Activity coefficients**: at ionic strength I (mol/dm³),
I = ½ Σ cᵢ zᵢ², real solutions deviate from ideal. The Debye–Hückel
limiting law (valid at I ≲ 0.01 mol/dm³):
log₁₀ γᵢ = −A zᵢ² √I / (1 + B·å·√I), with A ≈ 0.509 mol^(−1/2)·dm^(3/2)
at 298.15 K in water (B·å term variants exist; verify constants in
standard texts — values marked unverified pending check against a
primary source). For I > ~0.1 mol/dm³ use extended models
(Davies equation or Pitzer). In routine analysis, buffers and ionic
media keep I nearly constant, which is why conditional constants
K′ = K·(activity-coefficient factor) are tabulated for specific media.

### 5.1 Conditional constants — worked example

For a metal–ligand reaction M + Y ⇌ MY with formation constant
K_f = a(MY)/[a(M)·a(Y)], the *conditional* (effective) constant in a
real medium accounts for side reactions of both partners:

K′_f = K_f · α_MY / (α_M · α_Y)

where α_Y(H) = 1 + β₁[H⁺] + β₂[H⁺]² + … is the ligand protonation
side-reaction coefficient and α_M collects metal hydrolysis and
complexation by other ligands. When metal side reactions are small,
K′_f ≈ K_f/α_Y(H).

Illustrative calculation for the Ca²⁺–EDTA complex at 25 °C in a
0.1 mol/dm³ ionic medium (all log K and pKa values below are
approximate and must be verified against a primary source before use):
log K_f(Ca–EDTA) ≈ 10.7; EDTA has four pKa values near 2.0, 2.7, 6.2,
10.3. At pH 10 the dominant protonation term gives α_Y(H) ≈ 3–4, so
log K′_f ≈ 10.7 − 0.5 ≈ 10.2: the complexation remains quantitative
for analytical concentrations (c ≳ 10⁻⁵ mol/dm³), which is why water
hardness titrations run at pH ≈ 10 in ammonia buffer. At pH 4,
α_Y(H) rises to ~10³–10⁴, dropping log K′_f to ~7 — Ca²⁺ is no longer
quantitatively complexed, and the titration fails. For Mg²⁺
(log K_f ≈ 8.7, approximate) the conditional constant at pH 10 is only
~10⁸·², marginal at dilute concentrations — the reason total-hardness
titrations require pH ≥ 10, sufficient EDTA excess, and warm,
well-stirred solutions. These conditional-constant tables (see e.g.
Skoog & West conditional-formation-constant tables) are the practical
heart of complexometric method development.

## 6. Titrations (titrimetric analysis)

A titration measures the volume (or mass) of a reagent of known
concentration required to react completely with the analyte. The
*titrant* is delivered from a burette (volume read to ~0.02–0.05 cm³
for a 50 cm³ burette) or a mass burette; the *titer* or titre is the
amount of analyte equivalent per unit titrant volume.

### 6.1 General relations

For a monoprotic reaction analyte + titrant → products with 1:1
stoichiometry, the analyte amount n (mol) is:

n = c(titrant) · V(titrant) · ν,  where c in mol/dm³, V in dm³,
ν the stoichiometric factor (mol analyte per mol titrant).

Mass fraction w (g analyte per g sample): w = n·M(analyte)·f_dilution
/ m(sample), with M in g/mol and m in g. Concentration of analyte in
solution: c(analyte) = n·f_dilution / V(flask) in mol/dm³.

### 6.2 Endpoint and equivalence point

The *equivalence point* is the stoichiometric point (exact reaction
complete); the *endpoint* is the experimentally observed signal change.
Indicator error = |V_endpoint − V_equivalence|. Good indicators change
within ~0.1–0.3 pH units of the equivalence point. Potentiometric and
conductometric endpoints remove indicator error entirely and are
preferred for high accuracy (see D023 for potentiometric titration).

### 6.3 Titration types

- **Acid–base (alkalimetric/acidimetric)**: strong–strong (sharp pH
  jump ~4 units near pH 7), weak acid–strong base (endpoint pH > 7,
  phenolphthalein), strong acid–weak base, weak–weak (often needs
  non-aqueous media or potentiometric detection). pKa values and the
  condition for a sharp endpoint: Ka ≥ ~10⁻⁴ (approximate guideline,
  unverified) and titrant concentration ≥ ~0.05 mol/dm³.
- **Redox**: permanganometry (MnO₄⁻, E° ≈ +1.51 V in acid —
  self-indicating), dichrometry (Cr₂O₇²⁻, E° ≈ +1.33 V, diphenylamine
  or ferroin indicator), iodometry/iodimetry (I₃⁻/I⁻ couple, starch
  indicator), cerimetry, and titrations with standard oxidants such as
  KBrO₃ and KIO₃. The relevant electrode potentials determine feasibility
  and conditional constants.
- **Complexometric**: EDTA (ethylenediaminetetraacetic acid) and
  related aminopolycarboxylates titrate metal ions; conditional
  formation constants K′_f depend on pH (EDTA protonates below pH ~10,
  so metal–EDTA titrations are run at controlled pH, typically
  ammonia buffer pH ≈ 10 for Ca²⁺/Mg²⁺ hardness titration with
  Eriochrome Black T). Masking agents (CN⁻, F⁻, triethanolamine) and
  demasking selectivity control are used; interference management is a
  major subtopic. Direct, back, and displacement titration modes exist.
- **Precipitation**: argentometry (Ag⁺ + Cl⁻ → AgCl(s)) with
  Mohr (chromate), Volhard (thiocyanate back-titration), and Fajans
  (adsorption) indicators; also used for sulfate (Ba²⁺) and some
  metal ions.
- **Non-aqueous titrimetry**: weak bases (amines) titrated in glacial
  acetic acid or acetonitrile with perchloric acid; weak acids in basic
  solvents (e.g., DMF, dimethyl sulfoxide) with tetrabutylammonium
  hydroxide. Solvent choice shifts effective acidity by orders of
  magnitude; see Henderson–Hasselbalch-type reasoning in the chosen
  solvent's autoprotolysis.
- **Karl Fischer titration**: coulometric or volumetric determination
  of water: SO₂ + I₂ + 2 H₂O + (ROH or CH₃CN base) → sulfate + 2HI +
  organic adducts; one mole I₂ reacts with one mole H₂O. Coulometric
  generation of I₂ from iodide gives ~µg-level water sensitivity and is
  the reference method for moisture in organics (details and side
  reactions in D023/D024 context and official pharmacopeial texts).

### 6.4 Primary standards

Titrants and analytes require primary standard substances: high purity
(≥ 99.9%, often certified), stoichiometric reaction, stability,
low hygroscopicity. Classical examples: KHC₈H₄O₄ (KHP) for base
standardization; Na₂CO₃ (dried) for acid; As₂O₃ for iodine;
Na₂C₂O₄·2H₂O or K₂Cr₂O₇ for redox (verify drying/certification
requirements per pharmacopeia before use). Primary standards should be
traceable to SI units where possible — the metrological foundation is
D025.

### 6.5 Worked calculations

**(a) Standardization of NaOH against KHP.** Primary standard
KHC₈H₄O₄ (KHP), M = 204.221 g/mol (use the certified value on the
bottle). Weigh 0.5123 g → n = 0.5123/204.221 = 2.5084×10⁻³ mol
(1:1 with NaOH). Titre = 25.35 cm³ = 0.02535 dm³.

c(NaOH) = n/V = 2.5084×10⁻³ / 0.02535 = **0.09896 mol/dm³**.

**(b) Assay of HCl in a sample.** 1.0000 g sample dissolved and
titrated with the standardized NaOH: titre 18.62 cm³.

n(HCl) = 0.09896 × 0.01862 = 1.8433×10⁻³ mol;
m(HCl) = n·M = 1.8433×10⁻³ × 36.461 = 0.06721 g;
w(HCl) = 0.06721/1.0000 = **6.72 %** (mass fraction).

**(c) Titration curve, strong acid–strong base.** 25.00 cm³ of
0.1000 mol/dm³ HCl titrated with 0.1000 mol/dm³ NaOH;
V_eq = 25.00 cm³. Before the equivalence point the excess strong acid
sets pH = −log[H⁺]; after it, excess OH⁻ sets pOH (pH = 14.00 − pOH at
25 °C); at V_eq, pH = 7.00 (neglecting activity corrections, valid at
I ≲ 0.01 mol/dm³):

| V(NaOH) / cm³ | excess | [H⁺] or [OH⁻] / mol·dm⁻³ | pH |
|---|---|---|---|
| 0 | — | 0.100 | 1.00 |
| 12.50 | H⁺, 1.25 mmol in 37.50 cm³ | 0.0333 | 1.48 |
| 24.00 | H⁺, 0.100 mmol in 49.00 cm³ | 2.04×10⁻³ | 2.69 |
| 24.90 | H⁺, 0.0100 mmol in 49.90 cm³ | 2.00×10⁻⁴ | 3.70 |
| 25.00 | equivalence | ~10⁻⁷ | 7.00 |
| 25.10 | OH⁻, 0.0100 mmol in 50.10 cm³ | 2.00×10⁻⁴ | 10.30 |
| 26.00 | OH⁻, 0.100 mmol in 51.00 cm³ | 1.96×10⁻³ | 11.29 |
| 30.00 | OH⁻, 0.500 mmol in 55.00 cm³ | 9.09×10⁻³ | 11.96 |

The pH jumps from 3.70 to 10.30 over ±0.4 % of V_eq — a ~6.6-unit
vertical step. Both common indicators (methyl orange 3.1–4.4,
phenolphthalein 8.2–10.0) change colour inside this jump, so indicator
error is well under 0.1 % for a 0.1 mol/dm³ titration. Diluting the
titrand ten-fold shrinks the jump roughly proportionally; concentrated
titrants give sharper endpoints — one reason pharmacopeial assays use
~0.1–1 mol/dm³ titrants.

**(d) Weak acid–strong base (acetic acid).** 0.100 mol/dm³ HOAc
(Ka = 1.8×10⁻⁵ at 25 °C) titrated with 0.100 mol/dm³ NaOH:

- Initial pH: [H⁺] ≈ √(Ka·c) = √(1.8×10⁻⁶) = 1.34×10⁻³ mol/dm³ →
  pH ≈ 2.87.
- Half-equivalence point: pH = pKa = **4.74** (buffer region).
- Equivalence point: solution is ~0.050 mol/dm³ NaOAc (equal volumes
  diluted twofold); Kb = Kw/Ka = 5.6×10⁻¹⁰, so
  [OH⁻] = √(Kb·c) = √(2.8×10⁻¹¹) = 5.3×10⁻⁶ mol/dm³ → pOH 5.28 →
  **pH ≈ 8.72** — phenolphthalein (transition ~8.2–10.0) is suitable;
  methyl orange is not.

The jump for this weak–strong pair is smaller than for strong–strong
(~pH 5 to ~10 over ±0.4 % V_eq), which is why weaker acids (Ka <
10⁻⁵) increasingly demand potentiometric endpoints or non-aqueous
media (§6.3).

**(e) Back-titration of a carbonate sample.** A 0.5000 g limestone
sample is dissolved in excess standard HCl; the leftover acid is
titrated with 0.1000 mol/dm³ NaOH: sample titre 22.40 cm³; a blank
(no sample) requires 45.00 cm³ for the same HCl charge.

HCl consumed by sample = (45.00 − 22.40)×0.1000 = 2.260×10⁻³ mol;
CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O gives n(CaCO₃) = 1.130×10⁻³ mol;
m = n·M = 1.130×10⁻³ × 100.09 = 0.11310 g;
w(CaCO₃) = 0.11310/0.5000 = **22.6 %**.

The blank corrects for the acid consumed by dissolution side reactions
and indicator offset — always run blanks for back-titrations.

**(f) Serial dilution with dilution factors.** A sample is diluted
1.000 g → 100.0 cm³ (stock, 10.00 mg/cm³); 10.00 cm³ of stock →
250.0 cm³ (f_dilution = 25.0 relative to stock); an aliquot of the
final solution measures c = 0.400 mg/cm³ of analyte by instrument.

c_sample = 0.400 mg/cm³ × (250.0/10.00) × (100.0 cm³ / 1.000 g)
= 0.400 × 25.0 × 100.0 = 1000 mg/g = **0.100 %** mass fraction.

Every volumetric step contributes its own relative uncertainty — with
two dilutions the budget roughly doubles the glassware terms of a
single-step prep (see D025 §10 for how these combine).

## 7. Qualitative analysis

### 7.1 Classical (wet) qualitative analysis

Cations are separated into groups by selective precipitation:

- Group I: Ag⁺, Pb²⁺, Hg₂²⁺ precipitated as chlorides (HCl).
- Group II: acid-insoluble sulfides (Cu²⁺, Cd²⁺, Hg²⁺, Bi³⁺, As³⁺/As⁵⁺,
  Sb³⁺/Sb⁵⁺, Sn²⁺/Sn⁴⁺) in acidic H₂S.
- Group III: base-insoluble sulfides/hydroxides (Al³⁺, Fe³⁺, Cr³⁺, Ni²⁺,
  Co²⁺, Mn²⁺, Zn²⁺) in basic H₂S / NH₄OH.
- Group IV/V: remaining cations (Mg²⁺, Na⁺, K⁺, Ca²⁺, Ba²⁺, NH₄⁺) in
  solution.

Each precipitate is dissolved and confirmed by specific tests:
precipitate colour and solubility, flame tests (Na⁺ yellow ~589 nm,
K⁺ lilac, Ca²⁺ brick-red, Sr²⁺ red, Ba²⁺ green — wavelengths
approximate, consult flame-emission tables), complex formation colours
(Ni²⁺ dimethylglyoxime red precipitate, Fe³⁺ thiocyanate blood-red —
all colour descriptions qualitative and reagent-specific).

Anions are tested for carbonate (effervescence with acid, CO₂
precipitated as BaCO₃), sulfate (BaSO₄ precipitate, insoluble in acid),
chloride (AgCl, soluble in NH₃), bromide/iodide (AgBr/AgI solubilities
and chlorine displacement: Cl₂ + 2 Br⁻ → 2 Cl⁻ + Br₂, etc.),
nitrate (brown ring test with FeSO₄/H₂SO₄ — a named qualitative test),
phosphate (ammonium molybdate yellow precipitate), sulfide
(lead acetate blackening; H₂S odour), and acetate (smell after acid
plus oxidant — safety caveats apply, see D093).

### 7.2 Instrumental qualitative analysis

Modern qualitative ID relies on instrumental fingerprints: mass spectra,
IR/Raman spectra, NMR, XRD patterns, UV-Vis spectra, retention times
coupled to spectra. See D022 for these techniques; qualitative
confirmation normally requires ≥ 2 orthogonal techniques or spectral
library matching with defined criteria.

### 7.3 Choosing a titration method — comparison

| Titration class | Endpoint detection | Typical accuracy* | Relative speed | Principal interferents / caveats |
|---|---|---|---|---|
| Strong acid–strong base | Indicator, potentiometric, conductometric | ±0.1–0.3 % | Fast (minutes) | CO₂ absorption, weak acids/bases, coloured/turbid samples |
| Weak acid–strong base (and reverse) | Indicator (limited choice) or potentiometric | ±0.2–0.5 % | Fast | Requires sufficient Ka/Kb and concentration for a usable jump |
| Weak–weak | Potentiometric / non-aqueous indicator | ±0.5–2 % | Moderate | Often needs non-aqueous solvent or derivative method |
| Permanganometry (MnO₄⁻) | Self-indicating | ±0.1–0.3 % | Moderate | Cl⁻ oxidized in strong acid; organic matter consumes titrant |
| Dichrometry (Cr₂O₇²⁻) | Diphenylamine / ferroin | ±0.1–0.3 % | Moderate | Cr(VI) toxicity; chloride needs masking/removal |
| Iodometry / iodimetry | Starch (added near endpoint) | ±0.2–0.5 % | Moderate | Air oxidation of I⁻; light-sensitive reagents; volatile I₂ |
| Complexometric (EDTA) | Metallochromic indicator (EBT etc.) | ±0.2–0.5 % | Fast–moderate | Al³⁺, Fe³⁺, heavy metals need masking; pH control critical |
| Argentometric (Ag⁺) | Mohr / Volhard / Fajans | ±0.2–0.5 % | Moderate | Other halides, SCN⁻; suspension clarity for adsorption indicators |
| Karl Fischer | Biamperometric / potentiometric | ±1–2 % rel. at low water | Fast (coulometric) | Reducing/oxidizing agents; some aldehydes/ketones side-react |
| Conductometric / potentiometric endpoint | κ break or E jump | ±0.1–0.5 % | Fast | Non-specific; needs adequate conductivity jump |

*Typical ranges for well-executed titrations — method- and
matrix-dependent values, not regulatory limits; see D025 for formal
validation criteria. Selection logic: a titration is preferred when the
reaction is quantitative, fast at room temperature, has a sharp
detectable endpoint, and the analyte concentration is within the
burette-readable range; otherwise an instrumental method (D022/D023)
is chosen.

## 8. Gravimetric analysis

Gravimetry measures the mass of a pure compound containing the analyte
(or of the analyte itself) after precipitation, volatilization, or
electrolysis.

- **Precipitation gravimetry**: precipitate the analyte (or a
gravimetric form), filter, wash to remove co-precipitated impurities,
  dry or ignite to constant mass, weigh. The gravimetric factor
  GF = M(form weighed) / M(analyte contained) converts mass of weighed
  form to mass of analyte. Requirements: precipitate must be pure
  (low solubility, Ksp small), filterable, and convertible to a
  defined composition on drying/ignition.
- **Volatilization gravimetry**: thermogravimetry (mass vs. temperature,
  see D022) and direct methods such as water by loss on drying
  (105 °C to constant mass) or carbonate by CO₂ evolution.
- **Electrogravimetry**: constant-potential or constant-current
  electrodeposition of metals (Cu, Ni, Co, Zn historically); see D023.
- **Coulometry** (absolute method): mass = M·Q/(nF) where Q = ∫i dt is
the total charge in coulombs, M the molar mass in g/mol, n electrons
per formula unit, F = 96485.33212 C/mol — see D023.

Gravimetry is slow but remains a reference method where highest accuracy
is required and where the gravimetric factor is favorable (large M
ratio, e.g., determination of sulfate as BaSO₄).

**Worked example — sulfate precipitated as BaSO₄.** A 2.0000 g sample
is dissolved and precipitated with BaCl₂ in dilute HCl (keeps BaCO₃ and
BaSO₃ soluble); the precipitate is filtered, washed, dried, and ignited
to constant mass: m(BaSO₄) = 0.4532 g.

Molar masses (verify current IUPAC values): M(BaSO₄) = 137.327 +
32.06 + 4(15.999) = 233.39 g/mol; M(SO₄²⁻) = 32.06 + 63.996 = 96.06
g/mol. Gravimetric factor:

GF = M(BaSO₄)/M(SO₄) = 233.39/96.06 = **2.430**.

m(SO₄²⁻) = m(weighed form)·GF = 0.4532 × 2.430 = 1.101 g;
w(SO₄²⁻) = 1.101/2.0000 = **55.1 %** (mass fraction in the sample).

The ~2.4 gravimetric factor amplifies the weighing error relative to
the analyte mass — a reason gravimetry suits major/minor components,
not trace levels (trace work uses ICP-MS/IC, D022/D024). Required
controls: reagent blank (precipitate from reagents alone), replicate
precipitations for precision, ignition to constant mass (±0.0002 g
typical balance readability), and confirmation that BaSO₄ remains
pure on ignition (it is thermally stable to well above analysis
temperatures — verify decomposition claims against thermodynamic data
before relying on ignition losses).

## 9. Masking, separation, and preconcentration

Because real samples contain interferents, analytical chemistry uses:

- **Masking** — complexing an interferent so it no longer reacts
  (e.g., CN⁻ masking of many metals in EDTA titrations).
- **Demasking** — selective release of a masked ion.
- **Extraction** — liquid–liquid distribution (distribution ratio D,
  §5) with organic solvents; used in solvent extraction, ion-pair
  extraction, and as the basis of chromatography (D024).
- **Precipitation/separation** — gravimetric or group separations.
- **Solid-phase extraction (SPE)** — analyte retained on a sorbent
  (silica, C18, ion-exchange, molecular-imprint resins), interferents
  washed through, analyte eluted with small solvent volume. Concentrates
  dilute analytes and removes matrix.
- **Digestion/dissolution** — acids (HCl, HNO₃, H₂SO₄, HF for silicates
  under controlled conditions, aqua regia for noble metals), fusion
  (Na₂CO₃, Na₂O₂, LiBO₂) for refractory oxides; microwave-assisted
  digestion is standard practice. Safety: see D093; HF requires
  specialized handling and is covered by authoritative safety sources,
  not this treatise.
- **Derivatization** — chemical modification to make analytes
  amenable to a technique (e.g., silylation for GC of polar compounds,
  ion-pair reagents for ion chromatography) — introduces a measured
  stoichiometric factor that must be included in the calculation.

**Worked example — masking selectivity via conditional constants.**
In an EDTA titration of Ca²⁺ in the presence of Zn²⁺, selectivity is
governed by the ratio of conditional formation constants at the working
pH. Illustrative values (verify against stability-constant tables):
log K_f(Ca–EDTA) ≈ 10.7, log K_f(Zn–EDTA) ≈ 16.5 (conditional values
at pH 10 are both reduced by similar α_Y(H) factors, so the ~6.5 log-
unit gap largely survives). Because Zn²⁺ binds EDTA ~10⁶ times more
strongly, free EDTA added in substoichiometric amounts complexes Zn²⁺
preferentially — but in a *direct* Ca titration with Zn present, the
endpoint is masked. Practical solutions, in order of use: (i) adjust
pH so the interferent's conditional constant drops faster than the
analyte's (different pKa-dependence of side reactions); (ii) mask
with a ligand that binds the interferent but not the analyte — e.g.,
CN⁻ complexes Zn²⁺, Cd²⁺, Cu²⁺, Hg²⁺ strongly while leaving Ca²⁺/Mg²⁺
essentially free (CN⁻ is acutely toxic — D093; this is chemistry
knowledge, not a procedure); (iii) separate physically (D024) before
titrating. The general principle: **conditional constants at the
working pH, not thermodynamic constants, decide selectivity**.

## 10. Analytical applications and workflows

- **Assay/potency** — content of active substance in drug substance
  and drug product; pharmacopeial titrations and instrumental methods;
  see D034 and pharmacopeial compendia (USP, Ph. Eur., JP) as
  authoritative method sources.
- **Environmental monitoring** — trace metals by ICP-MS/AAS (D022),
  anions by ion chromatography (D024), VOCs by GC–MS (D024/D086),
  nutrients by automated flow analysis (segmented flow analyzers use
  Beer–Lambert colorimetry — see D022).
- **Clinical chemistry** — glucose oxidase amperometry, immunoassays,
  electrolytes by ISE (D023); see D035.
- **Industrial process control** — online titrators, process analyzers,
  PAT (process analytical technology) sensors; see D036.
- **Forensic and food analysis** — confirmatory identification
  protocols, contamination screening; see D077, D093.

## 11. Safety considerations

This treatise gives no operational detail for hazardous procedures.
General points (full treatment in D093): concentrated mineral acids
and bases cause severe burns; HF and other toxic reagents require
engineered controls and trained personnel; heavy-metal reagents
(Ag⁺, Hg²⁺, Pb²⁺, Cd²⁺, Cr(VI) compounds) are toxic and require waste
segregation; oxidizers (KMnO₄, K₂Cr₂O₇, concentrated HNO₃, peroxides)
react violently with organics; cyanide masking agents are acutely
toxic. Consult Safety Data Sheets and institutional EHS guidance for
all reagent handling.

## 12. Frontier research

- **Single-molecule and single-cell analysis** — pushing detection
  limits toward counting individual molecules (fluorescence,
  nanopore, single-molecule spectroelectrochemistry — the latter
  covered in D023/D050 frontier notes).
- **Microfluidic lab-on-a-chip** — integrated separation + detection;
  see D097/D099.
- **In situ and operando methods** — analytical measurements under
  realistic process conditions.
- **AI-driven method development and autonomous labs** — see D099.
- **Ambient ionization mass spectrometry** — direct analysis without
  sample prep; see D086.

## 13. Cross-disciplinary connections

- D004/D005: equilibrium thermodynamics underpin conditional
  constants and pH control.
- D022: instrumental methods extend every classical principle into
  trace and structural analysis.
- D023: electroanalytical chemistry is the electrical implementation
  of redox and ion equilibria.
- D024: separation science supplies the cleanup/concentration step
  used by nearly all trace analysis.
- D025: metrology supplies the formal framework (traceability,
  uncertainty) that makes analytical numbers comparable across labs.

## 14. Key equations summary

| Equation | Form | Units | Notes |
|---|---|---|---|
| pH (ideal) | pH = −log₁₀ c(H⁺) | dimensionless | c in mol/dm³, I→0 |
| Nernst (298.15 K) | E = E° − (0.05916/n) log₁₀ Q | V | E°, Q dimensionless |
| Ionic strength | I = ½ Σ cᵢ zᵢ² | mol/dm³ | cᵢ mol/dm³ |
| Titrant amount | n = c·V·ν | mol | c mol/dm³, V dm³ |
| Gravimetric factor | w = m_weighed·GF / m_sample | g/g | GF = M_weighed/M_analyte |
| Coulometry | m = M·Q/(nF) | g | Q in C, F = 96485.33212 C/mol |
| Standard error | s_x̄ = s/√n | units of x | n replicates |
| Debye–Hückel | log₁₀ γ = −Az²√I/(1+Bå√I) | dimensionless | I ≲ 0.01 mol/dm³; A ≈ 0.509 (unverified—check source) |

## 15. Glossary

- **Analytical signal**: measured quantity proportional to analyte
  amount/concentration.
- **Burette**: graduated glass tube for precise titrant delivery.
- **Conditional constant**: equilibrium constant valid only under
  specified medium conditions (pH, ionic strength, ligand excess).
- **Endpoint**: experimentally observed titration signal change.
- **Equivalence point**: stoichiometric completion of titration.
- **Gravimetric factor**: molar-mass ratio converting weighed form
  mass to analyte mass.
- **Indicator**: species whose colour/fluorescence changes near the
  equivalence point.
- **Masking**: complexation of an interferent to suppress its
  reaction.
- **Primary standard**: highest-purity reference material for
  standardizing titrants.
- **Titre/titer**: amount of analyte per unit titrant volume or mass.
- **Titration**: quantitative reaction with measured reagent volume.

## 16. Bibliography (core sources; verify editions before citing)

- Skoog, D. A.; West, D. M.; Holler, F. J.; Crouch, S. R. *Fundamentals
  of Analytical Chemistry*, 9th ed., Cengage, 2014. (textbook —
  verify edition/page numbers before citing specific claims)
- Harris, D. C. *Quantitative Chemical Analysis*, 10th ed., W. H.
  Freeman, 2019.
- Skoog, D. A.; Holler, F. J.; Crouch, S. R. *Principles of
  Instrumental Analysis*, 7th ed., Cengage, 2018.
- Christian, G. D. *Analytical Chemistry*, 7th ed., Wiley, 2003.
- Kellner, R.; Mermet, J.-M.; Otto, M.; Valcárcel, M.; Widmer, H. M.
  (eds.) *Analytical Chemistry*, 2nd ed., Wiley-VCH, 2004.
- IUPAC Compendium of Analytical Nomenclature (the "Orange Book"),
  3rd ed., Blackwell, 1998.
- Pharmacopeial titrimetric monographs: USP, European Pharmacopoeia
  (Ph. Eur.), Japanese Pharmacopoeia — method-specific requirements
  are authoritative and version-specific.
