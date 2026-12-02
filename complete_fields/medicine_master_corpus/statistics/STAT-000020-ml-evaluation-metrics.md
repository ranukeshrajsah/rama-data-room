---
title: "STAT-000020 — Machine Learning Evaluation Metrics for Medical Prediction"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000020-ml-evaluation-metrics.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000012 (diagnostic statistics), STAT-000013 (sample size), STAT-000015 (causal inference), STAT-000016 (missing data), STAT-000017 (measurement error), STAT-000018 (validation), EV-000003 (GRADE)"
---
# STAT-000020 — Machine Learning Evaluation Metrics for Medical Prediction

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000012 (diagnostic statistics), STAT-000013 (sample size), STAT-000015 (causal inference), STAT-000016 (missing data), STAT-000017 (measurement error), STAT-000018 (validation), EV-000003 (GRADE)

## 1. Scope and purpose

Machine learning models for medical prediction — diagnosis, prognosis, treatment response, risk stratification — require evaluation metrics that go beyond traditional statistical tests. This record covers discrimination, calibration, clinical utility, and validation strategies for ML-based clinical prediction models.

## 2. Discrimination metrics

**For binary outcomes:**

- **AUC / c-statistic:** probability that a random positive case has a higher predicted risk than a random negative — same interpretation as in diagnostic testing (STAT-000012). AUC = 0.5 → no discrimination; 1.0 → perfect. Insensitive to calibration and prevalence.
- **Sensitivity/specificity at threshold:** depends on the chosen cutoff; report with the threshold used.
- **Precision (PPV), recall (sensitivity), F1 score:** precision = TP/(TP+FP); recall = sensitivity; F1 = harmonic mean. F1 is threshold-dependent and prevalence-sensitive.
- **Matthews correlation coefficient (MCC):** balanced measure for imbalanced data.
- **Cohen's κ:** agreement beyond chance for categorical predictions.

**For continuous/multi-class outcomes:**

- **RMSE, MAE, R²:** regression metrics — RMSE penalizes large errors more; MAE is robust.
- **Mean absolute percentage error (MAPE):** scale-free but unstable near zero.
- **Multi-class AUC (OvR, OvO):** extensions for >2 classes.

## 3. Calibration metrics

Calibration measures whether predicted probabilities match observed frequencies — critical for clinical decision-making.

- **Calibration plot / reliability diagram:** predicted probability (x-axis) vs. observed frequency (y-axis); perfect calibration = diagonal.
- **Calibration intercept and slope:** from logistic regression of outcome on predicted logit — intercept ≠ 0 → systematic over/underestimation; slope ≠ 1 → over/under-confidence.
- **Brier score:** mean squared error of probabilistic predictions; combines discrimination and calibration. Brier = 0 perfect, 0.25 for random guessing at p=0.5.
- **Expected calibration error (ECE):** weighted average of calibration gap across bins.
- **Hosmer–Lemeshow test:** goodness-of-fit test (largely deprecated due to sensitivity to sample size).

## 4. Clinical utility metrics

- **Decision curve analysis (DCA):** plots net benefit across threshold probabilities — net benefit = (TP/n) − (FP/n)·(threshold/(1−threshold)). Compares model to "treat all" and "treat none" strategies. Threshold probability reflects the relative harm of false positives vs. false negatives — the clinically relevant question.
- **Net reclassification improvement (NRI):** proportion of cases correctly moved to higher risk and non-cases to lower risk by the new model — criticized for threshold dependence and lack of clinical interpretability.
- **Integrated discrimination improvement (IDI):** difference in mean predicted risk between cases and non-cases — continuous analogue of NRI.
- **Cost-sensitive metrics:** weight errors by clinical consequences.

## 5. Validation strategies

- **Internal validation:**
  - Train/test split: simplest but wastes data and has split-dependent variance.
  - k-fold cross-validation: partitions data into k folds; each fold serves as test once — reduces variance.
  - Leave-one-out CV: extreme case; computationally expensive.
  - Bootstrap validation: resample with replacement to estimate optimism-corrected performance.
- **External validation:** apply the model to independent data — new center, new population, different time period. The gold standard for transportability.
- **Temporal validation:** train on earlier data, test on later data — detects drift and changing practice patterns.
- **Prospective validation:** evaluate in real-time clinical use — strongest evidence.

## 6. Reporting standards

- **TRIPOD (Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis):** checklist for prediction model studies — development, validation, updating.
- **TRIPOD+AI (2024):** extension for ML/AI models.
- **PROBAST (Prediction model Risk Of Bias ASsessment Tool):** risk-of-bias assessment.
- **DECIDE-AI:** early-stage clinical evaluation of AI.

## 7. Special considerations for ML

- **Class imbalance:** accuracy is misleading when positives are rare; use AUC, precision-recall curves, F1, MCC.
- **High-dimensional data:** overfitting risk; regularization, feature selection, nested CV for unbiased performance estimates.
- **Deep learning:** requires large datasets; attention to domain shift and adversarial robustness.
- **Fairness:** evaluate performance across subgroups (age, sex, race, socioeconomic status); disparate performance can perpetuate health inequities.
- **Explainability:** SHAP, LIME, feature importance — increasingly required for clinical adoption but not a substitute for validation.

## 8. Pitfalls

- Reporting accuracy alone for imbalanced data.
- Optimistic internal validation without external confirmation.
- Ignoring calibration — a model can have AUC = 0.9 but systematically overestimate risk.
- Data leakage: preprocessing (scaling, feature selection, imputation) fit on the full dataset before splitting → inflated performance.
- Not reporting confidence intervals for performance metrics.

## 9. Software

R (`caret`, `pROC`, `rms`, `mice` for imputation), Python (`scikit-learn`, `xgboost`, `lightgbm`, `shap`), Stata (`predict`, `roctab`), dedicated tools for DCA (`dcurves` R package, `ggplot2` implementations).

## 10. Safety note

ML prediction models require rigorous validation before clinical deployment; regulatory frameworks (FDA, EMA) increasingly require evidence of analytical and clinical validity.
