---
title: Versioning Strategy and Quality Gates
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/01_CORPUS_ARCHITECTURE/VERSIONING_AND_QUALITY_GATES.md
document_type: document
last_reviewed: 2026-11-30
status: "Normative; covers both corpus versioning and the quality gates that gate each version."
---
# Versioning Strategy and Quality Gates

**RQFI — Corpus Architecture**
**Status:** Normative; covers both corpus versioning and the quality gates that gate each version.

---

## Part I — Versioning Strategy

### 1. What Is Versioned

Two distinct versioning axes exist and must not be conflated:

| Axis | Object | Mechanism |
|---|---|---|
| **Corpus version** | The collection as a whole | Release tags (v0.1, v0.2, v1.0), changelog, milestone tracker |
| **File version** | Individual documents | In-file revision notes + changelog entries; no per-file version numbers in filenames |
| **World version** | The reality the corpus describes | As-of dates, vintages, regime markers (PIT framework) |
| **Claim version** | Individual assertions | Evidence grades (S/D/C/H) with upgrade/decay history |

### 2. Release Tags

Corpus releases follow the milestone tracker (`42_PROGRESS_REGISTRY/MILESTONE_TRACKER.md`):

- **v0.1 — Foundation:** all 30 divisions have overview + core topics; infrastructure stores initialized. (~current state)
- **v0.2 — Depth:** flagship topics in each division reach Deep status; L4/L5 layers populated; deduplication complete.
- **v1.0 — First Edition:** blueprint target met (~600k canonical words post-dedup), all quality gates green, retrieval index validated.

Each release gets: a changelog entry in `43_VERSION_HISTORY/CHANGELOG.md`, updated statistics dashboard, and a milestone-tracker status flip. Releases are *snapshots* — the corpus is continuously edited between them, but the tag marks a verified state.

### 3. File-Level Versioning Rules

- **No `_v2` filenames.** Version info lives in the file header (`Revised: 2026-XX-XX`) and the changelog.
- **Silent edits forbidden for graded claims.** Changing a Grade-S claim requires updating its citation; changing a Grade-C number requires new reproducibility metadata; changing an H to S requires the new evidence cited.
- **Supersession, not deletion.** When a file is replaced, the old content is either merged into the successor or preserved in git history — the changelog records the supersession chain.
- **Redirect stubs** bridge renames for one release cycle (per MAINTENANCE_SOP §2.3).

### 4. Changelog Discipline

`43_VERSION_HISTORY/CHANGELOG.md` entries follow this format:

```

## YYYY-MM-DD — <batch/milestone name>
- Added: <files> (<words>)
- Merged: <files> → <survivors>
- Revised: <files> (<reason>)
- Retired: <files> (<reason>)
- Gaps closed: G-xx, G-yy
- Gaps opened: G-zz
- Stats: <total files>, <total words>
```

The changelog is append-only and dated — it is the corpus's audit trail.

### 5. Snapshot Policy

At each release tag, a snapshot (archive copy or git tag) is taken. Between releases, the working tree is the live corpus. Snapshots exist so that "what did the corpus say when we answered query Q?" is always answerable — critical for an AI platform whose outputs may need reproduction.

---

## Part II — Quality Gates

### 6. Gate Definitions

Quality gates are pass/fail checks applied at defined points. A gate failure blocks the transition it guards.

| Gate | When applied | Criteria |
|---|---|---|
| **G-INTAKE** | Before drafting | Gap verified; slot assigned; naming compliant; prerequisites declared |
| **G-DRAFT** | Before review submission | Self-check list complete (MAINTENANCE_SOP §5); ≥800 words; header block present |
| **G-REVIEW-L2** | Derivation files | Every step verified; measure/convention pinned; no circular reasoning |
| **G-REVIEW-L3** | Model files | Assumptions + calibration + failure modes present; SDE/PDE spec complete |
| **G-REVIEW-L1** | Fact/regulatory files | Citations resolve; as-of dates present; conventions stated |
| **G-REVIEW-L4** | Code files | Matches L3 spec; inputs/outputs/deps stated; conceptually runnable |
| **G-REVIEW-L5** | Case files | Mechanism identified; info-at-T vs hindsight separated; corpus map present |
| **G-PUBLISH** | Before "live" | All 7 registration steps done (CURATION_WORKFLOW §5) |
| **G-BATCH** | End of batch | Registry entry complete; stats regenerated; no orphan files; no new collisions |
| **G-RELEASE** | Before version tag | All gates above green for batch content; division statuses updated; milestone criteria met; retrieval spot-checks pass |

### 7. Automated Checks (Runnable)

These checks can be scripted and should run per batch:

```bash
# Filename collisions within divisions
find . -name "*.md" | sed 's|.*/||' | tr 'A-Z' 'a-z' | sort | uniq -d

# Stub detection (<800 words, excluding redirects/indexes)
find . -name "*.md" -exec wc -w {} + | awk '$1<800 && $2!="total" && $2!~/MASTER|INDEX|OVERVIEW|CHANGELOG|README/'

# Unbalanced math delimiters (rough check)
grep -l '\$[^$]*$' --include='*.md' -r . | head

# Empty scaffold directories still present
find . -type d -empty

# Files missing header Status line
grep -rL 'Status:' --include='*.md' . | head -20
```

### 8. Audit-Level Gates (Periodic)

Beyond per-batch gates, `41_QUALITY_AUDITS` runs deeper checks per cycle:

- **Sampling audit:** 10% of files per division checked against evidence-grading (EVIDENCE_GRADING §6).
- **PIT audit:** regulated/empirical claims spot-checked for as-of dates and vintages.
- **Layer audit:** flagship topics checked for L1–L5 coverage completeness.
- **Duplication audit:** similarity scan for near-duplicate files (the Div 11/12 detector).
- **Retrieval audit:** sample queries per division verify top-k lands correctly (RETRIEVAL_ARCHITECTURE §8).

### 9. Gate Failure Handling

- **G-DRAFT/G-REVIEW failure:** file returns to draft with specific defect list; does not count toward batch word totals.
- **G-PUBLISH failure:** file is treated as unpublished; indexes must not reference it.
- **G-BATCH failure:** batch is not closed; defects logged in `OPEN_GAPS_REGISTER`.
- **G-RELEASE failure:** release tag is not applied; milestone stays at prior version; failure reasons logged.

### 10. Gate Metrics

Track per release: files added, gates passed first-time vs after revision, audit findings by severity, duplicate-file count, stub count, mean words/file by division. These metrics feed the milestone tracker and the statistics dashboard — quality is measured, not asserted.
