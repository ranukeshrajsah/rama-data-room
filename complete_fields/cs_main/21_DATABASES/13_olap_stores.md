---
id: db-13-olap-stores
title: "Columnar Stores, Time-Series, and Analytical Databases"
domain: databases
subdomain: analytics
description: "Analytical database systems optimized for OLAP workloads: columnar storage engines, MPP architectures, time-series databases, and the distinction between OLTP and OLAP. Covers ClickHouse, DuckDB, Snowflake, BigQuery, Redshift, Druid, Pinot, InfluxDB, and TimescaleDB— their architectures, query patterns, compression, and when to use each."
abstract: "This treatise examines databases optimized for analytical rather than transactional workloads. It contrasts OLTP and OLAP characteristics, develops columnar storage fundamentals (why column orientation wins for scans), surveys major systems by architecture: embedded columnar (DuckDB), cloud warehouses (Snowflake, BigQuery, Redshift), real-time OLAP (ClickHouse, Druid, Pinot), time-series (InfluxDB, TimescaleDB, QuestDB), and open-source MPP (Presto/Trino, Spark SQL). For each, it covers storage format, query execution, compression, indexing, and ideal use cases. It closes with guidance on choosing between row and column stores and the rise of HTAP systems that blur the boundary."
keywords: [OLAP, columnar, ClickHouse, DuckDB, Snowflake, BigQuery, time-series, analytics, Parquet, HTAP]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Stonebraker et al. — 'C-Store: A Column-oriented DBMS', VLOD 2005"
  - "Abadi et al. — 'The Vertica Analytic Database', VLDB 2006"
  - "Apache Parquet, ORC, Arrow specifications"
  - "ClickHouse, DuckDB, Snowflake, BigQuery documentation"
evidence_class: widely_accepted_practice
related: [db-06-storage-engines, db-14-warehousing, ds-07-stream-processing]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/13_olap_stores.md
document_type: document
last_reviewed: 2026-11-25
---

# Columnar Stores, Time-Series, and Analytical Databases

## 1. OLTP vs OLAP

**OLTP (Online Transaction Processing)**: many small, fast transactions—insert order, update inventory, read user profile. Optimized for low-latency point queries and updates. Row-oriented storage, B-tree indexes, ACID transactions.

**OLAP (Online Analytical Processing)**: complex queries over large datasets—aggregations, joins, scans. Optimized for throughput and compression. Columnar storage, MPP execution, approximate results acceptable.

The classic distinction (Kimball, Inmon): OLTP systems are operational; OLAP systems are analytical. In practice, the boundary blurs—HTAP systems serve both; data lakes serve both.

## 2. Why Columnar Wins for Analytics

### 2.1 I/O Reduction

A query `SELECT SUM(price) FROM sales` reads only the `price` column. If `price` is 8 bytes and the row is 200 bytes, columnar reads 4% of the data. For 10-column aggregates over 100-column tables, reads 10% vs 100%.

### 2.2 Compression

Column values are homogeneous and often compressible:
- **Dictionary encoding**: `country` column with 200 distinct values → 1-byte codes.
- **Run-length encoding**: sorted `date` column → (value, count) pairs.
- **Delta encoding**: sequential IDs → differences.
- **Bit-packing**: integers in minimal bits.

Compression ratios: 5–20× vs row stores. This directly translates to query speed.

### 2.3 Vectorization

Columnar batches (1024–4096 rows) align with SIMD: process 8–16 values per instruction. Modern CPUs have AVX-512; columnar engines exploit this. Row stores process tuple-at-a-time; columnar processes column-at-a-time.

### 2.4 Late Materialization

Filter on one column, only fetch needed columns for surviving rows. Row stores must fetch entire rows to evaluate predicates.

## 3. Major Columnar Systems

### 3.1 ClickHouse

- **Architecture**: shared-nothing MPP; MergeTree family of engines (ReplicatedMergeTree, SummingMergeTree, AggregatingMergeTree).
- **Storage**: columnar parts (immutable); merges in background; sparse indexes (primary key + partition key).
- **Query**: SQL; vectorized execution; parallel across cores and nodes.
- **Compression**: LZ4, ZSTD, multiple codecs per column.
- **Use cases**: real-time analytics, observability (Grafana, Sentry), ad tech.

### 3.2 DuckDB

- **Architecture**: embedded (in-process) columnar OLAP; no server; reads Parquet, CSV, SQLite.
- **Storage**: DuckDB native format + Parquet/CSV/JSON.
- **Query**: SQL; vectorized; parallel.
- **Use cases**: local analytics, notebooks, ETL, embedded BI.

### 3.3 Snowflake

