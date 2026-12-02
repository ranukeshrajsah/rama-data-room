---
id: eq-hierarchy-theorems
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Time and Space Hierarchy Theorems"
domain: equations_and_theorems
subdomain: complexity
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [time hierarchy, space hierarchy, determinism, resource bounds]
sources: [Sipser "Introduction to the Theory of Computation", Arora-Barak "Computational Complexity"]
related: [eq-cook-levin, eq-savitch-theorem, eq-big-o-definition]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/cs_hierarchy_theorems.md
document_type: document
last_reviewed: 2026-11-24
---

# Time and Space Hierarchy Theorems

- **Name**: Time Hierarchy Theorem; Space Hierarchy Theorem (Deterministic and Nondeterministic variants)
- **Formal statement**: For time-constructible $f(n) \ge n$, $\mathbf{DTIME}(f(n)) \subsetneq \mathbf{DTIME}(f(n)^2)$ — more deterministic time provably computes more. Similarly $\mathbf{NSPACE}(f(n)) \subsetneq \mathbf{NSPACE}(f(n)^2)$ for space-constructible $f(n) \ge \log n$. Strict versions: $\mathbf{DTIME}(o(f \log f)) \subsetneq \mathbf{DTIME}(f)$.
- **Expression**: $\mathbf{DTIME}(n) \subsetneq \mathbf{DTIME}(n^2) \subsetneq \mathbf{DTIME}(n^3) \subsetneq \cdots$; $\mathbf{DSPACE}(\log n) \subsetneq \mathbf{DSPACE}(n)$.
- **Symbol definitions**: $\mathbf{DTIME}(t(n))$ = languages decidable deterministically in time $O(t(n))$; $\mathbf{DSPACE}(s(n))$ = deterministically in space $O(s(n))$; $f$ time/space-constructible = $f(n)$ computable in time/space $O(f(n))$; $o(\cdot)$ = little-o.
- **Preconditions**: $f$ is time-constructible (for time hierarchy) or space-constructible (for space hierarchy); $f(n) \ge$ minimal model overhead.
- **Assumptions**: Single-tape or multi-tape TM with standard clocking; constructibility ensures the machine can count its own resource usage.
- **Proof/derivation**: Diagonalization. Construct a TM $D$ that on input $\langle M\rangle$ simulates $M$ on $\langle M\rangle$ for $f(|x|)$ steps (time case) or $f(|x|)$ space (space case), then does something different (accepts if $M$ rejects, rejects if $M$ accepts or runs out of resources). $D$ runs in time $O(f(n) \cdot \text{overhead})$; choose parameters so $D \in \mathbf{DTIME}(f^2)$ but $D \notin \mathbf{DTIME}(f)$ — since $D$ differs from every $M \in \mathbf{DTIME}(f)$ on input $\langle M\rangle$. Space version analogous with tape-counting diagonalization.
- **Interpretation**: More resources provably buy more power — hierarchy theorems are among the few unconditional separations in complexity theory. They explain why complexity classes form a hierarchy and why "more time/space" is not just faster but *more capable*.
- **Example**: $\mathbf{P} = \bigcup_k \mathbf{DTIME}(n^k) \subsetneq \mathbf{EXPTIME} = \bigcup_k \mathbf{DTIME}(2^{n^k})$ — polynomial time is strictly contained in exponential time. Similarly $\mathbf{L} = \mathbf{DSPACE}(\log n) \subsetneq \mathbf{PSPACE} = \bigcup_k \mathbf{DSPACE}(n^k)$.
- **Applications**: Establishes that complexity classes are genuinely different (P ≠ EXPTIME, L ≠ PSPACE unconditionally); guides algorithm design (knowing resource bounds matter); theoretical foundation for understanding what resources buy.
- **Limitations**: Does not separate "adjacent" classes like P vs. NP (both inside P's polynomial hierarchy); requires constructibility (some pathological functions evade the theorem); separation gaps can be small (e.g., DTIME(n) vs. DTIME(n log n) requires careful statements).
- **Related**: eq-cook-levin, eq-savitch-theorem, eq-rice-theorem, eq-big-o.
- **References**: Hartmanis–Stearns (1965); Sipser, *Introduction to the Theory of Computation*; Arora–Barak, *Computational Complexity*.



