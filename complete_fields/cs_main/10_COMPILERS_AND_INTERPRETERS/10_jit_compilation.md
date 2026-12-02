---
id: comp-jit-compilation
title: "Just-In-Time Compilation: Dynamic Optimization and Runtime Code Generation"
domain: compilers_and_interpreters
subdomain: runtime
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Treatise on just-in-time (JIT) compilation: tiered compilation, profile-guided optimization, deoptimization, on-stack replacement, and the trade-offs between startup time and peak performance. Surveys HotSpot, V8, .NET CLR, and PyPy JIT architectures."
keywords: [jit, just-in-time, tiered-compilation, deoptimization, profile-guided, hotspot, v8, pypy]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Jones, Hosking, Moss — The Garbage Collection Handbook"
  - "V8 blog posts on TurboFan"
  - "HotSpot documentation"
evidence_class: experimentally_demonstrated
related: [comp-optimization-passes, comp-interpreters-virtual-machines, pl-runtime-systems]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/10_jit_compilation.md
document_type: document
last_reviewed: 2026-11-25
---

# Just-In-Time Compilation: Dynamic Optimization and Runtime Code Generation






## 1. What is JIT compilation?

**Just-in-time (JIT) compilation** translates bytecode or intermediate representation to native machine code at run time. Unlike AOT compilation, JIT compilers:

- **Compile lazily**: only compile code that's actually executed.
- **Optimize dynamically**: use runtime information (type feedback, branch frequencies).
- **Deoptimize**: fall back to interpreter when assumptions fail.

## 2. Tiered compilation

Modern JITs use **tiered compilation** to balance startup time and peak performance:

### Tier 0: Interpreter

- **Fast startup**: no compilation overhead.
- **Slow execution**: 10-100x slower than native.
- **Profile collection**: gather type feedback, branch frequencies.

### Tier 1: Baseline JIT

- **Quick compilation**: minimal optimization.
- **Faster execution**: 2-5x faster than interpreter.
- **Profile refinement**: more accurate feedback.

### Tier 2: Optimizing JIT

- **Aggressive optimization**: inlining, escape analysis, vectorization.
- **Near-native performance**: 80-95% of AOT performance.
- **Deoptimization**: fall back when assumptions fail.

**Examples**:

- **HotSpot**: C1 (baseline) → C2 (optimizing).
- **V8**: Ignition (interpreter) → Sparkplug (baseline) → TurboFan (optimizing).
- **.NET CLR**: RyuJIT (optimizing) with tiered compilation.

## 3. Profile-guided optimization (PGO)

JITs collect **runtime profiles** to guide optimization:

- **Type feedback**: which types flow through which operations.
- **Branch frequencies**: which branches are taken.
- **Call frequencies**: which functions are called.
- **Allocation sites**: where objects are allocated.

This enables optimizations impossible in AOT:

- **Monomorphic inlining**: inline only when type is known.
- **Speculative optimization**: assume types, deoptimize if wrong.
- **Branch prediction**: layout code for common paths.

## 4. Deoptimization

**Deoptimization** handles cases where JIT assumptions fail:

- **Type mismatch**: object has unexpected type.
- **Unseen path**: branch never taken before.
- **Exception**: runtime error in optimized code.

Deoptimization reconstructs interpreter state from optimized frame, allowing execution to continue in interpreter.

## 5. On-stack replacement (OSR)

**OSR** switches from interpreter to JIT mid-execution, typically in long-running loops:

```java
for (int i = 0; i < 1000000; i++) {
    // hot loop — OSR compiles this loop
}
```

Without OSR, the loop would run in interpreter until method returns.

## 6. Practical JIT implementations

### HotSpot (Java)

- **C1**: baseline JIT, fast compilation.
- **C2**: optimizing JIT, aggressive optimization.
- **Graal**: alternative JIT, written in Java.
- **Deoptimization**: sophisticated, reconstructs interpreter state.

### V8 (JavaScript)

- **Ignition**: bytecode interpreter.
- **Sparkplug**: baseline JIT (non-optimizing).
- **TurboFan**: optimizing JIT, sea-of-nodes IR.
- **Maglev**: mid-tier JIT (between Sparkplug and TurboFan).

