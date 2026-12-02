---
domain_id: PSY-00-003
title: Evidence and Scientific Reliability System — Classification and Labeling
version: 0.1
status: DRAFT
created: 2026-11-29
last_updated: 2026-11-29
author_agent: psych-architect
keywords: [evidence-classification, scientific-reliability, labeling, research-methods, replication]
evidence_labels: [ESTABLISHED]
corpus_id: psychology
corpus_path: complete_fields/psychology_full/00_CORPUS_ARCHITECTURE/EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md
document_type: document
last_reviewed: 2026-11-29
---

# Evidence and Scientific Reliability System

## Abstract

This document specifies the evidence classification system used throughout the Psychology Knowledge Corpus. Psychology as a discipline spans from well-established biological mechanisms to contested theoretical interpretations, from replicated experimental findings to preliminary hypotheses. The evidence labeling system distinguishes different kinds of support without collapsing everything into a single "confidence" score. This enables Rama to answer questions with appropriate nuance, acknowledge uncertainty, and distinguish between historical significance and contemporary validity. The system defines five primary evidence categories, rules for their application, special considerations for clinical content, and integration with the knowledge graph.

## Keywords

evidence classification; scientific reliability; labeling; research methods; replication

## 1. Design Principles

### 1.1 Kind of support, not just confidence

A single confidence score (e.g., "85% reliable") loses important information. The distinction between "well-established by multiple replications" and "plausible but untested" is crucial for scientific reasoning. The evidence classification system preserves the *kind* of support, which is more informative than a single scalar.

### 1.2 Evidence is question-dependent

A theory may be well-supported for one question but poorly supported for another. Cognitive behavioral therapy is well-supported for treating anxiety but less well-supported for preventing depression onset. Evidence labels are applied to specific claims, not to entire theories or concepts.

### 1.3 Replication and methodological context matter

