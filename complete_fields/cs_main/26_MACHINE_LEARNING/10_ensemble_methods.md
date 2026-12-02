---
id: ensemble-methods
title: "Ensemble Methods: Bagging, Boosting, Stacking, and Random Forests"
domain: machine_learning
subdomain: ensembles
abstract: "A comprehensive treatise on ensemble learning: bagging (random forests), boosting (AdaBoost, gradient boosting, XGBoost), stacking, and the theoretical foundations of combining multiple models."
keywords: ["ensemble methods", "random forest", "gradient boosting", "XGBoost", "AdaBoost", "bagging", "stacking"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning, 2nd ed. Springer."
  - "Friedman, J. H. (2001). Greedy function approximation: a gradient boosting machine. Annals of Statistics, 29(5), 1189–1232."
  - "Chen, T. & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. KDD 2016."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/10_ensemble_methods.md
document_type: document
last_reviewed: 2026-11-25
---

# Ensemble Methods


## Why ensembles work

Ensemble methods combine multiple models to improve performance over any single model. The intuition: if individual models make different errors, combining them can cancel out errors. Formally, ensemble reduces **variance** (bagging) or **bias** (boosting) or both.

**Bias-variance decomposition**: For squared error loss, `E[(y-f̂)²] = Bias² + Variance + σ²`. Ensembles:
- **Bagging**: reduces variance by averaging over bootstrap samples.
- **Boosting**: reduces bias by sequentially fitting residuals.
- **Stacking**: learns optimal combination of base learners.

## Bagging (Bootstrap Aggregating)

**Breiman (1996)**: Train multiple models on bootstrap samples (sampling with replacement), average predictions.

### Algorithm

1. For `b = 1` to `B`:
   - Sample bootstrap dataset `D_b` from training data (with replacement)
   - Train model `f_b` on `D_b`
   - For classification, use majority vote; for regression, average predictions

### Random Forest

**Random Forests** (Breiman, 2001) extend bagging with feature randomness:

- Build decision trees on bootstrap samples.
- At each node, consider only random subset of `m ≈ √p` features for splitting (classification) or `m ≈ p/3` (regression).
- Trees are grown deep (no pruning) to maximize variance reduction.

Properties:
- Reduces variance through bagging + feature randomness
- Handles high-dimensional data well
- Provides feature importance (mean decrease in impurity)
- Robust to outliers, missing data (via surrogate splits)
- `O(B·n·log n)` training, parallelizable
- Out-of-bag (OOB) error estimate: each tree predicts on ~37% of data not in its bootstrap sample

**Extremely Randomized Trees (ExtraTrees)**: randomize both bootstrap sample and split thresholds — faster, sometimes better.

## Boosting

Boosting sequentially combines weak learners, each focusing on errors of previous ones.

### AdaBoost

**Adaptive Boosting** (Freund & Schapire, 1995):

1. Initialize weights `w_i = 1/n`
2. For `t = 1` to `T`:
   - Train weak learner on weighted data
   - Compute error `ε_t`
   - Compute learner weight `α_t = ½ log((1-ε_t)/ε_t)`
   - Update sample weights: `w_i ← w_i exp(-α_t y_i h_t(x_i))` — misclassified get higher weight
3. Final classifier: weighted majority vote

Works with any weak learner (decision stumps often used). Theoretical guarantee: training error decreases exponentially if weak learners slightly better than random.

### Gradient Boosting

**Gradient Boosting Machines (GBM)** (Friedman, 2001): generalizes boosting to arbitrary differentiable loss functions.

Model additive ensemble: `F(x) = Σ_{m=1}^M γ_m h_m(x)` where `h_m` are weak learners (usually trees).

At each iteration, fit tree to negative gradient (pseudo-residuals):

```
h_m ≈ argmin_h Σ_i [ -∂L(y_i, F(x_i))/∂F(x_i) - h(x_i) ]²
```

Then update `F ← F + ν·h_m` where `ν` is learning rate (shrinkage).

Loss functions: squared error (regression), logistic loss (classification), Poisson, quantile, custom.

### XGBoost

**XGBoost** (Chen & Guestrin, 2016): scalable gradient boosting with:

- **Regularization**: `Ω(f) = γT + λ||w||²` where T = number of leaves — prevents overfitting.
- **Second-order approximation**: uses Hessian for better step sizes.
- **Sparsity-aware**: handles missing values, sparse data.
- **Parallelization**: column subsampling, histogram-based splitting.
- **Weighted quantile sketch**: efficient approximate split finding.

XGBoost dominated Kaggle competitions 2014-2019; still widely used.

### LightGBM

**LightGBM** (Ke et al., 2017): faster gradient boosting with:

- **Histogram-based splitting**: bin continuous features, faster split finding.
- **Leaf-wise growth**: grow tree by leaf with max loss reduction (vs. level-wise).
- **GOSS** (Gradient-based One-Side Sampling): focus on high-gradient samples.
- **EFB** (Exclusive Feature Bundling): bundle mutually exclusive features.

Faster than XGBoost on large datasets, slightly different regularization.

### CatBoost

**CatBoost** (Prokhorenkova et al., 2018): gradient boosting with:

- **Ordered boosting**: reduce prediction shift by using only previous samples.
- **Native categorical features**: no need for one-hot encoding.
- **Symmetric trees**: balanced trees for faster inference.

## Stacking (Stacked Generalization)

**Wolpert (1992)**: train multiple base learners, then train meta-learner on their predictions.

### Algorithm

1. Split data into training and holdout sets (or use cross-validation).
2. Train base learners on training data.
3. Get base learner predictions on holdout data.
4. Train meta-learner on holdout predictions (and possibly original features).
5. Final prediction: meta-learner applied to base learner predictions.

Advantages:
- Can combine heterogeneous models (e.g., SVM + random forest + neural net).
- Meta-learner learns optimal combination weights.
- Often outperforms individual models and simple ensembles.

Disadvantages:
- More complex, risk of overfitting meta-learner.
- Requires careful cross-validation to avoid leakage.

### Blending vs. Stacking

- **Blending**: holdout set for meta-learner (simpler, uses less data).
- **Stacking**: cross-validation for meta-learner training (uses all data, more robust).

## Other ensemble methods

### Voting

Combine predictions by majority vote (classification) or averaging (regression). Hard voting vs. soft voting (average probabilities).

### Bayesian model averaging

Weight models by posterior probability — principled but requires Bayesian framework.

### Mixture of experts

Gate network routes inputs to specialized expert networks. Used in deep learning (e.g., mixture of experts layers).

## Theoretical foundations

### Why bagging reduces variance

For bootstrap samples, `Var(f̄) ≈ Var(f)/B` if models uncorrelated. Feature randomness in random forests further decorrelates trees.

### Why boosting reduces bias

Each iteration fits residuals, progressively refining the model. The additive model can approximate complex functions.

### Ensemble diversity

Ensembles work best when base learners are diverse (different errors). Diversity sources: different algorithms, different data subsets, different feature subsets, different hyperparameters.

## Practical considerations

### When to use ensembles

- **Random forests**: general-purpose, robust, good baseline, handles mixed data types.
- **Gradient boosting**: structured/tabular data, often best accuracy, requires tuning.
- **Stacking**: when multiple model types available, want optimal combination.
- **Simple ensembles**: quick improvement over single model.

### Hyperparameter tuning

Key parameters:
- **Random forest**: n_estimators, max_depth, min_samples_split, max_features.
- **XGBoost**: learning_rate, max_depth, n_estimators, subsample, colsample_bytree, reg_alpha, reg_lambda.
- **LightGBM**: num_leaves, learning_rate, feature_fraction, bagging_fraction.

Use cross-validation or holdout for tuning.

### Interpretability

- **Random forests**: feature importance (mean decrease in impurity), partial dependence plots.
- **Gradient boosting**: SHAP values for feature importance, but less interpretable than single trees.
- **Stacking**: meta-learner weights show model importance.

## Applications

- **Kaggle competitions**: gradient boosting dominated 2014-2019.
- **Credit scoring**: random forests, gradient boosting.
- **Fraud detection**: ensemble methods handle imbalanced data well.
- **Medical diagnosis**: random forests for interpretability + accuracy.
- **Recommendation systems**: gradient boosting for ranking.
- **Any tabular data**: gradient boosting often state-of-the-art.

## References within the treatise

Breiman (1996) bagging; Breiman (2001) random forests; Freund & Schapire (1995) AdaBoost; Friedman (2001) gradient boosting; Chen & Guestrin (2016) XGBoost; Ke et al. (2017) LightGBM; Prokhorenkova et al. (2018) CatBoost; Wolpert (1992) stacking.

## Deriving the bias-variance decomposition

The decomposition quoted at the top of this treatise is worth deriving once, because it makes precise *why* bagging and boosting help.

Let `y = f(x) + ε` with `E[ε] = 0`, `Var(ε) = σ²`, and let `f̂` be an estimator trained on a random sample. Write `f̂(x) = E_D[f̂(x)] + (f̂(x) - E_D[f̂(x)])`, i.e., average prediction plus fluctuation. Then for squared error at a fixed `x`:

```
E_D[(y - f̂(x))²] = E_D[(f(x) + ε - f̂(x))²]
```

Expanding and using `E[ε] = 0`, `E[ε²] = σ²`, and independence of `ε` from the training data:

```
= (f(x) - E_D[f̂(x)])²            ← Bias²
+ E_D[(f̂(x) - E_D[f̂(x)])²]      ← Variance
+ σ²                             ← irreducible noise
```

The cross term vanishes because the noise is independent of the estimator's fluctuation. This is the whole story: **bias** measures how far the *average* learned function is from the truth (systematic error, reducible only by a richer hypothesis class), and **variance** measures how much the learned function wiggles when the training sample changes (reducible by averaging, stabilizing, or regularizing).

Averaging `B` independent predictors with the same bias and variance `σ_f²` gives `Var(f̄) = σ_f²/B`, while bias is unchanged — this is exactly the bagging argument. Boosting instead attacks bias: each new learner fits the negative gradient of the loss, so the additive ensemble `F_M = Σ γ_m h_m` approximates the steepest-descent path in function space toward the minimizer of the expected loss.

For classification with 0-1 loss the algebra is messier (the decomposition is not exact), but the qualitative picture — bias from wrong decision regions, variance from sensitivity to the sample — is unchanged.

## AdaBoost: a worked example

Consider a six-point binary problem with labels `y ∈ {-1, +1}`:

```
x1 = (0.0, 0.0) → -1    x4 = (1.0, 1.0) → +1    x6 = (3.0, 0.0) → -1
x2 = (0.2, 0.1) → -1    x5 = (3.0, 3.0) → +1
x3 = (0.1, 2.0) → +1
```

Point `x6` is the interesting one: it has a large first coordinate but a negative label, so any stump that splits purely on `x₁` will miss it.

**Round 1.** Initialize weights `w_i = 1/6`. The best first weak learner is the stump `h₁(x) = sign(x₁ + x₂ - 1.0)`. Evaluating: `x1` gives `sign(-1) = -1` (correct), `x2` gives `sign(-0.7) = -1` (correct), `x3` gives `sign(1.1) = +1` (correct), `x4` gives `sign(1) = +1` (correct), `x5` gives `sign(5) = +1` (correct), and `x6` gives `sign(2) = +1` — wrong, since `y₆ = -1`. Weighted error `ε₁ = 1/6 ≈ 0.167`.

Learner weight: `α₁ = ½ ln((1 - ε₁)/ε₁) = ½ ln(5) ≈ 0.805`.

Weight update `w_i ← w_i exp(-α₁ y_i h₁(x_i))`: correctly classified points have `y_i h₁(x_i) = +1`, so their weights shrink by `e^{-0.805} ≈ 0.447`; `x6` has `y₆ h₁(x₆) = -1`, so its weight grows by `e^{0.805} ≈ 2.24`. After normalization, the five easy points each carry weight ≈ 0.10 and `x6` carries ≈ 0.50 — the algorithm has quadrupled the importance of the one point it missed.

**Round 2.** With `x6` now dominant, the weak learner picks `h₂(x) = sign(x₂ - 0.5)`: all points with `x₂ < 0.5` (`x1, x2, x6`) are predicted `-1` and all others `+1`, which is correct on every point — `ε₂ = 0`. In practice `ε = 0` is handled by capping `α` or stopping; here the two-stump ensemble `H(x) = sign(α₁ h₁(x) + α₂ h₂(x))` separates all six points perfectly.

This illustrates the mechanism: **misclassified points get exponentially more weight**, forcing subsequent weak learners to correct them, while `α_t` gives more confident (lower-error) learners more voting power. The training-error bound `err_train ≤ exp(-2 Σ_t γ_t²)` where `γ_t = ½ - ε_t` shows that as long as each weak learner is slightly better than chance (`ε_t < ½`), the training error decays exponentially in `T` — a genuinely strong guarantee for such a simple algorithm.

## Gradient boosting derivation

Friedman's GBM frames boosting as functional gradient descent. We want `F` minimizing the expected loss `L(F) = E_{x,y}[ℓ(y, F(x))]`. Gradient descent in function space would take a step in the direction of the negative functional gradient `-E[∂ℓ/∂F]`. Since we can't represent arbitrary functions, we approximate the step with a weak learner `h` from a restricted class `H` (regression trees, typically depth 3–6).

At iteration `m`, the negative gradient evaluated on the training data is the vector of **pseudo-residuals**:

```
r_i = -∂ℓ(y_i, F_{m-1}(x_i)) / ∂F_{m-1}(x_i)
```

We fit `h_m ≈ argmin_{h∈H} Σ_i (r_i - h(x_i))²`, then update `F_m = F_{m-1} + ν h_m` with shrinkage `ν` (learning rate, typically 0.01–0.3). The shrinkage is crucial: without it the algorithm takes full Newton-like steps and overfits almost immediately; with small `ν` the ensemble makes many small corrections and generalizes much better.

For squared-error loss the pseudo-residuals are just `r_i = y_i - F_{m-1}(x_i)`, so GBM literally fits trees to residuals — the simplest case. For logistic loss `ℓ = log(1 + e^{-yF})`, the pseudo-residual is `r_i = y_i - p_i` where `p_i = σ(F(x_i))` is the current predicted probability — again a regression problem on probability residuals. This is why the same machinery handles regression and classification uniformly.

XGBoost refines this with a second-order Taylor expansion of the loss:

```
L^{(m)} ≈ Σ_i [ g_i h(x_i) + ½ h_i h(x_i)² ] + Ω(h)
```

where `g_i = ∂ℓ/∂F` and `h_i = ∂²ℓ/∂F²` are gradient and Hessian at the current prediction. Using curvature information gives better leaf weights (`w_j = -G_j/(H_j + λ)`) and a principled split-gain formula `Gain = ½ [G_L²/(H_L+λ) + G_R²/(H_R+λ) - (G_L+G_R)²/(H_L+H_R+λ)] - γ`. The regularizer `Ω(h) = γT + λ||w||²` penalizes tree size `T` and leaf weights `w`, which is why XGBoost needs far fewer trees than untuned GBM to reach the same validation error.

## Comparison table: when to use what

| Method | What it reduces | Base learner | Training cost | Best for |
|--------|----------------|--------------|---------------|----------|
| Bagging | Variance | Any unstable learner | Parallel `O(B·T)` | High-variance models, noisy data |
| Random forest | Variance | Deep decision trees | Parallel `O(B·n log n)` | Tabular data, mixed types, feature importance |
| ExtraTrees | Variance | Randomized trees | Faster than RF | Large data, speed-critical |
| AdaBoost | Bias (+ some variance) | Shallow trees/stumps | Sequential `O(T·n)` | Small data, interpretable boosting |
| GBM | Bias | Shallow regression trees | Sequential `O(T·n·d)` | Tabular regression/classification |
| XGBoost | Bias | Histogram trees | Parallel-ish `O(T·n·log d)` | Tabular, competitions, production |
| LightGBM | Bias | Leaf-wise trees | Very fast on large n | Millions of rows, high cardinality |
| CatBoost | Bias | Ordered symmetric trees | Moderate | Categorical-heavy data |
| Stacking | Both (learned combo) | Heterogeneous | Base + meta cost | Diverse model zoo available |

## Stacking in detail

The critical design decision in stacking is avoiding **leakage**: if the meta-learner is trained on predictions made on the same data used to train the base learners, it sees overly optimistic predictions and learns to trust them too much.

Two clean schemes:

- **K-fold stacking**: split data into `K` folds. For fold `k`, train each base learner on the other `K-1` folds and predict on fold `k`. After all folds, every training point has an out-of-fold prediction from every base learner — train the meta-learner on these. At test time, train each base learner on the full data and apply the meta-learner to their test predictions. This uses all data for both levels and is the standard approach.
- **Blending (holdout stacking)**: reserve e.g. 20% as a holdout. Train base learners on 80%, predict the holdout, train meta-learner on those predictions. Simpler and often nearly as good, but the holdout is unavailable for base-learner training and the meta-learner sees only ~20% of data.

Common meta-learners: logistic regression (robust default), a small gradient-boosted model, or even another stack level ("stacked stacking", rarely worth the complexity). A useful trick is to include the original features alongside base-learner predictions in the meta-learner input — this lets it correct systematic biases of the base learners, at the cost of some added variance.

## Ensemble diagnostics

Before deploying an ensemble, check:

- **OOB error (random forests)**: each tree predicts on the ~36.8% of samples absent from its bootstrap sample; averaging these gives a free test-error estimate that correlates well with cross-validation.
- **Learning curves vs. number of estimators**: for GBM, plot validation error against boosting rounds — it typically decreases then plateaus or rises; the optimum determines `n_estimators` given a fixed learning rate.
- **Diversity**: compute pairwise correlation of base-learner predictions or errors. Ensembles help most when members err on different examples; perfectly correlated members give no gain.
- **Calibration**: soft voting and GBM probabilities can be miscalibrated; apply Platt scaling or isotonic regression on held-out data when probabilities matter.

## Common pitfalls

- **Too many boosting rounds without shrinkage**: memorizes noise. Always pair `n_estimators` large with small `learning_rate` and early stopping on validation.
- **Ignoring feature subsampling**: XGBoost/LightGBM `colsample` and `subsample` row-sampling act as regularizers; disabling them usually hurts.
- **Stacking with a too-powerful meta-learner**: a deep network meta-learner overfits the out-of-fold predictions; logistic regression or shallow trees are safer.
- **Comparing ensembles unfairly**: gradient boosting's advantage is partly that it was tuned; give single models equal tuning budget before declaring victory.
- **Probability calibration**: majority-vote classifiers output votes, not probabilities; use soft voting or calibrate before thresholding.

## Exercises

1. Derive the AdaBoost weight update `α_t = ½ ln((1-ε_t)/ε_t)` by minimizing the exponential loss `Σ_i exp(-α y_i h_t(x_i))` over `α` for a fixed weak learner.
2. Show that if all `B` base learners are unbiased with variance `σ²` and pairwise correlation `ρ`, then `Var(f̄) = σ²(ρ + (1-ρ)/B)`. What does this imply about the value of diversity vs. more members?
3. For squared-error loss, verify that the negative gradient of `½(y - F(x))²` with respect to `F(x)` is `y - F(x)`, confirming that GBM fits residuals.
4. Implement a minimal gradient boosting regressor with depth-1 trees (decision stumps) and learning rate 0.1 on a 1-D dataset; plot train and validation error versus iteration.
5. Explain why random forest's `max_features = √p` works well: what happens to tree correlation and individual tree accuracy as `max_features` varies from 1 to `p`?
6. In a stacking setup with 5-fold CV, how many times must each base learner be trained, and how many training examples does the meta-learner see?

## Further reading

- Breiman, "Bagging Predictors" (Machine Learning, 1996) and "Random Forests" (Machine Learning, 2001) — the foundational papers.
- Freund & Schapire, "A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting" (1997) — AdaBoost theory.
- Friedman, "Greedy Function Approximation: A Gradient Boosting Machine" (Annals of Statistics, 2001).
- Hastie, Tibshirani & Friedman, *The Elements of Statistical Learning*, 2nd ed. — Chapter 10 covers boosting and additive trees; Chapter 15 covers random forests.
- Chen & Guestrin, "XGBoost" (KDD 2016); Ke et al., "LightGBM" (NeurIPS 2017); Prokhorenkova et al., "CatBoost" (NeurIPS 2018).
- Wolpert, "Stacked Generalization" (Neural Networks, 1992); Breiman, "Stacked Regressions" (Machine Learning, 1996).
