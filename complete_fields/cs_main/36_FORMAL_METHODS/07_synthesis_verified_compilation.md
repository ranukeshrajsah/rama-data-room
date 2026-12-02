---
id: fm-007
title: "Program Synthesis and Verified Compilation"
domain: formal_methods
subdomain: synthesis_compilation
abstract: "Automatic program generation: program synthesis from specifications (SyGuS), superoptimization, proof-producing compilation, verified compilers (CompCert, CakeML), translation validation, and the relationship between synthesis, verification, and compilation correctness."
keywords: [program synthesis, SyGuS, superoptimization, verified compiler, CompCert, translation validation, proof-producing compilation]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Gulwani — program synthesis survey", "Leroy — CompCert", "Kumar et al. — SPARK/CakeML", "Bansal & Aiken — sygus"]
evidence_class: formally_verified
related: [fm-002, fm-004]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/36_FORMAL_METHODS/07_synthesis_verified_compilation.md
document_type: document
last_reviewed: 2026-11-25
---

# Program Synthesis and Verified Compilation

Program synthesis automatically generates correct programs from specifications — the dual of verification (verify existing code vs. generate correct code).

## 1. Program Synthesis

Given specification (input-output examples, logical formula, type signature), synthesize program satisfying spec.

### 1.1 Enumerative synthesis

Enumerate candidate programs in increasing size — check against spec:

- **Search space**: grammar of allowed constructs (loops, conditionals, function calls).
- **Pruning**: type checking, partial evaluation — eliminate invalid candidates early.
- **Limitation**: exponential blowup — works for small programs only.

### 1.2 Constraint-based synthesis

Encode synthesis as constraint solving:

- **SyGuS** (Syntax-Guided Synthesis): provide grammar + constraints — solver finds program.
- **Example**: `∀ x,y. f(x,y) = f(y,x)` — synthesize commutative function.
- **Tools**: CVC4, Z3-based synthesizers, Rosette.

### 1.3 Example-based synthesis

Learn from input-output examples:

- **FlashMeta**: inductive synthesis from examples — string transformations, list operations.
- **DreamCoder**: library learning + neural-guided search — wake-sleep algorithm.
- **Use case**: data wrangling, API usage, end-user programming.

## 2. Superoptimization

Find optimal (or better) program for given semantics:

- **Definition**: given program P computing function f, find program P' with same semantics but lower cost.
- **Techniques**: exhaustive search over equivalent programs, peephole optimization extended.
- **Use case**: compiler backends — generate optimal instruction sequences for critical code.

## 3. Verified Compilation

Compilers transform source to machine code — bugs in compilers produce wrong code.

### 3.1 CompCert (Leroy, 2006)

Verified C compiler in Coq:

- **Proof**: generated assembly code semantically equivalent to C source — for defined behavior.
- **Scope**: subset of C — no full C standard compliance.
- **Performance**: ~10-20% slower than GCC — acceptable for critical systems.
- **Use**: avionics (DO-178C certification), security-critical systems.

### 3.2 CakeML

Verified ML compiler in HOL:

- **End-to-end**: source ML → intermediate → machine code — full pipeline verified.
- **Features**: garbage collection, exceptions, modules — more complete than CompCert.
- **Performance**: competitive with OCaml for many workloads.

### 3.3 Vellvm

Verified LLVM in Coq — verify LLVM optimizations.

### 3.4 Translation Validation

Alternative to full compiler verification:

- **Idea**: verify each compilation (not compiler itself) — check that output correctly implements input for this specific compilation.
- **Advantage**: faster than full verification — only check what you compile.
- **Tools**: TVOC, RVC (translation validation for optimizing compilers).

## 4. Proof-Producing Compilation

Compiler generates proof that transformation is correct:

- **CertiCoq**: extract proof-producing compiler from Coq definitions.
- **Verified JIT**: compile-and-prove at runtime — for dynamic languages.
- **Use case**: verified just-in-time compilation — compCert's approach extended.

## 5. Synthesis in Practice

