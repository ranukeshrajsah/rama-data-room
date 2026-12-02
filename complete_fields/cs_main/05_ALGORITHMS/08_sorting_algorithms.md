---
id: alg.sorting
title: Sorting Algorithms
domain: computer_science
subdomain: algorithms
abstract: A comprehensive survey of sorting algorithms — comparison-based sorts (quicksort, mergesort, heapsort, insertion, shell, timsort) with their complexities and trade-offs, non-comparison sorts (counting, radix, bucket), lower bounds, and practical considerations.
keywords: [sorting, quicksort, mergesort, heapsort, radix-sort, counting-sort, timsort, lower-bound, stable-sort]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Cormen et al.; Sedgewick & Wayne, Algorithms]
evidence_class: mathematically_proven
related: [alg.divide_and_conquer, alg.asymptotic_analysis, alg.randomized_approximation]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/08_sorting_algorithms.md
document_type: document
last_reviewed: 2026-11-25
---

# Sorting Algorithms

Sorting — arranging n records in a specified order — is the most-studied algorithmic problem and the canonical testbed for algorithm analysis. It exemplifies every major paradigm: divide-and-conquer (merge sort, quicksort), heap-based selection (heapsort), insertion-based incremental construction (insertion, shell sort), and non-comparison methods exploiting key structure (counting, radix, bucket sort).

## 1. Problem Specification and Lower Bounds

Given a sequence of n keys, produce a permutation that is non-decreasing (or non-increasing). Lower bounds:

- **Comparison-based**: Ω(n log n) comparisons in the worst case (information-theoretic: n! permutations need log₂(n!) ≈ n log₂ n bits).
- **Non-comparison**: can beat n log n — counting sort is O(n+k), radix sort O(d·(n+k)), where k is the key range/digit base.

Stability (equal keys retain relative order) matters for multi-pass sorting (e.g., radix sort by digit) and is a required property in many applications.

## 2. Comparison-Based Sorts

### 2.1 Insertion Sort — O(n²) time, O(1) space, stable

Builds the sorted prefix incrementally, inserting each new element into position. Best case O(n) on nearly-sorted input; worst O(n²). Used as the base case in hybrid sorts (introsort, timsort) for small subarrays where its low constant factor wins.

### 2.2 Merge Sort — O(n log n) all cases, O(n) space, stable

Divide into halves, recursively sort, merge in O(n). Guaranteed O(n log n) — matches the lower bound — but requires Θ(n) auxiliary space and has poor locality for large n on modern caches (though external merge sort is the standard for disk-resident data). The merge step is trivially parallelizable.

### 2.3 Quicksort — O(n log n) expected, O(n²) worst, O(log n) stack, unstable

Partition around a pivot, recurse on both sides. The fastest practical comparison sort: sequential memory access in partitioning gives excellent cache behavior, and the constant factor is small. Pathological inputs (already sorted with bad pivot) degrade to O(n²); mitigations:

- **Random pivot**: expected O(n log n) regardless of input.
- **Median-of-three / median-of-medians**: deterministic pivot selection for guaranteed O(n log n) (median-of-medians has high constants).
- **Introsort** (C++ STL `std::sort`): quicksort with depth limit; on exceeding 2·log n depth, switches to heapsort — guaranteeing O(n log n) worst case while keeping quicksort's average speed.

### 2.4 Heapsort — O(n log n) all cases, O(1) space, unstable

Build a binary heap (O(n) via bottom-up heapify), then repeatedly extract the maximum. Guaranteed O(n log n) worst case — the only comparison sort with both optimal asymptotic time and O(1) extra space. In practice ~2-3× slower than quicksort due to poor cache locality (heap operations jump around memory), but it is the safe fallback in introsort.

### 2.5 Shell Sort — O(n^(4/3)) to O(n log²n) depending on gap sequence, O(1) space

Generalizes insertion sort by sorting elements h apart for a decreasing gap sequence h, finishing with h=1. The gap sequence determines complexity: Shell's original n/2 gives O(n²); Sedgewick's gaps give O(n^(4/3)); Pratt's 2^i·3^j gives O(n log²n). Simple, in-place, and surprisingly competitive for medium n, but no gap sequence achieves O(n log n) comparison-optimality.

### 2.6 Timsort — O(n log n) worst, O(n) best on runs, O(n) space

