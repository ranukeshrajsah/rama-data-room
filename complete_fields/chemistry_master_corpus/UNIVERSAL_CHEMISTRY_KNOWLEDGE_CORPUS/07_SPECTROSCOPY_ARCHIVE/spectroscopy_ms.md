---
title: "Spectroscopy Archive — Mass Spectrometry (MS)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/07_SPECTROSCOPY_ARCHIVE/spectroscopy_ms.md
document_type: document
last_reviewed: 2026-11-24
---
# Spectroscopy Archive — Mass Spectrometry (MS)

- Archive: 07_SPECTROSCOPY_ARCHIVE
- File: `spectroscopy_ms.md`
- Technique ID prefix: `SPEC-` (reference-spectra records)
- Agent: Y
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Cross-references: D010 (Spectroscopy and Molecular Spectrometry), D086 (Mass Spectrometry), D088 (IR/Raman/UV-Vis), D021 (General Analytical Chemistry), D047 (Cheminformatics)

---

## 1. Scope and scientific principle

Mass spectrometry measures the mass-to-charge ratio (m/z) of ions. The core
pipeline: (1) introduce/analyte ionization, (2) mass analysis, (3) detection.
The measurable quantity is the mass of an ion (essentially the sum of atomic
masses of its constituent atoms minus the electron mass) divided by its
charge state z: `m/z`.

The mass of a neutral atom is dominated by nucleons: `m ≈ A·u` where u is the
atomic mass constant; electron mass contributes negligibly (5.49×10⁻⁴ u per
electron). Mass defect and binding energy are tiny (<0.1%), so MS measures
atomic mass numbers essentially exactly; high-resolution MS resolves masses
to ~1 mDa, distinguishing CH₄ vs O (15.995 vs 16.031 Da) — the basis of
formula determination from accurate mass.

Key ionization mechanisms:

- **EI (electron ionization)**: 70 eV electrons; hard ionization, extensive
  fragmentation; produces radical cations M⁺•; reproducible spectra usable as
  library fingerprints.
- **ESI (electrospray ionization)**: analyte in solution sprayed through a
  high field; droplets evaporate leaving multiply charged ions [M+nH]ⁿ⁺;
  soft ionization; preserves noncovalent complexes.
- **MALDI**: laser desorption from matrix (e.g., α-cyano-4-hydroxycinnamic
  acid); soft ionization of large biomolecules, peptides, polymers.
- **CI/APCI**: chemical ionization (reagent gas plasma) and atmospheric
  pressure chemical ionization; softer than EI, more robust than ESI for
  small molecules.
- **DESI, LA-ESI, nano-ESI, DESI variants**: ambient/ambient-like ionization
  for surfaces and imaging (DESI-MS imaging, MALDI imaging).
- **ICP-MS**: plasma ionization for elemental analysis (trace metals,
  isotope ratios); inorganic focus.

Mass analyzers:

| Analyzer | Principle | Resolution (m/Δm) | Mass range | Notes |
|---|---|---|---|---|
| Quadrupole (Q) | RF/DC field selects stable m/z trajectory | unit (~1,000) | to ~4,000 m/z typical | scanning or SIM; cheap, robust |
| Ion trap (IT) | ions trapped in RF field, sequential ejection | unit | to ~4,000+ | MSⁿ capability; low-res |
| TOF (time-of-flight) | ions accelerated; flight time ∝ √(m/z) | ~10³–10⁴ (HR-TOF) | unlimited (pulsed) | fast, good for imaging/LC coupling |
| Orbitrap | electrostatic trap, image-current detection of axial oscillation frequency ∝ √(m/z) | up to ~250,000–500,000 | to ~10,000+ | high-res accurate mass; slower duty cycle |
| FT-ICR | ion cyclotron resonance in Penning trap | ~10⁵–10⁶ | to ~10⁶+ | highest resolution; ultra-high vacuum, superconducting magnet |
| Magnetic sector | momentum/charge selection in B field | ~10⁴–10⁵ | to ~10,000 | classic high-res; large, expensive |

Typical tandem configurations: triple quadrupole (QqQ) for quantitation;
Q-TOF and Orbitrap for high-res MS/MS; LTQ-Orbitrap / Q-Exactive for
proteomics.

## 2. Physical interaction

- Ionization requires energy input: EI 70 eV exceeds bond dissociation
  energies (~3–10 eV) → fragmentation; soft techniques use <10 eV effective.
- Mass separation: electric/magnetic fields and/or time-of-flight; Lorentz
  force `F = qvB`, cyclotron frequency `ω_c = qB/m`, orbital radius
  `r = mv/qB`.
- Detection: electron multiplier, channeltron, MCP, or image-current
  detection (Orbitrap/FT-ICR) — no mass separation needed for the latter.

