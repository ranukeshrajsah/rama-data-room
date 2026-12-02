---
domain_id: AIIS-13-063
title: Data Preparation, Integration, and Quality
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div13-15
keywords: [data cleaning, data wrangling, ETL, missing data, deduplication, normalization, data integration, entity resolution, data labeling, data validation, data quality]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/13_DATA_SCIENCE_KNOWLEDGE_DISCOVERY/CH063_DATA_PREPARATION_INTEGRATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Data Preparation, Integration, and Quality

## Abstract

Data preparation — the stage between acquisition and analysis — is where most of a data scientist's time is spent and where most errors are introduced. This chapter covers the canonical operations: profiling, cleaning (missing values, duplicates, outliers, format repair), transformation and normalization, and integration across heterogeneous sources including entity resolution and record linkage. It formalizes missing-data mechanisms (MCAR, MAR, MNAR) because the correct remedy depends on the mechanism, and it treats deduplication and schema matching as the core of data integration. It then addresses labeling and annotation pipelines, validation and testing strategies, and the governance dimension: data contracts, quality SLAs, and the organizational structures (ownership, stewardship) that keep quality from decaying. The chapter emphasizes that preparation is not a one-time step but a versioned, tested pipeline, and connects to downstream mining and visualization in Chapters 64–65.

## Keywords

data cleaning, data wrangling, missing data, deduplication, normalization, entity resolution, data integration, data labeling, data validation, data quality, ETL

## 1. Overview: The Preparation Pipeline

Preparation transforms raw acquired data into an analysis-ready dataset. Industry surveys consistently find preparation consumes 50–80% of analytics effort [ESTABLISHED as repeated finding]. The pipeline decomposes into:

1. **Profiling** — measure the data before touching it.
2. **Cleaning** — repair defects.
3. **Transformation** — reshape, normalize, enrich.
4. **Integration** — merge heterogeneous sources.
5. **Labeling/annotation** — create targets where needed.
6. **Validation/testing** — verify outputs before release.

Every step must be reproducible and versioned; unlogged manual fixes are a leading cause of irreproducible results [ESTABLISHED].

## 2. Data Profiling

Profiling computes descriptive statistics and constraint checks:

- Column types, cardinality, null rates, value distributions.
- Pattern detection (regex-level format profiling).
- Cross-column constraints and functional dependencies.
- Referential integrity across tables.

Formal profiling tools exist (e.g., the TPC-DI benchmark standardizes preparation workloads; systems like HoloClean and Baran automate repair) [ESTABLISHED]. Profiling output is itself data that should be stored with the dataset for provenance (Chapter 61 §3).

## 3. Missing Data

### 3.1 Mechanisms

Rubin's taxonomy [ESTABLISHED]:

- **MCAR** (missing completely at random): $P(M \mid Y) = P(M)$ — missingness independent of observed and unobserved values.
- **MAR** (missing at random): $P(M \mid Y_{obs}, Y_{mis}) = P(M \mid Y_{obs})$ — missingness depends only on observed data.
- **MNAR** (missing not at random): missingness depends on the unobserved value itself — e.g., high earners refuse income questions.

### 3.2 Remedies and their assumptions

| Method | Assumption | Risk |
|---|---|---|
| Deletion (listwise) | MCAR (else biased) | loses power; biased under MAR/MNAR |
| Mean/median imputation | MCAR-ish; ignores relationships | shrinks variance, distorts correlations |
| Model-based imputation (MICE, k-NN, iterative) | MAR | model-dependent bias; MNAR still unhandled |
| Indicator + deletion | MNAR robustness | doubles dimensionality; imperfect |
| Inverse-probability weighting | MAR with known model | variance inflation |

Formal note: under MAR, maximum-likelihood and multiple-imputation estimators are consistent; under MNAR no method recovers the truth without untestable assumptions — sensitivity analysis is the honest response [ESTABLISHED]. Multiple imputation propagates imputation uncertainty via Rubin's rules: $T = \bar{U} + (1 + 1/m)B$ combining within- and between-imputation variance [ESTABLISHED].

## 4. Duplicates and Entity Resolution

### 4.1 Deduplication within a source

Duplicate detection: exact match on keys, fuzzy match on strings (edit distance, Jaro–Winkler, token-based similarity), and blocking to avoid $O(n^2)$ comparisons [ESTABLISHED]. Probabilistic record linkage (Fellegi–Sunter model) formalizes matching as a decision problem with m- and u-probabilities and an optimal threshold balancing false links vs missed links [ESTABLISHED].