Contemporary psychology has faced a replication crisis. The evidence system explicitly tracks replication status, methodological limitations, and publication bias. Historical significance (e.g., Milgram's obedience experiments) is distinguished from contemporary validity.

### 1.4 Clinical content requires special care

Clinical claims about diagnosis, treatment, and risk must be labeled with particular attention to evidence quality, effect sizes, and limitations. A screening tool is not a diagnosis; a correlation is not causation; a single study is not practice-changing.

## 2. Evidence Categories

### 2.1 ESTABLISHED

**Definition:** Claims supported by strong, consistent evidence from multiple sources, with successful replications and broad consensus in the scientific community.

**Applies to:**
- Directly observed phenomena (e.g., synaptic transmission, classical conditioning).
- Well-replicated experimental findings (e.g., the Stroop effect, working memory capacity limits).
- Consensus clinical findings (e.g., the effectiveness of exposure therapy for specific phobias).
- Established statistical relationships (e.g., the correlation between socioeconomic status and educational outcomes).
- Historical reconstructions with broad agreement (e.g., the timeline of psychology's major paradigm shifts).

**Requirements:**
- Multiple independent studies or lines of evidence.
- Successful replications or large-scale meta-analyses.
- Methodological soundness (adequate sample sizes, appropriate controls, preregistration where applicable).
- Broad consensus among researchers in the field.

**Examples:**
- "[ESTABLISHED] Classical conditioning involves associative learning between a neutral stimulus and an unconditioned stimulus."
- "[ESTABLISHED] Working memory capacity is limited to approximately 7±2 items (the magic number)."
- "[ESTABLISHED] Exposure therapy is an effective treatment for specific phobias."

**Limitations:**
- Does not mean "universal truth" or "no exceptions."
- Does not preclude refinement or boundary conditions (e.g., the magic number is an approximation, not a fixed limit).

### 2.2 EMERGING

**Definition:** Claims with preliminary evidence from a limited number of studies, or findings in active research areas where consensus has not yet formed. The evidence is suggestive but not yet conclusive.

**Applies to:**
- Recent findings with few replications.
- Results from single large-scale studies awaiting independent confirmation.
- Hypotheses supported by indirect evidence or proxy measures.
- Areas where the field is actively debating mechanisms or interpretations.

**Requirements:**
- At least one peer-reviewed study with adequate methodology.
- Evidence points in a consistent direction, but insufficient studies for consensus.
- No strong contradictory evidence.

**Examples:**
- "[EMERGING] Mindfulness-based interventions may reduce rumination in depression."
- "[EMERGING] Transcranial magnetic stimulation may improve cognitive function in certain populations."
- "[EMERGING] Social media use is associated with changes in adolescent mental health outcomes."

**Limitations:**
- Treat as preliminary; may be revised or contradicted by future research.
- Effect sizes and practical significance may be unclear.

### 2.3 HYPOTHESIS

**Definition:** Active research hypotheses with limited or conflicting evidence. These are claims that researchers are actively testing but for which the evidence is not yet sufficient to draw firm conclusions.

**Applies to:**
- Theoretical predictions awaiting empirical testing.
- Findings from small-sample studies or exploratory research.
- Areas with contradictory evidence and no clear consensus.
- Mechanistic explanations that are plausible but not directly tested.

**Requirements:**
- Grounded in existing theory or preliminary data.
- No claim of consensus or broad support.
- Clearly distinguished from established findings.

**Examples:**
- "[HYPOTHESIS] Dopamine plays a role in reward prediction error in human decision-making."
- "[HYPOTHESIS] Early childhood adversity alters stress response systems through epigenetic mechanisms."
- "[HYPOTHESIS] Certain personality traits predict differential response to specific therapeutic approaches."

**Limitations:**
- Should not be presented as fact or as having strong support.
- May be contradicted or unsupported by future research.

### 2.4 CONTESTED

**Definition:** Claims about which there is significant disagreement in the field, with multiple competing interpretations, contradictory evidence, or active scientific debate.

**Applies to:**
- Findings with failed replications or inconsistent results.
- Theoretical frameworks with strong proponents and critics.
- Areas where methodological differences lead to different conclusions.
- Historical theories that were once dominant but are now questioned.

**Requirements:**
- Explicit acknowledgment of disagreement.
- Presentation of multiple perspectives where appropriate.
- Evidence from both supporting and opposing sides.

**Examples:**
- "[CONTESTED] The existence of a specific 'general intelligence' factor (g) versus multiple intelligences."
- "[CONTESTED] The extent to which birth order influences personality development."
- "[CONTESTED] The efficacy of recovered memory techniques for trauma."

**Limitations:**
- Do not present as established fact.
- Acknowledge that reasonable experts disagree.
- Explain the sources of disagreement (methodological, theoretical, interpretive).

### 2.5 HISTORICAL

**Definition:** Claims about historical theories, practices, or findings that are no longer current but are included for historical context. These claims may have been influential in the past but are not presented as contemporary scientific consensus.

**Applies to:**
- Discredited theories (e.g., phrenology, pure behaviorism).
- Historical diagnostic categories (e.g., hysteria, neurasthenia).
- Outdated research practices (e.g., small-sample studies without preregistration).
- Past therapeutic approaches no longer used (e.g., frontal lobotomy).

**Requirements:**
- Clear labeling as historical.
- Explanation of why the theory or practice is no longer accepted.
- Distinguishing historical influence from contemporary validity.

**Examples:**
- "[HISTORICAL] Phrenology proposed that skull shape corresponds to mental faculties."
- "[HISTORICAL] Lobotomy was used as a treatment for severe mental illness in the mid-20th century."
- "[HISTORICAL] Pure behaviorism rejected the study of mental processes as unscientific."

**Limitations:**
- Must not be presented as current scientific understanding.
- Historical significance must not be confused with contemporary empirical validity.

## 3. Application Rules

### 3.1 Granularity

Evidence labels are applied at the claim level, not the document level. A single chapter may contain claims labeled `[ESTABLISHED]`, `[EMERGING]`, `[CONTESTED]`, and `[HISTORICAL]`. The `evidence_labels` field in the frontmatter lists which categories appear in the chapter, but individual claims are labeled inline.

### 3.2 Inline labeling format

Evidence labels appear in square brackets immediately before or after the claim:

```
[ESTABLISHED] Working memory capacity is limited to approximately 7±2 items.

Classical conditioning involves associative learning [ESTABLISHED], but the precise neural mechanisms remain under investigation [EMERGING].
```

For longer sections, evidence can be summarized in a dedicated "Evidence" subsection:

```
### Evidence

The claim that exposure therapy reduces fear is supported by multiple randomized controlled trials and meta-analyses [ESTABLISHED]. However, the optimal duration and spacing of exposure sessions remains under investigation [EMERGING].
```

### 3.3 Default assumption

In the absence of an explicit label, readers should assume the claim is supported by general consensus in the field but not necessarily as strongly established as an `[ESTABLISHED]` claim. However, authors are encouraged to label all substantive claims explicitly.

### 3.4 Chains of reasoning

When a claim depends on multiple premises, the weakest link in the chain determines the overall label. If a conclusion depends on an `[EMERGING]` premise, the conclusion itself should be labeled `[EMERGING]` or at least qualified as tentative.

## 4. Special Considerations for Clinical Content

### 4.1 Diagnosis

**Rules:**
- A short description of behavior is not a diagnosis. Do not label diagnostic claims based on isolated symptoms.
- Screening tools are not diagnostic. A high score on a questionnaire is a risk indicator, not a disorder.
- Differential diagnosis requires comprehensive assessment. Claims about specific diagnoses should be qualified unless based on formal diagnostic criteria.

**Labeling:**
- Diagnostic criteria from DSM or ICD: `[ESTABLISHED]` as classification systems, but their application to individuals requires clinical judgment.
- Screening tools: `[ESTABLISHED]` as measures of symptoms, but `[EMERGING]` or `[HYPOTHESIS]` as diagnostic instruments unless specifically validated for that purpose.

### 4.2 Treatment efficacy

**Rules:**
- Distinguish between statistical significance and clinical significance.
- Distinguish between efficacy (controlled trials) and effectiveness (real-world settings).
- Acknowledge that treatment response varies by individual, population, and context.
- Do not present any treatment as universally effective or appropriate.

**Labeling:**
- Treatments with strong meta-analytic support: `[ESTABLISHED]` for specific conditions (e.g., CBT for anxiety).
- Treatments with mixed evidence: `[CONTESTED]` or `[EMERGING]` depending on the balance of evidence.
- Novel or experimental treatments: `[HYPOTHESIS]` or `[EMERGING]`.

### 4.3 Risk assessment

**Rules:**
- Risk factors are not determinism. A correlation does not guarantee outcome.
- Statistical risk applies to populations, not individuals. Do not apply population-level statistics to specific cases.
- Risk assessment tools have limitations and error rates.

**Labeling:**
- Well-established risk factors: `[ESTABLISHED]` as correlations, but qualified as probabilistic.
- Novel risk markers: `[EMERGING]` or `[HYPOTHESIS]`.

### 4.4 Clinical case examples

**Rules:**
- Use fictional or properly anonymized cases.
- Do not diagnose real individuals from public descriptions.
- Case examples are illustrative, not diagnostic templates.

**Labeling:**
- Case descriptions themselves are not evidence-labeled; they are pedagogical tools.
- Claims about what the case illustrates (e.g., "this case demonstrates...") should be labeled based on the underlying psychological principles.

## 5. Special Considerations for Historical Content

### 5.1 Distinguishing significance from validity

Historical theories may have been influential without being scientifically valid by contemporary standards. Labeling must distinguish these:

- Influence: `[HISTORICAL]` this theory was influential in the development of the field.
- Validity: `[CONTESTED]` or `[HISTORICAL]` the theory's claims are not supported by contemporary evidence.

### 5.2 Famous experiments

Many famous experiments in psychology (Milgram, Stanford Prison, Little Albert) are historically significant but would not meet contemporary ethical or methodological standards.

**Labeling:**
- Historical existence and methods: `[HISTORICAL]` or `[ESTABLISHED]` as historical facts.
- Interpretations and generalizations: `[CONTESTED]` if alternative interpretations exist or if replications have failed.
- Contemporary relevance: `[CONTESTED]` or `[EMERGING]` if the findings are still debated.

### 5.3 Changing diagnostic categories

Diagnostic systems (DSM, ICD) change over time. Categories that existed in past editions but no longer exist should be labeled `[HISTORICAL]`. Categories that have been revised should note the historical context.

## 6. Replication and Publication Bias

### 6.1 Replication status

Where applicable, claims should include information about replication status:

- Well-replicated: Multiple independent studies have confirmed the finding.
- Unreplicated: The finding has not been independently tested.
- Failed replications: Some studies have failed to reproduce the finding.

**Labeling implications:**
- Well-replicated findings: Can be `[ESTABLISHED]` if other criteria are met.
- Unreplicated findings: At best `[EMERGING]`, often `[HYPOTHESIS]`.
- Findings with failed replications: `[CONTESTED]` or downgraded from higher categories.

### 6.2 Publication bias

Claims based on published literature should acknowledge potential publication bias (the tendency for positive results to be published more readily than negative results). This is particularly relevant for meta-analyses and literature reviews.

**Labeling:**
- Claims based on meta-analyses that correct for publication bias: `[ESTABLISHED]` if other criteria are met.
- Claims based on uncorrected meta-analyses: May be downgraded or qualified.

### 6.3 Preregistration and open science

Findings from preregistered studies, registered reports, or open science initiatives receive higher weight in evidence classification because they reduce p-hacking, HARKing, and other questionable research practices.

## 7. Cultural and Sampling Limitations

### 7.1 WEIRD samples

Much psychological research is conducted on Western, Educated, Industrialized, Rich, Democratic (WEIRD) samples. Claims based solely on WEIRD samples should be qualified as potentially culturally limited.

**Labeling:**
- Findings with cross-cultural validation: `[ESTABLISHED]` if other criteria are met.
- Findings limited to WEIRD samples: `[EMERGING]` or qualified as culturally specific.

### 7.2 Population specificity

Findings in specific populations (e.g., college students, clinical samples) may not generalize to other populations.

**Labeling:**
- Replicated across diverse populations: `[ESTABLISHED]` if other criteria are met.
- Limited to specific populations: `[EMERGING]` or qualified as population-specific.

## 8. Integration with the Knowledge Graph

### 8.1 Evidence as node property

In the knowledge graph, each claim node has an `evidence_category` property with one of the five category values. This enables filtering by evidence strength and evidence-aware querying.

### 8.2 Evidence edges

The knowledge graph may include edges that track evidential relationships:
- `supported_by` — Claim X is supported by Study Y.
- `contradicted_by` — Claim X is contradicted by Study Y.
- `replicated_by` — Finding X was replicated by Study Y.
- `refuted_by` — Finding X was refuted by Study Y.

These edges enable the graph to represent the evidential structure of psychological knowledge.

### 8.3 Evidence propagation

When claims are synthesized across multiple sources, the knowledge graph can propagate evidence labels. For example, if a theoretical claim depends on multiple empirical premises, the claim's evidence status may be derived from the weakest premise.

## 9. Common Misconceptions and Clarifications

### 9.1 "Contested" does not mean "false"

A `[CONTESTED]` label indicates disagreement in the field, not that the claim is false. Reasonable experts may disagree, and the correct position may be unclear. The label signals uncertainty, not error.

### 9.2 "Historical" does not mean "worthless"

Historical theories and practices are included because they shaped the field. Understanding the history of psychology is essential for understanding contemporary practice. `[HISTORICAL]` labels distinguish past from present, not valuable from worthless.

### 9.3 "Emerging" does not mean "promising"

`[EMERGING]` labels indicate preliminary evidence, not that the claim is likely to be true. Many emerging hypotheses are later contradicted. The label indicates uncertainty and the need for further research.

### 9.4 Evidence is not a hierarchy

The five categories are not a strict hierarchy from best to worst. A `[CONTESTED]` claim may be more important to understand than an `[ESTABLISHED]` claim because it represents active scientific debate. The categories describe the *kind* of support, not the *value* of the knowledge.

## 10. Quality Assurance

### 10.1 Author responsibility

Authors are responsible for:
- Applying evidence labels to all substantive claims.
- Justifying evidence labels with appropriate citations or references.
- Distinguishing between their own interpretations and established consensus.
- Acknowledging uncertainty and limitations.

### 10.2 Review process

Reviewers check that:
- Evidence labels are applied consistently.
- Claims labeled `[ESTABLISHED]` have adequate support.
- Claims labeled `[CONTESTED]` present multiple perspectives.
- Clinical content includes appropriate qualifications.
- Historical content is clearly distinguished from contemporary validity.

### 10.3 Automated validation

Where possible, automated tools check that:
- Evidence labels are from the controlled vocabulary.
- Labels are applied inline, not just in frontmatter.
- References to studies include information about replication status.

## 11. Examples by Domain

### 11.1 Biological psychology

- Neurons communicate via action potentials: `[ESTABLISHED]`
- Specific neurotransmitter systems explain particular personality traits: `[CONTESTED]`
- Mirror neurons are the basis of empathy: `[CONTESTED]`

### 11.2 Cognitive psychology

- Working memory has limited capacity: `[ESTABLISHED]`
- Cognitive biases influence decision-making: `[ESTABLISHED]`
- Dual-process theories provide a complete account of reasoning: `[CONTESTED]`

### 11.3 Developmental psychology

- Attachment styles influence adult relationships: `[ESTABLISHED]`
- Critical periods exist for language acquisition: `[CONTESTED]`
- Parenting style determines personality: `[CONTESTED]`

### 11.4 Social psychology

- People conform to group pressure: `[ESTABLISHED]`
- The bystander effect occurs in emergencies: `[ESTABLISHED]`
- Stereotype threat explains all achievement gaps: `[CONTESTED]`

### 11.5 Clinical psychology

- CBT is effective for anxiety disorders: `[ESTABLISHED]`
- EMDR is effective for PTSD: `[EMERGING]` to `[ESTABLISHED]` depending on specific condition
- Repressed memories can be reliably recovered: `[CONTESTED]`

### 11.6 Applied psychology

- Nudging influences behavior: `[ESTABLISHED]`
- Gamification improves learning outcomes: `[EMERGING]`
- Personality tests predict job performance: `[CONTESTED]` (depends on test and job)

## 12. Future Revisions

The evidence classification system may be revised in future editions based on:
- Feedback from corpus users.
- Advances in meta-scientific understanding of replication and research quality.
- Changes in disciplinary standards for evidence evaluation.
- Integration with emerging frameworks for evidence grading (e.g., GRADE, Cochrane).

Revisions will maintain backward compatibility where possible, and changes will be documented in the corpus changelog.
