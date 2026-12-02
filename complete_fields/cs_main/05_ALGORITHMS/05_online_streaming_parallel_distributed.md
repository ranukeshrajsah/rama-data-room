---
id: alg.online_streaming_parallel
title: Online, Streaming, Parallel, and Distributed Algorithm Paradigms
domain: computer_science
subdomain: algorithms
abstract: Algorithms for settings where input arrives incrementally or computation is spread across resources — competitive analysis for online algorithms, streaming algorithms with sublinear space, parallel models (PRAM, work-depth), and distributed models (message passing, LOCAL, CONGEST).
keywords: [online-algorithms, competitive-analysis, streaming, sublinear-space, pram, work-depth, distributed-algorithms, message-passing]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Borodin & El-Yaniv, Online Computation and Competitive Analysis; Munro & Vitter, streaming literature; Cormen et al. parallel chapters]
evidence_class: mathematically_proven
related: [alg.randomized_approximation, alg.divide_conquer]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/05_online_streaming_parallel_distributed.md
document_type: document
last_reviewed: 2026-11-25
---

# Online, Streaming, Parallel, and Distributed Algorithm Paradigms

Classical algorithm analysis assumes the entire input is available before computation begins. Real systems violate this in four ways: input arrives over time (**online**), data is too large for memory (**streaming**), multiple processors are available (**parallel**), and computation is split across machines (**distributed**). Each setting requires different algorithmic machinery and different analysis techniques.

## Part I: Online Algorithms

### 1. Model and Competitive Analysis

An online algorithm processes a request sequence σ = σ₁, σ₂, … irrevocably: once it answers request σᵢ, the decision cannot be revised. Performance is measured by **competitive analysis**: the ratio between the algorithm's cost and the cost of an optimal offline algorithm (which sees the whole sequence in advance).

An algorithm is **c**-competitive if for all input sequences, ALG(σ) ≤ c · OPT(σ) (+ lower-order terms). The optimal deterministic competitive ratio is a fundamental property of the problem.

### 2. Canonical Problems

- **Ski rental**: rent skis at $1/day or buy for $B. Strategy: rent for B−1 days, then buy. Competitive ratio B — provably optimal among deterministic algorithms; randomization improves to ~e/(e−1)·B ≈ 1.58B.
- **Paging / caching**: serve requests from a cache of size k. Optimal offline is Belady's MIN (evict the item used furthest in the future). Online algorithms: LRU and FIFO are k-competitive (worst case); Marking achieves k/(k−h+1)-competitive for a cache of size k with h distinct pages; lower bounds show Ω(k) is unavoidable.
- **Online bidding / TCP acknowledgment**: TCP's ACK strategy is a classic online problem — acknowledge after √n packets gives O(√n) competitive ratio.
- **Secretary problem**: observe n candidates one at a time, select exactly one, irrevocably. Optimal strategy: reject the first n/e, then take the first candidate better than all seen. Success probability 1/e — optimal even against adaptive adversaries.

### 3. Randomization and Advice

Randomization improves many online ratios (e.g., marking/randomized paging achieves O(log k) competitiveness for the k-server problem in some settings). The **k-server problem** — move k servers on a metric space to serve requests — has deterministic lower bound k and randomized O(log k) upper bounds for general metrics; for the line metric it's Θ(k).

## Part II: Streaming Algorithms

### 4. Model

A stream is a sequence of items arriving one at a time; the algorithm makes a small number of passes and uses sublinear space — ideally O(polylog n) or O(1). The algorithm cannot store the stream.

### 5. Core Techniques

- **Sketching / linear projections**: maintain a small linear summary (Count-Min sketch for frequencies, AMS/Alon-Matias-Szegedy sketch for F₂ moments, Bloom filters for membership). Updates are O(1); queries estimate quantities with bounded error.
- **Reservoir sampling**: maintain a uniform random sample of size k in one pass with O(k) space.
- **Misra-Gries / Space-Saving**: deterministic heavy-hitter algorithms using O(1/ε) counters to find items with frequency > εn.
- **Dimensionality reduction**: Johnson-Lindenstrauss random projections preserve distances; used for streaming clustering and low-rank approximation.
- **One-pass selection**: median-of-medians-in-stream variants maintain approximate quantiles with O(1/ε) space.

