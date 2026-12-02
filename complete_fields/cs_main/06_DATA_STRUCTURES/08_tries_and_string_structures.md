---
id: ds.tries
title: Tries, Radix Trees, and String Index Structures
domain: computer_science
subdomain: data-structures
abstract: Prefix trees (tries) and their variants — definition, operations (insert, search, prefix search, delete), compressed tries (radix trees, PATRICIA), and applications in dictionaries, IP routing, autocomplete, and string matching.
keywords: [trie, prefix-tree, radix-tree, patricia, compressed-trie, autocomplete, ip-routing, string-index]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Sedgewick; Cormen et al.; Fredkin "Trie Memory"]
related: [ds.b_trees, ds.hash_tables]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/08_tries_and_string_structures.md
document_type: document
last_reviewed: 2026-11-25
---

# Tries, Radix Trees, and String Index Structures

A **trie** (from "retrieval" — pronounced "try") is a tree where each edge is labeled with a character and each root-to-node path spells a key. Unlike BSTs that compare whole keys, tries compare keys character-by-character, sharing common prefixes — making them ideal for string keys with heavy prefix overlap.

## 1. Basic Trie

### 1.1 Structure

Each node represents a prefix; edges labeled with characters. A node is terminal if it marks the end of a key (or stores the associated value). For alphabet Σ, each node has up to |Σ| children — for strings, typically implemented as hash maps or arrays indexed by character.

### 1.2 Operations

- **Insert(key)**: walk/create path for each character; mark terminal. O(L) where L = key length.
- **Search(key)**: walk path; success iff terminal node reached. O(L).
- **Prefix search**: find all keys with a given prefix — walk to prefix node, DFS subtree. O(L + k) for k matches.
- **Delete**: remove terminal marker, prune childless nodes upward. O(L).
- **Traversal**: DFS yields keys in lexicographic order — O(total characters).

Complexity is O(L) per operation — independent of the number of keys n, unlike hash tables' O(1) average but with L typically small (words ~10 chars, URLs ~50).

### 1.3 Space

O(total characters across all keys) — can be large for many long keys with little sharing; compressed tries address this.

## 2. Compressed Tries: Radix Trees and PATRICIA

**Radix trees** (compressed tries) collapse chains of single-child nodes into one edge labeled with the string segment. This reduces space and speeds traversal — critical for IP routing tables where keys are 32/128-bit addresses.

- **PATRICIA trie** (Practical Algorithm To Retrieve Information Coded in Alphanumeric): binary radix tree for fixed-length binary keys; each internal node branches on one bit position.
- **Crit-bit trees**: variant storing the critical bit position per node — faster for fixed-length keys.
- **Level-compressed tries (LC-trie)**: hybrid balancing path length and level order.

For IP routing ( longest-prefix match), radix trees answer "which route covers this IP" in O(L) where L = address bits — the longest matching prefix wins. This is how routers forward packets at line rate.

## 3. Applications

- **Autocomplete / typeahead**: trie prefix search returns all completions in O(L + k); used in search engines, IDEs.
- **IP routing tables**: radix trees for longest-prefix match — core of internet routing (BGP, OSPF).
- **Spell checkers / dictionaries**: trie stores word list; prefix search finds suggestions.
- **String matching**: Aho–Corasick automaton is a trie with failure links for multi-pattern matching.
- **URL routing / HTTP routers**: trie-based routers match URL paths segment by segment.
- **Genomic suffix structures**: suffix trees/arrays are compressed tries of suffixes (see string-algorithms treatise).
- **IPv6 routing**: 128-bit addresses make radix trees essential — n·128 bits naive vs. compressed path.

## 4. Trie vs. Alternatives

| Structure | Lookup | Prefix search | Space | Best for |
|---|---|---|---|---|
| Hash table | O(1) avg | no | O(n) | exact match only |
| Sorted array | O(log n) | O(log n + k) | O(n) | static, range queries |
| BST | O(L·log n) | limited | O(n) | ordered keys |
| Trie | O(L) | O(L+k) | O(total chars) | string keys, prefixes |
| Radix tree | O(L) | O(L+k) | O(shared prefixes) | IP, fixed-length keys |

Tries win when keys share prefixes and prefix queries matter; hash tables win for exact-match-only with minimal space.

## 5. Implementation Notes

- **Child representation**: array of size |Σ| (fast but wasteful for large alphabets — Unicode has ~1.1M code points); hash map per node (memory-heavy); sorted edge lists (cache-friendly); double-array trie (compact, complex).
- **Alphabet reduction**: for DNA (4 chars) arrays work; for general text use hash maps or compressed edges.
- **Cache efficiency**: trie nodes are scattered — poor locality; compression and layout optimization (van Emde Boas layout) improve cache behavior.
- **Memory**: naive trie uses a pointer per possible character — enormous waste; compressed tries or succinct representations (LOUDS) reduce to ~2 bits per node.

