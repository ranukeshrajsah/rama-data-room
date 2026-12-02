---
id: dm-mathematical-induction
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Mathematical Induction: Proof Technique"
domain: discrete_mathematics
subdomain: proof_techniques
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "Mathematical induction: weak and strong induction, structural induction, well-ordering principle, and applications in proving properties of algorithms and recursive structures."
keywords: [mathematical induction, strong induction, structural induction, well-ordering, proof technique]
sources: [Rosen "Discrete Mathematics", Enderton "A Mathematical Introduction to Logic", Cormen "Introduction to Algorithms"]
related: [dm-recurrence-relations, dm-graph-theory, dm-trees]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/03_DISCRETE_MATHEMATICS/12_mathematical_induction.md
document_type: document
last_reviewed: 2026-11-24
---

# Mathematical Induction: Proof Technique

## 1. The principle

**Weak induction**: To prove $P(n)$ for all integers $n \geq n_0$:

1. **Base case**: prove $P(n_0)$
2. **Inductive step**: assume $P(k)$ for some $k \geq n_0$ (inductive hypothesis), prove $P(k+1)$

**Conclusion**: $P(n)$ holds for all $n \geq n_0$.

**Intuition**: if you can step from $n_0$ to $n_0 + 1$, and from any $k$ to $k+1$, you can reach every integer $\geq n_0$.

## 2. Examples

### Sum of first $n$ integers

**Claim**: $1 + 2 + \cdots + n = \frac{n(n+1)}{2}$ for all $n \geq 1$.

**Base**: $n = 1$: $1 = \frac{1 \cdot 2}{2} = 1$. ✓

**Inductive step**: assume true for $n = k$: $1 + \cdots + k = \frac{k(k+1)}{2}$.

For $n = k+1$:
$$1 + \cdots + k + (k+1) = \frac{k(k+1)}{2} + (k+1) = \frac{(k+1)(k+2)}{2}$$

✓

### Inequality

**Claim**: $2^n > n$ for all $n \geq 1$.

**Base**: $n = 1$: $2 > 1$. ✓

**Inductive step**: assume $2^k > k$. Then $2^{k+1} = 2 \cdot 2^k > 2k \geq k+1$ for $k \geq 1$. ✓

## 3. Strong induction

**Strong induction**: To prove $P(n)$ for all $n \geq n_0$:

1. **Base cases**: prove $P(n_0), P(n_0+1), \ldots, P(n_0 + m - 1)$
2. **Inductive step**: assume $P(j)$ for all $n_0 \leq j < k$, prove $P(k)$

**When to use**: when $P(k)$ depends on multiple previous terms (not just $P(k-1)$).

### Example: Fibonacci bound

**Claim**: $F_n < 2^n$ for all $n \geq 0$.

**Base**: $F_0 = 0 < 1 = 2^0$; $F_1 = 1 < 2 = 2^1$. ✓

**Inductive step**: assume $F_j < 2^j$ for all $j < n$. Then:
$$F_n = F_{n-1} + F_{n-2} < 2^{n-1} + 2^{n-2} < 2^{n-1} + 2^{n-1} = 2^n$$

✓

## 4. Structural induction

**Structural induction** generalizes induction to recursively defined structures:

To prove $P(x)$ for all structures $x$ of type $T$:

1. **Base cases**: prove $P(x)$ for atomic structures
2. **Inductive step**: assume $P(x_1), \ldots, P(x_k)$ for substructures, prove $P(f(x_1, \ldots, x_k))$ for constructors $f$

### Example: binary trees

**Claim**: every binary tree with $n$ vertices has height $\leq n - 1$.

**Base**: single vertex tree: height $0 = 1 - 1$. ✓

**Inductive step**: tree with root + left subtree + right subtree. By IH, each subtree has height ≤ size - 1. Total height = 1 + max(subtree heights) ≤ 1 + max(left size, right size) - 1 = max(left size, right size) ≤ n - 1. ✓

## 5. Well-ordering principle

Every nonempty subset of $\mathbb{N}$ has a least element.

**Proof by contradiction**: suppose $S$ has no least element. Construct decreasing sequence — impossible in $\mathbb{N}$.

**Equivalence**: well-ordering $\Leftrightarrow$ induction $\Leftrightarrow$ strong induction.

## 6. Applications in computer science

### Proving algorithm correctness

**Loop invariants**: prove properties hold at each iteration via induction.

**Example**: binary search maintains invariant that target (if present) is in $[lo, hi]$.

### Proving data structure properties

