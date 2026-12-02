---
id: alg.mst_flow_matching
title: Minimum Spanning Trees, Maximum Flow, and Matching
domain: computer_science
subdomain: algorithms
abstract: Three cornerstone graph optimization algorithms — Kruskal's and Prim's MST algorithms with the cut property, Ford–Fulkerson and Edmonds–Karp max-flow with the max-flow min-cut theorem, and bipartite matching via augmenting paths and Hopcroft–Karp.
keywords: [minimum-spanning-tree, kruskal, prim, max-flow, ford-fulkerson, edmonds-karp, bipartite-matching, hopcroft-karp, min-cut]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Cormen et al. ch. 23, 26; Ahuja, Magnanti & Orlin; Schrijver, Combinatorial Optimization]
evidence_class: mathematically_proven
related: [alg.graph_traversal, alg.shortest_paths, alg.greedy_dp]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/12_mst_flow_matching.md
document_type: document
last_reviewed: 2026-11-25
---

# Minimum Spanning Trees, Maximum Flow, and Matching

These three problems — connecting all vertices cheaply (MST), pushing maximum flow through a network (max-flow), and pairing vertices optimally (matching) — are the foundational problems of combinatorial optimization. Each has a greedy or augmenting-path algorithm with a clean optimality proof, and each generalizes to a rich theory (matroids, flows, matching polytope).


## Part I: Minimum Spanning Trees

### 1. Problem and Properties

Given a connected weighted undirected graph G=(V,E), find a spanning tree (connected, acyclic, |V|−1 edges) minimizing total weight. Key properties:

- **Cut property**: for any cut (S, V∖S), the minimum-weight crossing edge belongs to some MST. This is what makes greedy algorithms correct.
- **Cycle property**: the maximum-weight edge on any cycle is excluded from some MST.
- MST is unique iff all edge weights are distinct.

### 2. Kruskal's Algorithm — O(E log E)

Sort edges by weight ascending; add each edge if it doesn't form a cycle (checked via disjoint-set union-find). Greedy: processes edges in increasing weight; the cut property guarantees each accepted edge is safe.

- **Correctness**: exchange argument — when Kruskal considers edge e, all lighter edges have been processed; if e were excluded from some MST T, adding e creates a cycle whose heaviest edge f is heavier than e; swapping f for e yields a lighter spanning tree, contradiction.
- **Time**: O(E log E) dominated by sorting; O(E α(V)) with efficient union-find if edges pre-sorted. Space O(V+E).
- **Parallel/distributed**: Borůvka's variant (each component picks its min outgoing edge per round) is O(log V) rounds — the basis of distributed MST.

### 3. Prim's Algorithm — O(E log V) with heap, O(V²) with array

Grow a tree from a start vertex: maintain a priority queue of edges crossing the tree boundary; repeatedly add the minimum-weight crossing edge. Correctness follows from the cut property applied to the cut (tree, rest).

- **Advantage over Kruskal**: no sorting needed; efficient on dense graphs with array implementation O(V²); naturally sequential.
- **Space**: O(V) for keys + heap.

### 4. Specialized MST Algorithms

For dense graphs or special weight structures: Fredman–Tarjan O(E β(m,n)) (Fibonacci heaps), Pettie–Ramachandran O(m α(m,n)) — the best known comparison-based bound. For Euclidean graphs, Delaunay triangulation reduces candidate edges to O(n) enabling O(n log n) MST.

## Part II: Maximum Flow

### 5. Problem Formulation

Given a directed graph with source s, sink t, and edge capacities c(u,v) ≥ 0, find the maximum flow from s to t respecting capacity constraints and flow conservation at intermediate vertices. Formally: maximize Σ f(s,v) − Σ f(v,s) subject to 0 ≤ f(u,v) ≤ c(u,v) and conservation.

### 6. Ford–Fulkerson — O(VE²) naive, O(VE·U) general

While an augmenting path exists in the residual network G_f (edges with residual capacity c_f(u,v) = c(u,v) − f(u,v) > 0, plus reverse edges for cancellation), augment flow along it by the bottleneck capacity.

- **Residual network**: forward edges carry remaining capacity; backward edges (capacity = current flow) allow "undoing" flow — essential for correctness.
- **Correctness**: when no augmenting path exists, the reachable set S from s in G_f defines a cut whose capacity equals the current flow — proving optimality by the max-flow min-cut theorem.
- **Termination**: with irrational capacities, Ford–Fulkerson may not terminate; with integer capacities, each augmentation adds ≥1 unit → O(VE·U) where U is max flow value. With capacity-scaling or Edmonds–Karp (BFS shortest augmenting paths), O(VE²) regardless of capacities.

