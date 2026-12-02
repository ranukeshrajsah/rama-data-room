---
id: ds-08-replication
title: "Replication in Distributed Systems"
domain: distributed-systems
subdomain: data-management
description: "Data replication strategies for availability, durability, and performance: single-leader, multi-leader, and leaderless replication; synchronous vs asynchronous replication; replication lag and its consequences; conflict resolution; and the CAP trade-offs inherent in each approach."
abstract: "This treatise examines replication—the practice of maintaining copies of data across multiple nodes. It develops the three main architectures: single-leader (primary-replica), multi-leader, and leaderless (Dynamo-style). For each, it covers write/read paths, consistency guarantees, failure handling, and use cases. It examines synchronous vs asynchronous replication and the durability/latency trade-off, replication lag and stale reads, conflict resolution strategies (last-write-wins, CRDTs, application-level), and the CAP implications. Practical examples use PostgreSQL streaming replication, MySQL replication, Cassandra, and DynamoDB."
keywords: [replication, single-leader, multi-leader, leaderless, synchronous, asynchronous, replication lag, conflict resolution, CRDT]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Kleppmann — 'Designing Data-Intensive Applications', Ch. 5"
  - "DeCandia et al. — 'Dynamo: Amazon's Highly Available Key-value Store', SOSP 2007"
  - "PostgreSQL replication documentation; MySQL replication documentation"
  - "Shapiro et al. — 'Conflict-free Replicated Data Types', SSS 2011"
evidence_class: widely_accepted_practice
related: [ds-01-foundations, ds-10-consistency-models, db-12-nosql]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/08_replication.md
document_type: document
last_reviewed: 2026-11-25
---

# Replication in Distributed Systems

## 1. Why Replicate

Replication serves multiple purposes:
- **High availability**: if primary fails, replica takes over.
- **Durability**: data survives node/disk failure.
- **Performance**: distribute read load across replicas; reduce latency via geo-distribution.
- **Disaster recovery**: copies in different regions survive site failures.

The cost: complexity (consistency, conflict resolution), overhead (write amplification, storage), and the CAP trade-offs.

## 2. Single-Leader Replication

The simplest model: one **leader** (primary) handles all writes; **followers** (replicas) apply the same changes.

### 2.1 Write Path

1. Client sends write to leader.
2. Leader applies write, generates log record (WAL/binlog).
3. Leader sends log to followers.
4. Followers apply log; acknowledge.
5. Leader acknowledges client (depending on sync/async).

### 2.2 Read Path

- **Leader reads**: consistent; sees latest writes.
- **Follower reads**: may be stale (replication lag); eventual consistency.

### 2.3 Synchronous vs Asynchronous

- **Synchronous**: leader waits for follower ack before acknowledging client. Strong durability; higher latency; follower failure blocks writes.
- **Asynchronous**: leader acknowledges immediately; followers catch up. Lower latency; risk of data loss on leader failure.
- **Semi-synchronous**: leader waits for at least one follower; balances durability and latency.

### 2.4 Replication Lag

Time between leader write and follower application. Causes:
- Network latency.
- Follower load.
- Large transactions.

Consequences:
- **Stale reads**: follower returns old data.
- **Read-your-writes violation**: user writes to leader, reads from follower, doesn't see own write.
- **Monotonic read violation**: user reads follower A, then follower B, sees older data.

Mitigations:
- **Read from leader** for critical reads.
- **Session guarantees**: route user's reads to same follower or leader.
- **Synchronous replication** for critical data.

### 2.5 Failover

When leader fails:
1. Detect failure (heartbeat timeout).
2. Promote follower to leader.
3. Redirect clients to new leader.
4. Old leader rejoins as follower (or stays dead).

Challenges:
- **Split-brain**: old leader thinks it's still leader; two leaders accept writes. Prevented by fencing (STONITH—shoot the other node in the head) or consensus-based leader election.
- **Data loss**: async replication may lose recent writes.

### 2.6 Examples

- **PostgreSQL**: streaming replication (physical) or logical replication (row-based); synchronous via `synchronous_commit`.
- **MySQL**: binary log replication; Group Replication for multi-leader; InnoDB Cluster.
- **MongoDB**: replica sets; primary/secondary; elections via Raft-like protocol.
- **SQL Server**: Always On Availability Groups; synchronous/async commit.

## 3. Multi-Leader Replication

Multiple leaders accept writes; changes propagate between leaders.

### 3.1 Use Cases

- **Multi-region writes**: users write to nearest leader; low latency globally.
- **Offline-first**: mobile apps write locally, sync when online.
- **Master-master**: legacy systems with multiple writable copies.

