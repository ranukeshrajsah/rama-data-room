---
title: "Self-Balancing Trees: AVL, Red-Black, Treap, Splay"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/05_balanced_trees_avl_redblack.md
document_type: document
last_reviewed: 2026-11-25
id: ds.balanced_trees
domain: computer_science
subdomain: data-structures
abstract: "Self-balancing binary search trees that maintain O(log n) height — AVL trees (height balance), red-black trees (color balance), treaps (heap priority), and splay trees (amortized restructuring) — with rotation mechanics, invariants, and trade-offs."
keywords: "[avl-tree, red-black-tree, treap, splay-tree, tree-rotation, balanced-bst, height-balance]"
agent: agent_algorithms_ds
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: "[Cormen et al. ch. 13-14; Sedgewick]"
evidence_class: mathematically_proven
related: "[ds.binary_search_trees, ds.b_trees]"
status: DRAFT COMPLETE
---

# Self-Balancing Trees: AVL, Red-Black, Treap, Splay

Plain BSTs degenerate to O(n) height on sorted input. Self-balancing trees add an invariant that bounds height to O(log n), restoring logarithmic operations. The mechanisms differ: strict height balance (AVL), relaxed color balance (red-black), randomized priorities (treap), or access-driven restructuring (splay).

## 1. The Rotation Primitive

All balanced BSTs use **rotations** — local restructuring that preserves the BST ordering while changing tree shape.

- **Right rotation** at x: x's left child y becomes the new subtree root; x becomes y's right child; y's former right subtree T₂ becomes x's left child. Preserves inorder sequence.
- **Left rotation**: symmetric.

Rotations are O(1) pointer operations. Single rotations fix height imbalances of 1; double rotations (left-then-right or right-then-left) fix "zig-zag" imbalances where the critical node is in the inner subtree.

## 2. AVL Trees — Height Balance

### 2.1 Invariant

For every node, the heights of its left and right subtrees differ by at most 1 (balance factor ∈ {−1, 0, +1}). This is the **strictest** balance condition → height ≤ 1.44·log₂(n+2) — the shortest possible balanced BSTs.

### 2.2 Operations

- **Search**: O(log n) — same as BST.
- **Insert**: insert as BST, update balance factors upward; if a node's balance becomes ±2, rotate (single or double) to restore. At most 2 rotations per insert → O(log n) updates + O(1) rotations.
- **Delete**: BST delete + rebalancing; at most O(log n) rotations (rebalancing can propagate up).

### 2.3 Trade-offs

- **Pros**: shortest trees → fastest searches; strict balance → predictable performance.
- **Cons**: up to 2 rotations per insert, O(log n) per delete — more update work than red-black; stores height/balance per node.

