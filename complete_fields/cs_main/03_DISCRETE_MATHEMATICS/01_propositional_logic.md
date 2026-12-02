---
id: dm-propositional-logic
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Propositional Logic"
domain: discrete_mathematics
subdomain: logic
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "Formal propositional logic: syntax, semantics, truth tables, logical equivalence, normal forms (CNF/DNF), satisfiability, and proof systems — the foundation of digital circuit design and formal verification."
keywords: [propositional logic, Boolean algebra, truth tables, CNF, DNF, satisfiability, logical equivalence]
sources: [Enderton "A Mathematical Introduction to Logic", Boolos "The Logic of Boole", Mendelson "Introduction to Mathematical Logic"]
related: [dm-predicate-logic, dm-boolean-algebra, eq-big-o]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/03_DISCRETE_MATHEMATICS/01_propositional_logic.md
document_type: document
last_reviewed: 2026-11-24
---

# Propositional Logic

## 1. Syntax and semantics

### Syntax

Propositional logic formulas are built from:
- **Propositional variables**: $p, q, r, \ldots$ (atomic statements that are true or false)
- **Logical connectives**: $\neg$ (not), $\wedge$ (and), $\vee$ (or), $\to$ (implies), $\leftrightarrow$ (iff)
- **Parentheses** for grouping

The set of formulas is defined recursively: a variable is a formula; if $\phi$ and $\psi$ are formulas, so are $\neg\phi$, $\phi \wedge \psi$, $\phi \vee \psi$, $\phi \to \psi$, $\phi \leftrightarrow \psi$.

### Semantics

A **truth assignment** $v$ maps variables to $\{T, F\}$ (or $\{0, 1\}$). The truth value of a formula is determined recursively:

| $\phi$ | $v(\phi)$ |
|---|---|
| $p$ | $v(p)$ |
| $\neg\phi$ | $\neg v(\phi)$ |
| $\phi \wedge \psi$ | $v(\phi) \wedge v(\psi)$ |
| $\phi \vee \psi$ | $v(\phi) \vee v(\psi)$ |
| $\phi \to \psi$ | $\neg v(\phi) \vee v(\psi)$ |
| $\phi \leftrightarrow \psi$ | $(v(\phi) \wedge v(\psi)) \vee (\neg v(\phi) \wedge \neg v(\psi))$ |

A formula is **valid** (tautology) if true under all assignments; **unsatisfiable** (contradiction) if false under all; **satisfiable** if true under some.

## 2. Truth tables and equivalence

A truth table enumerates all $2^n$ assignments for $n$ variables and computes truth values. Two formulas are **logically equivalent** ($\equiv$) if they have identical truth tables.

### Key equivalences

**De Morgan's laws**:
- $\neg(p \wedge q) \equiv \neg p \vee \neg q$
- $\neg(p \vee q) \equiv \neg p \wedge \neg q$

**Distributivity**:
- $p \wedge (q \vee r) \equiv (p \wedge q) \vee (p \wedge r)$
- $p \vee (q \wedge r) \equiv (p \vee q) \wedge (p \vee r)$

**Implication**: $p \to q \equiv \neg p \vee q$

**Contraposition**: $p \to q \equiv \neg q \to \neg p$ (but $p \to q \not\equiv q \to p$)

**Idempotence**: $p \wedge p \equiv p$; $p \vee p \equiv p$

**Absorption**: $p \wedge (p \vee q) \equiv p$; $p \vee (p \wedge q) \equiv p$

**Excluded middle**: $p \vee \neg p \equiv \top$ (true)

**Non-contradiction**: $p \wedge \neg p \equiv \bot$ (false)

## 3. Normal forms

### Conjunctive Normal Form (CNF)

A formula is in CNF if it's a conjunction of disjunctions of literals (variables or negated variables). Each disjunction is a **clause**.

Example: $(p \vee q) \wedge (\neg p \vee r) \wedge (\neg q \vee \neg r)$

### Disjunctive Normal Form (DNF)

A formula is in DNF if it's a disjunction of conjunctions of literals. Each conjunction is a **term** (or cube).

Example: $(p \wedge \neg q) \vee (r \wedge \neg p) \vee (q \wedge r)$

### Conversion

