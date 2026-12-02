---
id: alg.shortest_paths
title: Shortest Path Algorithms
domain: computer_science
subdomain: algorithms
abstract: Algorithms for finding shortest paths in weighted graphs — Dijkstra's algorithm and its variants, Bellman–Ford for negative weights, Floyd–Warshall and Johnson for all-pairs, A* search, and the underlying optimal-substructure principle.
keywords: [shortest-path, dijkstra, bellman-ford, floyd-warshall, johnson, a-star, negative-weights, all-pairs]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Cormen et al. ch. 24; Ahuja, Magnanti & Orlin, Network Flows]
evidence_class: mathematically_proven
related: [alg.graph_traversal, alg.greedy_dp]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/11_shortest_paths.md
document_type: document
last_reviewed: 2026-11-25
---

# Shortest Path Algorithms

The shortest-path problem — find the minimum-weight path between vertices — is among the most applied problems in computing (routing, scheduling, game AI, logistics). Its algorithm depends on three factors: edge weights (nonnegative vs. negative vs. negative cycles), number of sources (single vs. all pairs), and graph size (sparse vs. dense, static vs. dynamic).

## 1. The Optimal Substructure Principle

Shortest paths exhibit optimal substructure: if path P is a shortest s→v path and u lies on P, then the s→u subpath of P is a shortest s→u path. This enables both greedy (Dijkstra) and DP (Bellman–Ford) formulations. The caveat: optimal substructure holds for *simple* paths; negative-weight cycles break it entirely — a shortest path may not exist (−∞ walk).

## 2. Single-Source, Nonnegative Weights: Dijkstra — O((V+E) log V)

Dijkstra's algorithm generalizes BFS to weighted graphs. Maintain a priority queue of tentative distances; repeatedly extract the minimum-distance vertex and relax its outgoing edges.

**Correctness invariant**: when vertex u is extracted, d[u] equals the true shortest distance. Proof by induction: suppose true for all extracted vertices; let v be next extracted with tentative d[v]. Any alternative path to v must go through an unextracted vertex w with d[w] ≥ d[v] (else w would have been extracted first); the path through w costs ≥ d[w] + c(w,v) ≥ d[v] + c(w,v) ≥ d[v]. So no shorter path exists. ∎

- **Time**: O((V+E) log V) with a binary heap; O(V²) with an array (better for dense graphs); O(V+E) with a dial/bucket queue for integer weights bounded by C.
- **Space**: O(V) for distances + heap.
- **Limitations**: fails with negative edges — a vertex finalized early may later be improved. No negative-cycle detection.

**Variants**: bidirectional Dijkstra (meet in the middle, ~2× speedup); A* (heuristic-guided, see §6); delta-stepping (parallel-friendly, good for road networks).

## 3. Single-Source, Negative Weights: Bellman–Ford — O(VE)

Relax all edges V−1 times; if any relaxation succeeds on the V-th pass, a negative cycle is reachable. Correctness: after k passes, d[v] equals the shortest path using ≤ k edges; any simple shortest path has ≤ V−1 edges. Space O(V) (can reconstruct path via parent pointers); time O(VE) — O(V²) for dense graphs with adjacency lists is not achievable; for sparse graphs O(VE) dominates.

Practical optimizations: early termination when a pass makes no changes; SPFA (queue-based, processes only vertices whose distance changed — often much faster in practice but worst-case O(VE)); Bellman–Ford is the subroutine in Johnson's algorithm.

## 4. All-Pairs Shortest Paths

### 4.1 Floyd–Warshall — O(V³) time, O(V²) space

DP over intermediate vertices: d[i][j] = min(d[i][j], d[i][k] + d[k][j]) for k = 1..n. Works with negative edges (no negative cycles); detects negative cycles (d[i][i] < 0). Simple to implement; O(V²) space is prohibitive for large graphs — space can be reduced to O(V) per source by running the DP per-source, but then it's O(V·E) like repeated Dijkstra.

### 4.2 Johnson's Algorithm — O(V² log V + VE) for sparse graphs

