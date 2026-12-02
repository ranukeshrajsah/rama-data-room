---
id: dsci-09-big-data
title: "Big Data Architectures"
domain: data-science
subdomain: architecture
description: "Architectures for large-scale data processing: the Hadoop ecosystem (HDFS, YARN, MapReduce), Apache Spark, data lakes and lakehouses, cloud-native big data (Databricks, EMR, Synapse, BigQuery), and the medallion/lambda/kappa patterns for organizing data at scale."
abstract: "This treatise surveys big data architectures for processing datasets too large for single machines. It covers the Hadoop ecosystem: HDFS (distributed file system), YARN (resource manager), and MapReduce (batch processing), and their decline in favor of Spark. It develops Apache Spark: RDDs, DataFrames, Catalyst optimizer, and its unified batch/streaming/machine-learning APIs. It examines cloud-native big data platforms: Databricks (Spark + Delta Lake), AWS EMR/Glue/Athena, Azure Synapse/Databricks, GCP Dataproc/BigQuery. It covers data organization patterns: medallion architecture (bronze/silver/gold), lambda and kappa architectures, and lakehouse table formats (Delta, Iceberg, Hudi). It provides guidance for choosing architectures based on scale, team skills, and cloud provider."
keywords: [big data, Hadoop, Spark, HDFS, data lake, lakehouse, Databricks, EMR, distributed processing]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Apache Spark documentation; Hadoop documentation"
  - "Armbrust et al. — 'Delta Lake', PVLDB 2020; Databricks lakehouse architecture"
  - "AWS EMR/Glue/Athena docs; Azure Synapse docs; GCP Dataproc/BigQuery docs"
evidence_class: widely_accepted_practice
related: [dsci-07-pipelines, dsci-08-stream-batch, db-14-warehousing, db-13-olap-stores]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/09_big_data_architectures.md
document_type: document
last_reviewed: 2026-11-25
---

# Big Data Architectures

## 1. What Is Big Data

Big data refers to datasets too large or complex for traditional tools: volume (TBs–PBs), velocity (high-speed generation), variety (structured, semi-structured, unstructured). The "three Vs" framework; some add veracity and value.

The core challenge: single machines can't store or process this data; distributed systems are required.

## 2. The Hadoop Ecosystem

### 2.1 HDFS (Hadoop Distributed File System)

Distributed file system storing data across commodity servers:

- **Blocks**: files split into 128MB blocks; replicated 3× across nodes.
- **NameNode**: metadata manager (file→block mapping).
- **DataNode**: stores blocks; reports to NameNode.

Fault-tolerant, scalable; but disk-based and slow for iterative workloads.

### 2.2 YARN (Yet Another Resource Negotiator)

Cluster resource manager:
- **ResourceManager**: allocates resources across applications.
- **NodeManager**: per-node agent; runs containers.
- **ApplicationMaster**: per-application; manages tasks.

### 2.3 MapReduce

Batch processing model: map (filter/sort) → shuffle → reduce (aggregate). Disk-based; high latency; being replaced by Spark.

### 2.4 Hadoop Decline

Hadoop's complexity and disk-based processing led to Spark's rise. Hadoop remains in legacy systems and some managed services (EMR, HDInsight, Dataproc), but new projects favor Spark/cloud-native.

## 3. Apache Spark

In-memory distributed computing engine; dominant for big data processing.

### 3.1 Core Concepts

- **RDD (Resilient Distributed Dataset)**: immutable, distributed collection; lineage for fault tolerance.
- **DataFrame/Dataset**: tabular abstraction with schema; Catalyst optimizer.
- **Spark SQL**: SQL queries on DataFrames.
- **Spark Streaming**: micro-batch stream processing.
- **MLlib**: distributed machine learning.
- **GraphX**: graph processing.

### 3.2 Architecture

- **Driver**: coordinates job; builds execution plan.
- **Executors**: worker processes on cluster nodes; run tasks.
- **Cluster Manager**: YARN, Mesos, Kubernetes, or standalone.

