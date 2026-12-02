---
title: "19.03 — Memory Management and Cache Optimization for Quantitative Code"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/19_SOFTWARE_ENGINEERING/03_memory_cache_optimization.md
document_type: document
last_reviewed: 2026-11-30
---
# 19.03 — Memory Management and Cache Optimization for Quantitative Code

## 1. The Memory Hierarchy as the Real Performance Model

A useful mental correction for quantitative programmers: **the CPU is not the
bottleneck; memory is.** Modern cores execute instructions far faster than they
can fetch data from DRAM. The hierarchy (approximate latencies on a typical
server, ~3 GHz):

| Level | Size (typical) | Latency (cycles) | Bandwidth |
|---|---|---|---|
| Registers | ~KB | 0–1 | several TB/s |
| L1 d-cache | 32–48 KB/core | 4 | ~2×64 B/cycle |
| L2 | 1–2 MB/core | ~12–14 | ~64 B/cycle |
| L3 (shared) | 8–64 MB | ~40–50 | ~100–300 GB/s |
| DRAM | 100s GB | ~200–300 | ~50–300 GB/s |
| NVMe SSD | TBs | ~10⁵–10⁶ | ~3–7 GB/s |

A DRAM access is ~100× an L1 access. A workload that is compute-light and
memory-heavy (backtests, Monte Carlo, dataframe scans) runs at memory bandwidth,
not FLOPs. This reframes optimization: the goal is not fewer instructions but
fewer cache misses, fewer bytes moved, and fewer page faults.

### 1.1 Roofline model

The roofline model predicts performance as
$$P = \min\big(P_{\text{peak}},\; I \cdot B_{\text{ridge}}\big),$$
where $I$ is arithmetic intensity (FLOPs per byte) and $B_{\text{ridge}}$ is
bandwidth at the machine's ridge point. A backtest reading 8-byte returns with
~10 FLOPs of work per element has $I \approx 1.25$ FLOP/byte — deeply
memory-bound. A matmul with $I \gg 10$ is compute-bound. Knowing which regime
you're in determines the optimization: memory-bound code needs fewer bytes and
better locality; compute-bound code needs vectorization and parallelism.

## 2. Cache Mechanics

### 2.1 Lines, sets, associativity

Caches operate on **cache lines** of 64 bytes (x86). A miss loads the whole line;
spatial locality exploits this — if you need byte 0 of a line you'll likely
want bytes 1–63 too. **Temporal locality** — recently used data stays in cache.

Associativity matters for conflict misses: an 8-way L1 means 8 lines can map to
the same set; a strided access pattern with stride = cache size causes
**conflict misses** even though total footprint fits. Example: iterating over
`array[i][j]` with `stride = 4096` elements (32 KB apart) hits the same L1 set
repeatedly, evicting useful lines. Fix: pad rows (`stride = 4097` elements) or
transpose the loop.

### 2.2 False sharing

Covered in detail in §2 of the C++ chapter, restated here because it applies to
Python's threading too: two threads writing to variables that share a 64-byte
line cause the line to ping-pong between cores, destroying parallelism. In
NumPy, column-major vs row-major layouts and axis ordering determine which
dimensions are contiguous; `np.ascontiguousarray` and explicit axis choices are
the tools.

### 2.3 NUMA effects

Multi-socket servers have non-uniform memory access: accessing memory on the
remote socket costs ~1.5–2× local latency. Threads should be pinned to cores
(`taskset`, `sched_setaffinity`, `numactl --cpunodebind --membind`) near their
data. A process that migrates between NUMA nodes sees wildly variable
performance; pinning is standard in HFT deployment.

## 3. Memory Allocation Patterns in Python and C++

### 3.1 Python object overhead

Every Python object has ~16 bytes of header (refcount + type pointer). A NumPy
`ndarray` of `float64` stores raw doubles, but a pandas `DataFrame` column of
dtype `object` stores pointers to Python `float` objects — 24 bytes each plus
allocator overhead, ~3× the memory of `float64`, and every operation goes
through Python's `__float__`/comparison dispatch. **Rule: never store numeric
data in object dtype.** Enforce at ingest:

```python
s = pd.to_numeric(s, errors='coerce')   # audit NaN count after
df = df.astype({'price': 'float64', 'qty': 'int64'})
```

Similarly, Python lists of floats are ~8 bytes of pointer + 24-byte objects;
convert to `np.array` immediately for computation.

### 3.2 NumPy allocation strategies

- **Preallocate + `out=`:** `np.empty(shape, dtype=np.float64)` once, then
  `np.multiply(a, b, out=c)`. Avoids the allocator entirely in loops.
- **`np.empty` vs `np.zeros`:** `empty` doesn't zero memory (faster but
  uninitialized); use when you overwrite every element.
- **Memory-mapped files:** `np.memmap` for arrays larger than RAM — the OS pages
  in/out, letting you process multi-GB arrays with bounded memory. Performance
  approaches RAM for sequential access, degrades for random.
- **Copy-on-write (pandas 2.x):** chained operations that previously copied now
  share buffers until written; `df.copy(deep=False)` vs `deep=True` matters.

### 3.3 C++ allocation

Covered in §3 of 19.02, summarized: pool/arena allocators for fixed-size objects;
`std::vector::reserve` to prevent reallocation; avoid `std::map`/`std::unordered_map`
in hot paths (pointer chasing, allocation per node); use flat arrays and indices.

## 4. Data Layout Transformations

### 4.1 SoA vs AoS (reprise with examples)

For a portfolio of $N$ positions with attributes `(qty, price, delta, gamma)`:

- **AoS:** `struct Position { double qty, price, delta, gamma; };` — a vector
  of $N$ structs. Good when you access all fields of one position together
  (per-position P&L).
- **SoA:** four separate arrays `qty[N], price[N], delta[N], gamma[N]`. Good
  for vectorized operations across all positions (compute total delta exposure:
  `sum(delta)` is a contiguous scan + SIMD reduction).

For cross-sectional risk, SoA wins; for event-driven per-order updates, AoS with
intrusive lists is often better. Real systems use both: SoA for batch analytics,
AoS/pools for the order path.

### 4.2 Columnar formats for storage

