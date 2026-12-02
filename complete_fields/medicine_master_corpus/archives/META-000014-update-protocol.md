---
title: "META-000014 — Update Protocol"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000014-update-protocol.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: Active
last_verified: 2026-11-25
cross_references: "CORPUS_LOG.md; MASTER_BLUEPRINT.md §6; META-000002, META-000004, META-000011, META-000013"
---
# META-000014 — Update Protocol

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** CORPUS_LOG.md; MASTER_BLUEPRINT.md §6; META-000002, META-000004, META-000011, META-000013

## 1. Purpose and scope

The corpus is append-mostly but not append-only: records get superseded, issues get fixed, conventions get amended, and content gets corrected when errors are found. This record defines *how updates happen* — which artifacts change, in what order, and what must be logged — so that the corpus stays consistent under concurrent generation and audit. It governs updates to all layers: treatises, PROGRESS.md files, archive records, meta records, CORPUS_LOG.md, and MASTER_BLUEPRINT.md itself.

## 2. The golden rule

**Every mutation is logged.** Any change to corpus content — a new part, a corrected claim, a merged record, a renamed file, a schema amendment — produces a CORPUS_LOG.md entry (or is covered by an entry that describes a batch of changes). Unlogged changes are audit failures (META-000004 §7). The log is the corpus's transaction record; artifacts are the state.

## 3. Update types and procedures

**U-A — New content (installment).** Write `treatise_partNNN.md` → update domain `PROGRESS.md` (installments table + completed sections) → append CORPUS_LOG entry (all Part XXII fields). Order matters: the log entry is written *after* the content exists so its word counts and section lists are accurate.

**U-B — Content correction.** Fix the artifact in place → note the correction in the next CORPUS_LOG entry ("corrected Ch X claim re: Y") → if the correction changes a graded claim or flagged uncertainty, update the flag per META-000007. Never silently rewrite history in a way that falsifies what was previously claimed; corrections are transparent.

**U-C — Record lifecycle (archive entities).** New record: claim next serial per META-000002 → write file → log range used. Merge: fold content into survivor → mark loser `Status: Merged` → log. Supersede (e.g., updated guideline edition): new record or in-place update with `Last verified` bump → old version marked Superseded if a separate file existed → log. Deletion of corpus files is prohibited except for true duplicates caught before logging; everything else is status-marked.

**U-D — Relocation.** Permitted (domain_081→092 precedent) but heavyweight: move files → fix all internal headers/paths → update both domains' PROGRESS.md → append CORPUS_LOG entry documenting source, destination, and reason → grep for orphaned references. Relocations are rare and always logged.

**U-E — Convention/schema amendment.** Change a META- record → bump its content (note amendment date in the record) → append CORPUS_LOG entry → if the change affects ID rules or file naming, update MASTER_BLUEPRINT.md §3/§2 in the same session. Blueprint amendments are the highest-blast-radius updates; they require explicit justification and apply prospectively (existing content is grandfathered, not mass-migrated).

**U-F — Log maintenance.** CORPUS_LOG.md is append-only: entries are never edited or deleted. If an entry contains an error, append a corrective entry referencing it. The duplicate-numbering defect (KI-0002) is tolerated, not repaired.

## 4. Ordering and concurrency

When multiple agents work in parallel (deepening sweeps), each owns disjoint files: one agent per domain, or per archive. Shared files — CORPUS_LOG.md, META- registers — are append-only to avoid merge conflicts; concurrent appends are serialized by convention (each agent appends its own entry block). ID serial claims are the one true contention point: an agent claims a serial range *before* writing files and records the claim immediately, minimizing collision windows.

## 5. Verification after update

After any update batch: (a) `wc -w` the touched domain/archive for word counts cited in the log; (b) confirm file names match record IDs; (c) confirm PROGRESS.md table rows match files on disk; (d) confirm cross-references introduced resolve. These checks are the Level-1 audit (META-000004) and take minutes — skipping them is the most common source of KI- entries.

## 6. Error correction and rollback

When an update introduces an error discovered later: (a) if the error is in corpus *content* (a wrong claim), fix per U-B with a log note — do not revert the whole installment; (b) if the error is *structural* (wrong file name, wrong ID), treat as relocation-lite: rename/move, fix references, log; (c) if the error is *procedural* (unlogged change), append a corrective log entry acknowledging the gap — the log cannot be rewritten, only amended forward; (d) if an entire installment is irredeemable, mark its PROGRESS.md row `superseded` and write a replacement part with a new serial — old file is retained for provenance, never deleted. Rollback of a logged, correct update is itself an update requiring a log entry.

## 7. Update frequency guidance

Not every artifact updates at the same cadence. Treatise parts and PROGRESS.md update per installment; CORPUS_LOG appends per batch; archive records update on population, correction, or verification-cycle; META- records update on convention change or audit finding; MASTER_BLUEPRINT.md updates only on governance-level decisions (rare, logged, prospective). Living-content records (drug status, guideline editions, epidemiology) carry `Last verified` dates and are re-verified on a rolling basis — a record citing "current" guidelines from two years ago without re-verification is a U3 violation per META-000007.

## 8. What never changes

Entity IDs and file-name serials (never reused, never renumbered); CORPUS_LOG history (append-only); blueprint safety rules (§9 — no weakening without an explicit, logged directive); the universal header block format (META-000011); directory layout (new top-level directories require blueprint amendment).