- **Architecture**: cloud-native; storage-compute separation; multi-cluster shared data.
- **Storage**: proprietary columnar (Pax-like); Parquet/ORC/Avro/JSON support.
- **Compute**: virtual warehouses (auto-scaling, auto-suspending).
- **Features**: zero-copy cloning, time travel, data sharing.
- **Use cases**: enterprise data warehouse, BI, data science.

### 3.4 BigQuery

- **Architecture**: serverless; Dremel (columnar) + Capacitor (flash storage) + Borg scheduling.
- **Storage**: Capacitor columnar; Parquet/ORC/CSV/JSON/Avro.
- **Query**: SQL; automatic parallelization; slot-based pricing.
- **Features**: BI Engine (in-memory caching), BigQuery ML, Dataform.
- **Use cases**: large-scale analytics, ML feature stores, serverless ETL.

### 3.5 Amazon Redshift

- **Architecture**: MPP cluster; leader + compute nodes; columnar storage.
- **Storage**: proprietary columnar; Redshift Spectrum for S3 data.
- **Query**: PostgreSQL 8.0.2 dialect; automatic optimization.
- **Use cases**: AWS-native data warehouse, BI.

### 3.6 Apache Druid, Pinot

- **Druid**: real-time OLAP; segment-based columnar; inverted index + bitmap index; SQL and JSON queries.
- **Pinot**: LinkedIn-originated; real-time OLAP; columnar + inverted; multi-stage query engine.
- **Use cases**: real-time dashboards, event analytics, observability.

### 3.7 Presto/Trino, Spark SQL

- **Presto/Trino**: distributed SQL query engine; no storage (queries external data); MPP; ANSI SQL.
- **Spark SQL**: DataFrame API + SQL; Catalyst optimizer; runs on Spark cluster; reads Parquet/ORC/JSON.
- **Use cases**: federated queries, lakehouse analytics, ETL.

## 4. Time-Series Databases

Time-series data: timestamp + value(s), append-mostly, queries by time range, downsampling, anomaly detection.

### 4.1 InfluxDB

- **Storage**: TSM (Time-Structured Merge) tree—LSM-like for time-series.
- **Model**: measurements, tags (indexed), fields (values); retention policies.
- **Query**: Flux (newer), InfluxQL (legacy).
- **Use cases**: IoT, monitoring, DevOps metrics.

### 4.2 TimescaleDB

- **Model**: PostgreSQL extension; hypertables auto-partition by time; chunks.
- **Query**: SQL; continuous aggregates (materialized views auto-refreshed).
- **Use cases**: existing PostgreSQL users needing time-series; mixed OLTP+OLAP.

### 4.3 QuestDB

- **Model**: columnar; ILP (InfluxDB Line Protocol) ingestion; SQL query.
- **Performance**: claims 10-100× faster than InfluxDB on benchmarks.
- **Use cases**: high-frequency trading, IoT, real-time analytics.

### 4.4 Other

- **OpenTSDB**: HBase-based; older but proven.
- **KairosDB**: Cassandra-based.
- **Prometheus**: metrics-focused; PromQL; not a general time-series DB.
- **TimescaleDB, QuestDB, InfluxDB**: the modern contenders.

## 5. Storage Formats

### 5.1 Parquet

- **Columnar**, nested data support (Dremel encoding).
- **Statistics**: min/max, null count per column chunk → predicate pushdown.
- **Compression**: Snappy, ZSTD, GZIP, LZ4.
- **Use**: data lakes, Spark, Hive, Presto, BigQuery, Snowflake.

### 5.2 ORC

- **Columnar**, Hive-originated; stripe-level indexes.
- **ACID**: supports Hive ACID tables.
- **Use**: Hive, Spark, Presto.

### 5.3 Apache Arrow

- **In-memory columnar** format; zero-copy interchange.
- **Not a disk format**—it's the exchange format between systems.
- **Use**: Pandas, Spark, DuckDB, Polars, Arrow Flight.

### 5.4 Delta Lake, Iceberg, Hudi

- **Table formats** layering ACID, schema evolution, time travel on Parquet.
- **Delta Lake**: Databricks; Unity Catalog.
- **Iceberg**: Apache; Snowflake, BigQuery, Spark, Trino support.
- **Hudi**: Uber-originated; incremental processing.

## 6. Query Execution

Modern columnar engines use:

- **Vectorized execution**: process batches with SIMD.
- **Pipeline execution**: operators stream data without materializing.
- **Late materialization**: filter first, fetch columns later.
- **Predicate pushdown**: push filters to storage layer (Parquet statistics).
- **Projection pushdown**: read only needed columns.
- **Parallelism**: across cores, nodes, and cloud slots.