### 6. Lower Bounds

Streaming lower bounds are proved via **communication complexity**: a streaming algorithm implies a one-way communication protocol; lower bounds on communication (e.g., Index, Disjointness) translate to space lower bounds. Canonical results: estimating F₂ to (1±ε) requires Ω(1/ε²) bits; counting distinct elements requires Ω(1/ε²) space; selection requires Ω(log n) space.

## Part III: Parallel Algorithms

### 7. Models

- **PRAM** (Parallel Random Access Machine): p processors share memory; variants (EREW, CREW, CRCW) specify concurrent access rules. An algorithm's *work* W is total operations; *depth* D is the longest dependency chain; time on p processors is at least max(W/p, D) by Brent's theorem.
- **Work-depth framework**: the practical abstraction — design algorithms as parallel compositions (scan, reduce, map, divide-and-conquer) and let a scheduler execute them; near-optimal speedups follow from low depth.
- **Bulk-synchronous / multicore**: cache hierarchies dominate real performance; PRAM is idealized but guides algorithm design.

### 8. Canonical Parallel Algorithms

- **Parallel merge sort**: O(n log n) work, O(log²n) depth → O(n log n / p + log²n) time.
- **Parallel prefix sum (scan)**: O(n) work, O(log n) depth; the workhorse of parallel algorithms.
- **List ranking, tree contraction**: foundational for parallel graph algorithms.
- **Parallel matrix multiplication**: straightforward n³ work split across processors; Strassen variants reduce work but increase depth.
- **Maximal independent set, graph coloring**: polylogarithmic-depth parallel algorithms exist (Luby's algorithm).

Speedup is bounded by Amdahl's law (sequential fraction) and Brent's theorem; superlinear speedups can occur via cache effects but are not guaranteed by PRAM analysis.

## Part IV: Distributed Algorithms

### 9. Models

- **Message-passing (CONGEST/LOCAL)**: nodes are processors with local memory; communication over edges. LOCAL allows unbounded message size per round (complexity measured in rounds); CONGEST limits messages to O(log n) bits.
- **Shared-memory distributed (PRAM-like)**: less common in practice.
- **MapReduce / bulk-synchronous**: computation expressed as rounds of local work + global shuffles.

### 10. Canonical Distributed Problems

- **Leader election**: smallest-ID-first is O(diameter) rounds in CONGEST; lower bounds relate to diameter and network size.
- **Breadth-first search**: O(diameter) rounds — one per level.
- **Minimum spanning tree**: Borůvka's algorithm is naturally distributed — each component finds its minimum outgoing edge per round; O(log n) rounds with pipelining.
- **Approximate shortest paths / spanners**: sublinear-round constructions trade accuracy for round complexity.
- **Consensus**: FLP impossibility (deterministic consensus impossible with one crash failure in async systems) motivates randomized and partially-synchronous models; Paxos/Raft are practical consensus protocols.

### 11. Synthesis

Each paradigm trades one resource for another: online trades foresight, streaming trades space, parallel trades coordination overhead, distributed trades communication. The unifying lesson is that algorithm design must match the *model of computation* — the same problem (sorting, shortest paths, frequency estimation) admits radically different optimal algorithms in each setting.

## 12. Detailed Algorithms and Competitive Analysis

### 12.1 Online Paging — LRU vs Optimal

**Model.** Cache holds `k` pages; requests arrive online; a miss costs 1 (fetch), a hit costs 0. Competitive ratio = worst-case cost(online)/cost(OPT) over all request sequences.

**LRU (Least Recently Used).** Evict the page whose last request is oldest. Analysis via *phase partitioning*: divide the request sequence into phases where each phase contains exactly `k` distinct pages. Between consecutive misses within a phase, LRU must evict a page requested earlier in the same phase — charging each miss to a distinct request gives `cost(LRU) ≤ k · OPT` per phase → **k-competitive**, and this is tight (adversarial sequence: request k+1 distinct pages cyclically forces a miss every request while OPT with clairvoyance also misses... the tight example: sequence `1..k+1` repeated — LRU misses every time, OPT misses every `k+1`-th → ratio `k`).

**Marking algorithm** achieves the same `k` ratio with a cleaner potential argument; no deterministic algorithm beats `k` (lower bound via adversary argument), but **randomized marking achieves `O(log k)`** — an exponential separation.

### 12.2 Streaming — Misra-Gries Heavy Hitters and AMS Sketch

**Misra-Gries.** Maintain `k` counters; on item `x`: if tracked increment, else if free slot assign 1, else decrement all counters. Guarantees: any item with frequency `> N/(k+1)` is tracked; estimate error `≤ N/(k+1)`. Space `O(k)`, one pass. Proof sketch: each decrement corresponds to `k+1` distinct items, so total decrements `≤ N/(k+1)` bounds the error any counter accumulates.

**AMS `F₂` sketch (frequency second moment).** Maintain `t = O(1/ε²)` counters; for each stream item `x` with hash `h(x) ∈ {±1}` per row, add `h(x)` to row counters; `F₂ ≈ Σ_rows (counter)²`. Unbiased estimator; variance `O(F₂²/t)` giving relative error `ε` with constant probability — median of `O(log 1/δ)` independent repetitions boosts confidence. Space `O(1/ε² log 1/δ)` — exponentially smaller than exact `O(n)` distinct counting.

**Count-Min sketch** (detailed in the database treatise) estimates point frequencies with `ε·N` additive error — the dual of heavy hitters: good for frequent items, noisy for rare.

### 12.3 Parallel — Work-Span Model and Brent's Theorem

**Model.** A parallel algorithm is a directed acyclic graph of tasks; `T₁` = total work (sum of task times), `T∞` = span (longest dependency chain = critical path). On `p` processors, Brent's theorem gives expected time `T_p ≤ T₁/p + T∞` — work distributes perfectly until the critical path dominates.

**Example — parallel prefix sum.** Naive scan is `T₁ = Θ(n)`, `T∞ = Θ(n)`. Brent's theorem applied recursively: split array in half, compute prefix sums of halves in parallel (`T₁/2` each, `T∞` halved), then add left half's total to right half's results (`Θ(n)` extra work at top, `Θ(1)` span for the add if parallelized... the standard result: `T₁ = Θ(n log n)`? No — the work-optimal scan does `T₁ = Θ(n)`, `T∞ = Θ(log n)`, giving `T_p = Θ(n/p + log n)` — optimal span with linear work via the recursive doubling / Ladner-Fischer construction.

**PRAM models** abstract parallel machines: EREW (exclusive read/write), CREW (concurrent read), CRCW (concurrent write with arbitrary/consistent/common resolution). CRCW-Common allows all processors writing same value simultaneously — powerful for pointer jumping and list ranking (`O(log n)` list ranking vs `O(log² n)` on EREW).

### 12.4 Distributed — Message Passing and Consensus

**Synchronous vs asynchronous.** Sync model: rounds, all messages delivered by round end — enables simple algorithms (Bulleted broadcast `O(diameter)`). Async model: arbitrary delays — consensus becomes impossible with even one crash failure (FLP impossibility, Fischer-Lynch-Paterson 1985); practical systems use randomization or partial synchrony ( eventual synchrony — GST model).

**Consensus basics.** Paxos/Raft achieve agreement on a value despite crashes in async-with-eventual-sync models: leader proposes, quorum (majority) accepts, log replication ensures consistency. Termination requires ≥ majority correct; safety holds with any number of failures as long as quorum intersection holds (`⌊n/2⌋+1` nodes intersect in ≥1).

**CAP theorem.** During a network partition, a system must choose Consistency or Availability — cannot guarantee both. CP systems (HBase, ZooKeeper) refuse writes during partition; AP systems (Cassandra, Dynamo) accept writes and reconcile later via conflict resolution (last-write-wins, vector clocks, CRDTs).

## 13. Complexity Reference

| Paradigm | Problem | Algorithm | Guarantee |
|---|---|---|---|
| Online paging | k-cache | LRU | k-competitive (tight for deterministic) |
| Online paging | k-cache | Randomized marking | O(log k)-competitive |
| Streaming | Heavy hitters | Misra-Gries | error ≤ N/(k+1), space O(k) |
| Streaming | F₂ moment | AMS sketch | (1±ε) w.h.p., O(1/ε²) space |
| Streaming | Distinct count | HyperLogLog | (1±ε), O(log log n) space |
| Parallel | Prefix sum | Brent-optimized scan | T₁=Θ(n), T∞=Θ(log n) |
| Parallel | Matrix multiply | Cache-oblivious | T₁=Θ(n³), T∞=Θ(log n) ideal |
| Distributed | Consensus | Raft/Paxos | Safety always; liveness needs majority+sync |
| Distributed | Key-value | Dynamo-style | AP under partition; eventual consistency |

## 14. Worked Examples

### 14.1 LRU Trace — k=2, Sequence `1,2,3,1,2,4,1,2,3,4`

Cache states (LRU→MRU): start {}.
- `1` miss → {1}; `2` miss → {1,2}; `3` miss, evict 1 → {2,3}; `1` miss, evict 2 → {3,1}; `2` miss, evict 3 → {1,2}; `4` miss, evict 1 → {2,4}; `1` miss, evict 2 → {4,1}; `2` miss, evict 4 → {1,2}; `3` miss, evict 1 → {2,3}; `4` miss, evict 2 → {3,4}. Total misses: 10/10 — worst case. OPT with foresight: keep {3,4} after seeing tail → misses ≈ 6. Ratio ~1.67 < k=2 bound.

### 14.2 Misra-Gries Trace — k=2 counters, stream `a b a c a b d a`

Counters after each item (space for 2 tracked):
- `a` → {a:1}; `b` → {a:1,b:1}; `a` → {a:2,b:1}; `c` → full, decrement all → {a:1,b:0}(drop b) → {a:1}, c untracked... precise trace: on `c` (untracked, table full): decrement all → a:1,b:0 → remove zeros → {a:1}; `c` itself not added this round? Standard MG: if item not tracked and table full, decrement all and *discard item*. Then `a` → {a:2}; `b` → {a:2,b:1}; `d` → decrement → {a:1,b:0}→{a:1}; `a` → {a:2}. Final: a:2 tracked; true freq a=4, error bound N/(k+1)=8/3≈2.67 → estimate 2 within bound (underestimate by 2 ≤ 2.67 ✓). Items with freq > N/(k+1)=2.67 must be tracked — only `a` (freq 4) qualifies, and it is tracked. `b` freq 2 not required.

### 14.3 Brent's Theorem on Merge Sort

Sequential merge sort: `T₁ = Θ(n log n)`, `T∞ = Θ(log n)` (critical path = merge tree depth × merge cost... actually merge at top is `Θ(n)` sequential work but parallelizable to `Θ(n/p)`; the span is `Θ(log n)` levels × `Θ(log n)` parallel merge depth = `Θ(log² n)` naive, `Θ(log n)` with parallel merging). With `p` processors: `T_p ≤ T₁/p + T∞ = Θ(n log n / p + log n)` — near-linear speedup until `p ≈ n`.

## 15. Edge Cases and Model Pitfalls

- **Online**: competitive ratio is worst-case over *all* input sequences including adversarial ones correlated with algorithm state — real workloads may be far better; measure empirical competitive ratio.
- **Streaming**: sketches give *estimates*; never use them where exactness matters (counters for billing). Composition: sketches compose (sum of sketches = sketch of sum) enabling distributed aggregation.
- **Parallel**: `T∞` ignores memory bandwidth — real speedups saturate when memory-bound; Amdahl's law `T_p = T₁/(p·s + (1-s))` where `s` = parallel fraction caps speedup at `1/(1-s)`.
- **Distributed**: FLP says deterministic consensus impossible in async even with 1 crash — all real consensus uses randomization or partial synchrony assumptions; document which model your algorithm assumes.
- **Clock skew**: distributed systems can't rely on synchronized clocks; Lamport/vector clocks provide causal ordering without physical sync (see database treatise).
- **Partition tolerance**: CAP is about *partitions* specifically — a system can be CA within a single datacenter but must choose under WAN partition.

## 16. Exercises

**E1.** Prove LRU is `k`-competitive via the phase argument formalized: define phases, charge each LRU miss to a distinct OPT request, sum over phases.

**E2.** Implement Misra-Gries with `k=50` on a synthetic Zipf stream; verify the guarantee `freq > N/(k+1) ⇒ tracked` empirically and measure estimation error vs Count-Min sketch.

**E3.** Compute `T₁` and `T∞` for parallel quicksort (assume parallel partitioning); apply Brent's theorem for `p = 8, 64, 256` processors and identify where span dominates.

**E4.** Design a streaming algorithm for estimating the median of a stream in `O(1)` space — explain why exact median requires `Ω(n)` space (lower bound via communication complexity) and what approximation your algorithm achieves.

**E5.** In a Raft cluster of 5 nodes, what is the minimum quorum? If 2 nodes fail permanently, can the cluster still commit entries? What if the failures are network partitions isolating 2 nodes from 3?

**E6.** Compare CRDT-based eventual consistency vs strong consistency for a collaborative document editor: latency, conflict semantics, and which operations each supports without coordination.

## 17. Model Selection — A Practical Checklist

Choosing the right algorithmic paradigm is itself an algorithmic decision:

| Your constraint | Paradigm | Canonical tool |
|---|---|---|
| Input arrives over time, can't revisit | Online | competitive algorithm (LRU, ski-rental) |
| Data exceeds RAM, one pass | Streaming | sketch (Count-Min, AMS, Misra–Gries) |
| Many identical cores, shared memory | Parallel | work-span analysis, fork-join |
| Machines communicate only by messages | Distributed | message passing, LOCAL/CONGEST rounds |
| Need worst-case guarantees under adversary | Online/streaming | lower bounds are tight — match them |
| Approximation acceptable | Any | often exponentially less space/time |

The four paradigms compose: a real system might stream data into a distributed store, run parallel local search online, and serve approximate queries — each layer choosing its own model. The unifying lesson is that *the model defines the lower bound*: once you know the constraint (no revisit, sublinear space, message latency), the matching upper bound is often achievable, and the art is in the constants and the implementation.

## 18. Further Reading

- Borodin & El-Yaniv — *Online Computation and Competitive Analysis*: the definitive text on competitive ratios, paging, k-server, and metrical task systems.
- Muthukrishnan — *Data Streams: Algorithms and Applications*: streaming algorithms survey covering sketches, heavy hitters, and lower bounds via communication complexity.
- Cormen, Leiserson, Rivest & Stein — chapters on parallel algorithms (work-span, Brent's theorem) and the PRAM model.
- Lynch — *Distributed Algorithms*: message-passing models, consensus, and impossibility results (FLP, CAP).
- Peleg — *Distributed Computing: A Locality-Sensitive Approach*: LOCAL/CONGEST models and lower bounds via round elimination.
- Herlihy & Shavit — *The Art of Multiprocessor Programming*: practical shared-memory parallelism (locks, wait-free structures) complementing the PRAM theory.

## 19. Pseudocode — Canonical Primitives

### 19.1 LRU cache (online paging)

```
function LRU-ACCESS(x):
    if x in cache:
        move x to front of list          // hit: O(1) with hashmap + linked list
    else:
        if cache full: evict tail (LRU)  // O(1)
        insert x at front                // miss
```

The hashmap gives `O(1)` membership; the doubly-linked list gives `O(1)` move-to-front and evict-tail. The competitive analysis (competitive ratio `k` for cache size `k`) follows from the phase argument: partition the request sequence into phases where each phase contains `k` distinct pages; LRU incurs at most `k` misses per phase while OPT must miss at least once per phase.

### 19.2 Misra–Gries heavy hitters (streaming)

```
function MG-UPDATE(x):
    if x has a counter: counter[x] += 1
    elif num_counters < k: counter[x] = 1; add x to candidate set
    else: decrement all counters by 1; drop zeros   // O(k) per decrement step
```

The decrement-all step is implemented lazily with a global offset to keep update `O(1)` amortized. Guarantee: any item with frequency `> N/(k+1)` survives; estimated frequency `= counter + offset` with error `≤ N/(k+1)`. Space `O(k)`.

### 19.3 Parallel reduce (work-span)

```
function parReduce(a, lo, hi):
    if hi - lo <= threshold: return sequentialSum(a, lo, hi)
    mid = (lo + hi) / 2
    left = spawn parReduce(a, lo, mid)
    right = parReduce(a, mid, hi)
    sync left, right
    return left + right
```

Work `T₁ = Θ(n)`, span `T∞ = Θ(log n)` (plus the sequential base case), so Brent's theorem gives `T_p ≤ T₁/p + T∞ = O(n/p + log n)` — near-linear speedup until `p ≈ n/log n`.
