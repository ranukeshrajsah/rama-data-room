---
id: comp-compiler-architecture
title: "Compiler Architecture: Front Ends, Middle Ends, Back Ends, and the Compilation Pipeline"
domain: compilers_and_interpreters
subdomain: architecture
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Foundational treatise on compiler structure: the classic three-phase model (front end, middle end, back end), modern multi-tier architectures, IR design, pass management, and the separation of concerns that enables retargetable and maintainable compilers. Surveys GCC, LLVM, and other production compiler architectures."
keywords: [compiler-architecture, front-end, middle-end, back-end, ir, llvm, gcc, pass-manager]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Aho, Lam, Sethi, Ullman — Compilers: Principles, Techniques, and Tools"
  - "LLVM Project documentation"
  - "GCC Internals Manual"
evidence_class: widely_accepted_practice
related: [pl-syntax-semantics, comp-lexical-analysis, comp-intermediate-representations]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/01_compiler_architecture_front_middle_back_ends.md
document_type: document
last_reviewed: 2026-11-25
---

# Compiler Architecture: Front Ends, Middle Ends, Back Ends, and the Compilation Pipeline

## 1. The classic three-phase model

The canonical compiler architecture, described in the Dragon Book (Aho, Sethi, Ullman, 1986) and refined over decades, divides compilation into three phases:

```
Source Code
    ↓
[Front End]        — lexical analysis, parsing, semantic analysis
    ↓ AST / typed AST
[Middle End]       — IR generation, optimization
    ↓ IR
[Back End]         — instruction selection, register allocation, code generation
    ↓
Target Code (assembly, machine code, bytecode)
```

Each phase has a well-defined interface:

- **Front end** consumes source text and produces a structured representation (AST) with semantic checks.
- **Middle end** transforms IR to IR, applying optimizations.
- **Back end** lowers IR to target-specific code.

