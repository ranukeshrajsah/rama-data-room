---
id: ds.stacks_queues_deques
title: Stacks, Queues, and Deques
domain: computer_science
subdomain: data-structures
abstract: The three fundamental restricted-access containers — stacks (LIFO), queues (FIFO), and deques (double-ended) — their operations, implementations (array-based and linked), variants (priority queues, circular buffers), and applications.
keywords: [stack, queue, deque, circular-buffer, priority-queue, lifo, fifo]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Sedgewick & Wayne; Cormen et al.]
evidence_class: mathematically_proven
related: [ds.arrays_lists, ds.heaps]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/02_stacks_queues_deques.md
document_type: document
last_reviewed: 2026-11-25
---

# Stacks, Queues, and Deques

Stacks, queues, and deques are **restricted-access containers**: they expose only a subset of list operations, chosen to match specific access patterns. This restriction buys efficiency and clarity — and each maps naturally to real-world disciplines (call stacks, print queues, undo history).






## 1. Stacks — Last-In, First-Out (LIFO)

### 1.1 Definition and Operations

A stack supports `push(x)` (add to top), `pop()` (remove top), `peek()`/`top()` (inspect top), `isEmpty()`, `size()`. All operations O(1). The defining discipline: the last element pushed is the first popped — like a stack of plates.

### 1.2 Implementations

- **Array-based**: maintain an array and an index `top`. Push: `a[top++] = x`; pop: `a[--top]`. O(1), cache-friendly, contiguous. Downside: fixed capacity unless grown dynamically (amortized O(1) like dynamic arrays).
- **Linked-list-based**: head node is the top; push/pop manipulate head pointers. O(1), unbounded growth, but pointer overhead and cache misses. Used when size is unpredictable or elements are large.

### 1.3 Applications

- **Function call stack**: return addresses and local variables; recursion depth = stack depth.
- **Expression evaluation**: shunting-yard algorithm converts infix to postfix; stack machines evaluate postfix.
- **DFS**: the recursion stack is implicit; iterative DFS uses an explicit stack.
- **Undo/redo**: command stacks.
- **Bracket matching**: push opening brackets, pop on closing.
- **Monotone stack**: maintains increasing/decreasing values — solves "next greater element," largest rectangle in histogram, stock-span problems in O(n).
- **Backtracking**: search state saved on stack.

## 2. Queues — First-In, First-Out (FIFO)

### 2.1 Definition and Operations

`enqueue(x)` (add to rear), `dequeue()` (remove front), `peek()`, `isEmpty()`, `size()`. All O(1). Fair ordering — like a print queue.

### 2.2 Implementations

- **Array-based circular buffer**: fixed-size array with `head` and `tail` indices wrapping around modulo capacity. Enqueue at tail, dequeue at head. O(1) both, O(1) space overhead, cache-friendly. Downsides: fixed capacity; must handle full/empty distinction (use count or sentinel slot); resizing requires reordering elements (O(n)).
- **Linked-list-based**: head and tail pointers; enqueue appends at tail, dequeue removes head. O(1), unbounded, but two pointer updates per op and cache misses.
- **Dynamic circular buffer**: grow by reallocating and reordering — amortized O(1) enqueue.

### 2.3 Applications

- **BFS**: the queue holds the frontier — BFS order is exactly FIFO.
- **Task scheduling**: round-robin CPU scheduling, job queues.
- **Buffering**: I/O buffers, network packet queues, producer-consumer.
- **Level-order traversal** of trees.
- **Message queues** in distributed systems (often implemented as persistent queues).

## 3. Deques — Double-Ended Queues

A deque supports push/pop at *both* ends: `push_front`, `push_back`, `pop_front`, `pop_back` — all O(1). It generalizes both stacks and queues.

### 3.1 Implementations

- **Circular buffer with head/tail**: the standard efficient implementation — array with head and tail indices moving in opposite directions; O(1) all operations, O(1) space.
- **Doubly-linked list**: head and tail pointers; O(1) all ops, unbounded.
- **Unrolled linked list / block deque**: chunks of elements — balances array efficiency with dynamic growth.

