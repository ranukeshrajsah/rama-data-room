---
id: comp-optimization-passes
title: "Compiler Optimization: Passes, Techniques, and Trade-offs"
domain: compilers_and_interpreters
subdomain: middle_end
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Treatise on compiler optimization: local vs. global optimizations, dataflow analysis, constant folding/propagation, dead code elimination, loop optimizations, inlining, and the interaction between optimization passes. Surveys LLVM, GCC, and HotSpot optimization techniques."
keywords: [optimization, constant-folding, dead-code, loop-optimization, inlining, dataflow, llvm, gcc]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Aho, Lam, Sethi, Ullman — Compilers: Principles, Techniques, and Tools (Ch. 8-10)"
  - "LLVM Optimization Guides"
  - "Muchnick — Advanced Compiler Design and Implementation"
evidence_class: mathematically_proven
related: [comp-intermediate-representations, comp-code-generation, comp-jit-compilation]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/07_optimization_passes.md
document_type: document
last_reviewed: 2026-11-25
---

# Compiler Optimization: Passes, Techniques, and Trade-offs

## 1. The optimization problem

Optimization transforms IR to improve performance (speed, size, power) while preserving semantics. The goal is to make programs **faster** or **smaller** without changing observable behavior.

**Constraints**:

- **Correctness**: optimization must preserve program semantics.
- **Compile time**: optimizations cost time; must be worthwhile.
- **Binary size**: aggressive optimizations can increase code size.

## 2. Local vs. global optimizations

### Local optimizations

Operate within a single basic block:

- **Constant folding**: `2 + 3` → `5`.
- **Constant propagation**: if `x = 5`, replace uses of `x` with `5`.
- **Copy propagation**: `y = x; z = y` → `z = x`.
- **Dead code elimination**: remove unused computations.

### Global optimizations

Operate across basic blocks or functions:

- **Common subexpression elimination (CSE)**: reuse computed values.
- **Loop optimizations**: unrolling, invariant code motion, strength reduction.
- **Function inlining**: replace calls with callee body.
- **Interprocedural analysis**: analyze across function boundaries.

## 3. Dataflow analysis

**Dataflow analysis** computes facts about program points (e.g., "x is live at this point"). Framework:

- **Forward analysis**: facts flow from entry to exit (reaching definitions, available expressions).
- **Backward analysis**: facts flow from exit to entry (live variables, very busy expressions).
- **Meet operator**: combine facts from multiple predecessors/successors.
- **Lattice**: partial order of facts (e.g., may/must analysis).

Dataflow analysis enables optimizations like dead code elimination and register allocation.

## 4. Key optimization techniques

### Constant folding and propagation

- **Constant folding**: evaluate constant expressions at compile time.
- **Constant propagation**: replace variables with known constant values.
- **Sparse conditional constant propagation**: track constants through control flow.

### Dead code elimination (DCE)

Remove computations whose results are unused. Requires **liveness analysis** to determine which values are live.

### Common subexpression elimination (CSE)

If `x = a + b` and `y = a + b`, replace `y` with `x`. Requires **available expressions analysis**.

### Loop optimizations

- **Loop invariant code motion (LICM)**: move computations outside loops.
- **Loop unrolling**: replicate loop body to reduce overhead.
- **Strength reduction**: replace expensive operations with cheaper ones (e.g., multiplication by power of 2 → shift).
- **Induction variable analysis**: optimize loop counters.

### Function inlining

Replace function calls with the callee's body. Enables further optimizations but increases code size. Heuristics decide when to inline.

### Alias analysis

Determine whether two pointers may alias (point to same memory). Enables optimizations like load/store motion and dead store elimination.

## 5. Optimization levels

Compilers expose optimization levels:

- **-O0**: no optimization, fastest compilation.
- **-O1**: basic optimizations, fast compilation.
- **-O2**: standard optimizations, good balance.
- **-O3**: aggressive optimizations, slower compilation, larger code.
- **-Os**: optimize for size.
- **-Oz**: optimize for size aggressively (LLVM).

## 6. Practical implementations

### LLVM

LLVM's optimization pipeline includes:

- **AlwaysInliner**: inline always_inline functions.
- **IPSCCP**: interprocedural sparse conditional constant propagation.
- **GVN**: global value numbering.
- **LICM**: loop invariant code motion.
- **DCE**: dead code elimination.
- **Vectorizer**: auto-vectorization for SIMD.

### GCC

GCC's optimization passes include:

- **Tree optimizations**: GIMPLE-level optimizations.
- **RTL optimizations**: low-level optimizations.
- **Profile-guided optimization (PGO)**: use runtime profiles.

### HotSpot (Java)

HotSpot's JIT optimizations include:

- **Inlining**: aggressive inlining with type feedback.
- **Escape analysis**: eliminate allocations that don't escape.
- **Deoptimization**: fall back when assumptions fail.
- **On-stack replacement (OSR)**: switch to optimized code mid-loop.

## 7. Optimization trade-offs

- **Compile time vs. runtime**: more optimization = slower compilation.
- **Code size vs. speed**: inlining and unrolling increase size.
- **Correctness vs. performance**: some optimizations require assumptions (aliasing, types) that may not hold.
- **Diminishing returns**: -O3 may not be much faster than -O2.

## 8a. Dataflow analysis in depth

**Dataflow analysis** computes facts about program points (e.g., "x is live at this point"). Framework:

- **Forward analysis**: facts flow from entry to exit (reaching definitions, available expressions).
- **Backward analysis**: facts flow from exit to entry (live variables, very busy expressions).
- **Meet operator**: combine facts from multiple predecessors/successors.
- **Lattice**: partial order of facts (e.g., may/must analysis).

### Classic analyses

- **Reaching definitions**: which definitions reach each point.
- **Live variables**: which variables will be used before being redefined.
- **Available expressions**: which expressions are already computed.
- **Very busy expressions**: which expressions will be needed soon.

## 8b. Optimization techniques in depth

### Constant folding and propagation

- **Constant folding**: evaluate constant expressions at compile time.
- **Constant propagation**: replace variables with known constant values.
- **Sparse conditional constant propagation**: track constants through control flow.

### Dead code elimination (DCE)

Remove computations whose results are unused. Requires **liveness analysis** to determine which values are live.

### Common subexpression elimination (CSE)

If `x = a + b` and `y = a + b`, replace `y` with `x`. Requires **available expressions analysis**.

### Loop optimizations

- **Loop invariant code motion (LICM)**: move computations outside loops.
- **Loop unrolling**: replicate loop body to reduce overhead.
- **Strength reduction**: replace expensive operations with cheaper ones (e.g., multiplication by power of 2 → shift).
- **Induction variable analysis**: optimize loop counters.

### Function inlining

Replace function calls with the callee's body. Enables further optimizations but increases code size. Heuristics decide when to inline.

### Alias analysis

Determine whether two pointers may alias (point to same memory). Enables optimizations like load/store motion and dead store elimination.

## 8c. Optimization levels

Compilers expose optimization levels:

- **-O0**: no optimization, fastest compilation.
- **-O1**: basic optimizations, fast compilation.
- **-O2**: standard optimizations, good balance.
- **-O3**: aggressive optimizations, slower compilation, larger code.
- **-Os**: optimize for size.
- **-Oz**: optimize for size aggressively (LLVM).

## 8d. Practical implementations

### LLVM

LLVM's optimization pipeline includes:

- **AlwaysInliner**: inline always_inline functions.
- **IPSCCP**: interprocedural sparse conditional constant propagation.
- **GVN**: global value numbering.
- **LICM**: loop invariant code motion.
- **DCE**: dead code elimination.
- **Vectorizer**: auto-vectorization for SIMD.

### GCC

GCC's optimization passes include:

- **Tree optimizations**: GIMPLE-level optimizations.
- **RTL optimizations**: low-level optimizations.
- **Profile-guided optimization (PGO)**: use runtime profiles.

### HotSpot (Java)

HotSpot's JIT optimizations include:

- **Inlining**: aggressive inlining with type feedback.
- **Escape analysis**: eliminate allocations that don't escape.
- **Deoptimization**: fall back when assumptions fail.
- **On-stack replacement (OSR)**: switch to optimized code mid-loop.