### 4.2 Entity resolution across sources

Integrating customer records across CRM, billing, and web analytics requires resolving that "J. Smith, 12 Oak St" and "John Smith, Oak Street 12" are the same entity — **entity resolution** (ER). Steps: candidate generation (blocking), pairwise comparison features, classifier (often learned), and clustering/graph-based resolution for transitivity [ESTABLISHED]. ER quality directly determines join correctness; a 95% pairwise accuracy compounds into large dataset errors at scale — the *entity-resolution error propagation* problem [ESTABLISHED].

### 4.3 Schema matching and integration

Heterogeneous sources differ in schema (relational vs document vs API JSON), granularity, units, and temporal coverage. Schema matching maps attributes across sources (name similarity + value overlap + semantic types); integration then materializes a conformed layer (dimensional models, medallion architectures: bronze/silver/gold) [ESTABLISHED]. Semantic types (e.g., "this string is an email/phone/URL") are increasingly learned rather than hand-coded [EMERGING].

## 5. Cleaning Operations

- **Outliers**: distinguish errors from genuine extremes; robust statistics (median/MAD, IQR fences) vs model-based detection (isolation forests, LOF) — see Chapter 64.
- **Format repair**: inconsistent dates, units, encodings (mojibake), locale variants (1,234.56 vs 1.234,56).
- **Normalization**: text (lowercasing, stemming, Unicode normalization NFC/NFKC), numbers (scaling, log transforms), categorical encoding (one-hot, target encoding with leakage care).
- **Constraint enforcement**: ranges, referential integrity, business rules.

Every automated repair must be logged — silent corrections are audit failures [ESTABLISHED].

## 6. Transformation and Feature Engineering

Beyond cleaning, transformation includes aggregation, pivoting, window functions, temporal alignment (joining on event time with tolerances), and spatial joins. **Feature engineering** — constructing predictors — remains a major determinant of model performance; automated approaches (feature stores, AutoML feature synthesis like DFS/Featuretools) reduce manual effort but can introduce leakage [ESTABLISHED]. Leakage — using information unavailable at prediction time — is the most dangerous preparation error; defenses include temporal splits and strict feature-pipeline versioning [ESTABLISHED].

## 7. Labeling and Annotation

Supervised learning requires labels. Practices [ESTABLISHED]:

- **Guidelines**: written annotation manuals with edge-case rules and examples.
- **Redundancy**: multiple annotators per item; adjudication for disagreements.
- **Agreement metrics**: Cohen's/Fleiss' kappa for categorical labels; Krippendorff's alpha for varied data; ICC for continuous.
- **Quality control**: gold items seeded in streams; annotator performance tracking.
- **Active learning**: select informative items for labeling to reduce cost.
- **Weak supervision**: programmatic labeling functions aggregated by models like Snorkel [ESTABLISHED].

## 8. Validation and Testing

Preparation outputs need tests like software: schema assertions, distribution-shift checks (PSI — population stability index), referential checks, and unit tests on transformation code. **Data contracts** — schema/SLAs agreed between producers and consumers — prevent upstream breakage [EMERGING as practice; ESTABLISHED as need]. Monitoring after release catches drift (Chapter 65).

## 9. Governance and Organizational Structure

Quality is organizational, not just technical. Roles [ESTABLISHED]:

- **Data owner**: accountable for definition and quality of a domain.
- **Data steward**: operational responsibility for standards and metadata.
- **Data custodian**: technical management of storage/security.
- **Data consumer**: uses data under agreed terms.

Quality SLAs (e.g., freshness < 24h, completeness > 99%) make quality measurable and enforceable; without them "data quality" is an aspiration [ESTABLISHED].

## 10. Tools and Practice

Standard stack: SQL for relational wrangling; Python (pandas, polars, dplyr) for tabular; dbt for transformation-as-code; Great Expectations/Soda for validation; OpenRefine for interactive cleaning; record-linkage libraries (splink, Dedupe); labeling tools (Label Studio, Prodigy). The "notebook vs pipeline" debate favors versioned, tested pipelines for production while notebooks remain legitimate for exploration [ESTABLISHED as practice].

## 11. Limitations and Open Problems

- **MNAR is fundamentally untestable**: no data-driven check distinguishes MAR from MNAR; sensitivity analyses are required.
- **Entity resolution at scale**: quadratic comparisons remain a bottleneck; learned blocking and distributed ER are active areas [EMERGING].
- **Automated cleaning risk**: ML-based repair can hallucinate values; human-in-the-loop remains prudent for high-stakes domains.
- **Synthetic augmentation**: risk of reinforcing biases is contested [CONTESTED].

