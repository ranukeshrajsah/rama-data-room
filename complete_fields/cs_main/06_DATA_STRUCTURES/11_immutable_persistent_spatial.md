---
id: ds.immutable_persistent_spatial
title: Immutable, Persistent, and Spatial Data Structures
domain: computer_science
subdomain: data-structures
abstract: Advanced data structure families — immutable structures (tries, hash array mapped tries), persistent structures (path copying, fat nodes, Driscoll–Sarnak–Sleator), and spatial structures (k-d trees, R-trees, quadtrees, vantage-point trees) for geometric data.
keywords: [immutable, persistent, hamt, path-copying, fat-node, k-d-tree, r-tree, quadtree, spatial-index, vantage-point]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Driscoll, Sarnak & Sleator 1989; Bentley "Multidimensional Binary Search Trees"; Guttman "R-Trees"]
evidence_class: mathematically_proven
related: [ds.tries, ds.graph_representations, ds.b_trees]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/11_immutable_persistent_spatial.md
document_type: document
last_reviewed: 2026-11-25
---

# Immutable, Persistent, and Spatial Data Structures

Beyond the standard mutable structures, three families address specialized needs: **immutable/persistent** structures preserve old versions after updates (functional programming, versioned databases, undo), and **spatial** structures index geometric data for range and nearest-neighbor queries.

## Part I: Immutable and Persistent Structures

### 1. Immutable Data Structures

An immutable structure cannot be modified after creation — "updates" produce new structures. This gives thread-safety, easy reasoning, and safe sharing.

- **Immutable arrays/lists**: persistent vectors (Clojure's, Scala's) — updates O(log n) via trie-of-arrays with path copying.
- **HAMT (Hash Array Mapped Trie)**: a trie where each level is a bitmap-indexed array of children; lookup/insert O(log n) with small constant — the basis of Clojure/Immutable.js maps. Space efficient (~32-way branching).
- **Immutable balanced trees**: AVL/red-black variants where rotations create new nodes along the path only.

### 2. Persistent Data Structures

A **persistent** structure supports multiple versions — updates create a new version while old versions remain accessible. This is stronger than immutable (which typically has one current version) and essential for undo, version control, and functional programming.

### 3. Path Copying

The simplest persistence technique: on update, copy the path from root to modified node, sharing unchanged subtrees. For balanced trees, O(log n) new nodes per update — old version intact. Used in many textbook persistent BSTs.

### 3.1 Fat Nodes

Store multiple versions in each node via a versioned entry list — O(1) update but degraded search over versions.

### 3.2 Driscoll–Sarnak–Sleator (DSS) Technique

The theoretical breakthrough (1989): achieve **O(1) amortized space overhead** for persistent balanced trees using node splitting and a "fat node" simulation with bounded copying. Proves persistence can be nearly free in space.

### 3.3 Applications

- **Functional programming**: Clojure, Scala, Haskell persistent vectors/maps/sets — all updates non-destructive.
- **Versioned databases**: MVCC (multi-version concurrency control) in PostgreSQL uses version chains — conceptually persistent.
- **Undo/redo**: persistent structures enable O(1) version switching.
- **Time-travel queries**: "database as of timestamp T" — persistent indexes.

## Part II: Spatial Data Structures

For data with geometric coordinates (points, rectangles, polygons), spatial structures answer **range queries** (all points in region), **nearest-neighbor** queries, and **spatial joins**.

### 4. k-d Trees

Binary space partition: each node splits space along the dimension of greatest spread at the median coordinate. Leaves hold points.

- **Range query**: O(n^(1−1/d) + k) for d dimensions — degrades with dimensionality (curse of dimensionality).
- **Nearest neighbor**: branch-and-bound with distance pruning — O(log n) average for low d.
- **Build**: O(n log n); insert/delete O(log n) average.
- **Best for**: low-dimensional point data (2D/3D), moderate n.

