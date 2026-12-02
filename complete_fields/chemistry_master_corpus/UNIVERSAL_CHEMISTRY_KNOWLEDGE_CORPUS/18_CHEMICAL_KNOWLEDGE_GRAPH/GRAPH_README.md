---
title: "18 — Chemical Knowledge Graph"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/18_CHEMICAL_KNOWLEDGE_GRAPH/GRAPH_README.md
document_type: document
last_reviewed: 2026-11-30
---
# 18 — Chemical Knowledge Graph

Skeleton of the typed knowledge graph for the Universal Chemistry Knowledge
Corpus. This directory holds the graph's node and edge tables plus a
validator that later agents use to merge contributed fragments.

Files:

- `nodes.tsv` — one row per node: `id`, `type`, `label`, `domain_ref`,
  `file_ref`, `status`
- `edges.tsv` — one row per directed edge: `src_id`, `rel_type`, `dst_id`,
  `evidence_status`, `domain_ref`
- `build_graph.py` — TSV consistency validator / fragment merger (see below)

Tab-separated, UTF-8, header row required, no quoting. Labels may contain
spaces and Unicode (e.g. `–`, `₂` avoided in favour of ASCII formulas such as
`H2SO4`). Keep labels short; put detail in the referenced archive file.







## Identifier scheme

Every id is `<PREFIX>-<NNNNNN>` with a zero-padded 6-digit serial, matching
`00_MASTER_CONTROL/CONVENTIONS.md`. Element ids are special: the serial **is
the atomic number** (`ELM-000001` = H … `ELM-000118` = Og), so element ids are
stable and self-describing.

| Prefix | Node type | Meaning |
|--------|-----------|---------|
| `ELM-` | element | one of the 118 chemical elements (serial = Z) |
| `ISO-` | isotope | a specific nuclide of an element |
| `MOL-` | molecule | discrete molecular species (reserved) |
| `CMP-` | compound | compounds incl. ionic/extended solids and molecular species used as reactants/products |
| `STR-` | structure | crystal structure, coordination geometry, conformer |
| `FG-` | functional group | e.g. hydroxyl, carbonyl, carboxyl |
| `BOND-` | bond | bond type/instance records (reserved) |
| `RXN-` | reaction | a balanced chemical equation / stoichiometric transformation |
| `MECH-` | mechanism | elementary-step or named mechanism network |
| `CAT-` | catalyst | catalyst material/species |
| `SOLV-` | solvent | solvent records (reserved) |
| `PROP-` | property | measurable/defined property (density, pKa, …) |
| `SPEC-` | spectrum | spectrum/peak assignment records |
| `EQN-` | equation | named governing equation (ideal gas, Nernst, …) |
| `FORM-` | formula | chemical formula or mathematical expression record |
| `INST-` | instrument | instrument/hardware record |
| `METHOD-` | method | experimental or computational procedure |
| `THEORY-` | theory | named theory/model (VSEPR, MO theory, …) |
| `PROC-` | process | industrial/lab process built from reactions + methods |
| `SAFE-` | safety record | hazard/safety dossier entry |
| `PAPER-` | paper | literature reference |
| `DATA-` | dataset | dataset/table reference |
| `DISC-` | discovery | historical discovery record (16_HISTORY_AND_DISCOVERIES/) |
| `ENZ-` | enzyme | enzyme record (12_BIOCHEMISTRY_ARCHIVE/) |
| `PATH-` | pathway | metabolic/pathway record (12_BIOCHEMISTRY_ARCHIVE/) |
| `D001`–`D100` | DOMAIN | treatise domain node; id is the domain id itself (no prefix) |

`THEME` is accepted as an alias for `DOMAIN` for fragments that prefer it;
the canonical type is `DOMAIN`.

Reserved extension ranges (fragment-contributed stub nodes):
`CMP-000900`–`CMP-000999` is reserved for minimal species stubs created by
the reaction/mechanism archive graph pass (`nodes_frag_rxn_mech.tsv`, agent
G-B) for reactant/product species that had no existing node. These are
`status=draft` placeholders pending full compound records; do not allocate
this range for other purposes.

