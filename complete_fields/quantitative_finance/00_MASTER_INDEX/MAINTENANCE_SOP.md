---
title: "Maintenance SOP — Corpus Stewardship"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/00_MASTER_INDEX/MAINTENANCE_SOP.md
document_type: document
last_reviewed: 2026-11-30
owner: "corpus maintainer (single-writer discipline; see §6)"
cadence: "continuous for batches; formal review weekly during active expansion, monthly otherwise."
---
# Maintenance SOP — Corpus Stewardship

**RQFI Corpus — Master Index Supplement**
**Owner:** corpus maintainer (single-writer discipline; see §6)
**Cadence:** continuous for batches; formal review weekly during active expansion, monthly otherwise.

---

## 1. Scope

This SOP governs all changes under `quantitative_finance/`: new files, edits to existing files, renames, merges, deletions (including scaffold directories), and updates to index/registry/architecture documents. It exists because the corpus is consumed by an AI platform whose retrieval quality depends on filename uniqueness, consistent conventions, and accurate metadata.

## 2. File Lifecycle

### 2.1 Creation

A new file enters the corpus only through the intake checklist:

1. **Topic justification** — the topic is absent or under-covered per `GAP_ANALYSIS_FILL_LIST.md`; record the gap ID in the file's header line (`Fills: G-xx`).
2. **Slot assignment** — the file is assigned a two-digit index within its division. Indices are *positional*, not semantic; gaps in numbering are acceptable, collisions are not.
3. **Naming** — conforms to `07_NAMING_CONVENTIONS.md` (lowercase snake_case for knowledge divisions; reserved exceptions grandfathered).
4. **Header block** — every file begins with: title, corpus line (`RQFI — <Division>`), `Status:` marker, `Fills:`/`Supersedes:`/`See also:` lines as applicable, and a word-count line maintained by the writer.
5. **Registration** — update, in the same commit: the division's `00_DIVISION_OVERVIEW` topic list, `DIVISION_COVERAGE_MATRIX.md` counts, `CORPUS_STATISTICS_DASHBOARD.md`, `42_PROGRESS_REGISTRY` batch log, and `08_CROSS_REFERENCE_INDEX.md` if the file introduces cross-division concepts.

### 2.2 Editing

- Edits that change claims, formulas, or citations require re-verification against the evidence-grading scheme (`EVIDENCE_GRADING.md`): a `sourced` claim needs its citation intact; a `derived` claim needs its derivation steps preserved.
- Formula edits must keep LaTeX parseable: balanced `$...$`, `$$...$$` for displays, `\left/\right` pairs closed.
- Status lines are updated when depth changes (Overview → Partial → Deep → Complete).

### 2.3 Merge / Rename / Delete

- **Merge** (e.g., the Division 12 duplicate block): the surviving file absorbs content; the retired file is replaced by a one-line redirect stub (`# Moved → <new path>`) rather than deleted, preserving inbound links for one full release cycle.
- **Rename** follows §4 of the naming doc; a `git mv` plus a stub redirect is the standard pattern.
- **Delete** is permitted only for empty scaffold directories and redirect stubs older than one cycle. Never delete content-bearing files without a merge record in `43_VERSION_HISTORY/CHANGELOG.md`.

## 3. Batch Discipline

Work proceeds in declared batches (see `42_PROGRESS_REGISTRY/AGENT_BATCH_HISTORY.md`). Rules:

1. One batch = one topic cluster or one gap-fill wave; never mix unrelated divisions in a batch unless the batch is explicitly "consolidation."
2. A batch is not "done" until its registry entry lists: files added/merged/retired, word deltas, gap IDs closed, and remaining gaps discovered.
3. Batches touching >3 divisions require an explicit note in `MASTER_INDEX.md` §5 statistics.
4. Failed or abandoned batches are logged with reason — the history log is append-only.

## 4. Index Maintenance

`MASTER_INDEX.md` is the human entry point and is updated at three triggers: (a) end of each batch; (b) any status change of a division; (c) monthly regardless. Its division table must match `DIVISION_COVERAGE_MATRIX.md`; when they disagree, the matrix wins (it is generated from disk) and the index is corrected.

The older `42_PROGRESS_REGISTRY/CORPUS_PROGRESS.md` and `01_CORPUS_ARCHITECTURE/MASTER_BLUEPRINT.md` contain pre-expansion statistics and are retained as historical documents — do not "fix" them retroactively; supersede with dated successor files instead.

## 5. Quality Gates per Change

Minimum bar for any commit touching the corpus:

- [ ] `node`-irrelevant (pure markdown) but **lint for**: unbalanced math delimiters, broken relative links, filenames with spaces or uppercase in canonical divisions.
- [ ] New file ≥ 800 words unless it is a redirect stub or index.
- [ ] No new duplicate filename within a division (check `ls <dir> | sort | uniq -d` semantics — identical basenames across different index prefixes are also flagged for review).
- [ ] Cross-references resolve to real paths (spot-check 3 per file).
- [ ] Evidence grades present where the file makes empirical claims.

## 6. Concurrency

Single-writer rule: one agent/human edits the corpus at a time; parallel batches must target disjoint divisions and merge through the registry. The `JOBS`-style locking used elsewhere in the platform does not apply — this corpus is file-based; the protection is procedural (batch declarations) plus the weekly review.

## 7. Review Checklist (Weekly)

1. `find . -name "*.md" -newer <last-review-marker>` — enumerate changed files.
2. Verify every new file appears in its division overview and the coverage matrix.
3. Run the stub scan (`wc -w` < 800) — investigate each.
4. Check `GAP_ANALYSIS_FILL_LIST.md` for gaps closed or newly discovered.
5. Append a dated entry to `42_PROGRESS_REGISTRY` stats log and `43_VERSION_HISTORY/CHANGELOG.md`.
6. Confirm no `NN+1` scaffold directory gained content without a canonical-directory decision.

## 8. Escalation

Disputes about scope (does topic X belong in division A or B?) resolve by the boundary rules in `DIVISION_COVERAGE_MATRIX.md` §5; unresolved cases go to `41_QUALITY_AUDITS/` as a recorded decision with rationale, so future writers inherit the precedent.
