---
id: cc-10-parameterized-complexity
title: "Parameterized Complexity: FPT, W-Hierarchy, and Kernelization"
domain: "Computational Complexity"
subdomain: "Parameterized Complexity"
abstract: "This treatise develops parameterized complexity, fixed-parameter tractability, the W-hierarchy, kernelization, and parameterized reductions. It explains how structural parameters refine NP-hardness and enable efficient algorithms for restricted instances."
keywords: ["parameterized complexity", "FPT", "W-hierarchy", "kernelization", "parameterized reduction", "treewidth", "vertex cover", "clique"]
agent: "agent_theory_expand"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.3"
status: "DRAFT COMPLETE"
sources: ["Downey and Fellows", "Cygan et al., Parameterized Algorithms", "Flum and Grohe"]
evidence_class: "mathematically_proven"
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/08_COMPUTATIONAL_COMPLEXITY/10_parameterized_complexity.md
document_type: document
last_reviewed: 2026-11-25
---

# Parameterized Complexity: FPT, W-Hierarchy, and Kernelization"

## 1. Beyond input size

Classical complexity measures running time as a function of input size \(n\). Parameterized complexity refines this by measuring running time as a function of both input size and a parameter \(k\), such as solution size, treewidth, or number of colors. A problem is fixed-parameter tractable (FPT) if it can be solved in \(f(k)n^{O(1)}\) time, where \(f\) may be exponential or worse but is independent of \(n\).

This framework distinguishes problems that are hard in general but easy for small parameters. Vertex cover is NP-complete, but it is FPT parameterized by solution size \(k\) via bounded search or kernelization.

## 2. Parameterized problems and reductions

A parameterized problem is a language \(L\subseteq\Sigma^*\times\mathbb N\), where the second component is the parameter. An algorithm is FPT if its running time is \(f(k)n^{O(1)}\).

A parameterized reduction from \((A,k_A)\) to \((B,k_B)\) is a computable function that maps instances and parameters such that:

- \((x,k_A)\in A\iff (x',k_B)\in B\);
- \(k_B\le g(k_A)\) for some computable \(g\);
- the reduction runs in \(f(k_A)n^{O(1)}\) time.

Parameterized reductions preserve FPT: if \(A\) reduces to \(B\) and \(B\) is FPT, then \(A\) is FPT.

## 3. The W-hierarchy

The W-hierarchy is a hierarchy of parameterized intractability classes. \(W[1]\) is the class of problems reducible to weighted satisfiability or clique parameterized by solution size. \(W[2]\), \(W[3]\), etc., contain increasingly hard problems.

Clique parameterized by \(k\) is W[1]-complete. Dominating set parameterized by \(k\) is W[2]-complete. These completeness results suggest that these problems are unlikely to be FPT unless FPT=W[1].

## 4. Kernelization

A kernelization algorithm reduces an instance \((x,k)\) to an equivalent instance \((x',k')\) of size bounded by a function of \(k\). If the kernel size is polynomial in \(k\), the problem has a polynomial kernel. Kernelization is closely related to FPT: a problem is FPT iff it has a kernelization algorithm, though the kernel may be large.

Polynomial kernels are desirable because they compress the problem to a small equivalent instance. Some problems have polynomial kernels, others only exponential kernels, and some are unlikely to have polynomial kernels under complexity assumptions.

## 5. Examples

### Vertex cover

Vertex cover asks for a set of \(k\) vertices covering all edges. It is FPT parameterized by \(k\) via bounded search: either include a vertex in the cover or one of its neighbors must be included, giving a \(2^k\) branching algorithm. It also has a kernel of size \(O(k^2)\) via crown decomposition.

### Clique

Clique parameterized by \(k\) is W[1]-complete. No known algorithm runs in \(f(k)n^{O(1)}\) time, and it is unlikely to be FPT. However, clique is FPT parameterized by treewidth or by the size of the largest clique in a different parameterization.

### Treewidth

Many graph problems are FPT parameterized by treewidth. Dynamic programming on tree decompositions solves problems in time \(f(\mathrm{tw})n\), where \(\mathrm{tw}\) is treewidth. This is efficient for graphs with small treewidth, such as trees, series-parallel graphs, and many real-world networks.

## 6. Structural parameters

Parameters can be structural (treewidth, pathwidth, genus), solution-based (vertex cover size, clique size), or instance-based (number of variables, number of clauses). Different parameters capture different sources of hardness.

For example, SAT is NP-complete in general but FPT parameterized by the number of variables or clauses if the parameter is large enough. 3-SAT is FPT parameterized by treewidth of the incidence graph.

## 7. Practical implications

Parameterized algorithms are useful when the parameter is small in practice. Many real-world problems have small treewidth, small vertex cover, or few colors. Parameterized complexity helps identify which parameters make problems tractable.

Kernelization can be used as a preprocessing step: reduce the instance to a small kernel, then solve it with a brute-force or heuristic algorithm.

## 8. Limitations

Parameterized complexity does not eliminate NP-hardness; it only identifies tractable fragments. W-hardness suggests that a problem is unlikely to be FPT, but does not prove it. Kernelization lower bounds rely on complexity assumptions.

## 9. Detailed FPT definition

A parameterized problem is a language \(L\subseteq\Sigma^*\times\mathbb N\), where the second component is the parameter. An algorithm is fixed-parameter tractable (FPT) if its running time is \(f(k)n^{O(1)}\), where \(f\) may be exponential or worse but is independent of \(n\).

This framework distinguishes problems that are hard in general but easy for small parameters. Vertex cover is NP-complete, but it is FPT parameterized by solution size \(k\) via bounded search or kernelization.

## 10. Detailed parameterized reductions

A parameterized reduction from \((A,k_A)\) to \((B,k_B)\) is a computable function that maps instances and parameters such that:

- \((x,k_A)\in A\iff (x',k_B)\in B\);
- \(k_B\le g(k_A)\) for some computable \(g\);
- the reduction runs in \(f(k_A)n^{O(1)}\) time.

Parameterized reductions preserve FPT: if \(A\) reduces to \(B\) and \(B\) is FPT, then \(A\) is FPT.

## 11. Detailed W-hierarchy

The W-hierarchy is a hierarchy of parameterized intractability classes. \(W[1]\) is the class of problems reducible to weighted satisfiability or clique parameterized by solution size. \(W[2]\), \(W[3]\), etc., contain increasingly hard problems.

Clique parameterized by \(k\) is W[1]-complete. Dominating set parameterized by \(k\) is W[2]-complete. These completeness results suggest that these problems are unlikely to be FPT unless FPT=W[1].

## 12. Detailed kernelization

A kernelization algorithm reduces an instance \((x,k)\) to an equivalent instance \((x',k')\) of size bounded by a function of \(k\). If the kernel size is polynomial in \(k\), the problem has a polynomial kernel.

Kernelization is closely related to FPT: a problem is FPT iff it has a kernelization algorithm, though the kernel may be large. Polynomial kernels are desirable because they compress the problem to a small equivalent instance.

## 13. Detailed examples

### 13.1 Vertex cover

Vertex cover asks for a set of \(k\) vertices covering all edges. It is FPT parameterized by \(k\) via bounded search: either include a vertex in the cover or one of its neighbors must be included, giving a \(2^k\) branching algorithm. It also has a kernel of size \(O(k^2)\) via crown decomposition.

### 13.2 Clique

Clique parameterized by \(k\) is W[1]-complete. No known algorithm runs in \(f(k)n^{O(1)}\) time, and it is unlikely to be FPT. However, clique is FPT parameterized by treewidth or by the size of the largest clique in a different parameterization.

### 13.3 Treewidth

Many graph problems are FPT parameterized by treewidth. Dynamic programming on tree decompositions solves problems in time \(f(\mathrm{tw})n\), where \(\mathrm{tw}\) is treewidth. This is efficient for graphs with small treewidth, such as trees, series-parallel graphs, and many real-world networks.

## 14. Structural parameters

Parameters can be structural (treewidth, pathwidth, genus), solution-based (vertex cover size, clique size), or instance-based (number of variables, number of clauses). Different parameters capture different sources of hardness.

For example, SAT is NP-complete in general but FPT parameterized by the number of variables or clauses if the parameter is large enough. 3-SAT is FPT parameterized by treewidth of the incidence graph.

## 15. Practical implications

Parameterized algorithms are useful when the parameter is small in practice. Many real-world problems have small treewidth, small vertex cover, or few colors. Parameterized complexity helps identify which parameters make problems tractable.

Kernelization can be used as a preprocessing step: reduce the instance to a small kernel, then solve it with a brute-force or heuristic algorithm.

## 16. Limitations

Parameterized complexity does not eliminate NP-hardness; it only identifies tractable fragments. W-hardness suggests that a problem is unlikely to be FPT, but does not prove it. Kernelization lower bounds rely on complexity assumptions.

## 9. Summary

Parameterized complexity measures running time in terms of input size and a parameter. FPT problems are solvable in \(f(k)n^{O(1)}\) time; W-hard problems are unlikely to be FPT. Kernelization reduces instances to small equivalent kernels. Structural parameters such as treewidth enable efficient algorithms for many NP-hard problems. Parameterized complexity refines classical NP-hardness and guides algorithm design for restricted instances.

## Appendix A: Fixed-parameter tractability (FPT)

A parameterized problem \((L,\kappa)\) is **fixed-parameter tractable (FPT)** if it can be solved in time \(f(k)\cdot n^{O(1)}\), where \(k=\kappa(x)\) is the parameter and \(f\) is any computable function.

FPT means the exponential dependence is confined to the parameter, not the input size. Examples:

- **Vertex Cover:** solvable in \(O(2^k n)\) time parameterized by solution size \(k\).
- **Clique:** solvable in \(O(2^k n^{O(1)})\) parameterized by clique size.
- **3-SAT:** solvable in \(O(2^k n)\) parameterized by number of variables \(k\).
- **Treewidth problems:** many graph problems are FPT parameterized by treewidth.

FPT problems are "tractable" when the parameter is small, even if the problem is NP-hard in general. This is crucial for real-world instances where structure (small treewidth, small vertex cover) makes the problem easy.

## Appendix B: The W-hierarchy and W-hardness

The W-hierarchy classifies parameterized problems by their reducibility:

- **W[1]** contains problems like Clique parameterized by size, Dominating Set parameterized by size.
- **W[2]** contains Dominating Set, Set Cover.
- **W[P]** contains problems solvable by nondeterministic Turing machines in \(f(k)\cdot n^{O(1)}\) time with at most \(k\log n\) nondeterministic steps.

A problem is **W-hard** if every problem in W[t] reduces to it; it is **W[1]-hard** if every W[1] problem reduces to it. W[1]-hard problems are unlikely to be FPT unless FPT=W[1], which is widely believed false.

The hierarchy is analogous to NP-completeness but parameterized: just as NP-complete problems are hard in general, W-hard problems are hard for parameterized algorithms.

## Appendix C: Kernelization

A **kernel** for a parameterized problem is a polynomial-time algorithm that reduces any instance \((x,k)\) to an equivalent instance \((x',k')\) with \(|x'|\le g(k)\). If a problem has a kernel of size \(g(k)\), it can be solved by brute force on the kernel in time \(f(k)\), proving FPT.

**Kernelization lower bounds:** Some problems do not have kernels of certain sizes unless complexity assumptions fail. For example, Clique parameterized by vertex cover has no polynomial kernel unless NP⊆coNP/poly.

Kernelization is both a theoretical tool (proving FPT) and a practical preprocessing technique: reduce the instance, then solve the smaller kernel with any algorithm.

## Appendix D: Structural parameters

Parameters can be:

- **Solution-based:** clique size, vertex cover size, dominating set size.
- **Structural:** treewidth, pathwidth, genus, feedback vertex set.
- **Instance-based:** number of variables, number of clauses, alphabet size.

Different parameters capture different sources of hardness. For example, SAT is NP-complete in general but FPT parameterized by treewidth of the incidence graph (using dynamic programming on tree decompositions).

## Appendix E: Exercises

1. Define FPT and give two examples of FPT problems with their running times.
2. Explain the W-hierarchy and why W[1]-hard problems are unlikely to be FPT.
3. Describe kernelization and prove that kernelization implies FPT.
4. Give an example of a problem that is NP-hard but FPT parameterized by some parameter.
5. Explain the difference between solution-based and structural parameters.
6. Research one parameterized algorithm (e.g., for Vertex Cover or Treewidth) and describe its technique.
7. Discuss the relationship between parameterized complexity and classical NP-completeness.

## Appendix F: A branching algorithm for Vertex Cover in detail

Recall the problem: given a graph \(G=(V,E)\) and integer \(k\), decide whether \(G\) has a vertex cover of size at most \(k\). The classical bounded-search algorithm works as follows.

**Algorithm VC(G, k):**
1. If \(k=0\), accept iff \(E=\varnothing\).
2. If \(|E|>k\cdot\Delta\) fails trivially — more precisely, if the graph has more than \(k\cdot n\) edges or some simple bound is exceeded, apply reduction rules (below).
3. Pick any edge \(\{u,v\}\). Every vertex cover must contain \(u\) or \(v\) (or both). Branch:
   - Recurse on \(G-u\) with \(k-1\);
   - Recurse on \(G-v\) with \(k-1\).
4. Accept if either branch accepts.

**Correctness.** If \(C\) is a vertex cover, then for edge \(\{u,v\}\) at least one of \(u,v\in C\). Removing that vertex from \(C\) gives a vertex cover of \(G-u\) (or \(G-v\)) of size \(k-1\). Conversely, any cover of the reduced graph plus the removed vertex covers \(G\). The search tree has branching factor 2 and depth at most \(k\), so the running time is \(O(2^k\cdot n^{O(1)})\) — FPT.

**Reduction rules** shrink the instance before branching:
- If a vertex \(v\) has degree 0, delete it (it covers nothing).
- If a vertex \(v\) has degree 1 with neighbor \(u\), include \(u\) in the cover and delete \(u\) and \(v\) — there is always an optimal cover containing \(u\) rather than \(v\) (exchange argument).
- If two vertices \(u,v\) have \(N[v]\subseteq N[u]\), delete \(v\) — any cover using \(v\) can swap in \(u\).
- Kernelization via crown decomposition yields an equivalent instance with \(O(k^2)\) vertices: if the graph has a crown (a set \(C\) of vertices whose neighborhood \(H=N(C)\) satisfies \(|H|<|C|\) with a matching saturating \(H\)), then \(H\) must appear in some minimum cover, so one can delete \(C\cup H\) and reduce \(k\) by \(|H|\).

## Appendix G: Dynamic programming on tree decompositions

Treewidth gives a generic FPT algorithm for a huge class of problems. A tree decomposition of \(G\) is a tree \(T\) whose nodes are bags \(B_t\subseteq V\), covering every vertex and every edge, with the running-intersection property (bags containing a vertex form a connected subtree). Width is \(\max_t |B_t|-1\); treewidth \(\mathrm{tw}(G)\) is the minimum width.

**Nice tree decomposition.** For algorithms it is convenient to use a nice decomposition: a rooted binary tree with introduce, forget, join, and leaf nodes. Each node \(t\) has a bag \(B_t\); we compute a table \(\mathrm{DP}_t\) indexed by partial solutions on \(B_t\).

For Vertex Cover: \(\mathrm{DP}_t[S]\) for \(S\subseteq B_t\) equals the minimum size of a vertex cover of the subgraph induced by vertices "forgotten" below \(t\), restricted to contain \(S\cap B_t\) as cover vertices on the boundary. Transitions:
- **Introduce vertex \(v\):** if \(v\in S\) keep the table; if \(v\notin S\), require all already-introduced neighbors of \(v\) to be in \(S\).
- **Forget vertex \(v\):** take the minimum over both choices of \(v\) in/out of the cover.
- **Join:** take the minimum over pairs of entries that agree on the bag.

Since each bag has at most \(\mathrm{tw}+1\) vertices, there are at most \(2^{\mathrm{tw}+1}\) table entries per node, and the total running time is \(O(2^{\mathrm{tw}}\cdot n)\). The same framework solves Independent Set, Dominating Set, Hamiltonian Path, and many other problems in \(f(\mathrm{tw})\cdot n\) time — this is the engine behind the claim that "everything is FPT in treewidth."

**Computing treewidth itself** is NP-hard, but a tree decomposition of width at most \(3\,\mathrm{tw}\) can be found in polynomial time (Bodlaender's algorithm gives width \(\le\mathrm{tw}+1\) in linear FPT time). For practical preprocessing, heuristic decompositions suffice.

## Appendix H: Color-coding — an FPT technique for paths

Color-coding solves the \(k\)-Path problem: find a simple path on \(k\) vertices in a directed graph. The idea is randomization plus dynamic programming:

1. Randomly color each vertex with one of \(k\) colors.
2. A path is "colorful" if all its vertices have distinct colors. Any \(k\)-vertex path is colorful with probability \(k!/k^k\ge e^{-k}\).
3. Find a colorful \(k\)-path by DP: for each vertex \(v\), color \(c\), and subset \(S\ni c\), store whether a colorful path of color set \(S\) ends at \(v\). Transition: extend a path ending at \(u\) to \(v\) if \(\mathrm{color}(v)\notin S\).

The DP runs in \(O(2^k\cdot m)\) time per coloring; repeating \(e^k\) times yields an FPT algorithm with running time \(O((2e)^k\cdot m\cdot k)\). Color-coding generalizes to subgraphs of bounded treewidth and is a canonical example of using randomness inside an FPT algorithm (randomized FPT, class FPT with Monte Carlo error).

## Appendix I: Representative problems and their parameterized status

| Problem | Parameter | Status | Best known |
|---|---|---|---|
| Vertex Cover | solution size \(k\) | FPT | \(O(1.2738^k + kn)\) |
| Clique | solution size \(k\) | W[1]-complete | \(O(2^k n)\)-ish, no FPT known |
| Dominating Set | solution size \(k\) | W[2]-complete | no FPT unless FPT=W[2] |
| Feedback Vertex Set | solution size \(k\) | FPT | iterative compression, \(O(3.6^k)\) |
| Treewidth | given \(k\), decide \(\mathrm{tw}\le k\) | FPT | Bodlaender linear FPT |
| 3-SAT | treewidth of incidence graph | FPT | \(O(3^{\mathrm{tw}}\cdot n)\) |
| Subset Sum | solution size \(k\) | W[1]-complete | — |
| Planar Vertex Cover | solution size | FPT, kernel \(O(k)\) | linear kernel |
| Grid Tiling | \(k\times k\) | W[1]-hard | — |

The pattern: problems parameterized by *deletion distance to triviality* (vertex cover, feedback vertex set) tend to be FPT; problems parameterized by *size of the object sought* (clique, dominating set) tend to be W-hard.

## Appendix J: Iterative compression — the FPT toolkit's star tool

Iterative compression converts an algorithm for "does \(G\) have a solution of size \(k\)?" into one for the deletion variant. Suppose we want Vertex Cover of size \(k\). Process vertices one at a time: assume we have a cover \(C_i\) of \(G_i\) of size \(k+1\). When adding vertex \(v_{i+1}\), either \(C_i\cup\{v_{i+1}\}\) is a cover of \(G_{i+1}\) of size \(k+1\), or there is a cover of size \(k\) that contains at most ... — the key lemma is that a size-\((k+1)\) cover of \(G_{i+1}\) can be found by guessing how the optimal size-\(k\) cover splits \(C_i\): for each subset \(X\subseteq C_i\), look for a cover of size \(k\) containing exactly \(X\) from \(C_i\) and nothing from \(C_i\setminus X\). There are \(2^{k+1}\) guesses; each guess becomes an annotated problem solvable in FPT time because the "annotated" vertices reduce the instance. This technique underlies FPT algorithms for Odd Cycle Transversal, Directed Feedback Vertex Set, and Graph Coloring above guarantees.

## Appendix K: Exercises and further reading

1. Implement the branching algorithm for Vertex Cover on small graphs and count the recursion tree size as a function of \(k\).
2. Prove that if a graph has \(m>k\cdot n\) edges, it cannot have a vertex cover of size \(k\)... actually the correct bound uses degree: a cover of size \(k\) can cover at most \(k\cdot n\) edges, so \(m>kn\) is a no-instance. Verify this bound and tighten it using \(\Delta\).
3. Draw a tree decomposition of width 2 for a 2×n grid graph and run the Vertex Cover DP by hand for \(n=3\).
4. Explain why Clique parameterized by vertex-cover number of the graph is FPT, while parameterized by clique size it is W[1]-complete.
5. Describe how color-coding could be derandomized (e.g., via \((n,k)\)-perfect hash families) and what the resulting running time becomes.
6. Research one recent result on kernelization lower bounds (e.g., under the assumption NP⊄coNP/poly) and state the precise assumption used.

**Further reading:** Cygan, Fomin, Kowalik, Lokshtanov, Marx, Pilipczuk, Pilipczuk, Saurabh, *Parameterized Algorithms* (Springer, 2015), Chapters 2–4, 7–8; Downey and Fellows, *Parameterized Complexity*; Flum and Grohe, *Parameterized Complexity Theory*; the crown decomposition paper by Abu-Khzam, Fellows, and Langston.
