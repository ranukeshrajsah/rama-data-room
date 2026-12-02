---
id: constraint-satisfaction
title: "Constraint Satisfaction Problems: Algorithms and Applications"
domain: artificial_intelligence
subdomain: reasoning
abstract: "A treatise on constraint satisfaction problems (CSPs): formal definitions, backtracking search with pruning, constraint propagation (arc consistency), conflict-directed backjumping, local search, and modern CP/SAT solver architectures."
keywords: ["CSP", "constraint propagation", "arc consistency", "backtracking", "CP-SAT", "local search"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Dechter, R. (2003). Constraint Processing. Morgan Kaufmann."
  - "Mackworth, A. K. (1977). Consistency in Networks of Relations. Artificial Intelligence, 8(1), 99–118."
  - "Prosser, P. (1993). Hybrid algorithms for the constraint satisfaction problem. Computational Intelligence, 9(3), 268–299."
evidence_class: mathematically_proven
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/25_ARTIFICIAL_INTELLIGENCE/09_constraint_satisfaction.md
document_type: document
last_reviewed: 2026-11-25
---

# Constraint Satisfaction Problems



## Formalization

A **constraint satisfaction problem** is a triple `(X, D, C)`:

- `X = {x_1, ..., x_n}`: a set of **variables**.
- `D = {D_1, ..., D_n}`: a **domain** for each variable (finite sets; continuous CSPs exist but are rarer).
- `C = {C_1, ..., C_m}`: **constraints** — relations restricting allowed tuples of values. A **binary CSP** has constraints over pairs; general CSPs allow higher arity.

A **solution** is an assignment `x_i ← v_i` with `v_i ∈ D_i` satisfying all constraints. Canonical examples: the 8-queens problem, map coloring, Sudoku, scheduling, protein structure prediction (CSPs/weighted CSPs), and natural-language parsing (e.g., constraint-based grammar formalisms).

The generic complexity result: deciding satisfiability of binary CSPs is NP-complete in general (even 3-coloring of graphs is NP-complete), so pruning is essential.

## Backtracking search and consistency

**Chronological backtracking** assigns variables one at a time, backtracking on conflict. Two mechanisms dominate modern CSP solving:

### Variable ordering

- **Minimum Remaining Values (MRV)**: choose the variable with fewest legal values; fail-first principle. Dramatically reduces search.
- **Degree heuristic**: break ties by choosing the most constrained variable (most constraints with unassigned neighbors).
- **Dom/deg ratio** (Bessière & Régin): MRV divided by degree; robust in practice.

### Value ordering

- **Least constraining value**: prefer the value ruling out fewest choices for neighbors.
- Conflict-directed backjumping (CBJ, Prosser 1993) and **dynamic backtracking** jump back to the actual source of conflict rather than chronologically.

### Constraint propagation

**Arc consistency (AC)**: for each constraint `C(x_i, x_j)`, every value `v ∈ D_i` must have a supporting value `w ∈ D_j` with `(v,w)` allowed. **AC-3** (Mackworth 1977) enforces arc consistency by iteratively revising domains:

```
revise(x_i, x_j): remove v ∈ D_i with no w ∈ D_j s.t. C(x_i,x_j)(v,w) holds
```

Stronger consistencies exist: **path consistency** (PC-2) checks triples; **singleton consistency** tests each value's viability. For non-binary constraints, **generalized arc consistency (GAC)** applies the same idea to constraint scopes, implemented via support-based filtering or specialized propagators (e.g., `all-different` via matching-based filtering, Régin's algorithm).

## Global constraints

Real CSPs use specialized propagators:

- **`all_different`**: Régin's filtering achieves GAC in polynomial time via bipartite matching.
- **`element`** (array indexing), **`regular`** (sequence membership in a DFA — used for scheduling and planning encodings), **`cumulative`** (resource scheduling — timetabling, RCPSP), **`no_overlap`** (disjunctive scheduling).

These propagators, combined with clause learning, power modern CP solvers.

## Local search

For large or loosely constrained problems, **min-conflicts** local search (Minton et al. 1992) repeatedly picks a conflicted variable and assigns the value minimizing conflicts. Min-conflicts solves n-queens for n in the millions and excels at scheduling. Variants: WalkSAT (for SAT), GSAT, simulated annealing on CSPs. Stochastic local search is incomplete but often finds solutions where systematic search times out; hybrid solvers combine both (e.g., CP solvers with LNS — large neighborhood search, used by CP-SAT).

