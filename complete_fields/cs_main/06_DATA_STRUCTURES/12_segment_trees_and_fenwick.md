---
id: ds.range_query_structures
title: Segment Trees, Fenwick Trees, and Range Query Structures
domain: computer_science
subdomain: data-structures
abstract: Structures for efficient range queries and updates — segment trees (range sum/min/max with lazy propagation), Fenwick (binary indexed) trees, sparse tables for static RMQ, and their applications in competitive programming and databases.
keywords: [segment-tree, fenwick-tree, binary-indexed-tree, lazy-propagation, range-query, rmq, sparse-table]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Al.Hussain "Fenwick trees"; competitive-programming canon; Cormen et al.]
evidence_class: mathematically_proven
related: [ds.b_trees, ds.heaps]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/12_segment_trees_and_fenwick.md
document_type: document
last_reviewed: 2026-11-25
---

# Segment Trees, Fenwick Trees, and Range Query Structures

Many problems require **range queries** (aggregate over a[i..j]) combined with **point or range updates** — prefix sums, range minimum/maximum, range sum with updates. Prefix sums answer static range queries in O(1) but can't update; these structures support both queries and updates in O(log n).


## 1. Segment Tree

A **segment tree** is a binary tree over the array: each node covers an interval [l,r] and stores an aggregate (sum, min, max, gcd) of that interval. Leaves cover single elements; internal nodes combine children's aggregates.

### 1.1 Operations

- **Build**: O(n) bottom-up or O(n log n) top-down.
- **Point update**: O(log n) — update leaf, recompute ancestors.
- **Range query**: O(log n) — decompose [l,r] into O(log n) canonical nodes, combine their aggregates. For non-invertible operations (min, max, gcd) simple combination; for invertible (sum) order doesn't matter.
- **Range update (lazy propagation)**: O(log n) — store pending updates at nodes; push down only when needed. Essential for range-add + range-sum queries.

### 1.2 Space and Variants

- **Space**: O(n) — typically 4n array for safety.
- **Iterative segment tree**: size power-of-2, leaves at offset — simpler, cache-friendly, often faster than recursive.
- **Variants**: segment tree beats (range chmin/chmax), persistent segment trees (versioned queries), segment trees on trees (heavy-light decomposition).

## 2. Fenwick Tree (Binary Indexed Tree)

A **Fenwick tree** stores partial sums in an array using the lowbit trick: `tree[i]` holds the sum of a specific range determined by i's binary representation. Supports:

- **Prefix sum** query: O(log n) — accumulate tree[i] for i decreasing by lowbit.
- **Point update**: O(log n) — add delta, propagate via lowbit.
- **Build**: O(n).
- **Space**: O(n) — n+1 integers, ~4× smaller than segment tree.

Fenwick trees are simpler and more cache-friendly than segment trees but only support **prefix queries** (sum/min with invertible ops) and **point updates** — no range updates or arbitrary aggregates. For prefix-sum + point-update workloads, Fenwick is the standard choice.

### 2.1 Fenwick Variants

- **Fenwick for min/max**: works if operation is idempotent (min/max) — query gives min/max over prefix.
- **2D Fenwick**: for matrix prefix sums — O(log² n).
- **Fenwick on reversed index**: suffix queries.

## 3. Sparse Table — Static RMQ

For **static** arrays (no updates), a **sparse table** answers range minimum/maximum/gcd queries in **O(1)**: precompute `st[k][i]` = aggregate over [i, i+2^k), combine two overlapping ranges. Build O(n log n), query O(1), space O(n log n). Only works for **idempotent** operations (min, max, gcd) — overlapping ranges are safe.

For range sum on static arrays, prefix sums give O(1) — sparse table unnecessary.

## 4. Comparison

