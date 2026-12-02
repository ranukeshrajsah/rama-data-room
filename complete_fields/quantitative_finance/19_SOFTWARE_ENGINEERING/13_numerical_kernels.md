---
title: "19.13 — Numerical Kernels: Writing Fast Correct Code in C, Fortran, and Numba"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/19_SOFTWARE_ENGINEERING/13_numerical_kernels.md
document_type: document
last_reviewed: 2026-11-30
---
# 19.13 — Numerical Kernels: Writing Fast Correct Code in C, Fortran, and Numba

## 1. The Layer Below Python

Python's performance ceiling is set by its interpreter; NumPy's ceiling is
set by the quality of its underlying kernels. For workloads that dominate
research compute — Monte Carlo inner loops, calibration optimizers,
sparse solvers, custom time-series filters — the practitioner eventually
writes the kernel themselves. The options are C (maximum control,
maximum burden), Fortran (decades of optimized numerical libraries),
Numba (Python syntax → LLVM), or Cython (Python → C). This chapter covers
kernel design principles and the practical trade-offs.

## 2. Kernel Design Principles

### 2.1 Memory bandwidth is the budget

Most numerical kernels are memory-bound. A kernel processing an array of
$N$ doubles reads $8N$ bytes and writes $8N$ bytes; at 50 GB/s DRAM
bandwidth, $N = 10^8$ takes ~32 ms regardless of FLOP count. Optimize by:

- **Fusing passes** — combine read-transform-write into one pass instead
  of three separate array allocations.
- **Streaming access** — sequential access achieves prefetch; strided
  access wastes bandwidth on unused cache-line portions.
- **Cache blocking** — for 2D operations, tile so blocks fit in L2.

### 2.2 Vectorization

Modern CPUs execute 4–8 doubles per instruction (AVX2/AVX-512). Write
kernels that auto-vectorize:

- **No branches in inner loops** — use conditional moves or masks.
- **No function calls** — inline everything.
- **Alignment** — aligned loads/stores avoid split-cacheline penalties.
- **Restrict pointers** — `__restrict`/`restrict` tells the compiler
  there is no aliasing.

```c
void saxpy(double a, const double *restrict x,
           const double *restrict y, double *restrict out, int n) {
    for (int i = 0; i < n; i++)
        out[i] = a * x[i] + y[i];   // vectorizes cleanly
}
```

### 2.3 Parallelism

- **OpenMP** — `#pragma omp parallel for` for shared-memory loops;
  near-zero code change for embarrassingly parallel kernels.
- **pthread/std::thread** — explicit control; needed when OpenMP overhead
  or scheduling matters.
- **SIMD intrinsics** — AVX2 `_mm256_*` intrinsics for hand-vectorized
  kernels when auto-vectorization fails.

## 3. Fortran for Numerical Kernels

Fortran remains the lingua franca of scientific computing — LAPACK,
BLAS, and most legacy numerical libraries are Fortran. Advantages:

- **Array semantics** — whole-array operations (`A = B + C`) compile to
  vectorized loops without explicit indexing.
- **No aliasing by default** — Fortran's argument-passing rules assume no
  aliasing, enabling aggressive optimization without `restrict`.
- **Mature optimized libraries** — MKL, OpenBLAS, FFTW all have Fortran
  interfaces.

For new code, Fortran is rarely chosen (small talent pool, interoperability
friction), but understanding it helps when reading LAPACK internals or
porting legacy code.

## 4. Numba: JIT Compilation from Python

Numba compiles a subset of Python to machine code via LLVM:

```python
from numba import njit, prange

@njit(parallel=True, fastmath=True, cache=True)
def simulate_gbm(S0, mu, sigma, T, n_paths, n_steps, seed):
    np.random.seed(seed)
    dt = T / n_steps
    paths = np.empty(n_paths)
    for i in prange(n_paths):          # parallel over paths
        S = S0
        for j in range(n_steps):       # sequential within path
            z = np.random.standard_normal()
            S *= np.exp((mu - 0.5*sigma**2)*dt + sigma*np.sqrt(dt)*z)
        paths[i] = S
    return paths
```