- **Heap property**: parent ≥ children after insert/delete — prove by induction on tree height
- **BST property**: in-order traversal gives sorted order — prove by induction on tree structure
- **AVL balance**: height difference ≤ 1 after rotations — prove by induction on insertion path

### Proving recursive algorithm correctness

**Divide and conquer**: if subproblems solved correctly, combine correctly.

**Example**: merge sort correctness — if both halves sorted, merge produces sorted array.

### Proving complexity bounds

**Recurrences**: prove $T(n) \leq c n \log n$ by induction on $n$.

**Example**: merge sort: $T(n) = 2T(n/2) + O(n) \leq cn\log n$.

## 7. Common pitfalls

### Missing base case

Proving $P(n) \to P(n+1)$ without base case proves nothing — the chain has no start.

### Assuming what you're proving

In inductive step, assume $P(k)$ (inductive hypothesis) but don't assume $P(k+1)$ — that's circular.

### Wrong induction hypothesis

Strong induction requires assuming $P(j)$ for *all* $j < k$, not just $P(k-1)$.

## 8. Advanced induction

### Course-of-values induction

Variant of strong induction: assume $P(j)$ for all $j < n$, prove $P(n)$. Used when $P(n)$ depends on arbitrary previous terms.

### Transfinite induction

Extends induction to ordinals (infinite well-ordered sets). Used in set theory, recursion theory.

### Induction on derivations

Prove properties of formal proofs/derivations by induction on proof length or structure.

## 9. Summary

Mathematical induction is the fundamental proof technique for properties of integers and recursively defined structures. Weak induction proves $P(n)$ by stepping from $n$ to $n+1$; strong induction assumes all previous cases; structural induction generalizes to trees and other recursive structures. The well-ordering principle provides the foundation. In computer science, induction proves algorithm correctness, data structure properties, and complexity bounds — making it essential for rigorous software engineering.

## 6. Formal Statement and Variants

### 6.1 The principle of mathematical induction (PMI)

**Theorem (PMI).** Let $P(n)$ be a statement about integers. If (i) $P(n_0)$ holds for some base value $n_0$, and (ii) for every $k \ge n_0$, $P(k) \Rightarrow P(k+1)$, then $P(n)$ holds for all integers $n \ge n_0$.

The proof is a proof by contradiction: if some $n \ge n_0$ failed, take the least such $n$; then $P(n-1)$ holds while $P(n)$ fails, contradicting step (ii). Equivalently, the set $\{n \ge n_0 : P(n)\}$ contains $n_0$ and is closed under successor, so by the well-ordering of $\mathbb{N}$ it equals all of $\{n \ge n_0\}$.

### 6.2 Variants

- **Strong (course-of-values) induction:** assume $P(n_0), \dots, P(k)$ to prove $P(k+1)$. Needed whenever $P(k+1)$ depends on *several* earlier cases rather than just the immediately preceding one — e.g., the recurrence $a_{n} = a_{n-1} + a_{n-2}$ style arguments, or proving every integer $\ge 2$ is a product of primes.
- **Structural induction:** induction on the recursive structure of an object (lists, trees, formulas) rather than on integers. The induction hypothesis quantifies over *all smaller substructures*. This is the proof principle behind correctness proofs for recursive algorithms and parser correctness.
- **Transfinite/ordinal induction:** extension to well-ordered sets beyond $\mathbb{N}$ — rarely needed in CS but appears in termination proofs for programs on infinite descending structures.
- **Induction on inequalities:** to prove $P(n)$ for all $n \ge n_0$ where $P$ is monotone, it suffices to verify the base and show $P(k) \Rightarrow P(k+1)$; conversely, proving a strict inequality may require strengthening the hypothesis (see §8 pitfalls).

### 6.3 The well-ordering principle

Every nonempty subset of $\mathbb{N}$ has a least element. PMI, strong induction, and well-ordering are *equivalent* over the naturals: each implies the others. This equivalence is why induction feels "obvious" yet requires care — it encodes exactly the discreteness of $\mathbb{N}$ that fails for $\mathbb{R}$ (there is no "least positive real").

## 7. Classic Worked Examples

### 7.1 Sum of first $n$ integers

**Claim:** $\sum_{i=1}^n i = \frac{n(n+1)}{2}$.

**Base:** $n = 1$: $1 = 1\cdot2/2 = 1$. ✓

**Step:** assume true for $n = k$. Then $\sum_{i=1}^{k+1} i = \frac{k(k+1)}{2} + (k+1) = (k+1)\left(\frac{k}{2} + 1\right) = \frac{(k+1)(k+2)}{2}$. ✓ ∎

