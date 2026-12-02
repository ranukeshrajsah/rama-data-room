---
title: "EV-000012 — Risk Prediction and Prognostic Models: TRIPOD and PROBAST"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000012-risk-prediction-models-tripod-probast.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000006 (diagnostic accuracy), EV-000002 (systematic reviews), EV-000003 (GRADE)"
---
# EV-000012 — Risk Prediction and Prognostic Models: TRIPOD and PROBAST

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000006 (diagnostic accuracy), EV-000002 (systematic reviews), EV-000003 (GRADE)

## 1. Scope and purpose

Risk prediction models estimate the probability that an individual will experience a health outcome (disease onset, complications, mortality, treatment response) within a specified time horizon, based on predictor variables. They underpin clinical decision-making (treatment thresholds, screening eligibility, triage), risk stratification in trials, and personalized medicine. This record covers model development, validation, reporting (TRIPOD), and risk-of-bias appraisal (PROBAST).

## 2. Model development process

- **Define the prediction problem:** outcome, target population, time horizon, intended use, clinical decision context.
- **Choose predictor variables:** clinically plausible, routinely available, minimally burdensome; avoid predictors measured after the prediction time point (leakage).
- **Select modeling approach:** logistic regression (binary outcomes), Cox proportional hazards (time-to-event), survival models (parametric, random survival forests), machine learning (random forests, gradient boosting, neural networks), and increasingly large language models and foundation models for clinical prediction.
- **Handle missing data:** multiple imputation preferred; complete-case analysis biases if missingness is informative.
- **Model fitting and validation:** split-sample, bootstrap internal validation, or cross-validation; report apparent and optimism-corrected performance.
- **Sample size:** events-per-variable rules (~10–20 EPV for logistic regression) to avoid overfitting; larger samples needed for ML and high-dimensional predictors.

## 3. Performance measures

- **Discrimination:** how well the model separates those who will from those who won't experience the outcome.
  - C-statistic / AUC (concordance) for binary and survival outcomes.
  - AUC interpretation: 0.5 = chance; 0.7–0.8 = acceptable; 0.8–0.9 = excellent; >0.9 suspicious (possible leakage or overfitting).
  - Time-dependent AUC and C-index for survival.
- **Calibration:** how well predicted probabilities match observed frequencies — arguably more important than discrimination for clinical use.
  - Calibration slope and intercept; calibration plots (observed vs. predicted across risk deciles).
  - Hosmer-Lemeshow test is deprecated due to sensitivity to sample size; calibration-in-the-large preferred.
  - Recalibration: updating intercept (baseline risk) and slope (over/under-fitting) for new populations.
- **Clinical utility:** decision curve analysis (net benefit across threshold probabilities), net reclassification improvement (NRI — controversial), and impact studies showing decisions actually change.
- **Net benefit** compares model-guided decisions vs. treat-all or treat-none strategies.

## 4. Validation

- **Internal validation:** bootstrap or cross-validation within the development dataset; quantifies optimism.
- **Temporal validation:** development in earlier data, validation in later data — detects drift.
- **Geographic/external validation:** application in a different center or population — the strongest test of transportability; most published models lack adequate external validation.
- **Validation in specific subgroups:** performance may differ by sex, race, age, socioeconomic status; equity analysis increasingly required.
- **Prospective impact studies:** randomized trials of model-guided vs. usual care — the highest level of evidence for clinical utility (e.g., before-after implementation studies, stepped-wedge designs).

## 5. TRIPOD reporting

**TRIPOD 2015** (Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis) — 22-item checklist covering title/abstract, methods (data source, participants, outcome, predictors, sample size, missing data, model type, validation), results (model performance with CIs, model specification including coefficients/intercept), and discussion (limitations, interpretation, implications). **TRIPOD+AI (2024)** extends it to AI/ML prediction models, adding items for algorithm development, data preprocessing, and fairness assessment.

## 6. PROBAST appraisal

**PROBAST** (Prediction model Risk Of Bias ASsessment Tool) evaluates risk of bias and applicability across four domains:

1. **Participants:** appropriate selection? Representative of intended use?
2. **Predictors:** measured appropriately? Available at prediction time? Free of outcome-derived information?
3. **Outcome:** defined and ascertained without knowledge of predictors? Appropriate time horizon?
4. **Analysis:** appropriate handling of missing data, overfitting, and validation?

Each domain yields Low/High/Unclear risk judgments plus applicability concerns — analogous to QUADAS-2 for diagnostic accuracy.

## 7. Strengths and limitations

Prediction models compress complex multivariable relationships into usable tools; they enable individualized risk communication and threshold-based decisions. But most published models are never externally validated, suffer from overfitting and optimism, degrade in performance when deployed (dataset shift), encode biases present in training data, and are often abandoned after publication. The gap between model development and clinical implementation is a recognized translational failure — see EV-000013 (implementation science).

## 8. Model updating, maintenance, and de-implementation

Prediction models degrade after deployment — a phenomenon termed "model drift" or "dataset shift":

- **Performance monitoring:** calibration and discrimination should be tracked prospectively; degradation triggers recalibration or retirement.
- **Updating strategies:** intercept recalibration (new baseline risk) is simplest; slope recalibration adjusts for over/under-fitting; full model revision requires new development data.
- **Living prediction models:** continuous updating frameworks analogous to living systematic reviews.
- **De-implementation:** models that demonstrate no clinical utility or net harm should be withdrawn — an emerging concern as AI-based scores proliferate without outcome evidence.

The translational gap between model publication and clinical use remains the field's central failure: fewer than 5% of published prediction models undergo external validation, and fewer still demonstrate improved patient outcomes in prospective studies.

## 9. Safety note

Risk scores inform but do not replace clinical judgment. A probability estimate is not a diagnosis. Educational reference only.
