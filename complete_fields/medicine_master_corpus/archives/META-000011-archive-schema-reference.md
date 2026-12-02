---
title: "META-000011 — Archive Schema Reference"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000011-archive-schema-reference.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: Active
last_verified: 2026-11-25
cross_references: "MASTER_BLUEPRINT.md §§2–3; META-000001, META-000002, META-000004, META-000009"
---
# META-000011 — Archive Schema Reference

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** MASTER_BLUEPRINT.md §§2–3; META-000001, META-000002, META-000004, META-000009

## 1. Purpose and scope

The corpus contains heterogeneous archives — disease records, guideline records, evidence-methodology records, orphan-disease records, meta records — each with its own field template. This record is the schema reference: it documents the common header block, the per-archive field sets, file-naming rules, and the conformance rules auditors apply. It exists so that a writer populating any archive can produce a conformant record without reading every sibling file, and so auditors can check conformance mechanically.

## 2. The universal header block

Every structured record in the corpus — regardless of archive — opens with a metadata header of this form:

```
# PREFIX-serial — Title

**Record type:** <one-line description>
**Corpus archive:** `<dir>/` (PREFIX- prefix = <what it denotes>; blueprint-listed or working convention)
**Status:** Active | Superseded | Merged | Umbrella | Deprecated
**Last verified:** YYYY-MM-DD
**Cross-references:** <IDs, files, or "none">
```

Rules: `Status` is mandatory and current; `Last verified` is the date factual claims were last checked; `Cross-references` lists at minimum the sibling records most relevant to the topic; the title uses an em-dash separator after the ID.

## 3. Per-archive field templates

**diseases/ — DISEASE- records.** Blueprint §5's 40-field disease schema: identifier, definition, classification, epidemiology, pathophysiology, etiology/risk factors, clinical presentation, history/examination, diagnostic methodology, differential diagnosis, treatment/management, pharmacology, surgical/procedural, prognosis/natural history, prevention/screening, special populations, research/evidence, advanced research, ethics/law, interdisciplinary connections, reference/bibliography/provenance. Distinguishes established fact from hypothesis.

**anatomy/ — ANAT- records; physiology/ — PHYS- records.** Structure/mechanism descriptions with embryology/development where relevant, functional correlates, clinical correlations, cross-references to DISEASE- and TEST- records.

**pharmacology/ — DRUG- records.** Generic name, class, mechanism, PK/PD, indications, dosing (with "per current guidelines — verify" caveat), contraindications, interactions, adverse effects, special populations, evidence grade.

**diagnostics/ — TEST- records.** Test name, principle, specimen/method, indications, performance characteristics (sensitivity/specificity/LR where established), interpretation, pitfalls, cost/availability, cross-links to diseases tested for.

**guidelines/ — GUIDE- records.** Issuing body, title, scope, last major update, status/access; purpose/scope, key recommendations, evidence basis, limitations/caveats, cross-references (observed template, GUIDE-000001–000025).

**evidence/ — EV- records.** Record type, status, last verified, cross-references; scope/purpose, core concepts, design/method details, strengths/limitations, reporting standards and appraisal tools, relationship to other designs, safety note (~800–850 words each, EV-000001–000020).

**rare_diseases/ — ORPH- records.** 8-field orphan schema: definition, genetics, epidemiology, presentation, diagnosis, management, orphan-drug landscape, prognosis — plus aliases, ORPHA/ICD-10/OMIM classification, review date, cross-references.

**archives/ — META- records.** This record's own family: header block plus numbered sections covering purpose/scope, conventions, protocols, registers, governance.

**technology/, history/, lifespan/, global_medicine/, statistics/.** Supplementary archives use topic-appropriate schemas documented in their own schema records as they are populated.

## 4. File naming

- Entity archives: `PREFIX-serial-slug.md` (lowercase hyphenated slug).
- Meta records: `META-serial-slug.md`.
- Domain treatises: `treatise_partNNN.md`; per-domain `PROGRESS.md`.
- Blueprint files: `department_NN_title.md` in `blueprint/`.
- Department synthesis: `departments/department_XX/…`.

## 5. Conformance rules (audit checklist items)

1. Header block present with all five fields; Status accurate.
2. Serial format valid per META-000002 (six digits, zero-padded, sequential, never reused).
3. File-name prefix matches record-ID prefix.
4. Archive-specific fields present and in order.
5. Cross-references resolve (META-000003/000004 checks).
6. `Last verified` present and plausible; living-document claims carry verification caveats.
7. Word count within the archive's expected band (~800–1,200 words for records; treatises unbounded within installment conventions).
8. No fabricated bibliographic detail (blueprint §9); uncertain details flagged.

## 6. Conformance examples

A conformant EV- record: `# EV-000021 — Title`, full header block with `Status: Active` and `Last verified: 2026-11-25`, numbered sections covering scope/design/strengths-limitations/standards/safety, cross-references to sibling EV- records, ~800–850 words. A non-conformant record: missing `Last verified`, serial `EV-21` (not zero-padded), file named `ev-000021-title.md` (prefix case mismatch), or a record describing a single trial (wrong record type — trials belong in treatise bibliographies or STUDY- records, not the methodology archive). Auditors check these mechanically; writers should self-check before logging.

## 7. Versioning and supersession

Records are versioned by content update, not by file versioning: there is one file per serial, and updates modify it in place with a `Last verified` bump and a log note when material. When a record's subject fundamentally changes (e.g., a guideline's new edition supersedes the old), the convention is: update the existing record to describe the *current* guideline, note the superseded edition in the record body, and keep the GUIDE- serial stable — guideline identity is the issuing body's document series, not the edition. True entity splits (one record becoming two distinct entities) mint a new serial and mark the original `Status: Split — see PREFIX-XXXXXX`.

## 8. Schema evolution

Schemas are living documents: a field may be added corpus-wide only via a META- record amendment plus a CORPUS_LOG entry; archive-specific field changes are recorded in that archive's schema notes and logged. Breaking changes (renamed fields, changed serial format) are prohibited — IDs and file names are permanent.
