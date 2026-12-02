---
title: "Choosing Data Structures: A Comparative Framework"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/13_data_structure_selection.md
document_type: document
last_reviewed: 2026-11-25
id: ds.comparison_summary
domain: computer_science
subdomain: data-structures
abstract: "A decision framework for selecting data structures — mapping problem requirements (lookup, ordering, range queries, persistence, geometry) to optimal structures, with complexity tables and workload-driven heuristics."
keywords: "[data-structure-selection, comparison, trade-offs, decision-framework, workload-analysis]"
agent: agent_algorithms_ds
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: "[Sedgewick & Wayne; Cormen et al.; engineering practice]"
evidence_class: widely_accepted_practice
related: "[ds.hash_tables, ds.b_trees, ds.bloom_filters]"
status: DRAFT COMPLETE
---

# Choosing Data Structures: A Comparative Framework

Data structure selection is an engineering decision, not a theoretical one. The "best" structure depends on the workload: operation mix, data size, access patterns, memory constraints, and hardware. This treatise provides a decision framework synthesizing the structures covered in this corpus.

## 1. The Fundamental Trade-offs

Every data structure trades along these axes:

- **Time vs. space**: hash tables and trees use more space for faster lookup; arrays are compact but slower for search.
- **Exactness vs. speed**: Bloom filters and sketches trade correctness guarantees for massive space savings.
- **Ordering vs. hashing**: ordered structures (BST, B-tree) support range queries; hash tables don't but are faster for pure lookup.
- **Mutability vs. persistence**: mutable structures are faster; persistent/immutable preserve history at update cost.
- **Main memory vs. external**: B-trees minimize disk I/O; in-memory structures assume cache residency.

## 2. Decision Tree

### By Primary Operation

**Exact lookup/insert/delete, no ordering needed:**
- Small n (< ~1000), static: sorted array + binary search.
- Dynamic, n moderate: hash table (expected O(1)).
- Need guaranteed O(1) worst case: cuckoo hashing.
- Static, read-only: perfect hashing.

**Ordered operations (range queries, successor, sorted iteration):**
- In-memory, dynamic: red-black tree (general) or AVL (read-heavy).
- In-memory, static: sorted array.
- Disk-resident: B+ tree.
- Prefix-heavy strings: trie / radix tree.

**Min/max extraction (priority):**
- Standard: binary heap.
- Frequent decrease-key: Fibonacci/pairing heap.
- Integer keys, small range: bucket queue.

**Range aggregate queries with updates:**
- Prefix queries only: Fenwick tree.
- General range queries: segment tree.
- Static RMQ: sparse table.

**Membership testing with false positives allowed:**
- Bloom filter (pre-filter before exact check).
- Deletions needed: counting/cuckoo filter.

**Geometric/spatial queries:**
- Low-dimensional points: k-d tree.
- Rectangles/regions: R-tree.
- Uniform points, collision: quadtree.
- Arbitrary metric: vantage-point tree.

### By Workload Characteristics

**Read-heavy vs. write-heavy:**
- Read-heavy: AVL (strict balance → fast search), sorted arrays.
- Write-heavy: B-trees with buffering, LSM-trees for disk, hash tables.

**Static vs. dynamic:**
- Static: sorted arrays, perfect hashing, sparse tables — build once, query fast.
- Dynamic: balanced trees, hash tables, B-trees.

**Sequential vs. random access:**
- Sequential scans: arrays, CSR graphs — cache-optimal.
- Random access: hash tables, trees — pointer/index jumps.

**Single-version vs. versioned:**
- Single: standard mutable structures.
- Versioned/persistent: path-copying trees, HAMT, MVCC.

## 3. Complexity Quick Reference

