---
id: ds.bloom_filters
title: Bloom Filters and Probabilistic Data Structures
domain: computer_science
subdomain: data-structures
abstract: Bloom filters — space-efficient probabilistic membership testing — their mechanics (k hash functions, bit array), false-positive analysis, variants (counting, blocked, cuckoo filters), and applications in databases, caching, and distributed systems.
keywords: [bloom-filter, probabilistic, false-positive, membership-test, counting-bloom-filter, cuckoo-filter, bit-array]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Bloom 1970; Mitzenmacher & Upfal; Broder & Mitzenmacher "Network Applications of Bloom Filters"]
evidence_class: mathematically_proven
related: [ds.hash_tables, alg.randomized_approximation]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/06_DATA_STRUCTURES/10_bloom_filters_and_probabilistic.md
document_type: document
last_reviewed: 2026-11-25
---

# Bloom Filters and Probabilistic Data Structures

A **Bloom filter** is a space-efficient probabilistic data structure for **membership testing**: given a set S, it answers "is x ∈ S?" using ~10 bits per element instead of storing elements. The trade-off: it may return **false positives** (say yes when x ∉ S) but **never false negatives** (always correct when x ∈ S).

## 1. Mechanics

A Bloom filter consists of:

- A **bit array** of m bits, initially all 0.
- **k independent hash functions** h₁…h_k mapping elements to [0, m).

**Insert(x)**: set bits h₁(x), …, h_k(x) to 1.

**Query(x)**: if all bits h₁(x), …, h_k(x) are 1, return "probably present"; else "definitely absent".

