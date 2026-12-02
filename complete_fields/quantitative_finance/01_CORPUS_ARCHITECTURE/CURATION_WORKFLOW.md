---
title: Curation Workflow
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/01_CORPUS_ARCHITECTURE/CURATION_WORKFLOW.md
document_type: document
last_reviewed: 2026-11-30
status: "Operational document; the pipeline by which content enters, matures, and retires."
---
# Curation Workflow

**RQFI — Corpus Architecture**
**Status:** Operational document; the pipeline by which content enters, matures, and retires.

---

## 1. Pipeline Overview

```
INTAKE → DRAFT → REVIEW → PUBLISH → MONITOR → (REVISE | RETIRE)
   │         │        │         │          │
 gap ID   layer/    evidence  index/    drift/audit
 + slot   grade     gates     registers  triggers
```

Every file passes through all stages; no stage may be skipped for speed. The workflow is deliberately procedural — the corpus's value is trust, and trust is a process property.

## 2. Stage 1 — Intake

**Trigger:** a gap-fill batch declaration (`AGENT_BATCH_HISTORY.md`) or a user/research request.

**Actions:**

1. Verify the topic is a real gap per `GAP_ANALYSIS_FILL_LIST.md` — check the division's file list, not just the gap register (gaps close as side-effects of other work).
2. Assign division + index slot per `NAMING_CONVENTIONS.md`; check for filename collisions.
3. Declare prerequisites: which upstream files must exist or be read first.
4. Set target layer profile (which of L1–L5 the file will cover) and dominant evidence grade.

**Output:** batch entry in `42_PROGRESS_REGISTRY` with scope, gap IDs, target files.

## 3. Stage 2 — Draft

**Writer requirements:**

- Dense technical prose; no filler, no motivational framing, no "in this section we will."
- LaTeX math where the concept is mathematical; conventions pinned ($\mathbb{P}$/$\mathbb{Q}$, day-count, compounding).
- Numbered sections; tables for comparisons; canonical author–year citations.
- Evidence grades applied per `EVIDENCE_GRADING.md`; as-of dates per `POINT_IN_TIME_INTEGRITY.md`.
- Minimum 800 words for topical files; flagship topics target 1,500–4,000.
- Header block per naming doc §6.

**Draft self-check before submission:**

- [ ] Every formula has stated assumptions and measure.
- [ ] Every empirical claim is S/C/H-graded.
- [ ] Every regulatory/market claim has an as-of date.
- [ ] Cross-references point to real paths.
- [ ] The file ends with "See also" or "Corpus map" links where applicable.

## 4. Stage 3 — Review

Review is proportionate to risk:

| Content type | Review depth |
|---|---|
| L2 derivations (pricing, stochastic) | Full derivation check; verify each step; check measure changes |
| L3 model specs | Assumption list complete; calibration stated; failure modes present |
| L1 facts/regulatory | Citation verified; as-of date correct; convention pinned |
| L4 code | Runs conceptually; matches the L3 spec; inputs/outputs stated |
| L5 cases | Mechanism identified; info-at-$T$ vs hindsight separated; corpus map present |
| Division overviews | Topic list matches files on disk; status accurate |

**Reviewers** check against the evidence-grading and PIT frameworks, not just prose quality. A well-written file with unmarked hypotheses fails review.

## 5. Stage 4 — Publish

Publication = atomic registration across all indexes:

1. File committed to its division directory.
2. `00_DIVISION_OVERVIEW` updated (topic list, connections).
3. `DIVISION_COVERAGE_MATRIX.md` counts updated.
4. `CORPUS_STATISTICS_DASHBOARD.md` regenerated.
5. `CROSS_REFERENCE_INDEX.md` updated for any new cross-division concepts.
6. `AGENT_BATCH_HISTORY.md` entry completed (files, words, gaps closed).
7. `43_VERSION_HISTORY/CHANGELOG.md` entry for the batch.

A file is "live" only when all seven steps are done — partial registration is a defect because retrieval and progress tracking depend on the indexes.

## 6. Stage 5 — Monitor

Continuous monitoring triggers:

- **Drift:** regulatory/market-structure changes (new Basel rules, SOFR developments, MiCA implementation) → affected files flagged for as-of review.
- **Audit findings:** `41_QUALITY_AUDITS` samples flag files for revision.
- **Duplication detection:** similarity scan flags near-duplicates (the Div 11/12 problem) → consolidation batch.
- **Staleness:** files unchanged >12 months in fast-moving divisions (23 crypto, 25 regulation, 13 microstructure) get a review date check.

## 7. Stage 6 — Revise or Retire

- **Revise:** edit in place for corrections; for substantive changes (new regime, corrected derivation), add a dated revision note in the file header and log in changelog. Never silently rewrite history.
- **Retire:** replace with redirect stub; log in changelog with reason (superseded, merged, scope change). Stubs live one release cycle, then are removed in a housekeeping batch.
- **Re-grade:** when an H claim becomes S (a study lands) or C (a computation is run), update the grade and log the change — grades are historical records.

## 8. Roles

- **Writer:** drafts content, applies frameworks, self-checks.
- **Reviewer:** verifies against evidence/PIT/layering; may be the same person for small batches but the *checklist* is mandatory.
- **Maintainer:** owns indexes, runs audits, approves merges/retires, arbitrates scope disputes.
- **Requester:** identifies gaps (user demand, audit findings, research needs).

In the current single-maintainer reality, writer and maintainer coincide — which is exactly why the checklists exist: they externalize the review that a second pair of eyes would provide.

## 9. Throughput and Priority

The workflow is not a queue — it's a priority-ordered pipeline. `GAP_ANALYSIS_FILL_LIST.md` §6 defines the fill sequence; user-facing requests can jump the queue but must still pass all stages. The bottleneck is review, not drafting — batches are sized so review remains tractable (≤10 files per batch for L2/L3 content, ≤20 for L1).
