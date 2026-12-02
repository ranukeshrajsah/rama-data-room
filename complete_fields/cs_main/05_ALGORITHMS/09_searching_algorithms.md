---
id: alg.searching
title: Searching Algorithms
domain: computer_science
subdomain: algorithms
abstract: Algorithms for locating elements or answers in data — sequential and binary search, interpolation search, tree-based searching, hashing-based lookup, and lower bounds; including external-memory and distributed search considerations.
keywords: [searching, binary-search, interpolation-search, hashing, lower-bound, external-search]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Cormen et al.; Sedgewick & Wayne]
evidence_class: mathematically_proven
related: [alg.sorting, alg.graph_traversal]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/09_searching_algorithms.md
document_type: document
last_reviewed: 2026-11-25
---

# Searching Algorithms

Searching — determining whether an element exists in a collection and returning its position — is the most basic algorithmic task and underlies every data structure. Its complexity depends entirely on the *structure* imposed on the data: unordered arrays admit only linear search; sorted arrays admit binary search; hash tables achieve expected O(1); balanced trees achieve O(log n) with ordering.

## 1. Linear Search — O(n)

Scan elements sequentially until the target is found or the array is exhausted. Best case O(1) (target first), worst and average O(n). Unavoidable for unordered data: without any structure, the adversary argument shows Ω(n) comparisons are needed — any algorithm must inspect each element in the worst case.

Variants: linear search with sentinel (eliminates the bounds check per iteration), linear search returning all matches.

## 2. Binary Search — O(log n)

On a sorted array, compare the target to the middle element and recurse on the appropriate half. Each comparison halves the search space: n → n/2 → … → 1, giving exactly ⌈log₂(n+1)⌉ comparisons.

- **Correctness**: invariant — the target, if present, lies within the current [lo, hi] interval; the midpoint test preserves this.
- **Lower bound**: Ω(log n) comparisons — each comparison yields one bit, and there are n+1 possible outcomes (n positions + absent), needing log₂(n+1) bits.
- **Variants**:
  - *Lower/upper bound variants*: find first/last occurrence, insertion point (used by std::lower_bound).
  - *Branchless binary search*: conditional moves instead of branches — faster in practice on modern CPUs by avoiding mispredictions.
  - *Interpolation search*: for uniformly distributed keys, estimate the position linearly: pos ≈ lo + (x−a[lo])·(hi−lo)/(a[hi]−a[lo]). O(log log n) average for uniform data, O(n) worst (e.g., exponential distribution). Rarely beats binary search in practice due to division cost and worst-case risk, but useful on smooth distributions.

## 3. Tree-Based Searching

Balanced binary search trees (AVL, red-black — see data-structures corpus) support search in O(log n) worst case while maintaining the ordering invariant. Each node comparison eliminates half the remaining key space, but the tree shape guarantees the halving. B-trees extend this to external memory: each node holds many keys, so a search touches O(log_B n) disk pages where B is the node fanout — the difference between hundreds of disk seeks and a handful.

## 4. Hash-Based Searching — O(1) expected

Hash tables map keys to buckets via a hash function; lookup is O(1) expected time (with good hash functions and load factor management). Trade-offs:

- No ordering — cannot answer predecessor/successor or range queries.
- Worst case O(n) if all keys collide (mitigated by universal hashing, dynamic resizing).
- Space overhead for load factor < 1.

Cuckoo hashing gives O(1) worst-case lookup with two hash functions; perfect hashing gives O(1) worst-case for static key sets at the cost of preprocessing.

## 5. External and Distributed Search

When data exceeds RAM, binary search on disk costs O(log n) *page accesses* — each probe may be a disk seek. Layout optimizations (B-trees, interpolation on pages, learned indexes) reduce this. Distributed search: consistent hashing partitions keys across machines so each lookup hits O(1) servers; each server holds a local index.

## 6. Selection as a Search Problem

