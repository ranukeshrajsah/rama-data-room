---
id: eq-big-o-definition
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Big-O Notation (Asymptotic Upper Bound)"
domain: equations_and_theorems
subdomain: computational_complexity
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [big-O, asymptotic notation, complexity, algorithm analysis]
sources: [Cormen "Introduction to Algorithms", Sipser "Introduction to the Theory of Computation"]
related: [eq-master-theorem, dm-recurrence-relations]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_big_o_definition.md
document_type: document
last_reviewed: 2026-11-24
---

# Big-O Notation

- **Name**: Big-O notation / asymptotic upper bound
- **Formal statement**: For functions $f, g: \mathbb{N} \to \mathbb{R}_{\geq 0}$, $f(n) = O(g(n))$ if there exist constants $c > 0$ and $n_0$ such that $0 \leq f(n) \leq c \cdot g(n)$ for all $n \geq n_0$.
- **Expression**: $f(n) = O(g(n)) \iff \exists\, c, n_0 > 0 : \forall n \geq n_0,\ f(n) \leq c\,g(n)$.
- **Symbol definitions**: $f$ = actual cost/growth; $g$ = bounding function; $c$ = constant factor; $n_0$ = threshold beyond which bound holds; $n$ = input size.
- **Preconditions**: functions eventually nonnegative; $n \to \infty$.
- **Assumptions**: ignores constants and lower-order terms — describes growth *rate*.
- **Proof/derivation**: Definition itself is the proof criterion — to show $f = O(g)$, exhibit $c, n_0$ or argue bounding for large $n$. Example: $2n^2 + 3n + 1 = O(n^2)$ since $2n^2+3n+1 \leq 3n^2$ for $n \geq 3$ (take $c=3, n_0=3$). Conversely $n^2 \neq O(n)$: for any $c$, $n^2 > cn$ when $n > c$.
- **Interpretation**: $f$ grows *at most as fast as* $g$ up to constant factors — the standard language for worst-case algorithmic complexity. $O(g)$ is an upper bound, not exact.
- **Example**: Linear search $O(n)$; binary search $O(\log n)$; merge sort $O(n \log n)$; naive matrix multiply $O(n^3)$.
- **Applications**: algorithm complexity classification (P vs NP concerns polynomial vs superpolynomial); comparing algorithms independent of machine/constants; database query planning; hardware scaling analysis.
- **Limitations**: hides constants — $O(n)$ algorithm with huge constant may be slower than $O(n \log n)$ in practice; worst-case only (need $\Omega$, $\Theta$, average-case for finer analysis); says nothing about small inputs.
- **Related**: eq-master-theorem, dm-recurrence-relations, dm-combinatorial-optimization.
- **References**: Cormen et al., *Introduction to Algorithms*; Sipser, *Introduction to the Theory of Computation*.
