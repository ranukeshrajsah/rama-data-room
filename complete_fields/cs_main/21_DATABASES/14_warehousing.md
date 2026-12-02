---
id: db-14-warehousing
title: "Data Warehousing, Lakes, and Lakehouses"
domain: databases
subdomain: analytics
description: "The analytics data stack: traditional data warehouses (Kimball/Inmon methodologies), data lakes (raw storage + schema-on-read), and lakehouses (ACID tables on lake storage). Covers ETL/ELT, dimensional modeling (star/snowflake schemas), slowly changing dimensions, medallion architecture, and the convergence of warehouse and lake paradigms."
abstract: "This treatise traces the evolution of analytical data architecture. It develops dimensional modeling—fact and dimension tables, star and snowflake schemas, slowly changing dimensions (SCD types 0–7)—then contrasts the warehouse approach (schema-on-write, curated, SQL) with the lake approach (schema-on-read, raw, flexible). It introduces the lakehouse concept: ACID transactions, schema evolution, and time travel on object storage via Delta Lake, Iceberg, and Hudi. It covers ETL vs ELT, the medallion architecture (bronze/silver/gold), data mesh as an organizational alternative, and practical guidance on choosing and combining these patterns."
keywords: [data warehouse, data lake, lakehouse, dimensional modeling, star schema, ETL, ELT, medallion, Delta Lake, Iceberg]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Kimball & Ross — The Data Warehouse Toolkit"
  - "Inmon — Building the Data Warehouse"
  - "Armbrust et al. — 'Delta Lake: High-Performance ACID Table Storage', PVLDB 2020"
  - "Apache Iceberg specification; Databricks lakehouse architecture"
evidence_class: widely_accepted_practice
related: [db-13-olap-stores, ds-06-pipelines, ds-08-big-data-architecture]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/14_warehousing.md
document_type: document
last_reviewed: 2026-11-25
---

# Data Warehousing, Lakes, and Lakehouses

## 1. The Analytics Data Stack

Operational databases (OLTP) are optimized for transactions; analytical queries need different structures. The **data warehouse** emerged in the 1980s–90s as a separate, curated, read-optimized store for business intelligence. The **data lake** (circa 2010s) stored raw data cheaply on object storage with schema-on-read flexibility. The **lakehouse** (2020s) combines lake economics with warehouse ACID guarantees.

## 2. Dimensional Modeling

Two schools dominate warehouse design:

### 2.1 Kimball: Dimensional Modeling

Bottom-up approach: build data marts per subject area, conformed dimensions shared across marts. Core concepts:

- **Fact table**: measures/events at a grain (e.g., `sales_fact` with one row per line item: `sale_id, date_key, product_key, customer_key, quantity, amount`).
- **Dimension table**: descriptive context (e.g., `date_dim`, `product_dim`, `customer_dim`).
- **Star schema**: fact table surrounded by dimension tables—simple, fast for queries.
- **Snowflake schema**: normalized dimensions (e.g., `product_dim` → `category_dim` → `sub_category_dim`)—saves space, complicates queries.

Kimball's mantra: "The data warehouse is a copy of transaction data structured for query and analysis." Facts are additive (sum, count) or semi-additive (balances); dimensions are descriptive.

### 2.2 Inmon: Corporate Information Factory

Top-down approach: enterprise-wide normalized data warehouse (3NF), then data marts derived from it. Emphasizes single source of truth and integration before analysis. More rigorous but slower to deliver value.

Modern practice often blends: Kimball-style dimensional marts on top of a normalized or raw layer.

### 2.3 Slowly Changing Dimensions (SCD)

Dimensions change over time; handling depends on type:

- **SCD Type 0**: never change (fixed attributes like birthdate).
- **SCD Type 1**: overwrite—lose history (current state only).
- **SCD Type 2**: add new row with new surrogate key and validity dates—preserve history (most common for tracking changes).
- **SCD Type 3**: add columns for previous/current values—limited history.
- **SCD Type 4**: separate history table.
- **SCD Type 6**: hybrid (Type 1 + Type 2 columns).
- **SCD Type 7**: dual keys (current + historical).

Example SCD2 `customer_dim`:

```sql
customer_key | customer_id | name | city | valid_from | valid_to | is_current
1001         | C001        | Alice| NYC  | 2020-01-01 | 2023-06-01| N
1002         | C001        | Alice| LA   | 2023-06-01 | NULL      | Y
```

Queries join on `customer_key` as of transaction date to get correct historical context.

## 3. Data Warehouses

