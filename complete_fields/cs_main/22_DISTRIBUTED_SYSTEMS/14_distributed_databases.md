---
id: ds-14-distributed-databases
title: "Distributed Databases: NewSQL and Beyond"
domain: distributed-systems
subdomain: databases
description: "Distributed databases that combine SQL semantics with horizontal scalability: NewSQL systems (Spanner, CockroachDB, TiDB, YugabyteDB), their architectures (consensus-based replication, distributed transactions, MVCC), CAP trade-offs, and how they differ from both traditional RDBMS and NoSQL systems."
abstract: "This treatise examines NewSQL—distributed databases that provide ACID transactions and SQL semantics at scale. It covers Spanner (Google's globally-distributed database using Paxos and TrueTime), CockroachDB (Raft-based, PostgreSQL-compatible), TiDB (TiKV + PD + TiDB architecture), and YugabyteDB (Cassandra + PostgreSQL hybrid). For each, it examines architecture, consistency guarantees, partitioning/sharding, distributed transactions, and performance characteristics. It contrasts NewSQL with traditional RDBMS (single-node, vertical scaling) and NoSQL (BASE, flexible schema), and discusses when NewSQL is appropriate versus alternatives."
keywords: [NewSQL, Spanner, CockroachDB, TiDB, YugabyteDB, distributed database, ACID, horizontal scaling]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Corbett et al. — 'Spanner: Google's Globally-Distributed Database', OSDI 2012"
  - "CockroachDB documentation; TiDB documentation; YugabyteDB documentation"
  - "Stonebraker — 'The Case for NewSQL', Blog 2011"
evidence_class: widely_accepted_practice
related: [ds-05-consensus, ds-07-distributed-transactions, db-12-nosql, db-11-distributed-transactions]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/14_distributed_databases.md
document_type: document
last_reviewed: 2026-11-25
---

# Distributed Databases: NewSQL and Beyond

## 1. The NewSQL Movement

NewSQL emerged to combine the best of both worlds:
- **Traditional RDBMS**: ACID transactions, SQL, strong consistency—but single-node or limited scaling.
- **NoSQL**: horizontal scalability, high availability—but weak consistency (BASE), limited query language.

**NewSQL**: ACID transactions + SQL + horizontal scalability. Examples: Spanner, CockroachDB, TiDB, YugabyteDB, VoltDB, MemSQL (SingleStore).

## 2. Spanner

Google's globally-distributed database, described in OSDI 2012.

### 2.1 Architecture

- **Data model**: relational (tables, SQL); interleaved tables for locality.
- **Partitioning**: directory-based; hierarchical key ranges; splits/merges automatically.
- **Replication**: Paxos groups per span (data partition); each span has replicas across zones/regions.
- **Consistency**: **external consistency** (linearizability) via TrueTime.
- **Transactions**: distributed; two-phase commit for cross-span; snapshot isolation for single-span.

### 2.2 TrueTime

Spanner uses **TrueTime**: a clock API that returns time intervals `[earliest, latest]` guaranteed to contain absolute time. Uses atomic clocks + GPS. Enables **external consistency**: transactions appear to execute in real-time order globally.

```sql
-- Spanner SQL
BEGIN TRANSACTION;
UPDATE accounts SET balance = balance - 100 WHERE id = 'alice';
UPDATE accounts SET balance = balance + 100 WHERE id = 'bob';
COMMIT;
```

### 2.3 Performance

- **Throughput**: ~10K–100K tx/sec per region.
- **Latency**: ~1–10ms within region; ~50–100ms cross-region.
- **Availability**: 99.999% SLA; automatic failover.

### 2.4 Use Cases

- Google internal: Gmail, Drive, Ads, YouTube metadata.
- Cloud Spanner: managed service on GCP.

## 3. CockroachDB

Open-source NewSQL, PostgreSQL-compatible.

### 3.1 Architecture

- **Storage**: Raft-based replicated key-value store (Pebble, RocksDB fork).
- **Partitioning**: range-based; ranges split/merge automatically (default 512MB).
- **SQL layer**: PostgreSQL wire protocol; SQL parser/planner/optimizer.
- **Transactions**: distributed; timestamp-based ordering; serializable isolation.
- **Consistency**: serializable (strongest); uses HLC (Hybrid Logical Clocks) for ordering.

### 3.2 Key Features

- **PostgreSQL compatibility**: wire protocol, SQL dialect, drivers.
- **Automatic rebalancing**: ranges split/merge; replicas moved for load balancing.
- **Geo-partitioning**: pin data to regions for compliance/latency.
- **Change data capture**: emit change events for downstream systems.

