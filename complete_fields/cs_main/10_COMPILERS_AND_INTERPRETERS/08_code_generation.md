---
id: comp-code-generation
title: "Code Generation: Instruction Selection, Register Allocation, and Target-Specific Codegen"
domain: compilers_and_interpreters
subdomain: back_end
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Treatise on code generation: instruction selection (pattern matching, tree covering, dynamic programming), register allocation (graph coloring, linear scan), instruction scheduling, and the generation of target-specific machine code or bytecode. Surveys LLVM, GCC, and JVM codegen."
keywords: [code-generation, instruction-selection, register-allocation, instruction-scheduling, llvm, gcc, jvm]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Aho, Lam, Sethi, Ullman — Compilers: Principles, Techniques, and Tools (Ch. 8-9)"
  - "LLVM Code Generation documentation"
  - "Appel — Modern Compiler Implementation"
evidence_class: mathematically_proven
related: [comp-intermediate-representations, comp-optimization-passes, comp-linking-loading]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/08_code_generation.md
document_type: document
last_reviewed: 2026-11-25
---

# Code Generation: Instruction Selection, Register Allocation, and Target-Specific Codegen

## 1. The back end's job

The **back end** translates optimized IR into target-specific code (machine code, assembly, or bytecode). It must:

- **Select instructions**: map IR operations to target instructions.
- **Allocate registers**: assign IR variables to physical registers or memory.
- **Schedule instructions**: reorder for performance.
- **Generate code**: emit final machine code or assembly.

## 2. Instruction selection

**Instruction selection** maps IR operations to target instructions. Approaches:

### Pattern matching

Match IR patterns to instruction patterns. Example: `a + b` might match `add` instruction or `lea` (load effective address).

### Tree covering

Cover the expression tree with instruction patterns, minimizing cost. Dynamic programming finds optimal cover.

### Graph-based selection

Use DAG (directed acyclic graph) representation and select instructions via graph partitioning.

### Practical implementations

- **LLVM**: uses **SelectionDAG** (graph-based) and **GlobalISel** (newer, faster).
- **GCC**: uses **RTL** (Register Transfer Language) with pattern matching.
- **JVM**: bytecode generation directly from AST, no instruction selection needed.

## 3. Register allocation

**Register allocation** assigns IR variables to physical registers or memory. Constraints:

- **Limited registers**: x86 has 16 general-purpose registers.
- **Calling conventions**: some registers reserved for arguments/return values.
- **Spilling**: when registers run out, store to memory (stack).

### Graph coloring

**Graph coloring** models register allocation as graph coloring:

- **Interference graph**: nodes = variables, edges = variables that can't share register (live simultaneously).
- **Color**: assign registers (colors) to nodes such that adjacent nodes have different colors.
- **Spilling**: if graph needs more colors than registers, spill some variables to memory.

**Chaitin's algorithm** (1982) is the classic graph coloring algorithm.

### Linear scan

**Linear scan** is faster but less precise:

- Sort variables by live range start.
- Assign registers greedily, spilling when needed.
- Used in JIT compilers (HotSpot, V8) for fast compilation.

## 4. Instruction scheduling

**Instruction scheduling** reorders instructions to improve performance by:

- **Exploiting ILP**: execute independent instructions in parallel.
- **Hiding latency**: overlap memory accesses with computation.
- **Avoiding hazards**: prevent pipeline stalls.

Scheduling is target-specific: different architectures have different pipelines and latencies.

## 5. Target-specific codegen

### x86/x86-64

- **Complex instruction set**: many addressing modes, variable-length instructions.
- **Register constraints**: some instructions require specific registers (e.g., `div` uses `eax`/`edx`).
- **Calling conventions**: System V AMD64 ABI, Windows x64 ABI.

### ARM/AArch64

- **RISC architecture**: fixed-length instructions, simpler encoding.
- **Load/store architecture**: only load/store access memory.
- **Calling conventions**: AAPCS64.

### RISC-V

- **Open ISA**: modular, extensible.
- **Simple encoding**: 32-bit instructions, regular format.
- **Calling conventions**: RISC-V psABI.

### JVM bytecode

