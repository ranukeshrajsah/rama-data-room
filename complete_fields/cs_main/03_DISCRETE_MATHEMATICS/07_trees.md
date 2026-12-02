---
id: dm-trees
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Trees: Structures, Properties, and Algorithms"
domain: discrete_mathematics
subdomain: graph_theory
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "Tree structures: definitions, properties, rooted and ordered trees, binary trees, tree traversals, balancing (AVL, red-black), heap trees, and applications in data structures and algorithms."
keywords: [trees, binary trees, rooted trees, tree traversal, AVL trees, red-black trees, heaps, spanning trees]
sources: [Cormen "Introduction to Algorithms", Knuth "The Art of Computer Programming Vol. 1", Sedgewick "Algorithms"]
related: [dm-graph-theory, dm-combinatorics-counting, dm-recurrence-relations]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/03_DISCRETE_MATHEMATICS/07_trees.md
document_type: document
last_reviewed: 2026-11-24
---

# Trees: Structures, Properties, and Algorithms

## 1. Definitions

A **tree** is a connected acyclic graph. Equivalently:
- A graph with $|V| - 1$ edges that is connected
- A graph where there's exactly one path between any two vertices
- A graph that becomes disconnected if any edge is removed

### Rooted trees

A **rooted tree** is a tree with a distinguished vertex called the **root**. This induces a hierarchy: parent-child relationships, levels, depth.

- **Parent**: the vertex one step closer to root
- **Child**: the vertex one step farther from root
- **Sibling**: vertices with same parent
- **Ancestor/descendant**: vertices on path to/from root
- **Leaf**: vertex with no children (degree 1 in unrooted, or no children in rooted)
- **Internal vertex**: vertex with children
- **Depth**: distance from root
- **Height**: maximum depth

### Ordered trees

An **ordered tree** is a rooted tree where children have a left-to-right order. This is the model for most data structures.

## 2. Properties

### Basic properties

For a tree $T$ with $n$ vertices:
- $|E| = n - 1$
- Leaves $L \geq 2$ if $n \geq 2$
- For binary tree: leaves = internal vertices + 1

### Full binary tree

Every internal vertex has exactly 2 children. Height $h$ implies:
- Minimum vertices: $2h + 1$ (degenerate)
- Maximum vertices: $2^{h+1} - 1$ (perfect)

### Complete binary tree

All levels full except possibly last, which is filled left to right. Height $h$ has $2^h$ to $2^{h+1} - 1$ vertices.

### Perfect binary tree

All levels completely full. Height $h$ has exactly $2^{h+1} - 1$ vertices and $2^h$ leaves.

## 3. Binary trees

A **binary tree** is a tree where each vertex has at most 2 children: **left** and **right**.

### Special binary trees

- **Binary search tree (BST)**: for every vertex $v$, all left descendants < $v$ < all right descendants
- **Heap**: complete binary tree with heap property (parent ≥ children for max-heap)
- **Trie**: prefix tree for string storage
- **Segment tree**: range query data structure
- **Fenwick tree**: prefix sum data structure

## 4. Tree traversals

### Depth-first traversals

**Preorder** (root, left, right):
```
visit(root)
preorder(root.left)
preorder(root.right)
```

**Inorder** (left, root, right):
```
inorder(root.left)
visit(root)
inorder(root.right)
```
For BST: produces sorted order.

**Postorder** (left, right, root):
```
postorder(root.left)
postorder(root.right)
visit(root)
```

### Breadth-first traversal

**Level order**: visit vertices level by level, left to right. Uses queue.

### Applications

- **Preorder**: copying trees, prefix expressions
- **Inorder**: BST sorted traversal, infix to postfix
- **Postorder**: deleting trees, postfix expressions
- **Level order**: BFS on trees, level-by-level processing

## 5. Balanced trees

### The problem

Unbalanced BST can degenerate to a linked list: $O(n)$ operations instead of $O(\log n)$.

### AVL trees

**AVL tree**: BST with balance factor $|height(left) - height(right)| \leq 1$ for every vertex.

**Rotations**: maintain balance after insertion/deletion:
- **Single rotation**: fixes imbalance from insertion in outer subtree
- **Double rotation**: fixes imbalance from insertion in inner subtree

**Complexity**: search, insert, delete all $O(\log n)$ — guaranteed by balance.

### Red-black trees

