---
id: eq-cook-levin-theorem
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Cook–Levin Theorem (SAT is NP-complete)"
domain: equations_and_theorems
subdomain: complexity
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [Cook-Levin, NP-completeness, SAT, polynomial reduction]
sources: [Cook 1971, Levin 1973, Sipser "Introduction to the Theory of Computation"]
related: [eq-hierarchy-theorems, eq-big-o-definition, eq-master-theorem, eq-pcp-theorem]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/cs_cook_levin_theorem.md
document_type: document
last_reviewed: 2026-11-24
---

# Cook–Levin Theorem

- **Name**: Cook–Levin Theorem (Cook's theorem; Levin's independent formulation)
- **Formal statement**: The Boolean satisfiability problem SAT — given a Boolean formula $\varphi$, does there exist an assignment to its variables making $\varphi$ true? — is NP-complete. That is, SAT ∈ NP and every language $L \in \mathbf{NP}$ polynomial-time reduces to SAT.
- **Expression**: $\mathrm{SAT} = \{\varphi : \varphi \text{ is a satisfiable Boolean formula}\}$ is NP-complete; equivalently, for every $L \in \mathbf{NP}$ there is a polynomial-time computable $f$ with $x \in L \iff f(x) \in \mathrm{SAT}$.
- **Symbol definitions**: SAT = satisfiability problem; $\varphi$ = Boolean formula (over variables, $\land, \lor, \neg$); $L \le_p \mathrm{SAT}$ = polynomial-time many-one reduction; NP = languages decidable in nondeterministic polynomial time.
- **Preconditions**: Standard polynomial-time Turing machine model; Boolean formulas encode certificates.
- **Assumptions**: Cook: $L \in \mathbf{NP}$ via a nondeterministic TM running in time $p(n)$; the computation tableau has polynomial size.
- **Proof/derivation**: (1) SAT ∈ NP: a certificate is a satisfying assignment, verifiable in linear time. (2) NP-hardness: for $L \in \mathbf{NP}$ decided by NTM $N$ in time $p(n)$, encode the computation tableau of $N$ on input $x$ (length $p(n) \times p(n)$) as Boolean variables: cell contents, head positions, state. Clauses enforce valid transitions, correct initial configuration, and accepting halt. $x \in L$ iff the tableau is satisfiable. The formula has size polynomial in $|x|$, constructible in polynomial time.
- **Interpretation**: Foundational theorem of complexity theory — establishes that NP-completeness is non-empty and gives the canonical "hardest" problem. Everything in NP reduces to SAT, so solving SAT efficiently would collapse P and NP.
- **Example**: A graph 3-coloring instance reduces to SAT: variables $x_{v,c}$ = "vertex $v$ has color $c$"; clauses enforce each vertex has exactly one color and adjacent vertices differ. Satisfiable iff the graph is 3-colorable.
- **Applications**: Foundation of NP-completeness theory; basis for thousands of reductions proving problems NP-hard (3-SAT, Clique, Hamiltonian cycle, Subset Sum); practical use in SAT solvers for verification, planning, and AI.
- **Limitations**: Shows NP-completeness exists but does not resolve P vs. NP. SAT instances can be exponentially hard in the worst case; modern SAT solvers work well in practice via heuristics, not guarantees.
- **Related**: eq-rice-theorem, eq-hierarchy-theorems, eq-pcp-theorem, eq-big-o.
- **References**: Cook (1971) "The complexity of theorem-proving procedures"; Levin (1973); Sipser, *Introduction to the Theory of Computation*.
