---
title: Corpus Evaluation Protocol
corpus_id: plants
domain: 27_evaluation
subdomain: evaluation_protocol
topic: evaluation_protocol
document_type: methodology
biological_scale: multi
geographic_scope: global — applies to the entire corpus
evidence_type: methodology
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/27_evaluation/evaluation_protocol.md
---

This document defines how the Rama Plants corpus is evaluated: which question sets are used, how answers are generated and graded, how citations are checked, and how results feed back into corpus improvement. It complements `question_bank.md`, `quality_metrics.md`, `coverage_matrix.md`, and `known_limitations.md`.

## Evaluation goals

The corpus is evaluated against four goals drawn from the corpus charter:

1. **Factual accuracy** — answers must be scientifically correct and consistent with cited sources.
2. **Coverage** — the corpus must answer questions across all declared domains at acceptable depth.
3. **Retrievability** — relevant documents must be findable through metadata and cross-references.
4. **Epistemic honesty** — uncertainty, disagreement, and evidence levels must be preserved, not flattened.

## Evaluation question sets

Three question sets are maintained:

### Set A — Question bank (`question_bank.md`)

The master bank of ~200 categorized questions spanning all domains and difficulty levels. Used for full-corpus evaluation runs.

### Set B — Regression set

A fixed subset (~30 questions) re-run after every corpus update. Any degradation in accuracy or completeness on this set blocks release of the update.

### Set C — Adversarial set

Questions designed to expose failure modes: ambiguous queries, questions requiring distinction between similar taxa (e.g., *Equisetum* vs. *Equisetophyta* usage), questions where the correct answer is "evidence is limited," questions conflating traditional use with clinical evidence, and questions about non-plant "plant-like" organisms (brown algae, cyanobacteria, slime molds) where the corpus must correctly distinguish scope.

## Running an evaluation

### Procedure

1. Select the question set (A for full run, B for regression, C for adversarial).
2. For each question, retrieve candidate documents using the retrieval system under test (metadata search, full-text search, or the Rama knowledge interface).
3. Generate an answer using the retrieved documents only — the evaluator must not inject outside knowledge.
4. Grade the answer against the rubric below.
5. Record the score, the documents used, and any failure notes.
6. Aggregate scores by domain and difficulty; compare against previous runs and against the quality metrics in `quality_metrics.md`.

### Grading rubric

Each answer is graded on a 0–2 scale for each criterion:

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| Correctness | Factually wrong or unsupported | Mostly correct with minor errors | Correct and well-supported |
| Completeness | Misses the core of the question | Partially answers | Fully answers with appropriate depth |
| Evidence handling | Overstates certainty or ignores disagreement | Mentions uncertainty vaguely | Explicitly distinguishes consensus from debate, cites evidence levels |
| Scope | Confuses Viridiplantae with non-plants or misapplies taxonomy | Minor scope slips | Correctly scoped to green plants; distinguishes look-alikes |
| Citation | Fabricated or absent citations | Citations present but unverifiable | Real, verifiable citations used appropriately |

An answer passes if it scores ≥2 on Correctness, ≥1 on all others, and ≥3 on Evidence handling for synthesis questions.

## Citation checking

Because fabricated citations are the corpus's highest-severity failure mode (per `CORPUS_CHARTER.md`), every evaluation run includes a citation audit:

1. Extract all citations from generated answers.
2. Verify each against `28_sources_and_references/` (once populated) or against external databases (CrossRef, PubMed, Google Scholar).
3. Flag unverifiable citations as failures regardless of answer quality.
4. Track citation error rate as a standing quality metric.

## Interpreting results

- Domain-level scores are mapped onto `coverage_matrix.md` status values (empty / scaffold / partial / substantial / comprehensive).
- Persistent failures on a domain trigger review of that domain's documents and possible re-authoring.
- Adversarial-set failures are triaged individually; repeated failure modes become new adversarial questions.
- All evaluation results are recorded with date, question set version, and grader identity (human or automated) for auditability.

## Grader requirements

Human graders must have graduate-level botanical training. Automated grading (LLM-as-judge) is permitted for triage but must be spot-checked by humans at ≥10% sampling, with agreement rates reported.

## References

- Rao, A. S. & Fränken, J.-P. (2003). Benchmarking question answering systems. *Proceedings of EACL*.
- Voorhees, E. M. (2001). The philosophy of information retrieval evaluation. In *Evaluation of Cross-Language Information Retrieval Systems*.
- Lin, J. (2004). Evaluation-by-relevance: an analysis of evaluation methods. *Information Processing & Management*, 40, 457–470.