### 3.2 Applications

- **Sliding window algorithms**: maintain a window over an array — deque stores candidate indices in monotonic order for max/min in O(1) amortized per step (sliding window maximum, rate limiting).
- **Palindrome checking**: push chars to both ends, compare.
- **Undo with selective reversal**: some editors use deques for bidirectional traversal.
- **Work-stealing deques**: each thread has a deque; thieves steal from the opposite end — the basis of Cilk/TBB schedulers. LIFO for owner (cache locality), FIFO for thieves (load balance).

## 4. Priority Queues — Beyond FIFO/LIFO

A **priority queue** retrieves the minimum (or maximum) element, not the oldest/newest. Implementations:

- **Binary heap**: O(log n) insert/extract, O(1) peek, O(n) build — the standard (see heaps treatise).
- **Pairing heap, Fibonacci heap**: amortized O(1) decrease-key — important for Dijkstra's algorithm.
- **Sorted array/list**: O(1) extract, O(n) insert — only for tiny or read-heavy workloads.
- **Bucketed structures**: for integer keys in bounded range, bucket queues give O(1) operations.

Priority queues underpin Dijkstra, Huffman coding, top-k selection, event-driven simulation, and OS schedulers.

## 5. Comparison and Selection

| Structure | Access discipline | Best impl | Use when |
|---|---|---|---|
| Stack | LIFO | array | recursion, undo, parsing, DFS |
| Queue | FIFO | circular buffer | BFS, scheduling, buffering |
| Deque | both ends | circular buffer | sliding windows, work stealing |
| Priority queue | min/max | binary heap | scheduling, shortest paths, top-k |

All four are O(1) for their core operations — the discipline, not the complexity, is the design choice. Choose the structure matching the access pattern of the problem.

## 6. Implementation Notes

- **Circular buffer pitfalls**: distinguishing full from empty (use a count or leave one slot empty); index wraparound arithmetic; growth requires element reordering.
- **Linked vs. array**: arrays win on cache and simplicity for bounded sizes; linked lists win for unbounded growth and pointer-based node access (e.g., LRU cache).
- **Thread safety**: concurrent queues (Michael–Scott queue) and stacks exist but add CAS overhead; lock-free deque is hard — most systems use mutexes or per-thread queues.
- **Memory layout**: for queues of large objects, store pointers in the queue and objects elsewhere — avoids moving large data on wraparound.

## 7. Synthesis

Stacks, queues, and deques are the simplest yet most versatile containers — their restricted access patterns map directly onto fundamental algorithmic traversals (DFS, BFS, sliding windows) and system disciplines (call stacks, schedulers, buffers). The implementation choice (array vs. linked) trades cache efficiency for flexibility, and all achieve O(1) operations — making them the workhorses beneath every higher-level data structure.

## Appendix A. Formal Definitions and Invariants

### A.1 Stack ADT Specification

A stack `S` over type `T` maintains a sequence `⟨s₁, …, sₙ⟩` with the invariant that `pop` returns `sₙ` (the most recently pushed). Formally:

- `push(x)`: transitions `⟨s₁,…,sₙ⟩` to `⟨s₁,…,sₙ,x⟩`.
- `pop()`: requires `n > 0`; returns `x` where `⟨s₁,…,sₙ₋₁,x⟩` was the state; transitions to `⟨s₁,…,sₙ₋₁⟩`.
- `peek()`: returns `sₙ` without modification.

The LIFO discipline is equivalent to saying the stack is a monoid under concatenation restricted to suffix access — it supports only the operations of a free monoid's "right end." This algebraic view explains why stacks appear wherever computation has a natural "most recent" focus: recursion (return to caller), parsing (match innermost delimiter), undo (revert last action).

### A.2 Queue ADT Specification

