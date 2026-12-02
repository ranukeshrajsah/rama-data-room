---
id: conc-009
title: GPU Computing
domain: concurrency_and_parallelism
subdomain: gpu_computing
abstract: General-purpose computing on GPUs — the GPU architecture (SIMT, CUDA cores, memory hierarchy), programming models (CUDA, OpenCL), and the applications (machine learning, scientific computing, graphics) that exploit GPU parallelism.
keywords: [GPU, CUDA, OpenCL, SIMT, CUDA core, GPU memory, parallel computing, machine learning, scientific computing]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["NVIDIA CUDA documentation", "Khronos OpenCL specification", "CUDA C++ Programming Guide", "GPU Gems"]
evidence_class: widely_accepted_practice
related: ["conc-002", "conc-008", "conc-010"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/18_CONCURRENCY_AND_PARALLELISM/09_gpu_computing.md
document_type: document
last_reviewed: 2026-11-25
---

# GPU Computing

## 1. Introduction

GPU computing is the use of graphics processing units (GPUs) for general-purpose computation. GPUs are highly parallel processors designed for graphics rendering but increasingly used for machine learning, scientific computing, and data processing. GPU computing exploits massive parallelism to achieve high performance on data-parallel workloads.

This treatise covers GPU computing: GPU architecture, programming models (CUDA, OpenCL), and applications. It builds on the parallelism and parallel algorithms treatises and complements the distributed memory parallelism treatise.

## 2. GPU Architecture

### 2.1 SIMT model

GPUs use SIMT (Single Instruction, Multiple Threads) execution: a single instruction is executed by multiple threads simultaneously. This is different from SIMD (Single Instruction, Multiple Data) which operates on vectors; SIMT operates on threads with individual program counters.

### 2.2 CUDA cores

CUDA cores are the basic processing units in NVIDIA GPUs. Each CUDA core executes a thread; groups of threads (warps) execute in lockstep. Modern GPUs have thousands of CUDA cores.

### 2.3 GPU memory hierarchy

GPUs have a complex memory hierarchy:

- **Registers**: per-thread registers.
- **Shared memory**: per-block shared memory, fast but limited.
- **Local memory**: per-thread local memory, spills to global memory.
- **Global memory**: large, slow, accessible by all threads.
- **Constant memory**: read-only, cached, fast for constant data.
- **Texture memory**: optimized for 2D spatial locality.

### 2.4 GPU vs. CPU

GPUs have many simple cores optimized for parallel throughput; CPUs have few complex cores optimized for single-thread performance. GPUs excel at data-parallel workloads; CPUs excel at sequential, control-heavy workloads.

## 3. CUDA Programming Model

### 3.1 What is CUDA?

CUDA (Compute Unified Device Architecture) is NVIDIA's programming model for GPU computing. It allows developers to write C/C++ code that runs on GPUs. CUDA provides a high-level API for kernel launches, memory management, and synchronization.

### 3.2 CUDA kernels

CUDA kernels are functions that run on the GPU. They're launched from the host (CPU) and execute on the device (GPU). Kernels are written in C/C++ with CUDA extensions.

**Example**:
```cuda
__global__ void add(int* a, int* b, int* c, int n) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < n) c[i] = a[i] + b[i];
}
```

### 3.3 CUDA execution model

CUDA uses a hierarchical execution model:

- **Grid**: collection of thread blocks.
- **Block**: group of threads that share shared memory and can synchronize.
- **Thread**: individual execution unit.

### 3.4 CUDA memory management

CUDA provides functions for memory management:

- `cudaMalloc()`: allocate device memory.
- `cudaMemcpy()`: copy data between host and device.
- `cudaFree()`: free device memory.
- `cudaMemcpyAsync()`: asynchronous copy.

## 4. OpenCL Programming Model

### 4.1 What is OpenCL?

OpenCL (Open Computing Language) is a cross-platform standard for parallel programming on heterogeneous systems (CPUs, GPUs, FPGAs). It's vendor-neutral and supports multiple hardware platforms.

### 4.2 OpenCL execution model

OpenCL uses a similar execution model to CUDA: kernels, work-items, work-groups. It provides a standard API for kernel launches, memory management, and synchronization.

### 4.3 OpenCL vs. CUDA

OpenCL is vendor-neutral and portable; CUDA is NVIDIA-specific but more mature and optimized. OpenCL is used for portability; CUDA is used for performance on NVIDIA hardware.

## 5. GPU Applications

### 5.1 Machine learning

GPUs are essential for machine learning: training neural networks, inference, and data preprocessing. Frameworks like TensorFlow, PyTorch, and JAX use GPUs for acceleration.

### 5.2 Scientific computing

GPUs are used for scientific computing: simulations, molecular dynamics, climate modeling, and numerical analysis. CUDA and OpenCL provide the programming models.

### 5.3 Graphics

GPUs were originally designed for graphics rendering. They're still used for graphics, but general-purpose computing has expanded their use.

### 5.4 Data processing

GPUs are used for data processing: image processing, video encoding, signal processing, and database operations.

## 6. GPU Performance

### 6.1 Memory bandwidth

GPUs have high memory bandwidth (~1–3 TB/s for HBM) but high latency (~500 ns). They're optimized for throughput, not latency.

### 6.2 Parallelism

GPUs have massive parallelism: thousands of cores, millions of threads. They excel at data-parallel workloads but struggle with sequential, control-heavy workloads.

### 6.3 Optimization

GPU optimization requires:
- **Coalesced memory access**: access memory in a coalesced pattern.
- **Shared memory usage**: use shared memory for data reuse.
- **Occupancy**: maximize the number of resident threads.
- **Kernel fusion**: combine multiple kernels to reduce memory traffic.

## 7. GPU Ecosystem

### 7.1 NVIDIA

NVIDIA dominates the GPU market with CUDA, cuDNN, TensorRT, and a mature ecosystem. NVIDIA GPUs are used in most AI/ML workloads.

### 7.2 AMD

AMD provides ROCm (Radeon Open Compute) for GPU computing. ROCm supports HIP (Heterogeneous-compute Interface for Portability) for CUDA-like programming.

### 7.3 Intel

Intel provides oneAPI for GPU computing, supporting Intel GPUs and other accelerators. oneAPI includes SYCL (C++ standard for heterogeneous computing).

## 8. Formal Execution Semantics

### 8.1 Warps and SIMT lockstep

The CUDA execution model abstracts hardware into three levels: threads, thread blocks, and grids. On NVIDIA hardware, threads are scheduled onto the device in groups of 32 called **warps** (a term borrowed from the SIMT model of the GPU's Streaming Multiprocessors, or SMs). Within a warp, the hardware issues a single instruction per cycle that is applied to all 32 lanes. The SIMT model differs from pure SIMD in that each thread has its own register file, program counter, and stack; threads in a warp may therefore *diverge* — take different branches — at which point the hardware serializes execution: it executes one path's instructions for the subset of threads that take it, masks off the others, then executes the other path. When the paths reconverge, execution resumes in lockstep.

Formally, a warp of size $W=32$ can be viewed as executing a sequence of instruction streams where each instruction $I$ carries a 32-bit activity mask $m \in \{0,1\}^{32}$. A predicate bit per thread indicates whether that thread's lane participates in the current instruction. Divergence is therefore not a correctness hazard — the hardware guarantees correct per-thread semantics — but a performance hazard: total warp instruction count equals the sum over all divergent paths rather than the maximum.

### 8.2 Occupancy

**Occupancy** is the ratio of resident threads to maximum possible resident threads on an SM. It is bounded by three hardware resources: the register file (each thread's registers), shared memory per block, and the maximum number of warps the SM can track. A kernel with heavy register usage or large shared-memory allocations limits the number of blocks that can be co-resident, which in turn limits latency hiding. Because global-memory latency is roughly 400–800 cycles, a GPU hides it only by having many warps eligible to issue instructions while others wait on memory. Low occupancy therefore directly translates to idle ALUs.

The occupancy calculator is a standard part of the CUDA toolkit: given a kernel's register count (from `ptxas -v`) and shared-memory footprint, it reports the maximum blocks per SM and hence maximum occupancy. In practice, kernel designers tune launch configuration (threads per block, `__launch_bounds__`) to reach at least 50–75% occupancy for memory-bound kernels.

## 9. Memory Coalescing and Data Layout

### 9.1 Coalesced access rule

A warp's memory access pattern determines whether the request is serviced in one transaction or many. When 32 consecutive threads access 32 consecutive words in global memory, the hardware coalesces the request into a small number of cache-line transactions (128-byte lines on modern NVIDIA parts). When threads access strided or scattered addresses, the same warp instruction generates up to 32 separate transactions, multiplying effective bandwidth demand by up to 32×.

A canonical counterexample is a *transposed* access in matrix code. If `A` is stored row-major (`A[row][col] = mem[row*N + col]`) and threads iterate over `col` for fixed `row`, consecutive thread IDs map to consecutive columns — coalesced. If instead threads iterate over `row` for fixed `col` (`A[threadIdx.x][j]`), consecutive threads stride by $N$ elements — fully uncoalesced. The fix is either to have threads iterate along the contiguous dimension or to stage a transposed tile in shared memory.

### 9.2 Worked example: vector addition

Consider `c[i] = a[i] + b[i]` over $n$ elements with 32-bit floats. With thread index `i = blockIdx.x * blockDim.x + threadIdx.x`, consecutive threads read consecutive floats: each warp touches $32 \times 4 = 128$ contiguous bytes per array — exactly one 128-byte cache line per array per warp. Three arrays → three transactions per warp instruction, the minimum possible. A naive "improvement" such as each thread handling four consecutive elements (`c[4*i+k]`) *reduces* coalescing per warp but can help by increasing per-thread work and amortizing index computation; the standard guidance is to measure, because the effect depends on whether the kernel is latency-bound or issue-bound.

### 9.3 Shared-memory tiling

Shared memory (typically 48–228 KB per SM depending on architecture) sits between registers and global memory with roughly an order-of-magnitude lower latency and much higher bandwidth. Classic tiled matrix multiplication loads a $T \times T$ tile of each operand into shared memory, synchronizes with `__syncthreads()`, then computes $T$ outputs per thread while reusing shared data $T$ times. The arithmetic intensity rises from $O(1)$ global accesses per multiply-add to $O(T)$, which is what moves the kernel toward the compute roofline.

## 10. The Roofline Model Applied to GPUs

The roofline model (Williams, Waterman, Patterson, 2009) relates attainable performance to arithmetic intensity $I$ = floating-point operations per byte of DRAM traffic:

$$P = \min\left( P_{peak},\; I \cdot B_{peak} \right)$$

where $P_{peak}$ is peak FLOP/s and $B_{peak}$ is peak DRAM bandwidth. The ridge point $I^* = P_{peak}/B_{peak}$ separates compute-bound ($I > I^*$) from memory-bound ($I < I^*$) kernels. For a typical datacenter GPU with ~19.5 TFLOP/s FP32 and ~1 TB/s HBM, $I^* \approx 20$ FLOP/byte. Vector addition has $I \approx 0.125$ (2 FLOPs per 16 bytes read + 4 bytes written) — hopelessly memory-bound, and no optimization can exceed bandwidth. Matrix multiplication with good tiling can reach $I \approx 100+$ and become compute-bound.

This model explains why kernel fusion is so effective in deep learning: every elementwise op fused into a single kernel avoids re-reading and re-writing global memory, directly increasing $I$. It also explains why mixed precision (FP16/BF16 tensor cores) helps: $P_{peak}$ rises by ~8× while $B_{peak}$ is unchanged, moving the ridge point rightward and allowing more kernels to be compute-limited.

## 11. CUDA Host–Device Mechanics

### 11.1 Launch configuration

A kernel launch specifies a grid of blocks, each of fixed size. Total threads = `gridDim.x * blockDim.x` (in 1-D). Blocks are distributed to SMs by the hardware scheduler; a block executes on exactly one SM and its threads share that SM's resources. `__syncthreads()` synchronizes threads *within* a block only — there is no grid-wide barrier in classic CUDA (cooperative groups added `grid.sync()` for kernels that fit resident limits). Consequently, global synchronization requires either kernel boundaries, atomic operations, or cooperative launch.

### 11.2 Pinned and managed memory

`cudaHostAlloc` / `cudaMallocHost` allocate **pinned** (page-locked) host memory. Pageable `malloc` memory forces the DMA engine through staging buffers, limiting copy bandwidth to a fraction of peak and serializing transfers; pinned memory enables full PCIe/NVLink bandwidth and true `cudaMemcpyAsync` overlap with kernel execution. **Managed memory** (`cudaMallocManaged`) unifies host and device address spaces with automatic page migration on fault — convenient but historically slow for irregular access; explicit `cudaMemPrefetchAsync` hints mitigate this.

### 11.3 Streams

CUDA **streams** are ordered sequences of operations (kernel launches, copies) that may execute concurrently with operations in other streams. The default stream serializes everything; multiple streams enable overlap of independent kernels and host↔device transfers, which is essential for hiding PCIe latency in multi-stage pipelines. Correctness requires explicit events (`cudaEventRecord`/`cudaStreamWaitEvent`) wherever a cross-stream dependency exists — a common source of subtle bugs.

## 12. Worked Examples: Kernel Tuning

### 12.1 Vector addition tuning ladder

Starting from the naive kernel above, the standard tuning path is: (1) ensure bounds checking uses `i < n` cheaply; (2) have each thread process multiple elements with a grid-stride loop, which reduces launch overhead for small $n$ and improves ILP; (3) use `float4` vectorized loads (16-byte aligned) to quarter the instruction count per byte; (4) fuse subsequent elementwise ops into the same kernel to avoid extra global round-trips. Each step is verified against the roofline: the kernel should approach the bandwidth bound, after which only reducing bytes moved (lower precision) helps.

### 12.2 Tiled matrix multiplication

Naive `C[i][j] = Σ_k A[i][k]·B[k][j]` with one thread per output has arithmetic intensity ~0.5 and is memory-bound. The tiled version with shared-memory staging (tile size 16 or 32) raises intensity to ~16–32. Further gains come from `wmma`/tensor-core fragments (WMMA API or CUTLASS) which perform $16\times16$ matrix multiply-accumulate in hardware, and from double-buffering shared memory to overlap global loads with compute. Even the best hand-tuned SGEMM typically reaches a substantial fraction of peak only via these techniques — which is why production code uses cuBLAS rather than hand kernels.

## 13. Portability Layers

### 13.1 HIP

AMD's HIP provides near-source-level CUDA compatibility: `hipify` mechanically translates CUDA code to HIP, mapping `cudaMalloc`→`hipMalloc`, `__global__`→`__global__`, etc. This lets a single codebase target NVIDIA (via HIP-on-CUDA backend) and AMD ROCm hardware.

### 13.2 SYCL and oneAPI

Khronos **SYCL** is a C++ standard-based single-source model: kernels are written as C++ functors executed via `queue.submit(...)` on any SYCL implementation (Intel oneAPI, AdaptiveCpp/hipSYCL for AMD/NVIDIA, ComputeCpp). Unlike CUDA's raw pointer model, SYCL uses accessors and buffers/accessors-with-offsets for memory abstraction, enabling portable optimization while retaining C++ semantics. Its trade-off is template-heavy code and a steeper learning curve.

### 13.3 OpenCL revisited

OpenCL 3.0 requires only a baseline of core functionality plus optional features, making it the most portable GPU API across vendors (NVIDIA, AMD, Intel, Qualcomm, ARM Mali). Its explicit kernel arguments, command queues, and buffer objects map cleanly onto hardware but expose more boilerplate than CUDA. In practice OpenCL remains common in Android/mobile (via Vulkan-compute alternatives too) and in domains requiring certified portability, while CUDA dominates datacenter ML.

## 14. Exercises

1. **Warp divergence analysis.** Given a kernel where half the threads in each warp take a branch containing 10 extra instructions and the other half skip it, estimate the slowdown versus a branch-free version. What fraction of peak issue rate is lost?
2. **Roofline classification.** A stencil kernel performs 20 FLOPs per point and reads/writes 12 bytes per point. Classify it on a GPU with $P_{peak}=19.5$ TFLOP/s FP32 and $B_{peak}=1$ TB/s. What precision change would move it to compute-bound?
3. **Coalescing repair.** Given `for (j...) c[j*N+i] = a[j*N+i] + b[j*N+i]` with `i = threadIdx.x`, identify the coalescing defect and rewrite so each warp accesses contiguous memory.
4. **Occupancy computation.** A kernel uses 64 registers per thread and 4 KB shared memory per block. On an SM with 64K registers, 100 KB shared memory, and a 2048-thread limit, what is the maximum resident blocks for 256-thread blocks? Compute occupancy.
5. **Stream synchronization.** Sketch a two-stream pipeline that overlaps kernel K2's execution with a device→host copy of K1's output, listing the required events.

## 15. Tensor Cores, FP16, and Mixed Precision

### 15.1 The precision hierarchy

Modern datacenter GPUs expose a hierarchy of arithmetic units with vastly different throughput. On NVIDIA's Hopper-generation parts (H100), the ratios are roughly: FP64 tensor core ~34 TFLOP/s, FP32 CUDA core ~67 TFLOP/s, TF32 tensor ~494 TFLOP/s, FP16/BF16 tensor ~989 TFLOP/s, FP8 ~1979 TFLOP/s, and INT8 ~1979 TOPS. The FP32 CUDA cores are actually the *slowest* floating-point path on the chip — a reversal of the CPU world where FP64 and FP32 dominate. This asymmetry is why machine-learning workloads run almost entirely in reduced precision: the peak throughput difference between FP32 and FP16 tensor cores is ~15×.

### 15.2 Mixed-precision training

Mixed precision keeps master weights in FP32 but computes forward/backward passes in FP16 or BF16, using FP32 for loss scaling and weight updates. The numerical hazard is FP16's limited exponent range (~65,504 max, ~6×10⁻⁵ min normal) causing gradient underflow; **loss scaling** multiplies the loss by a large factor before backprop and unscales gradients afterward. BF16 (bfloat16) trades mantissa bits for FP32's exponent range — no loss scaling needed, slightly lower precision — and became the default for large-model training. **FP8** (E4M3/E5M2 formats on Hopper/Blackwell) extends this further for inference and some training, with per-tensor or per-block scaling factors.

### 15.3 Tensor cores and WMMA

Tensor cores perform small dense matrix multiply-accumulate operations (e.g., $16\times16\times16$ for FP16) in a single instruction, with operands staged in dedicated registers. The **WMMA** API (warp-level matrix multiply-accumulate) exposes fragments — `nvcuda::wmma::fragment` — that map to these registers; CUTLASS provides higher-level templates for tiled GEMM with epilogue fusion. Using tensor cores typically requires data in specific layouts (e.g., `ldmatrix` for FP16 fragments) and alignment — the reason hand-written tensor-core kernels are rare outside libraries.

## 16. Multi-GPU and Cluster Programming

### 16.1 Single-node multi-GPU

A server may host 4–8 GPUs connected by NVLink or PCIe. Programming models range from **explicit peer access** (`cudaDeviceEnablePeerAccess`, `cudaMemcpyPeer` — GPUs read each other's memory directly over NVLink at ~300–600 GB/s) to **NCCL** (NVIDIA Collective Communications Library) which implements optimized all-reduce, broadcast, and reduce-scatter across GPUs and nodes. NCCL is the substrate under PyTorch's `DistributedDataParallel` and essentially all multi-GPU ML training.

### 16.2 Unified memory and MIG

**Unified memory** (introduced Pascal, matured Hopper) gives kernels a single address space spanning host and all device memories, with page migration on fault. It simplifies programming but historically incurred 2–10× slowdowns on irregular access; **HMM** (heterogeneous memory management) and explicit `cudaMemAdvise`/`cudaMemPrefetchAsync` hints are the mitigation. **MIG** (Multi-Instance GPU, Ampere+) partitions one GPU into isolated instances with dedicated memory and SM fractions — used for inference serving where many small models share one card.

### 16.3 NVLink vs. PCIe vs. InfiniBand

Interconnect hierarchy determines multi-GPU scaling: NVLink (~900 GB/s bidirectional per GPU on H100 NVL) for intra-node, PCIe Gen5 (~64 GB/s) as fallback, InfiniBand/NDR (~400 Gb/s ≈ 50 GB/s per port, multi-port) for inter-node. The ratio of compute to interconnect bandwidth is why large-model training uses **tensor parallelism** (splitting layers across GPUs within a node over NVLink) plus **pipeline/data parallelism** (across nodes over InfiniBand) — communication volume dictates the decomposition.

## 17. Conclusion

GPU computing is essential for modern high-performance computing, enabling massive parallelism for machine learning, scientific computing, and data processing. Understanding GPU architecture, programming models (CUDA, OpenCL), and optimization techniques is critical for GPU programming. The treatises that follow examine programming models, task parallelism, and performance in detail.