## Modern solver architectures

- **CP solvers** (Gecode, Choco, OR-Tools CP-SAT): propagation + search; CP-SAT combines lazy clause generation (lazy clause generation turns propagator failures into learned clauses — the key innovation of Chuffed/CP-SAT) with SAT-style learning.
- **SAT encodings**: CSPs can be encoded as SAT (direct or support encoding); CDCL solvers then apply. For tightly constrained problems SAT often wins; for loosely constrained with heavy propagation needs, CP wins.
- **Global constraint catalog**: MiniZinc provides a vendor-neutral modeling language; XCSP format standardizes benchmarks.

## Learning-augmented CSP

Recent work uses ML to guide CSP solving: learned variable/value orderings (e.g., Gasse et al. 2019, learning branching heuristics for SAT/CP), neural propagators, and LLM-generated constraint models. Machine-learned heuristics can beat hand-designed ones but transfer poorly across domains.

## Applications

- **Scheduling**: job-shop, RCPSP, timetabling, crew rostering (all-different + cumulative dominate).
- **Configuration**: product configurators, software feature models.
- **Verification**: bounded model checking encodes transitions as CSPs/SAT.
- **Bioinformatics**: protein folding (contact-map CSPs), RNA structure.
- **NLP**: constraint-based parsing, word-sense disambiguation, grammar induction.
- **Puzzles**: Sudoku solvers via CP are canonical demos of propagation power.

## Constraint satisfaction problem formalism

A constraint satisfaction problem (CSP) is defined by variables `X = {x1, ..., xn}`, domains `D = {D1, ..., Dn}`, and constraints `C = {C1, ..., Cm}`. Each constraint `Ci` is a relation over a subset of variables that specifies allowed combinations. A solution is an assignment of values to all variables that satisfies every constraint.

CSPs are pervasive in AI: scheduling, planning, configuration, routing, and natural language parsing can all be modeled as CSPs. The challenge is that the search space grows exponentially with the number of variables and domain sizes. For example, a scheduling problem with 20 tasks and 10 time slots has `10^20` possible assignments before constraints are applied.

## Constraint propagation

Constraint propagation prunes the search space by enforcing local consistency. Arc consistency ensures that for every value of a variable, there is a supporting value in each neighboring variable's domain. If a variable's domain becomes empty, the problem is unsatisfiable. Path consistency extends this to triples of variables.

Algorithms such as AC-3 enforce arc consistency efficiently. They maintain a queue of arcs to revise and remove unsupported values. This can dramatically reduce the search space before backtracking begins. However, arc consistency is not complete: it may not detect all inconsistencies.

Global constraints such as `allDifferent`, `cumulative`, and `element` provide stronger propagation. `allDifferent` ensures that all variables in a set have distinct values. `cumulative` ensures that resource usage does not exceed capacity over time. These constraints are common in scheduling and resource allocation.

## Search algorithms

Backtracking search assigns variables one at a time and backtracks on failure. It is simple but can be slow for large problems. Forward checking prunes domains after each assignment, reducing the search space. Conflict-directed backjumping jumps back to the source of a conflict rather than chronological backtracking.

Local search methods such as min-conflicts assign all variables randomly and iteratively repair conflicts. Min-conflicts is efficient for large problems but can get stuck in local minima. Simulated annealing and tabu search can escape local minima but may be slower.

## Modern solver architectures

Modern CSP solvers such as Gecode, Choco, and OR-Tools combine constraint propagation, learning, and search. They use clause learning to avoid repeated conflicts, restarts to escape local minima, and portfolio strategies to choose the best search heuristic.

Lazy clause generation (LCG) combines constraint propagation with SAT solving. Constraints are encoded as propagators that generate clauses when conflicts are found. This allows solvers to leverage SAT techniques while maintaining high-level constraint reasoning.

## Learning-augmented CSP

Machine learning can improve CSP solving by learning variable ordering, value ordering, or search heuristics. For example, a learned model can predict which variable is most likely to cause a conflict, allowing the solver to branch on it first. This can dramatically reduce search time.

However, learning introduces challenges. The learned model may not generalize to new problems. It may be biased toward certain types of constraints. Hybrid approaches combine learning with traditional solvers for robustness.

## Worked example: scheduling

