---
title: "Universal Chemistry Knowledge Corpus — Shared Conventions"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/00_MASTER_CONTROL/CONVENTIONS.md
document_type: document
last_reviewed: 2026-11-24
---
# Universal Chemistry Knowledge Corpus — Shared Conventions

All agents MUST follow these conventions so outputs integrate cleanly.

## Directory layout
Root: `north/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/`
- `00_MASTER_CONTROL/` — registry, progress register, conventions (this file's siblings)
- `01_DEPARTMENT_TREATISES/` — one markdown file per domain: `D01_...md` … `D100_...md`
- `02_ELEMENT_ARCHIVE/` — `elements_001_036.md` … (batched) + `ELEMENT_INDEX.md`
- `03_COMPOUND_ARCHIVE/` — `compounds_inorganic.md`, `compounds_organic.md`, …
- `04_REACTION_ARCHIVE/` — `reactions_<class>.md`
- `05_MECHANISM_ARCHIVE/` — `mechanisms_<class>.md`
- `06_FORMULA_AND_EQUATION_ARCHIVE/` — `formulas_<group>.md`
- `07_SPECTROSCOPY_ARCHIVE/` — `spectroscopy_<technique>.md`
- `08_CONSTANTS_AND_PROPERTIES/` — `constants_<group>.md`
- `09_EXPERIMENTAL_METHODS/`, `10_INSTRUMENTATION/`, `11_COMPUTATIONAL_CHEMISTRY/`,
  `12_BIOCHEMISTRY_ARCHIVE/`, `13_INDUSTRIAL_AND_MATERIALS_ARCHIVE/`,
  `14_ENVIRONMENTAL_CHEMISTRY/`, `15_SAFETY_AND_TOXICOLOGY/`,
  `16_HISTORY_AND_DISCOVERIES/`, `17_RESEARCH_BIBLIOGRAPHY/`,
  `18_CHEMICAL_KNOWLEDGE_GRAPH/` — `nodes.tsv` + `edges.tsv` + `GRAPH_README.md`
- `19_GLOSSARIES_AND_INDEXES/`, `20_QUALITY_AUDITS_AND_VERSION_LOGS/`







## Treatise file format
Every domain file MUST begin with a YAML-ish header block:

```
# D<NN> — <Domain Title>
- Domain ID: D<NN>
- Department: <I–XX name>
- Version: 0.1
- Created: 2026-11-24
- Authoring agent: <agent letter/name>
- Status: draft
- Cross-references: D<NN>, D<NN>, …
```

Then follow the universal treatise structure (definition/scope → history →
math → physics → atomic/molecular → structure/classification → laws →
thermodynamics → reactions/mechanisms → structure-property → experimental
methods → analytical methods → quantitative chemistry → advanced models →
applications → safety → frontier research → cross-disciplinary → synthesis/
glossary/bibliography). Adapt sections to the subject; do not pad. Omit
sections that genuinely do not apply, but record major equations, glossary
and bibliography at the end.

## Scientific integrity (mandatory)
- Never invent formulas, structures, constants, spectra, yields, DOIs, CAS
  numbers, or references. Mark uncertain values `(unverified)`.
- Distinguish established / strongly supported / computational / preliminary /
  speculative claims.
- Every balanced equation must balance for atoms AND charge.
- Prefer IUPAC nomenclature and current IUPAC recommendations.
- Safety: no operational detail for hazardous synthesis, weapons, poisons,
  explosives, or illicit chemistry. Reference authoritative sources only.

## Identifier scheme (knowledge graph)
`ELM-` element, `ISO-` isotope, `MOL-` molecule, `CMP-` compound,
`RXN-` reaction, `MECH-` mechanism, `PROP-` property, `SPEC-` spectrum,
`EQN-` equation, `FORM-` formula, `INST-` instrument, `METHOD-` method,
`THEORY-` theory, `PROC-` process, `SAFE-` safety record, `PAPER-` paper,
`DATA-` dataset, `DISC-` historical discovery record (corpus extension,
agent F4 — 16_HISTORY_AND_DISCOVERIES/), `ENZ-` enzyme record (corpus
extension, agent F3 — 12_BIOCHEMISTRY_ARCHIVE/), `PATH-` metabolic/pathway
record (corpus extension, agent F3 — 12_BIOCHEMISTRY_ARCHIVE/).
Zero-padded 6 digits. Treatise domains use `D001`–`D100`.

## Record formats
- Element records: the 40-field ELEMENT RECORD SCHEMA from the directive, as
  a markdown table or `###` sections per element, in batched files of ≤12
  elements each.
- Compound records: the 35-field COMPOUND RECORD SCHEMA, batched by class.
- Reaction records: the 26-field REACTION RECORD SCHEMA, batched by class.
- Formula records: FORM- id, name, expression (LaTeX), symbol definitions,
  units, assumptions, domain of validity, worked example, related equations.
- All numeric values must carry units, conditions, and a source/status note.

## Progress register
Update `00_MASTER_CONTROL/PROGRESS_REGISTER.md` by appending a row to the
domain table when you finish or hit a blocker. Do not rewrite other rows.