Any formula can be converted to CNF or DNF using:
1. Eliminate $\to$ and $\leftrightarrow$: replace $p \to q$ with $\neg p \vee q$; replace $p \leftrightarrow q$ with $(p \to q) \wedge (q \to p)$.
2. Push negations inward (De Morgan's laws) until they only negate variables.
3. Distribute $\wedge$ over $\vee$ (for CNF) or $\vee$ over $\wedge$ (for DNF).

**Warning**: naive conversion can cause exponential blowup. $n$ variables can produce $2^n$ clauses in worst case.

### Why normal forms matter

- **CNF** is natural for **SAT solving**: most SAT solvers require CNF input. The SAT problem (is a CNF formula satisfiable?) is NP-complete.
- **DNF** is natural for **circuit design**: sum-of-products corresponds to OR of AND gates.
- **Both** are useful for **logic minimization**: finding the simplest equivalent formula.

## 4. Satisfiability and SAT

### The SAT problem

**SAT**: Given a Boolean formula in CNF, is there an assignment making it true?

SAT is **NP-complete** (Cook–Levin theorem, 1971): it's in NP (guess assignment, verify in polynomial time) and every NP problem reduces to it.

### Variants

- **3-SAT**: SAT restricted to clauses with exactly 3 literals. Also NP-complete.
- **2-SAT**: clauses with at most 2 literals. Solvable in linear time (implication graph).
- **Horn-SAT**: CNF where each clause has at most one positive literal. Solvable in linear time.
- **XOR-SAT**: clauses are XORs of literals. Solvable in polynomial time (Gaussian elimination).

### Practical SAT solving

Despite NP-completeness, SAT solvers (MiniSat, CaDiCaL, Kissat) solve industrial instances with millions of variables efficiently using:
- **CDCL** (Conflict-Driven Clause Learning): learn from conflicts to prune search.
- **VSIDS** (Variable State Independent Decaying Sum): heuristic for variable selection.
- **Clause learning and non-chronological backtracking**.

SAT solving has revolutionized formal verification, hardware design, and program analysis.

## 5. Proof systems

### Natural deduction

A proof system based on inference rules that mirror intuitive reasoning:
- **Introduction rules**: to prove $p \wedge q$, prove $p$ and prove $q$.
- **Elimination rules**: from $p \wedge q$, conclude $p$ or $q$.
- **Conditional proof**: to prove $p \to q$, assume $p$ and derive $q$.

### Axiomatic systems

Hilbert-style systems use a small set of axioms and one inference rule (modus ponens: from $p$ and $p \to q$, conclude $q$). Less intuitive but more formally precise.

### Completeness and soundness

- **Soundness**: every provable formula is valid (true under all assignments).
- **Completeness**: every valid formula is provable.

Gödel's completeness theorem (1930) proves propositional logic is complete: if a formula is a tautology, there's a proof of it.

## 6. Applications in computing

### Digital circuit design

Boolean logic directly implements digital circuits: AND, OR, NOT gates correspond to $\wedge$, $\vee$, $\neg$. Circuit minimization = Boolean function minimization. Karnaugh maps and Quine–McCluskey algorithm minimize Boolean expressions.

### Formal verification

Propositional logic underlies:
- **SAT-based verification**: model checking reduces to SAT.
- **Theorem proving**: many theorem provers use propositional logic as a base.
- **Program verification**: assertions and invariants are logical formulas.

### Hardware description languages

HDLs (Verilog, VHDL) use Boolean expressions to describe circuit behavior. Formal verification of hardware uses SAT/SMT solvers.

## 7. Formal definitions and metatheory

### Definition: formulas, literals, clauses, terms

Let $\mathcal{P} = \{p_1, p_2, \ldots\}$ be a countable set of propositional variables. The set $\mathrm{Form}$ of propositional formulas is the smallest set such that:

1. Every $p \in \mathcal{P}$ is in $\mathrm{Form}$;
2. If $\phi \in \mathrm{Form}$ then $\neg\phi \in \mathrm{Form}$;
3. If $\phi, \psi \in \mathrm{Form}$ then $\phi \wedge \psi, \phi \vee \psi, \phi \to \psi, \phi \leftrightarrow \psi \in \mathrm{Form}$.

A **literal** is a variable $p$ or its negation $\neg p$. A **clause** is a disjunction of literals; a **term** (or cube) is a conjunction of literals. A formula in CNF is a conjunction of clauses; a formula in DNF is a disjunction of terms.

The **size** $|\phi|$ of a formula is its number of connective occurrences (or symbol count, depending on convention); the **width** of a CNF formula is the maximum number of literals in a clause.

### Theorem (expressiveness / functional completeness)

For every truth table $T$ on $n$ variables there exists a propositional formula $\phi$ whose truth table equals $T$.

**Proof.** Let $v_1, \ldots, v_k$ be the assignments (rows of $T$) on which $T$ outputs true. For each $v_i = (a_1, \ldots, a_n) \in \{0,1\}^n$, form the term
$$t_i = \ell_1 \wedge \cdots \wedge \ell_n, \qquad \ell_j = \begin{cases} p_j & a_j = 1 \\ \neg p_j & a_j = 0 \end{cases}$$
Then $t_i$ is true exactly under the assignment $v_i$. Set $\phi = t_1 \vee \cdots \vee t_k$ (or $\bot$ if $k = 0$). By construction $\phi$ is true exactly on the rows where $T$ is true. $\square$

**Corollary.** Every Boolean function $f : \{0,1\}^n \to \{0,1\}$ is computable by a propositional formula; indeed by a DNF with at most $2^n$ terms of length $n$, hence of size $O(n \cdot 2^n)$. Dually, every Boolean function has a CNF representation of size $O(n \cdot 2^n)$ obtained by negating the DNF of $\neg f$ and applying De Morgan.

### Counting Boolean functions

**Theorem.** The number of distinct Boolean functions on $n$ variables is $2^{2^n}$.

**Proof.** A Boolean function on $n$ variables is a map $\{0,1\}^n \to \{0,1\}$. The domain has $2^n$ points, and each point's image is one of two values, so there are $2^{2^n}$ such maps. $\square$

This is the source of the exponential blowup warning: while every function is expressible, almost all functions on $n$ variables require formulas of size exponential in $n$ — a fact made precise by circuit-complexity lower bounds. For $n = 2$ there are $2^4 = 16$ Boolean functions; for $n = 3$, $2^8 = 256$.

### Complexity of the basic decision problems

| Problem | Input | Complexity |
|---|---|---|
| Validity (tautology check) | formula $\phi$ | coNP-complete |
| Satisfiability (SAT) | formula $\phi$ | NP-complete (Cook–Levin) |
| Equivalence | $\phi, \psi$ | coNP-complete |
| Minimization | formula $\phi$ | NP-hard |

Validity and satisfiability are polynomial-time interreducible: $\phi$ is valid iff $\neg\phi$ is unsatisfiable. Since SAT is NP-complete, validity is coNP-complete.

## 8. Worked examples and counterexamples

### Example 1: hypothetical syllogism is valid

Consider $(p \to q) \wedge (q \to r) \to (p \to r)$. Rewrite using $\phi \to \psi \equiv \neg\phi \vee \psi$:
$$(\neg p \vee q) \wedge (\neg q \vee r) \to (\neg p \vee r).$$
Suppose the antecedent holds and $p$ is true. Then $\neg p \vee q$ forces $q$ true, and $\neg q \vee r$ forces $r$ true, so $\neg p \vee r$ holds. Since $p$ was arbitrary, the implication is valid. Formally, a truth table over $p, q, r$ confirms: the antecedent is false except when $(p,q,r) \in \{(T,T,T), (F,T,T), (F,F,T), \ldots\}$ — in every row where the antecedent is true the consequent is true.

### Example 2: a non-valid implication (counterexample)

$(p \vee q) \to (p \wedge q)$ is **not** valid. Take $v(p) = T$, $v(q) = F$: the antecedent $T \vee F = T$ but the consequent $T \wedge F = F$. So the implication fails. Intuitively: "at least one" does not imply "both."

### Example 3: conversion to CNF with blowup

Convert $\phi = (p_1 \vee p_2) \wedge (p_3 \vee p_4) \wedge \cdots \wedge (p_{2k-1} \vee p_{2k})$ — already CNF. But its DNF expansion has $2^k$ terms: choosing one literal from each clause yields $2^k$ conjunctions. This shows the worst-case exponential gap between CNF and DNF sizes. Conversely, the formula
$$\psi = (p_1 \wedge q_1) \vee (p_2 \wedge q_2) \vee \cdots \vee (p_k \wedge q_k)$$
has a CNF expansion with $2^k$ clauses (by distributivity of $\vee$ over $\wedge$). This pair of examples is the standard witness that CNF–DNF conversion is inherently exponential in the worst case.

### Example 4: Quine–McCluskey minimization (worked)

Minimize $f(p,q,r) = (p \wedge q) \vee (\neg p \wedge q \wedge r) \vee (p \wedge \neg q \wedge r)$.

**Step 1 (minterms).** List the minterms: $pqr$ (111), $p\bar q r$ (101), $\bar p q r$ (011). So $f$ is true on $\{111, 101, 011\}$.

**Step 2 (combine).** Terms 111 and 101 differ only in $q$: combine to $pr$. Terms 111 and 011 differ only in $p$: combine to $qr$. Terms 101 and 011 differ in both $p$ and $q$: cannot combine directly.

**Step 3 (prime implicants).** $pr$ and $qr$ are prime implicants. Check coverage: $pr$ covers 111, 101; $qr$ covers 111, 011. Essential primes: $pr$ is the *only* cover of 101, so essential; $qr$ is the *only* cover of 011, so essential. Since $\{pr, qr\}$ covers all minterms, the minimal DNF is
$$f = (p \wedge r) \vee (q \wedge r) \equiv r \wedge (p \vee q).$$
(The last step is the consensus/absorption simplification.) The original 3-term, 9-literal formula reduces to 2 terms, 5 literals — and the minimal form has 3 literals.

### Counterexample: common reasoning fallacies formalized

- **Affirming the consequent**: $(p \to q) \wedge q \not\models p$. Countermodel: $p = F, q = T$.
- **Denying the antecedent**: $(p \to q) \wedge \neg p \not\models \neg q$. Countermodel: $p = F, q = T$.
- **Ex falso is valid**: $\bot \to p$ is a tautology for every $p$, since $\neg\bot \vee p \equiv \top \vee p \equiv \top$. In classical logic, a false premise implies anything — this is why inconsistent axiom systems "prove" everything.

## 9. Proof systems in detail

### Natural deduction rules (selected)

A sequent-style presentation uses judgments $\Gamma \vdash \phi$ ("from assumptions $\Gamma$ derive $\phi$"). Key rules:

- **$\wedge I$ / $\wedge E$**: from $\Gamma \vdash \phi$ and $\Gamma \vdash \psi$ infer $\Gamma \vdash \phi \wedge \psi$; conversely from $\Gamma \vdash \phi \wedge \psi$ infer $\Gamma \vdash \phi$ (and $\psi$).
- **$\vee I$ / $\vee E$**: from $\Gamma \vdash \phi$ infer $\Gamma \vdash \phi \vee \psi$; from $\Gamma \vdash \phi \vee \psi$, $\Gamma, \phi \vdash \chi$, and $\Gamma, \psi \vdash \chi$ infer $\Gamma \vdash \chi$ (proof by cases).
- **$\to I$ / $\to E$** (modus ponens): from $\Gamma, \phi \vdash \psi$ infer $\Gamma \vdash \phi \to \psi$; from $\Gamma \vdash \phi$ and $\Gamma \vdash \phi \to \psi$ infer $\Gamma \vdash \psi$.
- **$\neg I$ / $\neg E$**: from $\Gamma, \phi \vdash \bot$ infer $\Gamma \vdash \neg\phi$; from $\Gamma \vdash \neg\phi$ and $\Gamma \vdash \phi$ infer $\Gamma \vdash \bot$.

### Soundness and completeness

**Theorem (soundness).** If $\Gamma \vdash \phi$ then $\Gamma \models \phi$ (every truth assignment satisfying all of $\Gamma$ satisfies $\phi$).

**Proof sketch.** Induction on derivation length. Each rule preserves truth: e.g., for $\to E$, if $v$ satisfies $\phi$ and $\phi \to \psi$, then $v(\psi) = \neg v(\phi) \vee v(\psi) = T$. $\square$

**Theorem (completeness).** If $\Gamma \models \phi$ then $\Gamma \vdash \phi$. Equivalently, every tautology has a natural-deduction proof.

This is the propositional fragment of Gödel's completeness theorem; a standard proof proceeds by induction on the number of connectives, using the deduction theorem ($\Gamma, \phi \vdash \psi$ iff $\Gamma \vdash \phi \to \psi$) and case analysis on the main connective of $\phi$.

### Resolution

The **resolution rule** operates on clauses: from $(A \vee x)$ and $(B \vee \neg x)$ infer $(A \vee B)$, where $A, B$ are disjunctions of literals not containing $x$. A set of clauses is **unsatisfiable** iff the empty clause $\square$ is derivable by resolution — this is the *refutation completeness* of resolution, the theoretical basis of all modern SAT solvers. Resolution proofs can be exponentially longer than truth-table checks in the worst case (Haken's theorem for the pigeonhole principle), which is why CDCL solvers add clause learning and non-chronological backtracking on top.

## 10. Deeper applications in computing

### Tseitin transformation

Reducing an arbitrary Boolean circuit to SAT requires the **Tseitin transformation**: introduce a fresh variable $x_g$ for each gate $g$ and add clauses encoding $x_g \leftrightarrow (\text{gate function of inputs})$. For a 2-input AND gate with output $z$ and inputs $x, y$: $(\neg x \vee \neg y \vee z) \wedge (x \vee \neg z) \wedge (y \vee \neg z)$. The resulting CNF has size linear in the circuit size, turning circuit-SAT into CNF-SAT — the standard front end of industrial SAT solvers.

### Bounded model checking

To verify that a hardware or software design satisfies a temporal property within $k$ steps, unroll the transition relation $k$ times into a propositional formula $T(s_0) \wedge \bigwedge_{i<k} R(s_i, s_{i+1}) \wedge \neg P(s_k)$ and ask a SAT solver for satisfiability. Unsatisfiable means no $k$-step counterexample exists. This technique, implemented in tools like ABC and nuXmv, found real bugs in Intel and IBM processors.

### Logic minimization at scale

The Espresso heuristic logic minimizer (two-level AND-OR/OR-AND minimization) uses the **expand–irredundant–reduce** loop inspired by Quine–McCluskey but with heuristic cube operations; it routinely minimizes functions with hundreds of inputs where exact methods are infeasible.

### A note on proof complexity

A subtle but important point: the *existence* of short proofs is not guaranteed by completeness. There are families of tautologies (e.g., the pigeonhole principle formulas $\mathrm{PHP}_n$: "$n+1$ pigeons cannot fit in $n$ holes") for which every resolution refutation requires exponentially many resolution steps — Haken's theorem (1985). Modern CDCL solvers circumvent this not by finding short resolution proofs but by learning *non-clauses* (lemmas derived from the formula structure), which can be exponentially more succinct than resolution proofs. This is why SAT remains "only" NP-complete in the worst case yet performs superbly in practice: real-world instances are far from worst-case, and solver engineering (variable ordering, restarts, preprocessing, inprocessing) matters more than raw proof theory.

### Other applications

- **Planning and scheduling**: classical planning encodings translate action preconditions/effects into propositional formulas; SAT planners like K* and SatPlan compete with heuristic search planners.
- **Combinatorial design**: Ramsey numbers, covering arrays, and error-correcting code constructions are routinely found by SAT encodings (e.g., the "SAT modulo symmetries" approach breaks variable-permutation symmetry).
- **Cryptanalysis**: algebraic cryptanalysis of ciphers (e.g., recovering AES keys from known plaintext/ciphertext pairs) reduces key recovery to SAT/SMT instances; tools like CryptoMiniSat with XOR reasoning have set records on reduced-round ciphers.
- **Program synthesis**: syntax-guided synthesis (SyGuS) uses SAT/SMT to fill in program holes consistent with a specification.

### Exercises

1. Prove $(p \to q) \to (\neg q \to \neg p)$ is a tautology using natural deduction rules.
2. Convert $(p \wedge q) \vee (\neg p \wedge r)$ to CNF and to DNF; count the clauses/terms.
3. Show that $p \leftrightarrow q$ is equivalent to $(p \wedge q) \vee (\neg p \wedge \neg q)$ and to $(p \to q) \wedge (q \to p)$.
4. Verify by truth table that both distributive laws hold: $p \wedge (q \vee r) \equiv (p \wedge q) \vee (p \wedge r)$ and $p \vee (q \wedge r) \equiv (p \vee q) \wedge (p \vee r)$.
5. Use resolution to refute the clauses $(x \vee y), (\neg x \vee z), (\neg y \vee \neg z)$, or show they are satisfiable.
6. How many distinct CNF formulas with exactly two clauses over variables $\{p, q\}$ exist (up to renaming of variables)?
7. Prove that satisfiability of a 2-CNF formula can be decided by checking, for each variable $x$, that $x$ and $\neg x$ are not in the same strongly connected component of the implication graph.

## 12. SAT solving mechanics and a worked encoding

### DPLL and unit propagation

The **DPLL algorithm** (Davis–Putnam–Logemann–Loveland, 1962) is the ancestor of all modern SAT solvers. Given a CNF formula, it maintains a partial assignment and a set of clauses, and repeatedly applies:

- **Unit propagation**: if a clause has all literals false except one unassigned literal $x$, assign $x$ to satisfy it; if all literals are false, the clause is **conflicted** and the branch fails.
- **Pure literal elimination**: if a variable occurs only positively (or only negatively), assign it to satisfy all its clauses.
- **Branching**: pick an unassigned variable, try $x = T$, recurse; on failure try $x = F$.

CDCL solvers add **clause learning**: when a conflict occurs, they derive a new clause (a *learned clause* or *lemma*) that is a logical consequence of the input and prevents the same conflict from recurring, then backjump non-chronologically. This turns worst-case exponential search into practical performance on structured instances.

### Worked example: encoding a scheduling constraint

Suppose three tasks $A, B, C$ must be scheduled on two machines $M_1, M_2$, with constraints: $A$ and $B$ cannot share a machine; $C$ must be on $M_1$; each machine holds at most two tasks.

Variables: $x_{A1}, x_{A2}, x_{B1}, x_{B2}, x_{C1}, x_{C2}$ (task–machine assignment).

CNF clauses:
- Each task on exactly one machine: $(x_{A1} \vee x_{A2}) \wedge (\neg x_{A1} \vee \neg x_{A2})$, and similarly for $B, C$.
- $C$ on $M_1$: unit clause $x_{C1}$.
- $A, B$ on different machines: $(\neg x_{A1} \vee \neg x_{B1}) \wedge (\neg x_{A2} \vee \neg x_{B2})$.
- At most two tasks per machine: for $M_1$, forbid all three on it: $(\neg x_{A1} \vee \neg x_{B1} \vee \neg x_{C1})$; similarly for $M_2$ with $x_{C2}$ replaced appropriately (since $x_{C2}$ is forced false anyway, the clause simplifies).

Unit propagation on $x_{C1} = T$ forces $x_{C2} = F$; the machine-capacity clauses then reduce to binary constraints that quickly yield the satisfying assignment $A \to M_1, B \to M_2$ (or vice versa). This illustrates why industrial encodings produce mostly short clauses: cardinality constraints like "at most $k$ of $n$ variables" are encoded by forbidding every $(k+1)$-subset — $\binom{n}{k+1}$ clauses — or more compactly with sequential-counter encodings.

### Counterexample: a subtle invalid equivalence

It is tempting to believe $\neg(p \to q) \equiv p \to \neg q$. Check $p = T, q = T$: $\neg(T \to T) = F$, while $T \to \neg T = F$ — agree here. But take $p = F, q = F$: $\neg(F \to F) = \neg T = F$, while $F \to \neg F = T$. They differ! The correct equivalences are $\neg(p \to q) \equiv p \wedge \neg q$ (negation of implication) and $p \to \neg q \equiv \neg p \vee \neg q \equiv \neg(q \wedge p)$. Confusing "implies not" with "not implies" is a classic source of bugs in specifications — a reason formal verification matters.

### Exercises (continued)

8. Convert $\neg(p \to q) \to (p \wedge \neg q)$ to CNF and determine whether it is a tautology.
9. Prove by resolution refutation that the clauses $(p \vee q), (\neg p \vee q), (p \vee \neg q), (\neg p \vee \neg q)$ are unsatisfiable.
10. Show that a CNF formula in which every clause contains at most one negative literal is satisfiable by setting all variables true (Horn-SAT intuition) — and state the analogous pure-literal argument.
11. Estimate the number of clauses produced by Tseitin-transforming a circuit with $n$ AND/OR gates and $m$ inputs; argue the transform is satisfiable-preserving.
12. Find a formula on 3 variables whose DNF has fewer terms than its CNF has clauses, or prove no such formula exists.

### Further reading

- Enderton, *A Mathematical Introduction to Logic* — chapters on sentential logic and formal theories.
- Boolos, Burgess & Jeffrey, *Computability and Logic* — the standard CS-oriented treatment, including SAT and Turing machines.
- Davis, Logemann & Loveland (1962), "A machine program for theorem-proving" — the original DPLL paper.
- Knuth, *The Art of Computer Programming*, Vol. 4B — exhaustive treatment of SAT solving, including CDCL internals and the history of satisfiability.
- Biere, Heule, van Maaren & Walsh (eds.), *Handbook of Satisfiability* — comprehensive reference.

## 13. Summary

Propositional logic provides the formal foundation for Boolean reasoning: syntax (formulas), semantics (truth assignments), and proof systems. Its key concepts — logical equivalence, normal forms (CNF/DNF), satisfiability — are central to digital design, SAT solving, and formal verification. The SAT problem's NP-completeness has made it a cornerstone of computational complexity, while practical SAT solvers have revolutionized hardware verification and program analysis.