Finding the k-th smallest element is a search problem over ranks: quickselect partitions around a pivot and recurses on the side containing the k-th rank — O(n) expected, O(n²) worst; median-of-medians gives deterministic O(n). The selection lower bound is Ω(n) — you must inspect every element at least once.

## 7. Lower Bounds Summary

| Setting | Lower bound |
|---|---|
| Unordered, comparison-based | Ω(n) |
| Sorted, comparison-based | Ω(log n) |
| Hash table, expected | O(1) achievable; Ω(1) trivially |
| Selection | Ω(n) |
| External memory (n items, page size B) | Ω(log_B n) I/Os for comparison search |

## 8. Practical Guidance

- Array fits in cache and is sorted → branchless binary search.
- Array unsorted, small → linear search; large → hash table or sort-then-search.
- Need range queries or ordering → balanced tree / B-tree.
- Static data, maximum speed → perfect hashing or learned index.
- Disk-resident → B-tree or interpolation index.

Searching is where theory meets hardware: the asymptotically optimal algorithm may lose to a simpler one due to cache misses, branch mispredictions, or hash-function cost — profile before optimizing.

## 9. Formal Foundations — The Comparison Model and Decision Trees

To reason precisely about search lower bounds we need a formal model of what an algorithm is allowed to do.

**Definition (comparison-based search).** The input is a totally ordered set of `n` distinct keys stored in an array `a[1..n]` (or an abstract list). The algorithm may inspect keys only through two operations: *compare* two keys (`<`, `=`, `>`) and *move* — read the value at a position, write positions, or branch on outcomes. In the comparison model, the cost of an algorithm is the number of comparisons in the worst case; all other operations are free.

**Decision tree.** Any deterministic comparison-based algorithm corresponds to a binary decision tree: each internal node is a comparison `a[i] ? a[j]`, each leaf is an output ("found at position `p`" or "absent"). A correct search algorithm must have at least `n + 1` leaves — one for each possible position of the target plus one for absence — and every root-to-leaf path must be a valid sequence of comparisons that identifies the outcome.

**Theorem (binary search is optimal).** Any comparison-based algorithm that searches a sorted array of `n` elements requires `⌈log₂(n+1)⌉` comparisons in the worst case, and binary search achieves this bound.

*Proof.* A binary decision tree with `L ≥ n+1` leaves has depth at least `⌈log₂ L⌉ ≥ ⌈log₂(n+1)⌉`, since a tree of depth `d` has at most `2^d` leaves. Binary search's decision tree is perfectly balanced: each comparison against the median splits the remaining candidates in half, producing exactly `⌈log₂(n+1)⌉` levels. ∎

**Corollary (sorting lower bound).** Sorting `n` elements requires `Ω(n log n)` comparisons: a sorting algorithm's decision tree must have `n!` leaves (one per permutation), so depth `≥ ⌈log₂(n!)⌉ = Θ(n log n)` by Stirling's approximation. This is why comparison sorts cannot beat `O(n log n)` — and why non-comparison sorts (counting, radix) exist only by exploiting key structure outside the comparison model.

**Escaping the model.** Two standard escapes matter in practice:

- **Hashing / RAM model**: if keys can be hashed to buckets, expected `O(1)` lookup is possible because hashing performs arithmetic on the key *value*, not just comparisons. The `Ω(log n)` bound does not apply.
- **Word RAM / fusion trees**: when keys are `w`-bit integers, operations on whole words (addition, shifts, table lookup of `O(log w)`-bit chunks) allow predecessor search in `O(log n / log log n)` or even `O(log log n)` time (van Emde Boas, fusion trees). The comparison model's assumptions are violated, so stronger bounds are possible.

**Adversary argument for unordered search.** For linear search on unsorted data, an adversary answers "not equal" for every probe until the last unchecked element. Since the algorithm cannot know which element is the target without inspecting it, `n−1` comparisons are forced in the worst case — `Ω(n)`, matching linear search. This is a *distribution-free* lower bound: no clever ordering or early termination helps against a worst-case adversary.

