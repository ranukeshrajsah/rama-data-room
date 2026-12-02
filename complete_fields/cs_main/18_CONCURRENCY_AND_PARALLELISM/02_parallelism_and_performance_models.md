---
id: conc-002
title: Parallelism and Performance Models
domain: concurrency_and_parallelism
subdomain: parallelism
abstract: The theory and practice of parallel computing — Amdahl's law, Gustafson's law, speedup, efficiency, scalability, and the performance models that govern parallel program behavior.
keywords: [parallelism, Amdahl's law, Gustafson's law, speedup, efficiency, scalability, parallel efficiency, strong scaling, weak scaling]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Gustafson — Reevaluating Amdahl's Law", "Amdahl — Validity of the Single Processor Approach", "Herlihy & Shavit — The Art of Multiprocessor Programming"]
evidence_class: widely_accepted_practice
related: ["conc-001", "conc-004", "conc-010"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/18_CONCURRENCY_AND_PARALLELISM/02_parallelism_and_performance_models.md
document_type: document
last_reviewed: 2026-11-25
---

# Parallelism and Performance Models

## 1. Introduction

Parallelism is the simultaneous execution of multiple computations on multiple processors. It's essential for modern computing: multicore processors, distributed systems, and parallel algorithms all rely on parallelism. Understanding parallelism requires reasoning about speedup, efficiency, and scalability — the performance models that govern how parallel programs behave as the number of processors increases.

This treatise covers parallelism theory and practice: Amdahl's law, Gustafson's law, speedup, efficiency, scalability, and the performance models that govern parallel program behavior. It builds on the concurrency foundations treatise and sets the stage for the detailed treatises on parallel algorithms and performance.

## 2. Amdahl's Law

### 2.1 What is Amdahl's law?

Amdahl's law (1967) states that the speedup of a parallel program is limited by the serial (non-parallelizable) portion. If a fraction `p` of the program can be parallelized and the rest is serial, the maximum speedup with `n` processors is:

Speedup = 1 / ((1 - p) + p/n)

As `n` approaches infinity, speedup approaches `1 / (1 - p)`. This means even a small serial fraction limits the maximum speedup.

### 2.2 Example

If 90% of a program can be parallelized (p = 0.9), the maximum speedup with infinite processors is 1 / (1 - 0.9) = 10×. With 100 processors, speedup = 1 / (0.1 + 0.9/100) = 1 / 0.109 ≈ 9.17×.

### 2.3 Implications

Amdahl's law implies that:
- Serial portions dominate performance as parallelism increases.
- Optimizing the serial portion is often more important than optimizing the parallel portion.
- There's a point of diminishing returns where adding more processors doesn't help much.

### 2.4 Limitations

Amdahl's law assumes a fixed problem size. For many real-world applications, the problem size grows with the number of processors (e.g., larger datasets, more users). This led to Gustafson's law.

## 3. Gustafson's Law

### 3.1 What is Gustafson's law?

Gustafson's law (1988) states that if the problem size scales with the number of processors, the speedup can be much larger than Amdahl's law suggests. If the serial time is `s` and the parallel time per processor is `p`, the speedup with `n` processors is:

Speedup = (s + n×p) / (s + p)

As `n` approaches infinity, speedup approaches `n` (linear speedup) if `s` is small.

### 3.2 Example

If serial time is 10% and parallel time per processor is 90%, with 100 processors:
Speedup = (0.1 + 100×0.9) / (0.1 + 0.9) = 90.1 / 1.0 = 90.1×

This is much larger than Amdahl's 9.17× for the same parameters.

### 3.3 Implications

Gustafson's law implies that:
- Scaling problem size with processors can achieve near-linear speedup.
- Many real-world applications scale problem size with available resources.
- Amdahl's law is pessimistic for scalable applications.

### 3.4 When each law applies

Amdahl's law applies when the problem size is fixed (e.g., a single simulation, a fixed dataset). Gustafson's law applies when the problem size scales with processors (e.g., processing a larger dataset, simulating a larger system).

## 4. Speedup and Efficiency

### 4.1 Speedup

Speedup is the ratio of sequential execution time to parallel execution time:

Speedup = T_sequential / T_parallel

Ideal speedup is `n` (linear speedup) for `n` processors.

### 4.2 Efficiency

Efficiency is speedup divided by the number of processors:

Efficiency = Speedup / n

Ideal efficiency is 1 (100%). Efficiency decreases as `n` increases due to overhead (communication, synchronization, load imbalance).

### 4.3 Strong vs. weak scaling

**Strong scaling**: fixed problem size, increase processors. Speedup should approach `n` but is limited by Amdahl's law.

**Weak scaling**: problem size scales with processors. Speedup should remain constant if efficiency is maintained.

## 5. Scalability

### 5.1 What is scalability?

Scalability is the ability of a system to handle increasing workload by adding resources. A scalable system maintains performance as the number of processors or nodes increases.

### 5.2 Scalability limits

**Amdahl's limit**: serial portion limits speedup.

**Communication overhead**: inter-processor communication becomes a bottleneck as `n` increases.

**Memory bandwidth**: memory access becomes a bottleneck for data-intensive applications.

**Synchronization overhead**: synchronization becomes more expensive as `n` increases.

### 5.3 Scalability metrics

- **Speedup**: how much faster the parallel version is.
- **Efficiency**: how well resources are utilized.
- **Scalability**: how well performance scales with resources.

## 6. Parallel Performance Models

### 6.1 Work-depth model

The work-depth model analyzes parallel algorithms by their work (total operations) and depth (longest dependency chain). Work determines sequential time; depth determines parallel time. This model is used to analyze PRAM (Parallel Random Access Machine) algorithms.

### 6.2 PRAM model

PRAM (Parallel Random Access Machine) is an abstract model of parallel computation. It assumes:
- Multiple processors share memory.
- Each processor can access any memory location in constant time.
- Synchronization is implicit (lockstep execution).

PRAM is unrealistic (ignores communication costs) but useful for analyzing parallel algorithms.

### 6.3 LogP model

LogP is a more realistic model that accounts for communication costs. It models:
- **L**: latency (time for a message to travel).
- **o**: overhead (time to send/receive a message).
- **g**: gap (minimum time between messages).
- **P**: number of processors.

LogP is used to analyze parallel algorithms on real systems.

## 7. Parallel Programming Models

### 7.1 Shared memory

Threads share memory and synchronize via locks. Common in multicore systems. Examples: OpenMP, pthreads, C++ threads.

### 7.2 Message passing

Processes communicate via messages. Common in distributed systems. Examples: MPI, Erlang, Akka.

### 7.3 Data parallelism

The same operation is applied to all elements of a dataset in parallel. Examples: SIMD, GPU computing, MapReduce.

### 7.4 Task parallelism

Different tasks are executed in parallel. Examples: fork-join, task queues, work stealing.

## 8. Conclusion

Parallelism is essential for modern computing, enabling high-performance computation on multicore and distributed systems. Understanding Amdahl's law, Gustafson's law, speedup, efficiency, and scalability is critical for parallel programming and performance engineering. The treatises that follow examine parallel algorithms, synchronization, and performance in detail.

## 9. Derivations and Worked Examples

### 9.1 Deriving Amdahl's law

Let the total sequential runtime be normalized to 1. Suppose a fraction `f` of the work is perfectly parallelizable and fraction `1 − f` is inherently serial. With `n` processors, the parallel part runs in time `f/n` (perfect load balance, no overhead), while the serial part still takes `1 − f`. Parallel runtime is `T_p = (1 − f) + f/n`, so speedup is:

```
S(n) = T_1 / T_p = 1 / ((1 − f) + f/n)
```

Taking the limit as n → ∞: the term f/n → 0, so `S_max = 1/(1 − f)`. If only 95% of runtime is parallelizable, no amount of hardware yields more than 20× speedup. This is why profiling to find the serial bottleneck matters more than buying cores.

### 9.2 Deriving Gustafson's law

Gustafson reframed the model: instead of fixing total work, fix the *serial* work and let the parallel work scale with n. Let serial time be `s` and per-processor parallel time be `p`. On one processor, total time is `s + p`. On n processors, time is `s + p` (the parallel portion is spread across n processors but each does p/n... equivalently, the scaled problem has n times the parallel work). Gustafson's speedup:

```
S(n) = (s + n·p) / (s + p)
```

If s → 0 (purely parallel workload), S(n) → n — linear speedup regardless of how much of the *original* program was serial. The reconciliation: Amdahl and Gustafson measure different things. Amdahl asks "how fast is this fixed problem on n processors?" Gustafson asks "how much bigger a problem can n processors solve in the same time?" Both are correct; which applies depends on whether your workload grows with resources (weak scaling — databases, simulations of larger systems) or stays fixed (strong scaling — a single render, a fixed dataset).

### 9.3 Worked example: choosing the right law

A weather simulation runs for 2 hours on 1 processor. 10 minutes are I/O and setup (serial), 110 minutes are compute. Two scenarios:

- **Fixed problem (Amdahl)**: f = 110/120 ≈ 0.917. On 64 cores, S = 1/(0.083 + 0.917/64) ≈ 1/0.097 ≈ 10.3× → runtime ≈ 11.6 min. The serial 10 minutes now dominates.
- **Scaled problem (Gustafson)**: simulate 64× the grid in the same 2 hours. S = (0.083 + 64×0.917)/(0.083+0.917) ≈ 58.9×. The program solves a vastly bigger problem — this is how real weather codes justify exascale machines.

### 9.4 Efficiency and the overhead model

Real parallel time isn't just compute: `T_p = T_serial + T_parallel/n + T_overhead`, where overhead includes communication, synchronization, load imbalance, and cache effects. A common refinement is the **α–β cost model**: overhead ≈ α·(number of messages) + β·(words transferred), where α is message latency and β is per-word cost. Efficiency then becomes:

```
E(n) = S(n)/n = 1 / (1 + (n·T_overhead)/T_1)
```

Efficiency below ~70% on large n usually signals that communication or load imbalance has become the bottleneck — profile before optimizing compute.

## 10. The Roofline Model

Introduced by Williams, Waterman, and Patterson (2009), the **roofline model** relates attainable performance to arithmetic intensity. Define:

- **Arithmetic intensity (AI)**: floating-point operations per byte of memory traffic, AI = FLOPs / bytes.
- **Machine balance**: the ratio of peak FLOP/s to peak memory bandwidth (bytes/s) — the "ridge point."

Performance is bounded by `min(P_peak, AI × BW_peak)`. Below the ridge point, kernels are **memory-bound** (performance = AI × bandwidth); above it, they are **compute-bound** (performance = peak FLOPs). The model explains why naive matrix multiplication may run at a fraction of peak: a well-blocked kernel raises arithmetic intensity by reusing data from cache, moving the operating point rightward on the roofline. Roofline analysis is now standard practice in HPC performance engineering and GPU kernel optimization.

## 11. Scalability Analysis: Isoefficiency

**Isoefficiency** (Grayson et al.) asks: as n grows, how must problem size W grow to keep efficiency E constant? For an algorithm with overhead modeled as `T_overhead = (n·g(n)/W)·T_1`-style terms, the isoefficiency function states W must grow as f(n) — e.g., W = Θ(n·log n) for some algorithms, W = Θ(n²) for others. An algorithm is **scalable** if its isoefficiency function grows slowly; if W must grow exponentially or faster, the algorithm scales poorly no matter how much hardware is added. Isoefficiency formalizes the intuition behind Gustafson's law: weak scaling is exactly the requirement that W ∝ n keeps E fixed.

## 12. Communication-Avoiding Algorithms

A major modern direction minimizes *communication*, not computation, because on real machines communication is often 10–100× more expensive than arithmetic. Examples:

- **Red-blue pebbling / I/O complexity**: Hong–Kung's red-blue pebble game gives lower bounds on data movement for matrix multiplication: any algorithm computing n×n product needs Ω(n²/√M) words moved with fast memory of size M. This is why cache blocking is not optional.
- **Communication-avoiding matrix multiplication (Strassen-style / 2.5D algorithms)**: reorganize computation into tasks with minimal inter-node traffic.
- **The LogP/LogGP refinements**: add a parameter γ for bandwidth (gap per word) to LogP, since bandwidth — not just latency — dominates at scale.

The general principle: **count bytes moved, not FLOPs done**. Two algorithms with identical FLOP counts can differ by orders of magnitude in runtime if one moves 10× more data across a slow interconnect.

## 13. Practical Speedup Measurement

When measuring speedup, several pitfalls recur:

- **Measuring the wrong baseline**: comparing against an unoptimized sequential version inflates speedup. The honest baseline is the best reasonable sequential implementation.
- **Including setup costs inconsistently**: initialization, I/O, and shutdown are often serial; include them in both measurements or neither.
- **Superlinear speedup is real but rare**: speedup > n can occur when parallelization also improves cache locality (each thread works on a smaller, cache-resident partition) or when the sequential version had pathological behavior. Investigate rather than celebrating.
- **Frequency throttling**: all-core turbo often reduces per-core clock, so measured per-core slowdown can masquerade as poor scaling.
- **Use multiple runs**: parallel timing is noisy; report medians and variance.

## 14. Exercises

1. **Amdahl calculation.** A program spends 30% of its time in a serial section. What is the maximum speedup on 8, 64, and 1024 processors? At what point does adding processors stop helping meaningfully (define "meaningfully" as <5% improvement)?

2. **Gustafson conversion.** A program has serial fraction s = 0.05 on one processor. Express the same workload under Gustafson's model on n processors and compute speedup for n = 16. Compare with Amdahl's prediction for the same serial fraction — explain the discrepancy in one paragraph.

3. **Roofline application.** A GPU has 30 TFLOP/s peak (FP32) and 1 TB/s memory bandwidth. A stencil kernel has arithmetic intensity 0.5 FLOP/byte. What fraction of peak is attainable? If you redesign the kernel to achieve AI = 8 FLOP/byte via register blocking, what changes?

4. **Isoefficiency reasoning.** An algorithm has overhead term proportional to n²/W. What is its isoefficiency function? Is it scalable to n = 10⁵ processors?

5. **Measurement critique.** A student reports 40× speedup on 32 cores for a parallel sort. List three legitimate explanations and three suspicious ones, and describe an experiment to distinguish them.

6. **Cost model.** Using T_p = 2 + 18/n + 5·√n (seconds, n processors), find the n that minimizes runtime and compute speedup and efficiency there.

## 15. Further Reading

- Amdahl, G. M. "Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities." AFIPS, 1967.
- Gustafson, J. L. "Reevaluating Amdahl's Law." *Communications of the ACM*, 1988.
- Williams, S., Waterman, A., Patterson, D. "Roofline: An Insightful Visual Performance Model for Multicore Architectures." *Communications of the ACM*, 2009.
- Grayson, J. et al. "Isoefficiency Functions: A Scalable and Symmetric Scaling Scheme for Parallel Algorithms." *IEEE TPDS*, 1990.
- Herlihy & Shavit, *The Art of Multiprocessor Programming* — work-depth model, Brent's theorem, and scheduling theory.

## Appendix A: Extended Performance Analysis

### A.1 Isoefficiency derivation, worked

Consider a parallel algorithm with sequential time `T₁ = W` and overhead `T_oh = c·n·g(n)` where g captures per-processor overhead growth. Efficiency is

```
E = W / (p·(W/p + c·n·g(n))) = W / (W + p·c·n·g(n))
```

For fixed E, the problem size must grow so that `p·c·n·g(n)` stays a fixed fraction of W. Since p ≈ n at full utilization, W must grow as Ω(n²·g(n)) in the worst case. For g(n) = O(1) (constant overhead per processor), isoefficiency is W = Θ(n²) — a demanding requirement that explains why some algorithms scale poorly despite low communication: the overhead term grows with processor count even when communication per processor is fixed.

For comparison, a perfectly scalable algorithm (e.g., embarrassingly parallel map) has T_oh independent of n → W = Θ(n) suffices — linear problem growth maintains efficiency, which is exactly Gustafson scaling.

### A.2 The 2.5D algorithm idea

On large clusters, a 3D process grid can reduce communication for dense linear algebra. Standard 2D decomposition of n×n matrices across a √p × √p process grid requires each process to own n/√p × n/√p blocks; each multiplication step exchanges O(n/√p) data per neighbor. A 3D decomposition adds a third dimension: each process owns a smaller n/p^(1/3)-sized cube, and a replication step broadcasts shared blocks — communication drops because each process holds less data but more processes share the broadcast cost. SUMMA and Cannon's algorithms are the 2D classics; 2.5D variants (COSMA) win at scale when memory per node is the binding constraint.

### A.3 Energy and dark silicon

At modern process nodes, power — not transistor count — limits multicore scaling ("dark silicon": a chip may only power a fraction of its transistors at once). Parallel efficiency must therefore be reported alongside **energy efficiency** (FLOPs/watt). A kernel achieving 90% of peak FLOPs at 3× the power of a 60%-efficient kernel may be the worse choice in a power-capped data center. Modern scheduling (heterogeneous cores, DVFS, race-to-halt) makes this a first-class concern in performance engineering.

### A.4 Benchmark methodology

Rigorous parallel benchmarks follow a protocol:

1. **Fix the problem or scale it deliberately** — report which (strong vs. weak scaling) and why.
2. **Warm up** caches and frequency governors; disable turbo variability or report it.
3. **Multiple repetitions** — parallel timing variance is high; report median and spread.
4. **Isolate communication** — measure compute-only vs. end-to-end; MPI ping-pong tests calibrate the machine's α/β.
5. **Use standard benchmarks** — HPL (dense LU), HPCG (sparse iterative, more representative), Graph500, STREAM (memory bandwidth) — for cross-machine comparison.
6. **Report efficiency curves**, not just speedup: E(n) = S(n)/n plotted vs. n reveals where scaling breaks down.

A common mistake: comparing parallel time against a *sequential baseline that wasn't optimized*. The fairest baseline is the best sequential code you can write — often a well-vectorized single-thread version beats a naive parallel one on small inputs.

## Appendix B: Speedup in the Wild — A Worked Case Study

Consider a molecular-dynamics inner loop parallelized across 32 cores. Sequential runtime: 100 s. Parallel runtime measured: 4.5 s → speedup 22.2, efficiency 69%. Profiling reveals:

- 15% of sequential time is neighbor-list construction (serial due to shared data structure).
- 70% is force computation (perfectly parallel).
- 15% is I/O and reduction overhead.

Applying Amdahl: serial fraction ≈ 0.15 + small overhead ≈ 0.20 → max speedup ≈ 1/(0.2 + 0.8/32) ≈ 4.4?? — clearly wrong vs. measured 22.2. The resolution: Amdahl's serial fraction must be computed against *parallel runtime*, not sequential. Parallel time ≈ serial_time + parallel_time/32 + overhead = 15 + 70/32 + 15 = 32.2 s predicted vs. 4.5 s measured — the discrepancy means our serial estimate was wrong: the "serial" 15% of force work is actually also parallelizable, or overlapped with I/O. This illustrates the practical lesson: **Amdahl's law gives an upper bound only when the serial fraction is truly irreducible**; profiling must identify which parts genuinely can't be parallelized, and even "serial" code can often be pipelined or overlapped.

A second phenomenon: superlinear speedup. If the parallel version partitions data so each thread's working set fits in L2 while the sequential version thrashed L3, measured speedup can exceed p. This is real but fragile — it depends on cache behavior, not algorithmic parallelism, and disappears when problem size changes.

### B.1 The scalability checklist

Before claiming a parallel program "scales," verify:

1. Speedup curve is monotonic (no cliff where communication dominates).
2. Efficiency stays above ~50% at target scale, or the problem size grows to compensate (weak scaling).
3. Load imbalance < 10% (measure per-thread times).
4. Communication < 30% of runtime (MPI tracing / `nsys` / `perf`).
5. Memory bandwidth not saturated (check `perf stat` memory counters or NVIDIA `ncu` on GPUs).
