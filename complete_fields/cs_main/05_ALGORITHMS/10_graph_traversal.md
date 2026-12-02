---
id: alg.graph_traversal
title: Graph Traversal Algorithms
domain: computer_science
subdomain: algorithms
abstract: Depth-first and breadth-first search and their algorithmic consequences — spanning trees, connected components, topological sorting, cycle detection, bipartiteness, and the classification of directed graphs via DFS finishing times.
keywords: [dfs, bfs, graph-traversal, spanning-tree, topological-sort, connected-components, cycle-detection]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Cormen et al. ch. 22-24; Sedgewick]
evidence_class: mathematically_proven
related: [alg.shortest_paths, alg.mst_flow_matching, alg.graph_representations]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/10_graph_traversal.md
document_type: document
last_reviewed: 2026-11-25
---

# Graph Traversal Algorithms

Graph traversal — visiting every reachable vertex systematically — is the foundation of nearly all graph algorithms. DFS and BFS differ in visit order, which determines which problems they solve efficiently: DFS underlies cycle detection, topological sorting, and articulation points; BFS underlies shortest paths in unweighted graphs, connected components, and level-by-level exploration.

## 1. Depth-First Search (DFS) — O(V+E)

DFS explores as deep as possible before backtracking, using an explicit stack (or recursion). Each vertex is colored white (unvisited) → gray (on stack) → black (finished).

### 1.1 Properties

- **Discovery/finish times**: d[v] when first reached, f[v] when finished. For any two vertices, their intervals [d,f] are either nested (ancestor/descendant) or disjoint.
- **DFS forest**: the tree edges form a forest; in undirected graphs every non-tree edge connects an ancestor to a descendant (no cross edges).
- **Space**: O(V) for colors/parent stack; recursion depth can be O(V) — a stack-overflow risk on deep graphs; iterative implementations are safer.

### 1.2 Algorithmic Consequences