**Red-black tree**: BST with coloring rules:
1. Every vertex is red or black
2. Root is black
3. Every leaf (NIL) is black
4. Red vertices have black children (no red-red edge)
5. Every path from root to leaf has same number of black vertices (black-height)

**Result**: height $\leq 2\log(n+1)$ — guaranteed $O(\log n)$ operations.

**Rebalancing**: rotations and recoloring, amortized $O(1)$ for insert/delete.

### Comparison

| Property | AVL | Red-black |
|---|---|---|
| Balance | Strict ($\leq 1$) | Relaxed (factor 2) |
| Height | $\leq 1.44\log n$ | $\leq 2\log n$ |
| Search | Faster (shorter) | Slower |
| Insert/Delete | More rotations | Fewer rotations |
| Use case | Search-heavy | Insert/delete-heavy |

## 6. Heap trees

A **heap** is a complete binary tree with heap property:
- **Max-heap**: parent ≥ children
- **Min-heap**: parent ≤ children

### Operations

- **Insert**: add at end, bubble up — $O(\log n)$
- **Extract max/min**: remove root, replace with last, bubble down — $O(\log n)$
- **Peek**: return root — $O(1)$

### Applications

- **Priority queues**: heaps implement efficient priority queues
- **Heapsort**: sorting via repeated extraction — $O(n \log n)$
- **Dijkstra's algorithm**: priority queue for shortest paths
- **Huffman coding**: build optimal prefix codes

## 7. Other tree types

### Trie (prefix tree)

Stores strings for fast prefix search. Each edge labeled with character; path from root spells string.

**Operations**: insert $O(L)$, search $O(L)$ where $L$ = string length.

**Applications**: autocomplete, spell checking, IP routing (longest prefix match).

### Splay trees

Self-adjusting BST: accessed vertices move to root via splaying. Amortized $O(\log n)$ operations; frequently accessed items become faster.

### B-trees and B+ trees

Self-balancing trees optimized for disk access:
- **B-tree**: each vertex has up to $m$ children, $m-1$ keys; height $O(\log_m n)$
- **B+ tree**: all data in leaves, internal vertices only keys; leaves linked for range queries

**Applications**: database indexing, file systems.

### Segment trees

Tree for range queries and updates:
- Each vertex represents a segment of array
- Leaves represent single elements
- Internal vertices store aggregate (sum, min, max) of children

**Operations**: query/update $O(\log n)$.

### Fenwick trees (Binary Indexed Trees)

Tree for prefix sums:
- Vertex $i$ stores sum of range $(i - 2^{\text{ctz}(i)} + 1, i)$
- Query prefix sum $O(\log n)$, update $O(\log n)$

## 8. Tree algorithms

### Lowest common ancestor (LCA)

Find deepest vertex that is ancestor of both $u$ and $v$:
- **Binary lifting**: preprocess ancestors at powers of 2, query $O(\log n)$
- **Euler tour + RMQ**: $O(n \log n)$ preprocess, $O(1)$ query

### Tree DP

Dynamic programming on trees: solve problems by recursing on subtrees. Examples: tree diameter, counting paths, tree coloring.

### Centroid decomposition

Decompose tree by repeatedly removing centroids (vertices whose removal leaves components of size ≤ n/2). Enables $O(\log n)$ queries for path problems.

## 9. Applications

### Data structures

- **BSTs**: ordered search, range queries
- **Heaps**: priority queues
- **Tries**: string search
- **Segment trees**: range queries
- **B-trees**: database indexing

### Algorithms

- **Tree traversals**: expression evaluation, tree serialization
- **LCA**: network routing, phylogenetics
- **Tree DP**: counting, optimization on trees
- **Centroid decomposition**: path queries

### Other domains

- **File systems**: directory trees
- **Organization charts**: management hierarchies
- **Phylogenetic trees**: evolutionary relationships
- **Parse trees**: syntax analysis in compilers

## 10. Proofs of fundamental tree properties

### Theorem: four equivalent definitions of a tree

For a finite graph $G = (V,E)$, the following are equivalent:

1. $G$ is connected and acyclic;
2. $G$ is connected and $|E| = |V| - 1$;
3. Between any two vertices there is exactly one path;
4. $G$ is acyclic and $|E| = |V| - 1$.