A queue maintains `⟨s₁,…,sₙ⟩` with `dequeue` returning `s₁` — the *oldest* element. `enqueue` appends to the right, `dequeue` removes from the left. The FIFO invariant is the dual of LIFO: where a stack accesses the most recent, a queue accesses the least recent.

### A.3 Deque ADT Specification

A deque supports four operations — `push_front`, `push_back`, `pop_front`, `pop_back` — all O(1). It is the "free" double-ended sequence: any stack or queue behavior is a special case (use only back operations → stack; push back + pop front → queue). This generality makes deques the natural choice for algorithms needing bidirectional access, at the cost of slightly more complex implementation.

## Appendix B. Implementation Pseudocode

### B.1 Array-Based Stack (with dynamic growth)

```
type DynStack:
    data: array of T, capacity c, size n

push(x):
    if n == c: grow()          // double capacity, amortized O(1)
    data[n] ← x; n ← n+1

pop():
    if n == 0: error UNDERFLOW
    n ← n−1; return data[n]    // optional: data[n] ← ⊥ for GC

peek(): return data[n−1]
size(): return n
```

### B.2 Circular Buffer Queue

```
type CircQueue:
    buf: array[T, cap+1]       // one slot kept empty OR use count
    head, tail, count

enqueue(x):
    if count == cap: grow()    // realloc + linearize
    buf[tail] ← x
    tail ← (tail+1) mod (cap+1)
    count ← count+1

dequeue():
    if count == 0: error UNDERFLOW
    x ← buf[head]; buf[head] ← ⊥   // clear for GC
    head ← (head+1) mod (cap+1)
    count ← count−1; return x
```

The `count` field resolves the classic full/empty ambiguity: with `count`, `head == tail` means empty (count=0) or full (count=cap) unambiguously. Alternatively, leave one slot unused: full iff `(tail+1) mod (cap+1) == head`.

### B.3 Deque via Circular Buffer

Maintain `head` and `tail` indices moving in *opposite* directions within a circular array of capacity `c`. `push_back` writes at `tail`, decrements tail; `push_front` increments head and writes there. All four operations are index arithmetic + wraparound — the fastest possible deque implementation, cache-friendly, O(1) space overhead.

### B.4 Linked-List Queue

```
enqueue(x): node ← ⟨x, null⟩
    if tail == null: head ← tail ← node
    else: tail.next ← node; tail ← node

dequeue():
    if head == null: error UNDERFLOW
    x ← head.data; head ← head.next
    if head == null: tail ← null   // list now empty
    return x
```

Two pointer updates per operation, no wraparound arithmetic, unbounded growth — the trade-off for pointer chasing.

## Appendix C. The Shunting-Yard Algorithm (Worked Example)

Converting infix `3 + 4 × 2` to postfix using a stack of operators:

1. Read `3` → output `3`.
2. Read `+` → stack empty, push `+`. Stack: `[+]`.
3. Read `4` → output `4`. Output: `3 4`.
4. Read `×` → top of stack `+` has lower precedence than `×`, push `×`. Stack: `[+, ×]`.
5. Read `2` → output `2`. Output: `3 4 2`.
6. End of input → pop all: output `×`, then `+`. Postfix: `3 4 2 × +`.

Evaluation of `3 4 2 × +` on a stack: push 3, push 4, push 2, `×` pops 2,4 → push 8, `+` pops 8,3 → push 11. Result: 11. ✓

For parentheses `3 × (4 + 2)`: on `(` push marker; on `)` pop until `(`; operators popped by precedence. The algorithm is O(n) — each token pushed/popped at most once.

## Appendix D. Monotone Stack: Detailed Mechanics

A monotone stack maintains elements in sorted order (increasing or decreasing) as you scan an array once. Canonical problem — **next greater element**:

For each `a[i]`, find the first `j > i` with `a[j] > a[i]`.

Algorithm: scan left to right, maintaining a stack of indices with *decreasing* values. When `a[i]` arrives, pop all indices whose values are < `a[i]` — for each popped index `k`, `a[i]` is its next greater element. Then push `i`.

