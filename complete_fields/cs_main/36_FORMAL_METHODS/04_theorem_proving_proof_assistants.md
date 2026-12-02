---
id: fm-004
title: "Theorem Proving and Proof Assistants"
domain: formal_methods
subdomain: theorem_proving
abstract: "Interactive theorem proving: proof assistants (Coq, Isabelle, Lean, Agda), the Curry-Howard correspondence, tactic-based proof construction, dependent type theory, proof terms vs. tactics, mathematical libraries, and applications in verified software, mathematics, and security."
keywords: [theorem proving, proof assistant, Coq, Isabelle, Lean, dependent types, Curry-Howard, formal verification]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Pierce et al. — Software Foundations", "Bertot & Castéran — Interactive Theorem Proving", "Harrison — Handbook of Practical Logic", "Lean 4 documentation"]
evidence_class: formally_verified
related: [fm-001, fm-005]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/36_FORMAL_METHODS/04_theorem_proving_proof_assistants.md
document_type: document
last_reviewed: 2026-11-25
---

# Theorem Proving and Proof Assistants

Proof assistants are interactive systems where mathematicians and computer scientists write machine-checked proofs — the ultimate form of formal verification.






## 1. The Curry-Howard Correspondence

The foundation connecting logic and computation:

- **Propositions as types**: proposition P ↔ type P.
- **Proofs as programs**: proof of P ↔ program of type P.
- **Implication as function**: A → B ↔ function type A → B.
- **Conjunction as product**: A ∧ B ↔ pair type (A, B).
- **Disjunction as sum**: A ∨ B ↔ tagged union.
- **Universal quantifier as ∀ type**: ∀x.P(x) ↔ dependent function type.
- **Existential as Σ type**: ∃x.P(x) ↔ dependent pair.

Type-checking a proof = checking program correctness. This is why proof assistants use type theory.

## 2. Proof Assistants

### 2.1 Coq

- **Logic**: Calculus of Inductive Constructions (CIC) — dependent types + inductive definitions.
- **Applications**: CompCert compiler (verified C compiler), seL4 microkernel, cryptographic protocol verification.
- **Libraries**: math-comp (mathematics), stdlib, HoTT library (homotopy type theory).
- **Extraction**: extract verified programs to OCaml/Haskell/Scheme.

### 2.2 Isabelle/HOL

- **Logic**: Higher-Order Logic — simpler than Coq, good automation.
- **Applications**: seL4 verification (largest formal verification project — ~10,000 lines of proofs for microkernel), AFP (Archive of Formal Proofs).
- **Automation**: powerful tactics — sledgehammer (external provers), nitpick (counterexamples).

### 2.3 Lean 4

- **Logic**: Dependent type theory with quotient types — modern design.
- **Features**: tactic framework, mathlib (large mathematics library), code generation.
- **Applications**: growing rapidly — used for mathematics formalization, program verification.
- **mathlib**: community-maintained mathematical library — thousands of theorems.

### 2.4 Agda
- **Logic**: Martin-Löf type theory — most foundational, most dependent.
- **Applications**: programming language research, homotopy type theory.
- **No extraction**: proofs are programs but not compiled to efficient code — research tool.

## 3. Proof Construction Methods

### 3.1 Tactics

Interactive proof scripts — commands that transform proof state:

- **Introduction**: `intro` — introduce hypothesis.
- **Elimination**: `apply`, `destruct` — use hypothesis.
- **Automation**: `auto`, `simp`, `omega` — solve simple goals.
- **Induction**: `induction` — prove by induction.

### 3.2 Term mode

Write proof terms directly — more explicit, less automation.

### 3.3 Tactic framework

Coq/Lean tactic languages — domain-specific proof automation:
- **Ltac** (Coq): programmable tactics.
- **Mathlib tactics** (Lean): `linarith`, `nlinarith`, `polyrith` — mathematical automation.

## 4. Dependent Types

Types that depend on values — the key to expressive specifications:

- **Example**: `Vec A n` — vector of length n; `n` is a value (natural number), not just type.
- **Dependent function**: `∀ (n : Nat), Vec A n → Vec A n` — function works for all lengths.
- **Proof relevance**: proofs are first-class — can compute with proofs (proof-relevant type theory).

## 5. Mathematical Formalization

Proof assistants verify published mathematics:

- **Four Color Theorem**: formalized in Coq (2005) — first major theorem fully machine-checked.
- **Kepler Conjecture**: Flyspeck project — Hales' proof formalized in HOL Light/Flyspeck.
- **Odd Order Theorem**: massive group theory result — formalized in Coq (2009-2012).
- **Liquid Tensor Experiment**: Scholze's condensed mathematics — Lean formalization (2022).

## 6. Applications in Software

- **CompCert**: verified C compiler — Coq proofs that generated assembly implements C semantics.
- **seL4**: verified microkernel — Isabelle proofs of functional correctness, security properties.
- **HACL*/EverCrypt**: verified cryptographic implementations — formally proven memory safety and correctness.
- **miTLS**: verified TLS implementation — F* language proofs.
- **VST**: Verified Software Toolchain — verify C programs in Coq.

## 7. Limitations

- **Expertise required**: steep learning curve — PhD-level for serious use.
- **Proof effort**: proofs are 5-10× longer than code — expensive.
- **Specification burden**: writing correct specs is as hard as proving.
- **Automation limits**: complex proofs require manual interaction — not fully automatic.
- **Adoption**: niche — used for critical systems, not general software development.

## 8. Summary

Proof assistants (Coq, Isabelle, Lean, Agda) enable machine-checked proofs via Curry-Howard type theory. Dependent types express rich specifications; tactics automate routine steps. Applications span verified compilers (CompCert), kernels (seL4), crypto (HACL*), and mathematics (Four Color Theorem). Proofs are expensive but provide the strongest possible correctness guarantee — the gold standard for critical systems.

## 9. The Type Theory Foundation

Proof assistants are built on specific type theories — the choice determines expressive power and proof style.

