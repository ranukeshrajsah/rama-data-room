---
id: dsci-05-integration
title: "Data Integration"
domain: data-science
subdomain: data-engineering
description: "Combining data from multiple sources into a unified view: schema matching, entity resolution, data fusion, master data management, deduplication across systems, and handling conflicting data. Covers record linkage, fuzzy matching, survivorship rules, and integration patterns (federated, centralized, data lake)."
abstract: "This treatise covers data integration—merging data from heterogeneous sources into coherent datasets. It addresses schema matching (aligning different schemas for the same entities), entity resolution (identifying when records from different sources refer to the same real-world entity—record linkage, deduplication), and data fusion (combining conflicting values via survivorship rules, conflict resolution, provenance). It covers master data management (MDM) for golden records, integration architectures (federated query, centralized warehouse, data lake), and practical techniques: blocking and indexing for efficient matching, similarity metrics (Jaro-Winkler, Levenshtein, cosine), and probabilistic record linkage (Fellegi-Sunter model)."
keywords: [data integration, entity resolution, record linkage, schema matching, master data management, deduplication, data fusion]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Fellegi & Sunter — 'A Theory for Record Linkage', JASA 1969"
  - "Christen — 'Data Matching: Concepts and Techniques'"
  - "DMDM/MDM practices; enterprise data integration literature"
evidence_class: widely_accepted_practice
related: [dsci-04-transformation, dsci-10-quality-governance, db-14-warehousing]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/05_integration.md
document_type: document
last_reviewed: 2026-11-25
---

# Data Integration






## 1. The Integration Problem

Modern organizations collect data from many systems: CRM, ERP, web analytics, IoT sensors, third-party feeds. Each system has its own schema, identifiers, formats, and definitions. **Data integration** combines these into a unified, consistent view for analysis and operations.

Challenges:
- **Schema heterogeneity**: same entity described differently across systems.
- **Entity resolution**: determining which records refer to the same real-world entity.
- **Data conflicts**: different sources give different values for the same attribute.
- **Scale**: millions/billions of records; pairwise comparison is $O(n^2)$.

## 2. Schema Matching

Aligning schemas from different sources:

- **Name matching**: `customer_id` vs `custId` vs `client_number`.
- **Semantic matching**: `birth_date` vs `dob` vs `date_of_birth`.
- **Structural matching**: nested JSON vs flattened tables.

Techniques:
- **Schema dictionaries/ontologies**: shared vocabularies (schema.org, industry standards).
- **Machine learning**: train on schema pairs to predict matches.
- **Human-in-the-loop**: domain experts resolve ambiguous matches.

## 3. Entity Resolution (Record Linkage)

Determining whether two records refer to the same entity.

### 3.1 The Fellegi-Sunter Model

Probabilistic framework: compare record pairs on attributes; compute match probability using:
- **m-probability**: probability attribute agrees given records match.
- **u-probability**: probability attribute agrees given records don't match.
- **Weight**: $\log(m/u)$; sum weights across attributes; classify by threshold.

### 3.2 Blocking and Indexing

Pairwise comparison is infeasible at scale. **Blocking** groups records into candidate sets:

- **Sorted neighborhood**: sort by key (e.g., last name); compare within window.
- **Canopy clustering**: multi-pass blocking with increasing thresholds.
- **MinHash/LSH**: locality-sensitive hashing for near-duplicate detection.
- **Soundex/metaphone**: phonetic blocking for names.

### 3.3 Similarity Metrics

- **Strings**: Levenshtein, Jaro-Winkler, cosine on character n-grams.
- **Numbers**: absolute/relative difference.
- **Dates**: days difference.
- **Categorical**: exact match or learned similarity.

### 3.4 Tools

- **Python**: `recordlinkage`, `dedupe`, `splink` (UK MoJ), `zentity`.
- **R**: `RecordLinkage`, `reclin2`.
- **Commercial**: Informatica MDM, Senzing, Quantexa.

## 4. Data Fusion and Conflict Resolution

When sources disagree, decide which value to use:

- **Survivorship rules**: priority by source trustworthiness, recency, completeness.
  - Example: CRM email > web form email > purchased list email.
