---
id: ds.arrays_lists
title: Arrays and Linked Lists
domain: computer_science
subdomain: data-structures
abstract: The two fundamental sequential containers — arrays (contiguous memory, O(1) indexing) and linked lists (pointer-based, O(1) insertion) — their operation complexities, cache behavior, variants (dynamic arrays, circular lists, XOR lists), and selection criteria.
keywords: [array, linked-list, dynamic-array, cache-locality, contiguous-memory, pointer-based]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Sedgewick & Wayne, Algorithms; Cormen et al.]
evidence_class: mathematically_proven
related: [ds.stacks_queues, ds.hash_tables]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/01_arrays_and_linked_lists.md
document_type: document
last_reviewed: 2026-11-25
---

# Arrays and Linked Lists

## 1. Arrays

An **array** stores elements in contiguous memory; element i resides at address base + i·sizeof(T). This contiguity yields O(1) random access — the defining advantage — and superb cache locality: a cache line (typically 64 bytes) fetches 8-16 adjacent elements, so sequential scans run at memory bandwidth.

### 1.1 Static Arrays

Fixed size allocated at creation. Operations: access O(1), search O(n) unsorted / O(log n) sorted (binary search), insertion O(n) (shift), deletion O(n). Space O(n). Ideal when size is known and updates are rare.

### 1.2 Dynamic Arrays

Support append by growing capacity geometrically (typically doubling). Amortized analysis: appending n elements costs O(n) total because each resize copies at most 2× current size and resizes happen at sizes 1, 2, 4, 8, … — the geometric series sums to ≤ 2n. Amortized append O(1), worst-case O(n) on resize. Shrinking (e.g., when size < capacity/4) maintains the invariant and prevents memory bloat. This is the implementation behind Python lists, Java ArrayList, C++ vector, Rust Vec.

### 1.3 Multidimensional and Specialized Arrays

- **2D arrays**: row-major vs. column-major layout — critical for cache performance in matrix algorithms; transposing access patterns can cost 10×+.
- **Bit arrays / bitsets**: pack booleans or small integers; O(n/64) space for n bits; basis of Bloom filters.
- **Sparse arrays**: store only nonzero entries — either as (index, value) pairs in a hash table or compressed formats (CSR/CSC for matrices). Essential when density < ~1%.

### 1.4 Advantages and Limitations

Advantages: O(1) indexing, cache-friendly, simple, memory-efficient (no per-element pointers). Limitations: insertion/deletion in the middle O(n); resizing O(n) worst case; size fixed at allocation (dynamic arrays mitigate); no efficient concatenation without copying.

## 2. Linked Lists

A **linked list** stores elements in nodes, each containing data and a pointer (or pointers) to the next node. No contiguity required.

### 2.1 Variants

- **Singly linked**: each node points to successor. O(1) insert/delete *after* a known node; O(n) search; O(1) prepend.
- **Doubly linked**: each node has prev and next pointers. O(1) insert/delete before or after a known node; O(n) search; 2× pointer overhead.
- **Circular**: tail points to head — O(1) access to both ends; basis of round-robin schedulers.
- **Sentinel nodes**: dummy head/tail eliminate null-check special cases.
- **Unrolled lists**: store multiple elements per node — improves cache locality, reduces pointer overhead.
- **XOR linked lists**: store prev⊕next in one pointer field — traversable in both directions with one pointer per node but fragile and non-random-access.
- **Skip lists**: layered linked lists with probabilistic shortcuts — expected O(log n) search, simpler than balanced trees (see probabilistic structures treatise).

### 2.2 Operations

| Operation | Singly | Doubly |
|---|---|---|
| Access by index | O(n) | O(n) |
| Search | O(n) | O(n) |
| Insert at head | O(1) | O(1) |
| Insert after known node | O(1) | O(1) |
| Delete known node | O(n) unless prev known | O(1) |
| Append | O(1) w/ tail ptr | O(1) w/ tail ptr |
| Space | O(n) + pointer/node | O(n) + 2 pointers/node |

### 2.3 Advantages and Limitations

Advantages: O(1) insertion/deletion at known positions; no resizing; memory allocated incrementally (good for streaming/unknown size); easy to implement as a queue/stack basis. Limitations: O(n) random access (pointer chasing — each node may be a cache miss); high memory overhead (pointer per node, often 8-16 bytes); poor cache locality (nodes scattered); no binary search.

## 3. Arrays vs. Linked Lists: The Trade-off

The choice is the classic space-time trade-off:

- **Cache behavior dominates**: on modern hardware, a contiguous array scan is 10-100× faster than pointer-chasing through a linked list, even though both are O(n) asymptotically. Linked lists' O(1) insertion advantage evaporates when finding the position costs O(n) pointer dereferences with cache misses.
- **When lists win**: frequent insertion/deletion at known positions (e.g., LRU cache with hash map to nodes), unknown/growing size with no resize tolerance, memory-constrained incremental allocation.
- **When arrays win**: random access, iteration, cache efficiency, binary search, most real workloads.

Empirical guidance: prefer arrays unless the workload specifically requires O(1) mid-list mutation at known nodes. Modern "arrays" (vectors, ArrayLists) dominate; linked lists survive mainly as the conceptual basis for stacks, queues, and as node structures inside hash tables and trees.

## 4. Implementation Notes

- **Dynamic array growth factor**: 2× amortizes to O(1); 1.5× reduces peak memory (better for large objects); smaller factors increase copy frequency.
- **Linked list pitfalls**: memory leaks on failed deletion (doubly-linked especially); pointer invalidation on node moves; cache-unfriendly node allocation — allocate nodes from pools/arenas when possible.
- **Sentinel vs. null checks**: sentinels simplify code at cost of two dummy nodes.
- **Iterator invalidation**: vector reallocation invalidates iterators/pointers — a classic C++ bug source.

## 5. Synthesis

Arrays and linked lists are the atoms of sequential data organization. Arrays trade mutation flexibility for speed and simplicity; lists trade speed for insertion flexibility. Understanding their cache behavior — not just asymptotic complexity — is essential: the O(n) linked-list traversal is often slower in practice than the O(n) array traversal by orders of magnitude, and this hardware reality shapes every higher-level data structure built on them.

## Appendix A. Formal Model and Operation Specifications

### A.1 Abstract Data Type Definitions

An **array** of capacity `c` and size `n ≤ c` over element type `T` supports the following operations with postconditions:

- `get(i)`: requires `0 ≤ i < n`; returns `a[i]`; establishes `n` unchanged.
- `set(i, x)`: requires `0 ≤ i < n`; establishes `a[i] = x`, `n` unchanged.
- `append(x)`: requires `n < c` (or triggers growth); establishes `n' = n+1` and `a[n] = x`.
- `length()`: returns `n`.

A **singly linked list** over `T` consists of nodes `⟨data, next⟩` with a distinguished head pointer. Its operations:

- `head()`: returns first node's data; undefined on empty list.
- `cons(x, rest)`: allocates a node with data `x` and next pointer `rest`; O(1).
- `cdr()`: returns tail pointer; O(1).
- `append(x)`: requires a tail pointer or traversal; O(1) with tail, O(n) without.

The asymmetry is instructive: linked lists are naturally **persistent** — `cons` creates a new list sharing the old tail with no copying — which is why Lisp, Haskell, and Clojure use them as the primary sequence type. Arrays are **ephemeral** — `set` mutates in place and prior versions are destroyed. This functional distinction has deep consequences: persistent lists support O(1) "modification" that preserves all history, at the price of O(n) random access.

### A.2 Random Access Lower Bound

Any data structure supporting `get(i)` in `o(log n)` time while also supporting `insert`/`delete` must store its elements in a layout permitting address arithmetic — in practice, contiguous memory. More precisely, the cell-probe model shows that a sequence supporting both random access and efficient insertion requires Ω(n) space with specific trade-offs; a pure linked list cannot beat Θ(n) worst-case access because each step reveals only one pointer. This is not an implementation artifact but an information-theoretic consequence of storing only successor information.

## Appendix B. Amortized Analysis: Full Derivation

### B.1 The Potential Method Setup

Consider a dynamic array with capacity `c` and size `n`. Define the potential

Φ = c − n  (for c ≥ n ≥ 0).

Intuitively, Φ measures "slack" — unused capacity that a future append can consume without reallocating. Initially Φ = 0 if we start with c = 0 or c = n.

### B.2 Cost Accounting

**Append without growth** (n < c): actual work = O(1) (one write). New potential Φ' = c − (n+1) = Φ − 1. Amortized cost = actual + ΔΦ = O(1) − 1 = O(1).

**Append with growth** (n = c): actual work = O(n) — allocate new array of capacity 2c (assuming doubling) and copy n elements. New capacity c' = 2c, new size n' = n+1 = c+1. New potential Φ' = 2c − (c+1) = c − 1. ΔΦ = (c − 1) − 0 = c − 1 = n − 1 (since n = c). Amortized cost = O(n) + O(n) = O(n)... but this is charged against the *accumulated* potential.

The cleaner argument is the aggregate method: to perform `n` appends starting from empty, the total copying work is bounded by the geometric series. Growth occurs at sizes 1, 2, 4, 8, …, 2^k where 2^k ≤ n. Total elements copied ≤ 1 + 2 + 4 + … + n < 2n. Hence total work ≤ n (writes) + 2n (copies) = O(n), giving amortized O(1) per append.