### 3.2 Write Path

1. Client sends write to any leader.
2. Leader applies write, generates log.
3. Leaders exchange logs; apply remote changes.
4. Conflict resolution when both leaders modify same data.

### 3.3 Conflict Resolution

- **Last-write-wins (LWW)**: timestamp-based; simplest; can lose updates.
- **CRDTs (Conflict-free Replicated Data Types)**: data structures that merge automatically without conflicts (G-counters, OR-sets, LWW-registers).
- **Application-level**: custom merge logic; semantic resolution.
- **Manual**: flag conflicts for human resolution.

### 3.4 Challenges

- **Write skew**: two leaders modify related data inconsistently.
- **Cascading conflicts**: resolution on one leader triggers conflicts on others.
- **Ordering**: global ordering is hard; causal ordering possible.

### 3.5 Examples

- **MySQL Group Replication**: multi-leader with certification-based conflict detection.
- **PostgreSQL**: logical replication supports multi-leader with custom conflict resolution.
- **CouchDB**: multi-master with MVCC and revision trees.
- **Riak**: Dynamo-style multi-master with vector clocks.

## 4. Leaderless Replication

No leader; clients write to multiple replicas directly; read from multiple replicas.

### 4.1 Write Path (Dynamo-style)

1. Client sends write to $N$ replicas (e.g., 3 of 5).
2. Each replica acknowledges.
3. Client waits for $W$ acks (write quorum).
4. Sloppy quorum: if preferred replicas down, write to next nodes.

### 4.2 Read Path

1. Client reads from $N$ replicas.
2. Waits for $R$ responses (read quorum).
3. Reconciles versions (vector clocks, timestamps).

### 4.3 Quorum Rules

- **$W + R > N$**: ensures read sees latest write (if no failures).
- **$W + R \leq N$**: may read stale data.
- **Sloppy quorum**: tolerate node failures by writing to alternates.

### 4.4 Conflict Resolution

- **Vector clocks**: track causality; detect concurrent writes.
- **Timestamps**: LWW; simple but lossy.
- **CRDTs**: automatic merge.
- **Application-level**: custom resolution.

### 4.5 Examples

- **Amazon DynamoDB**: leaderless; tunable consistency; vector clocks internal.
- **Apache Cassandra**: leaderless; tunable consistency; LWW by default; Paxos for counters.
- **Riak**: Dynamo-style; vector clocks; sibling resolution.
- **Couchbase**: memory-first; multi-dimensional scaling.

## 5. Synchronous vs Asynchronous: The Trade-off

| Aspect | Synchronous | Asynchronous |
|---|---|---|
| Durability | Strong (no data loss) | Weak (may lose writes) |
| Latency | Higher (wait for ack) | Lower (ack immediately) |
| Availability | Follower failure blocks writes | Follower failure doesn't block |
| Use case | Financial, critical data | High-throughput, tolerant of loss |

Most systems offer both; choose per-operation or per-table.

## 6. Replication Lag Management

- **Monitor lag**: `pg_stat_replication` (PostgreSQL), `Seconds_Behind_Master` (MySQL), `nodetool status` (Cassandra).
- **Alert on threshold**: lag > seconds/minutes.
- **Throttle writes**: if lag grows, reduce write rate or add replicas.
- **Parallel apply**: PostgreSQL 10+ parallel apply for logical replication.
- **Batching**: larger transactions reduce replication overhead but increase lag.

## 7. Conflict Resolution Deep Dive

### 7.1 Last-Write-Wins (LWW)

Each write has timestamp; highest wins. Simple but can lose updates (clock skew, concurrent writes). Used by Cassandra (by default), DynamoDB (optional).

### 7.2 CRDTs

Conflict-free Replicated Data Types merge automatically:
- **G-Counter**: increment-only; merge by summing.
- **PN-Counter**: increment/decrement; merge by summing deltas.
- **OR-Set**: add/remove elements; merge by set union with tombstones.
- **LWW-Register**: last-write-wins for single value.

CRDTs guarantee convergence without coordination; used in collaborative editing (Figma, Google Docs), distributed caches.

### 7.3 Application-Level