## 10. Pseudocode — Core Search Routines

### 10.1 Binary search family

```
// Iterative binary search returning index or -1
function binarySearch(a, lo, hi, x):        // invariant: target in [lo,hi] if present
    while lo <= hi:
        mid = lo + (hi - lo) / 2           // overflow-safe midpoint
        if a[mid] == x: return mid
        elif a[mid] < x: lo = mid + 1
        else: hi = mid - 1
    return -1

// lower_bound: first index with a[i] >= x  (insertion point for x)
function lowerBound(a, lo, hi, x):
    while lo < hi:
        mid = (lo + hi) / 2
        if a[mid] < x: lo = mid + 1
        else: hi = mid
    return lo                               // may equal n (x > all)

// upper_bound: first index with a[i] > x
function upperBound(a, lo, hi, x):
    while lo < hi:
        mid = (lo + hi) / 2
        if a[mid] <= x: lo = mid + 1
        else: hi = mid
    return lo
```

`lowerBound`/`upperBound` use a half-open invariant `[lo, hi)` — cleaner than the closed-interval version and the standard form used by C++ `std::lower_bound`/`std::equal_range`, which is why "find first occurrence of a duplicated key" and "count occurrences" reduce to two calls.

### 10.2 Interpolation search

```
function interpolationSearch(a, lo, hi, x):
    while lo <= hi and a[lo] <= x <= a[hi]:
        if a[hi] == a[lo]: return (x == a[lo]) ? lo : -1
        // linear estimate of x's position
        pos = lo + (x - a[lo]) * (hi - lo) / (a[hi] - a[lo])
        pos = clamp(pos, lo, hi)
        if a[pos] == x: return pos
        elif a[pos] < x: lo = pos + 1
        else: hi = pos - 1
    return -1
```

The loop guard `a[lo] <= x <= a[hi]` is essential — it exits early when `x` is outside the current range's value span, which is what makes interpolation search fail gracefully on skewed data rather than loop forever. Each iteration eliminates a *value-proportional* fraction of the range rather than a fixed half, giving `O(log log n)` expected probes on uniform keys.

### 10.3 Quickselect (selection via partitioning)

```
function quickselect(a, lo, hi, k):           // returns k-th smallest (0-indexed)
    while lo < hi:
        pivot = a[partition(a, lo, hi)]       // Lomuto or Hoare partition
        if k == pivot: return a[k]
        elif k < pivot: hi = pivot - 1
        else: lo = pivot + 1
    return a[lo]
```

The recurrence `T(n) = T(max-side)` with expected split `n/2` gives `O(n)` expected time: `E[T(n)] ≤ n + (2/n)·Σ T(i)` solves to `≤ 4n` comparisons on average. The deterministic median-of-medians pivot selection (groups of 5, median-of-medians of medians) guarantees a `30/70` split and `O(n)` worst case at a higher constant (~`20n` comparisons vs ~`4n` expected for random pivots).

## 11. Worked Examples

### 11.1 Binary search trace

Array `[2, 5, 8, 12, 16, 23, 38]` (n=7), target `x = 23`:

| Step | lo | hi | mid | a[mid] | Action |
|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 12 | 12 < 23 → lo = 4 |
| 2 | 4 | 6 | 5 | 23 | found |

Two comparisons — well under `⌈log₂ 8⌉ = 3` worst case. For an absent target like `x = 20`, the trace takes 3 comparisons and returns `-1` with `lo = hi+1`.

### 11.2 Interpolation search: success and failure

**Uniform keys.** Array `[10, 20, 30, ..., 1000]` (n=100, step 10), target `x = 470`. First probe: `pos ≈ 0 + (470−10)·99/(1000−10) ≈ 46` → `a[46] = 470` — found in **one** comparison. On `n` uniformly spaced keys, expected probes are `O(log log n)` because each probe cuts the *remaining value range* multiplicatively.

