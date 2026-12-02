---
id: dm-combinatorics-counting
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Combinatorics: Counting Principles and Techniques"
domain: discrete_mathematics
subdomain: combinatorics
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "Fundamental counting techniques: permutations, combinations, binomial coefficients, inclusion-exclusion, pigeonhole, generating functions, and their applications in algorithm analysis and probability."
keywords: [combinatorics, permutations, combinations, binomial coefficients, inclusion-exclusion, pigeonhole, counting]
sources: [Stanley "Enumerative Combinatorics", Rosen "Discrete Mathematics", Graham "Concrete Mathematics"]
related: [dm-discrete-probability, dm-recurrence-relations, eq-inclusion-exclusion]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/03_DISCRETE_MATHEMATICS/05_combinatorics_counting.md
document_type: document
last_reviewed: 2026-11-24
---

# Combinatorics: Counting Principles and Techniques






## 1. Basic counting principles

### Sum rule

If a task can be done in $m$ ways or $n$ ways (mutually exclusive), it can be done in $m + n$ ways.

**Example**: choose a coffee or tea — 3 coffees + 2 teas = 5 choices.

### Product rule

If a task consists of two subtasks that can be done in $m$ and $n$ ways respectively, the combined task can be done in $m \cdot n$ ways.

**Example**: choose a shirt (5 options) and pants (3 options) = 15 outfits.

### Generalized product rule

For $k$ subtasks with $n_1, n_2, \ldots, n_k$ options: total = $n_1 \cdot n_2 \cdots n_k$.

## 2. Permutations

A **permutation** is an ordering of a set.

### Permutations of $n$ distinct objects

$P(n) = n! = n \cdot (n-1) \cdot (n-2) \cdots 1$

**Proof**: $n$ choices for first, $n-1$ for second, ..., 1 for last.

### Permutations of $n$ objects with repetitions

If there are $n$ objects with $n_1$ identical of type 1, $n_2$ identical of type 2, ..., $n_k$ identical of type $k$ (where $n_1 + \cdots + n_k = n$):

$$\frac{n!}{n_1! \cdot n_2! \cdots n_k!}$$

**Example**: arrange "MISSISSIPPI" (11 letters: 1 M, 4 I, 4 S, 2 P) = $\frac{11!}{1! \cdot 4! \cdot 4! \cdot 2!} = 34,650$.

### $r$-permutations

Number of ways to arrange $r$ objects chosen from $n$ distinct objects:

$$P(n, r) = \frac{n!}{(n-r)!}$$

**Example**: arrange 3 people from 10 for podium = $P(10,3) = 10 \cdot 9 \cdot 8 = 720$.

## 3. Combinations

A **combination** is a selection without regard to order.

### $r$-combinations of $n$ objects

$$C(n, r) = \binom{n}{r} = \frac{n!}{r!(n-r)!}$$

**Proof**: $\binom{n}{r} = \frac{P(n,r)}{r!}$ — divide permutations by orderings.

### Properties

- $\binom{n}{r} = \binom{n}{n-r}$ (symmetry)
- $\binom{n}{0} = \binom{n}{n} = 1$
- $\binom{n}{1} = n$

### Pascal's identity

$$\binom{n}{r} = \binom{n-1}{r-1} + \binom{n-1}{r}$$

**Proof**: count $r$-subsets of $\{1, \ldots, n\}$ by whether they contain $n$ or not.

### Binomial theorem

$$(x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^{n-k} y^k$$

**Corollaries**:
- $\sum_{k=0}^{n} \binom{n}{k} = 2^n$ (set $x = y = 1$)
- $\sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0$ for $n \geq 1$ (set $x = 1, y = -1$)

## 4. Inclusion-exclusion principle

For finite sets $A_1, \ldots, A_n$:

$$\left|\bigcup_{i=1}^{n} A_i\right| = \sum_{i} |A_i| - \sum_{i<j} |A_i \cap A_j| + \sum_{i<j<k} |A_i \cap A_j \cap A_k| - \cdots$$

**Proof sketch**: inclusion-exclusion corrects for overcounting. An element in exactly $k$ sets is counted $k$ times in the first sum, $\binom{k}{2}$ times subtracted in the second, etc. The alternating sum gives exactly 1.

### Applications

- **Counting derangements**: permutations with no fixed points = $!n = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!} \approx n!/e$.
- **Sieve of Eratosthenes**: count primes via inclusion-exclusion on multiples.
- **Surjections**: number of onto functions $A \to B$ = $\sum_{k=0}^{|B|} (-1)^k \binom{|B|}{k} (|B|-k)^{|A|}$.

