---
title: "STAT-000011 — Meta-Analysis Methods"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000011-meta-analysis.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000005 (multiple testing), STAT-000006 (Bayesian inference), STAT-000010 (survival), STAT-000022 (epidemiological measures), EV-000002 (systematic reviews/meta-analysis)"
---
# STAT-000011 — Meta-Analysis Methods

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000005 (multiple testing), STAT-000006 (Bayesian inference), STAT-000010 (survival), STAT-000022 (epidemiological measures), EV-000002 (systematic reviews/meta-analysis)

## 1. Scope and purpose

Meta-analysis statistically combines results from multiple independent studies to estimate a common effect with greater precision. It is the quantitative engine of evidence synthesis (see EV-000002 for the full systematic-review process). This record covers effect measures, pooling models, heterogeneity assessment, bias evaluation, and advanced extensions.

## 2. Effect measures

Choice depends on outcome type:

- **Dichotomous outcomes:** risk ratio (RR), odds ratio (OR), risk difference (RD). OR is non-collapsible (its value depends on covariate distribution) and exaggerates effects for common outcomes; RR/RD are more interpretable for clinical decisions.
- **Continuous outcomes:** mean difference (same units) or standardized mean difference (SMD/Hedges' g — for different scales/instruments).
- **Time-to-event:** hazard ratio (HR) from Cox models or log-rank statistics.
- **Counts/rates:** rate ratio, incidence rate difference.
- **Diagnostic accuracy:** sensitivity/specificity pairs, DOR, or hierarchical bivariate models (see STAT-000012).

All effect measures are analyzed on a common scale — typically log-transformed for ratios — so results combine and exponentiate back.

## 3. Pooling models

- **Fixed-effect model:** assumes all studies estimate the same true effect; weights studies by inverse variance (1/SE²). Pooled estimate = weighted average. Appropriate only when heterogeneity is absent or negligible.
- **Random-effects model:** assumes true effects vary across studies ~ N(μ, τ²); τ² = between-study variance. Weights incorporate within- and between-study variance, giving more balanced weights than fixed-effect. DerSimonian–Laird (moment estimator, default in many packages) and restricted maximum likelihood (REML, preferred — less biased with few studies) estimate τ².
- **Hartung–Knapp–Sidik–Jonkman adjustment:** modifies random-effects SEs to improve coverage with few studies — recommended.

## 4. Heterogeneity

- **Cochran's Q:** test for heterogeneity; low power with few studies.
- **I² = 100%·(Q−df)/Q:** proportion of total variation due to heterogeneity rather than chance. Rough guide: 0–40% might not be important, 30–60% moderate, 50–90% substantial, 75–100% considerable — but interpretation depends on context and consequences, not thresholds alone.
- **τ² and prediction intervals:** the prediction interval estimates where a *new* study's effect might fall — often more informative than the CI of the mean effect.
- **Sources:** clinical diversity (populations, interventions, outcomes), methodological diversity (bias risk), and statistical heterogeneity. Investigate via subgroup analysis and meta-regression — with caution about ecological fallacy and multiplicity.

## 5. Publication bias and small-study effects

- **Funnel plot:** scatter of effect vs. precision; asymmetry suggests small-study effects (publication bias, heterogeneity, chance).
- **Egger's regression test, Begg's test, trim-and-fill:** formal tests/adjustments; all have limitations and low power.
- **Selection models and p-curve:** alternative approaches to detecting publication bias.

## 6. Risk of bias and certainty

- Assess each study with appropriate tools (Cochran RoB for RCTs, ROBINS-I/QUADAS-2 for other designs — see evidence/ records).
- **GRADE framework** rates certainty of evidence (high → very low) considering risk of bias, inconsistency, indirectness, imprecision, and publication bias — the standard for guideline evidence rating (EV-000003).

## 7. Advanced extensions

- **Network meta-analysis (NMA):** combines direct and indirect comparisons across multiple interventions in a connected network; produces rankings with uncertainty (surface under cumulative ranking curve, SUCRA).
- **Individual participant data (IPD) meta-analysis:** reanalyzes raw data — gold standard for subgroup analyses and consistent adjustment, but costly.
- **Bayesian meta-analysis:** natural for NMA, borrowing strength across sparse networks, probability statements about rankings (STAT-000006).
- **Diagnostic test meta-analysis:** hierarchical models for sensitivity/specificity accounting for threshold effects.
- **Prognostic factor meta-analysis:** synthesis of multivariable models with careful attention to case-mix differences.

## 8. Pitfalls

- Pooling heterogeneous studies without investigation ("apples and oranges").
- Treating the pooled CI as applying to individual studies.
- Ignoring risk of bias — a precise biased estimate is still biased.
- Cherry-picking studies; protocol deviations.
- Misinterpreting I² thresholds mechanically.

## 9. Software and reporting

R (`metafor`, `meta`, `netmeta`), Stata (`metan`, `network`), RevMan (Cochrane), SAS. Reporting: PRISMA 2020 checklist; protocol registration (PROSPERO).

## 10. Safety note

Meta-analyses synthesize published evidence; underlying study quality determines validity — GRADE assessment is essential before clinical application.
