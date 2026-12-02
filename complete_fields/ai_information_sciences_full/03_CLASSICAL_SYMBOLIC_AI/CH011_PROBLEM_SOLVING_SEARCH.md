---
domain_id: AIIS-03-011
title: Problem Solving and Search — State Spaces, Heuristics, and Game-Tree Search
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div01-03
keywords: [search algorithms, state-space, BFS, DFS, uniform-cost search, A*, heuristics, IDA*, local search, adversarial search, minimax, alpha-beta pruning]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/03_CLASSICAL_SYMBOLIC_AI/CH011_PROBLEM_SOLVING_SEARCH.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Problem Solving and Search

## Abstract

Search is the foundational algorithmic paradigm of classical AI: given a problem, find a solution by exploring a space of possibilities. This chapter develops the formal framework — problem formulation as state-space graphs, goal tests, path costs — and the canonical algorithms: breadth-first and depth-first search, uniform-cost search, greedy best-first, A* with its admissibility and consistency conditions, iterative-deepening variants, local and stochastic search, and adversarial search via minimax and alpha-beta pruning. We analyze completeness, optimality, and complexity for each, and show how modern AI — from game-playing to LLM-based agents — inherits this framework while replacing explicit search with learned policies.

## Keywords

search algorithms, state space, BFS, DFS, uniform-cost search, A* search, heuristic functions, admissibility, IDA*, local search, minimax, alpha-beta pruning, adversarial search

## 1. Problem Formulation: The State-Space Graph

[ESTABLISHED] Any search problem decomposes into:

- **Initial state** s_0 — where the agent starts.
- **Actions** — available moves A(s) from state s.
- **Transition model** — result(s,a) → s' (deterministic) or distribution over s' (stochastic).
- **Goal test** — Goal(s) → {true, false}.
- **Path cost** — step cost(s,a,s'), total path cost g(s) = Σ step costs.

The problem is represented as a **state-space graph**: nodes are states, edges are actions. A **solution** is a path from s_0 to a goal state. This formulation is universal — chess, route planning, theorem proving, scheduling, and puzzle solving all reduce to it (Chapter 10 establishes that the underlying problems are typically NP-hard, making search unavoidable).

**Example — vacuum world**: states = (agent-location, dirt-status)² combinations; actions = move/suck; goal = no dirt. Small enough for exhaustive search; real problems have astronomically large state spaces.

## 2. Uninformed Search

### 2.1 Breadth-First Search (BFS)

Explore all nodes at depth d before depth d+1, using a FIFO queue. **Properties**: complete (finds solution if one exists, finite branching), optimal for unit-cost problems, time/space O(b^d) where b = branching factor, d = solution depth — exponential. Useful when solutions are shallow.

### 2.2 Depth-First Search (DFS)

Explore one branch to its end before backtracking, using a LIFO stack. **Properties**: complete only with cycle detection or finite depth bound; space O(bd) — much better than BFS for deep solutions; not optimal (finds *a* solution, not the best). The space advantage makes DFS the basis of backtracking search and most game-tree exploration.

### 2.3 Uniform-Cost Search (UCS)

Expand the node with lowest path cost g(n) first — a priority queue ordered by g. Equivalent to Dijkstra's algorithm on the state graph. **Properties**: complete and optimal for nonnegative costs; time/space O(b^{1+⌊C*/ε⌋}) where C* is optimal cost — can be much worse than BFS if costs are uniform, better when costs vary. UCS is the foundation of heuristic search when no heuristic is available.

## 3. Informed Search: Heuristics and A*

### 3.1 Greedy Best-First Search

Expand the node minimizing h(n) — estimated cost to goal. Fast but neither complete nor optimal; can get stuck in local minima. Useful when a good heuristic exists and solution quality is secondary.

### 3.2 A* Search

**Definition**: expand node minimizing f(n) = g(n) + h(n) — actual cost so far plus estimated remaining cost.

**Admissibility**: h(n) ≤ h*(n) (true optimal cost-to-go) — never overestimates.
**Consistency** (monotonicity): h(n) ≤ c(n,n') + h(n') for all successors n' — implied by admissibility for tree search; required for graph-search optimality without re-expansion.

**Theorem** [ESTABLISHED]: A* with admissible h is optimal — returns the minimum-cost solution. With consistent h, each node expanded at most once.

**Complexity**: expands all nodes with f(n) < C* — depends on heuristic quality. A perfect heuristic (h = h*) reduces to O(d) — straight to the goal. In practice, A* is exponentially faster than UCS with good heuristics.

**Example**: Manhattan distance on grid worlds is admissible and consistent. Euclidean distance in continuous spaces likewise. For sliding-tile puzzles, Manhattan distance is standard; pattern databases give stronger admissible heuristics.

### 3.3 Iterative Deepening (IDA*)

[ESTABLISHED] Combines DFS's memory efficiency with UCS's cost-boundedness: run DFS with cost bound C; if no solution, increase C to the minimum f-value exceeding C; repeat. Memory O(bd), time same as A* but re-explores — the standard for memory-constrained optimal search (used in game engines and robotics planning).

## 4. Heuristic Design

[ESTABLISHED] Heuristics are the critical engineering component:

- **Admissible heuristics**: relaxation — solve an easier version of the problem (ignore some constraints) and use its cost as h. E.g., for route planning, straight-line distance ignores obstacles.
- **Pattern databases**: precompute exact costs for subproblems (e.g., tile positions), combine admissibly.
- **Learned heuristics**: train a model to predict h*(n) from state features — must be made admissible via scaling or used non-admissibly for speed (weighted A*).
- **Domain-specific**: expert-designed heuristics remain superior in many applications.

**Weighted A***: f(n) = g(n) + W·h(n), W>1 — trades optimality for speed; bounded-suboptimal with W-bounded error.

## 5. Local and Stochastic Search

When the state space is too large for systematic search or no good heuristic exists, **local search** explores by iteratively improving a candidate solution:

- **Hill climbing**: move to neighbor with better evaluation; gets stuck in local optima.
- **Simulated annealing**: accept worse moves with probability exp(−Δ/T), cooling T — escapes local optima probabilistically.
- **Genetic algorithms**: population-based evolutionary search (computational intelligence division).
- **Tabu search**: forbid recently-visited states to escape cycles.
- **Large neighborhood search**: destroy and repair parts of a solution — used in scheduling and routing.

**Stochastic local search** (WalkSAT for SAT): random walk + greedy repair — often finds solutions where systematic search fails. Completeness is probabilistic, not guaranteed.

**When to use**: optimization problems where any good solution suffices (scheduling, routing, configuration); problems with enormous or continuous state spaces; problems where the evaluation function is cheap but the state space is unstructured.

## 6. Adversarial Search: Games

[ESTABLISHED] Two-player zero-sum games are search problems with an adversary: MAX chooses moves maximizing utility, MIN minimizes. The **game tree** has MAX nodes (agent) and MIN nodes (opponent).

### 6.1 Minimax

Value of a node: V(s) = max over actions of V(s') at MAX nodes, min at MIN nodes; leaves evaluated by static evaluation function. **Minimax theorem** (von Neumann, 1928): every finite zero-sum game has a value v such that MAX can guarantee ≥ v and MIN can guarantee ≤ v.

**Complexity**: O(b^d) for depth-d, branching b — infeasible for chess (b≈35, d≈40 ply).

### 6.2 Alpha-Beta Pruning

[ESTABLISHED] Prunes branches that cannot affect the minimax value: α = best value MAX can guarantee so far, β = best MIN can guarantee; cut off when α ≥ β. With perfect ordering, reduces to O(b^{d/2}) — effectively doubling searchable depth. Move ordering (try best moves first) is crucial.

### 6.3 Heuristic and Approximate Game Search

- **Depth-limited minimax** with evaluation function — standard for chess, checkers.
- **Monte Carlo Tree Search (MCTS)**: balance exploration/exploitation via UCB1; simulation-based evaluation — the method that powered AlphaGo (deep RL division covers the learned components).
- **Expectiminimax**: handles stochastic nodes (dice, chance) alongside adversarial ones.

### 6.4 Beyond Two-Player Zero-Sum

General-sum games, multiplayer games, and games with incomplete information require game theory (Chapter 8 covers decision theory; multi-agent systems division covers strategic interaction). Nash equilibrium replaces minimax as the solution concept.

## 7. Search in Practice: From Classical to Learned

[ESTABLISHED] Classical search assumes: (a) explicit state representation, (b) known transition model, (c) known goal test, (d) computable cost function. Real AI relaxes each:

- **Learned transition models**: model-based RL learns dynamics from experience.
- **Learned heuristics/policies**: neural networks approximate value functions or directly output actions — AlphaGo's policy network replaced breadth-first expansion.
- **Implicit search**: transformers trained on reasoning traces perform multi-step inference without explicit search — whether this constitutes "search" or learned pattern completion is contested (frontiers division).
- **LLM agents**: use classical tools (search engines, code execution) as external search — hybrid classical/neural architecture.

[EMERGING] The boundary between "search" and "learning" is blurring: learned heuristics guide classical search; classical search structures learned models' reasoning (chain-of-thought, tree-of-thoughts, self-consistency).

## 8. Complexity and Fundamental Limits

[ESTABLISHED] Per Chapter 10: most search problems are NP-hard or worse. Implications:

- Optimal solutions are generally intractable → heuristics, approximation, anytime algorithms.
- Worst-case guarantees are often pessimistic — real instances have structure.
- **No free lunch theorem**: averaged over all possible problems, no search algorithm outperforms any other — heuristic design must encode domain knowledge.
- **Admissibility vs. speed**: the fundamental tradeoff — stronger heuristics cost more to compute but prune more.

## 9. Additional Search Variants and Techniques [ESTABLISHED]

- **Beam search**: keep only top-k nodes by evaluation at each depth — memory-bounded best-first; used in machine translation, summarization, and LLM decoding (beam width trades quality for diversity).
- **Bidirectional search**: search forward from start and backward from goal simultaneously — reduces effective depth from d to d/2; requires invertible actions or goal-state generation.
- **Anytime search**: algorithms that return improving solutions over time — anytime A*, anytime heuristic search; essential for real-time systems.
- **Hierarchical search**: search at multiple abstraction levels — high-level goals decomposed into subgoals (connects to HTN planning, Chapter 14).
- **Memory-bounded search**: SMA*, RBFS — handle memory limits by forgetting/re-expanding nodes at cost of re-computation.

## 10. Means-Ends Analysis and Problem Decomposition [ESTABLISHED/HISTORICAL]

Newell & Simon's **General Problem Solver (GPS, 1957-59)** introduced means-ends analysis: compare current state to goal, identify differences, apply operators that reduce them, recursively solve subproblems for preconditions.

This is the intellectual ancestor of:

- **Hierarchical planning** (HTN, Chapter 14)
- **Goal regression** in planning
- **Task decomposition** in modern agent systems
- **Chain-of-thought reasoning** in LLMs — implicit means-ends analysis

[HISTORICAL] GPS's failure on complex problems (combinatorial explosion) taught the field that means-ends analysis alone is insufficient — but its insight that problems decompose hierarchically remains foundational.

## 11. Search in Continuous and Hybrid Spaces [EMERGING]

Classical search assumes discrete states; real problems are often continuous:

- **Sampling-based planning**: RRT (rapidly-exploring random trees), PRM (probabilistic roadmaps) — explore continuous configuration spaces by random sampling; the foundation of robot motion planning (robotics division).
- **Trajectory optimization**: direct collocation, multiple shooting — optimize continuous action sequences; used in legged locomotion and drone control.
- **Bayesian optimization**: model-based search over continuous parameters (Chapter 7 covers the optimization math).
- **Neural-guided search**: learned policies propose candidate actions; classical search verifies — the neuro-symbolic synthesis.

## 12. Search vs. Planning vs. Learning: Boundary Issues [CONTESTED]

[CONTESTED] The boundaries between these paradigms are blurry:

- Planning is search with goals and action models (Chapter 14 develops this).
- Learning can replace search (memorize solutions) or augment it (learn heuristics).
- Modern LLMs blur all boundaries: chain-of-thought is implicit search; retrieval is external memory; tool use invokes classical algorithms.

The corpus treats "search" as the algorithmic mechanism — however implemented — for exploring possibility spaces toward goals.

## 13. Heuristic Search in Specific Domains [ESTABLISHED]

Domain-specific search techniques:

- **Theorem proving**: resolution search over proof space — heuristic = symbol ordering, clause selection.
- **Planning**: heuristic = delete-relaxation distance (Chapter 14).
- **Constraint satisfaction**: MAC (maintaining arc consistency) + conflict-directed backjumping (Chapter 15).
- **Game playing**: evaluation functions + alpha-beta pruning + MCTS (Section 6).
- **Natural language**: chart parsing, shift-reduce parsing — grammar-constrained search.
- **Code generation**: beam search over token sequences — LLM decoding.

[ESTABLISHED] Each domain develops specialized heuristics and pruning techniques — general-purpose search is rarely optimal for specific problems.

## 14. Search Completeness and Termination [ESTABLISHED]

**Completeness**: guaranteed to find solution if one exists (with sufficient time/memory). BFS and UCS are complete for finite branching; DFS needs cycle detection; greedy and local search are incomplete.

**Termination**: algorithms must provably halt — requires finite state space or well-founded ordering. Real problems may have infinite spaces (continuous, unbounded); solutions: depth bounds, iterative deepening, or probabilistic termination guarantees.

**Optimality**: separate from completeness — UCS and A* (with admissible h) are optimal; greedy, weighted A*, and local search are not.

## 15. Adversarial Search in Depth [ESTABLISHED]

Game-tree search deserves detailed treatment as it's the most mature search application:

**Minimax algorithm**:

```
function MINIMAX(node, depth, maximizingPlayer):
    if depth == 0 or node is terminal: return EVALUATE(node)
    if maximizingPlayer:
        return max(MINIMAX(child, depth-1, false) for child in children(node))
    else:
        return min(MINIMAX(child, depth-1, true) for child in children(node))
```

**Alpha-beta pruning**: maintains α (best MAX can guarantee) and β (best MIN can guarantee); prune when α ≥ β. With perfect ordering, examines O(b^{d/2}) nodes instead of O(b^d) — the difference between depth 8 and depth 16 for chess.

**Evaluation functions**: heuristics estimating position value — material + positional features for chess; learned evaluations (Deep Blue's, AlphaGo's) for complex games.

**MCTS** (Monte Carlo Tree Search): balance exploration/exploitation via UCB1: select child maximizing Q(s,a) + c√(ln N(s)/N(s,a)); simulate random playouts; backup values. Powering AlphaGo, AlphaZero — handles imperfect information and large branching factors better than alpha-beta.

## 16. Search in AI Systems Today [EMERGING]

[EMERGING] Modern search applications:

- **LLM decoding**: beam search over token sequences — the dominant generation method.
- **Agent planning**: LLM agents use search over action sequences — ReAct, Tree of Thoughts, self-consistency.
- **Retrieval**: approximate nearest neighbor search over embeddings — vector databases.
- **Neural-guided search**: learned heuristics guide classical search — AlphaGo's policy network.
- **Test-time compute**: spending more computation at inference (search, verification, self-consistency) to improve outputs — the "inference scaling" paradigm.

[EMERGING] The boundary between search and learning blurs: learned models perform implicit search; explicit search structures learned models' reasoning.

## 17. Search Complexity Analysis [ESTABLISHED]

Detailed complexity analysis:

- **BFS**: O(b^d) time, O(b^d) space — exponential in solution depth.
- **DFS**: O(b^m) time (m = max depth), O(bd) space — better space, worse time for shallow solutions.
- **UCS**: O(b^{1+⌊C*/ε⌋}) — depends on optimal cost C* and minimum edge cost ε.
- **A***: expands nodes with f(n) < C* — O(b^d) worst case but much better with good heuristics.
- **IDA***: O(b^d) time, O(bd) space — same as A* time, DFS space.

[ESTABLISHED] The branching factor b is the killer: b=10, d=20 → 10^20 nodes; even b=2, d=40 → 10^12. Heuristics that reduce effective branching factor are essential — this is why heuristic design dominates search engineering.

## 18. Search in the Age of Deep Learning [EMERGING]

[EMERGING] How deep learning changed search:

- **Learned heuristics**: neural networks predict h*(n) or directly output actions — replacing hand-designed heuristics.
- **End-to-end search**: models learn to search implicitly — transformers performing multi-step reasoning without explicit search loops.
- **Test-time search**: beam search, self-consistency, tree-of-thoughts — spending inference compute on search-like exploration.
- **AlphaGo paradigm**: neural policy + value networks + MCTS — the canonical hybrid.

[EMERGING] Whether learned "search" constitutes genuine search or sophisticated pattern completion is philosophically contested (Chapter 5) — but practically, it achieves search-like results without explicit state-space exploration.

## 19. Search Algorithms in AI Systems [ESTABLISHED]

Where search lives in modern AI:

- **LLM decoding**: beam search over token sequences — the dominant generation method.
- **Agent planning**: LLM agents search over action sequences — ReAct, Tree of Thoughts.
- **Retrieval**: approximate nearest neighbor search — vector databases for RAG.
- **Constraint solving**: backtracking search for CSPs — Chapter 15.
- **Theorem proving**: resolution search over proof space — Chapter 12.
- **Game playing**: minimax/alpha-beta/MCTS — Section 6.

[ESTABLISHED] Search is universal — every AI system uses it somewhere, even if hidden inside learned models.

## 20. The Future of Search in AI [EMERGING/CONTESTED]

[EMERGING] Emerging search paradigms:

- **Test-time compute**: spending more computation at inference — search, verification, self-consistency.
- **Neural-guided search**: learned heuristics guiding classical search — the AlphaGo paradigm generalized.
- **Implicit search**: transformers performing multi-step reasoning without explicit search — whether this is "search" is philosophically contested.
- **Hybrid search**: classical search + learned models — the neuro-symbolic approach.

[CONTESTED] Whether learned models will replace explicit search, or whether they complement it, remains open — the boundary is blurring.

## 21. Conclusion / Synthesis

Search is AI's universal problem-solving mechanism: formalize the problem as a state space, then find a path to a goal. The algorithmic progression — BFS/DFS (blind) → UCS (cost-aware) → A* (heuristic-guided) → IDA* (memory-efficient) → local/stochastic search (approximate) → adversarial search (competitive) — trades completeness and optimality for speed and memory. Heuristic quality is the dominant factor; admissibility buys guarantees at cost. Modern AI inherits this framework while augmenting it with learned models: neural networks as heuristics, learned policies replacing search, and LLMs invoking classical search as tools. The fundamental limits are set by computational complexity (Chapter 10): perfect search is impossible, so intelligence is the art of searching well.

## Cross-References

- Chapter 10 (Discrete Math, Algorithms, Complexity; AIIS-02-010) — complexity analysis of search problems; NP-hardness.
- Chapter 12 (Logic-Based AI; AIIS-03-012) — theorem proving as search over proof space.
- Chapter 14 (Planning and Scheduling; AIIS-03-014) — planning as search with richer structure.
- Chapter 15 (Hybrid Neuro-Symbolic AI; AIIS-03-015) — learned heuristics and neural-guided search.
- Deep reinforcement learning division — MCTS, learned value functions, policy search.

## References / Further Reading

- Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4th ed.), Ch. 3–4.
- Pearl, J. (1984). *Heuristics: Intelligent Search Strategies for Computer Problem Solving*. Addison-Wesley.
- Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). "A formal basis for the heuristic determination of minimum cost paths." *IEEE Transactions on Systems Science and Cybernetics*, 4(2), 100–107.
- Korf, R. E. (1985). "Depth-first iterative-deepening." *Artificial Intelligence*, 27(1), 97–109.
- Russell, S., & Wefald, E. (1991). "Do the right thing: studies of limited rationality." *AAAI*.
- Nilsson, N. J. (1980). *Principles of Artificial Intelligence*. Tioga.
- Knuth, D. E., & Moore, R. W. (1975). "An analysis of alpha-beta pruning." *Artificial Intelligence*, 6(4), 293–326.
- Coulom, R. (2007). "Efficient selectivity and backup operators in Monte-Carlo tree search." *CIG*.
- Silver, D., et al. (2016). "Mastering the game of Go with deep neural networks and tree search." *Nature*, 529, 484–489.