**Exponential keys.** Array `[1, 2, 4, 8, ..., 2^99]`, target `x = 2^50`. Interpolation estimates `pos` by *value*, but the values are exponentially spread: the estimate lands near `pos ≈ 50` in index space? No — `pos = (x−1)·99/(2^99−1) ≈ 0`, so every probe collapses toward index 0 and the search degrades to `O(n)` behavior in the worst arrangement. This is the classic failure: interpolation search assumes a roughly *linear* key-to-position map; clustered or heavy-tailed distributions violate it. Practical fix: fall back to binary search after `O(log log n)` failed probes (hybrid), bounding worst case to `O(log n)` while keeping the fast average.

### 11.3 Quickselect trace

Array `[9, 1, 8, 3, 7, 2, 5]`, find `k = 2` (third smallest). Partition around pivot `5` (last element, Lomuto): elements `< 5` are `1, 3, 2` → array becomes `[1, 3, 2, 5, 9, 8, 7]`, pivot at index 3. Since `k = 2 < 3`, recurse on `[1, 3, 2]` with pivot `2` → `[1, 2, 3]`; `k=2` equals pivot index → return `a[2] = 3`. Correct: sorted order is `1,2,3,5,7,8,9`. Total comparisons ~7 vs ~`n log n` for full sort.

## 12. Search Beyond Arrays

### 12.1 String and pattern search

Searching for a pattern `P` of length `m` inside text `T` of length `n` is a distinct problem: naive scan is `O(nm)`. **KMP** preprocesses `P` into a prefix table `π` (longest proper prefix that is also a suffix) in `O(m)`, then scans `T` once in `O(n)` — total `O(n+m)`. The preprocessing encodes "how much of `P` is already matched" so the scan never re-examines `T` characters. **Boyer–Moore** skips ahead using bad-character and good-suffix rules, achieving sublinear `O(n/m)` best case on natural text — the fastest practical algorithm for long patterns. **Rabin–Karp** uses polynomial rolling hashes: compare hash of `P` to hash of each `m`-window of `T`, verifying candidates — `O(n+m)` expected, and it generalizes to multiple-pattern search.

### 12.2 Searching implicit structures

Not all searchable data is stored explicitly:

- **Heaps**: a heap-ordered array supports `find-min` in `O(1)` and `k`-th smallest extraction in `O(k log n)` — partial sorting without full sort.
- **Sorted matrix / Young tableau**: an `n×n` matrix sorted by rows and columns supports search in `O(n)` by eliminating a row/column per step — the 2D analogue of binary search.
- **Implicit binary search on monotone predicates**: binary search applies to any *predicate* `P(i)` that is monotone (false…false,true…true), not just array lookups — used for "first index where value ≥ x", "minimum feasible capacity", parametric search.

### 12.3 Predecessor/successor and ordered dictionaries

When the operation is "find the largest key ≤ x" rather than exact match, balanced trees (order-statistics trees) answer in `O(log n)`; hash tables cannot. In the word-RAM model, **van Emde Boas trees** and **fusion trees** achieve `O(log log U)` / `O(log n / log log n)` predecessor time for `U`-bit keys by recursively grouping high bits — exponentially faster than comparison-based `O(log n)` for large universes. **Learned indexes** (e.g., the CDF-based index, PGM-index family) replace the tree with a learned monotone function plus local error correction: on smooth real-world key distributions they achieve `O(log log n)`-ish practical lookup with tiny memory — a modern, distribution-dependent alternative worth knowing, though worst-case guarantees are weaker than B-trees.

## 13. Choosing a Search Structure — Comparison Table