### 4.1 Performance characteristics

- **Speedup:** 10–100× over pure Python for loop-dominated kernels;
  approaches C for well-written numba code.
- **`fastmath=True`:** enables reassociation and fast-math optimizations —
  faster but breaks strict IEEE-754 reproducibility; use only where
  numerical tolerance permits.
- **`parallel=True` + `prange`:** automatic thread parallelization over
  the outer loop; releases the GIL.
- **Compilation latency:** first call compiles (~seconds); `cache=True`
  caches to disk.

### 4.2 Limitations

- **Subset of Python:** no arbitrary objects, limited string support,
  no dynamic features. Works best on numerical kernels operating on
  NumPy arrays.
- **Debugging:** generated code is hard to inspect; use `NUMBA_DEBUG=1`
  or `inspect_types()` for type inference issues.
- **GPU via CUDA target:** `@cuda.jit` compiles to PTX — an alternative
  to CuPy for custom kernels.

## 5. Cython: Python with C Semantics

Cython compiles `.pyx` files to C extensions:

```cython
# cython_example.pyx
def c_saxpy(double a, double[::1] x, double[::1] y, double[::1] out):
    cdef int n = x.shape[0]
    cdef int i
    with nogil:
        for i in range(n):
            out[i] = a * x[i] + y[i]
```

- **Typed memoryviews** (`double[::1]`) enforce contiguity — errors on
  non-contiguous input instead of silently copying.
- **`nogil`:** releases the GIL inside loops for true parallelism.
- **Interoperability:** existing Python code calls Cython functions as
  normal Python callables with ~50 ns overhead.

Cython is often the path of least resistance for wrapping existing
NumPy code — incrementally add types to hot loops rather than rewriting.

## 6. Choosing a Kernel Strategy

| Approach | Speed | Effort | Best for |
|---|---|---|---|
| Pure NumPy | baseline | none | vectorized ops |
| Numba | 10–100× | low | loop kernels, Monte Carlo |
| Cython | 5–50× | medium | wrapping NumPy, gradual typing |
| C/C++ extension | 10–100× | high | maximum control, deployment |
| Fortran | 10–100× | high | LAPACK-style kernels, legacy |
| CUDA/CuPy | 10–1000× | high | massive parallelism |

**Rule of thumb:** Profile first. If NumPy is already memory-bound at
d hardware limits, no amount of kernel optimization helps — change the
algorithm or reduce bytes moved. Kernel optimization matters when Python
overhead or poor memory access patterns are the bottleneck.

## 7. Worked Example: Optimizing a Backtest Inner Loop

**Problem:** Backtest a pairs-trading strategy on 500 stocks × 20 years
daily. Python loop over days × stocks: 2.5M iterations, ~4 hours.

**Profile:** 80% of time in the inner loop computing z-scores and
spread signals; 20% in pandas indexing.

**Numba solution:**

```python
@njit(cache=True)
def backtest_inner(prices, lookback, z_entry, z_exit):
    n_days, n_stocks = prices.shape
    positions = np.zeros(n_stocks)
    equity = np.empty(n_days)
    for t in range(lookback, n_days):
        # compute rolling mean/std per stock (vectorized inside numba)
        ...
    return equity
```

Result: ~100× speedup → ~2.5 minutes. Memory: operate on precomputed
NumPy array, not pandas — removes indexing overhead.

## 8. Key References

- Numba documentation (`numba.pydata.org`); `numba-cuda` for GPU.
- Cython documentation (`cython.org`); *Cython: A Guide for Python
  Programmers* (Smith).
- *Optimizing Scientific Computing* — various kernel optimization guides.
- Agner Fog's optimization manuals; Intel intrinsics guide.
- LAPACK/BLAS documentation for Fortran numerical kernels.
