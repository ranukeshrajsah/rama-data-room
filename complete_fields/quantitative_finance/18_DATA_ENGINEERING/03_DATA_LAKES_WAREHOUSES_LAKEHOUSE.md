---
title: "03 — Data Lakes, Warehouses, and the Lakehouse Architecture"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/03_DATA_LAKES_WAREHOUSES_LAKEHOUSE.md
document_type: document
last_reviewed: 2026-11-30
characteristics: "schema-on-write, ACID transactions, optimized for SQL queries, high data quality, limited flexibility for raw/unstructured data."
---
# 03 — Data Lakes, Warehouses, and the Lakehouse Architecture

## 3.1 Data lake vs. data warehouse

### 3.1.1 Data warehouse

A **data warehouse** is a structured, curated repository optimized for analytics — data is cleaned, transformed, and organized into schemas (star/snowflake schemas) before loading. Examples: Snowflake, BigQuery, Redshift, Databricks SQL.

**Characteristics:** schema-on-write, ACID transactions, optimized for SQL queries, high data quality, limited flexibility for raw/unstructured data.

### 3.1.2 Data lake

A **data lake** stores raw data in its native format — files (Parquet, CSV, JSON) on object storage (S3, GCS, Azure Blob). No schema enforcement until read time (schema-on-read).

**Characteristics:** schema-on-read, low-cost storage, handles structured/unstructured/semi-structured, flexible but requires strong governance to avoid becoming a "data swamp."

### 3.1.3 The lakehouse

The **lakehouse** combines the best of both: data lake storage (cheap, flexible) with data warehouse capabilities (ACID transactions, schema enforcement, performance). Enabled by **table formats** (Delta Lake, Iceberg, Hudi) that add transaction logs, schema evolution, and time travel to files on object storage.

## 3.2 Table formats

### 3.2.1 Delta Lake

Delta Lake (Databricks) adds a **transaction log** (`_delta_log/`) to Parquet files:

- **ACID transactions:** concurrent reads/writes with isolation.
- **Time travel:** query historical versions of the table.
- **Schema evolution:** add/drop columns without rewriting data.
- **Z-ordering:** multi-dimensional clustering for faster queries.
- **VACUUM:** automatic file compaction.

**In finance:** Delta Lake for market data lakes, feature stores, ML training data.

### 3.2.2 Apache Iceberg

Iceberg (Netflix, now Apache) is an open table format:

- **Hidden partitioning:** partition values are stored in metadata — queries don't need to know partition scheme.
- **Schema evolution:** full schema history, column-level evolution.
- **Snapshot isolation:** consistent reads without locking.
- **File compaction:** automatic optimization.
- **Ecosystem:** Spark, Flink, Trino, DuckDB, PyIceberg — broad support.

**Advantages over Delta:** open standard, no vendor lock-in, better hidden partitioning.

### 3.2.3 Apache Hudi

Hudi (Uber) focuses on incremental processing:

- **Copy-on-write (COW):** update by rewriting files — good for read-heavy.
- **Merge-on-read (MOR):** update by writing delta logs — good for write-heavy.
- **Incremental queries:** only read changed data — efficient for streaming.
- **Upserts/deletes:** efficient record-level updates.

**In finance:** Hudi for real-time market data ingestion with frequent updates.

### 3.2.4 Comparison

| Feature | Delta Lake | Iceberg | Hudi |
|---|---|---|---|
| Transaction log | Yes | Yes | Yes |
| Time travel | Yes | Yes | Yes |
| Schema evolution | Yes | Yes | Yes |
| Hidden partitioning | Partial | Yes | Yes |
| Incremental processing | Yes | Yes | Yes (best) |
| Open source | Yes (Databricks) | Yes (Apache) | Yes (Apache) |
| Ecosystem | Databricks-centric | Broad | Broad |

## 3.3 Medallion architecture

The **medallion architecture** organizes data into layers:

- **Bronze:** raw data as ingested — minimal transformation, append-only.
- **Silver:** cleaned, validated, conformed data — deduplication, standardization, business rules.
- **Gold:** aggregated, business-ready data — KPIs, features, reports.

**In finance:**
- Bronze: raw tick data, exchange feeds, news feeds.
- Silver: normalized trades, cleaned prices, validated corporate actions.
- Gold: end-of-day prices, feature vectors, risk reports, backtest results.

## 3.4 Data lakehouse query engines

- **Spark SQL:** the most common — runs on Databricks, EMR, Databricks Runtime.
- **Trino/Presto:** distributed SQL engine — federated queries across sources.
- **DuckDB:** embedded SQL — reads Parquet/Iceberg directly, excellent for local analysis.
- **dbt:** transformation layer — SQL-based, version-controlled, tested.

## 3.5 Cloud data warehouses

### 3.5.1 Snowflake

- **Separation of storage and compute:** scale independently.
- **Multi-cluster:** separate compute for different workloads.
- **Time travel:** query historical data.
- **Data sharing:** share tables across accounts.

### 3.5.2 BigQuery

- **Serverless:** no infrastructure management.
- **Columnar storage:** optimized for analytics.
- **ML integration:** BigQuery ML for in-database ML.
- **Pricing:** on-demand or reserved slots.

### 3.5.3 Databricks

- **Spark-based:** unified analytics and AI platform.
- **Delta Lake:** native table format.
- **MLflow:** experiment tracking, model registry.
- **Unity Catalog:** governance, access control, lineage.

### 3.5.4 Redshift

- **AWS-native:** integrates with S3, Glue, Athena.
- **Columnar storage:** optimized for analytics.
- **Redshift Spectrum:** query S3 data directly.

## 3.6 Lakehouse vs. warehouse: when to use

- **Data lakehouse:** when you need flexibility, raw data preservation, ML/AI workloads, cost-effective storage, and open formats.
- **Data warehouse:** when you need ACID transactions, strict governance, SQL-first analytics, and enterprise features.
- **Hybrid:** many organizations use both — lakehouse for raw/ML, warehouse for curated analytics.

## 3.7 References

- Armbrust, M. et al. (2021). *Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics*. CIDR.
- Apache Iceberg documentation: https://iceberg.apache.org
- Delta Lake documentation: https://delta.io
- Apache Hudi documentation: https://hudi.apache.org
- Snowflake documentation: https://docs.snowflake.com
- BigQuery documentation: https://cloud.google.com/bigquery/docs
- Databricks documentation: https://docs.databricks.com
- Redshift documentation: https://docs.aws.amazon.com/redshift
