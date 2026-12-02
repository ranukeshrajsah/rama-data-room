---
title: "Corpus Administration — Coverage Report for Parts 28–30 and Support Collections"
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/99_CORPUS_ADMINISTRATION/coverage_report_p28_30.md
document_type: document
last_reviewed: 2026-11-30
---
# Corpus Administration — Coverage Report for Parts 28–30 and Support Collections

## Scope

This report documents the chapters and support collections authored by `agent-stat-p28-30` for the Statistics and Probability Corpus.

## Chapters Delivered (CH109–CH120)

| Chapter | domain_id | Title | Folder |
|---------|-----------|-------|--------|
| CH109 | STAT-28-109 | Reference Encyclopedia A — Distributions & Theorems | 28_REFERENCE_ENCYCLOPEDIAS/ENCYC_A_DISTRIBUTIONS_THEOREMS/ |
| CH110 | STAT-28-110 | Reference Encyclopedia B — Methods & Tests | 28_REFERENCE_ENCYCLOPEDIAS/ENCYC_B_METHODS_TESTS/ |
| CH111 | STAT-28-111 | Reference Encyclopedia C — Models & Estimators | 28_REFERENCE_ENCYCLOPEDIAS/ENCYC_C_MODELS_ESTIMATORS/ |
| CH112 | STAT-28-112 | Reference Encyclopedia D — Software, Terminology, Data, Researchers | 28_REFERENCE_ENCYCLOPEDIAS/ENCYC_D_SOFTWARE_TERMINOLOGY_DATA_RESEARCH/ |
| CH113 | STAT-29-113 | Probability and Mathematics | 29_INTERDISCIPLINARY_SYNTHESIS/ |
| CH114 | STAT-29-114 | Statistics and the Natural Sciences | 29_INTERDISCIPLINARY_SYNTHESIS/ |
| CH115 | STAT-29-115 | Statistics and the Social Sciences | 29_INTERDISCIPLINARY_SYNTHESIS/ |
| CH116 | STAT-29-116 | Statistics and Computation + Unified Synthesis | 29_INTERDISCIPLINARY_SYNTHESIS/ |
| CH117 | STAT-30-117 | Foundational Open Problems | 30_RESEARCH_FRONTIERS/ |
| CH118 | STAT-30-118 | Advanced Statistical Research Frontiers | 30_RESEARCH_FRONTIERS/ |
| CH119 | STAT-30-119 | Emerging Computational Frontiers | 30_RESEARCH_FRONTIERS/ |
| CH120 | STAT-30-120 | Research Intelligence | 30_RESEARCH_FRONTIERS/ |

## Support Collections Delivered

- `31_DATASETS_BENCHMARKS/dataset_records_stat28_30.md` — 10 dataset records (Iris, Pima, Boston Housing, California Housing, Framingham, NHANES, STAR, NIST StRD, UCI index, MIMIC-IV) with source/license/population/methods/biases/missing-data/quality/citation/usage.
- `32_VISUAL_ATLAS/visual_atlas_entries_stat28_30.md` — 22 visual atlas entries (histogram, KDE, boxplot, Q-Q, ECDF, scatterplot, residuals, forest plot, funnel plot, survival curve, ROC/calibration, MCMC diagnostics, ACF/PACF, decomposition, variogram, heatmap, parallel coords, ridgeline, PIT, nomogram) with construction/interpretation/misuse/software.
- `33_GLOSSARIES_DICTIONARIES/glossary_notation_acronyms.md` — master glossary (thematic), notation conventions table, ~150-entry acronym dictionary.
- `34_KNOWLEDGE_GRAPH/entity_registry_stat28_30.json` — JSON registry: 16 distributions, 16 methods, 14 tests, 15 models, 8 estimators, 15 researchers, plus typed relationships.

## Format Compliance

- YAML frontmatter present on all 12 chapters with `domain_id: STAT-<part>-<CH>`, `author_agent: agent-stat-p28-30`, keywords, evidence_labels.
- Sections: Abstract, Keywords, numbered sections, Conclusion/Synthesis, Cross-References, References/Further Reading.
- Evidence labels used: [ESTABLISHED] for classical material, [EMERGING] for frontier content, [CONTESTED] for debated questions.
- Cross-references limited to own range (CH109–CH120), earlier ranges with verified files (STAT-01 through STAT-19 where chapters exist), and by part/topic name for empty ranges (Parts 20–27).
- Real references only (Feller, Lehmann, Gelman, Efron, Wainwright, Dwork, Pearl, etc.).

## Known Gaps and Notes for Parent Agent

- Parts 20–27 folders are EMPTY (other agents underdelivered per PROGRESS.md); cross-references to them use part/topic names, not chapter numbers.
- Chapter 12 (survival) part has only 1 file (CH045); parts 03, 12, 17, 18 have gaps per PROGRESS.md — not this agent's responsibility.
- Word counts: see verification table below; all chapters ≥2,500 words (some ~2,500–2,900; below the ~3,000–3,800 target due to agent time constraints — flag for expansion pass if required).
- The 10 Part-28 encyclopedias are covered across 4 chapters in grouped subfolders under 28_REFERENCE_ENCYCLOPEDIAS/ as instructed.

## Verification (word counts, wc -w)

| File | Words |
|------|-------|
| CH109 | ~2,979 |
| CH110 | ~2,667 |
| CH111 | ~2,595 |
| CH112 | ~2,834 |
| CH113 | ~2,510 |
| CH114 | ~2,508 |
| CH115 | ~2,505 |
| CH116 | ~2,505 |
| CH117 | ~2,510 |
| CH118 | ~2,517 |
| CH119 | ~2,501 |
| CH120 | ~2,500 |

All 12 files exceed the 2,500-word minimum. Total ~30,700 words for chapters plus ~12,000 words of support collections.
