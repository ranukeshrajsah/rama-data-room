---
id: dsci-10-quality-governance
title: "Data Quality, Governance, and Lineage"
domain: data-science
subdomain: governance
description: "Ensuring trustworthy data: data quality dimensions (accuracy, completeness, consistency, timeliness, validity, uniqueness), quality measurement and monitoring, data governance frameworks, metadata management, data lineage tracking, data catalogs, and stewardship roles."
abstract: "This treatise covers data quality and governance—the disciplines ensuring data is trustworthy and usable. It defines quality dimensions: accuracy, completeness, consistency, timeliness, validity, uniqueness, and integrity. It covers measurement: profiling, quality rules (dbt tests, Great Expectations, Soda, Deequ), and monitoring (freshness, volume, schema drift, anomaly detection). It develops governance: frameworks (DAMA-DMBOK, DCAM), policies, roles (data owner, steward, custodian), and decision rights. It covers metadata management and data catalogs (DataHub, Amundsen, Collibra, Alation, Unity Catalog), and data lineage—tracking data from source to consumption for impact analysis, debugging, and compliance (GDPR right-to-erasure requires lineage)."
keywords: [data quality, data governance, data lineage, metadata, data catalog, stewardship, DAMA, data profiling]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "DAMA-DMBOK; DCAM (EDMC) framework"
  - "Great Expectations, dbt tests, Soda, Deequ documentation"
  - "DataHub, Amundsen, OpenLineage specifications"
evidence_class: widely_accepted_practice
related: [dsci-03-cleaning, dsci-07-pipelines, db-14-warehousing]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/10_quality_governance.md
document_type: document
last_reviewed: 2026-11-25
---

# Data Quality, Governance, and Lineage




## 1. Data Quality Dimensions

Data quality is multi-dimensional; "good data" means different things for different uses.

| Dimension | Definition | Example check |
|---|---|---|
| Accuracy | Values correctly represent reality | Spot-check against source |
| Completeness | No missing required values | Null rate per column |
| Consistency | Same fact has same value everywhere | Customer ID matches across systems |
| Timeliness | Data is current enough | Freshness < 1 hour for dashboard |
| Validity | Values conform to rules/formats | Email regex, date ranges |
| Uniqueness | No unintended duplicates | Primary key uniqueness |
| Integrity | Referential integrity maintained | FK constraints hold |

## 2. Measuring Quality

### 2.1 Data Profiling

Statistical summary of datasets: distributions, null rates, cardinality, min/max, patterns. Tools: pandas `.describe()`, Great Expectations profiler, Apache Spark profiling, commercial tools (Informatica, Talend).

### 2.2 Quality Rules

Declarative checks codified as tests:

```python
# Great Expectations
expect_column_values_to_not_be_null(column="order_id")
expect_column_values_to_be_between(column="amount", min_value=0, max_value=1e6)
expect_column_values_to_match_regex(column="email", regex=r"^[^@]+@[^@]+$")
expect_table_row_count_to_be_between(min_value=1000, max_value=1e7)
```

```yaml
# dbt tests
models:
  - name: orders
    columns:
      - name: order_id
        tests: [unique, not_null]
      - name: customer_id
        tests:
          - relationships:
              to: ref('customers')
              field: customer_id
```

### 2.3 Monitoring

- **Freshness**: time since last update.
- **Volume**: row count anomalies.
- **Schema**: column additions/removals/type changes.
- **Distribution**: statistical drift (PSI, KL divergence).
- **Tools**: Monte Carlo, Bigeye, Anomalo, Soda, Metaplane.

## 3. Data Governance

Governance is the framework of policies, roles, and processes ensuring data is managed responsibly.

### 3.1 Frameworks

- **DAMA-DMBOK**: comprehensive data management body of knowledge; 11 knowledge areas.
- **DCAM (EDMC)**: Data Management Capability Assessment Model; maturity assessment.
- **ISO 8000**: data quality standard.

### 3.2 Roles

- **Data Owner**: business accountability for a dataset; decides access, quality standards.
- **Data Steward**: operational management; enforces policies, resolves issues.
- **Data Custodian**: technical management; implements controls, backups.
- **Data Consumer**: uses data; responsible for appropriate use.

