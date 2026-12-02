---
id: feature-selection
title: "Feature Selection: Filter, Wrapper, and Embedded Methods"
domain: machine_learning
subdomain: preprocessing
abstract: "A treatise on feature selection techniques: filter methods (statistical tests), wrapper methods (model-based), embedded methods (regularization), and practical considerations for high-dimensional data."
keywords: ["feature selection", "filter methods", "wrapper methods", "embedded methods", "L1 regularization", "mutual information", "curse of dimensionality"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Guyon, I. & Elisseeff, A. (2003). An introduction to variable and feature selection. Journal of Machine Learning Research, 3, 1157–1182."
  - "Liu, H. & Motoda, H. (eds.) (2007). Computational Methods of Feature Selection. CRC Press."
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/13_feature_selection.md
document_type: document
last_reviewed: 2026-11-25
---

# Feature Selection







## Why select features?

High-dimensional data suffers from the **curse of dimensionality**: distances become less meaningful, data becomes sparse, and many algorithms degrade. Feature selection removes irrelevant or redundant features to:

- **Improve accuracy**: remove noise, reduce overfitting.
- **Speed up training**: fewer features = faster computation.
- **Improve interpretability**: fewer features = simpler models.
- **Reduce storage**: less memory needed.
- **Avoid multicollinearity**: remove correlated features.

## Three paradigms

### Filter methods

Select features based on statistical properties, independent of the learning algorithm.

#### Univariate statistical tests

- **Correlation**: remove features highly correlated with target or each other.
- **Mutual information**: `I(X;Y) = Σ p(x,y) log(p(x,y)/(p(x)p(y)))` — measures dependency without linearity assumption.
- **Chi-squared test**: for categorical features, test independence from target.
- **ANOVA F-test**: for continuous features, test mean differences across classes.
- **Information gain**: entropy reduction from feature.

**Advantages**: fast, model-agnostic, good for high-dimensional data.
**Disadvantages**: ignores feature interactions, may select redundant features.

#### Multivariate filter methods

- **Minimum Redundancy Maximum Relevance (mRMR)**: select features maximizing relevance to target while minimizing redundancy among features.
- **Relief algorithms**: weight features by ability to distinguish similar/dissimilar instances.
- **mRMR variants**: FIRM, CMIM.

### Wrapper methods

Use the learning algorithm itself to evaluate feature subsets.

#### Exhaustive search

Try all `2^p` subsets — infeasible for `p > 30`.

#### Greedy search

- **Forward selection**: start with no features, add best feature iteratively.
- **Backward elimination**: start with all features, remove worst iteratively.
- **Stepwise selection**: combination of forward/backward.

**Advantages**: accounts for feature interactions, directly optimizes model performance.
**Disadvantages**: computationally expensive (`O(p²)` model fits for forward selection), risk of overfitting to validation set.

#### Other wrapper methods

- **Genetic algorithms**: evolve feature subsets.
- **Simulated annealing**: probabilistic subset search.
- **Recursive Feature Elimination (RFE)**: iteratively remove least important features based on model weights.

### Embedded methods

Feature selection built into the learning algorithm.

#### L1 regularization (Lasso)

`min ||y - Xw||² + λ||w||₁` — L1 penalty forces some coefficients to zero, performing feature selection automatically.

**Advantages**: fast, handles high-dimensional data, built into many algorithms.
**Disadvantages**: may select too many/few features depending on λ, unstable with correlated features.

#### Tree-based importance

- **Random forests**: mean decrease in impurity (MDI) or permutation importance.
- **Gradient boosting**: feature importance from split gains.
- **ExtraTrees**: similar to random forests.

**Advantages**: captures nonlinear relationships, interactions.
**Disadvantages**: biased toward high-cardinality features, correlated features share importance.

#### Other embedded methods

- **Elastic net**: combines L1 and L2, better with correlated features.
- **Group lasso**: selects groups of features together.
- **Sparse SVM**: L1 penalty on weights.
- **LARS/Lasso path**: efficient computation of entire regularization path.

## Dimensionality reduction vs. feature selection

| Aspect | Feature Selection | Dimensionality Reduction |
|--------|-------------------|-------------------------|
| Output | Subset of original features | New transformed features |
| Interpretability | High (original features) | Low (linear combinations) |
| Feature interactions | Can capture (wrapper/embedded) | Captures via transformation |
| Sparsity | Yes (L1, trees) | No (PCA dense) |
| Computation | Moderate | Fast for linear methods |

## Practical considerations

### When to use what

- **Filter methods**: very high-dimensional data (`p > n`), need speed, exploratory analysis.
- **Wrapper methods**: moderate dimensions (`p < 100`), want best accuracy, can afford computation.
- **Embedded methods**: default choice, good balance of speed and accuracy.
- **L1 regularization**: linear models, need sparsity.
- **Tree importance**: tree-based models, nonlinear relationships.

### Stability

Feature selection can be unstable: small data changes → different selected features. Solutions:

- **Stability selection**: run selection on bootstrap samples, keep features selected frequently.
- **Ensemble feature selection**: combine results from multiple methods.
- **Cross-validation**: evaluate stability across folds.

### Evaluation

How to know if feature selection helped?

- **Cross-validation**: compare model performance with/without selection.
- **Learning curves**: does performance improve with more features?
- **Permutation importance**: on held-out data, permute features and measure performance drop.
- **Stability**: do selected features persist across resamples?

### Common pitfalls

- **Data leakage**: selecting features on full dataset before splitting → optimistic bias. Always select on training data only.
- **Overfitting to validation**: wrapper methods can overfit if too many subsets tried.
- **Ignoring interactions**: filter methods miss feature interactions.
- **Correlated features**: L1 picks one arbitrarily; use elastic net or group methods.

## Advanced topics

### Feature construction

Sometimes better than selection: create new features from existing ones.

- **Polynomial features**: `x_i x_j` interactions.
- **Domain-specific**: ratios, differences, aggregates.
- **Automated**: symbolic regression, genetic programming.

### Multi-view feature selection

When data has multiple views (e.g., image + text), select features per view or jointly.

### Streaming/online feature selection

For streaming data, select features incrementally without storing all data.

## Applications

- **Bioinformatics**: gene selection from microarray data (thousands of genes, few samples).
- **Text classification**: feature selection from vocabulary (millions of words).
- **Image classification**: feature selection from pixels or deep features.
- **Finance**: factor selection for portfolio optimization.
- **Any high-dimensional problem**: genomics, fMRI, recommendation systems.

## References within the treatise

Guyon & Elisseeff (2003); Liu & Motoda (2007); Tibshirani (1996) lasso; Breiman (2001) random forests; Kursa & Rudnicki (2010) feature selection with R.

## Filter methods in detail

### Chi-squared test for categorical features

For a categorical feature `X` and categorical target `Y`, the chi-squared statistic measures dependence:

```
χ² = Σ_{i,j} (O_ij - E_ij)² / E_ij
```

where `O_ij` is the observed count in cell `(i,j)` of the contingency table and `E_ij = (row total × column total) / n`. Under the null hypothesis of independence, `χ²` follows a chi-squared distribution with `(r-1)(c-1)` degrees of freedom; small p-values indicate dependence. The test requires sufficient expected counts (rule of thumb: `E_ij ≥ 5`) — sparse contingency tables violate this and inflate the statistic.

### ANOVA F-test for continuous features

For a continuous feature and a `K`-class target, one-way ANOVA tests whether class means differ:

```
F = (SS_between / (K-1)) / (SS_within / (n-K))
```

where `SS_between = Σ_k n_k (μ_k - μ)²` and `SS_within = Σ_k Σ_{i∈k} (x_i - μ_k)²`. A large `F` means the feature separates classes better than within-class noise. ANOVA assumes approximately Gaussian within-class distributions and equal variances; for skewed or heteroscedastic features the Kruskal–Wallis test (rank-based) is the nonparametric alternative.

### Mutual information

`I(X;Y) = H(Y) - H(Y|X)` measures how much knowing `X` reduces uncertainty about `Y`, in bits (or nats). Unlike correlation it captures nonlinear dependence: `X` and `Y = X²` on symmetric data have zero correlation but high mutual information. For continuous features, discretize first (equal-width or quantile bins) or use k-NN entropy estimators (Kraskov et al.).

### Minimum Redundancy Maximum Relevance (mRMR)

The central idea of multivariate filtering: a good feature set should have high relevance to the target *and* low redundancy among members. mRMR greedily selects features maximizing

```
J = (1/|S|) Σ_{x_i ∈ S} I(x_i; Y)  -  (1/|S|²) Σ_{x_i, x_j ∈ S} I(x_i; x_j)
```

or its pairwise-greedy approximation `max_x [I(x;Y) - (1/|S|) Σ_{s∈S} I(x;s)]`. The first term rewards target relevance; the second penalizes features redundant with already-selected ones. This directly addresses the filter method's main weakness — univariate tests happily select ten copies of the same signal.

## Wrapper methods in detail

### Forward selection pseudocode

```
S ← ∅
repeat:
    best_score ← -∞; best_f ← none
    for each f ∉ S:
        score ← CV_score(model trained on S ∪ {f})
        if score > best_score: best_score, best_f ← score, f
    if improvement < threshold: break
    S ← S ∪ {best_f}
until |S| = p or no improvement
return S
```

Each iteration requires `p - |S|` model fits × `k` CV folds, so forward selection costs `O(p²·k·T_fit)` — for `p = 1000` features this is usually prohibitive, which is why wrappers are reserved for moderate `p` or small model classes.

### Backward elimination vs. forward selection

Backward elimination starts from all `p` features and removes the least damaging one. It is preferable when most features are relevant (keeps more information early) but costs more when `p` is large. Forward selection is better when few features matter. A hybrid — start with a filter-reduced candidate set, then wrapper-search within it — is the standard practical compromise.

### RFE and embedded wrappers

Recursive Feature Elimination fits the model, ranks features by importance (e.g., `|w_j|` for linear models, impurity decrease for trees), removes the bottom fraction, and repeats until the desired count. It is technically an embedded method that behaves like a wrapper because it calls the model repeatedly. sklearn's `RFECV` automates the cross-validated version.

## Embedded methods in detail

### The L1 geometry

Why does L1 produce sparsity while L2 doesn't? The constraint `||w||₁ ≤ t` is a diamond (cross-polytope) in weight space; the likelihood contour is typically smooth and convex. The diamond's corners lie on the coordinate axes, so the optimum frequently lands exactly on an axis — `w_j = 0`. The L2 ball is a sphere with no corners, so the optimum is generically interior. This geometric argument explains why L1 gives sparse solutions and L2 gives shrunk-but-dense ones.

### LARS and the Lasso path

Least Angle Regression computes the entire regularization path efficiently: as `λ` decreases from `∞`, features enter the active set one at a time at points where they become correlated with the residual. The Lasso path is piecewise linear in `λ`, so `LARS-lasso` produces all `p+1` solutions in `O(p·n)` operations — orders of magnitude faster than refitting for each `λ`. This makes it trivial to plot the full regularization path and pick `λ` by cross-validation.

### Group lasso and structured sparsity

When features come in natural groups (gene pathways, one-hot blocks of a categorical variable, sensor channels), the group lasso penalty `λ Σ_g ||w_g||₂` zeros out *entire groups* — selecting groups rather than individual features. The overlapping group lasso and sparse group lasso extend this to allow within-group sparsity. This matters because one-hot encoded categoricals should be selected or dropped together; penalizing them individually produces incoherent models.

### Tree importance caveats

Mean Decrease in Impurity (MDI) counts how often a feature is used in splits weighted by impurity decrease — but it is biased: features with many distinct values (or high cardinality) get more split opportunities and inflated importance. **Permutation importance** fixes this by shuffling each feature on held-out data and measuring the accuracy drop — it is model-agnostic and unbiased by cardinality, though it costs one prediction pass per feature. For correlated features, importance is *shared* — two identical features each get half the credit — so interpret importance as "this group of features matters," not "this exact column."

## Stability selection

Single-run feature selection is unstable: bootstrap or subsample the data, rerun selection, and the selected set changes. **Stability selection** (Meinshausen & Bühlmann, 2010) formalizes this: run a base selector (e.g., Lasso with a fixed `λ` threshold) on `B` subsamples of size `n/2`, compute selection frequencies `Π_j = P(j ∈ Ŝ)`, and keep features with `Π_j ≥ π_thr` (typically 0.6–0.9). Under mild conditions this controls the expected number of false selections regardless of `p` — a finite-sample guarantee that single-run selection lacks. It is more expensive (B selector runs) but produces dramatically more reliable feature sets, which is why it is the recommended default when the selected set itself will be reported or deployed.

## Filter vs. wrapper vs. embedded: decision guide

| Criterion | Filter | Wrapper | Embedded |
|-----------|--------|---------|----------|
| Speed | Fastest (`O(np)`) | Slow (`O(p²·k·T)`) | Fast (single fit) |
| Interactions | Missed | Captured | Partially captured |
| Overfitting risk | Low | High (search over subsets) | Low–moderate |
| Model-specific | No | Yes | Yes |
| Best `p` regime | `p ≫ n` | `p < ~100` | Any |
| Interpretability of selection | Statistical scores | CV performance | Coefficients/importance |
| Stability | Moderate | Low | Moderate |

Rule of thumb: use filters for exploration and ultra-high-dimensional screening, embedded methods (L1, tree importance, elastic net) as the default, and wrappers only when `p` is small enough to afford the search and the accuracy gain justifies it.

## Common pitfalls (expanded)

- **Leakage through the target**: computing feature statistics (means, variances, target encodings) on the full dataset before splitting leaks label information into the features. Always fit preprocessing inside each CV fold.
- **Selection bias in reporting**: if you try 5 selection methods and report the best, your estimate is biased; pre-register the method or correct for multiple comparisons.
- **Redundant features surviving filters**: univariate tests select correlated duplicates; use mRMR or cluster-then-select to deduplicate.
- **Forgetting the null case**: sometimes the best "selection" is no selection — regularization already handles irrelevant features; explicit selection adds variance without gain.
- **Selection on the test set**: never use test performance to choose features; that is training on the test set.

## Worked example: comparing filter scores

Consider 100 samples, binary target balanced 50/50, and three candidate features:

- `f1`: continuous, class means `μ_A = 0.0, μ_B = 2.0`, within-class σ = 0.5 → very large ANOVA F.
- `f2`: continuous, `μ_A = 0.0, μ_B = 0.2`, σ = 1.0 → small F, weak signal.
- `f3`: binary, `P(f3=1|A) = 0.9, P(f3=1|B) = 0.5` → moderate chi-squared dependence.

Univariate tests rank `f1` first by a wide margin, `f3` second, `f2` last — reasonable. But suppose `f3` is actually a deterministic copy of `f1` discretized at the median. Both univariate tests rank them highly, yet selecting both adds nothing: mRMR would pick `f1`, then penalize `f3` for its high `I(f3; f1)` redundancy and move on to a genuinely different feature. This is the canonical illustration of why multivariate criteria exist.

Now suppose `f2` is useless alone but is the interaction partner of `f4` (`f4 = f2²`): neither `f2` nor `f4` shows strong marginal dependence, but together they separate the classes (e.g., `f4` large for class A, small for class B regardless of `f2`'s sign). Every univariate filter misses this pair; only wrapper or embedded methods that evaluate subsets can find it. This is the fundamental limitation of filters and the reason interaction-aware selection matters for tabular data with engineered features.

## Evaluating whether selection helped

The honest evaluation is a controlled comparison: train the same model with (a) all features, (b) filter-selected features, (c) wrapper-selected features, each inside the same cross-validation loop, and compare mean CV scores with standard errors. Selection that improves CV accuracy by less than ~1 standard error is probably noise. Also report the *stability* of the selected set across folds — a method that picks different features every fold is fitting noise even if mean accuracy looks fine.

For interpretability-driven selection (e.g., clinical biomarker discovery), statistical significance of the selected set matters more than CV accuracy: use stability selection's error bounds or bootstrap the selection procedure and report confidence intervals on selection frequency. A selected set that changes substantially when 10% of the data is resampled should be reported as unstable, not as a definitive biomarker panel.

## Domain-specific considerations

- **Genomics**: `p ≫ n` is the norm (20k genes, tens of samples). Univariate filters + stability selection dominate; pathway-informed group methods incorporate biological structure.
- **Text**: vocabulary sizes of 10⁴–10⁶ make wrappers impossible; TF-IDF + chi-square or information gain is standard. Feature *construction* (n-grams, embeddings) often beats selection.
- **Images**: raw pixels are rarely selected directly — deep features or embeddings reduce `p` first, then selection applies to the embedding dimensions.
- **Finance**: factor selection for portfolio models benefits from economic priors; pure data-driven selection tends to overfit regime changes.
- **Recommender systems**: selection is usually implicit — matrix factorization learns which latent factors matter.
- **Time series**: feature selection must respect temporal order — compute statistics on training windows only and avoid look-ahead leakage from future values.
- **Reinforcement learning**: state features are chosen by the agent's representation; selection is usually implicit in the state encoding rather than a preprocessing step.

## Exercises

1. Compute the chi-squared statistic for a 2×2 contingency table with counts `[[30, 10], [5, 15]]` and determine whether the feature is dependent on the target at `α = 0.05` (df = 1, critical value ≈ 3.84).
2. For the Lasso path, explain why features enter the active set in order of their absolute correlation with the residual, and what happens when two features are exactly correlated.
3. Implement forward selection with 3-fold CV on a dataset with 10 features; count the total number of model fits.
4. Explain why permutation importance is preferred over MDI for random forests when features have different numbers of distinct values.
5. A bioinformatics dataset has `p = 20,000` genes and `n = 100` samples. Design a feature-selection pipeline that is computationally feasible and statistically defensible.
6. Run stability selection with Lasso on a synthetic dataset where only 5 of 50 features are truly relevant; report the selection frequencies and the resulting false discovery behavior.

## Further reading

- Guyon & Elisseeff, "An Introduction to Variable and Selection" (JMLR, 2003) — the standard survey.
- Tibshirani, "Regression Shrinkage and Selection via the Lasso" (JRSS-B, 1996) — the original lasso paper.
- Meinshausen & Bühlmann, "Stability Selection" (JRSS-B, 2010) — finite-sample error control.
- Kraskov, Stögbauer & Grassberger, "Estimating Mutual Information" (PRL, 2004) — k-NN MI estimation.
- Liu & Motoda (eds.), *Computational Methods of Feature Selection* (CRC Press, 2007).
- Hastie, Tibshirani & Friedman, *The Elements of Statistical Learning*, Chapter 3 — regularization and subset selection.