Why it works: the stack always holds a decreasing subsequence; any element popped cannot be the next-greater for any future element (because `a[i]` is nearer and larger). Each element is pushed and popped at most once → **O(n)** total, vs. O(n²) brute force.

Variants solve: largest rectangle in histogram (monotone increasing stack of heights), stock span (monotone decreasing stack of prices), trapping rain water (two pointers + monotone logic), and the "sum of subarray minimums" problem.

## Appendix E. Priority Queue Taxonomy

Beyond heaps (covered in the heaps treatise), priority queues include:

| Structure | Insert | Extract-min | Decrease-key | Notes |
|---|---|---|---|---|
| Sorted array | O(n) | O(1) | O(n) | only for tiny/read-heavy |
| Binary heap | O(log n) | O(log n) | O(log n) w/ index | default choice |
| d-ary heap | O(log_d n) | O(d log_d n) | O(log_d n) | d=4 often faster |
| Pairing heap | O(1) | O(log n) amortized | O(1) amortized | simple, fast in practice |
| Fibonacci heap | O(1) amortized | O(log n) amortized | O(1) amortized | best theoretical bounds |
| Binomial queue | O(1) amortized | O(log n) | O(log n) | mergeable |
| Bucket queue | O(1) | O(1) | O(1) | integer keys, bounded range |
| Calendar queue | O(1) amortized | O(log log C) | O(1) | real-time scheduling |
| Brodal queue | O(1) worst | O(log n) worst | O(1) worst | theoretical optimum |

The choice depends on whether decrease-key dominates (Fibonacci/pairing), whether worst-case guarantees matter (Brodal), or whether keys are bounded integers (bucket/calendar queues).

## Appendix F. Concurrency Considerations

### F.1 Why Concurrent Queues Are Hard

A queue `enqueue` involves two dependent writes: `tail.next = node` then `tail = node`. Two threads can interleave: both read `tail`, both write `tail.next`, one node is lost — the classic ABA/race problem. Solutions:

- **Mutex**: simplest; serializes all operations — fine for low contention.
- **CAS loop** (Michael–Scott queue, 1996): each update is a compare-and-swap on the tail pointer; losers retry. Lock-free but can livelock under heavy contention; requires careful memory ordering (acquire/release semantics).
- **Sharded queue**: multiple sub-queues with per-shard locks; enqueue picks a shard round-robin, dequeue scans shards. Good scalability, imperfect FIFO.

Stacks face similar issues; lock-free stacks (Treiber stack, 1986) use CAS on the head pointer — simpler than queues because only one pointer is updated. Deques are hardest — most systems avoid shared deques, using per-thread deques with work stealing instead (the work-stealing deque is only accessed by its owner at one end and thieves at the other, minimizing contention).

### F.2 Memory Ordering

