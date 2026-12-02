---
id: memstor-001
title: The Memory Hierarchy
domain: memory_and_storage
subdomain: memory_systems
abstract: An overview of the hierarchical organization of computer memory — registers, on-chip caches, main memory, and secondary storage — its economic and physical rationale, the locality principles that make it work, and how performance is measured and engineered across levels.
keywords: [memory hierarchy, cache, DRAM, SRAM, locality, latency, bandwidth, memory wall]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: ["Hennessy & Patterson, Computer Architecture: A Quantitative Approach", "Jacob, The Memory System: You Can't Avoid It, You Can't Ignore It", "Wulf & McKee 1995 locality study"]
evidence_class: widely_accepted_practice
related: ["memstor-002", "memstor-003", "memstor-004", "memstor-006"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/01_memory_hierarchy.md
document_type: document
last_reviewed: 2026-11-24
---

# The Memory Hierarchy

## 1. Introduction

The memory hierarchy is the defining structural feature of modern computer systems. No single memory technology can simultaneously provide the capacity, speed, cost, and persistence that a general-purpose computer demands, so systems are built from a pyramid of memory levels, each trading one attribute against another. At the top sit the registers and on-chip caches measured in bytes and nanoseconds; at the bottom sit disks and network storage measured in terabytes and milliseconds. The hierarchy exists because of a single empirical fact: programs exhibit locality — both temporal (recently used items are likely to be used again soon) and spatial (items near recently used items are likely to be used soon). Locality makes it possible to cache the working set of a program at every level, so that the average access cost approaches that of the fastest level while capacity approaches that of the slowest.

This treatise surveys the levels of the hierarchy, the physical and economic forces that shape them, the performance metrics used to analyze them, and the engineering techniques — caching, prefetching, non-temporal access hints, and memory-side cache management — used to keep the pyramid efficient. It complements the treatises on SRAM/DRAM devices, cache microarchitecture, virtual memory, and storage systems in this directory.

## 2. Why a Hierarchy?

### 2.1 The fundamental trade-offs

Memory technologies are characterized by at least four independent axes:

- **Speed** — access latency and bandwidth, typically spanning six orders of magnitude across the full hierarchy.
- **Cost per bit** — SRAM is roughly 50–100× more expensive per bit than DRAM, and DRAM is roughly 10–100× more expensive per bit than NAND flash, which in turn is far more expensive than magnetic or optical media.
- **Capacity density** — how many bits fit per unit area or volume. NAND flash achieves terabit-scale die densities through aggressive process scaling; DRAM is limited by the capacitor-based cell; SRAM requires six transistors per bit.
- **Volatility and endurance** — SRAM and DRAM lose their contents without power; flash retains data but wears out after a finite number of program/erase cycles; magnetic media are effectively non-volatile but slow to reposition.

No point in the design space offers all four desirable properties simultaneously, so systems place different technologies at different levels and move data between them on demand. The result is that the *effective* memory system presents a single large, mostly-fast, mostly-cheap abstraction to the programmer, at the cost of considerable internal complexity that is invisible until it is measured poorly.

### 2.2 The economic argument

The hierarchy is also an economic compromise. If all memory were as fast as SRAM, a machine with a few gigabytes of working memory would cost orders of magnitude more than current systems. If all memory were as cheap as HDD, programs would run at millisecond-scale latencies. By spending a small fraction of the system cost on a small amount of fast memory that captures most references, the hierarchy delivers near-SRAM average performance at near-DRAM cost. Empirical measurements of cache hit rates consistently show that the first-level cache must capture on the order of 90–99% of references, and that each subsequent level absorbs the misses of the level above with high but declining efficiency — a pattern known as the "rule of diminishing returns" in cache capacity.

## 3. Levels of the Hierarchy

### 3.1 Registers and register files

Processor registers are the fastest storage in the machine: single-cycle access, zero additional energy cost relative to the ALU pipeline, and directly addressable by instructions. A typical 64-bit processor exposes perhaps 16–32 architectural registers, backed by a larger register file in out-of-order cores. Because registers are so few, compiler register allocation and instruction selection are central to performance. Register renaming in dynamic schedulers effectively multiplies the architectural register count, letting the machine extract instruction-level parallelism without compiler assistance.

### 3.2 On-chip caches

Caches bridge the gap between registers (single-cycle) and main memory (tens to hundreds of cycles). Modern processors organize caches in a hierarchy of their own: L1 instruction and data caches (typically 32–64 KB each, 4-cycle latency), a unified or split L2 (512 KB–2 MB, ~12–20 cycles), and a shared last-level cache or "victim" cache (tens of MB, ~30–70 cycles). Each level is implemented in SRAM, and each is organized as an array of sets and ways with tag arrays, replacement policies (typically variants of pseudo-LRU or tree-based predictors), and write policies (write-back for most levels). Inclusive versus exclusive hierarchy designs trade capacity for hit-rate predictability; Intel and AMD implementations differ in their inclusivity choices and in how they partition LLC capacity among cores.

### 3.3 Main memory (DRAM)

Main memory is implemented in DRAM, typically DDR4 or DDR5 in contemporary servers and DDR5/LPDDR5x in mobile parts. A modern DDR5 DIMM might run at 4800–6400 MT/s per pin with 64-bit-wide channels; multi-channel configurations aggregate bandwidth to tens of GB/s. Latency, however, remains the dominant constraint: a DRAM access costs roughly 60–100 nanoseconds (hundreds of CPU cycles) even with DDR5's burst-oriented protocol. This latency gap between L1 and DRAM — historically growing over decades — is the "memory wall" that motivated cache-centric architectures, non-uniform memory access (NUMA) designs, and the HBM stack of high-bandwidth memory attached to GPUs and accelerators.

### 3.4 Secondary storage and beyond

Below DRAM lies the storage subsystem: SSDs (NAND flash behind a controller), hard disk drives (magnetic platters behind a seek-and-rotate mechanism), and increasingly, networked storage accessed over NVMe-oF, iSCSI, or parallel filesystems. A page fault into a cold page cache can cost microseconds (SSD) to milliseconds (HDD or network). At the far end, archival tiers use tape, optical media, or object storage with retrieval latencies measured in seconds to minutes. The operating system's page cache and filesystem layers exist precisely to hide most of these latencies from applications.

## 4. Locality: The Principle That Makes It Work

### 4.1 Temporal and spatial locality

Temporal locality means that an address referenced now will likely be referenced again soon; spatial locality means that addresses near a recently referenced address will likely be referenced soon. Both arise from the structure of programs: loops reuse their variables and iterate over contiguous data; functions call nearby code; data structures pack related fields adjacently. Measured cache miss rates are dominated by programs with irregular access patterns — pointer chasing, hash table probes, graph traversal — which is why data structure layout and algorithmic blocking matter so much in performance engineering.

### 4.2 Working sets and capacity misses

The working set of a program is the set of pages or cache lines it actively uses. If the working set fits in a cache level, misses are mostly compulsory (first-touch) misses; if it exceeds capacity, the system suffers capacity misses and thrashing. Conflict misses arise when different addresses map to the same cache set — mitigated by associativity, skewed or hashed indexing, and virtual-to-physical address randomization. The classic distinction between cold, capacity, and conflict misses (Jain's taxonomy) remains the standard framework for diagnosing cache behavior.

### 4.3 Quantifying locality

Locality can be measured with miss-rate curves as a function of cache size ("cache size vs. miss rate" or C/P curves), by reuse-distance histograms (which show how many distinct lines are touched between two accesses to the same line), and by stack-distance analysis. Compiler techniques exploit locality through loop tiling/blocking (improving temporal reuse of data across loop iterations), structure-of-arrays versus array-of-structures layout choices, prefetch hints, and non-temporal stores that bypass cache for streaming data. Hardware techniques include stride and stream prefetchers, next-line prefetchers, and prefetcher training sets, which are critical on workloads with predictable access streams.

## 5. Performance Metrics

### 5.1 Latency, bandwidth, and throughput

Cache and memory performance is measured along several axes. Latency is the time from request to data return — L1 hit ~4 cycles, L2 hit ~14, LLC hit ~40–70, DRAM ~200–300, NVMe ~10 µs, HDD ~5–10 ms. Bandwidth is bytes per unit time, relevant for streaming workloads — a modern CPU might sustain 50–100 GB/s from DRAM while an L1 cache line fill sustains far more per-access bandwidth. Throughput in operations per second depends on outstanding-miss parallelism: modern cores sustain tens of simultaneous cache misses, so bandwidth-bound workloads care about memory-level parallelism (MLP) more than single-access latency.

### 5.2 Miss rates and CPI impact

The average memory stall cycles per instruction (AMAT-style analysis) decomposes CPU time into hit rates weighted by level latencies. A 1% L1 miss rate at ~200-cycle DRAM latency adds roughly 2 cycles per instruction — comparable to the entire out-of-order execution budget of a modern core. This arithmetic explains why cache hit-rate improvements of even fractions of a percent translate into measurable application-level speedups, and why speculative prefetching to hide DRAM latency is essential.

## 6. Engineering the Hierarchy

### 6.1 Cache hierarchy design

Modern cache hierarchies balance capacity, latency, and complexity. Split L1 instruction/data caches avoid port conflicts; a unified L2 reduces miss handling latency; shared LLCs partition capacity dynamically across cores, often with way-partitioning schemes (e.g., Intel CAT) to mitigate interference. Victim caches hold recently evicted lines to catch conflict misses cheaply. Inclusive hierarchies duplicate LLC lines in L2 for fast snoop-based coherence but waste capacity; exclusive hierarchies maximize effective capacity at the cost of more complex coherence tracking. AMD's "victim L2" and Intel's non-inclusive LLC illustrate the ongoing trade-off space.

### 6.2 Memory-side technologies

High-bandwidth memory (HBM) stacks DRAM dies vertically with through-silicon vias, delivering 1–3 TB/s per stack at higher cost per bit — dominant in GPUs and AI accelerators. LPDDR variants trade bandwidth for power in mobile. CXL (Compute Expressor Link) extends the cache-coherent fabric to attach DRAM and persistent memory devices over PCIe-like links, making memory capacity a composable resource in servers. Near-memory and processing-in-memory architectures move computation into the DRAM package to attack the bandwidth wall for data-intensive workloads.

### 6.3 Prefetching and bypassing

Hardware prefetchers — stride, stream, and correlated-miss (SMS) designs — are responsible for a large fraction of DRAM traffic reduction on streaming workloads but can pollute caches and waste bandwidth on irregular patterns; many modern cores allow software to disable or tune them. Software-side, non-temporal loads/stores (MOVNT, cache-bypass hints) keep streaming data out of cache; huge pages reduce TLB pressure; cache partitioning via Intel CAT or AMD QoS extensions isolates latency-critical threads. Operating systems contribute transparent huge pages, NUMA-aware page placement, and page-cache policies that determine what fraction of secondary-storage traffic ever reaches DRAM.

## 7. Interactions with the Rest of the System

The memory hierarchy does not operate in isolation. Virtual memory sits between the caches and the application, translating addresses and enforcing protection; coherence protocols (MESI, MOESI variants, directory-based schemes) keep multi-core caches consistent; IOMMUs and device drivers manage DMA into the same address space; and the OS page cache makes secondary storage appear as a fast, if volatile, extension of DRAM. Each layer assumes locality to do its job, so the whole stack inherits and amplifies the locality properties of the workload — for better or worse.

## 8. Worked Example: Accounting for One Cache Miss

It is instructive to walk through the arithmetic that makes the hierarchy matter, because the numbers are more dramatic than intuition suggests. Consider a modern out-of-order core running at 3 GHz (a ~0.33 ns cycle) executing a pointer-chasing loop. The loop body is perhaps 10 instructions. Suppose the data structure being chased exceeds L2 but fits in LLC, and the LLC hit latency is ~50 ns. A naive estimate would be that each iteration costs its 10 cycles of issue plus one LLC hit of ~150 cycles — about 160 cycles per iteration, or ~16 cycles per instruction, dominated entirely by memory.

Now suppose a hardware prefetcher cannot help (pointer chasing is the canonical irregular pattern), but the programmer restructures the data into a contiguous array. The same traversal now streams through DRAM at, say, 25 GB/s per core. Each 64-byte cache line holds 8 pointers (8-byte each), so one line covers 8 iterations. At 3 GHz and, say, 16 bytes/cycle of useful load bandwidth from L1, the load port itself is not the bottleneck; the bottleneck becomes DRAM bandwidth: 25 GB/s ÷ 64 B/line = ~390 M lines/s = ~0.13 lines per cycle. Eight iterations per line means ~0.016 lines per iteration — well under the sustainable rate — so the loop becomes compute-bound again at roughly its issue-limited CPI. The identical algorithm, with identical instruction count, changes performance by an order of magnitude purely because its *access pattern* changed its position in the hierarchy. This is the single most important practical lesson of memory-system engineering: optimize the pattern, not the instruction count.

The same arithmetic applies one level down. A program whose working set is 40 MB on a machine with a 32 MB LLC will thrash at the LLC/DRAM boundary: every pass evicts lines the next pass needs, producing near-100% LLC miss rates and effective bandwidth equal to raw DRAM latency-bound streaming rather than cached reuse. Shrinking the working set below the LLC capacity — or partitioning it so each phase touches a smaller resident subset — converts those misses into hits and can yield multiples of throughput. This is precisely why blocking/tiling exists in numerical kernels: a matrix multiply that streams three N×N matrices naively touches O(N²) data per O(N³) of work only when blocked so that tiles fit in cache; unblocked, it touches O(N) data per O(N²) of work at every level of the pyramid.

## 9. The Hierarchy in Practice: Linux and Commodity Hardware

Linux exposes most of the hierarchy's knobs to userspace and system administrators, which makes it a useful concrete lens.

**Transparent Huge Pages (THP).** By default, Linux maps anonymous memory with 4 KB pages, so a 1 GB working set requires 262,144 TLB entries worth of translation — far more than the ~1,500–4,000-entry STLB of a modern x86 core. THP collapses contiguous 2 MB regions into single mappings, cutting TLB pressure by 512×. The trade-off is latency spikes during khugepaged compaction and memory fragmentation; production databases often run `madvise` mode so only explicitly opted-in regions (via `madvise(MADV_HUGEPAGE)`) get huge pages. Applications like Redis, MongoDB WiredTiger, and PostgreSQL (with `huge_pages=try`) use this to keep large in-memory structures TLB-resident.

**NUMA placement.** On dual-socket servers, each socket has its own memory controller and local DRAM. A thread running on socket 0 that touches socket 1's memory pays roughly 1.5–2× the local access latency and consumes inter-socket bandwidth shared by all traffic. Linux exposes NUMA topology through `/sys/devices/system/node/`, lets processes pin to nodes with `sched_setaffinity`, and provides `mbind`/`set_mempolicy` for page placement. `numactl --interleave=all` spreads allocations across nodes — good for bandwidth-hungry streaming, bad for latency-sensitive pointer chasing where remote-first-touch would be worse.

**The page cache as a hierarchy level.** Linux treats free DRAM as a cache for files and block devices: every read populates page cache pages, so a "cold" reread of a recently accessed file is served from DRAM at memory speed, not storage speed. `vm.dirty_ratio`/`dirty_background_ratio` control how much dirty data accumulates before writeback throttles writers; `vmtouch` can lock pages into RAM (`mlock`) for latency-critical data; `posix_fadvise(POSIX_FADV_DONTNEED)` evicts them. The page cache is effectively an OS-managed, capacity-managed middle tier between application buffers and secondary storage.

**Performance counters.** The hierarchy is measurable through hardware performance counters (Intel `perf`, AMD IBS, ARM SPE): `LLC-load-misses`, `dTLB-load-misses`, `offcore_response` events that attribute DRAM vs. LLC demand. `perf stat` and `perf record --call-graph dwarf` are the standard workflow for turning "the program is slow" into "the program is LLC-miss-bound at 87% of stall cycles in `hash_probe`".

## 10. Exercises

1. **Miss-rate curve estimation.** Write a program that fills an array of size S bytes and rereads it K times, sweeping S from 64 KB to 1 GB. Using `perf stat -e cycles,instructions,LLC-load-misses,dTLB-load-misses`, plot misses versus S and identify the LLC and TLB knee points. Explain why the TLB knee appears at a smaller size than the LLC knee.

2. **Layout sensitivity.** Implement a struct-of-arrays vs. array-of-structs version of a loop that sums one field across a large array. Measure with `perf stat` on a machine with known cache sizes. Predict which layout wins for (a) summing one field, (b) summing all fields, (c) random field access. Verify experimentally.

3. **THP effect.** Allocate 2 GB, touch it sequentially, and measure instructions-per-cycle with THP disabled vs. enabled (`echo never > /sys/kernel/mm/transparent_hugepage/enabled` in a VM you control, or use `madvise`). Report the TLB-miss delta.

4. **Prefetcher interference.** Run a stride-1 streaming loop interleaved with a pointer-chasing loop on the same core. Use the prefetcher-disable MSR (documented in your CPU's manual) or a workload that naturally thrashes the prefetcher training set. Quantify the slowdown of the streaming loop.

5. **Capacity-miss demonstration.** Run the same working set through L2-sized, L2+ε, and LLC-sized buffers. Show that performance degrades sharply at each capacity boundary and that the degradation is multiplicative, not additive.

## 11. Conclusion

The memory hierarchy is a compromise between physics and economics, held together by the empirical regularity of program locality. Understanding it — its levels, its metrics, its failure modes (thrashing, aliasing, prefetch pollution, TLB misses), and its control knobs (huge pages, NUMA placement, cache hints, prefetch control) — is prerequisite knowledge for performance engineering, systems programming, and hardware design. The treatises that follow examine each level in depth: the devices (SRAM/DRAM/persistent memory), the cache architecture, virtual memory and address translation, and the storage technologies and systems that form the bottom of the pyramid.