## 3. Instrumentation

| Component | Function |
|---|---|
| Inlet/ion source | direct probe, LC/GC coupling, nano-ESI emitter, MALDI plate, DESI sprayer, LA-ICP interface |
| Vacuum system | differential pumping (ESI ~10⁻⁵–10⁻⁶ mbar source; analyzer ~10⁻⁶–10⁻⁸ mbar); MALDI/TOF needs <10⁻⁷ mbar |
| Mass analyzer | as table above |
| Detector | electron multiplier (SEM), MCP, Daly, image current |
| Data system | peak picking, deisotoping, MS/MS deconvolution, library search |

Key operational parameters: capillary/skimmer voltages, cone voltage
(fragmentation control in ESI), collision energy (CID/HCD), resolution
settings, scan rate.

## 4. Sample preparation

- GC-MS: volatile/semi-volatile analytes derivatized (silylation, acylation)
  if needed; split/splitless injection; carrier gas.
- LC-MS/LC-ESI-MS: reversed-phase C18 standard; volatile buffers
  (ammonium formate/acetate, <10 mM) preferred; nonvolatile salts (NaCl,
  phosphate) suppress ionization — desalt beforehand.
- Direct infusion / flow injection for screening.
- MALDI: mix analyte with matrix (1:1000–10000 ratio), spot on target,
  dry; suitable for peptides, polymers, intact proteins.
- Solid samples: LA-ICP-MS, LA-ESI-MS, DESI-MS for surfaces (no prep);
  extraction for bulk analysis.
- Isotope labeling (¹³C, ¹⁵N, D) for flux/quantitation — see metabolomics.

## 5. Measurement

- **Scan modes**: full scan (m/z survey), SIM/MRM/SRM (selected ions for
  quantitation — best sensitivity), MS/MS (precursor isolation →
  fragmentation → product spectrum).
- **Fragmentation**: CID (collision-induced dissociation, low/high-energy),
  HCD (higher-energy C-trap dissociation, Orbitrap), ETD/ECD (electron
  transfer/capture — preserves labile PTMs on peptides), UVPD, ISD.
- **Resolution**: unit resolution quadrupole; ~15,000–500,000 for Orbitrap;
  accurate mass to <5 ppm with internal calibration.
- **Dynamic range**: modern instruments cover ~4–6 orders of magnitude.
- **Duty cycle**: QqQ fastest for quantitation; Orbitrap slower for
  full-scan high-res.

## 6. Data representation

- Mass spectrum: signal intensity vs. m/z.
- MS/MS spectrum: product-ion spectrum of a selected precursor.
- Chromatogram (LC-MS): extracted ion chromatogram (XIC) for a given m/z.
- Isotope envelope: characteristic pattern of M, M+1, M+2 … used to infer
  elemental composition and charge state.
- Libraries: EI 70 eV spectra (NIST/EPA/NIH MS library, Wiley) for GC-MS
  ID; MS/MS libraries for LC-MS/MS.

## 7. Peak interpretation

### Isotope patterns (nominal rules)

- **Nitrogen rule**: for neutral molecules with C,H,N,O,S,X, even nominal
  mass → even number of N; odd mass → odd number of N (for EI M⁺•).
  For ESI [M+H]⁺ the parity flips.
- **Chlorine**: ³⁵Cl : ³⁷Cl ≈ 3 : 1 → M+2 peak ≈ 33% of M for one Cl;
  for n Cl, binomial (e.g., 2 Cl → M:M+2:M+4 ≈ 9:6:1).
- **Bromine**: ⁷⁹Br : ⁸¹Br ≈ 1 : 1 → M+2 ≈ M for one Br; 2 Br →
  M:M+2:M+4 ≈ 1:2:1.
- **¹³C**: M+1 ≈ 1.1% per carbon (natural abundance ¹³C = 1.07%).
- **Sulfur**: ³⁴S ≈ 4.4% → M+2 contribution.
- **Charge state**: isotope spacing Δm/z = 1/z — used to determine z for
  multiply charged species (ESI proteins, native MS).

### Common fragmentations (EI)

- α-cleavage next to heteroatoms; McLafferty rearrangement for carbonyls
  with γ-H (transfer of γ-H to carbonyl O, cleavage of α–β bond);
  retro-Diels–Alder for cyclohexenes; benzylic cleavage; loss of small
  neutral molecules (H₂O 18, CO 28, CO₂ 44, CH₃ 15, NH₃ 17, HF 20,
  SO₂ 64, etc.).
- The "even-electron rule": odd-electron ions fragment preferentially to
  even-electron ions.
- High-resolution accurate mass: measure m/z to <5 ppm → molecular formula
  candidate via DBE (double bond equivalents) + nitrogen rule.

### Key numerical references

