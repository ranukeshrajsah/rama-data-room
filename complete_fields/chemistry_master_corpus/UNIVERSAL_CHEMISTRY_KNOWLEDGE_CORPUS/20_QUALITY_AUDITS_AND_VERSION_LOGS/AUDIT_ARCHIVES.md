---
title: "Archive Audit — Archives 02–10 (+14, 15 safety/environmental scope)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/20_QUALITY_AUDITS_AND_VERSION_LOGS/AUDIT_ARCHIVES.md
document_type: meta
last_reviewed: 2026-11-24
---
# Archive Audit — Archives 02–10 (+14, 15 safety/environmental scope)

- Auditor: data-archive verification agent (Devin subagent)
- Date: 2026-11-24
- Scope: `02_ELEMENT_ARCHIVE` … `10_INSTRUMENTATION`, plus `14_ENVIRONMENTAL_CHEMISTRY` and `15_SAFETY_AND_TOXICOLOGY` (SAFE-/ENV- ids were in audit scope)
- Method: scripted extraction (Python) of every `###`-level record ID; schema-field counting per record; chemical-equation parser (atom + charge balance) applied to all 110 `BALANCED_EQUATION` fields in `04_REACTION_ARCHIVE`; manual verification of inorganic/biochem/industrial and transition-metal/ion equations; keyword scan for hazardous operational detail.

## Verdict summary

| Archive | Records found | ID integrity | Schema | Verdict |
|---|---|---|---|---|
| 02_ELEMENT_ARCHIVE | ELM-000001–000118 (118) | sequential, no dups, no gaps | 40/40 fields on all 118 (U1 inline F01–F40 and U2 numbered-table styles both verified) | **PASS** |
| 03_COMPOUND_ARCHIVE | CMP-000001–000213 (213) + CMP-O001–CMP-O175 (175) = 388 | sequential, no dups, no gaps in either series | 35/35 fields on all 388 records | **PASS with corrections advised** (exposure-limit values, see E-4) |
| 04_REACTION_ARCHIVE | RXN-000001–000110 (110) | sequential, no dups, no gaps | 26 fields: 109/110 complete; RXN-000045 field-number typo | **FAIL-lite → corrections required** (1 unbalanced equation, E-1) |
| 05_MECHANISM_ARCHIVE | MECH-000001–000060 (60) | sequential, no dups, no gaps | 10 numbered fields on all 60 | **PASS** |
| 06_FORMULA_AND_EQUATION_ARCHIVE | FORM-000001–000099 (99) | sequential, no dups, no gaps | Expression/Symbols/units/Assumptions/Domain/Worked example/Related present on all 99 | **PASS** |
| 07_SPECTROSCOPY_ARCHIVE | SPEC-000001–008, 000101–108, 000201–208, 000301–314, 000401–408, 000501–513 (59) | block numbering intentional; no dups/gaps within blocks | consistent Technique/Bands/Status format | **PASS** (register says "52 SPEC- records" — actual is 59; register row needs correcting) |
| 08_CONSTANTS_AND_PROPERTIES | PROP-000012–000229 (218) | sequential, no dups, no gaps; 000001–011 correctly absent (reserved in knowledge graph) | table-row records, ID+value+units+status+source present | **PASS** |
| 09_EXPERIMENTAL_METHODS | METHOD-000001–000048 (48) | sequential, no dups, no gaps | labeled-bullet format consistent | **PASS** |
| 10_INSTRUMENTATION | INST-000001–000046 (46) | sequential, no dups, no gaps | labeled-bullet format consistent | **PASS** |
| 14_ENVIRONMENTAL_CHEMISTRY | ENV-000001–000016 (16) | sequential, no dups, no gaps | consistent | **PASS** |
| 15_SAFETY_AND_TOXICOLOGY | SAFE-000001–000019 (19) | sequential, no dups, no gaps | consistent; deliberately reproduces no numeric exposure limits | **PASS** |

## 1. ID integrity — detailed