### 7.2 Sum of squares and geometric series

$\sum_{i=1}^n i^2 = \frac{n(n+1)(2n+1)}{6}$ and $\sum_{i=0}^{n-1} r^i = \frac{r^n - 1}{r - 1}$ for $r \ne 1$. Both follow by induction; the geometric-series identity additionally has a one-line proof by multiplying both sides by $(r-1)$.

### 7.3 Divisibility: $7^n - 1$ is divisible by $6$

**Base:** $7^1 - 1 = 6$. ✓

**Step:** assume $6 \mid 7^k - 1$, i.e., $7^k = 6m + 1$. Then $7^{k+1} - 1 = 7(6m+1) - 1 = 42m + 6 = 6(7m + 1)$. ✓ ∎

### 7.4 Inequality: $2^n > n$ for all $n \ge 3$

**Base:** $n = 3$: $8 > 3$. ✓

**Step:** assume $2^k > k$ for $k \ge 3$. Then $2^{k+1} = 2\cdot 2^k > 2k \ge k+1$ since $k \ge 1$. ✓ ∎

### 7.5 Strong induction: prime factorization

**Claim:** every integer $n \ge 2$ is a product of primes.

**Base:** $n = 2$ is prime.

**Step:** assume the claim for all integers in $[2, k]$. If $k+1$ is prime, done. Otherwise $k+1 = ab$ with $2 \le a, b \le k$; by strong induction both $a$ and $b$ factor into primes, so does $k+1$. ✓ ∎

### 7.6 Structural induction: correctness of list reversal

Define `rev` recursively: `rev([]) = []`, `rev(x :: xs) = rev(xs) ++ [x]`. **Claim:** `rev` returns the elements of its input in reverse order, and `rev(rev(xs)) = xs`.

**Proof:** induction on list structure. Base `[]` trivial. For `x :: xs`, by IH `rev(xs)` reverses `xs`; appending `x` at the end places it after all elements of `rev(xs)`, i.e., in the correct first position of the reversed list. The involution property follows by a second induction on length. This is exactly how functional-programming correctness proofs proceed — induction on the data type's constructors.

## 8. Common Pitfalls and How to Avoid Them

1. **Missing base case / wrong base.** Proving $2^n > n$ "by induction" starting at $n=1$ fails the step ($2^{k+1} > 2k$ does not give $> k+1$ for $k=1$: $4 > 2$ ✓ actually works, but for $2^n > n^2$ starting at $n=1$ fails because $4 \not> 4$; the induction step $2^{k+1} > 2k^2$ needs $2k^2 \ge (k+1)^2$, i.e., $k \ge 3$). **Rule:** verify the step hypothesis actually holds for *all* $k$ in the claimed range; if it only works for $k \ge k_0$, start the base at $k_0$.
2. **Assuming what you prove.** In the step, only $P(k)$ (or $P(\le k)$) may be used — not $P(k+1)$ itself or a restatement of the goal. Circular "proofs" like "assume the algorithm terminates, then induction shows it terminates" are a classic bug.
3. **Weakened/strengthened hypotheses.** Sometimes $P(n)$ alone is too weak to prove $P(n+1)$; the fix is to prove a *stronger* statement $Q(n) \Rightarrow P(n)$ (e.g., prove $n! > 2^n$ together with a lower bound on the ratio). Conversely, proving a stronger statement than needed is fine as long as it implies the goal.
4. **Off-by-one in indexing.** Induction on $n \ge 0$ vs $n \ge 1$ changes which statement is the base; array algorithms indexed from 0 need the base at $n=0$.
5. **Induction over the wrong variable.** For double induction (e.g., binomial theorem $\binom{n}{k}$), induct on $n$ with $k$ arbitrary, or do induction on $n+k$.

### 8.1 A cautionary example

"All horses are the same color": base $n=1$ trivial; "assume true for $n$ horses, then horses $1..n+1$ are all the same color because $\{1..n\}$ share a color and $\{2..n+1\}$ share a color." The flaw: for $n=1$ the two subsets $\{1\}$ and $\{2\}$ are disjoint — the "shared color" argument requires the overlap $\{2..n\}$ to be nonempty, i.e., $n \ge 2$. Induction steps must be checked for *every* $k \ge n_0$, including tiny ones where set overlaps may be empty.

## 9. Induction in Computer Science

