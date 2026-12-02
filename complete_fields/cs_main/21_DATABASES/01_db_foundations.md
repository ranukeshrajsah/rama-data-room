---
id: db-01-foundations
title: "Foundations of Database Systems"
domain: databases
subdomain: general
description: "An overview of database systems: what databases are, the layered architecture of a DBMS, major data models, and how the field evolved from hierarchical and network systems to the relational, NoSQL, and cloud-native systems of today."
abstract: "This treatise introduces database systems as structured, persistent, managed stores of data. It describes the canonical three-level architecture (external, conceptual, internal), the components of a database management system (storage manager, query processor, transaction manager, catalog), the principal data models (relational, document, key-value, column-family, graph, object), and the historical trajectory from CODASYL-era network databases through System R and Ingres to modern distributed and serverless engines. It closes with the forces—volume, velocity, variety—that drove the diversification of database technology."
keywords: [database, DBMS, data model, architecture, history, relational, NoSQL, storage]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources:
  - "Silberschatz, Korth, Sudarshan — Database System Concepts (various editions)"
  - "Garcia-Molina, Ullman, Widom — Database Systems: The Complete Book"
  - "Gray & Reuter — Transaction Processing: Concepts and Techniques"
  - "Codd (1970), 'A Relational Model of Data for Large Shared Data Banks', CACM"
evidence_class: widely_accepted_practice
related: [db-02-relational-model, db-11-nosql, db-14-warehousing]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/01_db_foundations.md
document_type: document
last_reviewed: 2026-11-24
---

# Foundations of Database Systems

## 1. What a Database Is

A database is an organized collection of data representing some aspect of the real world. A database management system (DBMS) is the software that creates, maintains, and provides controlled access to that collection. The pairing matters: a file of CSV rows is a database in the loosest sense, but without a DBMS there is no schema enforcement, no concurrency control, no recovery from crashes, and no declarative query language. The field of study is therefore really the study of DBMSs—systems software that mediates between applications and persistent data.

Two properties distinguish a "real" database from ad-hoc persistence:

- **Persistence with durability guarantees.** Data survives process crashes and power loss. This is achieved through write-ahead logging, checkpoints, and (in distributed systems) replication.
- **Shared, concurrent access with integrity.** Many users and applications read and write simultaneously while the system enforces constraints (uniqueness, referential integrity, types) and serializable-looking semantics.

## 2. Why Databases Exist: The Problems They Solve

Before databases, applications managed files directly. This produced well-documented pathologies:

1. **Data redundancy and inconsistency.** The same fact stored in multiple files drifts out of sync.
2. **Access difficulty.** New questions required new programs; ad-hoc queries were impossible without writing code.
3. **Integrity enforcement scattered in application code.** Constraints had to be re-implemented per application.
4. **Concurrency anomalies.** Two users updating the same record could interleave destructively (lost updates, torn reads).
5. **Atomicity failures.** A multi-step update (debit one account, credit another) could half-complete on crash.
6. **Security and authorization** had no central enforcement point.

A DBMS centralizes all of these concerns. Applications issue high-level declarations of intent ("give me all customers in region X who ordered in the last month") rather than procedures for retrieving bytes.

## 3. The Three-Level Architecture

The ANSI/SPARC model (1975) remains the conceptual backbone of database architecture:

- **External level (views).** Each user or application sees a tailored view—perhaps a subset of tables, renamed columns, or pre-computed joins. Views insulate applications from internal changes.
- **Conceptual level (schema).** The logical structure of the entire database: entities, attributes, relationships, constraints. This is where the relational model lives.
- **Internal level (physical schema).** How data is actually stored: file layouts, indexes, partitioning, compression, replication.

The mapping between levels lets the physical layer change (add an index, move to SSD, shard across machines) without touching applications. In practice, modern systems blur these levels—e.g., a materialized view physically stores what is conceptually a derived relation—but the separation of concerns persists in the code structure.

## 4. Anatomy of a DBMS

A production DBMS is typically organized into cooperating subsystems:

| Subsystem | Responsibility |
|---|---|
| Storage manager | Buffers pages between disk and memory; allocates file space; manages records and free space |
| Query processor | Parses SQL, validates, optimizes (cost-based), generates execution plans, executes |
| Transaction manager | Begins/commits/aborts transactions; schedules concurrent operations; guarantees atomicity |
| Recovery manager | Write-ahead logging, checkpoints, crash recovery (see treatise 09) |
| Catalog / data dictionary | Stores schema metadata: tables, columns, types, constraints, statistics |
| Concurrency control | Locks, timestamps, or MVCC to serialize or snapshot transactions |
| Access methods | Index structures: B+ trees, hash tables, bitmap indexes |
| Replication / distribution layer | Copies and partitions data across nodes (see 22_DISTRIBUTED_SYSTEMS) |

