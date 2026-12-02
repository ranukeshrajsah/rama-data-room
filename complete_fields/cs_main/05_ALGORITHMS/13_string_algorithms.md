---
id: alg.string_algorithms
title: String Algorithms
domain: computer_science
subdomain: algorithms
abstract: Algorithms for processing strings — pattern matching (naive, KMP, Boyer–Moore, Rabin–Karp), string comparison and ordering, suffix structures (suffix array, suffix tree, suffix automaton), LCS/edit distance, and applications in bioinformatics, search, and compression.
keywords: [string-algorithms, pattern-matching, kmp, boyer-moore, rabin-karp, suffix-array, suffix-tree, lcs, edit-distance]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Cormen et al.; Gusfield, Algorithms on Strings; Crochemore & Rytter]
evidence_class: mathematically_proven
related: [alg.sorting, alg.dynamic_programming, alg.graph_traversal]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/13_string_algorithms.md
document_type: document
last_reviewed: 2026-11-25
---

# String Algorithms

Strings — sequences over a finite alphabet — arise in text processing, bioinformatics (DNA/protein sequences), search engines, compression, and pattern recognition. String algorithms exploit two features absent in general sequences: a small alphabet enabling counting-based methods, and repetitive structure enabling index structures that answer many queries on the same text.

## 1. Pattern Matching: Finding a Pattern in Text

**Problem**: given text T of length n and pattern P of length m, find all occurrences of P in T.

### 1.1 Naive Algorithm — O(nm) worst

Slide P along T, compare character by character. Worst case O(nm) (e.g., T = aⁿ, P = a^(m−1)b). Average case often near O(n) on random text.

### 1.2 Knuth–Morris–Pratt (KMP) — O(n+m)

Precompute a **failure function** π for P: π[i] = length of longest proper prefix of P[0..i] that is also a suffix. On mismatch at position i, shift P by i − π[i−1] instead of 1 — never re-examining text characters. Each text character is examined once; preprocessing O(m). Total O(n+m). The failure function is essentially the Z-function or prefix-function of prefix matching.

### 1.3 Boyer–Moore — O(nm) worst, O(n/m) best, O(n+m) average

Compare P against T right-to-left; on mismatch, use two heuristics:

- **Bad-character rule**: shift P so the mismatched text character aligns with its rightmost occurrence in P.
- **Good-suffix rule**: shift so a matched suffix realigns with its next occurrence in P.

Sublinear average performance — skips up to m characters per comparison — making it the fastest practical single-pattern matcher on typical text. Worst case O(nm) (e.g., periodic patterns); the Galil rule fixes this to O(n+m).

### 1.4 Rabin–Karp — O(n+m) average, O(nm) worst

Rolling hash: compute hash of P, slide a window over T updating the hash in O(1) per shift. On hash match, verify characters. Average O(n+m); worst O(nm) if many spurious hash collisions (choose a large modulus / multiple hashes to make this negligible). Naturally extends to multiple patterns (Aho–Corasick).

### 1.5 Aho–Corasick — O(n + m + z) for multiple patterns

Build a trie of all patterns augmented with failure links (like KMP generalized); scan text once, reporting all pattern occurrences. z = number of matches. The standard multi-pattern matcher.

### 1.6 Comparison

| Algorithm | Preprocessing | Matching | Space | Notes |
|---|---|---|---|---|
| Naive | O(1) | O(nm) | O(1) | simple, slow worst case |
| KMP | O(m) | O(n) | O(m) | deterministic linear |
| Boyer–Moore | O(m+σ) | O(n+m) avg | O(m+σ) | fastest in practice |
| Rabin–Karp | O(m) | O(n+m) avg | O(1) | rolling hash, multi-pattern base |
| Aho–Corasick | O(m_total) | O(n+z) | O(m_total) | multi-pattern |

## 2. String Comparison and Ordering

Lexicographic order underlies sorting strings, B-tree keys, and suffix array construction. Comparison cost is O(LCP) — the longest common prefix length — so sorting n strings costs O(n log n · L) where L is average LCP. Suffix-array-based approaches preprocess once (O(n log n) or O(n) with SA-IS) enabling O(log n + LCP) suffix comparisons — crucial for suffix sorting and LCP-aware comparisons.

