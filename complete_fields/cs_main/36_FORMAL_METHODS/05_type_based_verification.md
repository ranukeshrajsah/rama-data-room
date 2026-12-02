---
id: fm-005
title: "Type-Based Verification: Dependent Types, Refinement, and Liquid Types"
domain: formal_methods
subdomain: type_verification
abstract: "Verification through types: dependent types and their role in program verification, refinement types for subtyping with predicates, liquid types (predicate refinement with inference), gradual typing, and the spectrum from simple type systems to full dependent type theory."
keywords: [dependent types, refinement types, liquid types, gradual typing, type system, subtyping, verification]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Pierce — Types and Programming Languages", "Xi & Pfenning refinement types", "Rondon et al. liquid types", "Tobin-Hochstadt & Felleisen gradual typing"]
evidence_class: mathematically_proven
related: [fm-004, fm-002]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/36_FORMAL_METHODS/05_type_based_verification.md
document_type: document
last_reviewed: 2026-11-25
---

# Type-Based Verification

Type systems can do more than prevent crashes — they can verify program correctness. This treatise covers the spectrum from simple types to dependent types.


## 1. Simple Type Systems

The foundation:

- **Types classify values**: `Int`, `Bool`, `String`, `List A`.
- **Type checking**: verify program respects type rules — prevents type errors at compile time.
- **Guarantees**: memory safety (no invalid accesses), basic correctness (operations applied to correct types).
- **Limitations**: can't express value-dependent properties — `List Int` doesn't guarantee non-empty or sorted.

## 2. Refinement Types

Extend types with predicates:

- **Syntax**: `{x : Int | x > 0}` — integer x satisfying predicate x > 0.
- **Subtyping**: `{x | x > 5}` <: `{x | x > 0}` — stronger predicate is subtype of weaker.
- **Verification**: type checker proves predicates hold — value-dependent correctness.

**Example**: function `divide(x : {Int | x ≠ 0}, y : {Int | x % y = 0}) : {Int | result * y = x}` — verified division without runtime checks.

**Challenges**: predicate validity undecidable in general — restrict to decidable fragments (linear arithmetic, uninterpreted functions).

## 3. Liquid Types

Rondon et al. (2008) — refinement types with automatic inference:

- **Key insight**: infer refinement predicates automatically — programmer doesn't annotate.
- **Liquid types**: refinement types where predicates are drawn from a decidable logic (linear arithmetic, congruence closure).
- **Implementation**: ML, Haskell, JFlow — verify array bounds, null checks, simple invariants automatically.
- **Trade-off**: less expressive than full dependent types but fully automatic.

## 4. Dependent Types

Types depend on values — the most expressive type system:

- **Example**: `Vec A n` — vector of length n; `n : Nat` is a value.
- **Dependent function**: `(n : Nat) → Vec A n → Vec A n` — function works for all lengths.
- **Proof relevance**: proofs are first-class — type `P` can be proved by providing proof term.
- **Curry-Howard**: propositions as types, proofs as programs — type checking = proof checking.

**Languages**: Agda, Idris, Coq, Lean, F* — full dependent type theory.

**Verification power**: express arbitrary mathematical properties — `sort : (n : Nat) → Vec A n → {v : Vec A n | isSorted v}` — verified sorting function.

**Cost**: requires manual proof annotations — steep learning curve, proof effort.

## 5. Gradual Typing

Blends static and dynamic typing — pragmatism for migration:

- **Gradual types**: `?` (unknown type) — statically checked where possible, dynamically where needed.
- **Siek & Taha (2006)**: formal semantics for gradual typing — soundness guarantees.
- **Use case**: migrate legacy code — add types incrementally without rewriting.
- **Languages**: TypeScript, Racket, Typed Racket.

## 6. Session Types

Types for communication protocols:

- **Linear types**: resources used exactly once — no use-after-free, no double-free.
- **Session types**: protocol as type — `send(int).recv(string).end` — verify message ordering, prevent deadlocks.
- **Multiparty session types**: global protocol specification — verify distributed systems.
- **Languages**: Rust ownership (linear types), Go channels (partial session types), F* session types.

## 7. The Spectrum

| Type System | Expressiveness | Automation | Example |
|---|---|---|---|
| Simple | Low | Full | Java, C# |
| Refinement | Medium | Partial | Liquid Haskell |
| Dependent | High | Manual | Agda, Idris |
| Gradual | Variable | Partial | TypeScript |

Trade-off: more expressive types = more verification power but less automation and higher burden.

## 8. Applications

- **Rust**: ownership/borrow checker — memory safety without GC — type system prevents data races, use-after-free.
- **F***: dependently typed language for verified software — miTLS, HACL* crypto.
- **Liquid Haskell**: refinement types for Haskell — verify bounds, termination.
- **Idris**: dependent types with elaborator — programming with proof assistants.
- **Scala Dotty**: path-dependent types, match types — approaching dependent types.

