---
title: "01 — Data Pipeline Architectures: ETL, ELT, and Modern Data Engineering"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/01_DATA_PIPELINE_ARCHITECTURES.md
document_type: document
last_reviewed: 2026-11-30
in_finance: "market data is often ELT (raw tick data → warehouse → transform to bars, features), while real-time risk calculations use ETL (transform → load to low-latency store)."
---
# 01 — Data Pipeline Architectures: ETL, ELT, and Modern Data Engineering

## 1.1 The data pipeline problem

A **data pipeline** moves data from source systems to analytical or operational destinations, transforming it along the way. In quantitative finance, pipelines handle: market data ingestion (tick data, quotes, trades), reference data (instruments, calendars, symbology), corporate actions, economic indicators, news/sentiment feeds, and internal data (trades, positions, risk reports). The engineering challenge is doing this reliably, at scale, with low latency, and with strong data quality guarantees.

The canonical pipeline stages:

```
Source → Extract → Transform → Load → Store → Serve/Analyze
```

Each stage has failure modes, latency requirements, and consistency guarantees that must be engineered explicitly.

## 1.2 ETL vs. ELT

### 1.2.1 ETL (Extract-Transform-Load)

The traditional architecture: extract raw data, transform it in a separate processing layer (often an ETL tool like Informatica, Talend, or custom code), then load the cleaned, structured data into the target warehouse.

**Advantages:**
- Transformation happens before loading — the warehouse only sees clean data.
- Legacy warehouses with limited compute can still benefit from heavy transformation.
- Data quality checks can reject bad data before it enters the warehouse.

**Disadvantages:**
- The transformation layer is a bottleneck — can't leverage the warehouse's compute.
- Schema changes require re-running the entire pipeline.
- Less flexible for exploratory analysis — you can't query raw data in the warehouse.

### 1.2.2 ELT (Extract-Load-Transform)

The modern architecture: extract raw data, load it into the warehouse/lake **as-is**, then transform it using the warehouse's compute (SQL, dbt, Spark). Enabled by cheap, scalable compute in cloud warehouses.

**Advantages:**
- Leverage the warehouse's parallel compute for transformation — much faster.
- Raw data is preserved — you can re-transform without re-extracting.
- Schema-on-read flexibility — explore data before committing to a schema.
- Simpler pipeline — no separate transformation layer.

**Disadvantages:**
- Bad data enters the warehouse — requires strong data quality checks post-load.
- Storage costs for raw + transformed data.
- Requires a warehouse that can handle raw, messy data efficiently.

### 1.2.3 ELT+ and hybrid architectures

**ELT+** adds a lightweight pre-processing step before loading — e.g., deduplication, basic validation, partitioning — while keeping heavy transformation in the warehouse. **Hybrid** pipelines use ELT for analytical workloads and ETL for operational/real-time workloads where latency matters.

**In finance:** market data is often ELT (raw tick data → warehouse → transform to bars, features), while real-time risk calculations use ETL (transform → load to low-latency store).

## 1.3 Batch vs. streaming pipelines

### 1.3.1 Batch pipelines

Process data in discrete batches — hourly, daily, or on-demand. The simplest and most common architecture:

```
Scheduled job → Extract batch → Transform → Load → Validate
```

**Tools:** Airflow, Dagster, Prefect (orchestrators), Spark, dbt (transformation), BigQuery/Snowflake (warehouse).

**Characteristics:** high throughput, eventual consistency, simple failure recovery (re-run the batch), tolerates minutes-to-hours of latency.

**In finance:** end-of-day risk reports, daily P&L, historical backtests, regulatory reports (VaR, stress tests), model calibration.

### 1.3.2 Streaming pipelines

Process data continuously as it arrives — sub-second to seconds latency:

```
Event source → Stream processor → Sink (real-time store)
```

**Tools:** Kafka (message broker), Flink (stream processing), Spark Streaming (micro-batch), kdb+ tick (finance-specific).

**Characteristics:** low latency, continuous processing, complex state management, harder failure recovery (need exactly-once semantics or idempotency).

**In finance:** real-time risk monitoring, algo trading signals, market data distribution, real-time dashboards, intraday limit monitoring.

### 1.3.3 Lambda and Kappa architectures

- **Lambda:** maintain two parallel pipelines — a batch pipeline for accuracy and a streaming pipeline for low latency — reconciled by a serving layer. Complex but handles both batch and streaming needs.
- **Kappa:** streaming-only architecture — all data is processed as a stream, including historical replays. Simpler conceptually but requires a streaming platform that handles both real-time and batch workloads.

