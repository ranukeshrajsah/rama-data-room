---
id: ds.binary_search_trees
title: Binary Search Trees
domain: computer_science
subdomain: data-structures
abstract: Binary search trees — definition, operations (search, insert, delete, traversal), complexity analysis, degeneration to linked lists, and the self-balancing variants (AVL, red-black, treap, splay) that restore logarithmic guarantees.
keywords: [bst, binary-search-tree, tree-traversal, inorder, node-rotation, balanced-tree, treap, splay-tree]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Cormen et al. ch. 12; Sedgewick]
evidence_class: mathematically_proven
related: [ds.balanced_trees, ds.b_trees, ds.heaps]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/04_binary_search_trees.md
document_type: document
last_reviewed: 2026-11-25
---

# Binary Search Trees

A **binary search tree (BST)** is a binary tree satisfying the ordering invariant: for every node x, all keys in x's left subtree are less than x's key, and all keys in x's right subtree are greater. This invariant turns tree traversal into efficient search — each comparison eliminates half the remaining key space.

## 1. Definition and Properties

Each node stores a key (and associated value), plus pointers to left child, right child, and optionally parent. The BST property is maintained by all operations. An **inorder traversal** (left, node, right) yields keys in sorted order — the fundamental property enabling ordered operations.

BSTs support ordered operations that hash tables cannot: predecessor, successor, range queries, k-th smallest, floor/ceiling.

## 2. Operations

### 2.1 Search — O(h) where h = height

Start at root; at each node, go left if target < node key, right if >, stop on equality. O(h) time — O(log n) if balanced, O(n) if degenerate.

### 2.2 Insertion — O(h)

Search for the key; if absent, attach a new leaf at the position where search terminated. The BST property is preserved because the new node occupies a leaf position consistent with all ancestor comparisons.

### 2.3 Deletion — O(h), three cases

- **Leaf node**: remove directly.
- **One child**: replace node with its child.
- **Two children**: find the **successor** (minimum of right subtree) or predecessor (maximum of left subtree); copy its key/value into the node, then delete the successor/predecessor (which has at most one child — reduces to the simpler cases). The successor is the inorder-next, preserving ordering.

### 2.4 Traversals

- **Inorder** (left, node, right): sorted order — O(n).
- **Preorder** (node, left, right): root-first — useful for serialization/copying.
- **Postorder** (left, right, node): children-first — useful for deletion/freeing.
- **Level-order** (BFS): breadth by depth.

All traversals O(n) time; recursive implementations use O(h) stack space — iterative versions use O(h) explicit stack or O(1) with threaded trees/Morris traversal.

## 3. Complexity Analysis

Let h = height of the tree.

| Operation | Time | Space |
|---|---|---|
| Search | O(h) | O(1) |
| Insert | O(h) | O(1) |
| Delete | O(h) | O(1) |
| Min/Max | O(h) | O(1) |
| Successor/Predecessor | O(h) | O(1) |
| Inorder traversal | O(n) | O(h) |

The critical question: what is h?

- **Balanced tree** (h = Θ(log n)): all operations O(log n) — the desired case.
- **Degenerate tree** (h = Θ(n)): effectively a linked list — all operations O(n) — the failure mode.

## 4. The Degeneration Problem

BSTs built by inserting sorted or nearly-sorted keys degenerate into a chain: each new key is larger than all previous, so it always goes right. Examples: inserting 1, 2, 3, …, n produces a right-leaning chain of height n. Similarly, sorted input with random deletions can produce bushy but still suboptimal trees.

This is the fundamental weakness: **BSTs have no mechanism to maintain balance**. The ordering invariant alone does not control height.

## 5. Self-Balancing BSTs — Restoring O(log n)

The solution: augment the BST with a balancing mechanism that keeps h = O(log n) regardless of insertion order. Several approaches:

- **AVL trees**: height-balanced — sibling subtree heights differ by ≤ 1; rotations restore balance after each insert/delete. Strictest balance → fastest searches, more rotations on updates.
- **Red-black trees**: relaxed balance — black-height equal on all paths; fewer rotations than AVL, slightly taller trees. The standard in C++ (`std::map`), Java (`TreeMap`).
- **Treaps**: BST + heap priority (random priorities); rotations restore heap order — expected O(log n), simple, randomized.
- **Splay trees**: move accessed nodes to root via splaying — amortized O(log n), adapts to access patterns (working-set property).
- **Scapegoat trees**: rebuild subtrees when height exceeds α·log n — simple, amortized O(log n).
- **Weight-balanced trees** (BB[α]): balance by subtree size ratio.

Each maintains the BST ordering invariant while adding balance invariants enforced by rotations. See the balanced-trees treatise for details.

