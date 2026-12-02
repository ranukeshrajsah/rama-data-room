---
id: dm-predicate-logic
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Predicate Logic (First-Order Logic)"
domain: discrete_mathematics
subdomain: logic
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "First-order predicate logic: quantifiers, syntax and semantics, proof theory, the completeness theorem, and applications in program verification, databases, and formal specification."
keywords: [predicate logic, first-order logic, quantifiers, forall, exists, completeness, model theory]
sources: [Enderton "A Mathematical Introduction to Logic", Mendelson "Introduction to Mathematical Logic", Blackburn "Modal Logic"]
related: [dm-propositional-logic, dm-set-theory-basics, dm-boolean-algebra]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/03_DISCRETE_MATHEMATICS/02_predicate_logic.md
document_type: document
last_reviewed: 2026-11-24
---

# Predicate Logic (First-Order Logic)

## 1. From propositions to predicates

Propositional logic treats statements as atomic (true/false). Predicate logic extends this by introducing:

- **Terms**: variables ($x, y, z$), constants ($a, b, c$), functions ($f(x)$)
- **Predicates**: relations ($P(x)$, $R(x, y)$) that are true/false of their arguments
- **Quantifiers**: $\forall$ (for all), $\exists$ (exists)

A formula like $\forall x. P(x) \to \exists y. Q(x, y)$ says "for every $x$, if $P(x)$ holds then there exists a $y$ such that $Q(x, y)$ holds."

## 2. Syntax

First-order logic formulas are built from:
- **Terms**: variables, constants, function applications
- **Atomic formulas**: $P(t_1, \ldots, t_n)$ where $P$ is a predicate and $t_i$ are terms
- **Connectives**: $\neg, \wedge, \vee, \to, \leftrightarrow$ (as in propositional logic)
- **Quantifiers**: $\forall x. \phi$, $\exists x. \phi$ where $\phi$ is a formula

**Free vs. bound variables**: a variable is *bound* if it's within the scope of a quantifier; otherwise *free*. A formula with no free variables is a *sentence* (closed formula).

**Example**: $\forall x. (P(x) \to \exists y. Q(x, y))$ — $x$ is bound by $\forall$, $y$ is bound by $\exists$. No free variables.

## 3. Semantics: structures and models

### Structures

A **structure** $\mathcal{A}$ consists of:
- A **domain** $A$ (nonempty set of objects)
- **Interpretations** of constants (elements of $A$), functions (functions on $A$), and predicates (relations on $A$)

### Satisfaction

A **variable assignment** $s$ maps variables to elements of $A$. Satisfaction $\mathcal{A} \models \phi[s]$ is defined recursively:
- $\mathcal{A} \models P(t_1, \ldots, t_n)[s]$ iff $(t_1^s, \ldots, t_n^s) \in P^{\mathcal{A}}$
- $\mathcal{A} \models \neg\phi[s]$ iff not $\mathcal{A} \models \phi[s]$
- $\mathcal{A} \models \phi \wedge \psi[s]$ iff both $\mathcal{A} \models \phi[s]$ and $\mathcal{A} \models \psi[s]$
- $\mathcal{A} \models \forall x. \phi[s]$ iff for all $a \in A$, $\mathcal{A} \models \phi[s[x \mapsto a]]$
- $\mathcal{A} \models \exists x. \phi[s]$ iff there exists $a \in A$ such that $\mathcal{A} \models \phi[s[x \mapsto a]]$

A sentence $\phi$ is **true in $\mathcal{A}$** ($\mathcal{A} \models \phi$) if $\mathcal{A} \models \phi[s]$ for all assignments $s$. A formula $\phi$ is **valid** if true in all structures; **satisfiable** if true in some structure.

### Example

Structure: $\mathcal{A}$ = natural numbers, $P(x)$ = "x is even", $Q(x,y)$ = "x divides y".
Formula: $\forall x. P(x) \to \exists y. Q(x, y)$ — "every even number divides some number" — true (every even number divides itself).

## 4. Proof theory

### Natural deduction

Predicate logic extends propositional natural deduction with quantifier rules:

**Universal introduction ($\forall I$)**: to prove $\forall x. \phi$, assume arbitrary $c$ and prove $\phi[c/x]$.

**Universal elimination ($\forall E$)**: from $\forall x. \phi$, conclude $\phi[t/x]$ for any term $t$.

**Existential introduction ($\exists I$)**: from $\phi[t/x]$ for some term $t$, conclude $\exists x. \phi$.

**Existential elimination ($\exists E$)**: from $\exists x. \phi$ and a proof of $\psi$ assuming $\phi$ (with $x$ not free in $\psi$), conclude $\psi$.

### Axiomatic systems

Hilbert-style systems add quantifier axioms:
- $\forall x. \phi \to \phi[t/x]$ (universal instantiation)
- $\phi[t/x] \to \exists x. \phi$ (existential generalization)
- $\forall x. (\phi \to \psi) \to (\forall x. \phi \to \forall x. \psi)$ (distribution)

## 5. Key theorems

### Completeness theorem (Gödel, 1930)

Every valid first-order formula is provable in first-order logic. This is a *semantic* completeness: if $\models \phi$ (true in all structures), then $\vdash \phi$ (provable).

**Significance**: first-order logic is *complete* — there's a proof system that proves all true statements. But it's *not* decidable: there's no algorithm that determines whether an arbitrary first-order formula is valid (this is the *Entscheidungsproblem*, solved negatively by Church and Turing).

### Compactness theorem

A set of first-order formulas has a model iff every finite subset has a model. This has profound consequences: e.g., if every finite subset of a theory is satisfiable, the whole theory is satisfiable — enabling non-standard models.

### Löwenheim–Skolem theorems

- **Downward**: if a countable first-order theory has an infinite model, it has a countable model.
- **Upward**: if a first-order theory has an infinite model, it has models of every infinite cardinality.

**Significance**: first-order logic cannot characterize structures up to isomorphism — e.g., you can't axiomatize "the" natural numbers in first-order logic.

## 6. Decidability and the Entscheidungsproblem

### Undecidability

First-order logic is **undecidable**: there's no algorithm that determines whether an arbitrary first-order formula is valid (or satisfiable). Church (1936) and Turing (1936) proved this independently, resolving Hilbert's *Entscheidungsproblem* negatively.

**Proof sketch**: reduce the halting problem to first-order validity. Given a TM $M$, construct a formula $\phi_M$ that's valid iff $M$ halts on all inputs. Since halting is undecidable, validity is undecidable.

### Decidable fragments

Some fragments are decidable:
- **Propositional logic**: decidable (truth tables).
- **Monadic first-order logic** (only unary predicates): decidable.
- **Presburger arithmetic** (natural numbers with +, <): decidable (Presburger, 1929).
- **Ground first-order logic** (no variables): decidable (finite domains).

### Theories and decidability

