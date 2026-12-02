---
id: dm-graph-theory
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Graph Theory: Fundamentals and Algorithms"
domain: discrete_mathematics
subdomain: graph_theory
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "Graph theory fundamentals: definitions, graph representations, traversal algorithms (BFS, DFS), shortest paths, connectivity, Euler and Hamiltonian paths, coloring, and applications in networks and computing."
keywords: [graph theory, graphs, BFS, DFS, shortest path, connectivity, Euler path, Hamiltonian path, graph coloring]
sources: [Bondy & Murty "Graph Theory", Diestel "Graph Theory", Cormen "Introduction to Algorithms"]
related: [dm-trees, dm-relations-functions, eq-handshake-lemma]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/03_DISCRETE_MATHEMATICS/06_graph_theory.md
document_type: document
last_reviewed: 2026-11-24
---

# Graph Theory: Fundamentals and Algorithms

## 1. Definitions

A **graph** $G = (V, E)$ consists of:
- $V$: finite set of **vertices** (nodes)
- $E$: set of **edges** (connections between vertices)

### Types of graphs

- **Undirected graph**: edges are unordered pairs $\{u, v\}$
- **Directed graph (digraph)**: edges are ordered pairs $(u, v)$
- **Weighted graph**: edges have weights (costs, distances)
- **Simple graph**: no self-loops, no multiple edges
- **Multigraph**: allows multiple edges between same vertices
- **Complete graph** $K_n$: every pair of vertices connected

### Graph terminology

- **Degree** $\deg(v)$: number of edges incident to $v$
- **Path**: sequence of vertices $v_0, v_1, \ldots, v_k$ with edges $(v_i, v_{i+1})$
- **Cycle**: path that starts and ends at same vertex
- **Connected**: there's a path between every pair of vertices
- **Component**: maximal connected subgraph
- **Bipartite**: vertices partitioned into two sets, edges only between sets
- **Tree**: connected acyclic graph

## 2. Representations

### Adjacency matrix

$A[i][j] = 1$ if edge $(i, j)$ exists, else $0$. Space: $O(|V|^2)$. Fast edge lookup $O(1)$, slow neighbor iteration $O(|V|)$.

### Adjacency list

For each vertex, list its neighbors. Space: $O(|V| + |E|)$. Fast neighbor iteration, slower edge lookup.

### Edge list

List of all edges $(u, v)$. Space: $O(|E|)$. Simple but slow for most operations.

**Choice**: adjacency list for sparse graphs (most real graphs), adjacency matrix for dense graphs or fast edge queries.

## 3. Traversal algorithms

### Breadth-First Search (BFS)

Explores graph level by level, using a queue:
1. Start at source $s$, mark visited, enqueue
2. While queue not empty: dequeue $u$, for each unvisited neighbor $v$: mark, enqueue
3. Record parent pointers for path reconstruction

**Time**: $O(|V| + |E|)$ — each vertex visited once, each edge examined once.

**Applications**: shortest path in unweighted graphs, connected components, bipartite checking.

### Depth-First Search (DFS)

Explores as deep as possible before backtracking, using a stack (or recursion):
1. Start at $s$, mark visited
2. For each unvisited neighbor $v$: recursively DFS($v$)
3. On return, explore next neighbor

**Time**: $O(|V| + |E|)$.

**Applications**: topological sort, cycle detection, strongly connected components, articulation points, bridges.

## 4. Shortest paths

### Unweighted: BFS

BFS finds shortest path in unweighted graphs by exploring level by level.

### Weighted: Dijkstra's algorithm

For non-negative weights:
1. Initialize distances: $d[s] = 0$, others $= \infty$
2. Priority queue of (distance, vertex)
3. Extract min-distance vertex $u$, relax edges: $d[v] = \min(d[v], d[u] + w(u,v))$
4. Repeat until queue empty

**Time**: $O((|V| + |E|) \log |V|)$ with binary heap.

**Correctness**: greedy — always extends shortest known path. Fails with negative weights (use Bellman-Ford).

### Bellman-Ford

Handles negative weights (but not negative cycles):
1. Initialize $d[s] = 0$, others $= \infty$
2. Relax all edges $|V| - 1$ times
3. If any relaxation possible on $|V|$-th iteration, negative cycle exists