## 5. Pigeonhole principle

**Theorem**: If $n + 1$ objects are placed into $n$ boxes, at least one box contains at least two objects.

**Generalization**: if $kn + 1$ objects are placed into $n$ boxes, at least one box contains at least $k + 1$ objects.

### Applications

- **Birthday paradox**: among 23 people, probability of shared birthday > 50%.
- **Ramsey theory**: any 2-coloring of edges of $K_6$ contains a monochromatic triangle.
- **Algorithm analysis**: hash table collisions, sorting lower bounds.

## 6. Generating functions

A **generating function** encodes a sequence $a_0, a_1, a_2, \ldots$ as a formal power series:

$$G(x) = \sum_{n=0}^{\infty} a_n x^n$$

**Operations**: addition, multiplication, differentiation correspond to sequence operations.

### Examples

- **Fibonacci**: $F(x) = \frac{x}{1 - x - x^2}$ generates $1, 1, 2, 3, 5, 8, \ldots$
- **Binomial coefficients**: $(1 + x)^n = \sum_{k=0}^{n} \binom{n}{k} x^k$
- **Partitions**: generating function for partitions of $n$

**Applications**: solving recurrences, counting combinatorial objects, proving identities.

## 7. Advanced techniques

### Recurrence relations

Many counting problems satisfy recurrences (see `dm-recurrence-relations.md`).

### Double counting

Count the same set in two ways to derive identities:

**Example**: $\sum_{k=0}^{n} \binom{n}{k} k = n 2^{n-1}$ — count pairs $(S, x)$ where $S \subseteq \{1,\ldots,n\}$ and $x \in S$.

### Bijective proofs

Show two sets have the same cardinality by constructing a bijection:

**Example**: $\binom{n}{k} = \binom{n}{n-k}$ — complement map $S \mapsto S^c$.

## 8. Applications in computing

### Algorithm analysis

- **Combinatorial bounds**: number of possible inputs, search space size.
- **Average-case analysis**: expected number of comparisons, probability of worst case.
- **Randomized algorithms**: probability of success, expected runtime.

### Probability

- **Counting favorable outcomes**: probability = favorable / total.
- **Birthday paradox**: collision probability in hashing.
- **Monte Carlo methods**: estimating probabilities via sampling.

### Cryptography

- **Key space size**: number of possible keys determines security.
- **Birthday attack**: collision finding in $O(\sqrt{n})$ time.
- **Combinatorial designs**: error-correcting codes, secret sharing.

## 9. Binomial coefficients: identities and proofs

### Pascal's triangle and the recurrence

Pascal's identity $\binom{n}{r} = \binom{n-1}{r-1} + \binom{n-1}{r}$ has a second proof: count $r$-subsets of $\{1,\ldots,n\}$ by conditioning on the *largest* element or by the standard "contains $n$ or not" argument. Iterating generates Pascal's triangle, whose rows are $\binom{n}{0}, \binom{n}{1}, \ldots, \binom{n}{n}$. The diagonal sums give Fibonacci numbers: $F_{n+1} = \sum_k \binom{n-k}{k}$ — provable by counting tilings of a $1 \times n$ board with squares and dominoes two ways.

### Vandermonde's identity

**Theorem.** $\displaystyle \binom{m+n}{r} = \sum_{k=0}^{r} \binom{m}{k} \binom{n}{r-k}$.

**Proof.** Choose an $r$-subset of an $(m+n)$-element set split into parts of size $m$ and $n$. If the subset takes $k$ elements from the first part and $r-k$ from the second, there are $\binom{m}{k}\binom{n}{r-k}$ choices; summing over $k$ counts all $r$-subsets exactly once. $\square$

**Application.** This is the convolution underlying the binomial theorem: $(1+x)^m (1+x)^n = (1+x)^{m+n}$, and comparing coefficients of $x^r$ gives Vandermonde. It also counts lattice paths: $\binom{m+n}{r}$ counts paths with $m$ horizontal and $n$ vertical steps; conditioning on where the path crosses a diagonal gives a Vandermonde convolution.

### Hockey-stick identity

**Theorem.** $\displaystyle \sum_{i=r}^{n} \binom{i}{r} = \binom{n+1}{r+1}$.

**Proof.** Count $(r+1)$-subsets of $\{1, \ldots, n+1\}$ by their *largest* element $i+1$: choosing the largest element as $i+1$ forces choosing $r$ more elements from $\{1,\ldots,i\}$, giving $\binom{i}{r}$ sets. Summing over possible largest elements yields the identity. $\square$

