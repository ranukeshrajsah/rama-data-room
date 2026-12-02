---
id: db-12-nosql
title: "NoSQL Systems: Beyond the Relational Model"
domain: databases
subdomain: models
description: "The NoSQL movement and its data models: key-value stores, document databases, wide-column stores, graph databases, and the CAP theorem that motivated them. Covers consistency models (eventual, strong, causal), partitioning strategies, replication approaches, and the practical trade-offs that led to the polyglot persistence era."
abstract: "This treatise surveys the NoSQL landscape born from web-scale requirements. It explains the CAP theorem (partition tolerance is mandatory; choose consistency or availability), then examines each major model family: key-value (DynamoDB, Redis, Riak), document (MongoDB, Couchbase, DynamoDB Document), wide-column (Cassandra, HBase, Bigtable-derived), graph (Neo4j, Neptune, JanusGraph), and time-series (InfluxDB, TimescaleDB). For each, it covers data model, query capabilities, consistency options, partitioning/replication, and representative use cases. It closes with the convergence trend—NewSQL, multi-model databases, and the return of SQL semantics to distributed systems."
keywords: [NoSQL, key-value, document, wide-column, graph, CAP theorem, eventual consistency, DynamoDB, Cassandra, MongoDB]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Brewer — 'Towards Robust Distributed Systems', PODC 2000"
  - "Gilbert & Lynch — 'Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services', SIGACT 2002"
  - "DeCandia et al. — 'Dynamo: Amazon's Highly Available Key-value Store', SOSP 2007"
  - "Lakshman & Malik — 'Cassandra: A Decentralized Structured Storage System', OSDI 2010"
evidence_class: widely_accepted_practice
related: [db-01-foundations, db-02-relational-model, ds-09-consistency-models]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/12_nosql.md
document_type: document
last_reviewed: 2026-11-25
---

# NoSQL Systems: Beyond the Relational Model

## 1. The NoSQL Movement

By the mid-2000s, web-scale companies faced requirements relational databases couldn't meet: petabyte-scale data, global distribution, extreme write throughput, and sub-millisecond latency. They built custom systems—Google Bigtable, Amazon Dynamo, Facebook Cassandra—and shared the designs via papers. The "NoSQL" label (originally "No SQL" as in "not only SQL") captured the rejection of rigid relational schemas in favor of flexibility and scale.

NoSQL doesn't mean "no SQL ever"; it means "not *only* SQL"—the systems offer their own query languages and APIs, and many now support SQL-like interfaces. The movement is better understood as "the era of diverse data models for diverse workloads."

## 2. The CAP Theorem

Brewer's conjecture (2000), proved by Gilbert & Lynch (2002): in a distributed system, you can have at most two of three properties simultaneously:

- **Consistency**: every read sees the most recent write (linearizability).
- **Availability**: every request receives a response (not necessarily the latest).
- **Partition tolerance**: the system continues operating despite network partitions.

**Partition tolerance is not optional**—networks partition; you can't choose to not have partitions. So the real choice is **CP** (consistency over availability: refuse requests during partition) or **AP** (availability over consistency: serve stale data during partition).

CAP is about *during partitions*; outside partitions, systems can be both consistent and available. The theorem is often misinterpreted as "pick two of three" permanently; it's really "during a partition, pick consistency or availability."

### 2.1 Consistency Models

NoSQL systems offer a spectrum:

- **Strong consistency**: linearizable reads—every read sees latest write. Requires coordination (Paxos/Raft).
- **Eventual consistency**: if no new writes, all replicas eventually converge. Reads may be stale. Lowest latency.
- **Causal consistency**: reads respect causal order (if A caused B, B is visible after A). Middle ground.
- **Read-your-writes**: a client sees its own writes immediately (session guarantees).
- **Monotonic reads**: a client never sees older data than it saw before.

Dynamo-style systems let you tune per-operation: `ConsistencyLevel.QUORUM` (majority), `ONE` (any replica), `ALL` (all replicas). Cassandra similar: `ONE`, `QUORUM`, `ALL`, `LOCAL_QUORUM`.

## 3. Key-Value Stores

The simplest model: opaque values addressed by keys.

### 3.1 Amazon DynamoDB