- **Stack-based**: no registers, operands on stack.
- **Portable**: same bytecode runs on any JVM.
- **Verified**: bytecode verifier ensures safety.

## 6. Practical implementations

### LLVM

LLVM's codegen pipeline:

1. **SelectionDAG**: IR → DAG → instruction selection.
2. **Machine IR**: target-specific representation.
3. **Register allocation**: greedy or graph coloring.
4. **Instruction scheduling**: list scheduling or modulo scheduling.
5. **Assembly emission**: emit assembly or machine code.

### GCC

GCC's codegen:

1. **GIMPLE → RTL**: high-level IR → low-level IR.
2. **RTL optimization**: instruction selection, scheduling.
3. **Register allocation**: graph coloring or linear scan.
4. **Final code**: assembly or machine code.

### HotSpot (Java)

HotSpot's JIT codegen:

1. **Bytecode → intermediate representation**: C2 or Graal IR.
2. **Optimization**: inlining, escape analysis, etc.
3. **Instruction selection**: x86, ARM, etc.
4. **Register allocation**: linear scan or graph coloring.
5. **Machine code**: emit native code.

## 7a. Instruction selection algorithms in depth

### Tree covering with dynamic programming

The classic approach (Aho-Johnson) covers the expression DAG with instruction patterns:

1. Label each node with possible instruction patterns and costs.
2. For each node, choose the pattern minimizing total cost.
3. Emit instructions bottom-up.

**Example**: `a * b + c` might match `lea` (load effective address) for `a*b+c` on x86, saving an instruction.

### Graph-based selection (LLVM SelectionDAG)

LLVM's SelectionDAG represents the IR as a DAG, then:

1. **Legalization**: transform IR to target-legal operations.
2. **Selection**: match DAG nodes to target instructions.
3. **Scheduling**: order instructions for performance.
4. **Register allocation**: assign physical registers.

### GlobalISel (LLVM's newer approach)

GlobalISel operates on the whole function rather than basic blocks:

- **IRTranslator**: LLVM IR → generic MIR.
- **Legalizer**: transform MIR to target-legal operations.
- **RegBankSelect**: assign virtual registers to register classes.
- **InstructionSelect**: select target instructions.
- **RegAlloc**: allocate physical registers.

Faster than SelectionDAG, better for JIT and large functions.

## 7b. Register allocation algorithms in depth

### Graph coloring details

**Interference graph**: nodes = variables, edges = variables live simultaneously.

**Chaitin's algorithm**:

1. Build interference graph.
2. Simplify: remove nodes with degree < K (K = number of registers).
3. Spill: if no simplifiable node, spill a variable.
4. Select: assign colors (registers) in reverse order.

**Optimizations**:

- **Coalescing**: merge variables that don't interfere (move elimination).
- **Live range splitting**: split long live ranges to reduce pressure.
- **Rematerialization**: recompute values instead of spilling (e.g., constants).

### Linear scan details

**Linear scan** is faster but less precise:

1. Sort variables by live range start.
2. Assign registers greedily, spilling when needed.
3. Handle fixed intervals (call-clobbered registers).

Used in JIT compilers (HotSpot, V8) for fast compilation.

## 7c. Instruction scheduling algorithms

### List scheduling

- **Ready list**: instructions whose dependencies are satisfied.
- **Priority**: critical path length, resource constraints.
- **Greedy**: pick highest-priority ready instruction.

### Modulo scheduling

For software pipelining:

- **Initiation interval**: time between loop iterations.
- **Schedule**: overlap iterations to hide latency.
- **Used in**: DSP, video codecs, scientific computing.

### Superblock scheduling

- **Trace scheduling**: schedule along likely execution paths.
- **Profile-guided**: use branch frequencies.
- **Used in**: JIT compilers, VLIW architectures.

## 7d. Code generation pipeline

Modern codegen pipelines:

1. **IR → SelectionDAG/MIR**: lower IR to target-agnostic representation.
2. **Legalization**: transform to target-legal operations.
3. **Instruction selection**: select target instructions.
4. **Scheduling**: order instructions.
5. **Register allocation**: assign physical registers.
6. **Post-regalloc optimization**: peephole, scheduling.
7. **Assembly emission**: emit assembly or machine code.

## 9. Instruction selection: a worked tree-covering example