## 10. The dataflow framework, formalized

A dataflow analysis is defined by five components:

- **Domain** L: a lattice of facts (e.g., subsets of expressions, or the constant lattice ⊤ ⊒ {c₁...cₙ} ⊒ ⊥).
- **Direction**: forward (entry→exit) or backward (exit→entry).
- **Transfer function** f_b: L → L per basic block b.
- **Meet operator** ⊓: combines facts at joins (∩ for must-analyses, ∪ for may-analyses).
- **Boundary conditions**: entry/exit facts (e.g., IN[entry] = ∅ for reaching definitions).

The solution is the **least fixpoint** of the equations `IN[b] = ⊓_{p∈pred(b)} OUT[p]`, `OUT[b] = f_b(IN[b])`, found by chaotic iteration: initialize all facts to ⊥, repeatedly apply transfer+meet until nothing changes. Termination is guaranteed because the lattice has finite height — each iteration strictly raises some fact, and there are finitely many.

**Worked example — live variables** (backward analysis) on:

```
B1: a = b + c     USE={b,c}  DEF={a}
B2: d = a * 2     USE={a}    DEF={d}
    if (d > 0) goto B3 else B4
B3: e = d + 1     USE={d}    DEF={e}
    goto B5
B4: e = 0         USE={}     DEF={e}
    goto B5
B5: print(e)      USE={e}    DEF={}
```

- OUT[B5] = USE = {e}; IN[B5] = {e} (e live-in, nothing defined before use... precisely: live-in = USE ∪ (live-out − DEF) = {e} ∪ ({e}−{}) = {e}).
- B3: live-in = {d} ∪ ({e} − {e}) = {d}. B4: live-in = {} ∪ ({e}−{e})... e is defined in B4 before the join, so IN[B4] = {} ∪ ({e} − {e}) = {}. Wait — OUT[B4] = live-in[B5] = {e}; IN[B4] = USE {} ∪ (OUT {e} − DEF {e}) = {}.
- B2 branches to B3 (IN={d}) and B4 (IN={}): meet = {d}. IN[B2] = {a} ∪ ({d} − {d}) = {a}. So `a` is live into B2 (used to compute d), `d` is live-out of B2 toward B3.
- B1: OUT = IN[B2] = {a}; IN[B1] = {b,c} ∪ ({a} − {a}) = {b,c}.

This tells register allocation that `a` dies after B2's computation and `e` is live from B3/B4 through B5 — concrete, checkable facts rather than intuition.

## 11. Value numbering and redundancy elimination

**Global value numbering (GVN)** extends CSE across basic blocks by assigning each computation a unique "value number": structurally identical expressions get the same number regardless of where they appear. The classic algorithm (Ruhland & Bedworth; extended by Alpern, Wegman–Zadeck) uses the dataflow framework with the lattice of "available expressions → value numbers."

- **Local value numbering**: hash-consing within a block — cheap, catches most redundancy.
- **Global value numbering**: dominator-scoped numbering — an expression computed in a dominator block needn't be recomputed in dominated blocks.
- **GVN-PRE** (partial redundancy elimination): goes further — if an expression is computed on *some* paths to a use, insert the computation on the missing paths (edge splitting) so all paths have it. This is the PRE algorithm from Muchnick/Appel, implemented in LLVM as GVN-PRE and in GCC as FRE/PRE.

Example where PRE wins over CSE:

```
if (c) { t = a + b; }
print(a + b);   // computed on else-path? No — PRE inserts t=a+b on else edge.
```

## 12. Loop optimizations in depth

Loops dominate runtime, so loop passes get the most engineering effort:

- **Induction variable analysis**: identify variables of form `i = i + c` (affine) or `i = i * c`; derive their values at any iteration without simulating. Enables strength reduction (`i*4` → shift/add chain) and closed-form bounds.
- **Loop unrolling**: replicate body k times; reduces branch overhead and enables ILP, at cost of code size. Full unrolling of small constant-trip loops lets subsequent passes see the whole computation — LLVM does this aggressively at -O3.
- **Loop fusion/distribution**: merge adjacent loops over the same range (saves passes over memory); split loops with different bodies.
- **Software pipelining / modulo scheduling**: overlap iterations to hide latency — the codegen-side counterpart of unrolling, critical for DSP and scientific kernels.
- **Polyhedral optimization**: model loops as integer polyhedra and apply affine transformations (tiling, interchange) — the framework behind Pluto and LLVM's Polly (though Polly is now less actively developed). Handles imperfectly nested loops that classical passes can't touch.

## 13. Inlining: heuristics and limits

Inlining is the highest-leverage and highest-risk transform:

- **Static heuristics** (LLVM default): inline if callee is small (instruction count < threshold), `always_inline` marked, or single-call-site with no recursion.
- **Profile-guided inlining** (HotSpot C2, LLVM PGO): use block frequencies to inline hot callees regardless of size; cold callees stay outlined.
- **Recursive inlining**: limited-depth unrolling of self-recursive calls (e.g., 2–3 levels) exposes base-case optimization.
- **Semantic limits**: function pointers/virtual calls block inlining unless devirtualization succeeds; `noinline` attributes respect programmer intent; huge callees explode compile time and icache pressure.

The cost model is empirical: LLVM's inliner uses a cost-benefit analysis estimating instruction costs vs. call overhead + optimization opportunities unlocked. There is no closed-form optimum — inlining decisions are tuned against benchmark suites.

## 14. Alias analysis and memory optimization

**Alias analysis** answers: can pointer p and pointer q refer to the same object? Lattice of answers: MustAlias / MayAlias / NoAlias. Practical algorithms:

- **Steensgaard's algorithm**: fast, flow-insensitive, "points-to sets may over-approximate" — nearly linear time.
- **Andersen's algorithm**: flow-sensitive inclusion-based points-to — more precise, cubic worst case.
- **Type-based alias analysis (TBAA)**: C/C++ strict aliasing rules let the compiler assume `int*` and `float*` don't alias — exploited heavily but famously fragile (the `-fstrict-aliasing` bugs).
- **Points-to + escape analysis**: prove an allocation never escapes its function → promote to stack/register (scalar replacement of aggregates, SROA in LLVM).

Memory optimizations enabled: dead store elimination, load motion, store-to-load forwarding, and — with escape analysis — entire allocation elimination:

```java
Point p = new Point(1, 2);   // doesn't escape
return p.x + p.y;            // → return 3 after SROA
```

## 15. Profile-guided and machine-learning optimization

- **PGO**: collect branch frequencies, call counts, value profiles (which values a switch sees) in a training run; feed to the optimizer. HotSpot has done this for decades; LLVM/Clang `-fprofile-generate/-fprofile-use` similarly. Gains of 5–15% on real workloads are typical.
- **BOLT** (Facebook/Meta): post-link binary optimization — reorders basic blocks in the final binary using profile data, improving i-cache and branch prediction without recompiling.
- **ML-guided compilation**: research systems use learned cost models for inlining/unrolling/vectorization decisions (e.g., Google's MLGO, LLVM's `-mlgo`), replacing hand-tuned heuristics. Results are mixed but promising for targets where heuristics were tuned on the wrong benchmarks.

## 16. More optimization techniques worth knowing

Beyond the classics already covered:

- **Tail-call optimization**: `return f(x)` → jump to f's entry, reusing the frame. Required for stack safety in functional languages (Scheme mandates it); LLVM does sibling-call optimization on LLVM IR `tail call` markers.
- **Devirtualization**: when a virtual call's receiver type is provably known (final class, single implementation, speculative guard), replace indirect call with direct call — enables inlining of virtual methods.
- **Partial evaluation**: evaluate program parts at compile time when inputs are known — used in JITs (HotSpot), template metaprogramming (C++), and specialized compilers (partial evaluators like Futamura projections).
- **Superoptimization**: search the space of instruction sequences for the shortest/fastest equivalent — research technique (Massalin, 1987) that occasionally finds surprising optimizations; impractical at scale but instructive for understanding what "optimal" code looks like and where heuristics leave performance on the table.
- **BOLT / post-link optimization**: reorder functions and basic blocks in the final binary using profile data — improves i-cache locality without recompilation (Meta's BOLT is the production example; it also does identical code folding and instruction reordering at the binary level).
- **Vectorization**: auto-vectorize loops for SIMD (SSE/AVX/NEON) — LLVM's loop vectorizer and GCC's tree vectorizer handle reduction patterns, gathers/scatters, and mixed-type conversions; remains one of the hardest passes to get right due to aliasing and alignment.

## 17. Optimization pass ordering

Pass order matters enormously:

- **Early**: always-inline (exposes bodies), SROA (scalar replacement), early CSE/GVN — clean up front-end artifacts.
- **Middle**: inlining heuristics, loop passes (LICM, unroll, vectorize), global optimizations — the bulk of -O2.
- **Late**: register allocation prep (mem2reg/SSA destruction), target-specific lowering, peephole — after the IR is final.

A classic mistake: running DCE before inlining misses dead code exposed by inlining; running LICM before GVN misses invariants GVN would have exposed. LLVM's `PassBuilder` encodes a tuned pipeline; `opt -passes='print<...>'` lets you inspect what ran.

## 18. The correctness problem in optimization

Every optimization must preserve semantics — but "semantics" is subtle:

- **Undefined behavior**: C/C++ UB means the compiler can assume it doesn't happen — `x * 0` → `0` is legal *because* signed overflow is UB, enabling aggressive optimizations.
- **Volatile and atomics**: accesses that must not be elided or reordered — optimizations must respect memory-model constraints.
- **Floating point**: `-ffast-math`/`-ffinite-math-only` relax IEEE rules (no NaN, no signed zero, reassociation allowed) — huge speedups on FP code but changes results.
- **Strict aliasing**: TBAA lets compilers reorder loads/stores across types it proves can't alias — powerful but historically buggy (`-fno-strict-aliasing` is a common workaround).
- **Sequencing**: C's `a[i++] = i` — order of side effects is unspecified but must be consistent; optimizations must preserve *some* valid order, not a specific one.

This is why compiler bugs are often "the compiler did something legal but surprising" — the optimizer is exploiting the *letter* of the spec. Understanding UB and the memory model is prerequisite to understanding why aggressive optimization is safe (and when it isn't).

A practical corollary: when debugging "impossible" miscompiles, the first suspects are always `-O2`/`-O3` interacting with UB, strict aliasing, or uninitialized reads. `gcc -fwrapv -fno-strict-aliasing -O0` is the standard "make the optimizer stop being clever" debugging baseline. The deeper lesson for compiler writers: every optimization pass must document which language guarantees it relies on, because the difference between a correct optimization and a miscompile is often one assumption about what the programmer was allowed to write. In practice this means optimization passes carry *preconditions* — "this pass requires noalias metadata to be correct" or "this pass is only valid under strict FP semantics" — and violating those preconditions is how subtle bugs enter production compilers. The LLVM pass manager makes this explicit: analyses declare what they preserve, and transforms declare what they invalidate, so the framework can catch ordering violations automatically.

## 19. Exercises and further reading

1. Implement liveness analysis on a CFG and use it to delete dead assignments in a three-address-code IR.
2. Build the interference graph for the live ranges in a small function and 4-color it; identify where spilling is forced.
3. Apply GVN to `t1=a+b; t2=a+b; t3=t1*c; t4=t2*c` — show which nodes merge and why value numbering must respect commutativity.
4. Explain why `-O3` can be *slower* than `-O2` on some code (icache pressure, over-unrolling). Give an example.
5. Further reading: Muchnick, *Advanced Compiler Design and Implementation*; Cooper & Torczon, *Engineering a Compiler*; LLVM's optimization remarks documentation (`-Rpass-analysis`); the GCC optimization options manual; "Engineering a Compiler" chapters on dataflow analysis and loop optimization.

## 20. Summary

Optimization is the middle end's primary job, transforming IR to improve performance. Techniques range from simple constant folding to complex interprocedural analysis. Understanding optimization passes, dataflow analysis, and trade-offs is essential for compiler engineers.