- **Voting**: majority across sources.
- **Provenance tracking**: record which source each value came from.
- **Golden record**: consolidated best-known value per entity.

## 5. Master Data Management (MDM)

MDM creates and maintains **golden records**—single source of truth for key entities (customers, products, suppliers).

Components:
- **Identification**: entity resolution across systems.
- **Data cleansing**: standardize, validate, enrich.
- **Hierarchy management**: relationships between entities.
- **Distribution**: push golden records back to source systems.

Architectures:
- **Registry style**: MDM stores golden records; systems query MDM.
- **Consolidation style**: MDM consolidates and distributes to systems.
- **Coexistence style**: systems keep local data; MDM synchronizes.

## 6. Integration Architectures

### 6.1 Federated Query

Query multiple sources on demand; no centralized copy. Tools: Trino/Presto, Apache Drill. Pros: no data movement; cons: query-time performance, source availability dependency.

### 6.2 Centralized Warehouse/Lake

Extract data from sources into central store; transform and serve. Pros: performance, consistency; cons: data movement, freshness lag, storage cost.

### 6.3 Data Lake

Raw data in object storage; schema-on-read. Pros: flexibility, cheap; cons: quality, governance challenges.

### 6.4 Streaming Integration

Real-time sync via event streams (Kafka, CDC/Debezium). Pros: low latency; cons: complexity, ordering.

## 7. Practical Workflow

1. **Profile sources**: understand schemas, volumes, quality.
2. **Define canonical model**: target schema for integrated data.
3. **Schema mapping**: map source fields to canonical fields.
4. **Entity resolution**: identify and merge duplicate entities.
5. **Conflict resolution**: apply survivorship rules.
6. **Validate**: check completeness, consistency, accuracy.
7. **Publish**: serve integrated data to consumers.
8. **Maintain**: ongoing sync, quality monitoring.

## 8. Summary

Data integration merges heterogeneous sources into unified views. Entity resolution identifies duplicate records across systems; schema matching aligns different representations; data fusion resolves conflicts via survivorship rules; MDM maintains golden records. Integration architectures range from federated queries to centralized warehouses to streaming CDC. The practice requires both technical skills (blocking, similarity metrics) and domain knowledge (which sources to trust, how entities relate).

## Part II — Integration in Depth

### 9. The Fellegi-Sunter Model: Formal Treatment

The Fellegi-Sunter model (1969) is the probabilistic foundation of record linkage. Given two records $A$ and $B$ compared on $k$ attributes, the model computes the probability they refer to the same entity using two quantities per attribute:

- **$m$-probability** ($m_j$): probability that attribute $j$ agrees *given the records match* (the true links). For a name field, this might be 0.85 — matching names are common but not universal (nicknames, typos).
- **$u$-probability** ($u_j$): probability that attribute $j$ agrees *given the records do not match* (the chance links). For a common surname, this might be 0.05; for a rare one, 0.001.

The **weight** of agreement on attribute $j$ is:

$$w_j = \log_2\left(\frac{m_j}{u_j}\right)$$

Weights are summed across attributes; the total is compared against two thresholds $T_\lambda$ (link) and $T_U$ (non-link). Pairs scoring above $T_\lambda$ are declared matches, below $T_U$ non-matches, and between them are sent to clerical review.

**Worked example.** Two records:

| Attribute | Record 1 | Record 2 | Agreement? |
|---|---|---|---|
| First name | "Robert" | "Bob" | Partial (nickname) |
| Last name | "Smith" | "Smith" | Yes |
| DOB | 1980-05-12 | 1980-05-12 | Yes |
| ZIP | 10001 | 10002 | No |

Suppose: name $m=0.8, u=0.04$ → $w=\log_2(20) \approx 4.32$; DOB $m=0.95, u=0.001$ → $w=\log_2(950) \approx 9.89$; ZIP $m=0.6, u=0.01$ → disagreement weight $\log_2(u/(1-m)) \approx \log_2(0.025) \approx -5.32$. Total ≈ 9.89 (DOB) + 4.32 (name) − 5.32 (ZIP) ≈ 8.9 — well above a typical $T_\lambda \approx 6$, so declared a match despite the ZIP disagreement (people move).

