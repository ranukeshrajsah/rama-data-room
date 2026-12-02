---
title: "19.04 — GPU Computing for Quantitative Finance: CUDA, CuPy, and JAX"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/19_SOFTWARE_ENGINEERING/04_gpu_computing_cuda_cupy_jax.md
document_type: document
last_reviewed: 2026-11-30
---
# 19.04 — GPU Computing for Quantitative Finance: CUDA, CuPy, and JAX

## 1. Why GPUs for Finance

GPUs were designed for graphics — massive parallelism over simple, uniform
operations on large arrays. That is almost exactly the profile of quantitative
finance workloads: Monte Carlo simulation, tensor operations for deep learning,
large covariance/batch matrix operations, and embarrassingly parallel scenario
analysis. A modern data-center GPU (e.g., NVIDIA H100) delivers ~60 TFLOP/s of
dense FP64 (or ~1 PFLOP/s FP16/BF16 tensor-core throughput) versus ~1–5 TFLOP/s
for a high-end CPU — a 10–1000× advantage depending on dtype and operation —
at the cost of: data must reside on the device, kernels must be parallel enough
to saturate thousands of cores, and PCIe/NVLink transfers are slow relative to
compute.

The three canonical use cases:

1. **Monte Carlo simulation** — pricing path-dependent derivatives, VaR/CVaR,
   counterfactual scenarios. Millions of independent paths × thousands of steps.
2. **Machine learning** — training/finetuning models on market data (see
   16_MACHINE_LEARNING_FINANCE); PyTorch/JAX dominate.
3. **Batch numerical linear algebra** — large covariance estimation, PCA,
   portfolio optimization over scenario matrices, tensor contractions for
   multi-asset term structures.


## 2. CUDA Programming Model

### 2.1 Threads, blocks, grids

CUDA exposes a SIMT (single instruction, multiple threads) model:

- **Thread** — smallest unit, executes one instruction stream.
- **Block (thread block)** — up to 1024 threads (Hopper: 1024; older: 512) that
  share a fast on-chip shared memory and can synchronize via `__syncthreads()`.
- **Grid** — collection of blocks, distributed across streaming multiprocessors
  (SMs). An H100 has 132 SMs, each with 128 FP32 CUDA cores + 4 tensor cores.

The programmer writes a `__global__` kernel launched as
`kernel<<<gridDim, blockDim, sharedMemBytes, stream>>>(args...)`. Occupancy —
the fraction of SM resources used by resident warps — determines latency hiding;
target ≥50% occupancy for memory-bound kernels, higher for compute-bound.

### 2.2 Memory hierarchy

| Memory | Scope | Latency | Size |
|---|---|---|---|
| Registers | per thread | ~0 | 64K/thread max |
| Shared memory | per block | ~20–30 cycles | up to 228 KB/SM (Hopper) |
| L1/L2 cache | per SM / device | ~30–200 cycles | ~256 KB / 50 MB |
| HBM (HBM3e on H100) | device | ~400–600 cycles | 80 GB, ~3.35 TB/s |

Optimizations mirror CPU cache principles but amplified: coalesced global-memory
accesses (consecutive threads reading consecutive addresses — a 128-byte
transaction serves a warp), shared-memory tiling for matmul (each block loads
tiles into shared memory, computes partial sums), and warp-level primitives
(`__shfl_sync`, `__ballot_sync`) for reductions.

### 2.3 Kernel launch overhead and streams

Each kernel launch costs ~3–10 µs of CPU-side overhead. For small workloads,
launch overhead dominates — batch operations or use CUDA Graphs (record a
sequence of kernels once, replay with one launch). **Streams** allow
concurrent kernel execution on independent data; multi-stream pipelines
overlap compute and memory transfers. `cudaMemcpyAsync` on separate streams
with events enables producer-consumer overlap.

### 2.4 cuBLAS, cuFFT, cuRAND, cuSPARSE

NVIDIA's libraries provide optimized primitives: cuBLAS for GEMM (tensor-core
accelerated), cuFFT for FFTs, cuRAND for random numbers (Philox/curand
generators — note: cuRAND is not bitwise-reproducible across GPU architectures;
for reproducibility use fixed seeds and same hardware), cuSPARSE for sparse
algebra. Almost all high-level GPU work should use these rather than hand-written
kernels.

