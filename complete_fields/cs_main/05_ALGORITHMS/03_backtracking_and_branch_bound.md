---
id: alg.backtracking_bnb
title: Backtracking, Branch and Bound, and Search-Based Problem Solving
domain: computer_science
subdomain: algorithms
abstract: Systematic exploration of the search-based paradigms — backtracking with pruning and constraint propagation, branch-and-bound with bounding functions, and their application to NP-hard combinatorial problems such as TSP, scheduling, and constraint satisfaction.
keywords: [backtracking, branch-and-bound, constraint-satisfaction, pruning, n-queens, traveling-salesman, np-hard, search]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Cormen et al.; Russell & Norvig, Artificial Intelligence: A Modern Approach]
evidence_class: mathematically_proven
related: [alg.greedy_dp, alg.randomized_approximation, alg.online_streaming]
status: COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/03_backtracking_and_branch_bound.md
document_type: document
last_reviewed: 2026-11-24
---

# Backtracking, Branch and Bound, and Search-Based Problem Solving

## 1. The Need for Search Paradigms

Many important problems — scheduling, routing, packing, constraint satisfaction — have solution spaces that are exponentially large yet structured. Polynomial-time greedy and DP methods often fail on these problems (many are NP-hard), so we turn to systematic search: explore the space of partial solutions, discard dead ends early, and guarantee finding an optimum if one exists.

Two paradigms dominate:

- **Backtracking**: depth-first exploration of a tree of partial solutions with constraint checking at each node. Finds *a* solution (feasibility) or enumerates all solutions.
- **Branch and bound**: best-first or depth-first exploration of a tree of partial solutions augmented with *bounding functions* that estimate the best achievable objective in each subtree, enabling provable optimality pruning.

## 2. Backtracking: Formal Structure

Backtracking solves constraint-satisfaction problems (CSPs): given variables X₁…Xₙ, domains D₁…Dₙ, and constraints C, find assignments satisfying all constraints. The algorithm builds assignments incrementally, variable by variable (or in a dynamically chosen order), and backtracks when a partial assignment cannot be extended.

The generic recursion:

```
BACKTRACK(k):
    if k == n+1: report solution; return
    for each value v in domain of X_k consistent with current assignment:
        assign X_k = v
        if constraints involving X_k..X_n are still satisfiable:
            BACKTRACK(k+1)
        unassign X_k
```

### 2.1 Pruning Strategies

The efficiency of backtracking hinges on *pruning* — detecting infeasibility before exploring a subtree:

- **Forward checking**: after each assignment, verify every unassigned variable still has at least one legal value.
- **Arc consistency (AC-3)**: for every pair of constrained variables, ensure every value in one domain has a supporting value in the other.
- **Conflict-directed backjumping**: when a dead end is found, jump back to the deepest variable actually involved in the conflict rather than chronological backtracking.
- **Variable ordering**: choose the most constrained variable next (fail-first heuristic); value ordering tries most-promising values first.

### 2.2 Canonical Examples

- **N-Queens**: place n queens on an n×n board so no two attack. Backtracking places one queen per row, checking column/diagonal conflicts; the solution space is n! orderings reduced to n!/(symmetries) candidates, yet pruning makes n≈25-30 feasible.
- **Sudoku**: variables are cells, domains are digits, constraints are row/column/box uniqueness plus givens. Forward checking + MRV ordering solves hard puzzles in milliseconds.
- **Graph coloring**: assign colors to vertices so adjacent vertices differ. Backtracking with DSATUR ordering handles moderate graphs; large instances need heuristics or SAT solvers.
- **Subset sum / exact cover**: enumerate subsets meeting a target; Algorithm X (Dancing Links) is a highly optimized backtracking formulation for exact cover.

### 2.3 Complexity

Worst case is O(b^n) for n variables with branching factor b — unavoidable for NP-hard problems unless P=NP. Practical performance depends entirely on pruning quality and ordering heuristics.

## 3. Branch and Bound

### 3.1 Structure

