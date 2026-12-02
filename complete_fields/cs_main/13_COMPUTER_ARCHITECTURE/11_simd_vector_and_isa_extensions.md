---
id: "13-11"
title: "SIMD, Vector Architectures, and ISA Extensions: Data-Level Parallelism"
domain: "Computer Architecture"
subdomain: "ISA Extensions"
abstract: "A detailed treatment of SIMD (Single Instruction, Multiple Data), vector architectures, and ISA extensions for data-level parallelism: packed data types, vector registers, SIMD instruction sets (SSE, AVX, NEON, SVE, RVV), GPU SIMT vs. CPU SIMD, and the trade-offs between vector length, register width, and programmability."
keywords: ["SIMD", "vector", "SSE", "AVX", "NEON", "SVE", "RVV", "data-level parallelism", "GPU", "SIMT"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.8"
sources:
  - "Hennessy & Patterson, Computer Architecture: A Quantitative Approach"
  - "Intel Intrinsics Guide"
  - "Arm NEON/SVE documentation"
  - "RISC-V Vector Extension specification"
evidence_class: "officially_specified"
related: ["13-12", "13-03"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/11_simd_vector_and_isa_extensions.md
document_type: document
last_reviewed: 2026-12-01
---

# SIMD, Vector Architectures, and ISA Extensions

## 1. Data-Level Parallelism

**Data-level parallelism (DLP)** exploits parallelism within data: the same
operation applied to multiple data elements simultaneously. SIMD (Single
Instruction, Multiple Data) is the dominant DLP technique in general-purpose
CPUs; vector architectures extend this with longer vectors and more flexible
operations.

The key insight: many workloads (media processing, scientific computing,
machine learning, encryption) have operations that apply uniformly to arrays
of data. SIMD performs these operations in parallel using wide registers and
packed data types.

## 2. Packed Data Types and Vector Registers

SIMD ISAs define **packed data types**: multiple smaller elements packed into
a wide register.

Examples (x86-64 AVX2):

- `__m256i`: 256-bit register holding eight 32-bit integers, or sixteen 16-bit
  integers, or thirty-two 8-bit integers.
- `__m256`: 256-bit register holding eight 32-bit floats, or four 64-bit
  doubles.
- AVX-512: 512-bit registers, thirty-two 16-bit integers, etc.

ARM NEON: 128-bit registers, packed 8/16/32/64-bit integers and floats.

RISC-V Vector (RVV): scalable vector registers, length-agnostic design,
supports any vector length from 128 to 65536 bits.

## 3. SIMD Instruction Sets

### x86: SSE, AVX, AVX-512

- **SSE/SSE2** (1999-2001): 128-bit XMM registers, integer and FP operations.
- **SSE3/SSSE3/SSE4** (2004-2007): additional operations, horizontal ops.
- **AVX/AVX2** (2011-2013): 256-bit YMM registers, FMA, integer ops.
- **AVX-512** (2017+): 512-bit ZMM registers, thirty-two registers, mask
  registers, conflict detection. Complex; downclocking on some early
  implementations.

x86 SIMD uses **explicit SIMD**: programmer or compiler must use intrinsics
or auto-vectorization to exploit SIMD. No implicit vectorization.

### ARM: NEON, SVE, SME

- **NEON** (ARMv7/ARMv8): 128-bit registers, fixed-length SIMD, similar to
  SSE. Ubiquitous in mobile/embedded.
- **SVE** (ARMv8.2+): Scalable Vector Extension — vector length agnostic,
  supports 128-2048 bits, predication, gather/scatter. Designed for HPC and
  AI workloads.
- **SME** (ARMv9.2+): Scalable Matrix Extension — matrix multiply operations
  for AI/ML, outer-product accumulation.

ARM SVE/SME represent a shift toward **scalable vector architectures**:
software written once runs on any vector length, from embedded to HPC.

### RISC-V: RVV

RISC-V Vector extension: scalable, length-agnostic, supports any vector
length. Design goals: simplicity, scalability, no privileged state. Growing
adoption in embedded, HPC research, and AI accelerators.

## 4. Vector vs. SIMD Terminology

- **SIMD**: fixed-width parallel operations on packed data. Term often used
  for x86/ARM NEON style extensions.
- **Vector**: longer vectors, more flexible operations, often with
  predication and gather/scatter. Term used for SVE, RVV, AVX-512.
- **SIMT**: Single Instruction, Multiple Threads — GPU execution model
  (NVIDIA CUDA, AMD ROCm). Threads in a warp/wavefront execute the same
  instruction; divergence handled by predication or serialization.

The boundary is blurry; this treatise uses SIMD for fixed-width packed
operations and vector for scalable/flexible designs.

## 5. Auto-Vectorization

Compilers can automatically vectorize loops:

```c
for (int i = 0; i < N; i++)
    c[i] = a[i] + b[i];
```

Compiler generates SIMD code processing 4-16 elements per instruction.
Auto-vectorization effectiveness varies: simple loops vectorize well;
complex control flow, dependencies, and reductions are harder.

## 6. Gather/Scatter and Predication

Advanced SIMD features:

- **Gather**: load multiple non-contiguous elements into vector registers.
  Slow on some implementations (microcoded).
- **Scatter**: store vector elements to non-contiguous addresses.
- **Predication/masking**: execute operations only on selected vector lanes.
  Essential for handling variable-length data and conditional operations
  without branching.

AVX-512 has native mask registers; SVE has predication; NEON requires
explicit masking or branchless techniques.

## 7. GPU SIMT vs. CPU SIMD

GPUs use **SIMT (Single Instruction, Multiple Threads)**:

- Thousands of threads organized into warps (NVIDIA: 32 threads) or
  wavefronts (AMD: 64 threads).
- All threads in a warp execute the same instruction; divergence (different
  branches) is handled by serializing or predication.
- Massive thread-level parallelism (thousands of concurrent threads) vs.
  SIMD's data-level parallelism within a single thread.

CPU SIMD and GPU SIMT are complementary: SIMD for moderate parallelism in
scalar code; SIMT for massive parallelism in throughput-oriented workloads.

## 8. Performance Considerations

- **Vector width**: wider vectors process more elements per instruction but
  increase register pressure and may downclock (early AVX-512).
- **Alignment**: unaligned accesses may split into multiple operations or
  trap; aligned SIMD is faster.
- **Horizontal operations**: operations across vector lanes (sum, max) are
  expensive; require shuffle/reduce sequences.
- **Port pressure**: SIMD instructions may use multiple execution ports;
  throughput varies by operation type.
- **Frequency throttling**: wide vector units may reduce clock frequency on
  some designs (notably early AVX-512 on Intel).

## 10. Worked Example: Vectorizing a Dot Product

C code:

```c
float dot(float *a, float *b, int n) {
  float s = 0;
  for (int i = 0; i < n; i++) s += a[i] * b[i];
  return s;
}
```

**Scalar:** n iterations, each: load a[i], load b[i], mul, add, loop
overhead ≈ 5–7 uops/iter.

**AVX2 (illustrative, 256-bit = 8 floats):**

```asm
vmovups ymm0, [a]      ; load 8 a's
vmovups ymm1, [b]      ; load 8 b's
vmulps  ymm2, ymm0, ymm1  ; 8 multiplies in 1 uop
vaddps  ymm3, ymm3, ymm2  ; accumulate
; loop: n/8 iterations
```

~5 uops per 8 elements = ~0.6 uop/element → **~10× fewer uops**. With
multiple accumulators (to break the add dependency chain) and unrolling,
throughput approaches memory bandwidth (~30–60 GB/s on a desktop).

**AVX-512 (512-bit = 16 floats):** doubles width again — but on some
early implementations (e.g., Skylake-X class, a real family) heavy
512-bit use downclocked the core — the classic width-vs-frequency
trade-off.

## 11. SIMD Microarchitecture: Lanes, Masks, and Ports

A 256-bit FMA unit has 8 FP32 lanes (or 4 FP64). Each lane is an
independent FP multiplier+adder. Key parameters:

- **Throughput:** 2×256-bit FMA/cycle on high-end cores → 16 FP32 FMA/
  cycle; 1× on efficiency cores.
- **Latency:** FMA ~4–5 cycles — the dependency chain limits single-
  accumulator loops; use 2–4 accumulators.
- **Port pressure:** loads (2/cycle), stores (1/cycle), shuffle/permute
  (1–2/cycle) — often the bottleneck, not the FMA itself.

**Masking (AVX-512, SVE):** per-lane predicate registers allow
conditional execution without branches — critical for irregular loops
(`if (x[i] > 0) sum += x[i]` vectorizes cleanly).

## 12. ISA Extension Families (Real, Public)

- **x86:** SSE (128-bit, 1999) → AVX (256-bit, 2011) → AVX2 (integer
  256-bit, 2013) → AVX-512 (512-bit + masks, 2015–2017) → AMX (matrix,
  Sapphire Rapids+). AVX-512 subsets (F/CD/VL/DQ/BW) vary by vendor —
  code must check `cpuid`.
- **ARM NEON:** 128-bit fixed since ARMv7; **SVE/SVE2** (128–2048-bit
  vector length, predicate registers) on Neoverse V/N2 cores — scalable
  vector is ARM's answer to wide AVX.
- **RISC-V Vector (RVV):** fully scalable VLEN (128–65536 bits),
  tail-agnostic, mask registers — the cleanest vector ISA, used in
  T-Head/SiFive/SpacemiT cores.
- **GPU SIMT:** NVIDIA warp=32 threads, AMD wavefront=64 — a "vector"
  where each lane is a full thread with its own PC (divergence handled
  by masking, 13-12).

## 13. Auto-Vectorization and the Compiler's Role

Modern compilers (GCC, LLVM, MSVC, Apple clang) auto-vectorize loops
when they can prove:

- No aliasing (`restrict` keyword, runtime alias checks).
- Trip count and alignment known or handled with epilogues.
- No loop-carried dependencies except reductions (handled with multiple
  accumulators + reassociation, which requires `-ffast-math` for FP).

**Example:** `#pragma GCC ivdep` or `#pragma omp simd` forces vector-
ization; `-fopt-info-vec` shows what vectorized. Hand-written intrinsics
(`_mm256_add_ps`) give control but hurt portability — the ISA zoo means
runtime dispatch (Intel SVML, ARM Compute Library) is standard practice.

## 14. Beyond SIMD: Matrix and Sparse Extensions

- **Intel AMX:** tile registers (8×16 FP16/BF16/INT8), `ldtilecfg`/
  `tdpbf16ps` — matrix multiply without explicit SIMD loops.
- **ARM SME:** scalable matrix extension, outer-product accumulator.
- **NVIDIA Tensor Cores:** 4×4/8×8 matrix fragments inside the SM —
  the dominant path for DL training (13-12).
- **Sparse/bfloat16:** reduced-precision formats (FP16, BF16, FP8, INT4)
  trade accuracy for 2–4× throughput — the modern trend is *precision
  scaling* as much as width scaling.

## 15. Exercises

1. Vectorize `for i: c[i] = a[i] * b[i] + d[i]` for AVX2. Count uops per
   8 elements including loads/stores. What's the theoretical max
   GFLOP/s on a 3 GHz core with 2×256-bit FMA?
2. A reduction `sum += a[i]` has a serial dependency. How many
   accumulators are needed to saturate 2×256-bit FMA throughput?
   Show the dependency-chain math.
3. Compare AVX-512 (fixed 512-bit) vs. SVE (scalable 128–2048) for a
   library vendor targeting both server and mobile. Which is easier to
   write portable code for? Why?
4. A sparse matrix has 5% nonzeros. Dense SIMD wastes 95% of lanes.
   Sketch how a sparse format (CSR) + gather/scatter or dedicated
   sparse instructions (AVX-512 VNNI, AMX-INT8) recover efficiency.

## 16. Vector Length Agnosticism and Portability

The deepest ISA design question for vectors is whether the ISA exposes
a *fixed* width (AVX-512: always 512 bits) or a *scalable* one (ARM
SVE, RISC-V RVV: VLEN is a hardware parameter the software queries at
runtime). Scalable ISAs let one binary run on a 128-bit mobile core and
a 2048-bit server core with identical source — the compiler emits
vector-length-agnostic loops.

**Trade-offs:**

- Fixed width: simpler hardware, better understood timing, but binaries
  are width-specific (need AVX2 vs. AVX-512 code paths).
- Scalable: portable, elegant, but predicate/mask handling is more
  complex and some compilers historically generated worse code for SVE
  than for NEON.

This is why ARM positioned SVE2 as "NEON that scales" — the same
programmer model, wider hardware. Apple's AMX matrix extension went a
different direction: fixed-shape tiles (16×16) with dedicated matrix
instructions, optimizing for the specific ML/GEMM shape rather than
general vectors.

## 17. Shuffle, Permute, and Data Movement — The Hidden Cost

Vector code spends significant uop budget on *data movement*:

- **Broadcast:** `vbroadcastss` — replicate scalar to all lanes (1 uop).
- **Shuffle/permute:** `vpermps`, `vshufps` — rearrange lanes across
  registers (1–2 uops, often on a dedicated shuffle port).
- **Extract/insert:** moving between vector and scalar registers.
- **Transpose:** 4×4 or 8×8 element transpose for matrix ops — several
  shuffles.

On a 2-load + 1-store + 1-shuffle port core, a kernel doing heavy
transposes becomes shuffle-port-bound long before FMA-bound. This is
why memory-layout choices (SoA vs. AoS, row-major vs. column-major)
dominate SIMD performance more than raw instruction count.

**Example:** transposing a 4×4 FP32 matrix with AVX requires ~8 shuffles
+ blends ≈ 24 uops — comparable to the 16 FMAs of the GEMM it enables.
Layout-aware algorithms avoid the transpose entirely.

## 18. Precision and the Vector Width Sweet Spot

Historical trend: SIMD width doubled every ~3–5 years (128→256→512)
while per-lane precision halved (FP64→FP32→FP16→BF16→FP8). The product
— total bits processed per cycle — grew ~4× per generation, but only
for workloads that tolerate lower precision.

**The precision ladder (bits per element):**

| Format | Mantissa | Exponent | Use case |
|---|---|---|---|
| FP64 | 52 | 11 | HPC, financial |
| FP32 | 23 | 8 | general compute |
| TF32 | 10 | 8 | ML training (NVIDIA) |
| FP16 | 10 | 5 | ML inference/training |
| BF16 | 7 | 8 | ML training (better range) |
| FP8 | 3–4 | 4–5 | inference (E4M3/E5M2) |
| INT8 | — | — | quantized inference |
| INT4 | — | — | extreme quantization |

The architectural bet: most modern workloads are ML, and ML tolerates
8-bit or lower precision with quantization-aware training — so vector
width keeps doubling while precision keeps shrinking.

## 19. Exercises (continued)

5. A kernel uses `vpermps` heavily — 3 shuffles per 8 FMAs. If the core
   has 1 shuffle port at 1/cycle and 2 FMA ports at 1/cycle each, which
   port saturates first? At what FMA:shuffle ratio does it balance?
6. Write RVV code (conceptual) for a length-agnostic dot product using
   `vsetvli` — how does it differ from fixed-length AVX2 intrinsics?
7. A 512-bit vector unit processes 16 FP16 or 8 FP32 or 4 FP64 per
   instruction. For a FP64 workload, is AVX-512 actually wider than
   AVX2? (Hint: 512/64 = 8 lanes vs. 256/64 = 4 lanes — yes, 2×.)
8. Design a layout for a struct-of-arrays vs. array-of-structs that
   minimizes shuffle ops for a kernel computing `c[i] = a[i]*b[i] +
   d[i]` where a,b,c are AoS with 4 fields each.

## 23. ISA Extension Design Philosophy

The proliferation of SIMD extensions reflects a design tension:

**Width vs. frequency.** Doubling vector width (128→256→512 bits)
doubles per-instruction work but increases register file size,
execution units, and power. On some implementations (e.g., early
AVX-512 on Skylake-X class cores — real family), sustained 512-bit use
downclocked the core — the "frequency wall" problem. Modern designs
mitigate via better power delivery, fused multiply-add units, and
heterogeneous cores (P-cores with wide vectors, E-cores with narrow).

**Masking vs. predication.** AVX-512 uses mask registers (opmask) for
per-lane predication; ARM SVE uses predicate registers; RISC-V RVV uses
mask registers too. Masking enables conditional vector execution
without branches — essential for irregular loops and sparse data.

**Scalable vs. fixed.** SVE/RVV's vector-length-agnostic programming
model (VLEN is a hardware parameter queried at runtime) enables one
binary across 128-bit mobile and 2048-bit server cores. The cost:
more complex compilers and less predictable timing.

## 24. Gather/Scatter and Irregular Access

Vector units assume contiguous data — real workloads often don't:

- **Gather:** load elements from arbitrary indices into vector lanes.
  x86 `vgatherdps`, ARM `ld1 gather`, RVV `vluxei32`. Slow — each
  element may be a separate cache line access; hardware coalesces what
  it can.
- **Scatter:** store vector lanes to arbitrary indices — even slower,
  write-combining challenges.

**Sparse matrix example:** CSR format stores nonzero values contiguously
but column indices separately — gather/scatter or sparse-specific
instructions (AVX-512 VNNI, NVIDIA sparse tensor cores) recover
efficiency vs. dense SIMD wasting 95% of lanes on zeros.

## 25. Matrix Extensions: AMX, SME, Tensor Cores

The latest ISA trend is dedicated matrix units:

- **Intel AMX (Sapphire Rapids+):** 2D tile registers (8×16), `tdp`
  (tile dot product) instructions for INT8/BF16 — matrix multiply
  without explicit SIMD loops. Tiles persist across instructions —
  a new programming model.
- **ARM SME:** scalable matrix extension — outer-product accumulate,
  vector-length agnostic.
- **NVIDIA Tensor Cores:** 4×4/8×8 MMA per instruction at FP16/TF32/
  INT8/FP8 — the dominant DL path.
- **AMD WMMA:** similar matrix instructions in CDNA/RDNA GPUs.

These represent a shift from "vectorize everything" to "specialize
for the dominant workload" — matrix multiply being the canonical case.

## 26. Exercises (continued)

13. A 256-bit FMA unit processes 8 FP32 or 4 FP64 per cycle. For a
    FP64 workload, is AVX-512 (512-bit) actually wider than AVX2?
    (512/64=8 lanes vs. 256/64=4 lanes — yes, 2×.)
14. Write RVV code (conceptual) for a length-agnostic dot product using
    `vsetvli` — how does it differ from fixed-length AVX2 intrinsics?
15. A kernel uses `vpermps` heavily — 3 shuffles per 8 FMAs. If the core
    has 1 shuffle port at 1/cycle and 2 FMA ports at 1/cycle each, which
    port saturates first?
16. Design a layout for AoS vs. SoA that minimizes shuffle ops for
    `c[i] = a[i]*b[i] + d[i]` where a,b,c are AoS with 4 fields each.

## 29. Auto-Vectorization and the Compiler's Role

Modern compilers (GCC, LLVM, MSVC, Apple clang) auto-vectorize loops
when they can prove:

- **No aliasing:** `restrict` keyword or runtime alias checks.
- **Trip count:** known or handled with epilogues.
- **Alignment:** known or handled with unaligned loads.
- **No loop-carried dependencies:** except reductions (handled with
  multiple accumulators + reassociation).

**Example:**

```c
// Vectorizable
for (int i = 0; i < n; i++) c[i] = a[i] * b[i];

// Not vectorizable without restrict
for (int i = 0; i < n; i++) a[i] = a[i] + b[i];  // may alias

// With restrict
void f(float *restrict a, float *restrict b, int n) {
  for (int i = 0; i < n; i++) a[i] += b[i];
}
```

**Pragmas:** `#pragma GCC ivdep`, `#pragma omp simd` force vectorization.
`-fopt-info-vec` shows what vectorized.

## 30. Precision and the Vector Width Sweet Spot

Historical trend: SIMD width doubled every ~3–5 years while per-lane
precision halved:

| Generation | Width | Precision | Use case |
|---|---|---|---|
| SSE | 128-bit | FP32 | General |
| AVX | 256-bit | FP32/FP64 | General |
| AVX-512 | 512-bit | FP32/FP64/FP16 | HPC, ML |
| AMX | Tile | INT8/BF16 | Matrix multiply |

The product — total bits processed per cycle — grew ~4× per generation,
but only for workloads that tolerate lower precision. This is why ML
workloads benefit most from SIMD — they can use FP16/BF16/INT8.

## 31. Exercises (continued)

17. A kernel uses `vpermps` heavily — 3 shuffles per 8 FMAs. If the core
    has 1 shuffle port at 1/cycle and 2 FMA ports at 1/cycle each, which
    port saturates first?
18. Write RVV code (conceptual) for a length-agnostic dot product using
    `vsetvli` — how does it differ from fixed-length AVX2 intrinsics?
19. A 512-bit vector unit processes 16 FP16 or 8 FP32 or 4 FP64 per
    instruction. For a FP64 workload, is AVX-512 actually wider than
    AVX2?
20. Design a layout for AoS vs. SoA that minimizes shuffle ops for
    `c[i] = a[i]*b[i] + d[i]` where a,b,c are AoS with 4 fields each.

## 29. Auto-Vectorization and the Compiler's Role

Modern compilers (GCC, LLVM, MSVC, Apple clang) auto-vectorize loops
when they can prove:

- **No aliasing:** `restrict` keyword or runtime alias checks.
- **Trip count:** known or handled with epilogues.
- **Alignment:** known or handled with unaligned loads.
- **No loop-carried dependencies:** except reductions (handled with
  multiple accumulators + reassociation).

**Example:**

```c
// Vectorizable
for (int i = 0; i < n; i++) c[i] = a[i] * b[i];

// Not vectorizable without restrict
for (int i = 0; i < n; i++) a[i] = a[i] + b[i];  // may alias

// With restrict
void f(float *restrict a, float *restrict b, int n) {
  for (int i = 0; i < n; i++) a[i] += b[i];
}
```

**Pragmas:** `#pragma GCC ivdep`, `#pragma omp simd` force vectorization.
`-fopt-info-vec` shows what vectorized.

## 30. Precision and the Vector Width Sweet Spot

Historical trend: SIMD width doubled every ~3–5 years while per-lane
precision halved:

| Generation | Width | Precision | Use case |
|---|---|---|---|
| SSE | 128-bit | FP32 | General |
| AVX | 256-bit | FP32/FP64 | General |
| AVX-512 | 512-bit | FP32/FP64/FP16 | HPC, ML |
| AMX | Tile | INT8/BF16 | Matrix multiply |

The product — total bits processed per cycle — grew ~4× per generation,
but only for workloads that tolerate lower precision. This is why ML
workloads benefit most from SIMD — they can use FP16/BF16/INT8.

## 31. Exercises (continued)

17. A kernel uses `vpermps` heavily — 3 shuffles per 8 FMAs. If the core
    has 1 shuffle port at 1/cycle and 2 FMA ports at 1/cycle each, which
    port saturates first?
18. Write RVV code (conceptual) for a length-agnostic dot product using
    `vsetvli` — how does it differ from fixed-length AVX2 intrinsics?
19. A 512-bit vector unit processes 16 FP16 or 8 FP32 or 4 FP64 per
    instruction. For a FP64 workload, is AVX-512 actually wider than
    AVX2?
20. Design a layout for AoS vs. SoA that minimizes shuffle ops for
    `c[i] = a[i]*b[i] + d[i]` where a,b,c are AoS with 4 fields each.

## 32. Vector Length Agnosticism and Portability

The deepest ISA design question for vectors is whether the ISA exposes
a *fixed* width (AVX-512: always 512 bits) or a *scalable* one (ARM
SVE, RISC-V RVV: VLEN is a hardware parameter the software queries at
runtime). Scalable ISAs let one binary run on a 128-bit mobile core and
a 2048-bit server core with identical source — the compiler emits
vector-length-agnostic loops.

**Trade-offs:**
- Fixed width: simpler hardware, better understood timing, but binaries
  are width-specific (need AVX2 vs. AVX-512 code paths).
- Scalable: portable, elegant, but predicate/mask handling is more
  complex and some compilers historically generated worse code for SVE
  than for NEON.

This is why ARM positioned SVE2 as "NEON that scales" — the same
programmer model, wider hardware. Apple's AMX matrix extension went a
different direction: fixed-shape tiles (16×16) with dedicated matrix
instructions, optimizing for the specific ML/GEMM shape rather than
general vectors.

## 33. Exercises (continued)

21. A 256-bit FMA unit processes 8 FP32 or 4 FP64 per cycle. For a
    FP64 workload, is AVX-512 (512-bit) actually wider than AVX2?
22. Write RVV code (conceptual) for a length-agnostic dot product using
    `vsetvli` — how does it differ from fixed-length AVX2 intrinsics?
23. A kernel uses `vpermps` heavily — 3 shuffles per 8 FMAs. If the core
    has 1 shuffle port at 1/cycle and 2 FMA ports at 1/cycle each, which
    port saturates first?
24. Design a layout for AoS vs. SoA that minimizes shuffle ops for
    `c[i] = a[i]*b[i] + d[i]` where a,b,c are AoS with 4 fields each.

## 9. Summary

- SIMD exploits data-level parallelism with packed data types and wide
  registers.
- x86: SSE → AVX → AVX-512 (fixed width, explicit SIMD).
- ARM: NEON → SVE → SME (scalable vectors, predication, matrix ops).
- RISC-V: RVV (scalable, length-agnostic).
- Auto-vectorization by compilers for simple loops.
- Gather/scatter and predication for advanced data access patterns.
- GPU SIMT complements CPU SIMD for massive parallelism.
- Performance: vector width, alignment, horizontal ops, port pressure,
  frequency throttling.
