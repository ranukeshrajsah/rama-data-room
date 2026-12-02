---
domain_id: AIIS-99-SOURCES
title: Source Registry
author_agent: agent-support-collections
status: draft
created: 2026-11-29
last_updated: 2026-11-29
keywords: [sources, citations, tier-1, tier-2, provenance]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/99_CORPUS_ADMINISTRATION/source_registry.md
document_type: document
last_reviewed: 2026-11-29
---

# Source Registry

Tier classification for sources used across the corpus, per SPECIFICATION.md source policy. Tier-1 = peer-reviewed papers, foundational books, official standards/specs, official documentation. Tier-2 = reputable surveys, official reports, well-documented engineering publications, major reference works.

## Tier-1 Source Families

### Foundational AI Papers
- **NeurIPS / ICML / ICLR proceedings** — deep learning, RL, NLP, generative models
- **Nature / Science / Nature Machine Intelligence / Nature Medicine** — high-impact AI results (AlphaGo, AlphaZero, AlphaFold, medical AI)
- **JMLR / JACM / IEEE TPAMI / IEEE TKDE** — machine learning theory and methods
- **ACL / EMNLP / NAACL / SIGIR / WWW** — NLP, IR, information science
- **CVPR / ICCV / ECCV** — computer vision
- **arXiv** (selected, for frontier-model technical reports and recent work) — used when no peer-reviewed version exists; flagged as preprint

### Foundational Books
- Russell & Norvig, *Artificial Intelligence: A Modern Approach*
- Bishop, *Pattern Recognition and Machine Learning*
- Goodfellow, Bengio & Courville, *Deep Learning*
- Jurafsky & Martin, *Speech and Language Processing*
- Manning, Raghavan & Schütze, *Introduction to Information Retrieval*
- Baeza-Yates & Ribeiro-Neto, *Modern Information Retrieval*
- Hitzler, Krötzsch & Rudolph, *Foundations of Semantic Web Technologies*
- Rowley, *Organizing Knowledge*
- Salton & McGill, *Introduction to Modern Information Retrieval*

### Standards and Specifications
- **W3C Recommendations** — RDF, RDFS, OWL, SPARQL, SKOS, PROV-O, SHACL
- **ISO/IEC** — 42001 (AI management), 23894 (AI risk), 14721 (OAIS), 25964 (thesauri), 21127 (CIDOC CRM)
- **NIST** — AI RMF 1.0, AI 600-1 (GenAI Profile), SP 800-53
- **IFLA** — FRBR, RDA, ISBD, LRM
- **Library of Congress** — MARC21, PREMIS, METS
- **EU** — AI Act (Regulation 2024/1689), GDPR
- **schema.org** — living vocabulary standard

### Official Reports and Frameworks
- NIST AI Risk Management Framework documentation
- OECD AI Principles
- IEEE 7000 series standards
- Company engineering publications (Google, Meta, Netflix, DeepMind, OpenAI system cards)

## Tier-2 Source Families

### Surveys and Reviews
- *ACM Computing Surveys*, *Foundations and Trends in IR/ML*, *IEEE Access*
- Annual Review of Linguistics, Annual Review of Statistics
- arXiv survey papers (flagged as surveys, not primary research)

### Industry and Applied Reports
- McKinsey, Gartner, IDC AI reports (for market/deployment context only — not technical claims)
- Company engineering blogs and technical talks (Netflix, Google, Meta, Uber, Stripe)
- Conference proceedings: KDD, RecSys, MLSys, FAT* (Fairness, Accountability, Transparency)

### Reference Works
- Encyclopedia of Machine Learning and Data Mining
- Springer Handbook of Information Science
- Synthesis lectures (Morgan & Claypool)

## Source Policy Compliance Notes

- **No fabricated citations.** All references in corpus files are real, verifiable works. Where details are uncertain (e.g., exact page numbers, some vendor metrics), the citation notes flag the uncertainty.
- **Preprints flagged.** arXiv papers are cited as arXiv with year; where a peer-reviewed version exists, both are noted.
- **Vendor claims flagged.** Company-reported metrics (Klarna, Netflix, Google) are explicitly marked as vendor claims, not independently verified.
- **Contested items marked.** Disputed claims (AGI timelines, RLHF alignment quality, fairness tradeoffs) carry `[CONTESTED]` labels.
- **Historical items marked.** Foundational works whose interpretation has evolved carry `[HISTORICAL]` labels.

## Gaps

- Division 24 (Research Frontiers) needs more recent survey sources as chapters mature.
- Division 25 subcorpora will need domain-specific source lists as they develop.
- Non-English sources are underrepresented; multilingual AI literature needs expansion.
