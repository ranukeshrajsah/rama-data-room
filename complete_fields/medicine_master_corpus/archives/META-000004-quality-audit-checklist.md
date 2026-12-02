---
title: "META-000004 — Quality Audit Checklist"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000004-quality-audit-checklist.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: Active
last_verified: 2026-11-25
cross_references: "MASTER_BLUEPRINT.md §§4–6,9; META-000002, META-000003, META-000006, META-000007, META-000011, META-000015"
---
# META-000004 — Quality Audit Checklist

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** MASTER_BLUEPRINT.md §§4–6,9; META-000002, META-000003, META-000006, META-000007, META-000011, META-000015

## 1. Purpose and scope

Blueprint §6 states that a domain is not "complete" until the Part XXIII quality audit passes. This record operationalizes that audit as a checklist applicable to (a) individual treatise parts, (b) whole domains, and (c) the corpus as a whole. It defines audit scope, pass/fail criteria, evidence standards, and remediation workflow. Audits are read-only inspections; findings are logged, not silently fixed inside the audited artifact.


## 2. Audit levels

**Level 1 — Installment audit (per treatise_partNNN.md).** Cheap, frequent checks run at each installment boundary: Markdown integrity, heading structure, word-count sanity, no placeholder text, continuity block present.

**Level 2 — Domain audit (per domain_NNN/).** Run when a domain's installments are believed finished: all 23 chapter groups covered, ~75k-word target assessed, PROGRESS.md reconciled with actual files, cross-links verified, evidence graded, safety caveats present.

**Level 3 — Corpus audit (whole corpus).** Run at phase transitions: ID registry integrity, archive schema conformance, log reconciliation, known-issues burn-down, completion-criteria review (META-000015).

## 3. Checklist — content integrity

- [ ] No invented citations, studies, guidelines, DOIs, or drug doses (blueprint §9). Spot-check at least the highest-risk claims (doses, trial names, guideline years).
- [ ] Established evidence vs. hypothesis vs. speculation is explicitly distinguished; absent evidence stated as absent.
- [ ] Guideline and drug-status claims carry a verification date or "per current guidelines" caveat.
- [ ] No silently skipped sections: compare part headings against the domain's chapter hierarchy (blueprint or working blueprint).
- [ ] No length inflation: no repeated chapters, no summary-substituted unfinished sections.
- [ ] No stigmatizing language; regional variation in practice/drug availability acknowledged.
- [ ] High-risk clinical content carries educational-not-advisory safety caveats.

## 4. Checklist — structure and schema

- [ ] Every domain has `PROGRESS.md` with an installment table matching actual `treatise_partNNN.md` files (no missing, no orphan files).
- [ ] Universal 23-chapter-group structure respected, with documented adaptations.
- [ ] Archive records conform to the archive schema (META-000011): header metadata block, numbered sections, cross-references line.
- [ ] Entity IDs follow META-000002: valid prefix, six-digit zero-padded serial, sequential, never reused.
- [ ] File names follow `PREFIX-serial-slug.md` (entity archives) and `treatise_partNNN.md` (domains).

## 5. Checklist — cross-referencing and linking

- [ ] Every entity ID cited resolves to an existing file; pending entities are marked pending, not fabricated.
- [ ] Every domain number cited exists in the blueprint registry (Domains 01–100).
- [ ] "See Ch N" pointers resolve to real chapters in the target file.
- [ ] Peer domains sharing boundary content acknowledge each other (META-000003 §5).
- [ ] CORPUS_LOG entries' "cross-domain links" fields are consistent with treatise content.

## 6. Checklist — evidence and uncertainty

- [ ] Claims carry evidence grades per META-000006 where the record/treatise uses the grading convention.
- [ ] Uncertainty is flagged per META-000007 (hedging language, confidence notes, open-question markers).
- [ ] Contested items are flagged as contested, not silently resolved.
- [ ] Epidemiological figures are flagged approximate where they are estimates.

## 7. Checklist — continuity and bookkeeping

- [ ] `CORPUS_LOG.md` is append-only: no edited or deleted prior entries (the two duplicate "Entry 005"/"Entry 008" headers are a known numbering defect — see META-000013 — not license to renumber).
- [ ] Each domain's last installment leaves a continuity block (resume point, remaining work, next file).
- [ ] Unresolved questions are carried forward into the register (META-000012), not dropped.
- [ ] Known issues encountered during generation are appended to META-000013.

## 8. Scoring and disposition

Each checklist item is PASS / FAIL / N/A. A domain passes Level 2 when all content-integrity and structure items pass and no FAIL remains unremediated. FAILs are dispositioned as: fix-in-place (minor), follow-up installment (content gaps), or known-issue entry (structural defects beyond scope). Audit results are recorded as a `CORPUS_LOG.md` entry and, for domains, a line in `PROGRESS.md`.

## 9. Audit roles and evidence

Audits may be run by the generating agent (Level 1), a dedicated audit agent (Level 2/3), or a human reviewer. Whoever runs an audit records: auditor identity (agent/human), date, level, scope (files/domains covered), checklist results, and dispositions. An audit without a recorded result is not an audit — "I checked it" in a log entry without the checklist outcome is insufficient. Sampling is permitted for large domains (e.g., spot-checking 20% of cross-references) but must be stated; content-integrity spot-checks must prioritize high-risk claims (drug doses, trial names, guideline editions, mortality figures) over low-risk descriptive prose.

## 10. Audit cadence

Level 1: every installment, by the generating agent. Level 2: at domain-completion claim, before marking PROGRESS status complete. Level 3: at each phase transition (per the "Final Completion Mode" log entry) and before any corpus handoff. Audits are never skipped to meet schedule; a domain that fails audit reverts to IN PROGRESS.
