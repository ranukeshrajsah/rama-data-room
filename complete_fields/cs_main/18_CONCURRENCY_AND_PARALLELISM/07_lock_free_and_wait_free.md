---
id: conc-007
title: Lock-Free and Wait-Free Data Structures
domain: concurrency_and_parallelism
subdomain: lock_free
abstract: Concurrent data structures that don't require locks — lock-free (system-wide progress) and wait-free (thread-specific progress) algorithms using atomic operations like CAS, and the trade-offs between simplicity and performance.
keywords: [lock-free, wait-free, atomic, CAS, concurrent data structure, lock-free stack, lock-free queue, ABA problem]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Herlihy & Shavit — The Art of Multiprocessor Programming", "Michael & Scott — Simple, Fast, and Practical Non-Blocking and Blocking Concurrent Queue Algorithms", "Treiber — Systems Programming: Coping with Parallelism"]
evidence_class: widely_accepted_practice
related: ["conc-001", "conc-006", "conc-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/18_CONCURRENCY_AND_PARALLELISM/07_lock_free_and_wait_free.md
document_type: document
last_reviewed: 2026-11-25
---

# Lock-Free and Wait-Free Data Structures


## 1. Introduction

Lock-free and wait-free data structures are concurrent data structures that don't require locks. They use atomic operations (compare-and-swap, fetch-and-add) to ensure progress without blocking. Lock-free algorithms guarantee system-wide progress (at least one thread makes progress); wait-free algorithms guarantee thread-specific progress (every thread makes progress in a bounded number of steps).

This treatise covers lock-free and wait-free data structures: their algorithms, guarantees, and trade-offs. It builds on the synchronization primitives treatise and complements the concurrent data structures treatise.

## 2. Lock-Free vs. Wait-Free

### 2.1 Lock-free

A lock-free algorithm guarantees that at least one thread makes progress in a finite number of steps, even if other threads are delayed or fail. It doesn't guarantee that every thread makes progress.

**Example**: Treiber's lock-free stack — `push` and `pop` use compare-and-swap; if CAS fails, retry.

### 2.2 Wait-free

A wait-free algorithm guarantees that every thread makes progress in a bounded number of steps, regardless of other threads. It's the strongest guarantee but hardest to implement.

**Example**: atomic counters, atomic flags — every thread completes in bounded steps.

### 2.3 Comparison

| Property | Lock-free | Wait-free |
|---|---|---|
| Progress guarantee | System-wide | Thread-specific |
| Complexity | Moderate | High |
| Performance | Good | Variable |
| Use case | General concurrent data structures | Real-time, critical sections |

## 3. Atomic Operations

### 3.1 Compare-and-swap (CAS)

CAS is the most common atomic operation for lock-free algorithms. It atomically compares a variable to an expected value and swaps it with a new value if they match:

```c
bool CAS(int* addr, int expected, int new_value) {
    if (*addr == expected) {
        *addr = new_value;
        return true;
    }
    return false;
}
```

CAS is the foundation of most lock-free algorithms.

### 3.2 Other atomic operations

- **Fetch-and-add**: atomically add to a variable and return old value.
- **Test-and-set**: atomically read and write a variable.
- **Load-link/store-conditional**: load value, perform operations, store if unchanged.

## 4. Lock-Free Stack

### 4.1 Treiber's stack

Treiber's stack is a simple lock-free stack using CAS:

```c
struct Node {
    int value;
    struct Node* next;
};

struct Stack {
    struct Node* top;
};

void push(struct Stack* stack, int value) {
    struct Node* node = malloc(sizeof(struct Node));
    node->value = value;
    do {
        node->next = stack->top;
    } while (!CAS(&stack->top, node->next, node));
}

int pop(struct Stack* stack) {
    struct Node* top;
    do {
        top = stack->top;
        if (top == NULL) return -1;
    } while (!CAS(&stack->top, top, top->next));
    int value = top->value;
    free(top);
    return value;
}
```

### 4.2 ABA problem

The ABA problem occurs when a CAS succeeds but the value has changed and changed back. Example: thread A reads value X, thread B changes it to Y and back to X, thread A's CAS succeeds but the state is different. This can cause incorrect behavior in some algorithms.

**Mitigation**: use tagged pointers (add a version counter to the pointer) or use hazard pointers.

## 5. Lock-Free Queue

### 5.1 Michael-Scott queue

The Michael-Scott queue is a classic lock-free queue using CAS. It has a head and tail pointer; enqueue adds to the tail, dequeue removes from the head. It handles the ABA problem with tagged pointers.

### 5.2 Queue operations

**Enqueue**: create a new node, CAS it onto the tail.

**Dequeue**: CAS the head to the next node, return the old head's value.

## 6. Lock-Free Hash Table

### 6.1 Lock-free hash table

Lock-free hash tables use atomic operations for insertion, deletion, and lookup. They're complex but provide high concurrency.

### 6.2 Implementation approaches

- **Open addressing**: use CAS to claim slots.
- **Chaining**: use lock-free lists for buckets.
- **Hopscotch hashing**: use CAS for probing.

## 7. Wait-Free Algorithms

### 7.1 Wait-free counters

Wait-free counters use atomic operations (fetch-and-add) to increment/decrement without blocking. Every thread completes in bounded steps.

### 7.2 Wait-free flags

Wait-free flags use atomic operations (test-and-set, compare-and-swap) to set/clear flags without blocking.

## 8. Trade-offs

### 8.1 Lock-free advantages

- **No deadlock**: lock-free algorithms can't deadlock.
- **No priority inversion**: no locks means no priority inversion.
- **Fault tolerance**: if a thread fails, others can still make progress.
- **Performance**: can be faster than lock-based algorithms for high contention.

### 8.2 Lock-free disadvantages

- **Complexity**: lock-free algorithms are complex and error-prone.
- **ABA problem**: CAS-based algorithms can suffer from ABA.
- **Memory reclamation**: lock-free algorithms need careful memory management (hazard pointers, epoch-based reclamation).
- **Performance**: can be slower than lock-based for low contention.

## 9. Memory Reclamation

### 9.1 The problem

Lock-free algorithms can have threads accessing memory that another thread is trying to free. This requires safe memory reclamation.

### 9.2 Solutions

- **Hazard pointers**: threads declare which pointers they're accessing; memory is freed only when no thread hazards it.
- **Epoch-based reclamation**: memory is freed only when all threads have passed an epoch.
- **Reference counting**: count references to memory; free when count reaches zero.

## 10. Conclusion

Lock-free and wait-free data structures provide high-performance, deadlock-free concurrent data structures using atomic operations. Understanding their algorithms, guarantees, and trade-offs is essential for high-performance concurrent programming. The treatises that follow examine parallel algorithms, GPU computing, and performance in detail.

## 11. Correctness Arguments for Lock-Free Algorithms

### 11.1 Linearizability as the correctness criterion

The standard correctness condition for concurrent objects is **linearizability**: every operation appears to take effect instantaneously at some point between its invocation and response, and the resulting sequential history is correct per the object's sequential specification. Treiber's stack is linearizable because each successful CAS defines the linearization point — the push linearizes when its CAS succeeds, the pop when its CAS on `top` succeeds.

The subtlety is that failed CAS attempts are not observable: a thread that retries doesn't change state. So the proof obligation reduces to showing that *some* CAS succeeds in every finite execution — which is exactly the lock-freedom property, and it follows because at least one thread is always running (the scheduler guarantees a thread executes its CAS eventually, and if the value hasn't changed it succeeds; contention can delay but not prevent success since CAS is atomic).