**Time**: $O(|V||E|)$.

### Floyd-Warshall

All-pairs shortest paths: $O(|V|^3)$.

## 5. Connectivity

### Connected components

Find all connected components via BFS/DFS: $O(|V| + |E|)$.

### Strongly connected components (directed)

A digraph is **strongly connected** if there's a path between every pair. Find SCCs via:
- **Tarjan's algorithm**: single DFS with low-link values, $O(|V| + |E|)$
- **Kosaraju's algorithm**: two DFS passes (on $G$ and $G^T$), $O(|V| + |E|)$

### Articulation points and bridges

- **Articulation point**: vertex whose removal disconnects graph
- **Bridge**: edge whose removal disconnects graph

Found via DFS with low-link values: $O(|V| + |E|)$.

## 6. Euler and Hamiltonian paths

### Euler path/circuit

**Euler circuit**: closed walk visiting every edge exactly once.
**Euler path**: open walk visiting every edge exactly once.

**Theorem (Euler, 1736)**: A connected undirected graph has an Euler circuit iff every vertex has even degree. Has an Euler path iff exactly 0 or 2 vertices have odd degree.

**Algorithm**: Hierholzer's algorithm — $O(|V| + |E|)$.

**Application**: the Königsberg bridge problem — Euler's solution founded graph theory.

### Hamiltonian path/circuit

**Hamiltonian circuit**: cycle visiting every vertex exactly once.
**Hamiltonian path**: path visiting every vertex exactly once.

**NP-complete**: no known polynomial algorithm; must use backtracking, dynamic programming ($O(2^n n^2)$), or heuristics.

**Sufficient conditions**:
- **Dirac's theorem**: if $\delta(G) \geq n/2$, Hamiltonian circuit exists
- **Ore's theorem**: if $\deg(u) + \deg(v) \geq n$ for all non-adjacent $u, v$, Hamiltonian circuit exists

## 7. Graph coloring

A **proper coloring** assigns colors to vertices so no two adjacent vertices share a color. The **chromatic number** $\chi(G)$ is the minimum number of colors needed.

### Properties
- $\chi(G) \geq \omega(G)$ (clique number — largest clique)
- $\chi(G) \leq \Delta(G) + 1$ (max degree + 1, greedy bound)
- $\chi(G) \leq |V|$ trivially

### NP-completeness

Deciding if $\chi(G) \leq k$ is NP-complete for $k \geq 3$. For $k = 2$ (bipartite check) it's polynomial.

### Applications
- **Register allocation**: color interference graph
- **Scheduling**: color time slots
- **Map coloring**: four-color theorem ($\chi \leq 4$ for planar graphs)

## 8. Special graphs

### Trees
See `dm-trees.md` for detailed treatment.

### Bipartite graphs

Vertices partition into $U, V$; edges only between $U$ and $V$. Characterized by: no odd cycles. Perfect matching via Hopcroft-Karp: $O(\sqrt{|V|} |E|)$.

### Planar graphs

Embeddable in plane without edge crossings. **Euler's formula**: $|V| - |E| + |F| = 2$ (connected planar). Max edges: $|E| \leq 3|V| - 6$.

### Regular graphs

All vertices have same degree $k$: $k$-regular. Examples: cycles ($C_n$), complete graphs ($K_n$), hypercubes ($Q_n$).

## 9. Applications

### Computer networks

- **Topology**: network graphs model connections
- **Routing**: shortest path algorithms (Dijkstra, Bellman-Ford)
- **Network design**: spanning trees, connectivity

### Social networks

- **Friendship graphs**: vertices = people, edges = friendships
- **Influence propagation**: information spread via graph traversal
- **Community detection**: clustering algorithms

### Biology

- **Protein interaction networks**: vertices = proteins, edges = interactions
- **Phylogenetic trees**: evolutionary relationships
- **Neural networks**: artificial neural networks as layered graphs

### VLSI design

- **Circuit graphs**: logic gates as vertices, wires as edges
- **Placement and routing**: graph partitioning, shortest paths

## 10. Proofs of the central theorems

### Handshake lemma (revisited)