- **Loop invariants:** a loop invariant $I$ is proved by induction — $I$ holds before the first iteration (base) and is preserved by each iteration (step). At loop exit, $I$ plus the exit condition yields correctness. This is literally PMI applied to iteration count.
- **Recursive algorithm correctness:** structural induction on input size/structure, as in §7.6.
- **Termination proofs:** combine a well-founded measure (a quantity decreasing each call) with induction; termination + partial correctness = total correctness.
- **Data-structure invariants:** AVL balance, heap order, BST ordering are maintained inductively by each operation.
- **Complexity recurrences:** proving $T(n) = O(g(n))$ often proceeds by induction using the recurrence itself (e.g., merge sort's $T(n) \le 2T(n/2) + cn \le 2cn\log(n/2)/2 + cn \le cn\log n$ requires the IH at $n/2$).

## 10. Exercises

6. Prove by induction that $\sum_{i=1}^n i^3 = \left(\frac{n(n+1)}{2}\right)^2$.
7. Prove that $n^3 - n$ is divisible by $6$ for all $n \ge 0$ (hint: factor as $n(n-1)(n+1)$ and argue among three consecutive integers one is even and one divisible by 3 — or use induction).
8. Prove by strong induction that every integer $n \ge 2$ has a prime factor $\le \sqrt n$ unless $n$ is prime.
9. Prove $F_{m+n} = F_{m+1}F_n + F_m F_{n-1}$ by induction on $n$ (Fibonacci addition formula).
10. Show that a binary tree with $n$ internal nodes has $n+1$ leaves, by structural induction.
11. Prove correctness of binary search by induction on the search interval length, stating the loop/recurrence invariant precisely.
12. Find the flaw: "Prove every $n \ge 0$ satisfies $n = n+1$ by induction: base $0 = 1$? ..." — explain why no valid base exists and why the step cannot be repaired.
13. Prove by induction that $H_n \le 1 + \ln n$ for all $n \ge 1$.
14. State and prove the principle of induction for a statement $P(n)$ quantified over all integers $n \ge -5$.
15. Use induction to prove that the number of subsets of an $n$-element set is $2^n$, including the empty set.

## 11. Further Reading

- Rosen, *Discrete Mathematics and Its Applications*, §5.1 — induction, strong induction, structural induction.
- Graham, Knuth & Patashnik, *Concrete Mathematics*, §5.1–5.3 — induction alongside generating functions.
- Cormen et al., *Introduction to Algorithms*, §4.1–4.4 — induction in algorithm analysis.
- Halmos, "Teaching by Example" — a classic essay on how induction proofs are actually discovered.
- Berger, *Proofs and Types* (free online) — induction as a typing rule in type theory; connects PMI to dependent types and proof assistants (Coq, Lean), where `induction` is a primitive tactic.

## 12. Extended Worked Proofs

### 12.1 Bernoulli's inequality

**Claim:** $(1+x)^n \ge 1 + nx$ for all $x \ge -1$ and $n \ge 0$.

**Base:** $n = 0$: $1 \ge 1$. ✓

**Step:** assume $(1+x)^k \ge 1 + kx$ with $1+x \ge 0$. Then

$$(1+x)^{k+1} = (1+x)^k(1+x) \ge (1+kx)(1+x) = 1 + (k+1)x + kx^2 \ge 1 + (k+1)x,$$

dropping the nonnegative $kx^2$ term. The hypothesis $x \ge -1$ is essential: it keeps $1+x \ge 0$ so the inequality direction is preserved when multiplying. Equality holds iff $x = 0$ or $n \le 1$ or $kx^2 = 0$. ∎

### 12.2 Amortized doubling, by induction

**Claim:** a dynamic array that doubles capacity performs at most $3n$ total element-copies after $n$ insertions.

**Proof:** copies happen only on doublings. After insertions $1, 2, 4, 8, \dots$, total copies $\le 1 + 2 + 4 + \dots + 2^{\lceil \log_2 n\rceil} < 2n$. Adding the $n$ writes themselves gives $< 3n$. Formally, let $T(n)$ count copies for the first $n$ insertions; the recurrence $T(2n) \le 2n + T(n)$... the cleanest proof is the geometric-series bound above, which is itself provable by induction. ∎

### 12.3 Correctness of insertion sort by induction

**Invariant:** after processing the first $i$ elements, the prefix $a[0..i-1]$ is sorted.

**Base:** $i = 1$: a single element is sorted. **Step:** the inner loop moves $a[i]$ left past all larger elements, so after the pass $a[i]$ is in its sorted position relative to the (already sorted) prefix; the prefix of length $i+1$ is sorted. At $i = n$ the whole array is sorted. This is structural induction on the loop counter — the same proof shape works for any "extend sorted prefix" algorithm (selection sort, bubble sort variants). ∎

### 12.4 Exponentiation by repeated squaring correctness

**Algorithm:** to compute $a^n$, maintain $(result, base, exp) = (1, a, n)$; while $exp > 0$: if $exp$ odd, $result \gets result \cdot base$; $base \gets base^2$; $exp \gets \lfloor exp/2 \rfloor$. **Invariant:** $result \cdot base^{exp} = a^n$ throughout. **Base:** $1 \cdot a^n = a^n$. **Step:** if $exp$ odd, $result' = result \cdot base$, $exp' = (exp-1)/2$, $base' = base^2$: $result' \cdot base'^{exp'} = result \cdot base \cdot base^{exp-1} = result \cdot base^{exp} = a^n$. Even case analogous. At exit $exp = 0$, so $result = a^n$. The number of iterations is $\lfloor \log_2 n \rfloor + 1$ — induction on $n$ or direct: each step halves $exp$. ∎

