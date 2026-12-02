---
title: "STAT-000008 — Logistic Regression"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000008-logistic-regression.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000007 (linear regression), STAT-000009 (multinomial regression), STAT-000010 (survival), STAT-000012 (diagnostic statistics), STAT-000022 (epidemiological measures)"
---
# STAT-000008 — Logistic Regression

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000007 (linear regression), STAT-000009 (multinomial regression), STAT-000010 (survival), STAT-000012 (diagnostic statistics), STAT-000022 (epidemiological measures)

## 1. Scope and purpose

Logistic regression models the probability of a binary outcome (disease yes/no, death/survival, response/no response) as a function of predictors. It is the most widely used regression model in clinical and epidemiological research because binary outcomes dominate medical endpoints. This record covers the model, interpretation, estimation, diagnostics, and extensions.

## 2. The model

**Logistic (logit) link:**

logit[P(Y=1|X)] = ln[p/(1−p)] = β₀ + β₁X₁ + … + βₖXₖ

The log-odds (logit) of the outcome is linear in the predictors. The inverse link is the logistic function p = e^η/(1+e^η), which maps any real η to (0,1) — guaranteeing valid probabilities, unlike linear probability models which can predict outside [0,1].

**Estimation:** maximum likelihood (iteratively reweighted least squares). No closed form; software handles it. Convergence issues arise with complete separation (a predictor perfectly predicts outcome — infinite coefficients) — handled by penalization (Firth correction) or removing the predictor.

## 3. Interpretation

- **Coefficients (β):** change in log-odds per unit change in X, holding others constant.
- **Odds ratio (OR):** e^β — the multiplicative change in odds of the outcome per unit X. OR = 1 → no association; OR > 1 → increased odds; OR < 1 → decreased. For rare outcomes (prevalence < ~10%), OR approximates the risk ratio (see STAT-000022).
- **Adjusted OR:** coefficient from multivariable model controlling confounders — standard epidemiological reporting.
- **Predicted probabilities:** p̂ = logistic(β₀ + Σβⱼxⱼ); useful for risk scores and clinical prediction.
- **Model fit:** likelihood-ratio tests compare nested models; AIC/BIC for non-nested; Hosmer–Lemeshow test (largely deprecated) and calibration plots assess goodness-of-fit.
- **Discrimination:** c-statistic/AUC = P(predicted risk higher for a random case than a random control) (see STAT-000020).

## 4. Assumptions and diagnostics

- **Linearity in the logit:** continuous predictors may need polynomial/spline terms or categorization (check with splines or Box–Tidwell).
- **Independence:** clustered data need GEE or mixed-effects logistic models (random effects logistic, conditional logistic for matched case–control).
- **No perfect separation/multicollinearity:** same issues as linear regression.
- **Adequate events per variable:** ~10–20 events per predictor to avoid overfitting; penalized (ridge/lasso) logistic regression for high-dimensional data.
- **Influential observations:** dfbeta, Cook's distance.

## 5. Extensions

- **Conditional logistic regression:** matched case–control and case–crossover designs.
- **Generalized estimating equations (GEE):** population-averaged effects for clustered/longitudinal binary data.
- **Mixed-effects logistic:** subject-specific effects with random intercepts.
- **Exact logistic regression:** small samples.
- **Penalized logistic (Firth, elastic net):** rare events, high dimensions, prediction.
- **Bayesian logistic:** with informative priors for small samples (STAT-000006).

## 6. Pitfalls

- Interpreting OR as RR — exaggerates effect for common outcomes.
- Overfitting prediction models without validation (see STAT-000020/000021).
- Stepwise selection without prespecification — unstable, biased estimates; prefer penalized methods or DAG-informed covariate selection (STAT-000015).
- Ignoring calibration — a model can discriminate well but misestimate absolute risk.

## 7. Software

R (`glm(family=binomial)`, `lrm` from rms, `glmer`, `glmnet`), Stata (`logit`, `xtlogit`, `melogit`), SAS `PROC LOGISTIC`, Python `statsmodels`, scikit-learn.

## 8. Safety note

Predicted probabilities must be calibrated and validated before clinical use; transportability across populations is not guaranteed.