Both operations O(k) = O(1). No deletions possible (bits can't distinguish which element set them).

## 2. False-Positive Analysis

After inserting n elements, the probability a given bit remains 0 is (1 − 1/m)^(kn) ≈ e^(−kn/m). A query for an absent element returns a false positive if all k probed bits happen to be 1:

**p ≈ (1 − e^(−kn/m))^k**

Optimal k = (m/n)·ln 2 ≈ 0.693·(m/n) minimizes p, giving **p ≈ 0.6185^(m/n)**.

Examples:

- m/n = 10 bits/element, k=7 → p ≈ 0.8%
- m/n = 20 bits/element, k=14 → p ≈ 0.006%

The filter uses exponentially less space than a hash table (~10 bits vs. ~50-100 bytes per entry) at the cost of false positives.

## 3. Variants

### 3.1 Counting Bloom Filter

Replace bits with small counters (e.g., 4-bit); insert increments, delete decrements. Supports deletions at ~4× space cost. Saturation risk if counter overflows.

### 3.2 Blocked Bloom Filter

Partition bit array into cache-line-sized blocks; all k hashes map within one block. Single memory access per query — dramatically faster in practice despite slightly higher false-positive rate.

### 3.3 Cuckoo Filter

Store fingerprints (partial hashes) in a cuckoo-hash table; supports deletions, better space efficiency than counting Bloom for low false-positive rates, and allows approximate membership with bounded FPR. Semi-sorting cuckoo filters improve further.

### 3.4 Quotient Filter

A quotienting variant storing remainders in buckets — supports deletions, better cache behavior, similar guarantees.

### 3.5 XOR Filter / Binary Fuse Filter

Static filters built via a 3-hash construction achieving ~1.23× the information-theoretic minimum space with fast queries — used in production (e.g., xor_singleheader library).

## 4. Applications

- **Database query optimization**: check if a key might exist before expensive disk lookup — eliminates most negative lookups (used in Cassandra, HBase, LevelDB).
- **Web caching / CDN**: quickly test if a URL was recently seen (TinyLFU cache admission).
- **Distributed systems**: gossip protocols use Bloom filters to summarize set differences (e.g., Cassandra's read repair, Bitcoin's BIP37 light-client filters).
- **Spam filtering / URL blacklists**: compact representation of millions of bad URLs.
- **Password breach checking** (k-anonymity variant): check if password hash prefix was seen in breach corpus.
- **Network routing**: summarize routing-table entries.

## 5. Comparison with Exact Structures

| Property | Hash table | Bloom filter |
|---|---|---|
| Membership | exact | probabilistic (false positives) |
| Space | ~50-100 B/elem | ~10 bits/elem |
| Lookup | O(1) | O(k)=O(1) |
| Deletion | yes | no (counting: yes) |
| Iteration | yes | no |
| False negatives | never | never |

Bloom filters are a **pre-filter**: a "no" is definitive, a "yes" requires confirmation against the real structure. This asymmetry makes them ideal for eliminating most lookups cheaply.

## 6. Implementation Notes

- **Optimal k**: k = (m/n)·ln 2 — round to nearest integer; too few or too many hashes both increase FPR.
- **Hash independence**: use double hashing (h_i(x) = h₁(x) + i·h₂(x)) or truly independent hashes; correlated hashes increase FPR.
- **Memory layout**: blocked Bloom filters align with cache lines — one fetch per query.
- **Sizing**: choose m/n based on target FPR and expected n; over-provisioning wastes space, under-provisioning raises FPR.

## 7. Other Probabilistic Structures

- **Count-Min sketch**: frequency estimation of stream items — O(1) update/query, overestimates with bounded error.
- **HyperLogLog**: cardinality (distinct count) estimation — O(log log n) space for n distinct items.
- **AMS sketch**: second-moment (F₂) estimation in streaming.
- **Quotient/cuckoo filters**: as above.

These sketches trade exactness for sublinear space — the foundation of streaming algorithms.

## 8. Synthesis

Bloom filters demonstrate a fundamental trade-off in data structures: **space for exactness**. By accepting false positives, they compress membership information by ~50-100×. They never give wrong "no" answers, making them safe pre-filters that eliminate most negative lookups before touching slower storage. Combined with sketches (Count-Min, HyperLogLog), they form the toolkit of probabilistic data structures that make massive-scale systems feasible.

## Part II: The Mathematics of False Positives

### 1. Derivation of the False-Positive Probability

Assume n elements inserted, m bits, k hash functions with positions independent and uniform over [0, m). The analysis has three steps.

**Step 1: probability a given bit is 0 after n inserts.** Each insert sets k bits. The probability that a *specific* bit position is not touched by one hash function of one insert is (1 − 1/m). Across kn hash evaluations (n inserts × k hashes), assuming independence, the probability the bit stays 0 is

q = (1 − 1/m)^(kn).

Using the limit (1 − 1/m)^m → e⁻¹, this is approximately e^(−kn/m). This approximation is excellent for m >> 1.

**Step 2: probability all k probe bits are 1 for an absent element.** For an element x ∉ S, the query checks bits at h₁(x),…,h_k(x). If the k hash values are distinct positions and independent of the inserted bits, each is 1 with probability ≈ 1 − q, so the false-positive probability is

p ≈ (1 − e^(−kn/m))^k.

**Step 3: optimizing k.** Treat p as a function of k (with m/n fixed). Taking logs and differentiating yields the optimum at k* = (m/n)·ln 2 ≈ 0.693·(m/n). Substituting back gives the minimum achievable FPR

p_min ≈ (1/2)^((m/n)·ln 2) ≈ 0.6185^(m/n).

This exponential decay in m/n is the fundamental space–accuracy trade-off: every additional ~1.44 bits per element halves the false-positive rate. Concretely, going from 10 to 14.4 bits per element halves p; from 10 to 20 bits per element reduces p by a factor of ~100.

### 2. The Balls-into-Bins Refinement

The independence assumption is slightly optimistic: hash positions within a single insert are not fully independent (they must be distinct functions of x), and across inserts the same bit can be set by multiple elements. A more careful analysis using the Poisson approximation for balls-into-bins gives p ≈ (1 − e^(−kn/m))^k with a small correction factor; in practice the formula predicts measured FPR within a few percent for reasonable parameters. The dominant error source in real systems is **hash correlation** — if the k hash functions share structure (e.g., h_i(x) = h₁(x) + i mod m), positions cluster and p rises. Double hashing h_i(x) = (h₁(x) + i·h₂(x)) mod m is the standard mitigation and performs nearly as well as fully independent hashes in practice.

### 3. Space–Accuracy Table

For target FPR values, the required bits-per-element b = m/n with optimal k ≈ 0.693·b, using b ≈ −log₂(p)/ln 2 · ln 2 = −ln(p)/(ln 2)² ≈ 2.08·log₂(1/p)... the standard approximation is b ≈ 1.44·log₂(1/p):

| Target FPR p | Bits/element b ≈ 1.44·log₂(1/p) | k ≈ 0.693·b |
|---|---|---|
| 10% | ~4.8 | ~3 |
| 1% | ~9.6 | ~7 |
| 0.1% | ~14.4 | ~10 |
| 0.01% | ~19.2 | ~13 |
| 0.001% | ~24.0 | ~17 |

For p = 1% this yields ~9.6 bits — matching the earlier statement that 10 bits/element with k=7 gives ~0.8%.

### 4. Dynamic Resizing and Degradation

A Bloom filter sized for n₀ elements degrades gracefully but measurably as insertions exceed n₀: with n = c·n₀ inserts, the effective bits-per-element drops to m/n = (m/n₀)/c and FPR rises accordingly. A filter built for 10 bits/element at capacity n₀, loaded to 2n₀, behaves like a 5-bits/element filter — roughly 6–8% FPR instead of 0.8%. This is why production systems either (a) size generously and monitor fill, (b) use **scaled/segmented Bloom filters** that add capacity incrementally, or (c) periodically rebuild. Cassandra's Bloom filters, for example, are sized per SSTable and discarded on compaction — natural garbage collection of the probabilistic structure.

## Part III: Engineering Variants in Depth

### 1. Counting Bloom Filter — Counter Width Trade-offs

Replacing each bit with a c-bit counter allows deletions: insert increments, delete decrements, query checks all counters > 0. Space cost is c× the bit array. The critical parameter is counter width: with c = 4 bits, a counter saturates at 15 — if more than 15 elements hash to the same position, deletion becomes unsafe (can't decrement below the true count). For n elements and m bits with optimal k, the expected number of increments per position is kn/m ≈ 0.7·(bits-per-element scaling); the maximum load concentrates tightly around this mean, so for m/n ≥ 10 the probability any counter exceeds 15 is astronomically small for n ≤ 10⁹. c = 3–4 bits is standard; some systems use c = 1 with periodic rebuilds instead.

### 2. Blocked Bloom Filter — Cache Geometry

The blocked variant partitions the m bits into blocks of size B aligned to cache lines (typically B = 512 bits = 64 bytes). All k hash positions for an element fall within one block: h₁(x) chooses the block, h₂…h_{k+1} choose bit offsets within it. A query touches exactly one cache line — one memory transaction instead of k scattered accesses. For k = 7 and m = 10n bits, blocked Bloom filters are typically several times faster than standard Bloom filters on real hardware despite a modestly higher FPR (within-block hashing has slightly worse independence). This design influenced high-performance caches and storage engines.

### 3. Cuckoo Filter — Fingerprints and Buckets

A cuckoo filter stores, for each element, a fingerprint of f bits (typically f = 8–12) in one of two candidate buckets determined by two hash functions: bucket i₁ = h₁(x) mod nbuckets, i₂ = i₁ ⊕ hash(fingerprint). Insert places the fingerprint in i₁ or i₂, evicting ("cuckooing") an existing fingerprint to its alternate bucket on collision; if eviction cycles exceed a bound, the insert fails or the table is rebuilt (configurable max load ~95%).

Advantages over counting Bloom: supports deletion (remove the fingerprint), FPR ≈ 2·load·2^(−f) tunable by fingerprint length, and **semi-sorting** variants (each bucket's fingerprints kept sorted, enabling early-exit comparisons) reduce FPR further. Space efficiency: roughly f bits plus bucket overhead per element at high load — comparable to or better than counting Bloom at low FPR.

### 4. XOR and Binary Fuse Filters — Static Optimality

Static Bloom-filter successors achieve space within ~1.23× of the information-theoretic minimum for a static set — about 9.84 bits per element at FPR ≈ 0.39%, better than any Bloom variant at that FPR. Construction solves a system of constraints: each element's fingerprint is the XOR of three table entries at positions h₁(x), h₂(x), h₃(x) in a table of size ~1.23n. Query = 3 memory reads + XOR + compare — faster than Bloom's k reads. The catch: construction is O(n) but requires a solvable random hypergraph (retry with new seeds on failure), and **no insertions/deletions** — rebuild to change membership. These filters ship in production via libraries such as `xor_singleheader`.

### 5. Ribbon Filter

A further refinement achieving ~1.05× the information-theoretic minimum — essentially optimal static space — via banded linear-system solving ("ribbon" Gaussian elimination). Construction is heavier but space-optimal; query cost similar to xor filters. Represents the current frontier of static approximate membership.

## Part IV: Systems-Level Design Patterns

### 1. The Two-Level Filter Pattern

The dominant production pattern is Bloom filter → exact structure:

```
query(x):
    if not bloom.maybe_contains(x): return ABSENT   // definitive no
    return exact_store.lookup(x)                    // confirm yes
```

This is used in LevelDB/RocksDB (bloom per SSTable before disk read), Cassandra (per-SSTable bloom before row lookup), and HBase (bloom filters in HFile blocks). The economics: a bloom check costs ~10ns and eliminates, say, 99% of negative lookups that would otherwise cost a disk seek — orders of magnitude more expensive. Even at FPR 1%, the filter saves ~99% of wasted I/O.

### 2. Quotient Filters for Deletions

When deletions are required, counting Bloom filters or quotient filters replace bit arrays with counters or buckets. Quotient filters store quotient + remainder fingerprints in a Robin-Hood-style hash table of buckets — supporting insert, delete, and merge/rollup operations useful during LSM compaction. They achieve FPR comparable to counting Bloom with better cache behavior and cleaner deletion semantics.

### 3. Distributed Set Reconciliation

In gossip protocols, each node holds a set (e.g., key ranges it serves). To exchange differences efficiently, nodes compute a Bloom filter of their set and send it; the peer queries it to identify which of its own keys the sender lacks (false positives cause redundant transfers; false negatives — impossible — would cause missed keys). Cassandra's read repair and Bitcoin's BIP37 compact block filters both use this pattern. The bandwidth saving scales with set size: exchanging two sets of n keys costs O(n·b) bits of filter exchange plus only the true difference in data.

### 4. Adversarial Settings

Standard Bloom filters assume non-adaptive queries. If an attacker can observe the bit array, they can craft inputs maximizing false positives — a concern in privacy-preserving systems (private set intersection, private information retrieval). Mitigations: keyed hashes (HMAC with a secret key) so attackers cannot predict which bits to probe; or restricted-prefix designs such as k-anonymity APIs for password-breach checking. Production deployments therefore prefer keyed or domain-separated hashing when adversaries are in scope.

## Part V: Broader Probabilistic Toolkit

The same "trade space for accuracy" philosophy extends to other sketches:

- **Count-Min sketch**: d×w counter matrix; update increments all d counters at hash positions; query returns the minimum over rows (an overestimate). With w = ⌈e/ε⌉ columns and d = ⌈ln(1/δ)⌉ rows, error ≤ ε·N with probability ≥ 1−δ for stream total N. Used for frequency estimation and heavy hitters in streams.
- **HyperLogLog**: cardinality estimation using stochastic averaging over hash leading-zero counts; O(log log n) space for relative error ≈ 1.04/√m with m registers. Used for distinct counts at massive scale.
- **AMS sketch**: estimates the second frequency moment F₂ = Σf_i² for turnstile streams; basis of graph streaming algorithms.
- **MinHash/LSH**: Jaccard similarity estimation via min-hash signatures; foundation of near-duplicate detection.
- **Cuckoo/quotient/xor/ribbon filters**: the approximate-membership family has matured into a spectrum from mutable (counting Bloom, cuckoo) to static-optimal (xor, ribbon).

These structures share Bloom's contract: bounded error, no false negatives (or bounded one-sided error for sketches), and exponential space savings — enabling algorithms on data streams too large to store.

## Exercises

1. Derive the optimal k = (m/n)ln 2 by minimizing p(k) = (1 − e^(−kn/m))^k. Show the second derivative confirms a minimum.
2. A Bloom filter has m = 10⁷ bits, n = 10⁶ elements, k = 7. Compute the expected FPR. Then compute the FPR if n doubles (n = 2×10⁶) with the same m — what does this imply about capacity planning?
3. Implement double hashing h_i(x) = (h₁(x) + i·h₂(x)) mod m for i = 0..k−1. Argue why the FPR stays close to the ideal formula even though the probe positions are not fully independent.
4. Design a counting Bloom filter with 4-bit counters for n = 10⁸ at target FPR 1%. Compute m, total space in MB, and bound the probability that any counter saturates (exceeds 15) using a Poisson approximation for counter load.
5. Compare xor filter vs. counting Bloom filter for a workload requiring (a) insert+delete+query, (b) build-once-query-many. Argue which suits each.
6. A database uses a Bloom filter per SSTable. If each filter has FPR 1% and a query probes 10 SSTables, what fraction of negative lookups still reach disk? What per-filter FPR would reduce disk reads by 10×?

## Common Pitfalls and Practical Guidance

Several mistakes recur in Bloom-filter deployments:

- **Wrong k for the actual load**: sizing k for n₀ but inserting 2n₀ invalidates the optimality — k should be recomputed for the *expected maximum* n, not the initial n.
- **Correlated hash functions**: using h_i(x) = (h₁(x) + i) mod m or sequential salts produces clustered probe positions and a measurably higher FPR. Use double hashing or independent hash families (e.g., MurmurHash with different seeds, or a single 128-bit hash split into k slices).
- **Forgetting the confirmation path**: a Bloom filter alone cannot answer membership — it must sit in front of an exact structure. Systems that treat a positive Bloom answer as authoritative return wrong results ~p% of the time.
- **Ignoring adversarial queries**: in multi-tenant or attacker-influenced settings, unkeyed hashes let an adversary maximize false positives; key the hash functions.
- **Over-provisioning "just in case"**: Bloom filters are cheap to resize only when rebuilt; size for the realistic maximum n and monitor fill factor.

## Further Reading

- Bloom, "Space/Time Trade-offs in Hash Coding with Allowable Errors," CACM 1970 — the original paper.
- Mitzenmacher & Upfal, *Probability and Computing* — the standard treatment of Bloom filter analysis and double hashing.
- Broder & Mitzenmacher, "Network Applications of Bloom Filters: A Survey," Internet Mathematics 2004 — the definitive applications survey.
- Graf & Lemire, "Xor Filters: Faster and Smaller Than Bloom and Cuckoo Filters," 2020; Dillinger & Walzer, "Ribbon Filter," 2021 — modern static filters.
- Bender et al., quotient-filter and cuckoo-filter papers — deletion-capable variants.
- Cormode & Muthukrishnan, "An Improved Data Stream Summary: The Count-Min Sketch and its Applications" — the streaming-sketch companion literature.