| Structure | Search | Insert | Delete | Space | Ordered? |
|---|---|---|---|---|---|
| Array (sorted) | O(log n) | O(n) | O(n) | O(n) | yes |
| Hash table | O(1) avg | O(1) avg | O(1) avg | O(n) high | no |
| BST (balanced) | O(log n) | O(log n) | O(log n) | O(n) high | yes |
| B+ tree | O(log_B n) disk | O(log_B n) | O(log_B n) | O(n) | yes |
| Heap | O(n) | O(log n) | O(log n) extract | O(n) low | no |
| Trie | O(L) | O(L) | O(L) | O(chars) | lexicographic |
| Bloom filter | O(k) | O(k) | no | ~10 bits/elem | no |
| Segment tree | O(log n) range | O(log n) | O(log n) | O(n) | range agg |
| Disjoint-set | O(α(n)) find | O(α(n)) union | — | O(n) | components |

## 4. Hardware Reality Check

Asymptotic complexity is necessary but not sufficient:

- **Cache misses dominate**: a hash table lookup may be O(1) but cost 100ns (cache miss); a sorted-array binary search is O(log n) but each probe may miss — for n < cache size, arrays win.
- **Branch prediction**: branchless code (binary search without branches, SIMD hash probing) can be 5-10× faster.
- **Memory bandwidth**: sequential access saturates bandwidth; random access is latency-bound.
- **Profile before optimizing**: the theoretically optimal structure may lose to a simpler one on real hardware.

## 5. Anti-Patterns

- Using linked lists for iteration-heavy workloads (cache misses kill performance).
- Using hash tables when range queries are needed (no ordering).
- Using B-trees for small in-memory data (overhead not justified).
- Using Bloom filters without a confirmation path (false positives corrupt results).
- Premature optimization: start with the simplest structure meeting requirements; optimize when profiling demands.

## 6. Synthesis

Data structure selection is a constraint-satisfaction problem: match the operation mix and constraints to the structure with the best average-case performance. The framework above maps requirements to candidates; the final choice requires profiling on real data. The corpus's treatises provide the per-structure details; this framework provides the selection logic.

## Part II: A Workload Taxonomy

Before choosing a structure, characterize the workload precisely. The questions below determine which trade-offs matter:

### 1. Operation Mix

Count the fraction of each operation type. A structure that is O(log n) for 99% lookups and O(n) for 1% inserts may lose to one that is O(log n) for both if inserts dominate wall-clock time. The weighted cost is Σ (frequency_i × cost_i) — estimate frequencies from traces or requirements.

### 2. Data Lifecycle

- **Static**: built once, queried many times → favor preprocessing-heavy structures (sorted arrays, sparse tables, perfect hashing, FM-indexes).
- **Dynamic insert-heavy**: → hash tables, B-trees, LSM-trees.
- **Dynamic delete-heavy**: → structures with cheap deletion (hash tables, B-trees with merge, tombstone-based LSM).
- **Versioned/snapshot**: → persistent structures or MVCC.
- **Streaming**: → sketches, count-min, HyperLogLog — cannot store everything.

### 3. Access Pattern

- **Sequential scans** dominate → arrays, CSR, columnar layouts — maximize cache and prefetch.
- **Random point lookups** dominate → hash tables (O(1) expected) or direct addressing if universe small.
- **Range scans** → ordered structures (B+ tree, sorted array) or spatial indexes.
- **Mixed read/write** → balanced structures or log-structured merge.

### 4. Constraints

- **Memory bound**: → compact representations (succinct structures, bit vectors, compressed tries).
- **Latency bound (p99)**: → avoid structures with high variance (hash tables with clustering, splay trees with adversarial sequences).
- **Determinism required**: → avoid randomized structures unless seeded deterministically (skip lists with fixed seed, cuckoo hashing with deterministic probe order).
- **Concurrency**: → lock-free structures, immutable/persistent structures, or sharded designs.

## Part III: Domain-Specific Decision Guides

### 1. Database Index Selection

A database index is a data structure choice constrained by disk I/O:

- **B+ tree**: the default for OLTP — ordered, supports range queries, O(log_B n) disk accesses where B ~ 500–1000 (page size / key size). Write cost: O(log_B n) page writes per insert.
- **Hash index**: O(1) point lookups but no ordering, no range scans — used for exact-match workloads.
- **LSM-tree** (LevelDB, RocksDB, Cassandra): write-optimized — sequential writes to memory buffer, flush to sorted runs, merge via compaction. Read cost higher (check memory + multiple runs, mitigated by Bloom filters). Write throughput 10–100× B-tree for write-heavy workloads.
- **Bitmap index**: for low-cardinality columns (gender, status) — bitwise AND/OR for multi-column queries. Columnar stores (Druid, Pinot) use bitmap/roaring indexes.
- **Spatial index** (R-tree, GiST): for geometric data.

Decision: OLTP point+range queries → B+ tree; write-heavy ingestion → LSM; analytical scans → columnar + bitmap; exact-match only → hash.

### 2. In-Memory Cache Design

Caching layers choose eviction and admission policies backed by data structures:

- **LRU**: doubly-linked list + hash map — O(1) get/put, evicts least-recently-used. Simple, effective for temporal locality.
- **LFU**: frequency counts — better for skewed popularity but expensive to maintain exactly (use count-min sketch approximation or TinyLFU).
- **ARC** (Adaptive Replacement Cache): balances recency vs. frequency with ghost lists — self-tuning, used in some DB buffer pools.
- **W-TinyLFU** (Caffeine, Redis): admission filter (Bloom/count-min) + segmented LRU — state-of-the-art hit rates.
- **2Q, LRU-K**: variants emphasizing frequency over pure recency.

The data structure (linked list + hash) is standard; the policy is the differentiator.

### 3. Compiler and Runtime Structures

- **Symbol tables**: hash map for O(1) lookup during parsing; scoped via chain of maps or a single map with scope-stack.
- **Type environments**: persistent maps (functional languages) or hash maps with undo logs (mutable compilers).
- **Register allocation**: interference graphs + greedy coloring, or linear scan for JIT (uses interval sorting — array-based).
- **Inline caches**: per-callsite hash table mapping (receiver class → method) — small, cache-friendly.

### 4. Operating System Structures

- **Process tables**: hash map by PID for O(1) lookup + list for scheduling.
- **Page tables**: multi-level radix trees (x86-64: 4-level, ARM: up to 5) — cache-friendly, O(1) translation.
- **File descriptors**: array indexed by fd — O(1) direct access.
- **Scheduler run queues**: per-CPU priority queues (heaps or arrays for small priority counts).
- **Memory allocators**: free lists per size class (slab, tcmalloc, jemalloc) — O(1) alloc/free via size-class segregation.

## Part IV: Quantitative Heuristics

### 1. The Cache-Miss Rule

Modern CPUs: L1 ~1ns, L2 ~4ns, L3 ~15ns, RAM ~100ns, disk ~10⁷ns. A data structure's real cost is dominated by cache misses, not comparisons. A hash table lookup is O(1) but likely 1–2 cache misses (~100–200ns); a binary search in a sorted array fitting in L2 is O(log n) comparisons but possibly zero misses (~10–20ns). Rule: for n that fits in cache, arrays and contiguous structures beat pointer-heavy trees; for n >> cache, the access pattern (sequential vs. random) matters more than the asymptotic bound.

### 2. The Branch-Prediction Rule

Unpredictable branches cost ~15–20 cycles (pipeline flush). Binary search has data-dependent branches — unpredictable for random data. Branchless binary search (conditional moves) is ~2–3× faster despite doing the same comparisons. Similarly, hash table probing with SIMD (checking 16 slots at once) beats scalar probing. When comparing structures, prefer branchless/branch-predictable implementations.

### 3. The Allocation Rule

Each heap allocation costs ~50–100ns plus GC pressure. Pointer-based trees allocate per node; array-based structures (tries of arrays, B-trees with large nodes, CSR) allocate in bulk. For n = 10⁶ elements, a BST makes 10⁶ allocations vs. a sorted array's 1 — the array wins on allocation cost alone for static data.

### 4. The Constants Rule

