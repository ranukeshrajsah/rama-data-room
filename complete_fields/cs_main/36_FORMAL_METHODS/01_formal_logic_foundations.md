---
id: fm-001
title: "Formal Logic for Computing: Propositional, Predicate, and Temporal Logic"
domain: formal_methods
subdomain: formal_logic
abstract: "The logical foundations of formal methods: propositional and first-order predicate logic, their use in program specification, temporal logics (LTL, CTL) for reasoning about state sequences, model theory vs. proof theory, and the relationship between logic and computation (Curry-Howard)."
keywords: [propositional logic, predicate logic, temporal logic, LTL, CTL, model checking, Curry-Howard]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Enderton — A Mathematical Introduction to Logic", "Clarke et al. — Model Checking", "Pnuelli — temporal logic", "Girard — Proofs and Types"]
evidence_class: mathematically_proven
related: [fm-003, fm-006]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/36_FORMAL_METHODS/01_formal_logic_foundations.md
document_type: document
last_reviewed: 2026-11-25
---

# Formal Logic for Computing

Formal methods rest on mathematical logic — precise languages for specifying what systems should do and proving they do it. This treatise covers the logical foundations.

## 1. Propositional Logic

The simplest logic — propositions (true/false statements) combined with connectives:

- **Operators**: ¬ (not), ∧ (and), ∨ (or), → (implies), ↔ (iff).
- **Semantics**: truth assignments to atomic propositions; formulas evaluate to true/false.
- **Satisfiability (SAT)**: is there an assignment making formula true? NP-complete — but modern SAT solvers (MiniSat, CaDiCaL) handle millions of variables.
- **Validity**: formula true under all assignments — provable via truth tables or resolution.

**Use in computing**: Boolean satisfiability for circuit verification, configuration checking, planning.

## 2. First-Order Predicate Logic

Extends propositional logic with quantifiers and predicates:

- **Terms**: variables, constants, functions.
- **Predicates**: relations over terms — P(x), R(x,y).
- **Quantifiers**: ∀ (for all), ∃ (exists) — ∀x.P(x) means P holds for all x.
- **Semantics**: structures (domains + interpretations) — formula true in structure if satisfied under assignment.

**Use in computing**: program specifications (pre/postconditions), program verification (Hoare logic — treatise 02), database query languages, type systems.

## 3. Temporal Logic

Propositional/predicate logic reasons about single states; temporal logic reasons about **sequences of states** — essential for reactive systems.

### 3.1 Linear Temporal Logic (LTL)

Time is a single infinite path — formulas evaluate along one execution:

- **Operators**: □ (always/globally), ◇ (eventually), ○ (next), U (until), R (release).
- **Examples**: □(request → ◇response) — every request eventually gets response; □¬(critical_section_entered ∧ critical_section_entered) — mutual exclusion.
- **Semantics**: formula holds at position i if property holds along path from i.
- **Model checking**: verify all possible paths satisfy formula — LTL model checking is PSPACE-complete.

### 3.2 Computation Tree Logic (CTL)

Time branches — formulas quantify over paths and states:

- **Operators**: A (all paths), E (exists path), combined with temporal ops — AG (always globally), EF (eventually on some path), AF, EG.
- **Example**: AG(request → EF response) — on all paths, request eventually gets response on some path.
- **Difference from LTL**: CTL can express "exists path where..." — more expressive for branching systems.
- **Model checking**: CTL model checking is PTIME-complete — more tractable than LTL.

### 3.3 CTL* and μ-calculus

- **CTL***: combines LTL path formulas with CTL state quantifiers — most expressive temporal logic.
- **μ-calculus**: fixpoint logic — can express all ω-regular properties — theoretical foundation for model checking.

## 4. Model Theory vs. Proof Theory

- **Model theory**: semantics — what formulas mean in structures; truth, satisfiability, validity.
- **Proof theory**: syntax — formal derivation rules; soundness (proofs only prove true things), completeness (all true things provable).
- **Gödel's completeness theorem**: first-order logic is complete — every valid formula has a proof.
- **Gödel's incompleteness theorems**: arithmetic strong enough to express computation is incomplete — some true statements unprovable (limits of formal verification).

## 5. Curry-Howard Correspondence

The deep connection between logic and computation:

- **Propositions as types**: a proof of proposition P corresponds to a program of type P.
- **Proofs as programs**: constructing a proof = writing a program; executing program = checking proof.
- **Implication as function**: A → B corresponds to function A → B.
- **Conjunction as product**: A ∧ B corresponds to pair (A, B).
- **Disjunction as sum**: A ∨ B corresponds to tagged union.

This correspondence underlies **dependent type theory** and **proof assistants** (Coq, Lean, Agda) — where proofs are programs and type-checking verifies proofs (treatise 04/05).

## 6. Logic in Specification Languages

- **Z notation**: first-order predicate logic + set theory — formal specification standard.
- **B method**: abstract machine + refinement — industrial formal methods.
- **TLA+**: temporal logic for distributed systems — Lamport's specification language.
- **Alloy**: relational logic — first-order logic + transitive closure — lightweight modeling.

## 7. Summary

Formal methods rest on logic: propositional for Boolean reasoning, predicate for program specifications, temporal for reactive systems. LTL reasons about single paths; CTL handles branching; μ-calculus is maximally expressive. Curry-Howard connects proofs and programs — the foundation of type-based verification. These logics enable specification, verification, and the mathematical rigor that distinguishes formal methods from testing.

## 8. Formal Semantics of Propositional Logic

We now make the semantics of propositional logic fully precise.

**Definition (Interpretation / Valuation).** Let `Prop = {p₁, p₂, ...}` be a countable set of atomic propositions. A *valuation* is a function `v : Prop → {T, F}`. The *truth value* `⟦φ⟧ᵥ ∈ {T,F}` of a formula `φ` under `v` is defined recursively:

- `⟦p⟧ᵥ = v(p)` for atomic `p`.
- `⟦¬φ⟧ᵥ = ¬⟦φ⟧ᵥ` (boolean negation).
- `⟦φ ∧ ψ⟧ᵥ = ⟦φ⟧ᵥ ∧ ⟦ψ⟧ᵥ`, and analogously for `∨, →, ↔`.

**Definition (Satisfiability, Validity, Entailment).** A formula `φ` is *satisfiable* if some valuation makes it true; *valid* (a tautology), written `⊨ φ`, if every valuation makes it true. A set of formulas `Γ` *entails* `φ`, written `Γ ⊨ φ`, if every valuation satisfying all members of `Γ` also satisfies `φ`.

**Theorem (Locality / Finite Character).** If `Γ ⊨ φ` then there is a finite subset `Γ₀ ⊆ Γ` with `Γ₀ ⊨ φ`.

*Proof.* Suppose not: for every finite `Γ₀ ⊆ Γ` there is a valuation `v_{Γ₀}` falsifying `φ` while satisfying `Γ₀`. Consider the set of valuations `V = {v_{Γ₀} : Γ₀ ⊆ Γ finite}` as points in the product space `{T,F}^Prop` with the product topology. Each `Γ₀` defines a clopen set `C_{Γ₀}` of valuations satisfying all of `Γ₀`, and `C_{Γ₀} ∩ {v : ⟦φ⟧ᵥ = F}` is nonempty by construction. The sets `C_{Γ₀} ∩ ⟦φ⟧^c` have the finite intersection property (finite intersections correspond to taking `Γ₀` to be the union of finitely many finite subsets). Since `{T,F}^Prop` is compact (Tychonoff's theorem — or a direct König's lemma argument), the intersection over all finite `Γ₀` is nonempty, yielding a valuation satisfying all of `Γ` but falsifying `φ` — contradicting `Γ ⊨ φ`. ∎

This theorem justifies the "assume finitely many hypotheses" intuition used throughout logic programming and SMT solving.

## 9. Natural Deduction and the Deduction Theorem

A *natural deduction* system for propositional logic has introduction and elimination rules for each connective. For example, `∧I` derives `φ ∧ ψ` from proofs of `φ` and `ψ`; `→I` derives `φ → ψ` by assuming `φ` and deriving `ψ` (discharging the assumption).

**Theorem (Deduction Theorem).** For any set of formulas `Γ` and formulas `φ, ψ`: if `Γ ∪ {φ} ⊢ ψ` then `Γ ⊢ φ → ψ`.