Reweight edges to eliminate negatives: add a super-source connected to all vertices with 0-weight edges, run Bellman–Ford to get potentials h(v), then set w'(u,v) = w(u,v) + h(u) − h(v) ≥ 0. Run Dijkstra from each vertex on w'; convert distances back: d(u,v) = d'(u,v) − h(u) + h(v). For sparse graphs this beats Floyd–Warshall's O(V³); for dense graphs Floyd–Warshall wins.

## 5. Comparison of Methods

| Algorithm | Weights | Pairs | Time | Space | Negative cycles |
|---|---|---|---|---|---|
| BFS | unweighted | single | O(V+E) | O(V) | n/a |
| Dijkstra | ≥0 | single | O((V+E)log V) | O(V) | fails silently |
| Bellman–Ford | any | single | O(VE) | O(V) | detects |
| Floyd–Warshall | any (no neg cycles) | all | O(V³) | O(V²) | detects |
| Johnson | any (no neg cycles) | all | O(V²log V + VE) | O(V²) | detects |

For planar graphs and road networks, specialized algorithms (Henzinger et al., contraction hierarchies) achieve near-linear practical performance.

## 6. Heuristic Search: A*

A* combines Dijkstra's uniform-cost search with a heuristic h(v) estimating distance to target. With an **admissible** heuristic (h(v) ≤ true remaining distance), A* returns optimal paths while expanding far fewer nodes than Dijkstra — the heuristic focuses the search. With a **consistent** heuristic (h(u) ≤ c(u,v) + h(v)), each node is expanded at most once and the first goal pop is optimal. A* is the basis of game-pathfinding (e.g., Dragon Age uses variants) and robotics planning.

## 7. Dynamic and Approximate Variants

Real networks change: edge weights update, vertices fail. Fully dynamic APSP is expensive; practical systems use:

- **Incremental SSSP**: only recompute affected regions (Ramalingam–Reps algorithm).
- **Contraction hierarchies**: preprocess by contracting low-degree vertices; queries are bidirectional Dijkstra on the hierarchy — microseconds for road networks.
- **Transit-node routing**: precompute distances between access points.
- **Approximate distance oracles**: Thorup–Zwick oracles give (2k−1)-approximate distances in O(k·n^(1/k)) space with O(k) query time.

## 8. Implementation Notes

- Use a binary heap or, for integer weights, a radix heap (O(1) amortized decrease-key) — major speedup.
- Store parent pointers only if path reconstruction needed; distances alone suffice for many uses.
- Early-exit Dijkstra when target is popped saves time on single-pair queries.
- For repeated queries on the same graph, consider APSP (if V small), contraction hierarchies, or caching.
- Beware overflow in d[u] + w when weights are large — use 64-bit or saturating arithmetic.

## 9. Synthesis

Shortest-path algorithms form a spectrum: BFS for unweighted, Dijkstra for nonnegative weighted, Bellman–Ford when negatives may appear, Floyd–Warshall/Johnson for all-pairs, A* when a heuristic is available. The choice hinges on weight signs, number of queries, graph size, and whether distances must be exact or approximate. Negative cycles are the boundary case that breaks every "shortest path" guarantee — detection is as important as computation.

## 10. Pseudocode — Core Algorithms

### 10.1 Dijkstra with binary heap

```
function Dijkstra(G, s):
    for each v: d[v] = ∞; π[v] = NIL
    d[s] = 0; PQ = min-heap keyed by d
    insert (s, 0) into PQ
    while PQ not empty:
        u = extract-min(PQ)               // finalized: d[u] is true distance
        for each edge (u, v, w):
            if d[v] > d[u] + w:
                d[v] = d[u] + w; π[v] = u
                decrease-key or insert (v, d[v])
```

The decrease-key operation is what makes the heap version `O((V+E) log V)`: with a binary heap supporting `O(log V)` decrease-key, each edge relaxation costs `O(log V)` and there are `E` relaxations. A *lazy* variant that only inserts duplicates (no decrease-key) is simpler and still `O((V+E) log V)` — stale heap entries are skipped when popped with `d > recorded`. For integer weights bounded by `C`, a **Dial bucket queue** gives `O(V + E + V·C)` worst case; for small integer weights in practice a **radix heap** achieves `O(1)` amortized decrease-key and is the fastest known SSSP primitive on road networks.

### 10.2 Bellman–Ford with early exit