### 5. R-Trees

B-tree-like structure for rectangles: each node covers a bounding box of its children; leaves hold data rectangles. Supports overlap (unlike k-d trees' disjoint cells).

- **Range query**: O(log n + k) typical; handles rectangles/polygons.
- **Insert/delete**: may require node splits/merges like B-trees — O(log n) typical.
- **Best for**: 2D spatial data (GIS, CAD), rectangles, moderate-high dimensions.
- **Variants**: R*-tree (better split heuristics), RR*-tree, Hilbert R-tree (sort by space-filling curve).

### 6. Quadtrees and Octrees

Regular spatial decomposition: each node divides space into 4 (2D) or 8 (3D) equal quadrants/octants, recursively. Leaf holds points or stops at depth limit.

- **Range query**: visit only overlapping cells — O(log n + k) typical for uniform data.
- **Best for**: uniform point distributions, collision detection, image processing, VLSI.
- **Variants**: point quadtrees (split at data point, not midpoint), PR quadtrees (point region), MX quadtrees (for regions).

### 7. Vantage-Point Trees and Metric Trees

For **metric spaces** (any distance function), vantage-point trees partition by distance to a pivot: left subtree = points within radius r, right = beyond. Supports nearest-neighbor via triangle-inequality pruning — O(log n) average for low intrinsic dimension. Generalizes k-d trees to arbitrary metrics (edit distance, Hamming).

### 8. Cover Trees and Navigating Nets
n
Hierarchical nets for approximate nearest neighbor in doubling metrics — O(log n) query with approximation guarantees; used in high-dimensional similarity search (Spotify's ANN, Spotify's annoy library uses trees).

## Part III: Synthesis

Immutable and persistent structures trade update cost for versioning — path copying gives O(log n) updates preserving all history, and the DSS result shows this can be done with O(1) amortized space overhead. They underpin functional programming and versioned data. Spatial structures organize geometric data by recursive space partition (k-d, quadtree) or bounding-volume hierarchy (R-tree), enabling sublinear range and nearest-neighbor queries — essential for GIS, graphics, and spatial databases. The choice depends on dimensionality, data type (points vs. regions), and query mix.

## Part IV: Persistence — Mechanisms in Depth

### 1. The Persistence Taxonomy

"Persistence" is not one property but several, and conflating them leads to confusion:

- **Partial persistence**: only the most recent version is updatable; all older versions are read-only. This is the weakest and cheapest form — it is what MVCC databases provide (old snapshots are immutable; only the current version accepts writes).
- **Full persistence**: any version can be updated, producing a new version while leaving all others intact. Functional languages' data structures are typically fully persistent.
- **Ephemeral**: no history — the standard mutable structure. (The opposite of persistent.)

A structure can also be **fat-node persistent** (all versions in one structure, queries take a version argument) or **node-copying persistent** (each version is a separate root sharing substructure). Node-copying via path copying is the most common.

### 2. Path Copying — Worked Example

Consider a persistent BST containing keys {10, 20, 30, 40, 50} with root 30. Insert 25:

- Search path: 30 → 20 → (right child null) → insert position.
- Copy nodes along the path: new node 25; new node 20' with right = 25; new node 30' with left = 20' and right = 40-subtree (shared, unchanged).
- Old version root 30 remains untouched, still pointing to old node 20.

Cost: O(log n) new nodes (path length), O(log n) time. Space over a sequence of u updates: O(u log n) nodes total, but shared subtrees mean the *live* data across all versions is far less than u·n.

For balanced trees the path length is O(log n), so each update allocates O(log n) nodes — acceptable when allocation is cheap (functional languages with good GCs) but expensive in systems languages where each node is a heap allocation. This is why Clojure's persistent vector uses a **trie of arrays** instead: a 32-way branching trie of depth ⌈log₃₂ n⌉ = 2–3 for n up to a billion, with path copying at each level — O(log₃₂ n) = O(1) practical update cost with tiny constants.

### 3. The DSS Result — O(1) Space Overhead

Driscoll, Sarnak, and Sleator (1989) proved that a partially persistent balanced search tree can be made with only O(1) amortized extra space per update — matching ephemeral space usage asymptotically. The technique is subtle: nodes are pre-allocated with extra "fat" space for future modifications; when a node fills, it is split and the modification history is redistributed so that each node stores only its current-version fields plus a bounded amount of versioned data. Queries remain O(log n); updates remain O(log n) amortized.

The practical takeaway: persistence does not fundamentally require O(log n) space per update — clever layout achieves O(1) amortized. However, the constants and implementation complexity are high, which is why most production systems accept the O(log n) path-copying cost or use partial persistence (MVCC) where only the latest version is writable.

### 4. Persistent Vectors and HAMTs

- **Persistent vector** (Clojure, Scala, Immutable.js): a bit-partitioned trie — index i is decomposed into base-32 digits, each digit selecting a child at one level. Depth ⌈log₃₂ n⌉. Update copies the path (⌈log₃₂ n⌉ nodes, each a 32-element array) — O(log n) time with a tiny constant (~2–3 levels for realistic n). Tail optimization stores the last ~32 elements in a mutable tail buffer for fast appends.
- **HAMT** (hash array mapped trie): similar trie but keyed by hash fragments. Each node holds a 32-bit bitmap indicating which of 32 possible children exist, plus a compact array of present children. Lookup = hash key, walk ⌈log₃₂ U⌉ levels following bitmap bits. Insert may need to expand a node when a collision forces a deeper level. Space-efficient (~1 word per present child per level) and cache-friendly because each node's children are contiguous.

Both structures illustrate the **trie-of-arrays** pattern: replace pointer-heavy trees with contiguous arrays indexed by key bits — fewer allocations, better cache behavior, simpler GC.

### 5. MVCC and Versioned Databases

PostgreSQL's MVCC is conceptually persistent: each row version carries xmin/xmax transaction IDs; an old snapshot reads the version visible to its transaction while new writes create fresh versions. The index structures (B-trees) are *not* persistent — they are mutable — but the row store behaves persistently. True persistent indexes exist in research systems (e.g., MVCC-aware B+-trees with versioned pages) and in immutable-database designs (e.g., Systems that never update in place, only append new versions — some event-sourced and immutable-infrastructure databases).

## Part V: Spatial Structures — Algorithms in Depth

### 1. k-d Tree Construction and Query

Build: recursively choose the dimension of greatest spread (or cycle dimensions), find the median coordinate along that dimension (via quickselect, O(n) per level), partition points, recurse on both halves. Build O(n log n) — actually O(n log n) expected with median-of-medians or quickselect; O(n log² n) naive.

Range query [x₁,x₂]×[y₁,y₂]: descend the tree; at each node, if the node's splitting plane intersects the query region, check the point and recurse into the child(ren) whose regions overlap. Pruning: skip subtrees entirely outside the query box. Expected O(n^(1−1/d) + k) for d dimensions and k results.

Nearest-neighbor (k-NN): descend to the leaf nearest the query point, then unwind; at each node compute the distance from query to the splitting plane — if less than current best distance, search the other subtree too. This branch-and-bound works well in low dimensions but degrades to O(n) as d grows (curse of dimensionality — distances concentrate, pruning becomes ineffective).

### 2. R-Tree Insertion (Guttman Algorithm)

Choose the leaf: descend from root, at each level pick the child whose bounding box needs least enlargement to contain the new rectangle (ties: smallest area). Insert into leaf; if leaf overflows (exceeds M entries), **split**: partition entries into two groups minimizing total area (Guttman's quadratic split: pick the two entries farthest apart as seeds, assign rest greedily; R*-tree improves with better heuristics and reinsertion on overflow). Propagate splits upward if internal nodes overflow. ChooseSubtree and split are O(M²) per node — cheap since M ~ 50–100.

This is exactly B-tree insertion adapted to rectangles: instead of key order, use bounding-box containment. Underflow handled by merge/reinsert on delete.

### 3. Quadtrees — Point vs. Region Variants

- **Point-region (PR) quadtree**: space always splits at midpoint; leaf holds points until capacity exceeded, then subdivides. Range query visits only cells intersecting the query region.
- **Point quadtree**: split at a data point's coordinate — adapts to clustering but can degenerate on adversarial distributions.
- **MX quadtree**: for storing regions (not points); a region is stored at the smallest cell that fully contains it — enables exact region queries.
- **Depth limit / loose quadtrees**: bound depth to avoid degenerate deep trees on clustered data; "loose" variants expand cell boundaries by a factor to reduce splits.

### 4. Vantage-Point Trees — Metric Search

Pick a vantage point v and radius r; partition remaining points into inside (d(v,p) ≤ r) and outside (d(v,p) > r). Recurse. Search for nearest neighbor: compute d(q, v); by the triangle inequality, any point p in the inside subtree satisfies d(q,p) ≥ |d(q,v) − r_inside_bound| — prune subtrees whose distance bounds exceed current best. Works for any metric (edit distance, Hamming, Lp norms) — no coordinates needed, only distances. Average O(log n) for doubling metrics; degrades in high intrinsic dimension.

### 5. Cover Trees and Navigating Nets

Cover trees maintain a hierarchy of nested subsets where level i is a "net" — every point in level i is within distance r_i of a level-i+1 point, and r_i shrinks geometrically. Search descends levels greedily then refines — O(log n) for doubling metrics with approximation factor c > 1. Navigating nets are the graph-based equivalent used in some ANN libraries. Both underpin practical approximate nearest-neighbor systems when exact k-d/R-tree search is too slow in moderate dimensions.

### 6. Comparison Table — Spatial Structures

| Structure | Data | Query | Build | Dimensionality | Dynamic? |
|---|---|---|---|---|---|
| k-d tree | points | range, k-NN | O(n log n) | low d best | yes |
| R-tree | rectangles/regions | range, overlap | O(n log n) bulk / incremental | low–mid d | yes (splits) |
| Quadtree | points/regions | range, point-in-region | O(n log n) | 2D/3D | yes |
| Vantage-point | metric points | k-NN | O(n log n) | metric spaces | rebuild mostly |
| Cover tree | metric points | approx k-NN | O(n) expected | doubling metrics | yes |
| LSH ( locality-sensitive hash) | high-d points | approx k-NN | sublinear | high d | static mostly |

## Part VI: Choosing Between the Families

The decision logic mirrors the general data-structure framework:

- **Need version history or functional semantics?** → persistent/immutable structures. Choose path copying for trees, HAMT/persistent vector for maps/vectors. If only the latest version must be writable, MVCC suffices and is cheaper.
- **Pure immutability for thread-safety?** → persistent vectors/maps; updates produce new objects, old references stay valid — ideal for lock-free reads.
- **Geometric queries on points in low dimensions?** → k-d tree for in-memory points; quadtree for uniform/grid-aligned data; R-tree for rectangles or mixed geometries.
- **High-dimensional similarity search?** → LSH, cover trees, or graph-based ANN (HNSW, NSW) — exact spatial trees degrade beyond ~10–20 dimensions.
- **Arbitrary metric (non-Euclidean)?** → vantage-point tree or metric tree; no coordinates needed.

## Part VII: Implementation Considerations

### 1. Immutability and Memory Management

Immutable structures generate garbage on every update — old versions become unreachable and must be collected. In garbage-collected languages (Clojure, Scala) this is natural; in systems languages it requires either a copying GC (Boehm) or arena/pool allocation. The trade-off: immutability buys thread-safety and reasoning at the cost of allocation pressure. For high-update workloads, mutable structures with explicit synchronization may be more memory-efficient.

### 2. Persistence and Concurrency

Persistent structures are inherently thread-safe for reads — multiple threads can hold different versions without locks. Writes still need coordination (or use persistent compare-and-swap at the root). This makes them attractive for lock-free read-heavy workloads: readers never block, writers pay the path-copying cost.

### 3. Spatial Structures and Dimensionality

The curse of dimensionality is the central challenge: as d grows, distance concentrates and pruning becomes ineffective. Rules of thumb:

- d ≤ 3: k-d trees, quadtrees/octrees work well.
- d = 4–10: R-trees, vantage-point trees may work; test on real data.
- d > 10: exact spatial trees degrade; use LSH, graph-based ANN (HNSW, NSW), or PCA to reduce dimensionality first.

For approximate nearest-neighbor (ANN) at scale, graph-based methods (HNSW — hierarchical navigable small world) dominate in practice: build a proximity graph, search greedily with backtracking. Used in Spotify's ANN, Facebook's FAISS, and most vector databases.

### 4. Hybrid Approaches

Real systems often combine structures:

- **k-d tree for points + R-tree for regions** in GIS.
- **Quadtree for uniform data + k-d tree for clustered** in adaptive spatial indexes.
- **Persistent vector for metadata + mutable array for bulk data** in versioned stores.
- **HAMT for sparse maps + sorted array for dense ranges** in hybrid indexes.

## Part VIII: Common Pitfalls

- **Assuming immutability implies cheap updates**: persistent structures make updates O(log n) with allocation overhead — not O(1). For high-frequency mutations, mutable structures with locks may be faster.
- **Using k-d trees in high dimensions**: beyond ~10 dimensions, k-d tree search degrades to near-linear; use LSH or graph-based ANN instead.
- **Ignoring R-tree split quality**: poorly-tuned M (node capacity) and split heuristics cause massive overlap and slow queries — R*-tree reinsertion significantly improves real-world performance.
- **Forgetting persistence is about versions, not immutability**: immutable structures have one "current" version; persistent structures maintain multiple accessible versions. MVCC is partial persistence; Clojure maps are fully persistent.
- **Using quadtrees for clustered data**: point quadtrees degenerate on clustered distributions; PR quadtrees with depth limits or loose quadtrees handle this better.

## Exercises

1. Implement path copying for a BST insert. Count allocations for n inserts and compare total nodes to a mutable BST. Show the shared-subtree property: old versions remain valid.
2. A persistent vector has n = 10⁹ elements. Compute its trie depth at branching factor 32, and the number of nodes allocated per update (path copying). Compare against a mutable array's O(1) update.
3. Build a k-d tree for 2D points and implement range query with pruning. Count node visits for a small query box vs. the total n — verify sublinear behavior.
4. Implement Guttman's quadratic split for an R-tree node overflow. Show the two "seeds" chosen and trace the greedy assignment.
5. Explain why MVCC databases do not need fully persistent indexes: what property of B-tree pages makes partial persistence sufficient?
6. A vantage-point tree stores points under the Hamming metric. Describe how nearest-neighbor search prunes using only distance computations — no coordinates required.

## Further Reading

- Driscoll, Sarnak & Sleator, "Making Data Structures Persistent," JCSS 1989 — the foundational persistence paper.
- Okasaki, *Purely Functional Data Structures* — the standard text on persistent/immutable structures.
- Clojure's PersistentVector and HAMT documentation; Bagwell, "Ideal Hash Trees" (HAMT origin).
- Bentley, "Multidimensional Binary Search Trees Used for Associative Searching" (k-d trees, 1975); Guttman, "R-Trees" (1984); Yianilos, "Data Structures and Algorithms for Nearest Neighbor Search" (vantage-point trees, 1993).
- Samet, *Foundations of Multidimensional and Metric Data Structures* — the comprehensive spatial-structures reference.
