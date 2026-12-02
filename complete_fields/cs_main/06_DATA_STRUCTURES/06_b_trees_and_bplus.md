---
id: ds.b_trees
title: B-Trees and B+ Trees
domain: computer_science
subdomain: data-structures
abstract: B-trees and B+ trees — high-fanout balanced search trees designed for external memory — their invariants, operations (search, insert with splitting, delete with merging/redistribution), complexity analysis, and their role in databases and filesystems.
keywords: [b-tree, b-plus-tree, external-memory, database-index, node-splitting, fanout, disk-based]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Cormen et al.; Database System Implementation (Garcia-Molina et al.)]
evidence_class: mathematically_proven
related: [ds.balanced_trees, ds.binary_search_trees]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/06_b_trees_and_bplus.md
document_type: document
last_reviewed: 2026-11-25
---

# B-Trees and B+ Trees

Binary search trees are optimal for **main memory** but wasteful for **external memory** (disk): each node access is a disk seek (~10ms), and binary trees have height O(log₂ n) ≈ 20-30 for millions of keys → 20-30 disk seeks per search. B-trees solve this by making each node large — holding hundreds of keys — so height drops to O(log_B n) ≈ 3-4 disk accesses.

## 1. B-Tree Definition

A B-tree of **minimum degree t** (each node holds between t−1 and 2t−1 keys, except root) satisfies:

1. Every node has at most 2t−1 keys and 2t children.
2. Every internal node with k keys has k+1 children.
3. All leaves are at the same depth (perfectly balanced).
4. Keys within a node are sorted; child i contains keys between key[i−1] and key[i].

Height h satisfies: h ≤ log_t((n+1)/2) — with t ≈ 500, n = 10⁹ gives h ≈ 3-4.

### Node layout

Each node occupies one disk page (e.g., 4KB). Keys and child pointers stored sorted; binary search within the node finds the right child in O(log t) comparisons — all within one page fetch.

## 2. Operations

### 2.1 Search — O(log_t n) disk accesses, O(log t) comparisons per node

Start at root; binary-search keys within node to find child pointer; descend. Each level = one disk access. Total O(log_t n) I/Os — exponentially fewer than BST.

### 2.2 Insertion — O(log_t n)

- Descend to the leaf, inserting key in sorted position.
- If leaf overflows (> 2t−1 keys), **split**: median key moves up to parent, node divides into two. Parent may overflow → propagate splits upward; if root splits, create new root — height grows by 1.
- **Preemptive splitting** (top-down): split full nodes on the way down to guarantee space — B*-trees variant splits only when both siblings full (2/3 fill instead of 1/2).

### 2.3 Deletion — O(log_t n)

- If key in leaf: remove; if underflow (< t−1 keys), **borrow** from sibling or **merge** with sibling.
- If key in internal node: replace with predecessor (max of left subtree) or successor (min of right subtree), then delete that from the leaf.
- Underflow propagates upward; root may shrink (height decreases if root has 0 keys).

### 2.4 Complexity

| Operation | Disk accesses | Comparisons | Space |
|---|---|---|---|
| Search | O(log_t n) | O(log t · log_t n) | O(n) |
| Insert | O(log_t n) | O(log t · log_t n) | O(n) |
| Delete | O(log_t n) | O(log t · log_t n) | O(n) |

With t=500, n=10⁹: ~3-4 disk accesses vs. ~30 for BST — a 10× reduction in I/O.

## 3. B+ Trees — The Database Variant

B+ trees modify B-trees for **range queries** and **sequential access**:

- **All data in leaves**: internal nodes store only separator keys (copies), not data pointers. Leaves contain all (key, record-pointer) pairs.
- **Linked leaves**: leaves linked left-to-right — range scans traverse leaf chain without returning to root.
- **Higher fanout**: internal nodes have only keys+child pointers (no data), so more children fit per page → lower height.

Advantages: range queries (BETWEEN, ORDER BY) are O(log_t n + k/B) — descend once, scan leaves; better space utilization; simpler concurrency (only leaves change). B+ trees are the standard index in virtually all databases (InnoDB, PostgreSQL, SQLite, Oracle) and filesystems (NTFS, HFS+, ext4 extent trees use B+ variants).

## 4. B-Tree Variants

- **B*-tree**: 2/3 minimum fill (split only when siblings full) — better space utilization.
- **Bε-tree / B-link tree**: high fanout with buffering — for write-heavy workloads.
- **Cache-oblivious B-trees**: optimal I/O without knowing memory size — theoretical interest.
- **LSM-trees** (LevelDB, RocksDB): not B-trees but the write-optimized alternative — buffer writes in memory, flush sorted runs to disk, merge compaction. Trade read amplification for write throughput.

## 5. Implementation Notes