**Proof.** (1 $\Rightarrow$ 2) Remove edges one at a time while preserving connectivity — each removal decreases $|E|$ by 1 and must eventually disconnect, since an acyclic graph that is still connected cannot have a redundant edge. More formally, induct on $|V|$: a tree has a leaf (proved below), remove it with its edge, apply induction. (2 $\Rightarrow$ 3) If two distinct paths joined $u$ to $v$, their symmetric difference contains a cycle — contradiction with... wait, connectivity + $|E| = |V|-1$ implies acyclicity first: a cycle would have $|E| \ge |V|$ on its vertex set plus the connecting edges. Cleanest: connected + $|E| = |V|-1$ → acyclic (a cycle contributes $|E| \ge |V|$ within its support), then unique paths follow since two paths create a cycle. (3 $\Rightarrow$ 1) uniqueness of paths gives connectivity; a cycle would give two paths between any two of its vertices. (1 $\Rightarrow$ 4) and (4 $\Rightarrow$ 1) via edge counting on components. $\square$

**Corollary (leaf lemma).** Every tree with $n \ge 2$ vertices has at least two leaves.

**Proof.** Sum of degrees $= 2(n-1)$. If at most one vertex had degree 1 and all others had degree $\ge 2$, the sum would be $\ge 1 + 2(n-1) = 2n - 1 > 2n - 2$. $\square$

**Corollary (full binary tree).** In a full binary tree (every internal vertex has exactly 2 children), if $i$ = internal vertices and $\ell$ = leaves, then $\ell = i + 1$.

**Proof.** $n = i + \ell$ and edges $= n - 1 = 2i$ (each internal vertex has 2 children, and every non-root vertex is a child of exactly one parent). So $i + \ell - 1 = 2i$, giving $\ell = i + 1$. $\square$

### Counting binary trees

**Theorem.** The number of distinct binary tree *shapes* with $n$ vertices is the Catalan number $C_n = \frac{1}{n+1}\binom{2n}{n}$.

**Proof.** Let $T_n$ count binary trees where every vertex has a left and/or right child slot. Any such tree is either empty or consists of a root plus a left subtree of size $k$ and a right subtree of size $n-1-k$, giving $T_n = \sum_{k=0}^{n-1} T_k T_{n-1-k}$, $T_0 = 1$ — the Catalan recurrence, so $T_n = C_n$. For $n = 3$: $C_3 = 5$ — the five shapes correspond to the five ways to parenthesize 4 factors. $\square$

