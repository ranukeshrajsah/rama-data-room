---
title: "STAT-000015 — Causal Inference in Observational Studies: Confounding, Propensity Scores, Instrumental Variables, and DAGs"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000015-observational-causal-inference.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000007/000008 (regression), STAT-000010 (survival), STAT-000016 (missing data), STAT-000022 (epidemiological measures), EV-000004 (cohort studies), EV-000014 (bias taxonomy)"
---
# STAT-000015 — Causal Inference in Observational Studies: Confounding, Propensity Scores, Instrumental Variables, and DAGs

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000007/000008 (regression), STAT-000010 (survival), STAT-000016 (missing data), STAT-000022 (epidemiological measures), EV-000004 (cohort studies), EV-000014 (bias taxonomy)

## 1. Scope and purpose

Randomized trials are the gold standard for causal inference, but many questions cannot be randomized (harmful exposures, rare outcomes, long latency, ethical constraints). Observational studies must adjust for confounding — the central challenge of epidemiology. This record covers the causal inference framework, confounding control strategies, propensity score methods, instrumental variables, and causal diagrams.

## 2. The causal framework

**Confounding** occurs when a third variable causes both exposure and outcome, creating a spurious association. The backdoor criterion (in DAG terms): adjust for a set of variables that blocks all backdoor paths from exposure to outcome without opening new ones.

**Key assumptions for causal claims:**
- **Exchangeability/ignorability:** conditional on measured covariates, treated and untreated are comparable (no unmeasured confounding).
- **Positivity/overlap:** every covariate pattern has both treated and untreated individuals.
- **Consistency/SUTVA:** observed outcomes correspond to the intervention; no interference between units.
- **Correct model specification.**

## 3. Covariate adjustment strategies

- **Multivariable regression:** include confounders as covariates — standard but relies on correct functional form; include splines/interactions for continuous confounders.
- **Propensity score (PS):** probability of treatment given covariates, estimated by logistic regression. Uses:
  - **Matching:** pair treated/untreated with similar PS (1:1, 1:k, caliper); discards unmatched — changes target population.
  - **Stratification:** quintiles of PS; residual confounding within strata.
  - **Weighting:** inverse probability of treatment weighting (IPTW) — creates pseudo-population where treatment is independent of covariates; weights = 1/PS for treated, 1/(1−PS) for untreated. Doubly robust methods combine outcome and treatment models.
  - **Covariate balancing propensity score (CBPS):** estimates PS to directly balance covariates.
  - Diagnostics: standardized mean differences (<0.1), weight distributions, overlap plots.
- **G-computation/standardization:** model outcome, predict under each treatment, average — natural for time-varying confounding.
- **Target trial emulation:** design observational analysis to mimic a hypothetical RCT (eligibility, assignment, grace periods, follow-up) — increasingly influential framework.

## 4. Instrumental variables (IV)

When unmeasured confounding is suspected, an **instrument** is a variable that affects the outcome only through the exposure (relevance) and shares no common causes with the outcome (exclusion restriction).

- **Two-stage least squares (2SLS):** first stage predicts exposure from instrument(s); second stage regresses outcome on predicted exposure.
- IV estimates the **local average treatment effect (LATE)** — effect in compliers (those who would take treatment if encouraged by the instrument), not the population average.
- Weak instruments (F < 10 in first stage) bias toward the confounded estimate and inflate variance.
- Medical examples: physician prescribing preference as instrument for treatment; genetic variants (Mendelian randomization) for modifiable risk factors.

## 5. Directed acyclic graphs (DAGs)

DAGs graphically encode assumed causal structure. Uses:
- Identifying confounders (common causes of exposure and outcome).
- Identifying colliders (common effects — conditioning on them *opens* spurious paths; e.g., conditioning on hospitalization can induce bias).
- Selecting adjustment sets via the backdoor criterion.
- Distinguishing confounders from mediators (do not adjust for mediators when estimating total effect).
- Tools: DAGitty, dagitty R package.

## 6. Other methods

- **Difference-in-differences:** compares outcome changes over time between treated and control groups — assumes parallel trends absent treatment.
- **Regression discontinuity:** exploits cutoff-based assignment (e.g., treatment threshold at biomarker level).
- **Interrupted time series:** policy changes over time.
- **Negative controls and falsification tests:** outcomes that should *not* be affected test for residual bias.
- **Sensitivity analysis for unmeasured confounding:** E-value (minimum strength of unmeasured confounder needed to explain away an association); Rosenbaum bounds for matched designs.

## 7. Pitfalls

- Adjusting for mediators or colliders.
- Propensity score methods cannot fix unmeasured confounding — only measured covariates.
- Overlap violations → extreme weights, instability.
- Assuming exchangeability without justification.
- Confusing association with causation in non-randomized data.

## 8. Software

R (`MatchIt`, `WeightIt`, `twang`, `dagitty`, `ivmodel`, `fixest`), Stata (`psmatch2`, `teffects`, `ivregress`), SAS, Python (`econml`, `dowhy`, `causalml`).

## 9. Safety note

Causal claims from observational data require explicit assumptions; results should be interpreted as associations unless the causal assumptions are defensible.
