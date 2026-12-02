---
id: dsci-07-pipelines
title: "Data Pipelines: ETL, ELT, and Orchestration"
domain: data-science
subdomain: data-engineering
description: "Building data pipelines: ETL vs ELT architectures, batch vs streaming pipelines, orchestration tools (Airflow, Prefect, Dagster), workflow scheduling, dependency management, data quality checks, monitoring, and testing. Covers the movement of data from source to analytics-ready datasets."
abstract: "This treatise covers data pipelines—the automated workflows that move and transform data from sources to destinations. It contrasts ETL (extract-transform-load, transform before loading) with ELT (extract-load-transform, transform in the warehouse/lake) and explains when each fits. It covers pipeline types: batch (scheduled, high-volume), streaming (real-time, low-latency), and lambda/kappa architectures. It develops orchestration tools: Apache Airflow (DAGs, operators, schedulers), Prefect (dynamic workflows, Python-native), Dagster (asset-centric, data-aware). It addresses dependency management, retries, idempotency, data quality checks (Great Expectations, dbt tests), monitoring (data freshness, volume, schema), and pipeline testing strategies."
keywords: [data pipeline, ETL, ELT, Airflow, Prefect, Dagster, orchestration, scheduling, data quality]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Apache Airflow documentation; Prefect documentation; Dagster documentation"
  - "Inmon ETL methodology; modern ELT/dbt practices"
  - "Kleppmann — Designing Data-Intensive Applications, Ch. on stream processing"
evidence_class: widely_accepted_practice
related: [dsci-02-collection, dsci-10-quality-governance, dsci-09-big-data]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/07_pipelines.md
document_type: document
last_reviewed: 2026-11-25
---

# Data Pipelines: ETL, ELT, and Orchestration

## 1. What Is a Data Pipeline

A data pipeline automates the movement and transformation of data from sources to destinations where it's consumed (analytics, ML, reports). Pipelines handle extraction, transformation, validation, loading, and monitoring—replacing manual, error-prone processes with reliable, repeatable workflows.

## 2. ETL vs ELT

### 2.1 ETL (Extract-Transform-Load)

Transform data **before** loading into target:

```
Source → Extract → Transform → Load → Warehouse
```

- **Pros**: clean data in target; less storage in target; works with limited target compute.
- **Cons**: transformation logic in pipeline tools; harder to iterate on transforms; schema changes require pipeline changes.

Traditional: Informatica, Talend, SSIS, custom scripts.

### 2.2 ELT (Extract-Load-Transform)

Load raw data first, transform **in** the target:

```
Source → Extract → Load → Transform → Analytics-ready
```

- **Pros**: leverage warehouse/lake compute; flexible schema-on-read; iterate on transforms without re-extraction; raw data preserved.
- **Cons**: raw data storage costs; transformation compute in warehouse; governance needed.

Modern: Fivetran/Airbyte (extract/load) + dbt (transform); Snowflake/BigQuery/Databricks.

### 2.3 When to Choose

- **ELT**: modern cloud warehouses/lakes; flexible schemas; iterative analytics; preferred default today.
- **ETL**: legacy systems, strict data quality requirements before load, limited target compute, or regulatory constraints.

## 3. Pipeline Types

### 3.1 Batch Pipelines

Scheduled jobs processing data in bulk (hourly, daily, weekly). Examples: nightly sales aggregation, daily ML feature computation. Tools: Airflow, cron + scripts, Spark jobs.

### 3.2 Streaming Pipelines

Process events in real-time or near-real-time. Examples: fraud detection, live dashboards, IoT ingestion. Tools: Kafka + Kafka Streams/Flink, Kinesis + Lambda, Spark Streaming.

### 3.3 Lambda and Kappa Architectures

- **Lambda**: batch layer (accurate, slow) + speed layer (approximate, fast); complex to maintain.
- **Kappa**: treat everything as streaming; replay from log for batch; simpler but requires stream-native tools.

## 4. Orchestration Tools

### 4.1 Apache Airflow

Most widely used; DAG-based.

```python
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def extract():
    # fetch data
    pass

def transform():
    # clean, reshape
    pass

def load():
    # write to warehouse
    pass

with DAG('daily_pipeline', start_date=datetime(2024,1,1), schedule='@daily') as dag:
    t1 = PythonOperator(task_id='extract', python_callable=extract)
    t2 = PythonOperator(task_id='transform', python_callable=transform)
    t3 = PythonOperator(task_id='load', python_callable=load)
    t1 >> t2 >> t3
```