| Structure | Build | Search | Insert/Delete | Ordering ops | Notes |
|---|---|---|---|---|---|
| Unsorted array | O(1) | O(n) | O(1) | none | simplest; scan only |
| Sorted array | O(n log n) sort | O(log n) | O(n) | yes | best read-only static search |
| Hash table | O(n) | O(1) exp | O(1) exp | none | resizing amortizes |
| Balanced BST | O(n) bulk / O(log n) each | O(log n) | O(log n) | yes | range queries, order stats |
| B-tree | O(n) bulk | O(log_B n) I/O | O(log_B n) I/O | yes | disk-resident data |
| Trie / radix tree | O(total chars) | O(key length) | O(key length) | lexicographic | strings, prefixes |
| Learned index | O(n) train | ~O(log log n) practical | rebuild | CDF order | static-ish, smooth data |

## 14. Exercises

**E1.** Prove that `⌈log₂(n+1)⌉` is the exact worst-case comparison count of binary search by exhibiting an adversary strategy (always answer to keep both halves nonempty) and showing the resulting decision tree is perfectly balanced.

**E2.** Derive the expected number of probes for interpolation search on `n` i.i.d. uniform keys — show each probe reduces the *expected* remaining range by a constant fraction, giving `O(log log n)`. Then construct a key distribution where it degrades to `O(n)`.

**E3.** Implement `lowerBound`/`upperBound` and use them to count occurrences of a key in `O(log n)`; verify on `[1,2,2,2,3]` → count 3.

**E4.** Prove quickselect's `O(n)` expected bound by solving `E[T(n)] ≤ n + (2/n)·Σᵢ T(i)` — show the sum telescopes via the substitution `S(n) = n·E[T(n)]` to `S(n) ≤ 2S(n/2) + 2n`-style recurrence → `O(n)`.

**E5.** A sorted array of `n` elements is stored on disk with page size `B`. Binary search costs `O(log_B n)` page faults if each probe lands on a new page; argue why interpolation search on uniformly distributed keys can approach `O(log_B log n)` expected I/Os, and why a B-tree is still preferred in practice (cache-oblivious vs. cache-aware trade-off).

**E6.** Show that predecessor search in a comparison model requires `Ω(log n)` via the same decision-tree argument, and explain how the word-RAM van Emde Boas structure circumvents it (it compares on bit-fields, not whole keys).

## 15. Further Reading

- Cormen, Leiserson, Rivest & Stein — *Introduction to Algorithms*, chapters on searching, selection (quickselect, median-of-medians), and lower bounds.
- Sedgewick & Wayne — *Algorithms*, 4th ed., chapters 1–3 (binary search variants, balanced trees, hashing) and the binary-search chapter's treatment of interpolation search.
- Knuth — *The Art of Computer Programming*, Vol. 3 (sorting and searching): the definitive treatment of binary search variants, interpolation search analysis, and string-searching algorithms (KMP, Boyer–Moore history).
- Aho, Hopcroft & Ullman — *The Design and Analysis of Computer Algorithms*: decision-tree lower bounds and the adversary method in full rigor.
- Mehlhorn & Sanders — *Algorithms and Data Structures: The Basic Toolbox*: modern treatment of predecessor structures and word-RAM techniques.
- Devroye, Mehlhorn & Urrutia — work on interpolation search analysis; and the learned-index literature (e.g., Kraska et al., "The Case for Learned Index Structures", SIGMOD 2018) for the modern successor to comparison search.

## 16. Cache and Hardware Effects

Asymptotics hide constants that dominate in practice. Binary search on a large array performs `log₂ n` probes, each likely a cache miss — on the order of 100 ns per miss versus ~1 ns for L1 hits. For `n` up to a few thousand, a linear or branchless scan can beat binary search purely on cache grounds (the whole array fits in L1/L2). Conversely, on disk-resident data each binary-search probe is a seek (~10 ms), so interpolation or learned indexes that cut probe *count* matter far more than probe *cost*. When profiling search code, count cache misses rather than comparisons — the comparison model's cost metric is only the first-order term.