Example: ClickHouse `SELECT region, SUM(amount) FROM sales WHERE date > '2024-01-01' GROUP BY region` reads only `date`, `region`, `amount` columns; pushes date filter to part pruning; vectorizes aggregation.

## 7. HTAP: Blurring the Boundary

**HTAP (Hybrid Transactional/Analytical Processing)**: serve both OLTP and OLAP on same data.

- **SingleStore**: row store for OLTP, columnar for OLAP.
- **TiDB**: TiKV row store + TiFlash columnar replicas.
- **SQL Server**: columnstore indexes + rowstore; batch mode.
- **PostgreSQL**: extensions (Citus columnar, Hydra) + PG18 native columnar discussions.
- **DuckDB**: reads both row (SQLite) and columnar (Parquet).

HTAP avoids ETL between OLTP and OLAP; real-time analytics on operational data.

## 8. Choosing the Right System

| Workload | Recommended |
|---|---|
| Local analytics, notebooks | DuckDB |
| Cloud data warehouse | Snowflake, BigQuery, Redshift |
| Real-time dashboards | ClickHouse, Druid, Pinot |
| Time-series metrics | InfluxDB, TimescaleDB, QuestDB |
| Existing PostgreSQL + analytics | TimescaleDB, Citus, or DuckDB on Parquet exports |
| Serverless ETL | BigQuery, Snowflake |
| Federated queries | Presto/Trino |
| Mixed OLTP+OLAP | HTAP (SingleStore, TiDB) or polyglot |

## 9. Columnar Query Patterns in SQL

OLAP SQL differs from OLTP SQL in characteristic ways. The canonical analytics query is a multi-dimensional aggregation:

```sql
-- Star-schema style: fact table joined to dimensions, grouped and filtered
SELECT d.region, d.product_category,
       DATE_TRUNC('month', f.order_date) AS month,
       SUM(f.revenue) AS total_revenue,
       SUM(f.units) AS total_units,
       AVG(f.unit_price) AS avg_price
FROM fact_sales f
JOIN dim_product p ON f.product_id = p.product_id
JOIN dim_date d ON f.date_id = d.date_id
WHERE d.year = 2025
  AND p.brand IN ('Acme', 'Globex')
GROUP BY 1, 2, 3
ORDER BY total_revenue DESC
LIMIT 100;
```

In a columnar engine this executes as: (1) scan only the needed columns (`order_date`, `revenue`, `units`, `unit_price`, `product_id`, `date_id`) — not the full row; (2) apply filters early (zone-map skip on `d.year`, dictionary-encoded filter on `brand`); (3) hash-join or broadcast-join dimensions; (4) vectorized aggregation over compressed blocks. The same query on a row store reads entire rows including unneeded columns and processes them one at a time.

**Windowed analytics** are equally characteristic:

```sql
SELECT customer_id, order_date, revenue,
       SUM(revenue) OVER (PARTITION BY customer_id
                          ORDER BY order_date
                          ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS trailing_3_sum,
       NTILE(5) OVER (ORDER BY revenue DESC) AS revenue_quintile
FROM fact_sales;
```

**Approximate and sampling queries** exploit columnar statistics: `TABLESAMPLE`, `approx_count_distinct`, and HyperLogLog sketches answer "roughly how many" questions 100× faster than exact counts—acceptable for dashboards, unacceptable for billing.

## 10. Storage Format Deep Dive: Parquet, ORC, and Arrow

The lakehouse standardized on a few columnar formats:

- **Apache Parquet**: column chunks with encodings (dictionary, RLE, delta, bit-packing), page-level statistics (min/max/null count per column chunk), row-group pruning. The de facto standard; supported by Spark, Trino, DuckDB, Snowflake, BigQuery external tables, pandas/pyarrow.
- **Apache ORC**: similar but with stripe-level indexes and bloom filters; historically Hive-first, now common in Hive/Presto/Spark workloads.
- **Apache Arrow**: in-memory columnar format for zero-copy interchange between engines (pandas, Spark, DuckDB, Polars). Not a storage format per se but the lingua franca of analytics dataframes.

A Parquet file's layout: `row group → column chunk → page`. Each page has its own encoding; statistics at page and column-chunk level enable skipping. Predicate pushdown reads only footer metadata first, decides which row groups can be skipped entirely, then decompresses only needed column chunks for surviving groups. This is why "scan 1 TB table, filter to 10 GB" queries complete in seconds on object storage.

## 11. Exercises

1. **Format choice.** Given a 2 TB fact table queried by (a) full-table aggregations, (b) point lookups by ID, (c) time-range scans — recommend Parquet vs ORC vs a row store and justify with I/O characteristics.