Custom merge logic: e.g., shopping cart union (add items, don't overwrite); inventory adjustment (apply deltas, not absolute values).

## 8. CAP Implications

- **CP systems**: prioritize consistency; may reject writes during partition (etcd, Spanner, HBase).
- **AP systems**: prioritize availability; serve stale data during partition (Cassandra, DynamoDB, Riak).
- **CA systems**: only possible without partitions (single-node or synchronous replication with no partition tolerance).

Replication is how systems achieve partition tolerance while managing the consistency/availability trade-off.

## 9. Summary

Replication is essential for availability, durability, and performance. Single-leader is simplest; multi-leader enables multi-region writes; leaderless maximizes availability. Synchronous vs asynchronous trades durability for latency. Conflict resolution ranges from LWW to CRDTs to application logic. The CAP theorem frames the fundamental trade-offs; replication is the mechanism that implements them.

## 10. Single-Leader Replication: Implementation Details

### 10.1 PostgreSQL Streaming Replication

PostgreSQL offers two replication modes:

**Physical (streaming) replication**: byte-level WAL (Write-Ahead Log) shipping. Standby replays WAL exactly; standby is a bit-for-bit copy. Supports synchronous (`synchronous_commit=on`) or asynchronous (`synchronous_commit=off`). Physical replication is fast but inflexible: standby must match primary's major version.

**Logical replication**: row-level changes (INSERT/UPDATE/DELETE) via logical decoding. More flexible: selective tables, cross-version, cross-platform. Higher overhead. Used for multi-master or selective replication.

Configuration:

```sql
-- primary postgresql.conf
wal_level = replica
max_wal_senders = 10
synchronous_commit = on  -- or off for async

-- standby postgresql.conf
primary_conninfo = 'host=primary port=5432 user=replicator'
```

### 10.2 MySQL Replication

MySQL uses binary log (binlog) replication:

- **Statement-based**: logs SQL statements; compact but non-deterministic (NOW(), RAND()).
- **Row-based**: logs row changes; deterministic but verbose.
- **Mixed**: chooses per statement.

**GTID (Global Transaction ID)**: unique transaction identifier; simplifies failover and topology management. **Group Replication**: multi-leader with certification-based conflict detection; built on Paxos.

### 10.3 MongoDB Replica Sets

MongoDB replica sets: one primary, multiple secondaries. Elections via Raft-like protocol. Read preference: primary (default), secondary, nearest. Write concern: `w=1` (primary only), `w=majority`, `w=<n>`. Read concern: `local`, `majority`, `linearizable`.

### 10.4 Replication Lag Management

Monitor lag metrics:
- PostgreSQL: `pg_stat_replication` → `replay_lag`.
- MySQL: `SHOW SLAVE STATUS` → `Seconds_Behind_Master`.
- MongoDB: `rs.status()` → `optimeDate` difference.
- Cassandra: `nodetool status` → pending hints.

Mitigations:
- **Parallel apply**: PostgreSQL 10+ parallel apply for logical replication.
- **Batching**: larger transactions reduce overhead but increase lag.
- **Read routing**: route critical reads to primary; non-critical to secondaries.
- **Lag-aware load balancing**: don't route to lagging replicas.

## 11. Multi-Leader Replication: Conflict Resolution

### 11.1 Last-Write-Wins (LWW)

Each write has timestamp; highest wins. Simple but can lose updates: clock skew, concurrent writes, intentional overwrites. Used by Cassandra (default), DynamoDB (optional), Riak (with vector clocks for detection).

Problems:
- **Clock skew**: leader A's clock ahead of leader B; A's older write overwrites B's newer write.
- **Lost updates**: two leaders modify same key concurrently; one wins, other lost.
- **Semantic issues**: "delete" vs "update" ordering.

Mitigations: synchronized clocks (NTP), hybrid logical clocks, application-level conflict resolution.

### 11.2 CRDTs (Conflict-free Replicated Data Types)

Data structures that merge automatically without conflicts:

- **G-Counter**: increment-only; merge by summing.
- **PN-Counter**: increment/decrement; merge by summing deltas.
- **OR-Set**: add/remove elements; merge by set union with tombstones.
- **LWW-Register**: last-write-wins for single value.
- **MV-Register**: multi-value register; keeps all concurrent values.

CRDTs guarantee convergence without coordination; used in collaborative editing (Figma, Google Docs), distributed caches, offline-first apps.

### 11.3 Application-Level Resolution

Custom merge logic: e.g., shopping cart union (add items, don't overwrite); inventory adjustment (apply deltas, not absolute values); voting (union of votes).

### 11.4 Vector Clocks

Track causality: each replica has vector of counters; on write, increment own counter; on read, merge vectors. Detect concurrent writes: if vectors incomparable, conflict. Used by Riak, Cassandra (for conflict detection, not resolution).

## 12. Leaderless Replication: Dynamo-Style

### 12.1 Write Path

1. Client sends write to $N$ replicas (e.g., 3 of 5).
2. Each replica acknowledges.
3. Client waits for $W$ acks (write quorum).
4. **Sloppy quorum**: if preferred replicas down, write to next nodes (hinted handoff).

### 12.2 Read Path

1. Client reads from $N$ replicas.
2. Waits for $R$ responses (read quorum).
3. Reconciles versions (vector clocks, timestamps).

### 12.3 Quorum Rules

- **$W + R > N$**: ensures read sees latest write (if no failures).
- **$W + R \leq N$**: may read stale data.
- **Sloppy quorum**: tolerate node failures by writing to alternates.

### 12.4 Conflict Resolution

- **Vector clocks**: track causality; detect concurrent writes.
- **Timestamps**: LWW; simple but lossy.
- **CRDTs**: automatic merge.
- **Application-level**: custom resolution.

### 12.5 Hinted Handoff

When preferred replica is down, write to alternate; when preferred recovers, alternate sends "hint" to deliver pending writes. Ensures writes aren't lost during temporary failures.

### 12.6 Read Repair

When read detects stale replicas (via vector clocks), read quorum updates stale replicas with latest value. Eventual consistency mechanism.

## 13. Synchronous vs Asynchronous: Deep Trade-offs

### 13.1 Synchronous Replication

Leader waits for follower ack before acknowledging client. Guarantees: no data loss on leader failure (if follower has the write). Costs: higher latency (wait for network RTT), follower failure blocks writes (if all followers required).

Variants:
- **Full synchronous**: wait for all followers; strongest durability, worst availability.
- **Semi-synchronous**: wait for at least one follower; balances durability and latency.
- **Group commit**: batch writes; ack when batch replicated; amortizes latency.

### 13.2 Asynchronous Replication

Leader acknowledges immediately; followers catch up. Low latency; risk of data loss on leader failure (recent writes not yet replicated). Used for high-throughput, tolerant-of-loss workloads.

### 13.3 Hybrid Approaches

- **PostgreSQL**: `synchronous_commit=on` (wait for WAL flush on standby) vs `off` (async). Can specify `synchronous_standby_names` for specific standbys.
- **MySQL**: `sync_binlog` and `innodb_flush_log_at_trx_commit` control durability; semi-sync replication plugin.
- **MongoDB**: `writeConcern` per operation; `w=majority` for strong, `w=1` for fast.

## 14. Replication Lag: Causes and Mitigations

### 14.1 Causes

- **Network latency**: WAN replication has higher lag.
- **Follower load**: busy follower applies changes slowly.
- **Large transactions**: big transactions take longer to replicate.
- **Disk I/O**: slow disk on follower delays apply.
- **Replication bottleneck**: single-threaded apply (MySQL < 5.7) or limited parallelism.

### 14.2 Mitigations

- **Parallel apply**: PostgreSQL 10+ parallel apply for logical replication; MySQL 5.7+ multi-threaded slave.
- **Batching**: larger transactions reduce overhead but increase lag.
- **Read routing**: route critical reads to primary; non-critical to secondaries.
- **Lag-aware load balancing**: don't route to lagging replicas.
- **Monitoring**: alert on lag thresholds; investigate root cause.

### 14.3 Replication Lag and Consistency

Replication lag causes:
- **Stale reads**: follower returns old data.
- **Read-your-writes violation**: user writes to leader, reads from follower, doesn't see own write.
- **Monotonic read violation**: user reads follower A, then follower B, sees older data.

Mitigations: session guarantees (route user's reads to same follower or leader), synchronous replication for critical data, read-from-leader for critical reads.

## 15. Conflict Resolution Deep Dive

### 15.1 Last-Write-Wins (LWW) Problems

- **Clock skew**: leader A's clock ahead of leader B; A's older write overwrites B's newer write.
- **Lost updates**: two leaders modify same key concurrently; one wins, other lost.
- **Semantic issues**: "delete" vs "update" ordering.

Mitigations: synchronized clocks (NTP), hybrid logical clocks, application-level conflict resolution.

### 15.2 CRDTs in Practice

- **G-Counter**: increment-only; merge by summing. Used for view counts, likes.
- **PN-Counter**: increment/decrement; merge by summing deltas. Used for scores.
- **OR-Set**: add/remove elements; merge by set union with tombstones. Used for collaborative sets.
- **LWW-Register**: last-write-wins for single value. Used for configuration.

CRDTs guarantee convergence without coordination; used in collaborative editing (Figma, Google Docs), distributed caches, offline-first apps.

### 15.3 Application-Level Resolution

Custom merge logic: e.g., shopping cart union (add items, don't overwrite); inventory adjustment (apply deltas, not absolute values); voting (union of votes).

## 16. CAP Implications

### 16.1 CP Systems

Prioritize consistency; may reject writes during partition:
- etcd, Consul, ZooKeeper (coordination)
- Spanner, HBase, Bigtable (databases)
- MongoDB with `w=majority` and `readConcern=linearizable`

### 16.2 AP Systems

Prioritize availability; serve stale data during partition:
- Cassandra, DynamoDB, Riak (databases)
- CouchDB (multi-master)
- DNS (eventual consistency)

### 16.3 CA Systems

Only possible without partitions (single-node or synchronous replication with no partition tolerance). Rare in practice; single-node databases are CA by default.

### 16.4 Replication as CAP Mechanism

Replication is how systems achieve partition tolerance while managing consistency/availability trade-off. Single-leader with synchronous replication: CP (consistent but unavailable during partition). Single-leader with async replication: AP (available but may serve stale). Multi-leader: AP with conflict resolution. Leaderless: AP with quorum tuning.

## 17. Exercises

1. **Replication lag calculation.** Leader writes at $t=0$, follower applies at $t=100$ms. Client reads from follower at $t=50$ms. What does client see? How to prevent?

2. **Quorum sizing.** For $N=5$ replicas, choose $W$ and $R$ for: (a) maximum consistency, (b) maximum availability, (c) balanced. Show $W+R>N$ cases.

3. **Conflict resolution design.** Design conflict resolution for a shopping cart: two users add items concurrently on different replicas. How to merge?

4. **Synchronous vs async decision.** Your payment system needs: no data loss, low latency, high availability. Choose sync/async replication and justify.

5. **CRDT selection.** For a distributed counter that supports increment/decrement, which CRDT? For a collaborative text editor, which CRDT?

## 18. Further Reading

- Kleppmann, *Designing Data-Intensive Applications*, Ch. 5 — replication comprehensive.
- DeCandia et al., "Dynamo: Amazon's Highly Available Key-value Store" (SOSP 2007) — leaderless replication.
- Shapiro et al., "Conflict-free Replicated Data Types" (SSS 2011) — CRDTs.
- PostgreSQL/MySQL/MongoDB replication documentation — implementation details.
- Vogels, "Eventually Consistent" (CACM 2009) — consistency models.

## 19. Worked Example: Multi-Region Replication

**Scenario**: global e-commerce platform; users in US, EU, Asia; need low-latency reads and writes.

**Architecture**: Dynamo-style leaderless replication with 5 replicas per region (15 total), $W=3$, $R=3$.

**Write path**: client writes to nearest region's replicas; $W=3$ acks required; sloppy quorum for regional failures.

**Read path**: client reads from nearest region; $R=3$ responses; reconcile via vector clocks or LWW.

**Conflict resolution**: shopping cart uses CRDT (OR-Set); product catalog uses LWW with synchronized clocks; inventory uses PN-Counter.

**Failure scenario**: EU region partitioned; writes continue on US/Asia replicas; on heal, conflicts resolved by CRDT merge or LWW.

**Consistency guarantees**: eventual consistency; per-key ordering via partition key; causal consistency via vector clocks.

## 20. Replication Anti-Patterns

- **Read from lagging replica for critical data**: stale reads violate read-your-writes. Fix: route critical reads to primary or use synchronous replication.
- **Ignoring replication lag**: lag grows unboundedly; consumers see stale data. Fix: monitor lag, scale replicas, optimize apply.
- **Split-brain without fencing**: two primaries accept writes; data corruption. Fix: fencing (STONITH), consensus-based leader election.
- **Synchronous replication everywhere**: high latency, follower failure blocks writes. Fix: per-operation sync/async choice; semi-sync for critical data.
- **No conflict resolution strategy**: multi-leader without conflict resolution → data loss. Fix: choose LWW, CRDT, or application-level.
- **Over-replication**: too many replicas → write amplification, storage cost, operational complexity. Fix: right-size replication factor to durability needs.
- **Ignoring hinted handoff**: temporary failures cause write unavailability. Fix: implement hinted handoff or sloppy quorum.

## 21. Replication Monitoring Checklist

- **Replication lag**: alert on sustained lag > threshold (e.g., 10s for OLTP, 1min for analytics).
- **Replica health**: check replica status, catch-up progress, error logs.
- **Disk usage**: replication increases storage; monitor growth.
- **Network**: bandwidth between primary and replicas; saturation causes lag.
- **Failover readiness**: test failover regularly; ensure replicas are promotable.
- **Consistency**: verify read-your-writes for critical paths; test stale read scenarios.
