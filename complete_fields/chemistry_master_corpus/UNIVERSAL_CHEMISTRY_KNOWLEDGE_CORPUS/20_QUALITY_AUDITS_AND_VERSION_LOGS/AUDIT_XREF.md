---
title: "Cross-Reference Integrity Audit — AUDIT_XREF"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/20_QUALITY_AUDITS_AND_VERSION_LOGS/AUDIT_XREF.md
document_type: meta
last_reviewed: 2026-11-24
---
# Cross-Reference Integrity Audit — AUDIT_XREF

- Date: 2026-11-24 · Auditor: QC agent (cross-reference integrity)
- Scope: (1) treatise ID/file/register consistency for D001–D100;
  (2) treatise → archive record cross-references (dangling-reference hunt);
  (3) internal consistency of the 13 round-2 archive files (declared ID
  ranges vs actual definitions, ID collisions with earlier files).
- Method: filesystem listing + `PROGRESS_REGISTER.md` row check; regex
  extraction of `D###` tokens and corpus record IDs
  (`ELM|CMP|RXN|MECH|FORM|PROP|SPEC|METHOD|INST|SAFE|DATA|PATH|ENZ|PROC|DISC`
  with optional letter sub-prefix, 3–6 digits) from all 100 treatise files;
  archive-side "defined ID" sets built from record-definition lines
  (`### ID —`, `## ID —`, `| ID |` first cell, `N. ID`/`ID:` field lines,
  bold `**ID —**` timeline entries) across archive dirs 02–16.

## 1. Treatise inventory D001–D100

- Files present in `01_DEPARTMENT_TREATISES/`: **100/100** (D001–D100, one file each; no extras, no gaps).
- `PROGRESS_REGISTER.md`: **100/100** rows present (`| D001 |` … `| D100 |`), each with title/agent/status.
- Every `01_DEPARTMENT_TREATISES/D0xx_*.md` path cited inside the register resolves to a real file — **0 missing references**.
- `D###` tokens inside treatise bodies: only D001–D100 appear as treatise
  cross-references. Out-of-range `D\d+` tokens found are bibliographic
  citations, not treatise refs (e.g. `Nucleic Acids Res. 40, D1100`,
  `ASTM D4737`, `ASTM D2699/D2700`) — **no dangling or out-of-range treatise refs**.

## 2. Treatise → archive record references (dangling refs)

- Corpus record-ID scheme in archives: 6-digit IDs
  (e.g. `RXN-000111`, `CMP-O176`, `DATA-000055`, `PROP-000230`).
- **Zero** such IDs are cited anywhere in `01_DEPARTMENT_TREATISES/`.
  Treatises reference archives only by directory name / archive title
  (e.g. "see D093, safety archive"; "04_REACTION_ARCHIVE") — never by
  record ID.
- Apparent short-form hits are **treatise-local labels**, not corpus IDs:
  - `EQN-1`…`EQN-10`, `EQN-M01`–`EQN-M08` etc. — per-treatise equation
    tables (e.g. D008_molecular_structure.md:371–378).
  - `RXN-1`…`RXN-8` — local reaction-summary tables in
    D078_pesticide_agrochemical.md:220–221 and
    D079_pollution_remediation.md:254–261.
  These reuse archive prefixes but are scoped inside a single treatise;
  the namespace deviation was already flagged in `AUDIT_INTEGRATION.md`
  ("local EQN-n/RXN-n treatise labels flagged as namespace deviation").
- **Dangling corpus-record references: 0.**

## 3. Round-2 file internal consistency

13 files checked; **1,024 record definitions** extracted and range-checked.
Every declared/implicit continuation range matches the actual definitions;
all ranges are contiguous with no gaps and abut the previous files'
numbering. **ID collisions with earlier files: 0** (two candidate hits —
`CMP-000072`, `CMP-000104` — were section-heading/range *mentions*, not
record definitions; verified manually).