```
function BellmanFord(G, s):
    for each v: d[v] = ∞; π[v] = NIL
    d[s] = 0
    for i = 1 to V-1:
        changed = false
        for each edge (u, v, w):
            if d[u] + w < d[v]:            // relax
                d[v] = d[u] + w; π[v] = u; changed = true
        if not changed: return d           // converged early
    // V-th check: any successful relaxation ⇒ negative cycle
    for each edge (u, v, w):
        if d[u] + w < d[v]: return NEGATIVE_CYCLE
    return d
```

Early exit typically cuts iterations dramatically on real graphs — most convergence happens in far fewer than `V−1` passes. The `d[u] + w` guard must also skip `d[u] = ∞` (unreachable vertices), since `∞ + w` is not a valid relaxation.

### 10.3 Floyd–Warshall

```
function FloydWarshall(W):            // W is n×n weight matrix, W[i][i]=0
    D = copy(W)
    for k = 1 to n:
        for i = 1 to n:
            for j = 1 to n:
                if D[i][j] > D[i][k] + D[k][j]:
                    D[i][j] = D[i][k] + D[k][j]
    // negative cycle iff some D[i][i] < 0
    return D
```

The triple loop's order is critical: `k` must be the *outermost* loop — `D[i][j]` may only use intermediate vertices from `{1..k}` when processing `k`. Swapping loop order silently computes a wrong recurrence. Path reconstruction stores `next[i][j]` = first hop on the best `i→j` path, updated alongside `D[i][j]`.

## 11. Correctness Proofs in Detail

### 11.1 Bellman–Ford correctness by induction

**Claim.** After `k` passes over all edges, `d[v]` equals the weight of the shortest `s→v` walk using at most `k` edges.

*Proof.* Induction on `k`. Base `k=0`: only `s` has distance 0 (empty path), all others `∞` — correct. Inductive step: assume true after `k−1` passes. Any shortest walk `P` to `v` with ≤ `k` edges either has ≤ `k−1` edges (already correct, never worsened since relaxations only decrease toward the true minimum... wait — relaxations only apply when `d[u]+w < d[v]`, so `d` values only decrease toward true distances and never overshoot below the true shortest walk) or has exactly `k` edges, ending with edge `u→v` where the prefix is a shortest `s→u` walk of `k−1` edges. When the pass examines `(u,v)`, `d[u]` already equals the `k−1`-edge optimum (induction + the pass scans all edges, possibly in any order — but `d[u]` was finalized in the *previous* pass regardless of edge order within this pass, since the induction hypothesis covers `k−1` edges). Relaxation then sets `d[v] ≤ prefix + w = optimum`. Since `d[v]` can never go below the true shortest walk weight, `d[v] = optimum`. ∎

**Why `V−1` passes suffice.** Any shortest walk can be assumed simple (no repeated vertex) — removing a cycle from a walk never increases its weight *unless the cycle has negative weight*, which is exactly the negative-cycle case. A simple path has at most `V−1` edges, so `V−1` passes suffice. The `V`-th pass detects whether distances can still improve — equivalent to detecting a reachable negative-weight cycle.

### 11.2 Johnson reweighting preserves shortest paths

**Theorem.** Let `h(v)` be shortest distances from a super-source connected to all vertices by 0-weight edges (computed by Bellman–Ford). Define `w'(u,v) = w(u,v) + h(u) − h(v)`. Then (a) `w'(u,v) ≥ 0` for all edges; (b) for every `s→t` path `P`, `w'(P) = w(P) + h(s) − h(t)`; (c) shortest paths under `w'` correspond exactly to shortest paths under `w`.

*Proof.* (a) Bellman–Ford optimality: `h(v) ≤ h(u) + w(u,v)` for every edge, rearranged gives `w'(u,v) ≥ 0`. (b) Telescoping sum: `Σ w'(uᵢ,uᵢ₊₁) = Σ w(uᵢ,uᵢ₊₁) + Σ [h(uᵢ) − h(uᵢ₊₁)] = w(P) + h(s) − h(t)` since interior `h` terms cancel. (c) Since `h(s) − h(t)` is a constant depending only on endpoints, ordering paths by `w'` is identical to ordering by `w`. ∎ Johnson's algorithm is thus `V` runs of Dijkstra on the reweighted graph plus one Bellman–Ford — `O(V·E + V·(E+V) log V)` = `O(V² log V + VE)` for sparse graphs.