- **Model**: partition key + optional sort key; items up to 400KB.
- **Consistency**: eventual or strong (per-request); global tables for multi-region.
- **Partitioning**: consistent hashing on partition key; automatic rebalancing.
- **Replication**: 3 AZs by default; leaderless with sloppy quorums.
- **Features**: streams (CDC), DAX (caching), TTL, global secondary indexes.
- **Use cases**: session stores, shopping carts, game state, high-velocity counters.

### 3.2 Redis

- **Model**: in-memory key-value with rich data types (string, hash, list, set, sorted set, stream, bitmap, hyperloglog).
- **Persistence**: RDB snapshots + AOF log.
- **Replication**: async/sync replication, Sentinel for HA, Cluster for sharding.
- **Use cases**: caching, leaderboards, pub/sub, rate limiting, queues.

### 3.3 Riak, etcd, Consul

- **Riak**: Dynamo-style, tunable consistency, multi-datacenter replication.
- **etcd**: Raft-based, strongly consistent, used for Kubernetes state.
- **Consul**: service discovery + KV + health checks.

## 4. Document Databases

Store self-describing documents (JSON/BSON) grouped in collections.

### 4.1 MongoDB

- **Model**: documents in collections; schema-less but typed; nested objects and arrays.
- **Query**: rich query language, aggregation pipeline, text search, geospatial.
- **Consistency**: single-document atomicity; multi-document transactions since 4.0 (snapshot isolation).
- **Sharding**: shard key determines distribution; `mongos` router.
- **Replication**: replica sets with primary/secondary; elections via Raft-like protocol.
- **Use cases**: content management, catalogs, user profiles, IoT data.

### 4.2 Couchbase

- **Model**: documents with key-value access + N1QL SQL-like query.
- **Consistency**: strong consistency for key-value ops; eventual for queries.
- **Architecture**: memory-first, shared-nothing; multi-dimensional scaling.
- **Use cases**: session stores, real-time analytics, gaming.

### 4.3 Amazon DocumentDB, Azure Cosmos DB

- **DocumentDB**: MongoDB-compatible on AWS; uses Aurora storage.
- **Cosmos DB**: multi-model (document, key-value, graph, column); tunable consistency (strong to eventual); global distribution with SLA.

## 5. Wide-Column Stores

Derived from Google Bigtable (2006 paper): sparse, multi-dimensional sorted maps.

### 5.1 Apache Cassandra

- **Model**: tables with partition key + clustering columns; rows are sparse.
- **Query**: CQL (SQL-like) but limited—no joins, no ad-hoc queries, requires knowing partition key.
- **Consistency**: tunable per operation (ONE to ALL); `QUORUM` for read+write majority.
- **Replication**: consistent hashing ring; replication factor RF; `LOCAL_QUORUM` for multi-DC.
- **Write path**: commit log → memtable → SSTable → compaction (leveled/size-tiered).
- **Use cases**: messaging (Netflix, Apple iMessage), time-series (Apple), high-write workloads.

### 5.2 Apache HBase

- **Model**: Bigtable on Hadoop; regions auto-split; column families.
- **Consistency**: strong per-row (via ZooKeeper + region servers); row-level atomicity.
- **Use cases**: Facebook messaging, OpenTSDB, large-scale sparse data.

### 5.3 ScyllaDB

- **Model**: Cassandra-compatible but C++/Rust, shared-nothing, lower latency.
- **Use cases**: real-time analytics, IoT, gaming leaderboards.

## 6. Graph Databases

Model data as nodes and edges; optimized for traversal.

### 6.1 Neo4j

- **Model**: property graph (nodes with labels, relationships with properties).
- **Query**: Cypher (declarative pattern matching), GDS library for graph algorithms.
- **Storage**: native graph storage (index-free adjacency); ACID transactions.
- **Use cases**: fraud detection, recommendation, knowledge graphs, social networks.

### 6.2 Amazon Neptune, JanusGraph

- **Neptune**: managed graph DB supporting property graph (Gremlin/ openCypher) and RDF (SPARQL).
- **JanusGraph**: open-source, scalable graph DB on Cassandra/HBase/Bigtable backends.

### 6.3 Graph vs Relational

Graph excels at variable-depth traversals (friends-of-friends, paths); relational excels at set operations and aggregates. Modern systems blur: PostgreSQL recursive CTEs, SQL/PGQ (SQL:2023), Apache AGE (PostgreSQL graph extension), Neo4j's relational projections.

## 7. Time-Series and Specialized Stores