$\sum_v \deg(v) = 2|E|$ — proved by double counting incidences. Immediate corollary: the number of odd-degree vertices is even, which is why every Eulerian trail requires 0 or 2 odd vertices.

### Euler's theorem, proved

**Theorem.** A connected graph $G$ has an Euler circuit iff every vertex has even degree.

**Proof.** ($\Rightarrow$) An Euler circuit enters and leaves each vertex equally often, so each visit contributes 2 to the degree; the start=end vertex is entered once and left once per circuit. ($\Leftarrow$) Induction on $|E|$. If all degrees are even and $G$ is connected with edges, follow edges without reusing them until returning to the start (possible since every entered vertex has an unused exit edge). This yields a closed trail $C$. If $C$ uses all edges, done. Otherwise, since $G$ is connected there is a vertex $v$ on $C$ incident to an unused edge; from $v$ follow unused edges — again must return to $v$ (all degrees even in the remaining graph) — producing a second closed trail $C'$. Splice $C'$ into $C$ at $v$. Repeat; each splice strictly increases edges covered, so the process terminates with an Euler circuit. $\square$

The same argument shows: exactly two odd-degree vertices $s, t$ gives an Euler *path* from $s$ to $t$ (add a dummy edge $st$, apply the circuit case).

### Dijkstra's correctness, sketched

**Theorem.** When Dijkstra's algorithm extracts vertex $u$ from the priority queue, $d[u]$ equals the true shortest-path distance $\delta(s,u)$ — provided all edge weights are non-negative.

**Proof sketch.** Induction on extraction order. Suppose the claim holds for all previously extracted vertices. Let $P$ be a shortest $s$–$u$ path and let $v$ be the last vertex on $P$ not yet extracted (the predecessor of the first extracted segment). Every vertex on $P$ before $v$ has been extracted with correct distance, so when $v$'s edges were relaxed, $d[u]$ was set to at most $\delta(s,v) + w(v,u) = \delta(s,u)$. Any other candidate distance in the queue corresponds to a path through an unextracted vertex $x$; its tentative distance is $\ge d[x] + w(x,u) \ge \delta(s,x) + 0 \ge$ ... the non-negativity of weights ensures no unextracted vertex can later offer a *smaller* distance than $\delta(s,u)$, because any path to $u$ through unextracted vertices has length at least the minimum tentative distance in the queue, which is $\ge \delta(s,u)$ by the inductive bound. Hence $d[u] = \delta(s,u)$. $\square$

The non-negativity hypothesis is essential: with a negative edge, an already-extracted vertex's distance can later improve, breaking the greedy invariant. This is exactly why Bellman-Ford exists.

### BFS layering

BFS assigns each vertex a **level** = distance from source. The key invariant: when $v$ is first discovered from $u$ at level $\ell$, $d[v] = \ell + 1$ is minimal because any shorter path would have discovered $v$ earlier (all vertices at level $\le \ell$ are processed before level $\ell+1$ vertices are enqueued). This gives shortest paths in unweighted graphs *and* the basis for bipartite checking: a graph is bipartite iff BFS 2-colors it without conflict — conflicts can only occur within a level or between adjacent levels.

## 11. Minimum spanning trees and matching

### Minimum spanning trees

A **spanning tree** of a connected weighted graph is a connected acyclic subgraph containing all vertices; a **minimum spanning tree (MST)** minimizes total weight.

**Kruskal's algorithm**: sort edges by weight; add each edge if it doesn't form a cycle (union–find). **Correctness**: the cut property — for any cut of the graph, the minimum-weight crossing edge belongs to some MST; Kruskal's greedy choice is always safe because the heaviest edge ever rejected is the unique maximum on its cycle (cycle property: the heaviest edge of any cycle is excluded from some MST). Time: $O(|E| \log |E|)$ with sorting + near-constant union–find.

**Prim's algorithm**: grow the tree from a vertex, always adding the minimum-weight edge crossing the cut (tree vs. non-tree). Time: $O(|E| \log |V|)$ with a heap. Both are instances of the **greedy paradigm** justified by the cut/cycle properties — the same machinery behind Huffman coding and matroid theory.

### Bipartite matching and Hall's theorem

