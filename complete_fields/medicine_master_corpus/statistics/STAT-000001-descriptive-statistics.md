---
title: "STAT-000001 — Descriptive Statistics"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000001-descriptive-statistics.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/` (STAT- prefix = statistics-methodology records; not listed in MASTER_BLUEPRINT §3, assigned here as the archive's working convention)"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000002 (probability distributions), STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000013 (sample size), STAT-000022 (epidemiological measures), EV-000016 (p-values)"
---
# STAT-000001 — Descriptive Statistics

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/` (STAT- prefix = statistics-methodology records; not listed in MASTER_BLUEPRINT §3, assigned here as the archive's working convention)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000002 (probability distributions), STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000013 (sample size), STAT-000022 (epidemiological measures), EV-000016 (p-values)

## 1. Scope and purpose

Descriptive statistics summarize observed data without making probabilistic inferences about a population. They are the first step of every analysis and the basis for data quality assessment, exploratory analysis, and clinical reporting (e.g., "median age 62 years (IQR 54–71)"). This record covers measures of central tendency, dispersion, shape, proportions, and the choice of appropriate summaries for different data types.

## 2. Core concepts

**Measures of central tendency**
- *Mean:* arithmetic average; optimal for symmetric, unimodal data without extreme outliers. Sensitive to skewness and outliers — a single extreme value can shift it substantially.
- *Median:* 50th percentile; robust to outliers and appropriate for skewed distributions (e.g., income, biomarkers, survival times). For even n, conventionally the mean of the two middle order statistics.
- *Mode:* most frequent value; primarily useful for categorical data and discrete distributions.
- *Trimmed/winsorized means:* compromise estimators that down-weight extreme observations.

**Measures of dispersion**
- *Variance* s² = Σ(xᵢ − x̄)²/(n−1) and *standard deviation* s; the denominator n−1 gives the unbiased sample variance. SD is in original units, interpretable relative to the mean (CV = s/x̄ for positive-valued data).
- *Range and interquartile range (IQR):* Q3 − Q1, the spread of the middle 50%; robust to outliers. The five-number summary (min, Q1, median, Q3, max) plus boxplots is the standard robust display.
- *Standard error of the mean* SEM = s/√n: measures precision of the mean estimate, not spread of data; often misused in clinical papers to make variability look small.

**Shape and distributional features**
- *Skewness* (third standardized moment) and *kurtosis* (fourth moment; excess kurtosis relative to normal = 0). Right-skewed (positive) distributions are common in laboratory values, costs, and times-to-event.
- *Quantiles/percentiles* beyond quartiles (deciles, reference intervals) — clinical reference ranges are typically the central 95% interval, which assumes approximate normality and is often better estimated nonparametrically.

**Categorical and count data**
- *Proportions* with binomial standard errors √[p(1−p)/n]; *counts* summarized by rate per person-time.
- *Prevalence* vs. *incidence* — see STAT-000022 for epidemiological measures.

## 3. Selection principles

- Match summaries to measurement scale: nominal → frequencies/mode; ordinal → median, IQR, cumulative proportions; continuous symmetric → mean, SD; continuous skewed → median, IQR (or geometric mean, SD on log scale).
- Report n alongside every summary; missing-data counts must be explicit.
- Tables 1 in clinical papers should compare groups with appropriate statistics per variable type and flag skewed variables.

## 4. Common pitfalls

- Reporting mean ± SD for skewed data, which misrepresents the distribution.
- Confusing SD with SEM or confidence intervals (see STAT-000003).
- Summarizing repeated measures by naive pooling that ignores within-subject correlation.
- Ignoring informative missingness when computing summaries (see STAT-000016).

## 5. Software and reporting

R (`summary()`, `describe()` from psych), Stata (`summarize, detail`), Python (`pandas.describe()`, `scipy.stats.describe`), SAS `PROC UNIVARIATE`. Reporting guidelines (STROBE, CONSORT) require clear definition of summary statistics and missing-data handling.

## 6. Safety note

Descriptive summaries are educational tools; clinical interpretation requires inferential context and should not substitute for individualized clinical judgment.
