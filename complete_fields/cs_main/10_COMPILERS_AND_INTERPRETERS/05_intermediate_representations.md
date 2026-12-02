---
id: comp-intermediate-representations
title: "Intermediate Representations: Design, Properties, and Optimization"
domain: compilers_and_interpreters
subdomain: middle_end
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Treatise on intermediate representations (IRs) in compilers: three-address code, SSA form, control flow graphs, sea of nodes, and the design trade-offs between simplicity, expressiveness, and optimization potential. Surveys LLVM IR, GCC GIMPLE/RTL, and JVM bytecode as IR examples."
keywords: [ir, intermediate-representation, ssa, three-address-code, cfg, llvm-ir, optimization]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Aho, Lam, Sethi, Ullman — Compilers: Principles, Techniques, and Tools (Ch. 6-8)"
  - "LLVM Language Reference"
  - "Muchnick — Advanced Compiler Design and Implementation"
evidence_class: mathematically_proven
related: [comp-optimization-passes, comp-code-generation, comp-compiler-architecture]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/05_intermediate_representations.md
document_type: document
last_reviewed: 2026-11-25
---

# Intermediate Representations: Design, Properties, and Optimization

## 1. The role of IRs

**Intermediate representations (IRs)** are the compiler's internal program representation between front end and back end. IRs enable:

- **Retargetability**: same IR → multiple targets.
- **Optimization**: IR-to-IR transformations.
- **Separation of concerns**: front end doesn't know about target; back end doesn't know about source.

## 2. IR design spectrum

### High-level IRs

Close to source: ASTs, typed trees. Easy to generate from front end, hard to optimize.

### Medium-level IRs

Three-address code, SSA, CFGs. Balance between expressiveness and optimization potential.

### Low-level IRs

Machine-specific: RTL, instruction selection. Easy to generate code, hard to optimize.

## 3. Three-address code

**Three-address code** represents operations as `x = y op z` — at most three addresses per instruction.

Example:

```
t1 = a + b
t2 = t1 * c
x = t2 - d
```

**Properties**:

- **Simple**: easy to generate and analyze.
- **Explicit temporaries**: makes data flow clear.
- **Machine-independent**: can target multiple architectures.

## 4. Static Single Assignment (SSA)

**SSA** is a property where each variable is assigned exactly once. This enables:

- **Simpler data flow analysis**: def-use chains are trivial.
- **Powerful optimizations**: constant propagation, dead code elimination, value numbering.
- **Better register allocation**: SSA simplifies live range analysis.

SSA introduces **phi nodes** at control flow joins:

```
if (cond) {
    x1 = a;
} else {
    x1 = b;
}
x2 = phi(x1, x1)  // merges x1 from both branches
```

**LLVM IR** and **GCC GIMPLE** are SSA-based.

## 5. Control flow graphs (CFG)

**CFG** represents control flow as a graph of **basic blocks** connected by edges. Each block has:

- **Single entry**: control enters at the beginning.
- **Single exit**: control exits at the end (via jump, branch, or return).
- **No internal branches**: all branching at block boundaries.

CFG enables:

- **Dataflow analysis**: reaching definitions, live variables, available expressions.
- **Optimization**: dead code elimination, loop optimizations.
- **Register allocation**: interference graph construction.

## 6. Sea of nodes

**Sea of nodes** represents computations as a DAG where nodes are operations and edges are data dependencies. This enables:

- **Global value numbering**: find redundant computations.
- **Instruction scheduling**: reorder operations for performance.
- **Speculative execution**: execute operations before knowing if needed.

Used in some JIT compilers (HotSpot, V8).

## 7. Practical IRs

### LLVM IR

LLVM's IR is a **typed, SSA-based** representation:

- **Types**: `i32`, `i64`, `float`, `double`, `ptr`, vectors.
- **Instructions**: `add`, `sub`, `mul`, `load`, `store`, `call`, `br`, `ret`.
- **Functions**: typed signatures, calling conventions.
- **Metadata**: debug info, aliasing info, optimization hints.

LLVM IR is **target-independent** but has target-specific extensions.

### GCC GIMPLE

GCC's **GIMPLE** is a **three-address code** IR:

- **Simple**: close to source, easy to generate.
- **SSA-based**: enables optimizations.
- **Lowered to RTL**: GIMPLE → RTL → machine code.

### JVM bytecode

JVM bytecode is a **stack-based** IR:

- **Stack machine**: operands pushed/popped from stack.
- **Typed**: bytecode includes type information.
- **Verified**: bytecode verifier ensures safety.
- **Portable**: runs on any JVM.

JVM bytecode is **higher-level** than LLVM IR but **lower-level** than Java source.

## 8. IR selection trade-offs