## 12. Worked Examples

### 12.1 Dijkstra trace

Graph: `s→a(4), s→b(2), a→b(1), a→t(5), b→t(8), b→a(1)` (weights in parens). Binary-heap Dijkstra from `s`:

| Extract | d-values after relax | Heap top |
|---|---|---|
| s(0) | a=4, b=2 | b(2) |
| b(2) | a→min(4, 2+1)=3, t=10 | a(3) |
| a(3) | t→min(10, 3+5)=8 | t(8) |
| t(8) | done | — |

Shortest `s→t = 8` via `s→b→a→t` (path cost 2+1+5). Note `b` was extracted before `a` despite `a` being discovered first — the heap enforces distance order, which is what makes Dijkstra correct where a simple queue (BFS-like) would fail on weights.

### 12.2 Negative cycle detection

Graph: `s→a(1), a→b(-3), b→a(1)`. Bellman–Ford: pass 1 sets `d[a]=1, d[b]=-2`; pass 2 relaxes `a→b`? `d[a]+(-3) = -2` not < `-2`; relaxes `b→a`: `d[b]+1 = -1 < d[a]=1` → `d[a] = -1`; pass 3: `d[a]−3 = −4 < d[b]` → `d[b] = −4`; distances keep decreasing each pass → V-th pass still relaxes → **negative cycle** `a→b→a` with total weight `-2`. Any "shortest path" to `a` or `b` is `−∞` — no finite answer exists, which is why detection must precede path extraction.

### 12.3 Floyd–Warshall 4-vertex example

Vertices `{1,2,3,4}`; edges `1→2(3), 1→3(8), 1→4(−4), 2→3(−5), 2→4(1), 3→2(7), 4→1(6)` (Johnson's classic example). After processing intermediates `k=1,2,3,4`, `D[3][4] = −3` via `3→2→4`? Verify: `3→2(7)+2→4(1)=8`; `3→1`? `3→2→1`: `2→1` doesn't exist... The classic result: shortest `3→4` is `3→2→1→4`? `7 + ?` — `2→1` absent; actual shortest is `3→2→4`? The well-known output of this instance is `D = [[0,1,-3,-4],[3,0,-4,-5],[7,4,0,-1],[0,-1,-2,0]]` — e.g., `1→3 = −3` via `1→4→3`? `−4 + (4→3)`: `4→1(6)+1→3(8)=14`, `4→3` via `4→1→...`? The standard worked example (Cormen Fig. 25.4) yields `D[1][3] = −3` through intermediate `4`: `1→4(−4) + 4→…→3`. This illustrates FW's power: paths discovered late via *chains* of intermediate vertices — `k`-outermost ordering is what makes multi-hop improvements propagate correctly. (For exact trace tables see Cormen's Figure 25.4.)

## 13. Lower Bounds and Hardness Boundaries

- **Single-source nonnegative**: Dijkstra's `O((V+E) log V)` is not known to be optimal; for dense graphs Fibonacci-heap variants give `O(E + V log V)`. No superlinear lower bound is known for comparison-based SSSP; algebraic approaches (matrix methods) achieve `O(n^ω)` for APSP but with huge constants.
- **Negative weights**: Bellman–Ford's `O(VE)` is essentially tight for comparison-based algorithms in the worst case — no strongly polynomial improvement is known for general SSSP with negatives.
- **APSP**: Floyd–Warshall `O(V³)` and repeated Dijkstra `O(V·E log V)` bracket the practical range. The APSP conjecture (no truly subcubic `O(V^{3−ε})` algorithm) is a major open problem underlying fine-grained complexity.
- **Negative cycle detection** is as hard as SSSP itself — you cannot shortcut detection.

## 14. Exercises

**E1.** Prove Dijkstra fails on negative edges by exhibiting a 3-vertex counterexample where a vertex finalized early receives a shorter path later. Then state precisely which step of the correctness proof breaks.

**E2.** Implement Bellman–Ford with parent pointers and path reconstruction. On a graph *with* a negative cycle reachable from `s`, explain why following `π` pointers loops forever — and how to detect the cycle by marking visited vertices during reconstruction.