### .NET CLR

- **RyuJIT**: optimizing JIT for .NET Core.
- **Tiered compilation**: tier-0 (quick) → tier-1 (optimizing).
- **PGO**: uses runtime profiles.

### PyPy (Python)

- **Tracing JIT**: records hot paths, compiles them.
- **Meta-tracing**: JIT compiles the interpreter itself.
- **RPython**: translated to C for bootstrapping.

## 7. Trade-offs

| Aspect | Interpreter | JIT | AOT |
|---|---|---|---|
| Startup time | Fast | Slow | Slow |
| Peak performance | Slow | High | High |
| Memory usage | Low | High | Medium |
| Optimization | None | Dynamic | Static |
| Complexity | Low | High | Medium |

## 8a. JIT compiler internals

Beyond the high-level pipeline, JIT compilers contain several sophisticated subsystems:

### Intermediate representation

JITs typically use a high-level IR (sea-of-nodes, sea-of-nodes-like, or SSA-based) that is higher-level than final machine code but lower-level than bytecode. HotSpot's C2 uses a sea-of-nodes graph; V8's TurboFan uses a sea-of-nodes variant; Graal uses a sea-of-nodes graph derived from the Graal compiler's own IR.

### Escape analysis and scalar replacement

Escape analysis determines whether an object escapes its allocation scope. If not, the allocation can be eliminated entirely — the object's fields become local variables or registers. This is crucial for Java's autoboxing (`Integer` → `int`) and for eliminating temporary objects in streams/pipelines.

### Deoptimization machinery

Deoptimization requires mapping optimized frame state back to interpreter state. JITs maintain **deoptimization metadata** — for each safepoint, a description of where each interpreter variable lives (register, stack slot, or constant). When deoptimization triggers, the runtime reconstructs the interpreter frame and resumes execution.

### On-stack replacement (OSR) details

OSR allows switching from interpreter to JIT mid-execution, typically in long-running loops. The JIT compiles a version of the method that starts at the loop header, reconstructing the interpreter state at that point. Without OSR, hot loops would run in the interpreter until method return.

### Speculative optimization

JITs speculate based on profiles:

- **Type speculation**: assume an object's type is monomorphic; deoptimize if wrong.
- **Branch speculation**: lay out code for the common path; deoptimize if rare path taken.
- **Null speculation**: assume a value is non-null; deoptimize if null.

These optimizations can dramatically improve performance but require robust deoptimization.

## 8b. JIT vs AOT in practice

| Aspect | Interpreter | JIT | AOT |
|---|---|---|---|
| Startup time | Fast | Slow | Slow |
| Peak performance | Slow | High | High |
| Memory usage | Low | High | Medium |
| Optimization | None | Dynamic | Static |
| Complexity | Low | High | Medium |

Modern systems combine approaches: JVM uses JIT + optional AOT (GraalVM native); JavaScript uses JIT only; Python uses interpreter + optional JIT (PyPy); Rust uses AOT only.

## 9. Tiered compilation as a state machine

A useful formal model views each method (or loop, for OSR) as occupying one of several compilation tiers, with transitions driven by **invocation counters** and **profile events**:

```
            ┌──────────────────────────────────────────────┐
            │                                              │
            ▼                                              │
   [Uncompiled] ──first call──▶ [Interpreter] ──hot──▶ [Baseline JIT]
                                     ▲                        │
                                     │                        │ very hot + stable profile
                                     │ deopt                   ▼
                                     └────────────── [Optimizing JIT]
```

Key design parameters:

- **Invocation/back-edge thresholds**: how many calls or loop iterations before promotion. Typical values are in the thousands for interpreter→baseline and tens of thousands for baseline→optimizing, though modern VMs adapt thresholds dynamically.
- **Deopt budget**: if a method deoptimizes too often, the JIT stops re-optimizing it ("deopt loop" prevention) or lowers speculation aggressiveness.
- **Compilation concurrency**: compilation happens on background threads so the mutator keeps running — the program may execute millions of bytecode instructions while a hot method is being compiled.
- **Code cache management**: generated code lives in executable memory managed like a heap (HotSpot's `CodeCache`, V8's code space). Full code caches trigger flushing of cold methods.

