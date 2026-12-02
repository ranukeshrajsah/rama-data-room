---
id: alg.greedy_dp
title: Greedy Algorithms and Dynamic Programming
domain: computer_science
subdomain: algorithms
abstract: Two fundamental optimization paradigms — greedy algorithms with their exchange arguments and matroid/greedy-choice structure, and dynamic programming with optimal substructure and overlapping subproblems — with canonical examples and correctness criteria.
keywords: [greedy-algorithms, dynamic-programming, optimal-substructure, matroid, exchange-argument, knapsack, coin-change]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Cormen et al., Introduction to Algorithms; Kleinberg & Tardos, Algorithm Design]
evidence_class: mathematically_proven
related: [alg.divide_conquer, alg.backtracking, alg.approximation]
status: COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/02_greedy_and_dynamic_programming.md
document_type: document
last_reviewed: 2026-11-24
---

# Greedy Algorithms and Dynamic Programming

These two paradigms solve optimization problems — problems seeking a best (maximum or minimum) solution among many feasible candidates. They are often presented together because they share the same skeleton — decompose, then build an optimal solution from optimal subsolutions — but differ critically in how much of the solution space they explore.

## Part I: Greedy Algorithms

### 1. The Greedy Method

A greedy algorithm constructs a solution incrementally: at each step it makes the locally optimal choice — the choice that looks best *right now* — without revisiting earlier decisions. The entire art of greedy algorithm design lies in proving that local optimality implies global optimality.

The canonical greedy loop:

1. While the solution is incomplete, select the candidate with the best immediate value (per some criterion).
2. Accept it if it is compatible with the partial solution.
3. Continue until no candidate can be added.

### 2. When Greedy Works: The Exchange Argument

The standard proof technique is the **exchange argument**: take an optimal solution O and transform it, one exchange at a time, into the greedy solution G without decreasing quality. If every exchange does not worsen the objective, G must be at least as good as O; since G is feasible and O is optimal, they are equal.

Canonical instances:

- **Activity selection**: sort intervals by finish time, greedily select the earliest-finishing compatible activity. Exchange argument: any optimal solution's first activity can be swapped for the earliest-finishing one without reducing the count.
- **Huffman coding**: repeatedly merge the two least-frequent symbols. Correctness follows from an exchange argument on code-tree shape.
- **Fractional knapsack**: take items in order of value/weight density. Note this solves only the *fractional* relaxation; the 0/1 knapsack is NP-hard and requires DP.
- **Minimum spanning tree (Kruskal/Prim)**: the cut property of graphs guarantees greedy edge selection is safe.

### 3. Matroids: The Structural Characterization

Edmonds' matroid theory provides the deepest known sufficient condition: a greedy algorithm is correct for all weight functions precisely when the feasible sets form a **matroid** — a set system satisfying heredity (every subset of a feasible set is feasible) and the exchange property (if A and B are feasible with |A| < |B|, some element of B can be added to A). Examples include forests in a graph (graphic matroid) and linearly independent sets (vector matroid). Recognizing matroid structure is often the cleanest route to a greedy proof.

### 4. When Greedy Fails

Greedy fails when early choices constrain later ones adversely. Classic counterexamples:

- **0/1 knapsack**: greedy by density can pick a heavy high-density item that blocks several slightly-less-dense items of greater total value.
- **Coin change with canonical coin systems**: greedy works for US coins but fails for arbitrary denominations (e.g., denominations {1, 3, 4} and amount 6: greedy picks 4+1+1 = 3 coins, optimal is 3+3 = 2 coins).
- **Shortest path with negative edges**: Dijkstra's greedy fails; Bellman–Ford is required.

The failure mode is always the same: the locally best choice is not part of *any* optimal solution.

## Part II: Dynamic Programming

### 5. Optimal Substructure and Overlapping Subproblems

A problem has **optimal substructure** if an optimal solution contains optimal solutions to its subproblems. It has **overlapping subproblems** if the naive recursion revisits the same subproblem many times.

DP exploits both: solve subproblems bottom-up (tabulation) or top-down with memoization, storing results so each subproblem is computed once. The paradigm requires:

1. A recurrence expressing the optimum in terms of smaller instances.
2. A proof that the recurrence is valid (optimal substructure).
3. Identification of which subproblems to compute and in what order.

### 6. The Two DP Styles

- **Top-down (memoized recursion)**: implement the natural recursive formulation; cache results. Advantage: computes only reachable subproblems. Disadvantage: recursion overhead, cache-miss costs.
- **Bottom-up (tabulation)**: fill a table in dependency order. Advantage: no recursion overhead, better locality. Disadvantage: may compute unused states.

### 7. Canonical DP Examples

- **Fibonacci**: F(n) = F(n−1) + F(n−2). Naive recursion is exponential; DP reduces to O(n) time, O(1) space (rolling variables) or O(n) space (table).
- **0/1 knapsack**: capacity c, items with weights w_i and values v_i. Recurrence: dp[i][w] = max(dp[i−1][w], dp[i−1][w−w_i] + v_i). O(n·c) time — pseudopolynomial: polynomial in the *numeric* input c, exponential in the *bit-length* of c.
- **Edit distance (Levenshtein)**: dp[i][j] = min(dp[i−1][j]+1, dp[i][j−1]+1, dp[i−1][j−1]+cost). O(|a|·|b|) time and space, reducible to O(min(|a|,|b|)) space.
- **Longest common subsequence**: O(mn) time/space.
- **Matrix-chain multiplication**: chooses parenthesization minimizing scalar multiplications. O(n³) time via the interval-DP recurrence dp[i][j] = min over k of dp[i][k]+dp[k+1][j]+cost.
- **Bellman–Ford-style shortest paths with negative edges**: dp[v][k] = shortest walk using at most k edges; O(VE) time.

### 8. Space Reduction and Reconstruction

DP tables often admit space optimization when the recurrence references only a constant number of prior rows/columns (rolling arrays). To *recover* the solution (not just its value), store parent pointers or decisions, or recompute from the final state — at the cost of extra time or memory.

### 9. Greedy vs. DP: Choosing Between Them

The decision procedure:

1. Try greedy first — it is simpler and often O(n log n) or O(n).
2. Prove correctness via exchange argument or matroid structure. If the proof fails, construct a counterexample.
3. If greedy fails, check for optimal substructure + overlapping subproblems → DP.
4. If subproblems don't overlap, plain divide-and-conquer suffices.
5. If even DP is exponential (e.g., NP-hard problems like knapsack in bit-length, TSP, SAT), consider approximation, randomized methods, or branch-and-bound.

## 10. Synthesis

Greedy and DP are the two most common paradigms for optimization problems solvable in polynomial time. Greedy is a special case where one globally-optimal choice is safe at every step; DP is the general technique that explores all relevant subproblems exactly once. Mastery of both — including knowing *why* greedy fails — is the practical core of algorithm design.

## 11. Detailed Pseudocode and Invariants

### 11.1 Activity Selection — Greedy with Exchange Argument

```
ACTIVITY_SELECT(A):                    # A sorted by finish time f_i
    selected = []
    last_finish = -infinity
    for activity a in A (in finish order):
        if a.start >= last_finish:     # compatible with all chosen
            selected.append(a)
            last_finish = a.finish
    return selected
```

**Exchange argument.** Let `G = {g1,...,gk}` be the greedy solution and `O = {o1,...,om}` an optimal solution, both sorted by finish time. We show `m <= k` by induction: `f(g_i) <= f(o_i)` for all `i` — because greedy picks the earliest-finishing compatible activity, its `i`-th pick finishes no later than any feasible `i`-th activity, including `o_i`. If `m > k`, then `o_{k+1}` finishes after `g_k`'s finish (since `f(o_{k+1}) >= f(g_k)`... precisely `f(o_{k+1}) >= f(o_k) >= f(g_k)`), so `o_{k+1}` is compatible with all of `G` — contradicting optimality of `O`. Hence `|O| <= |G|` and greedy is optimal.

### 11.2 0/1 Knapsack — DP Table and Reconstruction

