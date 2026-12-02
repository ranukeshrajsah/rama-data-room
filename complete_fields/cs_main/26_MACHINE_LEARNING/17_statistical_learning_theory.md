---
id: statistical-learning-theory
title: "Statistical Learning Theory: PAC Learning, VC Dimension, and Generalization Bounds"
domain: machine_learning
subdomain: theory
abstract: "A rigorous treatise on statistical learning theory: PAC learning framework, VC dimension, Rademacher complexity, uniform convergence, and sample complexity bounds."
keywords: ["statistical learning theory", "PAC learning", "VC dimension", "Rademacher complexity", "generalization bounds", "sample complexity"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Vapnik, V. N. (1995). The Nature of Statistical Learning Theory. Springer."
  - "Valiant, L. G. (1984). A theory of the learnable. Communications of the ACM, 27(11), 1134–1142."
  - "Shalev-Shwartz, S. & Ben-David, S. (2014). Understanding Machine Learning: From Theory to Algorithms. Cambridge University Press."
evidence_class: mathematically_proven
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/17_statistical_learning_theory.md
document_type: document
last_reviewed: 2026-11-25
---

# Statistical Learning Theory

## The learning problem formalized

We observe training data `S = {(x_i, y_i)}_{i=1}^n` drawn i.i.d. from unknown distribution `D` over `X × Y`. We choose hypothesis `h` from hypothesis class `H` to minimize **true risk**:

```
R(h) = E_{(x,y)~D}[L(h(x), y)]
```

But we only observe **empirical risk** on training data:

```
R̂_S(h) = (1/n) Σ_i L(h(x_i), y_i)
```

**Generalization gap**: `R(h) - R̂_S(h)`. Learning theory bounds this gap.

## PAC learning

**Probably Approximately Correct (PAC)** learning (Valiant, 1984): learn hypothesis with error ≤ ε with probability ≥ 1-δ using polynomial number of samples.

### Definition

Concept class `C` is **PAC-learnable** if there exists algorithm that, for any `ε, δ > 0`, outputs hypothesis `h` with:

```
P(R(h) ≤ ε) ≥ 1 - δ
```

using `poly(1/ε, 1/δ, size(c))` samples and time.

### Sample complexity

For finite hypothesis class `H` with `|H| = k`:

```
n ≥ (1/ε)[log|H| + log(1/δ)]
```

For infinite classes, need complexity measures (VC dimension, Rademacher complexity).

## VC dimension

**Vapnik-Chervonenkis dimension** (Vapnik & Chervonenkis, 1971): largest number of points that can be shattered (all labelings realized) by hypothesis class.

### Examples

- **Points on line** (threshold functions): VC dim = 2.
- **Intervals**: VC dim = 2.
- **Halfspaces in ℝ^d**: VC dim = d+1.
- **Polynomial threshold functions degree d in ℝ^n**: VC dim = C(n+d, d).

### Generalization bound

For binary classification with 0-1 loss, with probability ≥ 1-δ:

```
R(h) ≤ R̂_S(h) + O(√(d/n) + √(log(1/δ)/n))
```

where `d` = VC dimension, `n` = sample size.

**Key insight**: generalization depends on VC dimension (model complexity) and sample size, not input dimension directly.

### VC dimension of neural networks

For feedforward networks with `W` weights, VC dimension is `O(W log W)` (Bartlett et al., 2019) — can be large but bounded.

## Rademacher complexity

**Rademacher complexity** measures model class complexity for general loss functions:

```
R_n(F) = E_{S,σ} [ sup_{f∈F} (1/n) Σ_{i=1}^n σ_i f(x_i) ]
```

where `σ_i` are random signs (±1 with equal probability).

**Interpretation**: measures ability of function class to fit random noise.

### Generalization bound

With probability ≥ 1-δ:

```
R(f) ≤ R̂_S(f) + 2R_n(F) + 3√(log(2/δ)/(2n))
```

for bounded loss functions.

### Rademacher complexity of common classes

- **Linear functions** in ℝ^d with bounded norm: `R_n(F) ≤ B/√n`.
- **Neural networks**: depends on norm constraints, depth, width.
- **Lipschitz functions**: `R_n(F) ≤ L/√n`.

## Uniform convergence

**Uniform convergence**: all hypotheses in class have similar generalization gap.

For finite hypothesis class `H`:

```
P( ∃h∈H: |R(h) - R̂_S(h)| > ε ) ≤ 2|H| exp(-2nε²)
```

For infinite classes, replace `|H|` with covering number or VC dimension.

## Other complexity measures

### Fat-shattering dimension

For real-valued functions, generalizes VC dimension. Measures ability to fit at scale γ.

### Covering numbers

Number of balls needed to cover function class. Related to metric entropy.

### Gaussian complexity

Similar to Rademacher but with Gaussian noise instead of ±1.

## Sample complexity results

### Finite hypothesis class

`n = O((log|H| + log(1/δ))/ε²)` for ε-approximation.

### VC dimension d

`n = O((d + log(1/δ))/ε²)` for ε-approximation.

### Rademacher complexity R_n

`n = O(R_n²/ε² + log(1/δ)/ε²)`.

## Applications to modern ML

### Deep learning

VC dimension bounds suggest deep networks should overfit, yet they generalize. Explanations:
- **Implicit regularization**: SGD prefers simple solutions.
- **Overparameterization**: more parameters can improve optimization.
- **Double descent**: beyond interpolation threshold, test error decreases.
- **Norm-based bounds**: weight decay, early stopping control effective complexity.

### Transfer learning

Pretraining on large dataset, fine-tuning on small. Theory: pretraining learns useful representations, reducing effective complexity for downstream task.

### Few-shot learning

Learn from very few examples. Theory: meta-learning algorithms have sample complexity bounds depending on task distribution.

## Limitations of classical theory

- **Assumes i.i.d. data**: doesn't handle distribution shift, temporal dependence.
- **Worst-case bounds**: often loose compared to practice.
- **Ignores optimization**: assumes ERM, doesn't account for SGD dynamics.
- **Binary classification focus**: extensions to multiclass, regression, structured prediction exist but less developed.

## Modern developments

- **Neural tangent kernel (NTK)**: infinite-width networks behave as kernel machines.
- **Mean-field theory**: infinite-width networks as interacting particle systems.
- **Algorithmic stability**: generalization bounds based on sensitivity to training data.
- **PAC-Bayes**: Bayesian generalization bounds, often tighter than VC.

## Practical implications

1. **More data helps**: generalization improves with sample size.
2. **Regularization matters**: controls effective complexity.
3. **Model selection matters**: choose appropriate complexity for data size.
4. **Cross-validation**: empirical estimate of generalization.
5. **Ensemble methods**: reduce variance, improve generalization.

## References within the treatise

Vapnik (1995); Valiant (1984); Shalev-Shwartz & Ben-David (2014); Bartlett et al. (2019); Mohri et al. (2018) *Foundations of Machine Learning*.

---

# Appendix: Formal Developments, Proofs, and Worked Material

## A1. The statistical learning problem, stated precisely

Let `(X, A)` be a measurable input space and `Y` a measurable output space. A **data-generating distribution** `D` is a probability measure on `X × Y`. A **loss function** is a measurable map

```
L : Y × Y → [0, B]
```

where `B` is a finite bound (e.g., `B = 1` for 0-1 loss, `B = 4` for squared loss clipped to `[0,4]`). A **hypothesis class** `H` is a set of measurable functions `h : X → Y`, typically `H ⊆ {f : X → R}` composed with a fixed decision rule `sign` or `argmax`.

The **true risk** (expected loss, generalization error) of `h` is

```
R(h) = E_{(x,y) ~ D} [ L(h(x), y) ]
```

Given an i.i.d. sample `S = {(x_1, y_1), ..., (x_n, y_n)}` drawn from `D`, the **empirical risk** is

```
R̂_S(h) = (1/n) Σ_{i=1}^n L(h(x_i), y_i)
```

The **empirical risk minimizer (ERM)** is any hypothesis

```
h_S ∈ argmin_{h ∈ H} R̂_S(h)
```

The central question of statistical learning theory is: **under what conditions on `H`, `L`, `D`, and `n` does `R(h_S) ≈ min_{h ∈ H} R(h)` with high probability?** The decomposition used throughout is

```
R(h_S) - min_{h ∈ H} R(h)
  = [R(h_S) - R̂_S(h_S)]        (estimation error)
  + [R̂_S(h_S) - min_h R̂_S(h)]  (optimization error, = 0 for exact ERM)
  + [min_h R̂_S(h) - min_h R(h)] (approximation error, ≤ 0)
```

ERM eliminates the optimization error; the other two terms are what theory controls.

## A2. Hoeffding's inequality — the engine of all sample complexity bounds

**Theorem (Hoeffding).** Let `Z_1, ..., Z_n` be independent random variables with `a_i ≤ Z_i ≤ b_i` almost surely. Then for all `t > 0`,

```
P( |(1/n) Σ_i (Z_i - E[Z_i])| ≥ t ) ≤ 2 exp( -2 n t² / Σ_i (b_i - a_i)² )
```

For bounded losses `L ∈ [0, B]`, this gives `P(|R̂_S(h) - R(h)| ≥ ε) ≤ 2 exp(-2nε²/B²)` for a **fixed** `h`.

**Proof sketch (bounded case).** The key lemma is that if `Z ∈ [a, b]` then `E[e^{λ(Z - EZ)}] ≤ exp(λ²(b-a)²/8)` — proved by convexity: `e^{λz}` is convex in `z`, so its expectation is bounded by the chord joining `(a, e^{λa})` and `(b, e^{λb})`; optimizing the resulting bound over `λ` yields the result. Applying this to `S = Σ_i (Z_i - EZ_i)` gives `E[e^{λS}] ≤ exp(n λ² B²/8)`, and Markov's inequality applied to `e^{λS}` and `e^{-λS}` yields the two-sided tail bound. ∎

**Worked example.** With 0-1 loss (`B = 1`) and a fixed hypothesis, to guarantee `|R̂_S(h) - R(h)| ≤ 0.05` with probability `0.99`, we need

```
2 exp(-2n · 0.05²) ≤ 0.01
→ n ≥ ln(200) / (2 · 0.0025) ≈ 5.30 / 0.005 ≈ 1,061 samples.
```

That is the cost of certifying **one** fixed hypothesis. The union bound over an effective hypothesis class inflates this by roughly `log` of the class size — or, for infinite classes, by its VC dimension.

## A3. Uniform convergence for finite classes: full derivation

**Theorem.** Let `H` be finite with `|H| = k`, and let `L ∈ [0,1]`. Then with probability at least `1 - δ`,

```
sup_{h ∈ H} |R(h) - R̂_S(h)| ≤ sqrt( (ln(2k/δ)) / (2n) )
```

**Proof.** Fix `h ∈ H`. By Hoeffding with `B = 1`,

```
P(|R̂_S(h) - R(h)| > ε) ≤ 2 exp(-2nε²).
```

Union bound over all `k` hypotheses:

```
P( ∃h: |R̂_S(h) - R(h)| > ε ) ≤ 2k exp(-2nε²).
```

Set the right side equal to `δ` and solve: `ε = sqrt(ln(2k/δ) / (2n))`. ∎

This is a **uniform** guarantee: the same `ε` works simultaneously for every `h`, which is exactly what ERM needs (the argmin is data-dependent, so a per-hypothesis bound does not suffice).

## A4. Growth function and Sauer's lemma

For a class `H` of binary classifiers and a set `C = {x_1, ..., x_m} ⊆ X`, the **growth function** is

```
Π_H(m) = max_{|C| = m} | { (h(x_1), ..., h(x_m)) : h ∈ H } |
```

— the maximum number of distinct labelings `H` can induce on `m` points. Clearly `Π_H(m) ≤ min(2^m, |H|)` and `Π_H(m) = 2^m` for all `m ≤ d` iff `d = VCdim(H)`.

**Sauer–Shelah lemma.** If `VCdim(H) = d`, then for all `m`,

```
Π_H(m) ≤ Σ_{i=0}^{d} C(m, i) ≤ (em/d)^d   (for m ≥ d)
```

**Proof idea.** Induction on `m`. Partition `H` by the value of `h(x_m)`: `H_0` and `H_1` are the restrictions to the first `m-1` points of hypotheses with `h(x_m) = 0` or `1`. Each `H_b` has VC dimension at most `d`, and the sets of labelings realized by `H_0` and `H_1` overlap only where the two classes agree; one shows `Π_H(m) ≤ Π_{H_0}(m-1) + Π_{H_1}(m-1)`, which by induction gives the bound. The combinatorial identity `Σ_{i=0}^d C(m,i) ≤ (em/d)^d` follows from `(d/m)^d Σ C(m,i) ≤ Σ C(m,i)(d/m)^i ≤ (1 + d/m)^m ≤ e^d`. ∎

## A5. VC generalization bound: derivation

**Theorem (VC bound, realizable case).** If `H` has VC dimension `d`, `L` is 0-1 loss, and `n ≥ d`, then with probability at least `1 - δ`,

```
R(h_S) ≤ R̂_S(h_S) + O( sqrt( (d log(n/d) + log(1/δ)) / n ) )
```

and a distribution-free version gives `R(h_S) ≤ R̂_S(h_S) + O(sqrt((d + log(1/δ))/n))`.

**Derivation sketch.** First, symmetrization replaces `R(h) - R̂_S(h)` by the **Rademacher complexity** of the loss class:

```
P( sup_h (R(h) - R̂_S(h)) > ε ) ≤ 2 P( sup_h (1/n) Σ_i σ_i (y_i - h(x_i)) > ε/2 )
```

for i.i.d. Rademacher signs `σ_i`. Second, condition on `S`: the quantity `(1/n) Σ_i σ_i (y_i - h(x_i))` only depends on the at most `Π_H(2n)` distinct labelings of the `2n` points `(x_1,...,x_n, x'_1,...,x'_n)` (the ghost sample used in symmetrization). Applying the finite-class union bound with `k = Π_H(2n) ≤ (2en/d)^d` gives

```
E[ Rademacher ] ≤ sqrt( 2 ln Π_H(2n) / n ) ≤ sqrt( 2d ln(2en/d) / n ).
```

Combining and solving for `ε` yields the bound. ∎

The `log(n/d)` factor is often removable with more careful chaining arguments (Dudley), giving the cleaner `O(sqrt(d/n))` form quoted in the main text.

## A6. VC dimension worked examples

**Thresholds on the line.** `H = {h_t(x) = 1[x ≥ t] : t ∈ R}`.
- `VCdim ≥ 1`: any single point is shattered (choose `t` below/above it).
- `VCdim ≥ 2`: for two points `a < b`, choose `t ∈ (a, b]` to label `(0,1)`... concretely, `t ≤ a` gives `(1,1)`, `t ∈ (a,b]` gives `(0,1)`, `t > b` gives `(0,0)`. All labelings except `(1,0)` are realizable — and `(1,0)` is impossible since a threshold labeling is monotone.
- `VCdim < 3`: on three points `a < b < c`, the labeling `(1,0,1)` is not monotone, hence unrealizable.
- **VCdim = 2.**

**Intervals.** `H = {1[a ≤ x ≤ b]}`. Can shatter 2 points (`(1,0)`: interval covering only the left point; `(0,1)`: only the right; etc.). Cannot shatter 3 collinear points because the labeling `(1,0,1)` requires two disjoint intervals. **VCdim = 2.**

**Halfspaces in `R^d`.** `H = {x ↦ sign(w·x + b)}`. The standard argument: `d+1` affinely independent points can be shattered (place a small ball of positive examples around each, negatives elsewhere — for `d+1` points in general position each lies on its own face of the simplex, and a hyperplane can separate any chosen subset), while Radon's theorem guarantees any `d+2` points can be partitioned into two sets with intersecting convex hulls, making the "alternating" labeling unrealizable. **VCdim = d + 1.**

**Axis-aligned rectangles in `R^d`.** **VCdim = 2d**: each of the `d` coordinate pairs contributes two "threshold" degrees of freedom; a standard lower-bound construction puts two points per axis inside the rectangle and shows all `2^{2d}` corner labelings are realizable, while `2d+1` points always contain a pair lying on a common face of their bounding box that cannot be separated.

**Linear classifiers with margin / norm constraints.** Restricting `||w|| ≤ B` does **not** reduce VC dimension — VC dimension is scale-invariant, so margin constraints alone leave `VCdim = d+1`. Margin enters through *Rademacher* or *fat-shattering* complexity instead, which is why margin-based generalization bounds (e.g., for SVMs and boosted stumps) use those tools rather than VC dimension.

## A7. Counterexamples and limitations made concrete

**Same VC dimension, very different sample complexity.** VC dimension is worst-case over all distributions and all target concepts. Two classes with `VCdim = d` can differ enormously in their *actual* sample complexity on a given problem because Sauer's lemma bounds the growth function by a worst-case polynomial, while the true `Π_H(m)` may grow much slower (e.g., halfspaces restricted to points in convex position). This is why distribution-dependent bounds (Rademacher, margin) often beat VC bounds by orders of magnitude.

**VC dimension ignores the data distribution.** A class can have huge VC dimension yet generalize perfectly on a low-dimensional data manifold — the effective complexity is that of `H` restricted to the support of `D`. Conversely, a tiny-VC class can fail if `D` concentrates mass where the class is wrong everywhere (no `h` has small risk: this is *approximation error*, invisible to uniform-convergence arguments).

**Realizability matters.** The clean `O(sqrt(d/n))` bound assumes some `h*` achieves `R(h*) = 0`. In the agnostic case (no perfect hypothesis exists), the bound applies to `R(h_S) - min_h R(h)` instead of `R(h_S)` directly, and the rate remains `O(sqrt(d/n))` but constants worsen; fast rates `O(d/n)` exist only under additional margin or noise conditions (Tsybakov noise, Massart noise).

**ERM is not always computable.** VC theory guarantees a good hypothesis *exists* in `H`; it says nothing about whether we can find it in polynomial time. Some concept classes are PAC-learnable information-theoretically but not efficiently (under standard complexity assumptions) — this is the statistical-computational gap that motivates algorithms like gradient descent, which are analyzed via optimization theory rather than uniform convergence.

**The double-descent phenomenon.** Classical bias–variance theory predicts test error should worsen once parameters exceed `n`. In practice, sufficiently overparameterized networks interpolate the training data yet generalize well — the "double descent" curve. Uniform-convergence explanations fail here because the learned solution is not an arbitrary ERM; implicit regularization of SGD selects low-norm solutions whose *effective* complexity is far below the worst-case VC bound `O(W log W)`.

## A8. Rademacher complexity: details and derivations

**Definition (empirical).** For a function class `F` mapping `X → [a,b]` and fixed sample `x_1,...,x_n`,

```
R̂_S(F) = E_σ [ sup_{f ∈ F} (1/n) Σ_{i=1}^n σ_i f(x_i) ],   σ_i iid Rademacher (±1).
```

The **expected** Rademacher complexity `R_n(F) = E_S[R̂_S(F)]` controls generalization.

**Key properties.**
- `R̂_S(F) ≥ 0`, and `R̂_S` is a pseudonorm: it satisfies the triangle inequality and is invariant under adding constants only up to scale.
- **Contraction:** for `L`-Lipschitz `φ` with `φ(0)=0`, `R̂_S(φ∘F) ≤ L·R̂_S(F)`. This is how bounded losses inherit complexity bounds from the underlying predictors.
- **Linear class:** for `F = {x ↦ w·x : ||w|| ≤ B}`, Cauchy–Schwarz plus `E_σ|Σ σ_i x_i| ≤ sqrt(Σ||x_i||²)` gives `R̂_S(F) ≤ B·max_i||x_i|| / sqrt(n)` — the `1/sqrt(n)` rate.
- **Finite class:** `R̂_S(F) ≤ B sqrt(2 ln|F| / n)` (Massart's lemma), recovering the finite-class bound.

**Symmetrization lemma (proof idea).** Introduce a ghost sample `S'` i.i.d. from `D`. Since `E_{S'}[R̂_{S'}(h)] = R(h)`,

```
P( sup_h (R(h) - R̂_S(h)) > ε )
 ≤ P( sup_h (R̂_{S'}(h) - R̂_S(h)) > ε/2 )
 ≤ 2 E[ sup_h (1/n) Σ_i σ_i (ℓ_i - ℓ'_i) ]
```

where `ℓ_i = L(h(x_i), y_i)`, `ℓ'_i` on the ghost sample, and the last step swaps the sign of the difference (which is symmetric) for Rademacher variables. This is the standard route from empirical to expected complexity.

**Generalization bound (bounded losses, `[0,1]`).** With probability `1-δ`, simultaneously for all `f ∈ F`:

```
R(f) ≤ R̂_S(f) + 2 R_n(F) + 3 sqrt( ln(2/δ) / (2n) ).
```

For Lipschitz losses the factor `2` becomes `2L` via contraction. This bound is **distribution-dependent** through `R_n(F)`, which is why it typically yields tighter, data-aware guarantees than VC dimension.

## A9. Covering numbers and chaining

The **covering number** `N(F, ε, ||·||)` is the smallest number of radius-`ε` balls needed to cover `F` under a pseudometric (usually `L_2(P_n)` on the sample). Dudley's entropy integral gives

```
R_n(F) ≤ inf_{α ≥ 0} [ 4α + (12/√n) ∫_α^{diam(F)} sqrt( ln N(F, ε, L_2(P_n)) ) dε ]
```

— the **chaining** bound. It refines naive union bounds by covering `F` at multiple scales, producing logarithmic rather than linear dependence on class size, and is the standard tool behind margin bounds for kernel methods and neural networks (e.g., covering-number bounds for norm-constrained networks scale with `||W||_F` and depth, not raw parameter count).

## A10. PAC-Bayes bounds

A **PAC-Bayes** bound replaces uniform convergence over `H` with a comparison between a data-dependent posterior `Q` over hypotheses and a fixed prior `P`. For 0-1 loss, with probability `1-δ` over `S`, simultaneously for all posteriors `Q`:

```
E_{h~Q}[R(h)] ≤ E_{h~Q}[R̂_S(h)] + sqrt( (KL(Q||P) + ln(2n/δ)) / (2n) )
```

(McAllister-style bound; the `ln(2n/δ)` form appears in Catoni's variant.) The prior `P` is chosen before seeing data; `KL(Q||P)` plays the role of effective complexity. PAC-Bayes bounds are often orders of magnitude tighter than VC bounds for neural networks because `KL` can exploit the geometry of the weight distribution found by SGD (e.g., "flat minima" have low KL to a broad Gaussian prior). They underpin modern generalization analyses of deep learning.

## A11. Comparison of complexity measures

| Measure | Applies to | Depends on data dist.? | Typical rate | Best for |
|---|---|---|---|---|
| `|H|` (finite class) | finite classes | no | `sqrt(log|H|/n)` | toy problems, boosting base classes |
| VC dimension | binary classifiers | no | `sqrt(d/n)` | classification guarantees, architecture comparison |
| Growth function `Π_H(m)` | binary classifiers | no | interpolates finite/infinite | understanding Sauer's lemma tightness |
| Fat-shattering dim | real-valued, scale γ | no | margin-dependent | regression, SVM-style bounds |
| Rademacher complexity | any bounded-loss class | yes | `R_n(F)/√n`-type | general ML, deep nets, margin |
| Covering numbers | any class with metric | partly | via chaining | kernels, Lipschitz nets, NN norm bounds |
| PAC-Bayes KL | distributions over `H` | via `Q` | `sqrt(KL/n)` | deep nets, Bayesian/ensemble views |
| Algorithmic stability | specific algorithms | yes | `O(1/n)` fast rates | SGD, regularized ERM, SGD-on-convex |
| NTK / mean-field | infinite-width nets | yes | function-space rates | explaining deep learning implicitly |

## A12. Pseudocode: empirical risk minimization with a generalization certificate

```
Input: sample S = {(x_i, y_i)}_{i=1}^n, hypothesis class H,
       loss L ∈ [0,1], confidence δ, complexity budget C (e.g., VC dim d)
Output: hypothesis ĥ with certified bound on R(ĥ)

1. ĥ ← argmin_{h ∈ H} (1/n) Σ_i L(h(x_i), y_i)        // ERM (or approx. optimizer)
2. ε̂ ← sqrt( 2 * ln(2 * effective_size(H) / δ) / n )   // uniform-convergence radius
   // for VC class: effective_size ≈ (en/d)^d  →  ε̂ ≈ sqrt(2(d ln(n/d) + ln(2/δ))/n)
3. Certificate: with prob ≥ 1-δ,  R(ĥ) ≤ R̂_S(ĥ) + ε̂
4. Return ĥ and the certificate
```

In practice step 1 is solved by SGD/gradient methods rather than exact minimization, so step 3 bounds a slightly different object; combining optimization-error bounds (e.g., SGD convergence rates) with uniform convergence yields end-to-end guarantees.

## A13. Exercises

1. **Finite class.** Show that for `H` with `|H| = k`, the sample complexity for `(ε, δ)`-PAC learning is `n = Θ((log k + log(1/δ))/ε²)`, and exhibit a class showing the `log k` dependence is necessary.
2. **VC of thresholds.** Prove `VCdim` of halfspaces *through the origin* in `R^d` is `d`, not `d+1`, by exhibiting the unrealizable labeling on `d+1` points.
3. **Sauer check.** For `H` = intervals on the line (`VCdim = 2`), compute `Π_H(m)` exactly for `m = 1, 2, 3` and compare with `Σ_{i=0}^2 C(m,i)`.
4. **Rademacher of constants.** Show that `R̂_S` of a class containing only the constant function `f(x) = c` is `|c|·E|σ_1|/n = |c|/n → 0`, and explain why adding a constant shift to all functions changes risk bounds only through loss range.
5. **Margin vs VC.** Construct two halfspace classes with the same VC dimension but arbitrarily different margin-based Rademacher complexity; explain which gives better bounds on a well-separated dataset.
6. **Counterexample hunt.** Find a distribution `D` and class `H` with `VCdim(H) = 1` where ERM still fails with constant probability unless `n` is large — the failure must come from approximation, not estimation, error.

## A14. Further reading

- Shalev-Shwartz & Ben-David (2014), *Understanding Machine Learning* — Chapters 3–6 give the cleanest modern treatment of VC dimension, growth function, and Rademacher complexity with full proofs.
- Mohri, Rostamizadeh & Talwalkar (2018), *Foundations of Machine Learning* — Chapter 3 covers VC theory; later chapters cover Rademacher/Gaussian complexities and stability.
- Vapnik (1995), *The Nature of Statistical Learning Theory* — the original treatment, including structural risk minimization and VC bounds for regression.
- Bartlett & Mendelson (2002), "Rademacher and Gaussian complexities" — comparison of the two complexities.
- McAllester (1999), "PAC-Bayesian model averaging" and Catoni (2007) — PAC-Bayes foundations.
- Bartlett, Foster & Telgarsky (2019), "Spectrally-normalized margin bounds for neural networks" — modern norm-based generalization bounds.
- Neyshabur et al. (2017–2019) — PAC-Bayes and compression bounds for deep networks.
