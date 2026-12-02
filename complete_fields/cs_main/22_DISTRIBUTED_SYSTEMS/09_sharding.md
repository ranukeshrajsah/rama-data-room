---
id: ds-09-sharding
title: "Sharding and Partitioning"
domain: distributed-systems
subdomain: data-management
description: "Horizontal data partitioning (sharding) for scalability: partitioning strategies (range, hash, directory), sharding keys and their impact on query patterns, rebalancing and resharding, cross-shard queries and transactions, and the operational challenges of sharded systems."
abstract: "This treatise examines sharding—splitting data across multiple nodes to scale beyond single-machine limits. It covers partitioning strategies: range partitioning (ordered keys), hash partitioning (uniform distribution), directory partitioning (lookup table), and their trade-offs. It discusses shard key selection (impact on query locality, hotspotting, rebalancing), rebalancing techniques (consistent hashing, virtual nodes, online resharding), cross-shard queries and transactions (two-phase commit, scatter-gather), and operational challenges (hotspots, skewed data, schema changes). Examples use MongoDB sharding, Cassandra partitioning, and CockroachDB range sharding."
keywords: [sharding, partitioning, range partition, hash partition, consistent hashing, rebalancing, cross-shard]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Kleppmann — 'Designing Data-Intensive Applications', Ch. 6"
  - "MongoDB sharding documentation; Cassandra partitioning documentation"
  - "CockroachDB architecture documentation"
evidence_class: widely_accepted_practice
related: [ds-08-replication, ds-07-distributed-transactions, db-14-distributed-databases]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/09_sharding.md
document_type: document
last_reviewed: 2026-11-25
---

# Sharding and Partitioning

## 1. Why Shard

A single machine has limits: CPU, memory, disk I/O, network bandwidth. When data exceeds these limits, you must distribute it across multiple machines. **Sharding** (horizontal partitioning) splits data by some key so each shard holds a subset.

Benefits:
- **Scalability**: add machines to handle more data/throughput.
- **Performance**: distribute load; parallelize queries.
- **Availability**: isolate failures to shards.

Costs:
- **Complexity**: cross-shard queries, transactions, rebalancing.
- **Hotspots**: uneven distribution can overload specific shards.
- **Operational overhead**: monitoring, rebalancing, schema changes.

## 2. Partitioning Strategies

### 2.1 Range Partitioning

Split key space into contiguous ranges; each shard owns a range.

```
Shard 1: keys [a-m]
Shard 2: keys [n-z]
```

**Advantages**: efficient range queries (`WHERE key BETWEEN 'a' AND 'm'` hits one shard); ordered iteration.
**Disadvantages**: hotspots if keys cluster (e.g., timestamps—recent data on last shard); rebalancing requires moving ranges.

**Example**: CockroachDB ranges (default 512MB); HBase regions; DynamoDB partition keys with sort keys.

### 2.2 Hash Partitioning

Apply hash function to key; modulo number of shards determines placement.

```
hash(key) % num_shards = shard_id
```

**Advantages**: uniform distribution; no hotspots (if hash is good); easy to add/remove shards (rehash).
**Disadvantages**: range queries must scatter-gather all shards; rebalancing moves most data.

**Example**: Cassandra (Murmur3 hash); MongoDB hashed shard keys; Redis Cluster.

### 2.3 Directory Partitioning

Lookup table maps key ranges to shards; directory stored separately (can be replicated).

```
Directory:
  "user_001" → Shard 1
  "user_002" → Shard 2
  "user_003" → Shard 1
```

**Advantages**: flexible mapping; can handle skew; easy to rebalance (update directory).
**Disadvantages**: directory lookup overhead; directory itself must be highly available; can become bottleneck.

**Example**: some custom systems; DynamoDB's internal routing.

### 2.4 Hybrid

Combine strategies: hash for distribution, range within shards for ordering. Example: Cassandra partition key (hash) + clustering columns (sorted within partition).

## 3. Shard Key Selection

The shard key determines data distribution and query locality. Critical decisions:

### 3.1 Query Patterns

