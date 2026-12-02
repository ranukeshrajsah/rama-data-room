---
id: comp-garbage-collection
title: "Garbage Collection: Algorithms, Implementations, and Trade-offs"
domain: compilers_and_interpreters
subdomain: runtime
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Treatise on garbage collection algorithms: reference counting, mark-sweep, mark-compact, copying, generational, and concurrent GC. Discusses write barriers, remembered sets, and the performance/latency trade-offs of different collection strategies. Surveys HotSpot, .NET CLR, Go, and V8 GC implementations."
keywords: [garbage-collection, mark-sweep, copying, generational, reference-counting, write-barrier, hotspot, go]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Jones, Hosking, Moss — The Garbage Collection Handbook"
  - "HotSpot GC documentation"
  - "Go garbage collector documentation"
evidence_class: experimentally_demonstrated
related: [pl-memory-models, comp-interpreters-vms, comp-jit-compilation]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/12_garbage_collection.md
document_type: document
last_reviewed: 2026-11-25
---

# Garbage Collection: Algorithms, Implementations, and Trade-offs

## 1. What is garbage collection?

**Garbage collection (GC)** automatically reclaims memory occupied by objects that are no longer reachable. The GC identifies live objects (reachable from roots) and reclaims unreachable ones.

## 2. Roots and reachability

**Roots** are objects that are always reachable:

- **Stack**: local variables, return addresses.
- **Registers**: CPU registers.
- **Globals**: static variables.
- **Handles**: JNI handles, pinned objects.

**Reachability**: an object is live if it's reachable from a root via references.

## 3. Reference counting

**Reference counting** maintains a count of references to each object:

- **Increment**: when a reference is created.
- **Decrement**: when a reference is destroyed.
- **Free**: when count reaches zero.

**Pros**: immediate reclamation, deterministic, simple.
**Cons**: cannot handle cycles (need cycle detection), overhead on every assignment.

**Used in**: Python, Swift, Objective-C.

## 4. Tracing garbage collection

**Tracing GC** periodically traverses object graphs from roots to find reachable objects.

### Mark-sweep

- **Mark**: traverse from roots, mark reachable objects.
- **Sweep**: free unmarked objects.

**Pros**: simple, handles cycles.
**Cons**: fragmentation, stop-the-world pauses.

### Mark-compact

- **Mark**: mark reachable objects.
- **Compact**: move live objects to eliminate fragmentation.

**Pros**: reduces fragmentation.
**Cons**: expensive, stop-the-world pauses.

### Copying

- **Copy**: copy live objects to new space (semispace).
- **Swap**: swap semispaces.

**Pros**: fast, no fragmentation.
**Cons**: requires 2x memory, copying overhead.

### Generational

- **Young generation**: new objects, collected frequently.
- **Old generation**: long-lived objects, collected rarely.

**Pros**: efficient, most objects die young.
**Cons**: write barriers needed, remembered sets.

**Used in**: HotSpot (G1, ZGC, Shenandoah), .NET CLR, Go.

## 5. Concurrent and incremental GC

**Concurrent GC** performs collection on separate threads, reducing pause times:

- **Concurrent marking**: mark phase runs concurrently with application.
- **Incremental marking**: interleave marking with application.
- **Concurrent sweeping**: sweep phase runs concurrently.

**Examples**: G1 (HotSpot), ZGC (HotSpot), .NET CLR, V8.

## 6. Write barriers and remembered sets

**Write barriers** track writes to old-generation objects that point to young-generation objects. **Remembered sets** record these writes for generational GC.

## 7. Practical implementations

### HotSpot GC

- **Serial GC**: single-threaded, for small heaps.
- **Parallel GC**: multi-threaded, for throughput.
- **G1 GC**: generational, concurrent, region-based.
- **ZGC**: low-latency, concurrent, colored pointers.
- **Shenandoah**: low-latency, concurrent, Brooks pointers.

### Go GC

