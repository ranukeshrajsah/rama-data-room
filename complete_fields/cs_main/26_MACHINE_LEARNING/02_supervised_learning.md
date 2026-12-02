---
id: supervised-learning
title: "Supervised Learning: Theory, Algorithms, and Practice"
domain: machine_learning
subdomain: supervised
abstract: "A comprehensive treatment of supervised learning: the learning problem formalization, major algorithm families (linear models, trees, ensembles, kernel methods, neural networks), loss functions, and practical considerations."
keywords: ["supervised learning", "classification", "regression", "loss functions", "empirical risk minimization", "generalization"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning, 2nd ed. Springer."
  - "Murphy, K. P. (2012). Machine Learning: A Probabilistic Perspective. MIT Press."
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/02_supervised_learning.md
document_type: document
last_reviewed: 2026-11-25
---

# Supervised Learning

## Formal problem statement

Supervised learning: given training data `D = {(x_i, y_i)}_{i=1}^n` drawn i.i.d. from an unknown joint distribution `P(X,Y)`, find a function `f̂` minimizing expected loss:

```
R(f) = E_{(X,Y)~P}[L(f(X), Y)]
```

Since `P` is unknown, we minimize the **empirical risk**:

```
R̂(f) = (1/n) Σ_i L(f(x_i), y_i)
```

This is **empirical risk minimization (ERM)**. The gap between empirical and true risk is the **generalization gap**, controlled by model complexity, data size, and regularization.

### Common loss functions

- **Regression**: squared error `L = (y - ŷ)²` (leads to conditional mean `E[Y|X]`), absolute error (conditional median), Huber loss (robust hybrid).
- **Classification**: 0-1 loss (theoretically ideal, non-differentiable), log-loss/cross-entropy `L = -Σ y log p̂` (proper scoring rule, leads to calibrated probabilities), hinge loss (SVM), focal loss (down-weights easy examples for imbalanced data).

### Proper scoring rules

A loss is **proper** if the expected loss is minimized by reporting the true conditional distribution `P(Y|X=x)`. Log-loss and Brier score are proper; accuracy is not (it doesn't incentivize calibrated probabilities). Proper losses matter when probabilistic outputs are used downstream (decision-making, risk assessment).

## Algorithm families

### Linear models

`f(x) = w^T x + b`. Fit by minimizing regularized loss:
- **Linear regression** (OLS): closed-form `ŵ = (X^TX)^{-1}X^Ty`; ridge adds `λ||w||²` penalty; lasso adds `λ||w||_1` for sparsity.
- **Logistic regression**: `p(y=1|x) = σ(w^Tx)`; trained by gradient descent on log-loss; outputs calibrated probabilities.
- **Generalized linear models (GLMs)**: extend to other output distributions (Poisson for counts, binomial for proportions).
- **Linear discriminant analysis (LDA)**: generative model assuming class-conditional Gaussians with shared covariance; gives linear decision boundary and probabilistic outputs.

### Tree-based methods

**Decision trees** recursively partition feature space: at each node, choose the split maximizing information gain (ID3/C4.5) or minimizing Gini impurity (CART). Trees are interpretable and handle mixed data but overfit without constraints. Key variants:
- **Pruning**: cost-complexity pruning (CART), reduced-error pruning.
- **Ensembles**: bagging (random forests), boosting (gradient boosting, XGBoost, LightGBM, CatBoost) — see companion ensemble treatise.

### Kernel methods

**Support vector machines** find the max-margin hyperplane in feature space; the kernel trick computes inner products in high-dimensional feature spaces without explicit mapping. Kernel choice (RBF, polynomial, sigmoid) encodes similarity. SVMs excel in high-dimensional, small-sample regimes.

**Kernel ridge regression** and **Gaussian process regression** extend kernel methods to probabilistic regression; GP provides uncertainty estimates.

### Neural networks

Multi-layer perceptrons and deep networks learn hierarchical representations. Supervised training minimizes loss via backpropagation and gradient descent. See companion deep learning treatises for details.

### Probabilistic generative models

**Naive Bayes** assumes feature independence given class: `P(y|x) ∝ P(y) Π P(x_j|y)`. Surprisingly effective for text despite violated independence assumptions (Domingos & Pazzani, 1997). **Gaussian naive Bayes** for continuous features. **Hidden Markov models** for sequences.

## Practical considerations

### Class imbalance

When classes are imbalanced (fraud detection, rare disease), accuracy is misleading. Approaches:
- **Resampling**: oversample minority (SMOTE, ADASYN), undersample majority.
- **Cost-sensitive learning**: weight loss by class importance.
- **Threshold tuning**: adjust decision threshold to optimize precision-recall tradeoff.
- **Evaluation**: use PR-AUC, not ROC-AUC, for imbalanced data.

### Data leakage

Information from test set leaking into training invalidates evaluation. Common leaks: preprocessing on full dataset before splitting (scalers, feature selection), temporal leakage (using future data to predict past), duplicate records across splits, target encoding on full data. Proper pipeline: split first, fit preprocessing on train only.

### Distribution shift

Training and deployment distributions may differ: covariate shift `P(X)` changes, `P(Y|X)` same; concept drift `P(Y|X)` changes over time. Mitigations: domain adaptation, robust validation on shifted data, monitoring, retraining.

### Interpretability vs. accuracy

Complex models (deep nets, gradient boosting) often outperform linear models but are less interpretable. Methods: SHAP, LIME, partial dependence plots, counterfactual explanations. The accuracy-interpretability tradeoff depends on the application — healthcare and finance may require interpretable models even at accuracy cost.

## Theoretical foundations

- **PAC learning** (Valiant, 1984): probably approximately correct learning — sample complexity bounds for probably learning a hypothesis with error ε with probability 1-δ.
- **VC dimension** (Vapnik & Chervonenkis, 1971): capacity measure; generalization bounds depend on VC dimension and sample size.
- **No free lunch theorem** (Wolpert & Macready, 1997): averaged over all problems, no algorithm outperforms any other — motivates using domain knowledge.
- **Statistical learning theory**: see companion treatise for detailed treatment.

## References within the treatise

Hastie, Tibshirani & Friedman (2009); Murphy (2012); Domingos & Pazzani (1997); Valiant (1984); Vapnik (1995); Wolpert & Macready (1997).

## Empirical risk minimization worked example

Consider a binary classification problem with `n = 4` training points in one dimension: `x ∈ {0, 1, 2, 3}` with labels `y ∈ {0, 0, 1, 1}`. Candidate hypothesis classes:

- **H₁**: constant predictors `f(x) = c`, `c ∈ {0,1}`.
- **H₂**: threshold predictors `f(x) = 1[x ≥ t]` for `t ∈ {0.5, 1.5, 2.5}`.
- **H₃**: arbitrary functions `f: {0,1,2,3} → {0,1}` (16 hypotheses).

Using 0-1 loss, empirical risks are: `R̂(f≡0) = 2/4 = 0.5` (misses both positives); `R̂(f≡1) = 0.5`; the best threshold `t=1.5` gives `R̂ = 0` — perfect on training data. Every function in `H₃` that matches the labels also achieves `R̂ = 0`. ERM over `H₃` cannot distinguish among them — all have zero empirical risk. This is the **non-identifiability of ERM**: with a rich enough class, many hypotheses achieve zero training error, and the choice among them is determined by the optimization procedure's implicit bias (e.g., gradient descent prefers minimum-norm solutions), not by the data. This observation motivates both explicit regularization and the modern study of implicit bias.

If the true labeling were actually `y = 1[x ≥ 2]` (i.e., `x=1` should be negative), the threshold `t=2.5` would have `R̂ = 1/4` while `t=1.5` has `R̂ = 0` — ERM picks the wrong boundary because the sample happens to contain no point in `[1.5, 2.5]`. More data would fix this; the gap between `R̂ = 0` and `R > 0` is the generalization gap in miniature.

## Derivation: logistic regression as maximum likelihood

Logistic regression models `p(y=1|x; w) = σ(w^Tx) = 1/(1 + e^{−w^Tx})`. For a dataset with binary labels, the log-likelihood is:

```
ℓ(w) = Σ_i [ y_i log σ(w^Tx_i) + (1−y_i) log(1 − σ(w^Tx_i)) ]
```

Using `log σ(z) = −log(1+e^{−z})` and `log(1−σ(z)) = −log(1+e^{z})`, this simplifies to:

```
ℓ(w) = −Σ_i log(1 + e^{−y_i' w^Tx_i})   where y_i' = 2y_i − 1 ∈ {−1,+1}
```

Maximizing `ℓ` is equivalent to minimizing the **log-loss** `L = −ℓ/n`. The gradient is:

```
∇_w ℓ = Σ_i (y_i − σ(w^Tx_i)) x_i
```

which has a satisfying interpretation: the update pushes weights in the direction of the feature vectors, weighted by the *prediction error* `(y_i − p_i)`. Points already classified confidently contribute little; mistakes and uncertain points dominate the gradient — the same mechanism behind perceptron-like learning, but with smooth probabilities.

**Why logistic regression outputs probabilities:** because it models `p(y|x)` directly via a calibrated link function. In contrast, an SVM's raw score has no probabilistic meaning unless post-hoc calibrated (Platt scaling). This makes logistic regression the default choice when downstream decisions need well-calibrated confidence.

## Derivation: ridge regression closed form

OLS minimizes `||y − Xw||²`. Adding the L2 penalty `λ||w||²`:

```
minimize_w  ||y − Xw||² + λ||w||²
```

The objective is quadratic and convex; setting the gradient to zero:

```
∇_w = −2X^T(y − Xw) + 2λw = 0
X^TXw + λw = X^Ty
(X^TX + λI)w = X^Ty
ŵ_ridge = (X^TX + λI)^{−1} X^Ty
```

The matrix `X^TX + λI` is always invertible (positive definite) even when `X^TX` is singular — this is why ridge "fixes" multicollinearity: in directions where features are collinear, `X^TX` has near-zero eigenvalues, and `λI` lifts them, shrinking coefficients along those directions toward zero rather than letting them explode.

In the singular-value decomposition `X = UDV^T`, ridge shrinks each principal direction by factor `d_j²/(d_j² + λ)` — directions with large singular values are barely affected; directions with small singular values (noise directions) are strongly shrunk. This is a precise, analyzable form of regularization.

## Comparing major algorithm families

| Family | Hypothesis class | Training | Typical strengths | Typical weaknesses |
|---|---|---|---|---|
| Linear/logistic | Linear boundary | Convex, closed-form or fast gradient | Interpretable, calibrated, fast | Cannot capture nonlinearity |
| Trees | Axis-aligned partitions | Greedy recursive splits | Mixed data types, interactions, robust to outliers | High variance alone; axis-aligned bias |
| Ensembles (RF/GBM) | Additive combinations of trees | Bagging/boosting | State-of-the-art tabular accuracy | Poor extrapolation; large models |
| SVM/kernel | Max-margin in feature space | QP / SMO | Small-sample, high-dim; principled margin | `O(n²–n³)` scaling; kernel choice |
| k-NN | Local neighborhoods | None (lazy) | Simple, nonparametric | Curse of dimensionality; slow inference |
| Neural nets | Compositions of nonlinearities | SGD/backprop | Scales to massive data; representations | Needs data/compute; tuning-sensitive |
| Naive Bayes | Feature-independent generative | Closed-form | Tiny data, text; probabilistic | Independence assumption often wrong |

**Rule of thumb from practice:** gradient-boosted trees (XGBoost/LightGBM/CatBoost) dominate tabular benchmarks; neural networks dominate images, text, audio; linear/logistic models remain the right default for small tabular data or when interpretability is required.

## Cross-validation in detail

**k-fold CV** partitions data into `k` folds; each fold serves as validation once while the rest trains. The estimate is the mean validation score; its variance across folds diagnoses stability. Common choices: `k=5` or `k=10` for small data; `k=n` (leave-one-out) is nearly unbiased but high-variance and expensive.

**Stratified k-fold** preserves class proportions per fold — essential for imbalanced classification. **Time-series CV** uses expanding or sliding windows to respect temporal ordering; random folds leak future information.

**Nested CV**: outer loop estimates generalization, inner loop tunes hyperparameters per outer fold. Without nesting, hyperparameter selection that peeks at validation scores makes the outer estimate optimistically biased — a subtle but real source of overestimated performance.

Pseudocode for nested CV:

```
for outer_fold in K_outer:
    outer_val ← fold; outer_train ← rest
    for params in search_space:
        inner_scores ← []
        for inner_fold in K_inner(outer_train):
            model ← TRAIN(outer_train − inner_fold, params)
            inner_scores.append(EVAL(model, inner_fold))
        params_score ← MEAN(inner_scores)
    best_params ← argmax params_score
    final ← TRAIN(outer_train, best_params)
    outer_score ← EVAL(final, outer_val)
report ← MEAN(outer_score)
```

## Calibration: theory and practice

A probabilistic classifier `f` outputs `p̂ = f(x)`. It is **calibrated** if `P(Y=1 | f(x)=p) = p` for all `p`. Most models are not calibrated out of the box: logistic regression trained by log-loss tends to be reasonably calibrated; SVMs, boosted trees, and neural nets often are not (boosted trees notoriously produce overconfident probabilities).

Post-hoc calibration on a held-out set:

- **Platt scaling**: fit `p_cal = σ(a·s + b)` on the model's raw scores `s` via logistic regression on the calibration set. Works for any score-producing model.
- **Isotonic regression**: fit a monotone step function mapping scores to empirical frequencies. More flexible, needs more calibration data.
- **Temperature scaling**: for neural nets, divide logits by scalar `T > 0` fitted on validation data; a one-parameter version of Platt scaling.

Calibration is evaluated by the **reliability diagram** (predicted vs. empirical frequency per bin) and proper scoring rules like **Brier score** `E[(p̂ − y)²]` and log-loss — a model can have high AUC (good ranking) yet be poorly calibrated (bad probabilities).

## Decision theory: from probabilities to actions

Classification outputs feed decisions; the Bayes-optimal decision under asymmetric costs is:

```
predict 1  iff  P(Y=1|x) · C(FN avoided) > P(Y=0|x) · C(FP incurred)
```

i.e., the threshold is `p* = C_FP / (C_FP + C_FN)` when costs are expressed symmetrically — not necessarily 0.5. This reframes "threshold tuning" as principled decision theory: choose the threshold matching the deployment cost matrix, then verify on held-out data.

## Exercises

1. **ERM non-identifiability.** Construct a dataset and two hypothesis classes where ERM over the larger class has zero training error but strictly worse expected risk than ERM over the smaller class. Explain which inductive bias saves the day.

2. **Logistic regression gradient.** Derive `∇_w L` for log-loss with L2 penalty `λ||w||²`. Show the gradient at the optimum is zero and interpret each term.

3. **Ridge path.** For a 2-feature dataset, compute `ŵ_ridge` for `λ = 0, 1, 100` and describe how the coefficient vector moves. Relate to the SVD shrinkage interpretation.

4. **Nested CV necessity.** Describe a scenario where reporting plain k-fold CV after grid-searching hyperparameters on the same folds produces an optimistically biased estimate. Quantify the bias direction.

5. **Calibration check.** A model outputs `p̂ = 0.9` for 100 instances of which 70 are actually positive. Compute the calibration error in that bin and state which post-hoc method you would apply and why.

6. **Algorithm selection.** Given: (a) 200 rows × 15 tabular features, (b) 2M images, (c) text classification with 50k labeled examples — recommend an algorithm family for each with justification.

## Further reading

- Hastie, Tibshirani & Friedman (2009), Chapters 3–9 — linear methods, trees, SVMs, kernels.
- Murphy (2012), Chapters 8, 13 — discriminative vs. generative models; classification.
- James et al. (2021) — accessible treatment of regression/classification tradeoffs.
- Niculescu-Mizil & Caruana (2005) — empirical study of calibration across classifiers.

## More derivations: hinge loss and the SVM connection

The SVM minimizes `||w||²/2 + C Σ_i max(0, 1 − y_i w^T x_i)` subject to `y_i ∈ {−1,+1}`. The term `max(0, 1 − y_i w^Tx_i)` is the **hinge loss**. Its subgradient with respect to `w` is:

```
∂L/∂w = w − C Σ_{i: y_i w^Tx_i < 1} y_i x_i
```

At the optimum, `w` is a linear combination of the **support vectors** — the training points with `y_i w^Tx_i ≤ 1` (on or inside the margin). All other points contribute zero gradient. This sparsity is a signature of margin-based learning: the decision boundary is determined entirely by the hardest-to-classify examples, which is why SVMs generalize well in high dimensions with few samples.

The kernel trick replaces `x_i^T x_j` with `K(x_i, x_j)`. The representer theorem guarantees the optimal solution in the RKHS has the form `f(x) = Σ_i α_i K(x_i, x)` — the dual problem depends only on the Gram matrix, never on the feature map explicitly. For the RBF kernel `K(x,z) = exp(−||x−z||²/2σ²)`, the feature space is infinite-dimensional, yet computation stays `O(n²)` in the number of samples.

## The bias-variance tradeoff made concrete

For polynomial regression of degree `d` fit to `n` noisy samples:

- **Small `d`**: high bias — cannot represent curvature; low variance — few parameters, stable fit.
- **Large `d` (approaching `n`)**: low bias on training data — can interpolate; high variance — wild oscillations between data points.
- **Sweet spot**: `d` chosen by CV balances the two; the minimum of expected error typically occurs where marginal bias reduction equals marginal variance increase.

Learning curves make this visible: plot training and validation error vs. `n`. Training error rises with `n` (harder to fit more data); validation error falls (more data → better generalization). The gap between them is the generalization gap; regularization shrinks the gap by raising training error slightly while lowering validation error.

## Ensemble methods as variance reduction

Bagging (bootstrap aggregating) trains `B` models on bootstrap resamples and averages predictions. If individual models have variance `σ²` and are approximately independent, the ensemble variance is `σ²/B` — a `B`-fold reduction. Random forests add feature subsampling at each split, decorrelating trees further and improving the variance reduction. Boosting takes the opposite approach: it *reduces bias* by sequentially fitting residuals, at the cost of potentially higher variance — which is why boosted trees need careful regularization (shrinkage, subsampling, early stopping).

## Semi-supervised and transductive extensions

Supervised learning assumes labeled data covers the deployment distribution. When labels are scarce but unlabeled data is abundant, **semi-supervised** and **transductive** methods exploit cluster/manifold assumptions: label propagation on similarity graphs, self-training with pseudo-labels, and consistency regularization under augmentations. These methods blur the boundary with unsupervised learning — see the companion treatise on semi-/self-supervised paradigms.

## Exercises (continued)

7. **Support vectors.** For a 2-D linearly separable dataset, identify which points would be support vectors and explain why moving a non-support-vector point slightly does not change the SVM decision boundary.

8. **Kernel intuition.** Explain why an RBF kernel SVM can learn a circle-in-circle decision boundary that no linear classifier can represent, and what `σ` controls in that boundary's smoothness.

9. **Bias-variance experiment.** Using polynomial regression on `y = sin(x) + noise`, plot expected test error vs. degree `d` for `n ∈ {10, 100, 1000}`. Predict and verify where the minimum shifts.

10. **Calibration priority.** Two models have identical AUC = 0.85 but model A is calibrated and model B outputs probabilities squashed toward 0.5. A downstream system thresholds at `p = 0.7` to trigger human review. Which model is preferable and why?

## Practical workflow checklist

A disciplined supervised-learning workflow, distilled:

1. **Frame the problem**: define `X`, `Y`, loss, and deployment cost matrix before touching data.
2. **Split first**: hold out a test set; never let it influence any decision.
3. **Baseline**: train the simplest reasonable model (majority class, linear) to establish a floor.
4. **Preprocess inside CV**: fit scalers, encoders, imputers on training folds only.
5. **Tune with nested or careful CV**: inner loop for hyperparameters, outer loop for honest estimate.
6. **Evaluate on test once**: report the metric aligned with deployment cost.
7. **Calibrate if probabilities matter**: Platt/isotonic on held-out data.
8. **Document and monitor**: record data version, code version, and metric; monitor for drift post-deployment.

This sequence prevents the most common failure modes — leakage, adaptive overfitting to validation, and metric mismatch — that account for a large fraction of real-world ML projects failing to deliver value.
