---
id: conc-003
title: Shared Memory Parallelism
domain: concurrency_and_parallelism
subdomain: shared_memory
abstract: Parallel programming on shared-memory multiprocessors — threads, synchronization, memory consistency, false sharing, and the programming models (pthreads, OpenMP, C++ threads) used for shared-memory parallelism.
keywords: [shared memory, threads, pthreads, OpenMP, C++ threads, memory consistency, false sharing, synchronization, parallel programming]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Herlihy & Shavit — The Art of Multiprocessor Programming", "OpenMP specification", "POSIX Threads standard", "C++ Concurrency in Action"]
evidence_class: widely_accepted_practice
related: ["conc-001", "conc-005", "conc-010", "os-003"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/18_CONCURRENCY_AND_PARALLELISM/03_shared_memory_parallelism.md
document_type: document
last_reviewed: 2026-11-25
---

# Shared Memory Parallelism

## 1. Introduction

Shared memory parallelism is the execution of multiple threads on a shared-memory multiprocessor. Threads share the same address space and can access the same data, but they must synchronize to avoid race conditions. Shared memory parallelism is common in multicore systems, servers, and high-performance computing.

This treatise covers shared memory parallelism: threads, synchronization, memory consistency, false sharing, and the programming models (pthreads, OpenMP, C++ threads) used for shared-memory parallelism. It builds on the concurrency foundations treatise and sets the stage for the detailed treatises on synchronization and parallel algorithms.

## 2. Threads on Shared Memory

### 2.1 What are threads?

Threads are lightweight units of execution within a process. They share the process's address space, files, and resources but have their own stack and registers. Threads are the primary mechanism for shared memory parallelism.

### 2.2 Thread creation and management

**pthreads**: POSIX threads provide `pthread_create()`, `pthread_join()`, mutexes, condition variables, and thread-local storage.

**C++ threads**: `std::thread` provides RAII wrappers for threads, mutexes, condition variables, and atomics.

**OpenMP**: directive-based parallel programming for shared memory. `#pragma omp parallel` creates a team of threads; `#pragma omp for` distributes loop iterations.

### 2.3 Thread synchronization

Threads share memory, so they need synchronization to avoid race conditions. Common primitives:

- **Mutexes**: mutual exclusion locks.
- **Semaphores**: counting semaphores for resource access.
- **Condition variables**: for signaling between threads.
- **Atomic operations**: lock-free synchronization.
- **Barriers**: synchronization points where all threads wait.

## 3. Memory Consistency

### 3.1 What is memory consistency?

Memory consistency defines the order in which memory operations are visible to different threads. Without consistency guarantees, threads may see stale or inconsistent values.

### 3.2 Consistency models

**Sequential consistency**: all threads see the same order of memory operations. Strongest but slowest.

**Weak consistency**: only synchronizing operations are ordered. More relaxed but faster.

**Release consistency**: writes before a release are visible to reads after an acquire. Used in practice.

**Acquire consistency**: reads before an acquire see writes before a release. Used in practice.

### 3.3 Memory barriers

Memory barriers (fences) enforce ordering of memory operations. `mfence` on x86, `dmb`/`dsb` on ARM. Used to implement synchronization primitives.

## 4. False Sharing

### 4.1 What is false sharing?

False sharing occurs when multiple threads modify different variables that happen to be on the same cache line. The cache coherence protocol treats the entire cache line as shared, causing unnecessary cache misses and coherence traffic.

### 4.2 Example

```c
struct Data {
    int a;  // Thread 1 modifies
    int b;  // Thread 2 modifies
};

// If a and b are on the same cache line (64 bytes),
// Thread 1's write to a invalidates Thread 2's cache line,
// causing false sharing.
```

### 4.3 Mitigation

- **Padding**: pad data structures to cache line boundaries.
- **Alignment**: align variables to cache line boundaries.
- **Thread-local storage**: use thread-local variables for thread-specific data.

## 5. Programming Models

### 5.1 POSIX threads (pthreads)

pthreads is the POSIX standard for threads on Unix/Linux. It provides `pthread_create()`, `pthread_join()`, mutexes, condition variables, and thread-local storage. It's widely used but has a complex API.

### 5.2 C++ threads

C++11 introduced `std::thread` for portable threading. It provides RAII wrappers for threads, mutexes, condition variables, and atomics. It's simpler than pthreads but less flexible.

### 5.3 OpenMP

OpenMP is a directive-based parallel programming model for shared memory. It uses `#pragma omp` directives to specify parallel regions, work-sharing, and synchronization. OpenMP is widely used for scientific computing and data processing.

### 5.4 Intel TBB

Intel Threading Building Blocks (TBB) provides high-level parallel algorithms (parallel_for, parallel_reduce) and concurrent containers. It's designed for C++ and provides better abstractions than raw threads.

## 6. Parallel Patterns

### 6.1 Fork-join

Fork-join is a common parallel pattern: a thread forks (spawns) worker threads, they execute in parallel, and join (synchronize) when done. Used in OpenMP, C++ threads, and task parallelism.

### 6.2 Pipeline

Pipeline parallelism divides work into stages; each stage processes data and passes it to the next stage. Used in streaming applications and data processing.

### 6.3 Data parallelism

Data parallelism applies the same operation to all elements of a dataset in parallel. Used in SIMD, GPU computing, and MapReduce.

## 7. Performance Considerations

### 7.1 Scalability

Shared memory parallelism scales well up to the number of cores (typically 4–64). Beyond that, memory bandwidth and synchronization become bottlenecks.

### 7.2 Overhead

Thread creation, synchronization, and context switching have overhead. For fine-grained parallelism, the overhead can dominate. For coarse-grained parallelism, the overhead is amortized.

### 7.3 Load balancing

Load balancing ensures all threads have equal work. Static load balancing (equal partitioning) is simple but can be inefficient for uneven workloads. Dynamic load balancing (work stealing) is more complex but more efficient.

## 8. Conclusion

Shared memory parallelism is the execution of multiple threads on a shared-memory multiprocessor. Understanding threads, synchronization, memory consistency, and false sharing is essential for shared memory parallel programming. The treatises that follow examine distributed memory parallelism, synchronization primitives, and parallel algorithms in detail.

## 9. Cache Coherence and the Hardware Substrate

Shared memory parallelism is only as fast as the cache coherence protocol makes it. On a multicore chip, each core has private L1/L2 caches and shares L3 (and main memory). When two cores write to the same cache line, the coherence protocol serializes those writes — this is the hardware-level reason race conditions and false sharing hurt.

### 9.1 MESI and its descendants

The dominant coherence protocol family is **MESI** (Modified, Exclusive, Shared, Invalid), with variants like MOESI and MESIF adding an "Owned" or "Forward" state. Each cache line carries a state tag; a write to a line in Shared state triggers a bus transaction that invalidates the line in all other caches. Read-shared lines can be replicated freely; write-shared lines bounce between cores, and every transition costs latency (tens of cycles) plus interconnect bandwidth.

### 9.2 What coherence does NOT give you

Coherence guarantees that all cores eventually see the same value for a given address — it does **not** guarantee ordering of *independent* accesses. A core may buffer stores, satisfy loads from its own store queue, and observe its own writes before others see them. This is why a program with no synchronization can behave differently on x86 (TSO: strong-ish ordering, stores buffered) versus ARM (weak ordering: almost anything can reorder). Sequential consistency requires either a strong hardware model or explicit fences — which is why `std::atomic` with `seq_cst` ordering emits fences that real compilers and chips honor.

### 9.3 NUMA effects

On multi-socket systems, memory is physically attached to one socket; a core accessing "remote" memory pays roughly 1.5–2× the latency and shares inter-socket bandwidth. Thread placement matters enormously: a thread that migrates across sockets, or a data structure whose pages are scattered across nodes, can lose a large fraction of peak bandwidth. Tools like `numactl`, first-touch page placement (let the thread that will use a page allocate it), and interleaved allocation (`numactl --interleave`) are standard mitigations.

## 10. False Sharing — A Worked Example

False sharing is the silent performance killer of shared-memory programs. Consider:

```c
#define NTHREADS 8
struct Pad { char pad[64]; };           // one cache line on x86
int counters[NTHREADS];                // naively packed: all in ~2 cache lines!
```

With `int` = 4 bytes, all 8 counters fit in two 64-byte cache lines. Every increment by thread 0 invalidates the line for threads 1–15, and vice versa — the cache ping-pongs constantly even though threads touch *different variables*. The fix:

```c
struct alignas(64) PaddedCounter { long value; };
PaddedCounter counters[NTHREADS];      // each on its own cache line
```

This is the standard **cache-line padding** pattern. The same issue appears in per-thread statistics, work-stealing deque ends (the Chase–Lev deque pads its two ends for exactly this reason), and striped counters in high-performance allocators (jemalloc, tcmalloc). A related but subtler problem is **true sharing**: two threads genuinely modifying the same variable — then padding can't help and you need atomic operations or privatization.

Detection: hardware performance counters for `L1D.REMOTE_ACCESS` / coherence-miss events, or simply running the same code single-threaded vs. multi-threaded — if speedup is poor or negative despite no obvious contention, suspect false sharing.

## 11. Programming Model Deep Dive

### 11.1 pthreads essentials

```c
pthread_t t;
pthread_create(&t, NULL, worker, arg);   // spawn
pthread_join(t, NULL);                   // wait + reap
pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
pthread_mutex_lock(&m); /* critical */ pthread_mutex_unlock(&m);
pthread_cond_t cv = PTHREAD_COND_INITIALIZER;
pthread_cond_wait(&cv, &m);              // releases m while waiting
pthread_cond_signal(&cv);                // wake one waiter
pthread_key_create(&key, destructor);    // thread-local storage
```

Key facts: `pthread_create` copies `arg` into the thread's stack frame area — pass pointers carefully; `pthread_join` is required to reclaim resources (a detached thread via `pthread_detach` avoids it); condition-variable `wait` must be inside a `while` loop re-checking the predicate because of spurious wakeups.

### 11.2 OpenMP essentials

```c
#pragma omp parallel for schedule(dynamic, 16) reduction(+:sum)
for (int i = 0; i < n; i++) sum += a[i] * b[i];

#pragma omp parallel
{
    #pragma omp for nowait
    for (int i = 0; i < n; i++) phase1(i);
    #pragma omp barrier
    #pragma omp for
    for (int i = 0; i < n; i++) phase2(i);
}
```

OpenMP maps iterations to threads via `schedule(static|dynamic|guided|runtime)`; `reduction` handles per-thread partial sums correctly; `nowait`/`barrier`/`single`/`master` control synchronization. The runtime (GOMP, LLVM libomp, Intel) handles thread pools, so OpenMP threads are cheap. Caveats: `schedule(dynamic)` has chunking overhead; nested parallelism is off by default; and OpenMP gives no protection against races in user code — the compiler will happily let you write a data race.

### 11.3 C++ threads and the memory model

```cpp
std::thread t([]{ worker(); });
t.join();
std::mutex m; std::lock_guard<std::mutex> lk(m);
std::atomic<int> counter{0};
counter.fetch_add(1, std::memory_order_relaxed);
std::atomic_flag_flag.test_and_set(std::memory_order_acquire);
```

C++11's memory model is the strongest contract: `std::atomic` operations have explicit orderings (`relaxed`, `acquire`, `release`, `acq_rel`, `seq_cst`), `std::mutex`/`std::condition_variable`/`std::future` wrap the primitives, and data races are formally *undefined behavior*. Prefer `std::atomic` and RAII locks (`lock_guard`, `unique_lock`, `scoped_lock` for multiple mutexes without deadlock via `std::scoped_lock(m1, m2)`).

### 11.4 Intel TBB and higher-level models

TBB's `parallel_for`, `parallel_reduce`, and concurrent containers express *what* to parallelize rather than *how*, letting the work-stealing scheduler handle load balance. The trade-off: less control over thread count and affinity, but dramatically less boilerplate. Similar higher-level models exist across languages: Java's `ForkJoinPool`/`parallelStream`, C#'s PLINQ, Python's `concurrent.futures` (though Python threads are GIL-bound for CPU work — use `ProcessPoolExecutor` instead).

## 12. Load Balancing and Work Stealing

Static partitioning (`for` loops split into equal chunks) fails when iterations have wildly variable cost — e.g., rendering a scene where one tile is all sky. **Work stealing** solves this: each thread owns a deque of tasks; when a thread finishes, it steals from the *tail* of another thread's deque (the least-recently-pushed end, chosen so the victim's push/pop at the head doesn't contend with the thief's access at the tail — this is why Chase–Lev deques pad the two ends). Stealing provides near-optimal load balance with provably low overhead for "malleable" computations, and underlies Cilk, TBB, Go's scheduler (partially), and Java's ForkJoinPool.