A **matching** pairs each vertex of $U$ with a distinct vertex of $V$ in a bipartite graph. Maximum matching is found by **augmenting paths** (Hungarian-style BFS/DFS, Hopcroft–Karp $O(\sqrt{|V|}|E|)$).

**Theorem (Hall, 1935).** A bipartite graph $G = (U \cup V, E)$ has a matching saturating $U$ iff for every $S \subseteq U$, $|N(S)| \ge |S|$ (Hall's condition), where $N(S)$ is the neighborhood of $S$.

**Proof sketch.** ($\Rightarrow$) Each $s \in S$ is matched to a distinct vertex in $N(S)$, so $|N(S)| \ge |S|$. ($\Leftarrow$) Induction on $|U|$: if some $S \subsetneq U$ has $|N(S)| = |S|$ (a "tight" set), match $S$ to $N(S)$ (induction on the induced subgraph — Hall's condition is inherited) and recurse on $U \setminus S$. If no tight set exists, pick any $u$, match it to a neighbor $v$, delete both, and verify Hall's condition still holds: for any $S \subseteq U \setminus \{u\}$, $N'(S) = N(S) \setminus \{v\}$ has size $\ge |S| + 1 - 1 = |S|$. $\square$

Hall's theorem is the combinatorial backbone of scheduling (assigning tasks to machines), stable marriage generalizations, and system-of-distinct-representatives problems — e.g., "does every subset of $k$ courses have at least $k$ distinct available time slots?"

## 12. Applications deepened and exercises

### Algorithmic applications

- **PageRank**: the web graph's link structure; the stationary distribution of the random-surfer Markov chain is computed by power iteration — graph spectrum meets probability.
- **Community detection**: Louvain modularity maximization, label propagation — all graph algorithms.
- **Shortest-path in road networks**: contraction hierarchies (used by OSRM/GraphHopper) preprocess the graph to answer queries in microseconds — a hierarchical graph decomposition.
- **Dependency graphs**: build systems (make, Bazel), package managers, and task schedulers are DAG reachability problems; topological sort gives a valid execution order.
- **SAT/SMT encodings**: graph problems (clique, coloring, Hamiltonian) encode to SAT for solver-based approaches.

### Exercises

1. Prove that every tree on $n \ge 2$ vertices has at least two leaves (degree-1 vertices) — use the handshake lemma and $\sum \deg = 2n - 2$.
2. Show that a graph is bipartite iff it has no odd cycle. (Hint: BFS 2-coloring; a conflict yields an odd cycle.)
3. Implement (describe) Hierholzer's algorithm for Euler circuits and argue its $O(|V| + |E|)$ running time.
4. Prove Dirac's theorem: if $\delta(G) \ge n/2$ then $G$ is Hamiltonian. (Standard approach: take a longest path $P = v_1 \ldots v_k$; show $k = n$ using degree arguments on $v_1, v_k$.)
5. Show that Dijkstra's algorithm fails on graphs with negative edges by giving a concrete counterexample.
6. Use Hall's theorem to prove that any $k$-regular bipartite graph has a perfect matching.
7. Compute the chromatic number of the Petersen graph and prove your answer (it is 3; the lower bound uses an odd cycle, the upper bound requires exhibiting a 3-coloring).

## 13. Spectral graph theory, expanders, and beyond

### The adjacency and Laplacian matrices

The **adjacency matrix** $A$ of a graph has eigenvalues $\lambda_1 \ge \cdots \ge \lambda_n$; for a $d$-regular graph, $\lambda_1 = d$ with eigenvector $\mathbf{1}$. The **Laplacian** $L = D - A$ (degree matrix minus adjacency) has eigenvalues $0 = \mu_1 \le \mu_2 \le \cdots \le \mu_n$; $\mu_2 > 0$ iff the graph is connected (algebraic connectivity, Fiedler 1973). The Laplacian governs:

- **Spectral clustering**: the eigenvectors of $L$ (or normalized $L_{\text{sym}} = D^{-1/2} L D^{-1/2}$) embed vertices so that communities separate — the basis of spectral partitioning used in VLSI placement and image segmentation.
- **Random walks**: the stationary distribution and mixing time are controlled by the spectral gap $1 - \lambda_2/d$ of the random-walk matrix.
- **Expander graphs**: $d$-regular graphs with $\mu_2$ bounded away from $0$ — sparse yet extremely well-connected; explicit constructions (Margulis, Lubotzky–Phillips–Sarnak Ramanujan graphs) power pseudorandomness in derandomization, error-correcting codes, and CS theory.

### Planar graphs and coloring deeper

**Euler's formula** $|V| - |E| + |F| = 2$ implies $|E| \le 3|V| - 6$ for simple planar graphs (each face has ≥3 edges, each edge borders ≤2 faces: $2|E| \ge 3|F|$). This bound immediately proves $K_5$ and $K_{3,3}$ nonplanar — the two forbidden minors of Wagner's theorem: a graph is planar iff it contains neither $K_5$ nor $K_{3,3}$ as a minor.

The **four-color theorem** (Appel–Haken 1976, simplified by Robertson–Sanders–Seymour–Thomas 1996) states every planar graph has $\chi \le 4$; the proof is a computer-assisted case analysis of ~1,936 unavoidable configurations — a landmark of "proof by exhaustive computer check," philosophically debated ever since.

**Brooks' theorem**: a connected graph has $\chi \le \Delta$ unless it is a complete graph or an odd cycle (which need $\Delta + 1$). The proof is a greedy recoloring argument: take a longest path, order vertices by decreasing distance-to-end, and greedily color — the only obstruction is a vertex seeing all $\Delta$ colors, handled by Kempe-chain swaps (exchanging two colors in a connected component of the subgraph induced by those colors).

### Further CS applications

- **PageRank** again: eigenvector centrality on the web graph.
- **Graph neural networks**: message passing = graph traversal; spectral GNNs use Laplacian eigenvectors as positional encodings.
- **Knowledge graphs**: RDF/OWL triples form labeled graphs; reasoning = reachability queries.
- **Compiler dataflow analysis**: control-flow graphs; reaching definitions, live variables = graph reachability fixed points (solved by worklist iteration = chaotic iteration on a finite lattice).
- **Load balancing / consistent hashing**: ring graphs and virtual nodes.

### Exercises (continued)

8. Prove that a tree is bipartite, and that every connected bipartite graph has a unique bipartition up to swapping sides (unless it has one vertex).
9. Show that $K_{3,3}$ is nonplanar using Euler's formula; then state Wagner's theorem.
10. Compute all eigenvalues of the path graph $P_3$'s adjacency matrix and interpret $\mu_2$ of its Laplacian.
11. Prove that a graph with minimum degree $\delta \ge 2$ contains a cycle, and that every graph with average degree $> 2k$ contains a subgraph of minimum degree $> k$ (used in extremal graph theory).
12. Describe how Kruskal's algorithm uses union–find and argue total time $O(|E| \log |E|)$.
13. Show that the number of spanning trees of $K_n$ is $n^{n-2}$ (Cayley's formula) — outline the proof via Prüfer sequences: trees on $[n]$ biject with sequences of length $n-2$ over $[n]$.
14. Prove that a graph is $k$-colorable iff its vertices can be ordered so that each vertex has at most $k-1$ earlier neighbors (degeneracy ordering) — and deduce that every planar graph is 5-colorable by Euler's formula ($|E| \le 3|V|-6$ implies a vertex of degree $\le 5$).
15. Show that the number of edges in a triangle-free graph on $n$ vertices is at most $\lfloor n^2/4 \rfloor$ (Turán's theorem for $K_3$) via the inequality $\sum_{v} \binom{\deg v}{2} \le \binom{n}{2}$ counting cherries.
16. Prove that every connected graph on $n$ vertices has a spanning tree, and that the number of spanning trees of a cycle $C_n$ is exactly $n$ (each spanning tree deletes one edge).

## 14. Summary

Graph theory provides the mathematical foundation for modeling relationships and connections. Graphs represent networks, hierarchies, and complex systems; algorithms (BFS, DFS, Dijkstra) solve fundamental problems (connectivity, shortest paths, traversal); and theorems (Euler, Hamiltonian, coloring) characterize what's possible. Graph theory is essential for computer networks, social networks, biology, VLSI design, and any domain involving interconnected entities.