## 9. Summary

Type-based verification spans simple types (memory safety) through refinement types (predicate-checked values) to dependent types (arbitrary mathematical properties). Liquid types automate refinement inference; gradual typing enables incremental adoption; session types verify protocols. The trade-off is expressiveness vs. automation — more powerful types verify more but require more manual effort. Rust demonstrates that sophisticated type systems can provide strong guarantees (memory safety, no data races) with practical usability.

## 10. Formal Type System Definitions

To reason precisely about what types guarantee, we need formal definitions.

**Definition (Typing judgment).** A typing judgment `Γ ⊢ e : T` means "expression `e` has type `T` under context `Γ`" where `Γ` maps variables to types. The type system is defined by inference rules:

```
───────── (Var)         ───────── (Int)
Γ, x:A ⊢ x : A          Γ ⊢ n : Int

Γ ⊢ e₁ : A → B    Γ ⊢ e₂ : A
───────────────────────────── (App)
Γ ⊢ e₁ e₂ : B

Γ, x:A ⊢ e : B
───────────────── (Abs)
Γ ⊢ λx:A. e : A → B
```

**Definition (Type soundness).** A type system is *sound* if `⊢ e : T` implies `e` has no type errors at runtime — i.e., evaluation never gets stuck on a type mismatch. Formally: if `⊢ e : T` and `e →* v`, then `v` is a value of type `T` (subject to the type's dynamic semantics).

**Theorem (Progress + Preservation).** For simply-typed lambda calculus: if `⊢ e : T` then either `e` is a value or `e → e'` for some `e'` with `⊢ e' : T`. This pair of theorems proves type soundness — well-typed programs don't get stuck.

## 11. Refinement Types: Formal Semantics

**Definition (Refinement type).** A refinement type `{x : B | P(x)}` denotes the set of values `v` of base type `B` satisfying predicate `P(v)`. The denotation is `⟦{x:B|P}⟧ = {v ∈ ⟦B⟧ : P(v)}`.

**Subtyping rule for refinements:**

```
∀x:B. P(x) → Q(x)
─────────────────────
{x : B | P(x)} <: {x : B | Q(x)}
```

The premise requires proving the implication — this is where SMT solvers enter. For decidable predicate logics (linear arithmetic, uninterpreted functions with congruence), the check is automatic.

**Worked example.** Consider:

```fstar
let safe_div (x : int{pos}) (y : int{nonzero}) : int{res: res * y = x} =
  x / y
```

The type checker must verify:
1. `x : pos` implies `x > 0` (precondition for division safety).
2. `y : nonzero` implies `y ≠ 0` (no division by zero).
3. The result `res` satisfies `res * y = x` — for integer division this is only true when `x % y = 0`; the type must be refined to `{res : int | res * y ≤ x < (res+1)*y}` for truncation semantics, or the function must require divisibility.

This shows refinement types don't eliminate the need for careful specification — they make the specification *checkable*.

## 12. Liquid Types: Inference Algorithm

**Liquid types** (Rondon, Kawaguchi, Jhala 2008) infer refinement predicates automatically. The key restriction: predicates must come from a *liquid* logic — a decidable fragment like:

- Linear arithmetic over integers/reals (`x + y ≤ z`, `x ≥ 0`)
- Uninterpreted functions with congruence closure (`f(x) = f(y)` when `x = y`)
- Boolean combinations of the above

**Inference procedure:**

1. **Template generation:** For each function, generate candidate refinement predicates from a fixed template (e.g., `x ≥ 0`, `x ≤ n`, `x < length(a)`).
2. **Constraint solving:** Type-check the program, generating constraints on the template variables — e.g., "for `a[i]` to be safe, need `0 ≤ i < length(a)`".
3. **Predicate inference:** Solve the constraints to find which template instantiations hold — using SMT or abstract interpretation.
4. **Verification:** Check inferred refinements are strong enough for safety — emit warnings/errors if not.

**Example.** For `let sum = ref 0 in for i = 0 to n-1 do sum := !sum + a.(i) done`, liquid type inference derives:
- Loop invariant: `0 ≤ i ≤ n ∧ sum = Σ_{j<i} a[j]`
- Array access safe: `0 ≤ i < n` (from loop bound)

The programmer writes no annotations — the system infers and verifies automatically. This is the "liquid" promise: verification without proof effort, at the cost of limited expressiveness.

## 13. Gradual Typing: Formal Semantics

**Definition (Gradual type).** A gradual type `G` is either a static type `T` or the dynamic type `?` (unknown). The consistency relation `G ~ T` means "G could be T" — `? ~ T` for all `T`, `T ~ T` by reflexivity.

**Cast insertion.** When a value of gradual type `G₁` flows to expected type `G₂`, the compiler inserts a *cast* if `G₁ ≁ G₂`:

- `⟨T⟩e` — checked cast: verify `e` has type `T` at runtime, fail if not.
- `⟨T?⟩e` — unchecked cast: trust the type, no runtime check (unsafe but fast).

**Blame calculus.** The formal semantics tracks *blame* — which party is responsible for a type error. Positive blame: the producer of a wrongly-typed value. Negative blame: the consumer who expected the wrong type. This enables precise error reporting in gradually-typed languages.

**Theorem (Siek & Taha 2006).** Gradual typing is *sound*: well-typed programs don't have type errors that escape to runtime — casts either succeed or raise blame. The type system is *gradual*: fully static programs get full static guarantees; fully dynamic programs (`?` everywhere) get dynamic semantics.

## 14. Session Types: Protocol as Types

**Definition (Session type).** A session type describes a communication protocol:

```
S ::= end                          -- protocol complete
    | !T.S                         -- send T, continue as S
    | ?T.S                         -- receive T, continue as S
    | S₁ ⊕ S₂                      -- choose S₁ or S₂ (internal choice)
    | S₁ & S₂                      -- offer S₁ or S₂ (external choice)
    | μX. S                        -- recursive type
```

**Duality.** Two endpoints of a session must have *dual* types — sends match receives, choices match offers:

```
dual(!T.S) = ?T.dual(S)
dual(?T.S) = !T.dual(S)
dual(S₁ ⊕ S₂) = dual(S₁) & dual(S₂)
dual(S₁ & S₂) = dual(S₁) ⊕ dual(S₂)
dual(end) = end
```

**Type checking** ensures the two endpoints' types are dual — preventing protocol violations (sending when partner expects receive, choosing when partner didn't offer).

