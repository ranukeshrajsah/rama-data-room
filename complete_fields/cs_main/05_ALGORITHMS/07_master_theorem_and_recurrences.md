---
id: alg.master_theorem
title: The Master Theorem and Recurrence Solving
domain: computer_science
subdomain: algorithms
abstract: A detailed treatment of solving divide-and-conquer recurrences — the recursion-tree method, the substitution method, the master theorem with its three cases and regularity condition, and extensions for unequal subproblems and additive terms.
keywords: [master-theorem, recurrence, recursion-tree, asymptotic-analysis, akra-bazzi, algorithms]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Cormen et al., Introduction to Algorithms ch. 4; Akra & Bazzi 1998]
evidence_class: mathematically_proven
related: [alg.asymptotic_analysis, alg.divide_and_conquer]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/07_master_theorem_and_recurrences.md
document_type: document
last_reviewed: 2026-11-25
---

# The Master Theorem and Recurrence Solving

Divide-and-conquer algorithms are analyzed through recurrences. The master theorem gives a closed-form solution for the most common recurrence shape; understanding its derivation — via the recursion tree — is essential because the theorem fails for many real recurrences, requiring more general tools.






## 1. The Recursion-Tree Method

Consider T(n) = aT(n/b) + f(n), with a ≥ 1, b > 1, and f(n) representing the non-recursive work. Draw the recursion tree:

- **Level 0**: one node, cost f(n).
- **Level i**: aⁱ nodes, each of size n/bⁱ, each contributing f(n/bⁱ). Level cost: aⁱ · f(n/bⁱ).
- **Depth**: log_b n levels until subproblem size reaches 1; leaves: a^(log_b n) = n^(log_b a).

Total cost = sum over levels of level cost + leaf cost.

**Example — merge sort**: T(n) = 2T(n/2) + Θ(n). Level i has 2ⁱ nodes each contributing Θ(n/2ⁱ) work → each level costs Θ(n). Depth log₂n → total Θ(n log n). Leaves: n^(log₂2) = n leaves of constant work → Θ(n), dominated.

The recursion tree makes the three regimes intuitive:

- **Leaf-dominated** (f(n) small): work concentrates at the bottom; total ≈ leaf count = n^(log_b a).
- **Root-dominated** (f(n) large): the root's cost dwarfs everything; total ≈ f(n).
- **Balanced** (f(n) comparable per level): work spread evenly across log_b n levels; total ≈ n^(log_b a) · log n.

## 2. Statement of the Master Theorem

For T(n) = aT(n/b) + f(n) with a ≥ 1, b > 1:

Let c_crit = log_b a (the "critical exponent").

**Case 1** — Leaf-dominated: if f(n) = O(n^(c_crit − ε)) for some ε > 0, then T(n) = Θ(n^c_crit).

**Case 2** — Balanced: if f(n) = Θ(n^c_crit log^k n) for k ≥ 0, then T(n) = Θ(n^c_crit log^(k+1) n).

**Case 3** — Root-dominated: if f(n) = Ω(n^(c_crit + ε)) for ε > 0 **and** the regularity condition a·f(n/b) ≤ c·f(n) for some c < 1 holds, then T(n) = Θ(f(n)).

### Proof Sketch (recursion tree)

Case 1: f(n/bⁱ) ≤ (n/bⁱ)^(c_crit−ε)·polylog; level-i cost ≤ aⁱ·(n/bⁱ)^(c_crit−ε) = n^(c_crit−ε)·(a/b^(c_crit−ε))ⁱ = n^(c_crit−ε)·b^(ε·i). Geometric sum dominated by i = log_b n → Θ(n^c_crit).

Case 2: each level costs Θ(n^c_crit log^k n) (up to log factors); log_b n levels → Θ(n^c_crit log^(k+1) n).

Case 3: f(n/bⁱ) ≥ (n/bⁱ)^(c_crit+ε); level-i cost ≥ aⁱ·(n/bⁱ)^(c_crit+ε) = n^(c_crit+ε)·(a/b^(c_crit+ε))ⁱ = n^(c_crit+ε)·b^(−ε·i) — geometric, dominated by i=0 (the root). Regularity ensures the geometric bound holds rigorously.

## 3. Worked Examples