- **API synthesis**: given desired behavior, synthesize API calls — programming assistants.
- **Test generation**: synthesize test cases covering paths — combinatorial testing.
- **Code completion**: ML models predict likely code — copilot, Codex — statistical synthesis.
- **Hardware synthesis**: high-level spec → gate-level netlist — high-level synthesis (HLS) tools.

## 6. Challenges

- **Scalability**: synthesis works for small programs — doesn't scale to millions of lines.
- **Specification quality**: garbage in, garbage out — spec must be correct.
- **Search efficiency**: exponential search space — need good heuristics.
- **Verification cost**: verified compilation slower — trade-off for critical systems.

## 7. Summary

Program synthesis generates correct programs from specs — enumerative, constraint-based, and example-based approaches. Superoptimization finds better implementations. Verified compilers (CompCert, CakeML) prove compilation correctness end-to-end; translation validation offers lighter-weight alternative. Proof-producing compilation generates correctness proofs alongside code. Applications span critical systems (avionics, security), API synthesis, and test generation — synthesis complements verification: one generates correct code, the other verifies it.

## 8. The Synthesis Problem: Formal Definition

**Definition (Program synthesis).** Given a specification `Spec` (a logical formula, set of input-output examples, or type signature) and a search space `𝒫` of candidate programs, find `p ∈ 𝒫` such that `p` satisfies `Spec` — i.e., `∀ input. Spec(input, p(input))`.

**SyGuS formulation.** The Syntax-Guided Synthesis problem is a quadruple `(G, C)` where:

- `G` is a context-free grammar defining the syntax of allowed programs.
- `C` is a set of constraints (typically first-order formulas) the program must satisfy.

The solver searches for `p ∈ L(G)` satisfying `C`. Grammar restriction is key — it bounds the search space and encodes domain knowledge.

**Example grammar:**

```
Expr ::= x | y | 0 | 1 | Expr + Expr | Expr - Expr | Expr * Expr
       | if Expr < Expr then Expr else Expr
```

**Constraint example:** `∀ x y. f(x,y) = f(y,x)` — synthesize a commutative function over this grammar.

## 9. Synthesis Algorithms in Depth

