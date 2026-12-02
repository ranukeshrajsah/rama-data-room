---
id: dm-combinatorial-optimization
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Combinatorial Optimization: Problems and Techniques"
domain: discrete_mathematics
subdomain: optimization
evidence_class: mathematically_proven
verification_status: textbook_standard
status: "IN PROGRESS"
abstract: "Combinatorial optimization: problem classes (NP-hard, approximation), exact algorithms (branch and bound, dynamic programming), approximation algorithms, and heuristic methods (local search, genetic algorithms, simulated annealing)."
keywords: [combinatorial optimization, NP-hard, approximation algorithms, dynamic programming, branch and bound, heuristics, local search]
sources: [Vazirani "Approximation Algorithms", Papadimitriou "Computational Complexity", Cormen "Introduction to Algorithms"]
related: [dm-graph-theory, dm-recurrence-relations, dm-combinatorics-counting]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/03_DISCRETE_MATHEMATICS/16_combinatorial_optimization.md
document_type: document
last_reviewed: 2026-11-24
---

# Combinatorial Optimization: Problems and Techniques


## 1. Problem classes

A **combinatorial optimization problem** seeks to optimize (minimize or maximize) an objective function over a discrete set of feasible solutions.

### Examples

- **Traveling Salesman Problem (TSP)**: find shortest tour visiting all cities
- **Knapsack**: maximize value subject to weight constraint
- **Set Cover**: minimum sets covering all elements
- **Vertex Cover**: minimum vertices covering all edges
- **Maximum Independent Set**: maximum vertices with no edges between them
- **Graph Coloring**: minimum colors for proper coloring

## 2. Complexity classes

### P (Polynomial time)

Problems solvable in polynomial time. Includes sorting, shortest paths, minimum spanning tree.

### NP (Nondeterministic polynomial time)

Problems where solutions can be *verified* in polynomial time. Includes SAT, TSP, knapsack.

### NP-complete

Problems in NP to which all NP problems reduce in polynomial time. If P = NP, all are in P.

### NP-hard

Problems at least as hard as NP-complete (may not be in NP). Includes optimization versions.

## 3. Exact algorithms

### Brute force

Enumerate all solutions: $O(n!)$ for TSP, $O(2^n)$ for subset problems. Infeasible for large $n$.

### Dynamic programming

Break problem into overlapping subproblems, store solutions:

- **Knapsack**: $O(nW)$ where $n$ = items, $W$ = capacity
- **TSP**: $O(n^2 2^n)$ — Held-Karp algorithm
- **Matrix chain multiplication**: $O(n^3)$
- **Longest common subsequence**: $O(mn)$

### Branch and bound

Systematically explore search tree, prune branches that can't beat current best:

- **TSP**: branch on next city, bound with MST or assignment relaxation
- **Knapsack**: branch on include/exclude, bound with fractional relaxation

**Efficiency**: depends on bound quality; can be exponential worst-case.

### Integer programming

Formulate as integer linear program, solve with branch-and-bound + LP relaxation. Solvers: CPLEX, Gurobi, SCIP.

## 4. Approximation algorithms

For NP-hard problems, find solutions within guaranteed factor of optimal.

### Approximation ratio

Algorithm is **$\alpha$-approximation** if $\text{cost}(ALG) \leq \alpha \cdot \text{OPT}$ for all instances.

### Examples

- **Vertex Cover**: 2-approximation via maximal matching
- **Set Cover**: $\ln n$-approximation via greedy
- **TSP (metric)**: 1.5-approximation via Christofides algorithm
- **Knapsack**: PTAS (polynomial-time approximation scheme) — $(1-\epsilon)$-approximation for any $\epsilon > 0$

### PTAS vs. FPTAS

- **PTAS**: for any $\epsilon > 0$, $(1-\epsilon)$-approximation in polynomial time (degree may depend on $\epsilon$)
- **FPTAS**: fully polynomial — runtime polynomial in $n$ and $1/\epsilon$

## 5. Heuristic methods

For large instances where exact/approximation infeasible, use heuristics — no guarantees but often good in practice.

### Local search

Start with feasible solution, repeatedly improve by local moves:

- **Hill climbing**: move to better neighbor until local optimum
- **Simulated annealing**: accept worse moves with probability $e^{-\Delta/T}$, cool temperature
- **Tabu search**: maintain tabu list to avoid cycling

### Genetic algorithms

Population-based: evolve solutions via selection, crossover, mutation.

### Ant colony optimization

