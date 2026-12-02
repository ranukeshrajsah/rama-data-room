---
id: dm-set-theory-basics
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Set Theory: Foundations and Basic Operations"
domain: discrete_mathematics
subdomain: set_theory
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "Axiomatic and naive set theory: sets, operations, relations, cardinality, infinite sets, and the foundational role of set theory in mathematics and computer science."
keywords: [set theory, sets, cardinality, infinite sets, Cantor, ZFC, power set]
sources: [Enderton "Elements of Set Theory", Halmos "Naive Set Theory", Jech "Set Theory"]
related: [dm-relations-functions, dm-predicate-logic, mf-information-theory]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/03_DISCRETE_MATHEMATICS/03_set_theory_basics.md
document_type: document
last_reviewed: 2026-11-24
---

# Set Theory: Foundations and Basic Operations

## 1. What is a set?

A **set** is a collection of distinct objects, called **elements**. Sets are the most fundamental mathematical objects — nearly all of mathematics can be built from sets.

**Naive definition** (Cantor): "A set is a collection of definite, distinct objects of our perception or of our thought."

**Axiomatic definition** (ZFC): sets are defined by axioms — extensionality, pairing, union, power set, infinity, separation, replacement, foundation, choice.

### Examples

- $\emptyset = \{\}$: the empty set (unique set with no elements)
- $\{1, 2, 3\}$: finite set of numbers
- $\mathbb{N} = \{0, 1, 2, \ldots\}$: natural numbers
- $\mathbb{Z} = \{\ldots, -2, -1, 0, 1, 2, \ldots\}$: integers
- $\mathbb{Q}$: rational numbers
- $\mathbb{R}$: real numbers
- $\mathcal{P}(A)$: power set of $A$ (set of all subsets)

## 2. Basic operations

### Membership and equality

- $x \in A$: $x$ is an element of $A$
- $x \notin A$: $x$ is not an element of $A$
- $A = B$: $A$ and $B$ have the same elements (extensionality)

### Subset and superset

- $A \subseteq B$: every element of $A$ is in $B$ ($A$ is a subset of $B$)
- $A \subsetneq B$: $A \subseteq B$ and $A \neq B$ (proper subset)
- $A \supseteq B$: $B \subseteq A$ ($A$ is a superset of $B$)

### Union, intersection, difference, complement

- $A \cup B = \{x : x \in A \text{ or } x \in B\}$: union
- $A \cap B = \{x : x \in A \text{ and } x \in B\}$: intersection
- $A \setminus B = \{x : x \in A \text{ and } x \notin B\}$: set difference
- $A^c = \{x : x \notin A\}$: complement (relative to universe $U$)

### Properties

**Commutativity**: $A \cup B = B \cup A$; $A \cap B = B \cap A$

**Associativity**: $(A \cup B) \cup C = A \cup (B \cup C)$; $(A \cap B) \cap C = A \cap (B \cap C)$

**Distributivity**: $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$; $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$

**Identity**: $A \cup \emptyset = A$; $A \cap U = A$

**Complement**: $A \cup A^c = U$; $A \cap A^c = \emptyset$

**De Morgan's laws**: $(A \cup B)^c = A^c \cap B^c$; $(A \cap B)^c = A^c \cup B^c$

## 3. Cartesian product

The **Cartesian product** $A \times B = \{(a, b) : a \in A, b \in B\}$ — set of ordered pairs.

Properties:
- $|A \times B| = |A| \cdot |B|$ (for finite sets)
- $A \times (B \times C) \neq (A \times B) \times C$ (non-associative, but isomorphic)
- $A \times B \neq B \times A$ (non-commutative, unless $A = B$ or one is empty)

**Example**: $\{1,2\} \times \{a,b,c\} = \{(1,a), (1,b), (1,c), (2,a), (2,b), (2,c)\}$ — 6 elements.

## 4. Power set

The **power set** $\mathcal{P}(A) = \{B : B \subseteq A\}$ — set of all subsets.