### B.3 Why Doubling?

The growth factor α determines amortized bounds. With growth factor α:

- Total copying ≤ n·(α/(α−1)) — for α = 2: ≤ 2n; for α = 1.5: ≤ 3n.
- Peak memory ≤ α·n — doubling can use up to ~2× needed space transiently.
- Number of reallocations for n appends: log_α(n) — smaller α means more reallocations but each cheaper.

Doubling is the standard compromise: amortized O(1) append with bounded 2× memory overhead. Smaller factors (1.5×, as in Python's list which grows ~1.125× for large lists) reduce memory waste at the cost of more frequent copying — still O(1) amortized but with worse constants.

### B.4 Shrinking

If capacity never shrinks, deleting all but one element leaves capacity Θ(n) — memory leak by another name. Standard policy: when n < c/4, halve capacity. The 1/4 threshold (not 1/2) avoids thrashing: if we shrank at n = c/2, then appending one element would trigger growth, which would trigger... oscillation. The gap between shrink threshold (1/4) and grow threshold (1) ensures Ω(n) operations between resize events, preserving amortized O(1).

## Appendix C. Cache Behavior: A Quantitative Look

### C.1 Memory Hierarchy Costs (representative modern CPU)

| Level | Size | Latency | Bandwidth |
|---|---|---|---|
| L1 cache | 32-48 KB | ~4 cycles (~1.3 ns) | ~100+ GB/s |
| L2 cache | 256 KB-1 MB | ~12 cycles (~4 ns) | ~50 GB/s |
| L3 cache | 8-64 MB | ~40 cycles (~13 ns) | ~20 GB/s |
| DRAM | GBs | ~200-300 cycles (~100 ns) | ~10-20 GB/s |
| SSD/NVMe | TBs | ~100 μs | ~3-7 GB/s |

A cache line is 64 bytes. An array of 8-byte integers gives 8 elements per line; a scan of n elements touches n/8 lines. A linked list of the same elements touches up to n cache lines (each node likely on a different line) — an **8× increase in memory traffic**, plus TLB pressure and prefetcher failure.

### C.2 Why Pointer Chasing Is Worse Than It Looks

Modern CPUs use hardware prefetchers that detect sequential access and fetch ahead. Arrays trigger this perfectly; linked lists defeat it because the next address is data-dependent — unknown until the current node is loaded. Each node access is a **dependent load**: latency = load node → extract pointer → load next node → … The total latency is n × (L3 or DRAM latency) rather than n/8 × bandwidth-limited streaming. This is why a "cache-conscious" linked list (unrolled, or nodes allocated contiguously from an arena) can recover much of the array's advantage.

### C.3 Worked Comparison

Summing n = 10⁸ 64-bit integers:

- **Array**: 800 MB contiguous. Sequential scan: memory-bound at ~20 GB/s → ~40 ms.
- **Linked list** (16-byte node: 8 data + 8 pointer): 1.6 GB scattered. Each node ~1 cache miss at ~100 ns DRAM latency, limited by memory-level parallelism (~10 outstanding misses) → ~10⁸ × 100 ns / 10 ≈ 1 second. Roughly **25× slower** despite identical O(n) complexity.

This is the empirical foundation for the rule: *asymptotic complexity is necessary but not sufficient; memory access patterns determine real performance.*

## Appendix D. Variants in Depth

### D.1 Circular Linked Lists

A circular list's tail points to the head. This provides O(1) access to both ends when combined with a tail pointer: the "last" node is `tail.next`... rather, `tail`'s successor is head. Implementation detail: maintain `tail` pointer; `head = tail.next`; append = insert after tail and update tail. Used in round-robin schedulers and as the basis of some queue implementations.

### D.2 XOR Linked Lists — Detailed

Each node stores `addr(prev) ⊕ addr(next)` in a single pointer field. Traversal requires knowing one neighbor's address:

```
prev = NULL; curr = head;
while curr:
    next = curr.xor_ptr ⊕ addr(prev)
    visit curr
    prev, curr = curr, next
```

Backward traversal is symmetric. Memory per node halves (one pointer instead of two), but: no random access, fragile under node relocation (addresses change → all XOR values invalidate), and debugging is painful. Largely of academic interest; occasionally used in memory-constrained embedded systems.

### D.3 Unrolled Linked Lists

Store k elements per node in a small array. Benefits: pointer overhead amortized over k elements (k× less pointer memory); sequential access within a node is cache-friendly (contiguous); fewer nodes → fewer cache misses. Drawbacks: insertion within a node may require shifting k elements; variable-length nodes complicate allocation. Used in some allocators and in "packed memory arrays" (which achieve array-like density with list-like growth).

### D.4 Packed Memory Arrays (PMAs)

A PMA achieves **O(log n) worst-case** insertion/deletion *and* O(1) worst-case access — breaking the naive array/list dichotomy — by maintaining gaps between elements that are redistributed during rebalancing. Practical PMAs (e.g., based on B-trees of small arrays) underpin some dynamic array implementations and the "tiered vector" design. The theoretical result: you can have both random access and efficient mutation if you accept O(log n) worst-case updates.

## Appendix E. Worked Examples

### E.1 Dynamic Array Growth Trace

Inserting elements 1..10 into an array with initial capacity 0, doubling on full:

| Append | n before | c before | Action | Copies |
|---|---|---|---|---|
| 1 | 0 | 0 | alloc c=1 | 0 |
| 2 | 1 | 1 | grow to 2, copy 1 | 1 |
| 3 | 2 | 2 | grow to 4, copy 2 | 2 |
| 5 | 4 | 4 | grow to 8, copy 4 | 4 |
| 9 | 8 | 8 | grow to 16, copy 8 | 8 |

Total copies for 10 appends: 15 < 2×10 = 20. ✓ Matches the geometric bound.

### E.2 Linked List Operations

Given list `a → b → c → d`, inserting `x` after `b` (with pointer to b's node): allocate node `⟨x, c⟩`, set `b.next = x_node`. O(1). Deleting `c` given pointer to `b`: set `b.next = c.next`, free `c`. O(1) — but finding `b` costs O(n) unless a hash map or other index maintains node pointers.

### E.3 Cache-Line Simulation

Array `A[0..15]` of 8-byte ints spans 2 cache lines (16 elements × 8 B = 128 B = 2 × 64 B lines). Accessing `A[0], A[7], A[8], A[15]` touches both lines once each — 2 misses for 4 accesses. A linked list with the same 16 elements randomly allocated might touch up to 16 different lines — 16 misses. Even "lucky" allocation (nodes contiguous) only matches the array if allocation order coincides with logical order.

## Appendix F. Exercises

1. **Prove** that a singly linked list requires Ω(n) time for `get(i)` in the worst case in the pointer-machine model. (Hint: adversary argument — each node reveals only its successor.)

2. **Implement** a dynamic array with growth factor 1.5 and shrink-at-quarter policy. Prove amortized O(1) append and delete. What is the maximum space overhead?

3. **Analyze** the total copy cost of a dynamic array that grows by factor α starting from capacity 1, for n insertions. Show it is ≤ n·α/(α−1).

4. **Design** a data structure supporting O(1) worst-case `get(i)`, `insert(i,x)`, `delete(i)` simultaneously — or prove it impossible. (Research direction: PMAs achieve O(log n); whether O(1) all-around is possible relates to the "dynamic finger" and cell-probe lower bounds.)

5. **Benchmark**: write a program summing a linked list vs. an array of 10⁷ integers. Measure time and explain the gap using cache-line arguments. Try allocating list nodes from a contiguous arena — how much does it recover?

6. **XOR list traversal**: given only `head` and the XOR field, write forward and backward iterators. What happens if you delete a middle node — what must be updated?

7. **Persistent list**: implement `cons`, `head`, `tail` for a persistent singly linked list in a functional language (or simulate with explicit sharing). Show that "append" is O(n) but "prepend" is O(1), and explain why this asymmetry is acceptable for functional programming.

## Appendix G. Further Reading

- **Sedgewick & Wayne, *Algorithms*** (4th ed.), Chapters 1.3–1.4 — arrays, linked lists, and the "bag, queue, stack" ADTs with resizing analysis.
- **Cormen et al., *Introduction to Algorithms***, Chapter 10 — elementary data structures with formal operation specifications.
- **Bender, Farach-Colton, et al.** — "Two Simplified Algorithms for Maintaining Order in a List" (1997) and the Packed Memory Array literature — breaking the array/list trade-off.
- **Intel/Agner Fog's optimization manuals** and the *What Every Programmer Should Know About Memory* (Drepper, 2007) — the definitive treatment of cache effects quantified above.
- **Bentley, "Programming Pearls"** — the classic column on container choice and the surprising dominance of arrays.
- **CLRS exercise 10-2-x** — amortized analysis of dynamic tables with different growth/shrink policies.
- **Weiss, *Data Structures and Algorithm Analysis*** — practical coverage of dynamic arrays, linked-list variants, and implementation pitfalls.
- **Dean & Barroso, "The Tail at Scale"** — why rare worst-case events (like a resize mid-request) dominate latency, motivating the amortized/worst-case distinction.
- **Knuth, *The Art of Computer Programming*, Vol. 1** — the definitive historical treatment of sequential allocation, pointers, and representation trade-offs.