Consider scheduling 5 tasks on 3 machines with precedence constraints. Each task has a duration and a deadline. The goal is to find a schedule that satisfies all constraints. A CSP model has variables for task start times, domains for possible times, and constraints for precedence, resource capacity, and deadlines.

Constraint propagation can prune many assignments: if task A must precede task B, then B's earliest start time is A's end time. If task A has a deadline, its latest start time is deadline minus duration. These bounds can be propagated to reduce domains.

Search then assigns variables one at a time, using heuristics to choose the most constrained variable. If a conflict is found, the solver backtracks or learns a clause to avoid the same conflict.

## Comparison of CSP methods

| Method | Completeness | Efficiency | Best use |
|---|---|---|---|
| Backtracking | Yes | Low-medium | Small problems |
| Forward checking | Yes | Medium | Medium problems |
| Arc consistency | Partial | High | Preprocessing |
| Min-conflicts | No | High | Large problems |
| SAT-based | Yes | High | Structured problems |
| Learning-augmented | Yes | High | Repeated similar problems |

## Applications

CSPs are used in scheduling, planning, configuration, routing, and natural language parsing. Scheduling problems involve assigning tasks to resources and times. Planning problems involve finding action sequences that satisfy goals. Configuration problems involve selecting compatible components. Routing problems involve finding paths through networks. Parsing problems involve assigning syntactic structures to sentences.

## Exercises

1. Encode a simple scheduling problem as a CSP and solve it with backtracking.
2. Explain arc consistency and implement AC-3.
3. Compare min-conflicts and simulated annealing for a large CSP.
4. Design a learning-augmented CSP solver for a specific domain.
5. Discuss the trade-offs between completeness and efficiency in CSP solving.

## Practical recommendations

Choose the simplest CSP model that meets requirements. Use constraint propagation to prune the search space. Apply global constraints where appropriate. Consider learning-augmented methods for repeated similar problems. Test for completeness, optimality, and robustness. Document assumptions and limitations. Finally, integrate CSP solving with other AI components rather than treating it as isolated.

## Constraint propagation in detail

Arc consistency is a fundamental technique for pruning CSP search spaces. For a constraint `C(xi, xj)`, arc consistency ensures that for every value `v` in `Di`, there is at least one value `w` in `Dj` such that `C(v, w)` is satisfied. If no such `w` exists, `v` is removed from `Di`. This process is repeated until no more values can be removed.

AC-3 is a classic algorithm for enforcing arc consistency. It maintains a queue of arcs to revise and removes unsupported values. When a value is removed from a domain, all arcs pointing to that variable are added back to the queue. This ensures that inconsistencies are propagated efficiently.

Path consistency extends arc consistency to triples of variables. It ensures that for every pair of values `(vi, vj)` in `Di × Dj`, there is a value `vk` in `Dk` such that all three constraints are satisfied. This is stronger but more expensive. Path consistency can detect inconsistencies that arc consistency misses.

Global constraints provide even stronger propagation. `allDifferent` ensures that all variables in a set have distinct values. It uses algorithms like Régin's filtering to achieve generalized arc consistency. `cumulative` ensures that resource usage does not exceed capacity over time. It is essential for scheduling problems.

## Search algorithms and heuristics

Backtracking search assigns variables one at a time and backtracks on failure. It is simple but can be slow for large problems. Forward checking prunes domains after each assignment, reducing the search space. Conflict-directed backjumping jumps back to the source of a conflict rather than chronological backtracking.

Variable ordering heuristics choose which variable to assign next. The most constrained variable (smallest domain) is often a good choice. The most constraining variable (one that rules out the most values in other domains) can also be effective. Value ordering heuristics choose which value to assign first. The least constraining value (one that rules out the fewest values) can reduce backtracking.

Local search methods such as min-conflicts assign all variables randomly and iteratively repair conflicts. Min-conflicts is efficient for large problems but can get stuck in local minima. Simulated annealing and tabu search can escape local minima but may be slower.

## Modern solver architectures

Modern CSP solvers such as Gecode, Choco, and OR-Tools combine constraint propagation, learning, and search. They use clause learning to avoid repeated conflicts, restarts to escape local minima, and portfolio strategies to choose the best search heuristic.

Lazy clause generation (LCG) combines constraint propagation with SAT solving. Constraints are encoded as propagators that generate clauses when conflicts are found. This allows solvers to leverage SAT techniques while maintaining high-level constraint reasoning.

## Learning-augmented CSP

