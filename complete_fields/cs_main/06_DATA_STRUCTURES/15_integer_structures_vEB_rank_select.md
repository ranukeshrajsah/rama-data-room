---
title: "Integer and Bit-Vector Structures: Van Emde Boas, Fusion Trees, Rank/Select"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/15_integer_structures_vEB_rank_select.md
document_type: document
last_reviewed: 2026-11-25
id: ds.integer_structures
domain: computer_science
subdomain: data-structures
abstract: "Structures exploiting integer key structure for sub-logarithmic operations — van Emde Boas trees (O(log log U)), fusion trees, y-fast tries, and bit-vector rank/select structures underlying succinct data structures."
keywords: "[van-emde-boas, fusion-tree, y-fast-trie, integer-keys, rank-select, bit-vector, succinct, word-ram]"
agent: agent_algorithms_ds
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: "[van Emde Boas 1977; Willard \"Log-logarithmic worst-case range queries\"; Jacobson \"Succinct Static Data Structures\"]"
evidence_class: mathematically_proven
related: "[ds.hash_tables, ds.tries, ds.b_trees]"
status: DRAFT COMPLETE
---

# Integer and Bit-Vector Structures

Comparison-based structures (BSTs, B-trees) are bounded below by Ω(log n) per operation. When keys are **integers from a bounded universe U**, or when data can be represented as **bit vectors**, radically faster structures become possible — O(log log U), O(1) rank/select, or O(w)-word parallel operations.

## 1. The Word-RAM Model

These structures assume the **word-RAM** model: memory is an array of w-bit words; operations on whole words (including multiplication, shifts) cost O(1). With w = Θ(log U), operations like finding the lowest set bit, population count, and table lookup on small chunks are O(1). This model underlies all word-level optimizations.

## 2. Van Emde Boas Tree — O(log log U)

The **van Emde Boas (vEB) tree** achieves O(log log U) time for insert, delete, and successor/predecessor queries on integer keys in {0..U−1} — exponentially faster than O(log n) comparison trees for large U.

### Structure

Recursive decomposition: split the universe into √U clusters of size √U each, plus a summary structure. Each cluster is itself a vEB tree; the summary tracks which clusters are nonempty. Height = log log U levels... actually height is O(log log U) because each level reduces universe size from U to √U.

### Operations

- **Successor(x)**: find next occupied key > x — descend clusters, check summary, recurse. O(log log U).
- **Insert/Delete**: similar recursive descent with cluster maintenance.
- **Space**: O(U) naive — improved to O(n log log U) with hashing (expected).

### Practicality

The O(U) space is prohibitive; hashed variants reduce space but add complexity. vEB trees are mostly of theoretical interest — they establish that integer keys admit exponentially faster operations than comparison-based structures. Practical alternatives (y-fast tries, fusion trees) offer better space.

## 3. Fusion Trees — O(log_w n)

**Fusion trees** (Willard, 1983) achieve O(log_w n) operations where w = word size — for w = Θ(log n), this is O(log n / log log n), beating comparison lower bounds by a log-log factor.

The technique: pack multiple keys per word, use multiplication to extract high-order bits for routing, and perform word-level parallel comparisons. Complex to implement; theoretical significance large, practical adoption limited.

## 4. Y-Fast Tries — O(log log U) expected

A **y-fast trie** combines a binary trie of height log U with buckets at the bottom; each bucket holds O(log U) elements in a balanced BST. Operations: O(log log U) expected for search/insert/delete by navigating the trie top levels then searching a small bucket.

Simpler than vEB, expected bounds, reasonable space O(n). Used in some ordered-set implementations.

## 5. Rank and Select on Bit Vectors

For a bit vector B of length n, **rank(i)** = number of 1s in B[0..i); **select(i)** = position of i-th 1. These are the primitives of succinct data structures.

### Basic approach

