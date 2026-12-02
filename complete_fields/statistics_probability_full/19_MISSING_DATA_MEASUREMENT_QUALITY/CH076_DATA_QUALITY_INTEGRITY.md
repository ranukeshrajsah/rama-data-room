---
domain_id: STAT-19-076
title: Data Quality, Integrity, and the Data-Centric View of Statistics
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p19-21
keywords: [data quality, data integrity, data cleaning, data validation, outliers, provenance, data lineage, data governance, audit, reconciliation, data revisions, data-centric AI, total survey error]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/19_MISSING_DATA_MEASUREMENT_QUALITY/CH076_DATA_QUALITY_INTEGRITY.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Data Quality, Integrity, and the Data-Centric View of Statistics

## Abstract

Before any model is fit, data must be trustworthy. This chapter develops a framework for assessing and assuring data quality: the dimensions of quality (accuracy, completeness, consistency, timeliness, representativeness, validity), the distinction between random error and systematic defect, and the pipeline of data cleaning, validation, and documentation. We cover outlier detection as a data-quality activity distinct from robust statistics, the roles of data provenance and lineage, reconciliation and auditing procedures, the treatment of data revisions, and governance frameworks (FAIR principles, data management plans, statistical disclosure control). We argue the modern "data-centric AI" view—that model performance is bounded by data quality—and connect data quality to missing-data mechanisms (Chapter 073), measurement error (Chapter 075), and the integrity of inference. [CONTESTED] labels flag areas where practitioner consensus is unsettled.

## Keywords

data quality, data integrity, data cleaning, data validation, outliers, provenance, data lineage, data governance, audit, reconciliation, data revisions, data-centric AI, total survey error

## 1. The Data-Centric Premise

The aphorism "garbage in, garbage out" understates the modern problem. A well-specified model fit to corrupted data does not merely produce noisy estimates—it produces *confident* wrong answers, because standard errors measure sampling variability, not data defects. The data-centric view holds that the marginal return on improving data quality exceeds that of improving models: state-of-the-art models trained on clean data outperform complex models on noisy data, and errors in labels or features propagate silently through training, validation, and deployment. [ESTABLISHED as a research program; the quantitative claim is [EMERGING] and context-dependent]

## 2. Dimensions of Data Quality

No single scalar captures data quality; assessment proceeds dimension by dimension. Wang & Strong's framework and ISO 8000 / DAMA-DMBOK provide the standard vocabulary:

- **Accuracy**: proximity of recorded values to true values (see measurement error, Chapter 075).
- **Completeness**: absence of missing values and missing records; distinct from the missing-data *mechanism* (Chapter 073)—a file can be 99% complete and hopelessly biased.
- **Consistency**: agreement across representations—same entity coded identically in two tables, totals matching detail rows, units consistent.
- **Timeliness**: whether data are current enough for the decision; also whether revisions have propagated.
- **Validity**: conformity to defined formats, ranges, and business rules (does "age = 250" pass schema validation?—validity checks syntax; plausibility checks semantics).
- **Uniqueness**: absence of unintended duplicate records.
- **Integrity/referential**: foreign keys resolve; entity resolution has merged the right records.
- **Representativeness**: the data cover the population of inference—quality in the survey-sampling sense (coverage error, Chapter 019).

A useful distinction: **intrinsic quality** (accuracy, objectivity) vs. **contextual quality** (relevance, value-added, appropriate quantity). Data can be perfectly accurate and useless, or slightly noisy and perfectly relevant.

## 3. Sources of Defect

Data defects arise at every stage:

1. **Collection**: instrument error (Chapter 075), respondent error, coverage gaps in the sampling frame, mode effects.
2. **Transmission/entry**: transcription errors, unit confusion (meters vs. feet), encoding corruption.
3. **Processing**: join errors (many-to-many fan-out duplicating rows), aggregation mismatches, timezone bugs, silent type coercion.
4. **Integration**: entity resolution failures ("IBM" vs. "International Business Machines"), schema drift across systems.
5. **Analysis**: analytic mistakes masquerading as data problems—filtering on post-treatment variables, survivorship bias in backtests, look-ahead in feature construction.