- **Concurrent mark-sweep**: tri-color marking.
- **Write barriers**: hybrid write barrier.
- **No compaction**: relies on free lists.

### V8 GC

- **Orinoco**: concurrent mark-sweep.
- **Scavenger**: young generation copying.
- **Mark-compact**: old generation compaction.

### .NET CLR

- **Workstation GC**: single-threaded.
- **Server GC**: multi-threaded.
- **Concurrent GC**: background collection.

## 8. Trade-offs

| Algorithm | Pause Time | Throughput | Memory Overhead | Complexity |
|---|---|---|---|---|
| Reference counting | None | Medium | Low | Low |
| Mark-sweep | High | High | Medium | Medium |
| Mark-compact | High | Medium | Medium | Medium |
| Copying | Medium | High | High | Medium |
| Generational | Low | High | Medium | High |
| Concurrent | Low | Medium | High | High |

## 9a. Tri-color marking and concurrent GC invariants

Concurrent marking uses **tri-color abstraction**: every object is white (unmarked), gray (marked, children unprocessed), or black (marked, children processed). The collector maintains the invariant that no black object points to a white object — enforced by **write barriers** that re-gray the old object when a black→white pointer is written.

The mutator (application) and collector run concurrently; the collector must periodically reach a **safepoint** where all threads are paused or at a safe location (e.g., not in the middle of updating a pointer). Modern GCs minimize safepoint pauses to microseconds via biased locking techniques and handshakes.

## 9b. GC tuning and ergonomics

GC behavior is tunable via flags:

- **HotSpot**: `-Xmx` (max heap), `-XX:+UseG1GC`, `-XX:MaxGCPauseMillis`, `-XX:+UseZGC`.
- **Go**: `GOGC` (GC percentage), `GOMEMLIMIT` (soft memory limit), `GODEBUG=gctrace=1`.
- **.NET**: `DOTNET_gcServer`, `DOTNET_GCHeapHardLimit`.

Tuning trade-offs:

- **Larger heap** → fewer collections, longer pauses, more memory.
- **Smaller heap** → more collections, shorter pauses, more CPU overhead.
- **Generational sizing**: young generation size affects promotion rate.

## 9c. GC and real-time systems

Real-time systems cannot tolerate unpredictable pauses:

- **Metronome GC** (IBM J9): time-based scheduling, guarantees max pause.
- **ZGC/Shenandoah**: sub-millisecond pauses via concurrent compaction.
- **Reference counting**: no pauses but cycle leaks.
- **Region-based RC** (Powers et al.): reference counting with cycle collection per region.
- **Manual memory**: C/C++/Rust avoid GC entirely for deterministic behavior.

## 9d. Measuring GC performance

Key metrics:

- **Pause time**: max/average stop-the-world duration.
- **Throughput**: % of time spent in application vs GC.
- **Allocation rate**: objects allocated per second.
- **Promotion rate**: objects surviving young collections.
- **Heap occupancy**: live data size vs heap size.

Tools: GC logs (`-Xlog:gc*`), JFR (Java Flight Recorder), perf, heap dumps.

## 10a. Memory management spectrum

GC sits on a spectrum of memory management strategies:

| Strategy | Safety | Performance | Determinism | Complexity |
|---|---|---|---|---|
| Manual (malloc/free) | Low | High | High | Low |
| Reference counting | Medium | Medium | High | Low |
| Tracing GC | High | Medium | Low | Medium |
| Ownership (Rust) | High | High | High | High |
| Region/arena | Medium | High | High | Low |

### When GC is the right choice

- **Application servers**: throughput matters more than pause times.
- **Short-lived objects**: most objects die young.
- **Developer productivity**: no manual memory management.
- **Dynamic languages**: runtime flexibility requires GC.

### When GC is the wrong choice

- **Real-time systems**: unpredictable pauses unacceptable.
- **Embedded systems**: memory constraints, no GC runtime.
- **Systems programming**: need fine-grained control.
- **Safety-critical**: need deterministic behavior.