## 6. Implementation Notes

- **Parent pointers**: simplify deletion and successor finding but add memory and update complexity; many implementations omit them and find parents during traversal.
- **Iterative vs. recursive**: recursive is clean but risks stack overflow on degenerate trees; iterative with explicit stack is safer.
- **Augmented BSTs**: store subtree sizes or sums in nodes to support order-statistics (k-th smallest in O(log n)) and range aggregates — the basis of Fenwick/segment-tree alternatives.
- **Threaded trees**: store successor/predecessor pointers in unused child slots — O(1) inorder traversal without stack, O(n) space for threads.
- **Memory**: each node has key + 2-3 pointers + balance/color info — ~32-48 bytes/node, much more than a sorted array's 8 bytes/element.

## 7. BST vs. Sorted Array vs. Hash Table

| Need | Sorted array | Hash table | BST (balanced) |
|---|---|---|---|
| Lookup | O(log n) | O(1) avg | O(log n) |
| Insert/Delete | O(n) | O(1) avg | O(log n) |
| Range queries | O(log n + k) | no | O(log n + k) |
| Successor/Predecessor | O(log n) | no | O(log n) |
| Ordered iteration | O(n) | no | O(n) |
| Space | O(n) | O(n) high | O(n) high |

BSTs occupy the middle ground: slower than hash tables for pure lookup, but support ordered operations that neither arrays nor hash tables can. For external memory, B-trees generalize the BST idea with high fanout.

## 8. Synthesis

Binary search trees are the simplest ordered dictionary: a recursive structure whose inorder traversal is sorted. Their O(h) operations are optimal when balanced (h = Θ(log n)) and degenerate when not (h = Θ(n)). Self-balancing variants restore the logarithmic guarantee through rotations, and augmented BSTs extend them to order-statistics and range queries. BSTs are the conceptual ancestor of all balanced search trees and B-trees.

## Appendix A. Formal Definition and Invariants

### A.1 BST Property (Formal)

A binary tree `T` satisfies the BST property iff for every node `x` with key `k(x)`:

- For all `y` in `x.left` subtree: `k(y) < k(x)`.
- For all `z` in `x.right` subtree: `k(z) > k(x)`.

Equivalently: the inorder traversal of `T` yields keys in strictly increasing order. This equivalence is the key lemma:

**Lemma**: A binary tree is a BST ⟺ its inorder traversal produces sorted keys.

**Proof sketch**: (⇒) By induction on subtree size — inorder visits left subtree (all < k(x)), then x, then right subtree (all > k(x)); recursively sorted. (⇐) If inorder is sorted, then for any node x, everything before x in the sequence (its left subtree) is < k(x), and everything after (right subtree) is > k(x). ∎

### A.2 Search Correctness

**Theorem**: `search(k)` returns the node with key `k` if present, else null, in O(h) time.

**Proof**: At each node `x`, the BST property guarantees: if `k < k(x)`, `k` cannot be in the right subtree (all keys there > k(x) > k); if `k > k(x)`, `k` cannot be in the left subtree. So the search correctly discards one subtree at each step, descending at most `h` levels. ∎

## Appendix B. Deletion: The Three Cases in Detail

### B.1 Case Analysis

Deletion of node `z` with key `k`:

**Case 1 — z is a leaf**: simply remove it. Parent's child pointer set to null.

**Case 2 — z has one child c**: replace z with c — c takes z's position, inheriting z's parent pointer. The BST property is preserved because c's subtree keys were already on the correct side of z's parent (they satisfied the ordering relative to z's ancestors, and z's key is removed so no constraint is violated).

**Case 3 — z has two children**: This is the interesting case. Let `y` be the **successor** of z — the minimum node in z's right subtree (found by following left pointers from z.right until null). `y` has at most one child (if it had two, its left child would be smaller, contradicting minimality — actually `y` has no left child by definition of being the minimum of the right subtree, so `y` has at most a right child).

Two sub-approaches:

- **Copy approach** (Cormen): copy `y`'s key/value into `z`, then delete `y` from its original position (Case 1 or 2 applies since `y` has ≤1 child). O(h) — finding successor is O(h), deletion is O(h).
- **Splice approach**: physically move `y` into `z`'s position, adjusting pointers. More complex but avoids copying.

The successor choice preserves BST order: `y` is the smallest key greater than `k`, so placing it at `z`'s position keeps all left-subtree keys < `y` < all right-subtree keys.

### B.2 Why Successor, Not Predecessor?

Either works symmetrically. Successor (min of right subtree) is conventional because it's always findable by descending left from `z.right`. Predecessor (max of left subtree) is symmetric. The choice doesn't affect correctness — only which subtree gets restructured.