| IR Type | Optimization Potential | Generation Complexity | Target Independence |
|---|---|---|---|
| AST | Low | Low | High |
| Three-address | Medium | Medium | High |
| SSA | High | Medium | High |
| Sea of nodes | High | High | Medium |
| Machine code | Low | Low | Low |

## 10a. IR design trade-offs

| IR Type | Optimization Potential | Generation Complexity | Target Independence |
|---|---|---|---|
| AST | Low | Low | High |
| Three-address | Medium | Medium | High |
| SSA | High | Medium | High |
| Sea of nodes | High | High | Medium |
| Machine code | Low | Low | Low |

### SSA benefits

- **Simpler data flow analysis**: def-use chains are trivial.
- **Powerful optimizations**: constant propagation, dead code elimination, value numbering.
- **Better register allocation**: SSA simplifies live range analysis.

### SSA challenges

- **Phi nodes**: merge values at control flow joins, complicating optimization.
- **SSA destruction**: must convert back to non-SSA for some targets.
- **Critical edges**: edges from branching to merging blocks need splitting.

## 10b. IR selection for different languages

### C/C++

- **GCC**: GIMPLE (SSA) → RTL → machine code.
- **Clang**: AST → LLVM IR → machine code.

### Java

- **javac**: AST → bytecode (no intermediate IR).
- **JIT**: bytecode → C1/C2 IR → machine code.

### Rust

- **rustc**: AST → HIR → MIR → LLVM IR → machine code.

### Go

- **gc**: AST → SSA IR → machine code.

## 10c. IR evolution

IRs have evolved:

- **1960s-70s**: simple trees, no optimization.
- **1980s**: three-address code, basic optimizations.
- **1990s**: SSA form, dataflow analysis.
- **2000s**: sea of nodes, global optimization.
- **2010s**: LLVM IR, modular optimization.
- **2020s**: MLIR (multi-level IR), domain-specific IRs.

## 10d. MLIR: multi-level IR

**MLIR** (Multi-Level IR) allows multiple IR levels in one framework:

- **Dialects**: domain-specific IRs (affine, GPU, SPIR-V).
- **Progressive lowering**: high-level → low-level IR.
- **Reusable infrastructure**: passes, patterns, drivers.

Used in: XLA (TensorFlow), IREE, CIRCT (hardware), Triton (GPU kernels).

## 12. SSA construction: the Cytron algorithm in detail

Converting a CFG to SSA form is one of the most important middle-end algorithms. The **Cytron–Ferrante–Rosen–Wegman–Zadeck algorithm** (1991) runs in time nearly linear in CFG size and proceeds in phases:

1. **Compute dominators.** Node d *dominates* node n if every path from entry to n passes through d. The immediate dominator (idom) tree gives a compact representation: `idom(n)` is the closest strict dominator.
2. **Place φ-functions.** For each variable v, find *iterated dominance frontiers*: places where definitions of v from different branches merge. A φ is needed at every node in DF⁺(defsites(v)).
3. **Rename variables.** Walk the dominator tree in preorder, maintaining a stack per variable: each definition pushes a new SSA name (`x₁`, `x₂`, ...), each use pops the current name, and φ operands are filled in by a second pass over the CFG edges.

**Example.** For

```
if (c) { x = 1; } else { x = 2; }
y = x + 1;
```

the join block gets `x₃ = φ(x₁, x₂)` and `y`'s use reads `x₃`. The dominance frontier of the two assignment blocks includes the join block, which is exactly where the φ lands.

