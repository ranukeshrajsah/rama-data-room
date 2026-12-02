---
id: ds.skip_lists
title: Skip Lists and Self-Adjusting Search Structures
domain: computer_science
subdomain: data-structures
abstract: Skip lists — probabilistic alternatives to balanced trees — their layered structure, expected O(log n) operations, comparison with treaps/splay trees, and applications; plus a survey of self-adjusting structures (move-to-front, transpose heuristics).
keywords: [skip-list, probabilistic, self-adjusting, move-to-front, treap, expected-log-n]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Pugh "Skip Lists: A Probabilistic Alternative to Balanced Trees" 1990; Sedgewick]
evidence_class: mathematically_proven
related: [ds.balanced_trees, ds.binary_search_trees, ds.hash_tables]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/14_skip_lists_and_self_adjusting.md
document_type: document
last_reviewed: 2026-11-25
---

# Skip Lists and Self-Adjusting Search Structures


## Part I: Skip Lists

A **skip list** is a probabilistic sorted structure that provides expected O(log n) search, insert, and delete — serving as a simpler alternative to balanced trees. Invented by Pugh (1990), it replaces tree balancing with randomization.

### 1. Structure

A skip list is a hierarchy of sorted linked lists:

- **Level 0**: all elements in sorted order.
- **Level i**: a random subset of level i−1 elements, each promoted with probability p (typically 1/2 or 1/4).
- **Top level**: typically one element.

Each element appears in consecutive levels up to its chosen height. Search starts at the top level, moves right while the next key is smaller, drops down a level when it isn't, and repeats — like binary search on a linked structure.

### 2. Operations — Expected O(log n)

- **Search**: at each level, scan right until overshooting, then drop down. Expected O(log_{1/p} n) comparisons.
- **Insert**: search for position at each level, insert node with random height, update forward pointers.
- **Delete**: search for node at each level, splice it out.

With p=1/2, expected height ≈ 2·log₂ n levels... actually expected number of levels ≈ log₂ n, and search path length ≈ 2·log₂ n expected comparisons.

### 3. Analysis Intuition

The random promotion creates an implicit balanced structure: each element's "tower" height is geometric; the expected search path is O(log n). Unlike balanced trees, there is no worst-case guarantee — but the probability of a bad structure is exponentially small, and rebuilding is cheap.

### 4. Advantages over Balanced Trees

- **Much simpler code**: no rotations, no balance factors, no color flips — insert/delete are straightforward pointer updates.
- **Natural concurrency**: lock-free skip lists exist (used in some concurrent maps) because updates are local.
- **Expected vs. worst case**: O(log n) expected is acceptable when worst case is rare.

### 5. Disadvantages

- **Expected not worst-case**: adversarial random seeds could degrade (mitigated by cryptographic-quality RNG).
- **Pointer overhead**: each node stores forward[] array — variable size; cache-unfriendly like other pointer structures.
- **Space**: O(n) expected nodes but with variable pointers per level.

## Part II: Self-Adjusting Structures

Self-adjusting structures modify themselves on access to exploit temporal locality — recently-used items become cheaper to access.

### Move-to-Front (MTF) Heuristic

For linked lists: on access, move the element to the front. Amortized analysis shows total access cost over a sequence is within a constant factor of optimal offline (dynamic finger / working set properties). Used in self-organizing lists, some cache replacement policies.

### Transpose Heuristic

Swap accessed element with its predecessor — simpler but weaker guarantees than MTF.

### Splay Trees

Covered in the balanced-trees treatise: splaying moves accessed nodes to root, giving amortized O(log n) and the working-set property — accessing recently-used items is O(log d) where d = distinct items since last access.

### Frequency-Count Methods

Maintain access counts; periodically reorganize (e.g., rebuild Huffman-like trees, move-to-root). Used in some file systems and network caches.

## Part III: Comparison

| Structure | Balance | Search | Insert/Delete | Implementation | Worst case |
|---|---|---|---|---|---|
| Skip list | probabilistic | O(log n) exp | O(log n) exp | simple | O(n) rare |
| Treap | randomized heap | O(log n) exp | O(log n) exp | simple | O(n) rare |
| AVL | strict | O(log n) | O(log n) | complex | O(log n) |
| Red-black | relaxed | O(log n) | O(log n) | complex | O(log n) |
| Splay | self-adjusting | amortized O(log n) | amortized O(log n) | medium | O(n) per op |

## Part IV: Synthesis

Skip lists trade worst-case guarantees for implementation simplicity — randomization replaces the balancing machinery of AVL/red-black trees. They are the pragmatic choice when expected O(log n) suffices and code clarity matters. Self-adjusting structures (MTF, splay) take a different approach: adapt to access patterns rather than maintain balance, excelling when workloads have temporal locality.