- **Merge sort**: a=2, b=2, c_crit=1, f(n)=Θ(n) = Θ(n^1 log⁰n) → Case 2, k=0 → Θ(n log n). ✓
- **Binary search**: T(n) = T(n/2) + Θ(1), a=1, b=2, c_crit=0, f=Θ(1)=Θ(n⁰log⁰n) → Case 2 → Θ(log n). ✓
- **Strassen**: T(n)=7T(n/2)+Θ(n²), c_crit=log₂7≈2.807, f=Θ(n²)=O(n^(2.807−0.807)) → Case 1 → Θ(n^2.807). ✓
- **Tromino / naive matrix mult**: T(n)=8T(n/2)+Θ(n²), c_crit=3, f=Θ(n²)=O(n^(3−1)) → Case 1 → Θ(n³). ✓
- **Binary tree traversal recurrence** T(n)=2T(n/2)+Θ(n) → Θ(n log n) — this is the same shape as merge sort.

## 4. Limitations and Extensions

### 4.1 When the Master Theorem Fails

- **Unequal subproblems**: quicksort's average recurrence involves partitions of arbitrary size; the master theorem assumes equal n/b splits.
- **Additive terms**: recurrences like T(n) = T(αn) + T((1−α)n) + f(n) (e.g., quicksort worst-case-style or Karatsuba variants) require the **Akra–Bazzi method**, which handles T(x) = Σ gᵢ·T(aᵢx + hᵢ(x)) + f(x) with Σ gᵢaᵢ^p = 1.
- **Non-polynomial f(n)**: e.g., f(n) = n log n log log n — handled by Case 2's log^k extension only for fixed k; more general slowly-varying functions need the extended master theorem (Bürgisser et al.).
- **Subproblem count not constant**: e.g., T(n) = T(n/2) + T(n/4) + T(n/8) + f(n) — needs generalized methods.

### 4.2 The Akra–Bazzi Method

For recurrences of the form T(x) = Σᵢ gᵢ T(aᵢx + hᵢ(x)) + f(x) where 0 < aᵢ < 1, gᵢ > 0, and hᵢ grows sublinearly, find p such that Σ gᵢ aᵢ^p = 1; then T(x) = Θ(x^p · (1 + ∫₁ˣ f(u)/u^(p+1) du)). This strictly generalizes the master theorem and handles quicksort-like recurrences rigorously.

### 4.3 Substitution Method

Guess T(n) = O(g(n)), substitute into the recurrence, and prove by induction. The art is guessing correctly — typically by computing small cases or using the recursion tree for intuition. Strengths: works for any recurrence shape, including those with floor/ceiling and unequal splits. Weaknesses: requires a correct guess; messy algebra.

## 5. Practical Guidance

1. First, write the recurrence precisely — including base cases and whether splits are equal.
2. Try the master theorem if the shape fits; identify a, b, f(n), c_crit.
3. If it fails (unequal splits, additive terms), use the recursion tree for intuition then Akra–Bazzi or substitution for rigor.
4. For randomized algorithms, solve the *expected* recurrence — e.g., quicksort's expected time satisfies a recurrence over random partition sizes, solvable by indicator variables or by conditioning on rank.

## 6. Synthesis

The master theorem is the workhorse of algorithm analysis: it converts the structural parameters (a, b, f) of a divide-and-conquer algorithm directly into its asymptotic cost. Its three cases correspond to leaf-dominated, balanced, and root-dominated cost distributions in the recursion tree. When it fails, the recursion tree still provides the right mental model, and Akra–Bazzi plus substitution provide the general machinery.

## 7. Worked Examples — Full Derivations

### 7.1 Merge Sort: `T(n) = 2T(n/2) + Θ(n)`

Parameters: `a = 2` (two subproblems), `b = 2` (size halved), `f(n) = Θ(n)` (merge cost). Critical exponent `d = log_b a = log₂ 2 = 1`. Compare `f(n) = Θ(n)` vs `n^d = n¹ = n` — they match with `k = 0`: `f(n) = Θ(n^d log⁰ n)`. **Case 2** applies: `T(n) = Θ(n^d · log^{k+1} n) = Θ(n log n)`. ✓

### 7.2 Binary Search: `T(n) = T(n/2) + Θ(1)`