The model's power is that it **learns from data**: $m$ and $u$ probabilities can be estimated from labeled training pairs, making it adaptive to each dataset's characteristics.

### 10. Blocking: Making Pairwise Comparison Feasible

Naive record linkage compares every pair: $n$ records → $n(n-1)/2$ comparisons. For $n = 1{,}000{,}000$, that's ~500 billion comparisons — infeasible. **Blocking** partitions records into blocks and only compares within blocks, reducing comparisons to $O(n \cdot b)$ where $b$ is average block size.

Blocking strategies trade recall (not missing true matches) against precision (few candidate pairs):

| Strategy | Mechanism | Recall risk | Precision |
|---|---|---|---|
| Sorted neighborhood | Sort by key; compare within window of size $w$ | Misses matches far apart in sort order | High |
| Canopy clustering | Multi-pass with increasing thresholds | Low (overlapping clusters) | Moderate |
| MinHash/LSH | Similar items hash to same bucket | Low (with enough permutations) | Moderate |
| Phonetic (Soundex) | Similar-sounding names share code | Misses non-phonetic variants | Moderate |
| Bigram/embedding | Similar vectors in same cell | Depends on similarity | High |

Best practice: use **multiple blocking keys** (e.g., last name AND first initial AND ZIP prefix) and take the union of candidate pairs — this raises recall at the cost of more comparisons. Modern tools (Splink, Dedupe) implement this automatically.

### 11. Similarity Metrics: Definitions and Examples

#### 11.1 Levenshtein Distance

Minimum number of single-character edits (insertions, deletions, substitutions) to transform string $s$ into $t$. Computed via dynamic programming:

$$D(i,j) = \min\begin{cases} D(i-1,j) + 1 & \text{deletion} \\ D(i,j-1) + 1 & \text{insertion} \\ D(i-1,j-1) + [s_i \neq t_j] & \text{substitution} \end{cases}$$

"kitten" → "sitting": distance 3 (k→s, e→i, +g). Normalized similarity: $1 - D/\max(|s|,|t|)$.

#### 11.2 Jaro-Winkler Similarity

Jaro similarity rewards matching characters within a window and transpositions; Winkler adds a prefix bonus for common initial characters — making it especially good for names ("Martha"/"Marhta" score high despite transposition).

#### 11.3 Cosine Similarity

For vectors (e.g., TF-IDF or embeddings): $\cos(\theta) = \frac{A \cdot B}{\|A\| \|B\|}$. Range [−1, 1]; 1 = identical direction. Used for document and entity similarity when records are represented as feature vectors.

### 12. Splink: Modern Probabilistic Linkage

Splink (UK Ministry of Justice) implements Fellegi-Sunter at scale using Spark/DuckDB. It estimates $m$ and $u$ probabilities via Expectation-Maximization when labels are unavailable, and provides interactive diagnostics (match weight charts) to tune thresholds. Example comparison levels: exact, levenshtein distance buckets, numeric distance.

```python
import splink.comparison_library as cl

settings = {
    "link_type": "deduplicate_only",
    "comparisons": [
        cl.NameComparison("first_name"),
        cl.NameComparison("last_name"),
        cl.DateOfBirthComparison("dob"),
        cl.PostcodeComparison("postcode"),
    ],
    "blocking_rules_to_generate_predictions": [
        "l.first_name = r.first_name and l.last_name = r.last_name",
        "l.dob = r.dob",
    ],
}
```

### 13. Data Fusion: Conflict Resolution Policies

When sources disagree, the survivorship rules in Section 4 need operational detail:

| Policy | Mechanism | Best for |
|---|---|---|
| Source priority | Trust ranking: CRM > web form > purchased list | When one source is clearly authoritative |
| Recency | Most recently updated wins | Fast-moving attributes (address, phone) |
| Completeness | Most complete record wins | Sparse sources complementing each other |
| Voting/consensus | Majority across ≥3 sources | No single authoritative source |
| Confidence-weighted | Weighted by source reliability score | Mixed-quality sources |
| Manual review | Human adjudication for high-value conflicts | Irreversible or high-stakes decisions |

