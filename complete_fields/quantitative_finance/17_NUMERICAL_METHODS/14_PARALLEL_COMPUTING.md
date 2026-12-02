---
title: "14 — Parallel and High-Performance Computing"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/14_PARALLEL_COMPUTING.md
document_type: document
last_reviewed: 2026-11-30
amdahl_s_law: "speedup $S = 1/(f + (1-f)/p)$ where $f$ is the serial fraction and $p$ is the number of processors. For $f = 0.1$ and $p = 100$, max speedup is 10x — the serial 10% dominates. **Gustafson's law** (for scaled problems): speedup $S = p - f(p-1)$ — if the problem size grows with $p$, near-linear speedup is achievable. Most finance workloads (MC paths, portfolio positions) scale with problem size — Gustafson applies."
---
# 14 — Parallel and High-Performance Computing

## 14.1 Why parallel computing matters in finance

Modern quantitative finance workloads are compute-intensive: Monte Carlo simulations ($10^6$–$10^9$ paths), large-scale optimizations ($n \sim 10^4$–$10^6$ variables), high-frequency data processing ($10^6$+ ticks/sec), and machine learning training. Single-core performance has plateaued — parallelism is the only path to further speedup.

**Amdahl's law:** speedup $S = 1/(f + (1-f)/p)$ where $f$ is the serial fraction and $p$ is the number of processors. For $f = 0.1$ and $p = 100$, max speedup is 10x — the serial 10% dominates. **Gustafson's law** (for scaled problems): speedup $S = p - f(p-1)$ — if the problem size grows with $p$, near-linear speedup is achievable. Most finance workloads (MC paths, portfolio positions) scale with problem size — Gustafson applies.

## 14.2 Parallel programming models

### 14.2.1 Shared memory: OpenMP

OpenMP parallelizes loops across threads sharing memory:

```c
#pragma omp parallel for reduction(+:sum)
for (int i = 0; i < N; i++) {
    sum += payoff(path[i]);
}
```

- **Threads:** lightweight, share address space — low overhead for fine-grained parallelism.
- **Fork-join:** the master thread forks worker threads, they execute the loop body in parallel, then join.
- **Reductions:** `reduction(+:sum)` automatically handles the summation — each thread accumulates locally, results are combined at the end.
- **Best for:** multi-core CPUs (4–64 cores), shared-memory systems.

**In finance:** Monte Carlo path simulation (embarrassingly parallel — each path independent), portfolio optimization (parallel gradient evaluations), historical simulation (parallel scenario generation).

### 14.2.2 Distributed memory: MPI

MPI (Message Passing Interface) coordinates processes on separate nodes with distributed memory:

```c
MPI_Init(&argc, &argv);
MPI_Comm_rank(MPI_COMM_WORLD, &rank);
MPI_Comm_size(MPI_COMM_WORLD, &size);
// Each process handles paths[rank::size]
for (int i = rank; i < N; i += size) {
    local_sum += payoff(path[i]);
}
MPI_Reduce(&local_sum, &global_sum, 1, MPI_DOUBLE, MPI_SUM, 0, MPI_COMM_WORLD);
MPI_Finalize();
```

- **Processes:** heavy-weight, separate address spaces — communicate via explicit messages.
- **Collective operations:** `MPI_Reduce` (sum across processes), `MPI_Bcast` (broadcast), `MPI_Allreduce` (reduce + broadcast) — the workhorses.
- **Best for:** clusters (10–1000+ nodes), supercomputers, problems too large for single-node memory.

**In finance:** large-scale Monte Carlo (paths distributed across nodes), distributed backtesting, parallel calibration (each node evaluates a parameter subset).

### 14.2.3 GPUs: CUDA and OpenCL

GPUs have thousands of lightweight cores optimized for data-parallel workloads — ideal for Monte Carlo and matrix operations:

```cuda
__global__ void mc_kernel(double* paths, double* payoffs, int N) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < N) {
        payoffs[i] = payoff(paths[i]);
    }
}
```

- **Threads:** massive parallelism (10,000+ threads), but with constraints (no recursion, limited branching, shared memory per block).
- **Memory hierarchy:** global memory (slow, large), shared memory (fast, small, per-block), registers (fastest, per-thread) — cache blocking essential.
- **Best for:** Monte Carlo (each path is an independent thread), matrix operations (BLAS on GPU), deep learning (neural network training).

