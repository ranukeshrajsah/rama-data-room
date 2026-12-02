---
title: "META-000008 — Continuity Instructions for Installments"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000008-installment-continuity-instructions.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: Active
last_verified: 2026-11-25
cross_references: "MASTER_BLUEPRINT.md §6; CORPUS_LOG.md; domains/*/PROGRESS.md; META-000004 (audit), META-000012 (unresolved questions), META-000014 (update protocol)"
---
# META-000008 — Continuity Instructions for Installments

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** MASTER_BLUEPRINT.md §6; CORPUS_LOG.md; domains/*/PROGRESS.md; META-000004 (audit), META-000012 (unresolved questions), META-000014 (update protocol)

## 1. Purpose and scope

The corpus is generated in installments by agents (and occasionally humans) who may not have written the preceding parts. Continuity is therefore a engineered property, not a courtesy: every installment must leave enough structured state for a cold-start writer to resume without re-reading the whole domain. This record defines the continuity artifacts, their required contents, and the resume protocol.

## 2. The three continuity artifacts

**Artifact 1 — `domains/domain_NNN/PROGRESS.md`.** The per-domain continuity record. Required contents: domain/dept/title/target words/status header; an installments table (part number, file, chapters covered, approximate words, status); completed-sections lists grouped by chapter; and an installment plan for remaining work. Observed exemplar: `domains/domain_001/PROGRESS.md`, which tracks nine parts with per-chapter completion detail.

**Artifact 2 — `CORPUS_LOG.md` entries.** The corpus-level ledger. Per blueprint §6, each entry records: corpus, department, domain, chapters, sections completed/remaining, cumulative word count, references consulted, evidence reviewed, cross-domain links, unresolved questions, and continuity instructions. Entries are append-only.

**Artifact 3 — The installment file itself.** Each `treatise_partNNN.md` opens with a header block (domain, department, part number, chapters covered) and closes at a logical boundary — never mid-argument. The closing section states what the next part will cover.

## 3. Installment boundary rules (blueprint §6, operationalized)

- **Stop at logical boundaries:** end-of-chapter, end-of-section-group, or end-of-argument. Never stop mid-proof, mid-case-analysis, or mid-table.
- **No silent skips:** if a planned section is deferred, the deferral is recorded in PROGRESS.md and the log entry.
- **No inflation:** never repeat completed chapters or substitute summaries for unfinished sections.
- **Word targets:** installments typically run ~6,000–9,000 words; a domain needs roughly 9–12 installments to reach ~75,000 words. Exact counts are approximate (`wc -w` on the file set is the verification method).
- **Sequential numbering:** `treatise_partNNN.md` uses three-digit zero-padded serials, sequential, no gaps, no reuse.

## 4. The resume protocol (for the next writer)

A cold-start writer resuming domain NNN must, in order:

1. Read `domains/domain_NNN/PROGRESS.md` — status, installment table, completed sections, plan.
2. Read the last `treatise_partNNN.md`'s closing section and header — where the argument stopped.
3. Read the domain's blueprint section (`blueprint/department_XX_*.md`) or, if none exists, the working chapter hierarchy in `treatise_part001.md`.
4. Read the domain's latest `CORPUS_LOG.md` entry for unresolved questions and cross-links already established.
5. Check `archives/META-000012` (unresolved-questions register) and `META-000013` (known issues) for domain-relevant open items.
6. Write the next `treatise_partNNN+1.md`, then update PROGRESS.md and append a CORPUS_LOG entry **in the same work session** — continuity artifacts are part of the installment, not optional aftermath.

## 5. Content carry-over rules

- **Terminology:** use META-000005 preferred terms; carry forward the domain's established abbreviations.
- **Evidence state:** carry forward graded claims without re-litigating; new claims get graded per META-000006.
- **Open questions:** unresolved items from prior parts are either addressed or explicitly carried forward — never silently dropped.
- **Cross-links:** new parts extend the domain's link set; do not contradict earlier link claims.
- **Style:** match the established voice — academic register, declarative prose, tables for comparisons, no bullet-spam in narrative sections.

## 6. Example resume walkthrough

A writer resuming `domain_029` (per Entry 007 continuity) would: open `domains/domain_029/PROGRESS.md` → see parts 001–008 complete, ~51.4k words, next file `treatise_part009.md` → read part008's close (midway through mycology deepening, Ch 14–15) → check `blueprint/department_06_microbiology.md` noting the "Domain 28" label discrepancy → read Entry 007's unresolved questions (pan-resistant C. auris pipeline, non-neutropenic IPA diagnostics, Mucorales breakpoints) → check META-000012 for related UQ items → write part009 continuing the deepening plan, then update PROGRESS.md and append the log entry. Total cold-start cost: ~6 file reads.

## 7. Continuity metrics

Continuity health is measurable: (a) every domain has a PROGRESS.md whose installment table row count equals the count of `treatise_partNNN.md` files on disk; (b) every domain's last log entry names a concrete resume file; (c) no domain has a gap in part numbering; (d) every archive population batch has a log entry listing serial ranges used. Auditors verify these mechanically (META-000004 Level 2/3). A domain whose PROGRESS.md cannot answer "what part comes next and what does it cover?" has a continuity defect regardless of content quality.

## 8. Handoff between agent generations

The corpus has already survived one generation transition (blueprint → treatise → archive/meta phases). Continuity artifacts are what make that survivable: a new agent generation inherits PROGRESS.md tables, log entries, and register files — not the previous agents' memories. Any convention that exists only in an agent's context (an unwritten abbreviation, an assumed chapter order) is a latent continuity defect; the fix is always to write it down in one of the three artifacts. This record itself is one such artifact — it exists so the next writer does not have to guess how installments work.

## 9. Failure modes and recovery

Observed failure modes (logged in META-000013): agents terminating after part005 before part006 (handled by dedicated finisher agents); content written under a wrong domain title requiring relocation (domain_081→domain_092 precedent — relocation is permitted but must be logged with header/PROGRESS corrections in both domains); blueprint/domain-number mismatches (domain_029 vs department_06 "Domain 28" label). Recovery rule: fix structure first, log the fix, then continue content work.