### Worked example: a monomorphic call site

```java
void process(List<String> items) {
    for (String s : items) {
        System.out.println(s.length());   // call site X
    }
}
```

At call site X, the interpreter records a **type feedback vector**: after warmup, it observes that the receiver is always a `java.io.PrintStream`. The optimizing JIT (C2) reads this and can:

1. **Devirtualize**: replace the virtual `println` dispatch with a direct call, or even inline `PrintStream.println` itself.
2. **Eliminate checks**: insert a single `instanceof`-style guard; if the receiver is ever not a `PrintStream`, deoptimize.
3. **Constant-fold** across the inlined body where possible.

If a different `OutputStream` subclass ever flows through, the guard fails, the frame is reconstructed, and execution resumes in the interpreter — correctness is preserved at the cost of one deoptimization.

## 10. Deoptimization mechanics

Deoptimization is the feature that makes aggressive speculation *safe*. Two broad forms:

- **Lazy deopt**: triggered at a safepoint after the optimized frame has produced an incorrect result that must be discarded. The frame is replaced by interpreter frames and execution resumes at the bytecode offset recorded in the deopt metadata.
- **Eager deopt**: triggered *before* the faulty instruction completes — e.g., a failed type check, an uninitialized read, an implicit null check (`NullPointerException` deopt in HotSpot). The interpreter re-executes the bytecode that raised the condition.

### Deopt metadata

For every safepoint in generated code, the compiler emits a mapping describing how to reconstruct interpreter state:

```
Safepoint at pc=0x7f3a21:
  local 0 (this)     → register rbx
  local 1 (i)        → stack slot [rsp+0x10]
  stack depth        → 2
  bci                → bytecode index 14  (the if_icmpge)
```

This is why JIT compilers must keep "frame states" alive for every instruction that can deopt — it constrains register allocation and scheduling, and is a major source of JIT complexity. HotSpot's C2 literally carries a `State` (data-flow) object through its sea-of-nodes graph for this purpose.

### Eager-deopt example

```java
String s = maybeNull();
int n = s.length();   // implicit null check
```

The optimizing JIT may omit the explicit null check and instead rely on the hardware faulting on the load, then catching the SIGSEGV/SIGBUS and mapping it back to a deopt point ("implicit null checks"). Alternatively it emits an explicit comparison that deopts on null so the interpreter can throw `NullPointerException` with correct bytecode position information. Either way, observable behavior must match the spec — this is itself a subtle correctness requirement.

## 11. On-stack replacement details

OSR exists because compilation is asynchronous: a method containing a hot loop may still be running in the interpreter when the loop becomes hot. Rather than wait for method return, the runtime requests an **OSR compilation** of that specific loop.

Mechanics:

1. The interpreter's back-edge counter trips the OSR threshold.
2. The compiler compiles the method *starting at the loop header*, producing a special entry that reconstructs the interpreter frame at that program point (locals live at the loop header, stack state, etc.).
3. On next back-edge (or immediately, depending on VM), control transfers to the OSR code.
4. When the loop exits, execution continues either in the OSR-compiled remainder or returns to the interpreter/normal compiled code.

Consequences:

- HotSpot uses OSR aggressively; long-running `for`/`while` loops in otherwise cold methods get optimized.
- OSR code is typically *less* optimized than full-method compilation because entry state is constrained, but it captures most of the win for loop-dominated code.
- Debuggers and profilers must understand OSR frames; stack traces can show the same method twice (OSR frame + caller).

## 12. Inlining and speculation budgets

Inlining is the highest-leverage optimization in most JITs, and the most dangerous. Heuristics balance:

- **Call frequency**: inline hot callees.
- **Callee size**: small methods inline cheaply.
- **Inlining depth**: recursive inlining bounded (typically depth ≤ 9 in HotSpot, with per-node limits).
- **Speculative inlining**: inline a call site that is monomorphic *now*, guarded by a deopt check. If polymorphism appears, deopt and recompile with a real vtable dispatch.