Asymptotic notation hides constants that matter at real n. O(log n) with a small constant (B-tree with B=500: ~3 levels) often beats O(1) with a large constant (hash table with expensive hashing + probing). For n < 10⁴, even O(n) scans can beat O(log n) trees due to cache effects — linear scan of 10⁴ integers in cache is ~10μs, comparable to a cache-missing tree lookup.

## Part V: Anti-Patterns Revisited

Beyond the earlier list:

- **Using a balanced tree for a static dataset**: if data never changes, sort once and binary search — or build a perfect hash. Tree balancing overhead is wasted.
- **Using a hash table for ordered iteration**: if you need sorted order even occasionally, use a B+ tree or maintain a sorted structure — re-sorting a hash table's keys each time is O(n log n) per query.
- **Using a Bloom filter as the only membership structure**: false positives corrupt results; always pair with exact confirmation.
- **Ignoring write amplification**: LSM-trees write data multiple times (memtable + SSTables + compaction); B-trees write once but read-amp on scans. Choose based on read:write ratio.
- **Premature succinct structures**: bit-vector rank/select compresses 10–100× but adds complexity; use when space is truly the binding constraint (embedded, massive-scale), not as a default.

## Part VI: A Worked Selection Example

**Problem**: Design a session store for a web service. Requirements: 10⁷ active sessions, lookup by session ID on every request (~10⁵ req/s), TTL expiry, occasional admin listing of all sessions, memory budget 2 GB.

**Analysis**:
- Lookup by ID → hash table or direct-indexed array. Session IDs are 128-bit random → hash table (open addressing, ~16 bytes/entry → 160 MB for 10⁷ entries, fits).
- TTL expiry → need time-ordered structure for efficient expiry sweep. Options: (a) min-heap of (expiry, session_id) — O(log n) insert/expire, but stale entries accumulate; (b) timing wheel — O(1) amortized expiry, complex; (c) lazy expiry — check TTL on access, periodic sweep. For 10⁷ sessions with typical TTL minutes, a timing wheel or lazy+periodic sweep suffices.
- Admin listing → iterate hash table (O(n) but rare) or maintain a secondary index.
- Memory: hash table ~160–320 MB + session data ~1 GB → fits in 2 GB.