The analytic result worth knowing: randomized work stealing on p processors for a computation with total work W and depth D completes in expected time O(W/p + D) — optimal up to constant factors when W/p dominates.

## 13. Common Parallel Patterns in Detail

### 13.1 Fork-join with cutoff

Pure fork-join has overhead per fork/join pair (~microseconds for thread wakeup). Practical implementations add a **cutoff**: recurse in parallel only while the subproblem is large enough; below the cutoff, run sequentially. The crossover point is typically where subproblem work exceeds ~10⁴–10⁵ operations.

### 13.2 Pipeline parallelism

Stages connected by bounded queues; each stage is a thread. The throughput is set by the *slowest* stage (its rate), and latency is the sum of stage latencies plus queueing delay. If stages are unbalanced, insert buffers or split the slow stage. Classic example: video decode → filter → encode.

### 13.3 Speculative parallelism

When the *order* of operations is data-dependent (e.g., quicksort partitioning, pointer chasing), speculation executes both branches optimistically and rolls back on mispredict — analogous to branch prediction in CPUs. Software transactional memory (STM) is the general mechanism; practical systems (GCC's libitm) show promise but remain niche due to overhead.

## 14. Exercises

1. **False sharing measurement.** Write a benchmark where N threads increment a shared array of longs for 10 seconds. Compare packed vs. `alignas(64)`-padded versions on a multicore machine. Report scaling and explain the gap.

2. **OpenMP scheduling.** Given a loop where iteration i costs proportional to i (work grows linearly), which `schedule` clause gives the best load balance? Write the pragma and justify.

3. **pthread producer-consumer.** Implement a bounded buffer (capacity 10) with `pthread_mutex_t` + two `pthread_cond_t`s. Identify the lost-wakeup bug in the naive version and fix it.

4. **Memory ordering.** In C++, thread A does `x.store(1, relaxed); y.store(1, release)` and thread B does `if (y.load(acquire)==1) assert(x.load(relaxed)==1)`. Can the assert fail? Explain.

5. **NUMA placement.** A benchmark allocates a large array before spawning threads. Why might first-touch be slow? Describe two remedies.

6. **Work stealing analysis.** For a computation with W = 10⁹ and depth D = 10³ on p = 32 processors, estimate the expected runtime under randomized work stealing vs. static partitioning with a 30% load imbalance.

## 15. Further Reading

- Herlihy & Shavit, *The Art of Multiprocessor Programming*, 2nd ed. — definitive treatment of shared-memory algorithms and memory models.
- C++ Concurrency in Action (Williams) — practical C++11+ threading.
- OpenMP Application Programming Interface specification (latest version) — directive reference.
- Bijoń, Robison, Leiserson. "Chase–Lev Deque." SPAA 2000 — the work-stealing deque design.
- Intel Threading Building Blocks documentation — high-level parallel patterns.

## Appendix A: A Worked Parallel Program

The following complete example ties together threads, atomics, and measurement — a parallel reduction computing the sum of an array:

```cpp
#include <thread>
#include <vector>
#include <atomic>
#include <chrono>
#include <cstdio>

int main() {
    const size_t N = 100'000'000;
    const int P = std::thread::hardware_concurrency();
    std::vector<double> a(N, 1.0);
    std::vector<std::thread> ts;
    std::atomic<long long> checksum{0};

    auto t0 = std::chrono::steady_clock::now();
    for (int t = 0; t < P; ++t) {
        ts.emplace_back([&, t] {
            double local = 0;
            size_t begin = N * t / P, end = N * (t + 1) / P;
            for (size_t i = begin; i < end; ++i) local += a[i];
            // combine once at the end — NOT per element
            static std::atomic<double> total{0};
            total += local;
            checksum += (long long)local;
        });
    }
    for (auto& th : ts) th.join();
    auto t1 = std::chrono::steady_clock::now();
    printf("P=%d time=%.3fs\n", P, std::chrono::duration<double>(t1-t0).count());
}
```

Why this shape: each thread accumulates into a **private** `local` (no sharing → no false sharing, no atomics in the hot loop) and combines once. The atomic `total += local` happens P times total, not N times — atomic contention is negligible. This is the canonical " privatize → compute → reduce" pattern underlying every high-performance parallel reduction.

### A.1 Affinity and placement

On Linux, `pthread_setaffinity_np` / `sched_setaffinity` pin threads to cores; on Windows, `SetThreadAffinityMask`. Pinning matters when:

- The OS scheduler migrates threads across NUMA nodes mid-computation, turning local memory remote.
- Hyperthread siblings compete — pinning complementary workloads to different physical cores can help.
- Real-time or latency-sensitive threads need guaranteed cores.

`numactl --cpunodebind`/`--membind` controls placement from the launcher side; first-touch allocation (allocate pages from the thread that will use them) keeps pages node-local.

### A.2 False-sharing detection tools

Beyond manual padding, tools exist: Intel VTune's `MEMORY_ANALYSIS` / false-sharing analysis, `perf c2c` (cache-to-cache) on Linux records coherence events and attributes them to addresses, and `valgrind --tool=exp-drd` (dynamic race detection) finds races but not false sharing specifically. The cheap manual test remains: run single-threaded vs. multi-threaded; anomalous scaling with no lock contention → suspect layout.

### A.3 Huge pages

For large shared arrays, 2 MB (or 1 GB) huge pages reduce TLB misses dramatically — a 1 GB array spans 262,144 4 KB pages but only 512 2 MB pages. Trade-off: huge pages can't be reclaimed individually and increase internal fragmentation; use `madvise(MADV_HUGEPAGE)` or explicit `hugetlbfs` allocation for the hot data only.

## Appendix B: Memory Ordering in Practice — A Cautionary Catalog

The C++ memory model gives programmers explicit control, but the defaults matter. `memory_order_seq_cst` (the default for `std::atomic` operations) is the strongest and most expensive — it emits full fences on most architectures. Relaxed atomics (`memory_order_relaxed`) provide atomicity without ordering — correct for counters where only the value matters, wrong for flag-based synchronization.

Classic mistakes:

```cpp
// WRONG: relaxed store + relaxed load doesn't synchronize
ready.store(true, std::memory_order_relaxed);
// other thread:
if (ready.load(std::memory_order_relaxed)) { /* data may be stale */ }

// RIGHT: release/acquire pairing creates happens-before
ready.store(true, std::memory_order_release);
// other thread:
if (ready.load(std::memory_order_acquire)) { /* all prior writes visible */ }
```

The release/acquire pair is the workhorse: the store "releases" all prior writes to the store's observers; the acquire "acquires" them. On x86 this compiles to plain mov + a compiler barrier (x86's TSO gives acquire/release for free); on ARM it emits `dmb ish` — the same source produces different machine code per architecture, which is exactly why you must use the language's memory model rather than inline asm or assumptions.

