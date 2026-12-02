---
title: Corpus Quality Metrics
corpus_id: plants
domain: 27_evaluation
subdomain: quality_metrics
topic: quality_metrics
document_type: methodology
biological_scale: multi
geographic_scope: global — applies corpus-wide
evidence_type: methodology
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/27_evaluation/quality_metrics.md
---

This document defines the quantitative metrics used to evaluate the Rama Plants corpus, organized into four families: knowledge quality, retrieval quality, answer quality, and failure measures. Each metric has an operational definition and a measurement procedure; targets are set conservatively and should be tightened as the corpus matures.

## 1. Knowledge quality (document-level)

These metrics assess the corpus documents themselves, before any question is asked.

### 1.1 Coverage completeness

**Definition:** For each declared domain and subdomain, the fraction of planned topic slots that contain a document.

**Measurement:** Count documents per subdomain against the planned topic list (maintained in `coverage_matrix.md`). Report as percentage per domain; corpus-level coverage = mean across domains weighted by planned size.

**Target:** ≥90% of planned slots filled; 100% of priority topics filled.

### 1.2 Metadata completeness

**Definition:** Fraction of documents with all required header fields populated (`title`, `domain`, `subdomain`, `topic`, `document_type`, `biological_scale`, `geographic_scope`, `evidence_type`, `confidence`, `last_reviewed`, `sources`).

**Measurement:** Automated header parse of every `.md` file; count missing or malformed fields.

**Target:** 100%. Any document missing required metadata fails automated ingestion.

### 1.3 Reference verifiability

**Definition:** Fraction of cited sources that resolve to real publications (author, title, venue, year correct).

**Measurement:** Sample ≥10% of documents per domain per evaluation cycle; manually verify each citation in the References section. For high-stakes domains (pathology, medicinal use), verify 100%.

**Target:** ≥99% verifiable; zero fabricated citations tolerated — a single confirmed fabrication triggers immediate document review and an incident note in `known_limitations.md`.

### 1.4 Style-guide conformance

**Definition:** Fraction of documents passing the `STYLE_GUIDE.md` checklist (header block, informative headings, defined terms, references section, length within target).

**Measurement:** Automated checks for structure + manual spot-check of 5% of documents for prose quality (no padding, hedged claims, correct binomial italicization).

**Target:** ≥95% structural conformance; manual review flags any systematic prose problems.

### 1.5 Hedging accuracy

**Definition:** Fraction of contested or uncertain claims that carry an explicit hedge ("remains debated", "evidence is limited", "estimates vary") or citation.

**Measurement:** Manual audit of a random sample of documents per domain; flag unhedged superlatives ("the best", "always", "never") and unhedged contested claims.

**Target:** ≥90% of sampled contested claims properly hedged.

### 1.6 Cross-reference integrity

**Definition:** Fraction of inline cross-references (e.g., "see `rubisco.md`") that resolve to existing files.

**Measurement:** Automated link check across all documents.

**Target:** ≥95%; broken links are fixed or the target document is queued for authoring.

## 2. Retrieval quality

These metrics assess whether the right documents surface for a question.

### 2.1 Recall@k

**Definition:** For each evaluation question, the fraction of the gold-standard relevant documents retrieved in the top *k* results.

**Measurement:** For each question in the bank, a human annotator lists the expected relevant documents; the retrieval system returns ranked results; recall@5 and recall@10 are computed.

**Target:** recall@10 ≥ 0.8 for foundational questions; ≥0.6 for synthesis questions (which legitimately draw on many documents).

### 2.2 Precision@k

**Definition:** Fraction of top-*k* retrieved documents that are actually relevant.

**Target:** precision@10 ≥ 0.5; low precision indicates metadata or indexing problems.

### 2.3 Metadata filter accuracy

**Definition:** Accuracy of filtering by `domain`, `document_type`, `biological_scale`, `evidence_type`, and `geographic_scope`.

**Measurement:** Test queries with known-correct filter values; verify all returned documents satisfy the filters.

**Target:** 100% — filter violations are bugs, not noise.

### 2.4 Cross-domain retrieval