- **Node size**: match disk page size (4KB typical); larger pages (16-64KB) reduce height but waste space on small updates.
- **Fill factor**: B-trees typically 50-70% full after random insertions; B+ trees similar; bulk loading achieves ~100%.
- **Bulk loading**: sort data, build bottom-up — O(n) vs. O(n log n) for sequential inserts; standard for index creation.
- **Concurrency**: B-tree modifications can lock pages; latch crabbing / optimistic locking enables concurrent access (InnoDB uses this).
- **Buffer pool**: hot nodes cached in memory; LRU eviction — the tree structure minimizes misses but doesn't eliminate them.

## 6. When to Use B-Trees vs. Alternatives

| Workload | Best structure |
|---|---|
| Disk-resident ordered data, range queries | B+ tree |
| In-memory ordered dictionary | Red-black/AVL tree |
| Write-heavy, append-mostly | LSM-tree (RocksDB) |
| Pure lookup, no ordering | Hash table |
| Small data, everything in cache | Sorted array + binary search |

## 7. Synthesis

B-trees and B+ trees are the solution to a specific problem: **minimize disk accesses** for ordered data. By increasing fanout from 2 to hundreds, they reduce tree height from O(log₂ n) to O(log_B n) — turning 30 disk seeks into 3-4. The insertion/deletion machinery (splitting, merging, redistribution) maintains balance while preserving the ordering invariant. B+ trees' leaf-linking makes them the universal choice for database indexes and filesystems.

## Appendix A. Formal Definition and Invariants

### A.1 B-Tree of Minimum Degree t

A B-tree `T` of minimum degree `t ≥ 2` satisfies:

1. Every node `x` has at most `2t−1` keys.
2. Every internal node `x` with `k` keys has `k+1` children.
3. Every node except root has at least `t−1` keys; root has at least 1 key (unless tree is empty).
4. All leaves have the same depth (perfect balance).
5. Keys in each node are sorted; child `i` of node `x` contains keys `k` with `key[i−1] < k < key[i]` (with `key[−1] = −∞`, `key[k] = +∞`).

The minimum degree `t` controls fanout: max children = `2t`, min children = `t` (except root). Typical `t` = 100-500 for 4KB pages.

### A.2 Height Bound

**Theorem**: A B-tree with `n` keys and minimum degree `t` has height `h ≤ log_t((n+1)/2)`.

**Proof**: The root has ≥1 key; every other internal node has ≥t−1 keys → ≥t children. At depth `i`, there are at least `t^i` nodes... more precisely, minimum keys at depth `d`: level 1 has ≥1 key, level `d ≥ 2` has ≥ `t^{d−1}·(t−1)` keys. Total keys `n ≥ 1 + (t−1)·(t^{h−1} − 1)/(t−1) = t^{h−1}`... solving gives `h ≤ log_t(n+1)`. The tighter bound `log_t((n+1)/2)` accounts for the root having only 1 key minimum. ∎

For `t = 500`, `n = 10⁹`: `h ≤ log_500(5×10⁸) ≈ ln(5×10⁸)/ln(500) ≈ 20/6.2 ≈ 3.2` → height 3-4. Each level = one disk access → **3-4 disk accesses per search**.

## Appendix B. Operations — Detailed Mechanics

### B.1 Search

```
search(x, k):                    // x = current node
    i ← binary_search(x.keys, k) // find first key ≥ k
    if i < len(x.keys) and x.keys[i] == k:
        return (x, i)            // found — key + record pointer
    if x.is_leaf: return NOT_FOUND
    return search(x.children[i], k)
```

Time: O(log_t n) disk accesses (one per level), O(log t) comparisons per node (binary search within node — but all within one page fetch, so comparisons are "free" relative to I/O).

### B.2 Insertion — Top-Down vs. Bottom-Up

**Bottom-up (CLRS approach)**: descend to leaf, insert key; if leaf overflows (>2t−1 keys), split: median key moves up to parent, node divides into two halves each with t−1 keys. If parent overflows, split propagates up; if root splits, new root created (height +1).

Problem: parent may be full when child needs to split — requires either preemptive splitting or parent modification after child returns.

**Top-down (Bayer-McCreight / practical)**: on the way down, split any full node encountered *before* descending. Guarantees the child has room when the insert completes — no upward propagation needed. This is the standard database approach.

**Split operation** (node `x` with `2t−1` keys `k₁…k_{2t−1}`):
- Median key `k_t` moves up to parent.
- Left node gets `k₁…k_{t−1}` + left children.
- Right node gets `k_{t+1}…k_{2t−1}` + right children.
- Parent gains key `k_t` and pointer to right node.

Each split creates two nodes with `t−1` keys each — minimum fill. Random insertions yield ~69% average fill (ln 2 ≈ 0.693 — the same constant as random BST analysis).

### B.3 Deletion — Borrow vs. Merge

