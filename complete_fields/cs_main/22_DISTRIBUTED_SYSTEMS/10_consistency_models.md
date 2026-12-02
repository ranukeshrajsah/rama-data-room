---
id: ds-10-consistency-models
title: "Consistency Models and Eventual Consistency"
domain: distributed-systems
subdomain: theory
description: "The spectrum of consistency guarantees in distributed systems: from strong consistency (linearizability, sequential consistency) through causal consistency to eventual consistency. Covers formal definitions, implementations, use cases, and the CAP/PACELC trade-offs that determine which model is appropriate for each workload."
abstract: "This treatise maps the landscape of consistency models. It defines linearizability (strongest, real-time ordering), sequential consistency, causal consistency, read-your-writes, monotonic reads, and eventual consistency. For each, it provides formal semantics, examples of violations, implementation techniques (consensus, vector clocks, CRDTs), and performance characteristics. It examines eventual consistency in depth—when it converges, how conflicts are resolved, and why it's the default for many distributed systems. It discusses the CAP theorem's implications and provides practical guidance for choosing consistency levels."
keywords: [consistency models, linearizability, sequential consistency, causal consistency, eventual consistency, CAP, PACELC]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Herlihy & Wing — 'Linearizability: A Correctness Condition for Concurrent Objects', TOPLAS 1990"
  - "Lamport — 'How to Make a Multiprocessor Computer That Correctly Executes Multiprocess Programs', IEEE Trans. Computers 1979"
  - "Kleppmann — 'Designing Data-Intensive Applications', Ch. 5"
  - "Vogels — 'Eventually Consistent', CACM 2009"
evidence_class: mathematically_proven
related: [ds-01-foundations, ds-08-replication, db-08-isolation-levels]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/10_consistency_models.md
document_type: document
last_reviewed: 2026-11-25
---

# Consistency Models and Eventual Consistency

## 1. The Consistency Spectrum

Consistency models define what guarantees a distributed system provides about the visibility and ordering of operations. They range from strong (strict ordering, real-time) to weak (eventual convergence).

```
Strong ←————————————————————→ Weak
Linearizable > Sequential > Causal > Read-Your-Writes > Eventual
```

Stronger consistency = simpler reasoning but higher latency/cost. Weaker consistency = better performance but more anomalies.

## 2. Linearizability

**Definition**: operations appear to execute atomically, in real-time order. If operation A completes before operation B begins, B must see A's effects.

**Properties**:
- **Real-time order**: respects wall-clock ordering of non-overlapping operations.
- **Atomicity**: no operation appears partially executed.
- **Single copy semantics**: as if there's one copy of data.

**Implementation**: consensus (Paxos/Raft), locks, or single-threaded event loop.

**Examples**: etcd, ZooKeeper, Spanner, DynamoDB consistent reads, MongoDB linearizable reads.

**Cost**: requires coordination; higher latency (~1–5ms); lower throughput.

## 3. Sequential Consistency

**Definition**: operations appear to execute in some sequential order consistent with program order, but not necessarily real-time order.

**Difference from linearizability**: doesn't respect real-time ordering. Two operations can appear in either order if they overlap in time.

**Example**: process P1 writes x=1 then reads y; process P2 writes y=1 then reads x. Sequential consistency allows both to see stale values; linearizability doesn't.

**Implementation**: total order broadcast, consensus without real-time guarantees.

**Use**: some distributed memory systems, certain database isolation levels.

## 4. Causal Consistency

**Definition**: operations that are causally related appear in causal order; concurrent operations may appear in any order.

**Causality**: operation A happens-before B if:
- Same process: A precedes B in program order.
- Message passing: send happens-before receive.
- Transitivity: if A→B and B→C, then A→C.

**Implementation**: vector clocks, version vectors, dependency tracking.

**Example**: comment system—if user posts comment then likes it, others see like after comment.

**Use**: collaborative editing, social networks, distributed caches.

## 5. Session Guarantees

Weaker than causal but useful for single-client consistency:

- **Read-your-writes**: client sees its own writes immediately.
- **Monotonic reads**: client never sees older data than it saw before.
- **Monotonic writes**: client's writes are applied in order.
- **Writes-follow-reads**: client's writes are ordered after its reads.

**Implementation**: session stickiness, version vectors per session, read-from-leader for own writes.

**Use**: web applications, mobile apps, user-facing systems.

## 6. Eventual Consistency

**Definition**: if no new updates are made, all replicas eventually converge to the same value. Reads may return stale data indefinitely if updates continue.

**Properties**:
- **Convergence**: replicas eventually agree.
- **No real-time guarantee**: stale reads possible.
- **No ordering guarantee**: concurrent updates may resolve arbitrarily.

**Conflict resolution**:
- **Last-write-wins (LWW)**: timestamp-based; simple but lossy.
- **CRDTs**: automatic merge without conflicts.
- **Application-level**: custom merge logic.
- **Manual**: flag for human resolution.

**Implementation**: gossip protocols, anti-entropy, hinted handoff, read repair.

**Examples**: Cassandra (default), DynamoDB (default), Riak, CouchDB, DNS.

**Use**: high-availability systems, caching, analytics, social feeds.

## 7. Formal Definitions

### 7.1 Linearizability (Herlihy & Wing)

An execution is linearizable if operations can be reordered to a sequential execution that:
- Respects real-time order (if op1 completes before op2 begins, op1 precedes op2).
- Respects each object's sequential specification.

### 7.2 Sequential Consistency (Lamport)

