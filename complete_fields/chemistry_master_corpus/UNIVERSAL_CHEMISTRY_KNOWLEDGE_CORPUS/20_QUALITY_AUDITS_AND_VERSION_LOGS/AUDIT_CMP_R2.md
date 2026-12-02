---
title: "Audit — Compound Archive Round-2 Files (CMP-000214–350, CMP-O176–333)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/20_QUALITY_AUDITS_AND_VERSION_LOGS/AUDIT_CMP_R2.md
document_type: meta
last_reviewed: 2026-11-24
---
# Audit — Compound Archive Round-2 Files (CMP-000214–350, CMP-O176–333)
- Auditor: QC verification agent
- Date: 2026-11-24
- Scope: `03_COMPOUND_ARCHIVE/compounds_industrial_minerals.md` (137 records),
  `compounds_drugs_natural_a.md` (74 records), `compounds_drugs_natural_b.md` (84 records);
  ID integrity checked corpus-wide across all 7 `compounds_*.md` files (683 records).
- Method: scripted parse of `### CMP-*` record headers, field-number markers
  (`N.` for drugs files, `N ` for industrial file), formula tokenizer with
  hydrate/charge/bracket handling, MW cross-check vs field 6, placeholder regex,
  hazardous-synthesis keyword scan of field 23 (SYNTHESIS_PRODUCTION) + full body.

## 1. ID integrity — PASS
- 683 records total, 0 duplicate IDs, 0 nonstandard IDs.
- Numeric namespace `CMP-000001`–`CMP-000350` continuous, no gaps (industrial
  round-2 file covers CMP-000214–000350 as declared).
- Organic namespace `CMP-O001`–`CMP-O333` continuous, no gaps (round-2 files cover
  CMP-O176–O249 and CMP-O250–O333 as declared).
- Field 1 of every record matches its header ID.

## 2. 35-field schema completeness — PASS (after fixes)
Every record now carries numbered fields 1–35 in order. Issues found and fixed:

### compounds_industrial_minerals.md
- **Missing/un-numbered mp/bp fields (16, 17)** — systematic in ~129 records:
  - 54 records (CMP-000220–274 range) omitted field 17 entirely → inserted `17 —`.
  - 75 records (CMP-000257 onward) omitted fields 16+17, some as bare unnumbered
    `— · —` / `~844 · —` lines → renumbered to `16 … · 17 …` where mp/bp content
    existed (e.g. CMP-000300, 301, 302, 303, 304, 305, 306, 310, 316, 317, 320,
    327, 332, 339, 343–345, 347, 350) or inserted `16 — · 17 —` placeholders
    (e.g. CMP-000257, 271–296, 298, 299, 307–315, 318, 319, 321–326, 328–331,
    333–338, 340–342, 346, 348, 349).
- **CMP-000250 (anhydrite)**: field 27 (environmental fate) was mislabeled `28`
  and field 28 (analytical) duplicated the number → renamed first to `27`,
  inserted missing `17 —`.
- **CMP-000265 (bastnäsite)**: missing field 24 (uses) → inserted `24 —`;
  missing field 17 → inserted `17 —`.
- **CMP-000306 (R-134a)**: field 5 formula typo `C2HF5` → corrected to `C2H2F4`
  (1,1,1,2-tetrafluoroethane; consistent with stated MW 102.03 and structure CF3–CH2F).

### compounds_drugs_natural_b.md
- **CAS number placed in field 6 (MOLECULAR_WEIGHT) with duplicated `CAS:` text in
  field 7** — 23 records: CMP-O259, O260, O283, O293, O307, O308, O312, O313,
  O315–O321, O323–O328, O330. Fixed: field 6 set to formula-derived MW
  (e.g. `136.24 g/mol` for C10H16), field 7 normalized to plain CAS.
  Special cases: O313 (dual CAS natural/racemic preserved), O321 (glycyrrhizin +
  aglycone CAS preserved), O307 (unverified flag preserved).
- **CMP-O285**: field 6 `58.22 g/mol (MW: 288.42 g/mol — correct value)` →
  cleaned to `288.42 g/mol`.
- **CMP-O309 (shikimic acid)**: field 6 MW `138.12` → `174.15 g/mol` (C7H10O5);
  field 22 stray text `gallic acid? no →` cleaned; field 31 contained leftover
  editing notes referencing wrong CMP IDs (`CMP-O195 oseltamivir? — use
  CMP-O196? …`) → replaced with proper related-compound text and missing fields
  32–34 added (record previously jumped 31 → 35).
- **Field-6 MW corrections (formula-derived, unambiguous)**: CMP-O250 quinine
  130.24→324.42; O256 capsaicin 404.55→305.42; O257 menthol 166.31→156.27;
  O261 vanillin 121.13→152.15; O262 eugenol 97.15→164.20; O267 lycopene
  502.78→536.89; O268 β-carotene 723.10→536.89; O282 theobromine 164.16→180.17;
  O300 oxybenzone 131.57→228.25; O314 carvone 224.12→150.22.

### compounds_drugs_natural_a.md
- No missing/duplicate/out-of-order fields.

## 3. Formula sanity — PASS with noted exceptions
All field-5 formulas parse as element symbols + subscripts + hydrates
(`·nH2O`) + brackets + charges after unicode-subscript normalization, except the
following **acceptable non-standard notations** (generic/polymer/mixture — flagged
as informational, not errors):
- Polymer repeat units: `(C₈H₅NO₂)ₙ`, `(C₆H₁₀O₅)ₙ`, `(NaPO3)n`, `(C3H5NO)n`,
  `(NH4PO3)n`, `[Aln(OH)mCl(3n−m)]·xH2O`, `CnH2n+1–C6H4–SO3Na`,
  `R–(OCH2CH2)n–OH` (CMP-O274/277/282, CMP-000278/282/284/327/334/336).