A recurring finding in data-quality audits is that **integration and analysis defects dominate** collection defects in modern pipelines: the sensors are fine; the joins are wrong.

## 4. Data Cleaning and Validation

**Validation** checks conformance to explicit rules: types, ranges, formats, referential integrity, business rules ("if treatment = drug, dose > 0"). Validation is deterministic and should run continuously in pipelines—"validation at the border."

**Cleaning** repairs or quarantines violations. Operations include: deduplication, standardization (names, addresses, units), imputation (Chapter 074), outlier treatment, and record linkage. The cardinal rules:

- **Log every transformation**: cleaning is irreversible knowledge loss unless provenance is recorded.
- **Never silently delete**: rows removed for "looking wrong" need documented criteria; automated outlier removal applied before modeling is a form of unlogged data snooping.
- **Quarantine, don't destroy**: route suspicious records to a review queue rather than dropping them.

### 4.1 Outliers as a quality problem

An outlier may be a data defect (decimal-point error, unit confusion) or a genuine extreme (the 100-year flood). Distinguishing them requires domain knowledge: check whether the value is *possible*, whether it is *consistent* with related variables (a height of 6 m paired with a weight of 60 kg suggests a unit error), and whether similar records cluster (systematic sensor drift vs. isolated glitch). Robust methods (Chapter 042) protect analysis from outliers but cannot repair them; data-quality work determines whether the outlier should be corrected, downweighted, or retained. [ESTABLISHED]

## 5. Provenance, Lineage, and Documentation

**Provenance** records where each datum came from: source system, extraction time, transformation history, responsible party. **Lineage** is the directed graph of transformations from raw source to analytic dataset. Together they enable:

- **Reproducibility**: reconstructing exactly which data produced a result (Chapter 084).
- **Debugging**: tracing a suspicious value upstream to its origin.
- **Compliance**: demonstrating data governance and audit trails (Chapter 024).
- **Trust**: a dataset with documented lineage is auditable; one without is not.

Minimum documentation per dataset: source, collection method, sampling design, variable definitions and units, missing-data codes, known quality issues, transformation log, and version history. The FAIR principles (Findable, Accessible, Interoperable, Reusable; Wilkinson et al., 2016) extend this to machine-actionable metadata.

## 6. Reconciliation, Auditing, and Revisions

**Reconciliation** verifies that aggregates agree across systems: control totals match, journal entries balance, survey estimates reconcile to administrative counts. In regulated environments (finance, official statistics, clinical data), reconciliation is a formal control with named owners and sign-offs.

**Auditing** is independent verification that data processes and controls operate as designed—distinct from debugging (which assumes something is wrong). Statistical process control methods (Chapter on industrial quality) apply directly: monitor defect rates over time, use control charts on incoming data quality metrics.

**Revisions** are a distinct quality hazard. Economic statistics, public-health surveillance, and machine-learning training sets all face revised data: initial estimates are superseded as late reports arrive and methodologies change. Analyses of revised data can differ materially from analyses of first-release data; reproducibility requires archiving *the vintage actually used*, not just the final revised series. [ESTABLISHED]

## 7. Data Integrity in the Statistical Workflow

Data integrity is the property that data are accurate, complete, and unaltered from source to use. Threats include:

- **Silent corruption**: bit-rot, schema changes, upstream system updates breaking extract logic.
- **Leakage**: features or labels that encode the answer—duplicates across train/test, target-derived features, temporal leakage. Leakage is a data-integrity failure that inflates apparent performance; detection requires pipeline audit, not model inspection.
- **Duplicate and join fan-out**: many-to-many joins silently multiply rows, biasing means toward duplicated entities.
- **Selection integrity**: who is in the dataset at all—coverage bias, survivorship, consent-based attrition (relates to Chapter 073's mechanisms).

## 8. Governance and Standards

**Data governance** assigns ownership, stewardship, and access control: data owners accountable for quality, stewards executing standards, users following them. Elements: metadata standards, data dictionaries, retention policies, access controls, quality SLAs, incident processes for defects discovered post-publication.

**Statistical disclosure control** (Chapter on official statistics) governs the other direction—protecting confidentiality while releasing data: suppression, perturbation, synthetic data, differential privacy (Chapter 080). Quality and privacy are in tension: more detail improves accuracy but increases disclosure risk; the trade-off is managed through formal privacy budgets.

**Standards**: ISO 8000 (data quality), ISO 11179 (metadata registries), Dublin Core and Data Documentation Initiative (DDI) for documentation, W3C DCAT for dataset catalogs.

## 9. Assessing Quality: A Practical Framework

For any dataset entering analysis:

1. **Profile**: distributions, ranges, missingness patterns, duplicates, cardinality, time coverage.
2. **Validate**: run schema and business-rule checks; log violations.
3. **Reconcile**: compare totals and key aggregates to independent sources where available.
4. **Probe**: targeted integrity checks—join cardinalities, key uniqueness, temporal ordering, cross-field consistency.
5. **Document**: provenance, lineage, known issues, transformation log.
6. **Monitor**: ongoing quality metrics in the pipeline; alerts on drift.

Quality assessment is not a one-time gate but a continuous property of the data lifecycle.

## 10. Quantifying Quality: Metrics, Benchmarks, and Case Studies

### 10.1 Operational Metrics for Each Dimension

The framework of §2 becomes actionable when each dimension is assigned measurable metrics. A representative metric set:

| Dimension | Example metrics |
|-----------|-----------------|
| Accuracy | % values within tolerance of gold-standard; measurement-error variance |
| Completeness | % non-missing per variable; % records complete across all variables |
| Consistency | # violated business rules; cross-table reconciliation residuals |
| Timeliness | median lag source→publish; % records updated within SLA |
| Validity | % records passing schema + range checks; % parse failures |
| Uniqueness | duplicate rate; entity-resolution merge precision/recall |
| Referential integrity | % foreign keys resolving; orphan record count |
| Representativeness | coverage rate vs. frame; nonresponse bias estimates |

No single composite score is universally valid — a weighted sum hides which dimension fails. Best practice reports metrics per dimension with thresholds, and tracks them over time as control charts (the same SPC machinery applied to incoming data quality, §6).

### 10.2 Case Study: The Join Fan-Out That Inflated Revenue

A retail analytics team reports a 12% revenue increase quarter-over-quarter. Investigation reveals the cause is not business growth but a join error: the new product-catalog table has multiple rows per product (one per supplier), and the fact table joined on `product_id` alone, multiplying revenue rows by an average of 1.4. The "increase" is a many-to-many fan-out artifact. The fix: join on `(product_id, supplier_id)` or aggregate the dimension first. This is a canonical data-integrity failure — the schema validated, the totals did not reconcile to the finance system's control totals, and the defect was invisible until reconciliation was performed. The lesson: **reconciliation against an independent source is the highest-value single quality check**.

### 10.3 Case Study: Unit Confusion in a Clinical Dataset

A multi-site clinical registry records weight in kilograms at some sites and pounds at others; heights in centimeters and inches. The pooled mean BMI is biased toward the pound/inch sites. Detection required cross-field consistency checks (weight/height ratios implausible at extremes) and site-level profiling. The fix: standardize units at ingestion with explicit conversion factors logged in the transformation log, and add range checks per site. This illustrates §3's "unit confusion" defect class and the need for per-source validation rules rather than global ones.

### 10.4 The Role of Synthetic and Differentially Private Data

Two emerging approaches address quality-privacy tension. **Synthetic data** (Part XX) generates artificial records preserving statistical properties while eliminating disclosure risk — but its quality is bounded by the fidelity of the generative model, and synthetic data can *introduce* subtle biases not present in the original. **Differentially private release** (Chapter 080) adds calibrated noise; the privacy budget trades accuracy for protection. Neither is a free lunch: both require the same quality-assessment discipline applied to the synthetic/noised output as to raw data.

## 11. Limitations and Open Problems

- **Quality is context-dependent**: a dataset can be high-quality for one analysis and useless for another; "quality" without a specified use is meaningless.
- **Metrics measure proxies**: completeness does not imply accuracy; a fully populated dataset can be entirely wrong.
- **Defect detection has a ceiling**: undetectable defects (systematic bias consistent across all checks) require external validation or domain expertise.
- **Automation vs. judgment**: automated cleaning rules can encode the cleaner's assumptions; human review remains necessary for ambiguous cases.
- **Open problems**: principled quality metrics that predict downstream inference validity; data-quality-aware uncertainty quantification; quality assessment for streaming and federated data where no central view exists; and the statistical properties of synthetic-data generators as data-quality instruments remain active research [EMERGING].

## 12. Data Quality in Specific Statistical Workflows

### 12.1 Quality in survey sampling

Survey data quality is governed by the **total survey error** framework: coverage error (frame excludes part of the population), sampling error (design-based variability), nonresponse error (unit/item), measurement error (instrument), and processing error (data handling). Each error source maps to a quality dimension: coverage → representativeness, nonresponse → completeness/representativeness, measurement → accuracy, processing → consistency/validity. The framework shows why "data quality" in surveys is not a single number but a decomposition — different errors require different remedies.

### 12.2 Quality in machine-learning pipelines

In ML, data quality failures are often silent: mislabeled training data, duplicate records across train/test splits, feature leakage (a feature that encodes the target), and distribution shift between training and deployment. Detection requires pipeline audits: check label distributions, verify train/test disjointness, audit feature construction for target-derived variables, and monitor for covariate shift in deployment. The data-centric AI view holds that model performance is bounded by data quality — a point reinforced by the observation that simple models on clean data often beat complex models on noisy data.

### 12.3 Quality in official statistics

National statistical offices face unique quality challenges: data revisions (preliminary estimates superseded), disclosure control (privacy vs. accuracy trade-off), and the need for international comparability (harmonized classifications). Quality frameworks here are formalized: the UN Fundamental Principles of Official Statistics require quality dimensions (relevance, accuracy, timeliness, accessibility, interpretability), and quality reports are published alongside data releases.

### 12.4 Reconciliation in practice

Reconciliation procedures vary by context: in finance, control totals and journal-entry balancing; in official statistics, survey estimates reconciled to administrative counts; in clinical data, adverse-event counts reconciled to source documents. The common principle: **an independent check against a trusted source**. Reconciliation is not a one-time activity but a continuous control — drift between systems signals either data defects or legitimate changes requiring investigation.

### 12.5 A Quality Assessment Checklist

A practical checklist for any dataset entering analysis:

1. **Profile first**: distributions, ranges, missingness patterns, duplicates, cardinality, time coverage — before any modeling.
2. **Validate at the border**: schema checks, range checks, business rules — deterministic and continuous.
3. **Reconcile to independent sources**: control totals, key aggregates, cross-system comparisons.
4. **Probe integrity**: join cardinalities, key uniqueness, temporal ordering, cross-field consistency.
5. **Document everything**: provenance, lineage, known issues, transformation log — reproducibility requires it.
6. **Monitor continuously**: quality metrics in the pipeline, alerts on drift — quality is a lifecycle property, not a one-time gate.
7. **Report known defects**: data quality is part of the uncertainty budget; disclose it alongside statistical uncertainty.

### 12.6 The Statistical Consequences of Poor Quality

Poor data quality does not merely add noise — it can introduce *bias* that standard errors cannot capture. A dataset with 5% systematic label errors produces estimates that are confidently wrong; the standard error measures sampling variability, not label noise. This is why data-quality assessment is part of the analysis itself, not a preprocessing afterthought. The honest statistician treats data defects as a source of uncertainty to be quantified and reported, alongside sampling and model uncertainty.

### 12.7 Data Quality Standards and Certification

Formal quality standards exist for specific domains: ISO 8000 (data quality), ISO 11179 (metadata registries), ISO 27001 (information security), HIPAA (healthcare privacy), GDPR (data protection). Statistical disclosure control standards (UN, Eurostat, national statistical offices) govern the release of official statistics. Data-quality certification programs (e.g., ISO 8000-61 for master data) provide external validation. The FAIR principles (Findable, Accessible, Interoperable, Reusable) extend quality to machine-actionable metadata. These standards provide the vocabulary and frameworks for quality assessment; the statistical principles developed here provide the substance.

### 12.8 Data Quality in Time Series and Panel Data

Time-series data add unique quality challenges: missing observations at irregular intervals, revisions to historical values, calendar effects (holidays, daylight saving), and structural breaks that may be data defects or genuine changes. Panel data add entity-resolution challenges (same entity coded differently across waves) and attrition that may be informative. Quality assessment for longitudinal data requires tracking each entity over time and checking consistency of identifiers, units, and definitions across waves — a harder problem than cross-sectional profiling.

## 13. Conclusion / Synthesis

Data quality is a multidimensional property of the data-generating and data-handling process, not a property of the dataset alone. Defects arise at collection, integration, and—most perniciously—analysis; they are found by validation, profiling, and reconciliation, and controlled by provenance, lineage, governance, and auditing. Outliers are quality signals requiring domain adjudication, not automatic deletion. In the modern data-centric regime, quality is the binding constraint on inference: the honest statistician treats data quality assessment as part of the analysis itself, documents it alongside methods, and reports known defects as part of the uncertainty budget. This chapter complements Chapter 073 (missingness as a quality dimension), Chapter 075 (measurement as the accuracy dimension), and Chapter 084 (reproducibility as the integrity enabler).

## Cross-References

- Chapter 073 (Missing Data Mechanisms and Likelihood-Based Inference; STAT-19-073)
- Chapter 074 (Multiple Imputation and Joint Modeling; STAT-19-074)
- Chapter 075 (Measurement Theory: Error Models and Latent Variables; STAT-19-075)
- Chapter 084 (Reproducible Computing and Workflow; STAT-21-084)
- Part V Descriptive/Data: sampling, coverage error, and survey quality
- Part XVIII Domain Sciences: official statistics, disclosure control, total survey error
- Part XX Frontier Topics: federated inference and privacy-preserving statistics

## References / Further Reading

- Wang, R. Y., & Strong, D. M. (1996). Beyond accuracy: what data quality means to data consumers. *Journal of Management Information Systems*, 12(4), 5–33.
- Redman, T. C. (1998). *From Data Quality to Information Quality in the Database Age*. MIT Press.
- ISO 8000:2011/2022. *Data quality*. International Organization for Standardization.
- Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data*, 3, 160018.
- Kim, W., et al. (2003). A taxonomy of dirty data. *Data Mining and Knowledge Discovery*, 7(1), 81–99.
- Dasu, T., & Johnson, T. (2003). *Exploratory Data Mining and Data Cleaning*. Wiley.
- Wang, J., et al. (2021). A comprehensive survey of data quality: concepts, dimensions, and methods. *ACM Computing Surveys*, 54(6), Article 128.
- Sweeney, L. (2002). k-anonymity: a model for protecting privacy. *International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems*, 10(5), 557–570.
- Groves, R. M., et al. (2009). *Survey Methodology* (2nd ed.). Wiley. (Total survey error framework.)