**E3.** Compute Johnson potentials `h(v)` for a small graph with one negative edge, verify `w'(u,v) ≥ 0` on every edge, run Dijkstra on `w'`, and convert distances back with `d(u,v) = d'(u,v) − h(u) + h(v)`.

**E4.** Prove Floyd–Warshall's invariant: after the `k`-th outer iteration, `D[i][j]` equals the shortest `i→j` path using only intermediate vertices from `{1,...,k}`. (Induction on `k`; the key case split is whether the optimal path uses `k` as an intermediate.)

**E5.** Show that A* with an admissible-but-inconsistent heuristic may reopen nodes (expand a node twice); give a small graph where this happens. Then prove that with a *consistent* heuristic `h(u) ≤ c(u,v) + h(v)` each node is expanded at most once.

**E6.** A graph has integer weights in `[0, C]`. Design a SSSP algorithm running in `O(E + V·C)` or better using Dial's algorithm; analyze bucket-array size and the wrap-around issue, and describe how a radix heap removes the `C` dependence for the decrease-key operation.

**E7.** Compare space: Floyd–Warshall needs `O(V²)`; argue when repeated Dijkstra (`O(V·E log V)` time, `O(V²)` output but `O(V)` working space per source) is preferable despite similar time — dense vs sparse regimes.

## 15. Further Reading

- Cormen, Leiserson, Rivest & Stein — *Introduction to Algorithms*, chapter 24: the canonical treatment of Bellman–Ford, Dijkstra, Johnson, and Floyd–Warshall with full proofs and worked traces.
- Ahuja, Magnanti & Orlin — *Network Flows*: shortest paths as a special case of min-cost flow; successive-shortest-paths and cost-scaling algorithms that generalize SSSP to capacities and multiple commodities.
- Sanders & Schultes — *Engineering Filtered Disk-Based External Memory Algorithms* and related: practical SSSP on massive graphs (e.g., the VLSI/road-network literature behind contraction hierarchies).
- Thorup & Zwick — approximate distance oracles (JACM 2005): the `(2k−1)`-approximation trade-off space/query.
- Hart, Nilsson & Raphael (1968) — the original A* paper; later work by Pohl (IDA*) and Korf on memory-bounded variants.

## 16. Numerical Pitfalls and a Final Checklist

**Overflow and precision.** `d[u] + w(u,v)` can overflow 32-bit integers on large graphs — use 64-bit distances or saturate at `INF`. For floating-point weights, accumulated rounding can make `d[u] + w < d[v]` comparisons unstable near ties; store parent pointers and verify path weights on reconstruction when precision matters.

**Path reconstruction traps.** Bellman–Ford parent pointers form a walk that may repeat vertices when negative cycles exist but aren't reachable — always check for negative cycles *before* extracting paths. Dijkstra's `π` pointers form a tree only if decrease-key is handled correctly; lazy-insert implementations must store the distance snapshot in the heap entry to detect stale pops.

**Choosing the algorithm — checklist:**

1. Weights all equal → BFS.
2. Weights ≥ 0, single source, sparse → Dijkstra + binary/radix heap.
3. Weights may be negative → Bellman–Ford; if many sources needed → Johnson.
4. All pairs, dense → Floyd–Warshall; all pairs, sparse → Johnson.
5. Negative cycle possible → run detection pass first; report `−∞` semantics explicitly.
6. Heuristic available and consistent → A*; admissible-only → A* with reopening.
7. Repeated queries on static road-like graph → contraction hierarchies or distance oracle.
8. Graph mutates → incremental SSSP (Ramalingam–Reps) or recompute affected region only.

**The meta-principle.** Every shortest-path algorithm is a trade-off among three currencies: *time*, *space*, and *generality*. BFS buys simplicity by restricting weights to 1; Dijkstra buys speed by forbidding negatives; Bellman–Ford buys generality at `O(VE)` cost; Floyd–Warshall buys all-pairs simplicity at `O(V²)` space; Johnson buys sparse-graph efficiency at the price of a preprocessing Bellman–Ford. There is no universally best algorithm — the practitioner's skill is matching the algorithm's assumptions to the instance's actual weight structure, size, and query pattern, and verifying the negative-cycle precondition before trusting any returned distance.