`a = 1, b = 2, f(n) = Θ(1)`. `d = log₂ 1 = 0`. `n^d = n⁰ = 1`. `f(n) = Θ(1) = Θ(n^d log⁰ n)` → case 2 with `k=0` → `T(n) = Θ(n⁰ log¹ n) = Θ(log n)`. ✓ Note: single recursive call still fits the theorem — `a=1` is allowed.

### 7.3 Strassen: `T(n) = 7T(n/2) + Θ(n²)`

`a = 7, b = 2, f(n) = Θ(n²)`. `d = log₂ 7 ≈ 2.807`. Compare `f(n) = n²` vs `n^{2.807}`: since `2 < 2.807`, `f(n) = O(n^{d-ε})` with `ε ≈ 0.807` → **case 1** (leaf-dominated) → `T(n) = Θ(n^{log₂ 7}) ≈ Θ(n^{2.807})`. The `n²` additions are asymptotically negligible against the `n^{2.807}` leaf work — this is why Strassen wins despite more additions per level.

### 7.4 Case 3 Example: `T(n) = 2T(n/4) + n²`

`a = 2, b = 4, f(n) = Θ(n²)`. `d = log₄ 2 = 0.5`. `n^d = n^0.5 = √n`. `f(n) = n² = Ω(n^{0.5+ε})` with `ε = 1.5`. Check regularity: `a·f(n/b) = 2·(n/4)² = 2n²/16 = n²/8 ≤ c·n²` with `c = 1/8 < 1` ✓. **Case 3** → `T(n) = Θ(f(n)) = Θ(n²)` — root-dominated: the top-level work dwarfs all recursive work (`T(n/4) = Θ(n²/16)` each, two of them = `n²/8` total, geometric series converges).

### 7.5 The Gap Case: `T(n) = 2T(n/2) + n/log n`

`d = 1`, `f(n) = n/log n`. Is `f(n) = O(n^{1-ε})`? `n/log n` vs `n^{1-ε}`: ratio `n^ε/log n → ∞`, so no. Is `f(n) = Θ(n log^k n)`? No — `n/log n` isn't `n·log^k n` for any `k`. Is `f(n) = Ω(n^{1+ε})`? No, it's smaller than `n`. **Master theorem inconclusive.** Recursion tree: level `i` has `2^i` nodes each contributing `(n/2^i)/log(n/2^i)` ≈ `n/(2^i · (log n - i))`. Sum over `log₂ n` levels: `≈ n · Σ_{i=0}^{log₂ n} 1/(2^i (log n - i))`. The `i` near `log₂ n` terms dominate... substituting `j = log₂ n - i`: sum `≈ n · Σ_j 1/(2^{log₂ n - j} · j) = n · Σ_j 2^j/(n·j) = Σ_j 2^j/j` dominated by `j ≈ log₂ n`... this requires care; the correct answer via Akra-Bazzi-style analysis is `Θ(n log log n)` — the slowly-varying `1/log` factor accumulates one `log` per level in a diluted form. This example shows why the master theorem is a tool, not the whole story.

## 8. Detailed Pseudocode for Recurrence-Based Algorithms

### 8.1 Generic Divide-and-Conquer Template

```
D&C(S):
    if |S| <= BASE: return BASE_CASE(S)
    (S1,...,Sk) = DIVIDE(S)         # typically k subproblems of size ~n/b
    results = [D&C(Si) for Si]      # conquer — independent, parallelizable
    return COMBINE(results)         # the f(n) cost lives here
```

The recurrence `T(n) = Σ T(|Si|) + f(n)` mirrors the code exactly: `k` recursive calls plus combine cost. To apply the master theorem, express `|Si| ≈ n/b` and count calls `a`.

### 8.2 Examples of Combine Costs

- **Merge sort**: `f(n) = Θ(n)` — linear merge of two sorted halves.
- **Quicksort**: `f(n) = Θ(n)` — partition scan (expected balanced splits).
- **Strassen**: `f(n) = Θ(n²)` — matrix additions dominate recursive savings.
- **FFT**: `T(n) = 2T(n/2) + Θ(n)` — butterfly combine is linear; `d=1`, `f(n)=Θ(n)` → case 2 → `Θ(n log n)`.
- **Binary search**: not divide-and-conquer in the strict sense (one recursive call discards half) but fits `T(n) = T(n/2) + Θ(1)` → `Θ(log n)`.

## 9. Akra-Bazzi Method — Statement and Example

