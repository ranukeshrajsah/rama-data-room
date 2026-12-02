---
title: "Dataset Records — Statistics and Probability Corpus (Parts 28–30 supplement)"
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/31_DATASETS_BENCHMARKS/dataset_records_stat28_30.md
document_type: document
last_reviewed: 2026-11-30
---
# Dataset Records — Statistics and Probability Corpus (Parts 28–30 supplement)

Records for canonical datasets referenced across the corpus. Format: name, source, license/provenance, population, variables, typical methods, known biases, missing-data issues, quality, citation, usage.

## DS-001 Iris (Fisher's iris)
- Source: UCI ML Repository / Rdatasets. Fisher (1936), "The use of multiple measurements in taxonomic problems", *Annals of Eugenics* 7, 179–188.
- License: public domain (measurement data published 1936).
- Population: 150 flowers, 3 species × 50; sepal/petal length & width.
- Methods: LDA (Fisher 1936), k-means, SVM, RF benchmarks.
- Biases: balanced by design; measurement error small; not representative of wild populations.
- Missing: none. Quality: gold standard; deterministic.
- Usage: canonical classification/discriminant example.

## DS-002 Pima Indians Diabetes
- Source: UCI ML Repository (Smith et al., 1988).
- License: UCI terms (research use).
- Population: 768 Pima Indian women ≥21, near Phoenix AZ, 1988–1990.
- Variables: 8 clinical predictors + diabetes outcome.
- Methods: logistic regression, trees, SVM benchmarks.
- Biases: single ethnic group, female only, high baseline diabetes prevalence; selection bias acknowledged.
- Missing: 48 rows with zero-valued physiologically impossible entries (treated as missing in practice).
- Quality: standard ML benchmark; modest size.

## DS-003 Boston Housing (deprecated)
- Source: Harrison & Rubinfeld (1978), *Applied Statistics* 27(2), 248–254.
- License: public via Rdatasets/sklearn; DEPRECATED in sklearn 1.2 (ethical concerns — racial variable).
- Population: 506 census tracts, Boston MA, 1970.
- Variables: median home value, crime, zoning, pupil-teacher ratio, etc.; includes % Black variable.
- Biases: racial composition variable caused ethical concerns; small n; 1970s data.
- Missing: none documented. Quality: historically important; superseded by California Housing.
- Usage: regression teaching; cautionary example in ethics chapter (Part XXIV).

## DS-004 California Housing
- Source: Kelly Pace & Ronald Barry (1997), "Sparse spatial autoregressions", *Statistics & Probability Letters* 33, 291–297; via sklearn `fetch_california_housing`.
- Population: 20,640 census blocks, California.
- Variables: median house value + 8 predictors (income, age, rooms, location).
- Biases: block-group aggregation; income censored at 5.0; geographic confounding.
- Missing: none. Quality: modern regression benchmark.

## DS-005 Framingham Heart Study
- Source: National Heart, Lung, and Blood Institute; publicly available via NHLBI BioLINCC (application required).
- Population: 5,209 adults, Framingham MA, enrolled 1948–1951; Offspring cohort added 1971.
- Variables: lipids, blood pressure, smoking, diabetes, CVD events; decades of follow-up.
- Methods: Cox PH, longitudinal mixed models, risk scores.
- Biases: predominantly white, single town; survivor bias in long follow-up.
- Missing: intermittent; handled via censoring/imputation.
- Quality: canonical cohort study; foundation of cardiovascular risk scores.

## DS-006 NHANES (National Health and Nutrition Examination Survey)
- Source: CDC/NCHS; public-use files, no license fee; complex survey design (stratified multistage cluster).
- Population: ~5,000–10,000 US civilians per 2-year cycle, continuous since 1999.
- Variables: demographics, anthropometrics, lab values, dietary recalls, questionnaire modules.
- Methods: survey-weighted estimation (Part XIX), complex-sample logistic/linear models.
- Biases: nonresponse ~30–40% per cycle; top-coding of income; mode effects.
- Missing: item nonresponse; multiple imputation provided by NCHS.
- Quality: flagship US health survey; requires design-based methods (PSU/strata weights).

## DS-007 STAR (Student/Teacher Achievement Ratio) Experiment
- Source: Krueger (1999), *Quarterly Journal of Economics* 114, 1–30; public via IES/NCES.
- Population: ~11,600 kindergarten students, 79 Tennessee public schools, randomized to small (13–17) vs regular (22–25) classes.
- Variables: test scores (math, reading), demographics; 4 years of follow-up.
- Methods: ITT analysis, multilevel models.
- Biases: single state; early-grade focus; Hawthorne effects discussed.
- Missing: attrition ~10%/year; handled via MI.
- Quality: landmark RCT in education.

## DS-008 NIST/SEMATECH StRD Datasets
- Source: NIST/SEMATECH e-Handbook of Statistical Methods; public domain.
- Population: certified reference datasets for statistical software testing.
- Families: univariate statistics, linear regression, nonlinear regression, outlier detection (Daniel/Huber), certified values for means, SDs, regression coefficients.
- Methods: software verification benchmarks.
- Biases: none — designed as ground truth.
- Missing: none. Quality: gold standard for validating statistical software (see CH112 software encyclopedia).

## DS-009 UCI ML Repository index
- Source: Dua & Graff (2017), University of California Irvine; CC-BY-style terms vary per dataset.
- Population: 500+ tabular datasets used in ML research.
- Methods: classification, regression, clustering benchmarks.
- Biases: heterogeneous quality; many small/curated sets; publication bias toward "clean" datasets.
- Usage: standard ML benchmark source; see CH112 entry 3.2.

## DS-010 MIMIC-IV
- Source: PhysioNet (Johnson et al., 2023); credentialed access, PhysioNet Credentialed Health Data License.
- Population: >70,000 ICU stays, Beth Israel Deaconess Medical Center, 2008–2019.
- Variables: EHR — demographics, diagnoses, labs, medications, vitals, notes.
- Methods: survival analysis, prediction models, ML benchmarks.
- Biases: single-center; ICU-selected population; documentation practices vary.
- Missing: extensive; must be treated as missingness mechanism to study.
- Quality: flagship clinical dataset; requires CITI training for access.
