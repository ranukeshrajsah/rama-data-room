---
id: ds.heaps
title: Heaps and Priority Queues
domain: computer_science
subdomain: data-structures
abstract: Binary heaps and priority queues — definition, heap property, array-based implementation, operations (insert, extract-min/max, heapify), variants (d-ary, pairing, Fibonacci), and applications in scheduling, selection, and graph algorithms.
keywords: [heap, priority-queue, binary-heap, heapify, sift-up, sift-down, d-ary-heap, pairing-heap, fibonacci-heap]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Cormen et al. ch. 6; Sedgewick]
evidence_class: mathematically_proven
related: [ds.stacks_queues, ds.balanced_trees]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/07_heaps_and_priority_queues.md
document_type: document
last_reviewed: 2026-11-25
---

# Heaps and Priority Queues

A **heap** is a complete binary tree satisfying the **heap property**: every parent is ≥ (max-heap) or ≤ (min-heap) its children. The heap property guarantees the root is the extreme element — enabling O(1) peek and O(log n) extract. Heaps implement **priority queues**: retrieve the minimum (or maximum) element regardless of insertion order.





## 1. Array-Based Implementation

Heaps are stored in arrays exploiting the complete-tree property: node i's children are at 2i+1 and 2i+2 (0-indexed), parent at (i−1)/2. No pointers needed — implicit structure. Height h = ⌊log₂ n⌋.

### 1.1 Operations

- **Peek** (min/max): return root, O(1).
- **Insert**: append at last position, **sift up** (swap with parent while violating heap property). O(log n) worst, O(1) average for random keys.
- **Extract-min/max**: replace root with last element, **sift down** (swap with smaller/larger child until heap property restored). O(log n).
- **Heapify** (build-heap): O(n) — start from last internal node, sift down each; the sum of subproblem sizes is geometric → O(n), not O(n log n).

### 1.2 Sift Operations

- **Sift up**: compare with parent, swap if violated, continue upward. O(h) = O(log n).
- **Sift down**: compare with children, swap with the extreme child, continue downward. O(h) = O(log n).

### 1.3 Complexity

| Operation | Time | Space |
|---|---|---|
| Peek | O(1) | O(1) |
| Insert | O(log n) | O(1) |
| Extract-min/max | O(log n) | O(1) |
| Heapify n elements | O(n) | O(1) |
| Delete arbitrary | O(log n) | O(1) |
| Search arbitrary key | O(n) | — |

Heaps do not support efficient arbitrary-key search (O(n)) or decrease-key without an index (O(log n) if position known).

## 2. Variants

### 2.1 d-Ary Heap

Each node has up to d children (d-ary tree). Sift-down compares d children per level → O(d·log_d n) extract; sift-up is O(log_d n) — faster insert. For d=4, extract is ~2× slower but insert ~2× faster than binary — often a net win in practice (better cache behavior, fewer levels). Used in some priority queue implementations.

### 2.2 Pairing Heap

A self-adjusting heap-ordered tree: insert creates a new root and links under the minimum — O(1) insert; extract-min merges subheaps via two-pass pairing — amortized O(log n). Simple, fast in practice; used in some Dijkstra implementations.

### 2.3 Fibonacci Heap

A lazy binomial-queue variant with **O(1) amortized insert and decrease-key**, O(log n) amortized extract-min. The decrease-key advantage is crucial for Dijkstra's algorithm with efficient priority queues — total O((V+E) log V) but with better constants than binary heap when decrease-keys dominate. Complex to implement.

### 2.4 Other Variants

- **Binomial queue**: forest of binomial trees; O(log n) all ops, good for mergeable heaps.
- **Rank-pairing heap, violation heap**: theoretical improvements.
- **Bucket queues**: for integer keys in bounded range — O(1) operations when key range is small.

## 3. Applications

