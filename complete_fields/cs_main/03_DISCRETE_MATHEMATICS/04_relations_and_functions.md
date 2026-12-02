---
id: dm-relations-functions
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Relations and Functions"
domain: discrete_mathematics
subdomain: foundations
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "Relations and functions: definitions, properties (reflexive, symmetric, transitive, equivalence, order), functions (injective, surjective, bijective), composition, and applications in databases, programming, and mathematics."
keywords: [relations, functions, equivalence relations, partial order, injective, surjective, bijective, composition]
sources: [Enderton "Elements of Set Theory", Rosen "Discrete Mathematics", Halmos "Naive Set Theory"]
related: [dm-set-theory-basics, dm-graph-theory, dm-order-theory-lattices]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/03_DISCRETE_MATHEMATICS/04_relations_and_functions.md
document_type: document
last_reviewed: 2026-11-24
---

# Relations and Functions

## 1. Relations

A **relation** $R$ from set $A$ to set $B$ is a subset of $A \times B$: $R \subseteq A \times B$. We write $aRb$ or $(a, b) \in R$ to mean $a$ is related to $b$.

### Examples

- **Less than** on $\mathbb{N}$: $R = \{(a,b) : a < b\} \subseteq \mathbb{N} \times \mathbb{N}$
- **Divisibility** on $\mathbb{Z}$: $R = \{(a,b) : a \mid b\}$
- **Parent-child**: $R \subseteq \text{People} \times \text{People}$
- **Database relation**: a table is a relation (set of tuples)

### Properties of relations on a set $A$

A relation $R \subseteq A \times A$ can have:

- **Reflexive**: $\forall a \in A. (a, a) \in R$ — every element relates to itself
- **Symmetric**: $\forall a, b \in A. (a, b) \in R \to (b, a) \in R$ — relation is bidirectional
- **Antisymmetric**: $\forall a, b \in A. (a, b) \in R \wedge (b, a) \in R \to a = b$ — mutual relation implies equality
- **Transitive**: $\forall a, b, c \in A. (a, b) \in R \wedge (b, c) \in R \to (a, c) \in R$ — chains collapse

### Special relations

**Equivalence relation**: reflexive + symmetric + transitive. Partitions $A$ into equivalence classes — elements that are "the same" under $R$.

**Partial order**: reflexive + antisymmetric + transitive. Models "≤" — a hierarchy without cycles.

**Total order**: partial order where every pair is comparable: $\forall a, b. (a, b) \in R \vee (b, a) \in R$.

**Strict order**: irreflexive + transitive (e.g., $<$).

## 2. Functions

