---
id: ds.graph_representations
title: Graph Representations and Disjoint-Set Structures
domain: computer_science
subdomain: data-structures
abstract: Graph storage formats — adjacency lists, adjacency matrices, edge lists, compressed sparse row — their space/time trade-offs for different graph densities and operations, plus the disjoint-set (union-find) data structure with path compression and union by rank.
keywords: [graph-representation, adjacency-list, adjacency-matrix, csr, edge-list, disjoint-set, union-find, path-compression]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Sedgewick; Cormen et al.; Tarjan "Efficiency of a Good But Not Linear Set Union Algorithm"]
evidence_class: mathematically_proven
related: [alg.graph_traversal, ds.hash_tables]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/09_graph_representations_disjoint_set.md
document_type: document
last_reviewed: 2026-11-25
---

# Graph Representations and Disjoint-Set Structures

## Part I: Graph Representations

The choice of graph representation determines which operations are efficient. The trade-off is space vs. access speed, driven by graph density (sparse vs. dense).

### 1. Adjacency List

Store for each vertex a list (array/vector) of its neighbors (and edge weights if weighted).

- **Space**: O(V + E) — optimal for sparse graphs.
- **Operations**: iterate neighbors O(deg(v)); edge existence check O(deg(v)); insert edge O(1) amortized.
- **Best for**: sparse graphs (E ≈ V), traversal algorithms (DFS/BFS iterate all edges in O(V+E)).
- **Implementation**: array of vectors/linked lists; CSR format for cache efficiency.

### 2. Adjacency Matrix

n×n matrix where M[i][j] = weight/presence of edge i→j.

- **Space**: O(V²) — wasteful for sparse graphs.
- **Operations**: edge existence O(1); iterate neighbors O(V) (scan row); insert edge O(1).
- **Best for**: dense graphs (E ≈ V²), when O(1) edge queries dominate (e.g., transitive closure, some DP algorithms).

### 3. Edge List

Simply a list of (u, v, w) triples.

