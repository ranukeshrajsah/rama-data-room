---
title: "18 — Data Observability"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/18_DATA_OBSERVABILITY.md
document_type: document
last_reviewed: 2026-11-30
---
# 18 — Data Observability

## 18.1 What is data observability?

**Data observability** is the practice of monitoring, understanding, and troubleshooting data systems — analogous to observability in software systems but for data. It answers: "Is the data fresh, complete, accurate, and consistent?" and "When something breaks, why did it break?"

**Data observability pillars:**
- **Freshness:** how recent is the data?
- **Volume:** are we getting the expected amount of data?
- **Distribution:** do the data distributions look normal?
- **Schema:** has the schema changed unexpectedly?
- **Lineage:** can we trace data from source to destination?
- **Quality:** does the data meet quality expectations?

## 18.2 Data observability vs. monitoring

**Monitoring** tracks known metrics — alerts when thresholds are breached. **Observability** provides the ability to ask arbitrary questions about the system — debug unknown issues.

**In data systems:**
- **Monitoring:** "Is the pipeline running?" "Is data fresh?"
- **Observability:** "Why did data quality drop yesterday?" "Which upstream change caused this anomaly?"

## 18.3 Data observability tools

### 18.3.1 Monte Carlo

ML-based data observability platform:

- **Automatic anomaly detection:** learns normal patterns, detects deviations.
- **Freshness monitoring:** alerts on stale data.
- **Volume monitoring:** detects unexpected drops/spikes.
- **Schema monitoring:** detects schema changes.
- **Lineage:** tracks data dependencies.

### 18.3.2 Bigeye

Data observability platform:

- **Automated checks:** schema, freshness, volume, anomaly detection.
- **Custom checks:** SQL-based custom validation.
- **Dashboards:** data health overview.
- **Integration:** Airflow, dbt, Snowflake, BigQuery.

### 18.3.3 Anomalo

Data quality platform:

- **AI-powered anomaly detection:** detects unusual patterns.
- **Automated checks:** no manual rule-writing needed.
- **Integration:** Snowflake, BigQuery, Redshift, Databricks.

### 18.3.4 Soda

Data quality platform:

- **YAML-based checks:** schema, freshness, volume, anomaly detection.
- **SQL-based:** checks are SQL queries.
- **Integration:** Airflow, dbt, Spark.

## 18.4 Data observability metrics

### 18.4.1 Freshness

- **Time since last update:** `NOW() - MAX(timestamp)`.
- **SLA compliance:** % of time data is fresh within SLA.
- **Lag:** time between event and processing.

### 18.4.2 Volume

- **Record count:** rows per day/hour — detect drops/spikes.
- **Byte size:** data size — detect unexpected changes.
- **Null rate:** % of null values — detect data quality issues.

### 18.4.3 Distribution

- **Statistical moments:** mean, std, min, max, quantiles.
- **Distribution shape:** histogram, skewness, kurtosis.
- **Drift detection:** compare current distribution to baseline.

### 18.4.4 Schema

- **Schema changes:** new columns, dropped columns, type changes.
- **Schema drift:** gradual changes over time.
- **Breaking changes:** changes that break consumers.

## 18.5 Data observability in practice

### 18.5.1 Setting up observability

1. **Identify critical datasets:** which datasets are most important?
2. **Define SLAs:** freshness, volume, quality expectations.
3. **Set up monitoring:** automated checks for SLAs.
4. **Configure alerts:** alert on SLA breaches, anomalies.
5. **Build dashboards:** visualize data health.
6. **Document runbooks:** what to do when alerts fire.

### 18.5.2 Debugging with observability

When data breaks:

1. **Check freshness:** is data stale?
2. **Check volume:** did we get expected amount?
3. **Check schema:** did schema change?
4. **Check lineage:** which upstream change caused this?
5. **Check quality:** which quality check failed?
6. **Root cause analysis:** trace back to source.

## 18.6 Data observability in finance

- **Market data:** monitor feed freshness, volume, price anomalies.
- **Trading data:** monitor order flow, fill rates, position accuracy.
- **Risk data:** monitor exposure calculations, VaR updates.
- **Regulatory data:** monitor report generation, submission timing.

## 18.7 References

- Monte Carlo documentation: https://docs.montecarlodata.com
- Bigeye documentation: https://docs.bigeye.co
- Anomalo documentation: https://docs.anomalo.com
- Soda documentation: https://docs.soda.io
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly.