A **function** $f: A \to B$ is a relation $f \subseteq A \times B$ such that:
- **Total**: every $a \in A$ has exactly one $b \in B$ with $(a, b) \in f$
- **Deterministic**: if $(a, b) \in f$ and $(a, b') \in f$, then $b = b'$

We write $f(a) = b$ instead of $(a, b) \in f$.

### Properties

- **Injective (one-to-one)**: $f(a) = f(a') \to a = a'$ — distinct inputs give distinct outputs
- **Surjective (onto)**: $\forall b \in B. \exists a \in A. f(a) = b$ — every output is hit
- **Bijective (one-to-one correspondence)**: injective + surjective — perfect matching

### Composition

Given $f: A \to B$ and $g: B \to C$, the **composition** $g \circ f: A \to C$ is defined by $(g \circ f)(a) = g(f(a))$.

**Properties**:
- Associative: $(h \circ g) \circ f = h \circ (g \circ f)$
- Not commutative: $g \circ f \neq f \circ g$ in general
- Identity: $f \circ \text{id}_A = f = \text{id}_B \circ f$

### Inverse

A function $f: A \to B$ has an **inverse** $f^{-1}: B \to A$ iff $f$ is bijective. Then $f^{-1} \circ f = \text{id}_A$ and $f \circ f^{-1} = \text{id}_B$.

**Left inverse**: $g \circ f = \text{id}_A$ (g is a retraction)
**Right inverse**: $f \circ g = \text{id}_B$ (g is a section)

## 3. Special functions

### Constant function
$f(x) = c$ for all $x$ — not injective (unless $|A| \leq 1$), not surjective (unless $|B| = 1$).

### Identity function
$\text{id}_A: A \to A$, $\text{id}_A(a) = a$ — bijective.

### Indicator function
$\mathbf{1}_A: A \to \{0, 1\}$, $\mathbf{1}_A(a) = 1$ if $a \in A$, else $0$.

### Characteristic function
Similar to indicator but for properties: $\chi_P(a) = 1$ if $P(a)$ holds, else $0$.

## 4. Cardinality and functions

### Finite sets

For finite $A, B$:
- $|A| = |B|$ iff there's a bijection $A \to B$
- $|A| \leq |B|$ iff there's an injection $A \to B$
- $|A| \geq |B|$ iff there's a surjection $A \to B$

### Pigeonhole principle

If $|A| > |B|$, there's no injection $A \to B$ — some element of $B$ is the image of multiple elements of $A$.

**Example**: among 13 people, two share a birthday (366 possible birthdays, but leap years complicate).

## 5. Relations in databases

### Relational model

A **relation** (table) is a set of tuples. **Relational algebra** operations:
- **Selection** ($\sigma$): filter rows by predicate
- **Projection** ($\pi$): select columns
- **Union** ($\cup$): combine relations
- **Intersection** ($\cap$): common tuples
- **Difference** ($-$): tuples in first but not second
- **Join** ($\bowtie$): combine relations on common attributes

### Foreign keys and referential integrity

A **foreign key** is a relation between tables: $R.fk \to S.pk$ means every value in $R.fk$ must exist in $S.pk$. This is a functional dependency — each $R$ row references exactly one $S$ row.

## 6. Relations in programming

### Type systems

Types are relations: $x : T$ means $x$ has type $T$. Subtyping is a partial order: $T_1 \leq T_2$ means $T_1$ is a subtype of $T_2$.

### Pattern matching

Pattern matching uses relations: $case$ expressions match values against patterns. The relation is "matches" — a value either matches a pattern or doesn't.

### Lambdas and closures

Functions are first-class values in many languages. Higher-order functions take functions as arguments: `map(f, list)` applies $f$ to each element.

## 7. Applications

### Mathematics

- **Group theory**: groups are sets with a binary operation satisfying axioms — operations are functions.
- **Order theory**: partial orders are reflexive, antisymmetric, transitive relations — foundation of lattice theory.
- **Category theory**: morphisms are functions (or generalizations) between objects; composition is function composition.

### Computer science

- **Databases**: relations are tables; queries are relational algebra expressions.
- **Type theory**: types and terms are related by typing judgments.
- **Graph theory**: graphs are relations (edges) on sets (vertices).
- **Formal verification**: specifications are relations between inputs and outputs.

## 8. Equivalence relations and partitions

### Theorem (fundamental theorem of equivalence relations)

There is a bijection between equivalence relations on a set $A$ and partitions of $A$.

**Proof.** Given an equivalence relation $\sim$ on $A$, define for each $a \in A$ the **equivalence class**
$$[a]_\sim = \{x \in A : x \sim a\}.$$
The collection $\mathcal{P}_\sim = \{[a]_\sim : a \in A\}$ is a partition of $A$:

- **Cover**: every $a \in A$ lies in $[a]_\sim$ by reflexivity, so $\bigcup \mathcal{P}_\sim = A$.
- **Disjoint**: if $x \in [a] \cap [b]$, then $x \sim a$ and $x \sim b$; by symmetry $a \sim x$ and by transitivity $a \sim b$, whence $[a] = [b]$ (again by transitivity and symmetry). So distinct classes are disjoint.
- **Nonempty**: each class contains its representative.

Conversely, given a partition $\mathcal{P} = \{B_i\}$ of $A$, define $a \sim_{\mathcal{P}} b$ iff $a$ and $b$ lie in the same block. Reflexivity, symmetry, and transitivity are immediate from the partition axioms. These constructions are mutually inverse. $\square$

### Worked example: modular arithmetic classes

On $\mathbb{Z}$, the relation $a \equiv b \pmod n$ (i.e., $n \mid a - b$) is an equivalence relation: reflexive ($n \mid 0$), symmetric ($n \mid a-b \Rightarrow n \mid b-a$), transitive ($n \mid a-b$ and $n \mid b-c$ imply $n \mid a-c$ by adding). The equivalence classes are the residue classes $[0], [1], \ldots, [n-1]$ where $[r] = \{r + kn : k \in \mathbb{Z}\}$, partitioning $\mathbb{Z}$ into $n$ infinite classes. The quotient set $\mathbb{Z}/\!\equiv_n$ is exactly the ring $\mathbb{Z}_n$ of modular arithmetic — the prototype of quotient constructions throughout algebra.

### Worked example: kernel of a function

For $f: A \to B$, define $\ker f = \{(a,a') : f(a) = f(a')\}$. This is always an equivalence relation: it is the pullback of equality on $B$ along $f$. The induced map $\bar f : A/{\ker f} \to B$ is injective — this is the **first isomorphism theorem** pattern, and it says functions are precisely "quotient maps followed by injections." Every surjection $A \twoheadrightarrow B$ exhibits $B$ as (isomorphic to) a quotient of $A$; every injection exhibits $A$ as (isomorphic to) a subset of $B$.

## 9. Order relations and their structure

### Posets

A **poset** $(P, \le)$ is a set with a partial order. The **Hasse diagram** draws only *covering relations*: $x \lessdot y$ iff $x < y$ and no $z$ satisfies $x < z < y$. Omitting transitive edges makes the diagram acyclic and readable.

**Definition (chain and antichain).** A **chain** is a subset where every two elements are comparable; an **antichain** is a subset where no two distinct elements are comparable.

**Theorem (Dilworth, 1950).** In any finite poset, the minimum number of chains in a partition equals the maximum size of an antichain. Dually, Mirsky's theorem: minimum number of antichains covering $P$ equals the length of the longest chain.

These are the combinatorial heart of scheduling (chain = totally ordered tasks) and of the analysis of comparison sorts: any sorting algorithm corresponds to a chain in the poset of "known order relations," and sorting requires the longest chain to be extended to a total order — the basis of the $\Omega(n \log n)$ lower bound for comparison sorts.

### Well-orders and Zorn's lemma

A **well-order** is a total order where every nonempty subset has a least element — $(\mathbb{N}, \le)$ is the archetype; $(\mathbb{R}, \le)$ is not (the interval $(0,1)$ has no least element).

**Theorem (equivalent forms of choice).** Over ZF, the following are equivalent: the Axiom of Choice; Zorn's Lemma (every poset in which every chain has an upper bound has a maximal element); the Well-Ordering Theorem (every set can be well-ordered); and the statement that every vector space has a basis. Each implies the others — this is why "by Zorn's lemma" appears throughout algebra and analysis.

**Worked example.** To prove every nonzero ring-with-identity has a maximal ideal: consider the poset of proper ideals ordered by inclusion. Every chain has an upper bound — its union, which is still a proper ideal (if $1$ were in the union it would be in some member). Zorn gives a maximal element, which is a maximal ideal. This is the standard existence proof used constantly in commutative algebra.

## 10. Functions: deeper theory

### Cardinality comparisons for infinite sets

For finite sets, $|A| \le |B|$ iff an injection $A \to B$ exists. For infinite sets this fails as a definition (there are injections both ways between $\mathbb{N}$ and $\mathbb{R}$? No — Cantor forbids $\mathbb{R} \to \mathbb{N}$; but injections exist in both directions between, e.g., $\mathbb{N}$ and $\mathbb{N} \times \mathbb{N}$, and also between $\mathbb{R}$ and $\mathcal{P}(\mathbb{N})$). The correct general notion uses injections one way only, justified by:

**Theorem (Schröder–Bernstein).** If $f: A \to B$ and $g: B \to A$ are injections, there exists a bijection $h: A \to B$.

**Proof sketch.** Define $C_0 = A \setminus g(B)$, $C_{n+1} = g(f(C_n))$, and $C = \bigcup_n C_n$ (the "leftover" elements reached by alternating $f, g$). Define $h(x) = f(x)$ if $x \in C$, else $h(x) = g^{-1}(x)$ (well-defined since $x \in A \setminus C$ implies $x \in g(B)$). One checks $h$ is a bijection. $\square$

### Function spaces and currying

The set of all functions $B^A = \{f : A \to B\}$ has cardinality $|B|^{|A|}$ for finite sets: each of $|A|$ inputs chooses one of $|B|$ outputs. For infinite sets this is the definition of cardinal exponentiation: $|B^A| = |B|^{|A|}$.

**Currying** identifies $A \times B \to C$ with $A \to (B \to C)$: a function of two arguments is the same data as a function returning a function. This bijection is the categorical product–exponential adjunction and the reason uncurried two-argument functions are the "exception" in functional programming.

### Surjections, injections, and choice

**Theorem.** If $f: A \twoheadrightarrow B$ is surjective, there exists $g: B \to A$ with $f \circ g = \mathrm{id}_B$ — *if* we assume the Axiom of Choice (choose a preimage for each $b \in B$). Without choice, a surjection need not split (in ZF there are models with surjections $\mathbb{R} \twoheadrightarrow \mathbb{R}/\mathbb{Q}$ admitting no section). This is why "choose a preimage" arguments silently invoke AC.

### Exercises

1. Prove that the relation "$a \sim b$ iff $a - b$ is even" on $\mathbb{Z}$ is an equivalence relation, and describe its classes and quotient set.
2. Show that the relation "$x \le y$ iff $x$ divides $y$" on $\mathbb{Z}^+$ is a partial order; draw its Hasse diagram for divisors of 12.
3. Prove that a relation is an equivalence relation iff it is the kernel of some function.
4. Verify Schröder–Bernstein for $A = \mathbb{N}$, $B = \mathbb{Z}$ by exhibiting injections both ways and describing the resulting bijection.
5. Show that $f: A \to B$ is bijective iff it has both a left and a right inverse (prove both directions; note the right-inverse direction uses choice when $A$ is infinite).
6. Define composition of relations $R \circ S = \{(a,c) : \exists b. (a,b) \in S \wedge (b,c) \in R\}$. Prove associativity and that function composition is the restriction to functional relations.
7. Explain why $\le$ on $\mathbb{R}$ has no Hasse diagram (every interval contains infinitely many points); what goes wrong with "covering"?

## 11. Relations as matrices, graphs, and algebraic objects

### Boolean matrix representation

Any relation $R \subseteq A \times B$ with $A = \{a_1,\ldots,a_m\}$, $B = \{b_1,\ldots,b_n\}$ has a **Boolean matrix** $M_R$ with $M_{ij} = 1$ iff $(a_i, b_j) \in R$. Under this representation:

- Union/intersection of relations = entrywise OR/AND of matrices;
- Complement = entrywise NOT;
- **Composition** $S \circ R$ corresponds to Boolean matrix multiplication: $(M_S \cdot M_R)_{ik} = \bigvee_j (M_S)_{ij} \wedge (M_R)_{jk}$ — "there exists $j$ with $a_i \mathrel{R} b_j$ and $b_j \mathrel{S} c_k$."

This is exactly how database joins are executed (nested-loop join ≈ matrix multiplication) and how reachability in graphs is computed via repeated Boolean matrix multiplication or transitive closure.

### Reflexive–transitive closure and reachability

The **reflexive–transitive closure** $R^*$ of a relation $R$ is the smallest reflexive, transitive relation containing $R$: $(a,b) \in R^*$ iff there is a finite chain $a = x_0 \mathrel{R} x_1 \mathrel{R} \cdots \mathrel{R} x_k = b$ (with $k = 0$ allowed). Computationally, $R^*$ is computed by **Warshall's algorithm** in $O(n^3)$: initialize $T = R \cup I$ and for each $k$ set $T_{ij} \leftarrow T_{ij} \vee (T_{ik} \wedge T_{kj})$. This is the graph-reachability primitive behind `is_reachable`, dependency analysis, and type-checker recursion.

### Relations in type theory and programming

- **Typing judgments** are ternary relations $\Gamma \vdash e : T$; subtyping $T <: U$ is a preorder; the **transitive closure** of declared subtyping gives the effective subtype relation.
- **Operational semantics** defines a relation $\xrightarrow{\;}\; $ on configurations; program properties are statements about its reflexive–transitive closure (e.g., "no stuck states reachable from initial configurations" is safety).
- **Functional dependencies** in databases are relations between attribute sets: $X \to Y$ means the value of $X$ determines $Y$. The set of all FDs of a relation instance forms a closure system; Armstrong's axioms (reflexivity, augmentation, transitivity) give a sound and complete inference system for deriving all implied FDs — the formal basis of database normalization (3NF, BCNF).

### Relations in combinatorics

The number of relations on an $n$-element set is $2^{n^2}$ — each of the $n^2$ possible pairs is independently in or out. Relations satisfying extra axioms are counted by classical combinatorial sequences: equivalence relations are counted by **Bell numbers** $B_n$; partial orders by the number of topologies/posets (OEIS A001035); tournaments (complete asymmetric relations) by $2^{\binom{n}{2}}$. These counts connect relation theory to enumerative combinatorics and to the probabilistic method (a random relation $R$ where each pair is included independently with probability $p$ is the Erdős–Rényi random graph $G(n,p)$ when $R$ is symmetric and irreflexive).

A final structural remark: every relation $R \subseteq A \times B$ factors uniquely (up to isomorphism) as a surjection $A \twoheadrightarrow R$ (projection onto the first coordinate composed with the inclusion $R \hookrightarrow A \times B$) followed by an injection $R \hookrightarrow A \times B$. Equivalently, relations are precisely the "multivalued functions" — the Kleisli morphisms of the power-set monad — which is why relational algebra and SQL's bag semantics (multiset relations) are the natural generalization studied in database theory.

8. A **tournament** is an asymmetric, total relation on $n$ vertices (the relation of a complete oriented graph). Prove every tournament has a vertex of out-degree at least $\lceil (n-1)/2 \rceil$, and deduce that every tournament has a vertex of out-degree $0$ or in-degree $0$. (Rédei's theorem — every tournament has a Hamiltonian path — follows by induction on $n$; attempt the induction step.)
9. Show that the number of equivalence relations on a 4-element set is 15 (the Bell number $B_4$), by enumerating partitions of $\{1,2,3,4\}$.
10. Prove that any function $f: \mathbb{N} \to \mathbb{N}$ that is injective but not surjective has a right inverse but the "missing" value structure can be analyzed via orbits — describe the orbit decomposition of $f$ acting on $\mathbb{N}$.
11. Let $R$ be a relation on $A$. Define the **converse** $R^{-1} = \{(b,a) : (a,b) \in R\}$ and **complement** $\overline{R} = (A \times A) \setminus R$. Prove De Morgan-style laws for relations: $(R \cup S)^{-1} = R^{-1} \cup S^{-1}$, $(R \circ S)^{-1} = S^{-1} \circ R^{-1}$, and $\overline{R \circ S} \neq \overline{R} \circ \overline{S}$ in general (give a counterexample).

## 12. Summary

Relations and functions are the basic building blocks of discrete mathematics and computer science. Relations model connections between sets; functions model deterministic mappings. Their properties (reflexive, symmetric, transitive, injective, surjective, bijective) are fundamental to equivalence relations, partial orders, and many computational structures. Functions' composition and inverses enable the algebra of computation, while relations underlie databases, type systems, and graph theory.
