---
id: cc-04-np-completeness
title: "NP-Completeness: The Theory of Hard Search Problems"
domain: "Computational Complexity"
subdomain: "NP-Completeness"
abstract: "This treatise develops NP-completeness, Cook's theorem, Karp reductions, canonical NP-complete problems, approximation and parameterized consequences, and the evidence that P≠NP. It explains why NP-complete problems are central to algorithm design and cryptography."
keywords: ["NP-complete", "SAT", "Cook-Levin", "Karp reduction", "CLIQUe", "Hamiltonian cycle", "approximation", "P vs NP"]
agent: "agent_theory_expand"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.3"
status: "DRAFT COMPLETE"
sources: ["Cook (1971)", "Karp (1972)", "Sipser", "Garey and Johnson"]
evidence_class: "mathematically_proven"
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/08_COMPUTATIONAL_COMPLEXITY/04_np_completeness.md
document_type: document
last_reviewed: 2026-11-25
---

# NP-Completeness: The Theory of Hard Search Problems





## 1. Why NP-completeness matters

NP-complete problems are the hardest problems in NP under polynomial-time reductions. If any one of them has a polynomial-time algorithm, then P=NP and every problem in NP becomes tractable. If P≠NP, then no NP-complete problem has a polynomial-time algorithm unless P=NP. This makes NP-completeness a central concept in algorithm design, cryptography, and theoretical computer science.

This treatise defines NP-completeness, proves Cook's theorem that SAT is NP-complete, develops Karp's list of complete problems, and discusses consequences for approximation and parameterized complexity.

## 2. Definitions

A language \(L\) is in NP if it has polynomial-time verifiable certificates. A language \(L\) is NP-hard if every language in NP polynomial-time many-one reduces to \(L\). A language is NP-complete if it is both in NP and NP-hard.

Polynomial-time many-one reduction \(A\le_p B\) means there is a polynomial-time computable function \(f\) such that

\[
x\in A\iff f(x)\in B.
\]

If \(A\le_p B\) and \(B\in\mathrm P\), then \(A\in\mathrm P\). Thus reductions transfer tractability and hardness.

## 3. Cook's theorem

Cook's theorem states that Boolean satisfiability (SAT) is NP-complete. The proof idea is to encode the computation of a nondeterministic polynomial-time Turing machine as a Boolean formula. For an input \(x\) of length \(n\) and a machine running in time \(p(n)\), introduce variables for the state, head position, and tape contents at each time step. Clauses enforce valid transitions, correct initialization, and acceptance.

The resulting formula is satisfiable if and only if the machine has an accepting computation on \(x\). The construction is polynomial in \(n\), so SAT is NP-hard. SAT is clearly in NP because a satisfying assignment is a certificate.

Cook's theorem is the foundation of NP-completeness. It shows that a seemingly simple logical problem captures all of NP.

## 4. Karp's reductions

Karp introduced polynomial-time many-one reductions and proved that many natural problems are NP-complete by reducing from SAT or from other NP-complete problems. His 1972 paper listed 21 NP-complete problems, including:

- CLIQUE: does a graph have a clique of size \(k\)?
- INDEPENDENT SET: does a graph have an independent set of size \(k\)?
- VERTEX COVER: does a graph have a vertex cover of size \(k\)?
- HAMILTONIAN CYCLE: does a graph have a cycle visiting every vertex exactly once?
- TRAVELING SALESMAN (decision version): is there a tour of length at most \(k\)?
- GRAPH COLORING: can vertices be colored with \(k\) colors so adjacent vertices differ?
- SUBSET SUM: is there a subset of numbers summing to a target?

These reductions are often gadget constructions: local graph or formula structures encode logical constraints.

## 5. Proof techniques

NP-completeness proofs typically follow one of two patterns:

1. Direct reduction from SAT or TQBF.
2. Reduction from a known NP-complete problem.

For graph problems, one constructs gadgets representing variables, clauses, and constraints. For number problems, one uses modular arithmetic or subset constructions. The key is to show that the reduction is polynomial-time and preserves yes/no answers.

## 6. Examples of NP-complete problems

### SAT and 3-SAT