### 3.3 Performance

- **Throughput**: ~10K–100K tx/sec per cluster.
- **Latency**: ~5–20ms within region; ~50–200ms cross-region.
- **Scalability**: linear to ~100 nodes; tested to thousands.

## 4. TiDB

Open-source NewSQL from PingCAP; MySQL-compatible.

### 4.1 Architecture

- **TiDB**: SQL layer; stateless; handles queries, transactions.
- **TiKV**: distributed key-value store; Raft-based; regions (256MB default).
- **PD (Placement Driver)**: cluster manager; region scheduling, TSO (timestamp oracle), load balancing.

### 4.2 Key Features

- **MySQL compatibility**: wire protocol, SQL dialect.
- **Horizontal scaling**: stateless TiDB; TiKV scales independently.
- **HTAP**: TiFlash columnar replicas for analytics.
- **Distributed transactions**: Percolator-style; timestamp-based.

### 4.3 Performance

- **Throughput**: ~100K–1M tx/sec for simple queries.
- **Latency**: ~1–10ms within region.

## 5. YugabyteDB

Open-source NewSQL; Cassandra + PostgreSQL hybrid.

### 5.1 Architecture

- **YugabyteDB**: PostgreSQL-compatible SQL layer.
- **YB-TServer**: storage node; DocDB (document store) with Raft replication.
- **YB-Master**: cluster management; tablet splitting/merging.

### 5.2 Key Features

- **PostgreSQL compatibility**: wire protocol, SQL dialect, extensions.
- **Multi-model**: SQL + Cassandra-compatible CQL.
- **Geo-distribution**: x-region replication; geo-partitioning.

## 6. Comparison

| Feature | Spanner | CockroachDB | TiDB | YugabyteDB |
|---|---|---|---|---|
| SQL dialect | GoogleSQL | PostgreSQL | MySQL | PostgreSQL/Cassandra |
| Consensus | Paxos | Raft | Raft | Raft |
| Consistency | External (TrueTime) | Serializable (HLC) | Snapshot | Serializable |
| Partitioning | Directory | Range | Range | Range |
| License | Proprietary (GCP) | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Deployment | GCP managed | Self-hosted/cloud | Self-hosted/cloud | Self-hosted/cloud |
| Scale | Global | Regional/multi-region | Regional | Multi-region |

## 7. NewSQL vs Alternatives

### 7.1 vs Traditional RDBMS

- **Scaling**: NewSQL scales horizontally; RDBMS scales vertically.
- **Availability**: NewSQL tolerates node failures; RDBMS needs manual failover.
- **Latency**: NewSQL has coordination overhead; RDBMS faster for single-node.
- **Cost**: NewSQL more complex; RDBMS simpler for small workloads.

### 7.2 vs NoSQL

- **Consistency**: NewSQL provides ACID/serializable; NoSQL provides eventual/BASE.
- **Query language**: NewSQL supports SQL; NoSQL has custom languages.
- **Schema**: NewSQL enforces schema; NoSQL flexible.
- **Use cases**: NewSQL for transactions; NoSQL for high-velocity, flexible-schema data.

## 8. Distributed Transactions in NewSQL

NewSQL systems implement distributed transactions internally:

- **Timestamp ordering**: assign timestamps; order operations; detect conflicts.
- **Two-phase commit**: for cross-partition transactions.
- **MVCC**: versioned storage for snapshot isolation.
- **HLC (Hybrid Logical Clocks)**: combine physical and logical clocks for ordering without TrueTime.

## 9. When to Use NewSQL

- **Need SQL + scale**: relational queries at scale.
- **Strong consistency**: serializable/external consistency required.
- **Global distribution**: multi-region with low latency.
- **ACID transactions**: financial, inventory, order management.

Alternatives:
- **Single-node RDBMS**: if data fits on one machine.
- **NoSQL**: if eventual consistency acceptable, schema flexibility needed.
- **Polyglot**: multiple specialized stores for different data types.

## 10. Summary

NewSQL brings SQL semantics and ACID transactions to distributed scale. Spanner pioneered with TrueTime and Paxos; CockroachDB, TiDB, YugabyteDB offer open-source alternatives with Raft. They solve the "SQL doesn't scale" problem but add complexity and coordination overhead. Choose NewSQL when you need relational queries, strong consistency, and horizontal scalability—and accept the operational complexity that comes with distributed systems.

