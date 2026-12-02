---
id: conc-008
title: Parallel Algorithms
domain: concurrency_and_parallelism
subdomain: parallel_algorithms
abstract: Algorithms designed for parallel execution — parallel sorting, searching, matrix operations, graph algorithms, and the techniques (divide-and-conquer, data parallelism, pipeline) used to achieve parallelism.
keywords: [parallel algorithm, parallel sorting, parallel search, matrix multiplication, graph algorithm, divide-and-conquer, data parallelism, pipeline]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Herlihy & Shavit — The Art of Multiprocessor Programming", "Cormen et al., Introduction to Algorithms", "Blelloch — Programming Parallel Algorithms"]
evidence_class: widely_accepted_practice
related: ["conc-002", "conc-003", "conc-004"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/18_CONCURRENCY_AND_PARALLELISM/08_parallel_algorithms.md
document_type: document
last_reviewed: 2026-11-25
---

# Parallel Algorithms

## 1. Introduction

Parallel algorithms are algorithms designed to execute on multiple processors, exploiting parallelism to reduce execution time. They use techniques like divide-and-conquer, data parallelism, and pipelining to distribute work across processors. Parallel algorithms are essential for high-performance computing, scientific computing, and data processing.

This treatise covers parallel algorithms: parallel sorting, searching, matrix operations, graph algorithms, and the techniques used to achieve parallelism. It builds on the parallelism and performance models treatise and complements the shared/distributed memory parallelism treatises.

## 2. Parallel Algorithm Design

### 2.1 Divide-and-conquer

Divide-and-conquer splits a problem into smaller subproblems, solves them in parallel, and combines the results. Examples: merge sort, quicksort, matrix multiplication.

### 2.2 Data parallelism

Data parallelism applies the same operation to all elements of a dataset in parallel. Examples: SIMD, GPU computing, MapReduce.

### 2.3 Pipeline parallelism

Pipeline parallelism divides work into stages; each stage processes data and passes it to the next stage. Used in streaming applications and data processing.

### 2.4 Task parallelism

Task parallelism executes different tasks in parallel. Examples: fork-join, task queues, work stealing.

## 3. Parallel Sorting

### 3.1 Parallel merge sort

Parallel merge sort splits the array into halves, sorts each half in parallel, and merges the sorted halves. The merge step can also be parallelized.

**Complexity**: O(n log n) work, O(log n) depth.

### 3.2 Parallel quicksort

Parallel quicksort partitions the array around a pivot, sorts each partition in parallel, and combines the results. The partition step can be parallelized.

**Complexity**: O(n log n) expected work, O(log n) expected depth.

### 3.3 Parallel radix sort

Parallel radix sort sorts by processing digits or bits in parallel. It's O(n) work and O(1) depth for fixed-size keys.

## 4. Parallel Searching

### 4.1 Parallel binary search

Parallel binary search splits the search space in half and searches each half in parallel. It's O(log n) work and O(1) depth for a single search.

### 4.2 Parallel search in sorted array

For searching multiple keys in a sorted array, parallel search can achieve O(log n) work and O(1) depth.

## 5. Parallel Matrix Operations

### 5.1 Matrix multiplication

Matrix multiplication is a classic parallel algorithm. The standard algorithm computes each element of the result matrix independently, making it highly parallel.

**Complexity**: O(n³) work, O(1) depth for n×n matrices.

**Optimizations**: blocking, tiling, cache optimization.

### 5.2 Matrix addition

Matrix addition is embarrassingly parallel: each element can be added independently. O(n²) work, O(1) depth.

### 5.3 Matrix inversion

Matrix inversion can be parallelized using divide-and-conquer or iterative methods. O(n³) work, O(log n) depth.

## 6. Parallel Graph Algorithms

### 6.1 Breadth-first search (BFS)

Parallel BFS processes vertices level by level. Each level's vertices are processed in parallel.

**Complexity**: O(V + E) work, O(diameter) depth.

### 6.2 Depth-first search (DFS)

Parallel DFS is more complex due to the sequential nature of DFS. It's typically implemented with work stealing or speculative execution.

### 6.3 Connected components

Parallel connected components uses union-find or label propagation. O(V + E) work, O(log n) depth.

### 6.4 Shortest paths

Parallel shortest paths (e.g., Dijkstra's algorithm) can be parallelized using parallel priority queues or parallel relaxation.

## 7. Parallel Algorithm Complexity

### 7.1 Work-depth model

The work-depth model analyzes parallel algorithms by their work (total operations) and depth (longest dependency chain). Work determines sequential time; depth determines parallel time.

**Speedup**: T₁ / Tₚ = (work) / (depth) / p, where p is the number of processors.

### 7.2 Brent's theorem

Brent's theorem states that a parallel algorithm with work W and depth D can achieve speedup of at most W/D on p processors.

## 8. Parallel Algorithm Examples

### 8.1 Parallel prefix sum

Parallel prefix sum (scan) computes the prefix sums of an array in parallel. It's used in many parallel algorithms.

**Complexity**: O(n) work, O(log n) depth.

### 8.2 Parallel reduction

Parallel reduction computes a reduction (sum, min, max) of an array in parallel. It's used in many parallel algorithms.

**Complexity**: O(n) work, O(log n) depth.

### 8.3 Parallel sort

Parallel sort combines parallel merge sort or quicksort with parallel partitioning. O(n log n) work, O(log n) depth.

## 9. Conclusion

Parallel algorithms are essential for high-performance computing, exploiting parallelism to reduce execution time. Understanding divide-and-conquer, data parallelism, pipeline parallelism, and task parallelism is critical for parallel algorithm design. The treatises that follow examine GPU computing, programming models, and performance in detail.

## 10. The Work-Depth Model in Detail

The work-depth model analyzes a parallel computation as a directed acyclic graph (DAG): nodes are atomic operations, edges are dependencies. Two quantities govern everything:

- **Work W**: total number of operations — the sequential running time on one processor (assuming unit-cost ops).
- **Depth D**: length of the longest dependency path — the minimum possible parallel time even with infinite processors.

**Brent's scheduling theorem**: any computation with work W and depth D can be executed on p processors in time

```
T_p ≤ W/p + D
```

using a greedy list scheduler (always run a ready task if a processor is free). This is a beautiful result: it says you never need more than W/D processors to get within a factor of 2 of optimal — the parallelism of the computation is exactly W/D, sometimes called its **parallelism ratio** or **average parallelism**. If W/D = 50, then 50 processors capture most of the benefit; a 1000-processor machine wastes 95% of its silicon on this computation.

Amdahl's law is the work-depth model's special case: serial fraction corresponds to depth D when the parallel part has depth ~1, giving S(n) = W/(W/n + D) — identical algebra.

### 10.1 Analyzing parallel merge sort

Work: each level of merging does O(n) total work across all subarrays; there are O(log n) levels → W = O(n log n). Depth: merging two sorted runs of total size m takes O(log m) depth using a parallel merge (rank-based partitioning); summed over levels, D = O(log² n) for the standard analysis, or O(log n) with a work-optimal O(log n)-depth merge (e.g., Cole's merge). Practical parallel sorts (sample sort, radix sort) achieve D = O(log n) or better.

### 10.2 Parallel prefix sum (scan)

The scan — computing all prefix sums — is the workhorse primitive. The Hillis–Steele algorithm: for d = 1, 2, 4, ..., each element adds the element d positions back. Each of the log n steps is fully parallel (n/2, n/4, ... active elements). W = O(n log n) work, D = O(log n) depth. The work-optimal variant (Sklansky or Brent–Kung) achieves W = O(n), D = O(log n) at the cost of more irregular access. Scans underpin parallel tridiagonal solvers, stream compaction, and load balancing.

Pseudocode (Hillis–Steele, inclusive scan):

```
for d = 1; d < n; d *= 2:
    forall i in [d, n):          // parallel for
        x[i] += x[i - d]
```

After iteration d, x[i] holds the sum of the last min(2d, i+1) elements. The dependency structure forms a butterfly network — the same topology as FFT.

### 10.3 Parallel reduction

Sum/min/max of n elements: pairwise tournament — level k combines pairs distance 2^k apart. W = O(n), D = O(log n). Brent's bound says p processors finish in O(n/p + log n); efficiency stays high until p ≈ n/log n. Repeated reductions (e.g., dot products in iterative solvers) are memory-bandwidth-bound in practice — the algorithm is optimal but the machine isn't.

## 11. Parallel Sorting Algorithms Compared

| Algorithm | Work | Depth | Stability | Notes |
|---|---|---|---|---|
| Merge sort | O(n log n) | O(log n)–O(log²n) | Yes | Simple, predictable |
| Sample sort | O(n log n) | O(log n) | No | Standard in practice (used in many STL `parallel_sort`) |
| Radix sort (LSD/MSD) | O(n·w) | O(w) or O(log n) | LSD yes | O(n) for fixed-width keys; cache-friendly variants |
| Quicksort | O(n log n) avg | O(log n) avg | No | Partition step parallelizes; worst case O(n²) |
| Bitonic sort | O(n log²n) | O(log²n) | Yes | Simple data-oblivious; popular on GPUs/older SIMD |

**Sample sort** deserves detail: pick p−1 random pivots, sort them, partition the input into p buckets around them (one parallel partition pass), then each processor sorts its bucket independently. It's the workhorse of `std::sort`'s parallel mode and distributed sorts — communication is one all-to-all of bucketed data, then embarrassingly parallel local sorts.

## 12. Parallel Graph Algorithms

Graphs resist parallelism because of pointer chasing and irregular access, but several approaches work:

### 12.1 BFS by levels

Standard parallel BFS: frontier F of vertices at depth d; in parallel, examine all edges of F, collect unvisited neighbors into next frontier F′; barrier; repeat. Work O(V+E), depth O(diameter · log Δ) roughly (each level's edge examination is parallel; deduplication via atomic flags or hashing). The catch: real graphs have skewed degree distributions — a few high-degree "hub" vertices serialize edge processing. **Direction-optimizing BFS** (Beamer) switches between top-down (process frontier's edges) and bottom-up (process unvisited vertices' edges) depending on which frontier is smaller — often 3–10× faster on power-law graphs.

### 12.2 Connected components and label propagation

Shiloach–Vishkin / hook-and-compress algorithms: each vertex starts with its own label; repeatedly, each vertex adopts the minimum label among neighbors (pointer jumping compresses chains in O(log n) steps). Work O((V+E) log n), depth O(log² n). Simple label propagation is work-inefficient but extremely easy to implement and parallelize — the standard choice in GraphLab/PowerGraph-style systems.

### 12.3 Shortest paths

Dijkstra is inherently sequential (each extraction depends on all prior relaxations), but **delta-stepping** parallelizes it: bucket tentative distances into ranges of width Δ; process buckets in order, relaxing edges in parallel within each bucket. Work-efficient variants exist (Meyer–Sanders). For unweighted graphs, **Bellman–Ford-style** relaxation or **Δ-stepping** is standard in Graph500 benchmarks.

## 13. Matrix Operations and the Memory Wall

Matrix multiplication C = A·B deserves special attention because it's the most-optimized kernel in computing:

- **Work O(n³), depth O(1)** for the naive formulation — each output element is an independent dot product; with n² processors it's instant, but memory traffic kills it.
- **I/O-aware analysis** (Hong–Kung): with fast memory of size M, the minimum data movement is Θ(n³/√M) words — achieved by **blocked/tiled multiplication**: partition into √M-sized tiles that fit in cache, compute tile products while resident. This is why naive triple-loop order matters: `i-k-j` order reuses B rows and C rows; the compiler may or may not discover this — explicit blocking does.
- **Strassen's algorithm**: O(n^2.807) work via recursive 2×2 block decomposition — fewer FLOPs but more memory traffic; wins only for large n on cache-rich machines, and is rarely used in practice (constant factors, numerical stability).
- **Practical performance**: hand-tuned GEMM reaches 80–95% of peak FLOPs on modern CPUs/GPUs via register blocking, SIMD vectorization, and NUMA-aware threading — a triumph of engineering over algorithmic novelty.

## 14. Parallel Algorithm Selection Guide

When choosing a parallelization strategy:

1. **Is there enough parallelism?** Compute W/D; if W/D < p, you're processor-bound by the algorithm, not the machine.
2. **Is it memory-bound?** Count bytes moved vs. bytes of fast memory (roofline); optimize data movement before adding threads.
3. **Is it communication-bound?** At scale, inter-node bytes dominate — choose partitioning that minimizes surface area (surface-to-volume).
4. **Is load balanced?** Irregular work → dynamic scheduling, work stealing, or direction-optimizing variants.
5. **Is it deterministic?** Floating-point reductions are order-dependent — parallel reductions change results unless you fix the reduction tree.

## 15. Exercises

1. **Brent's theorem application.** A computation has W = 10¹² ops and D = 10⁶. What speedup does Brent's bound give on 1024 processors? On 10⁶ processors? Where's the knee?

2. **Scan derivation.** Prove by induction that after the d-th iteration of Hillis–Steele, x[i] = sum of elements max(0, i−2d+1)..i. How many total additions does the algorithm perform?

3. **Merge sort depth.** Show that parallel merge sort with an O(log m)-depth merge has total depth O(log² n). Can you do O(log n)? What does Cole's merge cost?

4. **BFS direction optimization.** For a graph with frontier size f and edge count m, derive the cost of top-down vs. bottom-up BFS steps and state the crossover condition.

5. **GEMM blocking.** Given a 3 GHz CPU with 32 KB L1D, 256 KB L2, and 8 FLOPs/cycle AVX-512 peak, compute the arithmetic intensity needed to sustain peak and the tile sizes that achieve it.

6. **Determinism.** Parallel `sum` of doubles gives different results run-to-run. Propose a deterministic parallel reduction and quantify its cost vs. the nondeterministic version.

## 16. Further Reading

- Herlihy & Shavit, *The Art of Multiprocessor Programming* — work-depth, Brent's theorem, parallel data structures.
- Blelloch, *Introduction to Parallel Computing* — the standard work-depth text with full algorithm analyses.
- Cormen et al., *Introduction to Algorithms* — parallel algorithm chapters.
- Beamer, Asanović, Patterson. "Direction-Optimizing Breadth-First Search." *SC* 2012.
- Hong & Kung. "I/O Complexity: The Red-Blue Pebble Game." *STOC* 1981 — foundational I/O lower bounds.
- Intel MKL / OpenBLAS GEMM documentation — state-of-the-art kernel engineering.

## Appendix A: Additional Parallel Algorithms and Case Studies

### A.1 Parallel FFT

The Fast Fourier Transform is a classic divide-and-conquer with a butterfly network structure. Iterative Cooley–Tukey FFT has natural parallelism: each of the log₂n stages consists of n/2 independent butterfly operations. Work O(n log n), depth O(log n) with n/log n processors (each stage fully parallel, log n stages). On GPUs, the stockham autosort variant is preferred because it avoids the bit-reversal permutation pass (which is a global memory transpose — expensive). FFT exemplifies how algorithm *layout* matters as much as operation count: the same O(n log n) work can be cache-oblivious or cache-hostile depending on data ordering.

### A.2 Parallel SpMV

Sparse matrix–vector multiplication (y = A·x) is the kernel of iterative solvers and graph analytics. It has irregular memory access — the bottleneck is gathering x[col] for each nonzero. Parallelization: partition rows across threads (contiguous or blocked-cyclic); each thread computes its rows' dot products independently. The CSR format gives coalesced row access but scattered x access; SELL-C-σ and ELLPACK formats trade storage for coalescing. Work O(nnz), depth O(max row nnz) — load imbalance on skewed matrices is the main issue, addressed by row blocking or dynamic scheduling.

### A.3 Parallel union-find (connected components)

Union-find is notoriously sequential due to pointer mutation, but parallel variants exist: **Shiloach–Vishkin** hooks smaller trees under larger ones via atomic CAS on roots, then compresses paths — O(log n) iterations, each doing near-linear work. **Afforest** and **hooking-based** algorithms are work-efficient O((V+E) α) expected. The key primitive is atomic CAS on parent pointers — the same machinery as lock-free lists.

### A.4 Parallel quickselect

Selection (k-th smallest) parallelizes via sampling: each processor takes a sample, compute approximate pivots, partition around them in parallel, then recurse only into the bucket containing the k-th element. Expected work O(n), depth O(log n) whp. Sampling bounds the recursion depth — deterministic pivot choice risks O(n) depth in the worst case. Used in median-of-medians distributed selection and percentile computations at scale.

### A.5 Case study: parallelizing a real bottleneck

Suppose a data pipeline spends 80% of time in a sort of 100M records and 20% in I/O. Options ranked by leverage:

1. **Sample sort** (parallel): W = O(n log n), D = O(log n) — scales near-linearly to hundreds of cores; the all-to-all exchange is the main cost.
2. **External merge sort with parallel runs**: if data exceeds memory, generate sorted runs in parallel then k-way merge — I/O bound, different optimization.
3. **Radix sort on fixed-width keys**: O(n) work, better constants than comparison sort for 64-bit keys; stable LSD passes are trivially parallel per pass.
4. **Don't parallelize I/O-bound phases**: async I/O + a small thread pool beats many threads waiting on disk.

The meta-lesson of parallel algorithm design: measure first (the 80/20 rule applies — parallelize the hotspot), choose the algorithm whose *depth* fits the machine (W/D ≥ p), then verify that communication doesn't eat the gains (roofline across nodes).

## Appendix B: Parallel Algorithm Case Studies

### B.1 Parallel string matching / grep

Text search parallelizes trivially: partition input across threads, each runs the same matcher on its chunk — but boundary matches spanning chunk edges need overlap handling (duplicate k−1 bytes at each boundary for pattern length k). This is the general principle for partitioned string algorithms: **overlap by the pattern/state size**, not by guessing.

### B.2 Parallel hashing / hash tables

Concurrent hash tables are among the hardest lock-free structures (see lock-free treatise). A simpler practical approach: **sharded hash table** — N independent sub-tables each with its own lock or lock-free structure; hash determines the shard. Sharding converts one contended lock into N uncontended ones — the standard trick in high-throughput servers (Java's `ConcurrentHashMap` uses 16+ bins with CAS-based insertion).

### B.3 Parallel priority queue

Hard because extract-min is inherently ordered. Approaches: (a) **pairing heap per thread + periodic merge** — approximate order, great throughput; (b) **bucketed priority queue** — quantize priorities into buckets, each a concurrent queue; (c) **rank-based** — maintain sorted structure with CAS. Dijkstra/A* parallelizations all use some variant — exact order isn't required, just "process roughly smallest-first."

### B.4 Deterministic vs. nondeterministic parallelism

Parallel reductions and atomics introduce nondeterminism (floating-point order varies run to run). For reproducible results: fix the reduction tree (deterministic pairwise combine), use integer/exact arithmetic where possible, or accept nondeterminism and bound the error (Kahan summation, compensated algorithms). Debugging parallel programs is 10× harder when results vary run to run — determinism is a debugging feature, not just a correctness one.