Python's and Java's (pre-7u?) standard sort. Detects natural runs (ascending/descending sequences), extends short runs to a minimum length with binary insertion sort, and merges runs with galloping (exponential) merge. Exploits pre-existing order in real-world data — O(n) on nearly-sorted input — making it the de facto choice for general-purpose sorting.

## 3. Non-Comparison Sorts

These exploit integer key structure to beat the n log n comparison lower bound.

### 3.1 Counting Sort — O(n+k), O(k) space, stable

Count occurrences of each key in [0,k), prefix-sum the counts, scatter elements into output positions. Requires integer keys in a bounded range; O(k) extra space. Subroutine of radix sort.

### 3.2 Radix Sort — O(d·(n+k)) for d digits of base k

Sort by least-significant digit first, stable-sorting by each digit. With d = O(log_k n) digits and counting sort per digit, total O(d·n) = O(n log n) for k=n — same as comparison sorts asymptotically, but with better constants in practice for fixed-width integers/strings. LSD radix sort requires stability; MSD radix sort recurses on digit prefixes.

### 3.3 Bucket Sort — O(n) average for uniform input

Distribute elements into n buckets by key range, sort each bucket. Expected O(n) when keys are uniformly distributed; worst O(n²). The basis of distribution sorts used in practice.

## 4. Selection and Partial Sorting

Not all applications need a fully sorted array:

- **Selection** (find k-th smallest): quickselect — randomized O(n) expected, O(n²) worst; median-of-medians gives deterministic O(n). Floyd–Rivest is a practical O(n) average algorithm.
- **Heap-based top-k**: maintain a size-k heap → O(n log k) for the k largest.
- **Partial sort / sort top-m**: O(n log m) via heap or tournament tree.
- **k-way merge**: merging k sorted runs of total n elements via a heap is O(n log k) — the basis of external sorting.

## 5. Practical Considerations

- **Cache efficiency**: modern sorts are judged by memory traffic, not just comparisons. Quicksort's sequential access beats heapsort despite equal asymptotics; mergesort's sequential merge is cache-friendly if block-sized.
- **Branch prediction**: branchless partitioning (e.g., BlockQuicksort) reduces mispredictions.
- **Adaptive sorts**: timsort, natural merge sort exploit existing runs — crucial for real data.
- **Parallel sorting**: sample sort, parallel merge sort achieve near-linear speedup; GPU sorts handle billions of keys.
- **External sorting**: when data exceeds RAM, multiway merge sort with runs on disk is standard; replacement selection produces runs ~2× memory size.

## 6. Decision Guide

| Need | Algorithm |
|---|---|
| General-purpose, fast | Quicksort/introsort or timsort |
| Guaranteed O(n log n), O(1) space | Heapsort |
| Stable, external memory | Merge sort / timsort |
| Integer keys, large n | Radix sort |
| Nearly-sorted data | Timsort, insertion sort |
| Only k-th element | Quickselect / Floyd–Rivest |
| Small n (< ~16) | Insertion sort |

## 7. Synthesis