## Part II: Skip Lists — Analysis in Depth

### 1. Expected Search Path Length

With promotion probability p (typically 1/2), each element's height is geometric: P(height ≥ k) = p^(k−1). The expected number of levels is ~log_{1/p} n... more precisely, the tallest tower has expected height ≈ log_{1/p} n + O(1).

Search cost analysis: at each level, the algorithm scans right until the next key exceeds the target, then drops down. The expected number of rightward steps per level is 1/p (the expected gap between towers tall enough to appear at that level). With ~log_{1/p} n levels, total expected comparisons ≈ (1/p)·log_{1/p} n. For p = 1/2: 2·log₂ n expected comparisons — twice the ideal binary search's log₂ n, but on a linked structure with O(1) pointer updates.

A cleaner way to see it: the skip list implicitly defines a random binary-search-tree-like structure; expected depth is O(log n) because tower heights are i.i.d. geometric — analogous to a random treap's expected O(log n) height.

### 2. Search Algorithm Pseudocode

```
search(key):
    x = header                    // dummy head node at top level
    for level from top_level downto 0:
        while x.forward[level] != null and x.forward[level].key < key:
            x = x.forward[level]   // scan right at this level
        // x is now the rightmost node at this level with key < target
    x = x.forward[0]               // first node >= key at bottom level
    if x != null and x.key == key: return x.value
    return NOT_FOUND
```

The header node has forward pointers at all levels, all initially null. top_level tracks the highest nonempty level.

### 3. Insert and Delete

**Insert(key, value)**: search while recording, at each level, the last node whose key < target (`update[]` array of predecessors). Generate a random height for the new node (flip a coin per level until tails). If new height > top_level, initialize new top levels with header as predecessor. Splice the node in at each level: `x.forward[level] = update[level].forward[level]; update[level].forward[level] = x`. Update top_level if needed. Expected O(log n) time.

**Delete(key)**: search recording predecessors at each level, find the node, splice it out at all its levels, free it. If top level becomes empty, decrement top_level. Expected O(log n).

The `update[]` array is the key implementation detail — without it you'd rescan for predecessors at each level, still O(log n) expected but with worse constants.

### 4. Concurrency

Skip lists are naturally amenable to concurrent implementation because updates are local pointer operations:

- **Fine-grained locking**: one lock per node (or per level) allows concurrent reads (lock-free reads possible since forward pointers only change atomically) and serialized writes to overlapping regions.
- **Lock-free skip lists**: Heller et al. and Herlihy et al. developed wait-free/lock-free variants using atomic compare-and-swap on forward pointers and careful level management. Used in some concurrent ordered maps.
- **Read-mostly workloads**: readers traverse without locks; writers take locks only on affected nodes.

This is a major advantage over balanced trees, where rotations touch many nodes and complicate concurrent access.

### 5. Deterministic and Practical Variants

- **Deterministic skip lists**: replace random promotion with a rule (e.g., based on key hash or a counter) — guarantees balance without randomness but loses the clean probabilistic analysis.
- **1-2 skip lists / buddy skip lists**: restricted variants with better constants.
- **Skip lists in production**: Redis's sorted sets use a skip list + hash table; some concurrent maps (e.g., Java's `ConcurrentSkipListMap`) are skip lists; LevelDB/RocksDB use skip-list-like structures for memtables (actually they use a custom skip list).

### 6. Comparison with Treaps

A **treap** is a BST with heap-ordered priorities — expected O(log n) because random priorities give expected-balanced BST shape. Skip lists and treaps are closely related: both use randomness to avoid balancing, both give expected O(log n). Differences:

- Skip lists: simpler insert/delete (no rotations), better concurrency, but variable node size (forward[] array).
- Treaps: fixed node size (left/right/parent pointers + priority), simpler memory layout, but rotations during insert/delete.
- Both degrade to O(n) with adversarial random seeds — mitigated by cryptographic RNG.

## Part III: Self-Adjusting Structures — Theory

### 1. Move-to-Front (MTF) — Competitive Analysis

For a list of n items accessed by a sequence of requests, MTF moves each accessed item to the front. The **competitive ratio** is 2: MTF's total cost is at most 2× the optimal offline algorithm's cost (Belady-style analysis). More strongly, MTF satisfies the **working-set property**: accessing an item costs O(log d) where d = number of distinct items accessed since its last access — matching the best possible for temporal locality.

Proof sketch of 2-competitiveness: charge each MTF access cost to inversions created; each inversion can be charged to the optimal algorithm at most once... the standard result (Sleator & Tarjan 1985) shows MTF is 2-competitive against the optimal offline list-update algorithm.

### 2. Splay Trees — The Amortized Powerhouse

Splaying (move accessed node to root via rotations) gives a BST with remarkable amortized properties:

- **Amortized O(log n)** per operation — even though a single splay can be O(n).
- **Working-set property**: accessing an item recently accessed is O(log d) where d = distinct items since last access — adapts to locality better than any balanced tree.
- **Static optimality**: for a fixed access distribution, splay trees perform within O(1) of the optimal static BST — they learn the access frequencies.
- **Sequential access theorem**: accessing all n items in order takes O(n) total — splaying exploits sequentiality that balanced trees don't.

Splay trees are the theoretical champion of adaptive data structures but have poor constants (rotations on every access) and worst-case O(n) per operation — rarely used in production but foundational in theory.

### 3. Other Self-Adjusting Heuristics

- **Transpose**: swap accessed item with predecessor — simpler than MTF but weaker guarantees; sometimes preferred for stability (doesn't disturb ordering as aggressively).
- **Move-ahead-k**: move accessed item k positions forward — tunable between transpose (k=1) and MTF (k=∞); used in some file-system and network caches.
- **Frequency-count**: maintain access counts, periodically rebuild a Huffman-like optimal BST — static optimality approximation.
- **Self-organizing lists in practice**: MTF used in some cache replacement policies, self-organizing maps in certain languages, and list-update problems in theory.

### 4. When Self-Adjusting Wins

Self-adjusting structures excel when:

- **Temporal locality** is strong (working set fits in cache).
- **Access distribution is skewed** (few hot items) — splay/MTF adapt automatically.
- **No prior knowledge** of access patterns — they learn online.
- **Amortized guarantees suffice** — occasional expensive operations acceptable.

They lose when access patterns are uniform random (no locality to exploit) or when worst-case per-operation latency matters (splay's O(n) worst case).

## Part IV: Practical Selection Guide

| Need | Choose |
|---|---|
| Ordered map, simple code, expected O(log n) | Skip list |
| Ordered map, worst-case O(log n) required | AVL / red-black |
| Ordered map, concurrent access | Skip list (lock-free variants) or concurrent B-tree |
| Ordered map, adaptive to locality | Splay tree (if amortized OK) |
| List with temporal locality | MTF list |
| Priority queue | Heap (not self-adjusting) |
| Static ordered data | Sorted array |

## Exercises

1. Implement a skip list with p = 1/2. Instrument it to count comparisons per search; compare against a balanced BST on the same keys. Verify expected ~2·log₂ n.
2. Prove the expected number of levels in a skip list is ~log₂ n for p = 1/2. Hint: the tallest tower height is the max of n geometric random variables.
3. Implement MTF on a linked list and measure total access cost vs. a static ordering on (a) Zipf-distributed accesses, (b) uniform random accesses. Verify MTF wins on Zipf, ties/loses slightly on uniform.
4. Trace splay tree operations: insert, search, delete with splaying. Show the rotations for a few cases and verify the amortized O(log n) via the potential method (optional: read Sleator-Tarjan).
5. Design a skip list variant with deterministic promotion (e.g., promote every other element at each level). Analyze whether it still gives O(log n) or degenerates.
6. Compare skip list vs. treap for a concurrent ordered map: which is easier to make lock-free, and why?

## Part V: Deterministic Alternatives and Hybrids

### 1. When Randomness Is Unacceptable

Skip lists rely on randomization for balance — in adversarial settings (cryptographic contexts, deterministic replay, reproducible builds) randomness is problematic. Alternatives:

- **Deterministic skip lists**: promote elements based on a fixed rule (e.g., every element whose key hash mod 2^k == 0 goes to level k). Guarantees balance without RNG but requires careful hash selection to avoid adversarial keys.
- **B-trees / B+ trees**: deterministic, cache-friendly, worst-case O(log_B n) — the standard for disk and many in-memory ordered maps.
- **Balanced BSTs** (AVL, red-black): deterministic O(log n) worst case — more complex code but no probabilistic assumptions.
- **Packed memory arrays / B-trees with large nodes**: cache-oblivious layouts that are deterministic and cache-friendly.

### 2. Skip-List Hybrids in Production

Several production systems use skip-list variants:

- **Redis sorted sets**: skip list + hash table for O(1) score→member and O(log n) rank/range queries. The skip list provides ordering; the hash table provides direct access.
- **LevelDB/RocksDB memtables**: a custom skip list maps keys to values in memory before flushing to SSTables — chosen for simplicity and cache-friendly sequential scans.
- **Java's ConcurrentSkipListMap**: a concurrent skip list implementing `ConcurrentNavigableMap` — provides sorted iteration, range queries, and thread-safe access without locks (fine-grained CAS on forward pointers).
- **Erlang/Elixir ordered sets**: some implementations use skip lists for their balance of simplicity and performance.

### 3. Self-Adjusting Lists in Operating Systems

MTF and transpose heuristics appear in:

- **File system block caches**: some systems use MTF for recently-accessed blocks.
- **Network interface queues**: packet scheduling sometimes uses self-adjusting priorities.
- **CPU branch predictors**: conceptually similar — adapt to access patterns.
- **Web server caches**: LRU (a form of recency-based self-adjustment) is the dominant policy, but LFU/ARC variants handle skewed workloads better.

## Part VI: Theoretical Connections

### 1. Skip Lists and Random Treaps

There is a deep equivalence: a skip list with p = 1/2 is structurally similar to a random treap (BST with random priorities). Both produce expected O(log n) depth because the randomization creates balanced trees in expectation. The skip list's levels correspond to treap subtrees; the forward pointers correspond to BST structure. Understanding one illuminates the other.

### 2. Self-Adjusting and Competitive Analysis

The competitive analysis of self-adjusting structures (MTF, splay, paging algorithms like LRU) forms a coherent theory: an online algorithm's cost is compared to an optimal offline algorithm (Belady for paging, optimal list ordering for MTF). The results — MTF is 2-competitive, LRU paging is k-competitive — establish fundamental limits on online algorithms and show that simple heuristics can be near-optimal.

### 3. Amortized vs. Expected Analysis

Skip lists use **expected** analysis (average over random choices); splay trees use **amortized** analysis (average over operation sequences). Both give "good on average" guarantees but differ: expected bounds hold for each operation with high probability, while amortized bounds allow occasional expensive operations compensated by cheap ones. For latency-sensitive systems, expected bounds (skip lists) may be preferable; for throughput, amortized (splay) may suffice.

## Part VII: Exercises — Extended

7. Implement a deterministic skip list where promotion is based on key % 4 == 0 (25% promotion). Verify it maintains balance and analyze whether the O(log n) bound still holds.
8. Compare a skip list and a treap for the same workload: insert 10⁶ random keys, then perform 10⁶ searches. Measure wall-clock time, memory usage, and cache misses (use `perf` or similar).
9. Implement MTF and transpose on the same access trace. For a Zipf distribution with skew parameter s = 1.0 and n = 1000 items, 10⁶ accesses: which performs better, and why?
10. Research a production system's ordered-map implementation (Redis, Java ConcurrentSkipListMap, LevelDB memtable). Write a paragraph explaining why they chose their structure.

## Part IX: Implementation Notes

### Skip List Implementation Tips

- **Header node**: maintain a header with forward pointers at all levels — simplifies edge cases (empty list, search past end).
- **Random height generation**: flip a coin per level until tails; expected height ~2 for p=1/2 — most nodes are level 0 only.
- **Update array**: during search, record the last node at each level — needed for insert/delete to splice correctly.
- **Memory layout**: allocate nodes with a forward[] array sized to their height — variable-size nodes complicate allocation; some implementations use a max-height array with unused slots wasted.
- **Choice of p**: p = 1/2 gives ~2·log₂ n expected comparisons; p = 1/4 gives fewer levels but longer scans per level — p between 1/4 and 1/2 is typical.

### Self-Adjusting Implementation Tips

- **MTF on arrays**: for small lists, moving elements is O(n) — use linked lists or accept the cost for n < ~100.
- **Splay tree rotations**: implement carefully — zig-zag (double rotation) vs. zig-zig (single) cases matter for amortized bounds.
- **Frequency counts**: use saturating counters or periodic decay to prevent overflow and adapt to changing distributions.

## Part VIII: Common Pitfalls

- **Assuming expected O(log n) means always fast**: skip lists have variance — adversarial random seeds or unlucky promotions can degrade; use cryptographic RNG for untrusted inputs.
- **Ignoring pointer overhead**: skip list nodes store forward[] arrays of variable size — memory overhead exceeds simple linked lists; for space-critical applications, treaps or arrays may be better.
- **Using splay trees for latency-sensitive workloads**: amortized O(log n) means occasional O(n) operations — unacceptable for real-time systems.
- **Forgetting MTF's weaknesses**: MTF performs poorly on uniform random access (no locality to exploit) and can be unstable for some access patterns.
- **Not considering cache effects**: skip lists and treaps are pointer-heavy — poor cache behavior vs. array-based structures; for large n, B-trees or sorted arrays may win despite worse asymptotics.

## Further Reading

- Pugh, "Skip Lists: A Probabilistic Alternative to Balanced Trees," 1990 — the original paper.
- Sleator & Tarjan, "Amortized Efficiency of List Update and Paging Rules," JACM 1985 — MTF competitive analysis.
- Sleator & Tarjan, "Self-Adjusting Binary Search Trees," JACM 1985 — splay tree theory.
- Herlihy et al., "A Provably Correct Scalable Concurrent Skip List" — concurrent skip lists.
- Redis documentation on sorted sets — production skip-list usage.
