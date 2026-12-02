---
id: sc-010
title: "GPU-Accelerated Computing and Exascale Systems"
domain: "Scientific Computing"
subdomain: "Accelerated Computing"
abstract: "GPU computing for scientific applications: CUDA and HIP programming, GPU architectures, acceleration strategies for scientific codes, and the role of GPUs in exascale supercomputing."
keywords: ["GPU computing", "CUDA", "HIP", "GPU acceleration", "scientific computing", "exascale", "heterogeneous computing", "NVIDIA", "AMD"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "NVIDIA CUDA Programming Guide."
  - "AMD ROCm documentation."
  - "Kirk & Hwu, 'Programming Massively Parallel Processors' (2016)."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["sc-001", "sc-006", "sc-009", "sc-010"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/39_SCIENTIFIC_COMPUTING/10_gpu_accelerated_computing.md
document_type: document
last_reviewed: 2026-11-25
---

# GPU-Accelerated Computing and Exascale Systems


## 1. GPU Architecture

### 1.1 GPU vs CPU

- **GPU**: Thousands of cores, optimized for throughput.
- **CPU**: Few cores, optimized for latency.

### 1.2 GPU Memory Hierarchy

- **Global memory**: Large, slow, shared.
- **Shared memory**: Per-block, fast.
- **Registers**: Per-thread, fastest.
- **L2/L1 cache**: On-chip cache.

### 1.3 Execution Model

- **Threads**: Organized into blocks and grids.
- **Warps**: Groups of 32 threads execute in lockstep.
- **Occupancy**: Percentage of GPU resources used.

## 2. CUDA Programming

### 2.1 Basic Structure

```cuda
__global__ void kernel(float* data, int n) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < n) {
        data[i] *= 2.0f;
    }
}

int main() {
    float *d_data;
    cudaMalloc(&d_data, n * sizeof(float));
    cudaMemcpy(d_data, h_data, n * sizeof(float), cudaMemcpyHostToDevice);
    kernel<<<blocks, threads>>>(d_data, n);
    cudaMemcpy(h_data, d_data, n * sizeof(float), cudaMemcpyDeviceToHost);
    cudaFree(d_data);
}
```

### 2.2 Memory Management

- **cudaMalloc/cudaFree**: Allocate/free device memory.
- **cudaMemcpy**: Transfer data host↔device.
- **Unified memory**: Automatic data migration.
- **Pinned memory**: Faster host-device transfer.

### 2.3 Optimization

- **Coalesced access**: Consecutive threads access consecutive memory.
- **Shared memory**: Cache frequently accessed data.
- **Occupancy**: Maximize thread utilization.
- **Kernel fusion**: Combine multiple kernels.

## 3. HIP (Heterogeneous-compute Interface for Portability)

AMD's portable programming model:

- **Similar to CUDA**: Familiar syntax.
- **Multi-vendor**: Runs on AMD, NVIDIA, Intel.
- **HIPify**: Automatic CUDA→HIP conversion.

## 4. GPU-Accelerated Scientific Applications

### 4.1 Molecular Dynamics

- **GROMACS**: GPU-accelerated MD.
- **OpenMM**: GPU-native MD.
- **NAMD**: GPU-accelerated.

### 4.2 CFD

- **OpenFOAM**: GPU ports.
- **AmgX**: GPU linear solver.
- **cuSPARSE**: GPU sparse operations.

### 4.3 Quantum Chemistry

- **GPU4PySCF**: GPU-accelerated quantum chemistry.
- **TeraChem**: GPU-accelerated electronic structure.

### 4.4 Machine Learning

- **TensorFlow/PyTorch**: GPU-accelerated training.
- **JAX**: GPU-accelerated numerical computing.

## 5. Exascale Systems

### 5.1 Current Exascale Systems

- **Frontier** (ORNL): 1.1 exaflops, AMD EPYC + MI250X.
- **Aurora** (ANL): Intel Xe + Ponte Vecchio.
- **El Capitan** (LLNL): AMD EPYC + MI300A.

### 5.2 GPU Dominance

GPUs provide ~90% of peak performance in exascale systems.

### 5.3 Programming Challenges

- **Heterogeneous**: CPU+GPU coordination.
- **Memory**: Limited GPU memory.
- **Scaling**: Efficient use of thousands of GPUs.
- **Communication**: GPU-aware MPI.

## 6. Performance Optimization

### 6.1 Profiling Tools

- **NVIDIA Nsight**: CUDA profiling.
- **AMD ROCprof**: ROCm profiling.
- **Allinea MAP**: Multi-GPU profiling.

### 6.2 Optimization Strategies

- **Algorithm selection**: Choose GPU-friendly algorithms.
- **Memory optimization**: Reduce data movement.
- **Occupancy tuning**: Maximize GPU utilization.
- **Communication overlap**: Hide communication latency.

## 7. Cloud GPU Computing

- **AWS**: P4/P5 instances.
- **Azure**: NC-series, ND-series.
- **GCP**: A100, H100, TPU.

## 8. Future Trends

- **Heterogeneous computing**: CPU+GPU+FPGA+ASIC.
- **Chiplets**: Modular GPU design.
- **In-memory computing**: Process data where stored.
- **Quantum-classical hybrid**: Quantum for specific tasks.

## 9. Summary

GPU computing leverages massively parallel architectures for scientific applications through CUDA and HIP programming. GPUs provide high throughput for numerical computations, with optimization focusing on memory access, occupancy, and kernel design. Exascale systems are dominated by GPUs, providing 10¹⁸ FLOPS. Applications span molecular dynamics, CFD, quantum chemistry, and machine learning. Future trends include heterogeneous computing, chiplets, and in-memory computing.

---

## 10. GPU Architecture in Depth

### 10.1 The Streaming Multiprocessor (SM)

A GPU is organized as an array of **Streaming Multiprocessors (SMs)** (called Compute Units on AMD). Each SM contains:

- **CUDA cores / stream processors**: the actual FP32/INT32 lanes — tens to hundreds per SM.
- **Special function units (SFUs)**: transcendental and interpolation ops (exp, rsqrt, sin).
- **Tensor cores**: small matrix-multiply units (introduced in Volta, expanded in Ampere/Hopper) that perform mixed-precision GEMM fragments — the backbone of AI and increasingly of FP64-capable scientific codes.
- **Shared memory + register file**: fast on-chip storage per SM.
- **L1/L2 cache**: modern GPUs unify L1/shared memory; L2 is shared across SMs.
- **Warp schedulers**: issue instructions to warps (groups of 32 threads) in SIMT fashion.

A modern data-center GPU (e.g., NVIDIA H100, AMD MI300) has ~130–250 SMs/CUs, tens of thousands of resident threads, and memory bandwidth of several TB/s via HBM2e/HBM3 stacks.

### 10.2 SIMT vs. SIMD

GPUs use **SIMT (Single Instruction, Multiple Thread)** execution: all threads in a warp execute the same instruction in lockstep, but each thread has its own registers and program counter *semantically*. Divergence — threads in a warp taking different branches — serializes the paths: `if (x>0) ... else ...` costs the sum of both paths when the warp contains mixed threads. Well-written GPU code minimizes divergence (branchless arithmetic, warp-uniform control flow).

### 10.3 Memory Hierarchy and Bandwidth Numbers

| Level | Scope | Latency | Bandwidth (typical H100-class) |
|---|---|---|---|
| Registers | per thread | ~0 cycles | ~128 B/cycle/SM |
| Shared memory | per block/SM | ~20–30 cycles | ~128 B/cycle/SM |
| L1 cache | per SM | ~30 cycles | unified with shared |
| L2 cache | whole GPU | ~200–300 cycles | tens of TB/s aggregate |
| HBM (global) | whole GPU | ~400–600 cycles | ~3–4 TB/s |

The critical ratio: HBM bandwidth is ~10× L2 and ~100× shared memory. A kernel that keeps working set in shared/registers can be 10–100× faster than one that streams from HBM every instruction. This is why tiling, blocking, and data reuse dominate GPU optimization.

### 10.4 Occupancy and Latency Hiding

GPUs hide memory latency by having many warps resident per SM: while one warp stalls on a memory load, another executes. **Occupancy** = fraction of maximum resident warps. High occupancy helps latency hiding but can hurt by reducing per-SM cache/register resources per warp. The optimizer's goal is *sufficient* occupancy to cover latency, not maximum occupancy — often 50–75% is the sweet spot.

---

## 11. CUDA Execution Model in Depth

### 11.1 Grids, Blocks, Threads

```cuda
__global__ void kernel(float* out, const float* in, int n) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;   // global thread id
    if (i < n) out[i] = in[i] * 2.0f;
}
kernel<<<gridDim, blockDim>>>(d_out, d_in, n);
```

- **Grid**: all blocks; up to 2³¹−1 blocks in x, 65535 in y/z.
- **Block**: up to 1024 threads (modern archs); threads in a block share shared memory and can synchronize (`__syncthreads`).
- **Warp**: 32 consecutive threads scheduled together.

### 11.2 Memory Spaces

| Space | Scope | Lifetime | Access |
|---|---|---|---|
| Global (`__global__`) | whole GPU | until freed | all threads, slowest |
| Shared (`__shared__`) | one block | block lifetime | fast, needs `__syncthreads` for visibility |
| Registers | one thread | thread lifetime | fastest, compiler-managed |
| Constant (`__constant__`) | whole GPU | program lifetime | broadcast-optimized read-only |
| Texture/surface | whole GPU | program lifetime | cached, filtered access |
| Local | spills to global | thread lifetime | avoid; signals register pressure |

### 11.3 Coalescing: The #1 Performance Rule

When a warp accesses global memory, the hardware coalesces accesses into 32-byte sectors (128-byte cache lines). If 32 consecutive threads read consecutive `float`s, one transaction serves the whole warp (128 B / 32 threads = 4 B each — perfect). Strided access (`in[i*stride]`) wastes bandwidth by a factor of `stride`. Rules:

- Make `threadIdx.x` the fastest-varying index into contiguous data.
- Pad shared-memory arrays to avoid **bank conflicts** (32 banks × 4 B; two threads hitting the same bank serialize).
- Use `float4`/`double2` vectorized loads to get 16 B per thread per transaction.
- Use `__ldg` / `__restrict__` hints for read-only data to enable texture-path caching.

### 11.4 Shared Memory Tiling Example

```cuda
#define TILE 32
__global__ void matmul_tiled(float* C, const float* A, const float* B, int n) {
    __shared__ float As[TILE][TILE+1];  // +1 avoids bank conflicts
    __shared__ float Bs[TILE][TILE+1];
    int row = blockIdx.y*TILE + threadIdx.y;
    int col = blockIdx.x*TILE + threadIdx.x;
    float acc = 0.f;
    for (int t = 0; t < (n+TILE-1)/TILE; t++) {
        As[threadIdx.y][threadIdx.x] = (row<n && t*TILE+threadIdx.x<n)
            ? A[row*n + t*TILE + threadIdx.x] : 0.f;
        Bs[threadIdx.y][threadIdx.x] = (t*TILE+threadIdx.y<n && col<n)
            ? B[(t*TILE+threadIdx.y)*n + col] : 0.f;
        __syncthreads();
        #pragma unroll
        for (int k = 0; k < TILE; k++) acc += As[threadIdx.y][k]*Bs[k][threadIdx.x];
        __syncthreads();
    }
    if (row<n && col<n) C[row*n+col] = acc;
}
```

Each tile of A and B is loaded once from global memory and reused `TILE` times from shared memory — reducing global traffic by a factor of `TILE` (32×) versus the naive kernel.

### 11.5 Streams, Events, and Asynchrony

CUDA **streams** are ordered queues of work. Multiple streams let independent kernels/memcpys overlap:

```cuda
cudaStream_t s1, s2;
cudaStreamCreate(&s1); cudaStreamCreate(&s2);
kernelA<<<blocks, threads, 0, s1>>>(...);
kernelB<<<blocks, threads, 0, s2>>>(...);
cudaDeviceSynchronize();  // or use events to wait on specific streams
```

**Pinned (page-locked) host memory** + **`cudaMemcpyAsync`** on streams achieves true overlap of H2D/D2H transfers with compute. **Unified Memory** (`cudaMallocManaged`) automates migration but can hide performance cliffs; explicit management is faster when the access pattern is known.

---

## 12. Optimization Playbook: A Worked Vector-Add Example

### 12.1 Naive vs. Optimized

```cuda
// Naive: one float per thread, uncoalesced-ish, no vectorization
__global__ void vadd_naive(float* y, const float* x, int n) {
    int i = blockIdx.x*blockDim.x + threadIdx.x;
    if (i<n) y[i] = x[i] + x[i];
}
```

Achieves maybe 30–50% of peak bandwidth. Optimized version:

```cuda
// float4 vectorized: each thread handles 4 elements, 16B loads
__global__ void vadd_vec4(float4* y, const float4* x, int n4) {
    int i = blockIdx.x*blockDim.x + threadIdx.x;
    if (i<n4) {
        float4 a = x[i], b = x[i];
        y[i] = make_float4(a.x+b.x, a.y+b.y, a.z+b.z, a.w+b.w);
    }
}
// Launch with n4 = n/4, ensure 16B alignment of x, y
```

This typically reaches 80–95% of peak HBM bandwidth because each warp issues 128-byte transactions and there are fewer, larger requests.

### 12.2 Roofline Check

Vector add does 2 FLOPs per 8 bytes moved (read x, write y... actually read x once if we reuse). For `y[i]=x[i]+x[i]` it's ~1 FLOP per byte — purely memory-bound. Peak = bandwidth-limited ~3.3 TB/s on H100-class; measured optimized kernels approach that. The compute roof is irrelevant; bandwidth is the wall.

### 12.3 Common Bottleneck Diagnosis

| Symptom | Likely cause | Fix |
|---|---|---|
| Low bandwidth in Nsight | Strided/uncoalesced access | Reorder indices, vectorize loads |
| Low occupancy | Too many registers/shared per block | `__launch_bounds__`, reduce spills, smaller blocks |
| Warp divergence | Data-dependent branches | Branchless code, sort/partition data |
| Kernel launch overhead dominates | Many tiny kernels | Fuse kernels, use graphs, larger grids |
| PCIe bottleneck | Per-step H2D/D2H of full arrays | Batch transfers, pinned memory, unified memory, keep data resident |

---

## 13. GPU-Aware MPI and Multi-GPU

### 13.1 Peer Access and GPUDirect

Modern GPUs support **peer-to-peer (P2P) memory access** over NVLink or PCIe: a kernel on GPU 0 can read GPU 1's memory directly. **GPUDirect RDMA** lets the NIC DMA directly to/from GPU memory, bypassing host staging — critical for multi-GPU MPI bandwidth.

### 13.2 GPU-Aware MPI

MPI implementations (OpenMPI, MVAPICH, Cray MPICH) can pass CUDA device pointers directly to `MPI_Send/Recv`, so communication never touches host memory. Requirements: CUDA-aware build, correct device selection, and (for intra-node) NVLink/PCIe topology that allows P2P. This is the standard way to run multi-GPU stencil and spectral codes.

### 13.3 Multi-GPU Decomposition

For a 3D domain split across G GPUs:

- Each GPU owns a sub-domain; halos exchanged via `MPI_Isend/Irecv` on device buffers (GPU-aware MPI) or via cudaMemcpy to host then MPI (slower).
- Alternatively, use **NVSHMEM** (OpenSHMEM for GPUs) or **UVA + IPC** for one-sided access.
- NVLink domains matter: on HGX systems, GPUs within a node have high-bandwidth NVLink (~900 GB/s bidirectional per GPU on H100 NVLink4); cross-node uses InfiniBand/NDR.

---

## 14. HIP, SYCL, and Portability Layers

### 14.1 HIP (AMD)

HIP is CUDA-like C++ for AMD GPUs; `hipify-perl` converts most CUDA code automatically. Differences: `__global__`→`__global__`, `threadIdx`→`hipThreadIdx`, `cudaMalloc`→`hipMalloc`, warp size 64 on AMD (vs 32 on NVIDIA) — affects divergence granularity and vector widths. Performance tuning must respect the different memory hierarchy and instruction set.

### 14.2 SYCL / oneAPI (Intel + cross-vendor)

SYCL is a C++ single-source standard (Khronos) with implementations for Intel, NVIDIA, AMD, and more. It uses queues, buffers/accessors, and `nd_item`/`nd_range` parallelism — more abstract than CUDA, with vendor-tuned backends. Good for portable codes; sometimes leaves performance on the table vs. native CUDA/HIP.

### 14.3 Kokkos, RAJA, OpenMP Offload

- **Kokkos** (Sandia): C++ performance-portability library with CUDA/HIP/SYCL/OpenMP backends; `parallel_for`, `parallel_reduce`, `parallel_scan` abstractions. Widely used in ECP proxy apps.
- **RAJA** (LLNL): similar layered abstraction.
- **OpenMP target offload**: `#pragma omp target teams distribute parallel for` — simpler syntax, relies on vendor offload implementations.
- **PyTorch/JAX/Numba**: Python-level GPU programming; CuPy, Numba CUDA, Triton for custom kernels without writing CUDA C++.

### 14.4 Choosing a Stack

| Stack | Best for | Portability | Performance ceiling |
|---|---|---|---|
| CUDA | NVIDIA-only, max perf | None | Highest |
| HIP | AMD-primary | CUDA→HIP easy | Near-CUDA on AMD |
| SYCL | Intel + cross-vendor | High | Good, vendor-dependent |
| Kokkos | C++ perf portability | High | Good |
| OpenMP offload | Simple codes | Medium | Variable |
| Triton/PyTorch | ML workloads | High | Good for tensor ops |

---

## 15. GPU Libraries for Science

### 15.1 Vendor Libraries

- **cuBLAS / hipBLAS / oneMKL**: dense BLAS (GEMM, GEMV, TRSM) — near-peak on tensor cores.
- **cuSPARSE / hipSPARSE / oneMKL sparse**: SpMV, SpMM, sparse direct/iterative solvers.
- **cuFFT / hipFFT / oneMKL FFT**: batched FFTs.
- **cuSOLVER / rocSOLVER / LAPACK**: dense eigenvalue, LU, QR, SVD.
- **cuRAND / hipRAND**: GPU random number generation (Philox/threefry counter-based — essential for Monte Carlo).
- **cuDNN**: deep-learning primitives.
- **NPP / MIOpen**: image processing.

### 15.2 Scientific Middleware

- **AmgX** (NVIDIA): algebraic multigrid linear solver, GPU-native.
- **Ginkgo**: sparse linear algebra library with CUDA/HIP/SYCL backends.
- **Kokkos Kernels**: BLAS-like operations on performance-portable backends.
- **libCEED / MFEM / deal.II**: finite-element libraries with GPU backends.
- **NAMD, GROMACS, OpenMM**: MD engines with CUDA/HIP kernels.
- **TeraChem, GPU4PySCF, GPU4GAMESS**: quantum chemistry.
- **PyTorch, JAX, TensorFlow**: ML frameworks that are de facto scientific-computing platforms.

### 15.3 When to Use a Library vs. Write a Kernel

Use libraries when the operation is standard (GEMM, FFT, SpMV, eigensolver) — they are heavily tuned and maintained. Write custom kernels when the operation is domain-specific (stencil with custom boundary conditions, particle interactions with custom cutoff) or when library overhead (memory copies, workspace allocation) dominates.

---

## 16. Profiling and Measurement

### 16.1 Tools

- **NVIDIA Nsight Systems**: timeline of kernels, memcpys, API calls — find gaps and bottlenecks.
- **NVIDIA Nsight Compute**: per-kernel metrics — occupancy, memory throughput, warp stall reasons, cache hit rates.
- **AMD ROCm profiler / rocprof**: equivalent for HIP/ROCm.
- **Nsight Graphics / RenderDoc**: for visualization kernels.
- **`nvprof` / `ncu`**: CLI profilers; `ncu --set full` gives detailed metrics.

### 16.2 Key Metrics

| Metric | Meaning | Good target |
|---|---|---|
| `sm__throughput` | SM utilization | >80% for compute kernels |
| `dram__throughput` | HBM bandwidth used | >80% for memory kernels |
| `l1tex__throughput` / `l1tex__data_bank_conflicts` | shared/L1 efficiency | conflicts ~0 |
| `smsp__warp_issue_stalled_*` | why warps stall | memory stall dominant is normal for streaming |
| `launch__registers_per_thread` | occupancy limiter | tune `__launch_bounds__` |
| `gpu__time_duration.sum` | kernel time | compare across optimizations |

### 16.3 Profiling Workflow

1. Run `nsys profile` for the whole app → find hot kernels and gaps.
2. Run `ncu` on the hottest kernel → identify bottleneck (memory vs compute vs latency).
3. Apply targeted fix (vectorize, tile, fuse, adjust block size).
4. Re-profile to confirm improvement; check for regressions.

---

## 17. Numerical Considerations on GPUs

### 17.1 Floating-Point Behavior

GPUs default to IEEE-754 but with fast-math-style contraction (FMA) enabled. Scientific codes must be careful:

- **FP64 vs FP32 vs FP16 vs BF16 vs TF32**: tensor cores accelerate low precision; scientific codes needing accuracy use FP64 (slower) or mixed precision (FP64 accumulate + FP32/TF32 tensor-core inputs).
- **`--use_fast_math`**: trades accuracy for speed (approximate div/sqrt, flush denormals) — use only where error tolerance allows.
- **Determinism**: parallel reductions on GPU are non-deterministic by default (order depends on scheduling); use deterministic reduction modes or fixed-order algorithms for bitwise reproducibility.
- **NaN/Inf handling**: some fast paths flush denormals; check scientific validity.

### 17.2 Mixed Precision for Science

Iterative solvers (CG, GMRES) can run in FP32/TF32 with FP64 residual checks — "mixed-precision iterative refinement" gives near-FP64 accuracy at FP32 speed. Tensor cores make TF32 (19-bit mantissa) attractive for PDE solves. Libraries like Ginkgo and AmgX expose mixed-precision modes.

---

## 18. Containers, Deployment, and Exascale Integration

### 18.1 GPU Containers

NVIDIA **Container Toolkit** (nvidia-docker) and AMD ROCm container support let GPU apps run in Docker/Singularity/Apptainer images with GPU access. Exascale systems increasingly deliver software as containers because host environments vary.

### 18.2 Multi-Vendor Reality

Frontier uses AMD MI250X, Aurora uses Intel Ponte Vecchio (discontinued — Aurora pivoted to other accelerators), El Capitan uses AMD MI300A. The push for portability (HIP, SYCL, Kokkos, OpenMP offload) is driven by this vendor diversity plus the AI ecosystem's CUDA dominance.

### 18.3 Job Integration

On Slurm systems, GPU jobs request `--gres=gpu:N`; inside the job, `CUDA_VISIBLE_DEVICES` or `ROCR_VISIBLE_DEVICES` exposes allocated devices. MPI launcher (`srun`/`mpirun`) must be GPU-aware to map ranks to GPUs correctly. Environment modules or Spack handle library versions.

---

## 19. Exercises

1. **Coalescing analysis.** Given `for (i = tid; i < N; i += stride) out[i] = in[i*2]`, determine whether global loads are coalesced for warp size 32 and `stride=256`. Propose a reordering that restores coalescing.

2. **Occupancy calculation.** A kernel uses 64 registers/thread and 8 KB shared/block on an SM with 64K registers and 100 KB shared. Compute max blocks/SM for 256-thread blocks and resulting occupancy. What changes if block size is 128?

3. **Tiled matmul speedup.** For 4096³ FP32 matmul on a GPU with 3 TB/s HBM and 60 TFLOPS FP32 peak, estimate arithmetic intensity of naive vs. 32×32-tiled kernel and predict which is compute-bound.

4. **Stream overlap.** Sketch code that overlaps H2D copy of chunk `i+1` with kernel on chunk `i` using two streams and events. Identify the synchronization points.

5. **Mixed-precision solver.** Explain how iterative refinement with TF32 tensor cores + FP64 residual can solve Ax=b to FP64 accuracy. What condition on the operator is required?

6. **Portability trade-off.** Compare writing a stencil kernel in CUDA vs. Kokkos vs. OpenMP offload for a code that must run on NVIDIA, AMD, and Intel GPUs. Discuss performance expectations and maintenance burden.

---

## 20. Further Reading

- Kirk & Hwu, *Programming Massively Parallel Processors* (4th ed., 2022) — the definitive CUDA text.
- NVIDIA CUDA Programming Guide and Best Practices Guide (docs.nvidia.com).
- AMD ROCm documentation and HIP porting guides.
- Sanders & Kandrot, *CUDA by Example* — accessible introduction.
- NVIDIA Nsight Compute / Nsight Systems documentation and metric guides.
- Ginkgo, Kokkos, AmgX, MFEM documentation for scientific GPU libraries.
- "Roofline Model" (Williams et al., CACM 2009) for performance analysis methodology.
- ECP proxy applications and Kokkos ecosystem papers for portability patterns.