### 7. Edmonds–Karp — O(VE²)

Ford–Fulkerson with BFS shortest augmenting paths. Each augmentation saturates at least one edge; the distance labels increase monotonically → O(VE) augmentations × O(E) BFS = O(VE²). Simple and robust; in practice Dinic's algorithm (O(V²E) but much faster constants via blocking flows) or push-relabel (O(V³), often fastest in practice) are preferred.

### 8. Applications of Max-Flow

Max-flow is a universal reduction target:

- **Bipartite matching**: source→left (cap 1), edges left→right (cap 1), right→sink (cap 1); max flow = max matching.
- **Edge-disjoint paths**: unit capacities; max flow = max number of edge-disjoint s-t paths (Menger's theorem).
- **Vertex-disjoint paths**: split each vertex into v_in→v_out with capacity 1.
- **Minimum cut**: the min s-t cut is the dual — max-flow min-cut theorem says max flow value = min cut capacity.
- **Image segmentation, scheduling, network design**: flow formulations abound.

## Part III: Bipartite Matching

### 9. Problem

Given bipartite graph G=(U∪V, E), find a maximum set of edges with no shared endpoints. Special case of general matching (blossom algorithm for non-bipartite graphs is much harder).

### 10. Augmenting-Path Algorithm — O(VE)

Start with empty matching; repeatedly find an **augmenting path** — an alternating path (unmatched-matched-unmatched edges) between two unmatched vertices — and flip matched/unmatched along it, increasing matching size by 1. Correctness: Berge's lemma — a matching is maximum iff no augmenting path exists.

For bipartite graphs this is equivalent to max-flow on the unit-capacity network. Hopcroft–Karp improves to O(√V·E) by finding a maximal set of vertex-disjoint shortest augmenting paths per phase — phases ≤ √V since each phase increases the shortest augmenting path length.

### 11. General Matching — Blossom Algorithm — O(V³)

For non-bipartite graphs, augmenting paths may contain odd cycles; Edmonds' blossom algorithm contracts blossoms (odd cycles) to handle this, achieving O(V³). Implementations are notoriously complex; modern alternatives (Micali–Vazirani O(√V·E)) are even more intricate.

## Part IV: Synthesis

| Problem | Algorithm | Time | Key idea |
|---|---|---|---|
| MST | Kruskal / Prim | O(E log E) / O(E log V) | Greedy + cut property |
| Max flow | Ford–Fulkerson / Edmonds–Karp | O(VE·U) / O(VE²) | Residual network + augmenting paths |
| Bipartite matching | Augmenting paths / Hopcroft–Karp | O(VE) / O(√V·E) | Alternating paths (special case of flow) |
| General matching | Edmonds' blossom | O(V³) | Odd-cycle contraction |

All share the augmenting-path/greedy-exchange DNA: build a candidate solution, find a local improvement (augmenting path, cheaper edge), prove termination at optimum via a cut/duality argument (min-cut, alternating-path lemma, cut property). This pattern — primal greedy + dual certificate — recurs throughout combinatorial optimization.

## Part V: Worked Examples and Proofs

### 12. Worked Example: Kruskal's Algorithm

Consider the graph with vertices {A, B, C, D, E} and weighted edges:

| Edge | Weight |
|---|---|
| A–B | 4 |
| A–C | 2 |
| B–C | 1 |
| B–D | 5 |
| C–D | 8 |
| C–E | 10 |
| D–E | 2 |
| B–E | 7 |

Sorted order: B–C(1), A–C(2), D–E(2), A–B(4), B–D(5), B–E(7), C–D(8), C–E(10).

- Take B–C(1): merges {B},{C} → component {B,C}.
- Take A–C(2): merges A into {A,B,C}.
- Take D–E(2): merges {D},{E} → {D,E}.
- Take A–B(4): A and B already in the same component → skip (would form cycle).
- Take B–D(5): merges {A,B,C} with {D,E} → spanning tree complete (4 edges = n−1).

Total weight 1+2+2+5 = 10. Kruskal stopped early because the tree is complete; edges C–D(8), C–E(10) were never needed. Note the tie between A–C(2) and D–E(2): either order works, but the choice affects *which* MST is found when weights tie — the MST is not unique here.

### 13. Proof of the Cut Property

**Theorem (cut property).** Let (S, V∖S) be any cut of a connected weighted graph, and let e be a minimum-weight edge crossing the cut. Then some MST contains e.

**Proof.** Let T be an MST. If e ∈ T we are done. Otherwise, adding e to T creates exactly one cycle C (a tree plus one edge has exactly one cycle). Since e crosses the cut and T is a tree, C must contain at least one other edge f crossing the cut — otherwise C would lie entirely on one side plus the single crossing edge e, which is impossible because removing e from C leaves a path in T connecting the two endpoints of e, and that path must cross the cut an even number of times... more directly: walk the cycle C from the S-endpoint of e; since the cycle returns, it must cross the cut again via some edge f ≠ e. By minimality of e, w(f) ≥ w(e). Remove f and add e: T − f + e is still a spanning tree (the cycle is broken, connectivity preserved) with weight w(T) − w(f) + w(e) ≤ w(T). Since T is minimum, equality holds and T − f + e is also an MST containing e. ∎

**Corollary (cycle property).** The heaviest edge on any cycle is excluded from some MST: apply the cut property to the cut defined by the two components of T − e... equivalently, if e is strictly the unique heaviest edge on cycle C, no MST contains e, because any spanning tree containing e would need another edge of C... the clean argument: if T contains e, removing e splits T into two components defining a cut; every other edge of C crosses... standard exchange: replacing e by the next-heaviest edge of C on the path gives a strictly lighter spanning tree unless that edge is heavier — contradiction when e is the unique maximum. ∎

### 14. Worked Example: Ford–Fulkerson on a Small Network

Take vertices s, a, b, t with capacities: s→a = 3, s→b = 2, a→b = 1, a→t = 2, b→t = 3.

- **Iteration 1**: path s→a→t has bottleneck min(3,2) = 2. Augment: f(s,a)=2, f(a,t)=2.
- **Iteration 2**: residual s→a has 1 left; s→b has 2. Path s→a→b→t: residual capacities s→a=1, a→b=1, b→t=3 → bottleneck 1. Augment f(s,a)=3, f(a,b)=1, f(b,t)=1.
- **Iteration 3**: residual s→b=2, b→t remaining 2 → path s→b→t bottleneck 2. Total flow = 2+1+2 = 5.

Min cut: S = {s, a, b}, T = {t}; crossing edges a→t (cap 2) and b→t (cap 3) total 5 = flow. Optimal. Note iteration 2 *required* the edge a→b — a greedy that had sent a's flow only to t would have been stuck; the residual backward edges let the algorithm reroute: e.g., a different first path s→a→b→t would force later augmentation to use the backward edge b→a to cancel.

**Why backward edges matter — counterexample without them.** Suppose capacities s→a=1, a→b=1, b→t=1, plus s→b=1, a→t=1 (a "diamond"). If the algorithm first sends flow s→a→b→t (saturating b→t), then s→b and a→t are dead ends in a forward-only residual graph — flow is stuck at 1 even though max flow is 2. The residual backward edge b→a (capacity = flow on a→b) lets a later augmentation s→b→a→t cancel the a→b flow and reroute, reaching flow 2. This is the canonical demonstration that naive "increase only" algorithms fail.

### 15. Max-Flow Min-Cut Theorem — Proof Sketch

**Theorem.** The value of a maximum s–t flow equals the capacity of a minimum s–t cut.

**Proof sketch.** (≤) For any flow f and any cut (S,T) with s∈S, t∈T: the net flow across the cut equals f(S,T) − f(T,S) ≤ c(S,T), since f(u,v) ≤ c(u,v) on forward edges and f(v,u) ≥ 0 subtracted. And the flow value |f| equals the net flow across *every* cut (conservation telescopes). Hence |f| ≤ c(S,T) for all cuts → max flow ≤ min cut.

(≥) When Ford–Fulkerson terminates with no augmenting path, let S be the set of vertices reachable from s in the residual graph G_f. By definition no residual edge leaves S, so for every original edge (u,v) with u∈S, v∈T: c_f(u,v) = 0 → f(u,v) = c(u,v) (saturated); and for every edge (v,u) with v∈T, u∈S: the backward residual capacity is 0 → f(v,u) = 0 (no flow). Therefore net flow across the cut = Σ c(u,v) over forward crossing edges = c(S,T), and |f| = c(S,T). So the flow is maximum and the cut is minimum, with equal values. ∎

### 16. Dinic's Algorithm and Blocking Flow — Pseudocode

Dinic's improvement over Edmonds–Karp builds **level graphs**: BFS from s in the residual network assigns each vertex its distance ℓ(v) from s; only edges (u,v) with ℓ(v) = ℓ(u)+1 ("admissible" edges) participate. A **blocking flow** saturates at least one admissible path per DFS from s to t; repeated DFS with current-arc optimization finds it in O(VE) per phase. Each phase strictly increases the shortest s–t path length, so ≤ V phases → O(V²E) total, but in practice far faster than Edmonds–Karp because many augmentations happen per BFS.

```
Dinic(G, s, t):
    flow = 0
    while BFS_levels(s) exists:          # builds level graph
        reset current-arc pointers
        while (f = DFS_blocking(s, t)) > 0:
            flow += f
    return flow

DFS_blocking(u, t):
    if u == t: return INF
    while ptr[u] < len(adj[u]):
        e = adj[u][ptr[u]]
        if e.cap > 0 and level[v] == level[u] + 1:
            f = DFS_blocking(v, t)
            if f > 0:
                e.cap -= f; rev.cap += f
                return f
        ptr[u] += 1
    return 0
```

Push–relabel algorithms maintain a preflow (flow conservation may be violated at vertices, with excess) and repeatedly push flow along admissible residual edges and relabel heights; the highest-label and gap heuristics make it the fastest max-flow in practice on large networks, O(V³) or better with heuristics (HIPR, BK implementations).

### 17. Matching: Berge's Lemma and Hopcroft–Karp in Detail

**Berge's lemma.** A matching M is maximum iff G contains no M-augmenting path (a path alternating unmatched/matched edges whose endpoints are both M-unsaturated). Proof: (⇐) If M is not maximum, symmetric difference M △ M' with a larger matching M' decomposes into alternating paths and even cycles; since |M'| > |M|, some component is an augmenting path for M. (⇒) If an augmenting path exists, flipping matched/unmatched along it yields a matching one edge larger — contradiction. The lemma holds for *general* graphs too; only the algorithm for finding augmenting paths differs (blossom contraction handles odd cycles).

**Hopcroft–Karp phases.** Each phase: (1) BFS from all free U-vertices along unmatched edges to compute layers, then along matched edges; (2) find a maximal set of vertex-disjoint shortest augmenting paths via DFS respecting the layering; (3) augment along all of them. Vertex-disjointness ensures each augmentation increases the matching by 1 without interfering. The number of phases is O(√V): an unmatched vertex reachable by BFS at phase i has augmenting-path distance ≥ 2i−1, and once the shortest augmenting path has length ≥ 2√V+1... the standard argument shows each phase increases the length of the shortest augmenting path, and after O(√V) phases any remaining augmenting path would force |M| ≥ |V|/2 — done. Result O(E√V).

### 18. The Assignment Problem and the Hungarian Algorithm

Bipartite matching with edge *weights* — assign n workers to n jobs minimizing total cost — is the **assignment problem**, solvable in O(n³) by the Hungarian algorithm (Kuhn–Munkres). It maintains dual variables u_i (workers) and v_j (jobs) satisfying u_i + v_j ≤ c_ij (feasibility); equality edges form the admissible graph; augmenting along equality edges while adjusting duals (the "potentials" are exactly the LP duals of the assignment LP, which is integral by total unimodularity) yields an optimal assignment. The Hungarian algorithm is the weighted generalization of the augmenting-path method — the same primal-dual DNA as max-flow.

### 19. Exercises

1. Run Kruskal and Prim on the graph of §12. Do they produce the same tree? Compute both weights.
2. Prove that the number of distinct MSTs is 1 when all edge weights are distinct. (Hint: suppose two MSTs T₁ ≠ T₂; take the symmetric difference and the lightest edge where they differ.)
3. In the network of §14, find *all* minimum s–t cuts and verify each has capacity 5.
4. Show that Ford–Fulkerson with "largest bottleneck first" path selection (Edmonds–Karp chooses *shortest*) is not guaranteed polynomial. Give an example family where capacity-scaling rescues it.
5. Implement Hopcroft–Karp; instrument it to print the augmenting-path length per phase on a random bipartite graph and verify the O(√V) phase bound empirically.
6. Reduce the problem "does bipartite graph G have a matching covering all of U?" to max-flow, and conversely reduce max-flow on unit-capacity bipartite networks to matching — i.e., show the two formulations are polynomially equivalent.
7. Prove that the assignment LP has integral optima using the fact that its constraint matrix is totally unimodular.

## Further Reading

- Cormen, Leiserson, Rivest & Stein, *Introduction to Algorithms*, 4th ed., Chapters 16, 23, 26.
- Ahuja, Magnanti & Orlin, *Network Flows: Theory, Algorithms, and Applications* — the definitive flow text.
- Schrijver, *Combinatorial Optimization* — polyhedral and matroid-theoretic treatment.
- Korte & Vygen, *Combinatorial Optimization: Theory and Algorithms* — modern treatment of MST, matching, and approximation.
- Gabow, *Data Structures for Disjoint Set Union* — near-linear MST via dynamic trees.

## Part VI: Additional Depth

### 20. Borůvka's Algorithm and the Matroid Connection

Borůvka's algorithm (1926, predating both Kruskal and Prim) grows the forest in rounds: in each round, every current component selects its minimum-weight outgoing edge; all selected edges are added simultaneously (they cannot form a cycle — argue by component minimality). Each round at least halves the number of components → O(log V) rounds, each O(E) work → O(E log V) total, and each round parallelizes trivially across components. Borůvka is the basis of the best distributed MST algorithms (e.g., the KT1/KT2 models of Lotker et al.) and of the linear-time MST algorithms for minor-free graphs.

The deeper reason all three algorithms work is that spanning trees are the **bases of a matroid** — the graphic matroid, whose independent sets are forests. The greedy algorithm is optimal for *any* matroid: process elements in increasing weight, add each that keeps the set independent. Kruskal's algorithm *is* matroid greedy; the cut and cycle properties are the matroid exchange axioms in disguise. This generalization explains why greedy works for MST but fails for, e.g., the traveling salesman problem (whose feasible sets do not form a matroid — the exchange axiom fails).

### 21. Dynamic and Sensitivity Questions

Static MST is well understood; the dynamic versions are harder:

- **Edge insertion/deletion with MST maintenance**: Holm, de Lichtenberg & Thorup achieve O(log² V) amortized update via top trees / ET-trees (Frederickson's data structure gives O(√V)). The key subroutine: after deleting a tree edge, the cut property says the replacement must be the minimum edge crossing the resulting cut — find it by searching non-tree edges, using the tree structure to bound the search.
- **Sensitivity analysis**: for each non-tree edge e, the MST weight change upon inserting e is w(e) − max-weight edge on the tree path between e's endpoints (the "bottleneck" on the path, found via binary lifting / RMQ in O(log V) per query after O(V log V) preprocessing). This underlies the sensitivity oracle used in network design what-if analysis.
- **MST verification**: given a candidate tree, verify optimality in O(E α(V)) — check that every non-tree edge is ≥ the maximum edge on its tree path (cycle property). Faster than recomputation; used in streaming/verified settings.

### 22. Reduction Zoo: Flow and Matching Variants

The flow/matching framework subsumes many problems by gadget construction:

- **Vertex-capacitated flow**: split v into v_in→v_out edge of capacity = vertex capacity.
- **B-matching / degree-constrained subgraph**: edge (u,v) replaced by capacity-b(u,v) parallel unit edges, or node-capacitated formulation.
- **Edge cover**: minimum edge cover = |V| − maximum matching (Kőnig's theorem duality).
- **Kőnig's theorem**: in bipartite graphs, max matching = min vertex cover — the matching polytope is half-integral... actually for bipartite graphs the matching polytope is integral (constraint matrix is TU), which is why LP solves bipartite matching exactly while general matching needs blossom inequalities.
- **Stable marriage / assignment variants**: the Gale–Shapley deferred-acceptance algorithm solves stable matching in O(n²) — a different optimality notion (stability, not cardinality) with its own exchange structure.

### 23. Further Exercises

8. Implement Borůvka; compare round count vs. component count on random graphs.
9. Prove the matroid greedy theorem: for any matroid, processing elements by weight and adding independent elements yields a minimum-weight basis.
10. Implement the sensitivity oracle: preprocess an MST for LCA/bottleneck queries, then answer "how does MST weight change if edge e with weight w is added/removed?"
11. Reduce edge-disjoint paths with vertex capacities to standard max-flow via vertex splitting; verify on a small example.
12. Show that the general matching LP requires odd-set (blossom) constraints to be integral — exhibit a fractional extreme point of the degree-constrained LP on a triangle.