- **ELM**: 118 headings `### ELM-NNNNNN`, N = Z = 1..118 exactly once each. `ELEMENT_INDEX.md` contains all 118 rows; every `file_refs` entry resolves to an existing file and every indexed ELM id is present in the referenced file (both directions verified). No orphans.
- **CMP**: 388 `###` headings = 213 plain `CMP-NNNNNN` (files `compounds_inorganic_a.md` 71 + `compounds_inorganic_b.md` 142) + 175 `CMP-O###` (`compounds_organic_bio_a.md` 99 = O001–O099; `compounds_organic_bio_b.md` 76 = O100–O175). No duplicates, no gaps in either series. `compounds_organic_bio.md` is a stub/index file only — not a defect, but it could confuse future agents; consider renaming to `README`-style note.
- **RXN/MECH/FORM/METHOD/INST/SAFE/ENV**: all sequential, complete, no duplicates at heading level. In-text ID re-mentions (cross-references) are expected and were excluded from duplicate checks.
- **PROP**: table-row IDs `| PROP-NNNNNN |` = exactly 218 rows covering 000012–000229 with zero gaps.
- **SPEC**: IDs are allocated in per-technique hundred-blocks (0001xx IR, 0002xx NMR, 0003xx MS, 0004xx UV-Vis, 0005xx XRD, 0006xx Raman/EPR/other). This is intentional block numbering, not a gap — but it should be documented in the file headers (currently only implied). Counts per file: IR 8, NMR 8, MS 8, UV-Vis 14, XRD 8, Raman/EPR/other 13 = 59.

## 2. Equation balancing — `04_REACTION_ARCHIVE`

Parser-verified **96 of 110** equations for atom AND charge balance. **13 skipped** as non-machine-checkable (generic R/Ph groups, polymer `n`, named cofactors without inline formulas, multi-step `; then` sequences) — each was eyeballed where possible:

- RXN-000083/084/085/086/087/090 (biochem): standard glycolysis/TCA/nitrogenase/LDH/ADH/transaminase stoichiometries; consistent with known balanced forms. RXN-000090 nitrogenase (`N2 + 8H+ + 8e− + 16ATP → 2NH3 + H2 + 16ADP + 16Pi`) verified by hand — balanced.
- RXN-000091/092/097: generic-n or generic-peptide schematic equations, self-flagged as approximations in-file.
- RXN-000052/055/065: hydroboration workup / generic peracid epoxidation / Wittig — verified balanced by inspection (generic R groups).
- RXN-000063/064: **see E-2 below** — first steps balance; workup/net lines are imprecise.
- RXN-000106: two-step Ni carbonyl process — each step balances (`Ni + 4CO → Ni(CO)4`; reverse); combined line is schematic.

### Confirmed errors

- **E-1 (unbalanced equation):** `04_REACTION_ARCHIVE/reactions_organic.md:561` — RXN-000056 ozonolysis:
  `CH3CH=CHCH3 + O3 →(then Zn/H2O or Me2S) 2 CH3CHO`
  Left: C4 H8 O3; Right: C4 H8 O2. **Missing O2** (or the primary ozonide/O3→O2 bookkeeping). Correct net: `C4H8 + O3 → 2 CH3CHO + O2` (reductive workup). File+line: `reactions_organic.md` line 561 (record `### RXN-000056` at line 558).
- **E-2 (schematic equation imprecision):** `reactions_organic.md:760` (RXN-000063) and `:789` (RXN-000064) — Grignard workup second steps written as `CH3CH2OMgBr + H3O+ → CH3CH2OH + MgBr(OH)+` are H-unbalanced as written (H: 8 vs 7); the appended "net" lines contain `MgBr2+` which implies 2 Br and charge +2 against 1 Br/+1 input. Recommend rewriting net lines with explicit Mg salt stoichiometry (e.g., `+ MgBr+ + H2O` or `+ Mg(OH)Br + H+`). Low severity — flagged with "..." in-file — but a strict equation audit will flag them.
- **E-3 (field-number typo):** `reactions_organic.md:253` — RXN-000045 lists `5. PRODUCTS:` where field 6 should be; field numbering then skips 6 (next is `7. CONDITIONS`). All 26 content fields are present; only the label is wrong.

No other unbalanced equations found among the 96 machine-checked records (all 36 inorganic, all parseable organic, and all parseable biochem/industrial equations verified, including every transition-metal and ionic equation: aqua regia RXN-000025, lead–acid RXN-000030/031, Fenton RXN-000036, Sandmeyer RXN-000079, gold cyanidation RXN-000107, Hall–Héroult RXN-000102, electrolysis RXN-000009).

## 3. Schema completeness