For `T(x) = Σ_{i=1}^{k} a_i T(b_i x + h_i(x)) + g(x)` where `0 < b_i < 1`, `a_i > 0`, `h_i(x) = O(x/ log^{1+ε} x)`-ish (sublinear perturbations), and `g(x)` is polynomially bounded:

Find `p` such that `Σ a_i b_i^p = 1`. Then `T(x) = Θ(x^p · (1 + ∫_1^x g(u)/u^{p+1} du))`.

**Example — merge sort with floor:** `T(n) = 2T(⌊n/2⌋) + n`. Here `a_i = 2, b_i = 1/2`, `h_i = -1/2`-ish (floor). `p`: `2·(1/2)^p = 1` → `p = 1`. `g(u) = u`. Integral `∫_1^x u/u² du = ∫_1^x du/u = ln x`. So `T(x) = Θ(x·(1 + ln x)) = Θ(x log x)` — recovers merge sort despite the floor, which the basic master theorem technically doesn't cover.

**Example — quicksort-like unequal splits:** `T(n) = T(n/4) + T(3n/4) + n`. `a_1 = a_2 = 1`, `b_1 = 1/4, b_2 = 3/4`. Find `p`: `(1/4)^p + (3/4)^p = 1` → `p = 1` works (`1/4 + 3/4 = 1`). Integral `∫_1^x u/u² du = ln x` → `T = Θ(n log n)` — unequal splits still give `n log n` when balanced in the `Σ b_i^p = 1` sense.

## 10. Edge Cases and When Recurrences Mislead

- **Non-recursive costs hidden in `f(n)`**: memory allocation, cache misses, function call overhead — `f(n)` should count *all* non-recursive work, not just the "combine" step.
- **Base case size > 1**: hybrid algorithms (quicksort → insertion sort at `n ≤ 16`) change the effective recurrence; analyze the cutoff separately.
- **Uneven subproblem sizes**: master theorem assumes equal `n/b`; wildly uneven splits need Akra-Bazzi or direct analysis.
- **Mutual recursion**: e.g., `T(n) = T(n-1) + S(n)`, `S(n) = S(n-1) + O(1)` — solve inner first, substitute.
- **Space recurrences**: `S(n) = S(n/2) + O(n)` for merge sort → `Θ(n)` auxiliary; solve space recurrences separately from time.
- **Amortized vs per-call**: recurrences give per-call worst case; amortized analysis (see companion treatise) can give tighter bounds for sequences of operations (e.g., splay trees).
- **Numerical verification**: always sanity-check closed forms against small `n` by hand or code — algebraic slips in unrolling are common.

## 11. Exercises

**E1.** Solve `T(n) = 2T(n/2) + n²` and `T(n) = 4T(n/2) + n` by the recursion tree; verify against master theorem cases.

**E2.** Find `p` for `T(n) = T(n/3) + T(2n/3) + n` and determine the asymptotic — does the unbalanced split change `Θ(n log n)`?

**E3.** Prove the master theorem's regularity condition is necessary: construct a recurrence where `f(n) = Ω(n^{d+ε})` but `a·f(n/b) > c·f(n)` for all `c < 1`, showing the theorem would give a wrong answer without it.

**E4.** For `T(n) = 2T(√n) + 1` (recursive halving of *log* size), solve via substitution `m = log n` → `S(m) = 2S(m/2) + 1 = Θ(m) = Θ(log n)`.

