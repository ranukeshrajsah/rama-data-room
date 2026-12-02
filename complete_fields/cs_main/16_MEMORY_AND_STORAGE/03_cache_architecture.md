---
id: memstor-003
title: Cache Memory Systems
domain: memory_and_storage
subdomain: cache_architecture
abstract: The design and operation of processor caches — organization, mapping, replacement, write policies, coherence, prefetching, and the performance analysis that governs their behavior in single- and multi-core systems.
keywords: [cache, set-associative, LRU, MESI, prefetch, coherence, cache line, tag array, inclusive cache, non-temporal]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: ["Hennessy & Patterson, Computer Architecture", "Sorin, Campbell, Hill — A Primer on Memory Consistency and Coherence", "Intel/AMD microarchitecture manuals"]
evidence_class: widely_accepted_practice
related: ["memstor-001", "memstor-002", "memstor-005"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/03_cache_architecture.md
document_type: document
last_reviewed: 2026-11-24
---

# Cache Memory Systems





## 1. Introduction

Caches are the mechanism by which the memory hierarchy delivers its promise: they place the small, fast SRAM described in the previous treatise between the processor and main memory so that most references complete in a few cycles rather than hundreds. This treatise examines how caches are organized and how they behave — the geometry of sets, ways, and lines; the policies that decide what to keep and what to evict; the write paths that keep memory consistent; the protocols that keep multiple caches coherent; and the analysis tools used to predict and measure cache performance. Caches are simultaneously one of the oldest and most actively researched components of computer architecture, and their design continues to evolve as workloads and process technology change.

## 2. Organization and Mapping

### 2.1 Cache geometry

A cache is an array of *sets*, each containing *ways* (parallel storage slots), each way holding *lines* (blocks) of *line-size* bytes. A memory address is decomposed into three fields: the *offset* within the line (log2 of line size, typically 6 bits for 64-byte lines), the *index* selecting the set (log2 of number of sets), and the *tag* identifying which memory block occupies the line. For example, a 32 KB L1 cache with 64-byte lines and 8-way associativity has 64 sets, requiring 6 index bits and 15 tag bits for a 48-bit physical address (the remaining low bits are the offset).

Line size is a critical parameter: larger lines reduce tag overhead and increase spatial locality exploitation but waste bandwidth on small accesses and increase conflict miss severity. Modern caches typically use 64-byte lines; some use 128 bytes or adaptive line sizes. Sectoring — dividing a line into independently fetchable sectors — allows fetching only part of a line for narrow accesses, reducing memory traffic at the cost of additional validity tracking.

### 2.2 Mapping functions

The simplest mapping is *direct-mapped*: each memory block maps to exactly one set/way (associativity 1). This minimizes lookup latency but suffers severe conflict misses when two hot blocks collide. *Fully associative* caches allow any block in any way, eliminating conflict misses but requiring expensive parallel tag comparison. *Set-associative* designs (2-, 4-, 8-, 16-way) strike the balance: a block maps to one set but can occupy any way within it, requiring the tag comparison logic to be replicated per way but keeping it small enough for single-cycle access.

Modern LLCs often use skewed or hashed indexing — different sets for different ways — to reduce conflict misses caused by pathological access patterns (e.g., accessing addresses that alias to the same set in a conventional design). Intel's L3 uses a complex hashing scheme; AMD's uses a simpler XOR-based skew.

### 2.3 Tag storage and lookup

Each way's tag array stores the tag bits plus validity and coherence state bits. On an access, the index selects the set, all ways' tags are compared in parallel, and the matching way's data is returned. For a 32 KB 8-way L1 with 64-byte lines: 64 sets × 8 ways = 512 lines, each 64 bytes = 32 KB of data, plus 512 × ~20 bits of tag+state = ~1.3 KB of metadata. Tag arrays are typically implemented in the same SRAM as data or in a separate, faster SRAM for faster lookup.

Virtual-address caching (using virtual addresses for tags) vs. physical-address caching is a key design decision. Virtual caching avoids TLB lookup on cache hits but creates aliasing problems (multiple virtual addresses mapping to the same physical page). Most modern designs use physically-indexed, physically-tagged (PIPT) caches for L1/L2 to avoid aliasing, with virtually-indexed L1 data caches in some designs to reduce TLB pressure. The x86 architecture uses PIPT for all levels; ARM allows more flexibility.

## 3. Replacement Policies

### 3.1 The replacement problem

When a set is full and a new block must be inserted, the cache must choose a victim. This is the *replacement* or *eviction* problem. The theoretically optimal policy is Belady's algorithm (evict the line whose next use is furthest in the future), but it requires future knowledge and is used only as an upper bound for analysis.

### 3.2 Practical policies

**LRU (Least Recently Used)** is the most common: each way tracks when it was last accessed, and the oldest is evicted. LRU works well for workloads with temporal locality but requires hardware to track recency — typically implemented with counter bits per way or a tree of comparison bits. For 8-way caches, LRU requires 3 bits per way (or a tree structure) to encode the recency order.

**Pseudo-LRU** approximates LRU with fewer bits: a tree of "which child was accessed more recently" bits, updated on each access. It requires log2(ways) bits total rather than ways×log2(ways), saving metadata space at the cost of slightly worse accuracy.

**Random replacement** is simplest (a counter selects the victim) and avoids pathological patterns where LRU performs worse than random (e.g., cyclic access patterns larger than the cache). Some caches use random replacement for the LLC where the workload is unpredictable.

**SRRIP/DRRIP (Static/Dynamic Re-Reference Interval Prediction)** are modern policies that insert new lines with a predicted re-reference interval and promote lines on hits. They handle scan resistance better than LRU — lines from a one-time scan are evicted quickly rather than polluting the cache. Intel's LLC uses a variant of SRRIP.

**LFU (Least Frequently Used)** tracks access counts and evicts the least-used line. It resists scan pollution but can be slow to adapt to phase changes and requires more metadata.

### 3.3 Insertion and bypass policies

Not every miss should insert into the cache. *Bypass* or *non-allocate* policies skip insertion for lines predicted to be used once (e.g., streaming data). *bimodal insertion* inserts most lines at low priority so they can be evicted quickly if not re-referenced. Modern caches often use *demand insertion* (insert only on miss, not on prefetch) vs. *prefetch insertion* (insert prefetched lines at lower priority). These policies interact with prefetching to prevent cache pollution from speculative loads.

## 4. Write Policies and Memory Consistency

### 4.1 Write-through vs. write-back

**Write-through** caches update both the cache and main memory on every write, keeping memory always coherent with the cache but consuming memory bandwidth on every store. **Write-back** (write-behind) caches update only the cache and mark the line dirty; the memory is updated only when the line is evicted or explicitly flushed. Write-back is the norm for performance because it reduces memory traffic, but it requires dirty-bit tracking and creates ordering hazards: a crash can lose dirty data unless the system flushes caches before power-down.

### 4.2 Write-allocate vs. no-write-allocate

When a write misses, the cache can either *allocate* (fetch the line from memory, then write) or *bypass* (write directly to memory). Write-allocate is common for write-back caches because it enables subsequent writes to hit; no-write-allocate suits write-through or streaming writes.

### 4.3 Store buffers and write combining

Stores cannot always complete immediately (cache busy, memory busy). CPUs use *store buffers* — small FIFOs that accept stores and drain them asynchronously. This allows the processor to continue execution while stores are pending, but creates memory ordering hazards that require fence instructions or memory barriers. Store buffers are typically 30–60 entries deep in modern cores.

### 4.4 Coherence protocols

In multi-core systems, each core has its own caches, and the same memory line may exist in multiple caches with different values. **Cache coherence** protocols ensure all cores see a consistent view. The dominant protocol is MESI (Modified, Exclusive, Shared, Invalid) and its variants:

- **M (Modified)**: the line is dirty; this cache is the only one with the valid copy.
- **E (Exclusive)**: the line is clean and only this cache has it; a write can transition to M without bus traffic.
- **S (Shared)**: the line is clean and other caches may have it; writes require invalidating others.
- **I (Invalid)**: the line is not valid.

Snoop-based coherence (used in small SMP systems) broadcasts every address on a shared bus; each cache checks if it has the line and responds appropriately. Directory-based coherence (used in large systems) maintains a directory of sharers for each memory block, avoiding broadcast overhead. Modern Intel and AMD processors use sophisticated snoop filters and directory caches to reduce coherence traffic.

## 5. Prefetching

### 5.1 Why prefetch?

DRAM latency is ~200–300 cycles; if the CPU stalls on every L1 miss, performance collapses. Prefetchers speculate future accesses and issue memory requests before they're needed, overlapping the DRAM latency with useful computation. Effective prefetching can reduce miss stalls by 50–90% on streaming workloads.

### 5.2 Prefetcher types

**Next-line prefetcher**: when line N is accessed, prefetch line N+1. Simple, effective for sequential access.

**Stride prefetcher**: detects constant-stride patterns (e.g., every 4th line) and prefetches ahead along the stride. Handles array traversals with gaps.

**Stream prefetcher**: tracks multiple concurrent streams (e.g., 8–16 streams) and prefetches along each. More complex but handles interleaved streams.

**Correlated-miss prefetcher (SMS/CMP)**: learns correlations between misses and prefetches based on the miss address pattern. Handles irregular but repeating patterns.

**Feedback-directed prefetching**: uses runtime feedback on prefetch accuracy to tune aggressiveness. Modern Intel cores implement this.

### 5.3 Prefetch control and pollution

Prefetchers can hurt performance by fetching lines that are never used (wasted bandwidth, cache pollution). Modern systems provide MSRs (model-specific registers) to enable/disable prefetchers and control aggressiveness. Software can use non-temporal hints to bypass prefetching for streaming data. Prefetch accuracy (useful prefetches / total prefetches) is typically 70–90% on good workloads but can drop to <50% on irregular patterns.

## 6. Non-Temporal Access and Cache Bypass

### 6.1 Streaming data

For workloads that stream large datasets once (e.g., video encoding, data compression), caching is counterproductive: the data is used once and never again, so caching it pollutes the cache and wastes bandwidth. **Non-temporal loads/stores** (e.g., MOVNT on x86, LDNP/STNP on ARM) bypass the cache and go directly to memory. This keeps the cache clean for data that will be reused.

### 6.2 Cache bypass instructions

Beyond non-temporal, some architectures provide *cache bypass* hints that fetch data without allocating in cache (useful for read-once data). ARM's `PLD`/`PLDW` prefetch instructions and x86's `prefetchnta`/`prefetcht0` provide fine-grained control. These are critical for optimizing memory-bound workloads.

## 7. Performance Analysis

### 7.1 Miss rate analysis

Cache performance is measured by miss rate (misses / accesses) at each level. A 1% L1 miss rate with 8% LLC miss rate means ~0.08% of accesses go to DRAM. The average memory access time (AMAT) is:

AMAT = HitTime_L1 + MissRate_L1 × (HitTime_L2 + MissRate_L2 × (HitTime_LLC + MissRate_LLC × DRAMLatency))

For typical values (L1 hit 4 cycles, L2 hit 14, LLC hit 40, DRAM 250):
AMAT ≈ 4 + 0.05×(14 + 0.3×(40 + 0.1×250)) ≈ 4 + 0.05×(14 + 0.3×65) ≈ 4 + 0.05×33.5 ≈ 5.7 cycles

This shows how a 5% L1 miss rate adds only ~1.7 cycles to the average access — the hierarchy works.

### 7.2 Tools

**Cachegrind/Callgrind** (Valgrind): simulates cache behavior on x86, provides miss rates per function/line.
**Intel VTune/PCM**: hardware performance counters for cache misses, prefetch accuracy, LLC occupancy.
**Linux perf**: `perf stat` for cache-miss events, `perf record` for profiling.
**Simulators**: gem5, ZSim, ChampSim for architectural exploration.

### 7.3 Common pathologies

**Thrashing**: working set exceeds cache capacity; every access misses. Fix: reduce working set, use blocking/tiling.
**Conflict misses**: addresses alias to same set. Fix: skewed indexing, huge pages, padding.
**Prefetch pollution**: prefetcher fetches useless lines. Fix: disable prefetcher, use non-temporal hints.
**False sharing**: multiple threads modify different variables on the same cache line, causing coherence traffic. Fix: pad data structures to line boundaries.

## 8. Advanced Topics

### 8.1 Sector caches and sub-blocking

Instead of fetching a full 64-byte line on a miss, sector caches fetch only the needed 32-byte sector, reducing memory bandwidth for narrow accesses. This is used in some embedded and GPU caches.

### 8.2 Victim caches

A small fully-associative cache that holds recently evicted lines. When a miss occurs, the victim cache is checked before going to main memory. This catches conflict misses cheaply. AMD's L2 uses a victim cache design.

### 8.3 Cache partitioning

In multi-tenant or real-time systems, cache partitioning (e.g., Intel CAT) divides the LLC into ways assigned to different cores or VMs, preventing interference. This is critical for latency-sensitive applications co-located with batch workloads.

### 8.4 Non-uniform cache access (NUCA)

In multi-socket systems, cache access time depends on which socket owns the cache. NUMA-aware scheduling and page placement (first-touch policy) minimize remote accesses. Modern servers use directory-based coherence and snoop filters to scale to hundreds of cores.

## 9. Worked Example: Analyzing a Miss Stream

Suppose we instrument a workload and observe the following on an L1D cache of 48 KB, 12-way, 64-byte lines (512 sets): a program reading a 192 KB array sequentially, then rereading it. The first pass produces 3,072 misses (192 KB ÷ 64 B), all compulsory — every line is touched for the first time. The second pass, if the array fit, would produce zero capacity misses; but 192 KB > 48 KB, so each reread evicts lines still needed later. With LRU and a fully sequential cyclic access pattern larger than the cache, the miss rate on steady-state passes approaches 100% — the classic LRU worst case, because the line evicted longest ago is exactly the line needed next. This is why cyclic access patterns slightly larger than cache capacity are pathological: they convert a temporal-locality-friendly pattern into a capacity-miss machine.

Two standard fixes illustrate the design space. First, random or skewed replacement (as in some victim-cache-assisted or hash-indexed designs) breaks the cyclic pathology: the evicted line is no longer deterministically the next-needed one, recovering a fraction of hits. Second, software blocking: process the array in 32 KB tiles so each tile fits in L1, achieving near-zero capacity misses within a tile and paying compulsory misses only once per tile. The hardware/software boundary here is the essence of cache-aware programming — and the boundary is shifting: every new adaptive replacement policy, prefetcher, or partitioning feature moves some of that responsibility into silicon while leaving the fundamental locality insight unchanged. A third, increasingly common fix is hardware: modern cores implement adaptive replacement policies (bimodal insertion, SRRIP, or Hawkeye-style signatures) that learn which lines are likely to be reused and deprioritize streaming lines, recovering much of the lost performance without programmer intervention — though the pathological cyclic case remains a useful worst-case bound.

## 10. Cache Coherence Walkthrough: MESI in Action

Consider two cores sharing a cache line holding a counter. Initially the line is in both cores' caches in Shared (S) state. Core 0 executes `lock inc [counter]`:

1. Core 0's load must upgrade the line to Modified (M). It broadcasts an invalidate (or RFO — read-for-ownership) request on the coherence interconnect.
2. Core 1 snoops the request, sees it holds the line in S, invalidates its copy (S → I), and acknowledges.
3. Core 0 receives all acknowledgments, marks its copy M, and performs the increment locally.
4. When Core 0 later writes back or another core requests the line, the M state forces a writeback to the point of coherence (typically the LLC or memory controller).

The cost of step 1–2 is the coherence penalty: tens of cycles for the invalidate round-trip even though both caches are on the same die, and potentially hundreds of nanoseconds across sockets. This is why contended atomics are so expensive — a `lock`-prefixed instruction serializes coherence traffic — and why false sharing (two cores writing different words in the same 64-byte line) can degrade performance by an order of magnitude even though no actual data is shared.

## 11. Exercises

1. **Geometry calculation.** Given a 256 KB, 16-way L2 with 64-byte lines, compute the number of sets, the bits used for set index and tag in a 48-bit physical address, and the total tag-array storage. Repeat for a 4-way 32 KB L1D.

2. **LRU vs. cyclic access.** Write a cache simulator (Python suffices) implementing LRU, FIFO, and random replacement for a fully associative 64-line cache. Run a cyclic scan over 65 lines and report hit rates. Explain the discrepancy.

3. **False sharing demo.** Write a multithreaded program where two threads increment adjacent `long` fields in a shared struct versus fields placed 64 bytes apart. Measure throughput with `perf stat` on Linux and explain the difference using coherence states.

4. **Prefetcher analysis.** Instrument a stride-2 and a stride-64 access pattern. Predict which hardware prefetcher (stride vs. stream) handles each, and verify with `perf stat -e L1-dcache-load-misses`.

5. **Write-policy study.** Compare write-through vs. write-back for a store-heavy microbenchmark using a simulator or a system with both modes available. Quantify the bus-traffic difference.

## 12. Conclusion

Caches are the workhorse of the memory hierarchy, transforming the raw speed of SRAM into effective performance across a wide range of workloads. Their design — geometry, mapping, replacement, write policies, coherence, prefetching — is a complex interplay of hardware constraints and workload characteristics. Understanding cache behavior is essential for performance engineering, and the analysis tools and techniques described here provide the foundation for diagnosing and optimizing cache performance in real systems.