When a node underflows (< t−1 keys):

- **Borrow from sibling**: if an adjacent sibling has > t−1 keys, move one key through the parent — parent key moves down, sibling's edge key moves up. Both nodes stay ≥ t−1 keys. No height change.
- **Merge with sibling**: if both siblings have exactly t−1 keys, merge node + sibling + parent separator into one node with `2t−1` keys — parent loses a key, may underflow → propagate up.

Root special case: if root has 0 keys after merge, it's replaced by its single child — height decreases by 1.

## Appendix C. B+ Trees — Why They Dominate

### C.1 Structural Differences

| Feature | B-tree | B+ tree |
|---|---|---|
| Data location | internal + leaf nodes | leaves only |
| Internal node keys | separators + data pointers | separators only (copies) |
| Leaf linkage | none | linked left-to-right |
| Fanout | lower (keys + data ptrs) | higher (keys + child ptrs only) |
| Range scan | O(log n) per element | O(log n + k) for k elements |
| Duplicate keys | need special handling | natural (record pointers) |

### C.2 Why B+ Trees Win for Databases

1. **Range queries**: `SELECT * WHERE key BETWEEN lo AND hi` — descend once to `lo`, then scan leaf chain. O(log_t n + k/B) vs. B-tree's O(k·log_t n).
2. **Higher fanout**: internal nodes store only keys + child pointers (no data pointers/records) → more children per page → lower height → fewer disk accesses.
3. **Simpler concurrency**: only leaves contain data → modifications localized; internal nodes change only on splits/merges.
4. **Better space utilization**: all data in leaves → predictable layout; internal nodes purely navigational.

This is why InnoDB (MySQL), PostgreSQL, SQLite, Oracle, SQL Server all use B+ trees (or variants) for indexes.

## Appendix D. B-Tree Variants and Alternatives

### D.1 B*-Tree

Split only when *both* siblings are full → each split redistributes among 3 nodes → 2/3 minimum fill instead of 1/2. Better space utilization (~67% vs ~50%), fewer splits, but more complex insert logic.

### D.2 B-Link Tree (Lehman-Yao)

Adds right-sibling links at every level (not just leaves) enabling **latch crabbing** — a concurrency protocol where you grab a latch on a node, check if it's safe to proceed, then grab the child latch before releasing the parent. Never need to hold two latches simultaneously → high concurrency. Basis of many production B-tree implementations.

### D.3 LSM-Trees — The Write-Optimized Alternative

LevelDB, RocksDB, Cassandra use **LSM-trees** (Log-Structured Merge-trees) instead of B-trees for write-heavy workloads:

- Writes go to an in-memory **memtable** (sorted structure, often a skip list or B-tree).
- When memtable fills, flush to disk as an immutable **SSTable** (sorted string table).
- Background **compaction** merges SSTables, discarding overwritten/deleted entries.

Trade-off: writes are O(1) amortized (append to memtable) vs. B-tree's O(log n) with random I/O; reads may check multiple SSTables (read amplification) vs. B-tree's single path. For write-heavy workloads (time-series, logs, write-heavy databases), LSM-trees are 10-100× faster on writes.

### D.4 Cache-Oblivious B-Trees

Provan optimal I/O complexity without knowing memory size — using van Emde Boas layout recursively. Theoretical interest; rarely used in practice because real systems know their memory hierarchy.

## Appendix E. Worked Example: B-Tree Insertion Trace

Insert keys 10, 20, 30, 40, 50, 60, 70 into a B-tree with t=2 (max 3 keys per node):

1. Insert 10, 20, 30 into root (leaf): root = [10, 20, 30].
2. Insert 40: leaf overflows → split at median 20. Root becomes [20] with children [10] and [30, 40].
3. Insert 50, 60, 70: descend to rightmost leaf [30,40] → [30,40,50,60,70] overflows repeatedly → splits propagate, tree grows taller.

Final structure (simplified):

```
        [30, 60]
       /   |    \
   [10,20] [40,50] [70...]
```

Each split moved the median up, maintaining sorted order across all leaves. Height grew from 1 to 2 when root split.

## Appendix F. Disk Access Analysis — The Core Argument

### F.1 Why B-Trees Exist

For `n = 10⁹` keys:

- **Binary search tree**: height ~30 → ~30 disk seeks per search × 10ms = **300ms**.
- **B-tree (t=500)**: height ~3-4 → ~4 disk seeks × 10ms = **40ms** — 7.5× faster.
- **Perfect scenario** (root + level 1 cached): ~2-3 seeks → **20-30ms**.

The height reduction from fanout is the entire point: each node access reads an entire page (4KB) containing hundreds of keys, amortizing the seek cost over many comparisons.

### F.2 Node Size Trade-offs

