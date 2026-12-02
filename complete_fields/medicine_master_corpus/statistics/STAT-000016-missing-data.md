---
title: "STAT-000016 — Missing Data: Mechanisms, Diagnostics, and Analysis Methods"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000016-missing-data.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000003 (confidence intervals), STAT-000007/000008 (regression), STAT-000010 (survival), STAT-000014 (RCT analysis), STAT-000015 (causal inference)"
---
# STAT-000016 — Missing Data: Mechanisms, Diagnostics, and Analysis Methods

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000003 (confidence intervals), STAT-000007/000008 (regression), STAT-000010 (survival), STAT-000014 (RCT analysis), STAT-000015 (causal inference)

## 1. Scope and purpose

Missing data are ubiquitous in medical research — dropout from trials, incomplete questionnaires, unmeasured laboratory values, loss to follow-up. How missingness is handled can change conclusions as much as the treatment effect itself. This record covers the missing-data taxonomy, diagnostic assessment, and principled analysis methods.

## 2. The missing-data taxonomy (Rubin's framework)

Let Y_obs = observed data, Y_mis = missing data, R = missingness indicator, X = covariates.

- **MCAR (missing completely at random):** missingness is independent of both observed and unobserved data. Example: laboratory sample lost due to equipment failure unrelated to patient. Complete-case analysis is unbiased (though inefficient).
- **MAR (missing at random):** missingness depends on *observed* data but not on the unobserved values themselves, given the observed data. Example: sicker patients (with observed low baseline scores) more likely to drop out. Valid methods: maximum likelihood, multiple imputation, inverse probability weighting, mixed models.
- **MNAR (missing not at random / non-ignorable):** missingness depends on the unobserved values themselves, even after conditioning on observed data. Example: patients with the worst outcomes refuse follow-up. Requires untestable assumptions — sensitivity analysis essential.

MAR is the standard working assumption but cannot be verified from the data alone — it is an untestable assumption. The plausibility of MAR depends on what variables are observed (rich baseline data make MAR more plausible).

## 3. Why naive methods fail

- **Complete-case analysis:** unbiased only under MCAR; inefficient (discards data); under MAR, complete cases are a selected subsample → biased estimates and underestimated SEs.
- **Last observation carried forward (LOCF):** imputes the last observed value — implicitly assumes the outcome freezes at dropout, biologically implausible for progressive conditions; can bias toward null or away depending on trajectory. Now discouraged by regulatory and methodological guidance.
- **Mean/median imputation:** underestimates variance, distorts correlations, biases regression coefficients toward zero.
- **Worst-case/best-case imputation:** sensitivity analyses only, not primary methods.

## 4. Principled methods

**Maximum likelihood (ML):** models the observed-data likelihood directly; valid under MAR if the model is correctly specified. Mixed-effects models for repeated measures (MMRM) are a standard ML approach for longitudinal outcomes.

**Multiple imputation (MI):** the dominant practical method.
- Impute missing values m times (typically m = 20–100) from their conditional distribution given observed data, creating m complete datasets.
- Analyze each dataset separately; pool results using Rubin's rules (within-imputation variance + between-imputation variance).
- Methods: multivariate normal imputation (continuous), logistic regression imputation (binary), predictive mean matching, chained equations (MICE) for arbitrary variable types.
- MI requires the imputation model to include all variables related to missingness and the outcome — " congeniality" with the analysis model.
- Software: R `mice`, Stata `mi impute`, SAS `PROC MI`, Python `statsmodels`/`sklearn` pipelines.

**Inverse probability weighting (IPW):** weight complete observations by the inverse of their probability of being observed (estimated from a missingness model). Creates a pseudo-population where missingness is eliminated. Can be combined with MI (doubly robust).

**Full-information maximum likelihood and GEE with weights:** alternatives with different robustness properties.

## 5. Diagnostics

- Report missingness counts and patterns (monotone vs. arbitrary; by treatment arm and baseline covariates).
- Compare baseline characteristics of completers vs. dropouts.
- Assess whether missingness plausibly depends on unobserved outcomes (MNAR concern).
- Sensitivity analyses: repeat analysis under plausible MNAR scenarios (e.g., tipping-point analysis, pattern-mixture models, delta adjustment).

## 6. Special settings

- **Longitudinal/repeated measures:** mixed models and MI handle intermittent and monotone missingness; dropout mechanisms need careful modeling.
- **Survival data:** censoring is the survival analogue of missingness; informative censoring (dependent on prognosis) biases KM/Cox — sensitivity analysis needed.
- **Questionnaire data:** item nonresponse vs. whole-instrument nonresponse; multiple imputation at item level preserves partial information.

## 7. Reporting

CONSORT and STROBE require reporting of missing-data amounts, reasons, and handling. The planned method should be pre-specified in the analysis plan.

## 8. Safety note

Missing-data handling can materially change trial conclusions; regulators (FDA, EMA) expect principled methods with sensitivity analyses, not ad hoc imputation.
