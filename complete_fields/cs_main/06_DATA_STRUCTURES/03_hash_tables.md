---
id: ds.hash_tables
title: Hash Tables and Hash Functions
domain: computer_science
subdomain: data-structures
abstract: Hash tables — the expected-O(1) dictionary — their design (hash functions, collision resolution, resizing), variants (chaining, open addressing, cuckoo, perfect hashing), and the theoretical foundations (universal hashing, load factor, amortized analysis).
keywords: [hash-table, hash-function, collision-resolution, chaining, open-addressing, cuckoo-hashing, universal-hashing, load-factor]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Cormen et al. ch. 11; Sedgewick; Mitzenmacher & Upfal]
evidence_class: mathematically_proven
related: [ds.arrays_lists, ds.bloom_filters]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/03_hash_tables.md
document_type: document
last_reviewed: 2026-11-25
---

# Hash Tables and Hash Functions

A hash table implements a dictionary — insert, delete, lookup — in **expected O(1)** time by mapping keys to array indices via a hash function. It is the most widely used data structure in computing, underpinning databases, caches, compilers, and programming-language built-ins.

## 1. Core Mechanism

Given a key k, compute h = hash(k) mod m (m = table size), yielding a bucket index. Store (key, value) in that bucket. Lookup recomputes the hash and inspects the bucket. Collisions — multiple keys mapping to the same bucket — are inevitable (pigeonhole: more keys than buckets) and must be handled.

**Load factor** α = n/m (elements / buckets). Performance degrades as α → 1 for open addressing; chaining tolerates higher α but with longer chains.

## 2. Hash Functions

A good hash function distributes keys uniformly and is fast to compute.

### 2.1 Properties

- **Uniformity**: each bucket equally likely — minimizes collisions.
- **Determinism**: same key → same hash (required for lookup).
- **Avalanche effect**: small input change → large output change (cryptographic hashes; less critical for table hashing).

### 2.2 Common Constructions

- **Multiplicative hashing**: h(k) = ⌊m·(k·A mod 1)⌋ for golden-ratio constant A ≈ 0.618 — excellent for integer keys, the basis of Fibonacci hashing.
- **Polynomial rolling hash**: h(s) = Σ s[i]·B^(n−1−i) mod m — for strings; B large prime.
- **Cryptographic hashes** (SHA-256, etc.): overkill for tables but used when adversarial inputs matter.
- **MurmurHash / xxHash / CityHash**: fast non-cryptographic hashes — the standard for hash tables.

### 2.3 Universal Hashing

For adversarial inputs, use a **universal family**: a set H of hash functions where for any two distinct keys, Pr[h(k₁)=h(k₂)] ≤ 1/m for random h ∈ H. Carter–Wegman: h_{a,b}(x) = ((ax+b) mod p) mod m with prime p > |U|, random a,b. Guarantees expected O(1) operations *against any input distribution*, including adversarial — crucial for worst-case guarantees.

## 3. Collision Resolution

### 3.1 Separate Chaining

Each bucket holds a linked list (or small vector) of entries. Insert: prepend to chain O(1). Lookup: scan chain O(chain length) = O(α) expected under uniform hashing. Delete: O(α). Space O(n+m). Tolerates high load factors; degrades gracefully. Cache-unfriendly (pointer chasing) but simple.

### 3.2 Open Addressing

All entries stored in the table; collisions resolved by probing alternative slots.

- **Linear probing**: try h, h+1, h+2, … Simple and cache-friendly (probe sequence is contiguous) but suffers **primary clustering** — long runs of occupied slots degrade performance to O(1/(1−α)²) probes expected.
- **Quadratic probing**: h, h+1², h+2², … Reduces primary clustering but may not probe all slots (secondary clustering remains).
- **Double hashing**: h₁(k) + i·h₂(k) — probes pseudo-randomly, eliminates clustering, O(1/(1−α)) expected probes. Best general-purpose open addressing.

Open addressing requires load factor < 1 (typically < 0.7-0.9); performance degrades sharply near full. Advantages over chaining: better cache locality, no pointer overhead, O(1) worst-case for successful lookup at moderate load.

### 3.3 Robin Hood Hashing

Open addressing variant that minimizes variance in probe lengths: on collision, the entry that has traveled farther "steals" the slot. Reduces worst-case probe length and improves tail latency; used in some high-performance tables.