Parquet, Arrow, and columnar databases store each column contiguously —
compressing similar data (prices compress well, IDs don't) and enabling
predicate pushdown (scan only needed columns). Row-oriented formats (CSV,
JSON) are fine for small data but scale poorly. For time series, **columnar +
sorted by time** gives both compression and sequential access.

### 4.3 Compression trade-offs

Compression reduces I/O bytes but costs CPU. For hot data: `zstd`/`lz4` (fast,
~500 MB/s decompress) beat `gzip` (~100 MB/s) by 5×. For cold archives: `zstd -19`
or `xz` for max ratio. Parquet's built-in encodings (dictionary, delta, RLE)
compress numeric columns 5–20× vs CSV. Trade-off: decompression CPU vs storage
savings — profile before choosing level.

## 5. Algorithms with Cache Awareness

### 5.1 Blocked/tiled matrix multiplication

Naive triple-loop matmul has $O(N^3)$ FLOPs but poor cache reuse: inner loop
streams a row and column, missing cache on every access for large $N$. Blocked
matmul tiles the matrices into $B \times B$ blocks that fit in L2, computing
$C_{ij} += A_{ik} B_{kj}$ blockwise. Speedup on large matrices: 5–20×. NumPy's
BLAS already does this; hand-rolled matmul should too.

### 5.2 Sorting and searching

- **Sorting:** quicksort/introsort are cache-unfriendly for large arrays due to
  random access; mergesort with sequential access and radix sort (for integers)
  are better at scale. NumPy's `sort` uses introsort; `np.argsort` with
  `kind='stable'` (mergesort) is slower but deterministic.
- **Binary search:** $O(\log N)$ comparisons but each may miss cache; for
  repeated lookups, a sorted array + interpolation search or a hash table
  (`O(1)` average) is better. For order-book price levels, a sorted array with
  branchless binary search is standard.

### 5.3 Streaming algorithms

For data larger than RAM: process in chunks that fit cache, maintain running
sufficient statistics (Welford's algorithm for mean/variance, reservoir sampling
for quantiles). Avoid materializing the full array.

## 6. Python-Specific Memory Issues

### 6.1 Reference cycles and GC

CPython uses reference counting + a cyclic GC for cycles. Long-lived objects
in cycles (common in event-driven systems with callbacks) delay collection.
`gc.disable()` in a controlled inner loop can help but risks leaks; better to
avoid cycles (use weakrefs, explicit cleanup). `tracemalloc` finds allocation
sites.

### 6.2 Memory fragmentation

Python's allocator (pymalloc) manages small objects in pools; NumPy arrays use
`malloc` directly. Large arrays freed and reallocated can fragment the heap.
Preallocate pools of arrays for repeated shapes. `malloc_trim` and
`MALLOC_ARENA_MAX=2` (glibc) reduce fragmentation in multithreaded servers.

### 6.3 Copy-on-write surprises

`df.iloc[0]` returns a view, but `df.iloc[0] = x` may copy depending on dtype
and pandas version. `df.values` returns a NumPy view for homogeneous dtypes
(but a copy if mixed). `Series.view()`/`to_numpy()` semantics changed in pandas
2.x — test assumptions.

## 7. Worked Examples

### 7.1 Diagnosing a memory-bound backtest

Symptom: backtest of a 500-asset, 20-year daily strategy takes 4 hours.
Profiling with `line_profiler` shows 70% of time in `pandas.DataFrame.iloc`
inside the event loop. Fixes:

1. Convert price panel to `np.ndarray` once (`prices.values`) — removes pandas
   overhead per access.
2. Precompute returns matrix `R = np.diff(np.log(P), axis=0)` — one vectorized
   pass.
3. Rewrite inner loop in numba with `@njit` over the NumPy array — eliminates
   pandas entirely.
Result: ~50× speedup, memory usage drops 3×.

### 7.2 Cache-friendly covariance estimation

Computing $\Sigma = \frac{1}{T}R^T R$ for $N$ assets, $T$ observations:
- If $N \ll T$: compute $R^T R$ directly (BLAS syrk, $O(N^2 T)$).
- If $N \gg T$: compute $RR^T$ ($O(N T^2)$) then... actually for $N \gg T$,
  use the dual: $\Sigma = \frac{1}{T}(RR^T)$ is $N \times N$ — too big.
  Better: work in factor space or use shrinkage estimators that only need
  $T \times T$ operations.

The lesson: algorithm choice should respect matrix dimensions, not just
asymptotic complexity.

## 8. Tooling for Memory Analysis

- **`memory_profiler`** — line-by-line memory usage over time.
- **`tracemalloc`** — Python allocation traceback snapshots.
- **`valgrind --tool=massif`** — heap profiling for C/C++ extensions.
- **`heaptrack`** — modern heap profiler with flamegraphs.
- **`perf stat`** — cache miss rates (`cache-misses`, `L1-dcache-load-misses`).
- **Intel VTune / AMD uProf** — hardware counter analysis.
- **Numba's `@njit` diagnostics** — shows generated LLVM IR for cache hints.

## 9. Anti-Patterns Summary

1. Storing numeric data as Python objects (lists, object dtype).
2. Repeated allocation in loops instead of preallocation.
3. Accessing data in non-contiguous order without reason.
4. Using pandas `.apply`/`.iterrows` where NumPy suffices.
5. Ignoring NUMA on multi-socket servers.
6. Choosing algorithms by FLOP count, not memory access pattern.
7. Compressing hot data with slow codecs.
8. Letting the GC handle cycles in long-running services without inspection.

## 10. Key References

- Drepper, U., "What Every Programmer Should Know About Memory" (2007) —
  the canonical memory-hierarchy treatise.
- Williams, C. S., *Optimization of Computer Programs* — cache-blocking techniques.
- Intel Optimization Manual; Agner Fog's optimization manuals.
- `perf` documentation; Brendan Gregg's *Systems Performance*.
- NumPy internals documentation (`numpy.org/devdocs/internals.html`).
- pandas internals guide (`pandas.pydata.org/docs/development/internals.html`).