Machine learning can improve CSP solving by learning variable ordering, value ordering, or search heuristics. For example, a learned model can predict which variable is most likely to cause a conflict, allowing the solver to branch on it first. This can dramatically reduce search time.

However, learning introduces challenges. The learned model may not generalize to new problems. It may be biased toward certain types of constraints. Hybrid approaches combine learning with traditional solvers for robustness.

## Case studies

In scheduling, CSPs are used to assign tasks to resources and times. Constraints include precedence, resource capacity, deadlines, and setup times. Modern solvers can handle large scheduling problems with thousands of tasks.

In planning, CSPs are used to find action sequences that satisfy goals. Constraints include action preconditions, effects, and resource usage. Planning graphs provide heuristics for CSP-based planning.

In configuration, CSPs are used to select compatible components. Constraints include compatibility, capacity, and cost. Modern solvers can handle complex configuration problems with many variables and constraints.

In natural language parsing, CSPs are used to assign syntactic structures to sentences. Constraints include grammatical rules, semantic compatibility, and discourse structure. Parsing can be formulated as a CSP and solved with specialized solvers.

## Exercises: advanced CSP problems

1. Implement a CSP solver with arc consistency and backtracking.
2. Compare min-conflicts and simulated annealing for a large scheduling problem.
3. Design a learning-augmented CSP solver for a specific domain.
4. Explain how global constraints improve propagation in scheduling problems.
5. Discuss the trade-offs between completeness and efficiency in CSP solving.

## Practical recommendations

Choose the simplest CSP model that meets requirements. Use constraint propagation to prune the search space. Apply global constraints where appropriate. Consider learning-augmented methods for repeated similar problems. Test for completeness, optimality, and robustness. Document assumptions and limitations. Finally, integrate CSP solving with other AI components rather than treating it as isolated.

A useful test is to ask whether the solver can handle large problems efficiently. If it cannot, consider stronger propagation or learning-augmented methods. If it cannot explain failures, improve logging and validation. If it cannot handle uncertainty, consider probabilistic CSPs. CSP solving is ultimately about building systems that are not only accurate but also reliable and maintainable.

## A detailed worked example: course scheduling

Suppose a university must schedule 10 courses into 5 time slots and 3 rooms. Each course has a duration, a required room type, and instructor availability constraints. Some courses cannot be scheduled at the same time because they share an instructor or room. Some courses have prerequisites that must be scheduled earlier.

A CSP model has variables for each course's time slot and room. Domains are the possible slots and rooms. Constraints include:

- `allDifferent` for courses sharing an instructor or room.
- `precedence` for prerequisite courses.
- `capacity` for room capacity.
- `availability` for instructor time windows.

Constraint propagation can prune many assignments. For example, if course A must precede course B, and A has a latest finish time, then B's earliest start time is constrained. If a room has limited capacity, courses requiring that room type are constrained to available slots.

Search then assigns variables one at a time, using heuristics. The most constrained variable might be a course with few available slots due to instructor availability. The least constraining value might be a room that is less in demand. If a conflict is found, the solver backtracks or learns a clause.

This example illustrates how CSPs can model complex scheduling problems and how constraint propagation and search work together to find solutions efficiently.

## References within the treatise




Dechter (2003); Mackworth (1977); Prosser (1993); Minton et al. (1992); Bessière (2006) on global constraints; Boussemart et al. (2004) on dom/wdeg; Gecode/OR-Tools documentation; MiniZinc specification.

## Consistency hierarchy and complexity

Constraint propagation forms a hierarchy of local consistencies, each strictly stronger than the last:

| Consistency | Scope | Guarantee | Cost |
|---|---|---|---|
| Node consistency | single variable | domain values individually viable | O(1) per check |
| Arc consistency (AC) | constraint pairs | every value has a support | O(ed³) for AC-3 on dense graphs |
| Path consistency (PC) | variable triples | every value pair has a supporting third value | O(n³d⁵) naive |
| k-consistency / relational consistency | k-tuples | local k-ary consistency | exponential in k |
| Global consistency | whole problem | solution found or proved unsat | NP-complete |

The practical lesson: enforcing strong consistency is itself expensive, and for many real problems the *optimal* propagation level is problem-dependent. Régin's `all_different` propagator achieves GAC via bipartite matching (regin 1994): build a graph of variables-to-values edges for currently allowed assignments, find a maximum matching; values/variables not in any maximum matching (identified via strongly connected components and alternating paths) are removed. This gives GAC in O(n^2.5) rather than the naive exponential check — the canonical example of a *global constraint* whose specialized propagator beats generic arc consistency.