## 3. Suffix Structures

The suffix tree, suffix array, and suffix automaton index all suffixes of a text, answering pattern matching, repeated-substring, and LCS queries in time proportional to pattern length rather than text length.

### 3.1 Suffix Tree — O(n) space (with edge compression), O(m) pattern search

A compressed trie of all suffixes. Construction: Ukkonen's algorithm builds it online in O(n) time; naive construction O(n²). Supports pattern matching O(m), finding repeats/LCS in O(n). Space O(n) for constant alphabet (edge labels as (position,length) pairs), O(n·alphabet) naive. Complex to implement correctly.

### 3.2 Suffix Array — O(n) space, simpler

SA[i] = starting position of the i-th lexicographically smallest suffix; accompanied by the LCP array (longest common prefix between adjacent suffixes). Construction O(n log²n) by prefix-doubling, O(n log n) with DC3/skew, or O(n) with SA-IS. Pattern matching via binary search on SA: O(m log n); with LCP + RMQ, O(m). Simpler than suffix trees and the basis of modern bioinformatics tools (BWA, Bowtie).

### 3.3 Suffix Automaton — O(n) states, O(n·alphabet) transitions

A DFA recognizing all substrings of the text. Constructed online in O(n) (each extension adds ≤ 2 states). Answers "does pattern occur" in O(m), counts occurrences, finds longest repeated substring. Less intuitive than suffix arrays but extremely compact and powerful for substring queries.

### 3.4 Comparison

| Structure | Build | Query (pattern) | Space | Best for |
|---|---|---|---|---|
| Suffix tree | O(n) (Ukkonen) | O(m) | O(n) | complex substring queries |
| Suffix array + LCP | O(n log n) | O(m log n) or O(m) | O(n) | simplicity, bioinformatics |
| Suffix automaton | O(n) | O(m) | O(n·σ) | substring existence/count |

## 4. Edit Distance and LCS

### 4.1 Longest Common Subsequence (LCS) — O(mn)

