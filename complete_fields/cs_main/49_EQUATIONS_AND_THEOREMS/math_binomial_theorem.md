---
id: eq-binomial-theorem
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Binomial Theorem"
domain: equations_and_theorems
subdomain: combinatorics
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [binomial theorem, binomial coefficients, Pascal identity, combinations]
sources: [Rosen "Discrete Mathematics", Graham "Concrete Mathematics"]
related: [eq-inclusion-exclusion, dm-combinatorics-counting]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_binomial_theorem.md
document_type: document
last_reviewed: 2026-11-24
---

# Binomial Theorem

- **Name**: Binomial Theorem
- **Formal statement**: For any real/complex numbers $x, y$ and nonnegative integer $n$:
$$(x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^{n-k} y^k$$
where $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ is the binomial coefficient.
- **Expression**: $(x+y)^n = \sum_{k=0}^n \binom{n}{k} x^{n-k} y^k$.
- **Symbol definitions**: $n \in \mathbb{Z}_{\geq 0}$; $x, y$ commuting elements (numbers, or formal variables); $\binom{n}{k}$ counts $k$-subsets of $[n]$.
- **Preconditions**: $n$ nonnegative integer (generalizes to real $\alpha$ via infinite series when $|x/y| < 1$).
- **Assumptions**: commutativity of $x, y$.
- **Proof/derivation**: Expanding $(x+y)^n$ as product of $n$ factors $(x+y)$, each term chooses $x$ or $y$ from each factor. Choosing $y$ from exactly $k$ factors gives $x^{n-k}y^k$; the number of such choices is $\binom{n}{k}$. Induction on $n$ also works using Pascal's identity $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$.
- **Interpretation**: the coefficient of $x^{n-k}y^k$ counts the number of ways to pick $k$ of the $n$ factors contributing $y$ — connecting algebra to counting.
- **Example**: $(x+y)^3 = x^3 + 3x^2y + 3xy^2 + y^3$; coefficients $1,3,3,1$ = row of Pascal's triangle.
- **Applications**: Pascal's triangle; binomial probabilities ($P(k \text{ heads in } n \text{ flips}) = \binom{n}{k}2^{-n}$); generating functions; combinatorial identities ($\sum_k \binom{n}{k} = 2^n$ by $x=y=1$; $\sum_k (-1)^k\binom{n}{k} = 0$ for $n\geq1$); algorithm analysis (choosing subsets).
- **Limitations**: coefficients grow exponentially; direct expansion infeasible for large $n$; generalized to negative/fractional exponents requires convergence conditions.
- **Related**: eq-inclusion-exclusion, dm-combinatorics-counting, eq-master-theorem.
- **References**: Graham, Knuth, Patashnik, *Concrete Mathematics*; Rosen, *Discrete Mathematics*.