| Structure | Query | Update | Space | Notes |
|---|---|---|---|---|
| Prefix sum array | O(1) range sum | O(n) rebuild | O(n) | static only |
| Sparse table | O(1) RMQ | none | O(n log n) | static, idempotent ops |
| Fenwick tree | O(log n) prefix | O(log n) point | O(n) | prefix queries only |
| Segment tree | O(log n) range | O(log n) point/range (lazy) | O(n) | most general |
| sqrt decomposition | O(√n) | O(1) point | O(n) | simple alternative |

## 5. Applications

- **Competitive programming**: range sum/min/max with updates — the canonical use.
- **Database indexes**: range aggregates, OLAP queries.
- **Numerical computing**: running sums, sliding-window aggregates.
- **String algorithms**: LCP RMQ via sparse tables.
- **Geometry**: range counting, stabbing queries.

## 6. Implementation Notes

- **Segment tree**: iterative bottom-up implementation is ~2× faster than recursive; use power-of-2 size.
- **Fenwick**: the `i += i & -i` / `i -= i & -i` loops are the entire implementation — extremely compact.
- **Lazy propagation**: only needed for range updates; adds complexity — use when range-add/range-sum required.
- **Choose correctly**: prefix sum for static, sparse table for static RMQ, Fenwick for prefix+point-update, segment tree for everything else.

## 7. Synthesis

Range-query structures trade preprocessing and space for fast queries+updates. Prefix sums are O(1) but static; sparse tables give O(1) static RMQ; Fenwick trees give O(log n) prefix queries with minimal space; segment trees give O(log n) general range queries with lazy propagation for range updates. They are the workhorse of competitive programming and appear wherever contiguous data needs aggregate queries with modifications.

## Part II: Segment Trees — Mechanics in Depth

### 1. The Recursive Structure

A segment tree over array a[0..n−1] is a binary tree where:

- The root covers [0, n−1].
- A node covering [l, r] with l < r has left child [l, m] and right child [m+1, r] where m = ⌊(l+r)/2⌋.
- A node covering [l, l] is a leaf storing a[l].
- Each internal node stores f(left aggregate, right aggregate) where f is the combining operation (sum, min, max, gcd, AND/OR for bitwise aggregates).

The tree has at most 4n nodes for arbitrary n (the standard safe bound; exactly 2·2^⌈log₂ n⌉ for power-of-two padding). Arrays of size 4n are indexed like a heap: node i's children are 2i and 2i+1 — this implicit indexing is why iterative implementations are fast.

### 2. Iterative (Bottom-Up) Segment Tree

The recursive formulation is intuitive but the iterative version is the performance standard:

```
// size = next power of 2 >= n; tree[2*size]
build:
    for i in [0, n): tree[size + i] = a[i]
    for i in [size-1 .. 1]: tree[i] = f(tree[2i], tree[2i+1])

// point update: set a[pos] = val
p = pos + size
while p >= 1:
    tree[p] = f(tree[2p], tree[2p+1]); p // = p//2 in 0-indexed heap
    p = p >> 1  // careful with indexing convention
```

```
// range query [l, r] inclusive, 0-indexed
l += size; r += size + 1   // make r exclusive
res_left = identity; res_right = identity
while l < r:
    if l & 1: res_left = f(res_left, tree[l]); l += 1
    if r & 1: r -= 1; res_right = f(tree[r], res_right)
    l >>= 1; r >>= 1
return f(res_left, res_right)
```

The two accumulators matter: for **non-commutative** operations the left and right partial results must be combined in order — f(res_left, res_right) preserves sequence order. For commutative+associative ops (sum, min, max, gcd) a single accumulator suffices.

### 3. Lazy Propagation — Worked Example

Suppose we need range-add and range-sum on a[0..7] = [1,2,3,4,5,6,7,8]. A lazy segment tree stores at each node `sum` and `lazy` (pending add to apply to the whole segment).

**Range add [2,5] += 10**: descend from root; nodes fully inside [2,5] get `lazy += 10` and `sum += 10·len` without recursing — O(log n) nodes touched. Nodes partially overlapping push their pending lazy to children before descending.