### 3.3 Why Spark Won

- **In-memory**: 10–100× faster than MapReduce for iterative workloads.
- **Unified API**: batch, streaming, SQL, ML, graphs.
- **Ecosystem**: MLlib, GraphX, Structured Streaming.
- **Cloud-native**: runs on Databricks, EMR, Dataproc, Synapse.

## 4. Cloud-Native Big Data

### 4.1 Databricks

Spark-based lakehouse platform:
- **Spark**: distributed processing.
- **Delta Lake**: ACID tables on object storage.
- **Unity Catalog**: governance, lineage, access control.
- **MLflow**: experiment tracking, model registry.
- **Photon**: native query engine for faster SQL.

### 4.2 AWS

- **EMR**: managed Hadoop/Spark clusters.
- **Glue**: serverless ETL; Data Catalog; Spark jobs.
- **Athena**: serverless SQL on S3 (Presto-based).
- **Redshift**: data warehouse (columnar MPP).
- **SageMaker**: managed ML.

### 4.3 Azure

- **Synapse Analytics**: integrated analytics (Spark pools, SQL pools, pipelines).
- **Databricks**: Azure-native Databricks.
- **HDInsight**: managed Hadoop/Spark/Kafka.
- **Data Factory**: ETL/ELT orchestration.

### 4.4 GCP

- **Dataproc**: managed Hadoop/Spark clusters.
- **BigQuery**: serverless data warehouse (Dremel/Capacitor).
- **Dataflow**: stream/batch processing (Apache Beam).
- **Pub/Sub**: messaging; **Dataflow** for processing.

## 5. Data Organization Patterns

### 5.1 Medallion Architecture

Layered data refinement:
- **Bronze**: raw ingested data; append-only.
- **Silver**: cleansed, validated, conformed.
- **Gold**: aggregated, business-ready; dimensional models.

Each layer is tables in Delta/Iceberg; queries traverse via views.

### 5.2 Lambda Architecture

Batch layer (accurate, slow) + speed layer (approximate, fast) + serving layer (merge). Complex; being replaced by kappa/lakehouse.

### 5.3 Kappa Architecture

Treat all data as streams; replay from log for batch. Simpler; requires stream-native tools.

### 5.4 Lakehouse

ACID tables on object storage via table formats (Delta Lake, Iceberg, Hudi). Combines lake flexibility with warehouse guarantees: transactions, schema evolution, time travel, ACID.

## 6. Choosing an Architecture

| Factor | Hadoop | Spark | Cloud-Native | Lakehouse |
|---|---|---|---|---|
| Scale | TBs–PBs | TBs–PBs | PBs+ | PBs+ |
| Latency | High | Medium | Low–medium | Low–medium |
| Ops burden | High | Medium | Low | Low |
| Cost | Medium | Medium | Variable | Low (object storage) |
| Best for | Legacy, batch | General big data | Cloud-first teams | Modern analytics |

## 7. Summary

Big data architectures distribute storage and processing across clusters. Hadoop (HDFS, YARN, MapReduce) pioneered the space but is being displaced by Spark's in-memory engine and cloud-native platforms. Spark dominates general-purpose big data; cloud services (EMR, Glue, Synapse, Databricks, BigQuery) abstract infrastructure. Data organization patterns (medallion, lambda, kappa, lakehouse) structure data at scale. The trend: serverless, lakehouse-based, cloud-native architectures that reduce operational burden while scaling to petabytes.

## 8. Formal Foundations

### 8.1 The "Vs" Framework Made Precise

The three Vs are informal, but each has a measurable counterpart that drives architecture decisions:

- **Volume** is measured in bytes at rest and rows/records processed per unit time. A useful rule of thumb: once a dataset exceeds roughly the memory of a single machine (commonly 1–2 TB of hot data, or ~10^8–10^9 rows depending on row width), you must shard storage or stream processing across nodes. Volume alone does not force distribution — a 500 GB dataset fits on one large server — but it sets the ceiling on what "single-node" means.
- **Velocity** is the ingestion rate (events/second, MB/s) and the required freshness (latency budget: seconds, minutes, hours). Velocity is what forces *streaming* architectures: if data must be queryable within seconds of arrival, batch ETL that runs nightly is architecturally wrong regardless of volume.
- **Variety** is schema heterogeneity: structured tables, JSON/Avro/Parquet semi-structured payloads, images/audio/log text. Variety forces *schema-on-read* storage (data lakes, Parquet with schema evolution) rather than rigid warehouse tables alone.

Two further Vs are often added: **veracity** (noise, bias, trustworthiness of sources) and **value** (whether the data justifies the cost of storing and processing it). Veracity is a governance concern (see `10_quality_governance`); value is an economic filter — most big data projects fail because they store petabytes nobody queries.

### 8.2 Horizontal vs. Vertical Scaling

Every big data architecture is a choice between two scaling axes:

| | Vertical scaling (scale up) | Horizontal scaling (scale out) |
|---|---|---|
| Mechanism | Bigger machine: more RAM, cores, disk | More machines: shards/partitions |
| Cost curve | Superlinear — a 2× bigger server often costs >2× | Roughly linear — commodity hardware |
| Ceiling | Bounded by largest purchasable machine | Effectively unbounded |
| Failure mode | Single point of failure | Partial failures; needs replication/coordination |
| Examples | Single-node pandas, a large Postgres, Redshift RA3 nodes | HDFS, Spark, Cassandra, BigQuery |

Hadoop's core insight was that horizontal scaling on *commodity* hardware with *replication* could beat vertical scaling on expensive hardware. Modern cloud platforms soften this dichotomy: managed services give you near-linear scaling without operating the cluster yourself, at the cost of vendor lock-in and per-query pricing.

### 8.3 CAP and BASE in Big Data Stores

Distributed storage systems face the CAP theorem: under a network partition, a system must choose between **C**onsistency and **A**vailability. Big data stores typically choose availability and adopt **BASE** semantics (Basically Available, Soft state, Eventually consistent) rather than ACID. This is why:

- Kafka topics, Cassandra tables, and DynamoDB are eventually consistent by default.
- Data lakes have no transactions at all — which is precisely the gap lakehouse table formats (Delta, Iceberg, Hudi) were created to close.
- Pipeline correctness is enforced *outside* the storage layer: idempotent writes, exactly-once semantics in stream processors (Kafka Streams, Flink checkpoints), and reconciliation jobs.

## 9. Worked Example: From MapReduce to Spark

Consider the canonical word-count problem over a 10 TB corpus of web pages.

### 9.1 MapReduce Version

```python
# Mapper (runs on each input split)
def map(doc_id, text):
    for word in tokenize(text):
        emit(word.lower(), 1)

# Reducer (runs per key group after shuffle)
def reduce(word, counts):
    emit(word, sum(counts))
```

Execution flow:

1. **InputFormat** splits 10 TB into ~80,000 input splits of 128 MB each.
2. **Map tasks** run on DataNodes; each emits (word, 1) pairs, partitioned by hash into R reducer buckets and sorted on local disk.
3. **Shuffle** copies all map outputs to reducers over the network — for a vocabulary of ~10^8 distinct words this intermediate data can be several TB.
4. **Reduce tasks** sum counts per word and write output.

Because every intermediate result spills to local disk between stages, the job pays full disk I/O three times (map spill, shuffle transfer, reduce write). For word count this is tolerable; for iterative algorithms (PageRank, k-means with 50 iterations) it means re-reading and re-writing the dataset 50 times.

### 9.2 Spark Version

```python
lines = sc.textFile("hdfs://corpus/*.txt")
words = lines.flatMap(lambda l: l.lower().split())
counts = words.map(lambda w: (w, 1)).reduceByKey(lambda a, b: a + b)
counts.saveAsTextFile("hdfs://output/wordcount")
```