Traditional warehouses (Teradata, Netezza, early Redshift) use proprietary MPP appliances. Modern cloud warehouses:

- **Snowflake**: storage-compute separation; multi-cluster; zero-copy cloning.
- **BigQuery**: serverless; slot-based; BI Engine caching.
- **Redshift**: MPP cluster; Spectrum for S3.
- **Databricks**: lakehouse on Delta Lake; Spark-based.
- **Synapse**: Azure; dedicated/serverless pools.

Warehouse characteristics: schema-on-write (define tables upfront), ACID transactions, optimized for SQL analytics, curated data.

## 4. Data Lakes

The data lake stores raw data in object storage (S3, ADLS, GCS) in open formats (Parquet, ORC, JSON, CSV). Key ideas:

- **Schema-on-read**: apply schema when querying, not when ingesting—flexible for unknown future uses.
- **Cheap storage**: object storage ~$0.02/GB/month vs warehouse ~$0.10–0.30.
- **Variety**: structured, semi-structured, unstructured (images, logs, audio).
- **Zones**: raw zone (bronze), cleansed zone (silver), curated zone (gold)—or medallion architecture.

Problems that led to lakehouse:
- **No ACID**: concurrent writes corrupt; no rollback.
- **No schema enforcement**: bad data propagates.
- **No time travel**: can't query historical state.
- **Performance**: object storage latency; no indexes; full scans.
- **Governance**: hard to enforce access control, lineage, quality.

## 5. Lakehouse: ACID on Object Storage

The lakehouse adds warehouse features to lake storage via **table formats**:

### 5.1 Delta Lake (Databricks)

- **Transaction log**: JSON/Parquet log files track commits, schema, stats.
- **ACID**: optimistic concurrency; snapshot isolation.
- **Time travel**: query by version or timestamp.
- **Schema evolution**: add/rename columns; enforce schema on write.
- **Z-ordering**: multi-dimensional clustering for faster queries.
- **Use**: Databricks, Azure Synapse, Snowflake (limited), open-source via delta-rs.

### 5.2 Apache Iceberg

- **Table format**: metadata files (JSON) + manifest lists + manifests + data files.
- **ACID**: snapshot isolation via manifest versioning.
- **Partition evolution**: change partitioning without rewriting data.
- **Hidden partitioning**: partition transforms (bucket, truncate, day) hidden from queries.
- **Use**: Snowflake, BigQuery, Spark, Trino, Doris, StarRocks—broadest adoption.

### 5.3 Apache Hudi

- **Upserts**: record-level updates via index (Bloom filter).
- **Incremental processing**: consume only changed records.
- **Use**: Uber, Shopify; streaming + batch.

### 5.4 Comparison

| Feature | Delta | Iceberg | Hudi |
|---|---|---|---|
| ACID | Yes | Yes | Yes |
| Time travel | Yes | Yes | Yes |
| Schema evolution | Yes | Yes | Yes |
| Partition evolution | Limited | Yes | Yes |
| Upserts | Yes (MERGE) | Yes (MERGE) | Yes (native) |
| Streaming | Via Structured Streaming | Via Flink/Spark | Native |
| Adoption | Databricks, Azure | Snowflake, BigQuery, Spark, Trino | Uber, Confluent |

## 6. ETL vs ELT

**ETL (Extract-Transform-Load)**: transform before loading. Traditional; ensures clean data in warehouse; requires upfront schema knowledge. Tools: Informatica, Talend, Airflow + dbt.

**ELT (Extract-Load-Transform)**: load raw first, transform in warehouse/lake. Modern; leverages warehouse compute; flexible for schema-on-read. Tools: Fivetran, Airbyte, dbt, Spark.

Modern practice: **ELT with dbt**—load raw to lake/warehouse, use dbt for transformations (SQL-based, version-controlled, tested). This combines lake flexibility with warehouse rigor.

## 7. Medallion Architecture

A layered approach to data refinement:

- **Bronze (raw)**: unprocessed data as-is; append-only; full history.
- **Silver (cleansed)**: validated, deduplicated, conformed; business rules applied.
- **Gold (curated)**: aggregated, business-ready; dimensional models, aggregates.

Each layer is a set of tables in Delta/Iceberg; queries traverse layers via views or direct table references.

## 8. Data Mesh

An organizational alternative to centralized warehouse: domain-oriented decentralized data ownership. Each domain team owns its data products (datasets with SLA, schema, quality guarantees) published to a data mesh. Federated query via Trino/Presto or mesh-aware catalogs. Addresses warehouse bottleneck but requires governance maturity.