*Proof sketch.* Induction on the length of the derivation of `ψ` from `Γ ∪ {φ}`. The only nontrivial case is when the final step uses `φ` itself as a hypothesis: then we can weaken the context and apply `→I` to obtain `φ → ψ`. Every other inference rule commutes with the insertion of the implication, because all rules are local. ∎

**Corollary.** `⊢ φ → ψ` iff `φ ⊨ ψ` (in the presence of the standard axioms and rules, by soundness and completeness).

## 10. First-Order Logic: Structures and Semantics

**Definition (Structure).** A *structure* (or *interpretation*) for a first-order language `L` is a pair `𝔐 = (D, I)` where `D` is a nonempty domain and `I` interprets each constant symbol as an element of `D`, each function symbol as a function on `D`, and each predicate symbol as a relation on `D`.

**Definition (Satisfaction).** For a formula `φ`, a variable assignment `σ : Vars → D`, and structure `𝔐`, we write `𝔐 ⊨ φ[σ]` ("φ is satisfied in 𝔐 under σ") defined recursively: `𝔐 ⊨ R(t₁,...,tₙ)[σ]` iff `(t₁^𝔐[σ],...,tₙ^𝔐[σ]) ∈ R^𝔐`; `𝔐 ⊨ ∀x.φ[σ]` iff for every `a ∈ D`, `𝔐 ⊨ φ[σ[x ↦ a]]`; dually for `∃`. A sentence (no free variables) is *true in 𝔐* if satisfied under every/equivalently any assignment.

**Definition (Theories).** A *theory* `T` is a set of sentences; `T ⊨ φ` means every model of `T` satisfies `φ`. First-order logic is *complete* (Gödel 1929/1930): `T ⊨ φ` implies `T ⊢ φ` — semantic consequence coincides with syntactic provability. It is also *compact* and has the *Löwenheim–Skolem* property: any satisfiable countable theory has a countable model, and indeed a model of every infinite cardinality `≥ |L|`.

**Worked example.** Let `T` be the theory of strict total orders: axioms for irreflexivity (`∀x. ¬R(x,x)`), asymmetry (`∀x∀y. R(x,y) → ¬R(y,x)`), transitivity, and totality (`∀x∀y. x≠y → R(x,y) ∨ R(y,x)`). Then `T ⊭ ∀x∀y∀z. R(x,y) ∧ R(y,z) → R(x,z)` fails — rather, transitivity *is* an axiom, so `T ⊨ ∀x∀y∀z. (R(x,y) ∧ R(y,z)) → R(x,z)` holds. A concrete model: `(ℕ, <)` satisfies `T`; `(ℚ, <)` also does, showing non-categoricity — first-order theories cannot pin down the order type.

## 11. LTL Semantics in Detail

Fix an atomic proposition set `AP` and an infinite path `π = s₀ s₁ s₂ ...` where each `sᵢ ⊆ AP` is a set of propositions true at position `i`. Satisfaction `π, i ⊨ φ` is defined inductively:

- `π, i ⊨ p` iff `p ∈ sᵢ`.
- Boolean connectives as usual.
- `π, i ⊨ ○φ` iff `π, i+1 ⊨ φ`.
- `π, i ⊨ □φ` iff for all `j ≥ i`, `π, j ⊨ φ`.
- `π, i ⊨ ◇φ` iff there exists `j ≥ i` with `π, j ⊨ φ`.
- `π, i ⊨ φ U ψ` iff there exists `j ≥ i` with `π, j ⊨ ψ` and for all `k` with `i ≤ k < j`, `π, k ⊨ φ`.

**Derived operators.** `◇φ ≡ true U φ`; `□φ ≡ ¬◇¬φ`; `φ R ψ` (release) is the dual of `U`: `ψ` holds until and including the point where `φ` holds, or forever if `φ` never holds.

**Worked example.** Consider a two-state system: states `Idle` (labels `{idle}`) and `Busy` (labels `{busy}`). Property `φ = □(busy → ○idle)` says every busy state is followed by an idle state. Path `π = Idle, Busy, Idle, Busy, Idle, ...` satisfies `φ`. Path `π' = Idle, Busy, Busy, Idle, ...` violates it at position 1 (`busy` true, next state `busy`, so `○idle` fails). Model checking asks: does *every* path of the transition system satisfy `φ`?