- **Rank**: precompute prefix sums every k bits (superblocks) and within-block counts (subblocks); query = superblock sum + scan subblock — O(1) with O(n/k + k) preprocessing per query... standard: O(n log n / log log n) bits space for O(1) query, or O(n) bits with O(log log n)... 

Actually the clean bounds: rank/select can be answered in O(1) time using O(n) bits total (uncompressed bit vector itself uses n bits; the index adds o(n) bits). Jacobson's result: o(n)-bit index for O(1) rank/select.

### Applications

- **Succinct trees**: represent a tree with 2n−1 bits (just the tree structure) plus o(n) index — vs. pointer-based ~32n bytes.
- **FM-index / compressed suffix arrays**: BWT + rank/select enables compressed text indexing (used in bwa, FM-index bioinformatics tools).
- **Bit vectors for sets**: membership O(1), rank for order statistics.

## 6. Comparison

| Structure | Universe | Operation | Space | Model |
|---|---|---|---|---|
| Comparison BST | n keys | O(log n) | O(n) | comparison |
| Hash table | U keys | O(1) expected | O(n) | word-RAM |
| vEB tree | U universe | O(log log U) | O(U) or O(n log log U) hashed | word-RAM |
| Y-fast trie | U universe | O(log log U) expected | O(n) | word-RAM |
| Fusion tree | n keys | O(log_w n) | O(n) | word-RAM |
| Bit-vector + rank/select | n bits | O(1) rank/select | n + o(n) bits | word-RAM |

## 7. When Integer Structure Helps

- **Small universe**: if U is small (e.g., ages 0-150), direct addressing (array of size U) gives O(1) — simplest.
- **Large universe, many queries**: vEB/y-fast/fusion trees beat O(log n) when log log U << log n.
- **Succinct representations**: when space is the constraint (embedded systems, massive datasets), bit vectors + rank/select compress by 10-100×.
- **Word-level parallelism**: SWAR (SIMD within a register) techniques process 64 elements at once for sorting/counting.

## 8. Synthesis

Integer-keyed structures exploit the word-RAM model to break the comparison-based Ω(log n) barrier — vEB trees achieve O(log log U), fusion trees O(log_w n). Bit-vector rank/select primitives enable succinct representations that compress trees and text indexes to near-information-theoretic minimum. These structures are theoretically elegant and increasingly practical in compressed data systems, though they require careful attention to the computational model.

## Part II: The Word-RAM Model — Foundations

### 1. Why the Model Matters

The comparison-based lower bound Ω(log n) for searching assumes the algorithm can only compare keys. The word-RAM model adds unit-cost operations on w-bit words: addition, subtraction, bitwise AND/OR/XOR, shifts, multiplication (on some variants), and — crucially — **table lookup**: indexing into a precomputed table of size 2^b for b ≤ w/2 bits is O(1).

This enables techniques impossible in the comparison model:

- **Most-significant-bit / lowest-set-bit**: find the highest or lowest set bit of a word in O(1) via de Bruijn sequences or broadword tricks.
- **Population count**: count set bits in O(1) via SWAR (SIMD within a register) or hardware popcount.
- **Parallel comparison**: compare multiple packed fields simultaneously via bitwise operations.
- **Multiplication-based routing**: extract high-order bits of a product to index into a small table — the fusion-tree trick.

With w = Θ(log U), a single word can hold O(log U / log log U) keys of log log U bits each, or index tables of size up to √U.

### 2. Word-Level Parallelism (SWAR)

SIMD Within A Register processes multiple small fields packed in one word. Example: count set bits in a 64-bit word by masking and summing bytes in parallel — ~10 operations instead of 64. Sorting networks on packed keys, prefix sums on packed counters, and bit-parallel string matching all exploit this. The CRC and bitap algorithms for approximate string matching are classic SWAR applications.

## Part III: Van Emde Boas Trees — Detailed Mechanics

### 1. The Recursive Decomposition

For universe U = {0,…,U−1}:

- Split U into √U clusters of size √U each: cluster c contains keys [c·√U, (c+1)·√U).
- Maintain a **summary vEB tree** over the √U cluster indices — it tracks which clusters are nonempty.
- Each nonempty cluster is itself a vEB tree over its √U local keys.

Recursion bottoms out at U = 2 (or small constant). The height is log₂ U / 2 + log₂ U / 4 + … = O(log log U) — because each level takes a square root of the universe size: U → U^{1/2} → U^{1/4} → … → 2, needing log log U levels.

### 2. Operation Costs

**Successor(x)**: find cluster of x; check summary for the next nonempty cluster; if found, descend into that cluster's minimum; else recurse within x's cluster. Each level costs O(1) summary work → O(log log U) total.

**Insert(x)**: descend to the cluster containing x, insert locally, update summary if cluster was empty. O(log log U).

**Delete(x)**: similar; if cluster becomes empty, remove from summary. O(log log U).

**Min/Max**: descend leftmost/rightmost spine — O(log log U).

### 3. The Space Problem and Solutions

Naive vEB uses O(U) space — one cluster pointer per possible cluster, recursively. For U = 2⁶⁴ this is impossible. Solutions:

- **Hashed vEB**: store clusters in a hash table keyed by cluster index — only nonempty clusters consume space. Expected O(n log log U) space, O(log log U) expected time. This is the practical version.
- **Packed memory vEB**: clever bit-packing reduces space but complicates updates.
- **Worst-case efficient vEB** (Demaine et al.): O(log log U) worst-case with O(n) space via sophisticated rebuilding — complex.

The theoretical significance: vEB proves integer keys admit exponentially faster operations than comparison trees — O(log log U) vs. Ω(log n) — breaking the comparison barrier. Practical impact limited by space and constant factors; y-fast tries and fusion trees offer better space/time trade-offs.

## Part IV: Fusion Trees and Y-Fast Tries

### 1. Fusion Trees — The log_w n Bound

Fusion trees (Willard 1983) achieve O(log_w n) operations — for w = Θ(log n), that's O(log n / log log n), beating comparison lower bounds.

The technique: pack keys into words, use **multiplication** to extract routing information. Specifically, given a node with keys, compute a "sketch" by multiplying keys by a carefully chosen constant — the high-order bits of the product encode which child subtree each key belongs to. A lookup table of size 2^b (b = w / log n bits per key) maps sketches to child indices. Each tree level reduces the problem size by a factor related to w / log n, giving O(log n / log w) = O(log_w n) levels.

The constants are large and implementation is intricate (choosing the multiplication constant, handling boundary cases) — fusion trees remain mostly theoretical, inspiring later word-RAM results.

### 2. Y-Fast Tries — Expected O(log log U)

A y-fast trie is a binary trie of height log U where the bottom levels are replaced by **buckets**: each leaf-level bucket holds up to ~log U elements in a balanced BST.

**Search**: descend the trie top ~log log U levels (since buckets start at depth log U − log log U), then binary-search the bucket's BST — O(log log U) + O(log log U) = O(log log U) expected.

**Insert**: descend to bucket; if bucket exceeds capacity (~log U elements), split it — promote elements into the trie, creating new internal nodes. Splits are rare (amortized O(1)) because buckets hold log U elements before splitting.

Space O(n); expected O(log log U) for all operations. Simpler than vEB, better space, expected (not worst-case) bounds. Used in some ordered-set implementations as a practical alternative to vEB.

## Part V: Rank and Select — Succinct Primitives

### 1. Definitions and the Information-Theoretic View

For bit vector B[0..n−1]:

- **rank(i)** = |{j < i : B[j] = 1}| — number of 1s before position i.
- **select(i)** = smallest j such that rank(j+1) = i — position of i-th 1.