- **Cycle detection (directed)**: a back edge (edge to a gray vertex) exists iff the graph has a cycle. O(V+E).
- **Cycle detection (undirected)**: a non-tree edge to a gray vertex indicates a cycle; parent edge excluded.
- **Topological sort (DAGs)**: sort vertices by decreasing finish time. Proof: for every edge u→v, f[u] > f[v] (v finishes before u), so decreasing-f order respects all edges. Detects cycles: if topological sort fails, a back edge exists.
- **Connected components / SCCs**: run DFS; each tree in the forest is a component. For **strongly connected components** in directed graphs, run DFS on G, then DFS on Gᵀ in decreasing finish-time order — each tree is an SCC (Kosaraju's algorithm, O(V+E)). Tarjan's single-pass algorithm also computes SCCs in O(V+E) using low-link values.
- **Articulation points and bridges**: low-link analysis during DFS identifies vertices/edges whose removal disconnects the graph — O(V+E).
- **Biconnectivity, planarity testing** (Hopcroft–Tarjan), **2-coloring**: all linear DFS applications.

## 2. Breadth-First Search (BFS) — O(V+E)

BFS explores level by level using a queue: visit a vertex, enqueue all unvisited neighbors, dequeue in FIFO order. Produces a BFS tree where each vertex's depth equals its shortest-path distance (in unweighted edges) from the source.

### 2.1 Properties and Applications

- **Shortest paths in unweighted graphs**: distance = number of edges; BFS tree gives the paths. Optimal because BFS explores all vertices at distance d before any at d+1.
- **Connected components**: repeated BFS from unvisited vertices.
- **Bipartiteness**: 2-color vertices by BFS level parity; a conflict (edge within same level) proves non-bipartite. O(V+E) — much simpler than reduction to 2-SAT.
- **Minimum edge count to target**: BFS naturally finds the nearest target.
- **Social-network distance, web crawling, garbage collection** (Cheney's algorithm): BFS-order applications.

### 2.2 Limitations

BFS requires a queue of size O(V) — can be large. It does not work for weighted graphs (Dijkstra generalizes it). On huge graphs, BFS frontier can exceed memory; external-memory BFS variants process level-by-level with disk I/O.

## 3. DFS vs. BFS: Choosing

| Property | DFS | BFS |
|---|---|---|
| Order | Deep first | Level order |
| Memory | O(depth) — smaller for deep graphs | O(width) — can be O(V) |
| Shortest path (unweighted) | No | Yes |
| Topological sort | Yes | No |
| Cycle detection | Yes (directed) | Undirected only (limited) |
| SCC, articulation | Yes | No |
| Natural for | Recursive structure, path enumeration | Level-order, nearest neighbor |

DFS is preferred when memory is tight or the problem involves ancestry/finish-time structure; BFS when shortest paths or level-order matter.

## 4. Advanced Traversals

- **Iterative deepening DFS (IDDFS)**: DFS with depth limit increased each iteration — O(b^d) time but O(d) space; used in game-tree search where BFS memory is prohibitive.
- **Bidirectional BFS**: search forward from source and backward from target simultaneously — O(b^(d/2)) instead of O(b^d) for unweighted shortest path.
- **A\***: BFS guided by a heuristic — optimal if heuristic is admissible (never overestimates); see search treatises.
- **Eulerian tours**: Hierholzer's algorithm uses DFS to find circuits using every edge exactly once — O(E). An Eulerian circuit exists iff all vertices have even degree and the graph is connected (necessary and sufficient).

## 5. Implementation Notes

- **Adjacency representation**: for sparse graphs use adjacency lists (O(V+E) space); adjacency matrix only for dense graphs or O(1) edge queries.
- **Recursion vs. iteration**: DFS recursion is clean but risks stack overflow on graphs with depth ~V; iterative with explicit stack is safer in production.
- **Early termination**: BFS can stop when target found; DFS applications often require full traversal.
- **Parallel BFS**: frontier-based parallel BFS achieves good speedup on many-core systems; direction-optimizing BFS (push vs. pull) improves cache behavior.

## 6. Synthesis

DFS and BFS are the two atomic graph traversals from which most graph algorithms are built. Their O(V+E) linearity makes them the cheapest possible graph scans; their different orderings unlock different structural theorems — finish-time intervals and low-link values for DFS, level structure and shortest paths for BFS. Mastery of both, including their iterative forms and parallel variants, is prerequisite for every advanced graph algorithm in this corpus.

## 7. Formal DFS — Pseudocode and Invariants

```
function DFS(G):
    for each v in V: color[v] = WHITE; parent[v] = NIL; time = 0
    for each v in V:
        if color[v] == WHITE: DFS-VISIT(v)

function DFS-VISIT(u):
    time += 1; d[u] = time; color[u] = GRAY
    for each v in Adj[u]:
        if color[v] == WHITE:
            parent[v] = u; tree-edge u→v
            DFS-VISIT(v)
        elif color[v] == GRAY:
            back-edge u→v          // in undirected graphs, to ancestor
        else:                       // color[v] == BLACK
            forward/cross-edge u→v
    time += 1; f[u] = time; color[u] = BLACK
```

**Theorem (running time).** DFS runs in `Θ(V + E)` on an adjacency-list representation. *Proof.* The initialization loop costs `O(V)`. Across all calls to `DFS-VISIT`, the adjacency list of each vertex is scanned exactly once, costing `Σ deg(v) = 2E` directed edge examinations (each undirected edge appears in two lists) or `E` for directed graphs. Vertex colors are set and finish times stamped once each — `O(V)` total. ∎ The adjacency-matrix representation would cost `O(V²)` because scanning a row means probing every possible neighbor.

**Theorem (interval nesting).** For any two vertices `u, v`, exactly one holds: (a) `[d(u), f(u)]` and `[d(v), f(v)]` are disjoint; (b) `u` is an ancestor of `v` and `d(u) < d(v) < f(v) < f(u)`; (c) `v` is an ancestor of `u`. *Proof sketch.* DFS is a single continuous process: when `u` is first discovered, the search cannot reach `v` without passing through `u`'s subtree (the recursion stack). If `v` is discovered during `u`'s subtree exploration, `v` finishes before `u` does (the stack unwinds in LIFO order), giving strict nesting. If `v` was already finished when `u` is discovered, or is discovered only after `u` finishes, the intervals are disjoint. ∎ This "parenthesis structure" is what makes DFS intervals useful for ancestry queries, lowest-common-ancestor preprocessing, and offline dynamic connectivity.

## 8. Edge Classification in Directed DFS

Every directed edge falls into exactly one class, determined by the colors of its endpoints at the moment of examination:

| Edge type | Endpoint colors | Meaning |
|---|---|---|
| Tree edge | white → gray | discovers new vertex |
| Back edge | gray → gray (ancestor) | indicates a cycle through `u` |
| Forward edge | gray → black (descendant) | shortcut to already-finished descendant |
| Cross edge | gray → black (unrelated) | connects different subtrees |

**Theorem.** A directed graph is acyclic iff DFS produces no back edges. *Proof.* A back edge `u→v` with `v` gray means `v` is an ancestor of `u`, so the tree path `v ⇝ u` plus edge `u→v` forms a directed cycle. Conversely, any directed cycle's earliest-discovered vertex must have a back edge closing the cycle (follow the cycle from the vertex discovered last; its predecessor on the cycle is still gray). ∎

## 9. Kosaraju's and Tarjan's SCC Algorithms — Detail

### 9.1 Kosaraju (two-pass DFS)

```
function SCC-Kosaraju(G):
    run DFS on G; record vertices in decreasing finish time → list L
    compute G^T (transpose: reverse all edges)
    for each v in L (in that order):
        if v unvisited: DFS on G^T from v → one SCC
```

**Correctness intuition.** Let `C` be the source SCC of the condensation DAG — no edges enter it from other components. The vertex in `C` with maximum finish time finishes *after* every vertex outside `C`? More precisely: the first vertex of `L` belongs to a source component of `G`, which becomes a sink when edges are reversed, so the `G^T`-DFS from it cannot leave that component — it collects exactly one SCC. Removing it and repeating peels off components one at a time. `O(V+E)` because both DFS passes are linear and `G^T` construction is `O(V+E)`.

### 9.2 Tarjan (single pass, low-link values)

Tarjan maintains `low[v]` = the smallest discovery time reachable from `v`'s subtree using at most one back edge. When `low[v] == d[v]`, `v` is the root of an SCC; pop the stack down to `v`. The algorithm is a single DFS with an explicit stack of "open" vertices — more complex than Kosaraju but avoids building `G^T` and uses less memory.

**Worked example.** Graph: `1→2, 2→3, 3→1` (cycle A), `3→4, 4→5, 5→4` (cycle B), `5→6` (sink). Kosaraju pass 1 on `G` yields finish order (one valid order): `6, 5, 4, 3, 2, 1` → `L = [1, 2, 3, 4, 5, 6]` reversed appropriately. Pass 2 on `G^T` starting from `1` collects `{1,2,3}`; next unvisited in `L` is `4` → `{4,5}`; then `{6}`. Three SCCs, matching intuition.

## 10. BFS Formalism and Proof of Correctness

```
function BFS(G, s):
    for each v: color[v] = WHITE; d[v] = ∞; π[v] = NIL
    color[s] = GRAY; d[s] = 0; Q = enqueue(s)
    while Q not empty:
        u = dequeue(Q)
        for each v in Adj[u]:
            if color[v] == WHITE:
                color[v] = GRAY; d[v] = d[u] + 1; π[v] = u; enqueue(v)
        color[u] = BLACK
```

**Theorem.** When BFS terminates, `d[v]` equals the length (edge count) of a shortest `s→v` path for every reachable `v`, and `π` defines a BFS tree.

*Proof.* Induction on `d`. Base: `d[s] = 0` is trivially shortest. Inductive step: suppose all vertices with `d = k` have correct distances when dequeued. BFS processes the queue FIFO, so all distance-`k` vertices are dequeued before any distance-`k+1` vertex is enqueued (enqueued only by a distance-`k` parent). When the first distance-`k+1` vertex `v` is discovered via edge `u→v` with `d[u] = k`, `d[v]` is set to `k+1`. Any `s→v` path must enter `v` through some neighbor `w`; `w` was discovered no later than `v`, so `d[w] ≤ k` — but `d[w]` cannot be `< k` on the discovery path that first reaches `v`... More directly: a path of length `k` to `v` would require `v` discovered at level `k`, but `v` was white until level `k+1`, contradiction. Hence `k+1` is shortest. ∎

The FIFO order is essential: it guarantees level-`k` vertices are all processed before level-`k+1` vertices are *dequeued*, so no vertex is labeled with a distance larger than its true shortest distance. A stack (DFS order) or arbitrary order breaks this invariant — which is exactly why DFS cannot compute unweighted shortest paths.

## 11. Iterative Deepening and Memory-Bounded Search

When the frontier is too large for memory (huge graphs, web-scale BFS), **frontier-based** methods process one level at a time from disk: store the current frontier compactly, generate the next frontier, deduplicate via external sort/hash. I/O cost is `O((V+E)/M)` passes where `M` is memory size — the standard external-memory BFS bound.

**Iterative deepening DFS** trades time for space: run DFS with depth limit `d = 1, 2, 4, 8, ...` until the target is found. Time is `O(b^d)` — same asymptotic as plain DFS's worst case for finding a depth-`d` target in a `b`-ary tree — but space is `O(d)` instead of `O(b^d)` frontier. The repeated work is bounded because the last iteration dominates: `b^d + b^{d-1} + ... < 2b^d`. IDDFS is the standard memory-bounded tree search in game AI and is also the basis of **depth-bounded discrepancy search** and **beam-stack search** variants.

## 12. Exercises

**E1.** Prove that in an undirected graph, DFS produces no cross edges — every non-tree edge connects a vertex to an ancestor or descendant. (Hint: when edge `{u,v}` is examined with `v` already black, argue `v` must be an ancestor of `u` using the interval-nesting theorem.)

**E2.** Trace DFS on the directed graph `a→b, b→c, a→c, c→d, d→b` and classify every edge as tree/back/forward/cross. Identify the SCCs via finish times without running Kosaraju.

**E3.** Implement Tarjan's algorithm; verify `low[v]` updates correctly on the graph from §9.2's example. Explain why `low[v]` uses `min(d[w])` over back edges to vertices *on the stack* only — what breaks if you take `min` over all black neighbors?

**E4.** Show BFS computes shortest paths in an unweighted graph but construct a weighted graph where BFS's level order gives a wrong "shortest" path, then show Dijkstra fixes it. What property of edge weights does BFS implicitly assume?

**E5.** An Eulerian *path* (not circuit) exists iff exactly two vertices have odd degree and the graph is connected — prove necessity and sketch Hierholzer's modification for this case.

**E6.** Prove IDDFS's time bound `O(b^d)` rigorously: sum the work over all depth-limited iterations and show the geometric series is dominated by the final iteration.

**E7.** Design an `O(V+E)` algorithm to test whether a directed graph is a DAG using only DFS (no topological sort): detect a back edge during traversal. Prove correctness via the cycle/back-edge theorem.

## 13. Further Reading

- Cormen, Leiserson, Rivest & Stein — *Introduction to Algorithms*, chapters 22 (elementary graph algorithms: BFS/DFS), 23 (minimum spanning trees), 24 (single-source shortest paths). The definitive treatment of DFS finishing times, edge classification, and topological sort.
- Sedgewick & Wayne — *Algorithms*, 4th ed., Part II chapters on depth-first and breadth-first search; excellent for implementation-level detail and the union-find connection.
- Tarjan — *Depth-First Search and Linear Graph Algorithms* (SIAM J. Comput., 1972): the original articulation-point, biconnectivity, and SCC algorithms.
- Hopcroft & Tarjan — *Dividing a Graph into Triconnected Components* and related papers: advanced DFS applications (planarity, triconnectivity).
- Even — *Graph Algorithms*: rigorous proofs for SCC, topological ordering, and Eulerian algorithms.
- Ullman — *Computational Aspects of VC*: historical context on graph algorithms and early NP-completeness results built on traversal primitives.

## 14. Distributed and Parallel Traversal

On graphs too large for one machine, traversal becomes a communication problem:

- **Distributed BFS**: each vertex is a processor; the frontier propagates by message passing. Each edge is examined twice (once per direction) and each vertex forwards its level — `O(D)` rounds where `D` is the diameter, `O(V+E)` total messages. In the CONGEST model (one message per edge per round) this is optimal up to constants for BFS.
- **Parallel BFS**: on shared-memory multicore, frontier vertices distribute across threads; atomic visited-marks prevent duplicate enqueues. Direction-optimizing BFS (Beamer et al.) switches between *push* (iterate frontier, scatter neighbors) and *pull* (iterate unvisited neighbors, gather visited frontier) modes based on edge-cut estimates — often 2–3× faster on scale-free graphs where the frontier is huge but the unvisited set is small.
- **External-memory traversal**: when `V+E` exceeds RAM, semi-external BFS keeps visited marks and the frontier on disk; I/O cost `O((V+E)/M)` block transfers with `M`-sized memory. Theoretical optimal bounds follow from the I/O model (Aggarwal–Vitter).

## 15. Common Pitfalls and Edge Cases

- **Recursion depth**: DFS on a path graph of `10^6` vertices overflows a default call stack. Always prefer iterative DFS with an explicit stack in production, or raise the limit deliberately.
- **Undirected parent edge**: in undirected DFS, when examining edge `{u, parent(u)}`, the parent is gray — naively flagging it as a back edge reports a false cycle. Skip the edge to `parent[v]` explicitly (or track edge IDs, since multigraphs can have parallel edges to the parent that *are* genuine 2-cycles).
- **Disconnected graphs**: both DFS and BFS must be wrapped in an outer loop over all vertices — a single call from one source visits only its connected component. Forgetting this silently drops components.
- **Self-loops and parallel edges**: a self-loop is always a cycle; parallel edges in undirected graphs create 2-cycles that naive color-based detection may misclassify. Represent carefully or preprocess.
- **Directed vs undirected confusion**: topological sort and SCC algorithms require the *directed* interpretation; running them on an undirected graph's symmetric adjacency yields meaningless results.
- **Stale visited marks in parallel**: without atomic test-and-set on `visited[v]`, two threads can enqueue the same vertex — usually harmless for correctness but wastes work and can blow up the frontier.

## 16. Choosing Between Traversal Strategies — Extended Decision Table

| Need | Best tool | Why |
|---|---|---|
| Unweighted shortest path | BFS | FIFO guarantees level order = distance order |
| Weighted shortest path (≥0) | Dijkstra | Extract-min generalizes BFS to weights |
| Cycle / DAG test | DFS | Back-edge characterization is `O(V+E)` and exact |
| Topological order | DFS finish times | `f[u] > f[v]` for every edge `u→v` |
| SCCs | Kosaraju / Tarjan | Both `O(V+E)`; Tarjan saves the transpose pass |
| Components | Either | Repeated DFS or BFS from unvisited vertices |
| Near-target in huge graph | Bidirectional BFS / IDA* | Frontier grows as `b^{d/2}` or `O(d)` space |
| Eulerian circuit/path | Hierholzer (DFS-based) | Greedy edge-splicing after DFS ordering |
| Level-order serialization | BFS | Natural queue order = BFS layering |