Pheromone-based: ants deposit pheromones on good paths.

### Large neighborhood search

Destroy and repair: remove part of solution, reinsert greedily.

## 6. Problem-specific techniques

### Graph problems

- **Minimum spanning tree**: Kruskal's, Prim's — $O(E \log V)$
- **Shortest paths**: Dijkstra, Bellman-Ford — polynomial
- **Maximum flow**: Ford-Fulkerson, Edmonds-Karp — polynomial
- **Matching**: Hopcroft-Karp — $O(\sqrt{V}E)$

### Scheduling

- **Job shop scheduling**: NP-hard; use dispatching rules, genetic algorithms
- **Flow shop**: NP-hard; use permutation heuristics

### Vehicle routing

- **VRP**: NP-hard; use Clarke-Wright savings, genetic algorithms, LNS

## 7. Applications

### Operations research

- **Supply chain**: inventory, routing, scheduling
- **Manufacturing**: production planning, quality control
- **Logistics**: vehicle routing, warehouse location

### Computer science

- **VLSI design**: placement, routing, timing
- **Network design**: topology, capacity allocation
- **Compiler optimization**: instruction scheduling, register allocation

### Machine learning

- **Feature selection**: subset selection for model training
- **Neural architecture search**: optimize network structure
- **Hyperparameter tuning**: optimize learning parameters

## 8. Summary

Combinatorial optimization seeks optimal solutions over discrete spaces. Problems range from polynomial (MST, shortest paths) to NP-complete (TSP, SAT) to NP-hard. Exact algorithms (dynamic programming, branch and bound) work for moderate sizes; approximation algorithms provide guaranteed bounds; heuristics (local search, genetic algorithms) handle large instances. The choice depends on problem size, structure, and required guarantees — understanding complexity classes is essential for selecting appropriate methods.

## 6. Problem Formulations

### 6.1 General combinatorial optimization

A **combinatorial optimization problem** consists of a finite (or finitely describable) set of candidate solutions $\mathcal{S}$, a subset of **feasible** solutions defined by constraints, and an **objective function** $f: \mathcal{S} \to \mathbb{R}$ to maximize or minimize. Unlike continuous optimization, the feasible set is discrete and typically exponentially large — enumeration is impossible, so structure must be exploited.

**Canonical examples:** shortest path, minimum spanning tree, assignment problem, knapsack, traveling salesman, vertex cover, maximum independent set, set cover, satisfiability, and scheduling problems.

### 6.2 Integer programming formulation

A **(pure) integer program** is $\min c^T x$ subject to $Ax \le b$, $x \in \mathbb{Z}_{\ge0}^n$. The **linear programming relaxation** drops integrality, giving an LP solvable in polynomial time (Khachiyan's ellipsoid method; Karmarkar's interior-point method — both run in $O(n^{3.5}L)$-ish bounds). The relaxation's optimum is a lower bound on the IP optimum; the **integrality gap** measures how much is lost. **Branch and bound** solves IPs by recursively branching on fractional variables, pruning with LP bounds — the workhorse of solvers like CPLEX, Gurobi, SCIP, and CBC.

### 6.3 NP-hardness and approximation

An optimization problem is **NP-hard** if deciding feasibility is NP-complete or if it generalizes an NP-hard problem. Notable NP-hard optimization problems: TSP (metric TSP is APX-hard, no PTAS unless P = NP... more precisely APX-hard), vertex cover (2-approximation optimal unless P = NP), set cover ($\ln n$-approximation, tight up to $\ln n - O(\ln\ln n)$ by Dinur–Steurer), knapsack (has an FPTAS — fully polynomial-time approximation scheme — via dynamic programming on scaled weights).

## 7. Greedy Algorithms and Matroids

### 7.1 The greedy paradigm

Greedy algorithms build solutions incrementally, at each step choosing the locally optimal feasible choice. They are $O(n \log n)$ typically and optimal exactly when the feasible sets form a **matroid**.

**Matroid definition:** a pair $(E, \mathcal{I})$ where $E$ is a finite ground set and $\mathcal{I} \subseteq 2^E$ is a family of **independent sets** satisfying: (i) $\emptyset \in \mathcal{I}$; (ii) hereditary: $I \in \mathcal{I}, J \subseteq I \Rightarrow J \in \mathcal{I}$; (iii) exchange: $I, J \in \mathcal{I}, |I| < |J| \Rightarrow \exists e \in J \setminus I$ with $I \cup \{e\} \in \mathcal{I}$.

