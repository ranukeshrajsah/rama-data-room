---
id: eq-inclusion-exclusion
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Inclusion–Exclusion Principle"
domain: equations_and_theorems
subdomain: combinatorics
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [inclusion-exclusion, combinatorics, counting, surjections, derangements]
sources: [Rosen "Discrete Mathematics", Stanley "Enumerative Combinatorics"]
related: [eq-pigeonhole-principle, dm-combinatorics-counting]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_inclusion_exclusion.md
document_type: document
last_reviewed: 2026-11-24
---

# Inclusion–Exclusion Principle

- **Name**: Principle of Inclusion–Exclusion (PIE)
- **Formal statement**: For finite sets $A_1, \ldots, A_n$ in a universe $U$:
$$\left|\bigcup_{i=1}^n A_i\right| = \sum_i |A_i| - \sum_{i<j} |A_i \cap A_j| + \sum_{i<j<k} |A_i \cap A_j \cap A_k| - \cdots + (-1)^{n+1} \left|\bigcap_{i=1}^n A_i\right|$$
Equivalently, for the complement: $\left|U \setminus \bigcup A_i\right| = \sum_{S \subseteq [n]} (-1)^{|S|} \left|\bigcap_{i \in S} A_i\right|$.
- **Expression**: $\left|\bigcup_i A_i\right| = \sum_{\emptyset \neq S \subseteq [n]} (-1)^{|S|+1} \left|\bigcap_{i \in S} A_i\right|$.
- **Symbol definitions**: $A_i$ finite sets; $|A|$ cardinality; $[n] = \{1,\ldots,n\}$; $S$ index subsets.
- **Preconditions**: all sets finite.
- **Assumptions**: none.
- **Proof/derivation**: Count elements by membership pattern. An element belonging to exactly $k$ of the sets is counted $\binom{k}{1} - \binom{k}{2} + \binom{k}{3} - \cdots = 1 - (1-1)^k = 1$ times in the alternating sum — exactly once, as required for union counting.
- **Interpretation**: corrects naive overcounting in unions; generalizes $|A \cup B| = |A| + |B| - |A \cap B|$. The $k$-fold intersections correct for elements counted multiple times.
- **Example**: Among 1..100, count numbers divisible by 2, 3, or 5: $50 + 33 + 20 - 16 - 10 - 6 + 3 = 74$.
- **Applications**: counting derangements ($!n = n!\sum (-1)^k/k! \approx n!/e$); number of surjections $\sum_k (-1)^k \binom{n}{k}(n-k)^m$; sieve of Eratosthenes; probability of union of events; mobius inversion in number theory.
- **Limitations**: $2^n - 1$ terms — exponential for many sets; useful mainly for small $n$ or structured problems; numerical cancellation for large sets.
- **Related**: eq-pigeonhole-principle, eq-binomial-theorem, dm-combinatorics-counting.
- **References**: Rosen, *Discrete Mathematics*; Stanley, *Enumerative Combinatorics* Vol. 1.