- **InfluxDB**: purpose-built for time-series; TSM tree storage; Flux query language.
- **TimescaleDB**: PostgreSQL extension for time-series; hypertables auto-partition by time; continuous aggregates.
- **QuestDB**: high-performance time-series; SQL; vectorized execution.
- **Druid, Pinot**: real-time OLAP for event data; columnar + inverted index.

## 8. The CAP Theorem in Practice

CAP is often misunderstood. Real systems offer tunable consistency:

- **DynamoDB**: `ConsistentRead=true` for strong reads; default eventual.
- **Cassandra**: `ConsistencyLevel` per query: `ONE`, `QUORUM`, `ALL`, `LOCAL_QUORUM`.
- **MongoDB**: `writeConcern` (w:1, w:majority) and `readConcern` (local, majority, linearizable).
- **Cosmos DB**: five consistency levels from strong to eventual, per-account.

The practical question isn't "is this system CAP-compliant" but "what consistency do I need for this operation?" Most applications can tolerate eventual consistency for reads and require strong consistency only for critical writes.

## 9. Convergence: NewSQL and Multi-Model

The pendulum swung back: distributed SQL systems (Spanner, CockroachDB, TiDB, YugabyteDB, Google AlloyDB) offer ACID transactions and SQL semantics at scale, using Paxos/Raft for consensus and MVCC for concurrency. Multi-model databases (Cosmos DB, ArangoDB, OrientDB) support multiple data models on one engine.

The modern answer is often **polyglot persistence**: use the right tool for each data type—PostgreSQL for relational, Redis for cache, Elasticsearch for search, Neo4j for graph, InfluxDB for time-series—connected by events and APIs.

## 10. Model Selection Matrix

Choosing a data model is choosing an access pattern. The matrix below maps workload characteristics to the model that minimizes friction:

| Access pattern | Best model | Example systems | Anti-pattern |
|---|---|---|---|
| Key lookup, session/cache | Key-value | Redis, DynamoDB, Memcached | Complex queries, secondary indexes |
| Document CRUD, flexible schema | Document | MongoDB, Couchbase, Firestore | Cross-document joins, strict schema evolution |
| Time-series append, range scans | Column-family / TS | Cassandra, InfluxDB, TimescaleDB | Random access, updates |
| Relationship traversal (friends, fraud rings) | Graph | Neo4j, Neptune, JanusGraph | Bulk aggregation, tabular reporting |
| Full-text search, faceted filter | Inverted index | Elasticsearch, OpenSearch, Typesense | Transactional writes, strong consistency |
| Relational OLTP with joins | Relational | PostgreSQL, MySQL, SQL Server | Extreme write scale, flexible schema |
| Distributed SQL at scale | NewSQL | Spanner, CockroachDB, TiDB | Single-region latency, complex migrations |
| Vector similarity search | Vector/ANN | Pinecone, Weaviate, pgvector, Milvus | Exact match, transactional updates |

**Rule of thumb**: if your queries are "get by ID" or "scan by partition key", key-value wins. If they're "find documents matching criteria", document or search wins. If they're "traverse relationships", graph wins. If they're "join and aggregate", relational or columnar wins. If you're unsure, start relational—it has the most tooling and the hardest problems already solved—and move to a specialized store only when the relational model demonstrably fails your workload.

## 11. Consistency in Practice: Beyond CAP

CAP says pick two of three *during a partition*. In practice, partitions are rare; the real question is **what consistency do you give up during normal operation to buy availability and latency?** Modern NoSQL systems expose this as tunable knobs:

- **DynamoDB**: `ConsistentRead=true` for strongly consistent reads (costs 2× RCU), eventual by default. Writes are always quorum (W+R>N configurable via... actually DynamoDB uses leader + replicas; consistency is per-operation).
- **Cassandra**: `CONSISTENCY LEVEL` per query: `ONE`, `QUORUM` (majority), `ALL`, `LOCAL_QUORUM`. `QUORUM` reads+writes guarantee overlap if W+R>N. Tunable per workload—analytics can use `ONE`, financial writes `QUORUM`.
- **MongoDB**: replica sets with `writeConcern` (`w:1` vs `w:majority`) and `readConcern` (`local` vs `majority` vs `linearizable`). Transactions (since 4.0) provide snapshot isolation across documents but not across shards without caveats.
- **Redis**: single-threaded → strong consistency within a node; Sentinel/Cluster adds async replication → failover can lose writes (async) or block (wait for sync).
- **Couchbase**: `DurabilityLevel` and `Consistency` parameters per operation; `GET_AND_LOCK` for pessimistic concurrency.

