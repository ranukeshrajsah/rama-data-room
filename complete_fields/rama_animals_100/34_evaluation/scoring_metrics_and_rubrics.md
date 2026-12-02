---
title: Evaluation Metrics, Scoring Rubrics, and Quality Assurance
corpus_id: animals
domain: 34_evaluation
subdomain: metrics
topic: evaluation-metrics-rubrics
document_type: methodology
biological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/34_evaluation/scoring_metrics_and_rubrics.md
---

# Evaluation Metrics, Scoring Rubrics, and Quality Assurance

This document defines metrics and rubrics for evaluating the quality of corpus documents, species profiles, knowledge graph records, and question bank items. It also describes quality assurance procedures.

## Document quality metrics

### Metadata completeness

Score 0–5 based on completeness of the required metadata header:

- Title: 1 point
- Corpus ID: 1 point
- Domain: 1 point
- Subdomain: 1 point
- Document type: 1 point
- Biological scale: 1 point
- Geographic scope: 1 point
- Evidence type: 1 point
- Confidence: 1 point
- Last reviewed: 1 point
- Sources: 1 point

**Maximum score: 10**

### Content quality

- **Accuracy** (0–5): Are claims scientifically accurate? Are uncertain claims hedged?
- **Completeness** (0–5): Are all required sections present? Is information comprehensive?
- **Clarity** (0–5): Is the writing clear and well-organized? Are terms defined?
- **Depth** (0–5): Does the document explain mechanisms, not just facts?
- **Evidence** (0–5): Are claims supported by references? Is evidence level specified?
- **No fabrication** (0–5): Are there any fabricated citations, statistics, or claims?

**Maximum score: 30**

### Species profile completeness

For species profiles, score 0–2 for each of the 15 template sections (A–O):

- **Identification**: scientific name, authority, synonyms, common names, similar species
- **Classification**: taxonomic hierarchy, subspecies, clade placement
- **General description**: body form, size, mass, coloration, distinctive traits
- **Morphology and anatomy**: integument, skeleton, appendages, organ systems
- **Physiology**: nutrition, metabolism, respiration, circulation, excretion, thermoregulation
- **Genetics and evolution**: phylogenetic placement, evolutionary history, genetic characteristics
- **Life cycle and reproduction**: reproductive strategy, development, parental care
- **Behaviour and cognition**: feeding, movement, communication, social structure, cognition
- **Habitat and ecology**: habitat, biome, geographic range, environmental preferences
- **Ecological interactions**: predators, prey, hosts, parasites, competitors, mutualists
- **Diet and nutrition**: dietary classification, food sources, feeding methods
- **Conservation**: IUCN status, trend, range, threats, legal protection
- **Human relationships**: domestication, economic importance, cultural significance, conflict
- **Health and disease**: known pathogens, parasites, common diseases
- **Scientific evidence**: primary studies, reviews, distribution records, confidence

**Maximum score: 30**

### Knowledge graph record quality

For knowledge graph records, score:

- **Schema compliance** (0–5): Does the record conform to the schema?
- **Completeness** (0–5): Are all required fields present?
- **Accuracy** (0–5): Is the information accurate and up-to-date?
- **Evidence** (0–5): Is the evidence category specified and appropriate?
- **Source quality** (0–5): Are sources authoritative and verifiable?

**Maximum score: 25**

## Question bank quality metrics

### Question difficulty distribution

- **Easy** (recall): 40%
- **Medium** (application): 40%
- **Hard** (synthesis/evaluation): 20%

### Question quality criteria

- **Clarity**: Is the question unambiguous?
- **Accuracy**: Is the correct answer scientifically accurate?
- **Relevance**: Is the question relevant to the corpus content?
- **Difficulty**: Is the question appropriately difficult?
- **Distractors** (MCQ only): Are incorrect options plausible but clearly wrong?

Score each question 0–5 on each criterion; **maximum score: 25** per question.

## Quality assurance procedures

### Peer review

- Each document should be reviewed by at least one peer before publication.
- Reviewers check accuracy, completeness, clarity, and compliance with style guide.
- Reviewer feedback should be addressed before final publication.

### Automated checks

- Metadata completeness: automated script checks for required fields.
- Broken links: automated check for internal links.
- Citation format: automated check for consistent citation format.
- Duplicate detection: automated check for duplicate content.

### Spot checking

- Random sample of documents reviewed for accuracy and quality.
- Species profiles spot-checked against authoritative sources.
- Knowledge graph records validated against external databases.

### Continuous improvement

- Track error rates and common issues.
- Update guidelines based on feedback.
- Regular audits of corpus quality.

## Scoring rubrics for document types

### Standard topic document

| Criterion | Excellent (5) | Good (4) | Fair (3) | Poor (2) | Unacceptable (1) |
|-----------|---------------|----------|----------|----------|------------------|
| Accuracy | All claims accurate | Minor issues | Some issues | Multiple errors | Major errors |
| Completeness | All sections present | Minor omissions | Some omissions | Major omissions | Incomplete |
| Clarity | Excellent writing | Good writing | Fair writing | Poor writing | Unclear |
| Depth | Mechanisms explained | Good detail | Adequate detail | Superficial | No detail |
| Evidence | Well-supported | Mostly supported | Partially supported | Weakly supported | Unsupported |
| No fabrication | No issues | Minor issues | Some issues | Multiple issues | Major issues |

### Species profile

| Criterion | Excellent (5) | Good (4) | Fair (3) | Poor (2) | Unacceptable (1) |
|-----------|---------------|----------|----------|----------|------------------|
| Completeness | All sections filled | Minor gaps | Some gaps | Major gaps | Incomplete |
| Accuracy | All info accurate | Minor issues | Some issues | Multiple errors | Major errors |
| Depth | Detailed and nuanced | Good detail | Adequate detail | Superficial | No detail |
| Evidence | Well-cited | Mostly cited | Partially cited | Weakly cited | No citations |
| Uncertainty | Well-hedged | Mostly hedged | Some hedging | Little hedging | No hedging |

### Knowledge graph record

| Criterion | Excellent (5) | Good (4) | Fair (3) | Poor (2) | Unacceptable (1) |
|-----------|---------------|----------|----------|----------|------------------|
| Schema compliance | Fully compliant | Minor issues | Some issues | Major issues | Non-compliant |
| Completeness | All fields present | Minor gaps | Some gaps | Major gaps | Incomplete |
| Accuracy | All info accurate | Minor issues | Some issues | Multiple errors | Major errors |
| Evidence | Clear evidence category | Mostly clear | Some clarity | Vague | No evidence |
| Source quality | Authoritative sources | Mostly authoritative | Mixed sources | Weak sources | No sources |

## References

- Style Guide. `00_corpus_governance/STYLE_GUIDE.md`.
- Corpus Charter. `00_corpus_governance/CORPUS_CHARTER.md`.
- Worker Brief. `00_corpus_governance/WORKER_BRIEF.md`.
