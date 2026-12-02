---
title: "EV-000005 — Case-Control Studies: Design, Analysis, and Appraisal"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000005-case-control-studies.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000004 (cohort), EV-000014 (bias taxonomy), EV-000006 (diagnostic accuracy)"
---
# EV-000005 — Case-Control Studies: Design, Analysis, and Appraisal

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000004 (cohort), EV-000014 (bias taxonomy), EV-000006 (diagnostic accuracy)

## 1. Scope and purpose

A case-control study identifies individuals with a disease or outcome (cases) and comparable individuals without it (controls), then compares their prior exposure histories. Case-control studies are the most efficient design for studying rare diseases and rare exposures with long latency, and historically generated much of what is known about environmental and occupational carcinogens. They are inherently retrospective in exposure assessment, which shapes both their strengths and their characteristic biases.

## 2. Design elements

- **Case definition and ascertainment:** cases should be defined by validated, standardized criteria (e.g., pathology-confirmed cancer, DSM-5 diagnosis), ideally incident rather than prevalent cases. Incident cases reduce survival/selection bias.
- **Control selection:** the most methodologically demanding step. Controls must represent the population that produced the cases — the "study base" or source population. Hospital-based controls risk over-matching exposures (hospitalization itself relates to exposures); population-based controls are preferable when feasible; friend/spouse/neighbor controls can introduce bias. The odds ratio is unbiased only when controls represent the exposure distribution of the source population.
- **Matching:** controls matched to cases on factors that are strong confounders (age, sex, neighborhood) can improve efficiency but over-matching on exposure-related factors can bias toward null. Matching requires matched analysis.
- **Exposure assessment:** identical instruments and procedures for cases and controls, blinded to case status where possible. Recall bias — differential accuracy of exposure recall between cases and controls — is the signature bias of case-control studies, particularly for self-reported behaviors.
- **Sample size:** determined by expected odds ratio, exposure prevalence among controls, and disease rarity; rare diseases need far fewer subjects than cohort designs.

## 3. Analysis

- **Odds ratio (OR)** is the primary effect measure — the odds of exposure among cases divided by odds of exposure among controls. For rare diseases (cumulative incidence <10%), OR approximates the risk ratio; for common outcomes it overestimates relative risk.
- **Unmatched analysis:** chi-square tests, logistic regression adjusting for confounders.
- **Matched analysis:** conditional logistic regression (the standard), McNemar's test for simple matched pairs; discordant pairs drive the estimate.
- **Stratified analysis** for confounders; Mantel-Haenszel methods.
- **Dose-response analysis** strengthens causal inference.
- **Gene-environment and interaction analyses** common in molecular epidemiology.

## 4. Variants

- **Nested case-control:** embedded in a cohort with stored biospecimens — combines cohort design's exposure temporality with case-control efficiency for expensive assays.
- **Case-cohort:** similar efficiency with different sampling properties; allows absolute risk estimation.
- **Case-crossover:** each case serves as their own control across time periods — ideal for transient exposures (e.g., medication-triggered events).
- **Case-only / Mendelian randomization-adjacent designs:** leverage genetic variants.

## 5. Strengths and limitations

**Strengths:** efficient for rare diseases (lung cancer, mesothelioma, uncommon infections); efficient for rare exposures and long-latency outcomes; feasible for outcomes with no incidence data; can study multiple exposures simultaneously; cheaper and faster than cohort studies; essential when randomization is impossible (harmful exposures, genetic variants).

**Limitations:** cannot compute incidence or absolute risk directly; recall bias on exposure (cases may over-report putative causes); selection bias in control ascertainment (the most common fatal flaw); exposure misclassification; susceptible to confounding (OR exaggerates if confounders uncontrolled); temporal ambiguity if exposure timing is vague; publication bias toward positive findings; cannot easily study rare exposures without enormous samples.

## 6. Reporting and appraisal

- **STROBE** applies to case-control studies (22-item checklist).
- **RECORD** extension for routinely collected data.
- **Newcastle-Ottawa Scale** includes case-control quality items (selection, comparability, outcome/exposure ascertainment).
- Critical appraisal questions: Were cases representative? Were controls appropriate to the source population? Was exposure assessed identically and blindly? Were confounders controlled? Was temporality plausible?

## 7. Relationship to other designs

Case-control studies are the third tier of the observational hierarchy below cohort studies. Their distinctive contribution is efficiency for rare outcomes — they made feasible studies that cohort designs cannot afford. Their results require replication in cohort or trial designs before causal conclusions are firm, and they remain the primary design for rare disease etiology (e.g., occupational carcinogen case-control literature behind IARC classifications).

## 8. The exposure odds ratio and causal interpretation

The case-control odds ratio approximates the risk ratio only under the rare-disease assumption. Two practical consequences follow:

- For common outcomes, the OR exaggerates relative risk — a reported OR of 3.0 for an outcome with 30% baseline risk corresponds to a risk ratio near 1.8.
- Because incidence cannot be estimated, case-control studies cannot produce absolute risks, NNT, or population-attributable fractions directly; these require supplementary incidence data.

Dose-response gradients, consistency across studies, and biological plausibility strengthen causal inference from case-control results — which is why this design generated foundational evidence for tobacco, asbestos, and occupational carcinogens despite its retrospective exposure assessment.

## 9. Safety note

Case-control associations are hypothesis-generating unless bias is rigorously excluded. Apparent risk estimates can be artifacts of control selection or recall differences. Educational reference only.