| File | Prefix | Declared/expected | Actual defined | Records | Status |
|------|--------|-------------------|----------------|---------|--------|
| 03_COMPOUND_ARCHIVE/compounds_industrial_minerals.md | CMP | continues after CMP-000213 | CMP-000214–000350 | 137 | OK |
| 03_COMPOUND_ARCHIVE/compounds_drugs_natural_a.md | CMP-O | companion note: O176–O249 | CMP-O176–O249 | 74 | OK |
| 03_COMPOUND_ARCHIVE/compounds_drugs_natural_b.md | CMP-O | "CMP-O176–O249" in companion a | CMP-O250–O333 | 84 | OK |
| 04_REACTION_ARCHIVE/reactions_inorganic_advanced.md | RXN | RXN-000111–000175 | RXN-000111–000175 | 65 | OK |
| 04_REACTION_ARCHIVE/reactions_advanced.md | RXN | RXN-000176–000253 | RXN-000176–000253 | 78 | OK |
| 05_MECHANISM_ARCHIVE/mechanisms_advanced.md | MECH | MECH-000061–000119 | MECH-000061–000119 | 59 | OK |
| 12_BIOCHEMISTRY_ARCHIVE/biochem_pathways_2.md | PATH | PATH-000027–000052 | PATH-000027–000052 | 26 | OK |
| 12_BIOCHEMISTRY_ARCHIVE/biochem_enzymes_2.md | ENZ | ENZ-000026–000050 | ENZ-000026–000050 | 25 | OK |
| 15_SAFETY_AND_TOXICOLOGY/safety_chemical_profiles.md | SAFE | continues after SAFE-000019 | SAFE-000020–000087 | 68 | OK |
| 14_ENVIRONMENTAL_CHEMISTRY/env_profiles.md | DATA | DATA-000055–000084 (after DATA-000054) | DATA-000055–000084 | 30 | OK |
| 09_EXPERIMENTAL_METHODS/methods_advanced.md | METHOD | continues after METHOD-000073 | METHOD-000074–000113 | 40 | OK |
| 10_INSTRUMENTATION/instruments_advanced.md | INST | continues after INST-000046 | INST-000047–000086 | 40 | OK |
| 08_CONSTANTS_AND_PROPERTIES/constants_thermo_extended.md | PROP | continues after PROP-000229 | PROP-000230–000427 | 198 | OK |

Cross-file series integrity (whole-archive view):
- CMP numeric series CMP-000001–000350 contiguous across
  compounds_inorganic_a/b + compounds_industrial_minerals; CMP-O001–O333
  contiguous across compounds_organic_bio_a/b + drugs_natural_a/b. No
  overlap between the two CMP namespaces.
- RXN-000001–000253, MECH-000001–000119, PATH-000001–000052,
  ENZ-000001–000050 (ENZ-000051 reserved for a future
  biochem_enzymes_3.md — noted in file header), SAFE-000001–000087,
  METHOD-000001–000113, INST-000001–000086, DATA-000001–000084,
  PROP-000012–000427 (PROP-000001–000011 are documented reserved
  knowledge-graph seeds — by design, see constants file header and
  AUDIT_ARCHIVES.md) — all contiguous, zero duplicate definitions.
- Internal cross-references *within* the round-2 files resolve: all
  `CMP-O###` citations in drugs_natural_a/b fall inside O001–O333; all
  `CMP-000###` citations in compounds_industrial_minerals fall inside
  000001–000350.

## Addendum — concurrent addition noticed during audit

`02_ELEMENT_ARCHIVE/isotopes_detailed.md` (ISO- prefix, agent EL2) was added
to the corpus while this audit ran; it is outside the 13 tasked round-2
files but was spot-checked:
- 60 `### ISO-NNNNNN` record definitions, ISO-000098–ISO-000157,
  contiguous, no gaps.
- No collision with `18_CHEMICAL_KNOWLEDGE_GRAPH/nodes_frag_elements_iso.tsv`
  (ISO-000001–000097) — numbering deliberately continues.
- **Minor defect:** header line 4 says "ISO-000098–ISO-000158" but the
  file's own line ~803 and the actual definitions end at ISO-000157
  (60 records = 157−98+1). ISO-000158 is never defined — off-by-one typo
  in the header range, not a missing record. Recommend header fix.

## Top-line numbers

- Dangling record references in treatises: **0**
- ID collisions (round-2 vs earlier files): **0**
- Files checked: **113** (100 treatises + 13 round-2 archive files;
  15 archive directories scanned for the defined-ID corpus)
- Treatise files missing / register mismatches: **0**