**Choice**: open-addressing hash table (power-of-2 size, linear probing, tombstones or backward-shift deletion) + timing wheel for expiry + lazy TTL check on access. Rejected: B+ tree (disk-oriented, unnecessary overhead), LSM (write pattern doesn't fit), Bloom filter (need exact membership).

## Part VII: Case Studies

### 1. Case Study: URL Shortener Backend

**Requirements**: map short codes (7 chars, base62) to long URLs; ~10⁹ URLs; lookup on every redirect (~10⁵ req/s); occasional admin analytics.

**Selection**:
- Primary lookup: hash table (short code → URL) — O(1), ~50 bytes/entry → 50 GB for 10⁹... too much. Alternative: perfect hashing or a compact hash table (robin-hood with 8-byte entries) → ~16 GB, feasible on a large server.
- Storage: URLs average ~100 bytes → 100 GB raw; compress with a dictionary/trie or store in a columnar format.
- Analytics: separate columnar store (ClickHouse) for click counts — not the hot path.
- Cache: Redis/LRU for hot codes — 80/20 rule means ~10⁷ hot entries suffice.

**Decision**: in-memory compact hash table + SSD-backed overflow + Redis cache layer. Rejected: B+ tree (disk I/O too slow for hot path), Bloom filter (need exact lookup), LSM (read amplification on hot path).

### 2. Case Study: Real-Time Analytics Pipeline

**Requirements**: ingest 10⁶ events/sec; count distinct users, top-k pages, error rates; queries are approximate OK; memory bounded.

**Selection**:
- Ingestion: append-only log (Kafka) → stream processor.
- Distinct count: HyperLogLog (1.04/√m error, ~1.5 KB for m=16384).
- Top-k: Count-Min sketch for frequency + heap for candidates.
- Error rates: Count-Min or AMS sketch.
- Storage: none — process streaming, emit aggregates.

**Decision**: sketches all the way — no exact storage. This is the streaming-algorithms paradigm: bounded memory, approximate answers, massive throughput.

### 3. Case Study: Versioned Document Store

**Requirements**: documents with full history; "show me version from 3 days ago"; concurrent edits; search by content.

**Selection**:
- Document storage: persistent/immutable structures or MVCC — each version is a new root, old versions readable.
- Search index: inverted index (hash map term → posting list) — rebuild per version or use versioned postings.
- Metadata: B+ tree or hash map for document ID → current version pointer.

**Decision**: MVCC (PostgreSQL-style) for metadata + immutable document blobs (S3) + versioned search index. The "persistent structure" here is at the storage layer (immutable blobs) not the index layer.

## Part VIII: The Selection Checklist

Before finalizing a choice, verify:

1. **Correctness**: does the structure support all required operations (including edge cases like duplicates, empty ranges, concurrent access)?
2. **Complexity**: do the bounds match the workload (amortized vs. worst-case, expected vs. guaranteed)?
3. **Constants**: is the hidden constant acceptable at real n (test with benchmarks)?
4. **Memory**: does space fit the budget (account for overhead, not just asymptotic)?
5. **Cache behavior**: is the access pattern cache-friendly (contiguous > pointer-heavy)?
6. **Concurrency**: is the structure thread-safe or easily made so?
7. **Maintainability**: is the implementation simple enough to debug and extend?
8. **Ecosystem**: does a battle-tested library exist (prefer std::map, Redis, RocksDB over custom)?

## Part IX: Common Pitfalls

- **Optimizing before measuring**: the theoretically optimal structure may lose to a simpler one on real hardware — profile first.
- **Ignoring update costs**: a structure fast for queries may be slow for writes (e.g., sorted array insert O(n)); match the structure to the write:read ratio.
- **Forgetting deletions**: some structures (Bloom filters, some sketches) don't support deletion — verify the workload doesn't need it.
- **Overlooking memory overhead**: pointer-based trees use 3–4× the space of arrays; hash tables have load-factor overhead; account for real bytes not asymptotic.
- **Choosing by fashion**: "everyone uses X" doesn't mean X fits your constraints — the framework above is constraint-driven, not popularity-driven.

## Part X: The Meta-Lesson

Data structure selection is ultimately an **empirical engineering discipline**, not a purely theoretical one. The asymptotic bounds in textbooks guide the initial choice, but the final decision requires measurement: cache misses, branch prediction, allocation costs, and real access patterns dominate at production scale. The best practitioners develop intuition through profiling — they know that a sorted array often beats a balanced tree for n < cache size, that hash tables win for pure lookup but lose for range queries, and that the simplest structure meeting requirements is usually the right starting point. The corpus's per-structure treatises provide the theoretical foundation; this framework provides the decision logic; experience provides the final calibration.

## Exercises

1. For each workload below, choose a data structure and justify: (a) 10⁹ URL dedup with 1% false-positive tolerance; (b) real-time stock prices needing latest + historical queries; (c) a compiler's symbol table; (d) a game's spatial collision detection.
2. Estimate the cache-miss cost of a hash table lookup vs. binary search for n = 10⁶, 10⁸, 10¹⁰. At what n does each win?
3. A cache uses LRU. Design a workload where LRU performs worst-case (sequential scans evicting hot items) and propose a policy that fixes it (ARC, 2Q, or TinyLFU).
4. Compare B+ tree vs. LSM-tree for a write-heavy log ingestion system with occasional range queries. Compute write amplification for each.
5. Implement a minimal session store: hash table + timing wheel expiry. Measure memory per session and lookup latency.

## Further Reading

- Sedgewick & Wayne, *Algorithms* — the practical algorithm-design perspective on structure selection.
- O'Neil et al., "The Log-Structured Merge-Bush & Tree" — LSM-tree origin.
- Megiddo & Modha, "ARC: A Self-Tuning, Low Overhead Replacement Cache" — cache policy design.
- Jacobson, "Succinct Static Data Structures" — when space constraints dominate.
- The "Rules of Thumb" literature in database and systems venues — empirical structure-selection heuristics.