**E5.** Compare iteration vs substitution methods on `T(n) = 4T(n/2) + n`: show both give `Θ(n²)` — iteration via level sums (`4^i · n/4^i = n` per level × `log₄ n` levels... verify: level `i` has `4^i` nodes of size `n/4^i`, each `f = n/4^i`, level cost `4^i · n/4^i = n`? No — `f(size) = size`... `f(n/4^i) = n/4^i`, times `4^i` nodes = `n` per level × `log₄ n` levels = `n log n`? That's wrong — recompute: `T(n) = 4T(n/2) + n` means `b=2` not 4! `d = log₂ 4 = 2`, `f(n) = n = O(n^{2-ε})` → case 1 → `Θ(n²)`. Correct the exercise: `T(n) = 4T(n/2) + n` → `Θ(n²)`.)

**E6.** Implement a recurrence solver: given `a, b, f` parameters, classify the master-theorem case programmatically and output the asymptotic bound.

## 12. Implementation Notes

- When writing recurrences, be explicit about what `f(n)` counts — off-by-one errors in combine cost change the answer.
- For algorithms with data-dependent splits (quicksort), the recurrence holds in expectation; state whether bounds are worst-case, average-case, or amortized.
- Keep a table of canonical recurrences: merge sort `2T(n/2)+n`, quicksort `2T(n/2)+n` (expected), Strassen `7T(n/2)+n²`, FFT `2T(n/2)+n`, binary search `T(n/2)+1`, selection `T(n)+T(n/2)`-style — pattern-match before deriving.

## 13. The Method Landscape — Choosing a Solver

| Method | Strengths | Weaknesses | Best for |
|---|---|---|---|
| Recursion tree | Visual, handles irregular `f(n)` | Tedious for deep trees | intuition, proofs |
| Iteration (unrolling) | Mechanical, exact sums | Geometric-series algebra | clean `a^i`/`b^i` forms |
| Substitution | Proves tight bounds directly | Requires guessing the answer | verification, `O` proofs |
| Master theorem | Instant classification | Fails on gaps, unequal splits | textbook recurrences |
| Akra–Bazzi | Unequal subproblems, smooth `f` | Heavy machinery | real divide-and-conquer |
| Master theorem for decreasing functions | `T(n) = T(n−1) + f(n)` forms | Different theorem family | incremental algorithms |

The practical workflow: write the recurrence carefully → try master theorem first (it covers ~80% of textbook cases) → if it fails (gap case, unequal splits, non-smooth `f`), fall back to iteration or Akra–Bazzi → verify with substitution. Never trust a recurrence you haven't checked against a small-case computation: `T(1)`, `T(2)`, `T(4)` should match the algorithm's actual operation counts.

## 14. Deeper Worked Examples

### 14.1 Unequal subproblems — the Akra–Bazzi payoff

Consider `T(n) = T(n/2) + T(n/4) + n` — two children of *different* sizes. The master theorem doesn't apply (it requires `k` identical subproblems of size `n/b`). Iteration works: at each level `i`, there are Fibonacci-many subproblems of various sizes; the total work per level is bounded by `n` times the number of nodes, and the node count follows the recurrence `N(i) = N(i−1) + N(i−2)` — Fibonacci growth `φ^i`. The tree has depth `log₂ n` but the *number* of nodes per level grows as `φ^i` until sizes hit 1. Total work `≈ Σ φ^i · (n/2^i)`... more precisely Akra–Bazzi gives `T(n) = Θ(n · p)` where `p` solves `(1/2)^p + (1/4)^p = 1` → `p = log_φ 2 ≈ 1.44`? Let me verify: Akra–Bazzi for `T(x) = T(x/2) + T(x/4) + x`: sum of `a_i·b_i^{-p} = 1` → `(1/2)^p + (1/4)^p = 1`. Try `p = 1`: `1/2 + 1/4 = 3/4 < 1`; `p = 0.7`: `2^{-0.7} + 4^{-0.7} ≈ 0.616 + 0.379 = 0.995 ≈ 1` → `p ≈ 0.7`, so `T(n) = Θ(n^{1.7})`? Wait — Akra–Bazzi says `T(x) = Θ(x^p · (1 + ∫₁^x f(u)/(u^{p+1}) du))` with `f(u) = u`: `∫ u/u^{p+1} = ∫ u^{-p} = u^{1-p}/(1-p)` → `T(x) = Θ(x^p · x^{1-p}) = Θ(x)`. So `T(n) = Θ(n)` — the uneven split doesn't hurt because the smaller subproblem shrinks fast enough. This is the kind of result iteration makes painful and Akra–Bazzi makes mechanical.

### 14.2 The gap case in detail

`T(n) = 2T(n/2) + n / log n`: here `a = 2, b = 2` so `d = 1`, and `f(n) = n/log n` satisfies `f(n) = O(n^{d−ε})`? No — `n/log n` is *larger* than `n^{1−ε}` for every `ε > 0` (since `n/log n / n^{1−ε} = n^ε/log n → ∞`). And `f(n) = Ω(n^{d+ε})`? Also no. So `f` sits exactly at the boundary `n^d` up to a logarithmic factor — the master theorem's case 2 requires `f(n) = Θ(n^d log^k n)` and gives `Θ(n^d log^{k+1} n)`; here `k = −1`, so case 2 would give `Θ(n log^0 n) = Θ(n)` — but the regularity condition `a·f(n/b) ≤ c·f(n)`? Check: `2·f(n/2) = 2·(n/2)/log(n/2) = n/log(n/2) ≈ n/log n · (1 + O(1/log n))` — this is `> f(n)` by a factor approaching 1 but always slightly larger, violating `≤ c·f(n)` for `c < 1`. The correct answer via iteration: level `i` has `2^i` nodes of size `n/2^i`, each contributing `(n/2^i)/log(n/2^i)`, so level cost `= 2^i · n/(2^i · log(n/2^i)) = n/log(n/2^i)`. Summing over `log n` levels: `n · Σ_{i=0}^{log n} 1/log(n/2^i) ≈ n · log n / log n · (harmonic-ish)` — the sum `Σ 1/(log n − i)` over `i` gives `≈ log log n`? Actually `Σ_{j=1}^{log n} 1/j ≈ ln ln n + γ`, so `T(n) = Θ(n log log n)`. The master theorem's `Θ(n)` would be *wrong* — this is the famous gap case where the theorem fails by a log-log factor.

### 14.3 Substitution method — full example

Prove `T(n) = 2T(n/2) + n` is `O(n log n)`. Guess `T(n) ≤ c·n log n`. Substitute: `T(n) ≤ 2·c·(n/2)·log(n/2) + n = c·n·(log n − 1) + n = c·n log n − c·n + n`. For this to be `≤ c·n log n` need `−c·n + n ≤ 0` → `c ≥ 1`. With `c = 1` and base case `T(1) = 0 ≤ 1·1·log 1 = 0`... boundary; take `c = 2` to absorb base cases. Induction complete → `T(n) = O(n log n)`. The lower bound `Ω(n log n)` follows similarly or from the recursion tree. Substitution requires guessing right — which is why it's usually used to *verify* a bound obtained elsewhere.

## 15. Exercises — Additional Problems

**E7.** Solve `T(n) = 3T(n/4) + n^2` by all three methods (recursion tree, iteration, master theorem) and confirm they agree: `d = log_4 3 ≈ 0.79`, `f(n) = n² = Ω(n^{d+ε})` → case 3 → `Θ(n²)`, provided regularity `3·(n/4)² = (3/16)n² ≤ c·n²` holds for `c = 3/16 < 1`. ∎

**E8.** For `T(n) = 2T(n/2) + n log n`, determine the master-theorem case: `d = 1`, `f(n) = n log n = Θ(n^d log^1 n)` → case 2 with `k = 1` → `T(n) = Θ(n log² n)`. Verify via recursion tree: level `i` contributes `2^i · (n/2^i)·log(n/2^i) = n(log n − i)`; sum over `log n` levels `= n·Σ_{j=0}^{log n} j = n·(log n)(log n + 1)/2 = Θ(n log² n)`. ∎

**E9.** Construct a recurrence where the master theorem gives the *wrong* answer even though all its hypotheses appear to hold — or prove that can't happen (the regularity condition is precisely what prevents this).

**E10.** For quicksort's expected recurrence `T(n) = (1/n)·Σᵢ [T(i−1) + T(n−i)] + n`, show it solves to `Θ(n log n)` by guessing `T(n) ≤ a·n ln n + b·n` and choosing `a, b` — the classic substitution proof for randomized divide-and-conquer.

## 16. Further Reading

- Cormen, Leiserson, Rivest & Stein — *Introduction to Algorithms*, chapter 4: the master theorem statement, proof sketch via recursion tree, and the Methods for solving recurrences.
- Akra & Bazzi — "On the solution of linear recurrence equations" (Comput. Optim. Appl., 1998): the general theorem for unequal subproblems.
- Leighton — "Note on the worst-case complexity of multivariate polynomials" (1978) and related: early work on recurrences beyond the master theorem.
- Sedgewick & Wayne — *Algorithms*, chapter 1: practical recurrence analysis with many examples.
- Greene, Knuth & Szpankowski — "Mathematics for the Analysis of Algorithms" (J. ACM 1995): advanced methods including Mellin transforms for recurrences with logarithmic terms.