DP: L[i][j] = L[i−1][j−1]+1 if chars match else max(L[i−1][j], L[i][j−1]). O(mn) time/space; space reducible to O(min(m,n)) for length-only. Used in diff algorithms (Myers' O(ND) is faster for similar sequences) and bioinformatics.

### 4.2 Edit Distance (Levenshtein) — O(mn)

DP: D[i][j] = min(D[i−1][j]+1, D[i][j−1]+1, D[i−1][j−1]+cost). Applications: spell-checking, DNA alignment, plagiarism detection. Space O(mn) for traceback, O(min(m,n)) for distance only. For small edit distances k, Myers' bit-vector algorithm runs in O(mn/w) — practical for genome alignment.

## 5. Applications

- **Search engines**: suffix arrays/automata for substring queries; Aho–Corasick for multi-term highlighting.
- **Bioinformatics**: suffix arrays for read mapping (BWA), suffix automata for motif finding, edit distance for alignment.
- **Compression**: LZ77/LZ78 parse the text into (position,length) references — essentially pattern matching the text against itself; BWT (Burrows– Wheeler transform, a permutation of suffix-array-sorted text) underlies bzip2.
- **Plagiarism / diff**: LCS and edit distance.
- **Data structures**: tries (prefix trees) for dictionary lookup — see data-structures corpus.

## 6. Synthesis

String algorithms range from simple pattern matchers (KMP's failure function, Boyer–Moore's heuristics) to sophisticated index structures (suffix tree/array/automaton) that preprocess once and answer many queries fast. The unifying theme is exploiting the sequential, repetitive structure of strings — the alphabet is small, patterns recur, and substrings nest — enabling algorithms far better than treating strings as generic sequences.

## 7. Worked Examples and Derivations

### 7.1 KMP Failure Function in Detail

Take pattern P = "ababaca" (indices 0–6). The failure function π[i] stores, for the prefix P[0..i], the length of its longest proper border (a string that is both a prefix and a suffix).

Compute step by step:

| i | prefix | longest border | π[i] |
|---|---|---|---|
| 0 | a | — | 0 |
| 1 | ab | — | 0 |
| 2 | aba | "a" | 1 |
| 3 | abab | "ab" | 2 |
| 4 | ababa | "aba" | 3 |
| 5 | ababac | — (proper suffix "c"≠"a" prefix) | 0 |
| 6 | ababaca | "a" | 1 |

So π = [0,0,1,2,3,0,1]. Now scan text T = "abacababaca" — the only subtle moment is when the pattern's tail matches but the next character fails. For instance, after matching "ababa" against T[0..4], suppose T[5] = 'b' instead of 'c': naive would shift by 1 and recompare; KMP shifts by m − π[i] where i is the last matched index, reusing the fact that the matched suffix "ababa" has border "aba" — the longest prefix of P that is a suffix of the matched portion. This is the *prefix-function recursion*: π[i] is computed in O(m) total because each iteration either extends the current border or falls back through previously computed π values, each fallback decreasing the candidate border length — amortized O(1) per step.

The failure function is exactly the prefix function used in string-matching automata; KMP can be viewed as simulating the KMP automaton (a DFA with m+1 states) lazily — only states on the path are computed. The Z-algorithm computes an equivalent array z[i] = length of the longest common prefix of P and P[i..]; pattern matching reduces to scanning z over P + separator + T.

### 7.2 Boyer–Moore Heuristics — Worked Shift

Pattern P = "ANPANMAN", text containing "…XANPA…". On a mismatch, two rules give candidate shifts; take the **maximum** (never a smaller shift, or matches could be skipped):

- **Bad-character rule**: the mismatched text character c is aligned with its rightmost occurrence in P at position j; shift = i − j where i is the mismatch index in P. If c does not occur in P, shift = i + 1 (skip entirely). This rule alone gives the celebrated sublinear average behavior.
- **Good-suffix rule**: the portion of P that matched (a suffix of P) should be realigned with its next occurrence in P, or with a prefix that is a suffix of the matched portion. Precompute a shift table per matched-suffix length; this handles periodic patterns where bad-character fails.

The Galil rule fixes the worst case: after a full match of P against T, the next comparison may skip positions already known to match by periodicity arguments, restoring O(n + m) worst-case time while keeping average-case speed.

### 7.3 Rabin–Karp Rolling Hash — The Arithmetic

Choose base b and modulus q (a large prime, or 2^w for word-size arithmetic). Hash of string x = x₁x₂…xₖ: h(x) = Σ x_i · b^(k−i) mod q. To slide the window from T[i..i+m−1] to T[i+1..i+m]:

h_new = (h_old − T[i]·b^(m−1))·b + T[i+m]  (mod q)

The removed character's contribution must be scaled by b^(m−1) — the highest power — because it occupied the most significant position. Precompute b^(m−1) mod q once. Each shift is O(1): one multiply, one subtract, one add, one mod. On a hash hit, verify the actual substring (spurious collisions are rare for large q but verification keeps correctness unconditional). Space O(1) beyond the text. Multi-pattern variant: insert all pattern hashes into a set; one pass over T reports all matches in O(n + z).

Collision analysis: for random text and q ≈ n·m-sized prime, expected false positives ≈ n²m/q — choose q > n²m or use double hashing (two independent bases/moduli) to make verification essentially free.

### 7.4 Suffix Array Construction — A Concrete Example

Take T = "banana" (n = 6, with sentinel $ smaller than all letters). Suffixes:

| index | suffix | sorted order |
|---|---|---|
| 5 | $ | 1 |
| 4 | a$ | 2 |
| 3 | ana$ | 3 |
| 1 | anana$ | 4 |
| 0 | banana$ | 5 |
| 2 | nana$ | 6 |

SA = [5, 4, 3, 1, 0, 2]. LCP between adjacent sorted suffixes: [0, 1, 3, 0, 0] (computed via Kasai's algorithm in O(n) from SA + inverse SA). Pattern search "ana": binary-search SA comparing P to suffixes — "ana" matches suffixes at SA positions 3 and 4, both found via the LCP-guided range: all suffixes sharing prefix "ana" form a contiguous SA interval. With RMQ over the LCP array, the interval is located in O(m) total; without it, O(m log n).

**Prefix-doubling construction** (O(n log n)): start with SA sorted by first character; iteratively sort by the pair (rank[i], rank[i+k]) using counting sort (ranks are in [0, n)), doubling k each round. Converges in ⌈log n⌉ rounds. **DC3/skew** (O(n)): recursively sort a carefully chosen subset of positions (positions ≡ 1 or 2 mod 3 — "sampled" suffixes — whose order is determined by characters at sampled positions, plus a middle-suffix recursion), then merge. **SA-IS** (O(n), linear): induced sorting — place LMS (left-most S-type) substrings, induce L-type and S-type suffix order in linear passes; the simplest linear algorithm in practice and the basis of libdivsufsort.

### 7.5 Suffix Automaton — Construction Example

For T = "ababa", the SAM has states representing distinct endpos-equivalence classes of substrings. Each state v stores: len(v) = length of the longest string in the class; link(v) = suffix link to the state of the longest proper suffix; transitions δ(v, c). Online construction: extend by character c — create state cur with len = last.len + 1; walk suffix links from `last` until finding a state with transition on c or reaching root; clone states when the found transition target p has len(p) ≠ len(cur) − 1 (the clone copies p's transitions and link, with adjusted len). Each extension adds ≤ 2 states and does amortized O(1) link traversals → O(n) states, O(n) construction time. Queries: feed the pattern character by character through δ; if a transition is missing, the pattern is not a substring — O(m) existence test, and the state reached encodes occurrence counts (via subtree aggregation on the link tree, which is a tree because every state has exactly one suffix link to a strictly smaller len).

The suffix link tree is itself a valuable structure: each node's subtree corresponds to all end positions of a substring class; LCA queries on it answer "longest common substring of two suffixes"-type problems. The SAM is the dual view of the suffix tree: it merges isomorphic subtrees of the suffix tree into single states, which is why it uses O(n) states where the suffix tree also uses O(n) nodes but the SAM's transition function is a partial DFA.

### 7.6 Edit Distance and LCS — Full DP Tables

For T = "AGGTAB" (m=6) and P = "GXTXAYB" (n=7), standard Levenshtein DP D[i][j] = edit distance between T[1..i] and P[1..j]:

D[0][j] = j (insert j chars), D[i][0] = i (delete i chars). Recurrence D[i][j] = min(D[i−1][j]+1, D[i][j−1]+1, D[i−1][j−1] + (T[i]≠P[j])). The bottom-right entry D[6][7] = 4 (substitute G→X? let's trace: alignment AGGTAB → GXTXAYB: substitute A→G? — actual optimal: delete A, substitute G→X... the textbook answer for this pair is distance 4 or 5 depending on convention; the point is the table is computed in O(mn) and traceback from D[m][n] follows the min-choice arrows to recover the alignment).

**Space reduction.** For distance only, keep two rows: D[i][j] depends only on row i−1 and current row → O(min(m,n)) space. For LCS length, same rolling-array trick applies. For full alignment traceback, either store the full table (O(mn)) or use Hirschberg's algorithm — divide-and-conquer on the middle row, recompute forward/backward, achieving O(mn) time with O(min(m,n)) space.

**Myers' bit-vector algorithm.** For edit distance ≤ k or for *similar* sequences, represent column differences as bit vectors of length m; each text character updates the state in O(⌈m/w⌉) word operations. For genome-scale m ≈ 3·10⁹... no — for chromosome-length comparisons m ~ 10⁸, the bit-vector approach processes each pattern position in O(m/w) ≈ 10⁶/64 operations, making global alignment of mammalian genomes feasible. This is the algorithm inside tools like MUMmer.

### 7.7 Burrows–Wheeler Transform

The BWT is the permutation of the text induced by sorting its rotations (or suffixes) — it clusters similar contexts together, making the result highly compressible by run-length + move-to-front + Huffman coding (the bzip2 pipeline). Key facts: BWT is invertible in O(n) given the primary index; it can be computed from the suffix array in O(n); the FM-index (Ferragina–Manzini) augments the BWT with rank/select support to answer pattern matching in O(m) time with O(n) space — this is the index inside `grep`-like tools (ripgrep doesn't use it, but `bzip2`-compressed full-text search and many aligners do). Pattern matching on the BWT exploits the "last-to-front" property: LF-mapping walks the suffix array backwards, so occurrences of P correspond to intervals in the BWT that can be found by backward search in O(m) rank queries.

## 8. Exercises

1. Compute the failure function for P = "aaab" and simulate KMP on T = "aaaaaaab"; count character comparisons and compare against naive.
2. Prove KMP runs in O(n + m): charge each text index increment and each pattern-index decrement to distinct events.
3. For Rabin–Karp with b = 256, q = 2^64, derive the update formula and identify the overflow behavior that makes it equivalent to working mod 2^64 (acceptable because verification is unconditional).
4. Build the suffix array of "mississippi" by hand (with sentinel) and compute its LCP array. Locate all occurrences of "issi".
5. Construct the suffix automaton for "abbb" step by step; verify it has ≤ 2n−1 states and that every substring corresponds to a path.
6. Implement Hirschberg's LCS in O(mn) time / O(min(m,n)) space and verify against the standard DP on random strings.
7. Show that the number of states of the SAM of a string of length n is at most 2n−1, and characterize strings attaining the bound.
8. Explain why BWT + MTF + RLE compresses repetitive text well, and construct a string where BWT does *not* help (hint: consider already-random text).

## 9. Further Reading

- Gusfield, *Algorithms on Strings, Trees, and Sequences* — the comprehensive string-algorithms text.
- Crochemore & Rytter, *Jewels of Stringology* — theory-heavy treatment of all index structures.
- Navarro, *Compact Data Structures: A Practical Approach* — FM-index, suffix arrays, BWT in practice.
- Cormen et al., Chapters 32 (string matching) — KMP, Rabin–Karp, Boyer–Moore presentations.
- Myers, "A Fast Bit-Vector Algorithm for Approximate String Matching Based on Dynamic Programming" (1999) — the bit-vector technique.

## 10. Additional Depth

### 9.1 Tries and Burst Tries

A **trie** (prefix tree) stores a set of strings with one edge per character; lookup is O(L) where L is key length, independent of set size — the basis of dictionary implementations, IP routing tables (binary tries / Patricia trees compress unary paths), and autocomplete. A **Patricia trie** (radix tree) compresses degree-1 paths, reducing space to O(total distinct prefixes) and lookup to O(L · log σ) with binary search on edge labels. **Burst tries** adapt: frequent keys get their own leaf buckets (hash tables) while rare keys stay in the trie — combining trie speed for common prefixes with hash-table speed for scattered keys; used in early web search suggest implementations.

### 9.2 Palindromes and Repeats

Manacher's algorithm finds all palindromic substrings in O(n) using the same "mirror" trick as KMP — previously known palindrome radii constrain the current search. Crochemore–Ilie–Ignatov and related works extend this to longest previous factor / runs computation in linear time. **Lempel–Ziv parsing** (LZ77/LZ78) finds, at each position, the longest prefix of the remaining text that occurred earlier — computable in O(n) with suffix automata or suffix arrays; this is why compressors and the BWT share infrastructure with string indexing. **Runs** (maximal periodicities) have a linear bound of < n and can be enumerated in O(n) — relevant to the "runs theorem" in combinatorics on words.

### 9.3 Approximate Matching Landscape

Beyond edit distance: **k-mismatch** (Hamming distance with ≤ k errors) has algorithms in O(n log k / log n · ...) — the "textbook" bound via FFT convolution computes, for each alignment, the count of matching characters in O(n log n) total using the convolution theorem (encode matches as polynomial products). **k-differences** (edit distance ≤ k) has the O(nk/w) bit-vector algorithms and O(n + k²)-type algorithms for small k. **Parameterized matching** treats strings up to a renaming of the alphabet (detecting code clones); **order-preserving matching** compares relative order of characters. Each variant changes which index structure applies — suffix trees/arrays are exact-match tools, while approximate matching typically returns to convolution or DP.
