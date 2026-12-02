---
id: fm-006
title: "Formal Specification Languages: Z, B, TLA+, Alloy"
domain: formal_methods
subdomain: formal_specification
abstract: "Formal specification notations for system design: Z notation (set theory + first-order logic), B method (abstract machines + refinement), TLA+ (temporal logic for distributed systems), Alloy (relational logic for structural modeling), and the role of specification in the design-before-code methodology."
keywords: [formal specification, Z notation, B method, TLA+, Alloy, refinement, abstract machine]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Spivey — The Z Notation", "Abrial — The B-Book", "Lamport — Specifying Systems (TLA+)", "Jackson — Software Abstractions (Alloy)"]
evidence_class: officially_specified
related: [fm-001, fm-003]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/36_FORMAL_METHODS/06_formal_specification_languages.md
document_type: document
last_reviewed: 2026-11-25
---

# Formal Specification Languages

Formal specification describes what a system should do before implementing how — mathematical precision that enables verification and refinement.

## 1. Z Notation

Based on set theory and first-order predicate logic:

- **Schemas**: state + operations — `State == [x, y : Int | invariant]`.
- **Operations**: preconditions → postconditions — `Op == ΔState ∧ pre ∧ post`.
- **Refinement**: concrete spec refines abstract — verify implementation satisfies spec.
- **Tools**: Z/EVES, ProofPower — theorem proving for verification.
- **Use**: IBM CICS, IBM Db2 — large-scale industrial specifications.

**Example**:
```
INC == [ΔN | n' = n + 1 ∧ n < MAX]
```
Specifies increment operation with precondition n < MAX.

## 2. B Method

Abstract machine notation with refinement:

- **Abstract machine**: state variables + operations — similar to Z but more operational.
- **Refinement**: replace abstract operations with concrete implementations — stepwise refinement from spec to code.
- **Proof obligations**: each refinement step generates proof obligations — verified by tools (Atelier B, Rodin).
- **Use**: Paris Metro Line 14 (first fully formally verified metro system), industrial control systems.

## 3. TLA+ (Temporal Logic of Actions)

Lamport's specification language for distributed/concurrent systems:

- **Actions**: state transitions — `Next == A ∨ B ∨ C` — disjunction of possible actions.
- **Temporal operators**: □ (always), ◇ (eventually) — specify properties over time.
- **Spec**: Init ∧ □[Next]_vars ∧ Fairness — initial state, transitions, fairness constraints.
- **TLC model checker**: explicit-state model checker for TLA+ specs — finds bugs before implementation.
- **Use**: Amazon (S3, DynamoDB, EBS), Microsoft (Azure), Intel — found subtle distributed systems bugs.

**Example**: specify a mutex — `Spec == Init ∧ □[Acquire ∨ Release ∨ Skip]_vars ∧ WF_vars(Release)`.

## 4. Alloy

Lightweight formal modeling — relational logic:

- **Relations**: first-order logic + transitive closure — express structural constraints.
- **Signatures**: declare relations, sets — `sig File { owner: User }`.
- **Assertions**: properties to check — `assert noConflictingWrites`.
- **Analyzer**: Alloy Analyzer — bounded model checking (checks all instances up to bound k).
- **Use**: design exploration — find design flaws before implementation; access control models, file systems, distributed protocols.

**Example**: model file permissions — `sig FileSystem { files: set File, users: set User }` + assertions about access control.

## 5. Comparison

| Language | Paradigm | Strength | Weakness | Tool |
|---|---|---|---|---|
| Z | Set theory + FOL | Precise data modeling | Steep learning curve | Z/EVES |
| B | Abstract machines | Refinement to code | Less expressive | Atelier B |
| TLA+ | Temporal logic | Distributed systems | Temporal reasoning hard | TLC |
| Alloy | Relational logic | Lightweight modeling | Bounded analysis | Alloy Analyzer |

## 6. Specification in Practice

