---
title: "AUDIT — Integration Verification (Universal Chemistry Knowledge Corpus)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/20_QUALITY_AUDITS_AND_VERSION_LOGS/AUDIT_INTEGRATION.md
document_type: meta
last_reviewed: 2026-11-24
---
# AUDIT — Integration Verification (Universal Chemistry Knowledge Corpus)

- Date: 2026-11-24
- Auditor: integration-verification agent
- Scope: `18_CHEMICAL_KNOWLEDGE_GRAPH/` validation, node `file_ref` resolution,
  corpus-wide terminology/ID-scheme sweep, index creation, corpus stats.

## 1. Knowledge-graph validation

`build_graph.py` run against `nodes.tsv` + `edges.tsv`:

```
343 nodes, 370 edges checked (1 node file(s), 1 edge file(s))
OK (0 warning(s))
```

- No duplicate node ids, no dangling edge endpoints, all `rel_type`,
  `evidence_status`, and `domain_ref` values conform to GRAPH_README/CONVENTIONS.
- Seed graph composition: 100 DOMAIN, 118 ELM, 45 CMP, 21 RXN, 12 THEORY,
  11 PROP, 9 INST, 8 METHOD, 4 each of PROC/CAT/EQN, 3 MECH, 2 FORM,
  1 SPEC, 1 SAFE.







## 2. file_ref resolution (nodes.tsv updated)

287 node `file_ref` values were updated; all now point at real corpus files.

- **DOMAIN nodes (100):** refs like `01_DEPARTMENT_TREATISES/D003 (planned)`
  resolved to the actual treatise filenames, e.g.
  `D003_theoretical_mathematical_chemistry.md`. All 100 `D001`–`D100` files
  exist.
- **ELM nodes (118):** directory-level `(planned)` refs resolved to the correct
  batch file by atomic-number range (`elements_001_012.md` …
  `elements_105_118.md`).
- **Archive nodes:** CMP/RXN/MECH/FORM/EQN/PROP/SPEC/INST/METHOD/SAFE nodes
  resolved to their specific record files via record-header/table-row id scan
  (e.g. `CMP-000001` → `compounds_inorganic_a.md`,
  `RXN-000081` → `reactions_biochem_industrial.md`,
  `SPEC-000001` → `spectroscopy_ir.md`,
  `PROP-000012+` table rows → `constants_*.md`).
- **EQN seed nodes (4):** pointed at the formulas archive files that actually
  cover each equation (ideal gas → `formulas_gas_thermo.md`, Arrhenius →
  `formulas_equilibrium_kinetics.md`, Nernst → `formulas_electrochem_quantum.md`,
  Beer–Lambert → `formulas_analytical_transport.md`).

### Remaining `(planned)` / `-` refs (legitimate — no record file exists yet)

- `PROC-000001`–`000004` → `13_INDUSTRIAL_AND_MATERIALS_ARCHIVE/ (planned)`
  (directory exists but is empty; process records not yet authored).
- `PROP-000001`–`000011` → `08_CONSTANTS_AND_PROPERTIES/ (planned)` — these are
  the reserved generic-property seeds; `constants_atomic_molecular.md` header
  explicitly reserves PROP-000001..000011 for them. Real records start at
  PROP-000012.
- `THEORY-000001`–`000012`, `CAT-000001`–`000004` → `-` (seed-only node types,
  no dedicated archive files).

## 3. Terminology / identifier-scheme sweep

### Fixed during this audit

- **ENV- prefix (non-conforming):** the environmental archive used `ENV-000001`
  … `ENV-000016`, a prefix not in CONVENTIONS.md and absent from the graph
  vocabulary. Renamed to `DATA-000001`…`DATA-000016` (nearest conforming type:
  dataset/knowledge record) in
  `14_ENVIRONMENTAL_CHEMISTRY/env_cycles_pollutants.md` and
  `env_transport_fate_remediation.md`; section headers (`## 8/7. ENV records`)
  and archive-id notes updated. No inbound references to ENV- ids existed
  anywhere else in the corpus.

### Issues found — flagged, not fixed

- **File-local equation/reaction labels:** ~10 treatise files number their
  internal equation tables with short, non-unique labels — `EQN-1`…`EQN-10`,
  `EQN-M01`–`M04`, `EQN-AI01`–`AI03`, `EQN-D043-01`…, `RXN-1`…`RXN-8` — e.g.
  `D066`, `D067`, `D068`, `D069`, `D070`, `D076`, `D077`, `D078`, `D079`,
  `D080`, `D008`, `D043`, `D096`, `D099`. These collide across files and with
  the global `EQN-NNNNNN`/`RXN-NNNNNN` namespace if ever promoted to graph
  nodes. They are consistent *within* each file; recommended fix is a
  per-domain prefix (e.g. `D079-RXN-1`) or explicit "local label" marking.
  Left unchanged to avoid breaking intra-file cross-references.