**Range sum [0,7]**: root's sum already reflects all applied adds — O(1) answer at root. But sum [1,4] requires pushing lazy values down along the query path: when visiting a node with nonzero lazy, first propagate it to children (child.lazy += node.lazy; child.sum += node.lazy·child_len; node.lazy = 0), then proceed.

The invariant: **a node's stored sum/lazy always reflects all updates fully inside its segment**; updates partially overlapping are deferred. This gives O(log n) for both range-add and range-sum — exponentially better than updating each element.

### 4. When Lazy Propagation Is Needed

Lazy propagation is required for **range updates** (add, assign, chmin, chmax). For **point updates**, plain segment trees suffice — updating a[i] touches O(log n) ancestors. For **range queries with only point updates**, lazy adds nothing but overhead. Rule: use lazy only when the workload includes range updates; most competitive-programming problems mixing "add v to [l,r]" and "sum [l,r]" require it.

### 5. Segment Tree Beats and Advanced Variants

- **Segment tree beats** (chmin/chmax + sum): support range-chmin (a[i] = min(a[i], x)) combined with range-sum queries in O(log² n) — used for "bounded maximum subarray" problems. The trick stores sorted unique values per node and uses a monotonic stack of pending chmin operations.
- **Persistent segment tree**: each update creates a new root sharing unchanged subtrees (path copying) — supports "array as of time t" queries, used in offline dynamic connectivity and some DP-with-history problems.
- **Segment tree on trees**: range queries on tree paths via heavy-light decomposition — each heavy path maps to a segment-tree index; path query = O(log² n) segment queries.
- **Segment tree of vectors / merge sort tree**: each node stores a sorted subarray — answers "count of elements ≤ x in [l,r]" (range counting / dominance counting) in O(log² n). A merge sort tree is a segment tree where each node holds a sorted vector built in O(n log n) total.

## Part III: Fenwick Trees — The lowbit Mechanism

### 1. Why lowbit Works

Define `lowbit(i) = i & (−i)` — the lowest set bit of i, equivalently the largest power of 2 dividing i. For i = 12 (1100₂), lowbit = 4 (0100₂); for i = 8 (1000₂), lowbit = 8.

A Fenwick tree `bit[]` stores at index i the sum of a contiguous range ending at i: specifically, bit[i] = sum of a[i − lowbit(i) + 1 .. i] (1-indexed). This range-aligned decomposition lets prefix sums be computed by jumping i → i − lowbit(i), which clears the lowest set bit each step — O(log n) steps since i < 2^k takes k iterations.

```
prefix_sum(i):            // sum a[1..i], 1-indexed
    s = 0
    while i > 0:
        s += bit[i]
        i -= i & -i        // clear lowest set bit
    return s

add(i, delta):            // a[i] += delta
    while i <= n:
        bit[i] += delta
        i += i & -i        // move to next index covering this position
```

The update loop's `i += lowbit(i)` visits exactly the indices whose stored range contains position i — O(log n) updates per point change.

### 2. Building in O(n)

```
for i in 1..n: bit[i] = a[i]
for i in 1..n:
    j = i + (i & -i)
    if j <= n: bit[j] += bit[i]
```

Each bit[i] accumulates into its parent range — O(n) total since each element is added O(1) times amortized... actually exactly once per covering ancestor, giving O(n) overall.

### 3. Fenwick for Non-Invertible Operations

Fenwick works for **invertible** operations (sum: query = total − prefix(l−1)) and for **idempotent** operations (min, max, gcd — where prefix_min(l,r) = min over the range can be computed without subtraction). It does **not** work for non-invertible non-idempotent operations or for arbitrary range queries not decomposable into prefixes. Range-minimum queries via Fenwick give prefix-min only; true range-min needs a segment tree or sparse table.

### 4. 2D and Higher-Dimensional Fenwick