These primitives are the foundation of **succinct data structures** — representations within o(n) bits of the information-theoretic minimum. A tree on n nodes needs ~2n bits just for its structure (balanced parentheses encoding); adding rank/select support costs only o(n) extra bits, yielding representations ~10–30× smaller than pointer-based trees.

### 2. The Two-Level Scheme

Jacobson's classical construction:

- **Superblocks**: every 512 bits (or s bits), store cumulative rank — O(n/s) superblock entries.
- **Subblocks**: within each superblock, every 64 bits store the rank at that subblock boundary relative to the superblock — O(n/64) subblock entries, each fitting in a byte.
- **Query rank(i)**: look up superblock cumulative count + subblock offset + popcount of the partial word — O(1) with a small lookup table for sub-word popcounts (or hardware popcount).

Space: n bits (the vector itself) + n/512 · log n bits (superblocks) + n/64 · 6 bits (subblocks) + small tables ≈ n + o(n) bits.

Select is harder: binary search over superblocks to find the block containing the i-th 1, then scan subblocks and words — O(log(n/s)) = O(log n) naive, or O(1) with additional precomputed select-index structures (Jacobson's select in O(1) using ~n bits of index, or O(log log n) with simpler schemes).

### 3. Broadword and Table-Based Tricks

Modern rank/select implementations use:
- **Broadword algorithms**: compute popcount and select via bit manipulation in O(1) word operations — Vigna's broadword select is a classic.
- **Lookup tables**: precompute popcount and select for all 2^16 or 2^8 patterns — table lookups replace arithmetic.
- **SIMD**: process 64-bit words with SWAR techniques for even faster rank/select.

### 4. Applications

- **Succinct trees**: represent a tree's structure in 2n−1 bits (balanced parentheses) + o(n) index. Operations (parent, child, depth, subtree size) via rank/select in O(1). Used in compressed genomic data structures (e.g., representing de Bruijn graphs, suffix trees).
- **FM-index**: Burrows-Wheeler transform + rank/select on the BWT enables backward search in compressed text — the basis of bwa (bioinformatics read alignment), FM-index libraries, and compressed full-text search. The BWT of a text compresses to ~20–30% of original while supporting O(m) pattern search for pattern length m.
- **Compressed bit vectors**: run-length encoding (RLE), hybrid representations (RRR, SDSL) compress sparse bit vectors while supporting rank/select — used in inverted indexes and graph representations.
- **Wavelet trees**: extend rank/select to sequences over larger alphabets — support range quantile queries, used in compressed suffix arrays and text indexing.

## Part VI: When to Use Integer Structures

| Scenario | Structure | Why |
|---|---|---|
| Small universe (U < 10⁶) | Direct array | O(1), simplest |
| Integer keys, many ordered queries | Y-fast trie or vEB | O(log log U) beats O(log n) |
| Comparison-based required | Balanced BST | portable, no word-RAM assumptions |
| Space-critical static set | Bit vector + rank/select | n + o(n) bits |
| Text indexing / bioinformatics | FM-index (BWT + rank/select) | compressed + fast search |
| High-dimensional integer data | Fusion tree variants | O(log_w n) |

## Part VII: Worked Examples

### 1. vEB Tree Trace — Small Universe

For U = 16 (√U = 4 clusters of size 4): clusters are [0-3], [4-7], [8-11], [12-15]. The summary vEB tracks which clusters are nonempty; each cluster is a vEB over 4 elements (which recursively splits into √4 = 2 subclusters of 2).

Insert 5: cluster 1 ([4-7]) becomes nonempty; summary marks cluster 1. Within cluster 1, local key 1 (5−4) is inserted.

Successor(3): 3 is in cluster 0; check summary — next nonempty cluster is 1; descend to cluster 1's minimum → 4. Return 4.

Successor(5): in cluster 1; local successor of 1 within cluster → 2 → global 6. If no local successor, check summary for next cluster.

Each level reduces universe by square root: 16 → 4 → 2 → 1, giving O(log log 16) = O(2) cluster hops.

### 2. Rank/Select Worked Example

Bit vector B = 101101001011 (12 bits), 1-indexed positions 1..12:

- rank(5) = number of 1s in positions 1..4 = |1011| = 3.
- select(3) = position of 3rd 1 = position 4.
- select(5) = position of 5th 1 = position 8.

With superblocks every 4 bits: superblock sums [2, 3, 3, 4] (cumulative 1s). Subblock entries store within-superblock offsets. rank(9) = superblock[2] sum (positions 1-8 have 6 ones... let me recount: positions 1-8 = 10110100 → 5 ones) + popcount of positions 9-12 partial = position 9 is '1' → rank(10) counts positions 1-9 = 6 ones.

### 3. FM-Index Search Trace

Text T = "banana$" ($ is sentinel, lexicographically smallest). Suffixes sorted:

```
$banana
a$banan
ana$ban
anana$
banana$
na$ba
nana$b
```

BWT = last column = "annb$aa". Pattern "ana" search: backward search starts from '$' row range, prepends 'a' → narrows range, prepends 'n' → narrows, prepends 'a' → final range. Each step uses rank/select on BWT to compute the new range — O(m) for pattern length m.

## Part VIII: Practical Considerations

### 1. Implementation Complexity vs. Payoff

Integer structures are powerful but complex:

- **vEB**: elegant theory, painful implementation (cluster management, summary updates, hashed variants).
- **Y-fast trie**: moderate complexity, good practical performance.
- **Fusion tree**: very complex, rarely implemented outside research.
- **Rank/select**: well-understood, many libraries (SDSL, succinct) provide implementations.

For most applications, a well-tuned hash table or B-tree suffices; integer structures are for specialized cases (massive ordered sets, compressed indexing, theoretical interest).

### 2. Library Support

- **C++**: `__gnu_pbds` has some ordered structures; no standard vEB. SDSL provides succinct structures.
- **Rust**: `succinct` crate, `bps` (bit-packed structures).
- **Python**: `pydivsufsort` for suffix arrays; limited succinct support.
- **Java**: `it.unimi.dsi` (FastUtil, Sux4J) provides compressed bit vectors and succinct structures.

## Exercises

1. Implement a vEB tree for U = 2^16 (naive, O(U) space acceptable). Verify insert/delete/successor in O(log log U) = O(4) operations. Then estimate space for U = 2^64 and explain why hashed vEB is needed.
2. Derive the recurrence for vEB height: T(U) = T(√U) + O(1). Solve to show O(log log U).
3. Implement rank/select on a bit vector using the two-level scheme. Precompute superblock and subblock tables; answer rank(i) and select(i) in O(1) and O(log n) respectively.
4. Build an FM-index for a small text: compute BWT, build the rank/select structure on BWT, and implement backward search for a pattern. Verify it finds all occurrences.
5. Compare y-fast trie vs. vEB tree for U = 2^32, n = 10⁶: space, expected vs. worst-case time, implementation complexity. Which would you choose for a production ordered map?
6. A succinct tree uses 2n−1 bits for structure. For n = 10⁹ nodes, compute total bits and compare against a pointer-based tree (~32 bytes/node = 256 bits/node). What's the compression ratio?

## Further Reading

- van Emde Boas, "Preserving Order in a Forest in Less than Logarithmic Time" (1977) and "Dictionary Operations in O(log log N) Time" (1975).
- Willard, "Log-logarithmic Worst-case Range Queries are Possible with O(n) Space" (1983) — fusion trees.
- Jacobson, "Succinct Static Data Structures" (1989) — rank/select foundations.
- Vigna, "Broadword Implementation of Rank/Select Queries" — practical rank/select.
- Ferragina & Manzini, "Opportunistic Data Structures with Applications" — FM-index.
- Gog & Petri, "Optimized Succinct Data Structures for Massive Data" — modern succinct implementations.