Features: DAGs (directed acyclic graphs), operators, sensors (wait for conditions), backfills, retries, SLA monitoring, rich UI.

### 4.2 Prefect

Python-native; dynamic workflows.

```python
from prefect import flow, task

@task
def extract():
    return fetch_data()

@task
def transform(data):
    return clean(data)

@flow
def pipeline():
    data = extract()
    return transform(data)
```

Features: dynamic task generation, retries, caching, deployment to workers, modern UI.

### 4.3 Dagster

Asset-centric; data-aware orchestration.

```python
from dagster import asset, materialize

@asset
def raw_orders():
    return load_raw()

@asset
def clean_orders(raw_orders):
    return clean(raw_orders)
```

Features: assets (datasets) vs ops, lineage tracking, type checking, declarative scheduling.

## 5. Pipeline Design Principles

### 5.1 Idempotency

Running a pipeline twice produces the same result. Achieved via upserts, partition overwrites, deduplication keys.

### 5.2 Dependency Management

Tasks depend on upstream completion; orchestrator handles ordering, retries, and failure propagation.

### 5.3 Retries and Error Handling

- **Retries**: exponential backoff for transient failures.
- **Dead letter queues**: route failed records for inspection.
- **Alerting**: notify on failure; don't silently fail.

### 5.4 Data Quality Checks

- **Great Expectations**: declarative expectations (`expect_column_values_to_not_be_null`).
- **dbt tests**: `unique`, `not_null`, `relationships`, custom tests.
- **Soda**: data quality monitoring.
- **Deequ** (Spark): data quality for big data.

### 5.5 Monitoring

- **Freshness**: is data up to date?
- **Volume**: row counts within expected range?
- **Schema**: did columns/types change?
- **Distribution**: did values drift unexpectedly?
- **Tools**: Monte Carlo, Bigeye, Anomalo, Great Expectations Cloud.

## 6. Testing Pipelines

- **Unit tests**: test transformation logic in isolation.
- **Integration tests**: test end-to-end on sample data.
- **Data tests**: validate output quality (expectations).
- **Regression tests**: compare output to baseline.

## 7. Practical Example: ELT with dbt

```sql
-- models/staging/stg_orders.sql
with source as (
  select * from {{ source('raw', 'orders') }}
),
cleaned as (
  select
    order_id,
    customer_id,
    order_date::date as order_date,
    amount::numeric as amount,
    status
  from source
  where status != 'cancelled'
)
select * from cleaned
```

```yaml
# dbt_project.yml + sources.yml + tests
models:
  - name: stg_orders
    tests:
      - unique:
          column_name: order_id
      - not_null:
          column_name: order_date
```

dbt compiles to SQL run by the warehouse; tests validate quality; docs auto-generated.

## 8. Summary

Data pipelines automate data movement and transformation. ELT has largely replaced ETL for cloud analytics; orchestrators (Airflow, Prefect, Dagster) manage dependencies, retries, and scheduling. Good pipelines are idempotent, tested, monitored, and observable. Data quality checks (Great Expectations, dbt tests) catch issues early. The pipeline is where raw data becomes trustworthy analytics-ready data—invest in reliability and observability.

## Part II — Pipelines in Depth

### 9. ETL vs ELT: The Deeper Trade-off

The Section 2 summary compresses a real architectural decision:

| Dimension | ETL | ELT |
|---|---|---|
| Transform location | Pipeline tool (Informatica, custom code) | Warehouse/lake (dbt, Spark SQL) |
| Raw data preserved | No (only transformed) | Yes (raw lands first) |
| Schema flexibility | Fixed at load time | Evolve on read/transform |
| Compute cost | Pipeline infra + warehouse | Warehouse only (usually cheaper) |
| Iteration speed | Slow (re-extract to change transforms) | Fast (re-run SQL in warehouse) |
| Data quality enforcement | Before load (strict) | After load (can be lax) |
| Best for | Legacy systems, strict compliance, limited warehouse compute | Modern cloud, iterative analytics, ML |