AVL trees excel in read-heavy workloads (databases, memory allocators like jemalloc's extent trees).

## 3. Red-Black Trees — Color Balance

### 3.1 Invariants

Every node is red or black; five rules:

1. Every node is red or black.
2. Root is black.
3. Every leaf (null) is black.
4. If a node is red, both children are black (no two adjacent reds).
5. Every path from a node to its leaves contains the same number of black nodes (**black-height**).

These relaxed rules allow height ≤ 2·log₂(n+1) — taller than AVL but with fewer rotations.

### 3.2 Operations

- **Insert**: insert as red node (violates rule 4 possibly), then **recolor/rotate** upward to restore — O(log n) with ≤ 2 rotations + recoloring.
- **Delete**: more complex — may require recoloring cascades and rotations; O(log n).

### 3.3 Trade-offs

- **Pros**: fewer rotations than AVL on insert/delete → faster updates; amortized O(1) rotations; the standard choice (C++ map/set, Java TreeMap).
- **Cons**: taller trees → slightly slower search; more complex delete logic.

Red-black trees are the default ordered dictionary in most standard libraries.

## 4. Treaps — Randomized Heap BSTs

A treap is a BST where each node also has a random priority; the tree maintains **heap order** on priorities (parent priority > children). Insertion: insert as BST leaf, then rotate up until heap order restored — expected O(log n) rotations. Deletion: rotate node down until leaf, remove.

- **Pros**: simple implementation; expected O(log n) all operations; randomization gives expected (not worst-case) guarantees.
- **Cons**: expected not worst-case bounds; priorities must be random.

## 5. Splay Trees — Access-Driven Restructuring

A splay tree moves every accessed node to the root via **splaying** — a sequence of rotations (zig, zig-zag, zig-zig) that halves its depth. No balance invariant; balance emerges from access patterns.

- **Amortized O(log n)**: any sequence of m operations costs O(m log n) total — individual operations can be O(n) but amortized is logarithmic.
- **Working-set property**: accessing a recently-used element is O(log d) where d is the number of distinct elements accessed since — adapts to temporal locality.
- **Applications**: self-adjusting tables, network routing (move-to-front), caching.

### Splay operations

- **Splay(x)**: rotate x up to root via zig-zag/zig-zig steps.
- **Insert**: splay for key, attach as root's child.
- **Delete**: splay target, join subtrees.
- **Search**: splay found node to root.

## 6. Comparison

| Tree | Balance mechanism | Height bound | Insert rotations | Search speed | Update speed |
|---|---|---|---|---|---|
| AVL | height diff ≤ 1 | 1.44 log n | ≤ 2 | fastest | slower |
| Red-black | color rules | 2 log n | ≤ 2 | fast | faster |
| Treap | random heap | ~4.3 log n expected | expected O(log n) | medium | medium |
| Splay | splay to root | O(n) worst, amortized log | amortized | adapts | adapts |

## 7. Implementation Notes

- **Rotations are the core**: implement left/right rotation correctly first; all rebalancing builds on them.
- **Red-black delete** is notoriously tricky — many implementations use a "dummy nil" sentinel to simplify null-child cases.
- **Augmented balanced trees**: AVL/red-black can store subtree sizes/sums for order-statistics and range queries — same augmentation as plain BSTs.
- **Iterative implementation**: recursion on trees risks stack overflow; iterative insertion/deletion with parent pointers is safer in production.

## 8. Synthesis

Self-balancing BSTs solve the degeneration problem through four distinct philosophies: strict balance (AVL), relaxed balance (red-black), randomization (treap), and adaptation (splay). All maintain the BST ordering invariant and O(log n) amortized or worst-case operations. The choice depends on workload: AVL for read-heavy, red-black for general-purpose, treap for simplicity, splay for temporal locality. They are the in-memory counterparts of B-trees, which apply the same balancing to high-fanout external-memory nodes.

## Appendix A. Rotation Mechanics — Full Derivation

### A.1 Right Rotation (Detailed)

Given node `x` with left child `y`, right rotation at `x`:

```
    x                    y
   / \                  / \
  y   C    ──rot──►     A   x
 / \                      / \
A   B                    B   C
```

Steps:
1. `y.right = x.left`'s former right subtree `B` becomes `x.left = B`.
2. `x.parent`'s child pointer (or subtree root) updated to `y`.
3. `y.parent = x.parent`; `x.parent = y`; `y.right = x`.

BST property preserved: inorder sequence `A, y, B, x, C` is identical before and after — only the tree shape changed. O(1) pointer operations.

### A.2 When Rotations Fix Imbalance

A height imbalance of 1 at node `x` (left subtree taller by 1... specifically balance factor ±2) is fixed by:

- **Single rotation** (LL or RR case): the critical node is in the *outer* subtree — rotate once.
- **Double rotation** (LR or RL case): the critical node is in the *inner* subtree — rotate the inner child first (converting to LL/RR), then rotate `x`.

Example — AVL insert causing LR imbalance at `x`: `x`'s left child `y` has right-heavy subtree. First left-rotate `y` (making `z` the new left child of `x`), then right-rotate `x`. Two rotations total, restoring balance.

## Appendix B. AVL Trees — Complete Analysis

### B.1 Height Bound Derivation

AVL invariant: `|height(left) − height(right)| ≤ 1` for every node. Let `N(h)` = minimum number of nodes in an AVL tree of height `h`.

Recurrence: `N(h) = N(h−1) + N(h−2) + 1` (worst case: one subtree height h−1, other h−2, plus root). With `N(0) = 1, N(1) = 2`, this is the Fibonacci recurrence → `N(h) ≈ φ^h` where `φ = (1+√5)/2 ≈ 1.618`. Inverting: `h ≤ log_φ(n) ≈ 1.44·log₂(n)`.

This is the *tightest* possible balance for a binary tree — AVL trees are within a factor 1.44 of perfectly balanced.

### B.2 Insertion Rebalancing — Case Analysis

After BST insertion, walk up from the inserted node updating balance factors. At the first node `z` with balance factor ±2:

- **Left-heavy (bf = +2)**: examine left child `y`'s balance factor.
  - `bf(y) ≥ 0` (LL case): right-rotate `z`. One rotation.
  - `bf(y) < 0` (LR case): left-rotate `y`, then right-rotate `z`. Two rotations.
- **Right-heavy (bf = −2)**: symmetric (RR single, RL double).

At most **2 rotations per insert** — because after rebalancing `z`, all ancestors' balance factors return to their pre-insert values (the height of `z`'s subtree is unchanged by the rotation). Proof: rotation restores `z`'s subtree height to what it was before insertion, so no ancestor sees a height change → no further imbalance propagates.