**Worked example.** A client-server protocol:

```
Client: !Request.?Response.end
Server: ?Request.!Response.end
```

These are dual — `dual(!Request.?Response.end) = ?Request.!Response.end`. The type checker verifies the pairing; a bug like client sending `!Request.!Extra` would fail duality.

**Multiparty session types** extend this to `n` participants with a *global type* projecting to local types — verifying distributed protocols (choreographies) rather than just pairwise interactions.

## 15. Linear and Affine Types

**Linear types** require every value used *exactly once* — no duplication, no discarding. This prevents:

- **Use-after-free:** can't use a resource after consuming it.
- **Memory leaks:** can't forget to free a resource.
- **Double-free:** can't free twice.

**Affine types** relax to *at most once* — allows discarding but not duplication. Rust's ownership is affine (you can `drop` a value); Haskell's linear types are strictly linear.

**Substructural rules:** Linear logic removes the structural rules of weakening (discard) and contraction (duplicate) from sequent calculus — the logical foundation for resource-sensitive types.

## 16. The Verification Spectrum Revisited

| Level | What types verify | Automation | Example languages |
|---|---|---|---|
| Simple | Type safety, memory safety | Full | Java, C#, Go |
| Refinement | Value predicates, bounds | Partial (SMT) | Liquid Haskell, F* |
| Dependent | Arbitrary math properties | Manual | Agda, Idris, Lean |
| Session | Protocol correctness | Partial | Rust channels, Go, F* |
| Linear | Resource safety | Full | Rust, Clean, Koka |

The practical sweet spot for most systems is **refinement + session + linear** — enough to catch real bugs (bounds violations, protocol errors, memory errors) without the proof burden of full dependent types.

## 17. Exercises

1. **Refinement subtyping.** Prove `{x : Int | x > 10} <: {x : Int | x > 0}` in the refinement type system.
2. **Liquid inference.** For `a[i]` where `a : int array` and `0 ≤ i < Array.length a`, what refinement does liquid type inference need on `i`?
3. **Session duality.** Write the dual of `?int.(!string.end ⊕ !bool.end)` and verify it's well-formed.
4. **Gradual typing.** In TypeScript, `let x: number = "hello" as any` compiles — where does blame lie? What does the blame calculus assign?
5. **Linear types.** In a linear type system, can you write `let x = file in read x; close x`? What about `read x; read x`?

## 18. Further Reading

- Pierce, *Types and Programming Languages* (2002) — the standard type theory textbook.
- Xi & Pfenning, "Dependent types for program refinement" (PLDI 1998) — refinement types foundation.
- Rondon, Kawaguchi & Jhala, "Liquid types" (PLDI 2008) — automated refinement inference.
- Siek & Taha, "Gradual typing for functional languages" (Scheme 2006) — gradual typing semantics.
- Honda, Vasconcelos & Kubo, "Language primitives and type disciplines for structured communication-based programming" (ESOP 1998) — session types.
- Wadler, "Linear types can change the world!" (1990) — linear logic and types.

