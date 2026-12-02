---
id: comp-semantic-analysis
title: "Semantic Analysis and Type Checking: From Syntax to Meaning"
domain: compilers_and_interpreters
subdomain: front_end
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Treatise on semantic analysis: symbol tables, scope resolution, name binding, type checking (Hindley-Milner, subtyping, constraint solving), and the translation from syntactically correct programs to semantically meaningful IR. Covers attribute grammars, two-pass analysis, and practical implementations in clang and rustc."
keywords: [semantic-analysis, type-checking, symbol-table, scope-resolution, hindley-milner, attribute-grammar]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Aho, Lam, Sethi, Ullman — Compilers: Principles, Techniques, and Tools (Ch. 6-8)"
  - "Pierce — Types and Programming Languages"
  - "Clang documentation"
evidence_class: mathematically_proven
related: [comp-abstract-syntax-trees, pl-type-inference, comp-intermediate-representations]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/06_semantic_analysis_and_type_checking.md
document_type: document
last_reviewed: 2026-11-25
---

# Semantic Analysis and Type Checking: From Syntax to Meaning

## 1. The role of semantic analysis

**Semantic analysis** checks that a syntactically correct program is meaningful. It answers questions syntax cannot:

- Are all identifiers declared?
- Are types compatible?
- Are operations legal for their operands?
- Do control flow and data flow make sense?

The output is a **typed AST** or **annotated AST** with resolved names, types, and scopes — ready for IR generation.

## 2. Symbol tables and scope resolution

**Symbol tables** map names to declarations. **Scope resolution** determines which declaration a name refers to.

### Scope types

- **Lexical scope**: name visible in the block where declared and nested blocks (C, Python).
- **Dynamic scope**: name visible in the call stack (some Lisps, shell).
- **Global scope**: name visible everywhere.

### Implementation

- **Hash tables**: map names to symbol entries.
- **Scope stack**: push/pop scopes as parser enters/exits blocks.
- **Symbol attributes**: type, storage class, linkage, location.

## 3. Type checking

**Type checking** verifies that operations are applied to compatible types. Approaches:

### Syntactic type checking

Simple checks: `int + int` is OK, `int + string` is error. Used in C, Java.

### Hindley-Milner type inference

Used in ML, Haskell. Infers types via unification. See treatise 04 for details.

### Subtyping and constraint solving