The modern consensus: **ELT is the default for new cloud-native projects** because it preserves raw data (enabling re-transformation without re-extraction), leverages warehouse compute, and supports schema evolution. ETL persists where raw data cannot be stored (privacy, cost) or where transformation must happen before data leaves a secure enclave.

A hybrid pattern is increasingly common: **ELT with a light transform layer** — extract and load raw, apply minimal cleaning in the pipeline, then full transformation in dbt/Spark. This balances quality enforcement with flexibility.

### 10. Orchestration Internals: Airflow Deep Dive

Airflow's DAG model deserves mechanical detail:

- **DAG (Directed Acyclic Graph)**: tasks (nodes) connected by dependencies (edges). The acyclic constraint prevents circular dependencies; the scheduler runs tasks when their upstream dependencies complete.
- **Operators**: define *what* a task does — `PythonOperator`, `BashOperator`, `PostgresOperator`, `SparkSubmitOperator`, or sensor operators that wait for conditions.
- **Sensors**: special operators that poll until a condition is met (file exists, partition ready, upstream DAG success). Use timeouts to avoid infinite waits.
- **Scheduling**: cron expressions, timetables, or dataset-triggered (run when upstream data arrives). Airflow 2.x supports dynamic task mapping for parameterized fan-out.
- **Backfills**: re-run historical intervals by triggering the DAG for past dates — essential for recovering from failures or fixing bugs retroactively.
- **XComs**: cross-task communication via small metadata (not for large data — pass pointers/paths instead).

```python
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sensors.external_task import ExternalTaskSensor
from datetime import datetime, timedelta

with DAG("customer_analytics", start_date=datetime(2024,1,1),
         schedule="0 6 * * *", catchup=False) as dag:

    wait_for_raw = ExternalTaskSensor(
        task_id="wait_for_raw_load",
        external_dag_id="raw_ingestion",
        external_task_id=None,  # wait for whole DAG
        execution_delta=timedelta(hours=1),
        timeout=3600,
    )

    transform = PythonOperator(task_id="transform", python_callable=run_dbt)
    test = PythonOperator(task_id="test", python_callable=run_dbt_tests)
    publish = PythonOperator(task_id="publish", python_callable=refresh_views)

    wait_for_raw >> transform >> test >> publish
```

### 11. Idempotency Patterns

Idempotency — running a pipeline twice produces the same result — is the most important pipeline property. Patterns:

- **Upsert/merge**: `INSERT ... ON CONFLICT DO UPDATE` or `MERGE` — safe for re-runs.
- **Partition overwrite**: delete and rewrite entire date partitions (`dt=2024-01-01`) — simple and safe for batch.
- **Watermark-based incremental**: process only records newer than the last successful watermark; store the watermark atomically with the data.
- **Deduplication keys**: enforce uniqueness on a business key; duplicates are dropped or flagged.
- **Immutable raw layer**: never modify raw data; all transformations produce new datasets. Re-running is always safe because raw is unchanged.

The anti-pattern: `INSERT` without deduplication — re-running duplicates rows. The fix is always a uniqueness constraint or overwrite strategy.

### 12. Data Quality: Beyond Great Expectations

Section 5.4 listed tools; the conceptual framework:

- **Expectations** (Great Expectations): declarative assertions — `expect_column_values_to_not_be_null`, `expect_column_values_to_be_between`, `expect_table_row_count_to_be_between`. Versioned, testable, documented.
- **dbt tests**: `unique`, `not_null`, `accepted_values`, `relationships` — run as part of `dbt test`, integrated into the transformation workflow.
- **Anomaly detection**: statistical tests for distribution shifts — row count drops, mean shifts, new categorical values. Tools: Monte Carlo, Bigeye, or custom z-score checks on daily metrics.
- **Data contracts**: formal agreements between producers and consumers specifying schema, freshness, and quality SLAs.

The discipline: **every pipeline should have explicit quality gates** — checks that run automatically and block downstream consumption on failure. A pipeline that produces bad data silently is worse than one that fails loudly.

### 13. Observability: The Three Pillars for Pipelines

Pipeline observability tracks:

- **Freshness**: time since last successful run vs expected schedule. Alert if a daily job hasn't run by 8am.
- **Volume**: rows processed vs baseline. A 50% drop signals upstream issues even if the job "succeeded."
- **Schema**: column names/types vs expected contract. Schema drift should alert before it breaks downstream.
- **Distribution**: key metric distributions (amount, count) vs historical range. Detects subtle data corruption.
- **Lineage**: which upstream sources feed which downstream tables; impact analysis when a source fails.

Tools range from simple checks in the pipeline to dedicated platforms (Monte Carlo, Anomalo, Bigeye, Elementary for dbt). The principle: **you can't fix what you can't see** — invest in observability before scaling pipelines.

### 14. Pipeline Testing Strategy

| Test type | What it checks | When to run |
|---|---|---|
| Unit tests | Transformation logic on sample inputs | Every commit/PR |
| Integration tests | End-to-end on realistic data | Every merge to main |
| Data quality tests | Output meets expectations | Every pipeline run |
| Regression tests | Output matches baseline | After changes |
| Contract tests | Schema/semantics match consumer expectations | Before deploy |

The highest-leverage tests are **data quality tests on output** — they catch the most bugs per unit effort. Unit tests for transformation logic matter but are secondary to validating that the output is correct.

### 15. Worked Example: A Production dbt Pipeline

```yaml
# models/staging/schema.yml
version: 2
models:
  - name: stg_orders
    description: "Cleaned orders from raw ingestion"
    columns:
      - name: order_id
        tests: [unique, not_null]
      - name: customer_id
        tests: [not_null]
      - name: order_date
        tests: [not_null]
      - name: amount
        tests:
          - not_null
          - dbt_utils.accepted_range:
              min_value: 0
              max_value: 1000000
    tests:
      - dbt_utils.expression_is_true:
          expression: "order_date <= current_date"
```

```sql
-- models/marts/daily_sales.sql
{{ config(materialized='table') }}

select
  date_trunc('day', order_date) as sale_date,
  region,
  category,
  sum(amount) as total_revenue,
  count(distinct customer_id) as unique_customers,
  count(*) as order_count
from {{ ref('stg_orders') }}
join {{ ref('dim_product') }} using (product_id)
group by 1, 2, 3
```

```bash
# Run order: staging → marts → tests
dbt run --select stg_orders dim_product
dbt test --select stg_orders
dbt run --select daily_sales
dbt test --select daily_sales
```

This embodies ELT best practice: raw data lands, dbt transforms in the warehouse, tests validate quality, and the orchestrator (Airflow/Prefect) sequences the steps.

### 16. Scheduling Patterns and Cadence

Pipelines don't all run on the same schedule. Choosing cadence involves trade-offs:

| Cadence | Latency | Cost | Complexity | Best for |
|---|---|---|---|---|
| Real-time (streaming) | Seconds | High | High | Fraud detection, live dashboards, IoT |
| Near-real-time (micro-batch) | Minutes | Medium | Medium | Operational metrics, alerts |
| Hourly batch | Hours | Low | Low | Most analytics, ML features |
| Daily batch | 24h | Lowest | Lowest | Reports, financial close, training data |
| Weekly/monthly | Days–weeks | Lowest | Lowest | Aggregations, compliance reports |

The key insight: **match cadence to the decision latency of the consumer**. A daily sales report doesn't need hourly refresh; a fraud detection system can't wait a day. Over-scheduling wastes compute; under-scheduling delivers stale insights.

### 17. Failure Recovery and Replay

Pipelines fail; the question is how they recover:

- **Automatic retries**: transient failures (network blips, throttling) retry with exponential backoff. Most orchestrators do this natively.
- **Checkpoint/resume**: long-running jobs save progress; on failure, resume from the last checkpoint rather than restarting. Critical for multi-hour Spark jobs.
- **Replay from source**: the most robust recovery — re-run the pipeline from raw data. Requires idempotency and immutable raw layers.
- **Dead letter queues**: route unprocessable records aside rather than failing the entire job; investigate and reprocess later.
- **Manual intervention**: for data-dependent failures (bad upstream data), alert a human rather than retrying indefinitely.

The principle: **design for failure, not for success**. Every pipeline should have a documented recovery path and a tested runbook.

### 18. Pipeline Anti-patterns