## 10b. GC ergonomics: defaults and tuning

Modern runtimes tune GC defaults aggressively so most users never touch flags:

- **HotSpot**: ergonomic heap sizing (`MaxRAMPercentage`), G1 as default since JDK 9.
- **Go**: `GOGC=100` default (heap doubles when live data doubles); `GOMEMLIMIT` soft limit since Go 1.19.
- **.NET**: Server GC auto-enabled on multi-core; DATAS (dynamic adaptation) tunes heap size.
- **V8**: heuristics based on allocation rate and heap growth.

The design goal shifted from "expose all knobs" to "good defaults + escape hatches" — because most developers cannot tune GC effectively.

## 10c. GC research frontier

- **Region-based memory**: allocate objects in regions, free region at once.
- **Escape analysis**: eliminate allocations that don't escape.
- **Pointer compression**: reduce pointer size (G1, ZGC).
- **NUMA-aware GC**: optimize for non-uniform memory access.
- **Persistent memory GC**: for non-volatile memory.

## 10d. GC performance factors

GC performance depends on:

- **Heap size**: larger heap → fewer collections, longer pauses.
- **Allocation rate**: higher rate → more frequent collections.
- **Object lifetime**: short-lived → generational helps.
- **Live data size**: determines collection cost.

## 11. Formal foundations

### Reachability as a graph problem

Model the heap as a directed graph `H = (V, E)` where vertices are objects and edges are references. The **root set** `R ⊆ V` (stack slots, registers, globals) is always live. The live set `L` is the least fixed point:

```
L = R ∪ { v ∈ V | ∃ u ∈ L : (u,v) ∈ E }
```