### 3.3 Policies

- **Access control**: who can see what (PII restrictions).
- **Retention**: how long data is kept (GDPR, legal holds).
- **Quality standards**: minimum quality thresholds.
- **Naming conventions**: consistent terminology.
- **Change management**: how schema changes are approved.

## 4. Metadata and Data Catalogs

**Metadata**: data about data—schemas, descriptions, lineage, ownership, quality scores.

**Data catalogs**: searchable inventories of datasets:

- **Open source**: DataHub (LinkedIn), Amundsen (Lyft), OpenMetadata.
- **Commercial**: Collibra, Alation, Informatica, Purview (Microsoft).
- **Cloud-native**: AWS Glue Catalog, Azure Purview, GCP Dataplex, Unity Catalog (Databricks).

Catalog features: search, ownership, tags/glossary, lineage visualization, usage stats, quality annotations.

## 5. Data Lineage

Lineage tracks data from source to consumption: which tables feed which reports, which transformations applied, who uses what.

### 5.1 Why Lineage Matters

- **Impact analysis**: "if I change this table, what breaks?"
- **Debugging**: trace bad data to its source.
- **Compliance**: GDPR right-to-erasure requires knowing where PII flows.
- **Trust**: users can verify data provenance.

### 5.2 Types

- **Table-level**: dataset A feeds dataset B.
- **Column-level**: column `customer_id` in table X derives from column `cust_id` in source Y.
- **Job-level**: which pipeline/job produced the data.

### 5.3 Implementation

- **OpenLineage**: open standard for lineage events; integrates Spark, Airflow, dbt.
- **dbt**: auto-generates lineage from `ref()`/`source()` DAG.
- **Spark**: OpenLineage listener; column-level lineage via query analysis.
- **Tools**: DataHub, Marquez, Apache Atlas, commercial catalogs.

## 6. Governance Maturity

| Level | Characteristics |
|---|---|
| Ad-hoc | No formal governance; tribal knowledge |
| Managed | Documented policies; defined roles; some tooling |
| Strategic | Automated lineage, quality monitoring, catalogs, executive sponsorship |

## 7. Practical Implementation

Start small:
1. **Catalog critical datasets**: document the 20% that matter most.
2. **Add quality tests**: dbt tests or Great Expectations on key pipelines.
3. **Track lineage**: enable OpenLineage on Spark/Airflow/dbt.
4. **Assign owners**: every dataset needs an accountable owner.
5. **Monitor freshness**: alert when data is stale.
6. **Document definitions**: business glossary for key terms.

## 8. Summary

Data quality ensures data is accurate, complete, consistent, timely, valid, unique, and intact. Quality is measured via profiling, rules (dbt tests, Great Expectations), and monitoring (freshness, volume, schema, distribution). Governance provides the framework—roles, policies, standards—for managing data responsibly. Catalogs and lineage provide visibility into what data exists, where it comes from, and how it's used. Together, they build the trust that makes data-driven decisions possible.

## 9. Quality Dimensions in Depth

### 9.1 Formal Characterizations

Each quality dimension can be stated as a measurable property. Let a dataset `D` be a multiset of records over schema `S`, and let `C` be the set of *constraints* that valid data must satisfy (types, ranges, referential integrity, business rules).