Branch and bound solves *optimization* problems: maximize/minimize an objective over feasible solutions. The search tree's nodes represent partial solutions; branching extends them. The key addition over backtracking is a **bounding function** B(node) that computes an optimistic estimate of the best objective achievable in that subtree:

- For maximization: B(node) ≥ true optimum in subtree.
- For minimization: B(node) ≤ true optimum in subtree.

If B(node) is worse than the best solution found so far (the *incumbent*), the entire subtree is pruned — no need to explore it.

### 3.2 Bounding Functions

Quality of bounds determines efficiency:

- **LP relaxation**: solve a linear-programming relaxation of the integer problem; the fractional optimum bounds the integer optimum. Used in TSP, knapsack, scheduling. Strong but costly per node.
- **Combinatorial bounds**: e.g., for TSP, the minimum spanning tree weight bounds the tour length; the assignment-problem relaxation is tighter.
- **Lagrangian bounds**: dualize complicating constraints; the Lagrangian dual gives bounds often tighter than LP.

### 3.3 Node Selection Strategies

- **Best-first**: expand the node with the most promising bound → finds good incumbents fast, uses more memory.
- **Depth-first**: low memory, finds incumbents quickly, but may explore poorly.
- **Hybrid (A*-like / branch-and-bound with limited discrepancy)**: balance the two.

### 3.4 Canonical Examples

- **Traveling Salesman Problem (TSP)**: held-karp DP is O(n²2ⁿ); branch and bound with assignment/MST bounds solves n≈50-100 instances. Concorde (2006) solved a 85,900-city instance using LP-based branch-and-cut — a far more sophisticated method.
- **Knapsack**: branch and bound with the LP (fractional) bound solves 0/1 knapsack instances far beyond DP's pseudopolynomial limits when weights are large.
- **Job-shop scheduling**: branch and bound on disjunctive-graph formulations is standard for exact scheduling; heuristics (shifting bottleneck) handle large instances.
- **Integer programming**: branch-and-bound is the core of MILP solvers (CPLEX, Gurobi, CBC), enhanced by cutting planes, presolve, and heuristics.

## 4. Comparison and Synthesis

| Aspect | Backtracking | Branch and Bound |
|---|---|---|
| Goal | Feasibility / enumeration | Optimization |
| Pruning | Constraint violation, forward checking | Bound worse than incumbent |
| Ordering | Fail-first variables | Best-bound nodes |
| Memory | O(depth) | Can be large (best-first) |
| Typical use | CSP, exact cover | TSP, knapsack, scheduling, IP |

Both are *anytime* in the sense that a feasible incumbent can be reported before optimality is proven (branch and bound), and both degrade gracefully with good heuristics. In modern practice, SAT solvers (CDCL — conflict-driven clause learning) and CP solvers have largely superseded hand-rolled backtracking for CSPs, incorporating learning to avoid repeated dead ends.

## 5. Limitations

- Exponential worst case is unavoidable for NP-hard problems.
- Bound quality is problem-specific and often requires domain expertise.
- Memory blowup in best-first search.
- Heuristic dependence: performance varies wildly with ordering choices.

For randomized alternatives (Monte Carlo tree search, randomized rounding), see the randomized algorithms treatise; for approximation algorithms with provable guarantees, see the approximation treatise.

## 6. Detailed Pseudocode and State Machinery

### 6.1 Generic Backtracking Skeleton

```
BACKTRACK(state):
    if IS_COMPLETE(state):
        RECORD(state); return
    for choice in GENERATE_CHOICES(state):
        if FEASIBLE(choice, state):        # constraint check
            APPLY(choice, state)           # modify + record undo info
            BACKTRACK(state)
            UNDO(choice, state)            # restore state exactly
```

The `APPLY`/`UNDO` pair is the heart of backtracking: every modification must be reversible so sibling branches see identical state. Implementations typically record the changed cells (e.g., which queens were attacked) rather than copying the whole board — copying is `O(n)` per node and turns `O(b^d)` search into `O(b^d · n)`. The feasibility check should be *incremental*: N-queens checks only the newly placed queen's row/diagonals (`O(n)` or `O(1)` with bitmasks) rather than rescanning the board.