## 9. Practical Guidance

- **Start simple**: if you have <1TB and simple queries, a cloud warehouse (Snowflake/BigQuery) may suffice—no need for lakehouse complexity.
- **Lakehouse when**: need open formats (avoid vendor lock-in), multiple engines (Spark + Trino + Snowflake), time travel, or cost optimization on object storage.
- **Medallion**: adopt when data quality and lineage matter; bronze/silver/gold maps to raw/cleansed/curated.
- **dbt for transforms**: regardless of warehouse/lake, dbt provides version control, testing, documentation for SQL transformations.
- **Governance**: Unity Catalog (Databricks), Iceberg REST catalog, AWS Glue, Azure Purview for access control and lineage.

## 10. Star Schema in SQL: A Worked Example

Dimensional modeling translates directly into SQL DDL. A sales star schema:

```sql
-- Dimension tables (denormalized, wide, descriptive)
CREATE TABLE dim_date (
  date_id INT PRIMARY KEY,          -- YYYYMMDD integer
  full_date DATE NOT NULL,
  day_of_week VARCHAR(9),
  month_name VARCHAR(9),
  quarter INT,
  year INT,
  is_weekend BOOLEAN,
  fiscal_period VARCHAR(10)
);

CREATE TABLE dim_product (
  product_id INT PRIMARY KEY,
  sku VARCHAR(20),
  product_name VARCHAR(200),
  category VARCHAR(50),
  subcategory VARCHAR(50),
  brand VARCHAR(50),
  unit_cost DECIMAL(10,2)
);

CREATE TABLE dim_store (
  store_id INT PRIMARY KEY,
  store_name VARCHAR(100),
  region VARCHAR(50),
  state VARCHAR(2),
  store_size_sqft INT
);

-- Fact table (narrow, long, numeric, append-mostly)
CREATE TABLE fact_sales (
  sale_id BIGINT PRIMARY KEY,
  date_id INT REFERENCES dim_date(date_id),
  product_id INT REFERENCES dim_product(product_id),
  store_id INT REFERENCES dim_store(store_id),
  customer_id INT,                   -- degenerate dimension (no dim table)
  quantity INT,
  unit_price DECIMAL(10,2),
  discount_pct DECIMAL(5,2),
  net_revenue DECIMAL(12,2)
);
```

Key design decisions visible here:

- **Surrogate keys** (`date_id` as YYYYMMDD int, not the date itself) decouple the warehouse from source-system keys and enable compact joins.
- **Degenerate dimensions** (`customer_id` on the fact with no dimension table) are used when the dimension is too large to be useful or only one attribute is needed.
- **Conformed dimensions**: `dim_date` is shared across all fact tables—sales, returns, inventory—so "Q3 revenue" means the same thing everywhere.
- **Grain declaration**: one row per line-item sale. If grain is wrong (e.g., one row per order), all downstream metrics inherit the error.

A typical OLAP query exploits the star shape:

```sql
SELECT d.year, d.quarter, p.category, s.region,
       SUM(f.net_revenue) AS revenue,
       SUM(f.quantity) AS units
FROM fact_sales f
JOIN dim_date d ON f.date_id = d.date_id
JOIN dim_product p ON f.product_id = p.product_id
JOIN dim_store s ON f.store_id = s.store_id
WHERE d.year = 2025 AND f.net_revenue > 0
GROUP BY ROLLUP(d.year, d.quarter, p.category, s.region)
ORDER BY d.year, p.category;
```

`ROLLUP` produces subtotal rows at each grouping level—columnar engines optimize this as grouped aggregation with super-aggregate rows.

## 11. ETL vs ELT: The Mechanics

**ETL (Extract-Transform-Load)**: transform in a staging area before loading to warehouse. Used when: source systems can't handle transformation load, data needs heavy cleansing, or target is schema-on-write. Tools: Informatica, Talend, custom Spark jobs.

**ELT (Extract-Load-Transform)**: load raw to warehouse/lake first, transform in-place with SQL/dbt. Used when: cloud warehouse compute is cheap and elastic, transformations benefit from warehouse's columnar speed, or raw data must be preserved for reprocessing. Tools: dbt, Spark SQL, Trino.

The modern default is **ELT + dbt**: raw data lands in bronze (Parquet on object storage), dbt models transform bronze→silver→gold with version-controlled SQL, tests, and documentation. The warehouse/lakehouse does the heavy lifting; dbt orchestrates the logic.

