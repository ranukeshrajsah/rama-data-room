---
id: "13-16"
title: "Representative Architectures: x86-64, Armv8/9, and RISC-V Implementation Notes"
domain: "Computer Architecture"
subdomain: "ISA Families"
abstract: "Implementation-focused notes on the three dominant ISA families: x86-64 (Intel/AMD), Armv8/9 (Arm), and RISC-V. Covers architectural features, typical microarchitectural implementations, extension ecosystems, and the spec-vs-implementation distinction. Specific product details are kept in the hardware database; this treatise covers architectural characteristics."
keywords: ["x86-64", "Armv8", "Armv9", "RISC-V", "ISA", "microarchitecture", "extensions", "implementation"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.8"
sources:
  - "Intel 64 and IA-32 Architectures Software Developer Manuals"
  - "Arm Architecture Reference Manual (Armv8-A/Armv9-A)"
  - "RISC-V Unprivileged and Privileged ISA Specifications"
evidence_class: "officially_specified"
related: ["13-03", "13-04", "13-11"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/16_representative_isa_families.md
document_type: document
last_reviewed: 2026-12-01
---

# Representative Architectures: x86-64, Armv8/9, and RISC-V

This treatise provides architectural-level notes on the three dominant ISA
families. Specific product implementations (e.g., "Intel Core i9-14900K has
24 cores") are in the hardware database (`52_HARDWARE_DATABASE`); this
treatise covers ISA characteristics and typical microarchitectural
approaches.

## 1. x86-64

### Architectural Characteristics

- **CISC heritage**: variable-length instructions (1-15 bytes), complex
  addressing modes, 16 general-purpose registers (64-bit).
- **Backward compatibility**: maintains compatibility with 8086 (1978),
  80286, 80386, 80486, Pentium, and all subsequent extensions.
- **Privilege levels**: Ring 0-3 (though Ring 1-2 rarely used).
- **Memory model**: TSO (Total Store Order) — strong ordering, stores
  buffered.
- **Extensions**: enormous ecosystem — MMX, SSE, SSE2-4, AVX, AVX2, AVX-512,
  AES-NI, SHA extensions, BMI, etc.

### Typical Microarchitectural Implementation

Modern x86-64 cores (Intel Core, AMD Ryzen/EPYC) are:

- **Out-of-order superscalar**: 4-6+ instructions issued per cycle.
- **Deep pipelines**: 15-20 stages on high-performance cores.
- **Sophisticated branch prediction**: TAGE-like predictors, >95% accuracy.
- **Large caches**: 32-64KB L1I, 32-64KB L1D, 512KB-2MB L2, shared L3.
- **Register renaming**: 150-200+ physical registers.
- **μop-based execution**: complex x86 instructions decoded into simpler
  internal micro-operations (μops) that execute on RISC-like pipelines.

The "CISC" label applies only to the ISA encoding; the execution engine is
microarchitecturally RISC-like.

### Challenges

- **Decode complexity**: variable-length instructions require complex
  decoders; modern designs use pre-decode and caching.
- **Legacy baggage**: decades of extensions create decode and verification
  complexity; some instructions are slow or have errata.
- **Power**: high-performance x86 cores are power-hungry; mobile x86
  (Atom, Alder Lake-E) sacrifices performance for efficiency.

## 2. Armv8/Armv9

### Architectural Characteristics

- **RISC**: fixed 32-bit A64 instructions, 31 general-purpose registers
  (X0-X30) plus SP, PC, PSTATE.
- **A64 state**: 64-bit execution; A32/T32 legacy states for compatibility.
- **Memory model**: weakly ordered — requires explicit barriers for
  synchronization; more performant than x86 TSO.
- **Extensions**: NEON (SIMD), SVE (scalable vector), SME (matrix), crypto
  extensions, pointer authentication, MTE (memory tagging).
- **Privilege levels**: EL0-EL3 (user, kernel, hypervisor, secure monitor).

### Typical Microarchitectural Implementation

Arm cores span a wide range:

- **In-order embedded**: Cortex-M (microcontrollers), Cortex-A53/A55
  (efficiency cores) — simple, low-power.
- **Out-of-order application**: Cortex-A76/A78, Cortex-X (performance
  cores), Neoverse (server) — sophisticated, competitive with x86.
- **Vector**: SVE on Neoverse V/N2, SME on newer cores.

Arm's strength is **power efficiency**: mobile/embedded dominance, growing
server presence (AWS Graviton, Ampere Altra, NVIDIA Grace).

### Challenges

- **Fragmentation**: many core implementations with different feature sets;
  software must check ID registers for available extensions.
- **Weak memory model**: more complex programming; bugs more likely than
  with x86 TSO.
- **Licensing**: Arm licenses architecture; royalty model; RISC-V offers
  royalty-free alternative.

## 3. RISC-V

### Architectural Characteristics

- **Open ISA**: royalty-free, community-governed; anyone can implement.
- **Modular extensions**: base ISA (RV32I/RV64I) plus optional extensions
  (M=mul/div, A=atomics, F/D=FP, C=compressed, V=vector, etc.).
- **Multiple widths**: RV32, RV64, RV128.
- **Memory model**: weakly ordered, similar to Arm.
- **Privilege**: M-mode (machine), S-mode (supervisor), U-mode (user).

### Typical Microarchitectural Implementation

RISC-V cores range widely:

- **Simple in-order**: Rocket (Berkeley), PULP (parallel ultra-low-power),
  microcontroller cores.
- **Out-of-order**: Ventana Veyron, SiFive Performance P270/P550, Tenstorrent
  Ascalon — competitive with Arm/x86.
- **Vector**: RVV implementations emerging.

RISC-V is growing rapidly in embedded, IoT, and research; high-performance
RISC-V is emerging but less mature than Arm/x86.

### Challenges

- **Ecosystem maturity**: software/tools less mature than x86/Arm; growing
  rapidly.
- **Fragmentation**: many implementations with different extension subsets;
  software must be portable across configurations.
- **Verification**: open ISA means anyone can implement; bugs in
  implementations are possible.

## 4. Comparison Summary

| Feature | x86-64 | Armv8/9 | RISC-V |
|---|---|---|---|
| ISA type | CISC | RISC | RISC |
| Instruction length | Variable (1-15B) | Fixed 32-bit (A64) | Fixed 32-bit |
| Registers | 16 GP | 31 GP | 32 GP (RV64) |
| Memory model | TSO (strong) | Weak | Weak |
| Extensions | Vendor-specific | Arm architecture | Modular, open |
| Dominant market | Desktop/server | Mobile/embedded | Embedded/research |
| Licensing | Proprietary | Arm license | Royalty-free |
| Microarchitecture | OOO superscalar | In-order to OOO | In-order to OOO |

## 5. Spec vs. Implementation

Important distinction:

- **ISA specification**: what software can rely on (instruction semantics,
  registers, exceptions).
- **Implementation**: how a specific chip realizes the ISA (pipeline,
  caches, branch predictor). Varies across vendors and products.
- **Extensions**: optional features that may or may not be present;
  software must check availability.

Software written to an ISA runs on any conforming implementation, but
performance and available extensions vary.

## 7. Worked Example: Comparing Three ISAs on the Same Task

Task: compute `sum += a[i] * b[i]` for 1024 elements, with bounds check.

**x86-64 (CISC, variable-length):**

```asm
; rcx = counter, rdx = a ptr, rsi = b ptr, xmm0 = accumulator
loop:
  cmp rcx, 1024
  jge done
  movss xmm1, [rdx]      ; 4-5 bytes, load scalar
  mulss xmm1, [rsi]      ; memory operand!
  addss xmm0, xmm1
  add rdx, 4
  add rsi, 4
  inc rcx
  jmp loop
```

~7 instructions/iter, variable length, memory-operand saves a load
uop but complicates scheduling. With AVX2: `vmulps`/`vaddps` on 256-bit
vectors → ~8× fewer instructions.

**ARM A64 (RISC, fixed 32-bit):**

```asm
; x0 = i, x1 = a, x2 = b, s0 = sum
loop:
  cmp x0, #1024
  b.ge done
  ldr s1, [x1], #4       ; post-indexed load
  ldr s2, [x2], #4
  fmadd s0, s1, s2, s0   ; fused multiply-add!
  add x0, x0, #1
  b loop
```

6 instructions/iter, all 4 bytes, post-indexed addressing saves an
add, FMA is a single uop. Cleaner decode, no flags register.

**RISC-V RV64 (RISC, fixed 32-bit or compressed 16-bit):**

```asm
# t0 = i, t1 = a, t2 = b, fa0 = sum
loop:
  bge t0, t3, done       # t3 = 1024
  flw fa1, 0(t1)
  flw fa2, 0(t2)
  fmadd.s fa0, fa1, fa2, fa0
  addi t1, t1, 4
  addi t2, t2, 4
  addi t0, t0, 1
  jal x0, loop           # or compressed c.j
```

7 instructions/iter, but with C extension many fit in 16 bits → ~half
the fetch bandwidth of ARM. No flags register, no complex addressing.

## 8. Encoding Density: The CISC/RISC Trade-off Quantified

For the same kernel, dynamic instruction bytes fetched per iteration:

| ISA | Instructions | Avg bytes | Total bytes |
|---|---|---|---|
| x86-64 (scalar) | 7 | ~4.5 | ~31 |
| x86-64 (AVX2) | ~2 | ~5 | ~10 |
| ARM A64 | 6 | 4 | 24 |
| RISC-V (no C) | 7 | 4 | 28 |
| RISC-V (with C) | 7 | ~2.5 | ~17 |

At a fixed fetch bandwidth (e.g., 32 B/cycle), x86-64 scalar can sustain
~1 iter/cycle; RISC-V with C can sustain ~1.9 iter/cycle — the density
advantage partially compensates for RISC's more instructions.

## 9. Privilege and Exception Models Compared

| Feature | x86-64 | ARM A64 | RISC-V |
|---|---|---|---|
| Privilege levels | Ring 0-3 | EL0-EL3 | M/S/U (+hypervisor) |
| System call | `syscall` | `svc #0` | `ecall` |
| Interrupts | IDT vectors | GIC | CLINT/PLIC + PLIC |
| Virtualization | VMX/SVM | EL2 + VHE | H extension |
| Speculation control | IBRS/STIBP | CSV2/SSBS | Sscofpmf, Zicfilp |

All three converge on similar models — the differences are in
naming and which features are mandatory vs. optional extensions.

## 10. Real-World Deployment (Families, Not Benchmarks)

- **x86-64:** Intel Xeon/Core, AMD EPYC/Ryzen — desktop, server, cloud.
  Dominant in datacenter ~80%+ share (Top500, illustrative).
- **ARM A64:** Apple M-series (desktop/laptop), AWS Graviton (server),
  Qualcomm Snapdragon X (PC), NVIDIA Grace (HPC) — fastest-growing
  segment.
- **RISC-V:** SiFive (embedded/server), T-Head (China server/edge),
  Espressif (IoT), Bouffalo Lab (BLE) — niche but expanding; no
  dominant vendor yet.
- **Others:** IBM POWER (enterprise), Oracle SPARC (legacy), MIPS
  (embedded/licensed), LoongArch (China).

## 11. Exercises

1. Write the dot-product kernel in all three ISAs. Count static and
   dynamic instructions. Which has the smallest code footprint?
2. An x86 `imul r64, r64, imm8` does multiply+add in one uop. What's
   the RISC-V equivalent instruction count? How does this affect loop
   overhead?
3. Compare exception entry: x86 `int3` vs. ARM `brk #0` vs. RISC-V
   `ebreak`. What state must each save, and what's the typical latency?
4. A compiler targets all three ISAs. What ISA features make
   auto-vectorization easiest? Hardest? (Hint: flags, addressing
   modes, predicate/mask support.)

## 12. Microarchitectural Philosophies Across ISAs

The ISA is the contract; the microarchitecture is the implementation.
Different ISAs imply different microarchitectural priorities:

**x86-64 (CISC → RISC uops):**
- Priority: decode bandwidth — the frontend must sustain wide fetch
  despite variable-length instructions.
- Consequence: multi-level decode, uop cache, macro-fusion — the
  frontend is ~30–40% of core area.
- Register file: 16 architectural GPRs → renamed to ~350 physical —
  small architectural set forces heavy renaming.

**ARM A64 (RISC, fixed 32-bit):**
- Priority: decode simplicity + scalable vector (SVE) — clean frontend,
  flexible SIMD.
- Consequence: single-level decode, simpler rename, but 31 GPRs reduce
  rename pressure vs. x86's 16.
- big.LITTLE ecosystem: same ISA across vastly different uarchs.

**RISC-V (RISC, modular extensions):**
- Priority: minimal base + composable extensions — tiny cores for
  embedded, wide cores for server, all from one ISA spec.
- Consequence: simplest decode, but fragmented extension ecosystem
  (V, A, F, D, C, B, etc.) complicates software portability.
- Custom extensions: vendors can add proprietary instructions —
  flexibility vs. compatibility trade-off.

## 13. The Memory Model Spectrum

| ISA | Model | Strength | Example reordering allowed |
|---|---|---|---|
| x86-64 | TSO | Strong | Store→load reorder only |
| ARM A64 | Weak (multi-copy atomic) | Weak | Load→load, store→store, store→load |
| RISC-V | RVWMO | Weakest | Most reorderings + non-multi-copy-atomic |
| MIPS | Weak | Weak | Similar to ARM |

**Practical impact:**
- x86 code needs few fences — simpler, faster for legacy code.
- ARM/RISC-V need explicit `dmb`/`fence` for synchronization — more
  portable primitives but more chances for bugs.
- Weak models allow more hardware reordering → potentially higher
  performance, but require careful software.

## 14. Real-World ISA Deployment (2024–2026 Snapshot)

**Market share (approximate, illustrative):**

| Segment | Dominant ISA | Examples |
|---|---|---|
| Desktop/laptop | x86-64 | Intel Core, AMD Ryzen |
| Server/datacenter | x86-64 (~80%), ARM (~15%), RISC-V (~5%) | Xeon, EPYC, Graviton, Ampere |
| Mobile | ARM (~99%) | Snapdragon, Apple A/M, Tensor |
| HPC | x86-64, ARM, RISC-V | Xeon, EPYC, Grace, SVE cores |
| Embedded/IoT | ARM, RISC-V, Xtensa | Cortex-M, ESP32, SiFive |
| GPU | Proprietary (NVIDIA, AMD, Intel) | CUDA, ROCm, oneAPI |

**Emerging:**
- **RISC-V server:** SiFive P550/P650, T-Head Xuantie — targeting cloud.
- **ARM PC:** Snapdragon X Elite, Apple M-series — challenging x86.
- **Custom ISAs:** Apple's AMX, NVIDIA's NVFP4, Qualcomm's Hexagon —
  domain-specific extensions within broader ISAs.

## 15. Exercises (continued)

5. Compare decode complexity: x86 `mov rax, [rbx+rcx*4+0x20]` vs.
   ARM `ldr x0, [x1, x2, lsl #2]` vs. RISC-V `ld x5, 32(x6)`. Which
   is simplest? Why does x86 need ModRM+SIB+disp?
6. A RISC-V core adds a custom vector extension. What are the
   compatibility implications for software? How does this differ
   from ARM adding SVE2?
7. x86 TSO allows store→load reordering. Write code that relies on
   this for performance. Would the same code be correct on ARM
   without a fence?
8. Estimate the market impact if RISC-V reaches 20% server share by
   2030: what software ecosystem changes would be needed?

## 16. Detailed Comparison: x86-64 vs. AArch64 vs. RV64

A concrete side-by-side on the same C function:

```c
int sum(int *a, int n) {
  int s = 0;
  for (int i = 0; i < n; i++) s += a[i];
  return s;
}
```

**x86-64 (System V ABI):**

```asm
sum:
  xor eax, eax        ; s = 0
  test esi, esi       ; n == 0?
  jle .done
.loop:
  add eax, [rdi]      ; s += *a  (memory operand!)
  add rdi, 4          ; a++
  dec esi             ; n--
  jnz .loop
.done:
  ret
```

4 instructions/iter, variable length (~12 bytes), memory operand avoids
a load uop but creates a load-use dependency each iteration — the
critical path is load→add→(next iter load address depends on rdi).

**AArch64:**

```asm
sum:
  mov w0, #0
  cbz w1, .done
.loop:
  ldr w2, [x0], #4    ; post-indexed load
  add w0, w0, w2
  subs w1, w1, #1
  b.ne .loop
.done:
  ret
```

5 instructions/iter, all 4 bytes (20 bytes), but the load's result is
needed by `add` — still a load-use hazard, mitigated by scoreboard/
forwarding and dual-issue.

**RV64 (with C extension):**

```asm
sum:
  li a0, 0
  beqz a1, .done
.loop:
  lw a2, 0(a0)
  add a0, a0, a2      ; wait — need separate index
  addi a0, a0, 4
  addi a1, a1, -1
  bnez a1, .loop
```

With compressed instructions, ~half the instructions are 16-bit →
~10 bytes/iter fetch — best density, but more instructions to decode.

**Key insight:** the "best" ISA depends on the bottleneck — x86 wins on
instruction count (memory operands), RISC-V wins on fetch density,
AArch64 balances both with clean encoding and post-indexed addressing.

## 17. Privilege and Security Models

| Feature | x86-64 | AArch64 | RV64 |
|---|---|---|---|
| User/kernel split | Ring 0/3 (+ring1/2) | EL0/EL1 (+EL2/EL3) | U/S/M (+H) |
| Syscall gate | `syscall`/`sysenter` | `svc #0` | `ecall` |
| Page tables | 4-level | 4-level (52-bit VA) | Sv39/Sv48/Sv57 |
| Speculation control | IBRS, STIBP, SSBD | SSBS, CSV2, DIT | Sscofpmf, Zicfilp |
| Pointer auth | CET (shadow stack) | PAC (pointer auth) | Zicfiss (shadow stack) |

All three converge on similar security primitives — the differences are
in naming, mandatory vs. optional features, and ecosystem maturity.

## 18. Exercises (continued)

13. Hand-optimize the `sum` loop for each ISA. Which achieves lowest
    cycles/element on a 3-wide in-order core? On a 6-wide OOO core?
14. Compare the memory-operand approach (x86 `add eax,[rdi]`) vs.
    explicit load+add (RISC): which creates fewer uops? Which creates
    fewer stalls?
15. A JIT compiler targets x86-64 and RV64. What ISA features make
    deoptimization easier on one vs. the other?
16. Research: pick a real CPU (e.g., Apple M2, AMD Zen4, SiFive X280).
    Identify which ISA extensions it implements and how they affect
    performance for your chosen workload.

## 19. Microarchitectural Philosophies Across ISAs

The ISA is the contract; the microarchitecture is the implementation.
Different ISAs imply different microarchitectural priorities:

**x86-64 (CISC → RISC uops):**
- Priority: decode bandwidth — the frontend must sustain wide fetch
  despite variable-length instructions.
- Consequence: multi-level decode, uop cache, macro-fusion — the
  frontend is ~30–40% of core area.
- Register file: 16 architectural GPRs → renamed to ~350 physical —
  small architectural set forces heavy renaming.

**ARM A64 (RISC, fixed 32-bit):**
- Priority: decode simplicity + scalable vector (SVE) — clean frontend,
  flexible SIMD.
- Consequence: single-level decode, simpler rename, but 31 GPRs reduce
  rename pressure vs. x86's 16.
- big.LITTLE ecosystem: same ISA across vastly different uarchs.

**RISC-V (RISC, modular extensions):**
- Priority: minimal base + composable extensions — tiny cores for
  embedded, wide cores for server, all from one ISA spec.
- Consequence: simplest decode, but fragmented extension ecosystem
  (V, A, F, D, C, B, etc.) complicates software portability.
- Custom extensions: vendors can add proprietary instructions —
  flexibility vs. compatibility trade-off.

## 20. The Memory Model Spectrum

| ISA | Model | Strength | Example reordering allowed |
|---|---|---|---|
| x86-64 | TSO | Strong | Store→load reorder only |
| ARM A64 | Weak (multi-copy atomic) | Weak | Load→load, store→store, store→load |
| RISC-V | RVWMO | Weakest | Most reorderings + non-multi-copy-atomic |
| MIPS | Weak | Weak | Similar to ARM |

**Practical impact:**
- x86 code needs few fences — simpler, faster for legacy code.
- ARM/RISC-V need explicit `dmb`/`fence` for synchronization — more
  portable primitives but more chances for bugs.
- Weak models allow more hardware reordering → potentially higher
  performance, but require careful software.

## 21. Exercises (continued)

17. Compare decode complexity: x86 `mov rax, [rbx+rcx*4+0x20]` vs.
    ARM `ldr x0, [x1, x2, lsl #2]` vs. RISC-V `ld x5, 32(x6)`. Which
    is simplest? Why does x86 need ModRM+SIB+disp?
18. A RISC-V core adds a custom vector extension. What are the
    compatibility implications for software? How does this differ
    from ARM adding SVE2?
19. x86 TSO allows store→load reordering. Write code that relies on
    this for performance. Would the same code be correct on ARM
    without a fence?
20. Estimate the market impact if RISC-V reaches 20% server share by
    2030: what software ecosystem changes would be needed?

## 19. Microarchitectural Philosophies Across ISAs

The ISA is the contract; the microarchitecture is the implementation.
Different ISAs imply different microarchitectural priorities:

**x86-64 (CISC → RISC uops):**
- Priority: decode bandwidth — the frontend must sustain wide fetch
  despite variable-length instructions.
- Consequence: multi-level decode, uop cache, macro-fusion — the
  frontend is ~30–40% of core area.
- Register file: 16 architectural GPRs → renamed to ~350 physical —
  small architectural set forces heavy renaming.

**ARM A64 (RISC, fixed 32-bit):**
- Priority: decode simplicity + scalable vector (SVE) — clean frontend,
  flexible SIMD.
- Consequence: single-level decode, simpler rename, but 31 GPRs reduce
  rename pressure vs. x86's 16.
- big.LITTLE ecosystem: same ISA across vastly different uarchs.

**RISC-V (RISC, modular extensions):**
- Priority: minimal base + composable extensions — tiny cores for
  embedded, wide cores for server, all from one ISA spec.
- Consequence: simplest decode, but fragmented extension ecosystem
  (V, A, F, D, C, B, etc.) complicates software portability.
- Custom extensions: vendors can add proprietary instructions —
  flexibility vs. compatibility trade-off.

## 20. The Memory Model Spectrum

| ISA | Model | Strength | Example reordering allowed |
|---|---|---|---|
| x86-64 | TSO | Strong | Store→load reorder only |
| ARM A64 | Weak (multi-copy atomic) | Weak | Load→load, store→store, store→load |
| RISC-V | RVWMO | Weakest | Most reorderings + non-multi-copy-atomic |
| MIPS | Weak | Weak | Similar to ARM |

**Practical impact:**
- x86 code needs few fences — simpler, faster for legacy code.
- ARM/RISC-V need explicit `dmb`/`fence` for synchronization — more
  portable primitives but more chances for bugs.
- Weak models allow more hardware reordering → potentially higher
  performance, but require careful software.

## 21. Exercises (continued)

17. Compare decode complexity: x86 `mov rax, [rbx+rcx*4+0x20]` vs.
    ARM `ldr x0, [x1, x2, lsl #2]` vs. RISC-V `ld x5, 32(x6)`. Which
    is simplest? Why does x86 need ModRM+SIB+disp?
18. A RISC-V core adds a custom vector extension. What are the
    compatibility implications for software? How does this differ
    from ARM adding SVE2?
19. x86 TSO allows store→load reordering. Write code that relies on
    this for performance. Would the same code be correct on ARM
    without a fence?
20. Estimate the market impact if RISC-V reaches 20% server share by
    2030: what software ecosystem changes would be needed?

## 22. Real-World ISA Deployment (2024–2026 Snapshot)

**Market share (approximate, illustrative):**

| Segment | Dominant ISA | Examples |
|---|---|---|
| Desktop/laptop | x86-64 | Intel Core, AMD Ryzen |
| Server/datacenter | x86-64 (~80%), ARM (~15%), RISC-V (~5%) | Xeon, EPYC, Graviton, Ampere |
| Mobile | ARM (~99%) | Snapdragon, Apple A/M, Tensor |
| HPC | x86-64, ARM, RISC-V | Xeon, EPYC, Grace, SVE cores |
| Embedded/IoT | ARM, RISC-V, Xtensa | Cortex-M, ESP32, SiFive |
| GPU | Proprietary (NVIDIA, AMD, Intel) | CUDA, ROCm, oneAPI |

**Emerging:**
- **RISC-V server:** SiFive P550/P650, T-Head Xuantie — targeting cloud.
- **ARM PC:** Snapdragon X Elite, Apple M-series — challenging x86.
- **Custom ISAs:** Apple's AMX, NVIDIA's NVFP4, Qualcomm's Hexagon —
  domain-specific extensions within broader ISAs.

## 23. Exercises (continued)

21. Write the dot-product kernel in all three ISAs. Count static and
    dynamic instructions. Which has the smallest code footprint?
22. An x86 `imul r64, r64, imm8` does multiply+add in one uop. What's
    the RISC-V equivalent instruction count? How does this affect loop
    overhead?
23. Compare exception entry: x86 `int3` vs. ARM `brk #0` vs. RISC-V
    `ebreak`. What state must each save, and what's the typical latency?
24. A compiler targets all three ISAs. What ISA features make
    auto-vectorization easiest? Hardest? (Hint: flags, addressing
    modes, predicate/mask support.)

## 6. Summary

- x86-64: CISC encoding, OOO microarchitecture, desktop/server dominant,
  strong memory model.
- Armv8/9: RISC, power-efficient, mobile/embedded dominant, growing
  server, weak memory model.
- RISC-V: open RISC, modular extensions, embedded/research growing,
  high-performance emerging.
- All three support OOO superscalar implementations; ISA encoding and
  memory model differ.
- Spec vs. implementation distinction is critical for portability.