## Node columns

| Column | Content |
|--------|---------|
| `id` | identifier per scheme above |
| `type` | one of the types in the table |
| `label` | short human-readable label, e.g. `Water (H2O)` |
| `domain_ref` | primary treatise domain `D001`–`D100` (may be `-` if none) |
| `file_ref` | corpus path that will hold the full record (planned ok, suffix `(planned)`), `-` if none |
| `status` | `seed` for skeleton rows; later `draft`/`verified`/`deprecated` |

## Edge columns

| Column | Content |
|--------|---------|
| `src_id` | source node id (must exist in `nodes.tsv` or a merged fragment) |
| `rel_type` | relationship type from the vocabulary below |
| `dst_id` | target node id |
| `evidence_status` | `established` (well-known fact) or `unverified` (mapping/assignment pending domain authoring) |
| `domain_ref` | treatise domain `D001`–`D100` governing this edge, or `-` |

## Relationship vocabulary

| rel_type | Direction | Meaning |
|----------|-----------|---------|
| `CONTAINS` | CMP → ELM | compound is composed of element |
| `COMPOSED_OF` | node → node | general composition (reserved) |
| `REACTS_WITH` | CMP → CMP | species react (qualitative) |
| `CONSUMES` | RXN/PROC → node | species consumed (stoichiometric) |
| `PRODUCES` | RXN/PROC → node | species produced |
| `CATALYZED_BY` | RXN/PROC → CAT | catalyst used |
| `GOVERNED_BY` | RXN/MECH/EQN → THEORY/EQN/PROP | theoretical basis |
| `MECHANISM_OF` | MECH → RXN | mechanism belongs to reaction |
| `IMPLEMENTS` | PROC → RXN | industrial process realises reaction |
| `USES_METHOD` | PROC/METHOD → METHOD/INST | process uses procedure/instrument |
| `MEASURED_BY` | PROP/SPEC → INST/METHOD | property measured by instrument/method |
| `HAS_PROPERTY` | CMP/ELM/STR → PROP | entity exhibits property |
| `DESCRIBED_IN` | any → DOMAIN | primary treatise coverage |
| `APPLIES_TO` | THEORY/EQN/FORM → node | theory/equation applies to entity |
| `SUBCLASS_OF` | node → node | taxonomic/subtype link |
| `INSTANCE_OF` | node → node | specific instance of a class |
| `RELATED_TO` | any → any | weak associative link |
| `EVIDENCE_FOR` | PAPER/DATA → node | literature/dataset supports node |
| `VERIFIED_BY` | node → PAPER/DATA | node confirmed by source |

Agents may propose new rel_types; add them to this table in the same commit
and keep them snake_case verbs/prepositions.

## Evidence policy

Per CONVENTIONS.md scientific-integrity rules: edges encoding textbook-level
facts are `established`; edges that merely map a node to a treatise domain or
assign a mechanism/theory are `unverified` until the corresponding domain file
confirms them. Never invent constants, spectra, or references — link to
`PAPER-`/`DATA-`/`SPEC-` nodes instead of embedding values in the graph.

## build_graph.py

Usage:

```
python3 build_graph.py                 # validate nodes.tsv + edges.tsv
python3 build_graph.py frag_nodes.tsv frag_edges.tsv ...   # validate + merge-check fragments
```

Validation rules: unique node ids; known `type`; all edge endpoints resolve
to a node (seed or provided fragment); `rel_type` in vocabulary (unknown types
warn but do not fail, so new relations can be introduced); `evidence_status`
in {`established`,`unverified`}; `domain_ref` matches `D\d{3}` or `-`.

To contribute: drop fragment TSVs (same columns) in this directory or a
`fragments/` subfolder and run the script with their paths; on success the
coordinator concatenates fragments into the master TSVs.