## A worked AC-3 trace

Consider three variables with binary `≠` constraints (a mini map-coloring): `A ∈ {1,2,3}`, `B ∈ {1,2,3}`, `C ∈ {1,2}` with constraints `A≠B`, `B≠C`, `A≠C`. Initialize the queue with all arcs. Processing arc `(A,B)`: every value of A has a support in B (1→2 or 3, etc.), so nothing is removed. Processing `(C,A)`: value `C=1` needs some `A≠1` — exists (2,3); `C=2` needs `A≠2` — exists. No pruning. Now suppose we add unary `A=1` (domain reduced to `{1}`): revising `(A,B)` removes `B=1` (no support); revising `(B,C)` then removes `C=1`? Check: `C=1` needs `B≠1`; `B` still has `{2,3}` — `C=1` keeps supports 2,3? Wait, `B≠C` with `C=1` needs some `B` value ≠1: yes. But `C=2` needs `B≠2`: B={2,3} has 3 — survives. However `(C,A)` with `A=1`: `C=1` violates `A≠C` directly → removed; `C=2` survives. Final: `A=1, B∈{2,3}, C=2` — arc consistency pruned two values without any search. Had we also set `B=2`, AC would cascade `C=1`? (C,A) removes nothing new; (B,C): `C=2` conflicts `B=2` → `C=2` removed → domain wipeout → unsatisfiable, detected before search.

## dom/wdeg and modern branching heuristics

Boussemart et al. (2004) introduced **dom/wdeg**: branch on the variable minimizing `domain_size / weighted_degree`, where `weighted_degree` counts constraints that caused failures, incremented each time a constraint triggers a wipeout. Over a run, constraints involved in failures accumulate weight, so the solver increasingly focuses on the "hard core" of the problem. dom/wdeg is *activity-based learning without clause learning* — it adapts the search order dynamically, often outperforming static MRV on structured instances, and it generalizes across problem classes better than learned heuristics. Modern CP solvers (Choco, Gecode, OR-Tools CP-SAT) combine dom/wdeg-style activity with restarts, clause learning (lazy clause generation in CP-SAT), and nogood recording.

**Large Neighborhood Search (LNS)** is the other workhorse: relax a subset of variables (destroy), re-optimize them (repair), accept improvements — essentially local search embedded in a complete solver. CP-SAT's default strategy uses LNS fragments guided by the LP relaxation of the model, which is why it dominates scheduling and routing benchmarks despite being incomplete in theory.

## Probabilistic and soft CSPs

When constraints cannot all be satisfied — or satisfaction probabilities matter — **weighted CSPs (WCSPs)** assign each constraint a cost for violation, turning the problem into cost minimization. Algorithms include bucket elimination for tree-structured WCSPs, soft arc consistency (EDAC, AC*), and branch-and-bound with lower bounds from cost propagation. Min-sum and max-product belief propagation apply the same factor-graph machinery as probabilistic inference — the WCSP and MAP-inference problems are formally equivalent. This unification explains why "constraint" and "probabilistic" solvers increasingly share infrastructure.

## Exercises (continued)

1. For the 3-variable map-coloring example, trace AC-3 step by step after asserting `B=1`; list every domain reduction in order.
2. Explain why `all_different` requires matching-based filtering rather than simple arc consistency to achieve GAC; give a concrete example where AC alone fails to detect that no system of distinct representatives exists.
3. Compare chronological backtracking, conflict-directed backjumping (CBJ), and dynamic backtracking on a problem with two independent subproblems where one is unsatisfiable: which method wastes the least work?
4. In a weighted CSP with costs `c_ij(vi,vj)` for violations, write the objective function and explain how soft arc consistency computes a lower bound.
5. Research MiniZinc: write a 10-line model for the course-scheduling problem and explain how a MiniZinc solver chooses between CP, MIP, and SAT backends.

## Further reading

- Dechter (2003), *Constraint Processing* — the comprehensive reference.
- Bessière (2006), "Constraint propagation" (in *Foundations of Artificial Intelligence*) — survey of global constraints.
- Rossi, van Beek & Walsh (2006), *Handbook of Constraint Programming*.
- Boussemart, Hemery & Lecoutre on dom/wdeg; Régin (1994) on all_different GAC filtering.