### 11.2 Proving lock-freedom

The standard argument structure:

1. Identify the linearization point for each operation (a single atomic instruction).
2. Show that every CAS retry loop either succeeds (linearizing the op) or observes a state change caused by another thread's successful CAS.
3. Since state changes are finite between quiescent periods and at least one thread runs, some thread's CAS must eventually succeed — system-wide progress.

Wait-freedom needs a stronger argument: bound the number of retries. This is why wait-free structures avoid CAS loops on shared heads — e.g., a wait-free counter uses a single `fetch_add` (one atomic step total, no retry), and wait-free queues use more exotic constructions (e.g., arrays with per-slot states, or the fast-path-slow-path combination where the slow path uses a lock — technically "fast-path wait-free").

## 12. The Michael–Scott Queue in Detail

The lock-free queue (1996) is the canonical nontrivial lock-free structure. Its design solves problems Treiber's stack doesn't have:

- **Two pointers**: `head` points to a dummy node; `tail` points to the last real node. Dequeue advances `head`, enqueue CASes `tail->next` then `tail`.
- **The dequeue race**: dequeue reads `head->next`; if it's NULL, the queue is *possibly* empty — but an enqueue may be in flight, so dequeue must re-check `tail` (the "almost empty" case) to avoid falsely reporting empty.
- **Enqueue's two-step CAS**: first CAS `tail->next` from NULL to new node, then CAS `tail` to the new node. Between the two, `tail` lags — another enqueuer may help by CASing `tail` forward (the "helping" mechanism). Helping is what makes the algorithm lock-free: a stalled thread's work is completed by others.
- **ABA on tail**: solved with tagged pointers — `(ptr, tag)` pairs where tag increments on each update, so CAS compares both.