```
KNAPSACK(W, items):                    # items have weight w_i, value v_i
    dp[i][w] = max value using first i items, capacity w
    for i = 1..n:
        for w = 0..W:
            dp[i][w] = dp[i-1][w]                    # skip item i
            if w_i <= w:
                dp[i][w] = max(dp[i][w],
                               dp[i-1][w - w_i] + v_i)  # take item i
    return dp[n][W]

RECONSTRUCT(i, w):                     # backtrack from (n, W)
    if i == 0 or w == 0: return []
    if dp[i][w] == dp[i-1][w]: return RECONSTRUCT(i-1, w)
    else: return [item_i] + RECONSTRUCT(i-1, w - w_i)
```

**Invariant.** `dp[i][w]` equals the optimum over items `1..i` with capacity `w`. The recurrence considers exactly the two cases — exclude item `i` (reduce to `i-1`) or include it (reduce capacity by `w_i`, add `v_i`) — and takes the max, so by induction on `i` the table is correct. Reconstruction works because the table stores enough information: whenever `dp[i][w] != dp[i-1][w]`, item `i` must be in *some* optimal solution for subproblem `(i,w)`.

**Space optimization.** Since row `i` depends only on row `i-1`, two rolling arrays suffice for the *value*; but reconstruction then requires either storing all rows (`Θ(nW)` space) or recomputing — the classic time/space trade-off. For `n, W ~ 10⁴` the full table is `10⁸` cells — feasible in C but not Python; meet-in-the-middle or branch-and-bound handle larger instances.

### 11.3 Longest Common Subsequence — Full Recurrence

```
LCS(X, Y):
    m, n = len(X), len(Y)
    dp = (m+1) x (n+1) table of zeros
    for i = 1..m:
        for j = 1..n:
            if X[i-1] == Y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
```

Boundary conditions `dp[i][0] = dp[0][j] = 0` encode "LCS with empty string is empty". The recurrence mirrors the structural fact: if last characters match, they belong to some LCS; if not, the optimum drops one of them. Reconstruction follows the same decision structure as knapsack.

## 12. Complexity Analysis with Derivations

### 12.1 Knapsack DP — Why `Θ(nW)` Is Pseudo-Polynomial

The table has `(n+1)(W+1)` cells, each filled in `O(1)` → `Θ(nW)` time and space. This is **pseudo-polynomial**: polynomial in the *numeric value* `W` of the input, but the input size is `Θ(n log W)` bits — the weights are encoded in binary. Thus the algorithm is polynomial in the *unary* encoding length but exponential in the *bit-length* encoding. This distinction matters: knapsack is NP-hard in the strong sense only when weights are part of input in binary; with unary weights DP is genuinely polynomial. Strong NP-hardness (NP-hard even when numbers are polynomially bounded in value) does not hold for knapsack — it admits a fully polynomial-time approximation scheme (FPTAS) via scaling, unlike strongly NP-hard problems such as 3-SAT or TSP.

### 12.2 LCS — Space-Time Trade-offs

The naive table is `Θ(mn)` time and space. For the *length only*, two rows suffice (`Θ(min(m,n))` space) since `dp[i][j]` depends on row `i-1` and the current row. For *reconstruction*, the Hunt–Szymanski or Hirschberg algorithms achieve `Θ(mn)` time with `Θ(m+n)` space by dividing the problem and using forward/reverse DP tables to find the midpoint of the LCS — the same technique as external-memory merge sort applied to DP.