## Appendix C. Traversal Algorithms — Pseudocode and Analysis

### C.1 Recursive Inorder

```
inorder(x):
    if x == null: return
    inorder(x.left)
    visit(x)
    inorder(x.right)
```

Time O(n) — visits each node once. Space O(h) recursion stack — O(log n) balanced, O(n) degenerate (stack overflow risk).

### C.2 Iterative Inorder (Explicit Stack)

```
inorder(root):
    stack ← empty; curr ← root
    while curr ≠ null or stack not empty:
        while curr ≠ null:
            stack.push(curr); curr ← curr.left
        curr ← stack.pop()
        visit(curr)
        curr ← curr.right
```

Same O(n) time, O(h) explicit stack — no recursion depth limit.

### C.3 Morris Traversal — O(1) Space

Morris traversal achieves O(1) extra space by temporarily modifying the tree: during inorder traversal, when visiting a node with no left child, find its inorder predecessor and temporarily set predecessor's right pointer to the node, creating a "thread." After visiting, restore the pointer. No stack, no recursion — but destructive if interrupted and slower constants (extra pointer chasing).

### C.4 Threaded Trees

A threaded BST stores successor/predecessor pointers in the unused child fields of leaf nodes (a node with only a left child uses its right field to point to its inorder successor). Enables O(1) inorder traversal without stack — used in some database index implementations and in "finger search" structures.

## Appendix D. Height Analysis — Why Balance Matters

### D.1 The Degenerate Case

Inserting keys 1, 2, 3, …, n in order: each new key is greater than all existing, so it always goes right. The tree becomes a right-leaning chain of height n. Every operation is O(n) — worse than a sorted array for lookup (O(log n)) and equal for insertion (O(n)).

Random insertion order gives expected height O(log n) — the "random BST" has expected height ≈ 4.3·ln(n) ≈ 2.99·log₂(n), about 3× taller than a perfectly balanced tree. This is why self-balancing matters even for random data: the constant factor (3× height → 3× comparisons) is significant.

### D.2 The Information-Theoretic Lower Bound

Any comparison-based dictionary needs Ω(log n) comparisons per operation in the worst case — there are n! possible orderings and each comparison gives 1 bit. Balanced BSTs achieve O(log n), matching the bound. The question is only the constant factor and the update cost.

## Appendix E. Augmented BSTs — Order Statistics and Range Queries

### E.1 Subtree Sizes

Store in each node `x` the size `s(x)` = number of nodes in x's subtree. Maintained on insert/delete in O(1) per node on the path (update ancestors' sizes). Enables:

- **k-th smallest**: descend, comparing k to left-subtree size — O(log n).
- **Rank of key**: count nodes less than key — O(log n).
- **Select by rank**: find key with given rank — O(log n).

### E.2 Subtree Sums (Aggregate BST)

Store sum of keys in subtree. Enables range sum queries: `sum(lo, hi)` = sum of keys in [lo, hi] — O(log n + k) where k is output size, by pruning subtrees entirely inside/outside the range.

### E.3 Interval Trees

Store intervals [low, high] instead of keys; augment with `max(high)` of subtree. Query "all intervals overlapping point p" in O(log n + k). Basis of calendar scheduling, genomics interval queries.

## Appendix F. BST Variants Beyond Self-Balancing

### F.1 Treaps (Detailed)

Assign each key a random priority (e.g., from a hash or random number generator). Maintain BST order on keys AND max-heap order on priorities. Insert: BST-insert, then rotate up until heap property restored — expected O(log n) rotations because random priorities make the expected depth O(log n) (same argument as random BST, but now guaranteed by the heap structure).

Why it works: the treap shape is *exactly* the BST you'd get from inserting keys in decreasing priority order — which is a random permutation → expected O(log n) height. This is the elegant insight: randomization via priorities gives expected balance without explicit rebalancing.

### F.2 Splay Trees (Detailed)

No balance invariant; instead, every access splays the accessed node to the root via rotations. Three splay cases:

- **Zig**: node is child of root — single rotation.
- **Zig-zag**: node is inner grandchild — rotate parent then node (double rotation).
- **Zig-zig**: node is outer grandchild — rotate grandparent then parent (double rotation, same direction).

**Amortized analysis** via potential function Φ = Σ log(size of subtree rooted at each node). Each splay roughly halves the accessed node's depth potential; total potential bounded by O(n log n). Any m operations cost O(m log n) amortized.

**Working-set property**: accessing an element accessed `d` operations ago costs O(log d) — adapts to locality, excellent for skewed access patterns (e.g., database index buffers, network caches).

