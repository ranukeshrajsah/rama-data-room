---
title: "STAT-000002 — Probability Distributions in Biostatistics"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000002-probability-distributions.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000001 (descriptive statistics), STAT-000004 (hypothesis testing), STAT-000010 (survival analysis), STAT-000012 (diagnostic tests), STAT-000013 (sample size)"
---
# STAT-000002 — Probability Distributions in Biostatistics

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000001 (descriptive statistics), STAT-000004 (hypothesis testing), STAT-000010 (survival analysis), STAT-000012 (diagnostic tests), STAT-000013 (sample size)

## 1. Scope and purpose

Probability distributions formalize the randomness in data-generating processes and provide the machinery for likelihood-based inference, test statistics, and confidence intervals. This record reviews the distributions most used in medical statistics: their assumptions, parameters, and canonical applications.


## 2. Discrete distributions

- **Binomial(n, p):** number of successes in n independent Bernoulli trials with success probability p. Mean np, variance np(1−p). Used for proportions from fixed-size samples, diagnostic test counts, and number of events in defined cohorts.
- **Poisson(λ):** count of rare events in fixed exposure (time, person-time). Mean = variance = λ — a property (equidispersion) often violated by real count data, motivating negative binomial models. Foundation of incidence-rate analyses and Poisson regression (see STAT-000008/000009 family of GLMs).
- **Multinomial:** generalization of binomial to >2 unordered categories; basis of multinomial logistic regression (STAT-000009).
- **Hypergeometric:** sampling without replacement; basis of Fisher's exact test.

## 3. Continuous distributions

- **Normal (Gaussian) N(μ, σ²):** symmetric bell curve; the central limit theorem makes it the asymptotic distribution of sample means and the basis of parametric inference (t-tests, linear regression residuals). Many biological variables are approximately normal *after transformation*; raw values (e.g., lipids, blood pressure in selected ranges) may be.
- **t-distribution:** like normal but with heavier tails; arises for inference on means with estimated variance from small samples (df = n−1). Converges to normal as df → ∞; df ≈ 30 makes them nearly identical.
- **Chi-square (χ²):** sum of squared independent standard normals; basis of variance tests, goodness-of-fit tests, and the large-sample distribution of likelihood-ratio statistics.
- **F-distribution:** ratio of two independent chi-square variables divided by their dfs; basis of ANOVA F-tests and overall regression tests.
- **Lognormal:** if log(X) ~ Normal, X is lognormal — right-skewed, positive-valued. Appropriate for concentrations, antibody titers, incubation periods; handled via log transformation.
- **Exponential and Weibull:** survival-time distributions; exponential is memoryless (constant hazard), Weibull allows monotone hazard. Basis of parametric survival models (STAT-000010).
- **Beta:** distribution on [0,1]; conjugate prior for binomial probabilities in Bayesian analysis (STAT-000006) and model for proportions/ROC curves.
- **Gamma:** positive-valued, flexible skew; used for costs, waiting times, and as conjugate prior for Poisson rates.

![CHSH correlation E(θ) — quantum bound 2√2 vs classical 2](assets/bell_chsh.png) <!-- asset:medicine_master_corpus-bell_chsh.png -->

## 4. Key properties used in practice

- **Expectation and variance** of each distribution drive sample-size formulas and standard errors.
- **Skewness/kurtosis** determine when normal approximations are acceptable; the rule of thumb np ≥ 5–10 (and n(1−p) likewise) governs binomial normal approximation.
- **Moment generating / characteristic functions** underlie proofs; rarely needed in applied work.

## 5. Choosing and checking distributions

- Use Q–Q plots and goodness-of-fit tests (Shapiro–Wilk for normality — sensitive to large n; Anderson–Darling, Kolmogorov–Smirnov for general fits).
- In practice, prefer models that accommodate non-normality (transformation, GLMs, robust methods, nonparametric tests) over forcing normality.
- Overdispersion (variance > mean in counts) is common in medical data — clustered patients, repeated events — and requires negative binomial or mixed models.

## 6. Limitations and caveats

Distributional assumptions are approximations; with large n, minor departures from normality matter less for means but can matter for extremes and individual predictions. Always verify residuals in regression (see STAT-000007).

## 7. Safety note

Statistical distributions are mathematical models; they do not establish biological mechanisms or clinical truth.