Certain *theories* (sets of axioms) are decidable:
- **Linear arithmetic** (Presburger): decidable.
- **Real closed fields**: decidable (Tarski, 1948).
- **Peano arithmetic**: undecidable (Gödel's incompleteness).

## 7. Applications in computing

### Program verification

First-order logic underlies:
- **Hoare logic**: preconditions, postconditions, and invariants are first-order formulas.
- **SMT solvers** (Z3, CVC5): solve satisfiability of first-order formulas over theories (linear arithmetic, arrays, bitvectors).
- **Model checking**: verify that a program satisfies a specification.

### Databases

First-order logic is the foundation of relational databases:
- **Relational algebra** corresponds to first-order logic.
- **SQL** queries are essentially first-order formulas.
- **Datalog** is a decidable fragment used in databases and logic programming.

### Formal specification

- **Z notation**, **B method**, **TLA+**: formal specification languages based on first-order logic.
- **Alloy**: relational logic for modeling software design.

### Knowledge representation

- **Description logics**: decidable fragments of first-order logic used in ontologies (OWL, RDF).
- **Prolog**: logic programming language based on Horn clauses (a decidable fragment).

## 8. Beyond first-order

### Second-order logic

Allows quantification over predicates and functions, not just variables: $\forall P. \phi$. Much more expressive but **undecidable** and **incomplete** (no complete proof system).

### Higher-order logic

Allows functions as arguments: $(\lambda x. x+1)(5)$. Basis of type theory and functional programming. Also undecidable in general.

### Modal logic

Adds operators for necessity ($\Box$) and possibility ($\Diamond$): $\Box p$ = "necessarily p", $\Diamond p$ = "possibly p". Used in temporal logic (verifying concurrent systems), epistemic logic (knowledge), and deontic logic (obligation).

## 9. Formal definitions: terms, formulas, substitution

### Terms

Given a signature $\Sigma$ (constant symbols, function symbols with arities, predicate symbols with arities) and variables $V = \{x_1, x_2, \ldots\}$, the set $\mathrm{Term}(\Sigma, V)$ is defined inductively:

1. Every variable $x \in V$ and every constant symbol $c \in \Sigma$ is a term;
2. If $f \in \Sigma$ is an $n$-ary function symbol and $t_1, \ldots, t_n$ are terms, then $f(t_1, \ldots, t_n)$ is a term.

In a structure $\mathcal{A}$, every term $t$ and assignment $s$ determine a value $t^{\mathcal{A}}[s] \in A$, defined recursively: $(f(t_1,\ldots,t_n))^{\mathcal{A}}[s] = f^{\mathcal{A}}(t_1^{\mathcal{A}}[s], \ldots, t_n^{\mathcal{A}}[s])$.

### Formulas

Atomic formulas have the form $P(t_1, \ldots, t_n)$ or $t_1 = t_2$. Formulas are built using $\neg, \wedge, \vee, \to, \leftrightarrow$ and quantifiers $\forall x\, \phi$, $\exists x\, \phi$. The **free variables** of a formula are defined recursively:

- $\mathrm{FV}(P(t_1,\ldots,t_n)) = \bigcup_i \mathrm{FV}(t_i)$, where $\mathrm{FV}(x) = \{x\}$ and $\mathrm{FV}(f(t_1,\ldots,t_n)) = \bigcup_i \mathrm{FV}(t_i)$;
- $\mathrm{FV}(\neg\phi) = \mathrm{FV}(\phi)$, and $\mathrm{FV}(\phi \circ \psi) = \mathrm{FV}(\phi) \cup \mathrm{FV}(\psi)$ for binary $\circ$;
- $\mathrm{FV}(\forall x\, \phi) = \mathrm{FV}(\exists x\, \phi) = \mathrm{FV}(\phi) \setminus \{x\}$.

A formula with $\mathrm{FV}(\phi) = \emptyset$ is a **sentence**. Sentences have truth values independent of the assignment; formulas with free variables express *properties* of tuples.

### Substitution lemma

If $s$ and $s'$ agree on all free variables of $\phi$ (i.e., $s(x) = s'(x)$ for all $x \in \mathrm{FV}(\phi)$), then $\mathcal{A} \models \phi[s]$ iff $\mathcal{A} \models \phi[s']$. This is proved by induction on the complexity of $\phi$ and justifies writing $\mathcal{A} \models \phi[a_1, \ldots, a_n]$ for a formula with free variables $x_1, \ldots, x_n$.

### Worked example: reading a formula precisely

Consider the signature of graphs: one binary predicate $E$. The sentence
$$\forall x\, \forall y\, \bigl(E(x,y) \to E(y,x)\bigr) \wedge \forall x\, \forall y\, \forall z\, \bigl((E(x,y) \wedge E(y,z)) \to E(x,z)\bigr)$$
says "$E$ is symmetric and transitive." Over the structure $\mathcal{A}$ with domain $\{a,b,c\}$ and $E^{\mathcal{A}} = \{(a,b), (b,a), (b,c), (c,b)\}$, check: symmetry holds; transitivity fails because $(a,b), (b,c) \in E$ but $(a,c) \notin E$. So $\mathcal{A} \not\models$ the sentence — the axioms of an equivalence relation are not satisfied.

Now add $\forall x\, E(x,x)$ (reflexivity): still fails transitivity. To get a model, take $E^{\mathcal{A}} = \{(a,a),(b,b),(c,c),(a,b),(b,a)\}$: reflexive, symmetric, transitive — an equivalence relation with classes $\{a,b\}, \{c\}$.

## 10. Soundness, completeness, and the Henkin construction

### Soundness

**Theorem.** Every theorem of first-order natural deduction is valid: if $\vdash \phi$ then $\models \phi$.

**Proof sketch.** Induction on proof length. The propositional rules preserve validity as before. For quantifier rules: $\forall E$ — if $\models \forall x\, \phi$ then for any term $t$, $\models \phi[t/x]$ since every structure interprets $t$ as some element. $\exists I$ — if $\models \phi[t/x]$ then $\models \exists x\, \phi$ because $t$ denotes an element of the (nonempty) domain. $\forall I$ and $\exists E$ require the usual side conditions (the eigenvariable $c$ must not occur in assumptions used; $x$ must not be free in the conclusion of $\exists E$) precisely to preserve validity. $\square$

### Completeness

**Theorem (Gödel 1930).** Every valid first-order sentence is provable: $\models \phi \Rightarrow \vdash \phi$.

Unlike the propositional case, the proof is substantially harder. The standard route is the **Henkin construction**: given a consistent set of sentences $\Gamma$, expand the language with new constants $c_\phi$ ("witnesses") and iteratively add sentences $\exists x\, \phi(x) \to \phi(c_\phi)$ (Henkin axioms) until every existential sentence has a witness constant. The resulting **Henkin theory** $\Gamma^*$ has a canonical model whose domain is (equivalence classes of) the constants, with $P^{\mathcal{A}} = \{(c_1,\ldots,c_n) : P(c_1,\ldots,c_n) \in \Gamma^*\}$. Truth of a sentence in this model coincides with membership in $\Gamma^*$ — the **truth lemma**, proved by induction on formula complexity. Completeness for arbitrary $\Gamma$ follows via the deduction theorem and contraposition: if $\Gamma \models \phi$ but $\Gamma \nvdash \phi$, then $\Gamma \cup \{\neg\phi\}$ is consistent and has a model, contradicting $\Gamma \models \phi$. $\square$

A corollary often called the **model existence theorem**: every consistent set of first-order sentences has a model — sometimes uncountable, but by downward Löwenheim–Skolem always one of size at most $\max(\aleph_0, |\Sigma|)$.

## 11. Non-standard models and applications deepened

### Non-standard models

The upward Löwenheim–Skolem theorem implies that if a first-order theory $T$ has an infinite model, it has models of every infinite cardinality — in particular, models of $\mathrm{Th}(\mathbb{N}, +, \cdot, 0, 1)$ (true arithmetic) that are *non-standard*: they contain "infinite" elements beyond every standard natural. No first-order sentence can say "there are no infinite elements," because any sentence true in $\mathbb{N}$ is also true in an elementary extension. This is why first-order logic cannot fully capture the natural numbers — a theme developed rigorously in non-standard analysis (Robinson's framework for infinitesimals).

### First-order logic in databases: worked translation

The query "find all pairs of employees $(e_1, e_2)$ who work in the same department" translates to the first-order sentence with free variables $x_1, x_2$:
$$\exists d\, \exists y\, \bigl(\mathrm{Emp}(x_1, d, y) \wedge \mathrm{Emp}(x_2, d, y) \wedge x_1 \neq x_2\bigr).$$
Under the closed-world assumption, negation in SQL corresponds to classical negation; under the open-world assumption of description logics, only *positive* existential restrictions are safe — this is exactly why OWL DL restricts to the description-logic fragment (see below).

### SMT solving in practice

Modern SMT solvers (Z3, CVC5, Yices) implement a **DPLL(T)** architecture: a SAT solver handles the Boolean structure while theory solvers (simplex for linear real arithmetic, Fourier–Motzkin/elimination for linear integer arithmetic, congruence closure for equality, bit-blasting for bitvectors) check theory consistency and learn theory lemmas. The Nelson–Oppen combination procedure decides unions of "stably infinite" theories — the theoretical backbone that makes mixed quantifier-free SMT tractable in practice. Full first-order SMT (with quantifiers) is undecidable, so solvers use heuristics: E-matching (instantiate quantified axioms when ground terms match patterns) and model-based quantifier instantiation.

### Description logics

Description logics (DL) are decidable fragments of first-order logic designed for ontology languages (OWL 2 DL, used in the Semantic Web). The core constructors $\sqcap$ (conjunction), $\sqcup$ (disjunction), $\neg$ (negation, restricted), $\forall$, $\exists$ correspond to first-order $\wedge, \vee, \neg, \forall, \exists$. Restricting to a *guarded* fragment — every quantifier is "guarded" by an atomic formula — restores decidability (the **guarded fragment** of first-order logic is decidable and has the same expressive power as modal logic over trees). This is a concrete example of trading expressiveness for decidability — the recurring theme of applied logic.

### Exercises

1. Write a first-order sentence over signature $\{E\}$ expressing "$E$ is a strict total order" (irreflexive, asymmetric, transitive, total).
2. Show that the sentence $\forall x\, \exists y\, E(x,y)$ does not imply $\exists y\, \forall x\, E(x,y)$ by giving two structures, one satisfying each sentence but not both.
3. Prove the substitution lemma for the case $\phi = \forall z\, \psi$.
4. In the graph example above, modify $E^{\mathcal{A}}$ so the structure satisfies symmetry and transitivity but not reflexivity; is that possible? Explain.
5. Why must the domain of a first-order structure be nonempty? What breaks in the semantics of $\exists x\, \top$ if the domain were empty? (Hint: consider $\forall x\, \bot$ and the equivalence $\exists x\, \phi \equiv \neg\forall x\, \neg\phi$.)
6. Show that "every element has exactly one successor" can be expressed in first-order logic over signature $\{S\}$, but "iterating $S$ eventually reaches a fixed point" cannot be expressed by a single sentence for variable iteration counts — discuss which extension (e.g., second-order quantification over sets, or transitive closure) would be needed.
7. Skolemize $\forall x\, \exists y\, \exists z\, \bigl(P(x,y) \wedge Q(y,z) \wedge R(x,z)\bigr)$ and write down two distinct Herbrand ground instances.
8. Explain why no single first-order sentence can be true in exactly the infinite structures: if $\phi$ were such a sentence, the theory $\{\neg\phi\} \cup \{\text{"there are at least } n \text{ elements"} : n \in \mathbb{N}\}$ would have every finite subset satisfiable, hence (by compactness) a model — but that model is infinite and satisfies $\neg\phi$, contradicting the assumed property of $\phi$.

## 12. Skolemization, Herbrand's theorem, and automated reasoning

### Skolemization

**Skolemization** eliminates existential quantifiers at the cost of adding function symbols. For a sentence $\forall x_1 \cdots \forall x_n \, \exists y\, \phi(x_1,\ldots,x_n,y)$, introduce a fresh $n$-ary function symbol $f$ and replace the subformula by $\phi(x_1,\ldots,x_n, f(x_1,\ldots,x_n))$. The resulting **Skolem form** is equisatisfiable with the original: any model of the original expands to a model of the Skolem form by interpreting $f$ as a *choice function* picking, for each tuple $(a_1,\ldots,a_n)$, a witness $b$ with $\phi(a_1,\ldots,a_n,b)$; conversely, any model of the Skolem form is a model of the original (take $y = f(\vec a)$). This reduction underlies resolution theorem proving and shows that satisfiability of first-order logic reduces to the **∀∃-fragment** (universal-existential sentences).

### Herbrand's theorem

**Theorem (Herbrand).** A universal-existential sentence $\forall \vec x\, \exists y_1 \cdots \exists y_m\, \phi(\vec x, \vec y)$ (with $\phi$ quantifier-free) is *unsatisfiable* iff there is a finite set of ground substitution instances of $\phi$ whose conjunction is unsatisfiable in propositional logic.

Concretely: form the set of all ground instances $\phi(t_1,\ldots,t_n, s_1,\ldots,s_m)$ where the $t_i, s_j$ range over the **Herbrand universe** — the set of ground terms built from constants and function symbols. The sentence is unsatisfiable iff some finite subset of these instances is propositionally unsatisfiable. This is what makes resolution complete for first-order logic: a refutation can always be found by resolving ground instances, though the search space is enormous in general — hence the undecidability of full first-order validity.

**Worked example.** The theory $T = \{\forall x\, \exists y\, (f(x) = g(y))\}$ in signature $\{f, g\}$ with one constant $c$. Skolemize: $\forall x\, f(x) = g(h(x))$ for a fresh unary $h$. Herbrand instances include $f(c) = g(h(c))$, $f(h(c)) = g(h(h(c)))$, etc. The theory is satisfiable (take $f, g, h$ all the identity on $\mathbb{N}$), so no finite unsatisfiable subset exists.

### Tableau and sequent calculi

Automated theorem provers for first-order logic typically implement **semantic tableaux** (Smullyan/Fitting) or **sequent calculi** (Gentzen's LK). A tableau proof searches for a *closed* tree: start with the negation of the goal, apply α-rules (decompose connectives) and β-rules (branch on disjunctions/existentials), and close branches when a literal and its negation both appear. Completeness of the tableau method is equivalent to Gödel completeness. Implementations like leanCoP and leanTAP exploit first-order unification — the key algorithmic content being that unification is decidable (unlike matching in higher-order logic), which keeps first-order proof search semi-decidable: every valid formula eventually gets a proof, but there is no bound on search time.

### Why first-order logic sits at the boundary

First-order logic is the maximal logic with all three of: (1) a complete proof system, (2) compactness, (3) downward Löwenheim–Skolem. Adding second-order quantification preserves (1) fails — second-order logic is not recursively axiomatizable (no complete effective proof system exists). This "boundary" status is why first-order logic, not something stronger, is the lingua franca of mathematics and formal specification.

## 13. Quantifier duality, a worked model argument, and Hoare-style verification

### Theorem (quantifier negation)

For any formula $\phi(x)$ with $x$ free, the following are logically equivalent:
$$\neg \forall x\, \phi(x) \;\equiv\; \exists x\, \neg\phi(x), \qquad \neg \exists x\, \phi(x) \;\equiv\; \forall x\, \neg\phi(x).$$

**Proof.** Work in an arbitrary structure $\mathcal{A}$ with assignment $s$.

($\neg\forall x\,\phi \Rightarrow \exists x\,\neg\phi$) Suppose $\mathcal{A} \models \neg\forall x\,\phi[s]$, i.e., $\mathcal{A} \not\models \forall x\,\phi[s]$. By the semantics of $\forall$, there exists $a \in A$ with $\mathcal{A} \not\models \phi[s[x\mapsto a]]$, i.e., $\mathcal{A} \models \neg\phi[s[x\mapsto a]]$. Since $a$ witnesses the existential, $\mathcal{A} \models \exists x\,\neg\phi[s]$.

($\exists x\,\neg\phi \Rightarrow \neg\forall x\,\phi$) Conversely, if $\mathcal{A} \models \exists x\,\neg\phi[s]$, some $a \in A$ satisfies $\neg\phi$, so $\phi$ fails at $a$ and $\forall x\,\phi$ is false. Both directions use nothing beyond the recursive definition of satisfaction — no choice principle is needed because the existential witness is produced directly by the failure of the universal. The dual equivalences for $\exists$ follow by applying the first to $\neg\phi$. $\square$

**Significance.** This is the formal license for "push negations inward" — the predicate-logic analogue of De Morgan's laws — and it is implemented mechanically in SMT preprocessing (NNF conversion) and in query optimizers that rewrite $\neg\exists$ subqueries as $\forall \neg$ antijoins.

### Worked example: quantifier order matters — concrete models

Consider $\sigma_1 = \forall x\,\exists y\, R(x,y)$ ("every $x$ has some $y$ related to it") and $\sigma_2 = \exists y\,\forall x\, R(x,y)$ ("some single $y$ is related to every $x$"). Clearly $\sigma_2 \models \sigma_1$ but not conversely.

**Countermodel for $\sigma_1 \not\models \sigma_2$.** Take $A = \mathbb{N}$ and $R^{\mathcal{A}} = \{(n, n+1) : n \in \mathbb{N}\}$ ("$y$ is the successor of $x$"). Every $n$ has a successor, so $\mathcal{A} \models \sigma_1$. But no single $m$ satisfies $R(n, m)$ for *all* $n$: $R(0, m)$ forces $m = 1$, yet $R(1, m)$ forces $m = 2$. Hence $\mathcal{A} \not\models \sigma_2$. This is the standard "parent function" example: every node has a parent, but there is no universal parent.

### Worked example: a Hoare-logic verification

Consider the program fragment:

```
{ n ≥ 0 }            // precondition
i := 0;
s := 0;
while i < n do
    s := s + i;
    i := i + 1
{ s = n(n-1)/2 }     // postcondition
```

Loop invariant (first-order formula with free variables $i, s, n$):
$$\Phi(i, s, n) \equiv 0 \le i \le n \;\wedge\; s = \tfrac{i(i-1)}{2}.$$

**Establishment.** Initially $i = s = 0$: $0 \le 0 \le n$ holds since $n \ge 0$, and $s = 0 = 0 \cdot (-1)/2$. $\square$

**Preservation.** Assume $\Phi$ holds at loop head with $i < n$. After `s := s + i` we have $s' = i(i-1)/2 + i = i(i+1)/2$; after `i := i+1$ we have $i' = i+1$, and $i'(i'-1)/2 = (i+1)i/2 = s'$. Also $i' \le n$ since $i < n$ and $i' = i + 1 \le n$. So $\Phi$ holds again. $\square$

**Application.** On exit, $i = n$ (negation of $i < n$ with $i \le n$), so $s = n(n-1)/2$ — the postcondition. Every step is a first-order formula over $\{+, \cdot, \le, =\}$, precisely the fragment SMT solvers like Z3 discharge automatically; tools such as Dafny and Why3 generate these verification conditions and call SMT backends.

### Exercises (continued)

9. Prove $\neg\exists x\,\forall y\, R(x,y) \equiv \forall x\,\exists y\,\neg R(x,y)$ using the quantifier-negation theorem twice.
10. Give structures $\mathcal{A} \models \sigma_2$ and $\mathcal{B} \models \sigma_1 \wedge \neg\sigma_2$ over a *finite* domain — show a finite countermodel exists.
11. Translate the query "departments having at least two employees earning more than $100$k" into first-order logic and then into relational algebra.
12. In the Hoare example, strengthen the invariant to also prove $s \le n^2/2$ at exit; verify the arithmetic obligation in first-order arithmetic.
13. Show that the theory of dense linear orders without endpoints (axioms: irreflexive, transitive, total, dense, no endpoints) is satisfiable and has quantifier elimination — discuss why this makes its SMT fragment decidable.

### Further reading

- Enderton, *A Mathematical Introduction to Logic* — the standard graduate text; chapters 2–3 cover syntax, semantics, and the completeness proof via Henkin construction.
- Marker, *Model Theory: An Introduction* — the modern treatment of completeness, compactness, and Löwenheim–Skolem.
- Smullyan & Fitting, *Existence and Understanding* — elegant exposition of Gödel-style arguments.
- Winskel, *The Formal Semantics of Programming Languages* — Hoare logic and denotational semantics.
- Barrett, Sebastiani, Seshia & Tinelli, "Satisfiability Modulo Theories" (Handbook of SAT, 2009) — the DPLL(T) and Nelson–Oppen combination theory.

## 14. Summary

First-order predicate logic extends propositional logic with quantifiers, terms, and predicates, enabling expression of mathematical and computational properties. Its semantics (structures and models) and proof theory (natural deduction, axiomatic systems) are well-understood, and its completeness theorem guarantees that all valid formulas are provable. However, it's undecidable — no algorithm can determine validity — though decidable fragments (propositional, Presburger arithmetic, monadic logic) are useful in practice. First-order logic underlies program verification, databases, formal specification, and knowledge representation, making it one of the most important logical systems in computing.