The logical plan is identical, but execution differs fundamentally:

- Data stays in executor JVM memory (or off-heap/serialized blocks) across stages; only the shuffle boundary crosses the network.
- Spark builds a **DAG** of stages separated by shuffles. Word count has one shuffle; the whole job is two stages, not MapReduce's rigid map-then-reduce.
- Fault tolerance is via **lineage**, not replication of intermediates: if an executor dies, Spark recomputes its partitions from the original RDD using the recorded lineage. This trades recompute time for simpler bookkeeping.
- `reduceByKey` pre-aggregates within each partition before shuffling (a *combiner* optimization MapReduce programmers had to add manually).

For iterative ML workloads, Spark's in-memory caching (`df.cache()` / `persist(StorageLevel.MEMORY_AND_DISK)`) means iteration 2–50 read from RAM rather than disk, which is where the oft-cited 10–100× speedup over MapReduce comes from.

### 9.3 The Shuffle Is the Real Cost

Both systems are bottlenecked by the same thing: **data movement**. A shuffle redistributes records across the network so that all records with the same key land on the same machine. Costs scale with the *size of shuffled data*, not the input size. Architecture-level mitigations:

- **Partition pruning**: read only needed columns/partitions (Parquet predicate pushdown, partition discovery).
- **Broadcast joins**: if one side of a join fits in memory, ship it to every executor instead of shuffling both sides.
- **Salting / skew handling**: a single hot key (e.g., a celebrity user ID) can create one giant partition; salting splits it into `key#salt` buckets reduced afterward.
- **Avoid shuffles**: `mapPartitions`, `foreachPartition`, or restructuring the algorithm to be map-side only.

## 10. Lakehouse Table Formats in Depth

The medallion pattern describes *how data is organized logically*; table formats describe *how it is stored physically*. Three formats dominate:

### 10.1 Delta Lake (Databricks)

- Transaction log in `_delta_log/` as JSON then Parquet files; each commit appends a log entry.
- Provides ACID via optimistic concurrency: writers check the log version at commit time and retry on conflict.
- Features: time travel (`VERSION AS OF`), schema enforcement and evolution, `MERGE` (upsert), change data feed, deletion vectors.
- Tightly integrated with Databricks/Spark; Delta has been adopted by other engines (Trino, Snowflake, Redshift can read Delta via integrations).

### 10.2 Apache Iceberg

- Table metadata in `metadata/` plus manifest lists and manifests; supports partition evolution (change partition scheme without rewriting data) — a genuine differentiator.
- Engine-agnostic: read/written by Spark, Flink, Trino, Presto, Hive, Snowflake, BigQuery (via integrations), Dremio.
- Strong snapshot isolation and hidden partitioning (partitioning is a physical detail hidden from queries).
- Became a top-level Apache project in 2019 after Facebook open-sourced it.

### 10.3 Apache Hudi

- Originated at Uber for incremental data pipeline ingestion; strong at **upserts and CDC** at scale.
- Two table types: Copy-On-Write (like Delta — rewrite files on update) and Merge-On-Read (write updates to a log file merged at read time — faster writes, slower reads).
- Indexing options (bloom filters, partition index, global index) to locate records fast during upserts.

| Feature | Delta Lake | Iceberg | Hudi |
|---|---|---|---|
| Primary strength | General-purpose lakehouse | Engine portability, partition evolution | Incremental upsert/CDC ingestion |
| Write model | Copy-on-write + deletion vectors | Copy-on-write | COW + Merge-on-Read |
| Partition evolution | Limited | Yes | Limited |
| Engine support | Spark-centric, growing | Broadest | Spark, Flink, Hive, Presto |
| Best fit | Databricks shops | Multi-engine, open lakehouse | Streaming ingestion pipelines |

### 10.4 Medallion Architecture Worked Example

An e-commerce clickstream pipeline on a lakehouse:

- **Bronze** (`bronze.events`): raw JSON click events appended by a streaming job (Kafka → Spark Structured Streaming → Delta append). No cleaning; just durable capture. Partitioned by `date` and `hour`.
- **Silver** (`silver.events_clean`): deduplicated (`dropDuplicates` on event ID), schema-validated (reject rows failing contract tests), enriched (session ID joined to user table), and stored as Parquet/Delta with `zorder`-style clustering on frequently-filtered columns.
- **Gold** (`gold.daily_revenue_by_region`): nightly aggregation joined with orders and dimensions; this is the table BI tools and analysts query. Registered in the catalog with an owner, SLA, and column descriptions.

The key architectural property: each layer is *immutable history* plus *current state*. Bronze is never updated; silver/gold are rebuilt or merged transactionally. Downstream consumers only ever read gold — a broken bronze feed cannot corrupt dashboards because silver's quality gates halt promotion.

## 11. Architecture Selection Heuristics

Practical decision rules, distilled:

1. **< ~100 GB, one team, batch only**: a single machine + pandas/Polars/Postgres is simpler and cheaper than any distributed system. Distributed systems tax you in operational complexity; don't pay it without need.
2. **~100 GB–10 TB, SQL-heavy analytics**: a managed warehouse (BigQuery, Redshift, Snowflake, Synapse) beats self-managed Hadoop/Spark on total cost of ownership for most teams.
3. **Iterative ML, graph, or streaming workloads at scale**: Spark (via EMR/Dataproc/Databricks/Synapse) is the default; its MLlib and Structured Streaming cover the common cases. For pure streaming with strict latency (<1s), Flink or Kafka Streams often beat Spark's micro-batch model.
4. **Multi-cloud or engine-agnostic strategy**: standardize on open table formats (Iceberg) over object storage (S3/GCS/Azure Data Lake) so you can swap engines without migrating data.
5. **Greenfield cloud-native team**: serverless-first — BigQuery/Dataflow (GCP), Redshift Serverless + Glue + Athena (AWS), or Synapse/Databricks (Azure) — minimizes cluster operations.
6. **Legacy Hadoop estate**: don't rewrite for fashion; migrate incrementally — move storage to object storage + table format first, then replace MapReduce jobs with Spark or SQL engines one pipeline at a time.

The recurring failure mode is choosing architecture by fashion rather than by workload shape: adopting Kubernetes + Spark + Kafka for a workload a managed warehouse handles in a SQL query. Match the tool to the velocity/volume/variety profile, and prefer managed services until operational evidence justifies self-management.

## 12. Exercises

1. **Shuffle sizing**: A Spark job joins a 2 TB fact table to a 50 GB dimension table on `customer_id`. Estimate whether a broadcast join is feasible given a 16 GB executor heap, and describe the alternative (sort-merge join) and its shuffle volume.
2. **HDFS economics**: With 3× replication and 128 MB blocks, what is the effective storage overhead of HDFS? How does this compare to erasure-coded HDFS (e.g., RS-6-3), and why did erasure coding become default for cold data?
3. **Medallion design**: Design bronze/silver/gold tables for a mobile app's event stream (install, session, purchase). Specify partitioning, quality gates between layers, and which layer each consumer should read.
4. **CAP application**: A retail checkout reads inventory counts from a distributed store during a partition between two regions. Argue whether the system should favor CP or AP semantics and what user-facing behavior results.
5. **Migration plan**: Outline a 4-step plan to migrate a legacy Hive-on-HDFS MapReduce estate to a lakehouse on object storage without a big-bang cutover.

## 13. Further Reading

- Zaharia et al., "Resilient Distributed Datasets: A Fault-Tolerant Abstraction for In-Memory Cluster Computing" (NSDI 2012) — the foundational Spark paper.
- Armbrust et al., "Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores" (PVLBD 2020).
- Apache Iceberg and Apache Hudi project documentation and design docs.
- "Designing Data-Intensive Applications" (Kleppmann, 2017) — chapters on distributed storage and stream processing are essential background for every architecture in this chapter.
- AWS/Azure/GCP official docs for EMR, Glue, Synapse, Dataproc, BigQuery — for current service capabilities, which change faster than textbooks.