**Simply-typed lambda calculus (λ→).** Types: `A ::= α | A → B`. Terms: variables, abstraction `λx:A. t`, application `t u`. Curry-Howard gives propositions `A → B` as function types. This is the foundation of simply-typed languages like early ML/Haskell — powerful for programming but too weak for rich verification (cannot express `Vec A n` because types can't depend on values).

**System F (λ2).** Adds polymorphism: `∀α. A` and `Λα. t`. Propositions get universal quantification — `∀α. α → α` is the type of the polymorphic identity function. Still no value-dependent types.

**Calculus of Constructions (CC) / CIC.** Adds dependent types: `Π(x:A). B` where `B` may mention `x`. This is Coq's logic — the impredicative Prop with inductive types. `Π(n:Nat). Vec A n → Vec A n` is expressible. Prop is impredicative: `∀P:Prop. P → P` quantifies over propositions themselves.

**Homotopy Type Theory (HoTT).** Voevodsky's univalent foundations: types are spaces, terms are points, equalities are paths. The univalence axiom `Id(A,B) ≃ (A ≃ B)` makes isomorphic types identical — enabling synthetic homotopy theory. Coq and Agda have HoTT libraries; it's a research foundation rather than industrial tool.

**Lean 4's design.** Lean uses a predicative hierarchy (`Sort 0 = Type`, `Sort 1`, ..., `Prop`) with definitional proof irrelevance — proofs don't affect computation. This gives cleaner semantics than Coq's impredicative Prop and supports mathlib's scale.

## 10. Dependent Types in Practice: A Worked Example

Consider verifying that vector concatenation preserves length in Agda-style syntax:

```agda
data Vec (A : Set) : Nat → Set where
  nil  : Vec A 0
  cons : A → Vec A n → Vec A (suc n)

_++_ : Vec A m → Vec A n → Vec A (m + n)
nil       ++ ys = ys
cons x xs ++ ys = cons x (xs ++ ys)
```

The type signature *is* the specification: `_++_` takes a vector of length `m` and one of length `n`, returns length `m+n`. The type checker verifies the implementation — `nil ++ ys = ys` has type `Vec A (0 + n)` which reduces to `Vec A n` since `0 + n` computes to `n` definitionally. No separate proof needed: the type system *is* the verifier.

For a harder property — `reverse` preserves length — we'd write:

```agda
reverse : Vec A n → Vec A n
reverse [] = []
reverse (x ∷ xs) = append (reverse xs) (x ∷ [])
```

But `append (reverse xs) (x ∷ [])` has type `Vec A (n + 1)`, not `Vec A n` — we need a lemma `n + 1 ≡ suc n` or restructure using snoc. This is where dependent type programming gets subtle: the types guide you to correct proofs but require mathematical insight.

## 11. Tactics and Proof Automation

**Tactics** are functions that transform proof goals:

| Tactic | Effect | Example goal → result |
|---|---|---|
| `intro x` | Introduce hypothesis | `∀x. P x → Q x` → `P x → Q x` |
| `apply H` | Apply lemma | `⊢ Q x` using `H : P x → Q x` gives `⊢ P x` |
| `destruct H` | Case analysis | `H : A ∨ B` → goals `A → ...` and `B → ...` |
| `induction n` | Induction on n | `P 0 → (P n → P (n+1)) → P n` |
| `auto` | Automated search | Solves propositional/first-order goals |
| `simp` | Simplification | Rewrites using equations/lemmas |
| `omega` | Linear arithmetic | `x ≥ 0 → y ≥ 0 → x + y ≥ 0` |
| `ring` | Ring arithmetic | `x*(y+z) = x*y + x*z` |

**Tactic frameworks** are domain-specific languages for building automation:

- **Ltac** (Coq): programmable tactics — write custom proof search.
- **Mathlib tactics** (Lean): `linarith`, `nlinarith`, `polyrith`, `positivity` — mathematical automation tuned to mathlib's lemma database.
- **Isabelle methods**: `auto`, `blast`, `smt` — classical automated reasoning.

**Sledgehammer** (Isabelle/HOL) calls external first-order provers (Vampire, E, Z3) to discharge goals — bridges the gap between interactive and automated proving.

## 12. Proof Terms vs. Tactics

**Proof terms** are the explicit lambda terms witnessing proofs — kernel-checked, fully transparent.

**Tactics** are scripts that *construct* proof terms interactively — the kernel still checks the final term, but tactics automate the construction.

```
-- Coq proof term (explicit)
plus_n_O : forall n:nat, n = S n -> False
  := fun n H => match n with
       | O => match H with end
       | S m => match H with end
     end

-- Coq tactic proof (script)
Theorem plus_n_O : forall n:nat, n = S n -> False.
Proof. intros n H. destruct n. Qed.
```

Both produce the same proof term; tactics are just macros for term construction. The kernel only sees terms — tactics can be unsound *in construction* but the final proof is always kernel-checked.

## 13. The Kernel and Trusted Computing Base

Every proof assistant has a small *kernel* — the type checker that verifies proof terms. The kernel is the trusted base:

- **Coq kernel:** ~10,000 lines of OCaml — checks CIC typing rules.
- **Lean kernel:** ~5,000 lines of C++ — checks dependent type theory with definitional proof irrelevance.
- **Isabelle kernel:** ~10,000 lines of Standard ML — checks HOL.

Everything else — tactics, libraries, IDE — is *untrusted*: bugs produce wrong proofs but the kernel rejects them. This is the "de Bruijn criterion": a proof assistant is trustworthy if its kernel is small enough to audit.

**Extraction** takes verified Coq/Agda definitions and compiles them to efficient code (OCaml, Haskell, C). CompCert extracts its verified compiler this way — the extracted code inherits the proof guarantees because extraction preserves semantics.

## 14. Comparison of Major Assistants

| Feature | Coq | Isabelle/HOL | Lean 4 | Agda |
|---|---|---|---|---|
| Logic | CIC (impredicative) | HOL (simple types + polymorphism) | Predicative hierarchy | Martin-Löf TT |
| Dependent types | Yes (Prop/Type) | Limited | Yes (Sort hierarchy) | Yes (full) |
| Automation | Ltac, math-comp | Sledgehammer, Nitpick | Mathlib tactics | Dependent pattern matching |
| Extraction | OCaml/Haskell/Scheme | No (code gen limited) | Yes (via compiler) | No (research tool) |
| Notable projects | CompCert, seL4, HoTT | seL4, AFP | mathlib, Liquid Tensor | HoTT, programming language research |
| Learning curve | Steep | Moderate | Steep | Steepest |

## 15. Worked Example: Proving a Simple Theorem in Lean 4 Style

```lean
-- Prove: for all n : Nat, n + 0 = n (addition defined by recursion on second arg)
theorem add_zero (n : Nat) : n + 0 = n := by
  induction n with
  | zero => rfl
  | succ k ih =>
      -- goal: succ k + 0 = succ k
      -- Nat.add recurses on second arg: succ k + 0 = succ (k + 0)
      simp [Nat.add_succ, ih]
```

The `induction` tactic generates two goals: base case `0 + 0 = 0` (closed by `rfl` — definitional equality) and inductive step `succ k + 0 = succ k` given `ih : k + 0 = k`. `simp` unfolds `Nat.add` and applies `ih`. The kernel checks the resulting proof term — no trust in tactics needed.

For comparison, the same proof in Coq:

```coq
Theorem add_0_n : forall n:nat, 0 + n = n.
Proof. intros n. induction n; simpl; auto. Qed.
```

(Coq's `Nat.add` recurses on the *first* argument, so `0 + n` is the natural induction; Lean's recurses on the second, so `n + 0` is natural. This small difference trips up beginners.)

## 16. Applications Beyond Software Verification

**Formalized mathematics.** The Four Color Theorem (Gonthier, Coq 2005) was the first major theorem fully machine-checked — the proof is ~60,000 lines of Coq. The Kepler Conjecture (Flyspeck, Hales) took ~20 person-years. Mathlib (Lean) has formalized thousands of theorems across mathematics — the Liquid Tensor Experiment (2022) formalized Scholze's condensed mathematics in 6 weeks by a distributed team.

**Program verification.** CompCert (Coq) proves a C compiler correct; CakeML (HOL) verifies an ML compiler end-to-end; seL4 (Isabelle) proves a microkernel functionally correct — ~10,000 lines of proof for ~10,000 lines of C. HACL*/EverCrypt (F*/Coq) verify cryptographic implementations — the EverCrypt suite covers AES, SHA, RSA with machine-checked proofs of memory safety and correctness.

**Hardware verification.** HOL Light verified Intel's floating-point unit (the Pentium FDIV successor) — the proof caught real bugs. AMD and ARM use theorem proving for arithmetic units.

## 17. Limitations and Practical Barriers

- **Proof effort.** Verified software costs 5-10× the development effort of unverified code. seL4 took ~20 person-years; CompCert ~6 person-years. This is only justified for systems where bugs are catastrophic.
- **Specification burden.** Writing the *specification* — what the program should do — is as hard as proving it. CompCert's spec is a formal semantics of C; seL4's spec is a abstract machine model. Wrong specs yield verified-but-wrong software.
- **Automation ceiling.** Tactics handle routine steps; deep mathematical insight still requires human guidance. The Four Color Theorem needed months of expert effort despite automation.
- **Library dependence.** Proofs build on libraries (mathlib, stdlib, AFP); library bugs or gaps propagate. Trust in the library is trust in its reviewers.
- **Adoption barrier.** The expertise required (type theory, proof techniques, the specific assistant's idioms) limits use to specialists. Industrial adoption is growing but remains niche.

## 18. Exercises

1. **Curry-Howard.** Translate the proposition `(A → B) → (B → C) → (A → C)` into a lambda term. What type does it have?
2. **Dependent types.** In Agda, define ` replicate : Nat → A → Vec A n` and prove its type signature is correct.
3. **Tactic practice.** Prove `∀ n : Nat, n + n = 2 * n` in Lean 4 using `induction` and `simp`.
4. **Kernel trust.** Explain why a bug in Ltac cannot produce an invalid proof that Coq accepts — what does the kernel check?
5. **Specification.** Write a Coq/Lean specification for "the function `map` preserves list length" — what dependent type expresses this?

## 19. Further Reading

- Pierce, *Software Foundations* (2024) — the standard Coq textbook, freely available online.
- Bertot & Castéran, *Interactive Theorem Proving and Program Development* (2004) — Coq in depth.
- Harrison, *Handbook of Practical Logic and Automated Reasoning* (2009) — Isabelle/HOL andHOL Light.
- Theorem Proving in Lean 4 (matsuda-jp.github.io) — Lean tutorial.
- Avigad, Lewis & Momigliano, *Machine Checked Proofs* — survey of the field.
- Norell, *Dependently Typed Programming in Agda* — Agda tutorial.

## 20. Proof Search and Decision Procedures

Modern proof assistants integrate automated decision procedures for decidable fragments:

- **Linear arithmetic** (`omega` in Lean, `lia` in Coq): Presburger arithmetic — linear integer arithmetic without multiplication. Decidable; handled by Fourier-Motzkin elimination or branch-and-bound.
- **Nonlinear arithmetic** (`nlinarith` in Lean): attempts heuristics for polynomial arithmetic — incomplete but powerful in practice.
- **Congruence closure** (`congruence` in Coq): equality reasoning modulo associativity/commutativity — for algebraic structures.
- **SAT/SMT integration:** Some assistants can call external SMT solvers (Z3, CVC5) for ground goals — but the result must be kernel-checked or trusted as an axiom (weaker guarantee).

These decision procedures handle the "boring" 90% of proof obligations, leaving humans for the mathematically interesting 10%. The trend in mathlib is toward ever-more-powerful automation — `polyrith` can prove combinatorial identities by reducing to polynomial arithmetic.

## 21. Proof Relevance and Proof Irrelevance

A subtle design choice: are proofs *computationally relevant*?

- **Proof-relevant** (Coq, Agda): proofs are terms like any other — you can compute with them, extract data from proofs (e.g., a proof of `∃x. P x` yields a witness `x`). This is powerful for program extraction but complicates equality (proof irrelevance is not definitional).
- **Proof-irrelevant** (Lean 4): all proofs of the same proposition are definitionally equal — `p = q` for any `p q : P`. This simplifies rewriting (you can rewrite with any proof) and matches mathematical practice (we don't distinguish proofs). Lean's `Prop` is a separate universe from `Type`, enforcing this.

The choice affects expressiveness: proof-relevant systems can extract witnesses (useful for synthesis); proof-irrelevant systems have cleaner rewriting (useful for large mathematical developments like mathlib).

## 22. The Social and Engineering Dimensions

Proof assistants are socio-technical systems:

- **Library engineering.** mathlib has ~1M lines of Lean; the Archive of Formal Proofs (Isabelle) has ~200 entries. Maintaining these requires code review, CI, documentation — the same practices as software engineering.
- **Community proof standards.** Different projects have different conventions — mathlib requires docstrings and `simp`-normal forms; CompCert prioritizes extraction efficiency. These conventions shape proof style.
- **Tooling ecosystem.** VS Code extensions, language servers, proof search panels, and documentation generators make assistants usable — but the tooling is years behind mainstream IDEs.
- **Training pipeline.** Universities now offer courses on Coq/Lean (CMU, MIT, TU Munich); the Four Color Theorem and seL4 created a generation of practitioners. But the talent pool remains small relative to demand.

The field's trajectory is clear: as proof assistants mature, their cost is dropping while their reach is expanding — from verifying isolated components to verifying entire systems, from pure mathematics to certified machine learning models. The bottleneck remains human expertise, but each generation of automation widens what a single expert can achieve.