- **Single-shard queries**: queries filtered by shard key hit one shard—fast.
- **Scatter-gather queries**: queries without shard key hit all shards—slow.
- **Joins**: if join key = shard key, co-located; else cross-shard.

### 3.2 Cardinality and Distribution

- **High cardinality**: many distinct values; good distribution.
- **Low cardinality**: few distinct values; hotspots (e.g., `country` with 200 values on 1000 shards).
- **Skewed data**: some keys much more frequent (e.g., celebrity users).

### 3.3 Immutability

Shard key should be immutable—changing it requires moving data between shards.

### 3.4 Examples

- **MongoDB**: shard key can be single field, compound, or hashed. Choose based on query patterns.
- **Cassandra**: partition key determines distribution; clustering columns for sorting within partition.
- **CockroachDB**: primary key determines range; choose key that distributes evenly and supports query patterns.

## 4. Rebalancing

When adding/removing shards or data grows unevenly, data must move.

### 4.1 Consistent Hashing

Hash key space to a ring; each node owns a range; adding/removing node moves only adjacent ranges.

**Virtual nodes**: each physical node owns multiple positions on ring for better balance.

**Example**: Cassandra, DynamoDB, Redis Cluster.

### 4.2 Range Rebalancing

Split/merge ranges; move boundary keys. CockroachDB splits ranges automatically; merges when too small.

### 4.3 Online Resharding

Move data without downtime:
1. Create new shard.
2. Copy data (dual-write or CDC).
3. Verify consistency.
4. Switch reads/writes to new shard.
5. Remove old shard.

Tools: MongoDB balancer, Cassandra repair, custom scripts.

## 5. Cross-Shard Operations

### 5.1 Cross-Shard Queries

Queries without shard key must query all shards (scatter-gather). Mitigations:
- **Broadcast**: send query to all shards; merge results.
- **Two-phase**: query each shard, then merge.
- **Materialized views**: pre-compute cross-shard results.
- **Denormalization**: duplicate data to avoid joins.

### 5.2 Cross-Shard Transactions

Transactions spanning shards require coordination:
- **Two-phase commit (2PC)**: prepare/commit across shards; blocking risk.
- **Saga**: decompose into local transactions with compensations.
- **Single-shard transactions**: design so transactions stay within one shard (partition by aggregate).

### 5.3 Cross-Shard Joins

- **Application-level**: query each shard, join in application.
- **Distributed join**: some systems support (Spark, Presto) but slow.
- **Denormalization**: embed related data to avoid joins.

## 6. Hotspots and Skew

Even with good partitioning, hotspots occur:

- **Key hotspots**: single key gets disproportionate traffic (e.g., viral content).
- **Shard hotspots**: uneven data distribution.
- **Temporal hotspots**: recent data on same shard (e.g., timestamp partitioning).

Mitigations:
- **Salting**: append random suffix to hot keys; distribute across shards.
- **Read replicas**: add replicas for hot shards.
- **Caching**: cache hot data.
- **Rebalancing**: move hot ranges to less-loaded shards.
- **Write batching**: combine writes to same key.

## 7. Schema Changes in Sharded Systems

Changing schema across shards is complex:
- **Rolling migration**: update one shard at a time; dual-write during transition.
- **Expand-contract**: add new column → migrate → switch → drop old.
- **Schema registry**: version schemas; ensure compatibility.

## 8. Comparison: Sharding vs Replication vs Partitioning

| Concept | Purpose | Granularity |
|---|---|---|
| Replication | Availability, durability | Copies of same data |
| Partitioning | Divide data logically | Logical split |
| Sharding | Scale beyond single machine | Physical split across machines |

Sharding is partitioning + replication: each shard is itself replicated for availability.

## 9. Real-World Examples

- **MongoDB**: shard key + config servers + mongos routers; auto-balancing.
- **Cassandra**: partition key (hash) + clustering columns; token ranges; virtual nodes.
- **CockroachDB**: range-based; automatic split/merge; leaseholders.
- **TiDB**: range-based; PD (placement driver) manages regions.
- **Spanner**: directory-based; hierarchical partitioning.

## 10. Summary