**When ETL still wins**: legacy source systems with limited connectivity, PII scrubbing before data leaves a compliance boundary, or transformations requiring non-SQL logic (Python UDFs) that are cheaper in a dedicated ETL tool.

## 12. Exercises

1. **Schema design.** Design a star schema for a ride-sharing platform (trips, drivers, riders, vehicles, cities). Identify fact tables, dimension tables, degenerate dimensions, and the grain of each fact.

2. **Conformed dimension.** Two fact tables—sales and refunds—share `dim_date` but need different date attributes (sale_date vs refund_date). Explain how to model this without duplicating the dimension.

3. **dbt model.** Write a dbt model SQL that transforms bronze `raw_events` into a silver `stg_events` cleaned table and a gold `fct_daily_active_users` aggregate. Include a `schema.yml` test for uniqueness and not-null.

4. **Lakehouse vs warehouse.** A company has 500 GB of data, 5 analysts, and wants time-travel queries. Argue for Snowflake vs Databricks Lakehouse vs self-hosted Trino+Iceberg on S3. Consider cost, ops burden, and ecosystem.

5. **Data mesh critique.** A 200-person company is considering data mesh. Argue why it's premature (needs domain maturity, platform tooling, governance) or why it's appropriate (domain-driven ownership already exists).

## 13. Summary

The analytics stack evolved from warehouses (curated, SQL, schema-on-write) to lakes (raw, flexible, schema-on-read) to lakehouses (ACID + open formats). Dimensional modeling remains the logical foundation; table formats (Delta, Iceberg, Hudi) provide the physical guarantees. ETL is giving way to ELT+dbt; medallion architecture structures refinement; data mesh addresses organizational scale. The choice depends on data volume, query patterns, team structure, and vendor strategy—but the lakehouse has largely won as the default architecture for new analytical systems.

## 14. Worked Example: Medallion Pipeline End to End

A concrete pipeline illustrates how the layers compose. Raw events land in bronze as append-only Parquet:

```sql
-- bronze.events: raw JSON-ish columns, no cleaning
-- silver.events: typed, deduplicated, conformed
CREATE OR REPLACE TABLE silver.events AS
SELECT
  event_id,
  user_id,
  event_type,
  TRY_CAST(event_ts AS TIMESTAMP)          AS event_ts,
  TRY_CAST(amount AS DECIMAL(12,2))        AS amount,
  country_code
FROM bronze.events
WHERE event_id IS NOT NULL
  AND event_ts IS NOT NULL
QUALIFY ROW_NUMBER() OVER (PARTITION BY event_id ORDER BY ingest_ts DESC) = 1;  -- dedupe
```

The gold layer builds the dimensional model:

```sql
CREATE OR REPLACE TABLE gold.fct_daily_revenue AS
SELECT
  d.date_id,
  u.user_id,
  SUM(e.amount) AS revenue,
  COUNT(*)     AS event_count
FROM silver.events e
JOIN dim_date d ON DATE(e.event_ts) = d.full_date
JOIN dim_user u ON e.user_id = u.user_id
WHERE e.event_type = 'purchase'
GROUP BY 1, 2;
```

Each stage is a dbt model (versioned SQL with tests): bronze is a landing zone, silver enforces types and uniqueness, gold is query-ready. Because bronze is immutable and retained, any silver/gold bug is fixed by re-running downstream models—never by re-extracting from source.

## 15. Grain, Additivity, and Fact Table Design

The grain declaration is the most consequential—and most often violated—rule in dimensional modeling:

- **Grain**: the business event each fact row represents. "One row per order line item" is a grain; "one row per order" and "one row per order per day" are different grains. Mixing grains in one table corrupts every aggregate.
- **Additivity**: measures fall into three classes. *Additive* measures (quantity, revenue) sum across any dimension. *Semi-additive* measures (account balance, inventory on hand) sum across some dimensions but not time—balance at month-end is not the sum of daily balances. *Non-additive* measures (ratios, percentages) cannot be summed at all; store numerator and denominator as separate additive facts and compute ratios at query time.
- **Degenerate vs junk dimensions**: transaction IDs (order number, ticket number) live on the fact as degenerate dimensions. Low-cardinality flags that don't merit their own table go into a junk dimension to keep the fact narrow.

A useful audit question: for every measure, ask "if I group by each dimension subset, does SUM still make business sense?" If not, the measure is semi- or non-additive and must be handled differently.

## 16. Additional Exercises