**In finance:** most firms use a hybrid — streaming for real-time, batch for end-of-day reconciliation and historical analysis.

## 1.4 Pipeline orchestration

### 1.4.1 Orchestration requirements

A pipeline orchestrator must handle: (i) task dependencies (DAG execution); (ii) scheduling (cron, event-driven); (iii) retry logic (transient failures); (iv) monitoring and alerting; (v) backfills (reprocessing historical data); (vi) resource management (compute allocation).

### 1.4.2 Major orchestrators

- **Apache Airflow:** the industry standard — Python-based, DAGs as code, rich ecosystem. Steep learning curve, can be brittle at scale.
- **Prefect:** modern Python-native orchestrator — dynamic workflows, better UX, hybrid execution (local + cloud).
- **Dagster:** data-aware orchestrator — understands data assets, lineage, and quality; asset-based programming model.
- **Luigi:** Spotify's orchestrator — simpler than Airflow, good for batch pipelines.
- **Argo Workflows / Tekton:** Kubernetes-native — good for containerized pipelines.

### 1.4.3 Orchestration patterns

- **DAG:** tasks with explicit dependencies — the standard.
- **Event-driven:** tasks triggered by events (file arrival, API call) — good for streaming ingestion.
- **Sensor-based:** wait for external conditions (data availability, upstream completion) — Airflow sensors.

## 1.5 Data quality in pipelines

### 1.5.1 Quality dimensions

- **Completeness:** are all expected records present? (missing trades, gaps in time series)
- **Accuracy:** are values correct? (bad ticks, incorrect prices)
- **Consistency:** do values agree across sources? (price discrepancies, corporate action mismatches)
- **Timeliness:** is data fresh enough? (stale prices, delayed feeds)
- **Validity:** do values conform to schemas? (wrong types, out-of-range values)
- **Uniqueness:** are there duplicates? (double-counted trades, repeated events)

### 1.5.2 Quality checks in pipelines

- **Schema validation:** check column names, types, nullability — `pandera`, `Great Expectations`, dbt tests.
- **Statistical checks:** mean, std, min, max, quantiles — detect anomalies.
- **Referential integrity:** foreign key constraints — instrument IDs exist, dates are valid.
- **Business rules:** prices positive, volumes non-negative, dates within range.
- **Cross-source reconciliation:** compare against independent sources (exchange vs. vendor).

### 1.5.3 Quality gates

Insert quality checks at pipeline boundaries: (i) after extraction (raw data validation); (ii) after transformation (business rule checks); (iii) before serving (final sanity checks). Fail the pipeline if quality gates fail — better to have no data than bad data.

## 1.6 Pipeline monitoring and observability

- **Metrics:** throughput (records/sec), latency (time from source to sink), error rates, data freshness.
- **Logging:** structured logs for every pipeline run — task start/end, record counts, errors.
- **Alerting:** PagerDuty/Slack alerts for failures, SLA breaches, data quality issues.
- **Lineage:** track data from source to destination — DataHub, OpenMetadata (file 11).
- **Data observability:** statistical monitoring of data quality over time — Monte Carlo, Bigeye, Anomalo.

## 1.7 Worked example: market data pipeline

**Requirement:** ingest tick data from 3 exchanges, normalize to a common schema, store in a time-series database, and serve real-time prices to trading algorithms.

**Architecture:**
1. **Ingestion:** Kafka consumers read from exchange feeds — one topic per exchange.
2. **Normalization:** Flink job normalizes timestamps, symbology, and units — outputs to a normalized Kafka topic.
3. **Storage:** kdb+ tick database stores tick data — optimized for time-series queries.
4. **Serving:** real-time API serves latest prices — sub-millisecond latency.
5. **Batch reconciliation:** daily batch job compares kdb+ data against exchange official records — flags discrepancies.

**Quality checks:** schema validation on ingestion, price range checks (reject prices > 10x previous), timestamp ordering checks, volume sanity checks.

**Monitoring:** throughput metrics per exchange, latency from exchange timestamp to serving, error rates, data freshness alerts.

## 1.8 References

- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly. — the canonical data systems text.
- Armbrust, M. et al. (2021). *Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics*. CIDR.
- Inmon, W. H. (2005). *Building the Data Warehouse*, 4th ed. Wiley.
- Kimball, R. & Ross, M. (2013). *The Data Warehouse Toolkit*, 3rd ed. Wiley.
- Apache Airflow documentation: https://airflow.apache.org
- Prefect documentation: https://www.prefect.io
- Dagster documentation: https://dagster.io
- Apache Kafka documentation: https://kafka.apache.org
- Apache Flink documentation: https://flink.apache.org
