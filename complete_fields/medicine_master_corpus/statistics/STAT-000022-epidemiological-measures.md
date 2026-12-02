---
title: "STAT-000022 — Epidemiological Measures of Association and Impact: RR, OR, HR, SMR, and Related Indices"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000022-epidemiological-measures.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000008 (logistic regression), STAT-000010 (survival), STAT-000011 (meta-analysis), STAT-000012 (diagnostic statistics), STAT-000015 (causal inference)"
---
# STAT-000022 — Epidemiological Measures of Association and Impact: RR, OR, HR, SMR, and Related Indices

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000008 (logistic regression), STAT-000010 (survival), STAT-000011 (meta-analysis), STAT-000012 (diagnostic statistics), STAT-000015 (causal inference)

## 1. Scope and purpose

Epidemiological measures quantify the strength of association between exposures and outcomes, the impact of exposures on populations, and the accuracy of screening tests. This record covers the core measures of association (RR, OR, HR, rate ratio), measures of impact (risk difference, attributable fraction, number needed to treat/harm), the standardized mortality/morbidity ratio, and their interpretation and limitations.

## 2. Measures of association

### Risk ratio (relative risk, RR)

RR = risk in exposed / risk in unexposed = [a/(a+b)] / [c/(c+d)]

- Range: 0 to ∞; RR = 1 → no association; RR > 1 → increased risk; RR < 1 → decreased risk.
- Most interpretable measure for cohort studies and RCTs with binary outcomes.
- Cannot be computed directly in case-control studies (risks unknown).

### Odds ratio (OR)

OR = [a·d] / [b·c] = odds of outcome in exposed / odds of outcome in unexposed

- Range: 0 to ∞; OR = 1 → no association.
- The only directly estimable measure in case-control studies.
- For rare outcomes (risk < 10%), OR ≈ RR; for common outcomes, OR exaggerates the RR — a 2-fold OR might correspond to a 1.3-fold RR.
- Non-collapsible: the OR depends on the distribution of covariates even when the underlying risk ratio is constant — a mathematical property, not a bias.
- Logistic regression coefficients exponentiate to adjusted ORs (STAT-000008).

### Hazard ratio (HR)

HR = hazard in exposed / hazard in unexposed — from Cox proportional hazards models (STAT-000010).

- Instantaneous rate ratio; assumes proportional hazards.
- HR ≠ RR: HR is a rate ratio over time, RR is a cumulative risk ratio at a point in time; they diverge when hazards are non-proportional or follow-up is long.
- For rare events and short follow-up, HR ≈ RR.

### Rate ratio / incidence rate ratio (IRR)

IRR = incidence rate in exposed / incidence rate in unexposed — for person-time data (Poisson regression, STAT-000009).

- Appropriate when follow-up time varies; handles recurrent events.

### Standardized mortality/morbidity ratio (SMR)

SMR = observed deaths / expected deaths, where expected = Σ (person-yearsᵢ × rateᵢ) using a reference population's age/sex-specific rates.

- SMR = 1 → mortality equals reference; SMR > 1 → excess; SMR < 1 → deficit.
- Indirect standardization: uses the study population's person-time distribution applied to reference rates — appropriate when stratum-specific rates in the study population are unstable.
- Confidence intervals typically Poisson-based.
- SMR is a ratio of rates, not a measure of association per se — it compares observed to expected under a reference.

## 3. Measures of impact

### Risk difference (RD) / absolute risk reduction (ARR)

RD = risk₁ − risk₀ — the absolute difference in risk between exposed and unexposed.

- ARR = RD when the exposure is protective (RD < 0).
- More clinically interpretable than RR for individual decision-making; less sensitive to baseline risk than RR.

### Attributable fraction (AF) / population attributable fraction (PAF)

- **Attributable fraction among exposed (AFe):** proportion of cases among the exposed attributable to the exposure = (RR − 1)/RR.
- **Population attributable fraction (PAF):** proportion of cases in the total population attributable to the exposure = Pₑ(RR − 1) / [Pₑ(RR − 1) + 1], where Pₑ = exposure prevalence.
- Levin's formula: PAF = Pₑ(RR − 1) / [Pₑ(RR − 1) + 1].
- For protective exposures, analogous prevented fraction.

### Number needed to treat/harm (NNT/NNH)

NNT = 1/|RD| — number of patients who must receive the intervention to prevent (or cause) one additional event.

- Always report with CI; NNT is sensitive to baseline risk.
- NNH = 1/|RD| for harm.
- Fragility index: minimum number of events that would change significance.

## 4. Measures of screening/diagnostic accuracy

- **Sensitivity, specificity, PPV, NPV, likelihood ratios, AUC** — see STAT-000012 for full coverage.

## 5. Choosing the right measure

| Study design | Primary measure |
|---|---|
| RCT, cohort, cross-sectional | RR (binary), RD, HR (time-to-event) |
| Case-control | OR |
| Person-time / incidence rates | IRR, rate difference |
| Screening program | Se, Sp, PPV, NPV, LR |
| Small-area comparison | SMR, directly standardized rate |
| Intervention trials | ARR, NNT, NNH |
| Prognostic models | HR, AUC, calibration |

## 6. Interpretation pitfalls

- **OR ≠ RR for common outcomes** — do not interpret OR as RR without checking outcome rarity.
- **HR ≠ RR** — different estimands; HR depends on follow-up duration and hazard shape.
- **SMR depends on the reference population** — different references give different SMRs.
- **PAF depends on exposure prevalence** — population-specific; cannot transport across populations.
- **NNT depends on baseline risk** — a treatment with NNT = 20 in high-risk patients may have NNT = 200 in low-risk patients.
- **Collapsibility:** RR and RD are collapsible over covariates; OR and HR are not — stratified estimates may differ from marginal ones.
- **Competing risks:** cumulative incidence functions are not simply 1 − survival when competing events exist (see STAT-000010).

## 7. Software

R (`epitools`, `epiR`, `metafor` for pooling), Stata (`epitab`, `cii`, `ir`), SAS `PROC FREQ`, Python `statsmodels`/`scipy.stats`, OpenEpi (free web tool).

## 8. Safety note

Epidemiological measures describe associations in populations; causal interpretation requires appropriate study design and control of confounding (see STAT-000015).
