---
id: alg.randomized_approximation
title: Randomized Algorithms and Approximation Algorithms
domain: computer_science
subdomain: algorithms
abstract: Two strategies for coping with computational hardness — randomized algorithms (Las Vegas and Monte Carlo classes, hashing, randomized pivot selection, MinCut) and approximation algorithms (greedy set cover, metric TSP, primal-dual methods) with provable performance guarantees.
keywords: [randomized-algorithms, las-vegas, monte-carlo, hashing, mincut, approximation-algorithms, ptas, set-cover, randomized-rounding]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Motwani & Raghavan, Randomized Algorithms; Vazirani, Approximation Algorithms]
evidence_class: mathematically_proven
related: [alg.backtracking_bnb, alg.online_streaming, alg.parallel_distributed]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/04_randomized_and_approximation.md
document_type: document
last_reviewed: 2026-11-25
---

# Randomized Algorithms and Approximation Algorithms

When worst-case guarantees are too expensive — or impossible without exponential time — two powerful strategies remain: **randomization** (accept probabilistic guarantees) and **approximation** (accept provably near-optimal answers). Both transform intractable problems into tractable ones, at the cost of certainty.


## Part I: Randomized Algorithms

### 1. Taxonomy

- **Las Vegas algorithms**: always correct; running time is a random variable. Example: randomized quicksort — output is always sorted; expected time O(n log n), worst case O(n²) with exponentially small probability.
- **Monte Carlo algorithms**: running time is bounded; correctness is probabilistic. Example: Miller–Rabin primality test — always runs in polynomial time; may err with probability ≤ 4^(-k) after k rounds.

