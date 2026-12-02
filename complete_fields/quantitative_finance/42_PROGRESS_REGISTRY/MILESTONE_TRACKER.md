---
title: "Milestone Tracker — v0.1 / v0.2 / v1.0"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/42_PROGRESS_REGISTRY/MILESTONE_TRACKER.md
document_type: document
last_reviewed: 2026-11-30
status: "Living tracker; milestone definitions per `VERSIONING_AND_QUALITY_GATES.md`."
---
# Milestone Tracker — v0.1 / v0.2 / v1.0

**RQFI — Progress Registry**
**Status:** Living tracker; milestone definitions per `VERSIONING_AND_QUALITY_GATES.md`.

---

## 1. Milestone Definitions

| Milestone | Definition | Exit criteria |
|---|---|---|
| **v0.1 — Foundation** | All 30 divisions exist with overview + core topics; infrastructure stores initialized; corpus usable for orientation and foundational queries | Every division has `00_DIVISION_OVERVIEW`; ≥1 topical file per division; registry/dataset/graph stores exist; total ≥200k words |
| **v0.2 — Depth** | Flagship topics reach Deep status; L4/L5 layers populated; deduplication complete; integrity defects resolved | P0 gaps (G-01–G-04) closed; mean words/file ≥1,200 in knowledge divisions; all division checklists ≥80% ✅; no filename collisions |
| **v1.0 — First Edition** | Blueprint target met; all quality gates green; retrieval index validated; corpus self-consistent | ~600k canonical words post-dedup; topic coverage ≥90% ✅; all G-RELEASE gates pass; retrieval spot-checks pass; changelog complete through tag |


## 2. Current Status: **v0.1 achieved, v0.2 in progress**

### v0.1 — ACHIEVED (2026-11-27 era)

- All 30 canonical divisions populated; 29 have `00_DIVISION_OVERVIEW`.
- Infrastructure stores 32–43 created.
- ~200k words at milestone; now ~880k+ (pre-dedup).
- Reading paths, coverage matrix, prerequisite graph, evidence grading all defined.

### v0.2 — IN PROGRESS

**Completed:**
- Division 1 (Math Foundations) — Deep, 22/22 topics ✅.
- Division 5 (Derivatives Pricing) — Deep, 21/21 ✅, largest division.
- Division 13 (Market Microstructure) — Deep, 27/27 ✅.
- Most divisions at 85–100% topic coverage (see `DIVISION_COMPLETION_CHECKLISTS.md`).
- Corpus statistics dashboard, naming conventions, maintenance SOP, cross-reference index created (this pass).

**Remaining:**
- [ ] **Batch A — Integrity:** deduplicate Divisions 11, 12, 3 (G-01, G-02, G-03); remove/resolve 26 empty scaffolds (G-40, G-43); fix stale stats in MASTER_INDEX/CORPUS_PROGRESS (G-42).
- [ ] **Batch B — Market plumbing:** G-10, G-11, G-12 (PIT data, feeds, symbology, bitemporal DBs) — highest-leverage P1 fills.
- [ ] **Batch C — Capital/regulation depth:** G-14, G-15, G-16, G-17.
- [ ] **Batch D — Frontier honesty:** G-23, G-24, G-25 + maturity labels in Div 28.
- [ ] **Batch E — Domain fills:** G-18–G-22, then P2 items.
- [ ] L4/L5 layer expansion: more `35_WORKED_EXAMPLES` and `39_IMPLEMENTATION_CODE` content; success-case studies beyond the 10 crisis cases.
- [ ] Retrieval index build + spot-check validation.

### v1.0 — NOT STARTED (gated on v0.2)

Prerequisites: dedup complete (canonical word count stabilizes ~600k), all P0/P1 gaps closed or formally deferred, quality gates green for two consecutive batches, retrieval audit passed.

## 3. Milestone Health Metrics

| Metric | v0.1 target | Current | v0.2 target | v1.0 target |
|---|---|---|---|---|
| Total words (canonical) | ≥200k | ~880k pre-dedup | stabilize post-dedup | ~600k |
| Divisions at Deep | ≥1 | 3 (1, 5, 13) | ≥8 | ≥15 |
| Topic coverage ✅ | ≥50% | ~85–88% | ≥90% | ≥95% |
| Filename collisions | 0 new | ~15 known (Div 11/12/3) | 0 | 0 |
| Empty scaffolds | — | 26 | ≤5 | 0 |
| Infra:knowledge word ratio | — | ~8:92 | ~10:90 | ~12:88 |
| Open P0 gaps | — | 4 | 0 | 0 |
| Open P1 gaps | — | ~15 | ≤5 | 0 |
| Retrieval spot-check pass | — | not run | ≥80% | ≥95% |

## 4. Batch Plan (Next 5 Batches)

| Batch | Scope | Gap IDs | Est. words | Status |
|---|---|---|---|---|
| A | Integrity: dedup + housekeeping | G-01,02,03,40,41,42,43,44 | ±0 (net −40–60k dup) | Pending |
| B | Market plumbing: PIT data layer | G-10,11,12 | ~6–9k | Pending |
| C | Capital & regulation depth | G-14,15,16,17 | ~6–8k | Pending |
| D | Frontier honesty + maturity labels | G-23,24,25 + Div 28 labels | ~4–6k | Pending |
| E | Domain fills: EM debt, crypto derivs, DeFi liquidation, HF econometrics, pairs methodology | G-18,19,20,21,22 | ~7–10k | Pending |

## 5. Risk Register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Deduplication deletes unique content | Medium | High | Merge-not-delete; redirect stubs; diff review before removal |
| Word-count target missed post-dedup | Medium | Medium | Backfill L4/L5 layers; P2 depth items |
| Frontier files (28) stay H-heavy | High | Low | Acceptable — maturity labels are the honesty mechanism |
| Stale regulatory content (Basel IV, MiCA) | Medium | Medium | PIT as-of dates + annual review cycle |
| Single-maintainer bottleneck | High | Medium | Batch sizing ≤10–20 files; checklist-driven review |
| Retrieval index never built | Medium | High | Make it a v0.2 exit criterion, not optional |

## 6. Decision Log

- **2026-11-27:** Canonical numbering = first-numbered set (`04_FINANCIAL_INSTRUMENTS`…`30_INTEGRATED_APPLICATIONS`); `NN+1` scaffolds frozen pending Batch A.
- **2026-11-27:** Division 5 allowed to exceed others in size — derivatives pricing legitimately needs more depth; words/file is the health metric, not absolute words.
- **2026-11-27:** Milestone versions are corpus-level only; file-level changes tracked via changelog, not filenames.
- **This pass:** Added 22 index/architecture/registry files (~25k words) — corpus now ~906k words pre-dedup; canonical estimate post-Batch-A ~600–650k.