Consider generating code for `x = (a + b) * (c - d)` on a simple RISC target with instructions:

```
add  rd, rs, rt      cost 1
sub  rd, rs, rt      cost 1
mul  rd, rs, rt      cost 1
li   rd, imm         cost 1
```

The Aho–Johnson bottom-up covering algorithm:

1. **Label each node** with all instruction patterns that match its subtree, recording cost. For the root `mul`: pattern `mul rd, rs, rt` requires both operands in registers — cost 1 plus operand costs.
2. **Compute erasure costs bottom-up**: for each node, choose the pattern minimizing `pattern_cost + Σ child_costs`.
3. **Emit top-down**: emit the chosen instruction, then recursively emit operand-producing instructions.

For our expression with a 3-register machine and a,b,c,d already in registers:

- `a+b` → `add t1, a, b` (cost 1)
- `c-d` → `sub t2, c, d` (cost 1)
- `(a+b)*(c-d)` → `mul x, t1, t2` (cost 1)

Total: 3 instructions — optimal. On x86, a fancier matcher might find `lea` or `imul`+`lea` combos that fold address arithmetic; the matcher must weigh pattern cost against operand-movement costs (loads/stores of spilled temporaries count).

**Key subtlety**: instruction selection interacts with register allocation. A pattern that needs 3 register operands may force spills if only 2 registers are free — sophisticated selectors (LLVM's SelectionDAG) model register pressure during selection, not after.

## 10. Register allocation: a complete small example

Take a function with 4 variables and 3 registers. Live intervals (in instruction numbers):

```
v1: [1, 8]    v2: [2, 5]    v3: [4, 10]   v4: [6, 9]
```

Interference edges: v1–v2, v1–v3, v1–v4, v2–v3 (overlap [4,5]), v3–v4 (overlap [6,9]), v2–v4? [2,5] vs [6,9] — no overlap. So edges: 12, 13, 14, 23, 34.

Graph coloring with K=3: v1→R1, v2→R2, v3→R3, then v4 interferes with v1(R1), v3(R3) but not v2(R2) → v4→R2. No spills needed — 3 colors suffice because the graph is 3-colorable even though v1 interferes with everything.

If we add v5 live [3,7] interfering with v1,v2,v3,v4, it needs a 4th color → spill. **Spill choice heuristics**: spill the variable with the lowest use-density (uses per live-range length), or rematerialize constants instead of spilling them (a constant can be reloaded cheaply — `li` is often cheaper than a memory load round-trip).

**Caller-saved vs. callee-saved**: the ABI partitions registers. Caller-saved registers are free inside a function but must be saved around calls — so values live across calls prefer callee-saved registers, creating "fixed intervals" that constrain allocation. x86-64 System V: rax, rcx, rdx, rsi, rdi, r8–r11 caller-saved; rbx, rbp, r12–r15 callee-saved.

## 11. Calling conventions and ABI

The **Application Binary Interface (ABI)** is a contract between separately compiled code:

- **Argument passing**: first N integer args in registers (System V AMD64: rdi, rsi, rdx, rcx, r8, r9), rest on stack; SSE args in xmm0–7.
- **Return values**: rax (and rdx for 128-bit), xmm0 for floats; large structs returned via hidden pointer.
- **Stack alignment**: 16-byte at call sites.
- **Callee-saved registers**: preserved across calls — callee must save/restore what it uses.
- **Red zone** (System V): 128 bytes below rsp usable by leaf functions without adjustment.

The compiler's codegen must respect these conventions exactly — violations produce subtle corruption that's nearly impossible to debug. LLVM encodes them in `CallingConv` attributes; TableGen descriptions map them to register classes.

## 12. Instruction scheduling: a latency example

Consider:

```
load  t1, [mem]     latency 4 cycles to use
load  t2, [mem]     latency 4
add   t3, t1, t2    needs t1,t2 ready
add   t4, t1, t1    needs t1
```

Naive order stalls ~4 cycles waiting for t1. Reordered:

```
load  t1, [mem]
load  t2, [mem]
add   t4, t1, t1    (still waits for t1, but t2 loads in parallel)
add   t3, t1, t2
```

Better: interleave unrelated work between load and use. **List scheduling** maintains a ready list of instructions whose operands are available; picks by priority (critical-path length). **Modulo scheduling** for loops computes an initiation interval ≥ max(resource, recurrence) constraints, enabling steady-state pipelining.

On modern out-of-order cores, static scheduling matters less for ILP (hardware reorders anyway) but still matters for: reducing register pressure, improving cache locality of the instruction stream itself, and helping the front-end decoders (dense, branch-predictable code decodes faster).

## 13. Assembly emission and object files

The final backend stage emits:

- **Assembly text** (`.s`): for debugging and inspection; assembled by a separate tool.
- **Object code** (`.o`): machine code plus metadata:
  - **Relocation entries**: "this call target isn't known yet — patch me at link time" (e.g., `call foo` → relocation against symbol `foo`).
  - **Symbol table**: defined and undefined symbols, their addresses/sizes.
  - **Debug sections**: DWARF line programs mapping addresses → source lines, variable locations.
  - **Exception frames**: `.eh_frame` describing how to unwind the stack — required for C++ exceptions and backtraces even in C.

LLVM can emit either; `llc` produces assembly, and the integrated assembler skips the text round-trip for speed.

## 14. Target description: how LLVM models an architecture

LLVM's back end is driven by **TableGen** descriptions (`.td` files) declaring:

- **Register classes**: `GPR64`, `XMM`, etc., with member registers.
- **Instruction definitions**: opcode, operand types, encoding bits, constraints.
- **Scheduling models**: pipeline latencies, issue ports — feeds the scheduler.
- **Calling conventions**: argument/return register sequences.
- **Selection patterns**: DAG patterns mapping IR ops to instructions.

TableGen generates C++ matcher tables, encoder/decoder tables, and register-info — the compiler writer describes the ISA declaratively and gets a working back end. Adding a new LLVM target is measured in weeks-to-months rather than years, which is why LLVM now supports dozens of targets including GPUs (NVPTX, AMDGPU) and FPGAs.

## 15. Peephole optimization and post-regalloc cleanup

After register allocation and scheduling, a final **peephole pass** cleans up local inefficiencies:

- **Redundant moves**: `mov rax, rbx; mov rbx, rax` → eliminate one.
- **Strength reduction leftovers**: `mul` by small constants that selection missed.
- **Branch chaining**: `jmp L1; L1: jmp L2` → `jmp L2`.
- **Dead flag computation**: `cmp` whose flags are overwritten before use.
- **Load-after-store forwarding**: `store [x]; load t, [x]` → `mov t, stored_val`.

Peephole optimization is deliberately *local* (a sliding window of ~3–10 instructions) — it's cheap, runs late when the instruction stream is final, and catches the long tail of inefficiencies that global passes can't see. LLVM's `X86FixupSetCC`, `AArch64ExpandPseudo`, and similar late passes are all peephole-style.

## 16. Debugging generated code

Code generation must preserve enough information for debuggers:

- **Line tables**: DWARF `.debug_line` maps machine-code addresses → (file, line, column); generated at emission time from IR debug metadata.
- **Variable locations**: DWARF location lists describe where each variable lives at each PC — register, stack slot, or "optimized out." SSA destruction makes this harder: a variable's value may live in different registers at different points.
- **Inlining info**: DWARF inlined-subroutine DIEs let debuggers show the inline stack — "you're in `foo` inlined into `bar` at line X."
- **Optimized-out values**: when a variable is completely eliminated, debuggers show `<optimized out>` — unavoidable but confusing; `-O0` or `-fno-omit-frame-pointer` helps.

The tension: optimizations that improve performance (register allocation, instruction scheduling) make debugging harder by moving, renaming, and eliminating values. `-O0 -g` is the debugging sweet spot; `-O2 -g` is for production debugging where you accept worse variable tracking for better code.

## 17. Vectorization and SIMD codegen

Modern back ends generate SIMD code for data-parallel loops:

- **Auto-vectorization**: the loop vectorizer (LLVM's LV, GCC's vect) detects loops with independent iterations and emits packed instructions (`addps`, `vaddps ymm`). Challenges: aliasing between arrays, reduction patterns (`sum += a[i]` needs horizontal-add epilogue), and alignment.
- **SLP vectorization** (straight-line code): pack isomorphic scalar operations in a basic block into SIMD — e.g., four independent `a[i]+b[i]` become one `vaddps`.
- **Masked/gather/scatter**: AVX-512 and SVE add mask registers and gather/scatter instructions for irregular access — the codegen must model predicate registers and fault suppression.
- **Register pressure**: vector registers are wider (256/512-bit) but fewer in number — spilling vector values is more expensive, so allocation must weigh vector vs. scalar register classes.

The payoff is large: well-vectorized loops run 4–16× faster. The cost is code complexity — vectorized kernels are harder to debug and often need manual intrinsics (`immintrin.h`, ARM NEON intrinsics) for the last 20% of performance that auto-vectorization can't reach.

## 18. Link-time and whole-program codegen

Some codegen happens *after* linking:

- **LTO (Link-Time Optimization)**: GCC/Clang `-flto` and LLVM's ThinLTO defer optimization to link time, enabling cross-module inlining and constant propagation that single-TU compilation can't see. ThinLTO parallelizes this by doing most optimization per-module and only the "thin" local optimizations at link time.
- **PGO + LTO**: combine profile data with whole-program visibility — the strongest practical optimization combo for production binaries.
- **Devirtualization at link time**: when the linker knows all implementations of a virtual method (no shared library can add more), it can devirtualize calls that single-TU compilation couldn't prove safe.

LTO's cost: link time increases dramatically (LLVM ThinLTO mitigates with parallelism and caching); debug info across modules becomes harder; and `-flto` objects aren't portable (they contain LLVM bitcode, not machine code). The boundary between "compile time" and "link time" is thus increasingly blurred in modern toolchains — LTO, PGO, and BOLT together form a post-compilation optimization stack that operates on the whole program rather than individual translation units. For very large codebases this shift has been transformative: cross-module inlining and devirtualization routinely yield 5–15% performance improvements that per-TU compilation simply cannot achieve, at the cost of longer link times and more complex build systems. The practical lesson for performance engineers: if a hot function is in a different translation unit, LTO (or manual `extern inline` / header-only refactoring) is often the only way to get it inlined.

## 19. Profile-guided codegen decisions

Beyond per-function codegen, back ends exploit program-wide information:

- **Hot/cold splitting**: profile data identifies rarely-executed blocks (error paths, cold branches); the codegen can move them to a separate section (`.text.unlikely`) so hot code stays dense in i-cache.
- **Function reordering**: placing frequently-called functions adjacently improves call-target prediction and i-cache locality — done at link time by `-Wl,--order-file` or BOLT.
- **Devirtualization with speculative guards**: when a virtual call's target is "usually" type A, emit a type check + direct call to A with a slow-path fallback — converts unpredictable indirect calls into predictable direct calls most of the time.
- **Branch alignment**: pad hot branch targets to 16/32-byte boundaries so they don't straddle cache lines — costs a few bytes of code for measurable frontend-decode gains.

These techniques blur the line between compiler and runtime: the best codegen decisions depend on data the compiler can't see at compile time, which is why PGO and JIT exist.

## 20. Exercises and further reading

1. Hand-apply tree covering to `x = a*b + c*d` on a target with `mul`/`add` only; then extend the matcher with a hypothetical `madd rd,rs,rt,ra` (multiply-add) and show the improved cover.
2. Build the interference graph for five variables with given live ranges on a 4-register machine; find a coloring or prove spilling is required.
3. Trace register allocation across a function call: which registers must be saved, and where do the save/restore instructions go?
4. Explain why a load's result isn't usable for several cycles and how scheduling hides it; describe what an out-of-order CPU does that a compiler's scheduler cannot.
5. Further reading: Appel, *Modern Compiler Implementation*; Aho et al. Ch. 8–9; the LLVM CodeGen docs and "Engineering a Compiler" Ch. 10–12; Intel/AMD optimization manuals for microarchitecture details; the System V AMD64 and AAPCS64 ABI documents.

## 21. Summary

Code generation is the back end's primary job, translating optimized IR to target code. Instruction selection, register allocation, and scheduling are the key challenges. Understanding these techniques is essential for compiler engineers and performance experts.