**Examples:** forests in a graph (graphic matroid), linearly independent sets of vectors (vector matroid), matchings... actually matchings form a different structure — matchings in general graphs are *not* a matroid (they form an intersection of two matroids). Sets of size $\le k$ form a uniform matroid.

**Greedy theorem for matroids:** for any weight function $w: E \to \mathbb{R}$, the greedy algorithm that adds the heaviest available element preserving independence produces a maximum-weight basis. This single theorem proves optimality of Kruskal's MST algorithm, the matroid secretary problem's greedy variant, and greedy algorithms for linear matroids.

### 7.2 When greedy fails

The **knapsack problem** ($\max \sum v_i x_i$ s.t. $\sum w_i x_i \le W$, $x_i \in \{0,1\}$) defeats naive greedy: sorting by value/weight ratio and taking items until full can leave capacity wasted; the greedy solution is within factor 2 of optimal (take max of greedy and best single item), and the problem admits an FPTAS via DP on discretized weights. The **coin change** problem shows greedy failing outright: canonical coin systems (1,5,10,25) work greedily, but arbitrary systems do not — deciding the minimum number of coins is itself NP-hard for general denominations.

## 8. Dynamic Programming

### 8.1 Principle of optimality

**Dynamic programming (DP)** applies when an optimal solution contains optimal solutions to subproblems. Formally: if $\text{OPT}(n) = \min_{k} \{c(n,k) + \text{OPT}(g(n,k))\}$ with overlapping subproblems, memoization or tabulation computes $\text{OPT}(n)$ in time proportional to the number of distinct subproblems times work per subproblem.

**Canonical DP problems:**

- **0/1 knapsack:** $\text{DP}[i][w] = \max(\text{DP}[i-1][w], v_i + \text{DP}[i-1][w - w_i])$ — $O(nW)$ time, pseudopolynomial.
- **Longest common subsequence:** $\text{DP}[i][j] = \text{LCS}(i,j)$ with $O(mn)$ time/space.
- **Matrix-chain multiplication:** $O(n^3)$ DP over interval $[i,j]$.
- **Edit distance:** $O(mn)$ DP with three transitions.
- **Bellman–Ford shortest paths:** $O(VE)$ via $n-1$ relaxation rounds — DP over path length.
- **Held–Karp TSP:** $O(n^2 2^n)$ exact algorithm — exponential but the best known for general TSP.

### 8.2 Space-time tradeoffs and meet-in-the-middle

DP can trade space for time via Hirschberg's algorithm (linear-space LCS via divide-and-conquer), and **meet-in-the-middle** splits a problem into two halves whose solutions combine (subset sum: $O(2^{n/2})$ vs. $O(2^n)$ brute force). **Memoization** (top-down) vs. **tabulation** (bottom-up): memoization visits only reachable states; tabulation is iterative and cache-friendly.

## 9. Approximation Algorithms

An algorithm is a **$\rho$-approximation** if its solution value is within factor $\rho$ of optimal (for minimization, $ALG \le \rho \cdot OPT$; for maximization, $ALG \ge OPT/\rho$). A **PTAS** (polynomial-time approximation scheme) achieves $(1+\epsilon)$-approximation for any fixed $\epsilon > 0$ in time polynomial in $n$ (degree may depend on $\epsilon$); an **FPTAS** is polynomial in both $n$ and $1/\epsilon$.

**Classic results:**

- **Vertex cover:** maximal matching gives a 2-approximation — take both endpoints of each matching edge; optimal covers at least one endpoint per edge, so $|ALG| \le 2|OPT|$. Tight: no $(2-\epsilon)$-approximation unless P = NP.
- **Set cover:** greedy by cost-effectiveness gives $H_d \approx \ln d$ where $d$ is max set size; tight.
- **TSP metric:** Christofides' algorithm gives 1.5-approximation via MST + minimum-weight perfect matching on odd-degree vertices.
- **Knapsack:** greedy + best-single-item gives 2-approximation; DP gives exact pseudopolynomial; scaling gives FPTAS.
- **Max-Cut:** random hyperplane rounding of Goemans–Williamson SDP gives 0.878-approximation — optimal assuming the Unique Games Conjecture.

## 10. Local Search and Metaheuristics

When exact algorithms are infeasible, **local search** explores the neighborhood of a solution: start with a feasible solution, repeatedly move to a better neighbor until local optimum. Quality depends on neighborhood structure; escaping local optima uses **simulated annealing** (accept worse moves with probability $e^{-\Delta/T}$, cooling schedule), **tabu search** (forbid recently visited moves), or **genetic algorithms** (population + crossover + mutation). These are heuristics without worst-case guarantees but often excellent in practice — e.g., Lin–Kernighan for TSP holds records on many instances.

