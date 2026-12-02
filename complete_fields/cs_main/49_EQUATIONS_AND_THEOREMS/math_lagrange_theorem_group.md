---
id: eq-lagrange-theorem-group
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Lagrange's Theorem (Group Theory)"
domain: equations_and_theorems
subdomain: abstract_algebra
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [Lagrange theorem, group theory, subgroup order, cosets]
sources: [Dummit & Foote "Abstract Algebra", Artin "Algebra"]
related: [eq-rank-nullity, dm-algebraic-structures, mf-abstract-algebra]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_lagrange_theorem_group.md
document_type: document
last_reviewed: 2026-11-24
---

# Lagrange's Theorem (Group Theory)

- **Name**: Lagrange's Theorem
- **Formal statement**: If $G$ is a finite group and $H \leq G$ is a subgroup, then $|H|$ divides $|G|$. Equivalently, the index $[G:H] = |G|/|H|$ is an integer.
- **Expression**: $|G| = [G:H]\cdot |H|$, so $|H| \mid |G|$.
- **Symbol definitions**: $G$ finite group under operation $\cdot$; $H$ subgroup; $|G|, |H|$ orders (cardinalities); $[G:H]$ index = number of left cosets.
- **Preconditions**: $G$ finite; $H$ closed under operation, contains identity and inverses.
- **Assumptions**: group axioms (associativity, identity, inverses).
- **Proof/derivation**: The left cosets $gH$ for $g \in G$ partition $G$: each $g$ belongs to exactly one coset ($g \in gH$ since $e \in H$; if $g \in g_1H \cap g_2H$ then $g_1^{-1}g_2 \in H$, so $g_1H = g_2H$). Each coset has exactly $|H|$ elements via bijection $h \mapsto gh$. Hence $|G| = (\text{number of cosets}) \cdot |H| = [G:H]\,|H|$.
- **Interpretation**: subgroup sizes are constrained — you cannot have a subgroup of arbitrary size; possible orders are divisors of $|G|$. The group "tiles" itself into equal-sized cosets.
- **Example**: $S_3$ has order 6; its subgroups have orders 1, 2, 3, 6 — all divisors of 6. $A_4$ has order 12; it has no subgroup of order 6 (a classic exercise showing Lagrange's condition is necessary but not sufficient).
- **Applications**: proving non-existence of subgroups; group classification; cryptography (group order bounds key sizes); combinatorics (orbit-stabilizer is a generalization); number theory (orders of elements divide group order — Fermat/Euler theorems are special cases).
- **Limitations**: necessary condition only — divisor need not correspond to a subgroup; infinite groups need index reformulation; says nothing about subgroup structure.
- **Related**: eq-rank-nullity, dm-algebraic-structures, mf-abstract-algebra.
- **References**: Lagrange (1771); Dummit & Foote, *Abstract Algebra*; Artin, *Algebra*.
