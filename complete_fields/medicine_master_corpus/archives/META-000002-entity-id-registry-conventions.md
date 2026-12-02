---
title: "META-000002 — Entity ID Registry Conventions"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000002-entity-id-registry-conventions.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: Active
last_verified: 2026-11-25
cross_references: "MASTER_BLUEPRINT.md §3; META-000003 (cross-domain linking), META-000011 (archive schema), META-000013 (known issues)"
---
# META-000002 — Entity ID Registry Conventions

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** MASTER_BLUEPRINT.md §3; META-000003 (cross-domain linking), META-000011 (archive schema), META-000013 (known issues)

## 1. Purpose and scope

This record codifies the corpus's identifier system: how entity IDs are formed, assigned, serialized, and referenced across treatises, entity archives, and meta records. The governing rule is blueprint §3: identifiers are zero-padded six-digit serials, assigned sequentially within each corpus archive and never reused. This record adds operational detail — prefix registry, file-naming rules, serialization mechanics, and collision handling — needed to keep the system consistent at ~7.5-million-word scale.



## 2. Prefix registry

The blueprint §3 table defines the canonical prefixes. As of 2026-11-25 the in-use registry is:

| Prefix | Entity | Archive / location |
|--------|--------|--------------------|
| ANAT- | Anatomical structure | `anatomy/` |
| PHYS- | Physiological mechanism | `physiology/` |
| CELL- | Cell type | (reserved; treatise-level use) |
| GENE- | Gene | (reserved; treatise-level use) |
| PROT- | Protein | (reserved; treatise-level use) |
| PATH- | Pathological mechanism | (reserved; treatise-level use) |
| DISEASE- | Disease or disorder | `diseases/` |
| SYM- | Symptom | (reserved) |
| SIGN- | Clinical sign | (reserved) |
| TEST- | Diagnostic test | `diagnostics/` |
| BIO- | Biomarker | (reserved) |
| DRUG- | Medication | `pharmacology/` |
| THER- | Therapeutic intervention | (reserved) |
| PROC- | Medical procedure | (reserved) |
| GUIDE- | Clinical guideline | `guidelines/` |
| STUDY- | Scientific study | (reserved; treatise-level citations) |
| RESEARCH- | Research question | (reserved) |
| EV- | Evidence-methodology record | `evidence/` — *working convention, not in blueprint §3* |
| ORPH- | Orphan/rare disease record | `rare_diseases/` — *working convention defined at population time* |
| META- | Meta/organizational record | `archives/` — *working convention defined at population time* |

New prefixes require: (a) no collision with an existing prefix, (b) documentation in this record, (c) a `CORPUS_LOG.md` entry, and (d) a note in the relevant archive's schema record (META-000011).

## 3. Serial format and assignment

Serials are six digits, zero-padded, starting at 000001: `DISEASE-000001`, `EV-000020`, `META-000015`. Serials are assigned sequentially within each prefix family and are **never reused** — a retired or merged record keeps its ID, marked `Status: Superseded` or `Merged` with a pointer to the successor. Serial assignment is centralized per archive: the archive's governing agent (or the log entry that populates it) claims the next available serial before writing the file, and `CORPUS_LOG.md` records the range used.

## 4. File naming

Archive files follow `PREFIX-serial-slug.md`, e.g., `DISEASE-acute-myocardial-infarction.md`, `EV-000001-randomized-controlled-trials.md`, `GUIDE-000001-hypertension-acc-aha-2017.md`. Slugs are lowercase, hyphenated, and descriptive but need not be unique across prefixes. Within a prefix family, slug collisions are resolved by appending a distinguishing term, never by reusing a serial.

## 5. Reference syntax

Cross-references inside records and treatises use the bare ID (`DISEASE-000012`, `EV-000003`) plus, where helpful, the human-readable name. Treatise-level mentions of entities that lack record files are flagged as pending ("DISEASE- records pending for major entities" convention seen in `CORPUS_LOG.md`). Once a record exists, prose references should be upgraded to cite the ID in the record's cross-reference section.

## 6. Collision, merge, and deprecation policy

- **Duplicate entity:** two records describing the same entity merge into the older serial; the newer file is deleted and its content folded in; the log records the merge.
- **Umbrella records:** records covering a family (e.g., ORPH-000026 Charcot-Marie-Tooth umbrella) use one serial with member subtypes described inside; do not mint serials for every subtype unless each warrants a full record.
- **Split records:** if an umbrella later needs dedicated records, new serials are minted and the umbrella's `Status` becomes `Umbrella — see DISEASE-XXXXXX`.
- **Deprecated prefixes:** never delete a prefix's records; mark status and cross-link forward.

## 7. Usage examples

- A treatise discussing statin therapy cites `DRUG-0000NN` once a pharmacology record exists; until then it names the drug class and flags "DRUG- records pending."
- A disease record for asthma cites `DISEASE-0000NN` for the disease entity, `TEST-0000NN` for spirometry, and `GUIDE-000012` for GINA — three prefixes, three archives, one claim cluster.
- An evidence record never mints a STUDY- serial for the trials it describes; STUDY- is reserved for corpus-level study records, and EV- records describe *methodology*, not individual trials.
- A meta record (this file) uses META- serials; meta records may cite entity IDs but are never themselves cited as medical evidence.

Serial ranges are claimed per population batch: an agent populating an archive announces "GUIDE-000026–000050" in its log entry *before or with* file creation, so parallel agents cannot collide. If a collision is discovered anyway, the later-claimed serial yields — files are renamed before any cross-references are written, since references are cheap to fix early and expensive later.

## 8. Consistency checks

Auditors verify: serials sequential and gap-free within each family; no serial reuse; file prefix matches record-ID prefix in the header; cross-references resolve to existing files; `CORPUS_LOG.md` ranges match on-disk files. These checks are part of META-000004's audit checklist.