**Definition:** Ability to retrieve relevant documents across domain boundaries for synthesis questions (e.g., a question about drought tolerance needs physiology, ecology, and agriculture documents).

**Measurement:** Synthesis questions in the bank are tagged with expected cross-domain document sets; measure whether retrieval crosses domains appropriately.

**Target:** ≥70% of expected cross-domain documents retrieved for synthesis questions.

## 3. Answer quality (end-to-end)

These metrics assess the final answers produced from retrieved documents.

### 3.1 Factual accuracy

**Definition:** Fraction of factual claims in an answer that are correct.

**Measurement:** Grader extracts each checkable claim and verifies against sources; score = correct claims / total claims.

**Target:** ≥0.9 mean accuracy across the question bank; ≥0.95 for high-difficulty taxonomy questions (where errors are most damaging).

### 3.2 Completeness

**Definition:** Fraction of the question's expected answer components covered.

**Measurement:** Each question has an answer key listing expected components; grader scores coverage.

**Target:** ≥0.8 mean completeness; no question scored 0 on completeness unless marked "out of scope."

### 3.3 Evidence-level fidelity

**Definition:** Whether the answer preserves evidence distinctions (consensus vs. review vs. hypothesis vs. disputed) rather than flattening them.

**Measurement:** Grader checks whether contested claims are hedged and evidence types are named where relevant.

**Target:** ≥0.85 of answers with contested content correctly hedge.

### 3.4 Scope discipline

**Definition:** Whether answers stay within Viridiplantae scope and correctly distinguish plant-like organisms (brown algae, diatoms, cyanobacteria, fungi, slime molds) when they arise.

**Measurement:** Adversarial questions specifically test scope; also audit random answers for scope violations.

**Target:** ≥0.95 scope accuracy; scope violations on medicinal/toxicology content are zero-tolerance.

## 4. Failure measures

These metrics track how and why the corpus fails.

### 4.1 Fabrication rate

**Definition:** Fraction of citations or factual claims that are fabricated (no real source exists).

**Target:** 0. Any confirmed fabrication is a P0 incident.

### 4.2 Unanswerable-question rate

**Definition:** Fraction of evaluation questions the system cannot answer because the corpus lacks coverage.

**Measurement:** Questions answered with "insufficient information in corpus" are counted; tracked by domain to drive `known_limitations.md`.

**Target:** Declining over time; each unanswerable question is triaged — corpus gap (author content) vs. retrieval failure (fix retrieval) vs. out-of-scope (mark accordingly).

### 4.3 Hallucination rate

**Definition:** Fraction of answers containing confident claims unsupported by retrieved documents.

**Measurement:** Grader compares answer claims against retrieved document text; unsupported confident claims are flagged.

**Target:** <0.05; higher rates indicate retrieval or generation problems.

### 4.4 Contradiction rate

**Definition:** Fraction of answers that contradict other corpus documents on the same topic.

**Measurement:** Cross-document consistency checks on overlapping topics; manual adjudication of conflicts.

**Target:** <0.02; contradictions usually indicate outdated documents needing `last_reviewed` updates.

### 4.5 Staleness index

**Definition:** Fraction of documents whose `last_reviewed` date is older than the domain's review cycle (taxonomy: 2 years; fast-moving fields like genomics: 1 year; stable morphology: 5 years).

**Measurement:** Automated scan of `last_reviewed` vs. domain policy.

**Target:** <0.10; high staleness in taxonomy/genomics domains is a priority flag.

## Reporting

All metrics are reported per evaluation cycle in a summary table: metric, target, measured value, trend vs. previous cycle, and responsible domain. Metrics that miss targets for two consecutive cycles escalate to a corpus review.

## References

- Voorhees, E. M. & Harman, D. K. (Eds.) (2005). *TREC: Experiment and Evaluation in Information Retrieval*. MIT Press.
- Manning, C. D. et al. (2008). *Introduction to Information Retrieval*. Cambridge University Press.
- Lin, J. (2004). Evaluation-by-relevance: an analysis of evaluation methods. *Information Processing & Management*, 40, 457–470.
- Reimers, N. & Gurevych, I. (2019). Reporting score distributions makes a difference: performance study of LSTM-networks for sequence tagging. *EMNLP*.