This count is why balanced-tree analysis matters: there are exponentially many BST shapes on $n$ keys, and only a tiny fraction are balanced — random insertion order produces expected height $\Theta(\log n)$ (Devroye's theorem), but adversarial order produces $\Theta(n)$.

## 11. Balanced trees: analysis

### AVL height bound

**Theorem.** An AVL tree of $n$ vertices has height $h \le 1.4405 \log_2(n+2) - 0.3277$.

**Proof idea.** Let $N(h)$ be the minimum number of vertices in an AVL tree of height $h$. Balance forces $N(h) \ge N(h-1) + N(h-2) + 1$ (the two subtrees have heights differing by at most 1, minimized when they are $h-1$ and $h-2$). With $N(0) = 1, N(1) = 2$, this recurrence gives $N(h) \ge F_{h+2} - 1$ where $F$ is Fibonacci — exponential growth with ratio $\varphi = \frac{1+\sqrt5}{2}$. Inverting: $h = O(\log_\varphi n) \approx 1.44 \log_2 n$. $\square$

The Fibonacci connection is not coincidental: AVL trees are *extremal* Fibonacci trees, and this recurrence is exactly why the AVL bound has the golden ratio.

### Red-black height bound

Every root-to-leaf path has the same number of black vertices (black-height $bh$), and red vertices can't be adjacent, so between consecutive black vertices there is at most one red — hence path length $\le 2bh$. A red-black tree of black-height $bh$ has at least $2^{bh} - 1$ vertices (each black level at least doubles). Thus $n \ge 2^{bh} - 1$ gives $bh \le \log_2(n+1)$ and height $h \le 2\log_2(n+1)$. $\square$

The relaxed invariant (factor 2 vs AVL's $\approx 1.44$) means fewer rotations per update — the reason `std::map` in C++ and `TreeMap` in Java use red-black trees.

### Heapsort analysis

Heapsort: build-heap $O(n)$ (Floyd's bottom-up construction: $\sum_{h} \frac{n}{2^{h+1}} \cdot h = O(n)$, not $O(n \log n)$ as naive insertion would give), then $n$ extract-max operations each $O(\log n)$: total $O(n \log n)$ worst case, in-place, unstable. The build-heap linearity is a classic subtlety — prove it by summing heapify costs over levels: vertices at height $h$ number $\le n/2^{h+1}$, each sift-down costs $O(h)$, total $\le \sum_h n h / 2^{h+1} = O(n)$.

## 12. Advanced tree algorithms

### Lowest common ancestor

**Binary lifting**: preprocess $up[v][k]$ = $2^k$-th ancestor of $v$, and $depth[v]$. Query LCA$(u,v)$: lift the deeper vertex to equal depth, then lift both together until they meet — $O(\log n)$ per query after $O(n \log n)$ preprocessing and $O(n \log n)$ space. Used in competitive programming and in network routing (finding meeting points in overlay networks).

**Euler tour + RMQ**: an Euler tour of the tree visits each vertex multiple times; the first-visit sequence has length $2n-1$. LCA$(u,v)$ = the vertex with minimum depth in the tour segment between first visits — a range-minimum query, solvable in $O(1)$ after $O(n \log n)$ sparse-table preprocessing. This is the theoretically optimal LCA.

### Tree DP pattern

Root the tree; compute answers bottom-up. Canonical examples:

- **Tree diameter**: the diameter is either through the root (sum of two largest child heights) or inside a subtree — track the two largest heights per node.
- **Counting paths with sum $k$**: hash map of subtree sums (the "path sum III" trick generalized to trees).
- **Vertex cover / independent set on trees**: DP states (take/skip) per node — polynomial on trees though NP-hard on general graphs.

### Centroid decomposition

A **centroid** is a vertex whose removal leaves components of size $\le n/2$; every tree has one (or two adjacent). Decomposition: repeatedly extract centroids, forming a centroid tree of height $O(\log n)$. This gives $O(\log n)$-level divide-and-conquer for path-counting problems: count pairs $(u,v)$ whose path passes through a given centroid, then recurse on components. Standard tool for "count paths with property $P$" on trees.

## 13. Applications survey

### In data structures and systems

- **File systems**: directory hierarchies; B+ trees for on-disk indexing (each node holds hundreds of keys to amortize disk seeks — height stays ~3–4 for billions of records).
- **Databases**: B-tree indexes turn $O(n)$ scans into $O(\log n)$ lookups; LSM-trees (LevelDB, RocksDB) use a different tree-of-runs structure for write-heavy workloads.
- **Compilers**: parse trees (ASTs), syntax-directed translation; expression trees for constant folding.
- **XML/JSON**: document object models are ordered trees; XPath evaluation = tree traversal.
- **Version control**: commit DAGs (not trees strictly, but often visualized/processed as trees with merges).
- **P2P and overlay networks**: Kademlia DHT uses a binary-tree-like ID space decomposition.
- **Decision trees in ML**: CART/random forests — trees as learned classifiers; gradient boosting builds trees sequentially.
- **Tries in networking**: IP longest-prefix match uses a binary trie (Patricia trie) per router — lookup in $O(\text{address bits})$ worst case, effectively $O(32)$ or $O(128)$.

### In pure mathematics

- **König's lemma**: every infinite finitely-branching tree has an infinite path — equivalent to a weak form of choice, used in logic and topology.
- **Tree-width**: graphs of bounded tree-width admit linear-time algorithms for problems NP-hard in general (Courcelle's theorem: any MSO-definable property is decidable in linear time on bounded-treewidth graphs) — the theoretical basis of "why sparse real-world graphs are tractable."

### Exercises

1. Prove that a connected graph with $n$ vertices and $n-1$ edges is a tree (one direction of the equivalence theorem).
2. Show that the number of leaves $\ell$ and internal vertices $i$ in a full binary tree satisfy $\ell = i + 1$, and that total vertices $n = 2i + 1$ is odd.
3. Draw all 5 binary tree shapes with 3 internal nodes and verify $C_3 = 5$.
4. Prove the leaf lemma: every tree with $n \ge 2$ has at least two leaves.
5. Show that in any binary tree, the number of vertices with two children plus the number of leaves equals the number of vertices with one child plus 1.
6. Describe the rotations needed to restore AVL balance after inserting into the inner subtree of the taller child; write the four cases.
7. Prove that a heap's height is $\Theta(\log n)$: a complete binary tree with $n$ vertices has height $\lfloor \log_2 n \rfloor$.
8. Implement LCA by binary lifting for a static tree; state preprocessing and query complexities.
9. Explain why a trie for $n$ strings of length $\le L$ uses $O(nL)$ space worst case but often much less in practice; relate to Patricia compression.
10. Show that every finite poset has a linear extension (topological ordering of its comparability DAG) — this is why tree DP works on rooted trees.
11. Prove that a complete binary tree of height $h$ has exactly $2^{h+1}-1$ vertices and $2^h$ leaves, and that its height equals $\lfloor \log_2(n+1) \rfloor - 1$ for $n$ vertices.
12. Show that any binary tree with $n$ vertices has height at least $\lceil \log_2(n+1) \rceil - 1$, achieved iff the tree is complete — this is the information-theoretic lower bound motivating balanced trees.
13. Prove that every rooted tree with $n$ vertices has exactly $n-1$ parent–child edges and that the sum of depths over all vertices equals the total path length, minimized by balanced trees — relate to the external path length $\sum_v \text{depth}(v)$ used in Huffman coding optimality.

## 14. Summary

Trees are fundamental data structures that organize data hierarchically. Their properties (connected, acyclic, $n-1$ edges) make them efficient for search, insertion, and deletion. Binary trees enable efficient ordered access; balanced trees (AVL, red-black) guarantee logarithmic performance; heaps enable priority queues; and specialized trees (tries, segment trees, B-trees) solve specific problems. Tree traversals (preorder, inorder, postorder, level-order) provide systematic ways to process tree data. Trees are essential for databases, file systems, compilers, and any hierarchical data organization.

## 15. Additional Topics in Tree Structures

### 15.1 Fenwick trees and segment trees

A **Fenwick tree** (binary indexed tree) stores partial sums so that prefix-sum queries and single-element updates both run in $O(\log n)$. Internally it exploits the binary representation of indices: index $i$ stores the sum of a range of length equal to the lowest set bit of $i$. A prefix query decomposes $i$ into $O(\log n)$ such blocks. Segment trees generalize this to arbitrary associative operations (range minimum, range sum, range GCD) with the same $O(\log n)$ update/query bound, at the cost of $O(n)$ space.

### 15.2 Heavy–light decomposition and link–cut trees

For trees that must answer path queries (e.g., "sum of weights on the path from $u$ to $v$"), **heavy–light decomposition** breaks the tree into $O(\log n)$ heavy paths, reducing each path query to $O(\log^2 n)$ segment-tree queries. **Link–cut trees** achieve amortized $O(\log n)$ for dynamic path aggregates with link/cut operations — the same bounds used inside modern splay-based dynamic connectivity algorithms.

### 15.3 Euler tours and tree DP

An **Euler tour** writes the tree as a sequence of $2n-1$ events (enter/exit each vertex). Subtrees become contiguous intervals, so "aggregate over subtree $v$" becomes a range query, and LCA reduces to a range-minimum query on first-visit times. This trick underlies many competitive-programming data structures.

### 15.4 Further reading

- Knuth, *The Art of Computer Programming*, Vol. 1, §2.3 — combinatorial properties of trees.
- Cormen et al., *Introduction to Algorithms*, Ch. 10–14 — balanced trees, B-trees, heaps, tries.
- Sleator & Tarjan (1985) — self-adjusting binary search trees (splay trees).
- Tarjan (1979) — "Applications of Path Compression on Balanced Trees" — disjoint-set union analysis.
- Alstrup et al. — survey on dynamic trees.

### 15.5 Additional exercises

14. Prove that a tree with maximum degree $\Delta$ has at least $\lceil n/\Delta \rceil$ leaves.
15. Show that the centroid of a tree (a vertex whose removal leaves components of size $\le n/2$) always exists, and describe an $O(n)$ algorithm to find it.
16. Prove that the number of leaves $L$ and degree-2 vertices $V_2$ in any tree satisfy $L \ge V_2 + 2$ when the tree has no degree-1 internal vertices besides leaves — generalize to the full degree-sum formula.
17. Design a data structure supporting "add $v$ to all vertices in subtree $u$" and "query vertex $w$" in $O(\log n)$; justify via Euler-tour intervals.
18. Prove that any $n$-vertex tree has at most $2^{n-1}$ labeled shapes counted by Prüfer sequences with each label appearing $\deg(v)-1$ times.
