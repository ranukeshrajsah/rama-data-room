---
id: eq-rice-theorem
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Rice's Theorem"
domain: equations_and_theorems
subdomain: computability
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [Rice theorem, undecidability, semantic properties, halting problem]
sources: [Sipser "Introduction to the Theory of Computation", Odifreddi "Classical Recursion Theory"]
related: [eq-hierarchy-theorems, eq-cook-levin, cs-foundations-limits-computation]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/cs_rice_theorem.md
document_type: document
last_reviewed: 2026-11-24
---

# Rice's Theorem

- **Name**: Rice's Theorem (Rice–Shapiro variant included)
- **Formal statement**: Let $\mathcal{P}$ be any non-trivial property of the *partial function* computed by a Turing machine — i.e., a property of $L(M)$ invariant under machines computing the same function. Then $\{\langle M\rangle : L(M) \text{ has property } \mathcal{P}\}$ is undecidable, unless $\mathcal{P}$ holds for all computable functions or for none.
- **Expression**: For every non-trivial extensional property $\mathcal{P}$ of computable functions, the language $\{\langle M, w\rangle : \varphi_M \text{ has property } \mathcal{P}\}$ is not decidable.
- **Symbol definitions**: $\langle M\rangle$ = encoding of TM $M$; $L(M)$ or $\varphi_M$ = partial function computed by $M$; "non-trivial" = the property holds for some but not all computable functions; "extensional" = depends only on input-output behavior, not on the program's syntax.
- **Preconditions**: $\mathcal{P}$ is a semantic (extensional) property of programs, and $\mathcal{P}$ is non-trivial (satisfied by at least one computable function and failed by at least one).
- **Assumptions**: Standard Turing machine model; encodings are effective.
- **Proof/derivation**: Reduce the halting problem $A_{TM}$ to $\mathcal{P}$. Given $(M,w)$, construct $M'$ that simulates $M$ on $w$ and, if $M$ halts, outputs some fixed string $s_0$ (chosen because $\mathcal{P}$ distinguishes functions producing $s_0$ from those that don't — possible by non-triviality). Then $M$ halts on $w$ iff $\varphi_{M'}$ has property $\mathcal{P}$. A decider for $\mathcal{P}$ would decide $A_{TM}$, contradiction.
- **Interpretation**: No algorithm can answer *any* interesting question about what a program computes — only about syntactic properties (e.g., "does the program contain a loop?"). Semantic properties ("does it compute a total function?", "is its output always even?") are all undecidable.
- **Example**: "Does this program compute a total function?" (TOTALITY), "Does its output always start with 0?", "Is its range finite?" — all undecidable by Rice. Contrast: "Does the program contain the instruction HALT?" is decidable — it is intensional, not semantic.
- **Applications**: Explains limits of program analysis, compiler optimization (cannot decide semantic equivalence), virus detection (cannot decide if a program is malicious in general), and verification tools (must use bounded or heuristic methods).
- **Limitations**: Applies only to *semantic* properties — syntactic properties remain decidable. Does not bound *approximate* analysis; heuristics can still be useful. The Rice–Shapiro theorem strengthens it: even "does the program output $x$ on some input?" (a $\Sigma_1$ property) is undecidable.
- **Related**: eq-hierarchy-theorems, eq-cook-levin, cs-foundations-limits, eq-big-o.
- **References**: Rice (1953); Sipser, *Introduction to the Theory of Computation*; Odifreddi, *Classical Recursion Theory*.