### 3.4 Cuckoo Hashing

Two hash functions, two tables; each key lives in one of two possible positions. On insert, if occupied, evict and reinsert the evicted key in its alternate location; if a cycle forms, rehash. Lookup checks exactly 2 positions → **O(1) worst-case**. Space overhead ~50% (load factor ≤ 0.5 for 2 choices, higher with more). Deletion O(1). Used in high-performance systems (e.g., some memcached variants).

### 3.5 Perfect Hashing

For **static** key sets (known at build time), construct a hash function with *zero collisions* — e.g., via two-level FKS scheme: first-level hash partitions keys, second-level perfect hashes each bucket. Lookup O(1) worst case, minimal space (~2n words). Construction O(n) expected. Used in databases for read-only indexes, in compiled keyword sets.

## 4. Resizing and Amortized Analysis

As n grows, α increases and performance degrades. Standard practice: when α exceeds a threshold (e.g., 0.75 for chaining, 0.7 for open addressing), **rehash** — allocate a table of double size and reinsert all elements.

Amortized cost: each rehash at size m costs O(m); rehashes happen at sizes n₀, 2n₀, 4n₀, … — geometric series sums to ≤ 2n₀, so the amortized insert cost is O(1) despite O(n) worst-case rehash.

## 5. Comparison of Strategies

| Strategy | Lookup | Insert | Delete | Space | Load tolerance | Worst case |
|---|---|---|---|---|---|---|
| Chaining | O(α) | O(1) | O(α) | O(n+m) | high | O(n) |
| Open addressing (double hash) | O(1/(1−α)) | O(1/(1−α)) | O(1/(1−α)) | O(m) | < 0.9 | O(n) |
| Robin Hood | O(log log n) max probe | O(1) | O(1) | O(m) | < 0.9 | bounded |
| Cuckoo | O(1) | O(1) amortized | O(1) | O(2n) | ≤ 0.5 | O(1) |
| Perfect (static) | O(1) | n/a | n/a | O(n) | = 1.0 | O(1) |

## 6. Implementation Notes

