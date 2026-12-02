---
id: "13-12"
title: "GPU Architecture: SIMT Execution, Memory Hierarchy, and Compute Models"
domain: "Computer Architecture"
subdomain: "GPU Architecture"
abstract: "A detailed treatment of GPU architecture: the SIMT (Single Instruction, Multiple Threads) execution model, warp scheduling, memory hierarchy (registers, shared memory, L1/L2, HBM), tensor cores, CUDA/ROCm programming models, and the architectural differences between GPUs and CPUs. Distinguishes architectural specification from vendor implementation."
keywords: ["GPU", "SIMT", "CUDA", "tensor core", "shared memory", "HBM", "warp", "throughput", "NVIDIA", "AMD"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.8"
sources:
  - "NVIDIA CUDA Programming Guide"
  - "AMD ROCm Documentation"
  - "Hennessy & Patterson, Computer Architecture: A Quantitative Approach"
  - "Jia et al., 'Dissecting the NVIDIA Volta GPU Architecture'"
evidence_class: "officially_specified"
related: ["13-11", "13-13"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/12_gpu_architecture.md
document_type: document
last_reviewed: 2026-12-01
---

# GPU Architecture

## 1. GPU vs. CPU: Different Design Goals

CPUs and GPUs are optimized for different workloads:

- **CPU**: low-latency, single-thread performance, complex control flow,
  large caches, out-of-order execution, branch prediction. Optimized for
  serial code with occasional parallelism.
- **GPU**: high-throughput, massively parallel, simple control flow per
  thread, many simple cores, high memory bandwidth. Optimized for data-
  parallel workloads (graphics, scientific computing, ML).

A modern GPU has thousands of simple cores vs. a CPU's dozens of complex
cores. GPU cores are in-order, lack sophisticated branch prediction, and
rely on massive thread-level parallelism to hide latency.

## 2. SIMT Execution Model

GPUs use **SIMT (Single Instruction, Multiple Threads)**:

- Threads are organized into **warps** (NVIDIA: 32 threads) or **wavefronts**
  (AMD: 64 threads).
- All threads in a warp execute the same instruction in lockstep.
- **Divergence**: when threads in a warp take different branches, the GPU
  serializes execution — first one path, then the other, with inactive
  threads masked. Divergent code is slow.
- **Convergence**: threads reconverge at the end of the divergent region.

SIMT is similar to SIMD but operates at the thread level: each thread has
its own registers and program counter, but executes in lockstep with warp
mates. This allows threads to have independent control flow (with divergence
penalty) rather than requiring explicit SIMD intrinsics.

## 3. GPU Core Organization

A GPU is organized hierarchically:

```
GPU
├── Graphics Processing Cluster (GPC) / Compute Unit (CU)
│   ├── SM (Streaming Multiprocessor) / CU
│   │   ├── Warp schedulers (4-8 per SM)
│   │   ├── CUDA cores / ALUs (32-128 per SM)
│   │   ├── Special function units (SFU, transcendentals)
│   │   ├── Load/store units
│   │   ├── Shared memory / LDS (per SM)
│   │   └── Register file (per SM)
│   └── ... more SMs
└── Memory system
    ├── L1 cache (per SM)
    ├── L2 cache (shared, large)
    ├── Memory controllers
    └── HBM/DRAM
```

### Streaming Multiprocessor (SM) / Compute Unit (CU)

The basic compute unit. Contains:

- **CUDA cores / ALUs**: simple in-order cores for integer/FP operations.
- **Warp schedulers**: dispatch warps to execution units; hide latency by
  interleaving multiple warps.
- **Register file**: large (64K-256K registers per SM), partitioned across
  warps.
- **Shared memory**: fast on-chip memory shared by threads in a block/CTA;
  programmable scratchpad.
- **L1 cache**: unified or separate from shared memory (NVIDIA allows
  configurable split).

## 4. Memory Hierarchy

GPU memory hierarchy differs significantly from CPU:

- **Registers**: per-thread, fastest, smallest.
- **Shared memory / Local Data Share (LDS)**: per-SM, software-managed
  scratchpad. Threads in a block can share data via shared memory; requires
  explicit synchronization.
- **L1 cache**: per-SM, may be unified with shared memory (NVIDIA) or
  separate (AMD).
- **L2 cache**: large, shared across SMs, ~4-6MB on modern GPUs.
- **HBM (High Bandwidth Memory)**: stacked DRAM with very wide interface
  (2-4 TB/s bandwidth on modern GPUs). GPU memory capacity is smaller than
  CPU (24-80GB typical) but bandwidth is much higher.
- **Global memory**: HBM, accessed via load/store instructions.

GPU memory bandwidth is critical: GPUs are often memory-bound. Techniques:

- **Coalesced access**: threads in a warp accessing consecutive addresses
  achieve full bandwidth; strided/scattered access wastes bandwidth.
- **Shared memory tiling**: load data to shared memory, reuse across threads.
- **Texture/surface memory**: cached global memory with special access
  patterns (graphics legacy).

## 5. Tensor Cores and Matrix Units

Modern GPUs include **tensor cores** (NVIDIA) or **matrix cores** (AMD) for
accelerated matrix multiply-accumulate (MMA):

- Specialized units performing 4x4, 8x8, or larger matrix operations in a
  single instruction.
- Mixed precision: FP16, BF16, FP8, INT8, INT4.
- Essential for deep learning training/inference.
- Examples: NVIDIA Tensor Cores (Volta+), AMD Matrix Cores (CDNA+).

Tensor cores represent a shift toward **domain-specific acceleration**:
rather than general-purpose SIMT, GPUs add specialized units for the dominant
workload (ML matrix operations).

## 6. Programming Models

- **CUDA** (NVIDIA): C++-based, explicit kernel launches, thread/block/grid
  hierarchy, shared memory, warp intrinsics. De facto standard for NVIDIA.
- **ROCm/HIP** (AMD): CUDA-like API, portable across AMD GPUs.
- **SYCL/DPC++** (Khronos/Intel): cross-platform, single-source.
- **OpenCL**: vendor-neutral, older standard.
- **Vulkan Compute**: graphics API repurposed for compute.

The programming model exposes: kernel launch, thread hierarchy (grid → block
→ thread), shared memory, synchronization (barriers), and memory model
(coherence within GPU, weak consistency).

## 7. CPU-GPU Heterogeneous Computing

Modern systems combine CPU and GPU:

- **Discrete GPU**: separate chip, own memory (HBM), connected via PCIe.
- **Integrated GPU**: shares memory with CPU (unified memory), lower
  bandwidth but no PCIe transfer overhead.
- **Heterogeneous System Architecture (HSA)**: unified address space,
  coherent CPU-GPU memory, simplified programming.
- **Apple Silicon**: unified memory architecture, CPU+GPU share memory pool.

## 8. Performance Characteristics

- **Throughput**: GPUs excel at data-parallel workloads; can be 10-100×
  faster than CPU for suitable code.
- **Latency**: individual GPU threads are slower than CPU threads; need
  massive parallelism to hide latency.
- **Occupancy**: the fraction of warp slots with active warps. Higher
  occupancy hides latency better.
- **Memory-bound vs. compute-bound**: GPUs often memory-bound; arithmetic
  intensity determines whether compute or memory is the bottleneck.

## 10. Worked Example: Mapping a Kernel to GPU Threads

A vector add `C[i] = A[i] + B[i]` for n=1M elements:

```
Grid: 1D, 4096 blocks × 256 threads = ~1M threads (1 elem/thread)
Thread t: i = blockIdx.x*blockDim.x + threadIdx.x
         if (i < n) C[i] = A[i] + B[i];
```

Each thread runs the *same* instruction stream on a *different* data
element — SIMT (single instruction, multiple threads). The GPU groups
32 threads (NVIDIA warp) / 64 (AMD wavefront) into a scheduling unit;
all threads in a warp execute in lockstep, masked per-lane.

**Divergence example:**

```c
if (A[i] > 0) { C[i] = sqrt(A[i]); } else { C[i] = 0; }
```

Threads with A[i]>0 and A[i]≤0 in the same warp execute *both* paths
serially with masking — the warp pays max(path1, path2), not the sum,
but wastes lanes. Divergent branches are the #1 GPU performance killer
for irregular code.

## 11. GPU Microarchitecture Anatomy (NVIDIA-class, Illustrative)

```
GPU die
├── GPC (Graphics Processing Cluster) × N
│   ├── SM (Streaming Multiprocessor) × M
│   │   ├── Warp schedulers × 4 (issue 1 instr/cycle each)
│   │   ├── Register file: 64K×32-bit per SM, partitioned per scheduler
│   │   ├── Shared memory / L1: 128-228 KB configurable
│   │   ├── Tensor cores (matrix units)
│   │   ├── SFU (special function: rcp, rsqrt, sin, exp)
│   │   └── LSU: coalesced global-memory pipeline
│   └── ...
├── L2 cache (partitioned, ~50-60 MB)
└── HBM2e/HBM3 memory controllers × 5-6 (3+ TB/s)
```

**Occupancy** = resident warps / max warps per SM. High occupancy hides
latency (memory, dependent ALU) by having many warps to switch between
— a GPU's version of OOO, but at *warp* granularity, not instruction.

## 12. Memory Coalescing — The GPU's Cache Line

Global memory accesses are coalesced: a warp's 32 threads accessing
consecutive addresses merge into few cache-line transactions.

- **Coalesced:** thread i accesses A[i] → 32 consecutive floats = 128 B
  = 1–4 cache lines (128 B line) → efficient.
- **Strided:** thread i accesses A[i*stride] → 32 separate cache lines →
  32× bandwidth waste.
- **Gather/scatter:** arbitrary indices → worst case, but hardware
  coalescer merges what it can.

**Shared memory** (per-SM, software-managed) acts as a programmer-
controlled cache: stage a tile of global data into shared, then have
threads read it with bank-conflict-free patterns. This is the core
tiling strategy for matmul and stencil kernels.

## 13. CPU vs. GPU: When Each Wins

| Workload | CPU | GPU |
|---|---|---|
| Branchy, irregular | ✓ (deep speculation) | ✗ (divergence) |
| Regular, parallel, FP-heavy | ~ok | ✓✓ (massive throughput) |
| Low latency, serial | ✓✓ | ✗ (launch overhead ~5-10µs) |
| Memory-bound streaming | ~ok | ✓ (HBM bandwidth 5-10×) |

Modern systems are **heterogeneous**: CPU orchestrates, GPU crunches —
the CPU-GPU split is the dominant computing model for ML, graphics,
HPC (13-13, 15-01).

## 14. Tensor Cores and the Precision Ladder

Tensor cores perform 4×4 (or 8×8) matrix multiply-accumulate per
instruction at reduced precision:

- **FP16:** 2× FP32 throughput, half register/bandwidth cost.
- **BF16:** same width as FP16, wider exponent — better for training.
- **TF32:** 19-bit "TensorFloat" — FP32-range with FP16-mantissa
  precision, ~5× FP32 tensor throughput.
- **FP8/INT8/INT4:** 2–4× further gains, with quantization-aware
  training.

The trend: **precision is a performance knob**, not just an accuracy
parameter — a deliberate architectural bet that ML workloads tolerate
lower precision.

## 15. Exercises

1. A kernel has a warp where 16 threads take path A (10 cycles) and 16
   take path B (4 cycles). What's the warp execution time? How does
   `__builtin_expect` or branchless `if` change it?
2. Design a tiled matmul: 128×128 tile in shared memory, 32×32 thread
   block computes a 16×16 output sub-tile. Calculate shared-memory
   traffic vs. global-memory traffic reduction.
3. A memory-bound kernel reads 4 GB once. GPU HBM3 = 3 TB/s, CPU DDR5 =
   100 GB/s. Compute minimum time on each. Why is the GPU only ~1.3×
   faster despite 30× bandwidth? (Kernel launch + occupancy + latency).
4. Compare FP16 vs. TF32 for a training workload: FP16 has 10-bit
   mantissa, TF32 has 10-bit mantissa + 8-bit exponent. When does
   FP16's narrower exponent cause overflow that TF32 avoids?

## 16. GPU Memory Hierarchy: A Deep Dive

```
Registers (per-thread, 255×32-bit max)
  ↓
Shared memory / L1 (per-SM, 128-228 KB, software-managed + cache)
  ↓
L2 cache (per-GPU, 50-60 MB, partitioned)
  ↓
HBM2e/HBM3 (off-chip, 3-6 TB/s, 80-96 GB)
```

**Register file:** each SM has 64K×32-bit registers, partitioned across
warp schedulers. Max 255 registers/thread (255×32 = ~8 KB/thread) —
register pressure limits occupancy (more registers/thread → fewer
resident warps).

**Shared memory:** software-managed scratchpad, ~128 KB/SM configurable.
Used for tiling, staging, and inter-thread communication within a
block. Bank conflicts (multiple threads accessing same bank) serialize
accesses — padding and swizzle patterns mitigate.

**L2:** large, partitioned cache for global memory. Coherent across
SMs (NVIDIA) or non-coherent (older AMD). Victim-inclusive policies
common.

**HBM:** stacked DRAM on interposer, TSV-connected. 6–12 stacks per
GPU, each ~1 TB/s → 6–12 TB/s aggregate. This is what makes GPU
memory bandwidth 30–60× a CPU's DDR5.

## 17. Warp Scheduling and Latency Hiding

A GPU SM has 4 warp schedulers, each issuing 1 instruction/cycle from
its assigned warps. With ~64 warps/SM resident, each scheduler manages
~16 warps.

**Latency hiding:** when a warp stalls (memory access ~400 cycles, ALU
dependency ~20 cycles), the scheduler switches to another ready warp.
The more warps resident, the better the latency hiding — this is why
occupancy matters.

**Occupancy limiters:**
- Registers: 64K regs/SM ÷ (regs/thread × 32 threads/warp) = max warps.
- Shared memory: 128 KB/SM ÷ shared/thread-block.
- Threads/SM: hardware max (e.g., 2048 threads = 64 warps).

A kernel using 255 registers/thread can only have ~8 warps/SM resident
→ poor latency hiding → memory-bound even with high bandwidth.

## 18. GPU Kernel Launch Overhead

Launching a GPU kernel has ~5–10 µs overhead (driver, command buffer,
synchronization). For small workloads, this dominates:

- **CPU-only:** 1 µs for a small computation.
- **GPU:** 10 µs launch + 5 µs execution + 5 µs sync = 20 µs.

This is why GPUs excel at *batch* work (large matrices, many images)
but lose on small, latency-sensitive tasks. Techniques to amortize:
- **CUDA graphs:** pre-record kernel sequences, replay with ~1 µs
overhead.
- **Persistent kernels:** one launch, loop over many problems.
- **Unified memory / managed memory:** avoid explicit copies.

## 19. CPU-GPU Data Transfer: The PCIe Bottleneck

Data must move between CPU and GPU over PCIe (or NVLink/CXL):

- **PCIe 4.0 x16:** ~32 GB/s bidirectional.
- **PCIe 5.0 x16:** ~64 GB/s.
- **NVLink 4.0:** ~900 GB/s (GPU-GPU, not CPU-GPU).
- **CXL 3.0:** ~256 GB/s (CPU-GPU coherent).

A 10 GB dataset transfer over PCIe 4.0 takes ~0.3 s — if the GPU
computation only takes 0.1 s, the transfer dominates. This is why
**data locality** matters: keep data on GPU, process there, return
only results.

## 20. Exercises (continued)

5. A kernel uses 128 registers/thread, 48 KB shared/thread-block.
   SM has 64K regs, 128 KB shared, max 2048 threads. What's max
   occupancy? Is it register-limited, shared-limited, or thread-limited?
6. A matmul reads 1 GB from HBM at 3 TB/s → 0.33 ms. If you could
   keep the matrix in shared memory across 100 iterations, what's the
   effective bandwidth improvement?
7. Compare PCIe 5.0 x16 (~64 GB/s) vs. NVLink 4.0 (~900 GB/s) for
   GPU-GPU communication in a multi-GPU training job. Why does NVLink
   matter more than PCIe bandwidth?
8. A workload alternates CPU and GPU phases 100× per second. Each
   transfer is 1 MB. PCIe 4.0 latency ~1 µs + transfer ~30 µs. Total
   overhead per second? Is GPU acceleration worth it?

## 25. GPU Memory Hierarchy: A Deep Dive

```
Registers (per-thread, 255×32-bit max)
  ↓
Shared memory / L1 (per-SM, 128-228 KB, software-managed + cache)
  ↓
L2 cache (per-GPU, 50-60 MB, partitioned)
  ↓
HBM2e/HBM3 (off-chip, 3-6 TB/s, 80-96 GB)
```

**Register file:** each SM has 64K×32-bit registers, partitioned across
warp schedulers. Max 255 registers/thread (255×32 = ~8 KB/thread) —
register pressure limits occupancy (more registers/thread → fewer
resident warps).

**Shared memory:** software-managed scratchpad, ~128 KB/SM configurable.
Used for tiling, staging, and inter-thread communication within a
block. Bank conflicts (multiple threads accessing same bank) serialize
accesses — padding and swizzle patterns mitigate.

**L2:** large, partitioned cache for global memory. Coherent across
SMs (NVIDIA) or non-coherent (older AMD). Victim-inclusive policies
common.

**HBM:** stacked DRAM on interposer, TSV-connected. 6–12 stacks per
GPU, each ~1 TB/s → 6–12 TB/s aggregate. This is what makes GPU
memory bandwidth 30–60× a CPU's DDR5.

## 26. Warp Scheduling and Latency Hiding

A GPU SM has 4 warp schedulers, each issuing 1 instruction/cycle from
its assigned warps. With ~64 warps/SM resident, each scheduler manages
~16 warps.

**Latency hiding:** when a warp stalls (memory access ~400 cycles, ALU
dependency ~20 cycles), the scheduler switches to another ready warp.
The more warps resident, the better the latency hiding — this is why
occupancy matters.

**Occupancy limiters:**
- Registers: 64K regs/SM ÷ (regs/thread × 32 threads/warp) = max warps.
- Shared memory: 128 KB/SM ÷ shared/thread-block.
- Threads/SM: hardware max (e.g., 2048 threads = 64 warps).

A kernel using 255 registers/thread can only have ~8 warps/SM resident
→ poor latency hiding → memory-bound even with high bandwidth.

## 27. CPU-GPU Data Transfer: The PCIe Bottleneck

Data must move between CPU and GPU over PCIe (or NVLink/CXL):

- **PCIe 4.0 x16:** ~32 GB/s bidirectional.
- **PCIe 5.0 x16:** ~64 GB/s.
- **NVLink 4.0:** ~900 GB/s (GPU-GPU, not CPU-GPU).
- **CXL 3.0:** ~256 GB/s (CPU-GPU coherent).

A 10 GB dataset transfer over PCIe 4.0 takes ~0.3 s — if the GPU
computation only takes 0.1 s, the transfer dominates. This is why
**data locality** matters: keep data on GPU, process there, return
only results.

## 28. Exercises (continued)

17. A kernel uses 128 registers/thread, 48 KB shared/thread-block.
    SM has 64K regs, 128 KB shared, max 2048 threads. What's max
    occupancy? Is it register-limited, shared-limited, or thread-limited?
18. A matmul reads 1 GB from HBM at 3 TB/s → 0.33 ms. If you could
    keep the matrix in shared memory across 100 iterations, what's the
    effective bandwidth improvement?
19. Compare PCIe 5.0 x16 (~64 GB/s) vs. NVLink 4.0 (~900 GB/s) for
    GPU-GPU communication in a multi-GPU training job. Why does NVLink
    matter more than PCIe bandwidth?
20. A workload alternates CPU and GPU phases 100× per second. Each
    transfer is 1 MB. PCIe 4.0 latency ~1 µs + transfer ~30 µs. Total
    overhead per second? Is GPU acceleration worth it?

## 29. GPU Kernel Launch and Occupancy

**Launch overhead:** ~5–10 µs per kernel launch (driver, command buffer,
synchronization). For small workloads, this dominates:

- **CPU-only:** 1 µs for small computation.
- **GPU:** 10 µs launch + 5 µs execution + 5 µs sync = 20 µs.

**Amortization techniques:**
- **CUDA graphs:** pre-record kernel sequences, replay with ~1 µs.
- **Persistent kernels:** one launch, loop over many problems.
- **Unified memory:** avoid explicit copies.

**Occupancy** = resident warps / max warps per SM. High occupancy hides
latency — a GPU's version of OOO, but at warp granularity.

**Occupancy limiters:**
- Registers: 64K regs/SM ÷ (regs/thread × 32 threads/warp).
- Shared memory: 128 KB/SM ÷ shared/thread-block.
- Threads/SM: hardware max (e.g., 2048 threads = 64 warps).

## 30. Tensor Cores and the Precision Ladder

Tensor cores perform 4×4 (or 8×8) matrix multiply-accumulate per
instruction at reduced precision:

- **FP16:** 2× FP32 throughput.
- **BF16:** same width, wider exponent — better for training.
- **TF32:** 19-bit "TensorFloat" — FP32-range with FP16-mantissa.
- **FP8/INT8/INT4:** 2–4× further gains.

The trend: **precision is a performance knob**, not just an accuracy
parameter — a deliberate architectural bet that ML workloads tolerate
lower precision.

## 31. Exercises (continued)

21. A kernel has a warp where 16 threads take path A (10 cycles) and 16
    take path B (4 cycles). What's the warp execution time?
22. Design a tiled matmul: 128×128 tile in shared memory, 32×32 thread
    block computes 16×16 output sub-tile. Calculate shared-memory
    traffic vs. global-memory traffic reduction.
23. A memory-bound kernel reads 4 GB once. GPU HBM3 = 3 TB/s, CPU
    DDR5 = 100 GB/s. Compute minimum time on each.
24. Compare FP16 vs. TF32 for training: FP16 has 10-bit mantissa,
    TF32 has 10-bit mantissa + 8-bit exponent. When does FP16's
    narrower exponent cause overflow?

## 29. GPU Kernel Launch and Occupancy

**Launch overhead:** ~5–10 µs per kernel launch (driver, command buffer,
synchronization). For small workloads, this dominates:

- **CPU-only:** 1 µs for small computation.
- **GPU:** 10 µs launch + 5 µs execution + 5 µs sync = 20 µs.

**Amortization techniques:**
- **CUDA graphs:** pre-record kernel sequences, replay with ~1 µs.
- **Persistent kernels:** one launch, loop over many problems.
- **Unified memory:** avoid explicit copies.

**Occupancy** = resident warps / max warps per SM. High occupancy hides
latency — a GPU's version of OOO, but at warp granularity.

**Occupancy limiters:**
- Registers: 64K regs/SM ÷ (regs/thread × 32 threads/warp).
- Shared memory: 128 KB/SM ÷ shared/thread-block.
- Threads/SM: hardware max (e.g., 2048 threads = 64 warps).

## 30. Tensor Cores and the Precision Ladder

Tensor cores perform 4×4 (or 8×8) matrix multiply-accumulate per
instruction at reduced precision:

- **FP16:** 2× FP32 throughput.
- **BF16:** same width, wider exponent — better for training.
- **TF32:** 19-bit "TensorFloat" — FP32-range with FP16-mantissa.
- **FP8/INT8/INT4:** 2–4× further gains.

The trend: **precision is a performance knob**, not just an accuracy
parameter — a deliberate architectural bet that ML workloads tolerate
lower precision.

## 31. Exercises (continued)

21. A kernel has a warp where 16 threads take path A (10 cycles) and 16
    take path B (4 cycles). What's the warp execution time?
22. Design a tiled matmul: 128×128 tile in shared memory, 32×32 thread
    block computes 16×16 output sub-tile. Calculate shared-memory
    traffic vs. global-memory traffic reduction.
23. A memory-bound kernel reads 4 GB once. GPU HBM3 = 3 TB/s, CPU
    DDR5 = 100 GB/s. Compute minimum time on each.
24. Compare FP16 vs. TF32 for training: FP16 has 10-bit mantissa,
    TF32 has 10-bit mantissa + 8-bit exponent. When does FP16's
    narrower exponent cause overflow?

## 9. Summary

- GPUs optimize for throughput via SIMT and massive parallelism.
- SIMT: warps of threads execute in lockstep; divergence handled by
  serialization.
- Hierarchy: SM/CU → warp scheduler → CUDA cores → shared memory → L1/L2 →
  HBM.
- Memory: registers → shared memory → L1 → L2 → HBM; bandwidth critical.
- Tensor cores: specialized matrix units for ML.
- Programming: CUDA, ROCm, SYCL, OpenCL.
- Heterogeneous: discrete/integrated GPUs, unified memory.
- Performance: throughput-oriented, memory-bound often, needs high
  occupancy.