- **Design before code**: formal spec forces thinking about edge cases, invariants, failure modes.
- **Ambiguity elimination**: natural language specs are ambiguous; formal specs are precise.
- **Verification target**: specs are what implementations are checked against.
- **Communication**: formal specs serve as precise documentation — shared understanding between stakeholders.
- **Refinement**: stepwise refinement from abstract spec to concrete implementation — each step verified.

## 7. Limitations

- **Learning curve**: formal methods require mathematical sophistication — limited adoption.
- **Expressiveness**: each language has strengths/weaknesses — no universal notation.
- **Tool maturity**: some tools are research-grade, not production-ready.
- **Cost**: formal specification adds upfront effort — ROI for critical systems only.
- **Maintenance**: specs must evolve with implementation — keeping in sync is work.

## 8. Summary

Formal specification languages (Z, B, TLA+, Alloy) provide mathematical precision for system design before implementation. Z uses set theory; B uses abstract machines with refinement; TLA+ uses temporal logic for distributed systems; Alloy uses relational logic for structural modeling. Specs enable verification, eliminate ambiguity, and guide refinement to implementation. Industrial success stories (Paris Metro, Amazon) demonstrate value for safety-critical and complex distributed systems.

## 9. Z Notation: Formal Semantics

**Definition (Z schema).** A Z schema is a named declaration of state variables and a predicate constraining them:

```
BankAccount == [balance : ℤ | balance ≥ 0]
```

This declares a state space where `balance` is an integer satisfying `balance ≥ 0` — the invariant.

**Operations** extend schemas with inputs, outputs, and state changes:

```
Deposit
ΔBankAccount
amount : ℤ
─────────────────────────
amount > 0 ∧ balance' = balance + amount
```

Here `ΔBankAccount` means "the state changes" (primed variables `balance'` are post-state); the predicate below the line is the operation's postcondition. The precondition `amount > 0` restricts when the operation is enabled.

**Refinement in Z.** A concrete schema `C` refines abstract `A` if there's a *retrieval relation* `R` linking concrete states to abstract states such that every concrete operation simulates the abstract one. Proof obligations: for each abstract operation, show that the concrete implementation, followed by "forgetting" details via `R`, satisfies the abstract spec.

**Example (refinement).** Abstract: `balance : ℤ`. Concrete: `balance : ℕ ∧ ledger : seq ℤ` (natural balance + transaction log). Retrieval: `balance = head(ledger)`. Refinement proof: show deposit appends to ledger and updates balance consistently — a mechanical but tedious proof.

## 10. B Method: Abstract Machines in Detail

**Abstract machine structure:**

```
MACHINE Account
VARIABLES balance
INVARIANT balance ≥ 0
INITIALISATION balance := 0
OPERATIONS
  deposit(amount) =
    PRE amount > 0
    THEN balance := balance + amount
    END
END
```

**Refinement** replaces abstract operations with concrete ones, generating *proof obligations*:

- **Invariant preservation:** concrete operation must maintain the invariant.
- **Refinement correctness:** concrete operation must simulate abstract operation — for every abstract input, there's a corresponding concrete behavior.
- **Deadlock freedom:** concrete machine must not get stuck where abstract doesn't.

**Atelier B / Rodin** automate proof obligation generation; interactive provers (or automated tactics) discharge them. The B method's strength is *constructive* refinement — you can generate executable code (via code generators) that's proven to refine the spec.

## 11. TLA+: The Temporal Logic of Actions

**TLA+ syntax:**

- **Actions:** boolean formulas over primed (next-state) and unprimed (current-state) variables — `x' = x + 1` means "next state's x is current x plus 1".
- **Temporal operators:** `□` (always), `◇` (eventually), `∧`, `∨`, `→`, `↔`.
- **Spec structure:** `Spec == Init ∧ □[Next]_vars ∧ Fairness`.

**Init** constrains initial states; **Next** defines allowed transitions; **Fairness** ensures progress (weak fairness: if continuously enabled, eventually taken; strong fairness: if infinitely often enabled, eventually taken).

**Worked example — a simple counter:**