A subtler trap: **dependency-ordered loads are NOT guaranteed on all architectures**. On ARM, even `int* p = ready ? &data : nullptr; int x = *p;` can be reordered — the hardware may speculate the load before checking `ready`. C++ `memory_order_acquire`/`consume` was designed for this, but `consume` is effectively unimplemented in most compilers — use `acquire` unless profiling proves otherwise.

## Appendix C: Performance Engineering Checklist

When a shared-memory parallel program underperforms, work through this checklist in order:

1. **Measure scaling first**: run at p = 1, 2, 4, 8, ... — if speedup is already poor at p=2, the problem is algorithmic (contention, imbalance), not hardware.
2. **Check for false sharing**: pad hot per-thread data to 64-byte boundaries; verify with `perf c2c` or cache-miss counters.
3. **Profile lock contention**: `perf lock` or VTune shows which mutexes serialize; reduce critical-section size or shard the protected data.
4. **Verify memory ordering isn't over-fenced**: `seq_cst` atomics in inner loops can cost 10× vs. `relaxed`/`acquire`/`release` — but only weaken ordering where provably safe.
5. **Check NUMA placement**: `numastat` for remote accesses; first-touch allocation; `numactl` binding.
6. **Vectorization**: parallel code that defeats SIMD (strided access, branches in inner loop) leaves 4–8× on the table — check compiler vectorization reports.
7. **Thread count tuning**: more threads ≠ faster; oversubscription past physical cores wastes cycles on context switches.