- **`CMP-O###` compound ids:** organic/bio archive uses `CMP-O001`–`CMP-O175`
  (letter inside serial) to avoid collision with the `CMP-000001` inorganic
  range. Documented in PROGRESS_REGISTER; deviates from the strict
  `<PREFIX>-<6 digits>` pattern but is internally consistent. No graph nodes
  use CMP-O ids yet.
- **Element record format split:** `elements_001_012`–`elements_049_056`
  (agent U1) use `- **F01 Identifier:**` field-label records; `elements_057_068`
  onward (agent U2) use `| 1 ELM_ID |` table records. Both encode the 40-field
  schema; cosmetic inconsistency only.
- **`significance` vs `import` terminology:** no schema-level conflict.
  `significance` (31 hits) is used as ordinary prose/field content (e.g.
  element field 34 "Environmental_behavior"); `import`/`importance` hits are
  ordinary English (trade, physics usage). No action needed.
- Other `XXX-NNN` tokens matching the id shape (MIL-101, NU-1100, ARV-471,
  BMS-986019, IAEA-300, PSMA-617, COVID-19, LK-99, RS-232, MOF-74, …) are
  chemical/material/literature names, not corpus ids — verified by context.
- `12_BIOCHEMISTRY_ARCHIVE/`, `11_COMPUTATIONAL_CHEMISTRY/`,
  `16_HISTORY_AND_DISCOVERIES/` directories exist but are empty (biochem,
  comp-chem, and history content currently lives inside treatises D031–D035,
  D046–D050, D091 and archive files).

## 4. Index created

`19_GLOSSARIES_AND_INDEXES/MASTER_INDEX.md` — generated programmatically;
lists all 160 corpus files with word counts, unique record-id counts, and a
one-line description taken from each file's first heading. (The index file
itself and `20_QUALITY_AUDITS_AND_VERSION_LOGS/` outputs are excluded from
their own listing.)

## 5. Corpus statistics

- **160 files, ~553,835 words total.**
- 1,331 unique record identifiers found corpus-wide (headers/table rows).
- Largest directories by words: `01_DEPARTMENT_TREATISES` 285,946 (100 files);
  `03_COMPOUND_ARCHIVE` 75,335; `02_ELEMENT_ARCHIVE` 61,093;
  `04_REACTION_ARCHIVE` 33,076.
- **10 largest files:**

| Words | Records | File |
|---:|---:|---|
| 26,668 | 142 | `03_COMPOUND_ARCHIVE/compounds_inorganic_b.md` |
| 20,042 | 99 | `03_COMPOUND_ARCHIVE/compounds_organic_bio_a.md` |
| 14,799 | 76 | `03_COMPOUND_ARCHIVE/compounds_organic_bio_b.md` |
| 13,567 | 71 | `03_COMPOUND_ARCHIVE/compounds_inorganic_a.md` |
| 13,395 | 44 | `04_REACTION_ARCHIVE/reactions_organic.md` |
| 10,008 | 36 | `04_REACTION_ARCHIVE/reactions_inorganic.md` |
| 9,673 | 30 | `04_REACTION_ARCHIVE/reactions_biochem_industrial.md` |
| 7,084 | 12 | `02_ELEMENT_ARCHIVE/elements_081_092.md` |
| 7,008 | 14 | `02_ELEMENT_ARCHIVE/elements_105_118.md` |
| 6,493 | 12 | `02_ELEMENT_ARCHIVE/elements_093_104.md` |

## 6. Changes made by this audit

- `18_CHEMICAL_KNOWLEDGE_GRAPH/nodes.tsv` — 287 `file_ref` values updated to
  real paths; 4 EQN refs pointed at covering formulas files; validator re-run
  OK.
- `14_ENVIRONMENTAL_CHEMISTRY/env_cycles_pollutants.md`,
  `env_transport_fate_remediation.md` — `ENV-` record ids renamed to
  conforming `DATA-` prefix (16 records).
- `19_GLOSSARIES_AND_INDEXES/MASTER_INDEX.md` — created.
- `00_MASTER_CONTROL/PROGRESS_REGISTER.md` — audit-log line appended.