## 3. CuPy: NumPy on the GPU

CuPy is a near-drop-in NumPy replacement backed by CUDA:

```python
import cupy as cp
x = cp.asarray(numpy_array)          # H2D copy (~PCIe bandwidth, ~25 GB/s)
y = cp.exp(x) * cp.matmul(a, b)      # GPU kernels, async on current stream
result = cp.asnumpy(y)               # D2H copy (synchronizes)
```

Key properties:

- **`cp.ndarray` mirrors `np.ndarray`** — same ufunc protocol, broadcasting,
  indexing (mostly), `cupyx.scipy` for SciPy equivalents (sparse, signal,
  stats).
- **Memory pool** — CuPy caches device allocations (`cupy.cuda.MemoryPool`),
  avoiding `cudaMalloc` overhead; tune with `cp.cuda.Device().mem_info` and
  `mempool.free_all_blocks()`.
- **Stream semantics** — CuPy ops are asynchronous on the current stream;
  `cp.cuda.Stream.null` vs non-default streams for overlap; `cupy.cuda.Device.synchronize()`
  or `.get()` for completion.
- **Kernel fusion via `cupy.fuse()` or `ElementwiseKernel`/`ReductionKernel`** —
  fuse elementwise chains into one kernel, avoiding intermediate memory traffic.
  For `y = a*x + b*y` style ops, fusion gives 2–3× over naive ufunc chains.

### 3.1 Worked example: GPU Monte Carlo pricing

Pricing a basket option on $N$ underlyings with $M$ paths and $T$ steps:

```python
@cp.fuse()
def step(S, Z, dt, mu, sigma):
    return S * cp.exp((mu - 0.5*sigma**2)*dt + sigma*cp.sqrt(dt)*Z)

S = cp.full((M, N), S0)
for t in range(T):
    Z = cp.random.standard_normal((M, N))   # cuRAND on device
    S = step(S, Z, dt, mu, sigma)
payoff = cp.maximum(cp.min(S, axis=1) - K, 0)  # basket worst-of
price = cp.mean(payoff) * cp.exp(-r*T*dt)
```

The entire simulation runs on-device; only the scalar `price` returns to host.
For $M=10^6$, $N=100$, $T=252$: ~2.5×10¹⁰ operations — a CPU would take minutes
in NumPy; a GPU completes in seconds. The bottleneck shifts to random-number
generation and memory bandwidth, not FLOPs.

## 4. JAX: Functional GPU/TPU Computing with Autodiff

JAX (Google) provides a NumPy-like API with three differentiating features:

1. **`jax.jit`** — XLA (Accelerated Linear Algebra) compiles traced functions to
   optimized HLO→LLVM/ptx, fusing operations and enabling whole-program
   optimization. First call traces + compiles (slow); subsequent calls are fast.
   `jax.jit` with `static_argnums` for non-array args.
2. **`jax.grad`/`jax.value_and_grad`/`jax.hessian`** — automatic differentiation
   via reverse-mode AD on any pure function. For calibration: define loss as
   function of parameters, `jax.grad` gives exact gradients — no finite
   differences, enabling gradient-based optimization of complex models.
3. **`jax.vmap`/`jax.pmap`** — vectorization and parallelization transforms.
   `vmap` maps a function over a leading axis (automatic batching for Monte
   Carlo — write a single-path pricer, `vmap` it over paths). `pmap` shards
   across devices/TPU cores.

### 4.1 JAX vs PyTorch vs TensorFlow for finance

- **JAX:** best for research prototyping with AD + compilation; XLA performance
  is excellent on TPU/GPU; ecosystem smaller than PyTorch.
- **PyTorch:** dominant for deep learning; `torch.compile` (TorchDynamo + Inductor)
  now provides JIT-like optimization; larger ecosystem, more production tooling.
- **TensorFlow:** mature but declining share in research; TF Probability for
  probabilistic modeling.

For quant research, JAX's AD + `vmap` + `jit` combination is uniquely powerful
for differentiable simulation and calibration. For production ML, PyTorch's
ecosystem (TorchServe, ONNX export, quantization) is more mature.

### 4.2 Reproducibility caveat