The query pipeline is worth tracing once in detail because it illustrates how declarative specifications become efficient imperative execution. SQL text is parsed into an abstract syntax tree, translated to a relational-algebra expression tree, optimized (join reordering, index selection, predicate pushdown, projection pruning), compiled into a physical plan (nested loops, hash joins, sort-merge joins), and executed by iterators or vectorized operators. Each stage discards degrees of freedom; by execution time the system has committed to specific algorithms.

## 5. Data Models

A data model defines how data is structured, what operations are legal, and what constraints hold. The major families:

**Relational.** Data in tables (relations) of tuples; access via declarative logic (SQL). Dominant for 50 years; the subject of treatises 02–05.

**Document.** Self-describing JSON/BSON documents grouped in collections. Natural for hierarchical, evolving data. Systems: MongoDB, Couchbase, Amazon DocumentDB.

**Key-value.** Opaque values addressed by keys. Maximum flexibility, minimal semantics. Systems: Redis, DynamoDB, RocksDB (embedded).

**Column-family / wide-column.** Sparse, multi-dimensional sorted maps partitioned by row key and column family. Systems: Cassandra, HBase, Bigtable-derived stores.

**Graph.** Nodes and edges as first-class objects; optimized for traversal queries. Systems: Neo4j, Amazon Neptune, JanusGraph.

**Time-series.** Optimized for append-mostly, timestamp-ordered data with time-range queries and downsampling. Systems: InfluxDB, TimescaleDB, QuestDB.

**Vector / embedding stores.** Approximate nearest-neighbor indexes over high-dimensional vectors. Systems: Pinecone, Weaviate, pgvector (an extension, not a separate model).

