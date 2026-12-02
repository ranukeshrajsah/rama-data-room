---
domain_id: AIIS-17-083
title: "Distributed Databases: Replication, Partitioning, CAP, and Consensus"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div16-18
keywords: [distributed databases, replication, sharding, partitioning, CAP theorem, PACELC, consensus, Raft, Paxos, distributed transactions, 2PC, event sourcing, streaming]
evidence_labels: [ESTABLISHED, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/17_DATABASES_DATA_ENGINEERING_INFORMATION_SYSTEMS/CH083_DISTRIBUTED_DATABASES.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Distributed Databases: Replication, Partitioning, CAP, and Consensus

## Abstract

Single-node databases cannot store or serve the data volumes, availability requirements, and geographic distribution demanded by modern systems. Distributed databases replicate data across nodes and partition it across machines, introducing fundamental trade-offs between consistency, availability, and partition tolerance. This chapter formalizes the core mechanisms — replication strategies (leader-follower, multi-leader, leaderless), partitioning schemes (hash, range, directory), the CAP and PACELC theorems, distributed transactions (two-phase commit, sagas, isolation across nodes), consensus protocols (Paxos, Raft) that provide the agreement substrate, and failure models. We examine how systems navigate the consistency–latency–availability triangle, the consistency models available (linearizability, sequential consistency, causal consistency, eventual consistency), and the operational realities of running distributed state.

## Keywords

distributed database, replication, sharding, partitioning, CAP theorem, PACELC, linearizability, consensus, Raft, Paxos, two-phase commit, saga, event sourcing, distributed transaction, eventual consistency

## 1. Why Distribute a Database

Distribution is driven by four requirements [ESTABLISHED]:

- **Scale:** data and throughput exceed single-node capacity; horizontal scaling partitions work.
- **Availability:** surviving node or datacenter failures; replication provides failover.
- **Latency:** serving users near their location requires geo-replication.
- **Durability:** geographic separation protects against regional disasters.

Each introduces coordination costs: replication creates consistency questions (which copy is authoritative?), partitioning creates routing questions (where does a key live?), and geo-distribution introduces latency that bounds achievable consistency [ESTABLISHED].

## 2. Replication

### 2.1 Strategies

- **Single-leader replication:** one primary accepts writes, followers apply the change stream (WAL shipping, logical decoding, CDC). Simple, preserves ordering; followers can serve reads (lagged reads possible) [ESTABLISHED].
- **Multi-leader replication:** multiple nodes accept writes; conflicts must be resolved — via LWW timestamps, CRDTs, or application logic; used in multi-region active-active systems [ESTABLISHED].
- **Leaderless / quorum replication:** Dynamo-style systems (Amazon Dynamo paper, 2007) let any node accept writes; consistency via sloppy quorums, hinted handoff, and read-repair; anti-entropy via Merkle-tree synchronization [ESTABLISHED].

### 2.2 Replication Lag and Read Semantics

Asynchronous replication means followers lag; reads from followers may return stale data [ESTABLISHED]. Mitigations: read-your-writes consistency via read-after-write tokens, monotonic reads, causal consistency tracking, and synchronous replication for critical paths [ESTABLISHED]. The fundamental tension — synchronous replication blocks writes on replica acknowledgment, asynchronous risks staleness — has no free resolution [ESTABLISHED].

### 2.3 Consistency Models

From strongest to weakest [ESTABLISHED]:

- **Linearizability (strong consistency):** operations appear to take effect atomically at some point between invocation and response; equivalent to a single copy. Requires synchronous coordination; costly across distances.
- **Sequential consistency:** operations appear in some serial order consistent with program order, but not necessarily real-time order.
- **Causal consistency:** causally related operations are seen in order by all; concurrent operations may be seen in different orders. Achievable without global coordination.
- **Eventual consistency:** absent new writes, all replicas converge; no bound on staleness without additional mechanisms.
- **Read-your-writes / monotonic reads / monotonic writes:** session guarantees weaker than causal consistency but matching user expectations [ESTABLISHED].

CAP (Section 4) explains why these choices exist; PACELC refines the trade-off to the else-branch (latency vs. consistency when no partition) [ESTABLISHED].

## 3. Partitioning (Sharding)

### 3.1 Partition Strategies

- **Hash partitioning:** $h(k) \bmod n$ or consistent hashing assigns keys to shards; uniform distribution, but range queries span all shards; rebalancing on node addition is expensive without consistent hashing [ESTABLISHED].
- **Range partitioning:** keys sorted and split into contiguous ranges; efficient range scans; risks hotspots on skewed key distributions (e.g., timestamps) [ESTABLISHED].
- **Directory/lookup partitioning:** a routing table maps key ranges to nodes; supports arbitrary schemes; directory itself must be replicated/coordinated [ESTABLISHED].
- **Geographic partitioning:** partition by user location to minimize latency and satisfy data residency [ESTABLISHED].

### 3.2 Rebalancing and Hotspots

Adding/removing nodes requires moving data; consistent hashing minimizes movement ($O(1/n)$ of data moves per node change); hotspot mitigation via salting, virtual nodes, and dynamic splitting (CockroachDB ranges) [ESTABLISHED]. Cross-partition queries either fan out (scatter-gather) or use global indexes (which reintroduce coordination) [ESTABLISHED].

### 3.3 Distributed Query Processing

Sharded systems route each query to relevant partitions; scatter-gather queries contact all shards and merge results, multiplying latency; colocation of related data (denormalization, entity grouping) reduces cross-partition traffic at the cost of write amplification [ESTABLISHED].

## 4. CAP and PACELC

### 4.1 The CAP Theorem

Brewer's conjecture (2000), proved by Gilbert & Lynch (2002): during a network partition, a distributed system must choose between **consistency** (every read sees the most recent write) and **availability** (every request receives a response) [ESTABLISHED]. Formally, of {C, A, P}, a system under partition can guarantee at most two. The theorem applies only during partitions; the common misreading that systems "pick two of three" permanently is contested [CONTESTED] — the real trade-off is C vs. A *when partitioned*, and P is mandatory in distributed systems (you cannot not partition) [ESTABLISHED].

### 4.2 PACELC

Abadi's PACELC refinement: if **P**artitioned → choose **A**vailability or **C**onsistency; **E**lse (normal operation) → choose between **L**atency and **C**onsistency [ESTABLISHED]. This captures that even without partitions, synchronous replication trades latency for consistency. Systems classify themselves: Dynamo/Cassandra are PA/EL; Spanner/CockroachDB are PC/EC; etcd is PC/EC [ESTABLISHED].

### 4.3 Practical Implications

Most production systems choose availability during partitions and provide tunable consistency (per-operation quorum settings in Cassandra/Dynamo; Spanner's external consistency via TrueTime) [ESTABLISHED]. The choice is workload-dependent: financial ledgers demand strong consistency; social feeds tolerate staleness [ESTABLISHED].

## 5. Distributed Transactions

### 5.1 Two-Phase Commit (2PC)

2PC coordinates a transaction across nodes via a coordinator: **prepare** phase asks all participants to vote commit/abort (and durably log their vote); **commit** phase broadcasts the decision; participants apply or roll back [ESTABLISHED]. Guarantees atomicity across nodes but blocks if the coordinator fails (participants wait), and is latency-bound (two network rounds) [ESTABLISHED]. Used in XA transactions, some NewSQL systems, and legacy distributed DBs [ESTABLISHED].

### 5.2 Alternatives

- **Sagas:** decompose a distributed transaction into local transactions each with a compensating action; on failure, run compensations in reverse. Avoids blocking; requires application-level design; cannot guarantee isolation without additional mechanisms [ESTABLISHED].
- **TCC (Try-Confirm-Cancel):** reserve resources, then confirm or cancel; used in payment systems [ESTABLISHED].
- **Event sourcing / CQRS:** persist state as an append-only event log; projections rebuild state; enables temporal queries and auditability; eventual consistency for read models [ESTABLISHED].
- **NewSQL distributed transactions:** Spanner uses commit-wait + TrueTime to achieve external consistency; CockroachDB uses Raft-replicated ranges with timestamp ordering (HLC); these achieve serializability at geo-scale with bounded latency costs [ESTABLISHED].

### 5.3 Distributed Isolation

Isolation across nodes is harder: snapshot isolation requires a consistent global snapshot (HLC or synchronized clocks); serializability requires coordination (Spanner's read-write locks over Paxos groups) or validation (SSI across nodes) [ESTABLISHED]. Write skew anomalies persist unless serializable guarantees are enforced; Calvin-style deterministic ordering (pre-ordered transaction log) is an alternative achieving serializability without 2PC blocking [EMERGING].

## 6. Consensus Protocols

Consensus — all correct nodes agree on a value despite failures — underpins leader election, log replication, and coordination services [ESTABLISHED].

### 6.1 Paxos and Raft

**Paxos** (Lamport, 1998/2001): proposers offer numbered proposals; acceptors accept the highest-numbered proposal they haven't promised against; a value is chosen when a majority accepts; learners learn the chosen value. Correct but notoriously difficult to understand and implement [ESTABLISHED].

**Raft** (Ongaro & Ousterhout, 2014) decomposes consensus into leader election, log replication, and safety; designed for understandability. A cluster elects a leader by majority vote; the leader appends entries to its log, replicates to followers, and commits entries replicated on a majority; state machines apply committed entries in order [ESTABLISHED]. Raft guarantees: election safety (one leader per term), log matching (same index+term ⇒ same prefix), leader completeness (new leaders contain all committed entries) [ESTABLISHED]. Implementations: etcd, Consul, TiKV, CockroachDB, LogCabin [ESTABLISHED].

### 6.2 Properties and Costs

Consensus requires a majority quorum ($\lceil (n+1)/2 \rceil$ of $n$ nodes), tolerating $f$ failures with $n \geq 2f+1$ [ESTABLISHED]. Latency is bounded by the slowest quorum member; geo-distributed Raft groups pay WAN RTT per commit [ESTABLISHED]. Consensus is unsuitable for high-throughput data replication — it coordinates *decisions* (who is leader, what is committed), not bulk data transfer [ESTABLISHED].

## 7. Failure Models and Operational Reality

Distributed databases must handle: crash failures (node dies), network partitions (messages delayed/dropped), Byzantine failures (malicious nodes — rare in databases, common in blockchain), and partial failures (some nodes slow) [ESTABLISHED]. Detection uses heartbeats and phi-accrual failure detectors; recovery uses hinted handoff, read repair, and anti-entropy [ESTABLISHED]. Operational concerns — split-brain prevention (fencing, STONITH), clock skew, thundering herds during failover, and observability — dominate real-world reliability [ESTABLISHED].

## 8. Representative Systems

| System | Model | Consistency | Partitioning | Consensus |
|---|---|---|---|---|
| Spanner | relational/NewSQL | external (TrueTime) | range (directories) | Paxos |
| CockroachDB | relational/NewSQL | serializable | range | Raft |
| DynamoDB/Cassandra | KV/wide-column | tunable (quorum) | hash/consistent | gossip |
| MongoDB | document | tunable | range/hash | Raft |
| TiDB | relational/MySQL-compat | snapshot/serializable | range | Raft (TiKV) |
| YugabyteDB | relational | serializable | hash | Raft |
| Cosmos DB | multimodel | tunable 5 levels | hash | custom |
| FoundationDB | KV | serializable | range | custom |

## 9. Deep Dive: Consistency Models and Failure Scenarios

### 9.1 Consistency Models in Practice

**Linearizability** is the gold standard: an operation takes effect instantaneously at some point between its invocation and response, as if on a single copy. Achieving it requires synchronous replication or consensus per write — Spanner does this with TrueTime and Paxos groups, paying WAN latency (~60–100ms cross-region commits) for external consistency [ESTABLISHED]. **Sequential consistency** relaxes real-time ordering: operations appear in a serial order consistent with each client's program order, but a completed operation need not be immediately visible to others — sufficient for many applications and cheaper [ESTABLISHED]. **Causal consistency** guarantees that causally related operations (write→read, read→write chains) are seen in order everywhere; concurrent operations may be ordered differently per replica. Causal consistency is achievable without global coordination using vector clocks or hybrid logical clocks [ESTABLISHED]. **Eventual consistency** guarantees only convergence absent new writes; systems add session guarantees (read-your-writes, monotonic reads) to make it usable [ESTABLISHED].

### 9.2 Failure Scenarios

- **Single node crash:** leader-follower systems elect a new leader (Raft election ~seconds); clients retry; in-flight transactions may abort. Leaderless systems serve from remaining replicas with hinted handoff [ESTABLISHED].
- **Network partition:** nodes split into islands; each may accept writes → divergence requiring reconciliation on heal. Quorum systems prevent split-brain writes by requiring majority; leader systems fence old leaders [ESTABLISHED].
- **Clock skew:** HLC-based systems degrade ordering guarantees; TrueTime systems bound uncertainty but require specialized hardware [ESTABLISHED].
- **Cascading failure:** slow nodes trigger timeouts → retries → more load → more timeouts (retry storms); mitigated by load shedding, backoff, and circuit breakers [ESTABLISHED].
- **Split-brain:** two leaders accept writes simultaneously; prevented by fencing (STONITH, epoch numbers, quorum intersection) [ESTABLISHED].

### 9.3 Operational Patterns

- **Quorum tuning:** Cassandra/Dynamo let operators choose read/write quorum sizes (W + R > N for strong consistency); tuning trades latency for consistency per operation [ESTABLISHED].
- **Read repair and anti-entropy:** leaderless systems repair divergence lazily (read repair) and periodically (Merkle-tree sync) [ESTABLISHED].
- **Backpressure and load management:** distributed systems must shed load gracefully rather than collapse [ESTABLISHED].
- **Chaos engineering:** deliberately injecting failures (Chaos Monkey, Jepsen testing) to verify correctness claims; Jepsen's analyses have found consistency bugs in many systems [ESTABLISHED].

## 10. Distributed Systems Patterns and Case Studies

### 10.1 Common Patterns

- **Sharded single-writer:** each partition has one leader; simple, consistent, but leader failure requires failover [ESTABLISHED].
- **Multi-leader active-active:** multiple writers for availability; conflict resolution required [ESTABLISHED].
- **Read replicas:** scale reads, tolerate staleness [ESTABLISHED].
- **CQRS:** separate read and write models; write-optimized commands, read-optimized queries [ESTABLISHED].
- **Event sourcing:** append-only log as source of truth; projections for queries; enables temporal queries and audit [ESTABLISHED].
- **Saga orchestration:** coordinator manages distributed transactions via compensations [ESTABLISHED].
- **Outbox pattern:** write events to an outbox table in the same transaction as state changes; relay publishes to message broker — guarantees atomic state+event publication [ESTABLISHED].

### 10.2 Case Studies

- **Amazon Dynamo (2007):** always-on shopping cart; leaderless replication, sloppy quorums, hinted handoff, Merkle-tree anti-entropy; demonstrated that availability could be traded for consistency in practice [HISTORICAL→ESTABLISHED].
- **Google Spanner (2012/2017):** globally distributed SQL with external consistency via TrueTime (GPS + atomic clocks) and Paxos replication; demonstrated that strong consistency at planet scale was feasible with hardware investment [HISTORICAL→ESTABLISHED].
- **CockroachDB:** open-source Spanner-inspired NewSQL; Raft-replicated ranges, serializable isolation, PostgreSQL-compatible wire protocol; demonstrated that distributed SQL could be practical [ESTABLISHED].
- **etcd/Consul:** Raft-based coordination services; demonstrate consensus for configuration and service discovery at scale [ESTABLISHED].
- **FoundationDB:** deterministic simulation testing for correctness; demonstrates that formal methods can verify distributed systems [ESTABLISHED].

### 10.3 Lessons Learned

- **Jepsen testing** has found consistency bugs in many widely-used systems — marketing claims of "ACID" or "serializable" don't guarantee correctness without verification [ESTABLISHED].
- **Operational complexity dominates:** the hardest problems are not algorithmic but operational — debugging distributed failures, managing failovers, and understanding emergent behavior [ESTABLISHED].
- **Application design matters most:** choosing partition keys, aggregate boundaries, and consistency requirements is often more impactful than database selection [ESTABLISHED].
- **The CAP trade-off is real but manageable:** most applications don't need strong consistency everywhere; the art is identifying where it matters [ESTABLISHED].

## 11. Consensus and Coordination in Depth

### 11.1 The Consensus Problem

Consensus requires: **agreement** (all correct nodes decide the same value), **validity** (the decided value was proposed by some node), **termination** (all correct nodes eventually decide) [ESTABLISHED]. FLP impossibility (Fischer, Lynch, Paterson, 1985) proves that in an asynchronous system with even one crash failure, no deterministic algorithm guarantees consensus — real systems use timeouts and randomization to achieve consensus with high probability [ESTABLISHED].

### 11.2 Paxos in Detail

Paxos operates in phases [ESTABLISHED]:

- **Phase 1a:** Proposer sends prepare(n) to acceptors.
- **Phase 1b:** Acceptor promises not to accept proposals numbered < n, and returns highest-numbered proposal it has accepted.
- **Phase 2a:** Proposer selects highest-numbered value from responses, sends accept(n, v).
- **Phase 2b:** Acceptor accepts if it hasn't promised a higher number.

A value is chosen when a majority of acceptors accept it; learners discover the chosen value [ESTABLISHED]. Paxos guarantees safety (no two values chosen) but not liveness (may stall under contention) [ESTABLISHED]. Multi-Paxos optimizes by electing a stable leader that skips phase 1 for subsequent proposals [ESTABLISHED].

### 11.3 Raft in Detail

Raft decomposes consensus into three subproblems [ESTABLISHED]:

- **Leader election:** nodes start as followers; if a follower doesn't hear from a leader within election timeout, it becomes candidate, increments term, votes for itself, requests votes; majority vote → leader [ESTABLISHED].
- **Log replication:** leader appends entries to its log, sends AppendEntries RPCs to followers; entry committed when replicated on majority; leader applies committed entries to state machine [ESTABLISHED].
- **Safety:** election restriction (candidate must have up-to-date log), log matching property (same index+term → same prefix), leader completeness (new leader contains all committed entries) [ESTABLISHED].

Raft's understandability advantage over Paxos led to widespread adoption (etcd, TiKV, CockroachDB, Consul) [ESTABLISHED].

### 11.4 Beyond Consensus: Coordination Services

Consensus underpins coordination services: etcd (Kubernetes configuration), ZooKeeper (distributed locks, configuration, naming), Consul (service discovery + KV) [ESTABLISHED]. These provide: distributed locks (with fencing tokens to prevent stale holders), leader election, configuration management, and service discovery [ESTABLISHED]. Applications use them to coordinate work across nodes without building consensus themselves [ESTABLISHED].

### 11.5 When NOT to Use Consensus

Consensus is expensive: majority quorum required, WAN latency for geo-distributed groups, limited throughput [ESTABLISHED]. It's appropriate for: configuration, leader election, coordination, and critical metadata — not for high-throughput data replication or bulk operations [ESTABLISHED]. Systems use consensus for control plane and replication for data plane [ESTABLISHED].

## 12. Theoretical Foundations and Formal Guarantees

### 12.1 Safety and Liveness

Distributed database guarantees decompose into safety (nothing bad happens — no lost writes, no inconsistent reads) and liveness (something good eventually happens — requests complete, replicas converge) [ESTABLISHED]. Safety properties are maintained by protocols (consensus, quorum, locking); liveness depends on timing assumptions and failure models [ESTABLISHED]. Under partitions, systems choose which safety properties to relax (consistency vs. availability) [ESTABLISHED].

### 12.2 Correctness Verification

Formal verification of distributed systems is maturing: FoundationDB's deterministic simulation testing found bugs that escaped years of production use; Jepsen's black-box testing has found consistency violations in many systems [ESTABLISHED]. Model checking, TLA+ specifications, and property-based testing are increasingly used to verify database correctness claims [ESTABLISHED]. The gap between "should be correct" and "is verified correct" remains significant [ESTABLISHED].

## 13. Limitations and Open Problems

1. **Fundamental trade-offs persist:** no system provides all of strong consistency, high availability, low latency, and partition tolerance simultaneously [ESTABLISHED].
2. **Operational complexity:** distributed failure modes are subtle; debugging requires distributed tracing and formal reasoning [ESTABLISHED].
3. **Clock dependence:** HLC-based systems degrade under clock skew; TrueTime requires GPS/atomic clocks (Spanner) [ESTABLISHED].
4. **Cross-shard transactions** remain expensive; application design (aggregate boundaries, sagas) is often the real answer [ESTABLISHED].
5. **Geo-compliance:** data residency laws force regional partitioning that conflicts with global consistency goals [EMERGING].
6. **Verification:** formal verification of distributed DB correctness (e.g., FoundationDB's simulation testing) is promising but not universal [EMERGING].

## 14. Conclusion and Synthesis

Distributed databases extend single-node guarantees across machines at the cost of coordination complexity. Replication provides availability and durability; partitioning provides scale; CAP/PACELC formalize the consistency trade-offs; 2PC/sagas/NewSQL span the spectrum from blocking atomicity to application-level compensation; consensus (Paxos/Raft) provides the agreement substrate. The design space is well-mapped; the art is choosing the right point for the workload — a theme continued in data engineering (Chapter 84; AIIS-17-084) and cloud architectures (Chapter 85; AIIS-17-085).

## Cross-References

- Chapter 81 (Database Foundations and ACID; AIIS-17-081) — single-node transactions and isolation
- Chapter 82 (Database Architectures; AIIS-17-082) — storage models distributed here
- Chapter 84 (Data Engineering; AIIS-17-084) — distributed pipelines and streaming
- Chapter 85 (Information Systems, Cloud/Edge, Interoperability; AIIS-17-085) — cloud deployment and APIs
- Chapter 6 (Linear Algebra; AIIS-02-006) — vector clocks and ordering (conceptual)
- Division 20 (AI Infrastructure; AIIS-20-*) — distributed training parallels consensus problems

## References / Further Reading

- Gilbert, S., & Lynch, N. (2002). Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web services. *ACM SIGACT News*, 33(2).
- Abadi, D. J. (2012). Consistency tradeoffs in modern distributed database system design. *IEEE Computer*, 45(2).
- Ongaro, D., & Ousterhout, J. (2014). In search of an understandable consensus algorithm. *USENIX ATC '14* — Raft.
- Lamport, L. (2001). Paxos made simple. *ACM SIGACT News*, 32(4).
- Corbett, J. C., et al. (2013). Spanner: Google's globally distributed database. *OSDI '13*.
- Thompson, C. A., et al. (2012). Calvin: Fast distributed transactions for partitioned database systems. *SIGMOD '12*.
- DeCandia, G., et al. (2007). Dynamo: Amazon's highly available key-value store. *SOSP '07*.
- Helland, P. (2015). Immutability changes everything. *CIDR '15* — event sourcing.
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly — chapters on replication and partitioning.
- Gray, C., & Cheriton, D. (1989). Leases: An efficient fault-tolerant mechanism for distributed file cache consistency. *SOSP '89*.