A common pathology: **inlining-induced deopt storms** — method A inlines B, B's guard fails, deopt to interpreter, recompile inlines B again with a wider guard, fails again. Mitigations include deopt-count-based backoff and "don't inline this call site again" hints recorded in the profile.

### Escape analysis in JIT context

Scalar replacement of aggregates (SROA) is the JIT-time analog of escape analysis: if a freshly allocated object never escapes the compiled frame and its fields are only accessed locally, the allocation is removed entirely and fields become virtual registers. This makes idioms like `new ArrayList<>()` in a hot loop or autoboxed `Integer` temporaries nearly free — provided the analysis can prove non-escape through the inlined call graph.

## 13. Code cache and memory costs

JIT-compiled code is real memory in executable pages:

- **HotSpot**: `CodeCache` (default ~240 MB reserved, `-XX:ReservedCodeCacheSize`), split into tiers; full caches cause the VM to stop compiling or flush.
- **V8**: code space in the V8 heap, subject to GC pressure; `--max-opt` and code flushing flags exist.
- **.NET**: `ReadyToRun`/NGen AOT images reduce JIT work; tiered compilation writes optimized code to a code heap.

This is why "JIT uses more memory" is real: bytecode + interpreter + multiple tiers of compiled code + deopt metadata coexist. Short-lived processes may never reach the optimizing tier, paying JIT compilation cost for nothing — the core argument for AOT in serverless/CLI workloads.

## 14. Tracing JITs

A different JIT family records **execution traces** rather than compiling whole methods:

- **PyPy**: meta-traces the RPython interpreter; the trace JIT (or method JIT in newer versions) compiles hot loops/paths directly, skipping cold branches entirely.
- **LuaJIT**: records hot loop traces, applies snapshot-based optimizations, compiles to machine code with a very fast compiler.
- **Trace trees / partial evaluation**: related ideas appear in DynamoRIO's drcov-style tools and in self-modifying-code research.

Advantages: compiled code contains *only* executed paths (no dead branches), often producing better code for type-specialized dynamic languages. Disadvantages: trace boundaries complicate OSR-like semantics, deopt is to trace entry rather than method entry, and long traces can exceed instruction-cache budgets.

## 14a. JIT pathologies and observability

JITs are complex enough that they fail in interesting ways:

- **Deopt storms**: a hot method that deopts every few thousand invocations pays compilation + reconstruction cost repeatedly. VMs detect this via deopt counters and either stop optimizing the method or mark call sites as "don't speculate here."
- **Code cache pressure**: compiling too aggressively evicts useful code or triggers flushing; `-XX:ReservedCodeCacheSize` tuning exists precisely because defaults can be wrong for unusual workloads.
- **Profile pollution**: a method trained on one workload then run on another (e.g., a servlet warm on JSON then fed XML) carries stale speculation until re-profiled.
- **Compilation latency**: background compilation means a method can be "hot" for seconds before optimized code is ready; OSR mitigates this for loops but not for straight-line hot paths.
- **On-stack replacement overhead**: OSR compilations are extra compilations of already-compiled methods — real workloads can spend measurable time in OSR churn.

### Observability tooling

- **HotSpot**: `-XX:+PrintCompilation` (tier transitions), `-XX:+PrintInlining`, `-XX:+TraceDeoptimization`, `-XX:+LogCompilation` (XML for tools like JITWatch), `-XX:+PrintAssembly` (needs `hsdis`), JFR events for compilation/deopt.
- **V8**: `--trace-opt`, `--trace-deopt`, `--print-opt-code`, `--trace-turbo` (TurboFan graph dumps), `--allow-natives-syntax` (`%OptimizeFunctionOnNextCall`, `%DebugPrint`).
- **.NET**: `DOTNET_JitDisasm`, `DOTNET_TieredCompilation`, `DOTNET_ReadyToRun`, dynamic PGO via `DOTNET_TC_QuickJitForLoops`.
- **PyPy**: `PYPYLOG=jit+osr` for tracing JIT logs.

The workflow is always the same: identify a hot method (profiler), check whether it's compiled and at which tier, inspect deopt reasons, and correlate with profile data. "Why is this method slow?" almost always reduces to "it's stuck in tier 0/1" or "it deopts constantly" — the JIT's own logs answer which.