**Object / object-relational.** Objects with identity, inheritance, methods stored directly (ObjectStore, Versant historically; PostgreSQL's composite types and JSONB are partial realizations). Largely absorbed into other models.

The important theoretical point: each model is a *logical* structure; the same data can be represented in several models, and systems increasingly support multiple models on one storage engine (e.g., PostgreSQL with JSONB, Redis with RediSearch, Cassandra's CQL as a SQL veneer).

## 6. Historical Evolution

- **1960s — hierarchical and network.** IMS (IBM, tree-structured) and IDMS/CODASYL (graph-structured sets and pointers). Navigational access: programmers wrote explicit pointer-chasing code. Data independence was poor; schema changes were traumatic.
- **1970 — relational model.** Edgar Codd's CACM paper proposed representing all data as mathematical relations manipulated by declarative algebra. The key insight: separate the logical model from physical storage completely.
- **1970s — prototypes.** System R (IBM) proved SQL and cost-based optimization; Ingres (UC Berkeley) proved the query processor and B-tree indexing at scale; QUEL (Ingres) vs SQL (System R) competition settled on SQL as the standard language.
- **1980s — commercialization.** Oracle, DB2, Sybase, Informix. SQL standardization begins (SQL-86, SQL-92, SQL:1999 with objects/recursion, SQL:2003 with XML).
- **1990s — client-server, data warehouses.** Two-tier architectures; star schemas; OLAP engines (Essbase, later Apache Druid, ClickHouse).
- **2000s — NoSQL.** Web-scale companies (Google Bigtable 2006 paper, Amazon Dynamo 2007, Facebook Cassandra) rejected the relational model's constraints in exchange for availability and partition tolerance. The CAP theorem (2000 conjecture, 2002 proof by Gilbert & Lynch) formalized the trade-off.
- **2010s — NewSQL and convergence.** Spanner (2012), CockroachDB, TiDB re-combined SQL semantics with distributed scale. Columnar formats (Parquet, ORC) standardized the lakehouse.
- **2020s — cloud-native and disaggregated.** Storage-compute separation (Aurora, Snowflake, Neon), serverless databases, HTAP systems blending OLTP and OLAP.

## 7. The Forces That Shaped the Field

Three "Vs" drove diversification:

- **Volume.** Petabyte-scale analytics pushed columnar storage, distributed query engines (Spark, Trino, BigQuery), and compressed formats.
- **Velocity.** Streaming ingestion (Kafka, Pulsar) and real-time OLTP raised the importance of low-latency commit paths and log-based replication.
- **Variety.** Semi-structured JSON, graphs, vectors, and time-series data each motivated specialized engines; the modern answer is often a polyglot persistence strategy or a multi-model database.

## 8. Cross-Cutting Concerns

Every serious DBMS must answer the same questions regardless of model:

1. **How is data stored and found?** (Storage engines and indexing — treatises 05, 06.)
2. **How are concurrent updates made safe?** (Transactions, isolation, MVCC — treatises 07–10.)
3. **How does the system survive crashes?** (Recovery — treatise 09.)
4. **How does it scale beyond one machine?** (Distribution — treatise 11 and all of 22_DISTRIBUTED_SYSTEMS.)
5. **How is it operated?** (Administration, monitoring, tuning — treatise 15.)

## 9. Worked Example: Tracing One Query Through the Stack

It is instructive to follow a single SQL statement end to end, because every layer of the architecture participates. Suppose an orders table with 50 million rows and the query:

```sql
SELECT customer_id, SUM(amount)
FROM orders
WHERE order_date >= '2026-01-01'
GROUP BY customer_id
HAVING SUM(amount) > 1000;
```

**Step 1 — Client and wire protocol.** The application (psql, JDBC, a web ORM) serializes the statement text plus session state (transaction mode, isolation level, session variables) and sends it over a connection—TCP for PostgreSQL, a proprietary protocol for SQL Server, HTTP/2 for CockroachDB's SQL-over-HTTP gateway. The server authenticates the session, checks the catalog for the relation `orders`, and hands the text to the parser.

**Step 2 — Parse and analyze.** The parser produces an abstract syntax tree; the analyzer resolves names (`orders.amount` → column 4 of relation 42), infers types, and checks privileges against the catalog. Output: a validated parse tree. Nothing here touches data pages.

**Step 3 — Logical optimization.** The rewriter normalizes the tree into relational algebra: a projection over an aggregation over a selection over a scan. Rewrite rules fire: `HAVING SUM(amount) > 1000` becomes a selection *after* the aggregate; the `order_date` predicate is pushed down into the scan as a range condition; `customer_id` is projected early. Cardinality estimates from table statistics decide whether `GROUP BY` should use a hash aggregate or a sort-based aggregate.

**Step 4 — Physical planning.** The cost-based optimizer considers access paths: a sequential scan with a filter, a B+ tree range scan on `order_date`, or an index-only scan. It estimates I/O, CPU, and memory cost for each and picks, say, an index range scan feeding a hash aggregate. The chosen plan is compiled into an execution tree of iterator operators: `IndexScan → Filter → HashAggregate → Result`.

**Step 5 — Execution.** Operators pull rows lazily: the index scan fetches leaf pages through the buffer pool (treatise 06), the hash table for `customer_id` grows in memory (or spills), and rows satisfying the HAVING predicate are emitted. If the statement runs inside a transaction, every page read is logged implicitly via WAL only on *writes*; reads may take MVCC snapshots (treatise 10).

**Step 6 — Commit.** On `COMMIT`, the transaction manager appends a commit record to the WAL, fsyncs it, and releases locks. From the application's perspective the result set was already streamed; durability is retroactively guaranteed by the log.

This trace shows why a "slow query" can be slow at any of six distinct layers—network, parsing, planning, buffer-pool misses, CPU-bound aggregation, or commit fsync—and why `EXPLAIN` only illuminates layers 3–5.

## 10. The DBA's View: What Operating a Database Actually Means

The preceding sections describe the machine; this one describes its operation, because databases spend most of their lives being *run*, not designed. A database administrator (DBA) or, in modern parlance, a platform/data engineer, owns a recurring set of duties:

- **Capacity planning.** Growth is rarely linear. A table at 80% of its tablespace triggers partitioning or archival long before it fills; index size often exceeds table size for wide secondary indexes; WAL volume can exceed data-change volume by an order of magnitude under heavy update workloads because every update writes both a data page and a log record.
- **Backup and restore drills.** A backup that has never been restored is a hypothesis, not a guarantee. Production organizations schedule restore tests quarterly; treatise 15 develops the full backup/restore/PITR machinery.
- **Patch and upgrade windows.** Major-version upgrades are projects, not events: extension compatibility, plan regression (new optimizer statistics can change plans catastrophically), and replication topology all need rehearsal. Blue/green or logical-replication-based upgrades reduce downtime from hours to minutes.
- **Security posture.** Encryption at rest (TDE or filesystem-level), encryption in transit (TLS), role-based access with `pg_roles`-style privilege audit, row-level security for multi-tenant schemas, and audit logging of DDL. The catalog itself is a security boundary: `pg_authid`, `mysql.user`, and their equivalents store credentials and must be hardened.
- **Performance baselines.** Without a recorded baseline—p50/p95/p99 latency per query class, buffer-pool hit ratio, checkpoint frequency, lock-wait time—"the database is slow" is unactionable. Modern observability stacks (Prometheus exporters, `pg_stat_statements`, OpenTelemetry spans around query execution) turn anecdotes into regressions with owners.
- **Cost governance.** In cloud deployments the database is often the largest single line item. Reserved capacity, right-sized instances, and storage-tiering decisions are continuous, not one-time.

The meta-lesson: the DBMS abstracts storage and concurrency brilliantly, but it cannot abstract *operations*. Every abstraction leaks somewhere—usually at 3 a.m. during a failover—and the treatise's remaining sections exist to make the leaks predictable.

## 11. Exercises

1. **Architecture mapping.** Pick a real application you know. Identify which subsystems of Section 4 it exercises most heavily (e.g., a read-heavy dashboard stresses the buffer pool and optimizer; a payment ledger stresses the transaction manager and recovery manager). Justify your ranking with one concrete failure mode each subsystem prevents.

2. **Model classification.** For each of the following data shapes, name the most natural data model and one system that implements it, then argue whether a second model could serve: (a) a social network's friend graph; (b) session state for a shopping cart; (c) minute-resolution CPU metrics from 10,000 hosts; (d) product catalog with deeply nested variants.

3. **Pipeline trace.** Write a SQL query of your choice and describe, in the six-step format of Section 9, what happens when it executes. Identify at which step a missing index would first cause harm, and at which step a bad table statistic would cause harm.

4. **Historical analysis.** Choose one milestone from Section 6 (e.g., the 2006 Bigtable paper) and explain in one paragraph what problem the relational status quo could not solve at that scale, and which abstraction the new system gave up in exchange.

5. **Design question.** A startup stores user profiles as JSON documents in MongoDB and order history in PostgreSQL. Using the "polyglot persistence" discussion, argue for or against consolidating on a single multi-model database. Address operational cost, consistency guarantees, and hiring/skill concerns.

## 12. Further Topics: Database Theory Beyond the Engine

The preceding sections describe the DBMS as engineered artifact. The theoretical superstructure that makes the engineering principled deserves its own sketch, because it is what separates "database knowledge" from "SQL familiarity."

**Normalization theory.** Codd's later work (1971–72) decomposed relations to eliminate update anomalies. A relation is in first normal form (1NF) when attributes are atomic; second normal form (2NF) when every non-key attribute depends on the *whole* key, not part of it; third normal form (3NF) when non-key attributes depend only on the key, not on each other. Boyce-Codd normal form (BCNF) tightens 3NF for relations with multiple candidate keys. The dependency vocabulary—functional dependencies, multivalued dependencies, join dependencies—formalizes "this fact is stored in one place." Over-normalization is not free: it multiplies joins and can hurt read performance, which is why warehouses deliberately denormalize into star schemas while OLTP systems normalize.

**Query equivalence and the optimizer's license.** The optimizer may reorder joins, push selections, eliminate redundant projections, and substitute equivalent expressions *only because* relational algebra has provable equivalence laws. Commutativity and associativity of natural join (with care for nulls and duplicates), the pushdown rules $\sigma_\theta(r \bowtie s) \equiv \sigma_\theta(r) \bowtie s$ when $\theta$ mentions only $r$, and the idempotence of double negation are the rewrite rules that make the search space tractable. When SQL's three-valued logic or bag semantics violate a pure-algebra law, the optimizer must restrict the rewrite—a subtle source of "the optimizer did something unexpected" bugs.

**Concurrency theory.** The schedule-based definitions—conflict serializability, view serializability, recoverability—were covered in treatise 07. The deeper results: two-phase locking is *necessary and sufficient* for conflict serializability among "honest" schedules; rigorous two-phase locking additionally guarantees cascadelessness and recoverability. Timestamp ordering is an alternative that avoids deadlock but can abort transactions unnecessarily. Certification (checking a transaction's read/write sets at commit) trades concurrency for simple reasoning. Each mechanism embodies a different point in the design space of "how much coordination is needed to make concurrency safe."

**Theoretical limits.** First-order logic without recursion cannot express transitive closure—this is why `WITH RECURSIVE` was added, and why graph reachability historically required procedural code. Data complexity of safe relational calculus queries is in PTIME, but expression complexity grows with quantifier alternation—why deeply nested `EXISTS`/`NOT EXISTS` chains can produce catastrophic plans. These limits are not academic trivia; they explain why certain queries are fast, why others require workarounds, and why the optimizer sometimes gives up and picks a "least bad" plan.

**The catalog as source of truth.** Every DBMS maintains a data dictionary—system tables describing tables, columns, types, constraints, indexes, grants, and statistics. This catalog is itself stored in the database (queryable via `information_schema`, `pg_catalog`, `sys.*`), which means the DBMS is self-describing: the query processor consults the same structures a DBA queries. Corruption or inconsistency in the catalog is catastrophic; backups must include it, and upgrades must migrate it transactionally.

## 13. Summary

A database system is a layered machine for turning declarative intent into durable, concurrent, correct execution. The relational model remains the intellectual center of the field—its algebra, its transaction theory, and its query optimization are the vocabulary in which all database systems, including graph and vector stores, are described. The subsequent treatises in this section develop each layer: the relational model and SQL (02, 03), the query engine (04), storage and indexing (05, 06), transactions and recovery (07–10), distributed transactions (11), the non-relational families (12, 13, 16), the analytics stack (14), and operations (15).
