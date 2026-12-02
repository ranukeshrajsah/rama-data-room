---
title: "STAT-000007 — Linear Regression"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000007-linear-regression.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000002 (probability distributions), STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000008 (logistic regression), STAT-000009 (multinomial regression), STAT-000017 (measurement error)"
---
# STAT-000007 — Linear Regression

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000002 (probability distributions), STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000008 (logistic regression), STAT-000009 (multinomial regression), STAT-000017 (measurement error)

## 1. Scope and purpose

Linear regression models the relationship between a continuous outcome and one or more predictors by fitting a hyperplane: Y = β₀ + β₁X₁ + … + βₖXₖ + ε. It is the foundational multivariable method in medical research, used for adjustment (controlling confounders), prediction, and causal estimation under assumptions. This record covers the model, estimation, interpretation, diagnostics, and extensions.



## 2. Model and estimation

**Simple linear regression** (one predictor): Yᵢ = β₀ + β₁Xᵢ + εᵢ, with εᵢ ~ N(0, σ²) independent.
- β₁ = slope: expected change in Y per unit increase in X.
- β₀ = intercept: expected Y when X = 0 (interpret only if meaningful).

**Multiple linear regression** adds predictors; each βⱼ is the effect of Xⱼ *adjusting for* all other covariates — the coefficient of a confounder-adjusted association.

**Estimation:** ordinary least squares (OLS) minimizes Σ residuals². The Gauss–Markov theorem guarantees OLS is the best linear unbiased estimator (BLUE) when errors are uncorrelated with constant variance — normality is needed only for exact small-sample inference, not for unbiasedness.

## 3. Interpretation

- Coefficients are in outcome units per predictor unit; standardize predictors or report per clinically meaningful unit (e.g., per 10 mmHg).
- **p-values and CIs** test/quantify each coefficient; the overall F-test evaluates the model jointly.
- **R²** = proportion of outcome variance explained (0–1); adjusted R² penalizes for predictor count. R² says nothing about causality or prediction quality on new data.
- **Partial R² / semi-partial correlations** quantify each predictor's unique contribution.

## 4. Assumptions and diagnostics

1. **Linearity** — check residual-vs-fitted plots; add polynomial/spline terms or transform.
2. **Independence** — residuals uncorrelated; violated by clustering (use mixed models, cluster-robust SEs) and repeated measures.
3. **Homoscedasticity** — constant error variance; funnel-shaped residual plots indicate heteroscedasticity → weighted least squares, robust SEs, or transformation (log for right-skewed outcomes like costs).
4. **Normality of residuals** — matters for small-sample inference; check Q–Q plot; with large n the CLT protects coefficient inference.
5. **No perfect multicollinearity** — variance inflation factors (VIF > 5–10 warn); correlated predictors inflate SEs without bias.
6. **No influential outliers** — leverage, Cook's distance; robust regression (Huber, quantile regression) for heavy-tailed errors.

![Fourier series → square wave (Gibbs phenomenon)](assets/fourier.png) <!-- asset:medicine_master_corpus-fourier.png -->

## 5. Extensions used in medicine

- **Transformations:** log outcome → multiplicative effects (ratio interpretation); Box–Cox.
- **Polynomial/spline terms:** nonlinear dose–response (restricted cubic splines common for continuous risk factors).
- **Interaction terms:** effect modification (X₁·X₂); test and report interactions deliberately, not by fishing.
- **Robust and quantile regression:** for outliers and for modeling the median or other quantiles (e.g., healthcare costs).
- **Generalized linear models (GLM):** extend to binary (logistic, STAT-000008), count (Poisson/negative binomial), and other outcomes.
- **Mixed-effects models:** for clustered/hierarchical data (patients in hospitals, repeated measures) — random intercepts/slopes.
- **Penalized regression (ridge, lasso, elastic net):** for high-dimensional prediction (p > n), omics data.

## 6. Pitfalls

- Interpreting adjusted coefficients causally without a causal design (randomization or valid adjustment for confounding).
- Overfitting with too many predictors relative to events (rule of thumb ~10–20 events per predictor for binary outcomes; fewer for continuous).
- Extrapolating beyond the data range.
- Ignoring model diagnostics.

## 7. Software

R (`lm()`, `glm()`, `lme4`, `quantreg`), Stata (`regress`, `mixed`), SAS `PROC REG/GLM/MIXED`, Python `statsmodels`, scikit-learn.

## 8. Safety note

Regression coefficients describe associations; causal claims require causal designs and assumptions (see STAT-000015).