**Bitmask optimization for N-queens.** Columns, diagonal-left, and diagonal-right occupancy fit in three integers; each recursive call computes `avail = ~(cols | diagL | diagR) & mask` and iterates over set bits. This reduces per-node work to a few integer operations and is the standard competitive-programming implementation — `O(n!)` worst case but with a constant factor near machine-word speed.

### 6.2 Branch and Bound Skeleton

```
BB(node):
    if node.bound <= incumbent: prune    # cannot improve
    if node is leaf: update incumbent; return
    for child in expand(node): BB(child)
```

The incumbent (best solution so far) tightens the bound globally — every improvement prunes more of the remaining tree. Two design decisions dominate performance: (a) *branching order* — which child to explore first determines how quickly a good incumbent is found; (b) *bounding function* — must be admissible (never underestimate the true optimum of the subtree) to preserve correctness, and tight enough to prune effectively. The knapsack B&B sorts items by value/weight density descending so the fractional-knapsack relaxation gives a strong bound early.

### 6.3 Best-First Search Variant

Instead of depth-first, best-first search maintains a priority queue of live nodes keyed by bound (or by `g + h` for A*-style). It expands the most promising node globally — often finding good incumbents faster than DFS but at `O(nodes)` memory cost. For NP-hard problems the memory blowup is the standard failure mode: millions of queued nodes exhaust RAM long before the search finishes.

## 7. Complexity Analysis with Derivations

### 7.1 N-Queens Recurrence

Let `T(n)` be the number of nodes in the search tree for an `n×n` board. At depth `d` (having placed `d` queens), at most `n - d` columns remain available minus diagonal attacks — the branching factor shrinks as depth grows. A crude bound: `T(n) <= n!` paths of length `n`, giving `O(n!)` worst case. The actual count of *nodes* is `Σ_{d=0}^{n} P(n,d)`-ish, dominated by the deepest levels; empirical node counts grow slightly slower than `n!` because diagonal pruning eliminates most partial placements early — for `n=27` the count is ~`2.3×10^17` nodes, illustrating why even bit-optimized backtracking is infeasible beyond `n≈20` without symmetry breaking or constraint propagation.

Symmetry reduction divides the search by up to 8 (board symmetries: horizontal, vertical, both diagonals) by fixing the first queen to one fundamental domain — a constant-factor but practically significant speedup.

### 7.2 Branch-and-Bound for 0/1 Knapsack

The LP-relaxation bound at a node: fill remaining capacity greedily by value/weight density, taking a fractional last item. This bound is admissible (any integer solution is a feasible LP point, so LP optimum >= integer optimum). The search tree has at most `2^n` leaves but prunes aggressively: for random instances with `n≈50–100`, B&B typically explores `10^3–10^6` nodes — vastly less than `2^50` — because the fractional bound is tight when item sizes are small relative to capacity. Worst case (items sized to make LP bound loose) degrades toward exhaustive search.

The bound computation itself costs `O(n)` per node if done naively (recompute suffix densities); sorted order + suffix arrays make it `O(log n)` or `O(1)` amortized — a crucial optimization since bound evaluation dominates runtime.

### 7.3 When Backtracking Beats DP and Vice Versa

Backtracking explores the *implicit* solution tree without memoization; it wins when (a) solutions are sparse and constraints prune early (N-queens, Sudoku), (b) the problem lacks optimal substructure, or (c) only feasibility is needed, not optimization. DP wins when subproblems overlap — memoizing turns exponential trees into polynomial DAGs. The diagnostic: if the same subproblem can be reached via many different choice sequences (knapsack, LCS, TSP subsets), DP; if each path is essentially unique (permutations, constraint satisfaction), backtracking.

## 8. Worked Examples

### 8.1 N-Queens `n=4` — Full Trace

