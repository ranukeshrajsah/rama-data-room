---
id: eq-savitch-theorem
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Savitch's Theorem"
domain: equations_and_theorems
subdomain: complexity
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [Savitch theorem, nondeterminism, space complexity, reachability]
sources: [Savitch 1970, Sipser "Introduction to the Theory of Computation", Arora-Barak]
related: [eq-hierarchy-theorems, eq-cook-levin, eq-big-o-definition]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/cs_savitch_theorem.md
document_type: document
last_reviewed: 2026-11-24
---

# Savitch's Theorem

- **Name**: Savitch's Theorem
- **Formal statement**: For space-constructible $s(n) \ge \log n$, $\mathbf{NSPACE}(s(n)) \subseteq \mathbf{DSPACE}(s(n)^2)$. Nondeterministic space can be simulated deterministically with only quadratic space overhead.
- **Expression**: $\mathbf{NSPACE}(s(n)) \subseteq \mathbf{DSPACE}(O(s(n)^2))$; equivalently $\mathbf{NPSPACE} = \mathbf{PSPACE}$.
- **Symbol definitions**: $\mathbf{NSPACE}(s(n))$ = languages decided by nondeterministic TMs using $O(s(n))$ space; $\mathbf{DSPACE}(s(n))$ = deterministic analogue; configuration graph = directed graph whose vertices are TM configurations.
- **Preconditions**: $s(n) \ge \log n$ and space-constructible (so the machine can count configurations).
- **Assumptions**: Standard TM model; configurations are polynomially describable.
- **Proof/derivation**: An NTM using space $s(n)$ has at most $2^{O(s(n))}$ configurations on inputs of length $n$ (state × head position × tape contents). Reachability in this configuration graph decides acceptance. Savitch's algorithm computes reachability recursively: $\mathrm{Reach}(c_1, c_2, k)$ = "is $c_2$ reachable from $c_1$ in $\le 2^k$ steps?" — compute by guessing midpoint $c_m$ and recursing on $(c_1,c_m,k-1)$ and $(c_m,c_2,k-1)$. Recursion depth $O(\log(\text{config count})) = O(s(n))$; each level stores $O(s(n))$ bits for a configuration → total space $O(s(n)^2)$. Time is exponential but space is quadratic.
- **Interpretation**: Nondeterminism is "cheap" for space — guessing doesn't buy much space, only time. Contrast with time: $\mathbf{NP}$ vs. $\mathbf{P}$ is the big open question, but for space, nondeterminism costs only a square. This is why $\mathbf{NPSPACE} = \mathbf{PSPACE}$ unconditionally.
- **Example**: A nondeterministic machine using $O(\log n)$ space (NL) can be simulated deterministically in $O(\log^2 n)$ space — still "small" space. This underlies results like NL ⊆ DSPACE(log² n).
- **Applications**: Shows space is a "robust" resource — nondeterministic space collapses to deterministic space (squared); foundational for understanding space complexity classes; used in proving $\mathbf{PSPACE}$-completeness results (e.g., QBF is PSPACE-complete).
- **Limitations**: Quadratic blowup can matter for small space classes (log² n vs. log n is a real gap); does not extend to time (P vs. NP open); does not apply below $\log n$ space (sublogarithmic space is degenerate).
- **Related**: eq-hierarchy-theorems, eq-cook-levin, eq-big-o-definition, cs-foundations-definition-scope.
- **References**: Savitch (1970) "Relationships between nondeterministic and deterministic tape complexities"; Sipser, *Introduction to the Theory of Computation*.