## 14b. JIT and language design co-evolution

JITs don't just implement languages — they shape them. Several language features exist *because* JITs can optimize them:

- **Monomorphic inline caches**: dynamic languages (Self, JavaScript, Ruby) use per-call-site caches that remember the last-seen type. This is a language-implementation technique that became so effective it influenced language semantics (e.g., Ruby's method caches, JS hidden classes).
- **Hidden classes / maps**: V8 and modern JS engines transition objects through "maps" (hidden classes) so that property access compiles to fixed-offset loads with a single map check — the JIT then speculates on map stability. Languages designed around this (JS prototypes, Python `__slots__`) get dramatically better JIT performance.
- **Deoptimization as a semantic feature**: the ability to "try optimized code, fall back if wrong" lets languages offer safe speculative semantics — e.g., Python's specializing adaptive interpreter (PEP 659, 3.11+) uses per-instruction caches and deopt-like tier switches without a full JIT.
- **Value types and escape analysis**: JIT escape analysis makes heap allocation cheap enough that functional-style "allocate everything" code runs fast — influencing language style (Rust's ownership is the opposite bet: eliminate GC *and* allocation cost via moves).

The feedback loop runs both ways: language designers add features JITs can exploit (type feedback, stable object shapes), and JIT researchers build techniques for the semantics languages actually have (dynamic typing, metaprogramming, `eval`).

## 14c. JIT compilation and energy efficiency

JITs have a hidden cost beyond latency: **energy**. Compilation burns CPU cycles on background threads; speculative code that's wrong wastes execution cycles on deopt; larger code footprints increase I-cache pressure. For battery-powered devices (mobile JS in browsers, Android ART), this matters:

- **Android ART** uses ahead-of-time + JIT hybrid: profiles collected during use feed into periodic AOT recompilation, so the steady-state is mostly AOT with JIT only for newly-hot code.
- **iOS JavaScriptCore** similarly blends JIT tiers with aggressive AOT for predictable battery life.
- **Server workloads** care less about energy but more about *tail latency* — JIT compilation threads competing with request threads is why production JVMs tune `CICompilerCount` and use allocation of compiler threads proportional to cores.

The design tension: JIT buys peak performance at the cost of startup energy and variability; AOT buys predictability at the cost of peak performance on dynamic workloads. Modern systems increasingly offer both and let deployment choose.

## 15. Exercises

1. Instrument a small JVM program with `-XX:+PrintCompilation` and `-XX:+PrintInlining` (or `-XX:+TraceDeoptimization` on debug builds) to observe tier transitions and deopts.
2. Write a function that is monomorphic for 10,000 calls then receives a different type; trace the deopt and recompilation cycle with `-XX:+TraceDeopt`.
3. Compare `java -Xint` (pure interpreter) vs default JIT on a numeric loop; quantify the tier-2 speedup.
4. Read V8's `--trace-opt`/`--trace-deopt` output for a JS function that changes shape (add a property after warmup) and identify the map-check deopt.
5. Estimate the break-even point: if JIT compilation costs ~1 ms and saves 50 ns per iteration, how many iterations amortize it?

## 16. Further reading

- *The Garbage Collection Handbook* (Jones, Hosking, Moss) — chapters on JVM implementations.
- *Engineering a Compiler* (Cooper & Torczon) — JIT fundamentals in textbook form.
- HotSpot internals docs and the OpenJDK *HotSpot Overview*; V8's blog series on Ignition/Sparkplug/TurboFan/Maglev.
- "Tracers: Dynamic Compilation and Measurement of Parallel Programs" and PyPy/LuaJIT documentation for tracing JIT design.
- Gal et al., "Trace-Based Just-in-Time Type Specialization for Dynamic Languages" (OOPSLA 2009) and the LuaJIT tracemonkey papers for tracing JIT design.

## 17. Summary

JIT compilation enables dynamic optimization at the cost of startup time and complexity. Tiered compilation, PGO, and deoptimization are key techniques. Understanding JIT is essential for performance tuning in managed languages.
