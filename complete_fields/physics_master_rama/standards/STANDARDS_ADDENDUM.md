---
title: "STANDARDS ADDENDUM — Part II mechanisms (ratified 2026-11-24)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/standards/STANDARDS_ADDENDUM.md
document_type: document
last_reviewed: 2026-11-30
---
# STANDARDS ADDENDUM — Part II mechanisms (ratified 2026-11-24)

These four mechanisms augment MASTER_DIRECTIVE.md and BLUEPRINT.md. They are binding on all treatise work.

## S1. Hierarchical decomposition (knowledge hierarchy)

Every domain plan must decompose into a topic hierarchy deeper than the 15 parts: domain → parts → chapters → sections → subtopics. Plans must aim for "hundreds of meaningful subtopics where the domain warrants." The 15-part structure is the spine; the hierarchy is the flesh. Each domain's `plan/TOC_AND_ALLOCATION.md` must include a hierarchical topic tree (at least 3 levels below part).

## S2. Claim verification categories

Every important scientific claim carries an evidence tag AND a source class:

| Claim category | Required treatment |
|---|---|
| Established law | Authoritative textbook and/or primary source |
| Experimental finding | Original experiment or collaboration paper |
| Numerical constant | Authoritative metrology reference (CODATA/BIPM) |
| Historical discovery | Primary historical source or reliable scholarly history |
| Current research | Recent peer-reviewed literature (record cutoff date) |
| Speculative theory | Explicitly identified unconfirmed status (Level D/E) |

Combined with Level A–E epistemic tags. Both appear inline: e.g., "(Level A; src: Newton 1687)" or "(Level D; src: arXiv:20xx.xxxxx, checked 2026-11)".

## S3. Machine-readable archive

Every domain directory contains `00_metadata.json` (schema below), updated as installments land. Enables corpus indexing/RAG.

```json
{
  "document_id": "PHYS-D01",
  "department": "I — Foundations of Physics",
  "domain": "Classical Mechanics",
  "domain_number": 1,
  "version": "1.0",
  "status": "in_progress",
  "target_words": 75000,
  "actual_words": 0,
  "installments": [],
  "sections_completed": [],
  "equations": [],
  "concepts": [],
  "scientists": [],
  "experiments": [],
  "references": [],
  "related_domains": [],
  "open_problems": [],
  "last_revised": "2026-11-24",
  "research_cutoff": "2026-11-24"
}
```

Corpus-level `00_MASTER_INDEX/corpus_index.json` aggregates all domain metadata; regenerate after each session.

## S4. Independent audit protocol

After a treatise's installments complete, run `AUDIT_PROMPT.md` (standalone file in `standards/`) as an independent review pass BEFORE marking COMPLETE. Audit output → `audit/PHYS-Dnn_AUDIT.md` with severity classifications CRITICAL/MAJOR/MODERATE/MINOR and sections A–G as specified. Corrections applied as new installments or errata files; never silent edits to audited content without a dated correction note.

## S5. File organization (adapted)

Corpus root layout (actual, ratified):
```
physics_master_rama/
├── MASTER_DIRECTIVE.md, BLUEPRINT.md, SESSION_CONTINUITY_RECORD.md
├── standards/            (this file, AUDIT_PROMP? see AUDIT_PROMPT.md)
├── 00_MASTER_INDEX/      (corpus_index.json, DOMAIN_INDEX.md, completion report)
├── treatises/PHYS-Dnn-slug/{plan,installments,audit,00_metadata.json}
├── index/                (cross-domain indexes)
├── reference/            (corpus-level constants/tables — SUP-04)
└── supplementary/        (SUP-01..05 archives when reached)
```

## S6. Final maxim (binding)

> Never mistake the completion of a document for the completion of knowledge. Your task is not to fill a predetermined number of pages, but to discover the complete intellectual territory of each discipline, map its known structures, preserve its established discoveries, document its uncertainties, and identify what remains unexplored.