An execution is sequentially consistent if operations can be reordered to a sequential execution that:
- Respects program order (each process's operations in order).
- Respects each object's sequential specification.

Doesn't require real-time order.

### 7.3 Causal Consistency

An execution is causally consistent if:
- Operations causally related appear in causal order.
- Concurrent operations may appear in any order.
- Each object's operations respect its sequential specification.

### 7.4 Eventual Consistency

Not a formal model but a practical guarantee: replicas converge if updates stop. Formalized as "eventual consistency" in Vogels (2009): if no new updates, all replicas eventually return the same value.

## 8. CAP and PACELC Implications

### 8.1 CAP Theorem

During network partitions:
- **CP**: prioritize consistency; reject requests that can't be consistent.
- **AP**: prioritize availability; serve stale data.

Outside partitions:
- **CA**: both consistent and available (requires no partition tolerance).

### 8.2 PACELC

Even without partitions:
- **EL**: else (no partition), latency vs consistency trade-off.
- **PC**: else, preserve consistency.

Strong consistency requires coordination → higher latency. Eventual consistency → lower latency.

## 9. Practical Examples

### 9.1 Database Isolation Levels

Map to consistency models:
- **SERIALIZABLE** ≈ linearizability (for transactions).
- **REPEATABLE READ** ≈ snapshot isolation (causal-ish).
- **READ COMMITTED** ≈ read committed (weak).
- **READ UNCOMMITTED** ≈ no isolation.

See treatise db-08 for details.

### 9.2 Distributed Caches

- **Redis**: synchronous replication option; async default (eventual).
- **Memcached**: no replication; eventual via TTL.
- **CDN**: edge caching; eventual consistency via TTL/purge.

### 9.3 DNS

- **Eventually consistent**: TTL-based; changes propagate asynchronously.
- **Authoritative servers**: strong consistency within zone.

### 9.4 Social Media Feeds

- **Eventual consistency**: feed updates propagate; users may see stale data briefly.
- **Causal consistency**: comments appear after posts; likes after comments.

## 10. Choosing a Consistency Model

| Workload | Recommended Model | Rationale |
|---|---|---|
| Financial transactions | Linearizable | Strong guarantees required |
| User sessions | Read-your-writes | User expects to see own changes |
| Social feeds | Causal or eventual | Timeliness > strict consistency |
| Caching | Eventual | Stale data acceptable |
| Configuration | Linearizable | All nodes must agree |
| Analytics | Eventual | Approximate results OK |

## 11. Summary

Consistency models define the guarantees distributed systems provide. Linearizability is strongest but costly; eventual consistency is weakest but fastest. Causal consistency and session guarantees offer middle grounds. The CAP theorem frames the fundamental trade-offs; PACELC extends to latency. Choosing the right model is a workload-driven decision—match consistency guarantees to application requirements, not to theoretical ideals.

## 12. Worked Examples of Consistency Violations

Abstract definitions become concrete through executions that *violate* each model. Consider two processes, $P_1$ and $P_2$, and two registers $x$ and $y$, each initially 0.

**Execution $E_1$ (the classic sequential-consistency vs linearizability separator):**

1. $P_1$: $x \leftarrow 1$; then $P_1$ reads $y$.
2. $P_2$: $y \leftarrow 1$; then $P_2$ reads $x$.

Suppose $P_1$ reads $y = 0$ and $P_2$ reads $x = 0$. Is this execution legal?

- **Linearizability:** No. If $P_1$'s read of $y$ returned 0, then $P_2$'s write $y \leftarrow 1$ had not yet linearized when the read occurred; symmetrically for $P_2$'s read of $x$. The two reads would have to be ordered *before* the two writes in real time, but the writes complete (in real time) interleaved with the reads—no linearization exists. Formally, whichever write linearizes first must be visible to the other process's read if that read begins after the write completes; arranging both reads to miss both writes forces one read to begin before a write that completed before it began—a real-time violation.
- **Sequential consistency:** Yes. Order the operations as $P_1: x\leftarrow1$, $P_2: y\leftarrow1$, $P_1: \text{read } y (=0)$, $P_2: \text{read } x (=0)$. This respects each process's program order and each register's sequential spec, yet ignores real-time order. Sequential consistency permits "time travel" that linearizability forbids.
- **Causal consistency:** Also yes—none of the four operations are causally related (no message passing, different processes), so any order respecting program order suffices.

**Execution $E_2$ (causal violation).** A user posts a comment, then likes it; a friend should see the like imply the comment exists. If a replica shows the like but not the comment, causality is violated: the like *happened-after* the comment in the same session (program order ⇒ happens-before), so any replica serving the like must also serve the comment. Eventual consistency permits this anomaly; causal consistency forbids it.

**Execution $E_3$ (read-your-writes violation).** A client updates its profile name and immediately reloads the page, seeing the old name. Read-your-writes forbids this *for that client* even while other clients may see stale data—a crucial distinction: session guarantees are per-client, not global.

## 13. Formal Machinery: Vector Clocks and Happens-Before

Causal consistency is implemented with **vector clocks** (or version vectors). Each node $i$ maintains a vector $V_i = \langle c_1, \dots, c_n \rangle$ where $c_j$ counts events known to have originated at node $j$.

Rules:

- On local event: increment own component, $c_i \leftarrow c_i + 1$.
- On send: piggyback the sender's vector on the message.
- On receive of message with vector $V_m$: $V_i[j] \leftarrow \max(V_i[j], V_m[j])$ for all $j$, then increment $c_i$.

**Definition (happens-before, $\to$).** Event $a \to b$ iff (i) $a$ and $b$ are on the same node and $a$ precedes $b$ in that node's local order, (ii) $a$ is a send whose message is received as $b$, or (iii) transitivity through (i)–(ii).

**Theorem (vector-clock characterization of happens-before).** $a \to b$ iff $V(a) < V(b)$ componentwise and strictly in at least one component. Concurrent events have incomparable vectors.

*Proof sketch.* ($\Rightarrow$) Each rule above only increments components or takes componentwise maxima, so causally prior events produce strictly smaller vectors. ($\Leftarrow$) If $V(a) < V(b)$, trace the chain of maxima/increments that produced $b$'s vector; each step corresponds to a program-order or message edge, yielding an $a \to b$ path. $\square$

Causal consistency then reduces to: **deliver updates in happens-before order**. A replica may buffer update $b$ until all updates $a$ with $a \to b$ have arrived. This is exactly what Dynamo-style systems do with *version vectors* per key: a put carries the writer's vector; a replica stores versions and only exposes a version once all its causal predecessors are present (or marks them concurrent for conflict resolution).

## 14. Implementation Techniques Compared

| Model | Core mechanism | Coordination cost | Typical latency impact |
|---|---|---|---|
| Linearizable | Consensus / single leader per object | Quorum write + read | +1 RTT minimum |
| Sequential | Total-order broadcast | Broadcast to all | +1 RTT, weaker than lin. |
| Causal | Vector clocks + dependency tracking | Metadata per update; buffering | Small; no global sync |
| Read-your-writes | Route reads of own writes to leader / session token | Session stickiness | Low |
| Eventual | Gossip + anti-entropy + conflict resolution | Background only | None on read path |

**Derivation: why linearizability costs a quorum.** A linearizable register must return the value of the most recent completed write. During a network partition, replicas on opposite sides cannot distinguish "I am the majority" from "I am cut off"; without a quorum intersection property, two partitions could each accept writes and later merge inconsistently. Requiring a majority intersection ($|W| + |R| > N$ for write/read quorums) is the standard way to guarantee that any read quorum overlaps any prior write quorum, forcing reads to see the latest write—or to fail. This is the same quorum argument underlying Paxos/Raft and is why strongly consistent reads cannot be served from a single arbitrary replica.

## 15. Eventual Consistency Deep Dive

Vogels' formulation: *if no new updates are made to a given data item, eventually all accesses to that item will return the last updated value.* Three properties are usually bundled under the term:

1. **Convergence** — replicas that stop receiving updates agree.
2. **Propagation** — updates eventually reach all replicas.
3   . **Reconciliation** — concurrent conflicting updates are resolved deterministically so all replicas pick the same winner.

The third is where systems differ:

- **Last-write-wins (LWW):** each update carries a timestamp; highest timestamp wins. Simple, deterministic, but *lossy*: two concurrent writes to the same key silently discard one. LWW is safe only when concurrent writes to one key are rare or semantically commutative (e.g., counters approximated by max).
- **CRDTs:** data types whose merge operation is commutative, associative, and idempotent, so replicas converge regardless of delivery order. A grow-only counter, an OR-set (add-wins observed-remove set), and a LWW-element-set are standard examples. CRDTs make *some* conflicts impossible by construction rather than resolving them after the fact.
- **Application-level merge:** the system exposes sibling versions and lets application code merge (e.g., DynamoDB's `siblings` in the original design). Maximum flexibility; pushes correctness burden to the app.
- **Manual reconciliation:** flag conflicts for humans—appropriate for low-frequency, high-value conflicts.

**When eventual consistency is the right choice:** read-heavy workloads where staleness of seconds is acceptable (feeds, caches, search indexes, analytics replicas), systems where availability during partitions outweighs freshness (AP per CAP), and cases where conflicts are rare or commutative by domain design.

**When it is wrong:** anything where a user must observe their own write (session guarantees suffice), where concurrent updates to the same key are common and lossy resolution corrupts state (counters, balances, inventory), and where regulatory or correctness requirements demand a defined order.

## 16. Composition and Transitivity Pitfalls

Consistency models do not always compose cleanly:

- **Stale reads via caches:** a linearly consistent database fronted by an eventually consistent cache is, to the client, eventual. The weakest link defines the guarantee.
- **Read-your-writes across services:** guaranteeing it for service A's writes read via service B requires propagating session/version metadata across the boundary—most "we have RYW" claims hold only within one service.
- **Causal consistency vs. cross-service calls:** if service A calls service B synchronously, A's call is causally prior to B's effects only if the dependency is recorded; without explicit context propagation, causal guarantees silently degrade to eventual.

**Rule of thumb:** document the consistency level of every hop in a request path; the end-to-end guarantee is the minimum, not the product, of the per-hop guarantees.

## 17. Exercises

1. **Model classification.** For each system behavior, name the strongest consistency model it satisfies: (a) Redis `WAIT` command after `SET`; (b) Cassandra `QUORUM` read/write with `CL=QUORUM`; (c) a CDN edge cache honoring `Cache-Control: max-age`; (d) ZooKeeper `getData` after a successful `setData`.
2. **Vector clock exercise.** Three nodes $A, B, C$ start at $\langle0,0,0\rangle$. $A$ sends to $B$; $B$ sends to $C$; $A$ and $C$ concurrently send to $B$. Compute the vector clock at $B$ after each receive and identify which pairs of events are concurrent.
3. **Violation construction.** Draw an execution (events + responses) that is causally consistent but not sequentially consistent. Explain why causality permits it.
4. **CAP placement.** A multi-region key-value store chooses AP with LWW. Describe one concrete user-visible anomaly during a partition and one mitigation that does not require giving up AP.
5. **Design problem.** Design a comment system needing: comments visible in causal order, likes causally after their comments, and read-your-writes for the author. Specify which mechanisms (vector clocks, session routing, quorum reads) you would deploy and where.

## 18. Testing Consistency Guarantees

Consistency claims are easy to assert and hard to verify. Two practical approaches:

**Model-based testing (Jepsen-style).** Generate random histories of operations against a cluster, record every invocation and response, then run a *checker* that searches for an equivalent sequential (or linearizable, causal, etc.) execution consistent with real-time order. If no valid reordering exists, the checker reports the minimal violating history. This catches subtle bugs—e.g., a "serializable" database that actually permits write skew under a particular interleaving—far better than hand-written test cases, because the interleavings that break systems are rarely the ones humans imagine.

**Invariant checking under faults.** Consistency bugs surface disproportionately during partitions and failovers. The methodology: run the checker continuously while a fault injector (toxiproxy, chaos mesh, iptables rules) delays, drops, or partitions traffic. Any history produced *during* a partition must still satisfy the model's guarantees—or the system must have refused the operations (which is itself the guarantee, e.g., linearizable reads returning errors rather than stale data).

**Practical checklist before claiming a model:**

1. Define the model formally enough to write a checker (or cite the spec).
2. Identify which operations carry ordering metadata (timestamps, vector clocks, fencing tokens).
3. Enumerate the anomaly classes the model permits (stale reads, lost updates, write skew) and confirm the application tolerates each.
4. Run fault-injection tests for at least the partition and clock-skew cases.
5. Document the *end-to-end* guarantee separately from per-component guarantees, since caches, proxies, and secondary indexes routinely weaken the effective model.

## 19. Further Reading

- Herlihy & Wing, "Linearizability: A Correctness Condition for Concurrent Objects," *ACM TOPLAS* 12(3), 1990—the standard definition.
- Lamport, "How to Make a Multiprocessor Computer That Correctly Executes Multiprocess Programs," *IEEE Trans. Computers* 28(9), 1979—sequential consistency and happens-before.
- Vogels, "Eventually Consistent," *CACM* 52(1), 2009—the classic AP-system treatment.
- Kleppmann, *Designing Data-Intensive Applications*, Ch. 5—consistency models in practice.
- Burckhardt et al., "Cloud Types: Acquiring Consistency in Cloud Services," *CIDR 2012*—a more expressive model taxonomy.
- Kleppmann, "How to do distributed locking" (2016) and the accompanying critique of Redlock—essential reading on why mutual exclusion and consistency interact dangerously.
- Terry et al., "Session Guarantees for Weakly Consistent Replicated Data" (PDIS 1994)—the original formalization of read-your-writes and monotonic guarantees.
- Bailis et al., "Highly Available Transactions: Virtues and Limitations" (VLDB 2014)—when weaker consistency enables availability.
- Shapiro et al., "Conflict-free Replicated Data Types" (SSS 2011)—the formal basis for automatically convergent eventual consistency.
