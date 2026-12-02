---
id: eq-pigeonhole-principle
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Pigeonhole Principle"
domain: equations_and_theorems
subdomain: discrete_mathematics
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [pigeonhole, combinatorics, counting, Ramsey]
sources: [Rosen "Discrete Mathematics", van Lint & Wilson "A Course in Combinatorics"]
related: [eq-inclusion-exclusion, dm-combinatorics-counting]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_pigeonhole_principle.md
document_type: document
last_reviewed: 2026-11-24
---

# Pigeonhole Principle

- **Name**: Pigeonhole Principle (Dirichlet's box principle)
- **Formal statement**: If $n(k-1) + 1$ objects are placed into $n$ boxes, then at least one box contains at least $k$ objects. Equivalently: if more objects than boxes exist, some box contains at least two objects; if $|A| > |B|$, no injective function $f: A \to B$ exists.
- **Expression**: $|A| > |B| \Rightarrow \nexists\, f: A \hookrightarrow B$; or: $m > n(k-1)$ objects in $n$ boxes $\Rightarrow \exists$ box with $\geq k$ objects.
- **Symbol definitions**: $A, B$ finite sets; $|A|, |B|$ their cardinalities; $m$ number of objects; $n$ number of boxes; $k$ threshold count.
- **Preconditions**: $A, B$ finite; $f$ any function.
- **Assumptions**: none beyond finiteness (infinite versions exist via cardinality).
- **Proof/derivation**: Basic form ($k=2$, $m=n+1$ objects, $n$ boxes): suppose every box contains at most one object; then the total is at most $n$, contradicting $n+1$ objects. General form: suppose every box contains at most $k-1$ objects; then the total is at most $n(k-1) < n(k-1)+1 \leq m$, contradiction.
- **Interpretation**: guarantees collisions/inevitability — cannot distribute objects evenly enough to avoid concentration. The most basic existence result in combinatorics.
- **Example**: Among any 13 people, two share a birthday month-day (366 > 12 months trivially for month: 13 people → two share a birth month). Among 367 people, two share a birthday (366 possible dates).
- **Applications**: birthday paradox in hashing; Ramsey theory; lower bounds on sorting comparisons ($\log_2 n!$ requires enough comparisons); proving impossibility of certain allocations; graph theory (Erdős–Szekeres monotone subsequence).
- **Limitations**: purely existential — gives no bound on *which* box or *how many* beyond the threshold; no algorithmic content; tight bound only for worst case.
- **Related**: eq-inclusion-exclusion, eq-handshake-lemma, dm-combinatorics-counting.
- **References**: Rosen, *Discrete Mathematics and Its Applications*; Erdős–Szekeres (1935).
