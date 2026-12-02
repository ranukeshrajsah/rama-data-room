---
domain_id: STAT-05-017
title: Data Structures and Measurement
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p4-6
keywords: [data types, scales of measurement, missing data, censoring, truncation, measurement error, data provenance, data quality]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/05_DESCRIPTIVE_DATA/CH017_DATA_STRUCTURES_MEASUREMENT.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Data Structures and Measurement

## Abstract

Every statistical analysis inherits the structure and defects of its data. This chapter formalizes the taxonomy of data — types, scales of measurement, study designs (cross-sectional, longitudinal/panel, time series, spatial, hierarchical), and the systematic distortions that arise from measurement error, missingness, censoring, truncation, and poor provenance. Precise definitions of MCAR/MAR/MNAR, classical vs Berkson error, and the distinction between what is observed and what is measured are prerequisites for sound descriptive and inferential work.

## Keywords

Data types, scales of measurement, missing data, censoring, truncation, measurement error, data provenance, data quality, hierarchical data.

## 1. Data as Observations on Variables

**Definition 1.1.** A *dataset* is a collection of observations indexed by units i = 1,…,n (or continuous index), each observation comprising values of variables (X₁,…,X_p). A *variable* is a function assigning a value to each unit; a *unit* (case, subject, record) is the entity on which variables are measured.

**Data types.** (i) *Cross-sectional*: one observation per unit at a single time. (ii) *Longitudinal/panel*: repeated observations on the same units over time. (iii) *Time series*: a single or few units observed densely in time. (iv) *Spatial*: units located in geographic space with neighborhood structure. (v) *Hierarchical/nested*: units organized in levels (students in classes in schools; patients in clinics in regions). (vi) *Network/relational*: units connected by edges. (vii) *Text/image/audio*: unstructured modalities requiring feature extraction before classical statistics applies. The sampling/measurement design determines the dependence structure: independence is a design property, not a data property.

**Rectangular vs non-rectangular data.** Classical methods assume a complete n × p table; real data violate this through missing cells, unbalanced panels, nested structures, and heterogeneous variable types. Modern software (tidy data principles: each variable a column, each observation a row, each value a cell — Wickham 2014) standardizes the rectangular case; hierarchical data require separate tables linked by keys.

## 2. Scales of Measurement

Stevens' typology (1946/1951) classifies variables by the admissible transformations that preserve meaningfulness:

- **Nominal**: categories only; admissible transformations are permutations of labels. Statistics: frequencies, modes, association measures (χ²). Examples: blood type, country.
- **Ordinal**: ordered categories; admissible transformations are strictly increasing. Statistics: medians, ranks, ordinal associations. Examples: Likert scales, disease stage.
- **Interval**: equal spacing, arbitrary zero; admissible: positive affine a + bx, a ∈ ℝ, b > 0. Statistics: means, variances, correlations. Example: temperature °C, IQ scores (interpreted cautiously).
- **Ratio**: equal spacing, true zero; admissible: positive scaling bx, b > 0. Statistics: all of the above plus ratios, coefficients of variation. Examples: height, income, duration.

The practical consequence: choosing statistics consistent with the scale prevents meaningless outputs (e.g., means of nominal codes are meaningless; ratios of interval scales depend on origin). For *count* data (nonnegative integers) the Poisson/gamma family applies; for *bounded* proportions, beta/binomial; for *durations* with censoring, survival models (Part XII).

**Binary and count refinements.** Binary variables are nominal with two levels but admit ratio interpretations (risk ratios) only when the "0" is meaningful. Counts support mean–variance relationships (Poisson: Var = mean; negative binomial: Var > mean) that guide model choice (Part XIV).

## 3. Measurement Error

**Definition 3.1 (Classical measurement error).** The observed X = X* + U where X* is the true value and U is independent error with E[U] = 0, Var(U) = σ²_U, independent of X*. This is the *error-in-variables* model for instrument readings.