```tla
VARIABLE x
Init == x = 0
Next == (x < 10) ∧ (x' = x + 1)
Spec == Init ∧ □[Next]_x ∧ WF_x(Next)
```

Properties:
- Safety: `□(x ≤ 10)` — x never exceeds 10.
- Liveness: `◇(x = 10)` — x eventually reaches 10 (requires fairness).

Without `WF_x(Next)`, the system could stutter forever at `x=0` — satisfying safety but violating liveness. Fairness is essential for liveness proofs.

**TLC model checking.** TLC explores the state graph explicitly — states are variable assignments, transitions are `Next` actions. For the counter above, 11 states — trivial. For real systems (S3, DynamoDB), state spaces are huge but TLC's symmetry reduction and partial-order techniques handle them.

## 12. Alloy: Relational Logic for Structural Modeling

**Alloy signatures** declare entities and relations:

```alloy
sig User { manages: set Project }
sig Project { owner: lone User }
sig FileSystem {
  files: set File,
  users: set User,
  reads: File -> User,
  writes: File -> User
}
```

**Assertions** are first-order formulas checked by the Alloy Analyzer:

```alloy
assert noConflictingWrites {
  all f: File, u1, u2: User |
    f in u1.writes and f in u2.writes implies u1 = u2
}
check noConflictingWrites for 5
```

**Bounded model checking.** Alloy checks all instances up to a bound `k` — `check ... for 5` means at most 5 atoms per signature. If a counterexample exists within the bound, Alloy finds it; if not, it says "no counterexample up to bound" — not a proof for all sizes, but strong evidence for small instances.

**Worked example — access control bug.** Model a file system where users can read/write files. Assertion: "if user A writes file F, user B cannot read F until A releases it." Alloy finds a counterexample: A writes F, B reads F (because B has read permission independent of write state) — revealing a design flaw in the permission model.

## 13. Comparison of Specification Paradigms

| Aspect | Z | B | TLA+ | Alloy |
|---|---|---|---|---|
| Foundation | Set theory + FOL | Abstract machines | Temporal logic | Relational logic |
| State model | Schemas (variables + predicates) | Machines (variables + operations) | Variables + actions | Relations + signatures |
| Time | Implicit (operations) | Sequential operations | Explicit temporal | Static (no time) |
| Refinement | Retrieval relation | Proof obligations | Not built-in | Not applicable |
| Tool | Z/EVES, ProofPower | Atelier B, Rodin | TLC | Alloy Analyzer |
| Best for | Data-intensive systems | Safety-critical control | Distributed/concurrent | Design exploration |
| Learning curve | Steep | Moderate | Moderate | Gentle |

## 14. Specification in the Development Lifecycle

**When to specify:** Formal specification pays off when:

- **Safety-critical:** bugs are catastrophic (avionics, medical, nuclear) — Paris Metro Line 14 used B method.
- **Complex concurrency:** distributed systems with subtle races — Amazon uses TLA+.
- **Long-lived systems:** specifications outlive implementations — IBM CICS specs from the 1980s still guide maintenance.
- **Regulated domains:** DO-178C (avionics), ISO 26262 (automotive) require formal methods for highest certification levels.

**When not to:** For most application software, the cost of formal specification exceeds the benefit — agile teams prefer executable specifications (tests, prototypes) over mathematical ones. The formal methods community acknowledges this: "formal methods are a scalpel, not a hammer."

## 15. The Specification-Implementation Gap

Even with formal specs, bridging spec to code is work:

- **Z:** Manual translation from schemas to code — no automatic code generation.
- **B:** Code generators produce C/Java from machines — but the generated code must still be trusted (the generator itself isn't verified).
- **TLA+:** Specs describe *what* not *how* — implementation is separate; TLC checks the spec, not the code.
- **Alloy:** Specs are for design exploration — not directly implementable.

**The verified pipeline** would be: spec → refinement → code generation → proof that code refines spec. Only the B method approximates this, and even it trusts the code generator. Full verification requires proof assistants (see treatise 04) or verified compilers (see treatise 07).

## 16. Exercises

1. **Z schema.** Write a Z schema for a stack with operations `push` and `pop` — include preconditions and postconditions.
2. **B refinement.** Given abstract machine `Counter` (VARIABLES n, INVARIANT n ≥ 0) and concrete machine using `n : ℕ` plus overflow flag, write the refinement proof obligations.
3. **TLA+ property.** For the counter spec above, write a TLA+ formula expressing "x increases monotonically" — is it safety or liveness?
4. **Alloy counterexample.** Model a simple access control system in Alloy and find a counterexample to "only owners can delete files."
5. **Comparison.** Which specification language would you choose for: (a) a file system, (b) a distributed lock service, (c) a UI form validation? Justify.

## 17. Further Reading

- Spivey, *The Z Notation: A Reference Manual* (2001) — the Z bible.
- Abrial, *The B-Book: Assigning Programs to Meanings* (1996) — B method in depth.
- Lamport, *Specifying Systems* (2002) — TLA+ and TLC.
- Jackson, *Software Abstractions: Logic, Language, and Analysis* (2012) — Alloy.
- Woodcock et al., *Software Engineering Mathematics* (1992) — Z in practice.
- Butler, *An Introduction to the ASM Method* — alternative formal method.

## 18. Z Notation: Worked Example — A File System

```z
[NAME, DATA]

FileSystem == [files : NAME ⇸ DATA;  -- partial function: name → data
              locked : ℘ NAME]      -- set of locked files

Init == [files |-> {}, locked |-> {}]

Read
ΔFileSystem
name? : NAME
─────────────────────────
name? ∈ dom files ∧ locked = {} ∧ files' = files
```

This says: to read `name?`, it must exist (`name? ∈ dom files`), no files may be locked (`locked = {}`), and the state doesn't change (`files' = files`, `locked' = locked` implied by `Δ`).

**Write operation:**

```z
Write
ΔFileSystem
name? : NAME
data? : DATA
─────────────────────────
name? ∈ dom files ∧ name? ∉ locked ∧
files' = files ⊕ {name? ↦ data?} ∧ locked' = locked
```

`⊕` is relational override — update `name?`'s data while preserving others. The precondition `name? ∉ locked` prevents writing locked files — the invariant `∀n ∈ locked. n ∈ dom files` ensures locked files exist.

## 19. B Method: Refinement Chain Example

Consider refining an abstract stack to a concrete array-based implementation:

**Abstract machine:**

```
MACHINE Stack_ABS
VARIABLES s
INVARIANT s ∈ seq(ℕ)
OPERATIONS
  push(x) = PRE TRUE THEN s := s ⌢ ⟨x⟩ END
  pop(y)  = PRE s ≠ ⟨⟩ THEN s, y := front(s), last(s) END
```

**Concrete machine:**

```
MACHINE Stack_CON
VARIABLES arr, ptr, size
INVARIANT ptr ∈ 0..size ∧ size ≤ N
REFINES Stack_ABS
OPERATIONS
  push(x) = ...  -- arr(ptr) := x; ptr := ptr + 1; size := size + 1
  pop(y)  = ...  -- ptr := ptr - 1; y := arr(ptr)
END
```

**Proof obligations:**

1. **Init refinement:** concrete init establishes `s = []` abstractly.
2. **push refinement:** for all concrete states satisfying invariant, `push` maintains invariant AND abstract `s` gets `x` appended.
3. **pop refinement:** similar — concrete pop returns correct element and maintains invariant.
4. **Deadlock freedom:** concrete `pop` enabled iff abstract `pop` enabled (`s ≠ ⟨⟩` iff `size > 0`).

These obligations are discharged by Atelier B's provers or interactive theorem proving — typically hundreds of obligations per machine, most automated.

## 20. TLA+: Distributed Systems Example

**Simple mutual exclusion with two processes:**

```tla
VARIABLES pc1, pc2, x
vars == <<pc1, pc2, x>>

Init == pc1 = "idle" ∧ pc2 = "idle" ∧ x = 0

(* Process 1 *)
P1i == pc1 = "idle" ∧ pc1' = "trying" ∧ UNCHANGED <<pc2, x>>
P1w == pc1 = "trying" ∧ x = 0 ∧ pc1' = "in_cs" ∧ x' = 1
P1e == pc1 = "in_cs" ∧ pc1' = "idle" ∧ x' = 0

(* Process 2 similar *)

Next == P1i ∨ P1w ∨ P1e ∨ P2i ∨ P2w ∨ P2e
Spec == Init ∧ □[Next]_vars ∧ WF_vars(Next)
```

**Safety property:** `□¬(pc1 = "in_cs" ∧ pc2 = "in_cs")` — mutual exclusion.

**Liveness property:** `□(pc1 = "trying" → ◇(pc1 = "in_cs" ∨ pc1 = "idle"))` — trying eventually resolves (no starvation).

TLC checks both — finding counterexamples like "both processes try simultaneously, both see x=0, both enter cs" if the guard is wrong.

## 21. Alloy: Access Control Model

```alloy
sig User {}
sig File { owner: User, perms: set Perm }
sig Perm { user: User, canRead: lone Bool, canWrite: lone Bool }

pred canAccess(f: File, u: User, op: Perm) {
  f.owner = u or
  (some p: Perm | p in f.perms and p.user = u and
   (op = Read implies p.canRead = True) and
   (op = Write implies p.canWrite = True))
}

assert noUnauthorizedWrite {
  all f: File, u: User |
    canAccess(f, u, Write) implies f.owner = u or
    (some p: Perm | p in f.perms and p.user = u and p.canWrite = True)
}
check noUnauthorizedWrite for 4
```

Alloy finds a subtle bug: if `Perm` allows `canWrite = True` for a non-owner, the assertion holds — but if the permission model is ambiguous (e.g., `canRead` and `canWrite` aren't mutually exclusive), Alloy explores all interpretations and finds edge cases.

## 22. Specification Metrics and ROI

Formal specification has measurable costs and benefits:

| Metric | Unverified | Formally specified |
|---|---|---|
| Upfront effort | 1× | 1.5-3× |
| Defect density | Baseline | 50-90% reduction (critical systems) |
| Certification time | Months of testing | Faster (proofs substitute for tests) |
| Maintenance cost | Bug fixes | Spec updates + reproof |
| Team expertise | Standard | Requires formal methods training |

**Paris Metro Line 14** (B method): fully verified, zero software-caused failures since 1998 — the ROI justified the upfront cost for a safety-critical system.

**Amazon TLA+**: specs written in days, bugs found before implementation — the cost is small compared to debugging distributed systems in production.

## 23. Choosing a Specification Language: Decision Guide

**Choose Z when:** the system is data-intensive (databases, file systems, information systems) and you need precise state invariants. Z's schema notation excels at modeling complex data structures with constraints.

**Choose B when:** you need stepwise refinement from abstract spec to executable code, and the system is safety-critical (transportation, industrial control). B's proof-obligation-driven refinement ensures each step is verified.

**Choose TLA+ when:** the system is distributed or concurrent, and you need to reason about temporal properties (liveness, fairness, ordering). TLA+'s action-based semantics naturally models message passing and concurrency.

**Choose Alloy when:** you're in the design phase and need to explore structural properties — access control, data modeling, protocol interactions. Alloy's bounded analysis finds design flaws quickly without full verification overhead.

**No single language dominates.** Many projects use multiple: Alloy for initial design exploration, TLA+ for concurrency reasoning, B/Z for detailed specification. The key is matching the language's strengths to the system's dominant complexity — data structures, concurrency, or refinement depth.

The deeper lesson across all four languages is that formal specification forces explicit thinking about edge cases, invariants, and failure modes that natural language specs leave ambiguous. Even when full verification isn't pursued, the discipline of writing a precise specification catches design flaws early — the specification itself is the deliverable, not just a means to verification.