The operational insight: **consistency is not a database property, it's a per-operation contract**. Design your API to make the consistency requirement explicit at each call site, not buried in database defaults.

## 12. Exercises

1. **Model selection.** For each scenario pick a model and justify: (a) IoT sensor telemetry at 1M points/sec; (b) user profiles with arbitrary custom fields; (c) fraud detection requiring "find all accounts connected to this one within 3 hops"; (d) product catalog with faceted search; (e) distributed ledger needing global ordering.

2. **Cassandra consistency.** Given a 5-node cluster with replication factor 3, compute which consistency level combinations guarantee read-your-writes and which can return stale data. Show the quorum math.

3. **MongoDB transactions.** Write a MongoDB transaction that transfers inventory between warehouses. Identify what guarantees it provides (snapshot isolation) and what it doesn't (cross-shard atomicity limits, performance cost).

4. **Polyglot architecture.** Design a system using 4 different data stores for an e-commerce platform. For each store, justify why a relational database would be a poor fit and what consistency guarantees you sacrifice.

5. **CAP in practice.** Research one real outage caused by a CAP trade-off (e.g., a DynamoDB global table lag, a Cassandra hinted-handoff backlog, a Redis failover data loss). Write a postmortem-style paragraph.

## 13. Summary

NoSQL systems emerged to solve problems relational databases couldn't: web-scale distribution, flexible schemas, extreme write throughput. The CAP theorem framed the consistency/availability trade-off; each model family optimized for different access patterns. Today, the boundaries blur—SQL returns to distributed systems, multi-model databases emerge, and polyglot persistence becomes the norm. The lesson: data model choice is a workload-driven decision, not a religious one.

## 14. Data Modeling Patterns in Practice

NoSQL modeling inverts relational practice: you design around **access patterns** (queries), not around entity normalization. The relational question "what entities exist?" becomes "what queries must be fast, and what shape makes each one a single partition scan?"

### 14.1 Single-Table Design (DynamoDB)

DynamoDB's model is deliberately minimal—partition key, optional sort key, item. Its power comes from **single-table design**: pack multiple entity types into one table, distinguished by a generic attribute, and use sort-key prefixes to support several access patterns without joins.

Consider an e-commerce schema with customers, orders, and order items. A naive three-table design requires three round trips to render an order history page. A single-table design:

```
PK (string)          SK (string)              attrs...
CUSTOMER#u123        PROFILE                  name, email
CUSTOMER#u123        ORDER#2024-11-15#o987    total, status
CUSTOMER#u123        ORDER#2024-11-15#o987#ITEM#1  sku, qty, price
ORDER#o987           META                     customer_id, placed_at
```

One `Query` on `PK=CUSTOMER#u123` with `SK begins_with ORDER#` returns the customer's order history; the item rows sort adjacent to their parent order. A second query on `PK=ORDER#o987` fetches order metadata for the order-detail page. The "join" is eliminated because related items are colocated in sort-key order. This is the DynamoDB idiom: **denormalize aggressively, access patterns drive keys**.

### 14.2 Cassandra Table Design

Cassandra (and wide-column stores generally) impose a stricter rule: **the partition key must be part of every query**. Queries that omit it fan out to all nodes—a "full scan" that is catastrophically slow. Modeling therefore centers on choosing partition keys that match access patterns and clustering columns that order rows within a partition.

```sql
-- Access pattern: "show me all events for sensor X, newest first, within a time window"
CREATE TABLE sensor_events (
  sensor_id   text,          -- partition key: one partition per sensor
  event_time  timestamp,     -- clustering column: rows sorted by time
  event_type  text,
  value       double,
  PRIMARY KEY ((sensor_id), event_time)
) WITH CLUSTERING ORDER BY (event_time DESC);
```

Here `sensor_id` groups all of one sensor's events into a single partition (stored together on one replica set), and `event_time DESC` makes "latest events" a cheap prefix read. But the same table cannot answer "all events of type ERROR across all sensors"—that requires a second table with a different partition key (`PRIMARY KEY ((event_type), event_time)`), a pattern called **query-driven table duplication**. Storage is cheap; query performance is not.