## 6. Advanced Variants

- **Suffix tree**: compressed trie of all suffixes — substring queries in O(m).
- **Suffix automaton**: DAG recognizing all substrings — O(n) states.
- **Burst trie**: hybrid trie+hash for dynamic key sets.
- **HAT-trie / adaptive radix tree (ART)**: cache-optimized trie variants used in modern databases (e.g., ART in some indexes).

## 7. Synthesis

Tries exploit the sequential, prefix-sharing structure of strings to achieve O(key-length) operations independent of collection size. Compression (radix/PATRICIA) makes them practical for fixed-length keys like IP addresses. They are the natural structure for prefix-based queries — autocomplete, routing, dictionaries — where hash tables and balanced trees fall short. Their main cost is space and cache-unfriendly node layout, addressed by compression and succinct encodings.

## Appendix A. Formal Definition and Properties

### A.1 Trie Definition

A **trie** (from "retrieval," coined by Fredkin 1960) is a rooted tree where:

- Each edge is labeled with a character from alphabet Σ.
- Each root-to-node path spells a string — the concatenation of edge labels.
- A node may be marked terminal (stores a value) indicating a key ends there.

Formally, a trie for key set `K ⊆ Σ*` is the minimal tree containing all strings in `K` as root-to-node paths.

### A.2 Key Properties

- **Prefix sharing**: keys sharing a prefix share the path — `"he"`, `"help"`, `"her"` share the `h-e` path.
- **Order independence**: unlike BSTs (which need sorted keys), tries don't care about insertion order.
- **Length-dependent complexity**: operations are O(L) where L = key length, independent of total keys n.
- **No deletion ambiguity**: removing a key doesn't affect others (unlike hash collisions).

## Appendix B. Operations — Pseudocode and Analysis

### B.1 Insert

```
insert(root, key):
    node ← root
    for ch in key:
        if node.child[ch] == null:
            node.child[ch] ← new_node()
        node ← node.child[ch]
    node.is_terminal ← true
    node.value ← value
```

O(L) time, O(L) space worst case (new nodes per character). With compression, amortized space is O(shared prefixes).

### B.2 Search

```
search(root, key):
    node ← root
    for ch in key:
        if node.child[ch] == null: return NOT_FOUND
        node ← node.child[ch]
    return node.is_terminal ? node.value : NOT_FOUND
```

O(L) — walk the path; success iff terminal node reached. Unlike hash tables, no collision resolution needed.

### B.3 Prefix Search (Autocomplete)

```
prefix_search(root, prefix):
    node ← root
    for ch in prefix:
        if node.child[ch] == null: return []
        node ← node.child[ch]
    results ← []
    dfs(node, prefix, results)   // collect all terminal nodes in subtree
    return results
```

O(L + k) where k = number of matches — walk prefix path O(L), then DFS subtree O(k·avg_suffix_len).

### B.4 Delete

Remove terminal marker, then prune childless nodes upward until a node with children or a terminal marker is found. O(L) — must walk back up the path.

## Appendix C. Compressed Tries — Radix Trees in Depth

### C.1 Why Compress?

Naive tries waste space: a key like `"algorithm"` creates 9 nodes even if no other key shares the prefix. Radix trees collapse chains of single-child nodes into one edge labeled with the string segment.

Example: keys `"romance"`, `"romantic"`, `"romp"` — naive trie has separate paths for `r-o-m-a-n-c-e`, `r-o-m-a-n-t-i-c`, `r-o-m-p`. Compressed trie merges `rom` prefix, then branches.

### C.2 PATRICIA Trie (Detailed)

**PATRICIA** = "Practical Algorithm To Retrieve Information Coded in Alphanumeric" (Morrison 1968). A binary radix tree for fixed-length keys (e.g., IP addresses, hash values):

- Each internal node stores a **critical bit position** — the bit index where keys diverge.
- Each edge implicitly represents the bits between branch points.
- Lookup: at each node, check bit `i` of key; go left/right accordingly. O(L/word_size) — process word-at-a-time for binary keys.

For IPv4 (32-bit addresses), PATRICIA lookup is ~5-10 comparisons vs. ~32 for naive bit-by-bit — critical for router line rate.

### C.3 Crit-Bit Trees

Variant storing the critical bit position explicitly per node — faster than PATRICIA for fixed-length keys because no need to recompute divergence points. Used in some routing table implementations.

## Appendix D. Applications — Detailed

### D.1 Autocomplete / Typeahead

Trie prefix search returns all completions in O(L + k). For a dictionary of 100k words, typing "alg" returns "algorithm", "algebra", "algae", … instantly. Used in search engines, IDEs, mobile keyboards.