**Application.** In analysis of algorithms this appears constantly: the sum $\sum_{i=1}^{n} \binom{i}{2} = \binom{n+1}{3}$ counts triples, and $\sum_i \binom{i}{k}$ appears whenever an algorithm's cost is summed over problem sizes.

## 10. Stirling numbers, derangements, and Catalan numbers

### Stirling numbers of the second kind

$S(n,k)$ counts partitions of an $n$-element set into $k$ nonempty unlabeled blocks. Recurrence: $S(n,k) = k \cdot S(n-1,k) + S(n-1,k-1)$ (element $n$ joins an existing block — $k$ choices — or forms a singleton). With $S(n,0) = \delta_{n0}$, one obtains $S(n,k) = \frac{1}{k!}\sum_{j=0}^{k} (-1)^{k-j} \binom{k}{j} j^n$ by inclusion–exclusion on "block $j$ is empty." These count equivalence relations with exactly $k$ classes — hence they appear whenever a program partitions data into $k$ groups (e.g., hash-table bucket distributions).

### Derangements

A **derangement** is a permutation with no fixed point. The number $D_n$ satisfies $D_n = (n-1)(D_{n-1} + D_{n-2})$ and $D_n = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!}$, giving $D_n \approx n!/e$. Derangements count:

- Permutations where every element moves — the "no fixed point" constraint appears in scheduling (no task on its original machine), cryptography (deranged S-box layers), and the analysis of Quicksort's expected comparisons.
- **Rencontres numbers** generalize: permutations with exactly $k$ fixed points.

### Catalan numbers

$C_n = \frac{1}{n+1}\binom{2n}{n}$ counts an astonishing array of objects:

- Dyck paths (paths from $(0,0)$ to $(2n,0)$ never going below the axis);
- Binary trees with $n$ internal nodes;
- Ways to triangulate a convex $(n+2)$-gon;
- Valid parenthesizations of $n+1$ pairs;
- Stack-sortable permutations of length $n$;
- Non-crossing partitions of an $n$-element set.

The common thread is a recursive decomposition: every Catalan object splits into two smaller Catalan objects, giving $C_n = \sum_{i=0}^{n-1} C_i C_{n-1-i}$, $C_0 = 1$ — solved by the generating function $C(x) = 1 + xC(x)^2$, hence $C(x) = \frac{1 - \sqrt{1-4x}}{2x}$.

**CS relevance.** Catalan numbers bound the number of distinct parse trees for ambiguous grammars — a grammar whose language has Catalan-many parses per string is maximally ambiguous, which is why LR parsers and grammar factoring matter. They also count the number of distinct binary search tree shapes on $n$ keys, relevant to average-case BST analysis.

## 11. Generating functions: method and worked examples

### Ordinary generating functions (OGF)

For a sequence $(a_n)$, the OGF is $A(x) = \sum_{n \ge 0} a_n x^n$, treated as a **formal** power series (no convergence needed — coefficients are all that matter). Key operations:

- $A(x) + B(x)$ adds sequences;
- $A(x)B(x) = \sum_n (\sum_{k} a_k b_{n-k}) x^n$ — coefficient is the **convolution**;
- $x \frac{d}{dx} A(x) = \sum_n n a_n x^n$ — multiplies by index;
- $A(x^k)$ samples every $k$-th term.

**Example (Fibonacci).** $F_{n+2} = F_{n+1} + F_n$ with $F_0 = 0, F_1 = 1$. Then $F(x) = x + xF(x) + x^2 F(x)$, so $F(x) = \frac{x}{1 - x - x^2}$. Partial fractions give Binet's formula $F_n = \frac{\varphi^n - \psi^n}{\sqrt5}$, $\varphi = \frac{1+\sqrt5}{2}$.

**Example (Catalan).** As above, $C(x) = 1 + xC(x)^2$; Lagrange inversion extracts $[x^n]C(x) = \frac{1}{n+1}\binom{2n}{n}$ without solving the quadratic explicitly.

### Exponential generating functions (EGF)

For labelled structures, the EGF is $\hat A(x) = \sum_n a_n \frac{x^n}{n!}$. Products of EGFs correspond to labelled products: if $a_n$ counts structures on an $n$-element label set and $b_n$ likewise, then $\hat A(x)\hat B(x)$ counts pairs where labels are partitioned between the two structures — the $\frac{x^n}{n!}$ normalization absorbs the $\binom{n}{k}$ choices of which labels go where.

