---
title: "STAT-000013 — Sample Size and Statistical Power"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000013-sample-size-power.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000002 (distributions), STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000007/000008 (regression), STAT-000010 (survival), STAT-000014 (RCT design)"
---
# STAT-000013 — Sample Size and Statistical Power

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000002 (distributions), STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000007/000008 (regression), STAT-000010 (survival), STAT-000014 (RCT design)

## 1. Scope and purpose

Sample size calculation determines how many participants are needed to detect an effect of a given size with specified confidence, or to estimate a parameter with desired precision. An underpowered study wastes resources and produces unreliable results; an overpowered study exposes participants to risk unnecessarily. This record covers the principles, formulas, and practical considerations for common designs.

## 2. Core concepts

**Type I error (α):** probability of false positive; conventionally 0.05 (two-sided). **Type II error (β):** probability of false negative; **power = 1 − β**, conventionally 0.80–0.90. The four quantities α, β, effect size (δ), and sample size (n) are linked — specify any three to solve for the fourth.

**Inputs required:**
- α (significance level)
- Power (1 − β)
- Effect size δ (minimal clinically important difference — MCID)
- Variability (SD for continuous, event rate for proportions, hazard ratio for survival)
- Design factors: allocation ratio, dropout rate, clustering, repeated measures

## 3. Formulas for common designs

**Two-sample comparison of means:**

n per group = 2(z_{1−α/2} + z_{1−β})²σ² / δ²

For unequal allocation (ratio r:1), adjust accordingly. Example: detect δ = 5 mmHg with σ = 10, α = 0.05, power 0.80 → n ≈ 63 per group.

**Comparison of proportions:**

n per group = (z_{1−α/2}√[2p̄(1−p̄)] + z_{1−β}√[p₁(1−p₁)+p₂(1−p₂)])² / (p₁−p₂)²

where p̄ = (p₁+p₂)/2. For rare events, exact methods may be needed.

**Survival analysis (Freedman/Schoenfeld):**

n = 4(z_{1−α/2}+z_{1−β})² / [ln(HR)]² × (1+1/r)  [events required]

For HR = 0.75, α = 0.05, power 0.80 → ~200–250 events needed depending on allocation.

**Precision-based (estimation) sample size:** n = (z_{1−α/2}·σ/E)² where E = desired margin of error/half-width of CI.

## 4. Adjustments and complications

- **Attrition/dropout:** inflate n by 1/(1−dropout rate).
- **Clustering:** multiply by design effect = 1 + (m−1)·ICC, where m = cluster size, ICC = intra-cluster correlation.
- **Multiple comparisons:** adjust α or power for planned multiplicity (STAT-000005).
- **Interim analyses:** group-sequential designs require alpha spending → slightly larger maximum n.
- **Non-inferiority/equivalence:** δ = margin, typically smaller than superiority effects → larger n.
- **Rare events:** exact or simulation-based methods.

## 5. Choosing the effect size

The most consequential and least mechanical input. Sources: prior literature, pilot data, MCID from clinical experts, regulatory precedent. Sensitivity analyses across plausible effect sizes are standard practice — report the "fragility" of the sample size to assumptions.

## 6. Events-per-variable for regression models

For logistic regression and Cox models, the limiting factor is often events, not total n. Rule of thumb: 10–20 events per predictor parameter (EPV). With 5 predictors and expected 20% event rate, need ~250–500 participants. Penalized methods relax this somewhat.

## 7. Power analysis pitfalls

- Post-hoc power analysis of completed studies is uninformative — observed power is a function of the observed p-value; report CIs instead.
- Using unrealistic variance estimates or optimistic effect sizes.
- Ignoring clustering in individually randomized trials within clinics.
- Confusing clinically important difference with statistically detectable difference.

## 8. Software

R (`pwr`, `samplesize`, `WebPower`, `PASS` equivalents), Stata (`power`, `sampsi`, `power cox`), PASS software, G*Power (free), nQuery. Simulation-based approaches (Monte Carlo) for complex designs.

## 9. Safety note

Adequate sample size is an ethical requirement — underpowered studies expose participants to risk without answering the research question; overpowered studies waste resources and may detect trivial effects.
