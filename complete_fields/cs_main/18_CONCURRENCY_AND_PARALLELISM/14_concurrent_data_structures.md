---
id: conc-014
title: Concurrent Data Structures
domain: concurrency_and_parallelism
subdomain: concurrent_data_structures
abstract: Data structures designed for concurrent access — concurrent queues, stacks, hash tables, linked lists, and the techniques (locks, lock-free, wait-free) used to ensure thread safety.
keywords: [concurrent data structure, concurrent queue, concurrent stack, concurrent hash table, lock-free, wait-free, thread-safe]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Herlihy & Shavit — The Art of Multiprocessor Programming", "C++ Concurrency in Action", "Java Concurrency in Practice"]
evidence_class: widely_accepted_practice
related: ["conc-006", "conc-007", "conc-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/18_CONCURRENCY_AND_PARALLELISM/14_concurrent_data_structures.md
document_type: document
last_reviewed: 2026-11-25
---

# Concurrent Data Structures





## 1. Introduction

Concurrent data structures are data structures designed for concurrent access by multiple threads. They must ensure thread safety: operations must be atomic and consistent even when multiple threads access the structure simultaneously. Concurrent data structures use locks, lock-free algorithms, or wait-free algorithms to ensure correctness.

This treatise covers concurrent data structures: concurrent queues, stacks, hash tables, linked lists, and the techniques used to ensure thread safety. It builds on the synchronization primitives and lock-free treatises and complements the consistency models treatise.

## 2. Concurrent Queue

### 2.1 What is a concurrent queue?

A concurrent queue is a thread-safe queue that supports concurrent enqueue and dequeue operations. It's used for producer-consumer patterns and task queues.

### 2.2 Implementation approaches

**Lock-based**: use a mutex to protect the queue. Simple but can have contention.

**Lock-free**: use atomic operations (CAS) for enqueue/dequeue. More complex but higher concurrency.

**Wait-free**: use atomic operations with bounded steps. Strongest guarantee but hardest to implement.

### 2.3 Concurrent queue examples

- **Java `ConcurrentLinkedQueue`**: lock-free queue using CAS.
- **C++ `std::queue` with mutex**: lock-based queue.
- **Go channel**: built-in concurrent queue.

## 3. Concurrent Stack

### 3.1 What is a concurrent stack?

A concurrent stack is a thread-safe stack that supports concurrent push and pop operations. It's used for task stacks and work stealing.

### 3.2 Implementation approaches

**Lock-based**: use a mutex to protect the stack.

**Lock-free**: use CAS for push/pop (Treiber's stack).

**Wait-free**: use atomic operations with bounded steps.

### 3.3 Concurrent stack examples

- **Java `ConcurrentLinkedDeque`**: lock-free deque (can be used as stack).
- **C++ `std::stack` with mutex**: lock-based stack.
- **Go slice with mutex**: lock-based stack.

## 4. Concurrent Hash Table

### 4.1 What is a concurrent hash table?

A concurrent hash table is a thread-safe hash table that supports concurrent get, put, and remove operations. It's used for shared caches and indexes.

### 4.2 Implementation approaches

**Lock-based**: use a mutex per bucket or a global mutex.

**Lock-free**: use CAS for bucket operations.

**Striped locks**: use multiple locks for different buckets to reduce contention.

### 4.3 Concurrent hash table examples

- **Java `ConcurrentHashMap`**: uses striped locks and CAS.
- **C++ `std::unordered_map` with mutex**: lock-based.
- **Go `sync.Map`**: optimized for read-heavy workloads.

## 5. Concurrent Linked List

### 5.1 What is a concurrent linked list?

A concurrent linked list is a thread-safe linked list that supports concurrent traversal, insertion, and deletion. It's used for queues, stacks, and other data structures.

### 5.2 Implementation approaches

**Lock-based**: use a mutex to protect the list.

**Lock-free**: use CAS for insertion/deletion (Harris's algorithm).

**Wait-free**: use atomic operations with bounded steps.

### 5.3 Concurrent linked list examples

- **Java `ConcurrentLinkedQueue`**: lock-free linked queue.
- **C++ `std::list` with mutex**: lock-based.
- **Go slice with mutex**: lock-based.

## 6. Concurrent Data Structure Design

### 6.1 Thread safety

Concurrent data structures must ensure thread safety: operations must be atomic and consistent. This is achieved through locks, atomic operations, or careful design.

### 6.2 Memory consistency

Concurrent data structures must handle memory consistency: operations must be visible to all threads in a consistent order. This requires memory barriers or atomic operations.

### 6.3 Performance

Concurrent data structures must balance thread safety and performance. Locks are simple but can have contention; lock-free algorithms are complex but can have higher concurrency.

## 7. Concurrent Data Structure Libraries

### 7.1 Java

Java provides `java.util.concurrent` with concurrent collections: `ConcurrentHashMap`, `ConcurrentLinkedQueue`, `ConcurrentLinkedDeque`, `CopyOnWriteArrayList`, etc.

### 7.2 C++

C++ provides `std::mutex`, `std::atomic`, and concurrent containers in some libraries (e.g., Intel TBB, boost::lockfree).

### 7.3 Go

Go provides `sync` package with `Mutex`, `RWMutex`, `WaitGroup`, and `sync.Map` for concurrent access.

### 7.4 Python

Python's `threading` module provides locks, but the GIL limits true parallelism. For CPU-bound tasks, use multiprocessing or C extensions.

## 8. Concurrent Data Structure Patterns

### 8.1 Producer-consumer

Producer-consumer uses a concurrent queue: producers enqueue items, consumers dequeue them. The queue handles synchronization.

### 8.2 Work stealing

Work stealing uses per-worker queues: idle workers steal tasks from busy workers. Each worker has its own queue; stealing is done atomically.

### 8.3 Read-heavy workloads

For read-heavy workloads, use read-write locks or copy-on-write data structures to allow concurrent reads.

## 9. Formal Correctness: Linearizability

### 9.1 Definition

A concurrent data structure is **linearizable** if every operation appears to take effect instantaneously at some point between its invocation and response, and the resulting sequential history is correct. The instant is the **linearization point** — typically a single atomic instruction (CAS, atomic store, or load). This is the gold standard: it makes concurrent objects behave as if accessed one-at-a-time, so single-threaded reasoning applies.

### 9.2 Linearization points in practice

- **Stack push**: the CAS that links the new node is the linearization point; the value is "in" the stack from that instant.
- **Queue enqueue**: the CAS updating the tail pointer.
- **Hash table put**: the CAS installing the new bucket entry.

A structure is **non-blocking** if some thread always makes progress despite others failing/stopping. The hierarchy is: wait-free ⊂ lock-free ⊂ obstruction-free ⊂ blocking.

- **Wait-free**: every operation completes in a bounded number of steps regardless of other threads — strongest, most expensive.
- **Lock-free**: *some* thread completes in bounded steps (system-wide progress), though a single thread may starve.
- **Obstruction-free**: a thread completes if it runs in isolation — weakest non-blocking guarantee.
- **Blocking**: may deadlock or livelock (e.g., mutex-based structures).

## 10. Lock-Free Algorithms in Depth

### 10.1 CAS-based construction

Lock-free algorithms are built on **compare-and-swap** (CAS): `CAS(addr, expected, new)` atomically writes `new` iff `*addr == expected`, returning success/failure. A typical loop retries on failure:

```c
void push(Node* node) {
    while (true) {
        Node* old = head.load(acquire);
        node->next = old;
        if (CAS(&head, old, node)) return;  // success
        // else retry — head changed
    }
}
```

The ABA problem arises when `head` changes A→B→A between load and CAS: CAS succeeds but the structure's logical state differs (e.g., a node was popped and re-pushed). Solutions: **tagged pointers** (pack a counter into the pointer word, 128-bit CAS on x86-64), **hazard pointers**, or **epoch-based reclamation**.

### 10.2 Memory reclamation

Lock-free structures can't free nodes immediately — other threads may hold pointers to them. Three standard reclamation schemes:

- **Hazard pointers**: each thread publishes pointers it's about to dereference; a node is freed only when no hazard pointer references it. O(threads) scan per reclaim.
- **Epoch-based reclamation (EBR)**: global epoch counter; threads announce their epoch; a node retired in epoch $e$ is freed when all threads have passed $e$. Cheap but can delay reclamation under long-lived reads.
- **RCU (read-copy-update)**: readers run lock-free; writers copy-modify-publish and defer freeing until a grace period elapses. Used in Linux kernel and many read-heavy structures.

### 10.3 Michael-Scott queue pseudocode

The canonical lock-free FIFO uses a sentinel node and two CAS operations per enqueue (link new node, then advance tail, helping any stalled predecessor). Dequeue CASes head to skip the sentinel. The dummy/sentinel trick ensures the head always points to a node whose `next` may be null — avoiding the ambiguity of an empty queue versus a single-element queue. The algorithm is linearizable with linearization points at the successful CASes.

## 11. Treiber Stack and Variants

### 11.1 Treiber stack

The simplest lock-free structure: a singly-linked list with a CAS on `head` for push and pop. Push is wait-free-ish (one CAS, bounded retries in practice); pop requires reading `head->next` which may be concurrently modified — the classic ABA vulnerability. Tagged pointers or hazard pointers fix it.

### 11.2 Elimination backoff

Under high contention, Treiber stack's single CAS point serializes all operations. **Elimination backoff** (Hendler et al.) adds per-processor exchange arrays where opposing push/pop operations can cancel each other locally without touching the shared stack — dramatically reducing CAS contention. This is the technique behind Java's `ConcurrentLinkedDeque`-adjacent optimizations and some production stacks.

## 12. Concurrent Hash Tables

### 12.1 Design space

Concurrent hash tables balance three concerns: read concurrency, write concurrency, and resize cost. Approaches:

- **Striped locking**: partition the table into $k$ segments, each with its own lock — Java's `ConcurrentHashMap` pre-Java-8 style. Simple but write operations on the same segment serialize.
- **Fine-grained / bucket-level locking**: lock per bucket or use per-bucket CAS — Java 8+ `ConcurrentHashMap` uses synchronized blocks on bucket heads plus treeification for hot buckets.
- **Lock-free reads, locked writes**: reads traverse without locks (using volatile/atomic loads); writes use CAS or locks. `ConcurrentHashMap` achieves wait-free reads in the common case.
- **Hopscotch / Robin Hood hashing**: bounded probe sequences enable lock-free insertion with CAS on a single slot.

### 12.2 Resizing

Growing a concurrent hash table is the hard part: you can't stop the world. Strategies: **incremental rehashing** (keep old and new tables, migrate buckets lazily on access — Java 8 ConcurrentHashMap's `transfer`), or **split-ordered lists** (Harris's approach — a trie-like structure where each bucket is itself a lock-free list, grown by splitting). Incremental rehashing spreads resize cost across subsequent operations at the price of temporary dual-lookup overhead.

## 13. Read-Heavy Optimizations

For read-dominated workloads, the best concurrent structure is often no synchronization at all:

- **Immutable/persistent structures**: updates create new versions; readers see a consistent snapshot via a single atomic pointer swap (the "atomic reference" or "seqlock pointer" pattern). Cost: memory amplification.
- **Copy-on-write**: clone the structure on write; readers never block. Used by `CopyOnWriteArrayList` — excellent for rare writes, terrible for frequent ones.
- **RCU-protected structures**: readers traverse without any atomic ops; writers publish via `rcu_assign_pointer` and defer reclamation. The Linux kernel's `rcu_dereference`/`synchronize_rcu` is the canonical implementation.
- **Hazard-pointer read-mostly tables**: e.g., `concurrent_hash_map` implementations where lookups are pure loads and only writers synchronize.

## 14. Choosing a Structure

| Workload | Recommended structure |
|---|---|
| FIFO with MPMC | Michael-Scott queue, `concurrent_queue` |
| LIFO, low contention | Treiber stack with tagged pointers |
| LIFO, high contention | Elimination-backed stack |
| Key-value, mixed R/W | Striped/bucket-locked hash table |
| Key-value, read-heavy | RCU or immutable snapshot map |
| Read-mostly list | RCU list or copy-on-write |
| Priority queue | Skip list with fine-grained locks or `ConcurrentSkipListMap` |

## 15. Lock-Free Skip Lists and Priority Structures

### 15.1 Skip list concurrency

Concurrent skip lists (Heller et al.) are the standard lock-free ordered map: a probabilistic multi-level linked list where each level is a sorted list, and search descends level-by-level. Insertion and deletion use CAS on forward pointers at each level; a **mark bit** in the pointer (low bit, since pointers are aligned) tombstones nodes logically before physically unlinking them — this solves the problem that a node can't be freed while lower-level searches may still reference it. `ConcurrentSkipListMap` in Java and `tbb::concurrent_skip_list` implement this.

### 15.2 Priority queues

A concurrent priority queue needs extract-min plus insert. Options: (a) a **lock-free skip list** ordered by priority — `O(log n)` expected, wait-free reads; (b) a **bounded array-based heap** with CAS on the last level and locks on internal levels — fast for bounded sizes; (c) a **pairing heap** or **rank-pairing heap** with CAS-based meld — simpler but contention on the root. Java's `PriorityBlockingQueue` uses a single lock (simple, correct); `ConcurrentSkipListMap`-backed designs trade memory for concurrency.

## 16. Memory Ordering in Concurrent Structures

### 16.1 The publication problem

The most common bug in hand-rolled concurrent structures is a **missing fence**: a thread writes data, then publishes a pointer via a release operation, but a reader acquires the pointer and reads *stale* data because the data writes weren't ordered before the pointer store became visible. On x86's TSO model, stores are already ordered (TSO forbids store→load reordering but allows store→store reordering only via store buffers that drain in order — actually x86 preserves store order), so the bug is rarer; on ARM and RISC-V, where stores can be reordered freely, the missing `release` fence is a real hazard. This is why portable lock-free code must use `memory_order_release`/`acquire` explicitly rather than relying on hardware ordering.

### 16.2 Seq-cst vs. acquire/release cost

`memory_order_seq_cst` operations on x86 compile to `lock`-prefixed instructions or `mfence` — full fences costing ~20–40 cycles. Acquire loads are free on x86 (plain `mov`); release stores are also cheap (x86's TSO already orders stores). On ARM, both acquire and release emit `dmb`/`ldar`/`stlr` instructions — cheaper than full fences but not free. Choosing acquire/release pairs over seq_cst can improve throughput 2–5× on contended atomics while preserving correctness for publication patterns.

### 16.3 The "too weak" trap

Using `memory_order_relaxed` for a flag that guards data access is a classic bug: the flag update is atomic but doesn't order the surrounding data accesses. The fix is always the same pattern: writer does `data = ...; flag.store(true, release)`; reader does `if (flag.load(acquire)) { use(data); }`. The acquire/release pair creates the happens-before edge that makes `data` visible.

## 17. Wait-Free vs. Lock-Free Trade-offs

### 17.1 The progress hierarchy revisited

The hierarchy wait-free ⊂ lock-free ⊂ obstruction-free ⊂ blocking isn't just theoretical — it has practical consequences. **Wait-free** structures (e.g., wait-free queues by Michael & Scott, wait-free stacks via fetch-and-add on arrays) guarantee every thread completes in bounded steps, making them safe for real-time and fault-tolerant systems — but they typically use more CAS operations per operation (e.g., a wait-free queue may need $O(n)$ CAS retries in the worst case) and more memory.

**Lock-free** structures (Treiber stack, Michael-Scott queue) guarantee *system* progress — some thread always completes — but an individual thread may starve under adversarial scheduling. In practice starvation is rare because the CAS retry loop is randomized by timing, but it's not guaranteed. **Obstruction-free** (e.g., some STM implementations) only guarantee progress in isolation — weakest, rarely used alone.

### 17.2 When blocking is better

Mutex-based structures are simpler, have lower constant-factor overhead for uncontended access, and provide stronger guarantees (e.g., a mutex protects a multi-step invariant atomically, which lock-free code must express via more complex protocols). For most application code, a well-designed concurrent map with striped locks outperforms a naive lock-free structure because the lock-free one's CAS contention dominates. The rule: use lock-free only when (a) you need wait-freedom for real-time/fault-tolerance, or (b) profiling shows lock contention is the bottleneck.

## 18. Case Studies: Concurrent Structures in Production

### 18.1 Java's ConcurrentHashMap evolution

Java 5's `ConcurrentHashMap` used 16 segmented locks — simple but limited concurrency (only 16 stripes) and memory overhead. Java 8 rewrote it: reads are lock-free (plain volatile loads on bucket heads), writes synchronize on the bucket head's `synchronized` block, and hot buckets **treeify** into red-black trees when a bucket exceeds 8 entries — converting O(n) bucket scans into O(log n) tree lookups under contention. Java 9+ added bulk operations (`computeIfAbsent`, `merge`) with per-entry atomicity. This evolution mirrors the general trend: from coarse locks → fine-grained locks → lock-free reads + synchronized writes.

### 18.2 Linux kernel RCU lists

The Linux kernel's `list_head` with RCU is the canonical read-mostly concurrent structure: readers traverse the list with `rcu_read_lock()`/`rcu_dereference()` (no atomics, no fences on the read path); writers use `list_add_rcu`/`list_del_rcu` which publish via `rcu_assign_pointer` and defer freeing via `synchronize_rcu()` or `call_rcu()`. This gives wait-free reads at the cost of deferred reclamation — the kernel can have millions of RCU callbacks pending. It's used for routing tables, file descriptor tables, and module lists — anywhere reads vastly outnumber writes.

### 18.3 Go's sync.Map

Go's `sync.Map` is a specialized concurrent map optimized for two cases: (a) keys that are written once and read many times (e.g., config, caches), and (b) disjoint key sets per goroutine. It uses a read-only atomic map for the common case (no locks on reads) plus a dirty map with a mutex for writes; when the dirty map grows, it promotes to read-only via an atomic swap. This is a pragmatic design: it sacrifices general-purpose performance for the common read-heavy pattern, demonstrating that "concurrent data structure" often means "specialized for your access pattern."

## 19. Design Principles for Concurrent Structures

Several recurring principles emerge across all concurrent data structures:

1. **Separate read and write paths.** Reads should be wait-free or lock-free even if writes take locks — most workloads are read-dominated, and read scalability matters most.
2. **Defer reclamation.** Never free memory immediately after unlinking — other threads may hold references. Hazard pointers, epoch reclamation, or RCU grace periods are mandatory for lock-free correctness.
3. **Minimize shared mutable state.** Every shared write is a potential contention point and ordering hazard. Per-thread or per-shard state eliminates most synchronization.
4. **Choose the weakest sufficient guarantee.** Linearizability is expensive; many applications need only sequential consistency per-object, causal consistency, or even eventual consistency. Don't pay for guarantees you don't use.
5. **Test under adversarial scheduling.** Correctness under all interleavings can't be tested exhaustively — use model checking, stress testing with injected delays, and sanitizer tools.

## 20. Exercises

1. **Linearization point.** For the Michael-Scott enqueue, identify the linearization point and argue why a concurrent dequeue either sees the new node or correctly doesn't.
2. **ABA scenario.** Construct a concrete interleaving where Treiber stack pop's CAS succeeds incorrectly due to ABA, and show how a tagged pointer prevents it.
3. **Progress hierarchy.** Give an example of an obstruction-free but not lock-free algorithm and explain the difference.
4. **Reclamation comparison.** Compare hazard pointers vs. epoch reclamation on (a) read latency, (b) memory overhead, (c) worst-case reclamation delay.
5. **Hash table choice.** A cache serves 99% reads, 1% writes, keys are strings, table must support range queries. Recommend a structure and justify.

## 21. Conclusion

Concurrent data structures are essential for concurrent programming, providing thread-safe data structures for queues, stacks, hash tables, and linked lists. Understanding their implementation approaches (locks, lock-free, wait-free) and design trade-offs is critical for concurrent programming. The treatises that follow examine parallel debugging and other concurrency topics in detail.