The distinction matters: Las Vegas trades time uncertainty for certainty of output; Monte Carlo trades correctness uncertainty for time certainty. Many algorithms can be converted between classes (e.g., repeat a Monte Carlo algorithm until it succeeds → Las Vegas; bound a Las Vegas algorithm' iterations → Monte Carlo with failure probability).

### 2. Randomized Primitives

- **Hashing**: universal hash families (e.g., h(x) = ((ax+b) mod p) mod m) give expected O(1) dictionary operations and form the basis of Bloom filters, count-min sketches, and consistent hashing.
- **Random sampling**: selecting a random pivot in quicksort yields expected O(n log n); random sampling estimates quantiles, frequencies, and graph properties.
- **Random walks**: basis of Markov Chain Monte Carlo (MCMC), PageRank, and spectral graph algorithms.

### 3. Canonical Randomized Algorithms

- **Karger's MinCut**: contract random edges until two supernodes remain; repeat O(n² log n) times. Each run succeeds with probability ≥ 2/(n(n−1)); amplification gives high-probability correctness. Elegant, simple, and the basis of random-graph connectivity results.
- **Randomized quicksort**: expected O(n log n) regardless of input order; the recursion depth is O(log n) with high probability.
- **Bloom filter** (treated in the data-structures corpus): k hash functions into m bits; false-positive rate ≈ (1−e^(−kn/m))^k; no false negatives.
- **Freivalds' algorithm**: verifies matrix multiplication AB=C in O(n²) randomized time vs. O(n^ω) deterministic; error probability ≤ 1/2 per run.
- **Skip lists**: randomized alternative to balanced trees; expected O(log n) search with simpler code.
- **Load balancing (power of two choices)**: placing each ball into the less-loaded of two random bins gives exponentially better balance than one-choice hashing.

### 4. Amplification and Derandomization

Monte Carlo error probabilities shrink exponentially with repetition (median-of-means, majority vote), so "high probability" (1−n^(−c)) is cheap to achieve. Some randomized algorithms have deterministic counterparts — e.g., deterministic linear-work selection (median-of-medians) derandomizes randomized pivot selection at higher constant cost — but in general derandomization is a deep research area (P vs BPP).

## Part II: Approximation Algorithms

### 1. The Approximation Framework

For NP-hard optimization problems, an **α-approximation algorithm** returns a solution within factor α of optimal in polynomial time. The holy grail is a **PTAS** (polynomial-time approximation scheme): for any ε>0, a (1+ε)-approximation running in time polynomial in n (and possibly exponential in 1/ε). An **FPTAS** is polynomial in both n and 1/ε — the strongest possible unless P=NP.

### 2. Techniques

- **Greedy**: set cover achieves H(n) ≈ ln n approximation — the best possible unless P=NP (Feige/Lund–Yannakakis hardness).
- **Rounding LP/IP relaxations**: solve the LP relaxation, round fractional variables. Vertex cover: 2-approximation via half-integral rounding; TSP metric: Christofides' algorithm gives 3/2-approximation (spanning tree + minimum-weight perfect matching on odd-degree vertices).
- **Primal-dual**: grow dual variables until constraints tighten; the resulting solution is within the integrality gap. Used for set cover, facility location, Steiner tree.
- **Local search**: start from any solution, repeatedly apply improving moves; PTASes for planar/Euclidean problems (k-means, TSP in fixed dimension) exploit local-search arguments.
- **Randomized rounding**: interpret LP values as probabilities; expected cost within the LP bound. O(log n / log log n)-approximation for set cover.

### 3. Canonical Results

| Problem | Best known poly approx | Hardness |
|---|---|---|
| Vertex cover | 2 (or 2−ε hardness under UGC) | NP-hard to beat 1.36 |
| Set cover | ln n | (1−o(1)) ln n unless P=NP |
| Metric TSP | 3/2 (Christofides); improved below 1.5 via s-t SP | APX-hard; no PTAS in general metrics |
| Knapsack | FPTAS exists | — |
| Max-3-SAT | ~0.878 (Goemans–Williamson SDP) | NP-hard to beat 7/8 |
| Clique | n^(1−ε) hard | essentially inapproximable |

### 4. When Approximation Fails

Some problems admit no constant-factor approximation unless P=NP — e.g., general TSP (not metric), max clique, chromatic number. For these, one resorts to heuristics without guarantees, exponential algorithms with pruning (branch and bound), or restricted problem classes (planar, bounded treewidth) where PTASes exist.

## 5. Synthesis

Randomization and approximation are the two great pressure valves of algorithm design. Randomized algorithms give expected or high-probability efficiency while preserving exactness; approximation algorithms trade optimality for polynomial time with quantified loss. Modern practice combines them — randomized rounding of LP relaxations, Monte Carlo tree search for game playing, approximation algorithms inside branch-and-bound — and much of current research (e.g., smoothed analysis of quicksort, SDP-based approximation) lives at their intersection.

## 6. Detailed Algorithms and Analysis

### 6.1 Randomized Quicksort — Expected `Θ(n log n)` Proof Sketch

Choose pivot uniformly at random. Let `C(n)` = expected comparisons. The pivot's rank `k` is uniform on `{1,...,n}`; partitioning costs `n-1` comparisons, then recurse on sizes `k-1` and `n-k`:

`C(n) = (n-1) + (1/n)·Σ_{k=1}^{n} [C(k-1) + C(n-k)]`

By symmetry the two sums are equal, giving `C(n) = (n-1) + (2/n)·Σ_{j=0}^{n-1} C(j)`. Multiplying by `n` and subtracting the `(n-1)` version yields the recurrence `n·C(n) = (n+1)·C(n-1) + 2(n-1)`, which solves to `C(n) = 2(n+1)·H_n - 4n ≈ 1.386·n log₂ n` — matching the treatise's earlier derivation and confirming expected `Θ(n log n)` with constant `2 ln 2`. The variance is small: `Pr[T(n) > c·n log n]` decays exponentially in `c`, so high-probability bounds hold — important because "expected" alone doesn't bound worst-case luck.

### 6.2 Karger's Min-Cut — Monte Carlo Analysis

Contract a uniformly random edge, repeat `n-2` times → 2 vertices remain; the cut between them is a candidate min-cut. Each edge of *the* min-cut survives contraction with probability `≥ 1/2 · 3/4 · ... · (n-3)/(n-1) = 2/[n(n-1)]`, so one trial succeeds with probability `2/(n(n-1))`. Running `O(n² log n)` independent trials gives success probability `≥ 1 - 1/n`. Naive implementation is `O(n² · m)` total; the optimized version resamples only the contracted graph, achieving `O(n²)` per trial. This is the canonical Monte Carlo algorithm: **always correct output when it outputs, but may need many trials** — verification is trivial (count cut edges), so Las Vegas-style repetition is safe.

### 6.3 Approximation Ratios — What the Guarantees Mean

An `α`-approximation for minimization returns cost `≤ α·OPT`; for maximization `≥ OPT/α`. The ratio is a *worst-case* bound over all inputs — a `2`-approximation may be exact on 99.9% of instances and only hit the bound on adversarial ones. Key families:

- **PTAS** (polynomial-time approximation scheme): `(1+ε)`-approx in time `poly(n, 1/ε)` for any fixed ε — e.g., knapsack, Euclidean TSP.
- **Constant-factor**: e.g., vertex cover `2` (maximal matching), set cover `ln n + 1` (greedy), metric TSP `1.5` (Christofides).
- **Logarithmic**: set cover `H(n) ≈ ln n` is essentially optimal unless `P = NP`.
- **APX-hard**: problems with no PTAS unless `P = NP` — e.g., metric TSP has a `123/122` inapproximability bound.

### 6.4 Randomized Rounding — LP to Integer

Solve the LP relaxation, then round each fractional variable independently with probability equal to its LP value. For covering problems (set cover, vertex cover) this gives `O(log n)` or `2`-approximation; for scheduling on unrelated machines it gives `O(log n)` makespan. The analysis uses `Pr[constraint violated] ≤ exp(-μ)` Chernoff bounds plus union bound — the technique generalizes to any covering/packing LP. Deterministic alternatives (pipage rounding, iterated rounding) achieve similar guarantees without randomness.

## 7. Complexity Reference

| Algorithm | Type | Guarantee | Expected time |
|---|---|---|---|
| Randomized quicksort | Las Vegas | Always correct | `Θ(n log n)` |
| Karger's min-cut | Monte Carlo | Correct w.h.p. after `O(n² log n)` trials | `O(n² m)` naive |
| Miller-Rabin | Monte Carlo | Correct w.h.p. per round | `O(k log³ n)` for k rounds |
| Freivalds verification | Monte Carlo | Detects error w.p. ≥2/3 | `O(n²)` vs `O(n^ω)` mult |
| Greedy set cover | Deterministic approx | `H(n) ≤ ln n + 1` | `O(m log m)` |
| Christofides TSP | Deterministic approx | `3/2` for metric | `O(n³)` |
| Randomized rounding | Approx + random | `O(log n)` covers | LP solve + rounding |

## 8. Worked Examples

### 8.1 Karger's Algorithm on a Small Graph

Graph: vertices `{1,2,3,4}`, edges `{12,13,14,23,24,34}` (K4 minus none — actually K4). Min-cut = 3 (any vertex isolation). One trial: contract random edge, say 1-2 → supernode A; remaining edges among `{A,3,4}` with multiplicities. Contract again, say A-3 → B; graph `{B,4}` with cut size = edges between = 3 (original 14,24,34 minus contractions... each contraction preserves cut edges). Result cut = 3 = optimal. Probability per trial of finding *a specific* min-cut ≈ `2/(4·3) = 1/6`; with ~6·ln(4)≈9 trials success w.h.p.

### 8.2 Randomized Rounding — Vertex Cover LP

Triangle graph: LP optimum `x_v = 1/2` each (each edge constraint `x_u + x_v ≥ 1` tight), LP value `3/2`. Round each vertex independently w.p. 1/2: `Pr[edge uncovered] = 1/4`; with `O(log n)` repetitions or alteration (add one endpoint of each uncovered edge) get expected `≤ 2·OPT` cover — matching the factor-2 bound. For `n` vertices the expected cover size is `n/2` vs OPT `⌈n/2⌉`... the alteration step adds ≤ expected uncovered edges.

### 8.3 Las Vegas Verification — Freivalds

To verify `C = A·B` for `n×n` matrices: pick random vectors `u ∈ {0,1}^n`, `v ∈ {0,1}^n`; check `A·(B·v) == C·v`. Each check is `O(n²)` vs `O(n^ω)` multiplication. If `C ≠ AB`, `Pr[false pass] ≤ 1/2` per trial (Schwartz-Zippel over GF(2)-ish); repeat `k` times → error `≤ 2^{-k}`. This is Las Vegas in spirit: verification is cheap, multiplication is expensive — though strictly Freivalds is Monte Carlo (may rarely accept wrong answer); the *algorithm* using it for verification is Monte Carlo too, but the pattern (cheap verify + expensive compute) motivates Las Vegas design.

## 9. Edge Cases and Failure Modes

- **Adversarial inputs vs randomization**: randomized algorithms' guarantees hold over the algorithm's coins, not the input — but if the input can adapt to observed random choices (adaptive adversary), guarantees can fail. Standard fix: fresh randomness per operation.
- **Approximation on tiny instances**: ratio bounds are worst-case; on `n=3` a `ln n` set-cover guarantee is meaningless — always compute exact for small inputs.
- **Random seed sensitivity**: reproducibility requires seeded RNG; unseeded runs make debugging impossible — always expose a seed parameter.
- **Numerical precision in randomized rounding**: LP solutions in floating point can give probabilities slightly outside `[0,1]` — clamp and re-normalize.
- **Monte Carlo with rare events**: estimating `Pr[event] ~ 10^{-9}` needs `~10^9` samples — use importance sampling instead.
- **Karger's parallel edges**: multigraphs need edge multiplicities tracked through contractions; self-loops created by contraction must be discarded.
- **Approximation lower bounds**: `ln n` for set cover is tight unless `NP ⊆ DTIME(n^{O(log log n)})` — don't expect better without new complexity breakthroughs.

## 10. Exercises

**E1.** Prove Karger's success probability `2/(n(n-1))` per trial by induction on contractions: show each of the `n-2` contractions preserves each min-cut edge with probability `(remaining_vertices-1)/remaining_vertices`.

**E2.** Implement randomized quicksort with random pivots; empirically verify `T(n)/(n log n)` concentrates around `1.386` for `n = 10^4..10^6` and estimate variance across 100 runs.

**E3.** For set cover, implement the greedy `ln n` algorithm and construct an instance achieving ratio `≈ ln n` (the standard `n`-element universe with sets of sizes `1, 2, 4, ..., 2^k` construction).

**E4.** Design a Monte Carlo algorithm for estimating the volume of a convex body via hit-or-miss sampling; analyze variance and propose a variance-reduction (stratified sampling) improvement.

**E5.** Show that randomized rounding of the vertex-cover LP gives expected cost `≤ 2·OPT` by computing `E[cost] = Σ_v x_v·(rounding prob contributions)` and the alteration step's expected additions.

**E6.** Compare deterministic vs randomized primality testing: Miller-Rabin's error `≤ 4^{-k}` per round vs trial division's certainty — when is the randomized test preferable in practice (key generation) vs unacceptable (proof generation)?

## 11. Implementation Notes

- Always parameterize the RNG seed for reproducibility in tests.
- For Monte Carlo algorithms, expose the confidence parameter (number of trials) and report empirical success rates.
- Approximation algorithms should still attempt local search post-processing — the guarantee is a floor, not a ceiling.
- When combining randomization + approximation (randomized rounding), document which parts are Las Vegas (always correct, variable time) vs Monte Carlo (fixed time, small error).

## 12. Lower Bounds and Impossibility Results

Randomization does not break information-theoretic lower bounds: comparison-based sorting remains `Ω(n log n)` even for randomized algorithms (Yao's principle — the expected cost of any randomized algorithm is at least the average-case cost of some deterministic algorithm against a distribution of inputs). Similarly, approximation lower bounds come from PCP theorem machinery: set cover's `ln n` hardness, Max-Cut's `16/17` (Håstad), vertex cover's `2 - ε` under UGC. These bounds mean approximation ratios are not just engineering conveniences — they are complexity-theoretic walls.

For streaming, the space lower bounds are even starker: `Ω(1/ε²)` bits for frequency moments `F₂` (Alon-Matias-Szegedy), `Ω(n)` space for exact distinct counting, `Ω(√n)` for some graph problems — matching upper bounds of AMS sketches and semi-streaming algorithms. Randomization *achieves* these bounds but cannot beat them.

## 13. Advanced Topics

**Smoothed analysis.** Explains why simplex and quicksort are fast in practice despite exponential/worst-case bounds: measure complexity on inputs perturbed by small random noise. Spielman–Teng showed simplex is polynomial smoothed; similar results exist for other pivot rules.

**Primal-dual schema.** A unified framework yielding 2-approximations for covering/packing LPs (vertex cover, set cover variants, facility location) — raise dual variables uniformly until a constraint tightens, then include the corresponding primal set. Often simpler than LP rounding and fully deterministic.

**SDP rounding.** Goemans–Williamson Max-Cut achieves `0.878` via random hyperplane rounding of vector solutions — the flagship example where semidefinite programming beats LP relaxations. Rounding a unit vector to `±1` by random hyperplane preserves `arccos`-weighted edge contributions in expectation.

**Online with randomization.** Randomized online algorithms (e.g., randomized marking for paging) achieve `O(log k)`-competitive vs deterministic `k` — exponential separation showing randomization's power in adversarial sequential settings.

**Property testing.** Sublinear-time algorithms decide whether inputs satisfy properties (linearity, clustering) by sampling `O(1/ε)` points — the extreme of approximation where even the input is only partially observed.

## 14. Choosing the Right Tool — Decision Framework

When facing a hard problem, ask in order:

1. **Is exact polynomial time possible?** Try greedy (with exchange proof) then DP (with optimal substructure). Most "hard-feeling" problems yield to these.
2. **Is it NP-hard?** Check approximation: does a constant-factor or PTAS exist? For covering problems try greedy + primal-dual; for geometric problems try LP rounding or PTAS.
3. **Does randomization help?** If the problem has symmetric structure (min-cut, sorting), randomized pivot/candidate selection typically restores expected efficiency. If verification is cheap, Las Vegas repetition is safe.
4. **Is the input adversarial or random?** Smoothed analysis suggests many "worst-case" algorithms perform well on perturbed real data — test empirically before assuming hardness.
5. **Can we relax the model?** Streaming/online constraints may admit sketching or competitive-ratio algorithms that are impossible exactly.

The meta-lesson: hardness is not binary. Problems sit on a spectrum from "easy exact" through "approximable" to "provably inapproximable," and the algorithm designer's job is locating the instance on that spectrum and exploiting whatever slack exists — randomness, approximation, or model relaxation.

## 15. Worked Example — Simulated Annealing for TSP

Simulated annealing is a randomized metaheuristic (not an approximation algorithm with a proven ratio, but practically powerful). State = a tour; neighbor = 2-opt swap (reverse a segment). Energy = tour length. Acceptance: always accept improvements; accept worsening moves with probability `exp(-Δ/T)` where `T` is temperature, cooled geometrically `T ← αT`.

On a 100-city random Euclidean instance: greedy nearest-neighbor gives ~`1.25·OPT`; annealing with `10^6` steps typically reaches ~`1.02–1.05·OPT` — better than Christofides' worst-case `1.5` guarantee in practice, though without the guarantee. The temperature schedule matters: too fast → stuck in local optimum; too slow → wasted evaluations. This illustrates the randomized-algorithm theme: randomness escapes local optima that deterministic local search cannot, at the cost of losing provable guarantees.

## 16. Randomness in Practice — Engineering Caveats

Theoretical analyses assume ideal randomness; implementations must confront three realities:

- **PRNG quality**: analyses assume independent uniform bits. A weak PRNG (e.g., `rand()` with short period, or LCG low bits) can correlate pivot choices and destroy expected bounds. Use a cryptographically-strong or at least well-tested PRNG (xoshiro, PCG, MT19937-64) and never use the low bits of an LCG for pivot selection.
- **Adversarial input vs. random input**: randomized quicksort's `O(n log n)` expected bound holds for *any fixed input* because pivots are random — but an adversary who can observe pivot choices (e.g., timing side channels) can craft inputs. Smoothed analysis (Spielman–Teng) shows many "bad" instances become average under small random perturbations, which is why randomized algorithms dominate practice despite worst-case gaps.
- **Reproducibility**: seed every randomized run and log the seed. Monte Carlo algorithms need determinism for debugging and benchmarking; Las Vegas algorithms benefit from restart-with-new-seed strategies on pathological inputs.

## 17. Approximation — A Deeper Look at the Framework

The approximation framework formalizes "how close to optimal" as a ratio `ρ ≥ 1`: an algorithm is a `ρ`-approximation if `cost(ALG) ≤ ρ · OPT` for all instances. Three refinements matter:

- **Absolute vs. asymptotic ratio**: some problems admit `ρ`-approximation only for large `n` (asymptotic PTAS), others for all `n`.
- **APX vs. PTAS**: APX = constant-factor approximable; PTAS = `(1+ε)`-approximable for any `ε > 0` in time polynomial in `n` (but possibly exponential in `1/ε`). Problems like Euclidean TSP and Knapsack admit PTAS; general TSP is APX-hard (no PTAS unless P=NP) and in fact `ρ < 123/122`-hard to approximate.
- **Inapproximability**: PCP-theorem-based results give explicit thresholds — e.g., Max-3SAT cannot be approximated better than `≈ 7/8` (Håstad), Set Cover better than `(1−o(1)) ln n` (Dinur–Steurer). These bounds tell the designer when to stop searching for better ratios.

The primal-dual method deserves special mention: for covering/packing LPs (vertex cover, set cover, facility location), the dual-fitting analysis yields approximation ratios matching the integrality gap — often the *optimal possible* ratio for the problem. The technique: grow dual variables uniformly until a constraint tightens, round the primal solution, and charge the cost to the dual objective via a carefully designed fitting argument.

## 18. Exercises

**E1.** Prove that randomized quicksort has `O(n log n)` *expected* comparisons even when the pivot is chosen uniformly at random but the input is adversarial — the expectation is over pivot choices only.

**E2.** Show that Karger's algorithm repeated `O(n² log n)` times yields a minimum cut with probability `≥ 1/2`; then show `O(log n)` repetitions of a *different* contraction scheme (or `O(n² log³ n)` total work) suffices for high probability. Derive the exact repetition count for failure probability `δ`.

**E3.** For the greedy set-cover `H(d)`-approximation, construct a set system where the ratio approaches `H(d)` — show the integrality gap of the natural LP matches `H(d)`, proving the analysis tight.

**E4.** Implement a Monte Carlo primality test (Miller–Rabin): state the error bound per round and the number of rounds needed for error `< 2^{-80}`. Contrast with a Las Vegas variant that always answers correctly.

**E5.** A `ρ`-approximation for metric TSP has `ρ = 3/2` (Christofides). Explain why Christofides' algorithm requires the *metric* assumption (triangle inequality) — give a non-metric instance where the shortcutting step fails.

**E6.** Derandomize a simple randomized algorithm of your choice using the method of conditional expectations — identify the pessimistic estimators and show the deterministic version preserves the guarantee.

## 19. Further Reading

- Motwani & Raghavan — *Randomized Algorithms*: the standard graduate text; excellent on hashing, Chernoff bounds, and derandomization.
- Vazirani — *Approximation Algorithms*: the canonical text on greedy, primal-dual, LP-rounding, and PTAS techniques.
- Mitzenmacher & Upfal — *Probability and Computing*: rigorous probabilistic foundations (Chernoff, martingales, second moment).
- Williamson & Shmoys — *The Design of Approximation Algorithms*: LP-rounding and primal-dual in depth.
- Arora & Barak — *Computational Complexity: A Modern Approach*: chapters on randomized computation and PCP-based inapproximability.
