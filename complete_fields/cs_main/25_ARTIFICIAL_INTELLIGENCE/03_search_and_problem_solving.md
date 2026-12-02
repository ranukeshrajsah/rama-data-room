---
id: search-and-problem-solving
title: "Search and Problem Solving in AI"
domain: artificial_intelligence
subdomain: search
abstract: "A systematic account of AI problem-solving as search: problem formulation, uninformed and informed search strategies, adversarial search, and the role of heuristics in taming exponential state spaces."
keywords: ["search", "heuristics", "breadth-first", "A*", "problem solving", "state space"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.1"
sources:
  - "Russell, S. & Norvig, P. (2021). Artificial Intelligence: A Modern Approach, 4th ed. Pearson."
  - "Nilsson, N. J. (1980). Principles of Artificial Intelligence. Tioga."
  - "Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A Formal Basis for the Heuristic Determination of Minimum Cost Paths. IEEE Transactions on Systems Science and Cybernetics, 4(2), 100–107."
evidence_class: mathematically_proven
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/25_ARTIFICIAL_INTELLIGENCE/03_search_and_problem_solving.md
document_type: document
last_reviewed: 2026-11-24
---

# Search and Problem Solving in AI

## Problem formulation

A problem is specified by:

- **Initial state**: where the agent begins.
- **Actions and transition function**: the set of possible actions and the resulting states; deterministic problems use a function `RESULT(s,a)`, stochastic problems a distribution.
- **Goal test**: a predicate identifying goal states; may be explicit (named state) or implicit (e.g., any state with a tile at goal in 8-puzzle).
- **Path cost function** `g(s)` (or `g(n)` for nodes): additive cost, usually sum of step costs.

Search operates over a **state space** graph whose nodes are states and edges are actions. The **search tree** explored by an algorithm is a traversal of this implicit graph. Complexity is dominated by **branching factor** `b` and solution depth `d`; naive breadth-first search costs `O(b^d)` nodes, which is why heuristics and domain knowledge are essential.

## Uninformed (blind) search

- **Breadth-first search (BFS)**: expands nodes in order of depth; complete for finite branching and finite-depth solutions; optimal if step costs are uniform. Memory `O(b^d)` makes it impractical beyond shallow problems.
- **Uniform-cost search (UCS / Dijkstra)**: expands the lowest-`g` node; optimal for any non-negative step costs; same asymptotic memory as BFS.
- **Depth-first search (DFS)**: follows one path to maximum depth before backtracking; memory `O(bd)` but incomplete in infinite or poorly bounded spaces and not optimal.
- **Iterative deepening DFS (IDDFS)**: repeatedly runs DFS with depth limits `0,1,2,...`; combines DFS memory with BFS-like completeness and optimality for uniform costs; widely used for puzzle solvers.
- **Bidirectional search**: expands from both start and goal when actions are reversible; reduces effective depth from `d` to roughly `d/2` in favorable cases.

## Informed (heuristic) search

A **heuristic function** `h(s)` estimates the cost from state `s` to a goal. Quality is measured by:

- **Admissibility**: `h(s) ≤ h*(s)` for all `s`, where `h*` is the true optimal cost. Admissible heuristics guarantee optimality in tree search.
- **Consistency**: `h(s) ≤ c(s,a,s') + h(s')` for every action; consistency implies admissibility and enables graph-search optimality with closed sets.

Key algorithms:

- **Greedy best-first search**: expand node minimizing `h(n)`. Fast but not optimal; can wander.
- **A\***: minimize `f(n) = g(n) + h(n)`. With admissible `h`, A* is optimal; with consistent `h`, graph search is also optimal. A* expands every node with `f(n) < C*` (optimal cost), so its efficiency is determined entirely by heuristic accuracy — a result formalized in Dechter and Pearl (1985).
- **IDA\***: iterative-deepening A*; memory-bounded (transposition-table variants aside), preserving optimality with admissible `h`.
- **Weighted A\***: `f = g + W·h` with `W > 1` trades bounded suboptimality for speed; the bound is `W × C*` (Pohl 1970).

**Pattern databases** and **additive pattern-database heuristics** (Korf) provide strong admissible heuristics by precomputing costs of subproblems (e.g., individual tiles in the 15-puzzle). These made large-scale puzzle solving feasible and informed planning heuristics.

## Local search and optimization

When complete search is infeasible, local methods optimize states directly:

- **Hill climbing / steepest ascent**: move to the best neighbor; fails on plateaus and local optima.
- **Simulated annealing**: accept worse moves with probability `exp(Δ/T)`; provably converges to global optimum under cooling schedules under idealized conditions.
- **Genetic algorithms and evolution strategies**: population-based stochastic optimization; good for black-box, derivative-free problems.
- **Tabu search**: maintain a short-term memory of visited states to escape local optima.
- **Large neighborhood search** and **beam search** (bounded-width best-first) trade completeness for tractability in combinatorial problems.

## Adversarial search

Two-agent zero-sum games are searched with **minimax**: value `V(s) = max_a min_{a'} V(s')` over alternating turns. Pruning via **alpha-beta** reduces the effective branching factor from `b` to roughly `√b` at the same depth. Enhancements include move ordering, transposition tables, and **iterative deepening**. **Expectimax** generalizes to stochastic opponents; **Monte Carlo Tree Search (MCTS)** (Kocsis & Szepesvári, 2006; Coulom, 2006) samples playouts and balances exploration/exploitation via the UCB formula `a* = argmax [Q(a) + c√(ln N / n_a)]`, powering AlphaGo (Silver et al., 2016) and modern game engines.

## Problem-solving vs. learning

Classical search assumes a fully specified model. When the model is learned from experience, the problem becomes reinforcement learning or planning under uncertainty (POMDPs). The boundary is porous: heuristic search still underlies classical planning (Fast Downward, FF), robotics TAMP (task-and-motion planning), and program synthesis.

## Formal problem formulation

A search problem can be represented as a tuple `(S, s0, A, T, G, C)` where `S` is the state space, `s0` the initial state, `A` the action set, `T(s,a)` the successor states or costs, `G ⊆ S` goal states, and `C` a path-cost function. In graph search, states are nodes and actions are edges. In planning, states may be logical descriptions and actions may have preconditions and effects. In continuous control, the state space may be uncountable and search must be approximated by sampling or optimization.

The most important early decision is what counts as a state. If two histories lead to the same relevant conditions, they can be merged; this is the principle behind dynamic programming and transposition tables. If irrelevant differences are preserved, the search space explodes unnecessarily. Conversely, over-aggressive merging can discard information needed for legality or cost, producing invalid plans. A good state abstraction preserves action-relevant distinctions while eliminating bookkeeping detail.

Let `d(s)` be the cost from the start to `s`, `h(s)` an estimate of remaining cost to a goal, and `g(s)` the accumulated path cost. Uniform-cost search orders nodes by `g(s)` and is optimal for nonnegative edge costs. Breadth-first search ignores cost and finds shortest paths only when every action has unit cost. Depth-first search uses little memory but can miss shallow solutions or loop forever. Iterative deepening combines depth-first memory efficiency with breadth-first completeness by repeatedly increasing the depth bound.

## Informed search and admissibility

A* search orders nodes by

`f(s) = g(s) + h(s)`.

If `h` never overestimates the true remaining cost `h*(s)`, it is **admissible**, and A* returns an optimal path when the graph is finite and edge costs are consistent or when a closed-set implementation handles re-opening correctly. Consistency is stronger:

`h(s) ≤ c(s,s') + h(s')`

for every edge `(s,s')`. Consistent heuristics guarantee that once a node is expanded it need not be revisited.

A useful derivation comes from the triangle inequality. Suppose a goal `g` has true cost `h*(s)`. Any path through successor `s'` must pay at least `c(s,s') + h*(s')`. If `h` is consistent, the estimated cost `g(s)+h(s)` is a lower bound on the best completion through `s`, so A* never prefers a node that cannot lead to an optimal solution over one that can.

Greedy best-first search uses only `h(s)`, making it fast but potentially suboptimal. Weighted A* uses `f_w(s) = g(s) + w h(s)` with `w > 1`, trading solution quality for speed. The weighted objective can be interpreted as searching in a transformed cost space where heuristic guidance is amplified. In practice, `w` is tuned to the application's latency and quality requirements.

## Bidirectional and frontier search

Bidirectional search expands from both the initial state and a goal, meeting in the middle. If the branching factor is `b` and solution depth is `d`, unidirectional search may visit roughly `b^d` nodes, while bidirectional search can visit about `2b^{d/2}` when the meet is balanced. This quadratic reduction in depth exponent is often more valuable than constant-factor engineering.

The implementation is subtle. Forward and backward frontiers must use compatible state representations and action inverses. In planning, backward search may be harder because actions are not always invertible: adding a block may be easy forward but difficult to reason about backward. In games or continuous systems, goal states may be a set rather than a single node, requiring a frontier or set intersection.

Frontier search, also called beam-stack or bounded-search variants, maintains a limited set of promising nodes. It is incomplete but often finds good solutions in huge spaces. The trade-off is controlled by beam width and heuristic quality. A narrow beam can miss the only viable path; a wide beam approaches exhaustive search.

## Constraint propagation and problem structure

Many search problems have structure that generic graph algorithms ignore. Constraint satisfaction can prune branches before they are generated. For example, in route planning, time windows, vehicle capacity, and precedence constraints can be checked incrementally. In puzzle solving, invariant analysis can prove that a state is unsolvable without exploring it. In scheduling, resource calendars may make most orderings infeasible.

A powerful pattern is **generate-and-test with early pruning**: generate a partial candidate, check constraints that can already be violated, and discard infeasible branches before deeper search. This converts a flat search into a constraint-directed search. It also enables explanation: when no solution exists, the solver can report which constraint set was unsatisfiable.

## Local search and optimization

When the state space is too large for systematic search, local search may be more appropriate. Simulated annealing accepts worsening moves with probability

`P(accept) = exp(-ΔE / T)`,

where `ΔE` is the energy increase and `T` a temperature parameter. As `T` decreases, the algorithm becomes greedily hill-climbing. Genetic algorithms maintain a population and recombine candidates. Large neighborhood search destroys and repairs part of a solution. These methods do not guarantee optimality but can handle nonlinear constraints and huge combinatorial spaces.

The key design choice is the neighborhood. A good neighborhood preserves feasibility or makes repair easy. For example, in scheduling, moving one task may violate precedence; swapping two tasks may preserve more structure. For continuous problems, neighborhood size controls the exploration-exploitation balance: small steps refine, large steps escape local optima.

## Worked numerical example: grid pathfinding

Suppose a robot moves on a 5×5 grid from `(0,0)` to `(4,4)`. Moves cost 1 orthogonally and obstacles block cells. A Manhattan heuristic is `h(x,y)=|4-x|+|4-y|`. At the start, `g=0` and `h=8`, so `f=8`. If the robot moves east to `(1,0)`, then `g=1`, `h=7`, and `f=8`. Every monotone path to the goal has the same `f=8` until an obstacle forces a detour. A* will expand all states with `f=8` before any with `f=9`, which can be many nodes even though the answer is simple.

Now add a secondary objective: minimize turns. This changes the state from `(x,y)` to `(x,y,direction)`, because the cost of the next move depends on whether it continues straight. The heuristic must also account for direction; otherwise it may overestimate and lose admissibility. This example shows that problem formulation determines search difficulty. A change in objective can multiply the state space, even when the physical environment is unchanged.

## Comparison of search strategies

| Strategy | Completeness | Optimality | Memory | Best use |
|---|---|---|---|---|
| BFS | Yes on finite graphs | Yes for unit costs | High | Shortest unweighted path |
| DFS | No without safeguards | No | Low | Deep solutions, cycle detection needed |
| UCS | Yes for nonnegative costs | Yes | High | Minimum-cost path |
| A* | Yes with admissible h | Yes with admissible/consistent h | High | Informed optimal search |
| Greedy best-first | No | No | Medium | Fast approximate solutions |
| Bidirectional BFS | Yes on reversible graphs | Often yes with care | Medium | Large unweighted spaces |
| Local search | No | No | Low | Huge nonlinear spaces |

## Failure modes and safeguards

Search algorithms fail when the state representation is wrong, the heuristic is misleading, or the branching factor is too large. A common mistake is using a heuristic that is not admissible while still claiming optimality. Another is forgetting transpositions: the same state reached by different paths should share the best `g` value. In stochastic environments, deterministic heuristics may be replaced by expected cost or by sampling-based estimates, but then guarantees become probabilistic.

Safeguards include duplicate detection, path-cost bounds, anytime behavior, and iterative broadening. Anytime algorithms return the best solution found so far and improve it as time permits. Iterative broadening alternates among several heuristics or node orderings to avoid being trapped by one bad guidance function. These techniques are essential in real systems where time, memory, and uncertainty are finite.

## Pseudocode for A* with a closed set

```text
function A-STAR(start, goal, successors, h):
    open ← priority queue ordered by f(s) = g(s) + h(s)
    g[start] ← 0
    parent[start] ← null
    push open with (f=start+h(start), start)
    while open is not empty:
        s ← pop node with smallest f
        if s = goal:
            return reconstruct_path(parent, goal)
        for s' in successors(s):
            tentative_g ← g[s] + cost(s, s')
            if s' not in g or tentative_g < g[s']:
                g[s'] ← tentative_g
                parent[s'] ← s
                push open with (f=tentative_g+h(s'), s')
    return failure
```

The pseudocode assumes nonnegative costs and a consistent heuristic for strict optimality. For inconsistent heuristics, nodes may need reopening; the simplified closed-set version can be suboptimal unless modified.

## Exercises

1. Prove that Manhattan distance is admissible for 4-connected grid movement and inconsistent when diagonal moves are allowed without appropriate adjustment.
2. Give an example where greedy best-first search returns a much longer path than A* and explain why.
3. Design a state abstraction for a robotic arm that preserves collision and reachability but ignores joint-angle details irrelevant to the task.
4. Implement iterative deepening depth-first search and analyze its time overhead compared with breadth-first search.
5. Suppose edge costs are stochastic. How would you modify A* to minimize expected cost, and what guarantees can still be made?

## Further directions

Advanced search includes Monte Carlo tree search for adversarial or stochastic games, pathfinding on implicit graphs, sampling-based motion planning in continuous spaces, and learning-based heuristics that predict remaining cost. The central discipline remains the same: make the problem structure explicit, choose representations that preserve the information needed for decisions, and match algorithm guarantees to deployment requirements.

## Search as inference and optimization

A useful way to unify search methods is to view them as different ways of exploring a space of candidate solutions under a budget. Breadth-first search is exhaustive by level. Depth-first search is memory-bounded but may commit too early. Uniform-cost search is exhaustive by cost. A* adds a preference ordering shaped by a heuristic. Local search abandons systematic enumeration in favor of iterative improvement. None is universally best; each encodes a different assumption about where good solutions are likely to lie.

This perspective also clarifies why domain knowledge matters. If the heuristic is perfect, `h(s)=h*(s)`, then A* expands only nodes on optimal paths. If the heuristic is poor, A* can degenerate toward uniform-cost search or worse. If the branching factor is enormous, even a good heuristic may not save the search. Therefore, problem reformulation is often more valuable than algorithm selection. A better state representation, a decomposition into subproblems, or a learned proposal distribution can reduce effective branching factor more than a faster implementation.

Consider planning a business trip. The raw search space includes flights, hotels, ground transport, meetings, and contingencies. A naive search over all combinations is impossible. A hierarchical planner decomposes the problem: choose a city, then a flight, then a hotel, then local transport. Each level has its own constraints and heuristics. This is not merely a computational trick; it mirrors how humans reason about abstraction. The high-level plan "be in Paris on Tuesday" constrains lower-level choices without enumerating them.

## Anytime and bounded search

Many real systems cannot wait for an optimal solution. An anytime algorithm returns a feasible solution quickly and improves it as time permits. The quality-time curve matters as much as the final answer. For example, a navigation system may first return a reasonable route, then refine it when traffic updates arrive. A game player may choose a move immediately and continue analysis in the background.

Bounded search methods include beam search, limited discrepancy search, and branch-and-bound. Beam search keeps only the `k` best nodes at each depth, which is efficient but incomplete. Limited discrepancy search explores paths with few deviations from a preferred heuristic ordering, which is useful when the heuristic is usually right but occasionally wrong. Branch-and-bound maintains lower bounds to prune regions that cannot improve the incumbent solution, making it central to optimization.

The choice among these methods depends on the shape of the objective. If many near-optimal solutions exist, beam search may suffice. If one critical decision determines success, limited discrepancy search may be better. If a tight lower bound is available, branch-and-bound can prove optimality.

## Heuristic design as a modeling problem

A heuristic is not merely a speedup; it is a model of the remaining problem. Designing one requires understanding what makes states promising. In pathfinding, distance-to-goal is natural. In scheduling, a lower bound on remaining processing time is natural. In theorem proving, a measure of proof complexity may guide search. In games, an evaluation function approximates the value of a position.

Good heuristics often combine several signals. A travel planner might use distance, cost, time, and convenience. A robot might use obstacle proximity, battery level, and goal direction. The combination can be linear, weighted, or learned. If learned from data, the heuristic should be evaluated not only on average but on worst-case behavior, because search can be sensitive to rare misleading estimates.

## Search and learning

Modern systems often learn heuristics or policies instead of hand-coding them. A learned heuristic can predict remaining cost from state features, turning A* into a more informed search. A learned policy can directly propose actions, as in AlphaGo's policy network. These approaches blur the boundary between search and learning: search provides structure and guarantees, while learning supplies guidance.

However, learned components introduce new risks. If the heuristic is not admissible, A* may lose optimality. If the policy is biased, search may miss important alternatives. If training data does not cover rare states, the learned model may fail exactly where search is most needed. Hybrid systems therefore often combine learned proposals with symbolic verification or fallback algorithms.

## Exercises: deeper search problems

1. Derive a consistent heuristic for a robot that moves orthogonally and diagonally with different costs. Show why a naive Euclidean heuristic may overestimate.
2. Implement a transposition table and explain how it changes time and memory complexity.
3. Compare beam search and A* on a puzzle with many dead ends. When does beam search fail?
4. Design a hierarchical decomposition for automated meal planning. Identify the abstract actions, preconditions, and failure recovery at each level.
5. Suppose a heuristic is learned and occasionally underestimates badly. What safeguards preserve solution quality or at least detect likely suboptimality?

## Practical recommendations

Before choosing a search algorithm, write down the state variables, action costs, goal test, branching factor estimate, memory budget, and required solution quality. Then choose the simplest method that meets those constraints. Add pruning only when profiling shows a bottleneck. Document assumptions about admissibility, completeness, and stochasticity. Finally, test on adversarial cases: deep solutions, dead ends, ties, and distribution shift. Search algorithms are easy to implement and easy to misuse; clarity about guarantees is what makes them reliable.

## References within the treatise



Russell & Norvig (2021, ch. 3–4); Hart, Nilsson & Raphael (1968); Korf (1985) on IDA*; Dechter & Pearl (1985) on A* efficiency; Russell & Wefald (1991) on admissible heuristics in practice; Kocsis & Szepesvári (2006) and Coulom (2006) on MCTS; Silver et al. (2016) on AlphaGo.