Optimization: store at each node the list of completions (or top-k by frequency) — trades space for O(1) prefix lookup after O(L) walk.

### D.2 IP Routing — Longest Prefix Match

Routers maintain radix trees of routing table entries: `10.0.0.0/8 → ISP-A`, `10.1.0.0/16 → ISP-B`. For destination `10.1.2.3`, find the *longest* matching prefix — `10.1.0.0/16` wins over `10.0.0.0/8`. Radix trees answer this in O(32) for IPv4, O(128) for IPv6 — the longest-match semantics of CIDR routing.

This is how the entire internet forwards packets: every router has a radix tree (or compressed variant like DIR-24-8) for longest-prefix match at line rate.

### D.3 Aho-Corasick Automaton

A trie augmented with **failure links** (like KMP's failure function) for multi-pattern matching: find all occurrences of any pattern from a set in a text in O(n + m + z) where n = text length, m = total pattern length, z = matches. Used in intrusion detection (Snort), spell checking, bioinformatics motif search.

### D.4 Suffix Trees and Arrays

A **suffix tree** is a compressed trie of all suffixes of a string — substring queries in O(m) where m = pattern length. Used in bioinformatics (finding motifs in DNA), text indexing, plagiarism detection. Space O(n) but complex to build (Ukkonen's algorithm O(n) online construction).

A **suffix array** is a sorted array of suffix indices — simpler, O(n) space, O(m log n) search via binary search + LCP. Often preferred over suffix trees for memory-constrained applications.

## Appendix E. Trie vs. Alternatives — When Each Wins

| Structure | Lookup | Prefix search | Space | Best for |
|---|---|---|---|---|
| Hash table | O(1) avg | no | O(n) | exact match only |
| Sorted array | O(log n) | O(log n + k) | O(n) | static, range queries |
| BST | O(L·log n) | limited | O(n) | ordered keys |
| Trie | O(L) | O(L+k) | O(total chars) | string keys, prefixes |
| Radix tree | O(L/w) | O(L/w+k) | O(shared prefixes) | IP, fixed-length keys |
| Suffix tree | O(m) substring | n/a | O(n) | substring search |
| DAWG/minimal DFA | O(L) | n/a | O(distinct substrings) | pattern matching |

Tries win when keys share prefixes and prefix queries matter; hash tables win for exact-match-only with minimal space; suffix structures win for substring search.

## Appendix F. Implementation Notes — Production Wisdom

1. **Child representation**: 
   - Array of size |Σ|: fastest lookup (O(1) per char) but wasteful for large alphabets — Unicode has ~1.1M code points.
   - Hash map per node: memory-heavy (each node has a map overhead).
   - Sorted edge list: cache-friendly, O(log deg) per char.
   - **Double-array trie**: two arrays (base + check) encoding transitions — compact, cache-friendly, complex to implement. Used in high-performance dictionaries.
   - **LOUDS (Level-Order Unary Degree Sequence)**: succinct trie representation — ~2 bits per node, supports navigation without pointers.

2. **Alphabet reduction**: for DNA (4 chars: A,C,G,T) arrays work perfectly; for general text use hash maps or compressed edges.

3. **Cache efficiency**: trie nodes are scattered — poor locality. van Emde Boas layout or BFS-order layout improves cache behavior. ART (Adaptive Radix Tree) uses path compression + leaf compression for cache optimization.

4. **Memory**: naive trie uses a pointer per possible character — enormous waste. Compressed tries or succinct representations reduce to ~2-4 bits per node.

## Appendix G. Advanced Variants

### G.1 Burst Trie

Hybrid trie+hash: initially a hash table; when a bucket grows large, "burst" it into a trie node. Combines hash table's space efficiency with trie's prefix search — good for dynamic key sets with skewed distribution.

### G.2 HAT-Trie / Adaptive Radix Tree (ART)

Cache-optimized trie variants:

- **HAT-trie**: combines trie with B-tree-like bucket arrays for cache efficiency.
- **ART** (Leis et al., 2013): used in some databases (e.g., SAP HANA) — path compression + lazy expansion + SIMD-optimized node operations. ~3-5× faster than naive trie for in-memory indexing.

### G.3 Minimal DFA / DAWG

A **directed acyclic word graph (DAWG)** or **minimal acyclic DFA** merges equivalent subtrees — the smallest DFA recognizing a finite language. For a dictionary, DAWG uses O(distinct substrings) space vs. trie's O(total characters) — significant savings for large dictionaries. Used in spell checkers and morphological analyzers.

## Appendix H. Exercises

1. **Implement** a basic trie with insert/search/prefix-search/delete. Measure space usage for a dictionary of 100k words.

2. **Compress** your trie into a radix tree. Compare space and lookup speed vs. naive trie.

3. **PATRICIA trie**: implement for 32-bit IPv4 addresses. Insert a routing table, implement longest-prefix-match lookup. Test with real BGP routing data.

4. **Aho-Corasick**: build the automaton for a set of patterns, implement multi-pattern search. Verify O(n + m + z) complexity.

5. **Suffix array**: implement suffix array construction (prefix-doubling O(n log n) or SA-IS O(n)). Use it for substring search and compare to suffix tree.

6. **Double-array trie**: research and implement the double-array representation. Measure space vs. pointer-based trie.

7. **Autocomplete ranking**: extend prefix search to return top-k completions by frequency. Store frequency at terminal nodes and implement a max-heap for top-k.

8. **Cache optimization**: implement van Emde Boas layout for a trie and measure cache misses vs. BFS layout.

## Appendix I. Further Reading

- **Fredkin, "Trie Memory"** (1960) — the original trie paper.
- **Morrison, "PATRICIA"** (1968) — the compressed trie for binary keys.
- **Sedgewick, *Algorithms*** — trie chapter with implementation details.
- **Aho & Corasick (1975)** — the multi-pattern matching automaton.
- **Ukkonen (1995)** — linear-time suffix tree construction.
- **Leis et al., "The Adaptive Radix Tree"** (2013) — ART paper with cache-optimization details.
- **Knuth, TAOCP Vol. 3** — tries in the context of string searching and retrieval.
- **GeeksforGeeks / competitive programming resources** — practical trie implementations for interviews.

## Appendix J. Tries in the Wild — Where They Hide

### J.1 Inside Every Router

Every internet router uses a radix tree (or variant like DIR-24-8, Poptrie) for longest-prefix-match routing. When a packet arrives with destination IP `142.250.80.46`, the router's radix tree finds the most specific matching route in microseconds — this happens billions of times per second globally. The trie structure is so fundamental to networking that specialized hardware (TCAMs) and algorithms (Dir-24-8 bitmap) exist specifically to accelerate it.

### J.2 Inside Every Compiler

Compilers use tries for keyword recognition: the lexer checks if an identifier matches a keyword (`if`, `while`, `return`) via a trie or DAWG — O(L) per token instead of O(L·k) for k keywords. Modern compilers (LLVM, GCC) use perfect hashing or DAWGs generated at compile time for maximum speed.

### J.3 Inside Search Engines

Autocomplete, spell correction, and "search as you type" all use tries or their compressed variants. Elasticsearch's edge-ngram tokenizer, Google's search suggestions, and every IDE's code completion rely on prefix-search structures. The trie is the invisible workhorse behind "did you mean…" and instant suggestions.

### J.4 Inside Bioinformatics

Suffix trees and suffix arrays — compressed tries of suffixes — are fundamental to DNA sequence analysis. Finding a motif (short pattern) in a genome of 3 billion bases is O(m) with a suffix tree vs. O(n·m) naive. Tools like BLAST, Bowtie, and BWA all use suffix-based indices for read mapping.

### J.5 Inside Key-Value Stores

Some databases use tries for ordered string keys: LMDB uses a B+ tree variant, but some in-memory indexes (e.g., Adaptive Radix Trees in SAP HANA, Masstree's trie-based structure) use tries for cache-efficient ordered access. The trie's prefix-sharing property makes it natural for hierarchical keys (URLs, file paths, JSON keys).

### J.6 The Design Lesson

Tries teach a general principle: **when your keys have internal structure (shared prefixes, hierarchical organization), exploit it.** Hash tables treat keys as opaque blobs — fast but structure-agnostic. Tries decompose keys into characters and share common structure — slower per-key but enabling prefix operations impossible for hashes. The right choice depends on whether your workload cares about prefixes, ranges, or just exact matches.

### J.7 Tries vs. Hash Tables — The Fundamental Trade

This is worth emphasizing because it's the most common design decision for string-keyed dictionaries:

- **Hash table**: O(1) average lookup, O(n) space, no prefix queries, no ordering, excellent cache behavior for the table array itself.
- **Trie**: O(L) lookup (L = key length), O(total chars) space worst case, O(L + k) prefix queries, lexicographic ordering via DFS, poor cache behavior due to scattered nodes.

For pure exact-match lookups with short keys and no prefix needs, hash tables win — simpler, faster, less memory. For autocomplete, dictionaries, IP routing, or any prefix-based query, tries are essential. The modern compromise: **hash table for exact match + trie for prefix search** (or a compressed trie like ART that tries to get both).

A useful heuristic: if your keys are strings and you ever need to ask "what keys start with X?" or "what's the lexicographic successor of X?" — you need a trie. If you only ever ask "does key X exist?" — a hash table suffices and is simpler. And if you need to find all occurrences of patterns within a text, you need a suffix structure — the trie family covers all three cases with elegant efficiency and predictable O(key-length) performance regardless of the total number of keys stored.