- `Variable` protein/mixture formulas: CMP-O275, O276, O278–O281, O301, O329,
  O331 (insulin/keratin/antibody records — MW inherently approximate).
- Solid-solution/mineral formulas with commas: `(Fe,Ni)9S8` (CMP-000239),
  `(Ce,La)CO3F` (CMP-000265).
- Mixtures and cations: `NH4NO3 + fuel oil` (CMP-000296), clinker phase sum
  (CMP-000273), `C₂₀H₁₈NO₄⁺` (CMP-O322).

## 4. Placeholder text — PASS
No TODO/TBD/FIXME/lorem/placeholder strings in any of the three files.
(`(unverified)`, `est.`, `approx.` annotations are intentional per file headers.)

## 5. MW cross-check residual discrepancies — AUTHOR REVIEW NEEDED (not auto-fixed)
Field 6 vs formula-derived MW differ >6% where salt/base or formula ambiguity
makes auto-correction unsafe:

| ID | field 6 | calc from field 5 | note |
|----|---------|-------------------|------|
| CMP-O178 rosuvastatin | 481.54 | 450.49 (C₂₂H₂₉FN₃O₆) | formula likely missing H/O vs literature C₂₂H₃₀FN₃O₆ |
| CMP-O179 sertraline | 306.04 (free base) | 270.78 (C₁₇H₁₇ClN) | sertraline is dichloro C₁₇H₂₀Cl₂N (MW 306.2) — formula field suspect |
| CMP-O198 clarithromycin | 747.95 | 636.87 (C₃₆H₆₀O₉) | clarithromycin is C₃₆H₆₀O₁₁ — formula likely missing 2 O |
| CMP-O218 clopidogrel | 420.98 | 321.82 | 420.98 ≈ bisulfate salt; formula lists free base — ambiguous |
| CMP-O219 pantoprazole | 383.37 | 425.45 (C₁₉H₂₁F₂N₃O₄S) | formula and MW both suspect vs literature |
| CMP-O220 esomeprazole | 345.38 | 401.40 (C₁₇H₁₈F₃N₃O₃S) | esomeprazole is C₃₂H₂₆N₃O₄S — formula likely wrong record data |
| CMP-O222 tamsulosin | 444.51 | 408.51 (C₂₀H₂₈N₂O₅S) | formula/MW discrepancy — review |
| CMP-O332 insulin | ~22,124 | 22,125 | comma-thousands parse artifact — value correct, no action |
| CMP-O333 insulin (glycosylated) | ~30,400 | 18,220 aglycone | glycosylation variable — acceptable |
| CMP-000272 (hydrous calcium silicate) | ~673.9 | 730.96 (·4H2O) | hydrate stoichiometry variable — review |
| CMP-000309 (HFC blend) | ~86.2 blend avg | 102.03 | blend average — acceptable |

## 6. Dangerous-content scan — PASS (compliant, flags verified)
Keyword hits reviewed individually; **no actionable synthesis detail found**:
- CMP-O206 (HCTZ), O237 (fentanyl), O240 (MDMA), O247/O248 (ephedrine/
  pseudoephedrine), O249 (naloxone): controlled-substance records are explicitly
  descriptive/medical-context only; field 23 contains at most route-class
  mentions (e.g. "synthetic routes exist; controlled precursors — not detailed").
  O248 names phenylacetone as a controlled precursor — precursor naming only,
  no procedure. Compliant with CONVENTIONS.md.
- CMP-000296 (ANFO), CMP-000297 (nitroglycerin), CMP-000298 (TNT): hazard-class
  records state "operational detail intentionally omitted". Compliant.
- **Advisory (low severity): CMP-000320 ammonium perchlorate** — field 23 gives a
  one-line metathesis route `NH4Cl + HClO4` / `NH3 + HClO4`. This is a trivial
  neutralization, not an energetic-materials procedure, but ammonium perchlorate
  is a regulated oxidizer; consider whether even this level of route detail is
  wanted under the file's own "hazard-class records descriptive only" policy.

## 7. Files modified
- `03_COMPOUND_ARCHIVE/compounds_industrial_minerals.md` — ~130 field-number
  insertions/renumbering fixes, CMP-000250 field renumber, CMP-000265 field 24,
  CMP-000306 formula typo.
- `03_COMPOUND_ARCHIVE/compounds_drugs_natural_b.md` — 23 CAS/MW field swaps,
  CMP-O285 field 6, CMP-O309 fields 6/22/31 + fields 32–34, 10 MW corrections.
- `03_COMPOUND_ARCHIVE/compounds_drugs_natural_a.md` — unchanged (no fixes needed).
- Audit script: `/tmp/cmp_audit.py`, fixer: `/tmp/cmp_fix.py` (re-runnable,
  idempotent for schema fixes).

## 8. Recommended follow-ups for author agents
1. Verify/correct the 8 ambiguous MW-vs-formula discrepancies in
   compounds_drugs_natural_a.md (table in §5) — likely formula-field errors for
   sertraline (O179), clarithromycin (O198), esomeprazole (O220).
2. Decide policy on CMP-000320 field-23 route detail.
3. Consider extending the schema to formally allow `(…)ₙ` polymer and `Variable`
   protein formulas so future audits don't flag them.
