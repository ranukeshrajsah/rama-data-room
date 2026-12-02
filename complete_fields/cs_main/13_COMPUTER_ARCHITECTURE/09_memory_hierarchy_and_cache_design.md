---
id: "13-09"
title: "Memory Hierarchy and Cache Design: Exploiting Locality"
domain: "Computer Architecture"
subdomain: "Memory System"
abstract: "A detailed treatment of the memory hierarchy and cache design: the principle of locality, cache organization (direct-mapped, set-associative, fully-associative), replacement policies, write policies, multi-level caches, cache misses and their costs, prefetching, and the interaction between cache design and processor performance."
keywords: ["cache", "memory hierarchy", "locality", "associativity", "replacement policy", "write-back", "prefetch", "miss rate"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.8"
sources:
  - "Hennessy & Patterson, Computer Architecture: A Quantitative Approach"
  - "Patterson & Hennessy, Computer Organization and Design"
  - "Jacob et al., 'Cache Memory Technologies and Optimizations'"
evidence_class: "widely_accepted_practice"
related: ["13-10", "13-11", "13-14"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/09_memory_hierarchy_and_cache_design.md
document_type: document
last_reviewed: 2026-12-01
---

# Memory Hierarchy and Cache Design

## 1. The Memory Hierarchy

Modern computers use a **memory hierarchy** to bridge the gap between processor
speed and memory latency/bandwidth:

```
Registers (fastest, smallest, most expensive per bit)
  ↓
L1 Cache (SRAM, ~32-64KB, ~4 cycle latency)
  ↓
L2 Cache (SRAM, ~256KB-1MB, ~12 cycle latency)
  ↓
L3 Cache (SRAM, ~8-64MB shared, ~40 cycle latency)
  ↓
Main Memory (DRAM, ~8-256GB, ~200-300 cycle latency)
  ↓
Secondary Storage (SSD/HDD, ~TBs, ~microseconds to milliseconds)
```

Each level is larger, slower, and cheaper per bit than the level above. The
hierarchy works because of **locality**: programs tend to access a small
working set repeatedly (temporal locality) and access nearby addresses
together (spatial locality).

## 2. Locality Principles

- **Temporal locality**: if a location is accessed, it will likely be accessed
  again soon. Exploited by keeping recently-used data in cache.
- **Spatial locality**: if a location is accessed, nearby locations will likely
  be accessed soon. Exploited by fetching cache lines (blocks) larger than
  one word.

Cache line size is typically 64 bytes (x86, Arm) or 128 bytes (some designs).
Fetching a whole line exploits spatial locality; the extra bandwidth cost is
amortized by reduced miss rate.

## 3. Cache Organization

### Direct-Mapped

Each memory address maps to exactly one cache location. Simple, fast lookup,
but high conflict miss rate (two addresses mapping to same location evict
each other). Used for small caches or when simplicity is paramount.

### Set-Associative

Cache divided into sets; each set has N ways (N = associativity). An address
maps to a set, then can occupy any way in that set. Typical: 4-way, 8-way,
16-way associativity. Balances lookup speed (parallel comparison within set)
with conflict miss reduction.

### Fully Associative

Any address can go anywhere in cache. Best miss rate but slowest lookup
(parallel comparison of all tags). Used for small structures (TLB, branch
predictor tables) or victim caches.

## 4. Cache Address Mapping

A memory address is divided into fields:

```
[ tag | set index | block offset ]
```

- **Block offset**: selects word/byte within the cache line (log2(line size)
  bits).
- **Set index**: selects which set (for set-associative).
- **Tag**: remaining bits, compared to determine hit/miss.

Example: 64-byte line, 8-way set-associative, 32KB cache:
- Offset: 6 bits (64 bytes).
- Number of sets: 32KB / (64B × 8) = 64 sets → 6 bits set index.
- Tag: 64 - 6 - 6 = 52 bits (for 64-bit address space).

## 5. Replacement Policies

When a cache set is full and a new line must be loaded, a **replacement
policy** chooses which line to evict:

- **LRU (Least Recently Used)**: evict the line not used for longest time.
  Good approximation of optimal for many workloads; implemented with
  counters or matrix (for small associativity).
- **FIFO**: evict oldest line. Simple but can thrash on cyclic access
  patterns.
- **Random**: evict random line. Simple, avoids worst-case thrashing.
- **Pseudo-LRU**: approximates LRU with simpler hardware (tree of bits).
- **SRRIP/DRRIP**: static re-reference interval prediction — predicts
  whether a line will be reused based on past behavior. Used in modern
  server CPUs (Intel, AMD).

Modern high-performance caches use sophisticated replacement policies
(SRRIP, Hawkeye, Mockingjay) that predict reuse based on PC or access
patterns.

## 6. Write Policies

When writing to a cache line:

- **Write-through**: write to cache and main memory simultaneously. Simple,
  always coherent, but high memory bandwidth cost. Used in some embedded
  systems or for specific regions.
- **Write-back (copy-back)**: write only to cache; main memory updated when
  line is evicted. Reduces memory bandwidth but requires dirty bit tracking
  and write-back on eviction. Standard for high-performance caches.

Write-back requires:
- **Dirty bit** per line (modified since last write to memory).
- **Write allocate vs. no-write-allocate**: whether a write miss loads the
  line into cache before writing.

## 7. Multi-Level Caches

Modern processors have 2-3 cache levels:

- **L1**: split into I-cache (instructions) and D-cache (data), ~32-64KB each,
  4-cycle latency, private per core.
- **L2**: unified or split, ~256KB-1MB, ~12 cycle latency, private per core.
- **L3**: shared across cores, ~8-64MB, ~40 cycle latency.

Inclusive vs. exclusive policies:
- **Inclusive**: L3 contains all lines in L1/L2 (simplifies coherence).
- **Exclusive**: L3 only contains lines not in L1/L2 (more capacity but
  complex coherence).

Most modern designs use non-inclusive or partially-inclusive policies.

## 8. Cache Misses and Their Costs

- **Compulsory miss**: first access to a line — unavoidable.
- **Capacity miss**: line evicted because cache too small for working set.
- **Conflict miss**: line evicted due to associativity limits (mapping
  collision).
- **Conflict/capacity** reduced by larger caches, higher associativity.

Miss penalty = miss latency × miss rate. Reducing either improves
performance. Techniques:

- **Prefetching**: predict future accesses, fetch data before needed.
  Hardware prefetchers (stride, stream, correlation) in modern CPUs achieve
  high accuracy.
- **Non-temporal loads/stores**: bypass cache for streaming data.
- **Software prefetch**: explicit prefetch instructions.
- **Memory-level parallelism**: multiple outstanding misses.

## 9. Cache Coherence (Overview)

In multicore systems, multiple caches may hold copies of the same memory
line. **Cache coherence** ensures all cores see a consistent view. Protocols:

- **MESI** (Modified, Exclusive, Shared, Invalid): classic 4-state protocol.
- **MOESI**: adds Owned state.
- **Directory-based**: centralized directory tracks sharers.
- **Snooping**: broadcast on shared bus/interconnect.

Detailed coherence is covered in 13-10.

## 11. Worked Example: Cache Miss Cost Walkthrough

A load misses all the way to DRAM on a modern server (illustrative):

```
L1D miss      ~12 cycles  (L2 hit)
L2 miss       ~40 cycles  (L3 hit)
L3 miss       ~200 cycles (DRAM)
```

If L1 is 4 cycles and a dependent chain has 100 loads, all hitting:
400 cycles. If 5% miss to DRAM: 5 × 200 = 1000 extra cycles → 3.5×
slowdown. This is why **cache miss rate × miss cost** dominates
performance more than raw clock speed.

**Why misses happen:**

- **Compulsory:** first touch of a line — unavoidable, mitigated by
  prefetching.
- **Capacity:** working set exceeds cache size — streaming through a
  large array evicts everything.
- **Conflict:** two addresses map to the same set — mitigated by
  skewed/hashed indexing, more ways.
- **Coherence:** another core invalidated the line — handled by MESI
  (13-10).

## 12. Cache Organization Parameters

A modern L1D (illustrative mid-range core):

```
Size:        48 KB
Associativity: 12-way (or 8-way)
Line size:   64 B
Sets:        48KB / (64B × 12) = 64 sets
Index bits:  log2(64) = 6
Offset bits: log2(64) = 6
Tag bits:    depends on physical address width (e.g., 48-bit PA → ~36 tag bits)
```

**Access timing:** index decode (6→12:1 way select) + tag compare (12
parallel comparators) + data mux (12:1) ≈ 4 cycles in a 3 GHz design.
Way-prediction and way-partitioning can shave a cycle.

**L2/L3:** L2 is typically private per core (512 KB–2 MB, 8–16 way);
L3 is shared (32–256 MB, 16–32 way, non-inclusive or victim-inclusive).
The inclusive/exclusive policy affects coherence traffic (13-10).

## 13. Prefetching: Turning Misses into Hits

Hardware prefetchers detect stride patterns:

- **Next-line prefetcher:** fetch line N+1 when N is accessed — helps
  sequential scans, ~80% of simple streaming.
- **Stride prefetcher:** learns stride s (e.g., 4 lines = 256 B for a
  struct-of-arrays access), prefetches N+s, N+2s, ... — handles
  `for i: sum += a[i*4]` patterns.
- **Stream/AMPM (access-map pattern matching):** tracks per-page access
  history to detect complex patterns (e.g., column-major traversal of
  row-major data).

**Example (labeled illustrative):** a matrix multiply `C[i][j] += A[i][k]*B[k][j]`
accesses B column-major → stride = row_length × 64 B. A stride prefetcher
learning s = 4 KB prefetches the next 4 rows ahead, converting ~90% of
B's misses to hits. Without it, B's access pattern is effectively
random from DRAM's perspective.

## 14. Non-Temporal and Cache-Control Hints

ISAs expose hints to bypass/evict strategically:

- **x86:** `prefetchnta`, `movntdq` (non-temporal store, bypasses
  cache), `clflush`, `clwb`, `clzero`.
- **ARM:** `prfm` (prefetch), `dc cvau`/`dc civac` (cache maintenance),
  `stnp`/`sttr` (unprivileged/store-release).
- **RISC-V:** `prefetch.w`/`prefetch.r` (Zicbop/Zicbom extensions),
  `cbo.*` cache-block ops.

These matter for **streaming workloads**: a 10 GB array scan should use
non-temporal loads to avoid polluting L1/L2 with data used once —
keeping the cache for data that *will* be reused.

## 15. Exercises

1. Compute the effective CPI for a workload with 20% loads, L1 miss
   rate 3%, L2 miss rate 0.5%, DRAM latency 200 cycles, L1 hit 4 cyc,
   L2 hit 14 cyc. Assume misses are non-blocking and MLP=8 hides 80%.
2. A 4 MB matrix is multiplied by itself. L2=1 MB/core, L3=32 MB shared.
   Which accesses hit L3? Design a tiling strategy (block size) that
   fits tiles in L2.
3. Explain why a stride prefetcher fails on `a[i] = b[i] + c[i]` if
   the compiler vectorizes it — the access pattern becomes contiguous
   but with a different stride. What prefetcher handles this?
4. A program streams 8 GB once then exits. Should it use normal or
   non-temporal loads? Quantify the L1/L2 pollution difference.

## 16. Victim Caches and Miss Handling

When a line is evicted from L1, it doesn't go straight to L2/DRAM — it
goes to a **victim cache**, a small fully-associative buffer that holds
recently evicted lines. If the program re-references the line soon
(after a conflict miss evicted it), the victim cache provides a faster
re-fill than L2.

**Example:** a 4 KB victim cache behind a 32 KB L1D catches ~30–50% of
conflict misses in pointer-chasing workloads — effectively increasing
L1 capacity without the area cost of a bigger L1.

## 17. Sector Caches and Fine-Grain Fetching

Traditional caches fetch a full 64 B line on any miss — wasteful if the
program only needs 8 B (one double). **Sector caches** fetch only the
needed sector (e.g., 16 B) and fill the rest on demand.

- **Benefit:** less DRAM bandwidth wasted on unused data — critical for
  pointer-heavy workloads (linked lists, trees) where each node access
  pulls a whole line but only uses a few fields.
- **Cost:** more complex miss handling (multiple sectors per line,
  partial-line fills), more tag/state bits.

Some L1 designs (e.g., Apple Firestorm/Icestorm class — real families)
use 128 B lines but only fetch 64 B sectors initially, doubling
effective capacity for sparse access patterns.

## 18. Inclusive vs. Exclusive vs. Victim-Inclusive LLC

The last-level cache (LLC/L3) policy affects both capacity and
coherence:

- **Inclusive:** LLC contains all L2 contents → simple coherence (only
  check LLC), but wastes capacity duplicating L2 data.
- **Exclusive:** LLC holds only L2 victims → more effective capacity,
  but coherence must snoop both L2 and LLC → more complex.
- **Victim-inclusive:** LLC holds L2 victims but not all L2 → middle
  ground; a line in L2 is not in LLC, but an evicted L2 line goes to
  LLC.

Modern server CPUs (Intel Xeon, AMD EPYC — real families) use
victim-inclusive or non-inclusive LLCs to maximize effective capacity.
The choice interacts with coherence protocol (13-10): inclusive LLCs
simplify snooping but reduce usable capacity.

## 19. DRAM Access Patterns and Row Buffer Hits

DRAM is organized in banks → rows → columns. Accessing a different row
in the same bank requires a **row activation** (~tRCD ≈ 15 ns) before
column access — much slower than a **row buffer hit** (~tCAS ≈ 14 ns).

**Impact on cache design:**
- Sequential access (stride 1) → high row-buffer hit rate → DRAM runs
  at full bandwidth.
- Random access (pointer chasing, hash tables) → row-buffer misses →
  effective bandwidth drops 50–70%.
- **Memory controllers** reorder requests to maximize row-buffer hits
  (FR-FCFS scheduling) — a critical but often overlooked performance
  factor.

This is why "memory bandwidth" specs (e.g., DDR5-6400 = 51.2 GB/s) are
*peak* — real workloads achieve 60–80% depending on access pattern.

## 20. Exercises (continued)

5. A 32 KB 8-way L1D has 64 sets. Two addresses A and B map to the same
   set but different tags. If A is accessed 100× and B once, what's the
   LRU behavior? How does a pseudo-LRU or random replacement differ?
6. A victim cache of 8 entries catches 40% of L1 misses. If L1 miss rate
   is 5%, effective miss rate drops to 3%. Compute the CPI improvement
   assuming L2 hit = 14 cycles, L1 hit = 4 cycles.
7. A program accesses a 1 MB array with stride 4 KB (page-sized). Each
   access hits a different DRAM row → row-buffer miss every time.
   Estimate effective bandwidth vs. sequential access.
8. Design a prefetcher for a linked-list traversal: `node = node->next`.
   The addresses are unpredictable but allocated sequentially at init.
   What hardware/software hints could help?

## 21. Replacement Policies: From LRU to SRRIP

LRU (least-recently-used) is intuitive but costly to implement exactly
for high associativity — needs age bits per way and update logic on
every access. Practical policies approximate it:

- **Pseudo-LRU (PLRU):** a binary tree of "which way was used less
  recently" bits — O(log ways) storage, simple update, near-LRU
  behavior. Used in most L1/L2 caches.
- **SRRIP (Static Re-Reference Interval Prediction):** each line gets
  an RRPV (re-reference prediction value) 0–3. On insertion, RRPV=2
  (distant re-reference); on hit, RRPV=0 (immediate). Eviction picks
  the first line with RRPV=3, incrementing all RRPVs when none found.
  SRRIP resists scan pollution — streaming data gets evicted first,
  protecting frequently reused lines. Used in Intel server LLCs.
- **DRRIP:** dynamic RRIP — set-dueling between SRRIP and BRRIP (bimodal,
  mostly evict-newest) using a small sampler, adapting to workload.

**Scan resistance matters:** a workload that streams a large array once
will flush an LRU cache entirely; SRRIP/DRRIP keep the working set
intact — measurable on server workloads mixing streaming and random
access.

## 22. Non-Uniform Cache Access (NUCA) and Cache Partitioning

In multicore chips, a shared LLC is physically distributed — a core's
access to its "local" slice is faster than to a remote slice:

- **NUCA latency:** local LLC slice ~30–40 cycles, remote ~60–80.
- **Banked LLC:** multiple slices with an on-chip network between them.
- **Swizzled mapping:** address bits choose the home slice, balancing
  capacity across slices.

**Cache partitioning** divides LLC ways/sets among cores or
applications:

- **Static partitioning:** fixed way allocation per core — prevents one
  core's streaming from evicting another's working set.
- **Dynamic partitioning (Vantage/V-CAT style):** hardware or software
  allocates capacity based on demand — used in Intel CAT (Cache
  Allocation Technology), AMD QoS extensions.
- **Use case:** a latency-critical thread (game render) gets a
  guaranteed LLC partition while a background thread (indexing) is
  capped — prevents interference.

## 23. Prefetcher Microarchitecture Details

A stride preprocessor keeps per-page or per-PC history:

```
PC/region → last address, last stride, confidence counter
On access: stride = addr - last_addr
           if stride == last_stride and confidence high → prefetch addr+stride, +2*stride, ...
           else update history, reset confidence
```

**AMPM (Access Map Pattern Matching):** tracks a bitmap of recent
access offsets within a page — detects complex patterns like "every
other 64B line" or column-major strides that a simple stride detector
misses. Used in Intel server cores.

**Feedback:** prefetchers can be throttled when accuracy drops — a
"prefetch confidence" mechanism disables prefetching for streams that
aren't reused (e.g., `rep movsb` copying data once).

## 24. Exercises (continued)

9. A workload alternates between a 4 MB working set (reused) and a
   100 MB stream (used once). Compare LRU vs. SRRIP miss rates.
10. A 32-core CPU has a 32 MB NUCA LLC in 8 slices of 4 MB. Core 0
    accesses data whose home slice is on the far side of the die.
    Estimate the latency penalty vs. local access.
11. Design a stride prefetcher for `struct { float x,y,z,w; } pts[1024]`
    accessed as `pts[i].x` — what's the stride? How does the prefetcher
    learn it?
12. Intel CAT lets software partition LLC ways. A real-time thread and
    a batch thread share a core. How would you partition to protect the
    RT thread's working set?

## 25. Cache Miss Types and Their Costs

| Miss type | Cause | Frequency | Cost |
|---|---|---|---|
| Compulsory | First access to line | Once per line | Full miss latency |
| Capacity | Working set > cache size | Depends on workload | Full miss latency |
| Conflict | Address mapping collision | Depends on associativity | Full miss latency |
| Coherence | Another core invalidated | Depends on sharing | Coherence latency |

**Effective miss rate:** not all misses are equal — L1 misses that hit
L2 are cheaper (~14 cycles) than L3 misses that hit DRAM (~200 cycles).

**Example:** a workload with 5% L1 miss rate, 0.5% L2 miss rate:
- L1 misses: 5% × 14 cycles = 0.7 cycles avg penalty.
- L2 misses: 0.5% × 200 cycles = 1.0 cycles avg penalty.
- Total: ~1.7 cycles per instruction — significant on a 4-wide core
  targeting IPC 4.

## 26. Cache Line Size and Spatial Locality

Cache line size (typically 64B) balances:

- **Larger lines:** more spatial locality (fewer misses for sequential
  access), fewer tags, but more bandwidth wasted on unused data.
- **Smaller lines:** less bandwidth waste, but more misses for
  sequential access, more tags, more complex indexing.

**Example:** a pointer-chasing workload accesses 8B per node but pulls
64B lines — 87.5% of fetched data is unused. Sector caches (fetch 16B
sectors) or smaller lines help here.

## 27. Exercises (continued)

21. A 32KB 8-way L1D has 64 sets. Two addresses map to same set.
    LRU behavior? How does pseudo-LRU differ?
22. Victim cache of 8 entries catches 40% of L1 misses. L1 miss rate
    5%. Effective miss rate? CPI improvement?
23. A program accesses 1MB array with stride 4KB (page-sized). Each
    access hits different DRAM row → row-buffer miss. Effective
    bandwidth vs. sequential?
24. Design a prefetcher for linked-list traversal: `node = node->next`.
    Addresses unpredictable but allocated sequentially. What hints help?

## 25. Cache Miss Types and Their Costs

| Miss type | Cause | Frequency | Cost |
|---|---|---|---|
| Compulsory | First access to line | Once per line | Full miss latency |
| Capacity | Working set > cache size | Depends on workload | Full miss latency |
| Conflict | Address mapping collision | Depends on associativity | Full miss latency |
| Coherence | Another core invalidated | Depends on sharing | Coherence latency |

**Effective miss rate:** not all misses are equal — L1 misses that hit
L2 are cheaper (~14 cycles) than L3 misses that hit DRAM (~200 cycles).

**Example:** a workload with 5% L1 miss rate, 0.5% L2 miss rate:
- L1 misses: 5% × 14 cycles = 0.7 cycles avg penalty.
- L2 misses: 0.5% × 200 cycles = 1.0 cycles avg penalty.
- Total: ~1.7 cycles per instruction — significant on a 4-wide core
  targeting IPC 4.

## 26. Cache Line Size and Spatial Locality

Cache line size (typically 64B) balances:

- **Larger lines:** more spatial locality (fewer misses for sequential
  access), fewer tags, but more bandwidth wasted on unused data.
- **Smaller lines:** less bandwidth waste, but more misses for
  sequential access, more tags, more complex indexing.

**Example:** a pointer-chasing workload accesses 8B per node but pulls
64B lines — 87.5% of fetched data is unused. Sector caches (fetch 16B
sectors) or smaller lines help here.

## 27. Exercises (continued)

21. A 32KB 8-way L1D has 64 sets. Two addresses map to same set.
    LRU behavior? How does pseudo-LRU differ?
22. Victim cache of 8 entries catches 40% of L1 misses. L1 miss rate
    5%. Effective miss rate? CPI improvement?
23. A program accesses 1MB array with stride 4KB (page-sized). Each
    access hits different DRAM row → row-buffer miss. Effective
    bandwidth vs. sequential?
24. Design a prefetcher for linked-list traversal: `node = node->next`.
    Addresses unpredictable but allocated sequentially. What hints help?

## 10. Summary

- Memory hierarchy bridges processor-memory gap via locality.
- Cache organization: direct-mapped, set-associative, fully-associative.
- Replacement policies: LRU, FIFO, random, SRRIP, Hawkeye.
- Write policies: write-through vs. write-back.
- Multi-level caches: L1 (split I/D), L2 (private), L3 (shared).
- Miss types: compulsory, capacity, conflict.
- Miss reduction: prefetching, larger caches, MLP, non-temporal access.
- Coherence: MESI/MOESI, directory vs. snooping (details in 13-10).