### 12.5 The handshake lemma by induction

**Claim:** in any graph on $n$ vertices, the sum of degrees equals $2|E|$.

**Proof by induction on $n$:** base $n = 1$: $0 = 2\cdot0$. Step: add vertex $v$ with degree $d(v)$; the $d(v)$ new edges each add 1 to the degree sum of an old vertex and 1 to $v$'s degree, i.e., add $2d(v)$ total, while $|E|$ grows by $d(v)$: $2(|E| + d(v)) = 2|E| + 2d(v)$. ✓ ∎ — equivalently proved by double counting edge endpoints; induction gives the same identity via vertex deletion.

### 12.6 Why induction cannot prove false statements

There is no induction proof of "$\forall n, n = n+1$" because no base case exists. More subtly, some true statements resist induction because the natural step requires a *stronger* hypothesis; conversely some statements have valid-looking steps that secretly use the conclusion. The discipline — verify base, restrict IH usage, check every $k \ge n_0$ — is what separates proof from pattern-matching.

## 13. Induction and Recursion: A Unified View

Recursion in code *is* induction in mathematics: a recursive function's correctness is proved by structural induction on its arguments, and its termination is proved by a well-founded measure — often itself an induction. Conversely, every induction proof can be executed as a recursive algorithm. This isomorphism is why functional languages (Haskell, OCaml) make proofs feel native: `foldr`, `map`, `length` are literally induction principles packaged as functions. In dependently typed languages (Agda, Idris, Lean), an induction proof and an executable function are the *same object* — the proof term computes the witness.

When auditing recursive code, the checklist is: (1) base cases covered? (2) recursive calls on strictly smaller/well-founded arguments? (3) IH strong enough for the step? (4) postconditions preserved? Each item is one side of the induction proof.

## 14. Extended Exercises

16. Prove by induction that $\sum_{i=1}^{n} (2i-1) = n^2$ and interpret it geometrically.
17. Prove that for all $n \ge 1$, $n! \ge 2^{n-1}$, and determine all $n$ where equality fails.
18. Show that $\gcd(F_n, F_{n+1}) = 1$ for all $n \ge 0$ using the identity $F_{n+1} = F_n + F_{n-1}$ and induction.
19. Prove by strong induction that every positive integer is a sum of distinct powers of 2 (binary representation), allowing the empty sum for 0.
20. Establish the loop invariant for binary search precisely and prove it is maintained; then prove the algorithm returns the correct index or -1.
21. Prove that a stack implemented with two queues supports `push` in $O(1)$ amortized... or give the standard two-queue `pop`-in-$O(n)$ / `push`-in-$O(1)$ implementation and prove the amortized bound by potential-function induction.
22. Show that if $P(0)$ holds and $P(k) \Rightarrow P(k+1)$ for all $k \ge 0$, then $P(n)$ holds for all $n \ge 0$ — and give a counterexample showing the hypothesis $k \ge 0$ cannot be replaced by $k \ge -5$ without adjusting the base.
23. Prove the identity $\sum_{k=0}^n \binom{n}{k} = 2^n$ both by induction on $n$ and by the binomial theorem with $x = y = 1$.
24. Define $T(n)$ for merge sort and prove $T(n) \le n\lceil \log_2 n \rceil$ by strong induction on $n$, handling non-power-of-2 sizes via $T(n) \le T(\lceil n/2\rceil) + T(\lfloor n/2 \rfloor) + n - 1$.