**Example.** The EGF for permutations by number of cycles is $\sum_n n! \frac{x^n}{n!} \cdot$ — specifically, permutations of $n$ elements with $k$ cycles are counted by unsigned Stirling numbers of the first kind $c(n,k)$, and $\sum_k c(n,k) x^k$ relates to the rising factorial $x(x+1)\cdots(x+n-1)$; the EGF over $n$ is $-\ln(1-x)$ for cycles. This machinery yields the exponential formula: EGF of connected structures exponentiates to EGF of all structures — the basis of analytic combinatorics (Flajolet–Sedgewick).

### Solving recurrences by generating functions — worked

**Problem.** Let $a_n$ count binary strings of length $n$ with no two consecutive 1s. Find $a_n$.

Condition on the last symbol: $a_n = a_{n-1}$ (ends in 0) $+ a_{n-2}$ (ends in 10) — the Fibonacci recurrence! With $a_0 = a_1 = 1$: $A(x) = \frac{1}{1 - x - x^2}$, giving $a_n = F_{n+1}$. Check: strings of length 3 avoiding "11": 000,001,010,100,101 → 5 $= F_4$. $\square$

## 12. Further applications and exercises

### More applications in computing

- ** balls-into-bins analysis**: $n$ balls into $n$ bins has expected max load $\Theta(\log n / \log\log n)$ — proved via Poissonization and inclusion–exclusion; this bound governs hash-table and consistent-hashing performance.
- **Counting linear extensions** of posets (#P-complete) vs. sorting lower bounds.
- **Enumeration in cryptography**: counting keys, nonces, and collision structures; birthday bounds $\Theta(\sqrt{N})$.
- **Combinatorial species / analytic combinatorics**: used in the analysis of random trees (BSTs, tries, Galton–Watson processes) and in average-case complexity of algorithms like Quicksort ($2n\ln n$ expected comparisons — derivable by counting permutations where a given element is the $k$-th smallest pivot).

### Exercises

1. Prove $\sum_{k=0}^{n} \binom{n}{k}^2 = \binom{2n}{n}$ (Vandermonde with $m=n=r=n$; give a combinatorial proof).
2. Count the number of ways to place $n$ non-attacking rooks on an $n \times n$ board ($n!$) vs. ways to place $n$ non-attacking kings — explain why the latter is harder.
3. Derive the recurrence for $S(n,k)$ and compute $S(4,2) = 7$ explicitly.
4. Use generating functions to solve $a_n = 3a_{n-1} - 2a_{n-2}$, $a_0 = 1, a_1 = 2$.
5. Show that the number of ways to write $n$ as an ordered sum of positive integers (compositions) is $2^{n-1}$, and as an unordered sum (partitions) grows subexponentially — relate to partition generating function $\prod_{k\ge1}(1-x^k)^{-1}$.
6. Prove the hockey-stick identity combinatorially (largest element argument) and algebraically (telescoping via Pascal).
7. A hash table has $m$ slots and stores $n$ keys uniformly at random. Using inclusion–exclusion, estimate the probability that some slot is empty; for what $n/m$ does this drop below $1\%$?
8. Prove that the number of functions $f: [n] \to [n]$ that are idempotent ($f(f(x)) = f(x)$) equals $\sum_{k=1}^{n} \binom{n}{k} k^{n-k}$ — count by choosing the image set and then assigning each element either to itself-image or freely.

## 13. Double counting, the probabilistic method, and Ramsey theory

### The handshake lemma and its descendants

**Theorem (handshake lemma).** In any finite graph $G = (V,E)$, $\sum_{v \in V} \deg(v) = 2|E|$.

**Proof.** Count the set $S = \{(v, e) : v \in e\}$ of vertex–edge incidences in two ways. Summing over vertices gives $\sum_v \deg(v)$; summing over edges gives $2|E|$ since each edge has exactly two endpoints. $\square$

**Corollary.** Every graph has an even number of odd-degree vertices.

This is the archetype of **double counting**: prove an identity by counting one finite set two different ways. Other classics:

- $\sum_{k} \binom{n}{k} = 2^n$ — count subsets by size, or note subsets correspond to binary strings.
- $\sum_{k} k\binom{n}{k} = n2^{n-1}$ — count pairs $(S, x)$ with $x \in S \subseteq [n]$: choose $S$ then $x \in S$ ($\sum_S |S|$) or choose $x$ then any subset of remaining ($n \cdot 2^{n-1}$).
- $\sum_k \binom{n}{k}\binom{m}{r-k} = \binom{n+m}{r}$ — Vandermonde, counting $r$-subsets of a disjoint union.

### The probabilistic method

P. Erdős's insight: to prove an object with property $P$ exists, show a random object has $P$ with positive probability — no construction needed.

**Example (Ramsey lower bound).** The Ramsey number $R(3,3) = 6$: any 2-coloring of $K_6$'s edges has a monochromatic triangle, but $K_5$ admits a coloring without one (the 5-cycle coloring). The upper bound proof is a double-counting/pigeonhole argument: in any red/blue coloring of $K_6$, some vertex has ≥3 red edges (pigeonhole: 5 edges, 2 colors) — say $v$ connects red to $a,b,c$; among $a,b,c$ some pair must be red (else all blue gives a blue triangle with... the standard argument: if any of $ab, bc, ca$ is red, that plus $v$ forms a red triangle; if all are blue, $abc$ is a blue triangle). This is the simplest Ramsey argument and generalizes to $R(s,t) \le \binom{s+t-2}{s-1}$.

**Example (existence of high-girth/high-chromatic graphs).** Erdős proved graphs with arbitrarily high girth and chromatic number exist by showing a random graph $G(n,p)$ with suitable $p$ has, with positive probability, no short cycles and no small coloring — the probabilistic method's most famous application, showing chromatic number is not bounded by local structure.

### Ramsey theory and van der Waerden

Ramsey theory studies unavoidable structure: $R(s,t)$ guarantees monochromatic cliques in edge-colorings. The **van der Waerden theorem** guarantees monochromatic arithmetic progressions in finite colorings of $\mathbb{N}$ — its proof (via focusing/color-focusing argument) is a landmark of combinatorics with applications to Szemerédi's theorem and to lower bounds in arithmetic complexity.

## 14. Rook polynomials, permanents, and more double counting

### Rook numbers

Place $k$ non-attacking rooks on an $m \times n$ board (no two in the same row or column). The count is $\binom{m}{k}\binom{n}{k}k! = \frac{m!}{(m-k)!} \cdot \frac{n!}{(n-k)!} \cdot \frac{1}{k!}$... more precisely: choose $k$ rows, $k$ columns, then a bijection between them: $\binom{m}{k}\binom{n}{k}k!$. For a board with forbidden cells (a **rook board**), the count is given by the **rook polynomial** $R_B(x) = \sum_k r_k x^k$ where $r_k$ counts placements of $k$ non-attacking rooks. The numbers $r_k$ satisfy a reciprocity with the permanent: the number of ways to place $n$ non-attacking rooks on an $n \times n$ board with forbidden positions is the permanent of the allowed-positions matrix — the permanent is #P-complete to compute exactly (Valiant), which is why counting perfect matchings in bipartite graphs is hard while finding one is easy (Hopcroft–Karp).

**Worked example.** Number of $3 \times 3$ permutation matrices avoiding the diagonal (derangement-like for rooks): total $3! = 6$; subtract those with a rook on the diagonal — inclusion–exclusion gives the rencontres number $D_3 = 2$ (the two 3-cycles). Indeed $r_3$ for the board minus diagonal equals $!3 = 2$.

### More identities via double counting

- **Erdős–Szekeres monotone subsequence bound**: any sequence of $(r-1)(s-1)+1$ distinct reals contains an increasing subsequence of length $r$ or a decreasing one of length $s$. Proof: assign each position the pair $(\text{length of longest increasing ending here}, \text{length of longest decreasing ending here})$; these pairs are distinct (if $i < j$ and $x_i < x_j$ then the first components differ), so by pigeonhole some pair must exceed the bounds — forcing a long subsequence. This is the combinatorial heart of the theorem and a model for "product of parameters" pigeonhole arguments.
- **Sperner's theorem**: the largest antichain in the Boolean lattice $2^{[n]}$ has size $\binom{n}{\lfloor n/2 \rfloor}$. Proof via the LYM inequality: every maximal chain meets an antichain $\mathcal{A}$ in at most one set, and a set of size $k$ lies on $k!(n-k)!$ of the $n!$ maximal chains, so $\sum_{A \in \mathcal{A}} \frac{1}{\binom{n}{|A|}} \le 1$; since $\binom{n}{k} \le \binom{n}{\lfloor n/2 \rfloor}$, $|\mathcal{A}| \le \binom{n}{\lfloor n/2 \rfloor}$. This is a beautiful example of counting chains through a poset.

## 15. Summary

Combinatorics provides the tools for counting discrete structures: permutations (orderings), combinations (selections), binomial coefficients (choose), inclusion-exclusion (overlapping sets), pigeonhole (inevitable collisions), and generating functions (sequence encoding). These techniques are essential for algorithm analysis, probability, cryptography, and any domain involving discrete choices. The art of combinatorics is choosing the right technique — sometimes a simple bijection, sometimes a complex generating function — to count what you need.