**In finance:** GPU-accelerated Monte Carlo (10–100x speedup over CPU), GPU-accelerated PDE solvers, GPU-accelerated ML training.

### 14.2.4 Hybrid models

Real-world systems combine models: MPI across nodes + OpenMP within nodes + CUDA within cores. A typical cluster: 10 nodes × 32 cores × 1 GPU = 320 CPU threads + 10 GPUs. The programming challenge is orchestrating all three levels.

## 14.3 Parallel algorithm design

### 14.3.1 Embarrassingly parallel

No communication needed — each task independent. Examples: Monte Carlo paths, parameter sweep, independent backtests. Achieves near-linear speedup.

### 14.3.2 Data parallel

Same computation on different data — distribute data across processors. Examples: parallel matrix multiplication (each processor handles a block), parallel reduction (each processor sums a subset). Requires communication for reductions and shared data.

### 14.3.3 Task parallel

Different computations on different data — pipeline stages, producer-consumer. Examples: data loading → computation → aggregation. Requires synchronization and load balancing.

### 14.3.4 Domain decomposition

Partition the problem domain (spatial, temporal, parameter) across processors. Examples: PDE solvers (each processor handles a subdomain), parallel FFT (each processor handles a frequency band). Requires communication at boundaries.

## 14.4 Load balancing and synchronization

- **Static partitioning:** divide work evenly upfront — simple but can lead to load imbalance if task times vary.
- **Dynamic scheduling:** work queue with atomic fetch — `#pragma omp schedule(dynamic)` — workers grab tasks as they finish. Essential for irregular workloads (variable-length Monte Carlo paths).
- **Work stealing:** idle processors steal tasks from busy ones — used in task-based runtimes (Intel TBB, Cilk).
- **Barrier synchronization:** all processors wait at a barrier before proceeding — necessary for iterative algorithms (each iteration depends on the previous) but costly for large $p$.

## 14.5 Memory hierarchy and cache optimization

Modern CPUs have a deep memory hierarchy:

| Level | Size | Latency | Bandwidth |
|---|---|---|---|
| Registers | ~100 bytes | ~1 cycle | ~10 TB/s |
| L1 cache | ~32 KB | ~4 cycles | ~1 TB/s |
| L2 cache | ~256 KB | ~12 cycles | ~100 GB/s |
| L3 cache | ~8–32 MB | ~40 cycles | ~50 GB/s |
| Main memory | ~100 GB | ~200 cycles | ~25 GB/s |
| SSD/NVMe | ~1 TB | ~100,000 cycles | ~7 GB/s |

**Cache blocking** (tiling) improves locality: process data in blocks that fit in cache, reusing loaded data before eviction. For matrix multiplication, blocking reduces memory traffic from $O(n^3)$ to $O(n^3/B)$ where $B$ is the block size. For Monte Carlo, blocking means processing paths in batches that fit in cache.

**False sharing:** when two threads write to different variables on the same cache line, the cache line ping-pongs between cores — devastating performance. Pad structures to cache-line boundaries (64 bytes on x86).

## 14.6 Vectorization (SIMD)

Single Instruction Multiple Data (SIMD) processes multiple data elements per instruction:

- **AVX2:** 256-bit vectors — 4 doubles or 8 floats per instruction.
- **AVX-512:** 512-bit vectors — 8 doubles or 16 floats per instruction.
- **SSE:** 128-bit vectors — 2 doubles or 4 floats per instruction.

**Auto-vectorization:** compilers can automatically vectorize simple loops — `-O3 -mavx2` flags. **Manual vectorization:** intrinsics (`_mm256_add_pd`, `_mm256_mul_pd`) or libraries (Intel MKL, OpenBLAS) for explicit control.

**In finance:** vectorize payoff computations (each element of the payoff vector is independent), vectorize random number generation (generate 4–8 uniforms per instruction), vectorize matrix operations (BLAS level-1/2/3).

## 14.7 GPU programming details

### 14.7.1 CUDA architecture