## 12. Worked Example: Cleaning a Messy Customer Table

A CRM export contains 50,000 customer records from three source systems. We trace the preparation pipeline (§1) stage by stage, computing decisions concretely.

### 12.1 Profiling reveals the damage

Profiling (§2) on the merged table finds [ESTABLISHED]:

- `email`: 8% null; format inconsistent (some uppercase, some with display names `"John Smith <js@x.com>"`).
- `phone`: 12% null; formats vary (`555-1234`, `(555) 123-4567`, `+1 555 123 4567`).
- `signup_date`: 3% unparseable (`"03/04/2021"` ambiguous US vs EU).
- `plan_tier`: 2% values outside enum (`"premium-plus"` not in schema).
- Duplicate suspicion: 1,400 rows share identical `name`+`city` pairs.

### 12.2 Missing data: mechanism determines remedy

The critical question is *why* email is missing (§3.1). Investigation shows missingness correlates with signup year: older accounts (pre-2018) lack emails because the field didn't exist then — missingness depends on *observed* `signup_year`, not on the missing email value itself. This is **MAR** (missing at random, §3.1): $P(M \mid Y_{obs}, Y_{mis}) = P(M \mid Y_{obs})$ — the mechanism is ignorable given observed data [ESTABLISHED].

Remedy choice under MAR (§3.2): mean imputation would bias (emails aren't numeric anyway); MICE-style iterative imputation or a missingness indicator + downstream handling is appropriate. Contrast with a hypothetical MNAR case: if high-value customers systematically refuse to share phone numbers, no observed-variable model fixes it — sensitivity analysis (§11) is the only honest response. The diagnosis — MAR vs MNAR — is itself untestable from data alone; it requires domain reasoning about *why* data are missing [ESTABLISHED].

### 12.3 Entity resolution with numbers

The 1,400 suspect duplicate pairs go through Fellegi–Sunter record linkage (§4.1). For each pair, agreement patterns on fields produce a match weight. Example pair:

- `name`: "J. Smith" vs "John Smith" — partial agreement (first initial matches, surname exact)
- `address`: "12 Oak St" vs "Oak Street 12" — equivalent after normalization
- `phone`: one null, one present — non-informative
- `signup_date`: differs by 3 days — weak disagreement (could be data entry error or genuinely different people)

The Fellegi–Sunter model assigns m-probabilities (agreement given true match) and u-probabilities (agreement given non-match) per field; the composite log-likelihood ratio decides match/non-match/possible-match at tuned thresholds [ESTABLISHED]. Blocking (§4.1) — e.g., by soundex(surname) + city — reduces 50,000² pairs to ~200,000 candidate comparisons, making the computation tractable [ESTABLISHED].

The transitivity problem (§4.2) emerges: if A≈B and B≈C but A≉C, graph-based clustering resolves into one entity cluster — but errors propagate: one false link merges two distinct customers, corrupting all downstream analytics for both [ESTABLISHED — the entity-resolution error propagation noted in §4.2].

### 12.4 Transformation and validation

Standardization proceeds: phone numbers to E.164, dates to ISO 8601 (resolving `03/04/2021` via source-system metadata — the US system uses MM/DD, the EU system DD/MM), emails lowercased and display-names stripped, `plan_tier` mapped to canonical enum with `premium-plus` flagged for steward review [ESTABLISHED]. Validation (§8) adds assertions: `email` matches regex, `phone` parses to E.164, `signup_date` within plausible range, referential integrity to the `accounts` table. A data contract (§8) between the CRM vendor and analytics team would have caught the `premium-plus` value upstream — the schema drift that profiling found downstream [EMERGING as practice].

### 12.5 What the example teaches

Three lessons recur throughout Division 13 [ESTABLISHED]: (1) profiling before cleaning prevents blind fixes — you cannot repair what you haven't measured; (2) every automated decision encodes an assumption (MAR vs MNAR, match threshold, date-format source) that must be documented for audit; (3) the pipeline is a *versioned artifact* — rerunning next quarter with the same code on new exports must reproduce results, which requires logging every transformation decision. The difference between a cleaned dataset and a *trustworthy* dataset is exactly this discipline of assumptions, logging, and validation.

### 12.6 Imputation comparison on the CRM example

Return to the 8% missing emails (§12.2, MAR mechanism). Three remedies produce different downstream effects [ESTABLISHED]:

- **Listwise deletion**: drop 4,000 rows → loses 8% of data; unbiased under MCAR but biased under MAR if missingness correlates with outcomes (older accounts differ systematically). Power loss: standard errors inflate by ~4%.
- **Mean/median imputation**: not applicable to emails directly, but for numeric fields like `account_age` — imputing the mean shrinks variance, biases correlations toward zero, and creates artificial clustering at the imputed value. Detectable downstream: histograms show a spike at the mean.
- **Multiple imputation (MICE)**: generate $m = 5$–20 completed datasets via iterative conditional models; analyze each; pool estimates via Rubin's rules (§3.2). Properly propagates imputation uncertainty — confidence intervals widen appropriately. Cost: $m$× analysis compute.

The choice matters most for *inference*: if the downstream analysis is descriptive (count customers by plan), simple methods suffice; if it's inferential (does email presence predict churn?), biased imputation can flip conclusions — the missing-data mechanism interacts with the estimand [ESTABLISHED].

### 12.7 Deduplication metrics and thresholds

Entity resolution (§4.1) requires choosing a match threshold — the operating point on the precision-recall curve [ESTABLISHED]. For the CRM case: at threshold $t = 0.5$, suppose precision = 0.97 (3% of merged pairs are false links — distinct customers wrongly merged) and recall = 0.89 (11% of true duplicates missed). The consequences differ by direction: *false links* merge distinct customers — corrupting both records, inflating apparent customer value, and potentially violating privacy (merging two people's data); *missed links* leave duplicates — inflating customer counts, fragmenting history. For CRM analytics, false links are typically worse (data corruption + privacy breach) → tune for high precision, accept lower recall; for fraud detection, missed links are worse (fraud rings evade detection) → tune for high recall [ESTABLISHED]. The threshold is therefore a *business decision* disguised as a technical parameter — which is why §9's governance roles matter: the data steward sets the threshold, the business owner owns the consequence [ESTABLISHED].

### 12.8 Schema drift detection

The `premium-plus` plan tier (§12.4) exemplifies schema drift — upstream systems evolve, downstream assumptions break [EMERGING]. Detection strategies: (a) *contract testing* — schema assertions run on every ingestion batch (Great Expectations-style); (b) *statistical monitoring* — PSI (population stability index) on categorical distributions alerts when value frequencies shift; (c) *lineage-aware alerting* — when an upstream schema changes, downstream consumers get notified via the lineage graph (§3.2 of CH061). The deeper issue is *semantic* drift: the column `plan_tier` may gain a new value that parses fine but means something different — statistical checks pass while meaning breaks [EMERGING]. This is the semantics gap (CH061 §3.3) manifesting operationally: machine-readable schemas don't capture business meaning, so drift detection requires domain-aware monitoring, not just type checking [ESTABLISHED].

## 13. Conclusion / Synthesis

Preparation is the unglamorous core of data science: profiling reveals what you have, missing-data theory dictates honest remedies, entity resolution determines whether joins are meaningful, and governance keeps quality from decaying. The discipline's maturity is measured not by model sophistication but by whether data pipelines are versioned, tested, documented, and owned. Chapters 64–65 assume the output of this stage; Chapter 61's lifecycle places it between acquisition and analysis.

## Cross-References

- Chapter 61 (Data Foundations and the Data Lifecycle; AIIS-13-061) — lifecycle context and metadata requirements.
- Chapter 62 (Data Acquisition; AIIS-13-062) — defects introduced upstream that this chapter remediates.
- Chapter 64 (Data Mining and Pattern Discovery; AIIS-13-064) — consumes cleaned, integrated data.
- Chapter 65 (EDA, Visualization, and Specialized Domains; AIIS-13-065) — visualization of prepared data; causal methods that must respect leakage issues raised in §6.

## References / Further Reading

- Rubin, D. B. (1976). "Inference and Missing Data." *Biometrika*, 63(3), 581–592.
- Fellegi, I. P., & Sunter, A. B. (1969). "A Theory for Record Linkage." *JASA*, 64(328), 1183–1210.
- Fan, W., et al. (2012). "Towards a Robust Data Quality Technology." *IEEE TKDE* (survey).
- Ratner, A., et al. (2017). "Snorkel: Rapid Training Data Creation with Weak Supervision." *VLDB*.
- Van der Maaten, L. (2023). "An Introduction to t-SNE." (leakage/visualization context)
- Ilyas, I. F., & Chu, X. (2019). *Data Cleaning*. ACM Books.
- Polyzotis, N., et al. (2018). "Data Management Challenges in Production ML." *SIGMOD*.