- **Space**: O(E) — minimal.
- **Operations**: iterate all edges O(E); adjacency queries O(E) (scan all) — bad for per-vertex operations.
- **Best for**: algorithms processing all edges uniformly (Kruskal's MST sorts edges), streaming input, memory-constrained.

### 4. Compressed Sparse Row (CSR)

Adjacency list in cache-friendly form: three arrays — `row_ptr` (start index of each vertex's neighbors), `col_idx` (neighbor vertices), `values` (weights). Contiguous memory → excellent cache behavior for iteration. The standard format for sparse matrix/graph computation (SciPy, SuiteSparse).

### 5. Comparison

| Format | Space | Edge query | Neighbor iteration | Best density |
|---|---|---|---|---|
| Adjacency list | O(V+E) | O(deg) | O(deg) | sparse |
| Adjacency matrix | O(V²) | O(1) | O(V) | dense |
| Edge list | O(E) | O(E) | O(E) | streaming |
| CSR | O(V+E) | O(deg) via binary search | O(deg) cache-friendly | sparse compute |

**Rule of thumb**: sparse graphs (E < V²/10 or so) → adjacency list/CSR; dense → matrix; edge list for edge-centric algorithms.

## Part II: Disjoint-Set (Union-Find)

The **disjoint-set** data structure maintains a collection of sets supporting two operations: **union** (merge two sets) and **find** (which set contains element x). It underlies Kruskal's MST, connected components, percolation, and many graph algorithms.

### 1. Naive Implementation — O(n) per op

Each set is a linked list; find scans the list; union appends one list to another. O(n) worst case — too slow.

### 2. Optimizations

- **Union by rank/size**: when merging, attach the smaller tree under the larger root → tree height O(log n).
- **Path compression**: during find, point every node on the search path directly to the root → future finds are O(1) amortized.

### 3. Complexity

With both optimizations, m operations on n elements cost **O(m·α(n))** where α is the inverse Ackermann function — grows so slowly that for all practical n, α(n) ≤ 4. Effectively O(1) per operation — the best possible.

### 4. Implementation

Parent array `parent[i]`; find follows parent pointers to root with path compression; union by rank attaches smaller rank under larger (rank ≈ log of subtree size). Space O(n).

### 5. Applications

- **Kruskal's MST**: each edge union-checks connectivity — O(E α(V)).
- **Connected components**: union all edges, then group by find.
- **Percolation theory**: union open sites, check if top-bottom connected.
- **Image processing**: connected-component labeling.
- **Kruskal's is only efficient because of union-find** — without it, cycle checking would be O(V) per edge.

## Part III: Synthesis

Graph representation is the first design decision for any graph algorithm: adjacency lists for sparse traversal, matrices for dense queries, edge lists for edge-centric processing, CSR for cache-efficient sparse computation. Disjoint-set is the most optimized data structure in common use — its near-constant amortized operations make Kruskal's O(E log E) dominated entirely by sorting, and it appears wherever connectivity must be maintained dynamically.

## Extended Representations: Beyond the Four Basics

### 1. Directed and Weighted Variants

The four formats generalize naturally but with subtleties worth noting.

**Directed graphs** use the same structures but adjacency lists store out-edges only; in-neighbor queries require either a second "reverse adjacency" structure or scanning all lists. Many algorithms (topological sort via Kahn's algorithm, SCC via Kosaraju/Tarjan) need both directions — building `G` and `G^T` doubles memory but is standard practice. For CSR, the transpose can be computed in O(V+E) with a counting-sort pass, which is how SuiteSparse and scipy.sparse produce `csr_matrix.T` efficiently.

**Weighted graphs** attach a weight array parallel to the neighbor array. In CSR this is the third array (`values`); in adjacency lists it is a parallel vector or a vector of `(neighbor, weight)` pairs. A subtle performance point: storing weights separately from neighbors (struct-of-arrays) keeps neighbor iteration cache-dense when weights are not needed (e.g., BFS ignoring weights), whereas interleaved `(neighbor, weight)` pairs waste bandwidth on weighted-agnostic traversals.

**Multigraphs and self-loops**: adjacency lists naturally support parallel edges (just append twice) and self-loops (neighbor == self). Adjacency matrices need either a count matrix (space O(V²) integers) or an edge-list-per-cell hybrid. Most libraries (NetworkX, igraph) use adjacency dictionaries/lists and handle multiplicity explicitly.

### 2. Implicit and Compact Representations

Not all graphs are stored explicitly.

- **Grid graphs**: an n×m grid graph needs no storage at all — neighbors of (i,j) are computed arithmetically. Algorithms exploit this for O(1) neighbor access with O(1) extra memory.
- **Bounded-degree expanders / Ramanujan graphs**: explicit constructions exist where the graph is described by a small rule rather than an edge list.
- **Succinct graph representations**: a planar graph on n vertices can be represented in ~4n bits plus o(n) using an orderly spanning tree encoding; general graphs admit representations approaching the information-theoretic minimum of log₂(binomial(n², E)) bits. These enable graph algorithms on graphs too large to store explicitly, at the cost of slower neighbor queries.
- **Line graphs, complements, bipartite double covers**: derived graphs often have implicit representations — the line graph L(G) has vertices = edges of G and can be traversed without materialization.

### 3. Bipartite and Hypergraph Representations

**Bipartite graphs** (U, V, E with E ⊆ U×V) use the same formats but algorithms often maintain separate adjacency for each side. A common trick: store the smaller side's adjacency explicitly and answer cross-side queries via a hash set on the other side.

**Hypergraphs** (edges contain arbitrary subsets of vertices) cannot use adjacency lists directly. Options: incidence lists (vertex → incident hyperedges, plus hyperedge → members), bipartite incidence-graph representation (hypergraph as bipartite graph between vertices and edges — this is the standard reduction used in hypergraph partitioning tools like hMetis), and compressed representations for regular hypergraphs. The bipartite reduction is powerful because it lets standard graph algorithms handle hypergraphs, at the cost of roughly doubling the vertex count.

### 4. Dynamic and Streaming Representations

When edges arrive and depart over time:

- **Dynamic adjacency lists** with hash-set neighbors support O(1) edge insert/delete and O(deg) iteration; space remains O(V+E).
- **Dynamic graph adjacency via adjacency matrices** trade O(V) update cost for O(1) edge existence.
- **Streaming graphs** where edges arrive once: edge-list accumulation, then a one-shot conversion to CSR (count degrees, prefix-sum, fill) — the standard "two-pass" build used by the GAP Benchmark Suite and graph500 loaders.

The two-pass CSR build is worth spelling out because it appears everywhere:

```
Pass 1: for each edge (u,v): deg[u] += 1
Prefix-sum: row_ptr[i] = sum of deg[<i]
Pass 2: for each edge (u,v): col_idx[row_ptr[u]++] = v
        (restore row_ptr by shifting right afterward)
```

This runs in O(V+E) time, uses only integer arrays, and produces the most cache-friendly sparse format.

## Disjoint-Set: A Closer Look

### 1. Formal Specification

The disjoint-set (union-find) maintains a partition of {1,…,n} into disjoint subsets. Formally it supports:

- **MakeSet(x)**: create singleton {x}. O(1).
- **Find(x)**: return the canonical representative (root) of the set containing x.
- **Union(x, y)**: merge the sets containing x and y; return whether they were already connected.

Correctness requires that Find(x) = Find(y) iff x and y are in the same set. The representative need not be a specific element — any consistent root works, which is what makes path compression safe.

### 2. Why Union by Rank Works

Define rank(x) as an upper bound on the height of the tree rooted at x. Union by rank attaches the root of smaller rank under the root of larger rank (ties: increment rank of the new root). The invariant: a node of rank r has a subtree of size at least 2^r. Proof sketch by induction — a node gains rank only when merged with an equal-rank tree, at which point its subtree at least doubles. Since subtree size ≤ n, rank ≤ log₂ n, and every root-to-leaf path has length O(log n). This gives O(log n) worst-case per operation **without** path compression.

Union by **size** is the practical variant: store subtree size instead of rank, attach smaller under larger. Same asymptotic bound, and size is trivially maintained. Empirically union-by-size slightly outperforms union-by-rank on many workloads; union-by-rank can be marginally better when subtree sizes are skewed.

### 3. Why Path Compression Works — and the Amortized Analysis

Path compression alone gives no worst-case improvement: a single Find can still be O(log n), and adversarial sequences can force repeated deep traversals. The magic is **amortized** over the whole sequence.

Tarjan's analysis (later simplified by Tarjan and van Leeuwen, and by Seiferas–Tarjan) uses the **potential method** or **rank-based accounting**: assign each node a "rank" (related to log of subtree size); a Find of cost s is charged against nodes whose rank increases or whose parent pointer jumps to a higher-ranked ancestor. One shows each Find of cost s ≥ 2 can be charged to at least s/2 "rank increases" or pointer jumps, and each node's rank can increase only O(log n) times... the clean modern statement: the amortized cost is O(α(m,n)), where α is the inverse Ackermann function defined by α(m,n) = min { z ≥ 1 : A(z, z) ≥ log₂ m / log₂ n }-style iterated-logarithm growth. For all practical purposes α(m,n) ≤ 4 for m,n below astronomical bounds (the first value of n where α exceeds 4 exceeds the number of atoms in the observable universe by an enormous margin — the standard claim, attributed to the growth rate of Ackermann's function).

A more accessible intuition: path compression makes trees "bushy and flat" over time. After a node is found once, its parent points near the root; subsequent finds are short. The amortized bound captures that expensive finds pay for making future finds cheap.

### 4. Implementation Sketch

```
parent[1..n], size[1..n]   // or rank[]

find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]   // path halving
        x = parent[x]
    return x

union(x, y):
    rx, ry = find(x), find(y)
    if rx == ry: return false
    if size[rx] < size[ry]: swap(rx, ry)
    parent[ry] = rx
    size[rx] += size[ry]
    return true
```

Two implementation details matter in practice:

- **Path halving** (as above) versus **full path compression** (two-pass: find root, then walk again setting every node's parent to root). Path halving does ~half the pointer writes and performs nearly identically; full compression gives slightly better subsequent find times. Both are O(α) amortized.
- **Recursion vs. iteration**: recursive find is cleaner but risks stack overflow for n ~ 10⁷+ on deep trees (rare after compression, but possible on adversarial inputs). Iterative is standard in performance code.

### 5. Variants and Extensions

- **Union-find with deletion**: generally unsupported — deleting an element breaks the tree invariant. Workarounds exist (rebuild periodically, or use top trees / ET-trees for fully dynamic connectivity) at higher cost.
- **Weighted union-find** (a.k.a. union-find with potentials/parity): each set maintains a weight per element relative to the root (e.g., distance mod 2 for bipartiteness checking, or weighted graph potentials). Union merges with weight adjustment; Find returns weight to root. Used for checking bipartiteness online, weighted union-find in some constraint solvers, and "weighted union-find" in competitive programming.
- **Offline connectivity**: when all union/find operations are known in advance (e.g., Kruskal's with all edges available), divide-and-conquer or segment-tree-over-time techniques answer connectivity queries offline — this is how dynamic connectivity is handled in some settings (the Holm–de Lichtenberg–Thorup data structure achieves O(log² n) amortized fully-dynamic connectivity, a deep result beyond union-find's static-union power).
- **Disjoint-set for equality constraints**: union-find is the canonical structure for "merge groups with constraints" problems — e.g., union students by shared classes, union accounts by shared transactions.

### 6. Worked Example: Kruskal's Algorithm Trace

Consider graph with vertices {A,B,C,D,E} and weighted edges: (A,B,1), (C,D,2), (A,C,3), (B,C,4), (C,E,5), (B,D,6).

Sorted edges: (A,B,1), (C,D,2), (A,C,3), (B,C,4), (C,E,5), (B,D,6).

- Take (A,B,1): find(A)=A, find(B)=B, different → union. Sets: {A,B}, {C}, {D}, {E}. Tree edges: 1.
- Take (C,D,2): different → union. Sets: {A,B}, {C,D}, {E}. Tree edges: 2.
- Take (A,C,3): find(A)=root{AB}, find(C)=root{CD}, different → union all four. Sets: {A,B,C,D}, {E}. Tree edges: 3.
- Take (B,C,4): find(B) = find(C) (same root now) → skip (cycle).
- Take (C,E,5): different → union. MST complete: {A,B,C,D,E} with edges (A,B), (C,D), (A,C), (C,E). Total weight = 1+2+3+5 = 11.
- (B,D,6) never examined (or skipped as cycle).

Each union/find is O(α) amortized; sorting dominates at O(E log E).

## Part IV: Choosing and Combining Representations

In practice, graphs in real systems are often stored **hybrid**: CSR for the bulk structure plus a hash set for O(1) edge-existence queries, or adjacency lists for mutation plus a rebuilt CSR for compute phases. The conversion cost between formats (edge list → CSR is O(V+E); adjacency list → matrix is O(V²) time but trivial) should be factored into pipeline design.

A useful mental model: **edge-list for ingestion, CSR for compute, adjacency list for mutation, matrix for dense queries**. Disjoint-set sits orthogonally — it answers connectivity questions on top of any representation and is the default choice whenever sets must be merged and queried.

## Space Accounting in Detail

For a graph with V vertices and E undirected edges (stored once, both directions implied or duplicated depending on convention), a careful byte count:

- **Edge list**: 8 bytes per edge for two 32-bit endpoints (plus 4–8 for weight) → 8E–12E bytes, nothing for vertices beyond implicit indexing.
- **Adjacency list (vector-of-vectors)**: per-edge 8–12 bytes as above, plus per-vertex vector overhead (24 bytes for a C++ `std::vector`, or 16 bytes for two pointers in a hand-rolled CSR-like list), plus per-edge capacity slack (vectors typically over-allocate ~1.5–2×). Real-world overhead often reaches 2–3× the theoretical O(V+E).
- **CSR**: exactly 4E bytes for `col_idx` (32-bit neighbors) + 4(V+1) for `row_ptr` + optional 4–8E for weights → ~8E + 4V bytes for unweighted directed representation, no slack, fully cache-friendly. This is why CSR dominates large-scale graph processing (GraphBLAS, GAP, gunrock).
- **Adjacency matrix**: V² entries; at 1 bit per entry (bitmap) that's V²/8 bytes — for V = 10⁶ that's 125 GB, infeasible; for V = 10⁴ it's 12.5 MB, trivial. The crossover where matrix beats list depends on density: matrix wins when E > ~V²/16 (accounting for the 8× space ratio between a bit-matrix and a 32-bit list entry).

This accounting explains a common pattern in databases and graph engines: store the edge list or CSR for analytics, maintain a separate hash-indexed edge table for transactional inserts/deletes, and periodically rebuild the analytical structure — mirroring the LSM-tree philosophy applied to graphs.

## Exercises

1. Prove that union by rank without path compression gives O(log n) worst-case find. Then show a sequence where union by rank alone still produces a tree of height Θ(log n).
2. Implement find with full path compression (two-pass). Compare pointer-write counts against path halving on random union-find workloads of n = 10⁶, m = 10⁷.
3. A graph has V = 10⁶ vertices and E = 5×10⁶ edges. Compute the memory footprint of adjacency list (32-bit neighbor + 32-bit weight per edge, plus per-vertex overhead), CSR, and adjacency matrix. Which is feasible in 16 GB?
4. Design a representation for a graph that supports edge insertion in O(1), neighbor iteration in O(deg), and edge deletion in O(deg) — argue why O(1) deletion is impossible for adjacency lists and what compromise is standard.
5. Weighted union-find: maintain for each element x a value d(x) = weight(x) − weight(root). Show how union(x, y, w) (asserting weight(x) − weight(y) = w) updates potentials, and how find returns the correct potential. Detect contradictions (inconsistent constraints) — this is the "weighted union-find" used in parity/bipartiteness problems.

## Concluding Remarks on the Pair

Graph representations and disjoint-set structures illustrate two recurring themes in data-structure design. First, the **representation determines the algorithm**: choosing CSR vs. adjacency list vs. matrix is choosing which operations are cheap, and good system design picks the format matching the dominant operation mix rather than the theoretically nicest one. Second, disjoint-set shows how **amortized analysis plus a small invariant** (rank/size bounds tree height; path compression exploits future finds) can make a structure effectively constant-time — a reminder that worst-case bounds are not the only useful guarantees, and that "expected" or "amortized" performance is often what engineering actually needs.

## Further Reading

- Tarjan, "Efficiency of a Good But Not Linear Set Union Algorithm," JACM 1975 — the original near-constant analysis.
- Tarjan & van Leeuwen, "Worst-case analysis of set union algorithms," JACM 1987 — the tight O(m α(m,n)) bound including the variant without union by rank.
- Sedgewick & Wayne, *Algorithms* (4th ed.), chapters on graphs and union-find — the standard undergraduate treatment.
- Bader et al., "Brief Announcement: On the Back of an Envelope…" and the GAP Benchmark Suite for CSR build and graph representation practice.
- Aho, Hopcroft & Ullman / Cormen et al., *Introduction to Algorithms* — disjoint-set as the canonical example of amortized analysis.
- Boldi & Vigna, "The WebGraph Framework I: Compression Techniques" — compact graph representations at web scale.