- **God pipelines**: one DAG doing everything — extraction, transformation, loading, reporting. Unmaintainable, untestable, and a single failure blocks everything. Split into focused stages.
- **Silent failures**: pipelines that log errors but don't alert. The worst kind of failure is one nobody notices until downstream reports are wrong.
- **Over-engineering**: streaming infrastructure for data that only needs daily batch; microservices for a pipeline that runs once a day. Match complexity to requirements.
- **Under-engineering**: no retries, no monitoring, no tests — pipelines that work until they don't, then fail mysteriously.
- **Copy-paste transforms**: the same cleaning logic duplicated across pipelines; a fix in one place doesn't propagate. Centralize shared logic in libraries or dbt packages.
- **Ignoring data contracts**: pipelines that assume upstream schemas without validation; a producer change silently breaks consumers.

### 19. Cost and Performance Optimization

Pipelines have real costs — compute, storage, and engineering time. Optimization levers:

- **Partition pruning**: filter on partitioned columns early; don't scan entire tables when only recent partitions matter.
- **Predicate pushdown**: apply filters before joins and aggregations; reduce intermediate data size.
- **Incremental processing**: process only new/changed data rather than recomputing everything; store watermarks and process deltas.
- **Materialization strategy**: in dbt, choose `table` for expensive recomputations queried often, `view` for cheap pass-throughs, `incremental` for append-only growth.
- **Cluster sizing**: right-size Spark clusters; over-provisioning wastes money, under-provisioning causes timeouts. Auto-scaling helps for variable workloads.
- **Data skipping**: use sorted/clustered tables and min/max statistics to skip irrelevant data blocks.

The principle: optimize the expensive steps first — usually the full-table scans and the joins — rather than micro-optimizing cheap operations.

### 20. Exercises

1. **Idempotency audit.** Given a pipeline that does `INSERT INTO target SELECT * FROM staging`, identify the idempotency violation and propose two fixes.
2. **Airflow design.** Design a DAG for a daily ETL that: waits for upstream ingestion, transforms data, runs quality tests, and alerts on failure. Include sensors and error handling.
3. **Quality gate design.** For a `customers` table, write five Great Expectations expectations that would catch the most likely data quality issues.
4. **Observability metrics.** Define freshness, volume, and schema checks for a `daily_sales` mart. What thresholds would you set and why?
5. **ETL vs ELT decision.** A healthcare company must keep patient data in an on-premise enclave and cannot use cloud warehouses. Which architecture would you recommend and why?

### 21. Further Reading

- *Apache Airflow* documentation — DAGs, operators, sensors, best practices.
- *Prefect* and *Dagster* documentation — modern orchestration alternatives.
- *The Dataflow Model* (Akidau et al.) — streaming concepts underlying modern pipelines.
- *Fundamentals of Data Engineering* (Reis & Housley) — comprehensive pipeline engineering reference.

## Closing Checklist

A production-grade data pipeline verifies:

- [ ] ETL vs ELT choice is deliberate and documented, not default.
- [ ] Orchestration tool (Airflow, Prefect, Dagster) matches team skills and requirements.
- [ ] Dependencies are explicit; retries use exponential backoff.
- [ ] Idempotency is guaranteed: upserts, partition overwrites, or dedup keys.
- [ ] Data quality checks run automatically and block downstream on failure.
- [ ] Monitoring tracks freshness, volume, schema, and distribution.
- [ ] Alerting fires on anomalies; silent failures are impossible.
- [ ] Testing covers unit, integration, data quality, and regression.
- [ ] Failure recovery is documented and tested (retries, checkpoints, replay).
- [ ] Cost is monitored: compute, storage, and engineering time.
- [ ] Data contracts specify producer-consumer expectations.

The pipeline is where raw data becomes trustworthy analytics-ready data. Every hour invested in reliability, observability, and testing pays dividends in fewer incidents, faster debugging, and confident downstream consumption.

**Key takeaways.** ELT is the modern default for cloud analytics; ETL persists where raw data cannot be stored. Orchestrators manage dependencies, retries, and scheduling — choose based on team skills. Idempotency is non-negotiable: design for safe re-runs. Data quality checks and monitoring are as important as the transformations themselves. Test output quality, not just code. Design for failure: retries, checkpoints, replay, and documented recovery. Pipelines are products — they deserve the same engineering rigor as application code, including version control, testing, monitoring, incident response, capacity planning, clear ownership, documented runbooks, and post-incident reviews that prevent recurrence and steadily improve reliability over time.
