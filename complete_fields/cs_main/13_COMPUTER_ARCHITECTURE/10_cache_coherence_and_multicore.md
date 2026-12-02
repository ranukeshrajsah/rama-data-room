---
id: "13-10"
title: "Cache Coherence and Multicore Systems: MESI, MOESI, and Directory Protocols"
domain: "Computer Architecture"
subdomain: "Memory System"
abstract: "A detailed treatment of cache coherence in multicore systems: the coherence problem, MESI and MOESI protocols, directory-based vs. snooping coherence, memory consistency models (sequential consistency, TSO, weak ordering), false sharing, and the interaction between coherence and out-of-order execution."
keywords: ["cache coherence", "MESI", "MOESI", "directory", "snooping", "memory consistency", "TSO", "false sharing", "multicore"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.8"
sources:
  - "Hennessy & Patterson, Computer Architecture: A Quantitative Approach"
  - "Sorin, Hill, Wood, 'A Primer on Memory Consistency and Cache Coherence'"
  - "Lamport, 'How to Make a Multiprocessor That Correctly Executes Multiprocess Programs'"
evidence_class: "widely_accepted_practice"
related: ["13-09", "13-11", "13-13"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/10_cache_coherence_and_multicore.md
document_type: document
last_reviewed: 2026-12-01
---

# Cache Coherence and Multicore Systems





## 1. The Coherence Problem

In a multicore system, each core has its own private caches. When multiple
caches hold copies of the same memory line, writes by one core must be
visible to others. Without coherence, cores could read stale data —
a correctness violation.

**Cache coherence** ensures that all cores observe a consistent view of
memory: if core A writes to a location, subsequent reads by core B (after
appropriate synchronization) must see the new value.

## 2. Coherence Requirements

A coherent system must satisfy:

- **Write propagation**: a write becomes visible to all other cores.
- **Write serialization**: all cores agree on the order of writes to the
  same location.
- **Read consistency**: a read returns the most recent write (in the
  coherence order) that the reader can observe.

## 3. MESI Protocol

The **MESI** protocol is the most common cache coherence protocol. Each cache
line is in one of four states:

- **Modified (M)**: the line is dirty (modified since last write to memory);
  this cache is the only one with a valid copy.
- **Exclusive (E)**: the line is clean; this cache is the only one with a
  valid copy.
- **Shared (S)**: the line is clean; other caches may also have valid copies.
- **Invalid (I)**: the line is not valid.

State transitions:

| Event | Action |
|---|---|
| Read miss | Fetch line; if other caches have it, enter S; if no other cache has it, enter E. |
| Write miss | Fetch line; invalidate other copies; enter M. |
| Write hit (S/E) | If E, transition to M; if S, invalidate others, transition to M. |
| Read hit | No state change (E/S stay; M stays). |
| Other core writes | Snooped write invalidates M/E → I, or S → I. |

MESI requires a mechanism to detect when other caches have a line:

- **Snooping**: broadcast all requests on a shared bus/interconnect; all
  caches snoop and respond if they have the line. Simple but doesn't scale
  beyond ~8-16 cores due to broadcast bandwidth.
- **Directory**: a centralized structure tracks which caches have each line.
  Scales better for large core counts but adds latency and directory storage.

## 4. MOESI and Extensions

**MOESI** adds an **Owned (O)** state: the line is dirty but other caches
may have valid (shared) copies. Owned means "I have the most recent data,
but others can read it." Reduces write-backs to memory when dirty data is
shared. Used in some AMD and research designs.

Other variants:

- **MESIF**: adds Forward (F) state to designate one sharer to respond to
  requests, reducing response latency.
- **Dragon**: earlier protocol with Shared/Exclusive/Modified states.

## 5. Memory Consistency Models

Cache coherence ensures a consistent view, but doesn't fully specify the
order in which cores observe operations. **Memory consistency models**
define what orderings are guaranteed:

### Sequential Consistency (SC)

The strongest model: all operations appear to execute in a single global
order consistent with program order. Simple to reason about but expensive
to implement (requires strict ordering, stalls on every store).

### Total Store Order (TSO)

Used by x86-64. Stores are buffered (can complete out of order); loads can
be reordered with earlier stores to different addresses. Requires memory
fence for full ordering. Balances performance and simplicity.

### Weak Ordering / Release-acquire

ARM and RISC-V use weaker models: operations can be reordered unless
explicitly fenced. More performant but requires careful programming
(mutexes, atomics, fences).

### C++ memory model

The C++ standard defines memory ordering abstractions (relaxed, acquire,
release, seq_cst) that map to hardware models. Compilers and hardware must
preserve these orderings.

## 6. False Sharing

**False sharing** occurs when two cores write to different variables that
happen to reside in the same cache line. Each write invalidates the line
for the other core, causing unnecessary coherence traffic and performance
degradation.

Example:

```c
struct Shared {
    int a;  // core 0 writes
    int b;  // core 1 writes (same cache line as a)
};
```

If `a` and `b` are in the same 64-byte cache line, core 0's writes to `a`
invalid `b` for core 1 and vice versa — ping-ponging the line. Solution:
pad to separate cache lines.

## 7. Coherence and Out-of-Order Execution

OOO processors complicate coherence:

- Stores may execute speculatively and commit out of order; coherence must
  handle stores that are in-flight.
- Loads may speculatively read stale data; must be replayed if a coherence
  violation is detected.
- The reorder buffer (ROB) ensures architectural state commits in program
  order, but coherence traffic happens at the memory system level.

Modern coherence protocols integrate with the OOO pipeline: stores are
broadcast when they commit (not when they execute), loads snoop for
invalidation, and the memory disambiguation logic handles store-to-load
forwarding and coherence violations.

## 8. Coherence Traffic and Scalability

Coherence traffic (snoops, invalidations, write-backs) consumes bandwidth
and can bottleneck large core counts:

- **Snooping** doesn't scale beyond ~16 cores due to broadcast cost.
- **Directory protocols** scale to hundreds of cores but add latency.
- **Hybrid protocols** combine snooping (within a die/cluster) and
  directory (across dies/nodes).
- **Non-uniform cache access (NUMA)**: memory access latency varies by
  physical location; large systems use NUMA-aware scheduling.

## 10. Worked Example: MESI on Two Cores

Two cores share a cache line X (initially in both, state=Shared):

```
Core0: read X        -> hit, stays Shared
Core0: write X       -> Shared->Modified (invalidate Core1's copy)
Core1: read X        -> miss! fetches from Core0 (Modified->Shared)
Core0: write X again -> Shared->Modified, invalidate Core1 again
Core1: read X        -> miss again, fetch, ->Shared
```

Each write-read pair between cores costs a ** coherence transaction**
(~50–200 cycles on a shared bus/interconnect). If a loop alternates
writes between cores on the same line, performance collapses — the
classic **false sharing** problem.

**Fix:** pad the shared variable to a full cache line (64 B) so each
core writes a different line — MESI never engages.

## 11. MESI State Machine Detail

```
        read hit          read miss (other has M)     write hit
Modified --+-------------> Shared -------------------> Modified
   ^          (downgrade)     ^                        ^
   |                           | write hit              | write hit
   |                           |                        |
Exclusive -------------------> Modified                |
   ^                           |                        |
   | read miss (no sharer)     | read miss (other has E/S/M)
   |                           v                        |
   +---- Shared --------------> Exclusive/M<-------------+
        (invalidate self on write)
```

**State meanings:**

- **M (Modified):** dirty, only copy — must write back on eviction.
- **E (Exclusive):** clean, only copy — can upgrade to M silently.
- **S (Shared):** clean, other copies exist — reads hit freely.
- **I (Invalid):** no valid data — must fetch.

Transitions are triggered by local hits/misses and by **snooped
requests** from other cores (the coherence protocol messages).

## 12. Directory vs. Snooping — Scalability

**Snooping** (bus-based): every coherence request broadcasts to all
cores; each checks its tags. Simple, low latency for ≤~8–16 cores, but
broadcast bandwidth doesn't scale — every miss generates N-1 snoop
lookups.

**Directory-based:** a directory (often in the L3 or a separate
structure) tracks which cores hold each line. Requests go only to
relevant sharers — scales to hundreds of cores (server sockets, GPUs).
Cost: directory storage (~1 bit per line per core) and indirection
latency.

Modern server CPUs (e.g., Intel Xeon, AMD EPYC — real families) use a
hybrid: snooping within a socket/die, directory across sockets. GPU
coherence (NVIDIA NVLink, AMD Infinity Fabric) uses directory or
snoop-filter hybrids.

## 13. False Sharing and Its Detection

False sharing occurs when two cores write to *different variables in the
same cache line*. The line ping-pongs M→S→M→S, each transition costing
a coherence transaction. Detecting it:

- **Performance counters:** `L1D.ALL_ALIAS` / `offcore_response`
  events spiking on writes.
- **Tools:** Intel VTune, `perf c2c` (Linux) reports contention
  cycles per cache line — can pinpoint the exact struct offset.
- **Fix:** align each per-core variable to 64 B (`alignas(64)` in C++),
  or use per-core arrays indexed by core ID with padding.

**Example (illustrative):** `struct { int counter[64]; }` shared across
64 threads → every increment hits the same line → catastrophic. Fix:
`struct alignas(64) PaddedCounter { int v; char pad[60]; };` array of
64 → each thread owns a line.

## 14. Coherence vs. Consistency — A Crucial Distinction

- **Coherence** (this treatise): ensures all cores see a consistent
  *single* value for each location — order of writes to the *same*
  address is defined.
- **Consistency** (memory model): defines what order *different*
  addresses' operations appear in. x86 TSO, ARM weak, RISC-V RVWMO —
  covered in 13-13/17. A system can be coherent but weakly consistent
  (ARM allows store buffering reordering); it cannot be consistent
  without being coherent.

## 15. Exercises

1. Trace MESI for: Core0 reads line, Core1 reads line, Core0 writes,
   Core1 writes, Core0 reads. Count coherence transactions.
2. A 32-core system uses snooping. Each miss broadcasts to 31 cores.
   Estimate the snoop bandwidth at 10 M misses/s. Why does this force
   directory protocols beyond ~16 cores?
3. Write C++ code with intentional false sharing (two threads,
   adjacent ints), then fix it with padding. Estimate the speedup on
   a write-heavy loop.
4. Explain why GPU L2 caches often use *set-partitioning* or *way-
   partitioning* for coherence — what problem does it solve vs. a
   fully shared L2?

## 16. Coherence Traffic Quantification

Every coherence transaction has a cost in bandwidth and latency:

- **Snoop request:** broadcast to all cores — N-1 tag lookups.
- **Data response:** fetch the line from the owner (if M/E) or memory.
- **Invalidation:** write-back or discard.

**Example:** a 16-core system, each core does 1M writes/s to shared
lines. Each write generates ~16 snoop lookups + potential data
transfer. At 100 ns per transaction → 16 × 1M × 100ns = 1.6 seconds
of aggregate coherence time per second — the system saturates.

This is why **false sharing** is catastrophic: it's not just latency,
it's bandwidth consumption that scales with core count.

## 17. Directory Protocol Details

A directory-based protocol (e.g., MESIF, MOESI, or custom) tracks per-
line sharer lists:

```
Directory entry for line X:
  state: M/E/S/I
  sharers: bitmask of cores holding the line (e.g., 0b1010 = cores 1,3)
```

**Request flow:**
1. Core0 requests line X → directory lookup.
2. If sharers = {1,3}, send invalidations only to cores 1,3 (not all).
3. If owner is core3 (M state), fetch data from core3, not memory.
4. Update directory: state, sharers.

**Advantage:** unicast invalidations scale to hundreds of cores.
**Cost:** directory storage (~1–2 bits per line per core) and indirection
latency (directory lookup before request).

## 18. Coherence in Heterogeneous Systems

big.LITTLE and CPU+GPU systems complicate coherence:

- **ARM big.LITTLE:** LITTLE cores may not snoop the same way as big
  cores — some implementations use a "cluster-level" coherence where
  the big cluster's L2 acts as a coherence point for LITTLE cores.
- **CPU+GPU:** NVIDIA NVLink and AMD Infinity Fabric provide coherent
  GPU memory — the GPU's L2 participates in the system coherence domain.
  But GPU caches are often write-back with different granularity, and
  the coherence protocol must handle GPU-specific patterns (wavefront-
  wide accesses, texture caches).

The trend is toward **coherent everything**: CXL memory, GPU memory,
SmartNIC memory — all participating in a unified coherence domain,
managed by increasingly complex directory hierarchies.

## 19. Memory Fences and Ordering

Coherence ensures a single value per location, but not the *order* of
operations across locations. **Memory fences** (barriers) enforce
ordering:

- **x86:** `mfence`, `lfence`, `sfence` — mostly implicit (TSO is
  strong), explicit fences rare.
- **ARM:** `dmb` (data memory barrier), `dsb` (data synchronization
  barrier), `isb` (instruction barrier) — needed for weak ordering.
- **RISC-V:** `fence` instruction with predecessor/successor sets.

**Use case:** a producer writes data, then sets a flag; a consumer
reads the flag, then reads data. Without a fence, the consumer might
see the flag set but stale data. The fence ensures ordering:

```c
// Producer
data = value;
__sync_synchronize();  // fence: all prior writes visible before next
flag = 1;

// Consumer
if (flag) {
  __sync_synchronize();  // fence: all prior reads complete before next
  use(data);
}
```

## 20. Exercises (continued)

5. A directory protocol has a 1 MB directory for 64 cores. Each entry
   tracks 64 lines (64 B each) → 16K lines. Directory overhead per
   line? Is this feasible?
6. A false-sharing bug: two threads increment adjacent `int` counters.
   Each increment is a read-modify-write → coherence transaction. At
   100M increments/s, estimate the coherence bandwidth consumed.
7. Compare snooping vs. directory for a 32-core system: snooping
   broadcasts every request (31 lookups), directory unicasts to
   sharers (avg 4). Which scales better? At what core count does
   directory win?
8. Write a memory-fence-free producer-consumer using C++11 atomics
   with `memory_order_release`/`acquire`. Why does this work without
   explicit fences?

## 23. Coherence Protocol Variants

Beyond MESI, several protocols trade complexity for efficiency:

- **MOESI:** adds an "Owned" state — a dirty line can be shared without
  writing back to memory. Reduces memory traffic when sharers exist.
- **MESIF:** adds a "Forward" state — one sharer designated to answer
  requests, reducing snoop responses. Used in some Intel designs.
- **Dragon:** fully symmetric, all caches equal — elegant but complex.
- **Token coherence:** passes a token granting permission — directory-
  free, but token latency grows with system size.

**GPU coherence:** NVIDIA's NVLink-C2C and AMD's Infinity Fabric
coherence extend these protocols across chip boundaries — a GPU can
cache CPU memory coherently. The protocols must handle GPU-specific
patterns: massive thread counts issuing coherence requests, texture/
L2 cache hierarchies with different line sizes, and write patterns that
are bursty and wide.

## 24. Coherence Traffic Optimization

**Snoop filtering:** a filter (often in L3 or a dedicated structure)
records which lines each core might hold — snoops only go to cores
that might have the line. Reduces broadcast traffic by ~10× on large
systems.

**Coalesced invalidations:** when a write invalidates a line in N cores,
the coherence controller batches the invalidation messages — one
broadcast instead of N unicasts.

**Critical-word-first:** when a sharer must supply a line, it sends the
requested word (the "critical word") first, then the rest of the line —
the requester can start using data before the full line arrives.
This is standard in modern coherence protocols.

## 25. False Sharing: Detection and Mitigation in Practice

**Detection tools:**
- `perf c2c` (Linux): reports contention cycles per cache line,
  identifies the exact struct/offset causing false sharing.
- Intel VTune: "False Sharing" analysis in the threading profiler.
- Hardware counters: `L1D_ALL_ALIAS`, `OFFCORE_RESPONSE` events.

**Mitigation patterns:**

```cpp
// Bad: adjacent counters share a line
struct Shared { int a, b; };  // a and b in same 64B line?

// Good: pad each counter to a full line
struct alignas(64) Padded { int v; char pad[60]; };
Padded counters[64];  // each thread writes its own line
```

**Language support:** C++17 `std::hardware_destructive_interference_size`
and `alignas(std::hardware_destructive_interference_size)` provide
portable padding.

## 26. Exercises (continued)

13. Compare MESI vs. MOESI for a workload where 3 cores share a dirty
    line and one writes repeatedly. Which generates less memory traffic?
14. A 64-core system uses snooping. Estimate the snoop bandwidth at
    10M coherence transactions/s. Why is a snoop filter needed?
15. Write C++ code that demonstrates false sharing, measure with
    `perf c2c`, then fix with padding. Report the speedup.
16. Explain why GPU L2 caches use way-partitioning or set-partitioning
    for coherence — what problem does it solve vs. a fully shared L2?

## 27. Coherence Protocol Implementation Details

**Snooping implementation:**
- Every coherence request broadcasts on a shared bus/interconnect.
- Each core's cache controller snoops the request, checks tags.
- If line present, responds with data or acknowledgment.

**Directory implementation:**
- Central directory tracks sharer list per line.
- Requests unicast to relevant sharers only.
- Directory lookup adds latency but reduces broadcast traffic.

**Hybrid:** snoop within die/socket, directory across sockets —
common in modern server CPUs.

## 28. Coherence and Memory Ordering

Coherence ensures a single value per location, but not the *order* of
operations across locations. Memory ordering (memory model) defines
what order different addresses' operations appear in:

- **x86 TSO:** strong ordering — stores appear in order, loads can
  reorder with older stores (store buffer).
- **ARM weak:** most reorderings allowed — needs explicit barriers.
- **RISC-V RVWMO:** weakest — most reorderings, non-multi-copy-atomic.

**Memory fences** enforce ordering:

```c
// Producer
data = value;
__sync_synchronize();  // fence: prior writes visible before next
flag = 1;

// Consumer
if (flag) {
  __sync_synchronize();  // fence: prior reads complete before next
  use(data);
}
```

## 29. Exercises (continued)

17. A directory protocol has 1MB directory for 64 cores. Each entry
    tracks 64 lines. Directory overhead per line? Feasible?
18. False-sharing bug: two threads increment adjacent `int` counters.
    Each increment is RMW → coherence transaction. At 100M increments/s,
    estimate coherence bandwidth.
19. Compare snooping vs. directory for 32-core system: snooping
    broadcasts every request (31 lookups), directory unicasts to
    sharers (avg 4). Which scales better?
20. Write a memory-fence-free producer-consumer using C++11 atomics
    with `memory_order_release`/`acquire`. Why does this work?

## 27. Coherence Protocol Implementation Details

**Snooping implementation:**
- Every coherence request broadcasts on a shared bus/interconnect.
- Each core's cache controller snoops the request, checks tags.
- If line present, responds with data or acknowledgment.

**Directory implementation:**
- Central directory tracks sharer list per line.
- Requests unicast to relevant sharers only.
- Directory lookup adds latency but reduces broadcast traffic.

**Hybrid:** snoop within die/socket, directory across sockets —
common in modern server CPUs.

## 28. Coherence and Memory Ordering

Coherence ensures a single value per location, but not the *order* of
operations across locations. Memory ordering (memory model) defines
what order different addresses' operations appear in:

- **x86 TSO:** strong ordering — stores appear in order, loads can
  reorder with older stores (store buffer).
- **ARM weak:** most reorderings allowed — needs explicit barriers.
- **RISC-V RVWMO:** weakest — most reorderings, non-multi-copy-atomic.

**Memory fences** enforce ordering:

```c
// Producer
data = value;
__sync_synchronize();  // fence: prior writes visible before next
flag = 1;

// Consumer
if (flag) {
  __sync_synchronize();  // fence: prior reads complete before next
  use(data);
}
```

## 29. Exercises (continued)

17. A directory protocol has 1MB directory for 64 cores. Each entry
    tracks 64 lines. Directory overhead per line? Feasible?
18. False-sharing bug: two threads increment adjacent `int` counters.
    Each increment is RMW → coherence transaction. At 100M increments/s,
    estimate coherence bandwidth.
19. Compare snooping vs. directory for 32-core system: snooping
    broadcasts every request (31 lookups), directory unicasts to
    sharers (avg 4). Which scales better?
20. Write a memory-fence-free producer-consumer using C++11 atomics
    with `memory_order_release`/`acquire`. Why does this work?

## 9. Summary

- Cache coherence ensures consistent memory view across cores.
- MESI: 4-state protocol (Modified, Exclusive, Shared, Invalid).
- MOESI: adds Owned state for dirty shared lines.
- Snooping: broadcast-based, simple, limited scale.
- Directory: centralized tracking, scalable, more complex.
- Memory consistency: SC (strongest) to weak ordering (fastest, needs fences).
- False sharing: same-cache-line writes cause unnecessary invalidations.
- OOO execution complicates coherence; stores broadcast at commit, loads
  snoop and replay on violation.
- Coherence traffic is a scalability bottleneck; NUMA-aware designs help.