On weakly-ordered architectures (ARM, POWER), CAS alone isn't enough — you need acquire/release fences to ensure the node's `next` pointer is visible before the `tail` update is. This is why lock-free code is notoriously subtle; prefer well-tested libraries (Java's `ConcurrentLinkedQueue`, C++ `std::atomic` with proper ordering).

## Appendix G. Worked Examples

### G.1 Sliding Window Maximum

Find the maximum of every window of size k in array `a`. Brute force: O(nk). With a deque storing indices in *decreasing* value order:

- Add `a[i]`'s index: pop from back while `a[back] ≤ a[i]` (they can never be max again), then push `i`.
- Remove index `i−k` from front if it left the window.
- Front of deque is the current max.

Each index is pushed/popped once → **O(n)** total. Example: `a = [1,3,−1,−3,5,3,6,7]`, k=3 → windows `[1,3,−1]→3`, `[3,−1,−3]→3`, `[−1,−3,5]→5`, `[−3,5,3]→5`, `[5,3,6]→6`, `[3,6,7]→7`. Result `[3,3,5,5,6,7]`.

### G.2 BFS Trace

Graph: `A→B,C`; `B→D`; `C→D,E`; `D→F`; `E→F`. BFS from A using a queue:

Enqueue A. Dequeue A → visit, enqueue B,C. Dequeue B → visit, enqueue D. Dequeue C → visit, enqueue E (D already seen). Dequeue D → visit, enqueue F. Dequeue E → F seen. Dequeue F → visit. Order: `A B C D E F` — level by level, exactly FIFO.

If we used a stack instead (DFS): `A B D F C E` — depth-first. The queue vs. stack choice *is* the BFS vs. DFS choice.

## Appendix H. Exercises

1. **Prove** that any sequence of n pushes and n pops on a stack produces a sequence that is a "valid parenthesization" iff pushes=pops at every prefix. Relate to Dyck paths.

2. **Implement** a deque using two stacks (one for front ops, one for back ops). What are the amortized costs? When does the lazy-rebalance trigger?

3. **Circular buffer growth**: design `grow()` for a circular queue that preserves order. Prove it's O(cap) and that amortized enqueue stays O(1).

4. **Monotone stack**: solve "for each i, find the previous smaller element" using a monotone increasing stack. Prove O(n).

5. **Priority queue lower bound**: in the comparison model, prove that extract-min requires Ω(log n) comparisons per operation for any priority queue supporting insert. (Hint: the heap's information-theoretic argument — n! possible orderings.)

6. **Two-stack queue**: implement FIFO using two stacks; prove amortized O(1) enqueue/dequeue using the potential method (potential = size of the "in" stack).

7. **Work stealing**: explain why owner threads push/pop at one end (LIFO → cache locality) while thieves steal from the other end (FIFO → load balancing). What happens if thieves steal from the same end?

## Appendix I. Further Reading

- **Sedgewick & Wayne, *Algorithms*** — Chapters 1.3 (bags, queues, stacks) and the deque/priority-queue chapters; the standard pedagogical treatment.
- **Cormen et al.** — Chapter 6 (heaps) and the queue/stack exercises; formal ADT specifications.
- **Michael & Scott, "Simple, Fast, and Practical Non-Blocking and Blocking Concurrent Queue Algorithms"** (1996) — the canonical lock-free queue.
- **Treiber, "Systems Programming: Coping with Parallelism"** (1986) — the original lock-free stack.
- **Demaine's *MIT 6.851 Advanced Data Structures* lecture notes** — amortized analysis of deques and the potential-method treatment.
- **Bentley, *Programming Pearls*, Column 1** — "the back of the envelope" on stack-based parsing and the power of restricted ADTs.
- **Weiss, *Data Structures and Algorithm Analysis*** — clear pseudocode for all four structures with complexity tables.
- **Blum et al., "Time Bounds for Selection"** — historical context for priority queues underlying quickselect and median finding.

## Appendix J. Theoretical Context: Restricted Access as Design

Why restrict a container's operations at all? A full random-access list supports O(1) push/pop/peek *plus* arbitrary access — but pays for it in implementation complexity and cache behavior. Restricted containers trade generality for:

1. **Simplicity**: each ADT has 4-5 operations, easy to verify correct.
2. **Efficiency**: O(1) guaranteed with minimal constants — no balancing, no hashing.
3. **Semantic clarity**: the access discipline *is* the algorithm — using a stack signals "most recent matters," using a queue signals "order matters."

This is the same principle behind the **interface segregation** and **design by contract** ideas in software engineering: narrow interfaces are easier to implement efficiently and harder to misuse. The compiler's call stack, the OS scheduler's run queue, and the parser's operator stack are all instances where the problem's structure matches a restricted ADT exactly — and recognizing that match is often the key insight in algorithm design.

A useful exercise in pattern recognition: when you see "process in reverse order of arrival," think stack; "process in order of arrival," think queue; "always handle the most urgent/closest/highest-priority item first," think priority queue; "need to look at both ends of a window," think deque. These mappings cover a surprising fraction of real algorithmic problems — from parsing and graph traversal to scheduling and streaming aggregation, event simulation, and memory management. Mastery of these four containers is the foundation on which most higher-level data structures are built.
