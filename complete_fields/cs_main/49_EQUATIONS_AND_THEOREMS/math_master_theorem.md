---
id: eq-master-theorem
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Master Theorem (Divide-and-Conquer Recurrence Asymptotics)"
domain: equations_and_theorems
subdomain: algorithms
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [master theorem, recurrence, divide and conquer, algorithm analysis, asymptotics]
sources: [Cormen "Introduction to Algorithms" Ch. 4, Bentley "Programming Pearls", Leighton "Notes on Better Programming]
related: [eq-big-o-definition, dm-recurrence-relations]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_master_theorem.md
document_type: document
last_reviewed: 2026-11-24
---

# Master Theorem

- **Name**: Master Theorem (for divide-and-conquer recurrences)
- **Formal statement**: Let $T(n) = aT(n/b) + f(n)$ for $a \geq 1$, $b > 1$, where $f(n) = \Theta(n^d)$, and let $c = \log_b a$.
  - **Case 1** (leaf-heavy / top-heavy): if $d < c$ (i.e., $f(n) = O(n^{c-\epsilon})$), then $T(n) = \Theta(n^c) = \Theta(n^{\log_b a})$.
  - **Case 2** (balanced): if $d = c$, then $T(n) = \Theta(n^c \log n) = \Theta(n^{\log_b a} \log n)$.
  - **Case 3** (root-heavy): if $d > c$ (i.e., $f(n) = \Omega(n^{c+\epsilon})$ and $af(n/b) \leq cf(n)$ for $c<1$), then $T(n) = \Theta(f(n)) = \Theta(n^d)$.
- **Expression**: $T(n) = aT(n/b) + \Theta(n^d)$ with $c = \log_b a$: result is $\Theta(\max\{n^c,\ n^c \log n,\ n^d\})$ per cases.
- **Symbol definitions**: $a$ = number of recursive subproblems; $b$ = factor by which subproblem size shrinks; $f(n)$ = work at each level (combine cost); $d$ = exponent of $f$; $c = \log_b a$ = critical exponent.
- **Preconditions**: recurrence of form $aT(n/b) + f(n)$; $a \geq 1$, $b > 1$; subproblems equal-sized; regularity condition in Case 3.
- **Assumptions**: $f$ polynomially bounded; recursion tree analysis valid; ignores lower-order terms and ceilings/floors.
- **Proof/derivation**: Unroll the recursion tree: level $i$ has $a^i$ subproblems of size $n/b^i$ costing $f(n/b^i)$ each. Total level cost $= a^i f(n/b^i) \approx a^i (n/b^i)^d = n^d (a/b^d)^i = n^c (n^{d-c})^i$... The level costs form a geometric progression in ratio $a/b^d = b^{c-d}$: if $d<c$ costs grow (leaves dominate) → $\Theta(n^c)$; if $d=c$ costs constant per level over $\log_b n$ levels → $\Theta(n^c \log n)$; if $d>c$ costs shrink (root dominates) → $\Theta(n^d)$.
- **Interpretation**: compares the cost of making subproblems (leaf work $n^c$) vs. combining them ($f(n) = n^d$); the larger dominates, with a $\log n$ penalty when exactly balanced.
- **Example**: Merge sort $T(n)=2T(n/2)+\Theta(n)$: $a=2,b=2,d=1,c=1$ → Case 2 → $\Theta(n \log n)$. Binary search $T(n)=T(n/2)+\Theta(1)$: $a=1,b=2,d=0,c=0$ → Case 2 → $\Theta(\log n)$. Strassen $T(n)=7T(n/2)+\Theta(n^2)$: $a=7,b=2,d=2,c=\log_2 7 \approx 2.81$ → Case 1 → $\Theta(n^{2.81})$.
- **Applications**: analyzing merge sort, quicksort (average), Strassen, FFT-style recurrences, select algorithms, closest pair.
- **Limitations**: only for equal-sized subproblems of form $n/b$; fails for unequal splits ($T(n)=T(n/3)+T(2n/3)+O(1)$ needs recursion-tree/entropy methods), for non-$\Theta(n^d)$ $f$ (e.g., $n \log n$ needs extended cases), and for recurrences not of divide-and-conquer form (use substitution/recursion trees).
- **Related**: eq-big-o-definition, dm-recurrence-relations, dm-combinatorial-optimization.
- **References**: Cormen et al., *Introduction to Algorithms* (Ch. 4, incl. proof via recursion trees); Bentley, *Programming Pearls*.