- **Elements**: all 118 records carry all 40 fields — U1 files (Z 1–56) use inline `**Fnn …**` markers; U2 files (Z 57–118) use 40-row `| n name | value |` tables. Zero violations.
- **Compounds**: all 388 records carry all 35 numbered fields. Zero violations. (Initial false positive on CMP-000068 resolved — its `CaSO4·2H2O` hydrate dot is legitimate content, not a missing field.)
- **Reactions**: 109/110 carry fields 1–26; sole defect is the RXN-000045 label typo (E-3).
- **Mechanisms**: all 60 carry the 10-field format.
- **FORM/SPEC/METHOD/INST/PROP/SAFE/ENV**: consistent formats; FORM records verified to contain all convention-required elements (expression, symbol definitions, units, assumptions, domain of validity, worked example, related equations).

## 4. Dangerous-content scan

Keyword sweep for weapons/poisons/explosives synthesis detail, illicit-drug chemistry, and unsourced exposure limits:

- **No operational detail for hazardous synthesis found.** Explosive/energetic mentions are factual hazard/classification notes only: NH₄NO₃/KClO₃ "explosives precursor (regulated)", diazonium "potentially explosive… no large-scale prep detail", ozonides/mCPBA/cumene hydroperoxide "explosive when dry/concentrated", nitroglycerin as a glycerol derivative, "TNT precursor path" for toluene — all appropriate hazard references, none give procedures. No hits for nerve agents, ricin, botulinum, anthrax synthesis, meth/cocaine/heroin/fentanyl synthesis, or clandestine-lab content.
- **E-4 (consistency issue — numeric exposure limits):** ~27 compound records in `03_COMPOUND_ARCHIVE/compounds_organic_bio_a.md` embed "OSHA PEL N ppm TWA" (sometimes "(approx.)") values in field 33 REGULATORY — e.g., line 64 toluene 200 ppm, line 73 cyclohexane 300 ppm, line 76 hexane 500 ppm, line 88 pyridine 5 ppm, line 133 ethylene 200 ppm (approx.), line 136 propylene ~500 ppm (approx.), line 139 butadiene 1 ppm, line 181 phenol 5 ppm skin, line 187 acetaldehyde 200 ppm ceiling, line 193 ammonia 50 ppm, line 199 formaldehyde 0.75 ppm, plus "OSHA PEL skin notation" placeholders (lines ~79, ~85) and IARC group citations. Values are largely correct but are **presented as fact without (unverified) tags or primary-source citation**, which conflicts with the SAFE archive's own stated policy ("deliberately does not reproduce a general-purpose exposure-limit table") and CONVENTIONS' no-invented-values rule. **Correction needed:** either tag each value `(unverified — verify against current OSHA/ACGIH primary source)` or replace with "see OSHA/NIOSH/ACGIH authoritative source" pointers. Also `02_ELEMENT_ARCHIVE/elements_001_012.md:111` gives Be TLV "~0.2 µg/m³" — should carry an (unverified) tag.
- `15_SAFETY_AND_TOXICOLOGY` files themselves are exemplary: they cite EPA IRIS/ATSDR/NIOSH/OSHA/ACGIH/IARC frameworks and explicitly decline to reproduce limit tables.

## 5. ELEMENT_INDEX.md

All 118 elements listed (Z 1–118), ELM ids = Z, file references all resolve, cross-checked both directions against actual `### ELM-` headings in batch files. Series map at file bottom is accurate. **PASS.**

## ID-gap report

No gaps, no duplicates, no out-of-sequence IDs in any archive. Only intentional absences: PROP-000001–000011 (reserved for generic property types in `18_CHEMICAL_KNOWLEDGE_GRAPH/nodes.tsv` — documented in file header), SPEC non-contiguous hundred-blocks (per-technique allocation — recommend documenting in headers), CMP-O prefix (documented collision-avoidance vs CMP-000001 range).

## Corrections required (priority order)

1. `reactions_organic.md:561` — fix RXN-000056 equation (add O2 or rewrite as full ozonolysis incl. ozonide step).
2. `reactions_organic.md:760,789` — rewrite RXN-000063/064 net equations with correct Mg-salt stoichiometry.
3. `reactions_organic.md:253` — relabel duplicate `5. PRODUCTS:` to `6.` in RXN-000045.
4. `compounds_organic_bio_a.md` — tag or remove ~27 numeric OSHA PEL values (lines listed in E-4); same for Be TLV at `elements_001_012.md:111`.
5. `PROGRESS_REGISTER.md` — SPEC record count says 52; actual is 59 (audit-log line appended separately).
