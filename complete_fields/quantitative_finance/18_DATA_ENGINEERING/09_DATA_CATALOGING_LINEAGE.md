---
title: "09 — Data Cataloging and Lineage"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/09_DATA_CATALOGING_LINEAGE.md
document_type: document
last_reviewed: 2026-11-30
in_finance: "DataHub for market data catalog, feature store metadata, ML model lineage."
---
# 09 — Data Cataloging and Lineage

## 9.1 The data discovery problem

In large organizations, data is scattered across hundreds of databases, data lakes, and pipelines. Without a catalog, analysts spend 60-80% of their time finding and understanding data — not analyzing it. A **data catalog** provides a centralized index of datasets, their schemas, ownership, quality, and usage.

## 9.2 Data catalog features

### 9.2.1 Metadata management

- **Technical metadata:** schema, data types, partitioning, storage location, size, freshness.
- **Business metadata:** descriptions, tags, glossary terms, owners, certifications.
- **Operational metadata:** access patterns, query history, usage statistics.

### 9.2.2 Search and discovery

- **Full-text search:** find datasets by name, description, tags.
- **Faceted search:** filter by domain, owner, data type, certification.
- **Recommendations:** suggest related datasets based on usage.

### 9.2.3 Data lineage

- **Upstream lineage:** where does this dataset come from?
- **Downstream lineage:** what depends on this dataset?
- **Impact analysis:** if I change this dataset, what breaks?

### 9.2.4 Data quality and governance

- **Quality scores:** data quality metrics per dataset.
- **Certifications:** "gold" datasets certified by data stewards.
- **Access control:** who can access what data?
- **Compliance:** PII detection, GDPR/CCPA tags.

## 9.3 Data catalog tools

### 9.3.1 DataHub (LinkedIn)

Open-source metadata platform:

- **Metadata model:** schema, lineage, ownership, tags, glossary.
- **Ingestion:** connectors for Kafka, Spark, Airflow, dbt, Snowflake, BigQuery.
- **Lineage:** automatic lineage from query logs and pipeline metadata.
- **UI:** search, browse, lineage visualization.

**In finance:** DataHub for market data catalog, feature store metadata, ML model lineage.

### 9.3.2 OpenMetadata

Open-source metadata platform:

- **Metadata model:** similar to DataHub.
- **Ingestion:** connectors for databases, pipelines, BI tools.
- **Data quality:** integrated quality checks.
- **Collaboration:** comments, tasks, certifications.

### 9.3.3 Apache Atlas

Hadoop-centric metadata governance:

- **Type system:** extensible metadata model.
- **Lineage:** Hadoop ecosystem integration.
- **Classification:** data classification and tagging.
- **Search:** indexed metadata search.

### 9.3.4 Commercial catalogs

- **Alation:** enterprise data catalog — strong governance.
- **Collibra:** data governance platform — compliance focus.
- **Informatica CDGC:** data governance and catalog.
- **Purview (Microsoft):** Azure-native data catalog.

## 9.4 Data lineage

### 9.4.1 Lineage types

- **Table-level lineage:** dataset A → dataset B (which tables feed which).
- **Column-level lineage:** column A.x → column B.y (which columns map to which).
- **Job-level lineage:** which jobs transform which datasets.

### 9.4.2 Lineage collection methods

- **Query log parsing:** parse SQL queries to extract table/column dependencies.
- **Pipeline metadata:** orchestrators (Airflow, Dagster) emit lineage events.
- **Static analysis:** analyze code (dbt models, Spark jobs) for dependencies.
- **Manual annotation:** data stewards document lineage manually.

### 9.4.3 Lineage in finance

- **Market data lineage:** raw exchange feed → normalized → features → models → reports.
- **Model lineage:** training data → model → predictions → decisions → P&L.
- **Regulatory lineage:** data sources → transformations → reports → regulators.

## 9.5 Data catalog best practices

1. **Start with high-value datasets:** catalog the datasets analysts use most.
2. **Automate metadata ingestion:** connect to databases, pipelines, query engines.
3. **Enrich with business metadata:** descriptions, tags, owners, glossary terms.
4. **Integrate with workflows:** catalog should be part of daily work, not a separate tool.
5. **Measure adoption:** track catalog usage, search success rate, time-to-find.
6. **Govern access:** control who can see/certify datasets.

## 9.6 References

- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly.
- DataHub documentation: https://datahubproject.io/docs
- OpenMetadata documentation: https://docs.open-metadata.org
- Apache Atlas documentation: https://atlas.apache.org
- Alation: https://www.alation.com
- Collibra: https://www.collibra.com