**Pruned SSA** (Cytron's refinement) only places φs where the variable is *live*, avoiding dead φs that would clutter later passes.

**Critical edges**: an edge from a block with multiple successors to a block with multiple predecessors must be split (by inserting an empty block) before placing φs, so each φ operand maps to exactly one predecessor.

## 13. Semantics of φ-functions

A φ-function is unusual: it has multiple syntactic operands but conceptually executes as a **copy on the incoming edge**. Formally, `x₃ = φ(x₁, x₂)` at join J means: control arriving from predecessor P₁ sees x₃ := x₁; from P₂ sees x₃ := x₂. This edge-based semantics is why SSA destruction (converting back to mutable variables for targets that want it) inserts copies on edges rather than at the φ site.

Two consequences:

- **φs are not real computations** — they never appear in final machine code; they exist only to make data flow explicit during optimization.
- **φ operands must dominate their edges** — an operand defined in a block that doesn't dominate the corresponding predecessor edge is malformed SSA; LLVM's verifier checks this (`PHI node entries must dominate uses`).

## 14. From non-SSA back to machine form: SSA destruction

Not all back ends want SSA. Converting out (called **SSA destruction** or **out-of-SSA**) requires solving the *parallel copy* problem on each edge: given φs at a join, insert copies `x_out := x_in` on each incoming edge such that simultaneous assignments don't clobber each other. The standard algorithm (Sreedhar et al.) uses swap sequences via a fresh temporary when cycles occur:

```
a := b; b := a   -- cycle, needs temp: t := a; a := b; b := t
```

LLVM performs out-of-SSA during register allocation (live intervals are built on the SSA web), while simpler back ends run an explicit destruction pass. The choice reflects a trade-off: keep SSA through instruction selection (simplifies optimization, complicates regalloc) or destroy it early (simpler regalloc, loses optimization opportunities).

## 15. Sea of nodes in detail

The **sea of nodes** IR (Cliff Click, used in HotSpot's C2 and historically in Go) represents the program as a *value graph*: nodes are pure computations, edges are data dependencies, and there's no explicit program order for pure nodes — scheduling decides when they execute.

Key properties:

- **Global value numbering** is trivial: hash-consing means identical computations share one node automatically.
- **Scheduling freedom**: the scheduler picks the best order subject to dependencies — ideal for wide-issue superscalar targets.
- **Speculation**: nodes can be scheduled speculatively if their inputs are available, with deoptimization guards for safety.
- **Memory is separate**: loads/stores are not pure; they're handled via memory edges / alias analysis rather than value edges.

The trade-off: sea-of-nodes is powerful but hard to inspect and debug; SSA's explicit control flow is easier to reason about and serialize. Modern JITs blend both — e.g., HotSpot C2 uses sea-of-nodes scheduling atop an SSA-like sea, and Graal uses sea-of-nodes for partial evaluation.

## 16. IR verification and invariants

Production IRs come with **verifiers** — passes that check structural invariants after every transformation:

- **SSA validity**: each value defined once; φ operands dominate edges; uses dominated by defs.
- **Type correctness**: operands match instruction signatures; pointers vs. integers distinguished.
- **CFG sanity**: every block reachable from entry; terminators end blocks; no orphan blocks.
- **Memory/model consistency**: in LLVM's new pass manager, analyses declare what they preserve so transforms know what to invalidate.

LLVM runs `verify` after each pass in debug builds (`-verify-each`), turning subtle miscompiles into immediate assertion failures. This is a key lesson: **IR invariants are a contract between passes**, and verifiers are the enforcement mechanism.

## 17. Choosing and evolving an IR — a decision framework

When designing or evaluating an IR, ask:

1. **What must it express?** Can it represent all source constructs (exceptions, coroutines, vectors, atomics)? Missing constructs force ugly lowering or ad-hoc extensions.
2. **What must it optimize?** If the IR can't express the optimization (e.g., no alias info → no load/store motion), the pass can't run.
3. **What's the target distance?** High-level IR optimizes well but generates poor code without lowering; low-level IR does the reverse.
4. **What's the cost model?** Parsing/serializing IR is itself work — rustc's incremental compilation had to make MIR cheap to hash and compare.

The trend in industry: **multi-level IRs** (MLIR, Sea-of-Nodes + SSA hybrids, LLVM's progression from SelectionDAG to GlobalISel to VPlan for vectorization) that let different optimization phases operate at the abstraction level where they're most effective.

## 18. Typed vs. untyped IRs

A major IR design axis is whether types are part of the representation:

- **Untyped IRs** (JVM bytecode, early LLVM): operations don't carry type info; the verifier or runtime checks types separately. JVM bytecode has a type system enforced by the verifier, but instructions like `iadd` encode types in the opcode itself — a middle ground.
- **Typed IRs** (LLVM IR, MLIR): every value has an explicit type (`i32`, `ptr`, `[4 x float]`); instructions are typed accordingly. Enables type-based optimizations (e.g., `ptr` vs integer distinction for alias analysis) and catches IR bugs at verification time.
- **Dependently typed IRs** (research, e.g., some proof-producing compilers): types can depend on values — needed for verified compilation where the IR must encode the program's logic precisely enough for a theorem prover.

The trade-off: typed IRs catch more bugs and enable more optimizations but are harder to generate (the front end must fully type the program first) and harder to extend (adding a type touches every pass). Untyped IRs are more permissive — you can represent ill-typed intermediate states — which some argue aids optimization flexibility.

## 19. Stack IRs vs. register IRs vs. SSA

Three classic IR families for code generation:

| Property | Stack IR (JVM, WASM, .NET CIL) | Register IR (LLVM pre-SSA, some VLIW) | SSA IR (LLVM, GCC GIMPLE) |
|---|---|---|---|
| Operands | Implicit top-of-stack | Named virtual registers | SSA values (single def) |
| Code size | Compact (no operand encoding) | Explicit register operands | SSA names |
| Optimization | Harder (need stack simulation) | Moderate | Easiest (def-use explicit) |
| Verification | Stack depth/type tracking | Register liveness | SSA dominance checks |
| Example | `iadd` pops 2 pushes 1 | `add r1, r2, r3` | `%3 = add i32 %1, %2` |

Stack machines dominate portable bytecode (JVM, WASM, CPython bytecode) because compact encoding matters for network transmission and cache; register machines dominate JIT/AOT because explicit operands map directly to machine registers. SSA is orthogonal — it can be applied to either style — but in practice SSA dominates modern optimizing compilers.

## 20. IRs for parallelism and heterogeneity

Modern IRs increasingly model hardware explicitly:

- **SIMD/vector IRs**: LLVM's `<4 x i32>` vector types, MLIR's `vector` dialect, Triton's block-level IR for GPU tiles.
- **GPU IRs**: NVPTX (NVIDIA PTX), AMDGPU, SPIR-V for Vulkan — model threads, warps, shared memory explicitly.
- **Polyhedral IRs**: the `affine` dialect in MLIR represents loop nests as integer sets + affine maps, enabling dependence analysis and tiling before lowering.
- **Async IRs**: MLIR's `async` dialect, coroutine IRs in LLVM — model suspension/resumption explicitly for `await`/`async`.
- **Memory-model IRs**: MLIR's `memref` + `memref.alloc` + explicit `scf` (structured control flow) dialects separate memory semantics from computation, enabling alias analysis before lowering to pointers.

The trend: instead of one IR for everything, compilers use **IR pipelines** where each stage lowers one level of abstraction — MLIR's dialect system formalizes this, letting XLA, IREE, and Triton share infrastructure while keeping domain-specific representations.

A final design pressure worth noting is **serialization cost**: IRs that are cheap to parse and print enable distributed compilation and caching; rustc's incremental compilation had to make MIR serialization fast enough to not dominate build times, leading to compact binary encodings rather than text. The choice between human-readable text IR (LLVM IR `.ll` files) and binary IR (MLIR bytecode, rustc's crate metadata) reflects a real trade-off between debuggability and build performance.

## 21. Bytecode and VM IRs as a special case

Bytecode IRs deserve separate treatment because they blur the line between IR and target:

- **JVM bytecode**: stack-based, typed, verified — designed for safe dynamic loading. Verification (type safety, stack bounds) happens at class-load time; JIT compilers then optimize hot methods to native code.
- **WebAssembly**: stack-based but with explicit value types, structured control flow (`block`/`loop`/`if`), and a formal validation algorithm — designed for portable sandboxed execution in browsers and beyond.
- **CPython bytecode**: register-based-ish (uses a value stack but with specialized superinstructions), untyped, optimized for interpreter dispatch speed rather than verification.
- **.NET CIL**: stack-based, typed, verified — similar philosophy to JVM but with generics and `byref` types.

These IRs are "targets" for AOT compilers (javac, clang→wasm) *and* inputs to JIT compilers — a dual role no machine IR plays. Their design constraints (compact encoding, fast verification, safe execution) produce different trade-offs than LLVM-style IRs optimized purely for transformation.

A useful way to compare IRs is the **transformation lattice**: a good IR supports a partial order of lowering steps, each preserving semantics while reducing abstraction. LLVM IR can be lowered to SelectionDAG, then MachineInstr, then asm — four levels. JVM bytecode can only be lowered to native code by a JIT (or AOT like GraalVM Native Image, which does whole-program analysis first). The number of lowering levels correlates with optimization opportunity but also with compile-time cost. A well-chosen IR sits at the *right* level of abstraction for the transformations it must support: too high and optimizations are impossible, too low and they're trivial but uninteresting. This is ultimately an empirical decision — the IR that "works" is the one whose invariants are strong enough to optimize against and weak enough to represent everything the language needs, and whose serialization cost doesn't dominate the build. The ideal IR exposes *just enough* structure for the optimizations you want while staying simple enough to generate, verify, and serialize cheaply.

## 22. Exercises and further reading

1. Implement SSA construction for a given CFG: compute dominators, find dominance frontiers, place φs, rename. Test on a loop with an if/else inside.
2. Given `x₃ = φ(x₁, x₂)` at a join with predecessors P₁, P₂, write the edge-split copies needed for out-of-SSA conversion including a swap cycle.
3. Explain why a φ operand must dominate its incoming edge, and construct a malformed SSA program that violates it.
4. Compare LLVM IR and JVM bytecode as IRs: which optimizations are natural on each, and which require lowering first?
5. Further reading: Muchnick, *Advanced Compiler Design and Implementation*; LLVM Language Reference; "SSA-based Compiler Design" (Braun et al.); the MLIR documentation and dialect guide.

## 23. Summary

IRs are the compiler's workhorse, enabling retargetability and optimization. Design choices — three-address vs. SSA, high-level vs. low-level — reflect trade-offs between simplicity, expressiveness, and optimization potential. Understanding IR design is essential for compiler engineers.