Pseudocode for enqueue:

```
enqueue(Q, node):
  node->next = NULL
  loop:
    tail = Q.tail; next = tail->next
    if next == NULL:
      if CAS(&tail->next, NULL, node):       // link node
        CAS(&Q.tail, tail, node)            // advance tail (may fail; help)
        return
    else:
      CAS(&Q.tail, tail, next)              // help advance tail
```

## 13. ABA and Memory Reclamation Deep Dive

### 13.1 ABA in detail

```
T1: reads top = A
T2: pops A, pops B, pushes A again   (ABA: top is A again, different node)
T1: CAS(top, A, A->next) succeeds — but A->next is stale garbage
```

The CAS succeeds because `top` *looks* unchanged, but the node A was freed and reallocated — `A->next` points into reclaimed memory. Tagged pointers fix this by making the compared value `(pointer, version)` where version changes on every update. The cost: double-width CAS (DCAS) isn't available on all hardware — x86 lacks native 16-byte CAS for general use (CMPXCHG16B exists but is slow and restricted); the workaround is packing tag into unused pointer bits (pointer tagging / low-bit tagging on aligned allocations).

### 13.2 Memory reclamation: hazard pointers vs. epochs

The reclamation problem: a thread reads `node->next` then gets preempted; another thread pops and frees `node`; on resumption the first thread dereferences freed memory. Solutions:

- **Hazard pointers** (Maged Michael): each thread publishes a small set of pointers it's about to dereference; a reclaimer scans all hazard lists before freeing — O(p) scan per reclamation batch. Practical, used in production allocators.
- **Epoch-based reclamation (EBR)**: global epoch counter; threads announce their epoch on entry/exit to read-side critical sections; memory freed two epochs ago is safe because no thread can still hold a pointer into it. Cheaper scans (just epoch numbers) but requires every read to be wrapped in an epoch guard.
- **RCU (read-copy-update)**: the Linux-kernel variant — writers copy-and-publish, readers traverse lock-free, reclamation deferred until a grace period (context switch / quiescent state) passes. Extremely fast reads, complex writer side.
- **Reference counting / hazard-free designs**: avoid reclamation entirely via immutable structures or deferred freeing to a single thread.

## 14. Practical Lock-Free Components

Production systems use lock-free pieces selectively:

- **`std::atomic` flags/counters**: wait-free by construction (single atomic ops), ubiquitous.
- **Lock-free stacks**: Treiber's is ~20 lines but suffers under high contention — CAS retries scale poorly (contention ∝ p² on some workloads).
- **Concurrent queues**: Michael–Scott in `boost::lockfree`, `moodycamel::ConcurrentQueue` (a high-performance variant using per-producer sub-queues to reduce contention), Java's `ConcurrentLinkedQueue`.
- **Memory allocators**: per-thread caches + lock-free central free lists (jemalloc, mimalloc, tcmalloc) — the canonical lock-free-at-scale component.
- **Work-stealing deques**: Chase–Lev — owner end lock-free via CAS, thief end uses CAS too; combined with the padded ends to avoid false sharing.

Contention is the enemy: under high thread counts, CAS-based structures degrade quadratically because every retry is a full cache-coherence round trip. The engineering answer is **contention reduction**: sharding (N sub-queues, pick by hash), combining (aggregate ops locally, flush periodically), or hierarchical designs.

## 15. Exercises

1. **Linearization point.** For Treiber's `pop`, identify the exact instruction that is the linearization point and argue why a `pop` returning empty is linearized at its failed CAS.

2. **ABA construction.** Write a concrete execution trace (thread interleaving) demonstrating ABA on a Treiber stack *without* tagged pointers, and show how tagging prevents it.

3. **Michael–Scott walkthrough.** Trace enqueue on an empty queue: which CAS operations occur, in what order, and what can another thread observe mid-operation?

4. **Reclamation design.** Compare hazard pointers and epoch reclamation for a lock-free stack: which has lower read-side overhead? Which is easier to retrofit into existing code?

5. **Contention analysis.** Why does CAS-retry cost grow superlinearly with thread count? Propose two design changes to a lock-free queue that reduce retries under 64-thread contention.

6. **Wait-free counter.** Implement a wait-free bounded counter using `fetch_add` and `fetch_sub` only — prove it completes in O(1) steps per operation.

## 16. Further Reading

- Herlihy & Shavit, *The Art of Multiprocessor Programming* — the definitive lock-free algorithms text.
- Michael, M. M. and Scott, M. L. "Simple, Fast, and Practical Non-Blocking and Blocking Concurrent Queue Algorithms." *POPPL* 1996.
- Michael, M. M. "Hazard Pointers: Safe Memory Reclamation for Lock-Free Objects." *IEEE TPDS*, 2004.
- Fraser, K. "Practical Lock-Freedom." PhD thesis, 2004 — systematic wait-free constructions.
- Boehm, "Earliest Reclamation" / RCU literature; `rcu` kernel documentation.
- Dmitry Vyukov's `moodycamel::ConcurrentQueue` — state-of-the-art practical design notes.

## Appendix A: More Lock-Free Structures and Design Analysis

### A.1 Lock-free set via sorted list

A lock-free ordered set (Harris, 2001) extends the linked-list idea with a twist: nodes are marked for deletion *logically* before being physically unlinked. The mark is a CAS on the `next` pointer's low bit (pointer tagging) — a logically deleted node remains traversable so concurrent searches never dereference freed memory. Physical unlinking is done by whichever thread notices the mark. This "mark-then-unlink" protocol solves the reclamation hazard that a naive lock-free list has: a searcher that read a pointer to node X before X was deleted can still safely traverse X->next because X isn't freed until no thread can reach it (hazard pointers or epochs still needed for the free itself).

### A.2 Elimination backoff

High-contention stacks degrade because every push/pop CASes the same `top` word — under p threads, retries grow ~p². **Elimination** (Hendler et al.) pairs opposite operations: a push and a pop that meet in an elimination array exchange values directly without touching the stack at all. If a pop arrives while pushes are waiting, they rendezvous in a slot and complete in O(1). This can improve throughput several-fold under contention and is implemented in production stacks (e.g., in some Java `ConcurrentLinkedDeque` paths and research allocators).

### A.3 Contention math

