---
title: "STAT-000012 — Diagnostic Test Statistics: Sensitivity, Specificity, Likelihood Ratios, Predictive Values, and ROC/AUC"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000012-diagnostic-test-statistics.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000002 (distributions), STAT-000004 (hypothesis testing), STAT-000006 (Bayesian inference), STAT-000011 (meta-analysis), TEST- diagnostics archive"
---
# STAT-000012 — Diagnostic Test Statistics: Sensitivity, Specificity, Likelihood Ratios, Predictive Values, and ROC/AUC

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000002 (distributions), STAT-000004 (hypothesis testing), STAT-000006 (Bayesian inference), STAT-000011 (meta-analysis), TEST- diagnostics archive

## 1. Scope and purpose

Diagnostic tests classify patients as diseased or non-diseased (or classify disease severity/stage). Their performance is quantified by several related but distinct statistics, each answering a different question. This record covers the 2×2 table framework, sensitivity/specificity, predictive values, likelihood ratios, ROC curves and AUC, and threshold considerations.


## 2. The 2×2 table

Classify test results against a reference standard:

|  | Disease + | Disease − |
|---|---|---|
| **Test +** | TP (true positive) | FP (false positive) |
| **Test −** | FN (false negative) | TN (true negative) |

## 3. Core statistics

- **Sensitivity (Se) = TP/(TP+FN):** probability of testing positive given disease. High sensitivity rules *out* disease when negative (SnNout: Sensitive tests, when Negative rule OUT).
- **Specificity (Sp) = TN/(TN+FP):** probability of testing negative given no disease. High specificity rules *in* disease when positive (SpPin: Specific tests, when Positive rule IN).
- **False positive rate = 1 − Sp; false negative rate = 1 − Se.**
- **Positive predictive value (PPV) = TP/(TP+FP):** probability of disease given positive test. **Negative predictive value (NPV) = TN/(TN+FN):** probability of no disease given negative test.

## 4. Predictive values depend on prevalence

PPV and NPV are functions of sensitivity, specificity, **and disease prevalence** — unlike Se/Sp, which are (ideally) prevalence-independent. In low-prevalence settings (screening), even highly specific tests yield many false positives and low PPV; in high-prevalence settings (confirmatory testing), PPV is high. This is why screening programs in low-risk populations can produce more false alarms than true cases — the mathematical basis of overdiagnosis concerns.

**Bayes' theorem connection:** PPV = Se·Prev / [Se·Prev + (1−Sp)·(1−Prev)] — the formal link between test characteristics and posterior probability of disease.

## 5. Likelihood ratios

- **Positive LR+ = Se/(1−Sp):** how much a positive test multiplies the odds of disease.
- **Negative LR− = (1−Se)/Sp:** how much a negative test multiplies the odds.
- LRs are prevalence-independent and combine across tests: post-test odds = pre-test odds × LR (sequential testing rule).
- Interpretation (rule of thumb): LR+ > 10 or LR− < 0.1 → large change; 5–10 / 0.1–0.2 → moderate; 2–5 / 0.2–0.5 → small; ~1 → minimal. Exact thresholds debated; continuous LRs (from quantitative tests) are more informative than dichotomized cutoffs.

## 6. ROC curves and AUC

For tests with continuous or ordinal results, the **receiver operating characteristic curve** plots sensitivity vs. (1−specificity) across all possible thresholds. **AUC** = probability that a randomly chosen diseased individual has a higher test value than a randomly chosen non-diseased individual. AUC = 0.5 → no discrimination; 1.0 → perfect; ≥0.8 generally considered good, ≥0.9 excellent (context-dependent).

- AUC summarizes discrimination across *all* thresholds but does not identify the optimal threshold — threshold selection depends on clinical consequences (costs of false positives vs. false negatives).
- Partial AUC focuses on clinically relevant specificity/sensitivity ranges.
- AUC is insensitive to calibration; a model can have high AUC yet misestimate absolute risk (see STAT-000020).

## 7. Threshold selection and multi-level tests

- The cutoff is a clinical decision, not a statistical one — weigh consequences of FP vs. FN.
- Continuous biomarkers: report the full ROC curve and consider continuous LRs rather than a single cutoff.
- Ordinal/multi-category tests: cumulative/dichotomized analyses or ordinal ROC methods.
- Verification bias: when the reference standard is applied differentially (e.g., only to test-positive patients), Se/Sp estimates are biased — verification bias is a major threat in diagnostic accuracy studies (see STARD/QUADAS-2 in evidence/ records).

## 8. Meta-analysis of diagnostic tests

Bivariate/hierarchical models jointly synthesize Se and Sp accounting for their correlation and threshold effects; hierarchical summary ROC (HSROC) curves provide pooled accuracy. See STAT-000011.

## 9. Software

R (`pROC`, `ROCR`, `meta::metadiag`, `mada`), Stata (`roctab`, `diagti`), SAS `PROC LOGISTIC` (ROC), Python `sklearn.metrics` (roc_auc_score, roc_curve).

## 10. Safety note

Diagnostic test performance is population- and setting-dependent; results from one prevalence/case-mix may not transport to another. Clinical use requires validated thresholds and consideration of pre-test probability.