SAT asks whether a Boolean formula in conjunctive normal form has a satisfying assignment. 3-SAT restricts clauses to three literals and remains NP-complete. The restriction is proved by replacing long clauses with chains of auxiliary variables.

### CLIQUE and INDEPENDENT SET

CLIQUE asks for a set of \(k\) mutually adjacent vertices. It is NP-complete by reduction from vertex cover or independent set. INDEPENDENT SET is the complement problem on the same graph.

### HAMILTONIAN CYCLE

HAMILTONIAN CYCLE asks whether a graph has a cycle visiting every vertex exactly once. It is NP-complete by reduction from SAT using gadgets that enforce variable assignment and clause satisfaction.

### SUBSET SUM

SUBSET SUM asks whether a set of integers has a subset summing to a target. It is NP-complete by reduction from 3-SAT using numbers that encode literals and clauses.

## 7. Approximation and optimization

Many NP-complete problems are optimization problems: find the minimum vertex cover, maximum clique, shortest tour, etc. NP-completeness of the decision version implies that the optimization version is NP-hard. Approximation algorithms seek solutions within a guaranteed factor of optimal.

Some NP-hard problems have polynomial-time approximation schemes (PTAS), while others are APX-hard and cannot be approximated within certain factors unless P=NP. The PCP theorem implies strong inapproximability results for many problems.

## 8. Parameterized complexity