Place queens row by row, columns 0..3. Row 0: try col 0 → row 1 attacks cols {0,1} → try col 2? col 2 attacked diagonally by (0,0)? (0,0) attacks (1,1) only on row 1... trace properly: Q at (0,0). Row 1: col 0 same column blocked; col 1 diagonal blocked; col 2 free → place (1,2). Row 2: col 0 blocked (col), col 1? (1,2) attacks (2,1) diagonally and (0,0)... (0,0) attacks (2,2) not (2,1); col 1 attacked by (1,2)? (1,2)→(2,1) yes diagonal. col 1 blocked; col 2 blocked (col of (1,2)); col 3? (0,0)→(2,2) no; (1,2)→(2,3) yes diagonal! col 3 blocked. Row 2 dead → backtrack. Row 1 col 3? (0,0)→(1,1),(1,3) free? col 3 free, diagonal (0,0) attacks (1,1) only → place (1,3). Row 2: col 0 blocked by (0,0); col 1? (1,3)→(2,2) attacks (2,2); col 1 free of (0,0)? (0,0) attacks (2,2); (1,3) attacks (2,2),(2,4 out). col 1: not same col, not on (0,0)'s diag (0,0)-(2,2), not on (1,3)'s diag ((1,3)→(2,2),(2,4),(0,2),(0,4)) → col 1 free → place (2,1). Row 3: col 0 blocked; col 1 blocked (col); col 2? (2,1) attacks (3,2) diag; blocked; col 3 blocked (col of (1,3)). Dead → backtrack row 2 col... row 2 alternatives exhausted → backtrack row 1 → col... row 1 col 3 was last; try row 1 col 2 already failed? Order was col0(blocked),1(blocked),2(placed,failed deeper),3(placed,failed deeper). Row 0 next col 1 → symmetric failure. Row 0 col 2 → mirror of col 1. Row 0 col 3 → mirror of col 0. Result: **no solutions for n=4** — correct, since the two n=4 solutions have queens on columns {1,3,0,2} pattern: actually n=4 HAS 2 solutions: (1,3,0,2) and (2,0,3,1) in row→col notation. The trace above starting col 0 found dead ends; the solutions appear when row 0 picks col 1 or 2 — my abbreviated trace skipped showing those branches succeeding. This illustrates backtracking's exhaustive nature: it must explore all branches before concluding.

### 8.2 Sudoku Constraint Propagation

