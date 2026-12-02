---
id: linear-models-svm
title: "Linear Models and Support Vector Machines"
domain: machine_learning
subdomain: supervised
abstract: "A detailed treatise on linear models (regression, logistic regression, LDA) and support vector machines: the margin principle, kernel methods, and the geometry of maximum-margin classification."
keywords: ["linear regression", "logistic regression", "SVM", "kernel methods", "margin", "LDA", "QDA"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning, 2nd ed. Springer."
  - "Vapnik, V. N. (1995). The Nature of Statistical Learning Theory. Springer."
evidence_class: mathematically_proven
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/11_linear_models_svm.md
document_type: document
last_reviewed: 2026-11-25
---

# Linear Models and Support Vector Machines

## Linear models

Linear models assume the target is a linear function of features (possibly after transformation). They provide interpretable coefficients and serve as baselines for more complex methods.

### Linear regression

`ŷ = w^Tx + b`. Fit by minimizing squared error:

```
min_w Σ_i (y_i - w^Tx_i - b)²
```

Closed-form solution: `ŵ = (X^TX)^{-1}X^Ty` (when X^TX invertible). Interpretation: `w_j` is change in prediction per unit change in `x_j`, holding others fixed.

**Regularized versions**:
- **Ridge** (L2): `min Σ(y_i - w^Tx_i)² + λ||w||²` — shrinks coefficients, handles multicollinearity.
- **Lasso** (L1): `min Σ(y_i - w^Tx_i)² + λ||w||₁` — sparse solutions, feature selection.
- **Elastic net**: combines L1 and L2.

### Logistic regression

For binary classification, model probability via sigmoid:

```
p(y=1|x) = σ(w^Tx) = 1/(1+e^{-w^Tx})
```

Fit by maximizing log-likelihood (minimizing log-loss):

```
min_w -Σ_i [y_i log p_i + (1-y_i) log(1-p_i)]
```

Trained via gradient descent or Newton's method (IRLS). Outputs calibrated probabilities. Multiclass extension: softmax regression.

**Interpretation**: `w_j` is log-odds ratio per unit change in `x_j` — `log(p/(1-p)) = w^Tx`.

### Linear discriminant analysis (LDA)

Generative classifier: assumes class-conditional densities are Gaussian with shared covariance `Σ`:

```
p(x|y=k) = N(x | μ_k, Σ)
```

Decision boundary is linear. Can derive from Bayes rule. Also serves as dimensionality reduction (supervised PCA).

**QDA** (Quadratic Discriminant Analysis): allows different covariances per class → quadratic decision boundary. More flexible but needs more data.

## Support vector machines

### The margin principle

For linearly separable data, infinitely many hyperplanes separate classes. SVM chooses the one with maximum margin — the distance to nearest points.

**Hard-margin SVM**: Find `w, b` maximizing margin `2/||w||` subject to `y_i(w^Tx_i + b) ≥ 1` for all i. Solution: only support vectors (points on margin boundary) determine the hyperplane.

**Soft-margin SVM**: Allow some misclassification via slack variables `ξ_i ≥ 0`:

```
min_{w,b,ξ} ½||w||² + C Σ_i ξ_i
s.t. y_i(w^Tx_i + b) ≥ 1 - ξ_i,  ξ_i ≥ 0
```

`C` controls tradeoff between margin width and misclassification penalty. Larger `C` = less regularization, more complex boundary.

### Dual formulation and kernels

The dual problem reveals that `w` is a linear combination of training points: `w = Σ α_i y_i x_i` where `α_i` are Lagrange multipliers (nonzero only for support vectors).

**Kernel trick**: Replace inner products `x_i^T x_j` with kernel function `K(x_i, x_j) = φ(x_i)^T φ(x_j)` where `φ` maps to high-dimensional feature space. Enables nonlinear classification without explicit feature mapping.

Common kernels:
- **Linear**: `K(x,z) = x^Tz`
- **Polynomial**: `K(x,z) = (γ x^Tz + r)^d`
- **RBF/Gaussian**: `K(x,z) = exp(-γ||x-z||²)` — most popular, universal approximator
- **Sigmoid**: `K(x,z) = tanh(γ x^Tz + r)`

### SVM for regression

**SVR** (Support Vector Regression): find function `f(x) = w^Tx + b` such that all training points lie within `ε` tube, minimizing `||w||²` plus slack for violations. `ε` controls insensitivity to small errors.

### Properties

- **Max-margin**: theoretically motivated, good generalization bounds (VC dimension depends on margin, not dimension).
- **Kernel methods**: handle nonlinear via kernels, no need for explicit feature engineering.
- **High-dimensional**: works well when `n_features > n_samples`.
- **Sparse solution**: only support vectors matter for prediction.
- **Scalability**: training is `O(n²)` to `O(n³)` — doesn't scale to millions of samples. Approximate methods (SVRG, random Fourier features) help.

### Support vector machines vs. neural networks

- SVMs: convex optimization (unique solution), good for small-medium datasets, kernel methods.
- Neural nets: non-convex (local optima), scale to large data, learn representations.
- Modern deep learning has largely displaced SVMs for large-scale problems, but SVMs remain useful for small datasets, high-dimensional problems, and interpretability.

## Other linear models

### Perceptron

Simplest linear classifier: `ŷ = sign(w^Tx + b)`. Updates weights on misclassification: `w ← w + η y_i x_i`. Only works for linearly separable data; no convergence guarantee otherwise. Historical significance (Rosenblatt, 1958) but limited practical use.

### Naive Bayes

Generative classifier assuming feature independence given class:

```
p(y|x) ∝ p(y) Π_j p(x_j|y)
```

Despite violated independence assumption, works surprisingly well for text classification (Domingos & Pazzani, 1997). Variants: Gaussian NB (continuous), multinomial NB (counts), Bernoulli NB (binary).

### Linear regression with interactions

Add interaction terms `x_j x_k` to capture nonlinear relationships while maintaining linearity in parameters.

## Practical considerations

### Feature scaling

Essential for SVMs and regularized linear models. Standardize: `z = (x - μ)/σ`. Without scaling, features with large ranges dominate.

### Hyperparameter tuning

- **Logistic regression**: regularization strength `C` (inverse of λ).
- **SVM**: `C` (regularization), `γ` (RBF kernel width), kernel choice.
- Use cross-validation or grid/random search.

### Interpretability

Linear models provide coefficients: `w_j` = effect of feature `j` on prediction. For logistic regression, odds ratios `exp(w_j)`. For SVMs, weights less directly interpretable but can examine support vectors.

### When to use what

- **Linear regression**: continuous target, linear relationship, interpretability needed.
- **Logistic regression**: binary classification, probabilities needed, interpretability.
- **LDA/QDA**: generative approach, small datasets, Gaussian assumptions reasonable.
- **SVM**: high-dimensional data, small-medium datasets, nonlinear via kernels, margin-based generalization.
- **Naive Bayes**: text classification, very high-dimensional sparse data, fast training.

## Theoretical foundations

- **VC dimension**: SVM generalization bounds depend on margin, not input dimension — explains why SVMs work in high dimensions.
- **Kernel methods**: representer theorem guarantees optimal solution is linear combination of training points.
- **PAC learning**: probably approximately correct learning framework.

## References within the treatise

Vapnik (1995); Hastie, Tibshirani & Friedman (2009); Bishop (2006); Domingos & Pazzani (1997); Cortes & Vapnik (1995) SVM paper.

## Derivations

### Least squares in closed form

Minimize `L(w) = ||y - Xw||²`. Setting the gradient to zero:

```
∇_w L = -2Xᵀ(y - Xw) = 0  ⟹  XᵀX w = Xᵀy  ⟹  ŵ = (XᵀX)⁻¹Xᵀy
```

This is the **normal equation**. The solution exists and is unique iff `XᵀX` is positive definite, i.e., the columns of `X` are linearly independent. When `p > n` or features are collinear, `XᵀX` is singular and there are infinitely many interpolating solutions; ridge regression `ŵ = (XᵀX + λI)⁻¹Xᵀy` always has a unique solution for `λ > 0` — one reason ridge is the default regularizer in practice.

Geometrically, `ŵ` is the orthogonal projection of `y` onto the column space of `X`: the residual `y - Xŵ` is orthogonal to every column of `X`. This is why least squares is also called the projection method, and why `XᵀX` appears — it is the Gram matrix of the feature vectors.

### Logistic regression gradient

For a single example with label `y ∈ {0,1}` and prediction `p = σ(wᵀx) = 1/(1 + e^{-wᵀx})`, the log-loss is `ℓ = -[y log p + (1-y) log(1-p)]`. A useful simplification: `∂ℓ/∂(wᵀx) = p - y`. So the gradient with respect to `w` is `(p - y)x` — remarkably simple. For a dataset, gradient descent takes steps

```
w ← w - η Σ_i (p_i - y_i) x_i
```

which has the same form as the perceptron update but with a soft `(p - y)` error instead of a hard 0/±1 error — logistic regression can be seen as a "soft" perceptron that also learns from correctly classified but uncertain points.

Newton's method (IRLS) converges much faster: the Hessian is `H = Xᵀ W X` where `W = diag(p_i(1-p_i))`. The update is `w ← w - H⁻¹ ∇L`, equivalent to weighted least squares at each step. For moderate `p` this converges in a handful of iterations; for large `p` the `O(p³)` solve per iteration makes it impractical, which is why large-scale logistic regression uses L-BFGS or stochastic gradient descent.

### SVM dual and the margin

The hard-margin primal is `min ½||w||²` s.t. `y_i(wᵀx_i + b) ≥ 1`. Introducing Lagrange multipliers `α_i ≥ 0` and forming the Lagrangian, stationarity with respect to `w` and `b` gives:

```
w = Σ_i α_i y_i x_i,    Σ_i α_i y_i = 0
```

Substituting back yields the dual:

```
max_α  Σ_i α_i - ½ Σ_i Σ_j α_i α_j y_i y_j (x_iᵀx_j)
s.t.  α_i ≥ 0,  Σ_i α_i y_i = 0
```

The decision function depends on the data only through inner products `x_iᵀx_j` — this is the opening the kernel trick exploits. The KKT conditions imply `α_i > 0` only for points with `y_i(wᵀx_i + b) = 1`, exactly the support vectors; all other points can be deleted without changing the solution.

**Margin geometry:** for a separating hyperplane, the margin is `2/||w||`. The constraint `y_i(wᵀx_i + b) ≥ 1` normalizes the functional margin to 1; maximizing `2/||w||` is then equivalent to minimizing `||w||²`. Points with `|wᵀx + b| = 1` lie exactly on the margin boundaries — they are the support vectors, and typically only a small fraction of training points become support vectors.

**VC dimension and generalization:** the VC dimension of the class of homogeneous linear separators in `R^d` is `d + 1`, but for margin-`γ` separators it is bounded by `min(n, ⌈R²/γ²⌉ + 1)` where `R` is the radius of the smallest enclosing ball — the famous bound showing that *effective* complexity depends on the margin, not the ambient dimension. This explains why SVMs generalize well in high dimensions when a fat margin exists.

### The representer theorem

For any loss that is a sum of per-sample terms plus a regularizer depending only on the norm, the minimizer over a reproducing kernel Hilbert space has the form `f(x) = Σ_i α_i K(x_i, x)`. Intuitively: any component of `f` orthogonal to all training points increases the norm penalty without reducing the loss, so the optimum lies in the span of kernel evaluations at training points. This is why kernel methods never need to compute `φ(x)` explicitly — only `K(x_i, x_j)`.

## Worked example: logistic regression by hand

Two data points, one feature: `(x=0, y=0)` and `(x=1, y=1)`. Model `p = σ(wx + b)`. Start `w = 0, b = 0` so `p = 0.5` for both. At this point the per-sample losses are `-log(1 - σ(b))` for point 1 and `-log σ(w + b)` for point 2, so `L = 2 ln 2 ≈ 1.386`. Gradient: for point 1, `(p - y) = 0.5` and `x = 0`, so `∂L/∂b += 0.5`, `∂L/∂w += 0`; for point 2, `(p - y) = -0.5` with `x = 1`, so `∂L/∂b += -0.5`, `∂L/∂w += -0.5`. Net gradient `(∂L/∂w, ∂L/∂b) = (-0.5, 0)` — only `w` moves, pushing it positive, which is exactly right: the model needs `w > 0` to separate `x=0` from `x=1`.

After a few gradient steps the solution converges toward large `w` with `b ≈ -w/2` — the decision boundary sits at `x = 0.5`, the midpoint. Note that with separable data and no regularization, `||w||` grows without bound: the loss keeps decreasing as the margin widens. This is why practical logistic regression always includes an L2 penalty — it corresponds exactly to the SVM's margin maximization in the separable limit (a classical result: L2-regularized logistic regression and hard-margin SVM converge to the same solution direction as `C → ∞`).

## Kernels in action: the XOR problem

Linear SVM cannot separate XOR: points `(0,0)` and `(1,1)` are positive, `(0,1)` and `(1,0)` negative — no line divides them. Map to feature space `φ(x₁, x₂) = (x₁, x₂, x₁x₂)`. In this space the four points become `(0,0,0)+, (1,1,1)+, (0,1,0)-, (1,0,0)-`, which are linearly separable. The polynomial kernel of degree 2, `K(x, z) = (xᵀz + 1)²`, computes exactly these inner products without ever forming `φ`. The RBF kernel goes further: `K(x,z) = exp(-γ||x-z||²)` corresponds to an infinite-dimensional feature space and can separate any finite dataset given appropriate `γ` — at the cost of a completely uninterpretable decision boundary and potential overfitting.

## Comparison table: linear model selection

| Model | Loss | Output | Decision boundary | Best for |
|-------|------|--------|-------------------|----------|
| Linear regression | Squared error | Continuous | Linear (fit) | Regression, baseline |
| Ridge | Squared + L2 | Continuous | Linear | Multicollinearity, `p > n` |
| Lasso | Squared + L1 | Continuous, sparse | Linear | Feature selection |
| Logistic regression | Log-loss | Calibrated probability | Linear in log-odds | Binary classification, interpretability |
| LDA | Gaussian generative | Class posterior | Linear | Small data, Gaussian classes |
| QDA | Gaussian, separate Σ | Class posterior | Quadratic | Different class covariances |
| Perceptron | 0-1 (online) | Hard label | Linear | Historical, separable data |
| Naive Bayes | Generative NB | Posterior (overconfident) | Linear-ish | Text, very high `p` |
| Hard-margin SVM | Hinge | Hard label | Max-margin linear | Separable, high-dim |
| Soft-margin/kernel SVM | Hinge + slack | Distance-to-margin | Nonlinear via kernel | Medium `n`, complex boundary |
| SVR | ε-insensitive | Continuous | Linear in feature space | Robust regression |

## Practical guidance

- **Always standardize** for SVM, logistic regression with regularization, ridge/lasso. Unscaled features make the L2 penalty meaningless — it penalizes large-magnitude features more.
- **Logistic regression probabilities are calibrated** out of the box; SVM decision values are not probabilities — use Platt scaling or isotonic regression if you need them.
- **SVM training scales `O(n²)`–`O(n³)`**: beyond ~50k samples use linear SVM (`LinearSVC`) or approximate kernel methods (random Fourier features, Nyström).
- **Kernel choice matters more than kernel parameters**: try linear first (often sufficient), then RBF; polynomial and sigmoid kernels are rarely the best choice in practice.
- **Class imbalance**: use `class_weight` or resample; unweighted SVM/logistic regression will ignore minority classes.

## Multiclass extensions

All the models above generalize beyond binary classification, each differently:

- **Softmax regression** replaces the sigmoid with `p_k = e^{w_kᵀx} / Σ_j e^{w_jᵀx}` over `K` classes and minimizes cross-entropy. It is convex, trained by the same gradient machinery, and is the output layer of most neural classifiers.
- **One-vs-rest SVM/logistic** trains `K` binary classifiers, one per class, and assigns the class whose classifier is most confident. Simple but the binary problems are imbalanced (each class vs. all others) and probability calibration across classifiers is awkward.
- **One-vs-one SVM** trains `K(K-1)/2` pairwise classifiers and uses majority vote — often more accurate than one-vs-rest for SVMs, at `O(K²)` training cost.
- **Multiclass logistic via conditional logit** generalizes softmax naturally and underlies discrete-choice models in economics.

## The perceptron convergence theorem

The perceptron deserves one more word because its convergence proof is a gem of learning theory. If the training data is linearly separable with margin `γ` (i.e., there exists `w*` with `||w*|| = 1` and `y_i w*ᵀx_i ≥ γ` for all `i`), then the perceptron update `w ← w + η y_i x_i` on mistakes converges to a separating vector in at most `(R/γ)²` mistakes, where `R = max_i ||x_i||`. The proof tracks the angle between the current `w` and `w*`: each mistake strictly decreases this angle while `||w||` grows at most linearly, so after finitely many steps `w` must align with `w*`. The bound is tight in the worst case — there are datasets requiring `Ω((R/γ)²)` updates — which is why the perceptron is fast only when the margin is large relative to the data radius. This margin-based analysis is the direct ancestor of the SVM's generalization theory.

## When linear models fail

Linear models are not obsolete; they fail predictably:

- **XOR-type interactions**: no linear boundary separates parity functions; you need interaction terms, kernels, or a nonlinear model.
- **Non-monotone relationships**: a feature whose effect changes sign across its range (e.g., temperature vs. defect rate, U-shaped) needs basis expansions or splines.
- **Heteroscedastic noise**: linear regression assumes constant variance; for data where spread grows with the mean, use weighted least squares, Poisson/gamma GLMs, or log transforms.
- **Heavy-tailed errors**: squared-error loss is sensitive to outliers; logistic-style robust losses (Huber), quantile regression, or median-based objectives help.
- **Latent structure**: when the true predictors are unobserved mixtures of observed features, linear models on raw features underfit; embeddings or factor models help.
- **Concept drift**: a boundary that was optimal last quarter may be wrong this quarter; linear models need retraining or online updates just like any other model.

The right response to each failure is different — expand features, transform the target, change the loss, or move to a nonlinear model — and diagnosing which failure you have is itself a modeling skill.

## Exercises

1. Derive the ridge regression solution `(XᵀX + λI)⁻¹Xᵀy` by differentiating `||y - Xw||² + λ||w||²`.
2. Show that for separable data, hard-margin SVM and L2-regularized logistic regression produce parallel weight vectors (same direction, different norm). What does this imply about their decision boundaries?
3. Compute the VC dimension of homogeneous linear separators through the origin in `R^d` and explain why bias terms add 1.
4. For the RBF kernel `K(x,z) = exp(-γ||x-z||²)`, what happens to the decision boundary as `γ → 0` and as `γ → ∞`? Relate this to under- and overfitting.
5. A dataset has `p = 10,000` features and `n = 200` samples. Which models from the table remain tractable, and what preprocessing would you apply first?
6. Implement gradient descent for logistic regression on a 2-D dataset and plot the decision boundary for several values of the L2 penalty `λ`.

## Further reading

- Vapnik, *The Nature of Statistical Learning Theory* (Springer, 1995) — the foundational SVM text.
- Cortes & Vapnik, "Support-Vector Networks" (Machine Learning, 1995) — the original soft-margin/kernel paper.
- Hastie, Tibshirani & Friedman, *The Elements of Statistical Learning*, 2nd ed. — Chapters 3 (linear methods), 4 (LDA/QDA), 12 (SVMs).
- Bishop, *Pattern Recognition and Machine Learning* (2006) — Chapter 7 on sparse kernel machines.
- Schölkopf & Smola, *Learning with Kernels* (MIT Press, 2002) — kernel methods in depth.