A 2D Fenwick extends the trick to matrices: `bit[i][j]` covers a rectangle determined by lowbit(i)×lowbit(j). Point update and prefix-sum query are O(log² n). Memory O(n²) for an n×n matrix — practical for moderate sizes (n ~ 10³–10⁴). Used for 2D dominance counting, matrix prefix sums with updates, and some computational geometry problems.

### 5. Fenwick vs. Segment Tree — When Each Wins

| Aspect | Fenwick | Segment Tree |
|---|---|---|
| Space | n+1 integers | ~4n |
| Prefix query | O(log n) | O(log n) |
| Point update | O(log n) | O(log n) |
| Range query (non-prefix) | limited | O(log n) general |
| Range update | no | O(log n) with lazy |
| Cache behavior | excellent (compact) | good (heap-indexed) |
| Code complexity | ~10 lines | ~50 lines |

Fenwick wins on simplicity and space for prefix+point-update workloads; segment trees win on generality. Many competitive programmers implement both and choose by operation mix.

## Part IV: Sqrt Decomposition — The Middle Ground

A simpler alternative: partition the array into blocks of size ~√n. Precompute each block's aggregate. Point update: update element + recompute its block O(√n). Range query: sum whole blocks O(√n) + partial blocks O(√n) = O(√n) per query. Update can be O(1) if we store per-element values and only recompute lazily. For n ~ 10⁵, √n ~ 316 — often fast enough and trivially correct. Sqrt decomposition generalizes to any associative operation and is the "training wheels" version of segment trees; understanding it makes segment trees feel natural.

## Part V: Applications and Worked Problems

- **Prefix sums with updates**: the canonical Fenwick application — running totals, cumulative frequencies.
- **Range minimum queries**: sparse table for static, segment tree for dynamic — used in LCP (longest common prefix) computation for string algorithms, where RMQ over the LCP array answers LCA queries on suffix trees.
- **Counting inversions**: process array right-to-left, query Fenwick for count of elements greater than current — O(n log n) inversion counting.
- **Dynamic connectivity offline**: segment tree over time — each edge's active interval maps to O(log T) segment-tree nodes; process events with a rollback union-find. This solves "was u connected to v at time t" for offline query sets.
- **Range updates + point queries**: difference array trick — a range-add [l,r] becomes two point updates (diff[l]+=v, diff[r+1]−=v); prefix sum materializes. Static version needs no structure at all.

## Part VI: Lower Bounds and Limits

### 1. Why O(log n) Is Often Optimal

For comparison-based range queries with updates, Ω(log n) per operation is a standard lower bound (via reduction to predecessor search). Structures achieving O(log n) — segment trees, Fenwick trees — are asymptotically optimal in the comparison model. To beat it, exploit structure: word-RAM parallelism (fusion-tree-like techniques), integer keys (van Emde Boas for successor, though range queries are harder), or approximate queries (sampling, sketches).

### 2. Space-Time Trade-offs

- **Segment tree**: O(n) space, O(log n) query+update — balanced.
- **Fenwick**: O(n) space, O(log n) prefix query — simpler but less general.
- **Sparse table**: O(n log n) space, O(1) static query — pays space for speed.
- **Prefix sums**: O(n) space, O(1) static range sum — minimal but no updates.

The pattern: more preprocessing/space → faster queries, but updates become impossible or expensive. Choose based on update frequency.

### 3. Cache and Branch Considerations

Segment trees with heap indexing (node i at array position i) have good locality — parent and children are nearby. Fenwick trees are even more compact (n+1 integers contiguous) — excellent cache behavior. Iterative implementations avoid recursion overhead. For n that fits in L2 cache, both are extremely fast; for n >> cache, the O(log n) random accesses dominate — consider B-tree-like layouts (cache-oblivious segment trees) for very large n.

## Part VII: Advanced Topics

### 1. Wavelet Trees and Matrices