For a CAS-based structure under p contenders, the expected number of retries before success relates to the probability that the value changed during the CAS window. With uniform random interleaving and a critical-section-free CAS (~10–50 ns), contention becomes severe when p × CAS_rate × coherence_latency > 1 — i.e., when the aggregate attempt rate exceeds the coherence protocol's serialization rate (~10–100M ops/s for a single contended line). The fix is always the same: **reduce the number of threads hitting the same word** — shard the structure (N independent stacks, pick by hash), combine operations (aggregate locally, flush in batches), or use per-CPU data structures merged at read time.

### A.4 Decision guide: locks vs. lock-free

| Situation | Prefer |
|---|---|
| Low contention, simple code | Mutex — simplest correct option |
| Short critical sections, many cores | Try spin-then-block hybrid or CAS flag |
| Read-heavy shared data | RCU / seqlock / immutable snapshots |
| High-contention counters | Striped/padded counters (LongAdder style) |
| Queue/stack in hot path | Lock-free (Michael–Scott / Treiber) if contention moderate |
| Real-time bounded latency | Wait-free or carefully bounded lock-free |
| Correctness > performance | Mutex + careful invariants; lock-free bugs are subtle |

The honest summary from the literature: lock-free wins on *throughput under contention* and *fault tolerance* (a crashed thread can't hold a lock), but loses on *implementation risk* — a subtly wrong lock-free structure fails in ways that are nearly impossible to reproduce in testing. Most production systems use lock-free only at the lowest, most-tested layers (allocators, queues) and locks everywhere else.

## Appendix B: Memory Ordering and Lock-Free Correctness

A point often missed: lock-free algorithms are *more* sensitive to memory ordering than lock-based code, not less. A CAS has `seq_cst` semantics on x86 but weaker guarantees on ARM — a lock-free stack that works on x86 can misbehave on ARM without explicit `memory_order_acquire`/`release` annotations on every load/store. The rule: **every atomic operation in a lock-free algorithm needs an explicit, justified memory order** — `relaxed` for pure counters, `acquire` on loads that must see prior writes, `release` on stores that publish data, `seq_cst` only when you truly need total order (and can afford the fences).

Example — Treiber's push needs `release` on the CAS (publishing the new node) and `acquire` on the `top` load (seeing the previous node's fields). Using `relaxed` everywhere is the most common lock-free bug: it compiles, passes tests on x86, and corrupts on ARM under load.

### B.1 Verification and testing lock-free code

Lock-free algorithms resist conventional testing because bugs need specific interleavings plus memory reordering to manifest. Practical verification strategies:

- **Model checking**: encode the algorithm in TLA+ or SPIN and exhaustively check invariants (linearizability, no lost nodes) for small bounds — catches design errors before implementation.
- **Stress testing with TSAN**: ThreadSanitizer catches data races but *not* all lock-free bugs — a correct lock-free algorithm uses atomics precisely to avoid "races" in the TSan sense. TSan is necessary but not sufficient.
- **ARM testing**: run the test suite on ARM hardware (or QEMU with weak ordering) — x86-only testing misses most memory-ordering bugs.
- **Contention injection**: artificially increase thread counts and add scheduler perturbations (random `sched_yield`, priority changes) to widen race windows.
- **Invariant checks**: embed assertions (e.g., "pop returns a value that was pushed and not yet popped") checked continuously in stress runs.

### B.2 When lock-free is overkill

A pragmatic observation from production systems: the vast majority of "concurrent" code doesn't need lock-free at all. A well-placed mutex on a rarely-contended structure beats a subtly-wrong lock-free one every time. The calculus: lock-free pays off when (a) contention is measured to be high, (b) the structure is in a genuinely hot path (allocator, queue in a server loop), and (c) the team can invest in formal verification + stress testing. Otherwise, locks are simpler, safer, and fast enough — an uncontended mutex costs ~20 ns, within noise of most real workloads.