Sharding is essential for scaling beyond single-machine limits. Partitioning strategy (range, hash, directory) determines distribution and query patterns; shard key selection is critical for performance; rebalancing maintains balance as data grows; cross-shard operations require careful design. Hotspots and skew are inevitable; monitoring and mitigation are ongoing operational concerns. Sharding is powerful but complex—use it when you must, not when you can avoid it.

## 11. A Formal Model of Partitioning

It is useful to state sharding requirements precisely. Let $K$ be the key space (e.g., all strings, or all 128-bit identifiers) and let the system have $n$ shards $S_1, \dots, S_n$ at a given time.

**Definition (Partition function).** A *partition function* is a map $P : K \to \{1, \dots, n\}$ such that every key is assigned to exactly one shard: $\forall k \in K,\; P(k) \in \{1,\dots,n\}$. Equivally, the *shard sets* $S_i = \{k \in K : P(k) = i\}$ form a partition of $K$—they are pairwise disjoint and their union is $K$.

The three strategies from Section 2 differ in how $P$ is computed:

- **Range:** $K$ is totally ordered; choose boundary keys $b_0 < b_1 < \dots < b_n$ and set $P(k) = i$ iff $b_{i-1} \le k < b_i$. The shard sets are *intervals*.
- **Hash modulo:** $P(k) = h(k) \bmod n$ where $h : K \to \mathbb{Z}_{\ge 0}$ is (approximately) uniform. The shard sets are *scattered*—consecutive keys land on arbitrary shards.
- **Directory:** $P$ is an arbitrary lookup table stored separately; the map need not have algebraic structure.

Two properties matter beyond coverage:

1. **Balance:** for a key distribution $D$ over $K$, we want $\Pr_D[P(k)=i] \approx 1/n$ for all $i$. Hash partitioning achieves this when $h$ is uniform; range partitioning achieves it only if the data itself is uniformly distributed over the key order.
2. **Stability under resharding:** when $n$ changes to $n'$, we want to *minimize* the fraction of keys that move. This is where the strategies diverge sharply.