**Definition 3.2 (Berkson error).** X = X* + U where the *reported* value X is error-free and the true X* = X + U: the error is in the truth given the measurement, not the measurement given the truth. Arises when a group mean is assigned to individuals (e.g., assigning census-tract average exposure to residents).

Consequences differ sharply. Under classical error, the observed variance inflates: Var(X) = Var(X*) + σ²_U (attenuation of correlations, regression dilution); under Berkson error, Var(X*) = Var(X) + σ²_U but regression coefficients are unbiased if the model is linear — Berkson error in the predictor does not bias OLS slopes, while classical error does. Misclassifying the error type leads to wrong bias corrections (see measurement-theory chapters in Part XIX and regression diagnostics in Part VIII).

**Measurement models.** Beyond additive error: multiplicative error (log-normal), rounding/discretization error (uniform on [−Δ/2, Δ/2]), heaping (digit preference in self-reports), and systematic bias (calibration drift). *Reliability* = Var(X*)/Var(X) under classical error; Cronbach's α and intraclass correlation are reliability estimators for multi-item instruments (psychometrics, Part XVIII social/behavioral).

## 4. Missing Data

Let Y denote the complete-data variable and R the missingness indicator: R = 1 if observed, 0 if missing.

**Definition 4.1 (Rubin's taxonomy, 1976).** (i) *MCAR* (missing completely at random): R ⊥ Y — missingness unrelated to observed or unobserved values; complete-case analysis is unbiased. (ii) *MAR* (missing at random): R ⊥ Y | X_obs — given observed covariates, missingness is unrelated to the missing values; likelihood-based methods (ML, multiple imputation, IPW with correct weights) are valid if the model is right. (iii) *MNAR* (missing not at random): R depends on unobserved Y values (e.g., sickest patients drop out); requires explicit modeling of the missingness mechanism or sensitivity analysis.

The distinction is about the *mechanism*, not the pattern: monotone vs arbitrary missingness patterns and the proportion missing are separate issues. Practical checks: compare observed distributions across missingness strata; Little's MCAR test; domain knowledge about why data are missing. Imputation methods (single regression imputation, multiple imputation by chained equations, hot-deck, PMM, fully conditional specification) and their assumptions are detailed in Part XIX; here the key point is that *how* data are missing is as important as *how much*.

## 5. Censoring and Truncation

These are distinct mechanisms, frequently confused:

**Definition 5.2 (Right censoring).** The event time T is not fully observed; instead min(T, C) and indicator 1{T ≤ C} are observed, where C is a censoring time (possibly random). The subject is known to have survived at least until C. Survival analysis (Kaplan–Meier, Cox model) is built entirely on censored likelihoods: contribution of a censored obs is S(c) = P(T > c), not f(t).

**Left censoring**: event known to have occurred before c (interval censoring generalizes: event known only to lie in [c₁, c₂]). **Interval censoring** arises from periodic inspection.

**Definition 5.3 (Truncation).** A unit enters the sample only if its value lies in a region: e.g., only firms with revenue > $1M are observed, or only patients who survived surgery. The observed sample is *selected*; the likelihood must be conditioned on the truncation region: P(X ∈ dx | X ∈ truncation set) = f(x)dx / P(X ∈ set). Ignoring truncation biases estimates (length-biased sampling of renewal intervals is a special case). Truncation vs censoring: censoring keeps the unit in the sample with partial information; truncation removes the unit entirely — the likelihood contributions differ (f(t)/S(c) type vs conditioning).

## 6. Data Provenance, Quality, and Documentation

**Provenance** records where data came from: source system, collection instrument, transformation history, timestamps, responsible party. Without provenance, "data cleaning" becomes guesswork and errors propagate invisibly. **Lineage** tracks transformations (ETL pipelines); **reproducibility** requires that the dataset be regenerable from documented sources.

**Quality dimensions** (adapted from data-quality literature): *accuracy* (closeness to truth), *precision* (repeatability), *completeness* (missingness), *consistency* (no contradictory values), *timeliness* (relevance to decision time), *representativeness* (coverage of the target population), *validity* (measures what it claims), *uniqueness* (no unintended duplicates), *conformity* (adherence to schema). Data profiling — distributions, outlier scans, missingness maps, uniqueness checks — precedes modeling.

**Common defects.** Duplicates (true vs erroneous), encoding errors (units, time zones, locale decimal separators), sentinel values (−99, 999 coded as missing or as real values), range violations, impossible combinations, survivorship bias (databases containing only surviving entities), and *batch effects* (systematic differences between collection sites/times — critical in genomics and sensor data). Documentation standards (codebooks, data dictionaries, README with variable definitions, units, collection dates, known limitations) are part of statistical practice, not an afterthought.

## 7. Sampling Frame vs Population

A *population* is the complete set of units about which inference is desired; a *frame* is the list from which the sample is drawn. They rarely coincide: frames exclude the homeless (housing surveys), the institutionalized (health surveys), the recently moved (voter rolls), or include duplicates (tax records). Coverage error = frame minus population mismatch; it is usually the dominant error source in surveys and cannot be fixed by larger samples. The *target population*, *study population*, and *sampled population* should be distinguished explicitly in every analysis (see CH019 for sampling design).

## 8. Data Representation and Encoding

**Rectangular layouts.** The dominant in-memory representation is the n × p table (data frame/matrix). *Long* (tidy) format: one row per observation, columns for unit ID, variable name, value — handles heterogeneous variable types and unbalanced designs naturally. *Wide* format: one column per variable — convenient for multivariate methods and matrix algebra but fails with missing cells and mixed types. Most workflows convert wide ↔ long repeatedly; tidy data principles (Wickham) prescribe long format as canonical.

**Categorical encoding pitfalls.** Nominal variables must not be coded as 0/1/2 integers and treated as numeric — the codes are arbitrary labels, not quantities. One-hot encoding creates k−1 dummy columns for k levels (the reference level absorbs the intercept); effect coding and sum-to-zero contrasts give interpretable coefficients in ANOVA/regression. Ordinal variables may use integer codes for ordered methods (cumulative link models) but never for methods assuming interval spacing.

**Dates, times, and time zones.** Timestamps require unambiguous storage (ISO 8601 with timezone); daylight-saving transitions create nonexistent and ambiguous local times; "date" vs "datetime" vs "duration" are different types with different arithmetic. Time-series data additionally need a regular or declared irregular index — statistical methods assume a time ordering, not just a collection.

**Identifiers and keys.** Primary keys uniquely identify units; foreign keys link tables (relational normalization). Synthetic anonymized IDs must preserve within-record linkage; accidental key collisions silently merge distinct units — a data-quality failure mode.

**Text, images, and unstructured data.** These require feature extraction before classical statistics: tokenization/embeddings for text, computer-vision features for images, transcription for audio. The extracted features inherit measurement-error properties (model-generated features have their own biases — foundation-model outputs are measurements, not ground truth).

## 9. Digital Trace and Sensor Data

Contemporary data sources add structural features absent in designed surveys:

- **Event streams**: clickstreams, transactions, logs — irregularly spaced discrete events; point-process methods (CH015) apply directly.
- **Sensor networks**: high-frequency, spatially correlated, with missingness from device failure and batch effects from calibration drift.
- **Administrative records**: populations defined by institutional coverage (tax filers, patients, beneficiaries) — coverage bias is structural, not sampling error.
- **Web/platform data**: algorithmic curation means the observed sample is itself a product of a selection mechanism (recommendation algorithms, search ranking) — the "population" is ill-defined without modeling the platform.
- **Privacy-transformed data**: k-anonymity, differential privacy, and synthetic data alter the measurement process itself — utility-privacy tradeoffs are statistical decisions.

Each source type imposes its own dependence structure (spatial for sensors, temporal for events, network for platforms) and its own missingness mechanisms — the taxonomy of §4–§5 applies with source-specific mechanisms.

## 10. Longitudinal, Panel, and Relational Structures

**Longitudinal/panel data** have a unit × time index: the same units observed repeatedly. Key structures: *balanced* (all units at all times), *unbalanced* (attrition, late entry), *monotone missingness* (once missing, always missing — dropout). Dependence is within-unit over time; methods must distinguish within-unit (fixed-effects-like) from between-unit variation. Panel attrition is a missingness mechanism (MNAR if dropout relates to unobserved outcomes — e.g., sicker patients leaving a study).

**Event-history data** record times to events with censoring: each unit contributes (start, stop, event indicator) rows — the counting-process format underlying survival analysis (Part XII). Multiple events per unit (recurrent events) and competing risks add structure.

**Hierarchical/nested data** have units at multiple levels: students in classes in schools; patients in clinics in regions; repeated measures within persons. The clustering induces intracluster correlation — observations within a cluster are not independent, and naive standard errors are wrong by the design effect (CH019 §4). Mixed-effects models (Part VIII) explicitly model the hierarchy.

**Relational/network data** consist of nodes (units) and edges (relationships): social networks, citation networks, supply chains. Standard rectangular summaries lose the edge structure; network statistics (degree, centrality, clustering, community structure — Part XIII) are required. Relational data also violate SUTVA (stable unit treatment value assumption) in causal inference — interference between units.

**Spatial data** carry coordinates or areal identifiers: point-referenced (stations), areal (counties), lattice (grid cells), geostatistical (correlation decays with distance). Spatial dependence is the analogue of temporal dependence — methods differ (kriging, spatial regression — Part XIII).

## 11. Implications for Analysis

The workflow discipline: (1) identify the data structure (types, scales, design); (2) diagnose defects (missingness pattern, error type, truncation/censoring, duplicates, outliers); (3) choose methods consistent with all of the above; (4) document transformations and assumptions. Violations are not merely technicalities: treating censored data as fully observed biases survival estimates downward; ignoring MNAR biases means toward the observed; treating ordinal codes as interval inflates apparent precision; classical measurement error attenuates every correlation. Modern missing-data and measurement-error methods (Parts XIX) exist precisely because these defects are structural, not incidental.

## 12. Metadata, Codebooks, and Documentation Standards

Data without documentation is unusable. Minimum documentation standards:

**Data dictionary / codebook.** For each variable: name, definition (what it measures, not just label), type (nominal/ordinal/interval/ratio/count), units, valid range, missing-value codes, derivation (raw vs computed), source instrument/question, collection date and mode. For each dataset: population covered, sampling frame, collection dates, response rates, known limitations, revision history. A codebook written *at collection time* is worth more than one reconstructed later — memory of quirks fades.

**Metadata standards.** Formal schemas exist for specific domains: DDI (Data Documentation Initiative) for survey microdata, ISO 11179 for data elements, Darwin Core for biodiversity, SDMX for official statistics, NetCDF/CF conventions for climate data. Adopting domain standards enables automated validation and interoperability; generic best practice (README + dictionary + provenance log) suffices for most projects.

**Reproducibility documentation.** Record: raw data source and retrieval date, all transformation code (versioned), software versions, random seeds for any stochastic steps, parameter settings. The goal: a third party can regenerate every derived dataset and figure from the documented inputs — the FAIR principles (Findable, Accessible, Interoperable, Reusable) formalize this.

**Change documentation.** Data revisions (census updates, administrative record corrections, sensor recalibration) must be logged with effective dates — analyses on different vintages of "the same" data can differ materially. Vintage-aware analysis is standard in economics (real-time data) and climate (homogenized vs raw observations).

## 13. Data Collection Modes and Their Statistical Implications

How data are collected shapes what they can support:

**Interviewer-administered** (phone, face-to-face): higher response rates, complex skip patterns handled by interviewers, but interviewer variance and social-desirability bias. **Self-administered** (web, mail, paper): lower cost, no interviewer effects, but higher item nonresponse, breakoff, and satisficing (speeding, straight-lining). **Administrative/transactional**: complete coverage of the generating population but only variables the institution records — selection is institutional, not random. **Sensor/automated**: objective, high-frequency, but measures proxies (steps ≠ exercise, clicks ≠ attention) and inherits device biases.

The mode is part of the measurement model: the same question asked by phone vs web yields systematically different distributions for sensitive topics. Mode differences must be modeled or controlled in mixed-mode designs — a topic for Part XVIII domain chapters.

## 14. A Data-Audit Checklist

Before analysis, verify systematically:

- **Identity**: unique key, no unintended duplicates, correct unit of observation (person vs household vs record).
- **Completeness**: missingness map by variable and by unit; pattern (monotone vs arbitrary); missingness mechanism hypothesis.
- **Validity**: ranges respected, impossible combinations flagged, sentinel values recoded, units consistent.
- **Consistency**: same variable coded identically across files/time periods; categorical levels match codebook.
- **Timeliness**: data vintage matches analysis question; revisions documented.
- **Provenance**: source, transformation history, and responsible party recorded; raw data preserved unmodified.
- **Representativeness**: coverage vs target population assessed; known exclusions documented.

This audit is not bureaucracy — each unchecked item is a potential silent bias. Automated profiling tools (great_expectations, pandera, custom checks) operationalize it; the statistical judgment is in interpreting what the checks reveal.

**Batch and drift effects.** Data collected in batches (survey waves, sensor calibration cycles, lab runs) can differ systematically — a *batch effect* is a confound between collection occasion and measured values. Detect by comparing distributions across batches; correct by batch indicators in models or by harmonization. Sensor drift (calibration decay over time) similarly produces artificial trends — compare overlapping measurement periods or use reference standards.

**Survivorship and selection in observed data.** Databases contain only entities that survived to be recorded: firms that didn't fail, stocks still listed, patients still enrolled. Analyzing only survivors biases every estimate (survivorship bias in finance is the classic example — indices of "all stocks" that exclude delisted firms overstate returns). The frame defines the population; absent entities are missing by design, not by chance.

## 15. Conclusion / Synthesis

Data are not raw material but *constructed observations* carrying design information: type, scale, dependence structure, error model, missingness mechanism, selection mechanism, and provenance. Correct statistical practice begins by making these structures explicit — because each one silently changes what estimators are unbiased, what likelihoods are correct, and what conclusions are defensible.

## Cross-References

- Chapter CH018 (Descriptive Methods and Exploratory Data Analysis; STAT-05-018) — how data structure shapes descriptive statistics
- Chapter CH019 (Sampling Designs and Survey Sampling; STAT-05-019) — frames, coverage, selection
- Part XIX missing data and measurement theory (STAT-19) — formal missingness mechanisms, errors-in-variables
- Part XII survival analysis (STAT-12) — censoring/truncation likelihoods
- Part XIV categorical/count data (STAT-14) — scale-appropriate models

## References / Further Reading

- Rubin, D. B. (1976). Inference and missing data. *Biometrika* 63, 581–592. — the foundational missing-data taxonomy.
- Little, R. J. A. & Rubin, D. B. (2019). *Statistical Analysis with Missing Data*, 3rd ed. Wiley.
- Stevens, S. S. (1946). On the theory of scales of measurement. *Science* 103, 677–680.
- Carroll, R. J., Ruppert, D., Stefanski, L. A. & Crainiceanu, C. M. (2006). *Measurement Error in Nonlinear Models*, 2nd ed. Chapman & Hall/CRC.
- Wickham, H. (2014). Tidy data. *Journal of Statistical Software* 59(10). — data structuring principles.
- Hand, D. J., Mannila, H., Smyth, P. & Lahiri, P. (2001). *Principles of Data Mining*. MIT Press — data quality and preprocessing.
- Chambers, J. M. (2017). *Statistical Models*. Cambridge — data as the basis of statistical models.