## 14. Streaming Architecture Patterns

Batch and streaming are often presented as separate paradigms, but production systems blend them. The canonical streaming patterns:

### 14.1 Lambda (Revisited)
The lambda architecture runs every event through *both* a batch path (accurate, hours-late) and a speed path (approximate, seconds-late), merging at serving time. Its known defects: two codebases to maintain, approximation drift between layers, and operational complexity that caused many teams to abandon it. Where it survives: domains where approximate-then-correct is genuinely required (financial tick data, ad bidding).

### 14.2 Kappa (Revisited)

Kappa keeps a single stream-processing path and treats "batch" as replaying the retained log. Requirements that make or break it: the log must be retained long enough for full reprocessing (Kafka retention is typically days, not months — so a separate archive is usually still needed), and stream processing must be exactly-once or idempotent, because replays will re-emit results. Flink's checkpointing and Kafka Streams' EOS semantics are the enabling technologies.

### 14.3 The Modern Hybrid

Current practice converges on: **stream for ingestion and near-real-time features; batch for heavy historical computation and model training**; unify the *storage* layer via lakehouse tables so both paths write the same format. A typical architecture: Kafka → Flink/Spark Streaming → bronze Delta table (stream); nightly Spark/SQL jobs → silver/gold (batch); both readable by the same query engine. This gets lambda's freshness without its dual-codebase cost.

### 14.4 Exactly-Once and Idempotency

Stream processors promise "exactly-once" semantics, but the honest version is: *exactly-once processing with at-least-once delivery*. State is checkpointed; on failure, the job resumes from the last checkpoint and may reprocess a small window of events. Downstream correctness therefore requires idempotent sinks: writes keyed by event ID (`MERGE` in Delta/Iceberg, upsert in Cassandra) so replays update rather than duplicate. Designing for idempotency is cheaper than trying to make the transport perfectly reliable.

## 15. Cost and Operations Reality Check

Architecture diagrams hide the dominant cost driver: **data movement and idle capacity**. Practical observations:

- **Object storage is cheap; compute is expensive.** The lakehouse bet — park data in S3/GCS/Azure Blob and pay only for queries — inverts the Hadoop economics where you provisioned clusters and left them running.
- **Query engines bill per byte scanned.** Columnar formats (Parquet) plus partitioning and clustering determine whether a query costs cents or hundreds of dollars. A missing partition filter on a petabyte table is the classic cloud bill shock.
- **Idle clusters waste money.** Autoscaling, spot/preemptible instances for batch, and serverless query engines (Athena, BigQuery on-demand) address this; always-on GPU/CPU clusters need utilization dashboards.
- **Egress fees punish cross-cloud data movement.** Replicating a lakehouse across clouds for DR can cost more than the compute it protects; budget for it explicitly.
- **Observability is not optional.** At scale, the failure modes are silent: skewed partitions, stragglers, small-file problems (thousands of tiny Parquet files destroy query performance — compact regularly), and stale metadata caches.

## 16. Common Anti-Patterns

- **Big data for small data**: a 3-node Spark cluster processing 2 GB nightly. A single VM finishes faster and cheaper.
- **The data swamp**: a lake with no medallion structure, no catalog, no ownership — technically "a lakehouse" but functionally unusable. Format without governance is just files.
- **Premature Kappa**: adopting a single-stream-path architecture before the team has stream-processing expertise; lambda's complexity exists because real-time correctness is genuinely hard.
- **Vendor-managed everything**: using managed services for every layer produces a bill and a skills gap; self-manage the parts where you have differentiated needs, outsource the commodity.
- **Schema-on-read forever**: bronze can be schema-on-read; gold must be schema-on-write with enforced contracts, or downstream consumers inherit chaos.