## 11. The Clock Problem: TrueTime vs. HLC vs. NTP

Distributed transactions need a way to *order* operations across nodes. This reduces to a clock problem, and each NewSQL system answers it differently:

### 11.1 TrueTime (Spanner)

TrueTime exposes `TT.now()` returning an interval `[earliest, latest]` guaranteed to contain absolute time, with uncertainty $\varepsilon$ typically ~7 ms (GPS + atomic clocks). Commit-wait protocol: a transaction picks commit timestamp $s$ greater than $TT.now().latest$; the coordinator waits until $TT.after(s)$ is true (i.e., $s$ is definitely in the past) before acknowledging. This yields **external consistency**: if transaction $T_1$ commits before $T_2$ starts (in real time), $T_1$'s timestamp < $T_2$'s, so serialization order matches real-time order globally. The cost: every commit waits out the uncertainty window ($\sim \varepsilon$, single-digit ms) and TrueTime hardware is unavailable outside Google's datacenters—Cloud Spanner is the only TrueTime deployment.

### 11.2 Hybrid Logical Clocks (CockroachDB)

HLC combines physical time with a logical counter: each node keeps `physical, logical` pairs; on event, `logical` increments if `physical` hasn't advanced, else resets to 0 with new `physical`. Clocks are exchanged and merged via max. HLC preserves *causality* (if $a \to b$ then $HLC(a) < HLC(b)$) but does **not** provide external consistency—a node's clock can drift arbitrarily far ahead, so timestamps don't reflect real time. CockroachDB compensates with uncertainty intervals and read restarts: a read at timestamp $t$ must check whether any committed write has a timestamp in $[t - \text{maxOffset}, t]$; if so, restart the read at a later timestamp. Max clock offset is configured (default 500 ms) and enforced via NTP monitoring.

### 11.3 TSO (TiDB)

