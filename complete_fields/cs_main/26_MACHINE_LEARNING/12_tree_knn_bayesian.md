---
id: tree-knn-bayesian
title: "Tree-Based Methods, k-Nearest Neighbors, and Bayesian Classifiers"
domain: machine_learning
subdomain: supervised
abstract: "A treatise on non-parametric and instance-based learning methods: decision trees (CART, ID3, C4.5), k-nearest neighbors, naive Bayes variants, and Bayesian networks for classification."
keywords: ["decision trees", "k-NN", "naive Bayes", "CART", "instance-based learning", "Bayesian classification"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning, 2nd ed. Springer."
  - "Murphy, K. P. (2012). Machine Learning: A Probabilistic Perspective. MIT Press."
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/12_tree_knn_bayesian.md
document_type: document
last_reviewed: 2026-11-25
---

# Tree-Based Methods, k-Nearest Neighbors, and Bayesian Classifiers

## Decision trees

### CART (Classification and Regression Trees)

Breiman et al. (1984): recursively partition feature space to minimize impurity.

**Splitting criterion**: At each node, choose feature and threshold minimizing weighted impurity of child nodes.

**Impurity measures**:
- **Gini index**: `G = 1 - Σ_k p_k²` where `p_k` = proportion of class k. Range [0, 1-1/K].
- **Entropy**: `H = -Σ_k p_k log(p_k)`. Information gain = entropy(parent) - weighted entropy(children).
- **Classification error**: `1 - max_k p_k` — less sensitive to class probabilities.

CART uses Gini; ID3/C4.5 use entropy.

**Algorithm**:
1. Start with all data at root
2. For each feature, find best split (threshold for continuous, subset for categorical)
3. Split data, recurse on children
4. Stop when: max depth reached, min samples, pure node, or no improving split

### Pruning

Trees overfit without constraints. Pruning reduces complexity:

- **Pre-pruning**: stop growing early (max depth, min samples, min impurity decrease).
- **Cost-complexity pruning** (CART): grow full tree, then prune branches that don't improve cost-complexity criterion `R_α(T) = R(T) + α|T|` where `R(T)` = misclassification cost, `|T|` = number of leaves, `α` = complexity parameter. Choose α via cross-validation.
- **Reduced-error pruning**: prune if validation error doesn't increase.

### ID3 and C4.5

Quinlan's algorithms for categorical features:
- **ID3**: uses information gain, no pruning, handles categorical only.
- **C4.5**: extends ID3 with continuous features (discretization), gain ratio (normalized information gain), missing value handling, pruning.

### Properties

- **Interpretability**: tree structure shows decision logic — highly interpretable for small trees.
- **Handles mixed data**: continuous and categorical features natively.
- **Nonlinear**: captures interactions automatically.
- **Axis-aligned splits**: can struggle with diagonal boundaries.
- **Instability**: small data changes → different trees (ensembles fix this).

## k-Nearest Neighbors (k-NN)

Instance-based learning: no training, just store data. Prediction = majority vote (classification) or average (regression) of k nearest neighbors.

### Algorithm

1. Store training data `(x_i, y_i)`
2. For new point `x`, find k nearest neighbors by distance
3. Predict: majority class or average target

### Distance metrics

- **Euclidean**: `d(x,y) = √Σ(x_j - y_j)²` — standard.
- **Manhattan**: `d(x,y) = Σ|x_j - y_j|` — robust to outliers.
- **Minkowski**: generalization `d = (Σ|x_j-y_j|^p)^(1/p)`.
- **Cosine**: for high-dimensional sparse data.
- **Mahalanobis**: accounts for covariance.

### Choosing k

- Small k: low bias, high variance (overfitting).
- Large k: high bias, low variance (underfitting).
- Optimal k via cross-validation.
- Rule of thumb: `k ≈ √n`.

### Properties

- **Simple**: no training, just store data.
- **Nonparametric**: makes no distributional assumptions.
- **Local**: decision boundary adapts locally.
- **Curse of dimensionality**: distances become less meaningful in high dimensions — k-NN degrades.
- **Computational cost**: prediction is `O(n·d)` per query; need efficient indexing (KD-trees, ball trees, LSH) for large datasets.
- **Sensitive to feature scaling**: standardize features.
- **Sensitive to irrelevant features**: feature selection helps.

### Weighted k-NN

Weight neighbors by distance: closer neighbors get more weight. `w_i = 1/d(x, x_i)^p` or Gaussian kernel.

## Naive Bayes

Generative classifier assuming feature independence given class:

```
p(y|x) ∝ p(y) Π_j p(x_j|y)
```

### Variants

- **Gaussian NB**: continuous features assumed Gaussian per class. Works best when features are roughly normal within each class; for skewed features, transform first or discretize.
- **Multinomial NB**: count data (word frequencies in text).
- **Bernoulli NB**: binary features (presence/absence), common in text classification with binary bag-of-words.
- **Categorical NB**: categorical features.

### Properties

- **Fast training**: just estimate parameters from data.
- **Handles high dimensions**: works well with many features (text classification).
- **Robust to irrelevant features**: independence assumption means irrelevant features don't hurt much.
- **Poor probability estimates**: independence assumption violated → overconfident probabilities (though ranking often correct).
- **Zero probability problem**: unseen feature values → zero probability. Laplace smoothing fixes.

### Despite independence assumption

Domingos & Pazzani (1997) showed naive Bayes works well even when independence assumption is violated — the decision boundary is often correct even if probabilities are wrong.

## Bayesian networks for classification

### Structure

Directed acyclic graph where nodes are variables, edges are dependencies. Class variable `Y` is child of feature variables `X_1,...,X_n`.

### Inference

Compute `p(y|x)` via variable elimination or belief propagation. Exact inference exponential in treewidth; approximate via sampling or variational methods.

### Advantages over naive Bayes

- Models dependencies between features (not just class-conditional independence).
- Can represent causal structure.
- Provides interpretable graphical model.

### Disadvantages

- Structure learning is hard (NP-hard).
- Inference can be expensive.
- Requires more data than naive Bayes.

## Other methods

### Prototype methods

- **Learning Vector Quantization (LVQ)**: learns prototypes for each class, classifies by nearest prototype.
- **Radial Basis Function networks**: centers + widths + output weights.

### Instance-based with prototypes

- **Condensed nearest neighbor**: store only boundary points.
- **Edited nearest neighbor**: remove noisy points.
- **CNN (Condensed Nearest Neighbor)**: iterative condensation.

## Ensemble connections

- **Random forests**: bagged decision trees — most popular ensemble.
- **Gradient boosting**: sequential trees — often best accuracy.
- **ExtraTrees**: randomized trees — faster, sometimes better.

## Practical considerations

### Feature preprocessing

- **Decision trees**: no scaling needed, handle mixed data.
- **k-NN**: standardization essential, feature selection important.
- **Naive Bayes**: no scaling, but categorical encoding needed.

### Hyperparameters

- **Trees**: max_depth, min_samples_split, min_samples_leaf, criterion.
- **k-NN**: k, distance metric, weights.
- **Naive Bayes**: smoothing parameter α.

### When to use what

- **Decision trees**: interpretability needed, mixed data types, small datasets.
- **k-NN**: simple baseline, local structure, small-medium datasets.
- **Naive Bayes**: text classification, very high dimensions, fast training.
- **Random forests**: general-purpose, robust, good baseline.
- **Gradient boosting**: structured data, best accuracy, requires tuning.

## References within the treatise

Breiman et al. (1984) CART; Quinlan (1986) ID3; Quinlan (1993) C4.5; Domingos & Pazzani (1997); Cover & Hart (1967) k-NN; Hastie, Tibshirani & Friedman (2009).

## Worked example: CART splitting by Gini

Suppose we have 10 samples at a node: 7 class-A and 3 class-B. The parent Gini impurity is

```
G(parent) = 1 - (0.7² + 0.3²) = 1 - 0.58 = 0.42
```

Consider a candidate split on feature `f` producing left child with 6 A / 1 B and right child with 1 A / 2 B:

```
G(left)  = 1 - ((6/7)² + (1/7)²) = 1 - (0.735 + 0.020) ≈ 0.245
G(right) = 1 - ((1/3)² + (2/3)²) = 1 - (0.111 + 0.444) ≈ 0.444
```

Weighted impurity: `(7/10)(0.245) + (3/10)(0.444) ≈ 0.171 + 0.133 = 0.304`. The impurity decrease is `0.42 - 0.304 = 0.116`. CART evaluates every candidate feature and threshold and picks the split with maximum decrease; ties are broken arbitrarily. For continuous features, candidate thresholds are typically the midpoints between consecutive sorted values of that feature present at the node — never values outside the observed range.

The same computation with entropy gives **information gain** `IG = H(parent) - Σ (n_child/n) H(child)`, which is what ID3/C4.5 optimize. Information gain has a known bias toward high-cardinality features (a feature with many distinct values can always find a split that isolates singletons); C4.5's **gain ratio** divides information gain by the split's intrinsic information `SI = -Σ (n_child/n) log(n_child/n)` to correct this.

## Why trees overfit and how pruning fixes it

A fully grown tree can reach 100% training accuracy by memorizing — each leaf may contain a single sample. The **cost-complexity** criterion `R_α(T) = R(T) + α|T|` makes the tradeoff explicit: `R(T)` is the misclassification (or impurity) cost, `|T|` is the number of terminal nodes, and `α` prices each additional leaf. For `α = 0` you keep the full tree; as `α → ∞` you get a single node. The pruning algorithm grows the full tree, then considers every internal node as a candidate collapse, producing a nested sequence of subtrees parameterized by `α`; cross-validation over `α` selects the subtree with best held-out error. This is more reliable than pre-pruning because the decision to prune uses the *whole* subtree's contribution, not just the local split.

A useful diagnostic: plot validation error versus tree depth. The curve typically drops as depth increases (real structure captured), reaches a minimum, then rises (memorization). The minimum often occurs well before the tree can memorize the data — trees need surprisingly little depth to capture most tabular structure, which is why `max_depth` 5–15 is common.

## k-NN: the curse of dimensionality quantified

k-NN's problem in high dimensions is not just that distances get large — it is that they get *uninformative*. Consider `n` points drawn uniformly in the unit cube `[0,1]^d`. The expected distance from a query point to its nearest neighbor scales roughly like `n^{-1/d}`. For fixed `n`, as `d` grows this distance approaches the typical distance between *any* two points (≈ `√(d/6)` for Euclidean distance in high dimensions). Concretely:

- `d = 2, n = 100`: nearest-neighbor distance ≈ 0.1 — small relative to the space.
- `d = 100, n = 100`: nearest-neighbor distance ≈ 0.63 of the way across — essentially random.
- To keep the same neighbor density in `d = 100` as in `d = 2` with `n = 100`, you would need `n' ≈ 100^{50}` points — astronomically impossible.

This is why k-NN works in low-dimensional spaces (images with good features, sensor data) and fails in raw high-dimensional spaces (pixels, bag-of-words). Feature selection, metric learning (NCA, LMNN), or learned embeddings restore locality before applying k-NN.

The **Cover–Hart bound** gives the theoretical limit: for any distribution, the asymptotic error of 1-NN is at most twice the Bayes error — and as `k → ∞` with `k/n → 0`, k-NN approaches the Bayes-optimal classifier. In practice finite `n` and high `d` keep us far from this regime.

## Naive Bayes worked example

Spam filtering is the canonical demonstration. Suppose a vocabulary of 4 words and we observe an email containing `{"free", "money"}` (word counts). Training statistics (with Laplace smoothing `α = 1` over vocabulary `V = 4` plus implicit classes):

```
P(spam) = 0.3,  P(not spam) = 0.7
P("free"|spam) = (50 + 1)/(1000 + 4) ≈ 0.0508
P("money"|spam) = (40 + 1)/(1000 + 4) ≈ 0.0409
P("free"|ham)  = (5 + 1)/(4000 + 4)   ≈ 0.0015
P("money"|ham) = (2 + 1)/(4000 + 4)   ≈ 0.00075
```

Posterior odds:

```
P(spam|x)/P(ham|x) = [P(spam)/P(ham)] · Π P(w|spam)/P(w|ham)
                  = (0.3/0.7) · (0.0508/0.0015) · (0.0409/0.00075)
                  ≈ 0.4286 · 33.9 · 54.5 ≈ 791
```

So `P(spam|x) ≈ 791/792 ≈ 99.9%`. Note the independence assumption made this *overconfident* — "free" and "money" are correlated in real spam — but the ranking is right, which is why NB works so well for text despite violated assumptions. Multinomial NB uses word counts directly; Bernoulli NB uses presence/absence; for TF-IDF-style continuous weights, Gaussian NB or a linear model is more appropriate.

## Bayesian networks: a concrete example

Consider diagnosing a disease `D` from symptoms `S` (fever) and test result `T`. A network `D → S`, `D → T` encodes that symptoms and tests are conditionally independent given the disease — a strictly richer model than naive Bayes only if we allow, say, `S → T` (fever affects test accuracy) or correlated symptoms.

Inference uses **variable elimination**: to compute `P(D | S=s, T=t)`, enumerate over all joint configurations consistent with evidence, weighting by the product of local conditionals `P(D)P(S|D)P(T|S,D)`. The cost is exponential in the treewidth of the moralized graph — for this tiny network it's trivial, but for hundreds of variables exact inference is impossible and we use junction-tree approximations, sampling (Gibbs), or variational methods.

**Structure learning** — finding the graph from data — is the harder problem: the space of DAGs is super-exponential in `n`, score-based search (BIC/MDL) is NP-hard in general, and constraint-based methods (PC algorithm) are sensitive to finite-sample independence tests. In practice Bayesian networks are mostly used with hand-specified structure from domain knowledge. When structure must be learned, score-based search with a BIC penalty and hill-climbing or simulated-annealing moves is the standard approach, though results should be validated against domain constraints since many DAGs can encode the same joint distribution.

## Comparison table

| Method | Training | Prediction | Handles nonlinearity | Handles mixed types | Needs scaling | Best for |
|--------|----------|------------|---------------------|--------------------|---------------|----------|
| Decision tree | `O(n log n · p)` | `O(depth)` | Yes (axis-aligned) | Yes | No | Interpretability, small data |
| k-NN | `O(1)` (lazy) | `O(n·d)` or indexed | Yes (local) | After encoding | Yes | Low-dim, local structure |
| Naive Bayes | `O(n·p)` | `O(p)` | Limited | Via variants | No | Text, high-dim sparse |
| Bayesian net | Structure + CPTs | Inference-dependent | Via structure | Yes | No | Causal/structured domains |
| LVQ/prototypes | Moderate | `O(#prototypes·d)` | Limited | After encoding | Yes | Prototype-based tasks |

## Pseudocode: k-NN with a KD-tree

```
Build(X):
    if |X| ≤ leaf_size: store points, return leaf
    choose split dimension j = argmax spread of X
    choose split value v = median of X[:, j]
    left  = Build({x : x_j ≤ v})
    right = Build({x : x_j > v})
    return node(j, v, left, right)

Query(node, q, k):
    descend to leaf containing q; collect candidate points
    maintain max-heap H of k best (distance, label)
    backtrack: for each ancestor, if |q_j - v| < current k-th distance,
        explore the other subtree
    return H
```

The pruning rule `|q_j - v| < d_k` is what makes KD-trees sublinear in practice: entire subtrees whose splitting plane is farther than the current k-th nearest distance cannot contain a closer point. Worst case is still `O(n)`, but on low-dimensional data the expected query is `O(log n)`. In high dimensions the pruning rarely fires and KD-trees degrade to linear scan — ball trees and locality-sensitive hashing are the usual fallbacks.

## Missing data and mixed types

Real datasets rarely arrive clean, and each method handles messiness differently:

- **Decision trees** handle missing values natively in some implementations: at prediction time, route the sample down the branch where most training samples with missing values went (surrogate splits in CART). Categorical features are handled by subset splits (`f ∈ {a, c}`) rather than thresholds.
- **k-NN** cannot tolerate missing values — every distance computation needs complete vectors. Imputation (mean, median, or model-based) is required, and the choice of imputation materially affects neighbor rankings.
- **Naive Bayes** handles missing values elegantly: simply omit the missing feature's likelihood term from the product — the independence assumption makes this exact under the model.

For mixed data types (continuous + categorical), trees are the natural choice since they split on each type natively. k-NN requires encoding categoricals (one-hot, target encoding, or learned embeddings) and rescaling; naive Bayes needs per-type likelihood models (Gaussian for continuous, categorical/multinomial for discrete).

## Choosing k and distance metrics for k-NN

The choice of `k` interacts with the distance metric and the data's intrinsic dimensionality:

- **Odd `k`** avoids ties in binary classification; `k = 1` gives a piecewise-constant (Voronoi) boundary that memorizes noise, while large `k` smooths the boundary toward the class prior.
- **Distance-weighted k-NN** (`w_i = 1/d_i^p` or Gaussian `exp(-d_i²/2σ²)`) typically beats uniform voting because it respects the locality assumption — neighbors at distance 0.1 should count far more than neighbors at distance 0.9.
- **Metric learning**: rather than fixing Euclidean distance, learn a Mahalanobis metric `d_M(x,z) = √((x-z)ᵀM(x-z))` where `M` is positive semidefinite — NCA and LMNN optimize this for classification. A learned metric can effectively perform supervised feature weighting.
- **Local scaling**: self-tuning k-NN (Zelnik-Manor & Perona) sets each point's neighborhood radius by its distance to its k-th neighbor, handling varying density.

A practical heuristic: choose `k` by cross-validation over a logarithmic grid `{1, 3, 5, 10, 20, 50}`, and always standardize features first — on unscaled data Euclidean distance is dominated by whichever feature has the largest units. When classes have very different sizes, consider class-weighted voting or choosing `k` per class neighborhood rather than a single global `k`.

## Exercises

1. Compute the Gini impurity decrease for a candidate split producing children with class distributions (5A/0B) and (0A/5B) from a parent of (5A/5B). Compare with the entropy information gain.
2. For the spam example, recompute the posterior odds if the email also contains `"lottery"` with `P("lottery"|spam) = 0.02`, `P("lottery"|ham) = 0.001`. Why might the independence assumption be especially harmful here?
3. Explain why k-NN's Cover–Hart bound requires `k/n → 0` and `k → ∞` simultaneously, and why this is unreachable in finite samples.
4. A decision tree achieves 100% training accuracy but 60% test accuracy. Describe two different pruning strategies and predict which produces the better test accuracy and why.
5. Implement k-NN with a brute-force scan and a KD-tree on a 2-D dataset; measure query times as dimension increases from 2 to 50.
6. In a Bayesian network `A → B → C`, write the joint factorization and show how variable elimination computes `P(C | A=a)`.

## Further reading

- Breiman, Friedman, Olshen & Stone, *Classification and Regression Trees* (1984) — the CART monograph.
- Quinlan, *C4.5: Programs for Machine Learning* (1993) — the classic decision-tree text.
- Cover & Hart, "Nearest Neighbor Pattern Classification" (IEEE Trans. IT, 1967) — the original k-NN paper and error bounds.
- Domingos & Pazzani, "Beyond Independence: Conditions for the Optimality of the Simple Bayesian Classifier" (Machine Learning, 1997).
- Murphy, *Machine Learning: A Probabilistic Perspective* (MIT Press, 2012) — chapters on graphical models and naive Bayes.
- Hastie, Tibshirani & Friedman, *The Elements of Statistical Learning* — Chapters 9 (trees), 13 (prototype methods).
