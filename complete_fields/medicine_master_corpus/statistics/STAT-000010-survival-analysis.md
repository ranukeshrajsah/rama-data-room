---
title: "STAT-000010 — Survival Analysis: Kaplan–Meier, Log-Rank, and Cox Proportional Hazards"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000010-survival-analysis.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000002 (exponential/Weibull distributions), STAT-000004 (hypothesis testing), STAT-000006 (Bayesian inference), STAT-000008 (logistic regression), STAT-000014 (RCT analysis), STAT-000022 (epidemiological measures)"
---
# STAT-000010 — Survival Analysis: Kaplan–Meier, Log-Rank, and Cox Proportional Hazards

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000002 (exponential/Weibull distributions), STAT-000004 (hypothesis testing), STAT-000006 (Bayesian inference), STAT-000008 (logistic regression), STAT-000014 (RCT analysis), STAT-000022 (epidemiological measures)

## 1. Scope and purpose

Survival analysis (time-to-event analysis) handles outcomes where the time until an event matters and some participants never experience it during follow-up. The defining feature is **censoring**: participants lost to follow-up or event-free at study end contribute partial information. Simply analyzing only those with events, or treating censored times as events/non-events, biases results. This record covers the core nonparametric and semiparametric methods.

## 2. Core concepts

- **Survival function S(t):** probability of surviving beyond time t. S(0) = 1, decreasing to 0 (or to the censoring proportion).
- **Hazard function h(t):** instantaneous event rate at time t given survival to t — the force of mortality. h(t) = −d ln S(t)/dt. Cumulative hazard H(t) = ∫h.
- **Censoring:** right-censoring (still event-free at last contact) is standard; left- and interval-censoring occur in screening/detection contexts.
- **Independent censoring assumption:** censored individuals have the same future hazard as those remaining under observation — violated if sicker patients drop out differentially (informative censoring → bias).

## 3. Kaplan–Meier estimator

The product-limit estimator computes S(t) as a product over event times:

Ŝ(t) = Π_{tᵢ≤t} (1 − dᵢ/nᵢ)

where dᵢ = events at tᵢ and nᵢ = number at risk just before tᵢ. It produces the familiar step-function survival curve. **Median survival** = smallest t with Ŝ(t) ≤ 0.5. The **Greenwood formula** gives pointwise standard errors for confidence bands.

Key properties: nonparametric (no distribution assumed); handles censoring; curve becomes undefined beyond the last event time if the tail is censored.

## 4. Comparing survival curves

- **Log-rank test:** compares observed vs. expected events across groups at each event time, weighted (typically equally). Sensitive to differences throughout follow-up; best for proportional hazards alternatives. Variants: Peto–Peto, Fleming–Harrington weights for early/late differences.
- **Restricted mean survival time (RMST):** the area under the survival curve up to a pre-specified time τ — a model-free effect measure robust to non-proportional hazards, increasingly recommended alongside hazard ratios.
- **Median survival difference** and survival probabilities at landmark times (e.g., 5-year survival) are clinically interpretable summaries.

## 5. Cox proportional hazards model

**h(t|X) = h₀(t)·exp(β₁X₁ + … + βₖXₖ)**

- The **baseline hazard h₀(t)** is unspecified (semiparametric) — no distribution assumption; coefficients are estimated by partial likelihood.
- **Hazard ratio (HR) = e^β:** multiplicative change in hazard per unit X, assumed constant over time. HR = 1 → no effect; HR < 1 → protective.
- **Proportional hazards assumption:** HR constant over follow-up — test with Schoenfeld residuals, log-log plots, or time-varying coefficients. Violations (common in oncology immunotherapy, where effects emerge late) require stratification, time-varying coefficients, or RMST analysis.
- Extensions: **stratified Cox** (different baseline hazards per stratum, shared coefficients), **frailty models** (random effects for clustering), **competing risks** (cause-specific hazards or Fine–Gray subdistribution hazards — see below).

## 6. Competing risks

When multiple mutually exclusive events can occur (death vs. transplant; relapse vs. death), standard KM treats competing events as censored — overestimating the cause-specific cumulative incidence. Proper methods: **cause-specific Cox models** and **Fine–Gray subdistribution hazards models** estimate cumulative incidence functions (CIF) for each event type.

## 7. Parametric survival models

When a distributional form is plausible or extrapolation needed: exponential (constant hazard), Weibull (monotone hazard), Gompertz, log-logistic, log-normal. Enable prediction of survival beyond observed follow-up and smooth hazard estimates. Accelerated failure time (AFT) models parameterize time directly rather than hazard.

## 8. Pitfalls

- Treating censored observations as non-events.
- Ignoring informative censoring or loss to follow-up related to prognosis.
- Reporting HR without checking proportional hazards.
- Using KM curves for competing-risks endpoints without CIF.
- Extrapolating survival beyond data support.

## 9. Software

R (`survival` package: `survfit`, `coxph`, `survdiff`; `cmprsk` for competing risks), Stata (`stset`, `sts`, `stcox`, `stcrreg`), SAS `PROC PHREG/LIFEREG`, Python `lifelines`, `scikit-survival`.

## 10. Safety note

Survival estimates are population-level; individual prognosis requires clinical context and validated prediction models.
