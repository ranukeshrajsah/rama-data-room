---
id: "13-14"
title: "Performance Analysis: CPI, IPC, Amdahl's Law, and Roofline Model"
domain: "Computer Architecture"
subdomain: "Performance Analysis"
abstract: "A systematic treatment of computer performance analysis: CPI/IPC metrics, Amdahl's law and Gustafson's law, the Roofline model, benchmark suites, memory-bound vs. compute-bound analysis, and the relationship between microarchitectural parameters and achievable performance."
keywords: ["performance", "CPI", "IPC", "Amdahl's law", "Gustafson's law", "Roofline", "benchmark", "throughput", "latency"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.8"
sources:
  - "Hennessy & Patterson, Computer Architecture: A Quantitative Approach"
  - "Amdahl, 'Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities' (1967)"
  - "Williams et al., 'Roofline: An Insightful Visual Performance Model' (2009)"
evidence_class: "widely_accepted_practice"
related: ["13-11", "13-12", "13-15"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/14_performance_analysis.md
document_type: document
last_reviewed: 2026-12-01
---

# Performance Analysis

## 1. Performance Metrics

### CPI and IPC

- **CPI (Cycles Per Instruction)**: average clock cycles per instruction.
  Lower is better. CPI = 1 means one instruction per cycle.
- **IPC (Instructions Per Cycle)**: inverse of CPI. Higher is better. IPC = 4
  means four instructions per cycle.

Modern high-performance cores achieve IPC of 3-6 on typical workloads; IPC
above 1 requires superscalar execution.

### Clock Frequency

Higher clock frequency → more cycles per second → more instructions per
second (if IPC constant). But frequency is limited by pipeline depth, power,
and thermal constraints.

### Execution Time

The fundamental metric: time to complete a task. Determined by:

```
Execution Time = (Instruction Count × CPI) / Clock Frequency
```

Or equivalently:

```
Execution Time = Instruction Count / (IPC × Clock Frequency)
```

## 2. Amdahl's Law

**Amdahl's Law** (1967) limits speedup from parallelization:

```
Speedup = 1 / ((1 - p) + p/n)
```

Where `p` = fraction of time parallelizable, `n` = number of processors.

As `n → ∞`, speedup → `1/(1-p)`. Even 90% parallelizable code has max
speedup of 10× regardless of core count.

Implication: serial portions dominate; optimizing them is critical.

## 3. Gustafson's Law

**Gustafson's Law** (1988) offers a different perspective: as problem size
grows, the parallelizable fraction grows too.

```
Speedup = (s + p×n) / (s + p)
```

Where `s` = serial fraction, `p` = parallel fraction, `n` = processors.

Gustafson argues that for scalable problems, adding processors allows
larger problem sizes, making parallel work dominate. Both laws are valid;
the choice depends on whether problem size is fixed (Amdahl) or scales
(Gustafson).

## 4. The Roofline Model

The **Roofline model** (Williams et al. 2009) provides a visual performance
model:

```
Performance (FLOPS)
    ↑
    │                    ╱─────── Compute Bound
    │                   ╱        (peak FLOPS)
    │                  ╱
    │                 ╱
    │                ╱
    │               ╱ Memory Bound
    │              ╱  (bandwidth × arithmetic intensity)
    │             ╱
    │            ╱
    │           ╱
    │          ╱
    │         ╱
    │        ╱
    │       ╱
    │      ╱
    │     ╱
    │    ╱
    │   ╱
    │  ╱
    │ ╱
    │╱
    └──────────────────────────→ Arithmetic Intensity (FLOPs/byte)
        0                    ridge point
```

- **X-axis**: arithmetic intensity = FLOPs per byte of memory traffic.
- **Y-axis**: performance in FLOPS.
- **Memory roof**: performance = memory bandwidth × arithmetic intensity.
- **Compute roof**: peak FLOPS (fixed).
- **Ridge point**: where memory roof meets compute roof.

Workloads left of ridge point are **memory-bound**; right are **compute-bound**.

Applications:

- Determine whether to optimize memory bandwidth or compute throughput.
- Compare hardware: higher ridge point → better for compute-bound; higher
  memory bandwidth → better for memory-bound.
- Guide algorithm design: increase arithmetic intensity to move right on
  the roofline.

## 5. Benchmark Suites

Standard benchmarks for measuring performance:

- **SPEC CPU**: general-purpose computing (SPEC CPU2017).
- **SPEC GPU**: graphics and compute workloads.
- **LINPACK/HPL**: dense linear algebra, used for TOP500 supercomputer
  rankings.
- **STREAM**: memory bandwidth benchmark.
- **MLPerf**: machine learning training/inference.
- **Dhrystone/Microbenchmarks**: synthetic, often misleading.

Benchmark caveats: synthetic benchmarks may not represent real workloads;
compiler optimizations can inflate results; thermal throttling affects
sustained performance.

## 6. Memory-Bound vs. Compute-Bound

- **Memory-bound**: performance limited by memory bandwidth/latency. Common
  in: pointer chasing, sparse matrix operations, certain ML inference.
  Optimize: prefetching, better locality, higher bandwidth memory (HBM).
- **Compute-bound**: performance limited by ALU/FPU throughput. Common in:
  dense linear algebra, scientific computing, ML training. Optimize: SIMD,
  more cores, higher clock, specialized units (tensor cores).

## 7. Microarchitectural Parameters and Performance

Key parameters affecting performance:

| Parameter | Effect |
|---|---|
| Clock frequency | Linear: higher f → higher performance (if IPC constant) |
| IPC | Linear: higher IPC → higher performance |
| Pipeline depth | Deeper → higher f but higher branch penalty |
| Issue width | Wider → higher IPC potential |
| Cache size/associativity | Larger → fewer misses → higher effective IPC |
| Memory bandwidth | Higher → better for memory-bound workloads |
| Branch prediction accuracy | Higher → fewer stalls → higher IPC |
| OOO window size | Larger → more ILP → higher IPC (with diminishing returns) |

## 8. Scalability and Diminishing Returns

- **Amdahl's law**: serial fraction limits multicore speedup.
- **Gustafson's law**: larger problems scale better.
- **Cache scalability**: larger caches have diminishing returns; coherence
  overhead grows with core count.
- **Memory bandwidth**: often the bottleneck for manycore; HBM helps GPUs
  but CPU memory bandwidth is more limited.

## 10. Worked Example: Roofline Analysis of a Kernel

A kernel does 100 GFLOP on 10 GB of data:

```
Machine: 100 GFLOP/s peak, 50 GB/s memory bandwidth
Arithmetic intensity = 100 GFLOP / 10 GB = 10 FLOP/byte
Ridge point = 100 GFLOP/s ÷ 50 GB/s = 2 FLOP/byte
Since 10 > 2 → compute-bound
Time = 100 GFLOP / 100 GFLOP/s = 1.0 s
```

If intensity were 1 FLOP/byte: memory-bound, time = 10 GB / 50 GB/s =
0.2 s (5× faster than compute-bound case would suggest — the kernel
"wastes" 80% of FLOPs waiting for data).

**Applying to real kernels:**
- ` daxpy` (y += a*x): 2 FLOP/element, 24 bytes/element (3 arrays) →
  0.083 FLOP/byte → deeply memory-bound.
- `matmul` (C += A*B): 2 FLOP per MAC, ~0.05 bytes/MAC with tiling →
  ~40 FLOP/byte → compute-bound on most machines.

## 11. CPI Decomposition: Where Cycles Go

Total CPI = base CPI + hazard penalties:

```
CPI = 1 (ideal issue) 
    + load-use stalls (13-05 §10)
    + branch mispredicts (13-07)
    + cache miss stalls (13-09)
    + ROB/full stalls (resource limits)
    + store-forwarding/replay stalls
```

**Example breakdown (illustrative, SPEC CPU2017-like):**

| Component | CPI contribution |
|---|---|
| Ideal superscalar | 0.25 (4-wide retire) |
| Load-use | +0.3 |
| Branch misses | +0.15 |
| L1/L2 misses | +0.4 |
| L3/DRAM misses | +0.8 |
| ROB/scheduler full | +0.2 |
| **Total** | **~2.1** |

At 3 GHz, 4-wide retire: peak IPC=4, actual ~1.9 → ~50% efficiency —
typical for real workloads.

## 12. Performance Counters: Measuring, Not Guessing

Modern CPUs expose hundreds of performance counters (Intel PMU, AMD
IBS, ARM SPE). Key events:

- `instructions retired` / `cycles` → actual IPC.
- `branch-misses` / `branches` → prediction accuracy.
- `L1D.REPLACEMENT` / `LLC.MISS` → cache behavior.
- `RESOURCE_STALLS.*` → which structure is the bottleneck (RS full,
  ROB full, LSQ full, mem port busy).
- `OFFCORE_RESPONSE.*` → DRAM/other-socket traffic.

**Workflow:** run `perf stat` / `perf record` → identify top stall
event → optimize that (prefetch for cache, reduce branches for
prediction, software pipelining for load-use). This is the standard
performance-engineering loop.

## 13. Scalability: Strong vs. Weak Scaling

- **Strong scaling:** fixed problem size, more cores → speedup limited
  by serial fraction (Amdahl) and synchronization overhead.
- **Weak scaling:** problem size grows with cores → maintains per-core
  work, tests parallel efficiency (throughput).

**Example:** a CFD simulation on 1024 cores:
- Strong scaling from 64→1024 cores: if 5% serial + 10% communication
  overhead → max speedup ~8×, not 16×.
- Weak scaling (16× bigger mesh): near-linear if communication is
  local (stencil neighbors) — domain decomposition is key.

## 14. The Memory Wall and Why It Matters

CPU performance doubles every ~2 years (historically); DRAM latency
improves ~7%/year. The gap is the **memory wall** — processors spend
increasingly more time waiting for data. Mitigations:

- **Cache hierarchy** (13-09): hide latency with fast on-chip storage.
- **Prefetching:** turn misses into hits.
- **MLP (memory-level parallelism):** issue multiple independent misses
  concurrently — OOO cores have 10–16 outstanding misses.
- **Near-memory processing:** processing-in-memory (PIM), HBM-PIM,
  UPMEM — move compute to where data lives (42_EMERGING).
- **New memory tech:** HBM (high bandwidth), CXL (cache-coherent
  interconnect), optical interconnects (15-04/15-05).

## 15. Exercises

1. A kernel has arithmetic intensity 0.5 FLOP/byte on a machine with
   ridge point 4 FLOP/byte. Is it compute or memory bound? If you
   double FLOPs via better vectorization, does time halve?
2. Use `perf stat` on a loop you write. Report IPC, branch-miss rate,
   L1/L2 miss rates. Which is the top CPI contributor?
3. A program scales from 1→64 cores with 85% parallel efficiency.
   Compute speedup. If you add 2× cores but efficiency drops to 70%,
   is it worth it?
4. Design a roofline plot for a machine with 50 GFLOP/s and 25 GB/s.
   Mark the ridge point. Where do `daxpy`, `matmul`, `fft`, and
   `graph traversal` fall?

## 16. Amdahl's Law in Practice: The Serial Fraction

Amdahl's law: speedup = 1 / (s + p/n) where s = serial fraction, p =
parallel fraction, n = cores.

**Realistic serial fractions:**

| Workload | Serial fraction | Max speedup (∞ cores) |
|---|---|---|
| Embarrassingly parallel (rendering) | ~2% | 50× |
| Scientific simulation | ~5% | 20× |
| Database query | ~10-20% | 5-10× |
| Web server | ~15-30% | 3-6× |
| OS kernel / general app | ~30-50% | 2-3× |

**The hidden serial costs:**
- Initialization/finalization (reading input, writing output).
- Synchronization barriers (every parallel region has a join).
- Load imbalance (some threads finish early, wait at barrier).
- Serial dependencies in the algorithm itself (recurrence, global
  reductions).

**Example:** a "90% parallel" program on 64 cores with perfect scaling
of the parallel part: speedup = 1/(0.1 + 0.9/64) = 8.1× — not 64×.
The serial 10% dominates. This is why algorithmic parallelism (reducing
the serial fraction) beats adding cores.

## 17. Gustafson's Law: Scaling the Problem

Gustafson's law (weak scaling): if you scale the problem size with the
core count, speedup = s + p×n — linear in n if s is small.

**Example:** a weather simulation on 1 core takes 1 hour for a 100×100
grid. On 100 cores, simulate a 1000×1000 grid (100× more work) in the
same 1 hour — speedup = 100× because the problem grew.

This is why HPC benchmarks (TOP500, ML training) use weak scaling —
they care about throughput on bigger problems, not latency on fixed
ones.

## 18. Roofline in Practice: A Case Study

Take a stencil computation (e.g., heat equation): each point needs
its 4 neighbors → 5 loads + 1 store per point, ~6×8 = 48 bytes/point
(with cache reuse, effectively ~12 bytes/point from DRAM).

```
Arithmetic intensity = 2 FLOP / 12 bytes = 0.17 FLOP/byte
Ridge point = 100 GFLOP/s / 50 GB/s = 2 FLOP/byte
0.17 << 2 → deeply memory-bound
```

Even a perfect FP64 unit can't help — the kernel is DRAM-bandwidth-
bound. Optimizations:
- **Temporal blocking:** keep a tile in cache across multiple time steps
  → increases arithmetic intensity by reusing data.
- **Spatial blocking:** process a 2D tile that fits in L2 → neighbors
  are cache hits, not DRAM misses.
- **Vectorization:** process 4–8 points per instruction → more FLOPs
  per byte fetched (if compute were the bottleneck, which it isn't).

The roofline tells you *which* optimization matters — for memory-bound
kernels, cache blocking beats FLOP optimization.

## 19. Exercises (continued)

5. A program has 5% serial, 95% parallel. Compute speedup on 16, 64,
   256 cores. At what core count does adding cores stop helping?
6. A memory-bound kernel has arithmetic intensity 0.2 FLOP/byte. You
   can either (a) double the FLOPs via AVX-512, or (b) halve the bytes
   via cache blocking. Which helps more? Why?
7. Use `perf stat` on a real program. Report IPC, cache miss rates,
   branch miss rate. Identify the top bottleneck using the CPI
   decomposition from §11.
8. Design a roofline plot for a GPU: 100 TFLOP/s FP16, 3 TB/s HBM3.
   Ridge point = 33 FLOP/byte. Where do matmul (200 FLOP/byte),
   elementwise add (0.1), and attention (varies) fall?

## 29. Amdahl's Law and Gustafson's Law in Practice

**Amdahl's law** (strong scaling): speedup = 1 / (s + p/n) where s =
serial fraction, p = parallel fraction, n = cores.

**Realistic serial fractions:**

| Workload | Serial fraction | Max speedup (∞ cores) |
|---|---|---|
| Embarrassingly parallel | ~2% | 50× |
| Scientific simulation | ~5% | 20× |
| Database query | ~10–20% | 5–10× |
| Web server | ~15–30% | 3–6× |
| General app | ~30–50% | 2–3× |

**Hidden serial costs:** initialization, synchronization barriers,
load imbalance, serial dependencies.

**Gustafson's law** (weak scaling): if problem size grows with cores,
speedup = s + p×n — linear in n if s is small. This is why HPC
benchmarks use weak scaling — they care about throughput on bigger
problems, not latency on fixed ones.

## 30. Roofline Analysis: A Practical Guide

**Roofline model:** performance ≤ min(compute peak, bandwidth ×
arithmetic intensity).

```
        Performance
            |
   Compute  |-------/
   bound    |      /
            |     /  Memory bound
            |    /
            |   /
            +--+-------- Arithmetic intensity
               Ridge point
```

**Ridge point** = compute peak / bandwidth — the intensity above which
compute-bound, below which memory-bound.

**Example:** a machine with 100 GFLOP/s and 50 GB/s → ridge point =
2 FLOP/byte. A kernel with 10 FLOP/byte is compute-bound; 0.5 FLOP/byte
is memory-bound.

## 31. Exercises (continued)

33. A program has 5% serial, 95% parallel. Compute speedup on 16, 64,
    256 cores. At what core count does adding cores stop helping?
34. A memory-bound kernel has arithmetic intensity 0.2 FLOP/byte. You
    can either (a) double FLOPs via AVX-512, or (b) halve bytes via
    cache blocking. Which helps more? Why?
35. Use `perf stat` on a real program. Report IPC, cache miss rates,
    branch miss rate. Identify the top bottleneck.
36. Design a roofline plot for a GPU: 100 TFLOP/s FP16, 3 TB/s HBM3.
    Ridge point = 33 FLOP/byte. Where do matmul, elementwise add, and
    attention fall?

## 32. CPI Decomposition: Where Cycles Go

Total CPI = base CPI + hazard penalties:

```
CPI = 1 (ideal issue)
    + load-use stalls (13-05 §10)
    + branch mispredicts (13-07)
    + cache miss stalls (13-09)
    + ROB/full stalls (resource limits)
    + store-forwarding/replay stalls
```

**Example breakdown (illustrative, SPEC CPU2017-like):**

| Component | CPI contribution |
|---|---|
| Ideal superscalar | 0.25 (4-wide retire) |
| Load-use | +0.3 |
| Branch misses | +0.15 |
| L1/L2 misses | +0.4 |
| L3/DRAM misses | +0.8 |
| ROB/scheduler full | +0.2 |
| **Total** | **~2.1** |

At 3 GHz, 4-wide retire: peak IPC=4, actual ~1.9 → ~50% efficiency —
typical for real workloads.

## 33. Performance Counters: Measuring, Not Guessing

Modern CPUs expose hundreds of performance counters (Intel PMU, AMD
IBS, ARM SPE). Key events:

- `instructions retired` / `cycles` → actual IPC.
- `branch-misses` / `branches` → prediction accuracy.
- `L1D.REPLACEMENT` / `LLC.MISS` → cache behavior.
- `RESOURCE_STALLS.*` → which structure is the bottleneck.
- `OFFCORE_RESPONSE.*` → DRAM/other-socket traffic.

**Workflow:** run `perf stat` / `perf record` → identify top stall
event → optimize that (prefetch for cache, reduce branches for
prediction, software pipelining for load-use).

## 34. Exercises (continued)

37. A program has 5% serial, 95% parallel. Compute speedup on 16, 64,
    256 cores. At what core count does adding cores stop helping?
38. A memory-bound kernel has arithmetic intensity 0.2 FLOP/byte. You
    can either (a) double FLOPs via AVX-512, or (b) halve bytes via
    cache blocking. Which helps more? Why?
39. Use `perf stat` on a real program. Report IPC, cache miss rates,
    branch miss rate. Identify the top bottleneck.
40. Design a roofline plot for a GPU: 100 TFLOP/s FP16, 3 TB/s HBM3.
    Ridge point = 33 FLOP/byte. Where do matmul, elementwise add, and
    attention fall?

## 32. CPI Decomposition: Where Cycles Go

Total CPI = base CPI + hazard penalties:

```
CPI = 1 (ideal issue)
    + load-use stalls (13-05 §10)
    + branch mispredicts (13-07)
    + cache miss stalls (13-09)
    + ROB/full stalls (resource limits)
    + store-forwarding/replay stalls
```

**Example breakdown (illustrative, SPEC CPU2017-like):**

| Component | CPI contribution |
|---|---|
| Ideal superscalar | 0.25 (4-wide retire) |
| Load-use | +0.3 |
| Branch misses | +0.15 |
| L1/L2 misses | +0.4 |
| L3/DRAM misses | +0.8 |
| ROB/scheduler full | +0.2 |
| **Total** | **~2.1** |

At 3 GHz, 4-wide retire: peak IPC=4, actual ~1.9 → ~50% efficiency —
typical for real workloads.

## 33. Performance Counters: Measuring, Not Guessing

Modern CPUs expose hundreds of performance counters (Intel PMU, AMD
IBS, ARM SPE). Key events:

- `instructions retired` / `cycles` → actual IPC.
- `branch-misses` / `branches` → prediction accuracy.
- `L1D.REPLACEMENT` / `LLC.MISS` → cache behavior.
- `RESOURCE_STALLS.*` → which structure is the bottleneck.
- `OFFCORE_RESPONSE.*` → DRAM/other-socket traffic.

**Workflow:** run `perf stat` / `perf record` → identify top stall
event → optimize that (prefetch for cache, reduce branches for
prediction, software pipelining for load-use).

## 34. Exercises (continued)

37. A program has 5% serial, 95% parallel. Compute speedup on 16, 64,
    256 cores. At what core count does adding cores stop helping?
38. A memory-bound kernel has arithmetic intensity 0.2 FLOP/byte. You
    can either (a) double FLOPs via AVX-512, or (b) halve bytes via
    cache blocking. Which helps more? Why?
39. Use `perf stat` on a real program. Report IPC, cache miss rates,
    branch miss rate. Identify the top bottleneck.
40. Design a roofline plot for a GPU: 100 TFLOP/s FP16, 3 TB/s HBM3.
    Ridge point = 33 FLOP/byte. Where do matmul, elementwise add, and
    attention fall?

## 35. Roofline Analysis: A Practical Guide

**Roofline model:** performance ≤ min(compute peak, bandwidth ×
arithmetic intensity).

```
        Performance
            |
   Compute  |-------/
   bound    |      /
            |     /  Memory bound
            |    /
            |   /
            +--+-------- Arithmetic intensity
               Ridge point
```

**Ridge point** = compute peak / bandwidth — the intensity above which
compute-bound, below which memory-bound.

**Example:** a machine with 100 GFLOP/s and 50 GB/s → ridge point =
2 FLOP/byte. A kernel with 10 FLOP/byte is compute-bound; 0.5 FLOP/byte
is memory-bound.

## 36. Exercises (continued)

41. A program has 5% serial, 95% parallel. Compute speedup on 16, 64,
    256 cores. At what core count does adding cores stop helping?
42. A memory-bound kernel has arithmetic intensity 0.2 FLOP/byte. You
    can either (a) double FLOPs via AVX-512, or (b) halve bytes via
    cache blocking. Which helps more? Why?
43. Use `perf stat` on a real program. Report IPC, cache miss rates,
    branch miss rate. Identify the top bottleneck.
44. Design a roofline plot for a GPU: 100 TFLOP/s FP16, 3 TB/s HBM3.
    Ridge point = 33 FLOP/byte. Where do matmul, elementwise add, and
    attention fall?

## 9. Summary

- Metrics: CPI/IPC, clock frequency, execution time.
- Amdahl's law: serial fraction limits speedup.
- Gustafson's law: larger problems scale better.
- Roofline model: memory vs. compute bound, arithmetic intensity.
- Benchmarks: SPEC, LINPACK, STREAM, MLPerf.
- Memory-bound vs. compute-bound optimization strategies.
- Microarchitectural parameters: frequency, IPC, pipeline, issue width,
  cache, bandwidth, prediction.
- Scalability: diminishing returns, coherence overhead, memory bandwidth.
