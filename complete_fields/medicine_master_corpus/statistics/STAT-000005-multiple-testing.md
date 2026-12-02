---
title: "STAT-000005 — Multiple Testing: FWER, FDR, and the p-Value Debate"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000005-multiple-testing.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000004 (hypothesis testing), STAT-000006 (Bayesian inference), EV-000016 (p-values)"
---
# STAT-000005 — Multiple Testing: FWER, FDR, and the p-Value Debate

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000004 (hypothesis testing), STAT-000006 (Bayesian inference), EV-000016 (p-values)

## 1. Scope and purpose

When many hypotheses are tested simultaneously — multiple endpoints, subgroup analyses, genomic screens, or multi-arm trials — the probability of at least one false positive grows rapidly. This record covers family-wise error control, false discovery rate control, p-value interpretation, and the modern reform debate.

![Standard normal PDF vs empirical histogram](assets/normal.png) <!-- asset:medicine_master_corpus-normal.png -->

![Monte Carlo π estimate (n=20000)](assets/monte_carlo.png) <!-- asset:medicine_master_corpus-monte_carlo.png -->










## 2. The multiplicity problem

Under H₀ true for all m independent tests at α = 0.05, the probability of ≥1 false positive is 1 − (1 − α)^m: with m = 20 tests, ≈ 64%; with m = 100, ≈ 99%. Even modest numbers of exploratory analyses make "at least one significant result" nearly guaranteed. Dependence between tests changes the exact rate but not the qualitative problem.

## 3. Family-wise error rate (FWER)

FWER = probability of ≥1 Type I error among all tests. Control procedures:

- **Bonferroni:** reject each test at α/m. Simple, valid under arbitrary dependence, but conservative (low power) especially with correlated tests.
- **Šidák:** α_adj = 1 − (1 − α)^(1/m); exact under independence, slightly less conservative than Bonferroni.
- **Holm (step-down):** order p-values, compare smallest to α/m, next to α/(m−1), etc.; uniformly more powerful than Bonferroni while controlling FWER under any dependence.
- **Hochberg (step-up):** compare largest p to α, then step down; more powerful than Holm under independence.
- **Hommel, fallback procedures:** further refinements.

FWER control is appropriate for confirmatory trials with a small number of co-primary or key secondary endpoints.

## 4. False discovery rate (FDR)

FDR = expected proportion of false positives among all rejected hypotheses — the natural criterion for large-scale discovery (genomics, proteomics, metabolomics, high-dimensional biomarker screens).

- **Benjamini–Hochberg (BH) procedure:** order p-values p(1) ≤ … ≤ p(m); find largest k with p(k) ≤ (k/m)·q; reject all hypotheses up to k. Controls FDR at level q under independence (and under positive dependence, per Benjamini–Yekutieli extension with a correction factor). q = 0.05 or 0.10 typical.
- **Storey q-values** estimate the proportion of true nulls (π₀) to gain power; used in genomics pipelines.
- FDR-controlling procedures tolerate a controlled fraction of false discoveries — appropriate for hypothesis generation, not for confirmatory claims.

## 5. p-Value interpretation and reform

- The p-value measures compatibility of data with H₀; it is not the probability H₀ is true (see STAT-000004).
- The ASA (2016) statement and subsequent commentary argue against dichotomous "significant/non-significant" thinking; recommendations: report effect sizes, CIs, and exact p-values; describe analyses fully; avoid p-hacking and selective reporting.
- The replication crisis in biomedicine is driven substantially by low power, publication bias, HARKing (hypothesizing after results are known), and undisclosed multiplicity — FWER/FDR control and pre-registration address parts of this.
- Bayesian alternatives compute posterior probabilities of hypotheses directly (STAT-000006), reframing "significance" as evidence strength.

## 6. Practical guidance

- Pre-specify primary endpoints and the multiplicity strategy in the protocol.
- Gatekeeping/hierarchical testing: test primary endpoint first; secondaries only if primary succeeds.
- For exploratory analyses, label them exploratory and apply FDR (BH) or report unadjusted p-values with explicit caveats.
- Adjust for multiplicity only for the family of tests for which a claim is made; adjusting everything destroys power.

## 7. Limitations

All these procedures assume tests are valid; multiplicity adjustment cannot fix biased designs, confounding, or outcome switching. FDR control does not guarantee any particular finding is true.

## 8. Safety note

Multiplicity inflation is a leading cause of irreproducible medical findings; readers should scrutinize studies with many endpoints and no stated adjustment strategy.
