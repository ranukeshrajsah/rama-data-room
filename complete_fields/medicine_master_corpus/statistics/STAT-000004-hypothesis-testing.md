---
title: "STAT-000004 — Hypothesis Testing and Error Rates"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000004-hypothesis-testing.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000003 (confidence intervals), STAT-000005 (multiple testing), STAT-000013 (sample size), STAT-000014 (RCT analysis), EV-000016 (p-values)"
---
# STAT-000004 — Hypothesis Testing and Error Rates

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000003 (confidence intervals), STAT-000005 (multiple testing), STAT-000013 (sample size), STAT-000014 (RCT analysis), EV-000016 (p-values)

## 1. Scope and purpose

Hypothesis testing formalizes decisions about population parameters given sample data. In medicine it underlies comparisons of treatments, diagnostics, and risk factors. This record covers the Neyman–Pearson framework, error rates, test selection, and interpretation.

## 2. The framework

- **Null hypothesis (H₀):** the default statement of no effect/difference (e.g., no difference in mean outcome between arms). The **alternative (H₁)** is what the researcher hopes to show.
- **Test statistic:** a function of the data whose distribution under H₀ is known (z, t, χ², F statistics).
- **p-value:** the probability, under H₀, of obtaining a result at least as extreme as observed. Small p → data incompatible with H₀.
- **Decision rule:** reject H₀ if p ≤ α (conventionally 0.05). Equivalently, reject if the (1−α) CI excludes the null.

**The two errors**
- **Type I error (α):** rejecting a true H₀ — a false positive. Conventionally set at 0.05; stricter in confirmatory trials, exploratory genomics (with correction), regulatory settings.
- **Type II error (β):** failing to reject a false H₀ — a false negative. **Power = 1 − β**, conventionally ≥ 0.80.
- These trade off: for fixed n, lowering α raises β. Increasing n reduces both.

## 3. Choosing a test

Selection follows data type and design:

| Scenario | Typical tests |
|---|---|
| Two independent means, normal | two-sample t-test (Welch variant if variances unequal) |
| Paired means | paired t-test / Wilcoxon signed-rank |
| Two proportions | chi-square, Fisher exact (small counts), z-test |
| >2 groups | one-way ANOVA / Kruskal–Wallis |
| Association categorical | chi-square, Fisher, Cochran–Armitage (trend) |
| Time-to-event | log-rank test (STAT-000010) |
| Non-normal continuous | Mann–Whitney U, permutation tests, bootstrap |

**Assumptions matter:** independence of observations is the most commonly violated assumption — clustered data (patients within clinics, repeated measures) require mixed models or cluster-robust SEs. Normality matters less for large samples (CLT); it matters critically for small samples and for tests of variance.

## 4. One-sided vs. two-sided tests

Two-sided tests detect differences in either direction and are the default; one-sided tests (α entirely in one tail) are appropriate only when the opposite-direction effect is truly impossible or irrelevant, and require pre-specification. Post-hoc one-sided testing inflates Type I error.

## 5. Interpretation and limitations

- The p-value is **not** the probability that H₀ is true, nor the probability the result is due to chance alone in the colloquial sense; it conditions on H₀ being true.
- A non-significant result does not prove H₀; it indicates insufficient evidence against it, often due to low power.
- p-values do not measure effect size or clinical importance — always report estimates with CIs (STAT-000003).
- Multiple testing inflates Type I error — see STAT-000005.
- The 0.05 threshold is a convention, not a natural law; the ASA (2016) statement recommends reporting effect sizes, CIs, and full p-values rather than binary significance.

## 6. Beyond the single test

- **Equivalence/non-inferiority tests** reverse the burden: show the CI of the difference lies within a pre-specified margin.
- **Sequential and group-sequential testing** control α across interim looks (O'Brien–Fleming, Lan–DeMets alpha spending; see STAT-000014).
- **Bayesian hypothesis testing** computes posterior probabilities directly (STAT-000006).

## 7. Safety note

Statistical significance is not clinical significance; treatment decisions require effect magnitude, safety, and patient context.