### B.3 Deletion Rebalancing

Deletion can propagate imbalance all the way to the root — O(log n) rotations worst case. After deleting, rebalance bottom-up; each rotation may reduce a subtree's height by 1, which can unbalance the parent — continue until root or balance restored. In practice, most deletions need 0-1 rotations.

## Appendix C. Red-Black Trees — Complete Analysis

### C.1 Why These Five Rules?

The red-black rules are a *relaxed* version of perfect balance. The key insight: rule 5 (equal black-height) ensures no path is too long, while rule 4 (no two adjacent reds) ensures red nodes don't add *too much* extra height. Together they bound height ≤ 2·log₂(n+1) — at most twice AVL's bound, but with far fewer rotations.

### C.2 Black-Height and Height Bound

Let `bh(x)` = number of black nodes on any path from `x` to a leaf (well-defined by rule 5). For a red-black tree of height `h`, the longest path alternates red-black-red-black… → at most `2·bh(root)` nodes. Minimum nodes for black-height `bh`: a complete black tree of height `bh` has `2^bh − 1` nodes. So `n ≥ 2^bh − 1` → `bh ≤ log₂(n+1)` → `h ≤ 2·log₂(n+1)`.

### C.3 Insertion — The Recoloring Cascade

Insert `z` as a red leaf (red minimizes violations — only rule 4 can break). If parent `p` is black, done. If `p` is red, fix:

Let `g` = grandparent, `u` = uncle (g's other child).

- **Case 1 — uncle `u` is red**: recolor `p` and `u` black, `g` red; move up to `g` (may cascade).
- **Case 2 — uncle `u` is black, `z` is inner grandchild** (z is right child of left-child p, or left child of right-child p): rotate `p` to convert to Case 3.
- **Case 3 — uncle `u` is black, `z` is outer grandchild**: rotate `g`, then recolor — `p` becomes black, `g` becomes red. Done.

At most 2 rotations + O(log n) recoloring per insert.

### C.4 Deletion — Why It's Hard

Deletion may require "fixing" a double-black violation that propagates up. Cases involve sibling color and nephew colors — 4 main cases with sub-cases. Many implementations use a sentinel nil node (a single black leaf shared by all null children) to simplify the case analysis — this is the standard trick in production code (e.g., Linux kernel rbtree, Java TreeMap).

## Appendix D. Treaps — Why Randomization Works

### D.1 The Key Insight

A treap is a BST where each node has a random priority, and the tree maintains max-heap order on priorities. The crucial observation: **the shape of a treap is uniquely determined by the (key, priority) pairs** — it's the BST you'd get if you inserted keys in decreasing priority order.

Since priorities are random, insertion order is a random permutation → expected height O(log n) (same as random BST). The heap property *enforces* this shape via rotations, giving expected O(log n) operations without explicit balance factors.

### D.2 Expected Rotation Count

Insert: BST-insert as leaf, then rotate up while priority > parent's priority. Expected rotations = expected depth of new node in random BST ≈ O(log n). Delete: rotate node down (swapping with higher-priority child) until leaf — O(log n) expected rotations.

### D.3 Treap Variants

- **Randomized treap**: priorities from RNG.
- **Deterministic treap**: priorities = hash of key — no RNG needed, same expected bounds if hash is uniform.
- **Cartesian tree**: treap where priorities are array indices — used in range-query data structures (the "treap as Cartesian tree" connection).

## Appendix E. Splay Trees — Amortized Analysis

### E.1 The Splaying Operation

Splaying moves node `x` to the root via a sequence of rotations. Three cases per step:

- **Zig**: `x` is child of root → single rotation.
- **Zig-zig**: `x` and parent are both left (or both right) children → rotate grandparent, then parent.
- **Zig-zag**: `x` is left child of right child (or vice versa) → rotate parent, then grandparent.

The zig-zig vs. zig-zag distinction matters: zig-zig "halves" the path length in one step pair, zig-zag brings `x` up two levels with better balance.

### E.2 Potential Function Analysis

Define potential `Φ = Σ_x log₂(size of subtree rooted at x)` — sum over all nodes. `Φ ≤ n·log₂ n` always.

**Access lemma**: splaying node `x` changes potential by at most `3·(log₂ n − log₂(size of x's original subtree)) + 1`. The amortized cost of splay is O(log n) — the actual rotations plus potential change telescope.

**Result**: any sequence of `m` operations (insert, delete, search) costs O(m·log n) amortized — even though individual operations can be O(n). The tree "learns" access patterns: frequently accessed nodes migrate toward the root.

### E.3 Working-Set Property

If element `x` was accessed `d` operations ago, accessing it now costs O(log d) amortized — not O(log n). This is optimal for temporal locality: if you access the same k elements repeatedly, each access is O(log k), not O(log n). This makes splay trees excellent for caches, database buffers, and self-organizing lists.

## Appendix F. Comparison: Deep Dive

### F.1 When AVL Beats Red-Black

- **Read-heavy workloads**: AVL's shorter height (1.44 vs 2.0 log n) → fewer comparisons per search. For a search-dominated workload with 10⁷ lookups and 10³ updates, AVL's ~30% faster search wins.
- **Predictable performance**: AVL's strict balance gives tighter worst-case bounds.
- **Memory allocators**: jemalloc uses AVL for extent trees — read-heavy, latency-sensitive.

### F.2 When Red-Black Beats AVL

- **Write-heavy workloads**: red-black does fewer rotations per insert/delete → faster updates. For a workload with many inserts/deletes, red-black wins despite slightly slower search.
- **General-purpose**: C++ `std::map`, Java `TreeMap` default to red-black — the balanced choice.
- **Simpler delete**: red-black delete is complex but bounded; AVL delete can cascade more rotations.

### F.3 When Treap/Splay Win

- **Treap**: simplest correct implementation of a balanced BST — no complex case analysis, just rotations + priorities. Good for competitive programming and teaching.
- **Splay**: when access patterns have temporal locality (recently accessed items accessed again), splay adapts — O(log d) instead of O(log n). Used in some database buffer managers and network routing tables.

## Appendix G. Implementation Notes — Production Wisdom

1. **Rotations first**: implement and test left/right rotation thoroughly before adding rebalancing — all balanced trees build on this primitive.

2. **Red-black delete sentinel**: use a single shared nil node (always black, leaf) for all null children — eliminates special cases for "child is null."

3. **Parent pointers**: AVL needs them for bottom-up rebalancing; red-black can work without (top-down) but with them is simpler. Trade memory for clarity.

4. **Augmentation**: both AVL and red-black can store subtree sizes/sums for order-statistics — same augmentation as plain BST, maintained during rotations.

5. **Iterative implementation**: recursion risks stack overflow; production code (Linux kernel, databases) uses iterative algorithms with explicit stacks.

## Appendix H. Exercises

1. **Prove** the AVL height bound `h ≤ 1.44·log₂(n+2)` rigorously using the Fibonacci recurrence.

2. **Implement** AVL insert with all four rotation cases (LL, LR, RR, RL). Test on random and adversarial (sorted) inputs — verify height stays O(log n).

3. **Red-black insertion**: implement the full case analysis. Count rotations vs. AVL on the same input sequence.

4. **Treap**: implement insert/delete with random priorities. Prove the expected height is O(log n) by relating to random BST analysis.

5. **Splay tree**: implement splay + all operations. Verify the working-set property: access elements in a skewed pattern and measure amortized cost.

6. **Compare**: benchmark AVL, red-black, treap, and splay on (a) sorted inserts, (b) random inserts, (c) search-heavy, (d) update-heavy workloads. Which wins each?

7. **Augmented AVL**: add subtree sizes for select/rank. Prove operations stay O(log n).

8. **Adversarial input**: construct a sequence of inserts/deletes that maximizes rotations for AVL and red-black. How does the worst case compare to average?

## Appendix I. Further Reading

- **Cormen et al., Chapters 13-14** — red-black trees with full case analysis and proofs.
- **Knuth, TAOCP Vol. 3** — AVL trees (Section 6.2.3) with the original balance-factor analysis.
- **Sleator & Tarjan (1985)** — splay trees and the potential-function method.
- **Seidel & Aragon (1996)** — randomized search trees (treaps) with expected-case analysis.
- **Tarjan, "Data Structures and Network Algorithms"** — weight-balanced trees, an elegant alternative.
- **Linux kernel `rbtree` documentation** — production red-black tree implementation notes.
- **MIT 6.851 lecture notes** — balanced trees with rigorous amortized analysis.

## Appendix J. The Broader Landscape: Beyond the Big Four

The four trees above are the most common, but the design space is richer:

- **Weight-balanced trees (BB[α])**: balance by subtree *size* ratio rather than height — `size(left)/size(node) ∈ [α, 1−α]` for α ≈ 0.29. Guarantees O(log n) height with fewer rotations than AVL on average; the analysis is elegant because size is a static measure (unlike height, which changes).

- **Scapegoat trees**: no per-operation rebalancing; when height exceeds `α·log_{1/α}(n)`, rebuild the subtree at the scapegoat node. Amortized O(log n), simplest correct implementation — used in some textbooks and competitive programming.

- **Skip lists**: not trees at all, but achieve expected O(log n) with probabilistic balancing — simpler than any balanced tree, sometimes faster in practice. Covered in the skip-lists treatise.

- **B-trees**: the external-memory generalization — same balancing philosophy applied to high-fanout nodes. In-memory B-trees (B⁺-tree with small node size) sometimes beat red-black trees on cache behavior.

- **Cache-oblivious trees**: layouts (van Emde Boas) that are cache-optimal without knowing memory parameters — theoretically elegant, practically used in some succinct data structures.

The unifying theme: every balanced tree trades *some* resource (rotations, space, randomness, rebuilds) for the O(log n) height guarantee. The "right" choice depends on which resource is cheapest in your workload — rotations for read-heavy (AVL), update simplicity for write-heavy (red-black), code simplicity for teaching (treap), adaptivity for skewed access (splay).
