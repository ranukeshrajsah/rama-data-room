---
title: "EV-000006 — Diagnostic Accuracy Studies: STARD and QUADAS-2"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000006-diagnostic-accuracy-studies.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000014 (bias taxonomy), EV-000002 (systematic reviews), EV-000003 (GRADE)"
---
# EV-000006 — Diagnostic Accuracy Studies: STARD and QUADAS-2

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000014 (bias taxonomy), EV-000002 (systematic reviews), EV-000003 (GRADE)

## 1. Scope and purpose

Diagnostic accuracy studies evaluate how well a test or measurement distinguishes patients with a target condition from those without, using a reference standard as the truth criterion. This methodology is distinct from treatment-effect research: the goal is classification accuracy, not causal effect estimation. It underpins test selection, diagnostic algorithms, imaging and laboratory medicine evaluation, and screening test assessment.

## 2. Core accuracy measures

- **Sensitivity (true positive rate):** proportion of diseased patients correctly identified; high sensitivity rules *out* disease when negative.
- **Specificity (true negative rate):** proportion of non-diseased correctly identified; high specificity rules *in* disease when positive.
- **Positive/negative predictive values (PPV/NPV):** proportions of test results that are truly positive/negative; depend heavily on disease prevalence and must not be transported across populations with different prevalence.
- **Likelihood ratios:** LR+ = sensitivity/(1−specificity); LR− = (1−sensitivity)/specificity. LRs combine test result with pretest probability via Bayesian updating — more transportable than predictive values. Nomograms (Fagan) convert pretest to post-test probability.
- **ROC analysis:** receiver operating characteristic curves plot sensitivity vs. 1−specificity across all thresholds; area under the curve (AUC) summarizes discrimination, though it can obscure clinically relevant threshold trade-offs.
- **Threshold-dependent measures:** Youden's index, cost-effectiveness of misclassification.
- **Calibration and net benefit** for risk-prediction context (see EV-000012).

## 3. Study design elements

- **Consecutive or random sampling** of patients suspected of the target condition — spectrum bias arises if only severe or only mild cases are included, inflating accuracy.
- **Appropriate spectrum:** adequate representation of disease severity and relevant differential diagnoses.
- **Index test:** described with sufficient detail for replication; interpretation blinded to reference standard results where feasible.
- **Reference standard:** the best available method for establishing truth (often imperfect — imperfect reference standards bias accuracy estimates toward the reference test's own errors; "partial verification" biases occur when only some patients get the reference standard).
- **Timing:** tests performed close enough in time that disease status doesn't change; interval disease (conditions emerging between tests) creates verification bias.
- **Blinding:** index test interpreters should not know reference results and vice versa; unblinded interpretation inflates accuracy estimates.

## 4. STARD 2015

STARD (Standards for Reporting of Diagnostic Accuracy Studies) is a 30-item checklist for transparent reporting: title/abstract identification, methods (design, participants, test methods, statistical methods), results (test accuracy estimates with CIs, flow diagram of participants through testing), and discussion. Its flow diagram documents how many patients underwent index testing, reference standard, and how indeterminate results were handled. STARD-AI extends it to artificial intelligence-based tests.

## 5. QUADAS-2

QUADAS-2 is the standard risk-of-bias tool for diagnostic accuracy studies, judging four domains:

1. **Patient selection:** consecutive/random enrollment? Case-control design inappropriate? Inappropriate exclusions?
2. **Index test:** results interpreted without knowledge of reference standard? Threshold prespecified?
3. **Reference standard:** likely to correctly classify the target condition? Interpreted without knowledge of index test results?
4. **Flow and timing:** appropriate interval between tests? All patients received same reference standard? All included in analysis?

Each domain yields Low/High/Unclear risk judgments plus applicability concerns.

## 6. Strengths and limitations of the evidence type

Diagnostic accuracy is inherently context-dependent: accuracy varies with disease prevalence, disease spectrum, operator skill, technology version, and patient case-mix. Single studies rarely establish transportable accuracy — meta-analyses of accuracy studies must address threshold effects (different cut-offs across studies make pooling invalid unless modeled), and HSROC (hierarchical summary ROC) models account for threshold and accuracy heterogeneity jointly.

Common biases: verification bias (only test-positive patients receive reference standard), incorporation bias (reference standard includes index test), spectrum bias, review bias, test-review bias.

## 7. Relationship to other designs

Diagnostic accuracy studies are a distinct evidence type outside the treatment-efficacy hierarchy. Systematic reviews of diagnostic tests (EV-000002) and GRADE certainty assessment apply analogously. Screening test evaluation adds population-level considerations (EV-000007).

## 8. Comparative accuracy and test-treatment pathways

Diagnostic accuracy does not exist in isolation — it must be evaluated within the clinical pathway in which the test will be used:

- **Comparative accuracy:** new tests are compared against the current best standard, not against a hypothetical perfect test; incremental value over existing pathways determines adoption.
- **Test-treatment threshold framework:** Pauker and Kassirer's thresholds separate "treat all," "test then treat," and "treat none" regions based on disease probability and the harms/benefits of treatment; a test is worthwhile only if its results move patients across decision thresholds.
- **Sequential and parallel testing:** combinations of tests (serial testing after positive screens, parallel testing for sensitivity) must be evaluated as strategies, not just individual tests.
- **Impact studies:** the highest level of evidence tests whether using the test improves patient outcomes (RCTs of testing strategies), not merely whether it classifies accurately.

## 9. Safety note

Test accuracy figures from studies must be applied with attention to the clinical context (prevalence, spectrum, operator) in which they were measured. A test with high accuracy in a referral population may perform poorly in screening. Educational reference only.