- Electron mass: 0.000548579909 u (5.48579909065×10⁻⁴ u) — matters for
  high-resolution mass defect.
- Proton mass: 1.007276 u; mass of H atom 1.007825 u; mass of protonated
  molecule [M+H]⁺ uses proton mass.
- ¹H⁺ adduct: +1.007276 Da; Na⁺ adduct: +22.989218 Da; K⁺: +38.963158 Da;
  NH₄⁺: +18.033823 Da.
- Common neutral losses: H₂O −18.010565, CO −27.994915, CO₂ −43.989829,
  NH₃ −17.026549, SO₃ −79.956815, HF −20.006228.
- Resolution definition: R = m/Δm (10% valley definition for sectors;
  FWHM for TOF/Orbitrap).
- ppm mass accuracy: Δm/m × 10⁶; Orbitrap <3 ppm routine with internal
  calibrant (e.g., fluorinated phosphazene or ultramark).

## 8. Calibration and quantification

- **Mass calibration**: external (known calibrant mix) or internal
  (co-infused reference, e.g., HP-0921 / phosphazene for ESI; PFTBA for EI);
  required for accurate-mass work.
- **Quantitation**: external standard curve, internal standard (isotope-
  labeled or structural analog), or standard addition; MRM/SRM on triple
  quadrupole is the quantitative gold standard (LLOQ ~pg/mL for many
  analytes).
- **Ion suppression**: matrix effects in ESI/LC-MS quantified by post-
  extraction spike; use isotope-labeled internal standards.
- **Recovery**: absolute vs. relative (vs. internal standard) quantitation.
- **Linearity**: typically 3–4 orders of magnitude for QqQ MRM.

## 9. Resolution and sensitivity

- Mass resolution: unit (quadrupole) to >250,000 (Orbitrap) to >1,000,000
  (FT-ICR); needed to separate isobars (e.g., C₂H₄O vs N₂ vs CO at nominal
  mass 44 — need >10,000 resolution).
- Sensitivity: attomole–femtomole for targeted MRM; low-fg possible with
  nano-ESI/MALDI for peptides; single-cell proteomics routine.
- Scan speed vs. resolution trade-off; duty cycle limits low-abundance
  detection in full scan.
- Detection limits depend strongly on ionization efficiency — ESI response
  varies >10⁴-fold between analytes; no universal response factor.

## 10. Limitations

- MS alone rarely gives complete structure — needs chromatography,
  standards, or orthogonal data (NMR, IR).
- Ionization discrimination: non-ionizable/poorly ionizing compounds
  (some lipids, sugars without derivatization, polymers) are missed or
  under-detected.
- In-source fragmentation and adduct heterogeneity complicate spectra.
- Isomers are isobaric — MS cannot distinguish without MS/MS or standards.
- Quantitation requires matrix-matched standards; ion suppression.
- High-resolution instruments cost, maintenance (magnet cryogens,
  vacuum), and complexity.
- Cannot observe neutral molecules directly — all information is via ions.

## 11. Artifacts and pitfalls

- Solvent clusters, alkali adducts ([M+Na]⁺, [M+K]⁺), solvent adducts
  ([M+MeOH+H]⁺), in-source fragments mistaken for molecular ions.
- Carryover between injections; ghost peaks; column bleed (phthalates,
  plasticizers — watch m/z 149 phthalate, 207 bisphenol A).
- Isotope envelope misassignment — verify charge state before formula
  assignment.
- "Feature" inflation in metabolomics/lipidomics from adducts, isotopologues,
  and in-source fragments — need strict grouping rules.
- MALDI sweet-spot inhomogeneity; matrix clusters in low-mass region.
- GC-MS: derivatization artifacts, pyrolysis of thermally labile compounds.

## 12. Applications

- Proteomics/metabolomics: bottom-up peptide ID (MS/MS + database search),
  lipidomics, metabolite profiling, isotope tracing.
- Pharmaceutical analysis: impurity profiling, bioanalysis (PK/PD),
  counterfeit drug screening.
- Environmental: pesticide/vOC screening (GC-MS), PFAS analysis (LC-MS/MS).
- Forensics: drugs, explosives (explosive residue via GC-MS, DESI-MS),
  arson accelerants.
- Geochemistry/cosmochemistry: isotope ratios (HR-IRMS, MC-ICP-MS).
- Materials: polymer end-group analysis (MALDI), additives screening.
- Clinical: newborn screening (tandem MS), therapeutic drug monitoring,
  newborn metabolic disorders.
- Food safety: pesticide/veterinary residue multi-residue methods.

## 13. Reference spectra records (SPEC- ids)

### SPEC-000201 — Water molecular ion region (MS reference)
- m/z 18 (H₂O⁺•), 17 (OH⁺), 19 (H₃O⁺); EI spectrum dominated by m/z 18.
- Status: well-established. Source: NIST/EPA/NIH EI library.

