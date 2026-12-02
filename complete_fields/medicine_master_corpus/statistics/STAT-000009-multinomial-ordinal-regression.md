---
title: "STAT-000009 — Multinomial, Ordinal, and Other Regression Models for Categorical and Count Outcomes"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000009-multinomial-ordinal-regression.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000002 (distributions), STAT-000007 (linear regression), STAT-000008 (logistic regression), STAT-000010 (survival), STAT-000018 (longitudinal data)"
---
# STAT-000009 — Multinomial, Ordinal, and Other Regression Models for Categorical and Count Outcomes

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000002 (distributions), STAT-000007 (linear regression), STAT-000008 (logistic regression), STAT-000010 (survival), STAT-000018 (longitudinal data)

## 1. Scope and purpose

Binary logistic regression (STAT-000008) extends naturally to outcomes with more than two categories, and to count outcomes through the generalized linear model (GLM) framework. This record covers multinomial and ordinal logistic regression, Poisson/negative binomial models, and related methods for nominal/ordinal/count data common in medicine (cancer subtypes, functional status grades, hospitalizations, adverse event counts).




## 2. Multinomial logistic regression

For a nominal outcome with J categories, choose a reference category and fit J−1 binary logits simultaneously:

log[P(Y=j|X)/P(Y=ref|X)] = β₀ⱼ + βⱼᵀX, for j = 1,…,J−1

- Coefficients are log-odds ratios relative to the reference category; e^β gives ORs.
- Estimated by maximum likelihood; standard errors account for the simultaneous fit.
- Applications: cancer histology/subtype prediction, cause-of-death attribution (competing risks context), disease classification.

**Assumptions:** independence of irrelevant alternatives (IIA) — the ratio of probabilities between any two categories is unaffected by other categories. IIA can be violated (e.g., nested disease categories); alternatives include nested logit or mixed logit models.

## 3. Ordinal logistic regression

For ordered categories (mild/moderate/severe; NYHA class; ECOG score), two main families:

- **Cumulative link models (proportional odds):** models P(Y ≤ j) via a single set of coefficients plus category-specific thresholds (cutpoints). Assumes the effect of predictors is constant across all cutpoints — the proportional odds assumption. Violations (non-proportional effects) can be handled by partial proportional odds models.
- **Continuation-ratio / adjacent-category models:** model transitions between adjacent categories; useful for staged disease progression.
- **Adjacent-category logit:** models P(Y=j+1)/P(Y=j) odds — proportional odds on adjacent categories.

## 4. Count outcomes: Poisson and negative binomial regression

For counts Y (events per person, hospitalizations, falls):

- **Poisson regression:** log[E(Y)] = β₀ + βᵀX (with offset for person-time: log(person-time) as offset term). e^β = incidence rate ratio (IRR).
- **Overdispersion:** Poisson assumes Var(Y) = E(Y); real counts are often overdispersed (Var > E) due to unmeasured heterogeneity → underestimated SEs. Solutions: **negative binomial regression** (adds a dispersion parameter), quasi-Poisson, or robust SEs.
- **Zero-inflation:** excess zeros (e.g., "never hospitalized" vs. "sometimes hospitalized") → zero-inflated Poisson/NB or hurdle models.
- **Rare events with small samples:** exact Poisson methods.

## 5. Other relevant models

- **Beta regression:** outcomes on (0,1) — proportions like percentage of lung function, adherence rates. Complements logit-normal models.
- **Compositional data:** Dirichlet/multinomial models for microbiome or time-use data.
- **Ordinal mixed models:** ordered outcomes with clustering (e.g., pain scores repeated over time).
- **Adjacent-category / stereotype models:** parsimonious alternatives for ordinal data.

## 6. Diagnostics and pitfalls

- Check proportional odds assumption for ordinal models (score test, graphical checks); relax it if violated.
- For counts, always check overdispersion (Pearson χ²/df ≈ 1 under Poisson) and zero-inflation.
- Categorical predictors with sparse cells → separation; collapse categories or penalize.
- Sample size: multinomial models need many events per category; sparse categories destabilize estimates — consider collapsing rare categories.
- Interpretation parallels logistic regression: exponentiated coefficients are ratios of odds/rates; always specify the reference category.

## 7. Software

R (`nnet::multinom`, `MASS::polr`, `ordinal::clm`, `MASS::glm.nb`, `pscl::zeroinfl`, `brms` for Bayesian versions), Stata (`mlogit`, `ologit`, `nbreg`, `zinb`), SAS `PROC LOGISTIC/GENMOD/NLMIXED`, Python `statsmodels` (MNLogit, OrderedModel, NegativeBinomial), PyMC/Stan for Bayesian.

## 8. Safety note

Model choice must match the outcome's measurement scale; misclassifying ordinal data as nominal (or vice versa) distorts inference and interpretation.