- **Validity**: the fraction of records satisfying all constraints. `validity(D) = |{r ∈ D : r ⊨ C}| / |D|`. A validity of 0.97 means 3% of rows violate at least one rule.
- **Completeness**: for each attribute `a ∈ S`, the fraction of non-null values; often weighted by whether the attribute is *required* vs *optional*. Completeness is attribute-specific — a dataset can be 99% complete overall but 60% complete on the one column the model needs.
- **Uniqueness**: the inverse of the duplicate rate. For a declared key `K`, uniqueness requires `∀ r_i, r_j ∈ D, i ≠ j ⟹ r_i[K] ≠ r_j[K]`. Uniqueness violations usually indicate join fan-out upstream or double-loading.
- **Consistency**: agreement across representations. If customer `C-1042` has `region='EMEA'` in the CRM and `region='APAC'` in the warehouse, the data is inconsistent even if each copy is internally valid. Consistency is a *cross-system* property and cannot be checked within a single table.
- **Timeliness**: measured as `now() − max(freshness_timestamp)`, compared against a per-dataset SLA. A nightly-refreshed table feeding a real-time dashboard is timely by its own standard and useless for the consumer — timeliness is defined relative to the *use case*, not the pipeline.
- **Accuracy**: the hardest dimension because it requires ground truth. Proxy methods: reconciliation against source systems, statistical bounds (a mean revenue per order that's physically impossible is inaccurate), sampling audits, and downstream anomaly detection.
- **Integrity**: structural correctness — foreign keys resolve, types match, aggregates foot (sum of parts equals reported total).

### 9.2 Quality Is Context-Dependent

The same dataset can be high-quality for one use and low-quality for another. A marketing email list with 15% invalid addresses is unusable for email delivery but fine for reach estimation. This is why quality dimensions are always reported *per consumer contract*: each consuming pipeline declares its own thresholds, and monitoring alerts against those, not against a global standard.

A practical pattern is the **data contract**: a versioned specification between producer and consumer that states schema, semantics, freshness SLA, quality thresholds, and ownership. Contracts turn quality from a vibe into an enforceable interface — violations trigger alerts or CI-style pipeline failures before bad data reaches consumers.

## 10. Worked Example: A Quality Suite in Practice

Consider an `orders` table feeding a revenue dashboard. A minimal but realistic quality suite (Great Expectations style):

```python
suite = {
    "table": [
        {"expectation": "expect_table_row_count_to_be_between",
         "kwargs": {"min_value": 900, "max_value": 11000}},
        {"expectation": "expect_compound_columns_to_be_unique",
         "kwargs": {"column_list": ["order_id"]}},
    ],
    "columns": {
        "order_id": [
            {"expectation": "expect_column_values_to_not_be_null"},
            {"expectation": "expect_column_values_to_match_regex",
             "kwargs": {"regex": r"^ORD-\d{8}$"}},
        ],
        "customer_id": [
            {"expectation": "expect_column_values_to_not_be_null"},
            {"expectation": "expect_column_values_to_be_in_set",
             "kwargs": {"value_set": "$CUSTOMER_IDS"}},  # referential check
        ],
        "amount": [
            {"expectation": "expect_column_values_to_be_between",
             "kwargs": {"min_value": 0.01, "max_value": 50000}},
            {"expectation": "expect_column_mean_to_be_between",
             "kwargs": {"min_value": 40, "max_value": 400}},  # distribution guard
        ],
        "order_ts": [
            {"expectation": "expect_column_values_to_be_dateutil_parseable"},
            {"expectation": "expect_column_values_to_be_between",
             "kwargs": {"min_value": "2020-01-01", "max_value": "2030-01-01"}},
        ],
    },
}
```

Two expectations deserve commentary. `expect_column_mean_to_be_between` is a **distribution guard**: it catches systematic corruption (e.g., a currency-conversion bug multiplying amounts by 100) that per-row range checks miss, because every individual value stays within `[0.01, 50000]` while the mean shifts by two orders of magnitude. The `expect_column_values_to_be_in_set` with `$CUSTOMER_IDS` is a **referential integrity check across systems** — the hard kind, because it requires a maintained reference list.

The row-count band `[900, 11000]` is a **volume anomaly check** tuned to the business's daily order volume; too narrow a band causes alert fatigue, too wide misses real outages. Good thresholds come from historical percentiles plus business knowledge, not guesswork.

## 11. Lineage: A Concrete Trace

Suppose a dashboard shows "Q3 revenue by region." Tracing lineage backward:

```
gold.revenue_by_region
  └─ silver.orders_clean        (dedup, currency normalization, region enrichment)
       └─ bronze.orders_raw     (Kafka → Delta append)
            └─ prod-postgres.orders   (source of truth, CDC via Debezium)
  └─ silver.dim_region          (slowly changing dimension)
       └─ bronze.dim_region_raw
            └─ sap-erp.regions  (source)
```

With column-level lineage, we can ask finer questions: `gold.revenue_by_region.revenue_usd` derives from `silver.orders_clean.amount` × `silver.fx_rates.rate` joined on `order_date`. If revenue looks wrong for one region, lineage tells us whether to suspect the FX rate table, the region mapping, or the source orders — turning a debugging session from days into hours.

**OpenLineage** operationalizes this: producers emit lineage events (run, job, inputs, outputs, column-level facets) to a backend like Marquez or DataHub whenever a Spark/dbt/Airflow job executes. The key design choice is *where* lineage is captured: at the orchestration layer (Airflow knows task dependencies but not column transforms), at the compute layer (Spark's analyzer sees the logical plan including column provenance), or via static code analysis (dbt parses `ref()` and SQL). Production systems typically combine all three.

## 12. Governance Mechanics: RACI and Decision Rights

Stewardship roles fail without explicit decision rights. A practical RACI for a dataset:

| Activity | Data Owner | Data Steward | Data Custodian | Consumer |
|---|---|---|---|---|
| Define quality standards | **A** | R | C | C |
| Approve schema changes | **A** | R | C | I |
| Monitor quality alerts | I | **A** | R | I |
| Resolve data issues | C | **A** | R | C |
| Access/PII decisions | **A** | R | C | I |
| Document definitions | I | **A** | C | C |

(A = accountable, R = responsible, C = consulted, I = informed.) Without this matrix, "the data is wrong" emails go to everyone and get fixed by no one.

Governance also has a **maturity gradient** worth stating plainly: most organizations are at level 1–2 (documented policies, some tooling) and should not attempt level-3 strategic governance (automated lineage everywhere, enterprise catalogs, formal data mesh) before the basics work. A catalog nobody updates is worse than no catalog — it actively misleads.

## 13. Compliance Drivers

Regulation increasingly *mandates* the mechanics described above:

- **GDPR Article 17 (right to erasure)**: honoring a deletion request requires knowing every table, model training set, and backup where the person's data landed — lineage is the technical prerequisite. Organizations without lineage typically answer deletion requests by nuking entire datasets or failing to comply.
- **SOX / financial reporting**: data lineage and controls over financial data pipelines are audit requirements; lineage documentation is evidence.
- **Model risk management (SR 11-7 and equivalents)**: banks must document model development data, including its quality and lineage.
- **Data residency**: knowing where data physically resides requires catalog metadata about storage locations.

## 14. Exercises

1. **Dimension diagnosis**: A churn model trains on a `subscriptions` table. List three *different* quality failures that would each degrade the model, mapped to specific quality dimensions, and the check that would catch each.
2. **Threshold design**: For the `orders` table above, propose specific numeric bounds for the row-count check given a business doing ~5,000 orders/day with ±30% day-of-week variation, and explain your reasoning.
3. **Lineage impact analysis**: Given the lineage graph in §11, a bug in `silver.fx_rates` is discovered for March. List every downstream artifact that must be invalidated, and describe the remediation sequence.
4. **Contract authoring**: Write a short data contract (YAML or prose) for the `orders` table covering schema, freshness SLA, quality thresholds, owner, and deprecation policy.
5. **RACI critique**: Find a real or hypothetical conflict that arises under the RACI in §12 (e.g., owner and steward disagree on a quality threshold) and propose a resolution mechanism.

## 15. Further Reading

- DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge* — the reference framework for data management disciplines.
- OpenLineage specification and Marquez documentation — for implementing lineage capture.
- Great Expectations and dbt docs — for practical quality-as-code implementations.
- "Data Quality: The Accuracy Dimension" (Wang & Strong, 1996) — the foundational academic framework underlying the dimension tables above.
- EDMC DCAM documentation — for maturity assessment.

## 16. Profiling: The First Pass Over Any Dataset

Before writing quality rules, you must know what "normal" looks like. Profiling produces the statistical baseline against which rules and monitors are calibrated. A minimal profiling pass over a table:

```python
profile = {
    "rows": len(df),
    "columns": {},
}
for col in df.columns:
    s = df[col]
    profile["columns"][col] = {
        "dtype": str(s.dtype),
        "null_rate": s.isna().mean(),
        "n_unique": s.nunique(),
        "cardinality_ratio": s.nunique() / len(df),  # ~1.0 → likely an ID
        "min": s.min() if numeric else None,
        "max": s.max() if numeric else None,
        "top_values": s.value_counts().head(5).to_dict(),
    }
```

Three profiling signals deserve special attention:

- **Cardinality ratio ≈ 1**: the column is effectively unique per row — it's an identifier, not a feature or dimension. IDs leak into joins accidentally and should be excluded from quality rules about distributions.
- **Null rate = 0 on a field that should have nulls**: suspicious in the other direction — e.g., a `cancellation_reason` column that is never null means free-text reasons were probably replaced with a placeholder like `"N/A"` during ingestion. Placeholder values are a distinct quality defect: syntactically valid, semantically wrong.
- **Top-values concentration**: if one value is >95% of a categorical column, either the column is nearly constant (low signal) or values are being mis-bucketed upstream (e.g., all errors mapped to `"OTHER"`).

## 17. Distribution Drift and Schema Drift Monitoring

Quality monitoring has two distinct drift types, often conflated:

**Schema drift** is structural: a column changes type (`amount` from `DECIMAL` to `STRING`), a column is renamed or dropped, a new enum value appears (`status='pending_review'` added upstream). Schema registries (Confluent Schema Registry for Kafka, Glue Data Catalog, dbt's schema YAML) catch this at contract boundaries; lightweight monitors diff `information_schema` nightly.

**Distribution drift** is statistical: same schema, different data. Detected by comparing a recent window's statistics against a reference window:

- **PSI (Population Stability Index)**: `Σ (pct_recent − pct_reference) · ln(pct_recent / pct_reference)` over histogram bins. PSI < 0.1 is typically "no significant shift," 0.1–0.25 "moderate," > 0.25 "investigate." PSI is the workhorse metric in fraud and credit risk monitoring.
- **KS test**: non-parametric test of whether two samples come from the same distribution; useful for numeric columns.
- **Sequential/online methods**: ADWIN and Page-Hinkley tests detect drift *during* a stream rather than at batch boundaries — important when bad data arrives continuously.

A monitoring program pairs these with the freshness and volume checks from §2.3: a table can pass every distribution check while being three days stale, and a perfectly fresh table can be feeding shifted distributions. All four signal classes (freshness, volume, schema, distribution) need independent coverage.

## 18. Retention, Lineage, and the Right to Be Forgotten

GDPR erasure is the hardest governance problem because data replicates: the same customer record exists in the warehouse, the CRM backup, the ML training set, the analytics export, and possibly a model's learned parameters. A realistic erasure workflow:

1. **Discover**: query lineage for every asset containing the subject's identifier (email, user ID). Column-level lineage matters — a `user_id` may flow through five transformations before reaching a gold table.
2. **Delete from systems of record**: CRM, warehouse tables, object storage exports.
3. **Handle derived data**: training datasets must be rebuilt or rows excised; aggregate tables that cannot be un-aggregated may need suppression or documented justification.
4. **Handle backups**: backups typically expire on rotation (e.g., 30-day retention) — document that erasure propagates on schedule rather than rewriting backups.
5. **Audit**: log the request, the lineage query, the affected assets, and completion timestamps — this log is itself a compliance artifact.

Organizations without lineage face an ugly choice at step 1: over-delete (destroy datasets that don't actually contain the subject) or under-delete (miss a downstream copy and fail the audit). This single workflow is the strongest business case for investing in lineage tooling.

## 19. Data Product Thinking

An emerging governance pattern treats datasets as **data products**: curated, owned, documented, SLO-backed assets offered to internal consumers like a product team serves external customers. A data product has: a named owner, a defined schema and semantics, quality SLAs, a support channel, versioned releases, and a deprecation policy. This reframes governance from "police enforcing rules" to "producers accountable for their assets" — which scales better in large organizations where a central data team cannot personally steward thousands of tables.

The through-line of this chapter is that quality, governance, and lineage are not bureaucratic overhead — they are the mechanisms that make data *usable at scale*. A single analyst can tolerate messy data through personal knowledge; an organization of hundreds cannot. Every investment described here — profiling baselines, declarative quality rules, lineage capture, ownership assignment, catalog documentation — converts implicit knowledge into explicit, enforceable, auditable infrastructure. The organizations that treat data as a managed asset rather than a byproduct consistently outperform those that do not, and the difference compounds over time.