## 19. Dependent Types: The Full Picture

**Definition (Dependent function type).** `Π(x:A). B(x)` is the type of functions that, given `a : A`, return a value of type `B(a)` — the result type *depends on the input value*. Example: `Π(n:Nat). Vec A n → Vec A n` for `map`/`reverse`.

**Definition (Dependent pair type).** `Σ(x:A). B(x)` packages a value `a : A` with a proof/value of `B(a)` — the type of "there exists an `a` such that `B(a)`". Example: `Σ(n:Nat). Vec A n` is a vector bundled with its length proof.

**Curry-Howard for dependent types:**

| Logic | Type theory |
|---|---|
| `∀x:A. P(x)` | `Π(x:A). P(x)` — dependent function |
| `∃x:A. P(x)` | `Σ(x:A). P(x)` — dependent pair |
| `P ∧ Q` | `P × Q` — product |
| `P ∨ Q` | `P + Q` — sum |
| `P → Q` | `P → Q` — function |
| `True` | `Unit` |
| `False` | `Empty` |

**Normalization and canonicity.** A major theorem in type theory: every well-typed term has a unique normal form (βη-long normal form). This gives *decidability of type checking* — the type checker always terminates. Dependent type theories with general recursion sacrifice this (Agda has `postulate` for escape hatches).

## 20. Subtyping and Coercions

**Width subtyping:** `{x,y} <: {x}` — a record with more fields is a subtype of one with fewer (structural subtyping, as in TypeScript interfaces).

**Depth subtyping:** `List<Cat> <: List<Animal>` fails (invariant generics) but `Array<Cat> <: Array<Animal>` succeeds in some languages (covariant arrays) — unsound if arrays are mutable, which is why Java's arrays are famously unsound (`ArrayStoreException` at runtime).

**Coercions vs. subtyping:** A *coercion* is an implicit function inserted by the compiler — `Int → Float` in most languages. Subtyping is *not* a function — it's a static relation with no runtime cost. Mixing them up causes bugs: `null` is a subtype of every reference type in Java, enabling `NullPointerException`.

## 21. Type Inference: Hindley-Milner and Beyond

**Hindley-Milner (HM)** infers types for simply-typed lambda calculus with let-polymorphism:

- **Algorithm W:** constraint-based inference — generate type constraints, solve via unification.
- **Principal types:** every expression has a most general type — if any type works, HM finds it.
- **Let-polymorphism:** `let id = λx.x in (id 1, id true)` — `id` gets type `∀α. α → α`, instantiated at each use.

**Beyond HM:**

- **HM + references:** requires value restriction (only generalize syntactic values) — Standard ML.
- **HM + subtyping:** bounded quantification — adds `∀α<:T` constraints.
- **Dependent types:** full type inference is undecidable (type checking total dependently-typed languages is decidable but not inferable) — hence annotations in Agda/Idris/Lean.

## 22. Practical Verification Patterns

**Smart constructors.** Instead of refining the type of `Int`, define a new type `PosInt = {x:Int | x > 0}` with smart constructors that enforce the invariant:

```fstar
type pos = x:int{x>0}
val make_pos (n:int) : pos = if n > 0 then n else 0  -- or error
```

All operations on `pos` preserve the invariant — verified once at construction.

**Phantom types.** A type parameter that appears only in the type, not the value — used to track state:

```rust
struct File<Mode> { ... }
impl File<Read> { fn read(...) }
impl File<Write> { fn write(...) }
```

`File<Read>` can't call `write` — the type prevents the error at compile time. No runtime cost; the mode is phantom (erased).

**Newtype wrappers.** In Haskell/Rust, `newtype UserId = UserId Int` prevents mixing `UserId` with `OrderId` — both are `Int` underneath but types differ. This is the simplest form of verification: distinct types for distinct domains.

## 23. The Cost-Benefit Analysis

| Approach | Verification power | Proof burden | Automation | Adoption |
|---|---|---|---|---|
| Simple types | Memory/type safety | None | Full | Universal |
| Refinement types | Value predicates | Low (SMT) | High | Growing (F*, Liquid Haskell) |
| Dependent types | Arbitrary properties | High | Low | Niche (Agda, Idris, Lean) |
| Session types | Protocol correctness | Medium | Partial | Growing (Rust, Go) |
| Linear types | Resource safety | Low | Full | Rust |

The industry trend is toward **gradual adoption**: start with simple types, add refinement where bugs occur, use session types for protocols, and reserve dependent types for the most critical components. Rust's success demonstrates that sophisticated type systems can be both powerful and ergonomic — ownership checking feels like a borrow checker, not a proof assistant.
