---
domain_id: AIIS-99-COVERAGE
title: Corpus Coverage Report
author_agent: agent-support-collections
status: draft
created: 2026-11-29
last_updated: 2026-11-29
keywords: [coverage, chapter counts, division status]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/99_CORPUS_ADMINISTRATION/coverage_report.md
document_type: document
last_reviewed: 2026-11-29
---

# Corpus Coverage Report

Snapshot of chapter production across all divisions as of 2026-11-29. Chapter files use `CH###_TOPIC.md` naming with globally unique numbers managed by the orchestrator. Target: ~150 chapters, ~500,000 words.

## Division-by-Division Status

| Division | Folder | Chapters Present | Target Range (MASTER_INDEX) | Status |
|----------|--------|------------------|------------------------------|--------|
| 01 | 01_FOUNDATIONS_OF_AI | 5 | CH001–CH005 | In progress |
| 02 | 02_MATHEMATICAL_COMPUTATIONAL_FOUNDATIONS | 5 | CH006–CH010 | In progress |
| 03 | 03_CLASSICAL_SYMBOLIC_AI | 5 | CH011–CH015 | In progress |
| 04 | 04_MACHINE_LEARNING | 7 | CH016–CH020 | In progress |
| 05 | 05_DEEP_LEARNING_NEURAL_NETWORKS | 5 | CH021–CH024 | In progress |
| 06 | 06_GENERATIVE_AI_FOUNDATION_MODELS | 5 | CH025–CH028 | In progress |
| 07 | 07_NATURAL_LANGUAGE_SPEECH_INTELLIGENCE | 5 | CH029–CH031 | In progress |
| 08 | 08_COMPUTER_VISION_PERCEPTION | 5 | CH032–CH034 | In progress |
| 09 | 09_KNOWLEDGE_REPRESENTATION_REASONING | 5 | CH046–CH050 | In progress |
| 10 | 10_AUTONOMOUS_AGENTS_MULTI_AGENT | 5 | CH051–CH055 | In progress |
| 11 | 11_ROBOTICS_EMBODIED_INTELLIGENCE | 5 | CH056–CH060 | In progress |
| 12 | 12_COMPUTATIONAL_INTELLIGENCE_OPTIMIZATION | 2 | CH021–CH024 (shared batch 2) | Early |
| 13 | 13_DATA_SCIENCE_KNOWLEDGE_DISCOVERY | 5 | CH061–CH065 | In progress |
| 14 | 14_INFORMATION_THEORY_INFORMATION_SCIENCE | 3 | CH066–CH070 | In progress |
| 15 | 15_INFORMATION_ORGANIZATION_KNOWLEDGE_STRUCTURES | 5 | CH071–CH075 | In progress |
| 16 | 16_INFORMATION_RETRIEVAL_SEARCH | 5 | CH076–CH080 | In progress |
| 17 | 17_DATABASES_DATA_ENGINEERING_INFORMATION_SYSTEMS | 5 | CH081–CH085 | In progress |
| 18 | 18_KNOWLEDGE_MANAGEMENT_DIGITAL_LIBRARIES | 5 | CH086–CH090 | In progress |
| 19 | 19_HUMAN_COMPUTER_INTERACTION_HUMAN_CENTERED_AI | 5 | CH091–CH095 | In progress |
| 20 | 20_AI_INFRASTRUCTURE_SYSTEMS_ENGINEERING | 5 | CH096–CH100 | In progress |
| 21 | 21_AI_EVALUATION_RELIABILITY_SAFETY | 5 | CH101–CH105 | In progress |
| 22 | 22_AI_ETHICS_LAW_GOVERNANCE_SOCIETY | 4 | CH106–CH110 | In progress |
| 23 | 23_APPLIED_AI_DOMAIN_INTELLIGENCE | 6 | CH111–CH115 | In progress |
| 24 | 24_RESEARCH_FRONTIERS_HISTORY_FUTURE | 1 | CH116–CH120 | Early |
| 25 | 25_SPECIALIZED_SUBCORPORA | 0 CH files; 15 subdirectories seeded | CH121–CH135 | Subcorpus scaffolding in place |
| 26 | 26_REFERENCE_COLLECTIONS | 5 | CH136–CH140 | In progress |
| 27 | 27_CROSS_DISCIPLINARY_INTEGRATION | 3 | CH141–CH143 | In progress |
| 29 | 29_GLOSSARIES_DICTIONARIES | 0 | CH144–CH146 (per index) | Not started |

## Support Collections Status

| Directory | Status | Contents |
|-----------|--------|----------|
| 28_KNOWLEDGE_GRAPH | **Seeded** | `entities/` (2 YAML registries, ~95 entities), `relationships/` (100 relationship records) |
| 30_RESEARCH_ARCHIVE | **Seeded** | `foundational_papers.md` (~50 entries), `standards.md` (~25 standards) |
| 31_CASE_STUDIES_APPLICATIONS | **Seeded** | 10 case-study markdown files |
| 32_OPEN_PROBLEMS_RESEARCH_AGENDA | **Seeded** | `open_problems.md` (~24 division sections + cross-cutting) |
| 99_CORPUS_ADMINISTRATION | **Seeded** | This file + `source_registry.md` + `version_history.md` |

## Totals

- **Numbered chapters present:** ~114 CH files across divisions 01–27 (counts per folder; 25_SPECIALIZED_SUBCORPORA has 15 subdirectories but no CH files yet; 29 has none).
- **Support collection files:** ~16 files across 28/30/31/32/99.
- **Estimated coverage:** ~76% of target chapter count (~114/150), with division 24 and subcorpora lagging.

## Gaps and Risks

- **Division 24** has only 1 chapter vs. target ~5 — needs priority.
- **Division 25 subcorpora** are directory-scaffolded but no CH files exist — each subcorpus needs content generation.
- **Division 29** (glossaries) not started.
- **Chapter numbering** — verify all CH numbers match MASTER_INDEX ranges; no collisions detected in file listing.
- **Cross-references** — chapters reference `AIIS-XX-NNN` IDs; validation against MASTER_INDEX needed once all batches complete.

## Next Actions

1. Prioritize division 24 and 29 to close chapter-count gap.
2. Generate CH files for 25_SPECIALIZED_SUBCORPORA subdirectories.
3. Run word-count audit per chapter (target 3,300–4,500 words).
4. Validate all cross-references and domain_ids.
5. Update this report after each batch completion.