- **Grid:** the entire computation space — divided into **blocks**.
- **Block:** a group of threads that share memory and can synchronize — up to 1024 threads per block.
- **Thread:** the smallest unit — executes the kernel function.
- **Warp:** 32 threads that execute in lockstep — divergence (different branches) serializes execution.

**Memory:**
- **Global memory:** high latency (~400 cycles), high bandwidth (~1 TB/s) — cache with shared memory.
- **Shared memory:** low latency (~30 cycles), low bandwidth (~20 TB/s) — per-block, manually managed.
- **Registers:** fastest (~1 cycle) — per-thread, limited (~255 per thread).
- **Constant memory:** cached, read-only — for kernel parameters.
- **Texture memory:** cached, read-only, optimized for spatial locality — for grid data.

**Optimization:** minimize global memory accesses, maximize shared memory usage, avoid branch divergence, use coalesced memory access (adjacent threads access adjacent memory).

### 14.7.2 CuPy, Numba, PyTorch

- **CuPy:** NumPy-like GPU arrays — `cupy.array` operations run on GPU automatically.
- **Numba:** JIT-compiles Python to CUDA — `@cuda.jit` decorator.
- **PyTorch/TensorFlow:** GPU-accelerated tensor operations — automatic differentiation on GPU.

## 14.8 Parallel Monte Carlo: a case study

Pricing a basket option on 50 assets with $10^6$ paths:

**Single core:** $10^6$ paths × 50 assets × 252 time steps × ~10 flops = $1.26 \times 10^{11}$ flops — ~10 minutes at 200 MFLOPS.

**32-core CPU (OpenMP):** ~20 seconds — near-linear speedup (embarrassingly parallel).

**GPU (CUDA):** $10^6$ paths distributed across 10,000 threads — ~1 second — 600x speedup over single core.

**Optimization:** use Brownian bridge construction (reduces effective dimension), antithetic variates (halves variance), control variates (reduces variance by 80%) — combined with GPU parallelism, achieve $10^9$ paths in minutes.

## 14.9 Distributed computing frameworks

- **MPI:** low-level, maximum control — the standard for HPC clusters.
- **Apache Spark:** high-level, fault-tolerant, Python/Scala API — good for data processing, less suited for low-latency numerical computing.
- **Dask:** Python-native parallel computing — integrates with NumPy, pandas, scikit-learn.
- **Ray:** distributed task execution — good for ML training and hyperparameter tuning.
- **SLURM:** job scheduler for HPC clusters — manages resource allocation.

**In finance:** Spark for historical data processing, Dask for parallel backtesting, Ray for distributed RL training, MPI for production Monte Carlo engines.

## 14.10 Performance profiling and debugging

- **Profiling tools:** `perf` (Linux), `vtune` (Intel), `nsys`/`nvprof` (NVIDIA), `gprof` (GCC).
- **Timing:** `chrono` (C++), `time.perf_counter` (Python), `cudaEvent` (CUDA).
- **Common bottlenecks:** memory bandwidth (not compute), cache misses, branch misprediction, false sharing, load imbalance.
- **Debugging:** race conditions (use thread sanitizers), deadlocks (use MPI debuggers), numerical issues (check for NaN/Inf).

## 14.11 References

- Quinn, M. J. (2008). *Parallel Programming in C with MPI and OpenMP*. McGraw-Hill.
- Gropp, W., Lusk, E. & Thakur, R. (2014). *Using MPI: Portable Parallel Programming with the Message-Passing Interface*, 3rd ed. MIT Press.
- Kirk, D. B. & Hwu, W.-M. W. (2016). *Programming Massively Parallel Processors: A Hands-on Approach*, 4th ed. Morgan Kaufmann.
- Sanders, P. & Traband, J. (2022). *Introduction to High Performance Computing for Scientists and Engineers*. CRC Press.
- Blaha, P. et al. (2020). *Optimizing HPC Applications with Intel Compilers*. Intel Press.
- Amdahl, G. M. (1967). "Validity of the single processor approach to achieving large scale computing capabilities." *AFIPS*.
- Gustafson, J. L. (1988). "Reevaluating Amdahl's law." *Commun. ACM* 31(5).
- Patterson, D. A. & Hennessy, J. L. (2017). *Computer Organization and Design*, 6th ed. Morgan Kaufmann.