**Lemma (modulo hashing remaps most keys).** Suppose $P(k) = h(k) \bmod n$ and we change the shard count to $n'$. For a key with hash value $v$, $P$ changes iff $v \bmod n \neq v \bmod n'$. If $n$ and $n'$ are coprime, the fraction of hash values that keep the same residue pair is approximately $1/\mathrm{lcm}(n,n')$; for typical values (e.g., $n=8 \to n'=12$, $\mathrm{lcm}=24$), at most about $1/3$ of keys keep their placement, meaning **roughly two-thirds of all data must move**. This is why naive hash-modulo sharding is painful to grow.

**Lemma (consistent hashing moves ~1/n of keys).** On a hash ring with $n$ evenly spaced node positions, adding one node moves only the arc of keys that hash between the new node and its clockwise predecessor—on average $1/(n+1)$ of the key space, and in the worst case bounded by that arc's size. With *virtual nodes* (each physical node owning $v$ positions), the same guarantee holds per vnode, giving smoother balance at the cost of $v\times$ directory entries.

**Corollary.** If you anticipate frequent cluster growth, prefer consistent hashing or range splitting over modulo hashing; if range queries dominate and data is naturally ordered and uniform, prefer range partitioning.

## 12. Quantifying Skew: The Balls-into-Bins View

Even a perfect hash function does not guarantee perfectly even shard loads, because *keys* are not uniformly distributed in practice. A useful baseline model is balls-into-bins: $m$ keys (balls) thrown independently and uniformly into $n$ shards (bins).

**Theorem (standard balls-into-bins result).** With $m = n$ balls and $n$ bins, the maximum load is $\Theta(\log n / \log \log n)$ with high probability—i.e., the busiest shard holds roughly $\log n / \log \log n$ times the average load, not $O(1)$ times. For $n = 1000$ shards this predicts a max/average ratio on the order of $10$ in the worst case even under ideal hashing.

In production the ratio is usually much better because shard counts are small relative to key counts and virtual nodes smooth placement, but the lesson stands:

- **Uniform hashing bounds worst-case *expected* imbalance but not *realized* imbalance.** A shard receiving $1.3\times$ average load is normal; investigate only beyond ~$1.5\times$ sustained.
- **Real data is not uniform.** Zipf-like popularity (a few hot keys dominate), temporal correlation (all "today's" rows share a prefix), and tenant skew (one customer has 40% of rows) all violate the balls-into-bins assumption. Hashing spreads *identifiers* evenly; it cannot spread *semantics*.

**Worked example.** Suppose a `messages` table is sharded by `hash(channel_id) % 64`. If one channel has 30% of all messages, that channel's shard holds 30% of the data regardless of how good the hash is—hashing distributes *channels*, not *messages*. The fix is to shard by `hash(message_id)` (uniform over messages) and accept that per-channel queries scatter, or to use a two-level scheme: shard by channel but split hot channels into sub-shards keyed by `hash(channel_id, day)`.

## 13. Pseudocode: Lookup, Routing, and Resharding

### 13.1 Range-partitioned lookup with a cached directory

```python
class RangeSharder:
    def __init__(self, boundaries):
        # boundaries: sorted list of split keys; shard i owns [boundaries[i-1], boundaries[i])
        self.boundaries = boundaries
        self.cache = {}  # key -> shard, bounded LRU in production

    def shard_for(self, key):
        if key in self.cache:
            return self.cache[key]
        # binary search: largest i with boundaries[i] <= key
        import bisect
        i = bisect.bisect_right(self.boundaries, key) - 1
        shard = max(i, 0)
        self.cache[key] = shard
        return shard
```

Lookup is $O(\log n)$ per uncached key, $O(1)$ cached. Hot key ranges benefit enormously from caching because real workloads touch a small working set of boundary regions repeatedly.

### 13.2 Online resharding protocol

```python
# Move range [split_key, end) from shard A to new shard B, no downtime.
state = "COPYING"

# Phase 1 — catch-up copy (streaming snapshot or CDC)
copy_range(shard=A, range=[split_key, end), dest=B)
# Phase 2 — dual-write: writes to the range go to BOTH A and B
set_write_mode(range=[split_key, end), targets={A, B}, verify=True)
wait_until(caught_up(B, A))          # B has applied all writes A has
# Phase 3 — flip reads and writes to B only
set_read_mode(range=[split_key, end), source=B)
set_write_mode(range=[split_key, end), targets={B})
# Phase 4 — verify, then drop A's copy
verify_no_writes_to(A, range=[split_key, end))
drop_range(A, [split_key, end))
```

Two correctness requirements make this subtle:

1. **Ordering:** during dual-write, writes to A and B must be applied in the same order, or B can end up with a different final state than A had. Systems achieve this with per-key sequencing (e.g., CockroachDB's Raft log per range) or by copying at a consistent snapshot plus replaying the write log.
2. **Failure mid-move:** if B crashes during dual-write, the coordinator must resume or roll back; the range must never be served by *neither* shard (availability hole) or written to *both* inconsistently (split-brain within a shard). Lease/epoch fencing (see the locking treatise) prevents a stale coordinator from resurrecting an old write target.

## 14. Cross-Shard Operations: Cost Model

Scatter-gather cost is worth quantifying. A query touching all $n$ shards pays roughly:

$$T_{scatter} \approx T_{network} + \max_i T_{shard\_i} + T_{merge}$$

where $T_{shard\_i}$ is the slowest shard's response (the tail dominates, not the mean), $T_{merge}$ is result combination, and there are $n$ parallel network round-trips. Two consequences:

- **Fan-out amplifies tail latency.** If each shard has p99 latency $L$, the scatter query's p99 approaches $L$ but its *variance* grows with $n$; a single slow shard stalls the whole query. This is why systems add per-shard deadlines and partial results.
- **Load multiplies.** A full-table scan on $n$ shards consumes $n$ shards' worth of I/O and CPU simultaneously—capacity planning must count scatter queries as $n\times$ load.

**Mitigations, ranked by cost:**

| Technique | Cost | When it pays off |
|---|---|---|
| Shard-key-filtered queries only | zero | always prefer; redesign schema if impossible |
| Materialized views / rollups | storage + write amplification | frequent cross-shard aggregates |
| Denormalized copies | storage + consistency risk | read-heavy join elimination |
| Scatter-gather with merge | latency + load | unavoidable ad-hoc queries |
| Secondary global index | extra write path | point lookups by non-shard key |

## 15. Counterexamples and Failure Modes

**Counterexample 1 — immutable-looking shard keys.** A `users` table sharded by `email` looked immutable until an email-change feature shipped. Every change became a cross-shard move. Lesson: "immutable" must be enforced by schema constraints and product policy, not assumed.

**Counterexample 2 — resharding without fencing.** An operator script moved a range, then a delayed retry from the old shard owner re-inserted deleted rows. The fix was an epoch number on every write: only the current range owner (highest epoch) may commit. Without fencing, resharding is only safe under perfect failure freedom.

**Counterexample 3 — the "temporary" scatter query.** A reporting query without the shard key ran nightly, scanning all shards; as data grew it began overlapping the peak-traffic window and caused user-visible latency. Scatter queries need the same capacity review as any other workload.

**Failure mode — hotspot cascades.** One hot shard saturates CPU; the router's retries amplify load (retry storm); neighboring shards pick up spillover reads and degrade too. Mitigate with per-shard load shedding and admission control *before* saturation, not after.

## 16. Exercises

1. **Shard-key design.** You are sharding a `sensor_readings` table `(device_id, ts, value)` across 32 shards. Queries: (a) latest reading per device, (b) range scan of one device over a time window, (c) global count by hour. Propose a shard key and justify it against all three query shapes; identify which queries scatter.
2. **Resharding math.** A cluster uses consistent hashing with $n=16$ physical nodes and $v=128$ vnodes each. Estimate the expected fraction of keys that move when adding one node; repeat for modulo hashing $16 \to 17$.
3. **Skew detection.** Given per-shard row counts, write a PromQL-style alert expression that fires when any shard exceeds 1.5× the median shard size for 30 minutes.
4. **Hot-key handling.** Design a scheme for a `likes` counter on viral posts using salting: show the write path and the read path, and analyze consistency implications.
5. **Cross-shard transaction.** Two shards must debit/credit atomically. Compare 2PC, saga with compensation, and single-shard redesign (aggregate colocation). Give one correctness argument and one liveness argument for each.

## 17. Monitoring Shard Health

Sharding shifts the operational burden from "is the database up?" to "is every shard healthy and balanced?" The essential signals:

- **Per-shard load:** QPS, CPU, disk I/O, and p99 latency *per shard*, not cluster-wide averages—a cluster average hides a single saturated shard completely.
- **Balance ratio:** rows (or bytes) per shard divided by the median. Alert above ~1.5 sustained; page above ~2.
- **Scatter ratio:** fraction of queries that touch more than one shard. A rising scatter ratio is the earliest warning that schema or access patterns are drifting away from the shard key.
- **Resharding progress:** bytes copied, dual-write lag, and verification status per in-flight move. A stalled resharding job is a common source of silent inconsistency.
- **Hot-key detection:** top-N keys by write rate; sustained concentration on one key warrants salting or dedicated handling.

Dashboards should always show the *distribution* (min/median/max across shards), never just the mean—skew is invisible in averages.

## 18. Further Reading

- Kleppmann, *Designing Data-Intensive Applications*, Ch. 6 ("Partitioning")—the canonical treatment of partitioning strategies and rebalancing.
- DeCandia et al., "Dynamo: Amazon's Highly Available Key-value Store" (SOSP 2007)—consistent hashing and virtual nodes in production.
- Corbett et al., "Spanner: Google's Globally-Distributed Database" (OSDI 2012)—directory-based partitioning at hyperscale.
- Bernstein & Goodman, "Multiversion Concurrency Control—theory and algorithms" (1983)—MVCC foundations used by CockroachDB/TiDB.
- CockroachDB and TiDB architecture documentation for range splitting, leaseholders, and PD/TiKV scheduling in practice.
- Vogels, "Eventually Consistent" (CACM 2009)—relevant when choosing how strongly sharded replicas must agree.