TiDB centralizes timestamp allocation in PD (Placement Driver): a monotonic timestamp oracle hands out strictly increasing timestamps cluster-wide. This sidesteps clock sync entirely—PD is the single source of ordering—but makes PD a critical dependency (mitigated by PD's own Raft replication and TSO batching/failover). TiDB transactions use Percolator-style two-phase commit with these oracle timestamps.

**Comparison:** TrueTime gives the strongest guarantee (external consistency) at hardware cost; HLC is fully software but pays in read restarts and bounded clock offset assumptions; centralized TSO is simplest but concentrates ordering in one service. All three implement *some* form of commit protocol on top; the clock choice determines the consistency ceiling.

## 12. Distributed Transactions: Mechanics

NewSQL transactions span ranges/nodes; the internals matter:

### 12.1 Timestamp-ordered concurrency control

Most systems order operations by timestamp and detect conflicts at commit:

- **Write skew prevention:** CockroachDB's serializable isolation tracks read *and* write timestamps per key (intent writes + read timestamps in a transaction record). A commit whose read timestamp is below a newer committed write's timestamp must restart or push the conflicting transaction forward—this is what prevents write skew that snapshot isolation alone allows.
- **MVCC storage:** every write creates a new version keyed `(key, timestamp)`; reads at timestamp $t$ see the latest version $\le t$. Old versions are garbage-collected once no active transaction can read them. MVCC gives snapshot reads "for free" and makes restarts cheap (re-read at a new timestamp against immutable versions).

### 12.2 Two-phase commit across ranges

For transactions touching multiple ranges, the coordinator:

1. **Prepares** each participant: writes intent records (locks) at the transaction's timestamp; participants vote yes/no.
2. If all vote yes, coordinator writes a **commit record** (the decision point) and asynchronously resolves intents.
3. If any votes no, writes an **abort record**.

The commit record is the atomicity hinge: even if the coordinator crashes after writing it, participants resolve intents by checking for the record—transactions always complete as committed or aborted, never half. The cost is latency: cross-range transactions pay ~2 RTTs plus contention on intent resolution. This is why NewSQL docs universally advise keeping transactions small and single-region.

### 12.3 Percolator-style commit (TiDB)

TiDB adapts Google's Percolator: the transaction's primary key's lock records the decision; secondaries check the primary before committing. Prewrite locks all keys; commit resolves locks, checking primary status. This avoids a separate coordinator log but makes the primary key a hotspot for large transactions—another reason transactions should be small.

## 13. Worked Example: Transfer Across Ranges

```sql
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE id = 'alice';  -- range A
UPDATE accounts SET balance = balance + 100 WHERE id = 'bob';    -- range B (different range!)
COMMIT;
```

**CockroachDB execution:** coordinator node opens txn at timestamp $t$ (HLC). Both UPDATEs write intent records (locks) on their respective ranges' Raft groups. On COMMIT, a 2PC prepare collects votes from both ranges; if both succeed, commit record written, intents resolved asynchronously. If 'bob' had a newer committed write, the txn may be pushed to a later timestamp and retried (transparent restart). From the client's view: serializable, atomic, possibly slow (~10–50 ms cross-range).

**What could go wrong (and the fix):** coordinator crashes mid-commit → intents remain locked; other txns encountering the intent check the txn record, see no commit record, and the transaction is treated as pending until the coordinator's epoch expires and an abort is written. Locks auto-resolve; no manual intervention. This is the "transaction recovery" path every NewSQL implements internally.

## 14. Partitioning and Data Placement in NewSQL

NewSQL systems inherited and improved on the sharding lessons of Section (sharding treatise):

- **Range-based auto-splitting:** CockroachDB and TiDB split ranges/regions at ~size thresholds (256 MB–512 MB default) or hot-spot detection. Splits are cheap (metadata operation—data doesn't move physically until rebalanced).
- **Leaseholders / leaders:** each range has a Raft leader (leaseholder in CRDB) that serves reads/writes; followers replicate. Read-heavy workloads can be served by follower reads at a bounded staleness (`AS OF SYSTEM TIME` in CRDB, stale reads in TiDB) — trading freshness for latency.
- **Placement policies:** replicas can be pinned to regions/zones for latency or compliance (CRDB localities, TiDB placement rules, Yugabyte placement policies). Geo-partitioning puts each row's replicas in a chosen region—essential for GDPR-style data residency.
- **Hot range problem:** sequential keys (auto-increment IDs, timestamps) create a hot range that splits but stays hot because all *new* writes target the right edge. Fix: use UUIDv7/ULID keys or hash-sharded index prefixes to spread writes while keeping reads indexable.

## 15. Comparison Table: Deep Dive

| Dimension | Spanner | CockroachDB | TiDB | YugabyteDB |
|---|---|---|---|---|
| Consensus | Paxos (per span) | Raft | Raft (TiKV) | Raft (YB-TServer) |
| Timestamp source | TrueTime intervals | HLC + max offset | PD TSO oracle | HLC |
| Isolation | External consistency | Serializable | Snapshot (SI) | Serializable (SI default) |
| SQL dialect | GoogleSQL / PostgreSQL-compat | PostgreSQL | MySQL | PostgreSQL + CQL |
| Cross-region write latency | ~commit-wait + RTT | ~2PC + uncertainty | ~2PC via PD | ~2PC + Raft |
| Follower reads | Yes (bounded staleness) | `AS OF SYSTEM TIME` | Stale reads (tiDB) | YSQL follower reads |
| HTAP/analytics | BigQuery integration | — (CockroachDB lacks columnar) | TiFlash | YSQL analytics |
| Ops complexity | Lowest (managed) | Medium | Medium (3 components) | Medium |

## 16. NewSQL vs. Cloud-Native Alternatives

The landscape has evolved beyond pure NewSQL:

- **Aurora/DynamoDB-style managed:** Aurora PostgreSQL gives strong consistency and ACIS via the storage layer's quorum rather than distributed SQL; DynamoDB offers predictable single-digit-ms latency with per-key transactions. Choose managed services when operational overhead is the binding constraint.
- **HTAP hybrids:** TiDB (TiFlash), Snowflake/BigQuery (separation of storage/compute), and Databricks blur OLTP/OLAP—relevant when analytical queries would otherwise hammer the OLTP cluster.
- **Serverless NewSQL:** Neon, CockroachDB Serverless, TiDB Serverless offer scale-to-zero pricing; useful for dev/staging and bursty workloads, with cold-start and connection-model caveats.
- **When NewSQL is wrong:** single-region, sub-100GB datasets on one good machine; workloads needing schema-less flexibility (document stores); extreme write throughput where even NewSQL coordination is too costly (some time-series/queue workloads); or when your team lacks the operational maturity for a distributed system—complexity is the hidden cost.

## 17. Exercises

1. **Clock analysis.** A CockroachDB cluster has max clock offset 500 ms. A read at timestamp $t$ encounters a write committed at $t - 300$ ms on another node. Explain whether the read restarts and why; repeat for a write at $t - 600$ ms.
2. **Commit-wait math.** Spanner's TrueTime uncertainty is 7 ms. Estimate the added commit latency vs. a system with zero uncertainty, and explain why read-only transactions can avoid commit-wait entirely (snapshot reads at `TT.now().latest`).
3. **Hot range diagnosis.** A TiDB table using auto-increment primary keys shows one region at 10× the average CPU. Propose two schema-level fixes and one cluster-level fix, with trade-offs.
4. **2PC trace.** Trace a transaction updating keys on three TiKV regions through Percolator prewrite/commit; identify the primary key's role and what happens if the client crashes after prewrite but before commit.
5. **Design decision.** Choose between CockroachDB, TiDB, and Aurora PostgreSQL for: (a) a multi-region fintech ledger, (b) a MySQL-shop migrating to distributed, (c) a SaaS app that wants managed Postgres with minimal ops. Justify each with consistency, dialect, and ops criteria.

## 19. Schema Design for Distributed SQL

Designing schemas for NewSQL differs from single-node design in ways that determine whether you get scale or pain:

- **Primary key choice is partitioning choice.** The primary key (or index in some systems) determines range boundaries. Sequential keys → hot right edge; UUIDs → perfect spread but index-unfriendly; composite keys `(tenant_id, entity_id)` → tenant-locality with reasonable spread. CockroachDB docs explicitly recommend UUIDv4/ULID-style keys or hash-sharded prefixes for write-heavy tables.
- **Secondary indexes are distributed too.** A secondary index entry lives on whatever range its key hashes to—often a *different* range than the row. Writes therefore touch multiple ranges (row range + each index range), multiplying write latency and contention. Fewer, well-chosen indexes matter more than on a single node.
- **Interleaved/join locality.** Spanner's interleaved tables and CockroachDB's `INTERLEAVE` hint physically co-locate parent/child rows, making joins local. Without locality hints, joins across ranges are distributed joins—correct but slower.
- **Foreign keys and constraints.** Distributed FK enforcement requires cross-range checks; some systems implement them (with latency cost) and some defer them. Unique constraints similarly become distributed coordination—design assuming they cost a round trip.
- **Online schema changes.** All major NewSQL systems support `ALTER TABLE` without downtime via multi-version schema changes (old and new schema coexist during rollout). Still, backfills on billion-row tables take hours; plan migrations as projects, not commands.

## 20. Operational Concerns

- **Upgrade cadence:** Raft-based systems tolerate rolling upgrades; consensus-group leadership moves automatically. Schedule upgrades to let rebalancing settle between waves.
- **Backups and PITR:** point-in-time recovery uses MVCC versions—cheap and fast in NewSQL systems, but verify restore procedures; a backup you haven't restored is a rumor.
- **Connection management:** stateless SQL layers (TiDB, CRDB SQL) scale horizontally, but each connection holds session state; use connection poolers (PgBouncer-compatible) for serverless/many-client deployments.
- **Multi-tenancy:** shared clusters need per-tenant rate limits and noisy-neighbor isolation; geo-partitioning plus per-tenant ranges is the standard pattern.
- **Observability:** per-range/per-region metrics (leaseholder distribution, range count, Raft lag, transaction retry rate, timestamp uncertainty) matter more than node-level CPU. Transaction restarts are normal—alert on *excessive* restart rates, not their existence.

## 21. Further Reading

- Corbett et al., "Spanner: Google's Globally-Distributed Database" (OSDI 2012)—the foundational paper.
- CockroachDB documentation: "Architecture," "Transaction Layer," and "AS OF SYSTEM TIME" pages.
- TiDB documentation: "TiDB Architecture" (TiDB/TiKV/PD), "Transaction" overview.
- Perkins et al., "CockroachDB: The Resilient Geo-Distributed SQL Database" (SIGMOD 2020).
- Stonebraker, "The Case for NewSQL" (blog, 2011)—the movement's manifesto.
- Bernstein & Haderle, "Notes on Database Operating Systems"—MVCC foundations.
- Baker et al., "Spanner: Becoming a SQL System" (SIGMOD 2017)—how Spanner evolved from KV to full SQL.
- Helland, "Life beyond Distributed Transactions: An Apostate's Opinion" (CIDR 2007)—the contrarian case for avoiding distributed transactions entirely.
- Taheri & Little, "YugabyteDB: A Cloud Native Relational Database for Global-Scale Applications"—the YCDB architecture paper.
- Cockroach Labs engineering blog posts on transaction restarts and contention—practical NewSQL internals.