- **Priority scheduling**: OS process scheduling, job queues — always run highest-priority task.
- **Dijkstra's algorithm**: priority queue of tentative distances — extract-min gives next closest vertex; decrease-key updates distances.
- **Huffman coding**: repeatedly extract two minimum frequencies, merge, reinsert — O(n log n) tree construction.
- **Top-k selection**: maintain size-k max-heap of candidates → O(n log k) for k largest.
- **Merge k sorted lists**: heap of list heads → O(n log k).
- **Event-driven simulation**: priority queue of events by timestamp.
- **Best-first search / A***: priority queue ordered by f-score.
- **Kruskal's MST**: priority queue of edges by weight.

## 4. Heaps vs. Balanced Trees vs. Sorted Arrays

| Need | Sorted array | Balanced BST | Heap |
|---|---|---|---|
| Min/max access | O(1) if sorted | O(log n) | O(1) |
| Insert | O(n) | O(log n) | O(log n) |
| Extract min/max | O(1) if sorted | O(log n) | O(log n) |
| Arbitrary search | O(log n) | O(log n) | O(n) |
| Space | O(n) | O(n) high | O(n) low |

Heaps sacrifice ordering/search for minimal space and fast extreme-element access — the right choice when only min/max matters, wrong when arbitrary lookup or ordering is needed.

## 5. Implementation Notes

- **0-indexed vs. 1-indexed**: 1-indexed simplifies child/parent formulas (children 2i, 2i+1); 0-indexed wastes slot 0 or uses adjusted formulas.
- **Sift-down optimization**: "bottom-up heapsort" variant sifts the hole down without comparing children at each level, then sifts up — ~2× faster extract in practice.
- **Decrease-key**: requires tracking node positions; standard binary heap doesn't support it efficiently — use indexed heap or Fibonacci/pairing heap.
- **Cache behavior**: heap operations jump between levels but each level's nodes are contiguous in the array — reasonably cache-friendly for the top levels (hot), less so for leaves.
- **Parallel heaps**: parallel priority queues exist for multicore scheduling but are complex; most systems use per-thread heaps with merging.

## 6. Synthesis

Heaps are the minimal structure for priority-queue semantics: a complete binary tree with the heap property, stored compactly in an array. They provide O(1) extreme-element access and O(log n) insert/extract with O(n) construction — the optimal trade-off when only ordering by priority matters. Variants (d-ary, pairing, Fibonacci) tune the insert/extract/decrease-key trade-offs for specific workloads, and heaps underpin scheduling, shortest paths, coding, and selection throughout computing.

## Appendix A. Formal Definition and Properties

### A.1 Heap Property (Formal)

A **max-heap** is a complete binary tree `T` where for every node `x` with children `y, z`: `key(x) ≥ key(y)` and `key(x) ≥ key(z)`. A **min-heap** reverses the inequality. The heap property implies the root holds the maximum (or minimum) element — this is the entire point.

**Completeness** means every level is full except possibly the last, which is filled left-to-right. This is what enables the array representation: node `i`'s children are at `2i+1, 2i+2`, parent at `⌊(i−1)/2⌋` — no pointers needed.

### A.2 Why Complete?

Completeness guarantees height `h = ⌊log₂ n⌋` — the tree is as short as possible. A non-complete heap could be taller, degrading operations. The array mapping works *only* because completeness ensures node `i`'s children are at predictable indices — this is the clever compression that makes heaps space-efficient (O(n) with no pointer overhead).

## Appendix B. Sift Operations — Detailed Mechanics

### B.1 Sift-Up (Bubble-Up / Percolate-Up)

After inserting `x` at the last position:

```
i ← n−1  (index of new element)
while i > 0 and heap[i] > heap[parent(i)]:   // max-heap
    swap(heap[i], heap[parent(i)])
    i ← parent(i)
```

Each swap moves `x` one level up; terminates when heap property restored or `x` reaches root. O(h) = O(log n) worst case. For random keys, expected O(1) — most inserts don't reach the top.