**Expressiveness boundary.** LTL cannot express "p holds in *all* initial states" — that is a property of the model's initial-state set, not of paths. Nor can pure LTL (without past operators) express "p has been true since q last held" in the forward-looking fragment unless `q`-anchored constraints are expressible. This is why industrial specs often combine LTL safety properties with explicit initial-state constraints.

## 12. CTL Semantics and Fixpoint Characterization

CTL formulas are evaluated on a Kripke structure `M = (S, S₀, R, L)` via a satisfaction relation `M, s ⊨ φ`.

**Path quantifiers and state formulas.** CTL state formulas include atomic propositions, boolean combinations, and `Q op φ'` where `Q ∈ {A, E}` and `op ∈ {X, F, G, U, R}`. `M, s ⊨ A f` iff for every path `π` starting at `s`, `π` satisfies the path formula `f`; `M, s ⊨ E f` iff some path does.

**Fixpoint semantics.** The temporal operators are characterized as least/greatest fixpoints over the powerset lattice `2^S`:

- `Sat(EF p) = μX. (Sat(p) ∪ Pre(X))` where `Pre(Y) = {s : ∃ s' ∈ Y. s R s'}` — iteratively add predecessors until closure.
- `Sat(AG p) = νX. (Sat(p) ∩ Pre_∀(X))` where `Pre_∀(Y) = {s : ∀ s'. s R s' → s' ∈ Y}` — greatest fixpoint.

Here `μ` denotes least fixpoint and `ν` greatest fixpoint; by the Knaster–Tarski theorem both exist and are computable by iteration on finite `S`.

**Worked example.** Compute `EF p` on a 4-state structure: `s₀ → s₁`, `s₁ → s₂`, `s₂ → s₃`, `s₃ → s₂` (a loop), with `p` true only at `s₃`, all states have successors. Iteration: `X₀ = ∅`; `X₁ = {s₃}`; `X₂ = {s₃} ∪ Pre({s₃}) = {s₂, s₃}` (since `s₂ → s₃`); `X₃ = {s₁, s₂, s₃}`; `X₄ = {s₀, s₁, s₂, s₃}` = `S`. Converged: `EF p` holds everywhere, and indeed every state can reach `s₃`. For `EG p`: `X₀ = Sat(p) = {s₃}`; `X₁ = {s₃} ∩ Pre_∀({s₃})`; `s₃`'s only successor is `s₂ ∉ {s₃}`, so `Pre_∀({s₃})` excludes `s₃` → `X₁ = ∅`. Thus `EG p` holds nowhere — correct, since staying forever in `p` is impossible when `s₃ → s₂`.

## 13. Comparing LTL, CTL, and CTL*

| Feature | LTL | CTL | CTL* |
|---|---|---|---|
| Time structure | Single path | Tree of paths | Tree of paths |
| Path quantification | Implicit (all paths) | Explicit `A`/`E` inside | Explicit `A`/`E` outside |
| Temporal ops scope | Path formulas | State formulas only | Both |
| Expressiveness | Incomparable with CTL | Incomparable with LTL | Strictly more expressive |
| Model checking complexity | PSPACE-complete | PTIME-complete | PSPACE-complete |
| Satisfiability | PSPACE-complete | EXPTIME-complete | 2-EXPTIME-complete |

**Separating examples.**

- `φ₁ = AG(p → EF q)`: "on all paths, whenever `p` holds there is *some* path reaching `q`." This is expressible in CTL but **not** in LTL: LTL cannot branch the "exists" inside the "always" in this way.
- `φ₂ = A(p U q)`: "on all paths, `p` holds until `q`." Expressible in LTL (as `□(p U q)` over all paths) but **not** in CTL, because CTL's `U` is bound to a single path quantifier chosen at the top — `AU` requires `p` to hold continuously on the *same* path until `q`, which is actually expressible as `AU(p,q)`... To get a true separation, use `φ₂ = AF(p U q)` vs. the LTL formula `□(p → ◇q)`-style constraints; the standard separating pair is: `EG(p ∧ EF q)`-style nestings show CTL⊄LTL and `A(p U (q ∧ X¬p))`-type formulas show LTL⊄CTL. The clean textbook examples are `AG(p → EF q)` (CTL-only) and the LTL formula `□◇p ∧ □◇¬p` combined with fairness constraints that CTL cannot state uniformly over all paths.