NP-completeness is worst-case over all input sizes. Parameterized complexity refines this by measuring complexity in terms of a parameter \(k"), such as clique size or treewidth. A problem is fixed-parameter tractable (FPT) if it can be solved in \(f(k)n^{O(1)}\) time. Many NP-complete problems are FPT for some parameters and W[1]-hard for others.

This perspective shows that NP-completeness does not preclude efficient algorithms for restricted instances.

## 9. Cryptographic implications

NP-complete problems are used in cryptography because their hardness is believed to provide security. However, NP-completeness alone does not imply cryptographic hardness; one-way functions and average-case hardness are stronger requirements. Still, the assumption P≠NP underlies much of modern cryptography.

## 10. Open problems

The central open problem is P vs NP. Other questions include whether NP-complete problems have subexponential algorithms, whether approximation ratios can be improved, and whether parameterized complexity collapses.

## 11. Detailed Cook-Levin construction

The Cook-Levin theorem proves SAT is NP-complete by encoding nondeterministic polynomial-time computation as a Boolean formula. For an input \(x\) of length \(n\) and a machine running in time \(p(n)\), introduce variables for the state, head position, and tape contents at each time step.

The tableau has rows indexed by time \(t=0,1,\ldots,p(n)\) and columns indexed by tape positions. Variables include:

- \(T_{t,i,s}\): at time \(t\), tape cell \(i\) contains symbol \(s\);
- \(H_{t,i,q}\): at time \(t\), the head is at position \(i\) in state \(q\);
- \(A_{t,q}\): at time \(t\), the machine is in state \(q\).

Clauses enforce:

1. Initial configuration: at time \(0\), the tape contains \(x\) followed by blanks, and the head is at the leftmost cell in the initial state.
2. Valid transitions: for each time \(t\), the configuration at \(t+1\) is obtained from the configuration at \(t\) by a legal transition of \(M\).
3. Unique head position: exactly one cell has the head at each time.
4. Unique state: exactly one state holds at each time.
5. Acceptance: at time \(p(n)\), the machine is in the accepting state.

The formula is satisfiable iff the machine accepts \(x\). The construction is polynomial in \(|x|\), so SAT is NP-hard.

## 12. Detailed Karp reductions

Karp's 1972 paper introduced polynomial-time many-one reductions and proved NP-completeness of many problems. The reductions are often gadget constructions: local graph or formula structures encode logical constraints.

For example, CLIQUE is NP-complete by reduction from vertex cover or independent set. The reduction constructs a graph where a clique of size \(k\) corresponds to a vertex cover of size \(k\). HAMILTONIAN CYCLE is NP-complete by reduction from SAT using gadgets that enforce variable assignment and clause satisfaction.

## 13. Detailed examples of NP-complete problems

### 13.1 SAT and 3-SAT

SAT asks whether a Boolean formula has a satisfying assignment. 3-SAT restricts clauses to three literals and remains NP-complete by replacing long clauses with chains of auxiliary variables.

### 13.2 CLIQUE and INDEPENDENT SET

CLIQUE asks for a set of \(k\) mutually adjacent vertices. INDEPENDENT SET is the complement problem on the same graph. Both are NP-complete.

### 13.3 HAMILTONIAN CYCLE

HAMILTONIAN CYCLE asks whether a graph has a cycle visiting every vertex exactly once. It is NP-complete by reduction from SAT.

### 13.4 SUBSET SUM

SUBSET SUM asks whether a set of integers has a subset summing to a target. It is NP-complete by reduction from 3-SAT using numbers that encode literals and clauses.

## 14. Approximation and optimization

Many NP-complete problems are optimization problems: find the minimum vertex cover, maximum clique, shortest tour, etc. NP-completeness of the decision version implies that the optimization version is NP-hard.

Approximation algorithms seek solutions within a guaranteed factor of optimal. Some NP-hard problems have polynomial-time approximation schemes (PTAS), while others are APX-hard and cannot be approximated within certain factors unless P=NP.

The PCP theorem implies strong inapproximability results for many problems. For example, MAX-3SAT cannot be approximated within a factor better than \(8/7\), and graph coloring cannot be approximated within \(n^{1-\epsilon}\).

## 15. Parameterized complexity

NP-completeness is worst-case over all input sizes. Parameterized complexity refines this by measuring complexity in terms of a parameter \(k\), such as clique size or treewidth. A problem is fixed-parameter tractable (FPT) if it can be solved in \(f(k)n^{O(1)}\) time.

Many NP-complete problems are FPT for some parameters and W[1]-hard for others. This shows that NP-completeness does not preclude efficient algorithms for restricted instances.

## 16. Cryptographic implications

NP-complete problems are used in cryptography because their hardness is believed to provide security. However, NP-completeness alone does not imply cryptographic hardness; one-way functions and average-case hardness are stronger requirements.

## 17. Open problems

The central open problem is P vs NP. Other questions include whether NP-complete problems have subexponential algorithms, whether approximation ratios can be improved, and whether parameterized complexity collapses.

## 18. Detailed Cook-Levin construction

The Cook-Levin theorem proves SAT is NP-complete by encoding nondeterministic polynomial-time computation as a Boolean formula. For an input \(x\) of length \(n\) and a machine running in time \(p(n)\), introduce variables for the state, head position, and tape contents at each time step.

The tableau has rows indexed by time \(t=0,1,\ldots,p(n)\) and columns indexed by tape positions. Variables include:

- \(T_{t,i,s}\): at time \(t\), tape cell \(i\) contains symbol \(s\);
- \(H_{t,i,q}\): at time \(t\), the head is at position \(i\) in state \(q\);
- \(A_{t,q}\): at time \(t\), the machine is in state \(q\).

Clauses enforce:

1. Initial configuration: at time \(0\), the tape contains \(x\) followed by blanks, and the head is at the leftmost cell in the initial state.
2. Valid transitions: for each time \(t\), the configuration at \(t+1\) is obtained from the configuration at \(t\) by a legal transition of \(M\).
3. Unique head position: exactly one cell has the head at each time.
4. Unique state: exactly one state holds at each time.
5. Acceptance: at time \(p(n)\), the machine is in the accepting state.

The formula is satisfiable iff the machine accepts \(x\). The construction is polynomial in \(|x|\), so SAT is NP-hard.

## 19. Detailed Karp reductions

Karp's 1972 paper introduced polynomial-time many-one reductions and proved NP-completeness of many problems. The reductions are often gadget constructions: local graph or formula structures encode logical constraints.

For example, CLIQUE is NP-complete by reduction from vertex cover or independent set. The reduction constructs a graph where a clique of size \(k\) corresponds to a vertex cover of size \(k\). HAMILTONIAN CYCLE is NP-complete by reduction from SAT using gadgets that enforce variable assignment and clause satisfaction.

## 20. Detailed examples of NP-complete problems

### 20.1 SAT and 3-SAT

SAT asks whether a Boolean formula has a satisfying assignment. 3-SAT restricts clauses to three literals and remains NP-complete by replacing long clauses with chains of auxiliary variables.

### 20.2 CLIQUE and INDEPENDENT SET

CLIQUE asks for a set of \(k\) mutually adjacent vertices. INDEPENDENT SET is the complement problem on the same graph. Both are NP-complete.

### 20.3 HAMILTONIAN CYCLE

HAMILTONIAN CYCLE asks whether a graph has a cycle visiting every vertex exactly once. It is NP-complete by reduction from SAT.

### 20.4 SUBSET SUM

SUBSET SUM asks whether a set of integers has a subset summing to a target. It is NP-complete by reduction from 3-SAT using numbers that encode literals and clauses.

## 21. Approximation and optimization

Many NP-complete problems are optimization problems: find the minimum vertex cover, maximum clique, shortest tour, etc. NP-completeness of the decision version implies that the optimization version is NP-hard.

Approximation algorithms seek solutions within a guaranteed factor of optimal. Some NP-hard problems have polynomial-time approximation schemes (PTAS), while others are APX-hard and cannot be approximated within certain factors unless P=NP.

The PCP theorem implies strong inapproximability results for many problems. For example, MAX-3SAT cannot be approximated within a factor better than \(8/7\), and graph coloring cannot be approximated within \(n^{1-\epsilon}\).

## 22. Parameterized complexity

NP-completeness is worst-case over all input sizes. Parameterized complexity refines this by measuring complexity in terms of a parameter \(k\), such as clique size or treewidth. A problem is fixed-parameter tractable (FPT) if it can be solved in \(f(k)n^{O(1)}\) time.

Many NP-complete problems are FPT for some parameters and W[1]-hard for others. This shows that NP-completeness does not preclude efficient algorithms for restricted instances.

## 23. Cryptographic implications

NP-complete problems are used in cryptography because their hardness is believed to provide security. However, NP-completeness alone does not imply cryptographic hardness; one-way functions and average-case hardness are stronger requirements.

## 11. Summary

NP-completeness identifies the hardest problems in NP under polynomial reductions. Cook's theorem proves SAT is NP-complete; Karp's reductions establish many natural problems as complete. NP-complete problems are central to algorithm design, approximation, parameterized complexity, and cryptography. The assumption P≠NP is one of the most important unproved conjectures in computer science.

## Appendix A: Why NP-completeness matters

NP-completeness is not just a classification; it has profound implications:

1. **Evidence of hardness:** If P≠NP, then NP-complete problems cannot be solved in polynomial time. This is the strongest known evidence that these problems are genuinely hard.

2. **Universality of hardness:** A single algorithm for any NP-complete problem would solve all NP problems. This makes NP-complete problems "universal" targets for algorithm design and hardness proofs.

3. **Cryptographic foundations:** Many cryptographic schemes rely on NP-hard or average-case hard problems. If P=NP, these schemes may be insecure (though not all—some rely on average-case hardness which is different).

4. **Approximation barriers:** The PCP theorem implies that many NP-hard optimization problems cannot be approximated within certain factors unless P=NP. This explains why approximation algorithms have inherent limits.

5. **Parameterized complexity:** NP-completeness is worst-case over all inputs; parameterized complexity refines this by measuring complexity in terms of structural parameters.

## Appendix B: The Karp 21 and beyond

Karp's 1972 paper "Reducibility among Combinatorial Problems" listed 21 NP-complete problems, establishing the field. These included:

- **Satisfiability variants:** 3-SAT, CNF-SAT, vertex cover, clique, independent set.
- **Graph problems:** Hamiltonian cycle, graph coloring, maximum clique, traveling salesman.
- **Scheduling and packing:** bin packing, job scheduling, set cover.
- **Algebraic problems:** subset sum, knapsack, integer programming.

Since then, hundreds of NP-complete problems have been identified across all areas of computer science: computational biology (sequence alignment, phylogeny), operations research (routing, scheduling), VLSI design (layout, testing), and artificial intelligence (planning, constraint satisfaction).

The list keeps growing because the reduction technique is powerful: once a problem is shown NP-hard, it inherits the full weight of NP-completeness.

## Appendix C: NP-hardness vs. NP-completeness

A language \(L\) is **NP-hard** if every language in NP reduces to it; it is **NP-complete** if it is also in NP. The distinction matters:

- NP-hard problems may not be in NP (e.g., TQBF is PSPACE-complete and hence NP-hard but not in NP unless NP=PSPACE).
- NP-complete problems are exactly the NP-hard problems in NP.
- Some problems are NP-hard but not known to be in NP (e.g., certain optimization problems).

NP-hardness is preserved under polynomial-time reductions; NP-completeness requires membership in NP. For search problems, Levin introduced a stronger notion of NP-completeness that includes average-case hardness.

## Appendix D: Exercises

1. Prove that SAT is NP-complete by reducing from an arbitrary NP language via the Cook-Levin construction.
2. Show that 3-SAT is NP-complete by reducing from general SAT.
3. Prove that CLIQUE is NP-complete by reducing from 3-SAT or vertex cover.
4. Explain the difference between NP-hard and NP-complete, and give an example of an NP-hard problem not known to be in NP.
5. Describe Karp's original 21 NP-complete problems and identify which are still central today.
6. Prove that if P=NP then every NP-complete problem has a polynomial-time algorithm.
7. Research one NP-complete problem outside classical combinatorics (e.g., in biology, physics, or AI) and describe its reduction.

## Appendix E: A reduction cookbook

Choosing the right source problem is the craft of NP-hardness proofs. The following table summarizes which NP-complete problem to reach for when proving a new problem \(L\) NP-hard, with the typical reduction pattern.

| Target problem \(L\) resembles | Reduce from | Typical construction |
|---|---|---|
| Satisfiability of constraints, covering, packing | 3-SAT | Encode variables as choices; clauses become coverage requirements or conflict constraints. |
| Subset selection, knapsack, scheduling | 3-SAT or CLIQUE | Each variable becomes an item with weight/value; clauses become packing constraints. |
| Graph structure (independent set, coloring, Hamiltonian path) | CLIQUE or 3-SAT | Complement/transform the graph; gadgets enforce clause satisfaction. |
| Ordering / permutation problems (TSP, bandwidth) | Hamiltonian Cycle or CLIQUE | Order vertices by tour position; adjacency gadgets encode allowed transitions. |
| Partition / exact cover | 3-DIMENSIONAL MATCHING or 3-SAT | Items become triples; constraints become disjointness requirements. |
| Game-like or quantified problems | TQBF or a \(\Sigma_k^p\)-complete problem | Strategies become certificates; opponent moves become universal checks. |

**Worked mini-example: Vertex Cover from CLIQUE.** Given graph \(G = (V,E)\) and integer \(k\), to show Vertex Cover NP-hard reduce from CLIQUE on the complement \(\bar G\). Key fact: \(S \subseteq V\) is a vertex cover of \(G\) iff \(V \setminus S\) is an independent set in \(G\), iff \(V \setminus S\) is a clique in \(\bar G\). Thus \(G\) has a vertex cover of size \(\le k\) iff \(\bar G\) has a clique of size \(\ge |V| - k\). The reduction is \(O(|V|^2)\) — build the complement adjacency and answer the CLIQUE oracle. Two observations generalize: (1) complements convert between clique and independent-set notions; (2) the "budget complement" trick \(|S| \le k \iff |V \setminus S| \ge |V| - k\) is ubiquitous in covering problems.

**A caution on reduction direction.** To prove \(L\) NP-hard, you reduce a *known-hard* problem \(A\) *to* \(L\): \(A \le_p L\). The direction is easy to invert accidentally — writing "reduce \(L\) to SAT" proves nothing about \(L\)'s hardness (every problem in NP trivially reduces to SAT by Cook–Levin). Similarly, proving \(L \in \mathrm{NP}\) requires exhibiting a polynomial certificate and verifier, a separate step from hardness.

**Parameterized variants.** Many of these problems admit FPT algorithms when parameterized by the budget \(k\) (e.g., Vertex Cover is solvable in \(O(1.2738^k + kn)\) time via iterative compression and measure-and-conquer branching). NP-completeness describes the worst case over all \(k\); it does not preclude exponential-in-parameter tractability, which is why parameterized complexity refines rather than replaces classical NP-hardness.