### B.2 Sift-Down (Bubble-Down / Percolate-Down)

After replacing root with last element `x`:

```
i ← 0
while i has children:
    c ← index of larger child (max-heap)   // compare heap[2i+1] vs heap[2i+2]
    if heap[c] > heap[i]: swap(heap[i], heap[c]); i ← c
    else: break
```

At each level, compare `x` with the *larger* child (max-heap) — ensures `x` sinks below the larger subtree. O(h) = O(log n).

### B.3 Bottom-Up Heapsort Optimization

Standard sift-down compares `x` with children at every level — ~2 comparisons per level. **Bottom-up heapsort** (Wegener's variant) first sifts the *hole* down to a leaf without comparing `x` (just find the path of larger children), then sifts `x` up from the leaf. This reduces comparisons from ~2·log n to ~log n + O(1) per extract — nearly 2× faster in practice. Used in optimized heapsort implementations.

## Appendix C. Heapify — The O(n) Build

### C.1 The Naive Temptation

Building a heap by inserting n elements one at a time costs O(n log n) — n inserts each O(log n). But there's a much better way.

### C.2 Bottom-Up Heapify

Start from the last internal node (index `⌊n/2⌋−1`) and sift down each node to the root:

```
for i = ⌊n/2⌋−1 downto 0:
    sift_down(i)
```

**Why O(n)?** The cost of sift_down at height `h` is O(h). Nodes at height `h` number at most `⌈n/2^{h+1}⌉`. Total cost:

Σ_{h=0}^{⌊log n⌋} ⌈n/2^{h+1}⌉ · h ≤ n·Σ h/2^{h+1} = n·(1/2 + 2/4 + 3/8 + …) = n·1 = O(n)

The geometric series `Σ h/2^h = 2` converges — most nodes are near the bottom (height 0 or 1) and cost O(1) each. This is why heapify is O(n), not O(n log n).

### C.3 Application: Heapsort

Heapify O(n), then repeatedly extract-min/max O(log n) each → total O(n log n) — same as quicksort/mergesort worst case, but heapsort is **in-place** (O(1) extra space) unlike mergesort (O(n) space). Not stable, but space-efficient.

## Appendix D. Priority Queue Variants — Deep Dive

### D.1 d-Ary Heap

Generalize binary heap to `d` children per node. Node `i`'s children at `d·i+1 … d·i+d`, parent at `⌊(i−1)/d⌋`.

- **Sift-up**: O(log_d n) — fewer levels than binary (log₂ n vs. log_d n).
- **Sift-down**: O(d·log_d n) — must compare d children per level.

For `d = 4`: sift-up is ~half the levels of binary; sift-down compares 4 children but at half the levels → net ~2× comparisons. In practice, d-ary heaps with d=4 often outperform binary heaps because: fewer levels = better cache behavior (top levels stay hot), and insert-heavy workloads benefit from faster sift-up.

### D.2 Pairing Heap

A self-adjusting heap-ordered tree (not necessarily binary). Operations:

- **Insert**: create new node, link under current min — O(1).
- **Extract-min**: remove root, pair up its children left-to-right, then merge pairs right-to-left — amortized O(log n).
- **Decrease-key**: cut node from parent, meld with root — O(1) amortized.

Simple, fast in practice (often beats binary heap on decrease-key-heavy workloads), but complex amortized analysis. Used in some Dijkstra implementations.

### D.3 Fibonacci Heap — Theoretical Optimum

Lazy binomial-queue variant achieving:

- **Insert**: O(1) amortized — just add to root list.
- **Decrease-key**: O(1) amortized — cut node, add to root list, cascade cuts if parent marked.
- **Extract-min**: O(log n) amortized — consolidate trees by degree.
- **Merge**: O(1) — concatenate root lists.

The decrease-key advantage is crucial for Dijkstra: with Fibonacci heap, Dijkstra runs in O((V+E) log V) but with better constants than binary heap when decrease-keys dominate — because binary heap's decrease-key is O(log n) per operation (or O(1) with index but more comparisons).

Complexity: implementation is notoriously tricky (cascading cuts, consolidation). Mostly of theoretical interest; pairing heaps often preferred in practice.

### D.4 Other Variants

- **Binomial queue**: forest of binomial trees (like binary representation); O(log n) all ops, O(1) merge — good for mergeable priority queues.
- **Brodal queue**: O(1) worst-case insert/extract-min — theoretical optimum, extremely complex.
- **Calendar queue**: for real-time scheduling with known key distribution — O(1) amortized operations.
- **Bucket queue**: for integer keys in bounded range [0, C] — O(1) all ops when C = O(n); used in radix sort and Dial's algorithm.

## Appendix E. Applications — Detailed

### E.1 Dijkstra's Algorithm

Priority queue of tentative distances. Extract-min gives next closest vertex; decrease-key updates when shorter path found. With binary heap: O((V+E) log V). With Fibonacci: same asymptotic but better constants on decrease-key-heavy graphs.

### E.2 Huffman Coding

Repeatedly extract two minimum-frequency nodes, merge into parent with summed frequency, reinsert. n−1 merges → O(n log n) tree construction. Produces optimal prefix code — foundation of gzip, JPEG, MP3.

### E.3 Top-k Selection

Find k largest in stream of n elements: maintain size-k max-heap; for each new element, if > heap min, replace. O(n log k) — much better than sorting O(n log n) when k << n.

### E.4 Merge k Sorted Lists

Heap of list heads (one per list); extract-min gives next smallest, advance that list's head, reinsert. O(n log k) for n total elements across k lists — optimal for external merge sort.

### E.5 Event-Driven Simulation

Priority queue of events by timestamp; extract-min processes next event. Used in discrete-event simulation, discrete event networks, and some game engines.

## Appendix F. Comparison: Heap vs. Alternatives

| Need | Sorted array | Balanced BST | Heap |
|---|---|---|---|
| Min/max access | O(1) if sorted | O(log n) | O(1) |
| Insert | O(n) | O(log n) | O(log n) |
| Extract min/max | O(1) if sorted | O(log n) | O(log n) |
| Arbitrary search | O(log n) | O(log n) | O(n) |
| Decrease-key | O(n) | O(log n) | O(log n) w/ index, O(1) Fibonacci |
| Space | O(n) | O(n) high | O(n) low |
| Ordered iteration | O(n) | O(n) | O(n log n) (sort first) |

Heaps sacrifice ordering/search for minimal space and fast extreme-element access — the right choice when only min/max matters.

## Appendix G. Implementation Notes — Production Wisdom

1. **0-indexed vs. 1-indexed**: 1-indexed simplifies formulas (children 2i, 2i+1; parent i/2) but wastes slot 0. 0-indexed (children 2i+1, 2i+2; parent (i−1)/2) is standard — just remember the offset.

2. **Sift-down optimization**: compare only the *larger* child at each level (not both children then parent) — halves comparisons. Standard optimization.

3. **Decrease-key**: requires tracking node positions — standard binary heap doesn't support it without an index array. Use indexed heap (position map) or pairing/Fibonacci heap.

4. **Cache behavior**: heap top levels are hot (frequently accessed); leaf levels are cold. The array layout means top levels are contiguous → cache-friendly for the hot path.

5. **Parallel heaps**: for multicore scheduling, per-thread heaps with merging are simpler than true concurrent heaps — most systems use this approach.

## Appendix H. Exercises

1. **Prove** heapify is O(n) using the height-sum argument. Compute the exact constant (it's ~2n comparisons for sift-down).

2. **Implement** binary heap with all operations. Then implement bottom-up heapsort and compare to standard heapsort.

3. **d-ary heap**: implement d=4 heap. Benchmark insert/extract vs. binary heap on random data — which is faster and why?

4. **Indexed heap**: add a position map for O(log n) decrease-key. Apply to Dijkstra's algorithm and compare vs. Fibonacci heap.

5. **Pairing heap**: implement insert/extract-min/decrease-key. Verify amortized O(log n) empirically.

6. **Bucket queue**: for integer keys in [0, C], implement bucket queue with O(1) operations. Apply to Dial's algorithm for shortest paths with small integer weights.

7. **Heap vs. sorted array**: for priority-queue-only workload, compare heap vs. maintaining sorted array. When does each win?

8. **Adversarial heap**: construct input sequence that maximizes sift-up/down distances. How does this compare to average case? Relate to the "heap's curse" — adversarial inputs can force O(log n) per operation while random inputs average O(1) for insert.

## Appendix I. Further Reading

- **Cormen et al., Chapter 6** — heaps with full analysis and heapsort.
- **Sedgewick, *Algorithms*** — heap chapter with practical implementation notes.
- **Fredman & Tarjan, "Fibonacci Heaps and Their Uses"** (1987) — the original Fibonacci heap paper.
- **Brodal, "Worst-case Efficient Priority Queues"** (1996) — theoretical optimum.
- **Ahuja, Magnanti, Orlin, *Network Flows*** — priority queues in graph algorithms context.
- **Weiss, *Data Structures and Algorithm Analysis*** — practical heap implementations with benchmarks.

## Appendix J. The Heap as a Nearly-Complete Tree — Why It Works

### J.1 The Completeness Insight

The heap's power comes from a simple observation: a **complete binary tree** (all levels full except possibly the last, filled left-to-right) has a predictable structure that maps perfectly to an array. Node `i`'s children are at `2i+1` and `2i+2` — no pointers, no null checks, just arithmetic.

This is why heaps achieve O(n) space with zero overhead — the array *is* the tree. Compare to a BST which needs explicit left/right/parent pointers per node (~24-48 bytes overhead per element). For n = 10⁸ elements, a heap uses 800 MB (8 bytes each) vs. a BST's ~4 GB.

### J.2 Height vs. Fanout Trade-off

The binary heap has height ⌊log₂ n⌋ ≈ 27 for n = 10⁸ — each sift operation touches ~27 levels. A d-ary heap with d = 16 has height ⌊log₁₆ n⌋ ≈ 7 — fewer levels but each sift-down compares 16 children. The trade-off:

- **Deeper tree (small d)**: more levels, fewer comparisons per level → better for sift-up (insert).
- **Shallower tree (large d)**: fewer levels, more comparisons per level → better for cache (top levels hot) but worse for sift-down.

Empirically, d = 4 is often the sweet spot — halves the height vs. binary while keeping sift-down comparisons manageable.

### J.3 The Heap Property as a Partial Order

The heap property defines a **partial order**: parent ≥ children, but siblings are unordered. This is weaker than a total order (sorted array) but stronger than no order (unsorted). The heap exploits this middle ground: it can answer "what's the max?" in O(1) (root) without paying for full sorting.

This is why heaps are the right choice for priority queues: you need the extreme element quickly, not the full ordering. If you need ordering, use a sorted array or BST; if you need only min/max, heap is optimal. The heap is the minimal structure that answers "what's most urgent?" in O(1) — nothing more, nothing less — and that minimalism is precisely why it is so fast and so widely used.

### J.4 Implicit Heaps and Priority Queues in Practice

The implicit array heap is so efficient that it's the default priority queue in most languages:

- **C++**: `std::priority_queue` — binary heap by default.
- **Java**: `PriorityQueue` — binary heap.
- **Python**: `heapq` — binary heap (min-heap only).
- **Go**: `container/heap` — interface-based, binary heap.

These all implement the same implicit array heap — the theory directly translates to practice with remarkably few lines of code. For specialized needs (decrease-key, mergeable), libraries offer pairing/Fibonacci variants, but the binary heap remains the workhorse of priority queues everywhere.