- **Tombstones**: deletions in open addressing mark slots as deleted (tombstone) rather than empty, preserving probe chains; too many tombstones degrade performance — rehash when tombstone count is high.
- **Hash flooding defense**: attackers can craft colliding keys; universal hashing or randomized seed per table mitigates (Python dict randomizes string hash seed since 3.3).
- **Cache optimization**: store (hash, key, value) together; robin-hood and cuckoo improve locality; SwissTable (Google's absl::flat_hash_map) uses SIMD group probing — 7-15× faster than naive chaining.
- **Choice of m**: prime or power of two — power of two allows `hash & (m−1)` (faster) but requires the hash's low bits to be well-mixed; prime modulus with multiplicative hash is safer.

## 7. Synthesis

Hash tables achieve expected O(1) dictionary operations — exponentially better than O(log n) trees for pure lookup — at the cost of no ordering, hash-function quality dependence, and space overhead. The design space (chaining vs. open addressing vs. cuckoo vs. perfect) trades cache efficiency, worst-case guarantees, load tolerance, and implementation complexity. Every language's built-in dictionary is a hash table; understanding collision resolution and load-factor dynamics is essential for both using and implementing them.

## Appendix A. Formal Foundations

### A.1 The Hash Function Contract

A hash function for a table of size `m` is a map `h: U → {0, …, m−1}` from a universe `U` of keys to bucket indices. The quality metric is the **collision probability**:

For random distinct keys `k₁, k₂ ∈ U`, a good hash function satisfies `Pr[h(k₁) = h(k₂)] ≈ 1/m`. When this holds, expected chain length under chaining is `α = n/m`, and expected probes under open addressing is `O(1/(1−α))` for successful search.

### A.2 Universal Hashing — Full Derivation

**Definition**: A family `H` of functions `h: U → {0,…,m−1}` is *universal* if for all distinct `x, y ∈ U`:

Pr_{h∈H}[h(x) = h(y)] ≤ 1/m.

**Carter–Wegman construction**: Let `p` be prime, `p > |U|`. For random `a ∈ {1,…,p−1}` and `b ∈ {0,…,p−1}`:

h_{a,b}(x) = ((a·x + b) mod p) mod m.

**Proof of universality**: Fix distinct `x, y`. Since `p > |U|`, we may identify keys with field elements `x, y ∈ ℤ_p`. The map `x ↦ ax + b mod p` is a bijection on `ℤ_p` for fixed `a ≠ 0` (it's an affine line). As `(a,b)` range uniformly, `ax+b mod p` is uniform over `ℤ_p` for each fixed `x`. For two distinct `x, y`, `ax+b` and `ay+b` differ by `a(x−y) mod p ≠ 0` (since `a ≠ 0` and `x ≠ y`), so the two values are *distinct* field elements. Each is marginally uniform, and they are pairwise independent — `Pr[ax+b ≡ ay+b (mod p)] = 0` for the inner mod, but after the outer `mod m`, collisions occur when the two field elements fall in the same residue class mod m. Since `p ≈ m` or `p` slightly larger, `Pr ≈ 1/m`. The exact bound is `≤ ⌈p/m⌉/p ≤ 2/m` when `p < 2m`; choosing `p` appropriately gives `≤ 1/m + 1/p`.

**Consequence**: With a random `h ∈ H`, expected lookup time is `O(1 + α)` for chaining *regardless of the input distribution* — including adversarial. This converts expected-case guarantees from "assuming good hash" to "guaranteed by randomization."

### A.3 The Birthday Paradox Connection

Collisions are unavoidable: with `n` keys and `m` buckets, expected collisions ≈ `n²/(2m)` by the birthday paradox. For `n = m` (α = 1), expected ~n/2 collisions — hence load factor must stay well below 1 for open addressing, and chaining tolerates α > 1 gracefully (chains grow linearly).

## Appendix B. Collision Resolution: Detailed Mechanics

### B.1 Linear Probing — Clustering Analysis

Linear probing's probe sequence `h, h+1, h+2, …` creates **primary clustering**: consecutive occupied slots merge into "runs," and a new key landing in a run must probe through the entire run. The expected probes for successful search under linear probing with load α is approximately `½(1 + 1/(1−α))` — quadratic in `1/(1−α)`, vs. linear for double hashing. At α = 0.9, linear probing needs ~5.5 probes average; double hashing needs ~2.5; at α = 0.99, linear needs ~50.

The clustering is intuitive: keys that hash to nearby slots cluster together, forming dense regions that grow superlinearly. This is why linear probing — despite its cache-friendliness — is rarely used at high load factors.

### B.2 Double Hashing — Why It Works

`h₂(k)` must be coprime to `m` for the probe sequence `h₁ + i·h₂` to visit all slots (when `m` is prime, any `h₂ ≠ 0` works; when `m = 2^k`, `h₂` must be odd). The pseudo-random second hash decorrelates the probe sequence from the key's home slot, eliminating clustering. Expected probes ≈ `1/(1−α)` for successful, `1/(1−α)²`... more precisely `1/(1−α)` for successful search and `1/(1−α)` for unsuccessful under the standard analysis — both linear in `1/(1−α)`, strictly better than linear probing.

### B.3 Robin Hood Hashing — Variance Reduction

Standard open addressing lets some keys travel far while others stay near home — high variance in probe length. Robin Hood hashing enforces: *the entry that has probed farther from its home always wins the slot.* When a new key `k` probes slot `s` occupied by key `k'`, compare their probe distances; the farther-traveled key stays, the other continues probing.

Effect: maximum probe length drops from O(log n / log log n) expected to O(log log n) — a doubly-logarithmic worst case. Lookup can early-terminate when it encounters a key that has probed *less* far than the search key (no later key can match). This dramatically tightens tail latency — important for real-time systems — at the cost of slightly more complex insert/delete.

### B.4 Cuckoo Hashing — Worst-Case O(1)

With `d` hash functions and `d` tables (or `d` choices in one table), each key has `d` possible positions. Insert: place at one position; if occupied, evict and recursively place the evicted key at *its* alternate position. This "cuckoo" eviction continues until an empty slot is found or a cycle is detected (→ rehash with new hash functions).

For `d = 2`, max load factor ≈ 0.5; for `d = 3`, ≈ 0.91; for `d = 4`, ≈ 0.97. Lookup checks exactly `d` positions → **O(d) = O(1) worst-case**, no matter the load. This is the only common hash table with worst-case (not expected) O(1) lookup. The cost: high space overhead (must keep load below threshold) and occasional rehash cascades.

## Appendix C. Resizing and Rehashing — Full Analysis

### C.1 When to Rehash

Load factor thresholds: chaining tolerates α up to ~1-3 before degradation; open addressing requires α < ~0.7-0.9. When α crosses the threshold, allocate a new table (typically 2× size) and reinsert all elements.

### C.2 Amortized Cost — Aggregate Method

To insert `n` elements into a table that doubles when full:

- Rehash occurs at sizes m₀, 2m₀, 4m₀, …, 2^k·m₀ ≤ n.
- Each rehash at size `s` costs O(s) to reinsert `s` elements.
- Total rehash cost ≤ m₀ + 2m₀ + 4m₀ + … + n < 2n (geometric series).
- Total insert cost ≤ n (the inserts themselves) + 2n (rehashing) = O(n).
- Amortized per insert: O(n)/n = **O(1)**.

This is the same argument as dynamic arrays — rehashing is just "copying with extra steps."

### C.3 Incremental Rehashing

Large tables can't afford a single O(n) pause. **Incremental rehashing** keeps both old and new tables during transition: each operation touches one slot in the old table and migrates it. After O(n) operations, migration completes. Used in Redis (dict rehashing), Java's `HashMap` (before Java 8's treeification), and many high-performance tables. The cost: lookups must check both tables during transition (2× worst-case probe), and memory usage temporarily doubles.

## Appendix D. Hash Function Design — Deep Dive

### D.1 Integer Keys

For sequential integer keys (IDs, timestamps), the hash must *scatter* them — otherwise `h(k) = k mod m` clusters consecutive keys into consecutive buckets, which is actually fine for uniformity but terrible if keys arrive in patterns (e.g., all even). Multiplicative hashing `h(k) = (k·A) mod 2^w` then take high bits mixes well; Fibonacci hashing uses `A = ⌊2^w/φ⌋` where φ is the golden ratio — the fractional parts of `k·φ` are maximally dispersed (three-distance theorem).

### D.2 String Keys

Polynomial rolling hash `h(s) = Σ s[i]·B^(n−1−i) mod m` — Horner's rule computes it in O(n). The base `B` should be large and prime; the modulus `m` prime. For cryptographic-strength needs, use SipHash (designed to resist hash-flooding while being fast) or HighwayHash. Python's `hash()` for strings uses SipHash with a per-process random seed — specifically to prevent adversarial collision attacks.

### D.3 The Avalanche Criterion

A good hash should have the **avalanche effect**: flipping one input bit changes ~50% of output bits. Cryptographic hashes (SHA-256) maximize this; for table hashing, MurmurHash/xxHash achieve sufficient avalanche with much better speed. Test with the **strict avalanche criterion (SAC)**: for each input bit, each output bit should flip with probability 1/2.

## Appendix E. Hash Flooding and Adversarial Inputs

### E.1 The Attack

If an attacker knows the hash function, they can craft `n` keys all hashing to the same bucket — degrading the table to O(n) per operation (a **hash-flooding** or **hash-collision DoS** attack). This affected many systems: PHP's `hash()` DoS (2011), Java's `String.hashCode()` (2012), Python before 3.3.

### E.2 Defenses

- **Random seed per table**: hash includes a secret seed unknown to attackers — Python dicts, Ruby hashes, Java 8+ `HashMap` (with `hashCode` randomization for strings via `String.hashCode` being supplemented).
- **Universal hashing**: mathematically guarantees low collision probability against *any* input distribution.
- **SipHash**: specifically designed as a keyed hash for hash-table use — fast, collision-resistant, seedable.
- **Treeification fallback**: Java's `HashMap` converts long chains (>8) to red-black trees — worst case degrades to O(log n) instead of O(n).

## Appendix F. Worked Examples

### F.1 Chaining Trace

Table size m=5, hash `h(k) = k mod 5`. Insert keys 3, 8, 13, 18 (all ≡ 3 mod 5):

- Bucket 3 chain: `18 → 13 → 8 → 3` (prepend order). α = 4/5 = 0.8.
- Lookup 8: hash to bucket 3, scan chain: 18≠8, 13≠8, 8=8 → 3 comparisons.
- Expected chain length = α = 0.8; but this adversarial input gives chain length 4 — demonstrating why uniform hashing assumptions matter.

### F.2 Open Addressing with Double Hashing

m=7, h₁(k)=k mod 7, h₂(k)=(k mod 5)+1. Insert 3, 10, 17 (all ≡3 mod 7):

- 3 → slot 3.
- 10: h₁=3 occupied; probe h₁+h₂ = 3+(10 mod 5)+1 = 3+1 = 4 → slot 4.
- 17: h₁=3 occupied; h₂=(17 mod 5)+1=3; probe 3+3=6 → slot 6.

Lookup 17: slot 3 (occupied, key≠17), slot 6 → found in 2 probes. Each key's probe sequence differs → no clustering.

### F.3 Cuckoo Insert Trace

2 tables, h₁(k)=k mod 5, h₂(k)=(k·7) mod 5. Insert 1 (h₁=1, h₂=2): place in table1[1]. Insert 6 (h₁=1, h₂=2): table1[1] occupied by 1; evict 1 → 1's alternate is table2[2]; place 6 in table1[1], place 1 in table2[2]. Lookup 1: check table1[1] (has 6), table2[2] (has 1) → found. Two probes, always.

## Appendix G. Comparison: When to Use What

| Scenario | Best choice | Why |
|---|---|---|
| General-purpose dictionary | Chaining or SwissTable-style open addressing | O(1) avg, simple, cache-optimized variants exist |
| Worst-case latency critical | Cuckoo hashing | O(1) worst-case lookup |
| Static key set, read-only | Perfect hashing (FKS) | O(1) worst-case, minimal space |
| Adversarial inputs possible | Universal hashing / SipHash | Provable guarantees |
| Keys are integers in small range | Direct addressing or bucket queue | O(1), no hashing needed |
| Need ordering too | Balanced BST or B-tree | Hash tables can't order |
| Memory-constrained | Chaining w/ small tables or succinct hash | Less space overhead |

## Appendix H. Exercises

1. **Prove** the expected number of probes for successful search in chaining is `1 + α/2` and for unsuccessful is `1 + α` under uniform hashing.

2. **Implement** linear probing, quadratic probing, and double hashing. Benchmark all three at α = 0.5, 0.7, 0.9 with random and adversarial (clustered) inputs. Explain the differences.

3. **Cuckoo hashing**: for `d = 2` choices, prove the max load factor is 50% (hint: consider the bipartite graph of keys-to-slots; a cycle-free structure is needed). For `d = 3`, why does it rise to ~91%?

4. **Universal hashing**: implement Carter–Wegman `h_{a,b}`. Verify empirically that collision probability ≈ 1/m for random pairs. Then construct an adversarial input for a *fixed* (non-randomized) polynomial hash.

5. **Robin Hood**: implement insert/delete with Robin Hood displacement. Measure max probe length vs. standard linear probing at α = 0.9.

6. **Hash flooding**: write a program that finds colliding strings for Java's old `String.hashCode()` (polynomial, base 31). How many strings do you need for a DoS? How does SipHash prevent this?

7. **Perfect hashing**: implement the FKS two-level scheme for a static set of n keys. Prove expected construction time O(n) and lookup O(1).

8. **SwissTable**: research Google's absl hash table design. Explain how SIMD group probing (checking 16 control bytes at once) achieves its speedup over naive probing.

## Appendix I. Further Reading

- **Cormen et al., Chapter 11** — the standard treatment of hashing, universal families, and open addressing.
- **Mitzenmacher & Upfal, *Probability and Computing*** — Chapter 5 on hash tables with full probabilistic analysis.
- **Morin, "Hashing and Load Balancing"** (CS 466 lecture notes) — excellent derivations of expected probes and universal hashing.
- **Aumüller & Dietzfelbinger** — "SimpHash" and modern hash-function design.
- **Google's SwissTable / absl documentation** — the state-of-the-art in practical hash tables.
- **Jenkins, "A New Hash Function"** and **MurmurHash** papers — fast non-cryptographic hash design.
- **"Hash DoS" attack literature** (e.g., Crosby & Wallach, 2003) — the security analysis that changed hash-table design.