**Provenance** is essential: every value in the golden record should trace to its source, so conflicts can be audited and rules adjusted. Implementations typically store a parallel "source attribution" structure alongside the golden record.

### 14. MDM in Practice

MDM is often over-scoped. A pragmatic progression:

1. **Identify the entities that matter**: usually customers, products, suppliers — the nouns the business runs on.
2. **Start with consolidation, not registry**: build the golden record in a central store, publish it as a view; defer pushing back to source systems until trust is established.
3. **Define survivorship rules per attribute**: email might come from CRM, phone from support system, address from most recent order.
4. **Measure match quality**: precision (are merged records truly the same entity?) and recall (did we miss duplicates?). Sample audit merged clusters manually.
5. **Iterate**: MDM is never "done" — new sources, new attributes, and new entity types continually arrive.

### 15. Integration Architecture Selection

| Architecture | Latency | Complexity | Best when |
|---|---|---|---|
| Federated query | Query-time | Low infra, high query complexity | Ad-hoc access, data sovereignty, no central copy allowed |
| Centralized warehouse | Batch (hours) | Medium | Standard analytics, consistent reporting |
| Data lake | Batch | Medium | Raw exploration, ML training, cheap storage |
| Streaming CDC | Seconds | High | Operational analytics, real-time dashboards, event-driven systems |
| Hybrid (lakehouse) | Batch + incremental | High | Modern default: raw in lake, curated in warehouse |

The modern default is increasingly **lakehouse**: raw data lands in cheap object storage, transformation layers (dbt, Spark) curate it into warehouse tables, and both batch and incremental processing coexist. This avoids the ETL-era problem of being locked into a single transformation tool.

### 16. Schema Matching: A Deeper Look

Section 2 sketched schema matching; the operational details matter. Schema matching is fundamentally a **similarity + constraint satisfaction** problem:

- **Name similarity**: string metrics (Levenshtein, Jaro-Winkler) on column/table names catch obvious matches (`customer_id` ≈ `cust_id`).
- **Semantic similarity**: embeddings or ontologies capture meaning beyond surface form (`birth_date` ≈ `dob` ≈ `date_of_birth`). Modern approaches use language models to embed schema elements and match by vector similarity.
- **Structural similarity**: matching based on data types, value distributions, and neighborhood context (a column of 10-digit numbers next to a `first_name` column is probably a phone number, not an ID).
- **Constraint propagation**: once some matches are confident, they constrain others — if `orders.customer_id` matches `customers.id`, then `orders` and `customers` are related tables.

In practice, schema matching combines automated suggestions with **human review**: a data steward confirms or corrects proposed mappings, especially for ambiguous cases. Tools like Altova MapForce, Informatica MDM, and open-source schema matching libraries (COMA++, PARIS) automate parts of this.

### 17. Integration Failure Modes

- **False merges**: two genuinely different people merged because they share a name and city. Consequence: corrupted golden record, wrong analytics. Mitigation: high-precision thresholds for irreversible merges; clerical review for borderline cases.
- **Missed matches**: the same person appearing as two records because a name variant or missing field prevented matching. Consequence: duplicate counts, inflated metrics. Mitigation: lower thresholds with review queues; periodic re-matching as data improves.
- **Schema drift**: a source system adds a column or changes a type; the integration pipeline breaks or silently drops data. Mitigation: schema contracts, automated schema validation, alerting on unexpected changes.
- **Survivorship conflicts**: rules that prefer "most recent" can propagate bad data if the most recent source is wrong. Mitigation: provenance tracking, audit trails, and the ability to roll back survivorship decisions.
- **Identity resolution at scale**: blocking rules that are too restrictive miss matches; too loose generate overwhelming candidate volumes. Mitigation: monitor candidate-pair counts and match rates as health metrics.

### 18. Incremental Integration and CDC

Full re-integration on every run is wasteful and increasingly impossible at scale. Production integration uses **incremental patterns**:

- **Watermark-based**: extract only records changed since the last successful run (`WHERE updated_at > :last_run`). Requires reliable `updated_at` maintenance upstream.
- **CDC-based**: read the database transaction log (via Debezium, AWS DMS, or native CDC) to capture every insert/update/delete in near-real-time. The most faithful method; requires log access.
- **Snapshot + delta**: periodic full snapshots reconcile drift accumulated by incremental methods — a safety net for missed events.

CDC deserves special note: it captures **deletes**, which watermark-based methods miss entirely. For entities that can be deleted (products discontinued, customers churned), delete propagation is essential for golden-record accuracy.

### 19. Data Contracts and Integration Governance

Integration fails when producers and consumers have implicit, undocumented assumptions. **Data contracts** make them explicit: a formal agreement specifying the schema, semantics, quality guarantees, and change-notification process for a dataset.

A minimal contract states: the dataset name and owner, expected schema (columns, types, nullability), freshness SLA ("updated hourly"), quality expectations ("order_id unique, amount >= 0"), and the process for schema changes (advance notice, backward compatibility where possible).

Governance without bureaucracy: contracts live in a data catalog (DataHub, OpenMetadata, Amundsen), are reviewed when schemas change, and violations trigger alerts. The goal is not paperwork but **predictability** — consumers can build on integrated data confidently because the contract tells them what to expect.

### 20. Exercises

1. **Fellegi-Sunter by hand.** For the worked example in Section 9, recompute the weight using different $m/u$ values. How sensitive is the decision to the ZIP disagreement weight?
2. **Blocking design.** For a dataset of 10M customer records, design three blocking rules and estimate the candidate-pair count reduction vs naive pairwise.
3. **Similarity comparison.** Compute Levenshtein and Jaro-Winkler for five name pairs (e.g., "Catherine"/"Kathryn", "Sean"/"Shawn"). Which metric better captures your intuition of similarity?
4. **Survivorship rules.** For a customer entity with email from three sources (CRM, web form, support ticket), write survivorship rules that prefer verified emails and recency. Justify each.
5. **Architecture choice.** A retail company needs real-time inventory dashboards AND monthly financial reports. Which integration architecture(s) would you propose and why?

### 21. Further Reading

- Fellegi & Sunter (1969), *A Theory for Record Linkage* — the foundational paper.
- Christen, *Data Matching: Concepts and Techniques* — comprehensive textbook.
- Splink documentation — practical probabilistic linkage.
- Kimball & Ross, *The Data Warehouse Toolkit* — dimensional modeling context.
- *Designing Data-Intensive Applications* (Kleppmann) — CDC and streaming integration.

## Closing Checklist

Effective data integration verifies:

- [ ] Source systems are profiled: schemas, volumes, quality, update patterns.
- [ ] A canonical target model is defined before mapping begins.
- [ ] Schema matching combines automated similarity with human review for ambiguous cases.
- [ ] Entity resolution uses appropriate blocking to make pairwise comparison feasible.
- [ ] Fellegi-Sunter or equivalent probabilistic linkage estimates match weights from data.
- [ ] Thresholds balance precision (avoid false merges) and recall (avoid missed matches).
- [ ] Survivorship rules are documented per attribute with provenance tracking.
- [ ] Golden records are validated for completeness, consistency, and accuracy.
- [ ] Incremental sync uses watermarks or CDC; deletes are propagated.
- [ ] Data contracts specify schema, freshness, and quality expectations.
- [ ] Match quality is measured and monitored over time, not assumed.

Integration is where data from different worlds becomes one. The technical tools (blocking, similarity metrics, probabilistic linkage) are necessary but not sufficient — domain knowledge about which sources to trust and how entities relate determines whether the integrated data is actually correct.

**Key takeaways.** Fellegi-Sunter provides a principled probabilistic framework for record linkage; blocking makes it scalable. Survivorship rules resolve conflicts; provenance makes them auditable. MDM maintains golden records but should start pragmatic — consolidate before distributing. Choose integration architecture (federated, warehouse, lake, streaming) based on latency and complexity requirements. Measure match quality continuously; false merges and missed matches are both costly. Data contracts prevent silent breakage. Integration is ongoing maintenance, not a one-time project — sources change, entities evolve, and conflicts emerge continuously. Treat it as a product with owners, SLAs, and monitoring.