2. **Predicate pushdown.** Write a DuckDB or Trino query with a selective filter and verify via `EXPLAIN` that row-group pruning occurs. Estimate the I/O reduction.

3. **Approximate vs exact.** A dashboard shows "≈1.2M users" using `approx_count_distinct`. When would you switch to exact `COUNT(DISTINCT)` and what would it cost?

4. **HTAP trade-off.** SingleStore claims HTAP via in-memory rowstore+columnstore. Argue one scenario where a dedicated OLTP + OLAP polyglot beats HTAP, and one where HTAP wins.

5. **Time-series design.** A metrics system stores 10B points/day with 90% queries hitting last 24h. Design a retention/rollup strategy and justify the storage layout.

## 12. Summary

Columnar storage is the foundation of modern analytics: it reduces I/O, enables compression, and supports vectorized execution. Cloud warehouses (Snowflake, BigQuery) abstract infrastructure; real-time OLAP (ClickHouse, Druid) targets low-latency dashboards; time-series databases optimize for timestamped data; embedded columnar (DuckDB) brings analytics to the edge. The OLTP/OLAP divide is blurring via HTAP and lakehouse architectures, but the fundamental principle remains: match storage layout to access pattern.

## 13. Compression: A Worked Calculation

Columnar compression exploits homogeneity. Take a `country` column with 200 distinct values across 100M rows:

- **Uncompressed**: assume 2-byte codes → 200 MB.
- **Dictionary encoding**: dictionary of 200 entries (~2 KB) + 1 byte per row → ~100 MB.
- **Run-length encoding after sorting by country**: 200 runs → ~(200 × 12 bytes) ≈ 2.4 KB, a ~80,000× reduction for that column.

A `timestamp` column sorted ascending: delta encoding stores first value (8 B) plus per-row deltas (mostly 1–2 bytes bit-packed) → 100M rows in ~150 MB vs 800 MB raw, ~5× reduction.

These ratios compound: a 10-column fact table compressing 8× means a 1 TB logical table occupies ~125 GB, fitting in RAM where the row-store equivalent spills to disk. This is why analytics benchmarks routinely show 10–50× speedups for columnar engines on aggregation queries—and why "it fits in memory" is the single biggest performance lever in OLAP.

## 14. MergeTree and the Write Path in ClickHouse

ClickHouse's `MergeTree` family deserves a closer look because its design explains the real-time OLAP pattern. Writes go to an in-memory buffer, then flush as immutable **parts** (columnar chunks) to disk—an LSM-tree-like structure. Background merges combine small parts into larger ones (tiered merging), keeping read amplification bounded.

Key consequences:

- **INSERT is cheap**: append a part; no in-place updates (use `ALTER ... UPDATE` sparingly—it rewrites parts).
- **Reads are fast**: a query reads the sparse primary index (a mark file of every 8192nd row's key), prunes whole granules, then scans only relevant parts. `ORDER BY (tenant_id, event_time)` physically sorts data so range queries on the prefix are contiguous.
- **Deletes are mutations**: `DELETE` writes a mask; space is reclaimed on merge. Heavy mutation workloads degrade—design for append-mostly.
- **AggregatingMergeTree**: pre-aggregates on merge using a `AggregateFunction` column type—turns "sum events per minute" into a storage-level operation.

This architecture is why ClickHouse dominates observability (each metric write is an insert, each dashboard a range scan) while batch warehouses like Snowflake optimize for larger, less frequent loads.

## 15. Cost Model: When Does Columnar Pay Off?

Columnar is not free. The costs:

- **Write amplification**: updates/deletes require rewriting parts or maintaining deltas; OLTP-style point updates are 10–100× slower than row stores.
- **Row reconstruction**: queries needing many columns pay a "tuple assembly" cost—though late materialization mitigates it.
- **Join locality**: columnar excels at scans; complex multi-way joins still benefit from row-oriented hash joins on intermediate results.

Rule of thumb: if >90% of queries are aggregations/filters over subsets of columns, columnar wins decisively. If the workload is "get this row by ID, update two fields," stay row-oriented (or use HTAP). The crossover typically appears around read:write ratios of 10:1 or higher—analytics workloads almost always qualify.

## 16. Additional Exercises

6. **Compression estimate.** A 500M-row table has columns: `user_id` (8 B, 10M distinct), `ts` (8 B timestamp), `country` (2 B, 50 distinct), `amount` (8 B decimal). Estimate compressed size under dictionary+RLE+delta encoding and compare to row-store size.

7. **MergeTree design.** Design a ClickHouse table for web analytics events supporting: (a) events per page per hour, (b) top referrers yesterday, (c) session duration percentiles. Choose `ORDER BY` key and justify.

8. **Row vs column crossover.** A workload has 95% point lookups by primary key and 5% daily reports. Argue for row store, columnar, or HTAP with quantified reasoning.

9. **Predicate pushdown proof.** Show with a concrete Parquet file layout (row groups, column chunks, page statistics) how a `WHERE` clause on a non-indexed column can skip entire row groups without decompressing them.

## 17. Further Reading

- Stonebraker et al., *C-Store: A Column-oriented DBMS* (VLDB 2005) — the foundational columnar paper.
- Abadi et al., *The Vertica Analytic Database* (VLDB 2006).
- Kersten et al., *Everything You Always Wanted to Know About Compiled and Vectorized Queries But Were Afraid to Ask* (VLDB 2018) — vectorized execution survey.
- DuckDB and ClickHouse documentation for engine-specific internals.

## 18. Worked Example: End-to-End OLAP Query Cost

Take a concrete scenario to see where the time goes. Table `events`: 1 billion rows × 12 columns, stored as Parquet on S3, queried via DuckDB:

```sql
SELECT device_type, COUNT(*) AS n, AVG(battery_pct) AS avg_batt
FROM events
WHERE event_date >= '2025-10-01' AND event_date < '2025-11-01'
  AND region = 'EU'
GROUP BY device_type;
```

Execution breakdown:

1. **Footer read** (~KBs): Parquet footer holds per-row-group min/max for `event_date`. Of, say, 200 row groups, only those overlapping October survive—say 30. Predicate pushdown skips 85% of files before any data read.
2. **Column projection**: only `event_date`, `region`, `device_type`, `battery_pct` are read—4 of 12 columns. On compressed Parquet that's ~4/12 × 30/200 ≈ 5% of total bytes.
3. **Decode + filter**: `event_date` uses delta encoding (fast SIMD decode); `region` uses dictionary encoding—filter is a bitmap lookup, not string comparison.
4. **Aggregate**: `device_type` has ~20 distinct values → a tiny hash table; `AVG` accumulates sum+count per group; SIMD processes 8–16 rows per instruction.

If the compressed relevant data is ~5 GB, at ~1 GB/s decompression+scan throughput the query finishes in ~5–10 s single-threaded, faster with parallelism across row groups. The same query on a row store reads full rows for every row in the time range—perhaps 60 GB—plus tuple-at-a-time processing, easily 10× slower. This arithmetic is the entire argument for columnar.

## 19. Time-Series Internals: Why TSDBs Differ

Time-series engines add optimizations generic columnar stores lack:

- **Time-partitioned layout**: data is physically clustered by timestamp (often downsampled tiers: raw → 1m → 1h → 1d). Queries on recent data hit hot, small partitions; historical queries hit pre-aggregated rollups.
- **Specialized compression**: Gorilla (Facebook's time-series codec) XORs consecutive float values—timestamps and slowly-varying metrics compress to ~1.4 bits/value, far better than generic codecs on numeric streams.
- **Retention policies**: automatic drop or downsample of old data—operational necessity when ingest is continuous.
- **Write-optimized ingest**: InfluxDB TSM, QuestDB's columnar append, TimescaleDB's chunk exclusion (constraint exclusion skips entire chunks by time range at plan time).

TimescaleDB is the instructive hybrid: it's PostgreSQL, so hypertables are just partitioned tables; compression converts old chunks to columnar; continuous aggregates materialize rollups. This shows time-series isn't a separate paradigm so much as "columnar + time partitioning + rollups" applied to a specific shape.

## 20. Choosing Between OLAP Options: Decision Procedure

A practical decision procedure:

1. **Data already in Parquet/CSV on object storage, ad-hoc SQL?** → DuckDB (local) or Trino (distributed, no data movement).
2. **Managed warehouse, minimal ops?** → Snowflake or BigQuery; pick by ecosystem (Azure/AWS vs GCP) and pricing model (credits vs slots).
3. **Sub-second dashboards on streaming events?** → ClickHouse, Druid, or Pinot; these are OLAP engines fed by Kafka/Kinesis, not warehouses you load nightly.
4. **Metrics/IoT with retention and downsampling?** → InfluxDB/TimescaleDB/QuestDB; Prometheus for infra metrics specifically.
5. **Existing PostgreSQL estate?** → TimescaleDB or Citus before adding a new system.

The failure mode to avoid: adopting a warehouse for a workload that is really "high-frequency writes + recent-data reads" (that's ClickHouse/streaming OLAP territory) or vice versa.