**Theorem**: $|\mathcal{P}(A)| = 2^{|A|}$ for finite $A$.

**Proof**: each element of $A$ is either in a subset or not — $2^{|A|}$ choices.

**Example**: $\mathcal{P}(\{1,2\}) = \{\emptyset, \{1\}, \{2\}, \{1,2\}\}$ — 4 elements.

## 5. Cardinality

### Finite sets

The **cardinality** $|A|$ is the number of elements. Two finite sets have the same cardinality iff there's a bijection between them.

**Pigeonhole principle**: if $|A| > |B|$, there's no injection $A \to B$ — some element of $B$ must be the image of multiple elements of $A$.

### Infinite sets

Cantor defined cardinality for infinite sets via bijections:
- $|A| = |B|$ iff there's a bijection $A \to B$
- $|A| \leq |B|$ iff there's an injection $A \to B$
- $|A| < |B|$ iff there's an injection but no bijection

### Countable sets

A set is **countable** if it's finite or has the same cardinality as $\mathbb{N}$ (denoted $\aleph_0$).

**Examples**:
- $\mathbb{Z}$ is countable: $0, 1, -1, 2, -2, \ldots$
- $\mathbb{Q}$ is countable: enumerate by denominator
- $\mathbb{R}$ is **uncountable** (Cantor's diagonal argument)
- $\mathcal{P}(\mathbb{N})$ is uncountable

### Cantor's theorem

**Theorem**: For any set $A$, $|A| < |\mathcal{P}(A)|$.

**Proof sketch**: Suppose there's a bijection $f: A \to \mathcal{P}(A)$. Define $D = \{a \in A : a \notin f(a)\}$. Then $D \in \mathcal{P}(A)$, so $D = f(d)$ for some $d \in A$. But $d \in D$ iff $d \notin f(d) = D$ — contradiction.

**Significance**: there are infinitely many cardinalities — $\aleph_0 < 2^{\aleph_0} < 2^{2^{\aleph_0}} < \ldots$

### The continuum hypothesis

Is there a cardinality between $\aleph_0$ and $2^{\aleph_0}$? Cantor conjectured no; Gödel and Cohen proved it's independent of ZFC (neither provable nor disprovable). The hypothesis remains open.

## 6. Set identities and proofs

### Proving set equality

To prove $A = B$, show $A \subseteq B$ and $B \subseteq A$:
- $A \subseteq B$: take arbitrary $x \in A$, show $x \in B$
- $B \subseteq A$: take arbitrary $x \in B$, show $x \in A$

### Venn diagrams

Visual representation of sets as regions in a plane. Useful for intuition but not proofs — must be verified by formal reasoning.

## 7. Applications in computing

### Data structures

Sets are fundamental data structures:
- **Hash sets**: implement set membership in O(1) average time
- **Trees**: implement ordered sets (e.g., balanced BSTs)
- **Bitsets**: represent sets of integers as bit vectors

### Database theory

Relational databases are based on set theory:
- **Relations** are sets of tuples
- **Queries** are set operations (union, intersection, difference, join)
- **Relational algebra** formalizes query semantics

### Formal methods

Set theory underlies:
- **Type systems**: types as sets of values
- **Specification languages**: Z, B use set theory
- **Proof assistants**: Coq, Isabelle based on type theory (related to set theory)

## 8. Paradoxes and foundations

### Russell's paradox

"The set of all sets that are not members of themselves" — leads to contradiction. This motivated axiomatic set theory (ZFC) which restricts set formation.

### ZFC axioms

- **Extensionality**: sets with same elements are equal
- **Pairing**: for any $a, b$, there's a set $\{a, b\}$
- **Union**: union of a set of sets is a set
- **Power set**: power set of a set is a set
- **Infinity**: there's an infinite set
- **Separation**: subsets defined by properties are sets
- **Replacement**: images of sets under functions are sets
- **Foundation**: no set is an element of itself (well-foundedness)
- **Choice**: every collection of nonempty sets has a choice function (independent of ZF, controversial)

## 9. Ordinals, cardinals, and the cumulative hierarchy

### Von Neumann ordinals

The standard construction of the natural numbers inside set theory uses **von Neumann ordinals**:
$$0 = \emptyset, \quad 1 = \{0\} = \{\emptyset\}, \quad 2 = \{0,1\} = \{\emptyset, \{\emptyset\}\}, \quad \ldots$$
In general $n+1 = n \cup \{n\}$. Each ordinal is the set of all smaller ordinals. This gives a canonical well-ordering: $\alpha < \beta$ iff $\alpha \in \beta$.

The first infinite ordinal is $\omega = \{0, 1, 2, \ldots\} = \mathbb{N}$. Then $\omega + 1 = \omega \cup \{\omega\}$, $\omega + 2$, \ldots, $\omega \cdot 2 = \omega + \omega$, and so on through $\omega^2$, $\omega^\omega$, $\varepsilon_0$ (the first ordinal with $\omega^{\varepsilon_0} = \varepsilon_0$). Ordinal arithmetic is **non-commutative**: $1 + \omega = \omega$ but $\omega + 1 > \omega$.

### Cardinals

A **cardinal number** is an initial ordinal — the least ordinal of its cardinality. $\aleph_0 = |\mathbb{N}|$, $\aleph_1$ = least uncountable cardinal, etc. The **continuum** $\mathfrak{c} = 2^{\aleph_0} = |\mathbb{R}| = |\mathcal{P}(\mathbb{N})|$.

**Theorem (Cantor–Bernstein–Schröder).** If there exist injections $A \to B$ and $B \to A$, then there exists a bijection $A \to B$, i.e., $|A| = |B|$.

This is the workhorse for comparing cardinalities: one never needs to construct the bijection explicitly, only the two injections. The proof uses a chain decomposition of $A \cup B$ into orbits under the two injections.

### The cumulative hierarchy

ZFC builds the universe of sets in stages:
$$V_0 = \emptyset, \quad V_{\alpha+1} = \mathcal{P}(V_\alpha), \quad V_\lambda = \bigcup_{\alpha < \lambda} V_\alpha \text{ for limit } \lambda.$$
$V = \bigcup_\alpha V_\alpha$ is the class of all sets. Every set appears at some stage; the **rank** of a set is the least $\alpha$ with $x \in V_{\alpha+1}$. The Foundation axiom guarantees this hierarchy is well-founded — every set is built from $\emptyset$ by iterated power sets, which is what makes structural induction on sets possible.

## 10. Proving set identities and cardinality results

### De Morgan's laws — formal proof

**Claim.** $(A \cup B)^c = A^c \cap B^c$.

**Proof.** Show both inclusions.

($\subseteq$) Let $x \in (A \cup B)^c$. Then $x \notin A \cup B$, i.e., $x \notin A$ and $x \notin B$ (since membership in the union requires membership in at least one). Hence $x \in A^c$ and $x \in B^c$, so $x \in A^c \cap B^c$.

($\supseteq$) Let $x \in A^c \cap B^c$. Then $x \notin A$ and $x \notin B$. If $x \in A \cup B$, then $x \in A$ or $x \in B$ — contradiction. So $x \notin A \cup B$, i.e., $x \in (A \cup B)^c$. $\square$

The distributive law $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ is proved identically: unfold definitions, both sides reduce to "$x \in A$ and ($x \in B$ or $x \in C$)".

### Countability proofs, done carefully

**Theorem.** $\mathbb{Q}$ is countable.

**Proof.** Every rational is a ratio $p/q$ with $p \in \mathbb{Z}$, $q \in \mathbb{Z}^+$, in lowest terms. The map $(p, q) \mapsto p/q$ from $\mathbb{Z} \times \mathbb{Z}^+$ onto $\mathbb{Q}$ shows $\mathbb{Q}$ is a quotient of a countable set. Since $\mathbb{Z}$ is countable (explicit bijection $0,1,-1,2,-2,\ldots$) and a countable product of countable sets is countable (the Cantor pairing function $\pi(m,n) = \frac{(m+n)(m+n+1)}{2} + n$ gives an explicit bijection $\mathbb{N} \times \mathbb{N} \to \mathbb{N}$), $\mathbb{Z} \times \mathbb{Z}^+$ is countable, and any quotient of a countable set is countable. $\square$

**Theorem (Cantor).** $\mathbb{R}$ is uncountable.

**Proof.** Suppose $f : \mathbb{N} \to \mathbb{R}$ enumerates all reals. Write $f(n)$ in decimal (choosing the non-terminating expansion when ambiguous). Define $x$ digit-by-digit: the $n$-th decimal digit of $x$ differs from the $n$-th digit of $f(n)$ (e.g., digit $d$ maps to $d+1 \bmod 10$, avoiding the ambiguity issue). Then $x \neq f(n)$ for all $n$ — contradiction. $\square$

**Theorem.** $|\mathcal{P}(\mathbb{N})| = |\mathbb{R}| = \mathfrak{c}$, and $\mathfrak{c} > \aleph_0$.

**Proof sketch.** Each subset $S \subseteq \mathbb{N}$ corresponds to its characteristic function $\chi_S : \mathbb{N} \to \{0,1\}$, giving $\mathcal{P}(\mathbb{N}) \cong \{0,1\}^{\mathbb{N}}$. Every infinite binary sequence encodes a real in $[0,1]$ via binary expansion (non-unique at dyadics, but countable ambiguity does not affect cardinality); conversely every real's binary digits give a sequence. So $|\{0,1\}^{\mathbb{N}}| = \mathfrak{c}$. Cantor's theorem gives $\mathfrak{c} = 2^{\aleph_0} > \aleph_0$. $\square$

### Worked example: the pairing function

The Cantor pairing $\pi(m,n) = \frac{(m+n)(m+n+1)}{2} + n$ enumerates $\mathbb{N} \times \mathbb{N}$ along diagonals: $\pi(0,0)=0$, $\pi(1,0)=1$, $\pi(0,1)=2$, $\pi(2,0)=3$, $\pi(1,1)=4$, $\pi(0,2)=5$, \ldots This is the theoretical basis of pairing heaps' analysis and of "decode the index" tricks in flat array encodings of trees.

## 11. Advanced applications in computing

### Bitvectors and finite sets

When the universe is small and fixed — e.g., a 64-bit register, a page table with 2^12 entries, a set of pixels in an image — sets are represented as **bitvectors**: membership of $x$ is bit $x$ of the vector. Union becomes bitwise OR, intersection bitwise AND, complement bitwise NOT, symmetric difference XOR. This is why CPU instruction sets include AND/OR/XOR/NOT and why GPU shader languages expose them directly: set operations on bitvectors are single-cycle operations, whereas hash-set operations cost memory and branching.

### Bloom filters and approximate membership

A **Bloom filter** is a probabilistic set-membership structure: a bitvector of $m$ bits plus $k$ hash functions. Insert $x$ by setting bits $h_1(x), \ldots, h_k(x)$; query returns "definitely not in set" if any bit is 0, else "probably in set." The false-positive rate is $\approx (1 - e^{-kn/m})^k$, optimized near $k \approx (m/n)\ln 2$. Bloom filters power Cassandra/ScyllaDB memtable membership, CDNs' URL deduplication, and Bitcoin's SPV (simplified payment verification) — cases where a one-sided error is acceptable and memory is scarce. The underlying math is inclusion-exclusion over the bitvector: the probability a given bit stays 0 after $n$ insertions of $k$ hashes each is $(1 - 1/m)^{kn} \approx e^{-kn/m}$.

### Union-find and disjoint-set forests

The **disjoint-set (union–find)** data structure maintains a partition of a universe under union and membership queries, with near-constant amortized time $O(\alpha(n))$ where $\alpha$ is the inverse Ackermann function — a direct consequence of union-by-rank plus path compression, analyzed via a potential-function argument over the forest structure. Applications: Kruskal's MST algorithm (nearly linear time), connected components in graphs, percolation thresholds, and equivalence-class maintenance in compilers (union-find powers SSA construction and type inference).

### Type theory and the cumulative hierarchy

The von Neumann hierarchy is the set-theoretic shadow of **type universes**: $V_0 \subset V_1 \subset \cdots$ parallels $\mathrm{Type}_0 : \mathrm{Type}_1 : \mathrm{Type}_2 : \cdots$ in Martin-Löf type theory and Coq's `Type`/`Set`/`Prop` hierarchy. Girard's paradox shows that an *unrestricted* type-in-type universe is inconsistent — the type-theoretic analogue of Russell's paradox — which is why proof assistants stratify universes. This connection is why ZFC-style set theory remains relevant to the semantics of dependently typed languages.

### Exercises

1. Prove $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ by element chasing.
2. Show $|A \cup B| = |A| + |B| - |A \cap B|$ for finite sets, and generalize to three sets (inclusion–exclusion).
3. Prove that if $A \subseteq B \subseteq C$ and $|A| = |C|$ for finite sets, then $A = B = C$.
4. Give an explicit bijection between $\mathbb{R}$ and $(0,1)$ using the tangent function, and explain why cardinality arguments alone suffice without it.
5. Compute $|\mathcal{P}(A \times B)|$ in terms of $|A|, |B|$ for finite sets; compare with $|\mathcal{P}(A) \times \mathcal{P}(B)|$.
6. Show that the set of finite binary strings is countable, and that the set of infinite binary strings is uncountable — relate to $\{0,1\}^{<\omega}$ vs $\{0,1\}^\omega$ in formal language theory.
7. A Bloom filter with $m = 1000$ bits, $k = 7$ hashes stores $n = 100$ elements. Estimate the false-positive rate; what $k$ minimizes it?

## 12. Classes, consistency, and philosophical notes

### Sets vs. classes

Naive set theory cannot distinguish "collection" from "set": Russell's paradox $R = \{x : x \notin x\}$ shows some collections cannot be sets. ZFC resolves this by stratification: a **class** is any definable collection (e.g., "all sets," "all ordinals" — proper classes, too large to be sets), while a **set** is a class that is a member of another class. Formally, ZFC has only sets; classes are definable predicates $\varphi(x)$, written $\{x : \varphi(x)\}$ informally. The **separation axiom** guarantees $\{x \in A : \varphi(x)\}$ is a set whenever $A$ is — bounding comprehension inside an existing set is what prevents $R$ from existing (there is no universal set $U$ to separate from).

### Independence phenomena

Several natural questions are **independent of ZFC** — provable neither way:

- **Continuum hypothesis**: $\aleph_1 = 2^{\aleph_0}$? (Gödel 1938: consistent with ZFC; Cohen 1963: its negation consistent — via forcing.)
- **Axiom of choice**: independent of ZF (Gödel: consistent via constructible universe $L$; Cohen: its negation consistent via permutation models).
- **Suslin's hypothesis, diamond principles, large cardinal axioms**: a rich landscape of independence, showing ZFC is far from a complete description of set-theoretic truth.

For computer science this matters practically: results like "every vector space has a basis" (equivalent to AC) or "every set can be well-ordered" are used freely in mathematics but fail in constructive/type-theoretic foundations (e.g., Agda, Coq without axioms), where only countable/constructive choice is available. This is why formal verification projects sometimes assume choice explicitly.

### Alternative foundations

- **Type theory** (Martin-Löf): propositions-as-types; basis of Coq, Agda, Lean.
- **Category theory**: ETCS (Lawvere–Tierney) axiomatizes the category of sets without membership.
- **NF (New Foundations)**, **positive set theory**, and **Quine's systems**: attempts to rehabilitate naive comprehension with restricted formulas.
- **Homotopy type theory / univalent foundations** (HoTT): identifies isomorphic structures, used in the UniMath project.

All are equiconsistent-ish alternatives, but ZFC remains the de facto foundation for classical mathematics.

### Exercises (continued)

8. Prove the second De Morgan law $(A \cap B)^c = A^c \cup B^c$ by element chasing.
9. Show that $\mathcal{P}(A) \subseteq \mathcal{P}(B)$ does not imply $A \subseteq B$; find a counterexample.
10. Explain why the class of all sets cannot be a set (use the Separation axiom to derive Russell's paradox if it were).
11. Prove that the set of algebraic numbers is countable: each is a root of a polynomial with integer coefficients, and there are countably many such polynomials.
12. Show that there is no surjection $\mathbb{R} \to \mathcal{P}(\mathbb{R})$ — generalize Cantor's diagonal argument.
13. Prove that the union of countably many countable sets is countable (use a pairing function to enumerate $\bigcup_n A_n$).
14. Show that $\mathcal{P}(\mathbb{N})$ is uncountable by adapting the diagonal argument to characteristic functions.
15. Prove that if $f: A \to B$ is injective then $|A| \le |B|$, and dually that a surjection $A \twoheadrightarrow B$ gives $|B| \le |A|$ — be careful about which direction requires choice.

## 13. The algebra of sets: more identities, characteristic functions, and a counterexample

### Characteristic functions as a proof technique

For $A$ inside a universe $U$, the **characteristic function** $\chi_A : U \to \{0,1\}$ is defined by $\chi_A(x) = 1$ iff $x \in A$. This gives a powerful translation device: every set operation becomes a pointwise operation on functions,
$$\chi_{A \cup B} = \max(\chi_A, \chi_B), \quad \chi_{A \cap B} = \min(\chi_A, \chi_B), \quad \chi_{A^c} = 1 - \chi_A, \quad \chi_{A \setminus B} = \chi_A \cdot (1 - \chi_B).$$
Since pointwise operations on functions into a commutative ring are commutative and associative, *all* the standard set identities (commutativity, associativity, idempotence, absorption) become trivial one-line verifications. For example, absorption: $\chi_{A \cap (A \cup B)} = \min(\chi_A, \max(\chi_A, \chi_B)) = \chi_A$ because $\min(a, \max(a,b)) = a$ for $a, b \in \{0,1\}$ — in fact for any $a, b \in [0,1]$. This technique extends: $\chi_{A \triangle B} = \chi_A + \chi_B - 2\chi_A\chi_B$ for the symmetric difference, which is exactly XOR when the values are bits — the set-theoretic origin of the XOR gate.

### Theorem (inclusion–exclusion for two sets)

For finite sets $A, B$ inside a universe:
$$|A \cup B| = |A| + |B| - |A \cap B|.$$

**Proof.** Partition $A \cup B$ into three disjoint pieces: $A \setminus B$, $A \cap B$, $B \setminus A$. Then $|A \cup B| = |A \setminus B| + |A \cap B| + |B \setminus A|$. Also $|A| = |A \setminus B| + |A \cap B|$ and $|B| = |B \setminus A| + |A \cap B|$. Adding: $|A| + |B| = |A \cup B| + |A \cap B|$, and rearranging gives the claim. $\square$

The same partition argument yields the **symmetry identity** $|A \setminus B| = |A| - |A \cap B|$ and underlies every sieve argument: elements of $A \cap B$ are counted twice in $|A| + |B|$ but once in the union, so one copy must be subtracted.

### Worked example: symmetric difference and indicator arithmetic

Let $U = \{1,2,3,4,5\}$, $A = \{1,2,4\}$, $B = \{2,3,4\}$. Then $A \triangle B = (A \setminus B) \cup (B \setminus A) = \{1,3\}$. Via characteristic functions: $\chi_A = (1,1,0,1,0)$, $\chi_B = (0,1,1,1,0)$, and $\chi_A + \chi_B - 2\chi_A\chi_B = (1, 0, 1, 0, 0)$, i.e., $\{1,3\}$. $\square$

Note the general distributive fact $(A \triangle B) \triangle C = A \triangle (B \triangle C)$ — symmetric difference is associative — because XOR of bits is associative. This makes $(\mathcal{P}(U), \triangle)$ an abelian group of exponent 2, isomorphic to $(\mathbb{Z}_2)^U$: sets under symmetric difference are literally vectors over $\mathbb{F}_2$, which is why XOR-based erasure codes (e.g., RAID-6, RAID-5 parity) treat parity blocks as symmetric differences of data blocks.

### Counterexample: a false set identity

It is *not* true that $A \setminus (B \cup C) = (A \setminus B) \cap (A \setminus C)$ — wait, actually this one **is** true. A genuine counterexample: $A \setminus (B \cap C) \neq (A \setminus B) \cap (A \setminus C)$. Take $A = \{1,2,3\}$, $B = \{1,2\}$, $C = \{2,3\}$: left side is $A \setminus \{2\} = \{1,3\}$; right side is $\{3\} \cap \{1\} = \emptyset$. The correct identity is $A \setminus (B \cap C) = (A \setminus B) \cup (A \setminus C)$ — difference turns intersections into unions, mirroring De Morgan. Mixing these up is a frequent bug in access-control code where permissions are set differences.

### CS application: Hamming distance and locality-sensitive hashing

Identifying a set $S \subseteq [d]$ with its characteristic vector in $\{0,1\}^d$, the **Hamming distance** $d_H(u,v)$ equals $|S_u \triangle S_v|$ — the cardinality of the symmetric difference. This reframes nearest-neighbor search: finding the closest stored set to a query set is finding the minimum-size symmetric difference. MinHash signatures estimate exactly this: for random permutations $\pi$ of $[d]$, $\Pr[\min \pi(S_u) = \min \pi(S_v)] = |S_u \cap S_v| / |S_u \cup S_v| = 1 - d_H/|S_u \cup S_v|$, the **Jaccard similarity**. LSH families turn this into sublinear approximate nearest-neighbor search — the mathematics behind duplicate detection, document similarity (MinHash + LSH in Apache Spark), and near-duplicate web page detection.

### Exercises (continued)

16. Prove $(A \triangle B)^c = A^c \triangle B = A \triangle B^c$ using characteristic functions.
17. Show that $(\mathcal{P}(U), \triangle, \emptyset)$ is an abelian group and that $\mathcal{P}(U) \cong \mathbb{Z}_2^{|U|}$.
18. Prove the three-set inclusion–exclusion formula $|A \cup B \cup C| = |A|+|B|+|C| - |A\cap B| - |A\cap C| - |B\cap C| + |A\cap B\cap C|$ by partitioning into the 8 Venn regions.
19. A RAID-5 stripe stores blocks $D_1, D_2, D_3$ and parity $P = D_1 \triangle D_2 \triangle D_3$. Show any single block can be reconstructed from the other three; explain why RAID-5 tolerates exactly one failure.
20. Verify the MinHash identity $\Pr[\min \pi(A) = \min \pi(B)] = J(A,B)$ for a concrete example with $|A \cup B| = 4$ by enumerating permutations.

### Further reading

- Halmos, *Naive Set Theory* — the classic concise exposition; reprinted by Springer.
- Enderton, *Elements of Set Theory* — rigorous ZFC development with the cumulative hierarchy.
- Jech, *Set Theory* (3rd ed.) — the comprehensive reference for independence results.
- Devroye & Kruszewski or the original Broder et al. papers on MinHash/LSH — *"Min-wise independent permutations"* (1998) and *"On the resemblance and containment of documents"* (1997).
- Hamming, *"Error detecting and error correcting codes"* (1950) — the origin of Hamming distance.

## 14. Summary

Set theory provides the foundational language of mathematics and computer science. Sets, their operations (union, intersection, complement), and their properties (cardinality, power sets) are the building blocks for relations, functions, graphs, and formal systems. Cantor's work on infinite sets revealed the hierarchy of infinities, while axiomatic set theory (ZFC) provides a rigorous foundation. In computing, sets underlie data structures, database theory, and formal methods — making set theory essential for both theoretical understanding and practical implementation.