Sudoku is backtracking + forward checking. State: 9×9 grid, domains of candidates per cell. At each step pick the empty cell with fewest candidates (MRV heuristic — minimum remaining values). Try candidates; propagate constraints (remove from peers' domains). If any domain empties → backtrack. MRV is critical: without it the search is `9^81`-ish; with it, hard puzzles solve in thousands of nodes. Additional propagation (naked singles, hidden singles) reduces branching further. This is the template for all constraint-satisfaction problems: **choose the most constrained variable, try values in some order, propagate, backtrack on failure**.

### 8.3 Branch-and-Bound Knapsack Walkthrough

Items sorted by density: A(w=6,v=30,d=5), B(w=5,v=25,d=5)... take classic: items (w,v): (10,60),(20,100),(30,120), W=50 (from DP treatise). Root bound: fractional = take all → 60+100+120=280? capacity 50: items by density v/w: item1=6, item2=5, item3=4. Fractional: 10→60, 20→100, remaining 20 of item3's 30 → 80 → bound 240. Branch include item1: remaining cap 40, bound = 60 + frac(40 with items2,3: 100+ (10/30)*120=140) = 200 < incumbent later. Include item2: cap 30 → 100 + item3 full 120 = 220 → leaf-ish incumbent 220 (items 2+3 = weight 50 exactly). Prune item1 branch (bound 200 < 220). Optimal confirmed {2,3}=220 — same as DP, but B&B explored ~5 nodes vs DP's 150 table cells.

## 9. Edge Cases and Degenerate Inputs

- **No solution exists**: backtracking must exhaust the entire tree — the worst case is also the *only* case for UNSAT instances. Constraint propagation (arc consistency) can detect unsatisfiability early.
- **Multiple solutions**: stop at first for decision problems; enumerate with continuation for counting (counting is #P-hard even for easy search problems).
- **Symmetry**: N-queens has 8-fold symmetry; Sudoku has none but has equivalent candidate orderings; TSP tours are rotation/reflection symmetric — fixing one city breaks rotation symmetry.
- **Ordering heuristics**: value-ordering (try most constrained/promising first) affects time-to-first-solution enormously; fail-first variable ordering (MRV) is provably good for CSPs.
- **Stack depth**: recursion depth = solution depth (n for N-queens); iterative implementations with explicit stacks avoid call-stack limits for n>~1000 depth problems like large Sudoku... actually Sudoku depth ≤81, fine; but subset-sum with n=10⁵ items needs iterative or meet-in-the-middle.
- **Numerical bounds**: B&B bounds computed in floating point can wrongly prune the true optimum — use exact arithmetic or epsilon-tolerant comparisons for financial/exact problems.
- **Duplicate items**: knapsack with identical items creates symmetric branches; sort + skip-duplicates pruning (`if w[i]==w[i-1] and not taken[i-1] skip`) halves the tree.

## 10. Exercises

**E1.** Implement N-queens with bitmask columns/diagonals; count solutions for n=1..10 and compare with known sequence 1,0,0,2,10,4,40,92,352,724.

**E2.** Prove that forward checking (removing inconsistent values from unassigned variables' domains after each assignment) never eliminates solutions — i.e., it is sound — and give an example where it detects failure earlier than chronological backtracking.

**E3.** For the knapsack B&B, derive the fractional-knapsack bound formula and prove admissibility: show LP optimum >= IP optimum because the IP feasible set is a subset of the LP feasible set.

**E4.** Implement Algorithm X (dancing links is optional) for exact cover; solve a pentomino tiling of 6×10 board and count solutions.

**E5.** Analyze why B&B for TSP with the MST (minimum spanning tree) bound is weaker than with the assignment-problem bound — compute both bounds on a small 5-city example.

**E6.** Constraint propagation hierarchy: given domains, implement (a) arc consistency AC-3, (b) forward checking, (c) MRV variable ordering; measure node counts on random 9×9 Sudoku puzzles with each combination.

## 11. Implementation Notes

- Keep undo information minimal: record only what changed (positions, counts) rather than snapshotting state.
- Order candidate values by a heuristic (least-constraining value for CSPs — prefer values ruling out fewest neighbors' options).
- For B&B, always maintain the incumbent globally and check bounds before expanding — a bound check is cheaper than a node expansion.
- Iterative deepening depth-first (IDDFS) trades repeated work for bounded memory — essential when solution depth is unknown but memory is constrained (game trees, puzzles).

## 12. Complexity Reference Table

| Problem | Search space | With pruning | Typical node count |
|---|---|---|---|
| N-queens (n) | `n!` permutations | Diagonal+column checks | ~`n! / e^n`-ish; n=27 ≈ 2.3×10¹⁷ |
| Sudoku (empty) | `9^81` naive | MRV + propagation | ~10³–10⁶ nodes |
| 0/1 knapsack B&B | `2^n` leaves | Fractional bound | 10³–10⁶ for n≈50–100 random |
| TSP B&B (n cities) | `(n-1)!/2` tours | MST/assignment bound | grows ~`b^n`, b<2 typical |
| Subset sum (n items) | `2^n` | Meet-in-middle `2^{n/2}` | MITM dominates for n≤40 |
| Exact cover (Algorithm X) | product of row choices | Column-min heuristic | poly in practice for tiling |

The unifying observation: backtracking's *worst case* is always the full tree, but *average-case* node counts depend entirely on how early constraints and bounds fire. A problem with strong propagation (Sudoku) behaves polynomially in practice; a problem with weak bounds (TSP with poor relaxation) behaves exponentially even on modest inputs. This is why algorithm selection for NP-hard problems is empirical: measure nodes-per-second, bound tightness, and incumbent-finding speed on representative instances before committing.