6. **SCD2 implementation.** Write the SQL/dbt logic that detects a customer address change and inserts a new SCD2 row with updated `valid_from`/`valid_to`, preserving the old row. Handle the edge case of two changes in one day.

7. **Grain audit.** Given a fact table `fct_orders` with columns `(order_id, line_id, order_date, ship_date, amount)`, identify which date should join `dim_date` for "revenue by order date" vs "revenue by ship date" and why a single join is wrong.

8. **Conformed calendar.** Design `dim_date` to support fiscal calendars (4-4-5 retail calendar) alongside Gregorian. Show how a fiscal week attribute enables period-over-period comparisons.

9. **Lakehouse time travel.** Write the Delta/Iceberg query that retrieves yesterday's version of `gold.fct_daily_revenue` and diff it against today's to audit a bad backfill.

## 17. Further Reading

- Kimball & Ross, *The Data Warehouse Toolkit* (3rd ed.) — dimensional modeling bible.
- Inmon, *Building the Data Warehouse* — top-down alternative.
- Armbrust et al., *Delta Lake: High-Performance ACID Table Storage* (PVLDB 2020).
- Apache Iceberg specification — table format internals.
- *The Data Mesh* (Dehghani, O'Reilly 2022) — organizational perspective.

## 18. Warehouse vs Lakehouse: A Cost and Ops Comparison

A worked comparison grounds the abstract trade-offs. Suppose 5 TB of Parquet data, 20 analysts, mixed Spark + SQL workloads:

**Snowflake (warehouse)**: storage ~$23/TB/month compressed → ~$115/month storage; compute via credits (~$3/credit, XS warehouse = 1 credit/hr ≈ $2,160/month if always-on, auto-suspend cuts to ~$400). Zero ops; proprietary format; time travel built in. Lock-in: data export is possible but re-platforming compute logic is manual.

**Databricks Lakehouse (Delta on S3)**: S3 storage ~$23/TB → ~$115/month + DBU compute (similar magnitude to Snowflake credits). More flexible (Spark, ML, streaming on same data); open table format readable by Trino/Spark; but you manage cluster policies, Unity Catalog governance, and more knobs.

**Self-hosted Trino + Iceberg on S3**: cheapest storage+compute if you already run Kubernetes; highest ops burden—you own catalog service, compaction jobs, schema registry, monitoring. Right answer only with platform team capacity.

The pattern: **warehouses sell simplicity, lakehouses sell openness and multi-engine fit**. If 90% of work is SQL BI and the team is small, warehouse wins on ops cost. If you need Spark ML, multiple query engines, or strict cloud portability, lakehouse wins on flexibility. The hidden cost in both is *people*: whoever owns the pipeline, tests, and incident response.

## 19. Slowly Changing Dimensions: Implementation Notes

SCD2 looks simple but has sharp edges:

- **Surrogate key discipline**: the fact table must store the surrogate key valid *at transaction time*, not current. This requires either (a) joining the dimension on the transaction timestamp, or (b) storing the surrogate key directly on the fact at ETL time. Option (b) is faster but couples ETL to dimension state; option (a) is cleaner but slower. Production systems often do (b) with periodic reprocessing.
- **Late-arriving data**: a sale recorded Tuesday may reference a customer address change effective Monday that hasn't loaded yet. SCD queries must use the transaction's effective date, not load date.
- **Degenerate "current" flag**: queries for "current customer attributes" filter `is_current = true`; historical queries join on validity ranges. Both patterns must be indexed.
- **Mini-dimensions**: for rapidly changing attributes (e.g., customer tier changing weekly), split them into a separate small dimension to avoid exploding the main SCD2 table—a technique called *outrigger* or *mini-dimension* design.

## 20. Governance and Lineage in the Lakehouse

Lakehouse governance differs from warehouse governance in mechanism:

- **Catalogs**: Unity Catalog (Databricks), AWS Glue, Azure Purview, Apache Polaris/Iceberg REST catalog—map tables to owners, schemas, and access policies.
- **Lineage**: column-level lineage tracked via dbt's `manifest.json` or OpenLineage events emitted by Spark/dbt runs.
- **Quality gates**: dbt tests (`unique`, `not_null`, `accepted_values`, custom `dbt_utils` tests) run in CI; failed tests block promotion of silver→gold.
- **Access control**: row-level and column-level security via catalog policies; masking policies for PII (e.g., show last-4 of SSN to analysts).

The lakehouse doesn't remove governance—it relocates it from the database engine to the catalog + transformation layer. Teams that skip this end up with a "data swamp": cheap storage, no trust.
