---
domain_id: AIIS-99-VERSIONS
title: Version History
author_agent: agent-support-collections
status: draft
created: 2026-11-29
last_updated: 2026-11-29
keywords: [version history, changelog, corpus administration]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/99_CORPUS_ADMINISTRATION/version_history.md
document_type: document
last_reviewed: 2026-11-29
---

# Version History

## v0.1 — Initial Corpus Build (2026-11-29)

**Phase 1 — Structure and Specification (pre-existing):**
- Corpus architecture established: 24 divisions + support directories
- `00_CORPUS_ARCHITECTURE/SPECIFICATION.md` — authoritative design document
- `00_CORPUS_ARCHITECTURE/MASTER_INDEX.md` — chapter numbering scheme
- Chapter files generated across divisions 01–27 (various batches)

**Phase 2 — Support Collections (this agent, 2026-11-29):**

### 28_KNOWLEDGE_GRAPH
- Created `entities/entities_ai_div01_14.yaml` — ~50 core AI entities (divisions 01–14)
- Created `entities/entities_infosci_div15_24.yaml` — ~45 info-science and cross-cutting entities (divisions 15–24)
- Created `relationships/core_relationships.yaml` — 100 relationship records covering architecture composition, model lineage, IR/search, semantic web, datasets, governance, and applied AI
- Entity types follow SPECIFICATION.md knowledge model; division assignments cross-checked against division map

### 30_RESEARCH_ARCHIVE
- Created `foundational_papers.md` — ~50 curated primary sources across AI history, deep learning, NLP, IR, knowledge representation, and information science
- Created `standards.md` — ~25 standards across W3C Semantic Web, library/information organization, preservation, AI governance, and law

### 31_CASE_STUDIES_APPLICATIONS
- Created 10 case-study files (~800–950 words each):
  - `rag_in_production.md` — RAG architecture and deployment patterns
  - `netflix_recommendations.md` — large-scale recommender systems
  - `alphago_alphazero.md` — reinforcement learning milestones
  - `gpt_chatgpt_deployment.md` — LLM consumer deployment
  - `google_search_ranking.md` — IR evolution (PageRank → BERT → generative)
  - `medical_imaging_retinopathy.md` — medical AI deployment and generalization gap
  - `fraud_detection_payments.md` — real-time adversarial ML
  - `llm_customer_support.md` — LLM automation and its limits (Klarna)
  - `predictive_maintenance.md` — industrial IoT and prognostics (Rolls-Royce)
  - `content_moderation.md` — platform-scale trust and safety

### 32_OPEN_PROBLEMS_RESEARCH_AGENDA
- Created `open_problems.md` — ~24 division-organized sections covering known/uncertain/untested/limitations/research paths, plus cross-cutting problems (~3,500 words)

### 99_CORPUS_ADMINISTRATION
- Created `coverage_report.md` — division-by-division chapter counts and status
- Created `source_registry.md` — tier-1/2 source families and policy compliance
- Created `version_history.md` — this file

## Known Issues and Follow-ups

- **Knowledge graph validation needed** — entity IDs should be validated against chapter cross-references; some relationships use extended vocabulary beyond the spec's sample list (e.g., `has_limitation`, `queries`, `used_by`, `precedes` was replaced with `is_a`).
- **Chapter count gap** — division 24 (1 chapter) and division 29 (0) lag; subcorpora need CH files.
- **Case study depth** — current files are ~800–950 words; target range is 800–1,500. Some could be expanded with more technical detail as chapters mature.
- **Open problems granularity** — sections are division-level; may need sub-division breakdown as corpus grows.
- **Source registry expansion** — non-English and domain-specific sources underrepresented.

## Change Log Convention

Future updates should append entries here with:
- Date
- Agent name
- Files added/modified
- Summary of changes
- Any breaking changes to IDs or structure