`jax.random` PRNG is deterministic given a key, but GPU reductions (e.g.,
`jnp.sum` over large arrays) may use non-deterministic atomics unless
`jax.config.update('jax_default_matmul_precision', ...)` and deterministic
algorithms are enabled. For bitwise reproducibility, set
`XLA_FLAGS=--xla_gpu_deterministic_ops=true` (slower) or accept run-to-run
variation in the last bits.

## 5. GPU Architecture Considerations for Finance

### 5.1 Occupancy and arithmetic intensity

GPU kernels need enough parallelism (many warps per SM) and enough work per
thread to amortize memory latency. A Monte Carlo kernel with 10 FLOPs per random
number is memory/latency-bound on the RNG; a matmul with 1000 FLOPs per element
is compute-bound and uses tensor cores. Profile with `nsys` (NVIDIA Nsight
Systems) and `ncu` (Nsight Compute) — look at `sm__throughput`,
`dram__throughput`, and `launch__registers_per_thread` metrics.

### 5.2 Mixed precision

Tensor cores accelerate FP16/BF16/TF32 matmuls 8–16× over FP32. For ML training,
mixed precision (FP16/BF16 compute, FP32 accumulate) is standard and safe.
For financial simulation, FP16 has ~3 decimal digits — insufficient for prices
but usable for features/logits with care. TF32 (19-bit mantissa) is a good
middle ground for matmul-heavy research code on Ampere+.

### 5.3 Multi-GPU and distributed

- **Data parallelism:** `jax.pmap`/`torch.distributed` shards batch across GPUs.
- **Model parallelism:** rare in finance (models are small); tensor parallelism
  for very large transformers.
- **NVLink/NVSwitch:** GPU-to-GPU bandwidth ~900 GB/s (NVLink 4.0) vs PCIe
  ~64 GB/s — matters for all-reduce in distributed training.
- **Multi-node:** InfiniBand/RoCE for cluster training; typically unnecessary
  for finance-scale models.

## 6. When NOT to Use a GPU

- **Latency-critical single computations:** kernel launch + transfer overhead
  (~10–50 µs) exceeds CPU compute for small problems. A single 100×100 matmul
  is faster on CPU.
- **Irregular, branch-heavy code:** SIMT model handles divergence poorly;
  order-matching or tree traversal doesn't map well.
- **Small datasets:** if the working set fits in L3 cache and the computation
  is <1 ms on CPU, GPU transfer overhead dominates.
- **Development cost:** CUDA debugging is hard (no printf in kernels easily,
  race conditions, memory errors crash the context). Use CuPy/JAX high-level
  APIs unless you need custom kernels.

## 7. Cloud GPU Economics

GPU instances are expensive: an H100 on AWS costs ~$2–8/hr depending on
commitment; A100 ~$1–3/hr; consumer GPUs (RTX 4090) ~$0.3–0.7/hr on spot markets.
For Monte Carlo batches or ML training, cloud GPUs pay off at scale; for
interactive research, a local RTX 4090/5090 or a single A100 instance is often
optimal. Spot/preemptible instances cut costs 50–70% but require checkpointing.

## 8. Anti-Patterns

1. **Transferring data every iteration** — keep data on device; use pinned
   host memory for async transfers.
2. **Writing custom kernels when cuBLAS/cuRAND suffice** — library kernels are
   hand-tuned by NVIDIA.
3. **Ignoring occupancy** — a kernel using 256 threads/block with 64 registers
   may only fit 1 block/SM → 25% occupancy.
4. **FP16 accumulation** — always accumulate in FP32 for financial quantities.
5. **Non-deterministic RNG in production** — seed and hardware-pin for
   reproducibility.
6. **Using GPU for small problems** — measure end-to-end including transfers.

## 9. Key References

- NVIDIA CUDA Programming Guide; CUDA C++ Best Practices Guide.
- CuPy documentation (`cupy.dev`); `cupyx.scipy` for extended coverage.
- JAX documentation (`jax.readthedocs.io`); XLA:ML compiler architecture.
- Trott, C. R. et al., "Kokkos" (parallel programming model, CPU+GPU).
- Kirk & Hwu, *Programming Massively Parallel Processors* — GPU architecture.
- `nsys`/`ncu` profiling guides; NVIDIA Nsight Compute documentation.