This separation enables **retargetability**: the same front end can serve multiple back ends (e.g., LLVM's clang front end supports x86, ARM, RISC-V, WebAssembly).

## 2. Modern compiler architecture

Production compilers have evolved beyond the simple three-phase model:

### LLVM's pass-based architecture

LLVM uses a **pass manager** where each optimization is a pass operating on IR. Passes are composable, schedulable, and can be added/removed without modifying the core. This enables:

- **Modular optimization**: each pass is independent.
- **Incremental compilation**: only recompile changed functions.
- **Custom passes**: domain-specific optimizations (e.g., CUDA, OpenMP).

### GCC's tree/RTL/GIMPLE pipeline

GCC uses multiple IRs:

- **GIMPLE**: high-level IR for optimization.
- **RTL**: low-level IR for instruction selection.
- **RTL passes**: target-specific optimizations.

### JIT compiler architecture

JIT compilers (V8, HotSpot) combine compilation with execution:

- **Tiered compilation**: interpreter → baseline JIT → optimizing JIT.
- **On-stack replacement (OSR)**: switch from interpreter to JIT mid-execution.
- **Deoptimization**: fall back to interpreter when assumptions fail.

## 3. Intermediate representations

The **IR** is the compiler's internal representation of the program. Design choices:

- **Three-address code**: `x = y op z` — simple, easy to optimize.
- **SSA (Static Single Assignment)**: each variable assigned once — enables powerful optimizations.
- **Control flow graphs (CFG)**: basic blocks and edges — enables dataflow analysis.
- **Sea of nodes**: expression DAGs — enables global optimization.

Modern IRs (LLVM IR, GCC GIMPLE) are SSA-based, enabling optimizations like constant propagation, dead code elimination, and common subexpression elimination.

## 4. Pass management

**Passes** are discrete transformations on IR or AST. Types:

- **Analysis passes**: compute information (def-use chains, alias analysis) without modifying IR.
- **Transform passes**: modify IR (constant folding, inlining, loop unrolling).
- **Code generation passes**: lower IR to target code.

Pass managers schedule passes, track dependencies, and enable incremental compilation.

## 5. Error handling and diagnostics

Compilers must produce helpful error messages. Modern compilers use:

- **Error recovery**: continue after errors to find more issues.
- **Source location tracking**: every IR node maps to source.
- **Diagnostic infrastructure**: structured error types, suggestions, notes.

LLVM's diagnostics are particularly sophisticated, with notes, fix-its, and macro expansion traces.

## 6. Cross-cutting concerns

### Debugging support

Compilers generate **debug info** (DWARF, CodeView) mapping machine code to source lines, variables, and types. This enables debuggers like GDB and LLDB.

### Optimization flags

Compilers expose optimization levels (`-O0`, `-O1`, `-O2`, `-O3`, `-Os`) controlling which passes run. Higher levels enable more aggressive optimizations at the cost of compile time and binary size.

### Target abstraction

Back ends are parameterized by **target descriptions**: instruction sets, register files, calling conventions, ABI. LLVM uses **TableGen** to generate target-specific code from declarative descriptions.

## 7. Notable architectures

- **LLVM**: modular, SSA-based, pass-manager architecture. Used by clang, Rust, Swift, and many others.
- **GCC**: mature, multi-target, tree/RTL/GIMPLE pipeline. Used by Linux, most Unix systems.
- **HotSpot**: Java/JVM JIT with tiered compilation and deoptimization.
- **V8**: JavaScript engine with Ignition interpreter and TurboFan JIT.
- **BEAM**: Erlang VM with lightweight processes and distribution.

## 8a. Pass manager design

A **pass manager** orchestrates the sequence of compilation passes. Design considerations:

- **Dependency analysis**: some passes require analysis results (e.g., alias analysis before dead store elimination).
- **Invalidation**: when IR changes, cached analyses must be recomputed or invalidated.
- **Scheduling**: passes can run in parallel if independent.
- **Composability**: new passes can be added without modifying existing ones.

LLVM's `PassManager` uses a **pipeline** model: passes are registered in a fixed order, with analysis passes computed on demand and cached. The `PassBuilder` constructs pipelines based on optimization level.

## 8b. Incremental compilation

**Incremental compilation** recompiles only changed code:

- **Function-level**: recompile only changed functions (JVM, Go, Rust).
- **Module-level**: recompile only changed modules (OCaml, Rust crates).
- **File-level**: recompile only changed files (C/C++ with ccache).

Benefits: faster builds, better IDE responsiveness. Costs: complexity, potential for stale artifacts.

## 8c. Cross-cutting compiler services

Modern compilers provide services beyond compilation:

- **Language server**: IDE integration (clangd, rust-analyzer, gopls, pylsp).
- **Formatter**: code formatting (clang-format, rustfmt, gofmt, black).
- **Linter**: static analysis (clang-tidy, clippy, golangci-lint).
- **Documentation**: API docs (rustdoc, javadoc, godoc, sphinx).
- **Package manager**: dependency management (cargo, maven, npm, go modules).

These services share the compiler's parser and semantic analysis, ensuring consistency.

## 8d. Compiler as a library

Modern compilers are designed as libraries:

- **LLVM**: libLLVM provides compiler infrastructure as a library.
- **libclang**: C interface to clang's parser for tools.
- **Tree-sitter**: incremental parsing library for editors.
- **Roslyn**: C# compiler as a service (used by IDEs, analyzers).

This enables tools to reuse compiler infrastructure rather than reimplementing parsing and analysis.

## 9. The front end in detail

The front end transforms source text into a structured representation, and its quality determines everything downstream.

**Lexical analysis.** The lexer converts a character stream into a token stream: identifiers, keywords, literals, operators, punctuation. Modern lexers are generated from regular expressions (Flex, re2c) or hand-written for maximum speed. The lexer also strips comments and whitespace and tracks source locations (file, line, column) for every token — essential for error messages. Lexical errors (unterminated string, invalid character) are reported here, before parsing begins.

**Syntax analysis.** The parser converts tokens into a parse tree or AST using the grammar. Two dominant strategies: **top-down** (recursive descent, predictive parsing — LL) starts from the start symbol and derives the input; **bottom-up** (LR parsing — yacc/bison, ANTLR) builds the tree from the leaves up. Recursive descent is easier to write by hand and produces better error messages; LR parsers are more powerful (handle larger grammars) and faster. Most production compilers use recursive descent for its error-reporting quality, even when LR would suffice.

**Semantic analysis (early).** The front end also performs early semantic checks: symbol table construction (declaring names), scope resolution (which declaration does this name refer to?), and some type checking. In many compilers, semantic analysis is split between front and middle ends — the front end builds the symbol table, the middle end does full type checking.

**Error recovery.** Real compilers must handle erroneous input gracefully: report multiple errors, not just the first, and continue parsing to find more. Techniques: panic mode (skip tokens until a synchronizing token like `;` or `}`), error productions (grammar rules for common mistakes), and heuristic recovery (guess the intended construct). Good error recovery is the difference between a usable compiler and a frustrating one.

## 10. The middle end in depth

The middle end transforms the AST into IRs and performs most optimizations — the "brain" of the compiler.

**IR selection.** The choice of IR is critical: it must be expressive enough for all source-level constructs, simple enough for optimization, and close enough to the target for efficient code generation. Common IRs: **three-address code** (simple, used in textbooks), **SSA form** (Static Single Assignment — each variable assigned once, enables powerful optimizations), **CFG-based IRs** (control flow graphs with basic blocks), and **sea-of-nodes** (value-based, used in Java's C2 and Go's SSA). SSA is the dominant choice for optimizing compilers because it makes data flow explicit.

**SSA construction.** Converting to SSA requires inserting phi functions at control flow joins: `x = phi(x1, x2)` merges values from different paths. SSA enables optimizations like constant propagation, dead code elimination, and register allocation to work more effectively because each variable has a single definition point. The Cytron et al. algorithm (1991) is the standard SSA construction method, used in LLVM, GCC, and most modern compilers.

**Optimization passes.** The middle end runs a pipeline of optimization passes: constant folding, dead code elimination, common subexpression elimination, loop invariant code motion, inlining, escape analysis, and more. Passes are ordered carefully — some enable others (inlining exposes more optimization opportunities), and some must run late (register allocation needs final control flow). The pass manager orchestrates this pipeline, tracking dependencies and invalidating analyses when code changes.

**Analysis infrastructure.** The middle end maintains analyses: control flow graphs, data flow analyses (reaching definitions, live variables), alias analysis (which pointers may point to the same memory), and points-to analysis (which objects a pointer may reference). These analyses are expensive to compute and must be kept up-to-date as transformations modify the code. The analysis manager caches results and invalidates them when the IR changes.

## 11. The back end in detail

The back end transforms optimized IR into target machine code — the final translation step.

**Instruction selection.** The back end selects machine instructions for IR operations: a high-level `add` might become `addq %rax, %rbx` or a sequence involving flags and condition codes. Instruction selection uses pattern matching (tree matching or DAG matching) to find the best instruction sequence for each IR operation. This is where target-specific knowledge enters: x86's two-operand instructions, ARM's three-operand instructions, and RISC vs. CISC trade-offs all affect instruction selection.

**Register allocation.** The back end allocates machine registers to IR values: deciding which values live in registers vs. memory, when to spill to stack, and how to handle calling conventions. Register allocation is NP-complete in general; practical algorithms (linear scan, graph coloring) produce good results in polynomial time. SSA form simplifies register allocation because each value has a single definition, making live ranges easier to compute.

**Instruction scheduling.** The back end reorders instructions to improve performance: hiding latency (e.g., scheduling independent instructions while waiting for memory), improving instruction-level parallelism, and reducing register pressure. Scheduling is especially important on modern superscalar processors with deep pipelines and out-of-order execution.

**Assembly generation and object files.** The back end emits assembly code (for debugging and inspection) or directly generates object files (.o, .obj). Object files contain machine code, relocation information (for linking), debug info (for debugging), and symbol tables. The linker then combines object files into executables or libraries.

## 12. Alternative architectures

Not all compilers follow the classic three-phase model. Several alternatives exist for specific use cases.

**Single-pass compilers.** Early compilers (and some embedded compilers) used a single pass: read source, generate code immediately, no intermediate representation. This is simpler but limits optimization — you can't optimize across the whole program if you haven't seen it all. Modern single-pass compilers exist for teaching (tinycc) and specialized domains (some embedded compilers).

**Incremental compilation.** Large codebases can't afford full recompilation; incremental compilers recompile only changed parts. This requires fine-grained dependency tracking: which functions depend on which declarations? Which templates depend on which types? C++ modules, Rust's incremental compilation, and TypeScript's project references all implement incremental compilation. The challenge is correctness: ensuring that incremental compilation produces the same result as full compilation.

**Whole-program compilation.** Some compilers (especially for managed languages) compile the entire program at once, enabling optimizations that span modules: cross-module inlining, whole-program type analysis, and dead code elimination across the entire codebase. Java's JIT does this at runtime; .NET's NativeAOT does it at compile time. The trade-off is compile time vs. optimization quality.

**Retargetable compilers.** GCC and LLVM are retargetable: they support many target architectures (x86, ARM, RISC-V, MIPS, PowerPC) from a single codebase. This is achieved through a target-independent middle end and target-specific back ends. Retargetability is essential for modern compiler infrastructure — LLVM powers Clang, Rust, Swift, and many other languages.

## 13. The compilation pipeline as data flow

A useful way to reason about compiler architecture is to view each phase as a **function** with a precise input and output type:

```
front_end   : String            → TypedAST
middle_end  : TypedAST          → OptimizedIR
back_end    : OptimizedIR       → TargetCode
linker      : TargetCode        → Executable
```

Each function is total over its domain (modulo error handling): given well-formed input it always produces output. This functional view explains several architectural properties:

- **Composability.** Any stage can be replaced by an equivalent implementation, provided it honors the same input/output contract. This is exactly how LLVM enables swapping the front end (clang, rustc's LLVM backend) or the back end (a new target) independently.
- **Testability.** Each stage can be unit-tested with fixtures: feed the middle end a hand-written IR file, run one pass, diff the output. GCC's `gcc -fdump-tree-*` and LLVM's `opt -passes=` flags exist precisely to expose these intermediate artifacts.
- **Caching.** Because stages are pure-ish functions of their inputs, build systems can cache IR dumps and skip re-running expensive passes when nothing changed — the same principle behind ccache and sccache for whole-object caching.

A concrete trace of a single C function through the pipeline illustrates the data flow. Consider `int f(int x) { return x * 3 + 1; }` compiled by clang:

1. **Lexer** emits `int f ( int x ) { return x * 3 + 1 ; }` as tokens.
2. **Parser** builds a `FunctionDecl` AST with a `ReturnStmt` containing a `BinaryOperator(+)` whose left child is `BinaryOperator(*)`.
3. **Sema** resolves `x` to the parameter, checks that `int * int` and `int + int` are valid, and annotates the AST with types.
4. **IRGen** lowers the AST to LLVM IR:
   ```llvm
   define i32 @f(i32 %x) {
     %mul = mul i32 %x, 3
     %add = add i32 %mul, 1
     ret i32 %add
   }
   ```
5. **Optimization passes** constant-fold `mul i32 %x, 3` into `shl i32 %x, 1` + `add` (strength reduction) or leave it; either way the IR remains SSA.
6. **Codegen** selects `imul`/`lea`/`add` instructions, allocates registers, and emits an object file.

Each arrow in the diagram corresponds to a real, inspectable artifact — a design principle called **compiler transparency** that distinguishes production compilers from black-box tools.

## 14. Bootstrapping and self-hosting

A compiler is itself a program, so it must be built somehow. The classic solution is a **bootstrap chain**: a small compiler for language L written in another language (often C or a subset of L itself) is used to compile the full compiler, which then compiles itself.

- **Stage 0**: a minimal seed compiler (sometimes hand-written or a previous release).
- **Stage 1**: seed compiler compiles the full source, producing compiler C1.
- **Stage 2**: C1 compiles the same source, producing C2.
- **Stage 3** (verification): C2 compiles the source again, producing C3.

If the compiler is **deterministic** and the source is fixed, C2 and C3 should be **bit-identical**. This property — `C2 == C3` — is called **bootstrap convergence** and is used as a correctness check: a compiler that cannot reproduce itself is almost certainly miscompiling something. The GCC and LLVM build systems both implement stage-based bootstrapping, and GCC additionally supports `--enable-bootstrap` for development.

Bootstrapping also explains why compiler writers are conservative about language features in the compiler's own source: every feature used in the compiler must be correctly implemented by the previous stage. Rust famously bootstraps through three stages, and its compiler is written in Rust — the "self-hosting" milestone was reached in 2011.

## 15. Measuring compiler performance

Compiler performance has two axes that are often conflated but must be separated:

- **Compile time**: how long the compiler takes to produce output. Matters for developer productivity, IDE responsiveness, and CI cost.
- **Runtime performance**: how fast the produced program executes. Matters to end users.

A compiler that produces 20% faster code at 10× the compile time is a net loss for most workloads. This is why optimization levels exist: `-O0` prioritizes compile time (useful for debugging), while `-O3` spends compile time aggressively to buy runtime performance. The **compile-time/runtime frontier** is a real engineering trade-off studied via metrics like "instructions per second of generated code per second of compilation."

Metrics used in practice:

- **SPEC CPU** benchmarks: standard suite measuring generated-code performance.
- **Compiler benchmarks**: how long does `gcc -O2 file.c` take? Tracked by projects like LLVM's `llvm-perf` and GCC's `-ftime-report`.
- **Compile-time profiling**: `-ftime-report` (GCC), `-ftime-trace` (Clang) attribute compile time to phases — surprisingly, parsing is often only ~10% of compile time; template instantiation (C++) and optimization dominate.
- **Binary size**: `-Os`/`-Oz` trade runtime speed for smaller binaries, critical for embedded and mobile.

Understanding this dual performance model is essential: "make the compiler faster" usually means "make the *generated code* faster," and "make compilation faster" means reducing compile time without regressing code quality.

## 16. Exercises and further reading

1. Trace a short Python function through CPython's compiler: `compile()` produces a `PyCodeObject` — what phases does CPython actually run, and where does the bytecode assembler fit?
2. Design a minimal IR for a stack-based virtual machine vs. a register-based one. Which optimizations are easier on each?
3. Implement a two-stage bootstrap for a toy language: write a compiler in Python that compiles a subset of the language to Python, then use it to compile itself.
4. Compare `gcc -O2` vs `-O3` on a compute-bound C program using `perf stat`: measure compile time, binary size, and runtime. Where does the trade-off pay off?
5. Further reading: Aho et al., *Compilers: Principles, Techniques, and Tools* (the "Dragon Book"); the LLVM "Architecture & Usage" documentation; Muchnick, *Advanced Compiler Design and Implementation*.

## 17. Summary

Compiler architecture is the foundation of language implementation. The classic three-phase model provides a clear separation of concerns, while modern architectures add modularity, incremental compilation, and sophisticated optimization. Understanding compiler structure is essential for language implementers, tool developers, and performance engineers.