## 11. Exercises

8. Prove that the greedy algorithm for activity selection (earliest finish time first) is optimal, using an exchange argument.
9. Show that the graphic matroid's independent sets are forests, and verify the exchange axiom.
10. Prove that matroid greedy produces a maximum-weight *basis* (maximal independent set) — handle the case where greedy ends with a non-maximal independent set.
11. Solve the knapsack instance $W = 50$, items $(w,v) \in \{(10,60),(20,100),(30,120),(40,160),(50,200)\}$ by DP and by greedy; compare.
12. Prove that vertex cover has a 2-approximation via maximal matching, and give a family of graphs where the ratio approaches 2.
13. Implement Bellman–Ford and prove correctness by induction on the number of edges in shortest paths.
14. Show that the LP relaxation of vertex cover ($x_v \in [0,1]$, $x_u + x_v \ge 1$ per edge) has optimum $n/2$ on $K_n$ — the integrality gap is 2.
15. Prove that 3-SAT reduces to vertex cover: construct the graph and show $\phi$ satisfiable iff vertex cover of size $2k$ exists ($k$ = number of clauses).
16. Compute the number of spanning trees of $K_4$ via Kirchhoff's matrix-tree theorem.
17. Prove that the greedy set-cover algorithm achieves $H_n$ approximation by charging each set's cost to the elements it newly covers.
18. Give an example where simulated annealing escapes a local optimum that pure hill-climbing cannot.

## 12. Further Reading

- Vazirani, *Approximation Algorithms* — the standard text.
- Schrijver, *Combinatorial Optimization: Polyhedra and Efficiency* — encyclopedic.
- Cormen et al., *Introduction to Algorithms*, Ch. 15–16 — greedy, DP, amortized.
- Korte & Vygen, *Combinatorial Optimization* — theory + applications.
- Kleinberg & Tardos, *Algorithm Design* — greedy/exchange arguments at accessible level.
- Williamson & Shmoys, *The Design of Approximation Algorithms* — modern treatment including LP rounding and primal-dual methods.

## 13. Network Flows: Optimization on Graphs

The **maximum flow** problem — route as much flow as possible from source $s$ to sink $t$ through a capacitated network — is solvable in polynomial time despite exponential path counts, via the **max-flow min-cut theorem**: max flow equals the capacity of the minimum $s$–$t$ cut. Ford–Fulkerson (augmenting paths) runs in $O(|E| \cdot F)$ where $F$ is max flow value; Edmonds–Karp (BFS augmenting paths) runs in $O(VE^2)$; Dinic's algorithm achieves $O(V^2E)$. Push–relabel and capacity-scaling variants are faster in practice.

**Applications:** bipartite matching (reduce to flow via source–left–right–sink construction), image segmentation (s-t min cut = optimal partition), project scheduling (critical path via max flow on the CPM network), and **minimum-cost flow** (successive shortest paths with potentials handles negative costs via reduced costs — the basis of transportation and assignment algorithms).

The **assignment problem** — match $n$ workers to $n$ jobs minimizing total cost — is a min-cost-flow special case solvable by the Hungarian algorithm in $O(n^3)$, or by LP (the constraint matrix is totally unimodular, so the LP optimum is integral — no branching needed).

## 14. Specific Problem Families

### 14.1 Traveling salesman problem