### F.3 Scapegoat Trees

Rebuild the tree (or a subtree) when height exceeds `α·log_{1/α}(n)` for α ∈ (0.5, 1). No per-operation rebalancing — just occasional O(n) rebuilds. Amortized O(log n) per operation. Simplest to implement correctly; used when update frequency is low.

## Appendix G. Comparison Table — All BST Variants

| Variant | Balance mechanism | Height bound | Insert cost | Delete cost | Search cost | Notes |
|---|---|---|---|---|---|---|
| Plain BST | none | O(n) worst, O(log n) expected random | O(h) | O(h) | O(h) | degenerate on sorted input |
| AVL | height diff ≤ 1 | 1.44 log n | O(log n), ≤2 rotations | O(log n), O(log n) rotations | O(log n) | fastest search, strictest balance |
| Red-black | color rules | 2 log n | O(log n), ≤2 rotations | O(log n), complex | O(log n) | fewer rotations than AVL |
| Treap | random heap priority | ~4.3 log n expected | O(log n) expected | O(log n) expected | O(log n) expected | simple, randomized |
| Splay | splay to root | O(n) worst, amortized log | amortized O(log n) | amortized O(log n) | amortized O(log n) | adapts to access patterns |
| Scapegoat | rebuild when tall | α·log n amortized | amortized O(log n) | amortized O(log n) | O(log n) | simplest rebalancing |
| Weight-balanced (BB[α]) | subtree size ratio | log_{1/α} n | O(log n) | O(log n) | O(log n) | elegant size-based balance |

## Appendix H. Implementation Pitfalls

1. **Parent pointers**: storing parent simplifies successor finding and deletion but adds memory and update complexity. Many implementations omit them and recompute during traversal — O(h) extra per operation but simpler invariants.

2. **Recursion depth**: recursive BST operations risk stack overflow on degenerate trees (height n → n stack frames). Iterative implementations with explicit stacks are safer. Even balanced trees with n = 10⁷ have height ~24 — fine for recursion, but degenerate cases are the danger.

3. **Duplicate keys**: BSTs typically assume distinct keys. Duplicates require a policy: reject, store count, or allow duplicates in right subtree (then search must handle ranges). B-trees handle duplicates via record pointers.

4. **Memory overhead**: each node has key + value + 2-3 pointers + balance/color — ~32-48 bytes/node vs. 8-16 bytes/element in a sorted array. For n = 10⁸, that's ~4 GB vs. ~1.6 GB — significant.

5. **Cache behavior**: BST nodes are scattered in memory — each comparison may be a cache miss. Van Emde Boas layout or B-tree conversion improves cache locality for large trees.

## Appendix I. Exercises

1. **Prove** the BST-search correctness theorem formally by induction on tree height.

2. **Implement** all three deletion cases. Test extensively — deletion is the most bug-prone BST operation. Pay attention to the successor-finding and pointer updates.

3. **Analyze** the expected height of a random BST (insert n keys in random order). Show it's Θ(log n) and find the constant (~4.3·ln n). Compare to AVL's 1.44·log₂ n.

4. **Treap simulation**: implement treap insert/delete. Verify the heap-order property holds after each operation. Measure height distribution vs. random BST.

5. **Splay tree**: implement splay, then insert/search/delete. Verify the working-set property empirically: repeatedly access a small subset and measure access costs.

6. **Augmented BST**: add subtree sizes to support select(k) and rank(key). Prove both are O(log n). Then add subtree sums for range-sum queries.

7. **BST vs. sorted array**: for a workload of n inserts followed by m searches, compare total cost. When does the BST's O(log n) insert beat the array's O(n) insert? When does the array's O(log n) search beat the BST's O(log n) search (constants)?

8. **Degenerate case**: construct inputs that maximize AVL rotations, minimize red-black rotations, and worst-case splay operations. Understand each variant's adversarial behavior.

## Appendix J. Further Reading

- **Cormen et al., Chapter 12** — BST operations with full correctness proofs.
- **Cormen et al., Chapters 13-14** — red-black trees and AVL trees with amortized analysis.
- **Sleator & Tarjan, "Self-Adjusting Binary Search Trees"** (1985) — the splay tree paper with the potential-function analysis.
- **Seidel & Aragon, "Randomized Search Trees"** (1996) — treap analysis.
- **Tarjan, "Data Structures and Network Algorithms"** — weight-balanced trees (BB[α]) and elegant balance proofs.
- **Bentley, "Programming Pearls", Column 7** — the classic BST implementation column.
- **MIT 6.046/6.851 lecture notes** — balanced trees, splay trees, and scapegoat trees with rigorous analysis.