Languages with subtyping (Java, C#, Scala) use **constraint solvers** to check type compatibility. Constraints like `T <: U` (T is subtype of U) are solved via unification or subtyping algorithms.

## 4. Attribute grammars

**Attribute grammars** extend CFGs with **attributes** (semantic values) attached to grammar symbols. Attributes are computed via **semantic rules**:

```
E → E + T    { E.type = E.type + T.type }
```

This formalizes semantic analysis as a tree traversal that computes attributes bottom-up or top-down.

## 5. Two-pass vs. multi-pass analysis

### Two-pass compilers

- **Pass 1**: parse + build symbol table.
- **Pass 2**: type check + generate code.

Simple but limited — can't handle forward references or complex dependencies.

### Multi-pass compilers

- **Pass 1**: parse, build AST.
- **Pass 2**: semantic analysis (type checking, scope resolution).
- **Pass 3**: IR generation.
- **Pass 4+**: optimization, code generation.

Modern compilers use multiple passes for modularity and error recovery.

## 6. Practical implementations

### Clang (C/C++)

Clang performs semantic analysis during parsing (syntactic) and in separate passes (semantic). It uses:

- **ASTContext**: manages AST nodes and types.
- **Sema**: semantic analyzer for type checking, overload resolution.
- **DeclContext**: scope management.

### rustc (Rust)

Rust's semantic analysis is extensive:

- **Name resolution**: resolve paths to definitions.
- **Type checking**: Hindley-Milner-like inference with traits.
- **Borrow checking**: ownership and lifetime analysis.
- **Trait resolution**: solve trait bounds.

### javac (Java)

Java's semantic analysis includes:

- **Type checking**: verify type compatibility.
- **Definite assignment**: ensure variables initialized before use.
- **Exception checking**: verify checked exceptions handled.
- **Generics**: type erasure and bounds checking.

## 7. Error reporting

Semantic analysis produces **semantic errors**:

- **Undeclared identifiers**: `x` not declared.
- **Type mismatches**: `int + string`.
- **Duplicate declarations**: `int x; int x;` in same scope.
- **Invalid operations**: assignment to `const`.

Modern compilers produce detailed diagnostics with suggestions and source locations.

## 9a. Type checking algorithms in depth

### Syntactic type checking

Simple checks: `int + int` is OK, `int + string` is error. Used in C, Java.

### Hindley-Milner type inference

Used in ML, Haskell. Infers types via unification. See treatise 04 for details.

### Subtyping and constraint solving

Languages with subtyping (Java, C#, Scala) use **constraint solvers** to check type compatibility. Constraints like `T <: U` (T is subtype of U) are solved via unification or subtyping algorithms.

## 9b. Scope resolution in depth

### Lexical scope

Name visible in the block where declared and nested blocks:

```c
int x = 1;
{
    int x = 2;  // shadows outer x
    printf("%d\n", x);  // prints 2
}
printf("%d\n", x);  // prints 1
```

### Dynamic scope

Name visible in the call stack:

```lisp
(defvar *x* 1)
(defun f () (print *x*))
(defun g () (let ((*x* 2)) (f)))  ; prints 2 in dynamic scope
```

### Global scope

Name visible everywhere:

```c
int global;
void f() { global = 1; }
```

## 9c. Attribute grammars in depth

**Attribute grammars** extend CFGs with **attributes** (semantic values) attached to grammar symbols. Attributes are computed via **semantic rules**:

```
E → E + T    { E.type = E.type + T.type }
```

This formalizes semantic analysis as a tree traversal that computes attributes bottom-up or top-down.

## 9d. Practical semantic analysis

### Clang (C/C++)

Clang performs semantic analysis during parsing (syntactic) and in separate passes (semantic). It uses:

- **ASTContext**: manages AST nodes and types.
- **Sema**: semantic analyzer for type checking, overload resolution.
- **DeclContext**: scope management.

### rustc (Rust)

Rust's semantic analysis is extensive:

- **Name resolution**: resolve paths to definitions.
- **Type checking**: Hindley-Milner-like inference with traits.
- **Borrow checking**: ownership and lifetime analysis.
- **Trait resolution**: solve trait bounds.

### javac (Java)

Java's semantic analysis includes:

- **Type checking**: verify type compatibility.
- **Definite assignment**: ensure variables initialized before use.
- **Exception checking**: verify checked exceptions handled.
- **Generics**: type erasure and bounds checking.

## 11. Hindley-Milner inference: a worked example

Hindley-Milner (HM) type inference, used in ML and Haskell, deduces types without annotations via **unification**. The algorithm maintains a set of type variables and equality constraints.

**Types**: `τ ::= α | int | bool | τ → τ | τ list | τ * τ` where α is a type variable.

**Unification** `unify(τ₁, τ₂)` returns a substitution or fails:

- `unify(α, τ)` binds α := τ (occurs check rejects `α := τ→α` to prevent infinite types like `α = α→α`).
- `unify(τ₁→τ₂, τ₃→τ₄)` = unify τ₁~τ₃, τ₂~τ₄.
- `unify(τ₁ list, τ₂ list)` = unify τ₁~τ₂.
- Mismatched constructors → type error.

**Worked example**: infer the type of `λf. λx. f (f x)`.

1. `f : α`, `x : β`. Constraint from `f x`: `α = β → γ` for fresh γ.
2. `f (f x)`: inner `f x : γ`; outer `f` applied to γ requires `α = γ → δ`. Combined with `α = β → γ`: unify gives `γ = β → γ`... actually `α = β → γ` and `α = γ → δ` ⇒ `β → γ = γ → δ` ⇒ β = γ and γ = δ. Then γ = β = δ, and `α = γ → γ`.
3. Result: `f : (γ→γ) → γ → γ`, i.e., `((γ→γ) → γ → γ)` — f takes an endofunction and a value, applies it twice. No annotation needed; the algorithm found the most general type.

**Principal types**: HM guarantees that if a type exists, it finds the *most general* one (every other valid type is an instance). This is why `map : (α→β) → α list → β list` works for all types.

## 12. Type systems: a taxonomy

| System | Checking | Inference | Example languages |
|---|---|---|---|
| Simply typed | Explicit annotations | None | Early ML, teaching languages |
| HM (parametric) | Implicit | Full (let-generalized) | ML, Haskell (restricted), OCaml |
| System F (polymorphic) | Explicit ∀ | Limited | Haskell (impredicative-ish via newtypes) |
| Subtyping (OO) | Partial | Constraint-based | Java, C#, Scala |
| Gradual | Mixed static/dynamic | Partial | TypeScript, Python+types |
| Dependent | Types depend on values | Full | Agda, Idris, Coq |
| Refinement | Predicates on types | SMT-based | Liquid Haskell, F* |

Each trades expressiveness against decidability: full dependent-type checking is undecidable in general (type checking in System U is equivalent to halting), so practical systems restrict quantification or use heuristics.

## 13. Attribute grammars: a complete example

An attribute grammar annotates CFG symbols with **synthesized** (bottom-up, computed from children) and **inherited** (top-down, passed from parents) attributes.

Grammar and rules for a tiny declaration language:

```
Decl → type id ';'          { Decl.sym = enter(id.lexeme, type.val) }
type → 'int'                { type.val = Int }
      | 'bool'              { type.val = Bool }
```

Evaluation order: the tree is traversed; synthesized attributes of children are computed before parents (post-order); inherited attributes flow down before children are evaluated. This dual-direction flow is what makes attribute grammars Turing-complete in principle — powerful enough to model any context-sensitive check (this is both their appeal and their danger: you can accidentally encode undecidable analyses).

**L- vs S-attributed**: restricting each symbol to at most one inherited and one synthesized attribute keeps evaluation single-pass and predictable — the design choice most practical systems make.

## 14. Name resolution beyond lexical scope

Real languages complicate scope resolution:

- **Namespaces/modules**: C++ `std::vector`, Rust `crate::foo::bar`, Java packages — resolution is qualified path lookup across module trees.
- **Overloading**: one name maps to many declarations; resolution picks by arity, types, and context (compile-time) or runtime dispatch (virtual methods).
- **Import/shadowing chains**: `using namespace`, `use`, glob imports — the resolver must define precedence when multiple imports provide the same name.
- **Macros/hygiene**: syntactic macros (C preprocessor) operate before name resolution and famously lack hygiene; Rust's `macro_rules!` and procedural macros track spans to preserve hygiene.
- **Two-phase lookup** (C++ templates): dependent names aren't resolved until instantiation — a notorious source of "most vexing parse"-adjacent errors.

## 15. Semantic checks beyond types

Type checking is necessary but not sufficient; compilers also verify:

- **Definite assignment/initialization**: Java and C# require provable initialization before use — a forward dataflow analysis over the CFG.
- **Exception safety**: Java requires checked exceptions be caught or declared; Rust encodes this in the type system via `Result`.
- **Effect systems**: uniqueness/linearity (Rust ownership, linear types), purity, IO effects (Koka, Unison) — tracked as type-level or effect-level annotations.
- **Borrow checking** (Rust): not a type check per se but a flow-sensitive ownership analysis ensuring no dangling references — implemented as a dedicated MIR pass after type checking.
- **Termination**: generally undecidable, but some systems check structural descent (Coq's termination checker, Agda's productivity checker).

## 16. Error diagnostics as a semantic-analysis product

The quality of semantic errors often distinguishes great compilers. Techniques:

- **Note/fix-it infrastructure**: LLVM diagnostics carry source ranges, child notes ("candidate function here"), and machine-applicable fix-its.
- **Type mismatch rendering**: rustc's "expected X, found Y" with a side-by-side type diff; Clang's template backtraces showing instantiation chains.
- **Error recovery in Sema**: clang's `Sema::Recover` continues after errors to report more issues; rustc uses `rustc_errors` with delayed bugs vs. hard errors.
- **Suppression**: `#[allow(dead_code)]`, `-Wno-unused` — diagnostics must be controllable per-site for large codebases.

## 17. Overload resolution and generic checking

When multiple declarations share a name, semantic analysis must choose:

- **Overloading** (C++, Java, C#): candidates filtered by arity, then by convertibility of argument types to parameter types. C++ uses a partial ordering of implicit conversion sequences; Java picks the "most specific" applicable method, with phase ordering (no boxing → boxing allowed → varargs). Ambiguity is an error, not a guess.
- **Generics**: Java erases type parameters at compile time (`List<String>` and `List<Integer>` share bytecode) — type safety is enforced at compile time, casts inserted at use sites. C++ and Rust monomorphize (generate per-instantiation code), trading code size for performance and keeping full type info.
- **Type inference limits**: HM inference is decidable and fast, but real languages add features that break it — subtyping (needs constraint solving), GADTs (type equality constraints), associated types (Rust traits, Haskell type families). Each addition moves checking from unification toward constraint solving, which is NP-hard in general; practical systems restrict expressiveness to stay decidable.
- **The value restriction** (ML/Haskell): `let x = ref [] in ...` — generalization of mutable values is unsound; the value restriction only generalizes syntactic values, not arbitrary expressions.

## 18. Semantic analysis performance

Semantic analysis is often the slowest front-end phase for large codebases:

- **Clang**: a single TU's Sema can take seconds on template-heavy code; modules (C++20) and precompiled preambles (`-include-pch`) amortize this.
- **rustc**: type checking + borrow checking is parallelized across codegen units in newer versions; incremental compilation caches query results (the query system memoizes `type_of`, `borrow_check`, etc. per DefId).
- **javac**: attribution and flow analysis are per-class; annotation processing adds a whole extra phase.

Techniques: laziness (only check what's used), caching (query systems), parallelism (per-module or per-function), and speculative checks with rollback (clang's template instantiation).

## 19. Two-phase name lookup and C++'s most vexing parse

C++ famously resolves names in two phases: at template *definition* time, non-dependent names are looked up; at *instantiation* time, dependent names are resolved in the context of the template arguments. This enables generic programming but creates the **most vexing parse**:

```cpp
Foo bar(Baz());   // is this a variable declaration or a function declaration?
```

It parses as a function declaration `bar` returning `Foo` taking a function pointer `Baz(*)()` — a consequence of maximal munch and C++'s uniform declaration syntax. Workarounds (`Foo bar{Baz()};`, extra parens, `auto`) exist but illustrate how grammar and name resolution interact to produce surprising semantics.

More broadly, **two-phase lookup** means a name that's valid at definition time can fail at instantiation — producing errors that point at the *use site* of the template rather than the definition, a perennial source of confusing diagnostics in template-heavy codebases.

## 20. Semantic actions vs. separate passes

Two architectures for semantic analysis:

- **Syntax-directed (attribute grammars / yacc actions)**: semantic checks embedded in parser actions — single pass, fast, but fragile: error recovery in the parser can leave the symbol table inconsistent.
- **Separate pass over AST**: parser produces a pure syntax tree; a dedicated Sema pass walks it with full error recovery. This is the modern approach (Clang's Sema, rustc's multiple analysis passes) because it decouples syntax errors from semantic errors and enables re-analysis (e.g., re-typecheck after an IDE edit without reparsing).

The trend is clearly toward separation: parsing is cheap and total; semantic analysis is expensive, incremental, and query-based. Modern compilers treat Sema as a set of memoized queries over the AST rather than a monolithic pass.

## 21. Formal semantics: what "correct" means

Semantic analysis has a formal counterpart in **program semantics**: a function ⟦·⟧ mapping programs to mathematical objects (denotations). Type systems can be proven **sound** — if a program type-checks, its semantics is defined (no stuck states). The HM system's soundness proof (Milner, 1978) shows that well-typed terms never get stuck; this is the theoretical foundation for trusting type checkers.

Practical compilers rarely prove soundness, but the discipline matters: every semantic check corresponds to a class of runtime errors it eliminates. Java's null-check elimination, Rust's borrow checker, and Haskell's purity are all type-system-enforced guarantees — the compiler's semantic analysis *is* the proof that certain bad programs can't run. This perspective also clarifies why "just add a runtime check" is often the wrong answer: moving a guarantee from compile time to runtime trades a one-time proof for a per-execution cost and a new failure mode.

## 22. Subtyping and variance

Object-oriented languages add **subtyping**: `Dog <: Animal` means a `Dog` can be used wherever an `Animal` is expected. This breaks HM's simple unification — now the checker must solve constraints like `List<Dog> <: List<Animal>`.

**Variance** controls whether generic containers preserve subtyping:

- **Covariant** (`List<+T>` in Kotlin/Scala): `List<Dog> <: List<Animal>` — safe for immutable/read-only containers.
- **Contravariant** (`Consumer<-T>`): `Consumer<Animal> <: Consumer<Dog>` — safe for write-only consumers.
- **Invariant** (Java's `List<T>`): neither — prevents unsoundness but forces casts and wildcards (`List<? extends Animal>`).

Java's wildcards are an explicit encoding of variance: `? extends T` is covariant use-site, `? super T` contravariant. Scala/Kotlin bake variance into the declaration site, which is cleaner but requires the type system to track variance annotations through the whole hierarchy. Rust avoids subtyping for generics entirely — it uses **trait bounds** and lifetimes instead, sidestepping variance puzzles at the cost of more upfront annotation.

The deeper lesson: subtyping and parametric polymorphism don't mix cleanly. HM works because types are either concrete or universally quantified — no partial order. Adding `Dog <: Animal` forces the checker from unification to constraint solving with a lattice of type relationships, and every practical OO type system is a compromise between expressiveness and decidability.

## 23. Exercises and further reading

1. Run the HM algorithm on `λx. λy. x y` and on `λf. f f` — the latter should fail the occurs check; explain why.
2. Design an attribute grammar (or pseudocode traversal) computing the set of free variables of an expression AST.
3. Explain the difference between lexical and dynamic scope using a concrete program where they disagree; which does Python use, and why do its closures sometimes surprise?
4. Java's definite-assignment rule rejects `int x; if (b) x = 1; print(x);` — formalize the dataflow analysis that decides this, including how it handles `try`/`catch`/`finally` and short-circuit operators.
5. Further reading: Pierce, *Types and Programming Languages*; Nielson & Nielson, *Semantics with Applications*; the rustc dev guide on type checking, borrow checking, trait resolution, and incremental query-based compilation; Pierce's *Advanced Topics in Types and Programming Languages* for System F, subtyping, and beyond; the rustc-dev-guide and Go compiler documentation for practical implementations of name resolution, type checking, and incremental compilation.

## 24. Summary

Semantic analysis transforms syntactically correct programs into semantically meaningful ones. It resolves names, checks types, and verifies program correctness. Understanding symbol tables, scope resolution, and type checking is essential for compiler implementers.
