---
title: "META-000001 — Corpus Architecture Guide"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000001-corpus-architecture-guide.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records; not listed in MASTER_BLUEPRINT §3, assigned here as the archive's working convention)"
status: Active
last_verified: 2026-11-25
cross_references: "MASTER_BLUEPRINT.md; META-000002 (ID registry), META-000003 (cross-domain linking), META-000011 (archive schema), META-000015 (completion criteria)"
---
# META-000001 — Corpus Architecture Guide

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records; not listed in MASTER_BLUEPRINT §3, assigned here as the archive's working convention)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** MASTER_BLUEPRINT.md; META-000002 (ID registry), META-000003 (cross-domain linking), META-000011 (archive schema), META-000015 (completion criteria)

## 1. Purpose and scope

This record is the authoritative, reader-facing description of how the Universal Medicine Knowledge Corpus is organized. It consolidates the structural rules from `MASTER_BLUEPRINT.md` into a single navigational document so that treatise authors, archive record writers, and auditors do not need to re-derive layout conventions from the blueprint each time. It describes the corpus at three levels: the top-level directory tree, the layered information model (blueprints → treatises → entity records → supplementary archives → meta records), and the relationships between layers.


## 2. Corpus purpose and scale

The corpus is a comprehensive, educational medical-science knowledge base intended to reach roughly 7.5 million words of treatise prose plus structured reference archives. It spans 100 primary medical domains grouped into 20 departments of five domains each. Each domain targets 50,000–100,000 words (preferred ~75,000), organized into installments of `treatise_partNNN.md` files. The corpus is explicitly educational: it does not provide individualized medical advice, and high-risk clinical content carries safety caveats per blueprint §9.

## 3. Directory layout

The corpus root is `north/medicine_master_corpus/`. Its structure, per blueprint §2:

- `MASTER_BLUEPRINT.md` — governing architecture document.
- `CORPUS_LOG.md` — append-only generation log (Part XXII protocol).
- `blueprint/` — one blueprint file per department (`department_01..20_*.md`), containing per-domain scope, chapter hierarchies, prerequisites, related domains, and word allocations.
- `departments/department_XX/` — department-level synthesis documents.
- `domains/domain_NNN/` — per-domain treatise installments plus `PROGRESS.md`, the per-domain continuity record.
- Entity archives: `diseases/`, `anatomy/`, `physiology/`, `pharmacology/`, `diagnostics/`, `guidelines/`, `evidence/`, `technology/`, `history/`, `lifespan/`, `rare_diseases/`, `global_medicine/`, `statistics/`.
- `archives/` — meta/organizational records (this record's home; META- prefix).
- `progress/` — installment progress reports.

## 4. The layered information model

**Layer 1 — Blueprints.** Each department blueprint fixes domain titles, scope, chapter hierarchies, prerequisite domains, related domains, and the ~75,000-word allocation. Blueprints are the contract: treatise authors must not silently restructure chapter hierarchies without logging the change.

**Layer 2 — Treatises.** Each `domains/domain_NNN/` directory contains sequentially numbered `treatise_partNNN.md` files. Every treatise adapts the universal 23-chapter-group structure (blueprint §4), compressed or expanded by domain type. The per-domain `PROGRESS.md` records an installment table (part, file, chapters, approximate words, status) and completed-section lists.

**Layer 3 — Entity records.** Structured, schema-conformant records with stable identifiers (DISEASE-, ANAT-, DRUG-, TEST-, GUIDE-, EV-, ORPH-, META-, etc.). These are reference atoms that treatises cite and cross-link to.

**Layer 4 — Supplementary archives.** Topical libraries (statistics, history, technology, lifespan, global medicine) that support multiple domains.

**Layer 5 — Meta records.** The `archives/` META- series documents corpus governance: conventions, protocols, registers, and audit instruments. Meta records are the maintenance layer; they describe the corpus rather than medical content.

## 5. Generation and completion model

Generation follows the recommended order in blueprint §8: foundations first, then basic sciences, diagnostics, clinical medicine, therapeutics/supportive/preventive, and finally technology/systems/emerging medicine. Domains are drafted in sequential installments within a domain; parallel drafting across domains is permitted only as instructed by `CORPUS_LOG.md`. A domain is not "complete" until the Part XXIII quality audit passes (see META-000004 and META-000015). Per blueprint §6, installments must never silently skip sections, inflate length with repetition, or substitute summaries for unfinished sections; each installment ends at a logical boundary with continuity information.

## 6. Integrity constraints

All layers obey blueprint §9: no invented citations, studies, guidelines, or doses; explicit separation of established evidence from hypothesis; verification-date recording for anything cited as current; no stigmatizing language; regional variation acknowledged. Meta records additionally must not contradict the blueprint — where a meta record codifies a working convention not in the blueprint (e.g., new ID prefixes), it must say so explicitly.

## 7. Known structural caveats

Several departments lack dedicated blueprint files (notably department_08 and department_16); in those cases the treatise's own chapter hierarchy functions as the working blueprint and this is recorded in `CORPUS_LOG.md`. Meta records treat such deviations as documented exceptions, not precedents. See META-000013 (known-issues log) for the current register.

## 8. Corpus snapshot conventions

Because the corpus is generated by many agents over time, "the state of the corpus" is always a dated claim. This record's `Last verified` field is the date its structural description was checked against disk. Quantitative claims (word counts, record counts, domain coverage) are deliberately avoided here because they decay; the authoritative live counts are produced by `wc -w` sweeps and recorded in `CORPUS_LOG.md` entries and `PROGRESS.md` files. Readers needing current numbers should run the count rather than cite this document's memory of it. As of the 2025-11-25 phase transition, the treatise corpus stood at ~5.04M words across 756 installments in `domains/domain_001`–`domain_100`, with supplementary archives populated to ~230 structured records — figures that are historical context, not guarantees.

## 9. Navigation quick reference

For orientation: blueprint-level questions → `blueprint/`; domain status → `domains/domain_NNN/PROGRESS.md`; corpus-wide progress → `CORPUS_LOG.md`; schema questions → META-000011; linking conventions → META-000003; evidence grading → META-000006; completion status → META-000015.