When one string is much shorter (`m << n`), the bit-parallel LCS algorithm (Myers' bit-vector technique) computes the DP row using `⌈m/w⌉` machine words per text character — `Θ(n·m/w)` word operations, effectively `Θ(n)` for `m <= 64`, a massive practical speedup used in bioinformatics (sequence alignment seeds).

### 12.3 Greedy Sort Costs

Activity selection costs `Θ(n log n)` for the sort plus `Θ(n)` scan. Can we do better? If activities are already sorted by finish time (common in scheduling applications where data arrives ordered), the algorithm is `Θ(n)`. Comparison-based sorting lower bound `Ω(n log n)` applies only when sorting is required — the greedy *selection* itself is linear, showing that the paradigm's cost is dominated by preprocessing, not the greedy choice.

Huffman coding (see the companion string-algorithms treatise) is a greedy algorithm whose cost is `Θ(n log n)` via heap, or `Θ(n)` via linear-time selection when weights are bounded integers — another example where the greedy phase is cheap and sorting/selection dominates.

## 13. Worked Examples

### 13.1 Activity Selection Trace

Activities `(start, finish, name)`: A(1,4), B(3,5), C(0,6), D(5,7), E(3,8), F(5,9), G(8,11), H(8,12), I(2,13), J(12,14).

Sorted by finish: C(0,6)? — wait, sort properly: A(1,4), B(3,5), C(0,6), D(5,7), E(3,8), F(5,9), G(8,11), H(8,12), I(2,13), J(12,14) is the classic CLRS example with finishes 4,5,6,7,8,9,11,12,13,14 — already sorted. Greedy: select A (last=4); B starts 3 < 4 skip; C starts 0 < 4 skip; D starts 5 ≥ 4 select (last=7); E starts 3 skip; F starts 5 < 7 skip; G starts 8 ≥ 7 select (last=11); H starts 8 < 11 skip; I starts 2 skip; J starts 12 ≥ 11 select. Result `{A, D, G, J}` — 4 activities, optimal.

### 13.2 Knapsack Trace

Capacity `W=50`, items: 1(w=10,v=60), 2(w=20,v=100), 3(w=30,v=120). DP table (rows = items, cols = capacity 0..50, only key columns shown):

- After item 1: dp[1][w] = 60 for w ≥ 10.
- After item 2: dp[2][50] = max(dp[1][50]=60, dp[1][30]+100=160) = 160 (items 1+2).
- After item 3: dp[3][50] = max(dp[2][50]=160, dp[2][20]+120). dp[2][20] = max(skip→60? item1 needs w10: dp[1][20]=60... wait dp[1][20]=60 (item1 fits), dp[2][20] = max(dp[1][20]=60, dp[1][0]+100=100) = 100 (item 2 alone). So candidate = 100+120 = 220 > 160 → take item 3 with item 2 → `{2,3}`, value 220, weight 50. Reconstruction: dp[3][50]=220 ≠ dp[2][50]=160 → take item 3, recurse (2, 20): dp[2][20]=100 ≠ dp[1][20]=60 → take item 2, recurse (1, 0) → stop. Optimal `{2,3}` = 220. (Items 1+2+3 = 280 value but weight 60 > 50 — infeasible; `{1,3}` = 180; `{2,3}` wins.)

### 13.3 LCS Trace

`X = "ABCBDAB"`, `Y = "BDCABA"` (CLRS example). The DP table's last cell `dp[7][6] = 4`, corresponding to LCS `"BCBA"` or `"BDAB"` — length 4. Backtracking from `dp[7][7]`... indices: `X[6]='B'`, `Y[5]='A'` mismatch → move toward max of `dp[6][6]` vs `dp[7][5]`; standard reconstruction yields `BCBA`.

## 14. Edge Cases and Degenerate Inputs

- **Zero-capacity knapsack** (`W=0`): only zero-weight items with positive value matter; standard DP handles via `w=0` column — but beware infinite loops if zero-weight items exist and reconstruction doesn't advance `i`.
- **Negative weights/values in knapsack**: 0/1 DP still works (negative-value items simply never improve `dp`); unbounded knapsack with negative weights needs care to avoid unbounded loops.
- **All activities overlapping**: greedy selects exactly 1 — optimal since any two conflict.
 **Duplicate finish times**: sort stability determines order among ties; any order yields optimal *count* but may differ in which activities chosen.
- **LCS with empty strings**: `dp` boundaries handle it; `LCS("", "abc") = 0`.
- **Greedy failure modes**: coin change with denominations `{1, 3, 4}` and amount `6`: greedy picks `4+1+1 = 3` coins but optimal is `3+3 = 2`. This is the canonical counterexample proving greedy fails — the exchange argument breaks because taking the largest coin can preclude a better combination. Always attempt the exchange proof; a single counterexample kills the greedy approach.
- **DP with negative cycles**: shortest-path DP assumes no negative cycles; Bellman–Ford detects them explicitly.
- **Numerical issues in weighted scheduling**: weights as floats can cause `dp` comparisons to be order-sensitive; use exact arithmetic or epsilon comparisons for money.

## 15. Exercises

**E1 (Greedy proof).** Prove that Huffman's algorithm is optimal via an exchange argument: show there exists an optimal tree where the two least-frequent symbols are siblings at maximum depth.

**E2 (DP formulation).** Formulate the *unbounded* knapsack DP and explain why its recurrence `dp[w] = max(dp[w - w_i] + v_i)` differs from 0/1 by using the *same* row `dp[w]` (already including item `i`) rather than `dp[i-1][w]`.

**E3 (Counterexample hunt).** Find a set of activities where earliest-finish-time greedy fails if activities are sorted by *start* time instead — demonstrating that the sort key is essential to correctness.

**E4 (Space optimization).** Implement LCS length with `O(min(m,n))` space and verify against the full table on random strings; then implement Hirschberg's linear-space reconstruction.

**E5 (Approximation).** The greedy coin-change algorithm achieves ratio at most `c_max` (largest denomination) — prove or disprove, and compute the actual worst-case ratio for canonical US coins `{1,5,10,25}`.

**E6 (Synthesis).** Interval scheduling (unweighted) is solvable greedily in `O(n log n)`; weighted interval scheduling requires DP. Explain precisely which property of the unweighted problem (all weights equal → any maximal compatible set is maximum? no — greedy's earliest-finish choice is what matters) breaks when weights differ, using a concrete 3-interval example.

## 16. Implementation Notes

- Represent DP tables as 1-D rolling arrays when reconstruction is not needed; use `array`/`numpy` for large numeric tables.
- For knapsack reconstruction, store a `take[i][w]` bitset instead of the full value table — halves memory.
- Greedy algorithms deserve a proof attempt before implementation; keep the exchange-argument template: assume optimal `O`, transform to `O'` agreeing with greedy on first differing choice, show `O'` no worse.
- DP memoization (top-down) is often clearer than bottom-up tabulation and automatically skips unreachable states; use it when the state space is sparse.

## 17. Complexity Summary Table

| Algorithm | Paradigm | Time | Space | Notes |
|---|---|---|---|---|
| Activity selection | Greedy | `Θ(n log n)` sort + `Θ(n)` | `Θ(1)` extra | Optimal by exchange argument |
| Huffman coding | Greedy | `Θ(n log n)` | `Θ(n)` | Optimal prefix code; `Θ(n)` if weights bounded |
| Fractional knapsack | Greedy | `Θ(n log n)` | `Θ(1)` | Sort by value/weight density |
| 0/1 knapsack | DP | `Θ(nW)` pseudo-poly | `Θ(nW)` or `Θ(W)` rolling | NP-hard; FPTAS exists |
| Matrix-chain order | DP | `Θ(n³)` | `Θ(n²)` | Interval DP; reconstruction needs care |
| LCS / edit distance | DP | `Θ(mn)` | `Θ(mn)` or `Θ(min)` | Bit-parallel variants much faster |
| Coin change (min coins) | DP | `Θ(n·amount)` | `Θ(amount)` | Greedy fails in general |
| Interval scheduling (unweighted) | Greedy | `Θ(n log n)` | `Θ(1)` | Earliest-finish greedy optimal |
| Weighted interval scheduling | DP | `Θ(n log n)` | `Θ(n)` | Weighted breaks greedy |
| Rod cutting / coin change (max value) | DP | `Θ(n·W)` | `Θ(W)` | Unbounded vs 0/1 distinction critical |

The pattern across the table: greedy rows have near-linear or `n log n` costs and simple proofs; DP rows have polynomial-but-larger costs driven by state-space size (`nW`, `mn`, `n³`). Choosing between them is choosing between a proof obligation (exchange/matroid/greedy-stays-ahead) and a state-space design obligation (what are the subproblems, what is the recurrence, what is stored). Neither paradigm is universally superior: greedy wins on elegance and speed when its preconditions hold, while DP is the reliable fallback that always works when optimal substructure and overlapping subproblems are present — at the price of polynomial rather than near-linear cost.