**CTL* unifies both**: every LTL formula translates to a CTL* formula by prefixing `A`, and every CTL formula is already a CTL* formula. CTL* satisfiability is decidable but 2-EXPTIME-complete — rarely used directly in industry; instead, tools translate LTL properties to Büchi automata or use CTL fixpoints.

## 14. The μ-Calculus

The modal μ-calculus extends propositional modal logic with least (`μ`) and greatest (`ν`) fixpoint operators:

- `μX. φ` — least fixpoint of `X ↦ φ`.
- `νX. φ` — greatest fixpoint.

All ω-regular properties (the class captured by Büchi automata, equivalent to LTL-definable properties over finite structures) are expressible in the μ-calculus, and conversely every μ-calculus formula defines an ω-regular property. This gives a logical characterization of exactly what finite-state model checking can decide — the theoretical ceiling.

## 15. Worked Example: Translating a Protocol Property

**Natural-language spec.** "Every request is eventually acknowledged, and no acknowledgment occurs without a preceding request."

**LTL formalization.** Let `req` and `ack` be propositions. Property: `□(req → ◇ack) ∧ □(ack → (¬ack U req))` — simplified, the standard pattern is `□(req → ◇ack)` for liveness and `□¬(ack ∧ ¬◇req)` or a past-operator for ordering. In pure future-LTL, ordering is expressed as `□(ack → (req U ack))`-style constraints only with care; practitioners typically verify `□(req → ◇ack)` plus a safety property `□¬(ack ∧ ¬req)` at the state level.

**Verification procedure.** Build the Kripke structure of the protocol (states = protocol control states × channel contents, bounded), negate the property, translate `¬φ` to a Büchi automaton `B`, compute the product `M × B`, and search for a reachable accepting cycle. If found, the cycle's state sequence is a concrete counterexample trace — e.g., "request issued, channel drops message, no ack ever arrives."

## 16. Pseudocode: Explicit-State LTL Model Checking

```
function checkLTL(M: KripkeStructure, φ: LTLFormula) -> Counterexample | OK
    # Step 1: negate and translate to Büchi automaton
    B := ltlToBuchi(negate(φ))          # states = sets of ¬φ subformulas
    # Step 2: product construction
    P := product(M, B)                  # states = (s, q) pairs
    # Step 3: find reachable accepting cycle (nested DFS or SCC)
    for each (s0, q0) in P.initialStates reachable via BFS:
        for each SCC C in P reachable from (s0, q0):
            if C contains an accepting state q_acc of B:
                return extractCounterexample(P, C)   # cycle = lasso
    return OK
```

The lasso-shaped counterexample (finite prefix to a cycle) is guaranteed by Büchi acceptance: an infinite run visits accepting states infinitely often iff it reaches a cycle containing an accepting state in a finite graph.

## 17. Exercises

1. **Semantics drill.** For the formula `φ = (p → q) ↔ (¬p ∨ q)`, enumerate all four valuations and verify `φ` is a tautology. Then prove it in natural deduction.
2. **LTL translation.** Express in LTL: "whenever the door is open, the alarm is eventually triggered, and the alarm never triggers twice without an intervening door-open." Identify which conjuncts are safety vs. liveness.
3. **CTL computation.** On the 4-state structure of Section 12, compute `AF p` and `AG ¬p` by fixpoint iteration and verify against intuition.
4. **Separating property.** Construct a Kripke structure and argue whether `AG(p → EF q)` and its LTL analogue `□(p → ◇q)` differ on it.
5. **μ-calculus.** Express `EF p` and `AG p` as μ-calculus formulas over a transition system with a single modality `⟨R⟩`.

## 18. Further Reading

- Enderton, *A Mathematical Introduction to Logic* — the standard textbook for the proof-theoretic and model-theoretic material in Sections 8–10.
- Clarke, Grumberg & Peled, *Model Checking* (MIT Press, 1999) — the definitive treatment of Sections 11–14.
- Baier & Katoen, *Principles of Model Checking* (MIT Press, 2008) — probabilistic extensions and the fixpoint semantics development.
- Pnueli, "The temporal logic of programs" (FOCS 1977) — the founding paper.
- Emerson, "Temporal and modal logic" (Handbook of Theoretical CS, 1990) — the expressiveness hierarchy and separating examples.
- Winskel, *The Formal Semantics of Programming Languages* — the Curry-Howard material in context.