### SPEC-000202 — Methane, EI 70 eV
- m/z 16 (CH₄⁺•, base), 15 (CH₃⁺), 17 (CH₅⁺ minor).
- Status: well-established. Source: NIST WebBook/EI library.

### SPEC-000203 — Benzene, EI 70 eV
- m/z 78 (M⁺•, base), 77 (C₆H₅⁺), 52, 51, 50.
- Status: well-established. Source: NIST/EPA/NIH library.

### SPEC-000204 — Caffeine, EI 70 eV
- m/z 194 (M⁺•), 109 (base, C₅H₅N₂O⁺? — verify; commonly cited base peak 109),
  82, 67, 55, 42.
- Status: well-established as library spectrum; exact base-peak assignment
  should be verified against NIST before reuse. Source: NIST library.
  (Marked for verification — do not cite m/z 109 fragment identity without
  checking.)

### SPEC-000205 — Glucose, EI/CI or LC-MS
- EI of underivatized glucose weak; TMS-derivatized glucose EI shows
  characteristic fragments m/z 73, 204, 217, 319 (per TMS groups).
- LC-ESI-MS: [M+H]⁺ m/z 181, [M+Na]⁺ 203; MS/MS m/z 163, 145, 127, 113.
- Status: well-established pattern. Source: metabolomics references
  (e.g., HMDB entries for glucose).

### SPEC-000206 — Tetrapeptide MRFA (methionyl-arginyl-phenylalanyl-alanine)
- Standard ESI-MS/MS phosphopeptide-like calibration; [M+H]⁺ m/z 524;
  b/y ion series well documented.
- Status: well-established calibration standard for MS/MS. Source: standard
  proteomics references.

### SPEC-000207 — Phosphazene (HN₃P₃N₃) calibrant cluster, ESI
- [M+H]⁺ series: m/z 222.1, 372.0, 521.9, 671.9, 821.8, 971.7 … (spaced
  ~149.96 Da); used as internal mass calibrant for Orbitrap/FT-ICR.
- Status: well-established. Source: Thermo calibrant documentation.

### SPEC-000208 — Insulin chain B (peptide), ESI intact mass
- [M+H]⁺ ~m/z 3429.9 (average), monoisotopic [M+H]⁺ 3429.77 (oxidized form
  +58 Da for disulfide; reduced ~3486). Values depend on oxidation state —
  verify per lot. Commonly used intact-protein calibration.
- Status: values depend on oxidation state — marked for verification.
  Source: standard intact-MS references; confirm with current standard
  certificate before quantitative use.

## 14. Cross-technique notes

- LC-MS/MS is the dominant targeted quantitative technique in bioanalysis
  and metabolomics.
- GC-MS remains standard for volatiles, pesticides, forensics (NIST EI
  library matching).
- MALDI imaging (MSI) gives spatial metabolite maps at ~10–50 µm
  resolution — complements IR/Raman imaging (see D090).
- Ion mobility spectrometry (IMS) adds a collision-cross-section dimension
  separating isomers — FAIMS, TIMS, drift-tube IMS.
- Native MS preserves noncovalent assemblies — used for protein complexes,
  virus-like particles.

## 15. Major equations and glossary

Equations: `m/z = m/z` (definition); cyclotron `ω_c = qB/m`;
`r = mv/(qB)`; resolution `R = m/Δm`; isotope spacing `Δm/z = 1/z`;
accurate mass ppm `Δm/m × 10⁶`; DBE `= (2C + 2 + N − H − X)/2`.

Glossary: m/z, adduct, isotope envelope, MRM/SRM/SIM, CID/HCD/ETD,
DBE, accurate mass, mass defect, ion suppression, matrix effect,
charge state, precursor ion, product ion, neutral loss, base peak,
molecular ion, even-electron rule, nitrogen rule.

## 16. Bibliography (core sources)

- de Hoffmann, E.; Stroobant, V. *Mass Spectrometry: Principles and
  Applications*, 3rd ed., Wiley, 2007.
- Gross, J. H. *Mass Spectrometry: A Textbook*, 2nd ed., Springer, 2011.
- Silverstein, R. M.; Webster, F. X.; Kimler, D. J. *Spectrometric
  Identification of Organic Compounds*, 7th ed., Wiley, 2014.
- NIST Chemistry WebBook / NIST/EPA/NIH Mass Spectral Library (EI 70 eV).
- IUPAC mass-spectrometry terminology (standard definitions).
- HMDB (Human Metabolome Database) for metabolite MS/MS reference spectra.
- March, R. E.; Todd, J. F. J. *Practical Aspects of Trapped Ion Mass
  Spectrometry*, 5 vols., Wiley.
