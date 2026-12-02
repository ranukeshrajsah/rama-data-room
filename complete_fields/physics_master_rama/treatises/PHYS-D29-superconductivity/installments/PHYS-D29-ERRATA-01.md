---
title: "PHYS-D29 ERRATA-01 — Bookkeeping Corrections"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D29-superconductivity/installments/PHYS-D29-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Type:** bookkeeping/metadata corrections only (S4 protocol — no silent prose rewriting)"
---
# PHYS-D29 ERRATA-01 — Bookkeeping Corrections

**Date:** 2026-11-24 · **Type:** bookkeeping/metadata corrections only (S4 protocol — no silent prose rewriting)

## E1. Installment file numbering

During assembly, the file intended as `PHYS-D29-Inst-09.md` (Part 10 content) was briefly written as `PHYS-D29-Inst-10.md` and renamed before finalization. Final state is correct: `PHYS-D29-Inst-09.md` contains Part 10 (Advanced & Specialized Topics) and `PHYS-D29-Inst-10.md` contains Parts 11–15. No content was lost or duplicated; this erratum records the transient state for the audit trail.

## E2. Header word-count claims

The metadata headers in Installments 03–09 state "ACTUAL WORD COUNT: ~7,000 (this installment)" as targets, but `wc -w` actuals are lower (Inst-03: 3,221; Inst-04: 2,405; Inst-05: 2,802; Inst-06: ~3,300 post-expansion; Inst-07: 2,377; Inst-08: 1,833; Inst-09: 2,063). The "~7,000" figures in those headers are **estimates, not wc -w counts**; the authoritative counts are the SESSION CONTINUITY RECORD figures and `plan/TOC_AND_ALLOCATION.md` "Actual word mapping". Treat header estimates as superseded by measured counts.

## E3. Treatise total

Cumulative measured total: **~37,450 words** (wc -w across Inst-01–10). This is below the 80,000-word target and below the ~50k completeness floor. All TOC parts are covered; depth is uneven. Recorded as audit finding A3 (major, unresolved) in `audit/PHYS-D29_AUDIT.md`.

## E4. Metadata status

`00_metadata.json` status progression: in_progress → installments_complete_audit_pending → audited_with_flags (residual: word-count shortfall, audit finding A3). Audit history to be recorded in metadata.