### 14.3 Partition Sizing

Wide-column partitions should hold roughly 10–100 MB. Oversized partitions cause hotspots (one node does all the work), slow compactions, and repair storms. If a partition grows too large, add a bucket component to the partition key: `PRIMARY KEY (((sensor_id, bucket)), event_time)` where `bucket = hash(event_id) % 16` spreads one logical sensor across 16 physical partitions. Queries then issue 16 parallel reads and merge client-side—a deliberate trade of read amplification for write distribution.

## 15. Replication, Hinted Handoff, and Anti-Entropy

### 15.1 Leaderless Replication Mechanics

Dynamo-style systems replicate each key to N nodes chosen by consistent hashing of the partition key (plus node tokens). Writes go to all replicas (or a quorum); reads contact replicas and reconcile versions. Because replicas can be temporarily unreachable, the system needs mechanisms for convergence:

- **Hinted handoff**: when replica B is down during a write to key K, the coordinator stores the write as a *hint* on a healthy replica A. When B returns, A delivers the hinted write. Hints expire after `hinted_handoff_timeout` (Cassandra default 3h) to prevent unbounded growth.
- **Read repair**: when a read contacts multiple replicas and finds divergent versions, the coordinator returns the newest and pushes the fresh copy to stale replicas—repair as a side effect of reads.
- **Anti-entropy repair**: periodic background jobs compare replicas and reconcile divergence that reads never touched. Cassandra uses **Merkle trees** (hash trees) per SSTable range: two replicas exchange root hashes, descend only into mismatched subtrees—O(log n) comparisons to find differing rows rather than O(n) full scans.
- **Sloppy quorum**: if the preferred replicas for a key are all down, write to the *next* N healthy nodes in the ring instead of failing. Availability over placement; the data migrates back via hints once the preferred replicas recover.

### 15.2 Version Vectors and Conflict Resolution

Without a leader, replicas need a way to order concurrent writes. Dynamo-style systems use **vector clocks / version vectors**: each write carries a map of (node → counter). Two writes are concurrent if neither's vector dominates the other; the system returns both (sibling writes) and the application or a Last-Writer-Wins (LWW) policy resolves them. LWW by timestamp is simple but loses data when clocks skew—Cassandra's default `LWW` on `USING TIMESTAMP` is explicit about this. Applications needing real conflict semantics must implement them (e.g., DynamoDB streams + application-level merge).

### 15.3 Worked Example: Hinted Handoff Timeline

Cluster RF=3: replicas for key K are nodes {A, B, C}. At t=0, B crashes. A write W arrives:

1. Coordinator writes W to A and C (2 of 3 replicas = QUORUM satisfied).
2. Coordinator stores hint on D (next healthy node in ring): "deliver W to B when it returns."
3. At t=10min, B restarts. Hinted handoff delivers W; D deletes the hint.
4. Meanwhile a read of K at `ConsistencyLevel.ONE` hitting B before recovery returns stale data—exactly the eventual-consistency window CAP predicts.

## 16. Additional Exercises

6. **Single-table design.** Design a DynamoDB table for a chat application supporting: (a) list a user's conversations, (b) list messages in a conversation newest-first, (c) find all conversations mentioning a user. Justify your key schema.

7. **Partition hotspot.** A Cassandra table keyed by `PRIMARY KEY ((tenant_id), event_time)` sees one tenant generating 10× the write volume of others. Propose two mitigations and their read-path costs.

8. **LWW data loss.** Two clients concurrently update the same DynamoDB item; one clock is 500ms fast. Trace what LWW does and describe an application-level strategy (version vectors, CRDT counters) that avoids silent loss.

9. **Merkle repair math.** A 1 TB SSTable is repaired via Merkle trees with 1 KB leaf nodes. Estimate comparisons needed if replicas diverge in 0.01% of rows vs a full scan.

## 17. Further Reading

- DeCandia et al., *Dynamo: Amazon's Highly Available Key-value Store* (SOSP 2007) — the foundational design paper.
- Lakshman & Malik, *Cassandra: A Decentralized Structured Storage System* (OSDI 2010).
- Gilbert & Lynch, *Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services* (SIGACT 2002) — the CAP proof.
- Vogels, *Eventually Consistent* (CACM 2009) — consistency-model taxonomy in practice.