Sorting illustrates the full algorithm-design toolkit: lower bounds (information-theoretic n log n), optimal algorithms (merge/heap), practical trade-offs (quicksort's average-case speed vs. worst-case risk, mitigated by introsort), non-comparison escapes (radix/counting), and adaptivity (timsort). No single sort dominates all contexts — the choice depends on key type, size, stability requirement, memory constraints, and input presortedness.

## 8. Detailed Pseudocode and Correctness

### 8.1 Insertion Sort — Invariants and Adaptive Behavior

```
INSERTION_SORT(A):
    for i = 1 to n-1:
        key = A[i]; j = i - 1
        while j >= 0 and A[j] > key:
            A[j+1] = A[j]; j -= 1
        A[j+1] = key
```

**Invariant.** After iteration `i`, `A[0..i]` is sorted. Initially `A[0..0]` trivially sorted. The inner while shifts elements right until `key` finds its position — each shift preserves the sorted prefix property. Termination: `j` decreases each iteration, bounded below by `-1`. The inner loop runs `i - (insertion point)` times, so total comparisons = `n-1 + inversions` — **O(n + inv)** where `inv` = inversion count. On nearly-sorted input (`inv = O(n)`), insertion sort is `O(n)` — its key adaptive property exploited by timsort and hybrid sorts.

### 8.2 Quicksort — Partition Schemes Compared

**Lomuto** (pivot = last element): simple, one pass, `n-1` comparisons, up to `n-1` swaps. Degrades on sorted input (pivot = max → `n-1` vs `0` split).

**Hoare** (two pointers inward, pivot = median-of-three): fewer swaps (~`n/6` vs `n/2` expected), handles duplicates better, but the returned split index needs care (pivot may not be at final position).

**Three-way (Dutch flag)**: partitions into `< pivot | = pivot | > pivot` in one pass — `O(n)` on all-equal input, essential for duplicate-heavy data. Bentley–McIlroy variant reduces swaps further.

```
THREE_WAY(A, lo, hi):
    pivot = median-of-three(A[lo], A[mid], A[hi])
    lt, i, gt = lo, lo, hi
    while i <= gt:
        if A[i] < pivot: swap(A[lt],A[i]); lt+=1; i+=1
        elif A[i] > pivot: swap(A[i],A[gt]); gt-=1
        else: i+=1
    return (lt, gt)   # recurse on [lo,lt-1] and [gt+1,hi]
```

### 8.3 Heapsort — sift-down analysis

```
HEAPSORT(A):
    BUILD_MAX_HEAP(A)          # O(n) via bottom-up sift-down
    for end = n-1 downto 1:
        swap(A[0], A[end])     # max to end
        SIFT_DOWN(A, 0, end)   # restore heap on [0,end-1]
```

`BUILD_MAX_HEAP` costs `O(n)` not `O(n log n)` because most nodes are near leaves: `Σ_{h=0}^{log n} (n/2^{h+1})·h = O(n)` — the sum converges since nodes at height `h` cost `O(h)` each and halve in count. Each of `n` extractions sifts down `O(log n)` → total `O(n log n)` worst case, **in-place** (`O(1)` auxiliary), but unstable.

### 8.4 Merge Sort — Bottom-Up Iterative Variant

```
for width = 1; width < n; width *= 2:
    for i = 0; i < n; i += 2*width:
        MERGE(A[i..min(i+width,n)-1], A[i+width..min(i+2*width,n)-1])
```

Avoids recursion overhead; same `Θ(n log n)`; easier to parallelize (independent merges per level) and externalize (merge runs from disk). Timsort is essentially bottom-up merge sort on *natural runs* with galloping merge.

## 9. Non-Comparison Sorts — Detailed Mechanics

### 9.1 Counting Sort

```
COUNTING_SORT(A, k):           # elements in [0,k)
    count[0..k] = 0
    for x in A: count[x] += 1
    prefix: for i=1..k: count[i] += count[i-1]   # count[i] = # <= i
    output[0..n-1]; for x in reversed(A):
        output[--count[x]] = x                    # stable placement
    return output
```

Stability comes from iterating `A` in *reverse* during placement: equal elements are placed in reverse order of appearance, and since positions fill right-to-left, equal elements end up in original order. `O(n+k)` time, `O(n+k)` space.

### 9.2 Radix Sort — LSD vs MSD

**LSD** (least-significant digit first): stable sort by each digit position from least to most significant; requires stable subroutine (counting sort). `d` passes over `n` elements with digit range `k`: `O(d(n+k))`. For 32-bit integers with `k=256` (bytes): `d=4` → `O(4n) = O(n)`.

**MSD** (most-significant first): recursive partitioning by leading digit — better for variable-length keys (strings), enables early termination on single-bucket prefixes, but recursion overhead and uneven buckets complicate analysis; American flag sort is the in-place variant.

**Why stability is essential:** LSD radix sort's correctness depends on each pass preserving the order established by less-significant digits — unstable sorting breaks the invariant.

### 9.3 Bucket Sort

Distribute elements into `n` buckets by key range, sort each bucket (recursively or by insertion sort), concatenate. `O(n)` average when elements are uniformly distributed — each bucket gets `O(1)` elements w.h.p.; `O(n²)` worst case (all elements in one bucket). Used as preprocessing for comparison sorts on uniform data.

## 10. Lower Bounds and Optimality

**Comparison-sort lower bound:** decision tree has `n!` leaves; binary tree depth `d` has `≤ 2^d` leaves → `d ≥ log₂(n!) = n log₂ n - O(n)` by Stirling. Merge sort's `n⌈log₂ n⌉ - 2^{⌈log₂ n⌉} + 1` comparisons is within an additive `O(n)` of optimal — the gap between merge sort and the information-theoretic bound is small.

**Non-comparison escapes:** radix/counting/bucket sort beat `n log n` by exploiting key structure (integer range, digit decomposition, uniform distribution). The `Ω(n log n)` bound applies *only* to comparison-based sorts — sorting integers in `O(n)` is possible (van Emde Boas, fusion trees) when the universe is bounded.

**Adaptive lower bounds:** sorting nearly-sorted sequences can be `O(n log inv)` where `inv` = inversion count — mergesort doesn't achieve this; insertion sort does (`O(n + inv)`); timsort exploits runs for `O(n log ρ)` where `ρ` = number of runs.

## 11. Stability — Definition and Consequences

A sort is **stable** if equal-keyed elements retain their relative input order. Merge sort and insertion sort are stable; quicksort, heapsort, selection sort are not (unless augmented). Stability matters when sorting by a secondary implicit key: sorting transactions by date must preserve within-day order (insertion sequence); sorting students by grade then name requires stable sort by name first, then grade.

**Making unstable sorts stable:** decorate each element with its original index `(key, index)`, sort by `(key, index)` lexicographically, then strip — costs `O(n)` extra space and comparisons on pairs. Alternatively, merge sort's `<=` vs `<` choice controls stability: `<=` (take left on tie) preserves order; `<` doesn't.

## 12. Worked Examples

### 12.1 Merge Sort Trace — `[5, 2, 4, 7, 1, 3, 2, 6]`

Split: `[5,2,4,7]` and `[1,3,2,6]`. Left → `[5,2]`+`[4,7]` → `[2,5]`+`[4,7]` → `[2,4,5,7]`. Right → `[1,3]`+`[2,6]` → `[1,3]`+`[2,6]` → `[1,2,3,6]`. Merge `[2,4,5,7]`+`[1,2,3,6]`: heads 2 vs 1 → take 1; 2 vs 2 → take left 2 (stable); 4 vs 2 → take 2; 4 vs 3 → take 3; 4 vs 6 → take 4; 5 vs 6 → take 5; 7 vs 6 → take 6; then 7. Result `[1,2,2,3,4,5,6,7]`. Comparison count: merges at each level total `n-1` per level worst case × `log₂ 8 = 3` levels ≈ 21.

### 12.2 Counting Sort Trace — `[4, 2, 2, 8, 3, 3, 1]` with k=9

Counts: `[1,0,2,2,1,0,0,0,1]` (indices 0..8). Prefix sums: `[1,1,3,5,6,6,6,6,7]`. Place in reverse: `1`→pos0; `3`→pos4; `3`→pos3; `8`→pos6; `2`→pos2; `2`→pos1; `4`→pos5. Output `[1,2,2,3,3,4,8]` — stable: the two 2s and two 3s retain input order.

### 12.3 Quicksort Expected Comparisons — n=10

`C(10) ≈ 2(11)H_{10} - 40 ≈ 22·2.929 - 40 ≈ 24.4` expected comparisons vs worst `45` and merge sort's `~25`. Constants matter: quicksort's lower constant wins in practice despite same asymptotic.

## 13. Edge Cases

- **n=0,1**: all sorts return immediately; don't index `A[-1]`.
- **All equal**: three-way quicksort `O(n)`; merge sort still `n log n` (stability preserved); insertion sort `O(n)` (zero inversions).
- **Already sorted/reverse sorted**: insertion `O(n)` / `O(n²)`; merge `n log n` always; quicksort median-of-three handles sorted but not reverse-sorted adversarially... actually median-of-three *defeats* both sorted and reverse-sorted for last-element pivot.
- **Duplicates**: three-way partitioning essential; unstable sorts may reorder equals — check stability requirements.
- **Non-comparison keys**: strings sort lexicographically (multi-key: sort by last char first with stable sort = radix-style); structs need comparator on multiple fields.
- **External memory**: when `n` exceeds RAM, merge sort's sequential access pattern wins; quicksort's random access thrashes disk — external merge sort with run generation is standard.
- **Integer overflow in radix**: digit extraction must mask correctly (`(x >> shift) & 0xFF`); signed integers need bias (`x ^ 0x8000...`) to preserve order.
- **Stability verification**: test with `(key, original_index)` pairs and assert index order preserved for equal keys.

## 14. Exercises

**E1.** Prove insertion sort is `O(n + inv)` by counting inner-loop iterations = inversions + (n-1) sentinel comparisons.

**E2.** Implement three-way quicksort and verify `O(n)` on all-equal input; compare node counts vs two-way on duplicate-heavy data.

**E3.** Show merge sort's exact comparison count `n⌈log₂ n⌉ - 2^{⌈log₂ n⌉} + 1` for `n = 2^k` by induction; compute for `n=8` (answer: 17).

**E4.** Implement LSD radix sort for 32-bit integers (4 passes of byte-wise counting sort); verify stability by sorting `(key, index)` pairs.

**E5.** Design an `O(n)` expected-time sort for uniformly distributed floats in `[0,1)`: bucket sort with `n` buckets + insertion sort within buckets; analyze the failure probability (all elements in one bucket) as `n·(1/n)^n`-ish → negligible.

**E6.** Timsort analysis: given a sequence that's a concatenation of `ρ` sorted runs, show merge sort on runs costs `O(n log ρ)` — the adaptivity bound.

## 15. Implementation Notes

- Hybrid sorts (introsort) switch to insertion sort below ~16 elements — measure the crossover on your hardware.
- For strings, use multi-key quicksort (3-way string quicksort) — `O(n + total_chars)` vs comparison sort's `O(L·n log n)` where `L` = string length.
- Cache behavior: merge sort's sequential access beats quicksort's random partitioning on large arrays despite same asymptotics — profile before choosing.
- Always document stability: it's a semantic property, not just performance.

## 16. External and Parallel Sorting

When `n` records exceed RAM, sorting becomes an I/O problem. **External merge sort** is the standard: (1) sort runs of size `M` (memory) in memory — `O(n/M)` runs; (2) merge runs pairwise using a `k`-way merge with a priority queue, writing output sequentially. With `M`-sized memory and disk block size `B`, the I/O cost is `O((n/B)·log_{M/B}(n/B))` — each pass reads and writes the data once. Minimizing passes by making `M/B` large (more run buffers per merge) is the key optimization; modern systems use **replacement selection** to produce runs of expected length `2M` instead of `M`, halving the number of runs.

**Parallel sorting** exploits `p` processors: sample-sort partitions data into `p` buckets by random pivots, sorts buckets independently in parallel, then does a `p`-way merge — `O(n log n / p + n/p · log p)`-ish work per processor with `O(log p)` merge depth. Comparison lower bounds still apply per processor; parallelism buys wall-clock time, not asymptotic work.

**Sorting networks** (Batcher odd-even mergesort, AKS network) are fixed compare-exchange circuits — useful in hardware and VLSI where data-dependent branching is impossible, but `O(n log² n)` comparators for Batcher vs `O(n log n)` for merge sort.

## 17. Exercises — Additional Problems

**E7.** Prove insertion sort is `O(n + inv)` where `inv` = number of inversions; deduce it is `O(n)` on nearly-sorted data. Show shell sort with gap sequence `n/2, n/4, ..., 1` is `O(n²)` worst case but the Ciura sequence empirically performs near `O(n log n)`.

**E8.** Design a sorting algorithm for records with a *small integer key* range `[0, K]` and large payloads: counting sort is `O(n+K)` but `O(K)` space — when `K >> n`, radix sort on the key's bytes is better. Analyze the trade-off and pick a strategy for `K = 10^9`, `n = 10^6`.

**E9.** Prove merge sort is stable but quicksort (Lomuto partition) is not — exhibit a concrete input with duplicate keys where the relative order of equal elements changes. Then show Hoare partition *can* be made stable at `O(n)` extra space, or argue why it can't.

**E10.** For external merge sort with memory `M` and `n` records, compute the number of merge passes when `M = 10^6` records and `n = 10^9`: runs of size `M` → `1000` runs → `log₂ 1000 ≈ 10` passes if merging 2 at a time, but `log_{100}(1000) ≈ 1.5` → 2 passes with 100-way merge. Verify the I/O model calculation.

## 18. Further Reading

- Knuth — *The Art of Computer Programming*, Vol. 3: the definitive reference; analysis of every classical sort including shell sort gap sequences and polyphase merge.
- Sedgewick & Wayne — *Algorithms*, chapters 2–3: practical sorting with empirical comparisons; the source of much modern implementation wisdom.
- Peters — "Engineering a Sort Function" (1999, ACM) and the pdqsort pattern-defeating quicksort: engineering details that make sorts fast in practice.
- Kronrod — "Comparison methods for the ordering of elements" (1969): formal treatment of sorting lower bounds and decision trees.
- Ager, Mehlhorn & Vivek — "External-Memory Sorting with Constant Memory" and related: modern cache-oblivious and external sorting theory.
