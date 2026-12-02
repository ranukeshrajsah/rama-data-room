---
title: "STAT-000003 — Confidence Intervals"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000003-confidence-intervals.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000001 (descriptive statistics), STAT-000004 (hypothesis testing), STAT-000006 (Bayesian inference), STAT-000013 (sample size)"
---
# STAT-000003 — Confidence Intervals

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000001 (descriptive statistics), STAT-000004 (hypothesis testing), STAT-000006 (Bayesian inference), STAT-000013 (sample size)

## 1. Scope and purpose

A confidence interval (CI) quantifies the precision of an estimate by giving a range of plausible values for the unknown population parameter. CIs complement p-values (STAT-000004/000005) by expressing magnitude and uncertainty rather than a binary decision.

## 2. Core concepts

**Frequentist interpretation.** A 95% CI is constructed by a procedure that, over repeated sampling, captures the true parameter 95% of the time. It is incorrect to say "there is a 95% probability the true value lies in this interval" under the frequentist framework — the parameter is fixed; the interval is random. (Bayesian credible intervals permit the probabilistic statement — see STAT-000006.)

**Construction.** For an estimate θ̂ with standard error SE, the Wald interval is θ̂ ± z*·SE (z* = 1.96 for 95%). Examples:
- Mean of normal data with known σ: x̄ ± 1.96·σ/√n
- Mean with estimated σ: x̄ ± t_{n−1,0.975}·s/√n (t critical values, wider for small n)
- Proportion (large sample): p̂ ± 1.96·√[p̂(1−p̂)/n]
- Difference of two means: (x̄₁ − x̄₂) ± t*·SE_diff
- Log-scale then exponentiate for ratios (RR, OR, HR): compute CI on log scale, exponentiate endpoints — asymmetric intervals on the ratio scale.

**Coverage and confidence level.** Nominal 95% coverage holds only if assumptions are met. Poor coverage arises from: small samples with skewed data, proportions near 0 or 1 (use Wilson score or exact Clopper–Pearson intervals), clustered/paired data analyzed as independent, and model misspecification.

## 3. CI width determinants

- Sample size: width ∝ 1/√n — quadrupling n halves the width.
- Variability of the data.
- Confidence level: 99% intervals are wider than 95%.
- Design: cluster-randomized trials and paired designs change the effective SE.

## 4. Interpretation in clinical research

- Report effect estimate **with** its CI; e.g., "mean difference 4.2 mmHg (95% CI 1.8–6.6)".
- If the CI excludes the null value, the result is "statistically significant" at the corresponding α — the CI and p-value are two presentations of the same evidence. A p = 0.049 and a CI just excluding zero are the same statement.
- CI including clinically important effects as well as the null → inconclusive, not "no effect". Absence of evidence ≠ evidence of absence.
- Width conveys clinical relevance: a statistically significant but trivially small effect with a tight CI may not matter; a wide CI spanning both null and large effects indicates insufficient information.

## 5. Common pitfalls

- Using SE or SD in place of CI half-width.
- Comparing overlapping CIs of two groups instead of testing the difference directly (CIs of individual groups may overlap while the difference is significant).
- "CI shopping" — choosing the level post hoc.
- Applying normal-approximation CIs to rare events or small samples.

## 6. Alternatives and extensions

- **Bootstrap CIs** (percentile, BCa) for complex statistics without closed-form SEs.
- **Profile likelihood / exact intervals** for small samples and proportions.
- **Confidence sequences** and group-sequential boundaries for interim analyses (see STAT-000014).
- **Credible intervals** in Bayesian analysis (STAT-000006).

## 7. Safety note

CIs express statistical uncertainty only; they do not capture bias, confounding, or model misspecification, which may dominate error in observational research.
