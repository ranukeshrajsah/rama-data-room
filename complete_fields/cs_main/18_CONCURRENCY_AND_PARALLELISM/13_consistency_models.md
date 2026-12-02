---
id: conc-013
title: Consistency Models
domain: concurrency_and_parallelism
subdomain: consistency_models
abstract: The models that define the order in which concurrent operations are observed — sequential consistency, causal consistency, eventual consistency, release consistency, and the trade-offs between consistency and performance.
keywords: [consistency model, sequential consistency, causal consistency, eventual consistency, release consistency, memory model, happens-before]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Herlihy & Shavit — The Art of Multiprocessor Programming", "Lamport — How to Make a Multiprocessor Computer That Correctly Executes Multiprocess Programs", "Adve & Hill — A Unified Formalization of Four Shared-Memory Models"]
evidence_class: widely_accepted_practice
related: ["conc-001", "conc-003", "conc-012"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/18_CONCURRENCY_AND_PARALLELISM/13_consistency_models.md
document_type: document
last_reviewed: 2026-11-25
---

# Consistency Models

## 1. Introduction

Consistency models define the order in which concurrent operations are observed by different threads/processes. They range from strong (sequential consistency) to weak (eventual consistency), trading off consistency guarantees for performance. Understanding consistency models is essential for concurrent programming and distributed systems.

This treatise covers consistency models: sequential consistency, causal consistency, eventual consistency, release consistency, and the trade-offs between consistency and performance. It builds on the concurrency foundations treatise and complements the shared memory parallelism treatise.

## 2. Consistency Model Basics

### 2.1 What is a consistency model?

A consistency model defines the order in which memory operations are visible to different threads/processes. It specifies what guarantees a system provides about the order of operations.

### 2.2 Happens-before

The happens-before relationship defines the partial order of events in a concurrent execution. If event A happens-before event B, then A's effects are visible to B. This is used to reason about memory consistency.

## 3. Sequential Consistency

### 3.1 What is sequential consistency?

Sequential consistency (SC) requires that all threads see the same order of memory operations. It's the strongest consistency model but also the slowest.

### 3.2 Sequential consistency example

```c
// Thread 1
x = 1;
y = 1;

// Thread 2
if (y == 1) {
    x = 2;
}

// Possible SC outcomes:
// - x = 1, y = 1 (Thread 1 runs first)
// - x = 2, y = 1 (Thread 2 runs first)
// NOT possible: x = 1, y = 1 with Thread 2 seeing y=0
```

### 3.3 Sequential consistency cost

Sequential consistency requires strict ordering of memory operations, which can be expensive. It may require memory barriers or cache coherence protocols.

## 4. Causal Consistency

### 4.1 What is causal consistency?

Causal consistency requires that causally related operations are seen in the same order by all processes. Operations that are not causally related can be seen in different orders.

### 4.2 Causal consistency example

```c
// Process 1
x = 1;
send(msg, y = 1);

// Process 2
receive(msg);
if (y == 1) {
    x = 2;
}

// Causal consistency: Process 2 sees x=1 before x=2
// because the send/receive creates a causal relationship.
```

### 4.3 Causal consistency vs. sequential consistency

Causal consistency is weaker than sequential consistency: it only requires ordering of causally related operations, not all operations. This allows more concurrency but is still stronger than eventual consistency.

## 5. Eventual Consistency

### 5.1 What is eventual consistency?

Eventual consistency requires that if no new updates are made, all replicas eventually converge to the same state. It doesn't guarantee when convergence will happen.

### 5.2 Eventual consistency example

```c
// Process 1
x = 1;

// Process 2
x = 2;

// Eventual consistency: eventually, all processes see the same value of x
// (either 1 or 2, depending on which update wins).
```

### 5.3 Eventual consistency use cases

Eventual consistency is used in distributed systems where availability and partition tolerance are more important than strong consistency. Examples: DNS, Cassandra, DynamoDB.

## 6. Release Consistency

### 6.1 What is release consistency?

Release consistency requires that writes before a release operation are visible to reads after an acquire operation. It's a weaker model than sequential consistency but stronger than causal consistency.

### 6.2 Release/acquire operations

- **Release**: ensures all prior writes are visible before the release completes.
- **Acquire**: ensures all prior reads see the effects of all releases.

### 6.3 Release consistency example

```c
// Thread 1
x = 1;
release();

// Thread 2
acquire();
if (x == 1) {
    // guaranteed to see y = 1 if Thread 1 wrote y = 1 before release
}
```

## 7. Weak Consistency

### 7.1 What is weak consistency?

Weak consistency doesn't guarantee any specific ordering of memory operations. It allows maximum concurrency but requires explicit synchronization for correctness.

### 7.2 Weak consistency use cases

Weak consistency is used in systems where performance is critical and the programmer is responsible for synchronization. Examples: some GPU programming models, some distributed systems.

## 8. Consistency vs. Performance

### 8.1 Consistency-performance trade-off

Stronger consistency models provide stronger guarantees but are slower. Weaker consistency models provide weaker guarantees but are faster.

| Model | Consistency | Performance |
|---|---|---|
| Sequential | Strongest | Slowest |
| Causal | Strong | Medium |
| Release | Medium | Fast |
| Eventual | Weak | Fastest |

### 8.2 Choosing a consistency model

The choice of consistency model depends on the application:
- **Strong consistency**: financial transactions, databases.
- **Causal consistency**: distributed systems, collaborative editing.
- **Eventual consistency**: DNS, social media, eventually consistent stores.

## 9. Formal Foundations

### 9.1 Executions and histories

A concurrent execution is captured as a **history**: a set of operation invocations and responses per process, plus a real-time ordering constraint — if response of op $a$ precedes invocation of op $b$ in real time, $a \to b$ must hold in any legal execution. Each process contributes a **program order** (the order its own operations appear). A consistency model is a predicate over histories: it defines which interleavings of process orders are observable.

### 9.2 Sequential consistency (formal)

**Definition (Lamport, 1979).** A history is sequentially consistent if there exists a total order $S$ over all operations such that:

1. $S$ preserves each process's program order.
2. $S$ respects each read's observed value (a read returns the value of the most recent write to that location in $S$).

Equivalently, SC requires a single global timeline consistent with every local view — the strongest and simplest model, but the most expensive: it forbids store buffers, requires fences or conservative coherence, and serializes all writes.

### 9.3 Coherence axioms

Weaker models decompose SC into per-location axioms (from Adve & Hill / the C++ memory model):

- **Coherence (per-location order)**: for each memory location, all writes are totally ordered; reads observe the latest write in that order that happens-before them.
- **Causality**: if op $a$ "influences" op $b$ (e.g., $a$'s result was read and fed into $b$), observers must see $a$ before $b$.
- **PRAM (pipelined RAM)**: preserves program order per process for *writes* but allows reads to be reordered — weaker than SC, stronger than mere coherence.

Different models relax different axioms: eventual consistency relaxes causality and coherence across replicas; causal consistency keeps causality but drops the global total order; release consistency adds explicit synchronization edges.

## 10. Causal Consistency in Depth

### 10.1 Happens-before and causal past

Define the **happens-before** relation $\to$ as the transitive closure of program order and synchronization edges (message sends/receives, acquire/release pairs). The **causal past** of an operation is the set of all operations that happen-before it. Causal consistency requires: if op $b$ is in the causal past of op $c$, then any observer that sees $c$ must also see $b$ (with $b$'s effects). Operations with no causal relationship may be observed in different orders by different observers — this is the key relaxation versus SC.

### 10.2 Worked example

Process $P_1$: `x = 1` then `y = 1` (program order, so $x{=}1 \to y{=}1$). Process $P_2$ reads `y = 1` then reads `x`. Under causal consistency, since $P_2$ saw $y{=}1$, the write $x{=}1$ is in its causal past, so it *must* read `x = 1` — even though no global order was specified. Under pure coherence without causality, `x = 0` would be legal. This is exactly the "causal broadcast" guarantee that systems like Apache Cassandra (with causal consistency level) and certain distributed databases provide.

### 10.3 Implementation

Causal consistency is typically implemented via **vector clocks** or **version vectors**: each replica tracks, for every other replica, the latest update it has seen. On receiving an update, a replica checks whether all causally-prior updates have been applied; if not, it buffers or fetches them first. Vector clocks are $O(n)$ in replica count, which is why production systems approximate causal tracking (e.g., Dynamo-style sloppy quorums with timestamps) rather than maintain exact vectors at scale.

## 11. Release consistency and the C++ memory model

### 11.1 Release sequences

Release consistency (Gharachorloo et al., 1990) distinguishes two synchronization operations:

- **Release** (or write fence): all prior writes by this thread are made visible before the release completes — "publish" my writes.
- **Acquire** (or read fence): all subsequent reads/writes by this thread happen after the acquire — "subscribe" to what was published.

A **release sequence** extends a release to cover subsequent writes by the same or other threads until the next acquire — this models the common pattern of one thread publishing a structure while others append to it.

### 11.2 Mapping to C++11 atomics

The C++ memory model operationalizes this: `memory_order_release` on a store and `memory_order_acquire` on a load of the *same atomic variable* create a synchronizes-with edge. Combined with `memory_order_seq_cst` (the default for plain `std::atomic` operations, giving SC for atomics), C++ provides a spectrum from SC (expensive, simple) to `relaxed` (no ordering, cheapest). The rule of thumb: use `seq_cst` by default, drop to `acquire`/`release` pairs for performance-critical publication, and use `relaxed` only for counters/statistics where ordering is irrelevant.

### 11.3 Data-race freedom

The C++ model defines a **data race** as two conflicting (non-atomic or differently-ordered) accesses to the same location, at least one a write, with no happens-before edge between them — and data races are *undefined behavior*. This is stricter than hardware models: it makes "benign" races illegal by fiat, simplifying reasoning at the cost of forcing atomicity where hardware might have tolerated it.

## 12. Eventual Consistency in Depth

### 12.1 Formal definition

A system is **eventually consistent** if, in the absence of new writes, all replicas converge to the same state — but the time to convergence is unbounded and intermediate states may differ arbitrarily. There is no guarantee that a read reflects the latest write, only that *some* write's effects eventually appear.

### 12.2 Conflict resolution strategies

When concurrent writes conflict, eventual consistency requires a resolution policy:

- **Last-write-wins (LWW)**: timestamped writes; highest timestamp wins. Simple but loses updates under clock skew.
- **Multi-value registers**: keep all concurrent values, resolve at read time (e.g., Dynamo's vector clocks).
- **CRDTs (Conflict-free Replicated Data Types)**: data structures (counters, sets, maps, registers) designed so that any merge order yields the same result — convergence is guaranteed *by construction*, not by repair. State-based CRDTs exchange full state; operation-based CRDTs exchange deltas. Examples: G-Counter (grow-only), OR-Set, LWW-Register.
- **Application-level resolution**: the app reads all versions and merges semantically (e.g., a shopping cart unioning item sets).

### 12.3 Anti-entropy and read repair

Replicas periodically exchange state (**anti-entropy**, e.g., Cassandra's Merkle-tree digest exchange) to detect and repair divergence. **Read repair** triggers on read: if replicas disagree, the coordinator writes the resolved value back to stale replicas. **Hinted handoff** handles transient node failures by storing missed writes at a neighbor for later delivery. These mechanisms bound staleness probabilistically, not deterministically — which is why eventual consistency is unsuitable for balances, inventory, or anything requiring linearizability.

## 13. Session Guarantees and Practical Models

Real systems rarely expose raw consistency models; they expose **session guarantees**:

- **Read-your-writes**: a session sees its own writes immediately.
- **Monotonic reads**: a session never sees older state than a previous read.
- **Monotonic writes**: a session's writes become visible in order.
- **Writes-follow-reads**: writes after a read see at least what that read saw.

These are weaker than causal consistency but sufficient for most user-facing semantics, and cheaper to implement (often just sticky routing + per-session version tracking). **Linearizability** (Herlihy & Wing, 1990) is the strongest single-object model: every operation appears to take effect instantaneously at some point between invocation and response, consistent with real-time order — the standard for locks, registers, and compare-and-swap. It is what most lock-free data structures guarantee.

## 14. Choosing a Consistency Model

| Model | Guarantee | Cost | Use case |
|---|---|---|---|
| Sequential consistency | Global total order | Highest | Teaching, formal verification, small systems |
| Linearizability | Per-object real-time order | High | Locks, registers, CAS, databases' default |
| Causal consistency | Causally-ordered views | Moderate | Distributed caches, collaborative apps |
| Release consistency | Acquire/release edges | Moderate | C++ atomics, read-copy-update |
| Eventual consistency | Convergence only | Lowest | CDN, social feeds, analytics, CRDTs |
| Session guarantees | Per-session semantics | Low | Web apps, sticky sessions |

The trade-off is fundamental: stronger consistency requires more synchronization (fences, version vectors, consensus), which reduces concurrency and increases latency. The CAP theorem formalizes one facet — under partition, you choose consistency or availability — but even without partitions, the latency cost of strong consistency (e.g., waiting for quorum in a distributed database) is the practical price.

## 15. Formal Verification and Model Checking of Consistency

### 15.1 Checking consistency models

A consistency model is a *specification*; verifying an implementation requires showing its observable behaviors are a subset of the model's allowed histories. Techniques:

- **Litmus tests + herd**: compile small concurrent programs to a model and enumerate allowed outcomes — used to validate hardware memory models (x86 TSO, ARMv8, Power) and compiler optimizations.
- **Model checking**: SPIN/TLA+ verify that a protocol's state machine only produces SC/linearizable histories.
- **Axiomatic reasoning**: the Coq/Isabelle formalizations of memory models (e.g., the RustBelt and Iris frameworks for Rust/OCaml) prove that abstractions like RCU and hazard pointers are linearizable.

### 15.2 The role of fences

A **fence** (memory barrier) is an operation that orders memory accesses without naming a specific location. `mfence` on x86 orders all loads/stores; weaker fences (`lfence`, `sfence`) order subsets. Release/acquire operations are syntactic sugar for fences on specific addresses. Understanding fence semantics is essential for lock-free code: omitting a fence can allow a store to become visible before its associated data, producing a "torn" observation — the classic publication bug.

## 16. Weak Memory Models and Hardware Reality

### 16.1 From SC to weak ordering

Sequential consistency is expensive on real hardware. Modern CPUs implement **weakly-ordered** memory models: x86-64 uses **TSO** (Total Store Order) which allows store→load reordering via store buffers but preserves other orders; ARMv8 and RISC-V use even weaker models allowing most reorderings except those forbidden by explicit barriers (`dmb`, `fence`). The C++ memory model abstracts this: `seq_cst` maps to the strongest hardware guarantees, while `relaxed`/`acquire`/`release` map to weaker ones — the compiler inserts fences only where needed.

### 16.2 Litmus tests and herd

A **litmus test** is a minimal concurrent program whose outcome distinguishes memory models. The classic **store buffering** test:

```
Thread 1: x = 1; r1 = y;
Thread 2: y = 1; r2 = x;
```

Under SC, at least one of `r1, r2` must be 0 (can't both read the other's write before it happens). Under TSO/weak models, `r1 = r2 = 0` is allowed — both stores sit in store buffers. The **herd** tool compiles litmus tests into a formal model and enumerates all allowed outcomes, validating that hardware and compiler optimizations don't introduce forbidden behaviors.

### 16.3 The "data race = UB" contract

C++ makes data races undefined behavior — not just "undefined result" but "the compiler may do anything, including delete your program." This is stricter than hardware reality (hardware has *some* behavior for races) but necessary for optimization: compilers assume no races and reorder/eliminate accesses accordingly. Understanding this is why `std::atomic` or proper synchronization is mandatory for any shared mutable state — even "benign" races that happen to work on x86 may break under ARM or future compilers.

## 17. Case Studies: Consistency in Production Systems

### 17.1 Dynamo-style databases (eventual + tunable)

Amazon's Dynamo (and its descendants Cassandra, Riak, ScyllaDB) expose **tunable consistency**: per-operation, the client chooses $N$ (replicas), $W$ (write quorum), $R$ (read quorum). If $W + R > N$, reads are guaranteed to see the latest write (quorum intersection); if $W + R \le N$, reads may be stale — eventual consistency. This lets applications trade latency for freshness per-operation: a social feed might use $W=1, R=1$ (fast, stale); a shopping cart might use $W=2, R=2$ on $N=3$ (slower, consistent). The consistency model is a *runtime parameter*, not a fixed system property.

### 17.2 Google Spanner (external consistency)

Spanner provides **external consistency** — equivalent to linearizability across the entire database, not just per-object — using **TrueTime** (GPS + atomic clocks) to assign globally meaningful commit timestamps. Writes wait out timestamp uncertainty (typically ~7ms) to ensure no replica can have a "future" timestamp, giving a global total order consistent with real time. This is the strongest consistency model in production — and it costs latency: every commit pays the uncertainty wait. Spanner demonstrates that strong consistency is possible at scale, but only with specialized hardware (atomic clocks) and careful engineering.

### 17.3 CRDTs in collaborative editing

Figma, Google Docs, and similar tools use **CRDTs** (specifically, sequence CRDTs like RGA or YATA) to support real-time collaborative editing without a central server ordering operations. Each user's edits are operations that commute — insertions are ordered by (user ID, timestamp) rather than arrival order — so any merge order yields the same document. This is eventual consistency applied to text: users may briefly see different states, but convergence is guaranteed and automatic. The trade-off: CRDTs can't express all operations (e.g., "delete if exists" needs careful design) and can have unbounded memory growth for some types.

## 18. Exercises

1. **SC violation.** Construct a history with two processes and two variables where sequential consistency is violated but coherence holds (the classic store-buffer litmus test).
2. **Causal past computation.** Given program orders and message edges, compute the causal past of a specified operation.
3. **Vector clock merge.** Two replicas have vector clocks [3,1,0] and [1,4,2]. Compute the merged clock and the set of concurrent updates.
4. **CRDT design.** Design a grow-only set (G-Set) supporting `add` and `contains`, and prove it is a CRDT (commutative, associative, idempotent merge).
5. **Release sequence.** Trace a release sequence where thread T1 releases, T2 writes to the same location, and T3 acquires — determine which writes T3 must observe.

## 19. Conclusion

Consistency models define the order in which concurrent operations are observed, trading off consistency guarantees for performance. Understanding sequential consistency, causal consistency, eventual consistency, and release consistency is essential for concurrent and distributed programming. The treatises that follow examine concurrent data structures and parallel debugging in detail.