i.e., everything reachable from roots. Mark-sweep computes exactly `L` via graph traversal; everything in `V \ L` is garbage. This is why tracing GC handles cycles for free — a cycle unreachable from roots simply never gets marked. Reference counting, by contrast, answers a *local* question ("is my refcount zero?") and cannot see global unreachability — the reason cyclic garbage requires a separate trial-deletion or cycle-detection pass (CPython's `gc` module does exactly this for container objects).

### The tri-color invariant (formal)

Concurrent/incremental collectors maintain the invariant:

> No black object points to a white object.

where white = unmarked/unvisited, gray = marked but children not yet scanned, black = fully scanned. Mutator writes can violate this (a black object gains a pointer to a white object → the white object could be freed while still reachable). Write barriers restore the invariant by re-graying the source object (`Dijkstra-style` insertion barrier) or by snapshotting the white set (`Yuasa-style` deletion barrier). G1 uses SATB (snapshot-at-the-beginning) barriers; many generational collectors use Dijkstra insertion barriers on old→young pointers.

### The generational hypothesis

Empirical observation behind generational GC: **most objects die young**. In typical managed-language workloads, the large majority of allocated objects are unreachable by the next young generation collection. This justifies collecting the young generation frequently (cheap: small, mostly dead) and the old generation rarely (expensive: large, mostly live). The cost is write barriers: every old→young pointer write must be recorded so the young GC can find roots inside the old generation.

### Allocation-budget scheduling

Collectors don't run "every N seconds"; they run when a budget is exhausted:

```
allocate until:  allocated_since_gc > f(heap_size, live_bytes, gc_cost)
then:            start (or continue incremental) collection
```

HotSpot ergonomics derive this from `MaxGCPauseMillis` goals; Go's `GOGC=100` triggers GC when the heap doubles since the last cycle. The insight: GC frequency should scale with allocation rate and live-set size, not wall-clock time — pause-time goals and throughput goals pull these knobs in opposite directions.

## 12. Remembered sets and card marking

Storing every old→young pointer individually would cost too much memory and too much write-barrier time. The standard compression is the **card table**: divide the heap into fixed-size cards (typically 512 bytes); maintain a byte per card marking it "dirty" when a pointer write lands in it. The young-gen GC scans only dirty cards' objects for old→young pointers, then resets the marks.

Trade-offs:

- **Card size**: smaller cards → more precise remembered sets, more memory for the table and more barrier checks. 512 B–1 KB is typical.
- **Precision loss**: a dirty card containing only old→old pointers still gets scanned — false positives cost GC time.
- **Generational refinement**: some collectors track inter-region pointers with per-region remembered sets (G1's remembered sets are per-region, not per-card) to bound remembered-set scan cost in large heaps.

## 13. A mark-sweep trace

Heap after some allocations (arrows = references; roots point at A and E's neighbor F described below):

```
roots → A → B → C
        ↘ D ↗   (D and C point at each other)
F       (unreachable garbage that itself points to B)
G       (unreachable, no outgoing refs)
```

**Mark phase** (DFS/BFS from roots): A, B, C, D are visited and marked. F and G are never visited — F's pointer to B does not save F, because reachability flows *from* roots outward, not inward. An edge `F → B` can only keep *B* alive if B is independently reachable; it never rescues its source.

**Sweep phase**: iterate all objects; free those without mark bits, clear mark bits on survivors. Result: A, B, C, D live; F and G reclaimed. This asymmetry trips beginners: reachability is directional.

## 14. Finalization, cleaners, and ephemerons

Objects needing cleanup-on-death (file handles, native resources) pose problems:

- **Finalizers** (`finalize()` in Java): run when the object is found unreachable. Problems: resurrection (the finalizer can store `this` somewhere, making it reachable again — though only once), nondeterministic ordering, GC-thread cost, and the possibility the process exits first. Long deprecated; modern JDKs discourage them strongly.
- **Cleaners / phantom references**: enqueue the object for post-mortem processing on a separate application thread — more deterministic, no resurrection.
- **Ephemerons** (used in weak-map implementations): a value is kept alive only if both its key and value are reachable — solves the "weak map whose values strongly reference keys" leak elegantly.
- **Rust/`Drop`**: sidesteps the problem entirely — deterministic destruction at scope exit; memory reclamation may be deferred to a global allocator but resource cleanup is not GC-dependent.

## 14a. Allocation paths: TLABs, free lists, and bump allocation

Allocation is the GC's most frequent interaction with the mutator, so its fast path matters enormously:

- **Bump allocation**: keep a pointer `top` into a contiguous region; allocating is `obj = top; top += size;` — a single pointer increment, no locking, no search. Used for young generations and in copying spaces where objects are evacuated anyway. The catch: the region must be contiguous and waste at the end is unavoidable.
- **Free lists**: maintain segregated lists of free blocks by size class; allocation pops the head of the matching list. Used in old generations where objects of varied sizes and lifetimes coexist. Fragmentation is managed by size-class segregation and occasional compaction.
- **TLABs (Thread-Local Allocation Buffers)**: each mutator thread gets a private bump-allocation region, so allocation needs no synchronization in the common case. When a TLAB fills, the thread gets a new one from the shared space — the refill path is where locking happens. HotSpot, Go, and .NET all use this pattern.

The allocation fast path is why managed languages can allocate millions of small objects per second: the common case is a pointer bump plus a zeroing write, with all complexity pushed to the slow path (TLAB refill, GC trigger, large-object allocation).

### Large objects and humongous regions

Objects above a threshold (G1's "humongous" objects, typically > half a region) can't fit normal allocation paths. G1 allocates them in contiguous sets of regions; ZGC handles them via the same colored-pointer machinery at larger granularity. Large-object handling is a common source of GC pathologies — a single huge array can trigger full-heap collections.

## 14b. GC vs. manual memory: the Rust counterpoint

Rust's ownership/borrowing system is often framed as "GC without a collector," but the comparison deserves nuance:

- **What Rust eliminates**: runtime tracing (no mark/sweep pauses), GC write barriers (no card marking), and heap scanning. Memory reclamation is deterministic — `drop` runs at scope exit.
- **What Rust keeps**: an allocator underneath (malloc/free or mimalloc), fragmentation risk, and the same fundamental problem — deciding *when* memory returns to the OS. Rust's `Drop` frees deterministically, but the allocator still manages free lists and coalescing.
- **What Rust gives up**: the ability to have cycles (Rust forbids `Rc` cycles without `Weak`, and `Arc` cycles leak unless `Weak` is used), shared mutation without locks, and the ergonomic simplicity of "just allocate."

The practical trade-off: GC languages optimize for *developer throughput* (allocation is cheap, collection is amortized); Rust optimizes for *predictability* (no pauses, deterministic lifetime, explicit costs). Both are valid; the choice is a systems-design decision about which costs you prefer to pay.

## 14c. GC and language semantics interaction

GC isn't just a runtime service — it constrains what languages can express:

- **Finalization order**: languages with GC must define (or deliberately leave undefined) when cleanup happens. Java's `finalize` was deprecated because the semantics were unworkable; Rust's `Drop` is deterministic because there's no GC.
- **Weak references**: needed for caches, observers, and cyclic structures — but they complicate the mental model ("is this object still alive?" becomes "was it collected *yet*?").
- **Memory visibility**: GC safepoints are implicit synchronization points in some models (Go's memory model ties GC to happens-before); in others (Java), GC is orthogonal to the JMM.
- **Allocation failure**: `OutOfMemoryError`/`panic` on allocation failure is a semantic event languages must handle — Rust's `alloc` can fail, Java throws, Go panics on OOM (no exceptions for allocation).
- **Moving vs. non-moving**: copying GC moves objects, which means pointers must be updated — languages that expose raw addresses (C via JNI, Rust `unsafe`) must pin objects or forbid moves. This is why some collectors are non-moving (Go's, .NET's default) — they trade compaction for simpler semantics.

The language designer's choice of GC algorithm is a semantic decision, not just a performance one.

### A note on pause-time vs. throughput

The fundamental GC trade-off is between **pause time** (how long the world stops) and **throughput** (how much CPU goes to useful work vs. collection). Copying collectors have short pauses but high overhead (2× memory, copying cost); mark-sweep has low overhead but long pauses; concurrent/incremental collectors reduce pauses at the cost of more total work (write barriers, re-scanning). No algorithm wins both — the choice depends on whether the workload is latency-sensitive (services, games) or throughput-sensitive (batch jobs, compilers). This is why modern runtimes offer multiple collectors (G1 for balance, ZGC/Shenandoah for latency, Parallel for throughput) rather than one "best" algorithm.

## 15. Exercises

1. Draw the tri-color states during a concurrent mark where the mutator writes `black.x = white` at each phase; show exactly where the barrier must fire.
2. Compute the remembered-set dirty cards for a heap of 4 KB cards after writes at offsets 100, 600, and 2500; explain which scans are false positives.
3. Implement mark-sweep in ~100 lines over a fixed array of objects with reference fields; measure fragmentation before and after sweep.
4. Explain why copying collection needs neither sweep nor free lists: what does it give up instead?
5. A program allocates 1 GB/s of short-lived objects with 100 MB live data; estimate GC frequency under GOGC=100-style heap-doubling sizing.

## 16. Further reading

- Jones, Hosking & Moss, *The Garbage Collection Handbook* (2011; 2nd ed. 2023) — the definitive reference; tri-color proofs and barrier correctness.
- Richard Jones & Rafael Lins, *Garbage Collection: Algorithms for Automatic Dynamic Memory Management*.
- HotSpot GC documentation and the G1/ZGC/Shenandoah design docs; Go's GC design document; V8's Orinoco documentation.
- Blackburn & McKinley, "Engineering a conservative garbage collector" (2002) — for non-moving GC design.
- Detlefs et al., "Garbage-first memory management" (ISMM 2004) — G1's original design paper.

## 17. Summary

Garbage collection is a fundamental runtime service, trading memory overhead for programmer convenience. Algorithm choice depends on pause time, throughput, and memory constraints. Understanding GC algorithms is essential for performance tuning in managed languages.