**Enumerative synthesis.** Bottom-up enumeration: generate all programs of size `k`, check against spec, increment `k`. With grammar `G` and size bound `n`, the number of programs grows exponentially — but type checking and partial evaluation prune invalid candidates early. Works for small programs (≤10 nodes) — FlashFill (Excel's synthesis) uses this for string transformations.

**Constraint-based synthesis.** Encode synthesis as SMT/CP problem:

1. **Sketch:** program with holes `?₁, ?₂, ...` — unknown expressions.
2. **Constraints:** spec + type constraints + grammar constraints.
3. **Solve:** SMT solver finds hole assignments.

Example: `max(x,y) = if ?₁ then ?₂ else ?₃` with constraint `∀x,y. max(x,y) ≥ x ∧ max(x,y) ≥ y ∧ (max(x,y) = x ∨ max(x,y) = y)` — solver finds `?₁ = x > y, ?₂ = x, ?₃ = y`.

**Example-based synthesis.** Learn from input-output pairs:

- **Inductive synthesis:** generalize examples to rules — "input `abc` → output `ABC`" suggests "uppercase all".
- **Version space algebra:** maintain set of consistent hypotheses, eliminate as examples accumulate.
- **Neural-guided search:** DreamCoder uses a neural network to predict likely program fragments — guides enumerative search toward promising candidates.

**Worked example — string transformation.** Given examples:

```
"john" → "John"     (capitalize first)
"hello world" → "Hello world"
"a" → "A"
```

Synthesize `capitalize(s) = toUpper(substring(s, 0, 1)) + substring(s, 1, len(s))` — the solver finds this by enumerating string operations and checking consistency with all examples.

## 10. Superoptimization: Finding Optimal Code

**Definition.** Given program `P` computing function `f`, find program `P'` with `⟦P⟧ = ⟦P'⟧` but lower cost (fewer instructions, faster execution).

**Techniques:**

- **Exhaustive search:** enumerate all programs of increasing size, check semantic equivalence — feasible for small functions.
- **Peephole optimization+:** extend local optimizations to larger windows.
- **Stochastic search:** genetic algorithms, simulated annealing over program space.
- **Equality saturation:** e-graphs represent equivalent expressions, extract optimal — used in compilers (Cranelift, Weld).

**Worked example — strength reduction.** Original:

```c
for (i = 0; i < n; i++) {
  a[i] = x * i;
}
```

Multiplication `x * i` each iteration — expensive. Superoptimizer finds:

```c
int prod = 0;
for (i = 0; i < n; i++) {
  a[i] = prod;
  prod += x;  // strength reduction: multiply → add
}
```

Semantically equivalent (for `i` starting at 0) but faster — replaces `n` multiplications with `n` additions.

## 11. Verified Compilation: The Correctness Theorem

**CompCert's main theorem** (Leroy 2006):

> For all C programs `p` and initial states `s`, if `p` has defined behavior in C semantics producing final state `s'`, then the compiled assembly program `⟦p⟧` executed from `s` produces a state `s''` that, when "decompiled" back to C-level abstractions, equals `s'`.

Formally: `∀ p s s'. C-semantics(p, s) = s' → ∃ s''. Asm-semantics(⟦p⟧, s) = s'' ∧ decompile(s'') = s'`.

**Proof strategy:**

1. **Forward simulation:** show each compilation step preserves behavior — source → Clight → Cminor → ... → assembly.
2. **Backward simulation:** for optimizations that reorder/eliminate code, show the optimized program simulates the original.
3. **Composition:** chain simulations through all passes — transitivity gives end-to-end correctness.

**Scope:** CompCert proves correctness for *defined behavior* — undefined behavior (null dereference, signed overflow) is outside the guarantee. This is the standard "don't prove garbage in, garbage out" approach.

## 12. Translation Validation vs. Verified Compilation

**Verified compilation** proves the *compiler* correct once — all programs compiled by it are correct. Expensive upfront, zero per-compilation cost.

**Translation validation** proves each *compilation* correct — check that this specific output implements this specific input. Cheaper per-compilation but requires validation infrastructure.

**Example — TVOC (Translation Validation of Optimizing Compilers):**

```
function validate(source, target) -> bool
    # Check: for all inputs, source and target produce same output
    # Method: symbolic execution + SMT solving
    vc := ∀ inputs. semantics(source, inputs) = semantics(target, inputs)
    return SMT.solve(vc)
```

For each optimization pass, TVOC generates a verification condition and checks it — catches miscompilation bugs without proving the whole compiler.

## 13. Proof-Producing Compilation

**Idea:** compiler generates a *proof* that the transformation is correct, alongside the code.

**CertiCoq** extracts a verified compiler from Coq — the compiler itself is a Coq function, and its correctness proof is a Coq theorem. When you compile a program, you get both the assembly and a machine-checkable proof that the assembly implements the source.

**Verified JIT** applies this to dynamic languages: compile bytecode → native code at runtime, generate proof that the JIT transformation is correct. Used in research JITs (not production) due to proof generation overhead.

## 14. Synthesis in Practice: Current Applications

**Programming assistants.** GitHub Copilot, Amazon CodeWhisperer — statistical synthesis from training data. Not formally verified, but practical: suggest likely code completions. The "specification" is implicit in the training corpus.

**API synthesis.** Given desired behavior ("read file, parse JSON, extract field"), synthesize API calls — used in data wrangling tools, notebook assistants.

**Test generation.** Synthesize test cases covering paths — combinatorial testing, fuzzing with structure. QuickCheck-style property-based testing generates inputs satisfying predicates.

**Hardware synthesis.** High-level synthesis (HLS) tools (Vivado, Catapult) compile C/C++/SystemC to RTL — not formally verified but widely used. Formal HLS verification is research-active.

**Program repair.** Given buggy program + spec, synthesize minimal fix — used in automated program repair (APR) tools.

## 15. Challenges and Limitations

- **Scalability.** Synthesis works for small programs — doesn't scale to millions of lines. The search space grows exponentially with program size.
- **Specification quality.** Garbage in, garbage out — if the spec is wrong, the synthesized program is wrong. Writing correct specs is as hard as writing correct code.
- **Search efficiency.** Exponential search space — need good heuristics, grammars, and pruning. Neural guidance helps but isn't reliable.
- **Verification cost.** Verified compilation is slower — CompCert is ~10-20% slower than GCC. Acceptable for critical systems, prohibitive for general use.
- **Expressiveness gap.** Synthesis grammars limit what programs can be generated — can't synthesize programs using constructs outside the grammar.

## 16. Exercises

1. **SyGuS encoding.** Encode "synthesize a function `f : Int → Int` such that `f(f(x)) = x`" as a SyGuS problem — what grammar and constraints?
2. **Superoptimization.** Find a superoptimized version of `y = x * 8` — what instruction sequence is optimal on x86?
3. **CompCert scope.** Why doesn't CompCert prove correctness for undefined behavior? What would break if it tried?
4. **Translation validation.** For the optimization `x * 2 → x << 1`, write the verification condition TVOC would check.
5. **Synthesis limits.** Why can't enumerative synthesis handle programs with loops? What technique extends it?

## 17. Further Reading

- Gulwani, "Dimensions in program synthesis" (POPL 2011) — synthesis taxonomy.
- Leroy, "Formal verification of a realistic compiler" (CACM 2009) — CompCert.
- Bansal & Aiken, "Automatic program synthesis: a survey" (2006) — synthesis survey.
- Solar-Lezama et al., "Combinatorial sketching for finite programs" (ASPLOS 2006) — sketching.
- Cummins et al., "Equality saturation: a new approach to optimization" (Pact 2021) — e-graphs.
- Lerner, "Blaming the client: responsibility tracking for the web" — synthesis meets security.

## 18. Synthesis Taxonomy: A Deeper Look

**What is synthesized?**

- **Functions:** input-output mappings — `f(x) = x + 1`.
- **Programs:** sequences of statements — loops, conditionals, function calls.
- **Types:** type annotations — `x : {Int | x > 0}`.
- **Tests:** test cases covering paths.
- **Policies:** access control rules, firewall rules.

**How is it specified?**

- **Logical formulas:** `∀x. f(x) > 0` — complete but hard to write.
- **Examples:** `(1,2), (2,4), (3,6)` — easy but incomplete (may overgeneralize).
- **Types:** `Nat → Nat` — partial specification (many functions satisfy).
- **Natural language:** "sort the list" — requires NLP, ambiguous.

**Search strategy:**

- **Enumerative:** try all programs of size `k` — complete for bounded size.
- **Stochastic:** random search, genetic algorithms — incomplete but scalable.
- **Constraint-based:** SMT/CP solving — complete for decidable fragments.
- **Neural:** learned guidance — heuristic, no guarantees.

**The synthesis sweet spot** is small, well-specified functions — string transformations, API sequences, test cases. For large programs, synthesis is a research problem, not a practical tool.

## 19. Verified Compilation: The Full Pipeline

CompCert's compilation pipeline has ~20 passes, each verified:

```
C source → Clight (C abstract syntax) → Cminor → Cmajor → Cshm →
RTlen → RTLgen → ... → PowerPC/ARM/x86 assembly
```

**Each pass** is a function `f : IR₁ → IR₂` with a correctness theorem: `∀ prog. semantics(prog) = semantics(f(prog))`. The theorems are proven in Coq — the kernel checks each proof.

**Key optimizations verified:**

- **Constant propagation:** `x = 5; y = x + 3` → `y = 8`.
- **Dead code elimination:** remove unreachable statements.
- **Register allocation:** assign variables to registers — proven to preserve semantics.
- **Instruction selection:** choose machine instructions — proven equivalent.

**The trusted base** is ~20,000 lines of Coq (the compiler + proofs) plus the Coq kernel (~10,000 lines of OCaml). Everything else — the C parser, the assembly printer — is untrusted but small.

## 20. CakeML: End-to-End ML Verification

CakeML verifies an ML compiler from source to machine code:

- **Source language:** ML with modules, exceptions, garbage collection.
- **Intermediate languages:** more expressive than CompCert's — supports higher-order functions, polymorphism.
- **Target:** multiple backends (x86, ARM, LLVM via a verified LLVM frontend).

**Key difference from CompCert:** CakeML proves *more* — it verifies the garbage collector, the runtime system, and the module system, not just the compiler passes. This is why CakeML is slower to develop but more complete.

## 21. Translation Validation: When Full Verification Is Too Expensive

**RVC (Regression Verification for Compilers)** checks that a compiler's output is correct for *this* compilation, not all compilations:

```
function validate(source, target) -> bool:
    # Symbolic execution of both programs
    sym_source := symbolicExecute(source)
    sym_target := symbolicExecute(target)
    # Check equivalence
    return SMT.check(∀ inputs. sym_source(inputs) = sym_target(inputs))
```

**Use case:** verify GCC/LLVM optimizations without proving the whole compiler. Each optimization pass is validated independently — catches miscompilation bugs that full verification would catch but at lower cost.

**Limitation:** doesn't prove the *compiler* correct — only that *this compilation* is correct. A compiler bug that produces wrong code for *all* inputs would pass validation if the bug is consistent.

## 22. The Synthesis-Verification Duality

Synthesis and verification are dual:

- **Verification:** given program `p` and spec `S`, prove `p` satisfies `S`.
- **Synthesis:** given spec `S`, find program `p` satisfying `S`.

**Synthesis as verification:** to synthesize `p`, enumerate candidates and *verify* each — synthesis is verification plus search.

**Verification as synthesis:** to verify `p`, synthesize a proof that `p` satisfies `S` — verification is synthesis in the proof space.

This duality explains why proof assistants and synthesis tools share infrastructure — both manipulate formal specifications and search for witnesses (programs or proofs).

## 23. Real-World Impact and Adoption

**Verified compilation in industry:**

- **CompCert:** used in avionics (DO-178C certification), industrial control, and security-critical systems. The French nuclear industry uses it for reactor control software.
- **CakeML:** research prototype — not yet industrial deployment but demonstrates feasibility.
- **seL4:** verified microkernel used in defense systems, medical devices, and aerospace — proof of functional correctness for ~10,000 lines of C.

**Synthesis in industry:**

- **Excel Flash Fill:** synthesizes string transformations from examples — used by millions daily.
- **GitHub Copilot:** statistical synthesis — billions of lines suggested, though not formally verified.
- **Amazon CodeWhisperer:** similar approach for AWS services.
- **Test generation:** QuickCheck-style synthesis used in Haskell, Erlang, Rust — property-based testing generates inputs satisfying predicates.

**The gap:** formal synthesis (with correctness guarantees) remains research-grade; statistical synthesis (Copilot) is practical but unverified. The bridge — verified synthesis with ML guidance — is active research.

## 24. Future Directions

- **Neural-guided synthesis:** use learned models to guide formal synthesis — combine the efficiency of ML with the guarantees of verification.
- **Verified ML:** prove correctness of machine learning models — neural network verification is emerging (Reluplex, Marabou).
- **End-to-end verification:** from spec → synthesis → compilation → execution — the ultimate goal of formal methods.
- **Scalable proof assistants:** faster kernels, better automation, larger libraries — making verification practical for larger systems.
- **Certified AI:** verify that AI systems behave correctly — safety cases for autonomous vehicles, medical AI.

The trajectory is toward *verified everything*: verified compilers, verified kernels, verified protocols, and eventually verified AI systems. Each step is expensive but the cumulative effect is software that is correct by construction rather than correct by testing — a fundamentally different engineering paradigm.

## 25. Case Study: CompCert in Detail

CompCert is the most successful verified compiler — used in production for safety-critical systems.

**Architecture:** ~100,000 lines of Coq — the compiler is written in Coq, proofs are Coq theorems, and the extracted OCaml code inherits the guarantees.

**Correctness theorem:** For all defined C programs, the generated assembly is semantically equivalent to the C source. Undefined behavior is outside the guarantee.

**Performance:** ~10-20% slower than GCC -O2 — acceptable for avionics (DO-178C) where correctness trumps speed.

**Adoption:** Used in Airbus A380 flight control software, French nuclear reactors, and industrial control systems. The cost of verification (~6 person-years) is justified by the catastrophic cost of bugs.

**Limitations:** Doesn't support all of C — no variable-length arrays, limited floating-point, no full C11. The subset is sufficient for embedded/avionics code but not general-purpose software.