A **wavelet tree** extends rank/select to sequences over an alphabet Σ: it answers "count occurrences of symbol c in a[l..r]" in O(log |Σ|) time with O(n log |Σ|) bits space. Used in compressed suffix arrays, FM-index extensions, and range quantile queries.

A **wavelet matrix** is a flatter alternative with better cache behavior.

### 2. Range Mode and Frequency Queries

Segment trees can answer range-frequency queries (count of each distinct value in [l,r]) by storing sorted vectors per node (merge sort tree) — O(log² n + k) for k distinct values. For approximate frequency, use sketches (Count-Min) on segments.

### 3. Dynamic Connectivity via Segment Trees

The "segment tree over time" technique: given a sequence of edge insertions/deletions and connectivity queries at various times, build a segment tree over the time axis; each edge's active interval is stored in O(log T) nodes; DFS the tree maintaining a rollback union-find — answers offline connectivity in O((E log T + Q) α(n)). This is a powerful offline algorithmic technique.

## Part IX: Choosing the Right Structure — Quick Reference

| Workload | Best choice | Why |
|---|---|---|
| Static prefix sums | Prefix sum array | O(1) query, O(n) build |
| Static RMQ (min/max/gcd) | Sparse table | O(1) query, O(n log n) space |
| Prefix sum + point update | Fenwick tree | O(log n) both, minimal space |
| Range sum + point update | Segment tree or Fenwick | O(log n), Fenwick simpler |
| Range sum + range add | Segment tree + lazy | O(log n), only general solution |
| Range chmin/chmax + sum | Segment tree beats | O(log² n), specialized |
| Offline connectivity over time | Segment tree + rollback UF | O((E log T) α(n)) |
| Range frequency queries | Merge sort tree | O(log² n + k) |

## Part VIII: Common Pitfalls

- **Using segment tree when Fenwick suffices**: for prefix-sum + point-update workloads, Fenwick is simpler and faster — don't reach for the general tool.
- **Forgetting lazy propagation reset**: after pushing lazy values to children, always reset the parent's lazy to identity — stale lazy values corrupt queries.
- **Non-commutative operations with single accumulator**: range queries for operations like matrix multiplication or string concatenation need two accumulators (left and right) to preserve order.
- **Off-by-one in range bounds**: segment trees use inclusive [l,r] internally but iterative versions often use [l, r) — be consistent.
- **Building in O(n log n) when O(n) possible**: bottom-up construction is O(n); top-down recursive is O(n log n) — use bottom-up for large n.

## Exercises

1. Implement the iterative segment tree for range-sum and point-update. Verify the two-accumulator query returns correct results for non-commutative operations by testing with string concatenation or matrix multiplication as f.
2. Trace the Fenwick `add` and `prefix_sum` on n = 16 with a = [1..16]. List which bit[] indices are touched for add(5, 10) and prefix_sum(13).
3. Prove the Fenwick invariant: bit[i] stores sum of a[i − lowbit(i) + 1 .. i]. Use induction on i.
4. A problem requires "add v to a[l..r]" and "query a[i]" (point query after range updates). Show this is solvable with a difference array in O(1) per operation — no segment tree needed.
5. Implement lazy propagation for range-add + range-sum. Count the number of `push` operations for a sequence of random range adds and range sums on n = 10⁵.
6. Build a merge sort tree (segment tree of sorted vectors) and answer "count elements in [l,r] that are ≤ x" queries. Analyze preprocessing O(n log n) and query O(log² n).

## Further Reading

- Al.Hussain, "Fenwick trees" tutorial notes — the standard concise reference.
- Codeforces/CP-algorithms "Segment Tree" and "Fenwick Tree" articles — canonical competitive-programming treatments.
- Cormen et al., *Introduction to Algorithms* — range-query structures in the context of preprocessing.
- Gawrychowski & Pokorski, "Faster Range Updates and Queries" — advanced segment-tree variants.