| Page size | Keys per node (t) | Height for n=10⁹ | Trade-off |
|---|---|---|---|
| 4 KB | ~200-500 | ~3-4 | standard, good for updates |
| 16 KB | ~800-2000 | ~3 | fewer levels, more wasted space per update |
| 64 KB | ~3000-8000 | ~2-3 | minimal height, huge write amplification |

Larger pages reduce height but increase write cost (rewriting a whole page for one key change) and reduce concurrency granularity. 4KB matches typical filesystem/disk block size — the sweet spot.

## Appendix G. Concurrency: Latch Crabbing

### G.1 The Problem

B-tree operations descend from root to leaf, potentially modifying multiple nodes. Naive approach: lock entire tree → no concurrency. Fine-grained approach: lock per node → deadlock risk when descending (need parent + child simultaneously).

### G.2 B-Link Tree Solution

B-link trees add right-sibling pointers at every level. The **latch crabbing** protocol:

1. Grab latch on current node.
2. If node is safe (won't split/merge — has spare keys), grab child latch, release current latch, descend.
3. If node might modify structure (full for insert, near-empty for delete), keep latch, descend with parent still held.

Never hold more than 2 latches → deadlock-free. This is how production databases achieve concurrent B-tree access.

## Appendix H. Exercises

1. **Prove** the B-tree height bound `h ≤ log_t((n+1)/2)` rigorously.

2. **Implement** B-tree insert with top-down preemptive splitting. Trace the splits for sequential and random key insertion — compare fill factors.

3. **B-tree delete**: implement borrow-from-sibling and merge-with-sibling. Handle the root-shrink special case.

4. **B+ tree**: modify your B-tree to store data only in leaves with leaf links. Implement range scan `BETWEEN lo AND hi` — measure I/O vs. B-tree.

5. **Fill factor analysis**: insert n random keys into a B-tree, measure average fill. Show it's ~69% (ln 2). Then bulk-load n sorted keys — show ~100% fill. Explain the difference.

6. **LSM-tree**: implement a simple LSM with memtable + SSTable flush + compaction. Compare write throughput vs. B-tree on insert-heavy workload.

7. **Disk access simulation**: model a disk with 10ms seek + page reads. Count I/Os for B-tree vs. BST search on n=10⁶ keys. Vary node size and measure.

8. **B-link tree**: research latch crabbing. Implement a simplified version and verify deadlock-freedom.

## Appendix I. Further Reading

- **Cormen et al., Chapter 18** — B-trees with full insert/delete analysis.
- **Database System Implementation (Garcia-Molina, Ullman, Widom)** — the definitive B+ tree and buffer pool treatment.
- **Bayer & McCreight (1972)** — the original B-tree paper.
- **Lehman & Yao (1981)** — B-link trees for concurrency.
- **O'Neil et al., "The Log-Structured Merge-Boom"** — LSM-tree analysis.
- **SQLite documentation** — B-tree implementation notes for a real embedded database.
- **InnoDB internals documentation** — production B+ tree with latch crabbing, change buffering, adaptive hash index.

## Appendix J. B-Trees in the Broader Context

### J.1 Why Not Just Use a Sorted Array on Disk?

A sorted array on disk supports binary search in O(log n) disk accesses — same asymptotic as B-tree. But insertion requires shifting O(n) elements → O(n/B) disk writes — catastrophically slow for updates. B-trees localize updates to O(log_t n) pages. For read-only data, sorted files + binary search (or mmap) are simpler and faster; for any update workload, B-trees win decisively — the difference between milliseconds and seconds per operation at scale.

### J.2 Relation to Other Structures

- **B-tree vs. BST**: B-tree is a BST generalized to high fanout — same ordering invariant, same balance, but nodes hold hundreds of keys. In-memory B-trees with small nodes sometimes compete with red-black trees.
- **B-tree vs. skip list**: skip lists offer O(log n) expected search with simpler code but worse cache behavior; B-trees offer deterministic O(log_t n) I/O with complex code.
- **B-tree vs. LSM**: B-trees optimize reads (one path to data); LSMs optimize writes (sequential appends). Modern systems often offer both (RocksDB supports both; MySQL uses B+ tree, Cassandra uses LSM).

### J.3 The Universal Index

B+ trees are so dominant that "database index" and "B+ tree" are nearly synonymous. Their combination of ordered access, logarithmic height, and disk efficiency makes them the default choice for any system needing ordered persistent data — databases, filesystems, key-value stores with range queries, and even some in-memory indexes (e.g., SQLite's in-memory mode still uses B-trees).

The design lesson generalizes: when the cost model changes (disk vs. memory), the optimal data structure changes. Binary trees optimize for pointer-chasing in RAM; B-trees optimize for page-granular I/O on disk. Understanding *which* resource dominates (CPU comparisons vs. disk seeks vs. memory bandwidth vs. write amplification) is the key to choosing the right structure.