TSP asks for the shortest Hamiltonian cycle. Exact: Held–Karp DP $O(n^2 2^n)$, branch-and-bound with 1-tree bounds, Concorde (world's best TSP solver, uses LP relaxations + cutting planes + branch-and-cut). Approximation: metric TSP has Christofides 1.5 and recent improvements toward 1.4; general TSP is inapproximable within any constant factor. Practical: Lin–Kernighan–Helsgaun heuristic finds near-optimal tours for millions of cities.

### 14.2 Scheduling problems

- **Single machine, minimize makespan** with release times: NP-hard; list scheduling gives 2-approximation.
- **Job-shop scheduling:** NP-hard; disjunctive-graph formulation + branch-and-bound.
- **Interval scheduling:** weighted interval scheduling solvable by DP in $O(n \log n)$ — sort by finish time, $p(j) = \max(p(j-1), w_j + p(i(j)))$ where $i(j)$ is the last compatible interval.
- **Bin packing:** first-fit decreasing gives $11/9 \cdot OPT + 1$ approximation; NP-hard to approximate within $3/2$ unless P = NP.

### 14.3 Covering and packing

**Set cover** (minimum sets covering universe) is NP-hard with $\ln n$-approximation (greedy). **Vertex cover** is NP-hard but 2-approximable and has a $O(2^k)$ FPT algorithm parameterized by solution size $k$ (kernelization + bounded search tree). **Independent set** on bounded-degree graphs has PTAS; on general graphs is hard to approximate within $n^{1-\epsilon}$. **Maximum satisfiability** (MaxSAT) has approximation algorithms and is a workhorse in formal verification.

## 15. Branch and Bound and Cutting Planes

**Branch-and-bound** systematically partitions the feasible region: solve LP relaxation, if integral stop, else pick a fractional variable $x_j$ and branch on $x_j \le \lfloor x_j^* \rfloor$ vs. $x_j \ge \lceil x_j^* \rceil$. Pruning: discard nodes whose LP bound exceeds incumbent. Worst-case exponential, but with good bounds (LP, Lagrangian, combinatorial) it solves many practical instances.

**Cutting planes** strengthen LP relaxations by adding valid inequalities: e.g., for TSP, subtour elimination constraints $\sum_{e \in \delta(S)} x_e \ge 2$ for all $S \subset V$; for knapsack, cover inequalities $\sum_{i \in C} x_i \le |C| - 1$ for covers $C$. Separation oracles find violated cuts; modern MIP solvers (SCIP, Gurobi) combine cuts + branching + presolving.

**Lagrangian relaxation:** dualize complicating constraints into the objective with multipliers $\lambda$, solve the easier subproblem, adjust $\lambda$ via subgradient optimization — gives lower bounds often tighter than LP for structured problems (e.g., vehicle routing, unit commitment).

## 16. More Exercises

19. Prove that interval scheduling's DP is correct by induction on the number of intervals sorted by finish time.
20. Show that the Hungarian algorithm's $O(n^3)$ bound comes from $n$ phases each costing $O(n^2)$; describe the dual-adjustment step maintaining complementary slackness.
21. Prove the max-flow min-cut theorem: (a) any cut's capacity upper-bounds any flow; (b) the residual-graph reachability set at termination is a cut of equal capacity.
22. Give a reduction from Hamiltonian cycle to TSP: construct a complete graph with distances 1 (edges of $G$) and 2 (non-edges), show TSP tour of length $n$ exists iff Hamiltonian cycle exists.
23. Prove that 0/1 knapsack is weakly NP-hard via reduction from SUBSET SUM, and explain why this implies no pseudopolynomial algorithm exists for SUBSET SUM unless P = NP... precisely: SUBSET SUM has pseudopolynomial DP, so it's weakly NP-hard.
24. Implement a branch-and-bound solver for 0/1 knapsack using the fractional-knapsack bound; analyze when it beats DP.
25. Prove that the greedy algorithm for the *continuous* knapsack (items divisible) is optimal, and construct an example showing it fails for 0/1 knapsack.
26. Show that the LP relaxation of set cover has integrality gap $\ln n$ (or $H_n$) — give the projective-plane construction.
27. Design an FPTAS for knapsack: describe the scaling, prove the error bound, and analyze runtime as a function of $\epsilon$.
28. Prove that first-fit uses at most $2\,OPT$ bins for bin packing, and first-fit-decreasing improves to $11/9\,OPT + 1$ (sketch the proof via weight classification).

## 17. Summary of Techniques

Combinatorial optimization spans exact methods (DP, matroid greedy, network flows, branch-and-bound) and approximation/heuristic methods (greedy with provable ratios, LP rounding, local search, metaheuristics). The key skills are recognizing problem structure — matroid, DP-optimal-substructure, flow, or LP-roundable — and choosing the algorithm with matching guarantees. NP-hardness results tell us when to stop searching for exact algorithms and switch to approximation, parameterized complexity, or heuristics.

This completes the extended treatment of combinatorial optimization.

For deeper treatment of specific problem families, consult the references in §12.

Modern solvers combine all of these techniques; understanding the underlying theory is essential for modeling real problems correctly.

Practice with the exercises above to build intuition for which technique applies.

End of file.

The theory continues to evolve with new approximation algorithms and parameterized complexity results.

Review the exercises and further reading for additional practice.

These notes cover the essential foundations for practical optimization modeling and algorithm design.

Happy optimizing.
