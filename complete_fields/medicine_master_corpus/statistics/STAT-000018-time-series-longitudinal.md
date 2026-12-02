---
title: "STAT-000018 — Time Series and Longitudinal Data Analysis"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000018-time-series-longitudinal.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000002 (distributions), STAT-000004 (hypothesis testing), STAT-000007 (regression), STAT-000010 (survival), STAT-000016 (missing data), STAT-000019 (spatial statistics)"
---
# STAT-000018 — Time Series and Longitudinal Data Analysis

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000002 (distributions), STAT-000004 (hypothesis testing), STAT-000007 (regression), STAT-000010 (survival), STAT-000016 (missing data), STAT-000019 (spatial statistics)

## 1. Scope and purpose

Medical data often arrive as repeated measurements over time — vital signs in ICU, HbA1c over years, cognitive scores in aging cohorts, disease surveillance counts. Two related but distinct frameworks apply: **longitudinal data analysis** (repeated measures on individuals, typically with interest in individual trajectories and between-subject differences) and **time series analysis** (single or few series observed over time, typically with interest in temporal patterns, forecasting, and intervention effects). This record covers both.


## 2. Longitudinal data: core models

**The challenge:** repeated observations on the same individual are correlated; treating them as independent inflates Type I error and underestimates SEs.

- **Repeated measures ANOVA:** classic approach; requires complete data and sphericity (compound symmetry) — restrictive; Greenhouse–Geisser/Huynh–Feldt corrections for violation.
- **Mixed-effects models (multilevel/hierarchical models):** the modern standard.
  - Random intercepts: individuals have different baseline levels.
  - Random slopes: individuals have different rates of change.
  - Fixed effects: population-average effects of predictors.
  - Handles unbalanced data and missing-at-random outcomes (ML estimation) — see STAT-000016.
  - Extensions: nonlinear (splines) trajectories, latent class growth models (subgroups with distinct trajectories), joint longitudinal-survival models.
- **Generalized estimating equations (GEE):** population-averaged effects for non-normal outcomes (binary, counts); robust to correlation misspecification but requires MCAR missingness.
- **Transition models:** model the probability of moving between states (e.g., disease severity grades) as a function of current state and covariates — Markov models for disease progression.

**Key distinction:** mixed models give *subject-specific* (conditional) effects; GEE gives *population-averaged* (marginal) effects. For logistic models these differ (non-collapsibility).

## 3. Time series analysis: core concepts

- **Components:** trend, seasonality, cyclical variation, irregular noise. Decomposition methods (classical, STL) separate these.
- **Stationarity:** mean, variance, and autocorrelation structure constant over time. Most models require stationarity; transformations (differencing, logging) achieve it.
- **Autocorrelation function (ACF) and partial ACF (PACF):** diagnose dependence structure and guide model order selection.

**Core models:**
- **ARIMA(p,d,q):** autoregressive (p lags), differencing (d for stationarity), moving average (q lags) — the workhorse for univariate forecasting.
- **SARIMA:** seasonal extension for periodic patterns (e.g., influenza surveillance).
- **Exponential smoothing (ETS):** alternative forecasting family; automatic selection via `auto.arima`/`ets`.
- **State-space models / structural time series:** trend + seasonal + regression components; handle missing data naturally.
- **Dynamic regression / transfer function models:** time series outcomes with time-varying or lagged covariates.

**Intervention analysis:** interrupted time series (ITS) designs evaluate policy or treatment changes — segmented regression estimates level and slope changes before/after intervention, controlling for underlying trends. A quasi-experimental design for natural experiments.

## 4. Longitudinal vs. time series: when each applies

- Many individuals × few time points → longitudinal (mixed models).
- Few individuals × many time points → time series (ARIMA, state-space).
- Many individuals × many time points → longitudinal with temporal correlation (mixed models with temporal covariance, or functional data analysis).
- Disease surveillance (population counts over time) → time series (ARIMA, nowcasting).

## 5. Specialized medical applications

- **Intensive care monitoring:** continuous vital sign streams — early warning scores, change-point detection, anomaly detection.
- **Digital biomarkers/wearables:** high-frequency physiological data — circadian rhythm analysis, activity patterns.
- **Epidemiological surveillance:** infectious disease incidence forecasting (influenza, COVID-19) — ARIMA, state-space, nowcasting with reporting delays.
- **Clinical trials with repeated endpoints:** MMRM is the regulatory standard for longitudinal continuous outcomes.
- **Disease progression modeling:** joint models linking longitudinal biomarkers to time-to-event outcomes.

## 6. Pitfalls

- Ignoring within-subject correlation (treating repeated measures as independent).
- Using complete-case analysis when mixed models or MI would use all data.
- Applying time series methods to non-stationary data without differencing.
- Overfitting ARIMA orders; using AIC/BIC and residual diagnostics.
- Confusing subject-specific and population-averaged effects.

## 7. Software

R (`lme4`, `nlme`, `geepack`, `forecast`, `vars`, `KFAS`, `bamlss`), Stata (`mixed`, `xtreg`, `xtgee`, `arima`, `newey`), SAS `PROC MIXED/GENMOD/ARIMA/ETS`, Python (`statsmodels` MixedLM/ARIMA, `pykalman`).

## 8. Safety note

Time series forecasts and longitudinal trajectories are population-level patterns; individual clinical decisions require clinical context and validated prediction models.
