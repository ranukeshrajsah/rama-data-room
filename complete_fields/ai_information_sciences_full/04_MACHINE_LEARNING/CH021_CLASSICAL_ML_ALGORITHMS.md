---
domain_id: AIIS-04-021
title: "Classical Machine Learning Algorithms: A Deep Dive into Trees, Ensembles, SVMs, Gaussian Processes, and Sequence Models"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div04rem-05
keywords: [decision trees, random forests, gradient boosting, XGBoost, LightGBM, support vector machines, kernel methods, Gaussian processes, hidden Markov models, naive Bayes, k-nearest neighbors]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/04_MACHINE_LEARNING/CH021_CLASSICAL_ML_ALGORITHMS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Classical Machine Learning Algorithms: A Deep Dive into Trees, Ensembles, SVMs, Gaussian Processes, and Sequence Models

## Abstract

Chapter 017 surveyed the supervised-learning algorithm zoo at a level sufficient for model selection. This chapter goes deeper into the algorithms that still dominate production systems and classical statistical learning: decision trees and their ensemble descendants (random forests, gradient boosting machines including XGBoost, LightGBM, and CatBoost), support vector machines and the kernel method, Gaussian process regression and classification, hidden Markov models and other probabilistic sequence models, and the simple-but-indispensable baselines (naive Bayes, k-nearest neighbors, linear models). For each algorithm the chapter provides the precise mathematical formulation, representative training algorithms with pseudocode, computational complexity, hyperparameter semantics, documented failure modes, and comparative evidence about when each family wins—most notably the empirical fact that gradient-boosted trees remain state-of-the-art on tabular data while neural networks dominate unstructured domains. The chapter closes with open problems: tabular deep learning, calibrated uncertainty from classical models, and hybrid symbolic–statistical pipelines.

## Keywords

classical machine learning, decision trees, random forests, gradient boosting, XGBoost, LightGBM, support vector machines, kernel methods, Gaussian processes, hidden Markov models, naive Bayes, k-nearest neighbors, tabular data

## 1. Why Classical Algorithms Still Matter

Despite deep learning's dominance in vision and language, classical algorithms remain the correct tool for a large fraction of real ML workloads [ESTABLISHED]:

- **Tabular data** (spreadsheets, relational records, mixed numeric/categorical features) — gradient-boosted trees routinely outperform neural networks on standard benchmarks (Grinsztajn et al., 2022; Shwartz-Ziv & Armon, 2022) [ESTABLISHED empirically].
- **Small data regimes** — where deep nets overfit and classical models with strong inductive bias excel [ESTABLISHED].
- **Interpretability requirements** — single trees give exact rules; SHAP/LIME explanations are well developed for trees and linear models [ESTABLISHED].
- **Probabilistic modeling** — HMMs, GPs, and graphical models give principled uncertainty and structured dependencies that discriminative deep models lack [ESTABLISHED].
- **Cost and latency constraints** — linear models, naive Bayes, and small trees run on CPUs at microsecond latency [ESTABLISHED].

## 2. Decision Trees

### 2.1 Formulation and splitting criteria

A **decision tree** recursively partitions the feature space with axis-aligned splits. At each node, the algorithm chooses a feature $j$ and threshold $t$ minimizing an impurity criterion:

- **Gini impurity:** $G(S) = 1 - \sum_k p_k^2$ where $p_k$ is the class proportion in node $S$.
- **Entropy/information gain:** $H(S) = -\sum_k p_k \log p_k$; gain $= H(S) - \sum_{children} \frac{|S_c|}{|S|} H(S_c)$.
- **Variance reduction** for regression: minimize within-node sum of squared deviations.

For a candidate split, criteria are computed over the two child subsets; the best split is selected greedily [ESTABLISHED].

### 2.2 Tree construction and complexity

```
function BUILD(node, depth):
    if stopping_criterion(node, depth): return LEAF(node)
    best ← argmin over (j, t) of impurity(children of split j,t)
    if no improvement: return LEAF(node)
    node.left  ← BUILD(left_child(node, best), depth+1)
    node.right ← BUILD(right_child(node, best), depth+1)
    return node
```

Training cost per node is $O(d \cdot n_{node} \log n_{node})$ with presorting/feature-index structures (or $O(d \cdot n_{node} \cdot \text{thresholds})$ naive); total roughly $O(d \cdot n \log^2 n \cdot \text{depth})$ [ESTABLISHED]. Stopping criteria—max depth, min samples per leaf, min impurity decrease—act as regularization; pruning (cost-complexity pruning, reduced-error pruning) removes branches that don't generalize [ESTABLISHED].

### 2.3 Strengths and weaknesses

Strengths: interpretable (each prediction traceable to a rule path), handles mixed feature types natively, invariant to monotone feature transformations, no need for feature scaling, captures interactions automatically [ESTABLISHED]. Weaknesses: axis-aligned splits approximate diagonal/curved boundaries poorly; high variance—small data changes produce different trees; cannot extrapolate beyond observed feature ranges [ESTABLISHED]. These weaknesses motivate ensembles (§3).

## 3. Ensemble Methods: Random Forests and Gradient Boosting

### 3.1 Bagging and random forests

**Bootstrap aggregating (bagging)** trains $B$ models on bootstrap resamples and averages predictions, reducing variance without increasing bias [ESTABLISHED]. **Random forests** (Breiman, 2001) decorrelate trees further via **feature subsampling**: at each split, only $m$ of $d$ features are considered (default $m = \lfloor\sqrt{d}\rfloor$ for classification, $d/3$ for regression) [ESTABLISHED]. Each tree sees an out-of-bag (OOB) sample—roughly 37% of data not in its bootstrap—providing unbiased error estimates without a validation set [ESTABLISHED]. Complexity: training $O(B \cdot d_{eff} \cdot n \log^2 n)$; inference $O(B \cdot \text{depth})$ per example, parallelizable [ESTABLISHED].

RF strengths: robust default, handles high dimensions, built-in feature importance (mean impurity decrease or permutation importance), works well with little tuning [ESTABLISHED]. Weakness: piecewise-constant predictions (poor probability estimates without calibration), slower than boosted trees on many benchmarks [ESTABLISHED].

### 3.2 Boosting and gradient boosting machines

**Boosting** converts weak learners into strong ones by sequentially fitting errors. **AdaBoost** reweights examples by current error with weights $\alpha_t = \frac12 \ln\frac{1-\epsilon_t}{\epsilon_t}$; it requires weak learners better than chance and is sensitive to label noise [ESTABLISHED].

**Gradient boosting** generalizes this to arbitrary differentiable losses by viewing the additive model $F_M(x) = \sum_{m=1}^M \nu h_m(x)$ as gradient descent in function space [ESTABLISHED]. At stage $m$:

1. Compute negative gradients (pseudo-residuals): $r_i = -\frac{\partial \ell(y_i, F_{m-1}(x_i))}{\partial F}$.
2. Fit a regression tree $h_m$ to $\{(x_i, r_i)\}$.
3. Update $F_m = F_{m-1} + \nu \cdot h_m$, where shrinkage $\nu \in (0,1]$ controls step size.

For squared loss, pseudo-residuals are ordinary residuals; for logistic loss they are $y_i - p_i$; for Poisson they are $y_i - \lambda_i$ [ESTABLISHED]. Second-order extensions (XGBoost) approximate the loss by a Taylor expansion and optimize the exact gain

$$\text{Gain} = \frac{G_L^2}{H_L + \lambda} + \frac{G_R^2}{H_R + \lambda} - \frac{(G_L + G_R)^2}{H_L + H_R + \lambda} - \gamma,$$

where $G, H$ are sums of gradients and Hessians in child nodes, $\lambda$ is $L_2$ regularization on leaf weights, and $\gamma$ is minimum split gain [ESTABLISHED].

### 3.3 Modern GBM implementations

- **XGBoost** (Chen & Guestrin, 2016): histogram binning of features (256 bins), sparse-aware split finding, second-order approximation, column subsampling, cache-aware access. Scales to millions of rows [ESTABLISHED].
- **LightGBM** (Ke et al., 2017): histogram-based with **leaf-wise** tree growth (grow the leaf with max loss reduction rather than level-wise), Gradient-based One-Side Sampling (GOSS) for faster training on large data, Exclusive Feature Bundling (EFB) for high-dimensional sparse data [ESTABLISHED].
- **CatBoost** (Prokhorenkova et al., 2018): native categorical feature handling via ordered target statistics, ordered boosting to reduce prediction shift, oblivious (balanced) trees for fast inference [ESTABLISHED].

Empirical status: on the Tabular Benchmark (Grinsztajn et al., 2022), tuned GBMs and even random forests match or beat deep networks on most medium-sized tabular datasets; deep nets win mainly with very large data or high-cardinality unstructured features [ESTABLISHED empirically]. This is one of the most robust findings in applied ML.

## 4. Support Vector Machines and Kernel Methods

### 4.1 The maximum-margin classifier

For linearly separable data, the SVM finds the hyperplane maximizing the margin $\gamma = 2/\|w\|$:

$$\min_{w,b} \tfrac12 \|w\|^2 \quad \text{s.t.} \quad y_i(w^\top x_i + b) \ge 1, \quad i=1..n.$$

The dual formulation $\max_\alpha \sum_i \alpha_i - \frac12 \sum_{i,j} \alpha_i \alpha_j y_i y_j (x_i^\top x_j)$ subject to $0 \le \alpha_i \le C$, $\sum_i \alpha_i y_i = 0$ reveals that only **support vectors** (points with $\alpha_i > 0$) matter [ESTABLISHED]. Soft-margin SVMs add slack $\xi_i$ with penalty $C$ trading margin width against violations [ESTABLISHED].

### 4.2 The kernel trick

Replacing inner products with a positive-definite kernel $k(x, x') = \langle \phi(x), \phi(x') \rangle$ implicitly maps data into a high- (or infinite-) dimensional feature space where linear separation suffices [ESTABLISHED]. Common kernels:

- **Polynomial:** $k = (\gamma x^\top x' + c)^d$.
- **RBF/Gaussian:** $k = \exp(-\gamma \|x - x'\|^2)$ — universal approximator on compact sets, most widely used.
- **Laplacian:** $k = \exp(-\gamma \|x - x'\|_1)$.

Training cost is $O(n^2)$–$O(n^3)$ for the dual; this limits SVMs to $n \lesssim 10^5$–$10^6$ without approximations (random Fourier features, Nyström, budgeted SGD) [ESTABLISHED]. Modern gradient-boosted trees and neural networks have largely displaced kernel SVMs on large tabular data, but SVMs remain competitive on small/medium datasets and provide the theoretical basis for margin bounds (Chapter 016) and Gaussian-process connections (§5) [ESTABLISHED].

### 4.3 Multi-class and probability estimation

SVMs are inherently binary; multiclass via one-vs-rest or one-vs-one (with voting). Raw SVM outputs are not probabilities; **Platt scaling** fits a logistic sigmoid on the decision function using held-out data, and **isotonic regression** provides a nonparametric alternative [ESTABLISHED].

## 5. Gaussian Processes

### 5.1 Definition and regression

A **Gaussian process** is a distribution over functions: $f \sim \mathcal{GP}(m(x), k(x, x'))$ where $m$ is the mean function and $k$ the covariance/kernel [ESTABLISHED]. For regression with Gaussian noise $y_i = f(x_i) + \epsilon_i$, $\epsilon_i \sim \mathcal{N}(0, \sigma_n^2)$, the posterior at test points is Gaussian with closed-form mean and variance:

$$\bar{f}_* = k_*^\top (K + \sigma_n^2 I)^{-1} y, \qquad \mathbb{V}[f_*] = k_{**} - k_*^\top (K + \sigma_n^2 I)^{-1} k_*,$$

where $K$ is the $n \times n$ training covariance matrix [ESTABLISHED]. The predictive variance gives calibrated uncertainty—unlike most discriminative models—making GPs the tool of choice for Bayesian optimization and small-data problems [ESTABLISHED].

### 5.2 Complexity and scalability

Exact GP inference costs $O(n^3)$ time and $O(n^2)$ memory for the Cholesky factorization; this caps exact GPs at $n \lesssim 10^4$–$10^5$ [ESTABLISHED]. Scalable variants: **sparse GPs** (inducing points, FITC/VFE), **variational inference** (SVGP), **state-space GPs** for time series ($O(n)$ via Kalman filtering), **random Fourier features** approximating stationary kernels, and **deep kernel learning** composing a neural network with a GP [EMERGING]. Classification requires Laplace approximation or expectation propagation—more expensive and less stable than regression [ESTABLISHED].

## 6. Probabilistic Sequence Models: HMMs and Beyond

### 6.1 Hidden Markov models

An **HMM** models a sequence via latent states $z_{1:T}$ and observations $x_{1:T}$: $p(z_1)\prod_t p(z_t|z_{t-1}) \prod_t p(x_t|z_t)$ [ESTABLISHED]. The **forward–backward algorithm** computes posteriors $\gamma_t(z) = p(z_t = z|x_{1:T})$ in $O(T \cdot |\mathcal{Z}|^2)$; the **Viterbi algorithm** finds the most likely state sequence in the same complexity [ESTABLISHED]. Parameters are learned by the **Baum–Welch algorithm** (EM) or discriminatively by conditional random fields (Chapter 017) [ESTABLISHED]. HMMs remain standard for speech alignment, bioinformatics (gene finding), and simple temporal modeling; their Markov assumption and fixed state topology limit expressiveness compared to RNNs/transformers [ESTABLISHED].

### 6.2 Other probabilistic sequence models

- **Conditional random fields (CRFs):** discriminative sequence models $p(y|x) \propto \exp(\sum_t \phi_t + \sum_t \psi_t)$; exact inference via forward–backward and Viterbi [ESTABLISHED].
- **Kalman filters:** continuous-state linear-Gaussian state-space models for tracking and control [ESTABLISHED].
- **Topic models (LDA):** generative models of document mixtures; Gibbs sampling or variational inference [ESTABLISHED].

## 7. Simple Baselines: Naive Bayes, kNN, Linear Models

- **Naive Bayes:** generative classifier $P(y|x) \propto P(y)\prod_j P(x_j|y)$; training is a single pass; surprisingly strong on high-dimensional sparse text; independence assumption is the price [ESTABLISHED]. Variants: Gaussian NB (continuous), multinomial NB (counts), Bernoulli NB (binary), complement NB (imbalanced text) [ESTABLISHED].
- **k-nearest neighbors:** nonparametric, $O(nd)$ training, $O(n)$ per-query (or $O(\log n)$ with KD-trees/ball trees in low dimensions); curse of dimensionality renders it impractical beyond ~20–50 raw dimensions, but remains strong on embeddings [ESTABLISHED]. Distance metric choice is critical [ESTABLISHED].
- **Linear models:** ridge/lasso/elastic-net regression and logistic regression; closed-form or convex optimization; interpretable coefficients; the baseline that every fancy model must beat [ESTABLISHED].

## 8. Comparative Analysis

| Algorithm | Training complexity | Inference | Data scale | Inductive bias | Probabilistic output |
|---|---|---|---|---|---|
| Single tree | $O(d n \log^2 n)$ | $O(\text{depth})$ | Medium | Axis-aligned partitions | No (unless smoothed) |
| Random forest | $O(B d n \log^2 n)$ | $O(B \cdot \text{depth})$ | Medium–large | Axis-aligned + bagging | Poor (needs calibration) |
| GBM (XGB/LGBM/Cat) | $O(M d_{hist} n)$ | $O(M \cdot \text{leaves})$ | Large tabular | Additive trees, shrinkage | Possible (logistic loss) |
| SVM (kernel) | $O(n^2)$–$O(n^3)$ | $O(n_{SV} \cdot d)$ | Small–medium | Max margin, smooth kernel | Via Platt/isotonic |
| Gaussian process | $O(n^3)$ | $O(n)$ per point | Small ($n \lesssim 10^4$) | Smooth functions, GP prior | Native, calibrated |
| HMM | $O(T Z^2)$ (Baum–Welch) | $O(T Z^2)$ | Sequences | Markov latent states | Native |
| Naive Bayes | $O(nd)$ | $O(d)$ | Any | Feature independence | Native (generative) |
| kNN | $O(1)$ | $O(n)$ or $O(\log n)$ | Small–medium, low-D | Local similarity | Via neighbor votes |

## 9. Limitations and Open Problems

1. **Tabular deep learning:** despite many attempts (TabNet, FT-Transformer, NODE, TabM), no deep architecture consistently beats tuned GBMs on tabular benchmarks; the reasons (rotation invariance, uninformative feature ordering) are debated [EMERGING/CONTESTED].
2. **Uncertainty quantification:** trees and SVMs lack native calibrated probabilities; conformal prediction offers distribution-free coverage but not full distributions [EMERGING].
3. **Extrapolation:** all piecewise methods fail outside training support; GPs with appropriate kernels extrapolate but are data-limited [ESTABLISHED].
4. **High-cardinality categorical features:** GBMs handle them via target encoding/histograms but lose information at extreme cardinality [EMERGING].
5. **Hybrid classical–neural pipelines:** combining tree-learned features with neural models (NODE: neural oblivious decision ensembles) is an active frontier [EMERGING].

## 10. Worked Examples: Splits, Kernels, and Sequence Posteriors

### 10.1 One decision-tree split, computed explicitly

Suppose 8 training examples with labels: feature $x$ values $[1,2,3,4,5,6,7,8]$ and binary labels $[0,0,0,0,1,1,1,1]$. Consider the split $x \le 4$ vs. $x > 4$: the left child is pure (all 0s, Gini = 0), the right is pure (all 1s, Gini = 0), so weighted impurity is 0—an optimal first split found in one pass [ESTABLISHED]. Now perturb one label: change $x=8$ to 0. The right child has $p_1 = 2/4$, Gini $= 1 - (0.25+0.25) = 0.5$; weighted impurity $= 0.5 \times 0.5 = 0.25$. A competing split $x \le 6$ gives left $p_1 = 1/6$ (Gini $\approx 0.28$, weight $6/8$) and right $p_1 = 1/2$ (Gini 0.5, weight $2/8$): weighted $\approx 0.75 \cdot 0.28 + 0.25 \cdot 0.5 \approx 0.33$—worse. The greedy algorithm picks $x \le 4$ [ESTABLISHED]. This illustrates both the greedy nature (each split is locally optimal, not globally) and the axis-aligned limitation (a diagonal boundary like $x_1 + x_2 > c$ cannot be expressed by one split) [ESTABLISHED].

### 10.2 Kernel SVM on a toy nonseparable set

Four points in $\mathbb{R}^2$: positives at $(0,0)$ and $(1,1)$, negatives at $(0,1)$ and $(1,0)$—the XOR pattern, not linearly separable [ESTABLISHED]. With an RBF kernel $k(x,x') = \exp(-\gamma\|x-x'\|^2)$ and $\gamma$ chosen so nearby points get high similarity, the kernel matrix has large diagonal and small off-diagonal blocks; the dual solution assigns support vectors to all four points and the decision function $f(x) = \sum_i \alpha_i y_i k(x_i, x) + b$ correctly classifies the training set with a nonlinear boundary [ESTABLISHED]. The margin in feature space corresponds to a smooth nonlinear boundary in input space whose width depends on $C$ and $\gamma$—the two hyperparameters that dominate SVM tuning [ESTABLISHED]. This example makes concrete the kernel trick: no explicit feature map is computed; the $4 \times 4$ kernel matrix suffices [ESTABLISHED].

### 10.3 HMM forward algorithm trace

For an HMM with states $\{\text{Rain}, \text{Sunny}\}$ and observations $\{\text{walk}, \text{shop}, \text{clean}\}$ (the canonical Russell–Norvig example), the forward algorithm computes $\alpha_t(z) = p(x_{1:t}, z_t = z)$ recursively [ESTABLISHED]:

$$\alpha_1(z) = p(z_1 = z)\, p(x_1|z_1 = z), \qquad \alpha_t(z') = p(x_t|z_t = z') \sum_z \alpha_{t-1}(z)\, p(z_t = z'|z_{t-1} = z).$$

For observation sequence "walk, shop, clean," each step is a $2 \times 2$ matrix-vector product—total $O(T \cdot Z^2) = 3 \times 4 = 12$ multiply-adds versus $2^3 = 8$ explicit state sequences for brute-force enumeration; the advantage explodes exponentially with $T$ [ESTABLISHED]. Viterbi uses the same recursion with max instead of sum to recover the single most likely state path [ESTABLISHED]. This dynamic-programming structure is why HMMs scale to long sequences where enumerating state sequences is impossible [ESTABLISHED].

## 11. Production Engineering Notes for Classical Models

### 11.1 Hyperparameter cheat sheet

| Model | Key hyperparameters | Typical search ranges |
|---|---|---|
| Random forest | `n_estimators` (200–1000), `max_depth` (none–30), `min_samples_leaf` (1–20), `max_features` ($\sqrt{d}$ or 0.3–0.7) | Depth rarely binds with enough trees; leaf size controls smoothness |
| XGBoost | `learning_rate` (0.01–0.3), `max_depth` (3–10), `n_estimators` (100–2000), `subsample`/`colsample_bytree` (0.5–1), `reg_alpha`/`reg_lambda` (0–10), `min_child_weight` | Lower LR + more trees usually wins; early stopping on validation |
| LightGBM | Same as XGBoost plus `num_leaves` (31–255), `min_data_in_leaf` | Leaf-wise growth; fewer leaves than depth-equivalent XGB |
| CatBoost | `learning_rate`, `depth` (4–10), `l2_leaf_reg`, `iterations` | Handles categoricals natively; slower but robust defaults |
| SVM (RBF) | `C` (0.1–100), `gamma` (scale/auto or log grid) | Grid or randomized search; Platt scaling after |
| GP | Kernel choice + lengthscales, `alpha` (noise) | Marginal likelihood optimization; watch for overfitting kernel |
| HMM | Number of states, transition/ emission init | Multiple random restarts; BIC for state count |

[ESTABLISHED as engineering practice]

### 11.2 Serving and operational considerations

- **Trees/GBMs:** inference is fast and parallelizable; model size grows with trees × depth — pruning or fewer trees trades accuracy for latency. ONNX and Treelite/FIL provide optimized inference; XGBoost/LightGBM model files are portable [ESTABLISHED].
- **SVMs:** inference cost scales with number of support vectors; large models (100K+ SVs) are slow; approximate methods or distillation to a smaller model may be needed [ESTABLISHED].
- **GPs:** exact inference is $O(n)$ per test point after $O(n^3)$ training; for large $n$, sparse/variational approximations change the computational profile but retain uncertainty estimates [ESTABLISHED].
- **HMMs:** inference is $O(TZ^2)$ per sequence; state count $Z$ is the scaling bottleneck—large state spaces need approximations or neural emissions [ESTABLISHED].
- **Calibration:** trees and SVMs produce uncalibrated scores; isotonic or Platt calibration on held-out data is cheap insurance when probabilities matter [ESTABLISHED].

### 11.3 When classical models still win in 2026

Despite transformer dominance in NLP/vision, classical models remain preferable when [ESTABLISHED]: the data is tabular with <100K rows (GBMs win); interpretability is required (single trees, linear models, SHAP on GBMs); inference must run on CPU at microsecond latency (linear models, small trees); the problem is small-data regression with uncertainty (GPs); or the sequence structure is genuinely Markovian (HMMs for bioinformatics, speech alignment). The "deep learning everywhere" narrative obscures that most enterprise ML is still GBM + feature engineering + monitoring [ESTABLISHED as empirical observation].

## 12. Feature Engineering for Classical Models

Classical models cannot learn representations—they consume features as given. Feature engineering is therefore not optional preprocessing but the primary lever for performance [ESTABLISHED].

### 13.1 Encoding categorical features

- **One-hot:** works for low cardinality (<~50 categories); creates sparse high-dimensional vectors; fails for high cardinality (memory explosion) [ESTABLISHED].
- **Target encoding / mean encoding:** replace category with its mean target value; powerful but risks overfitting—use out-of-fold encoding (compute encoding on training folds only) and smoothing for rare categories [ESTABLISHED].
- **CatBoost's ordered target statistics:** computes encodings using only preceding examples in a random permutation, eliminating target leakage—why CatBoost handles categoricals natively [ESTABLISHED].
- **Embeddings for high-cardinality:** learn low-dimensional vectors for categories (e.g., user IDs, product IDs) via matrix factorization or neural embeddings; especially effective when categories have structure [ESTABLISHED].

### 13.2 Numeric feature transformations

- **Scaling:** tree-based models are scale-invariant (splits don't care about units); linear models, SVMs, and GPs require standardization or normalization [ESTABLISHED].
- **Log transforms:** for skewed distributions (income, counts), log1p compresses tails and often improves linear-model fit [ESTABLISHED].
- **Binning:** converting continuous to categorical (quantile bins) helps trees find robust splits on noisy features but loses information; equal-frequency binning is standard [ESTABLISHED].
- **Polynomial/interaction features:** $x_i x_j$ terms capture pairwise interactions for linear models; for trees, interactions are learned automatically [ESTABLISHED].

### 13.3 Domain-specific feature creation

The highest-value features encode domain knowledge the model can't infer [ESTABLISHED]:

- **Time-based:** recency (days since last purchase), frequency, monetary value (RFM for churn); cyclical encoding for hour/day-of-week (sin/cos, not raw integers) [ESTABLISHED].
- **Aggregations:** rolling means, counts over windows, ratios between features (e.g., debt-to-income); group-by statistics joined back to transactions [ESTABLISHED].
- **Text-derived:** TF-IDF vectors, sentence embeddings, sentiment scores, topic distributions for text fields in tabular data [ESTABLISHED].
- **Domain ratios:** medical (lab value / reference range), finance (leverage ratios), e-commerce (discount depth) [ESTABLISHED].

### 13.4 Feature selection and validation

With hundreds of candidate features, selection prevents overfitting: **univariate filters** (correlation, mutual information), **model-based** (feature importance, permutation importance, SHAP), and **wrapper** (recursive feature elimination) [ESTABLISHED]. Critical: perform selection *inside* cross-validation folds to avoid leakage—inflated importance estimates are a classic evaluation bug [ESTABLISHED]. For GBMs, feature selection matters less (the model handles irrelevant features via shrinkage) but helps interpretability and inference speed [ESTABLISHED].

## 13. Conclusion / Synthesis

Classical algorithms are not obsolete—they are the statistically grounded, computationally efficient, and often state-of-the-art choice for structured data, small samples, and high-stakes settings requiring interpretability. Gradient boosting's dominance on tabular data is one of ML's most robust empirical findings. The right mental model: choose the algorithm whose inductive bias matches the data's structure—trees for axis-aligned interactions, kernels/GPs for smooth functions with uncertainty, HMMs for Markov sequences, linear models for transparent baselines—and always compare against the simple baseline before reaching for deep learning.

## Cross-References

- Chapter 016 (Foundations of ML and SLT; AIIS-04-016) — ERM, capacity, and generalization theory underlying all algorithms here.
- Chapter 017 (Supervised Learning; AIIS-04-017) — task taxonomy and evaluation metrics; this chapter deepens the algorithm details.
- Chapter 018 (Unsupervised/Semi/Self-Supervised; AIIS-04-018) — clustering (k-means, DBSCAN), PCA, and HMM-adjacent latent-variable models.
- Chapter 020 (Specialized Paradigms; AIIS-04-020) — transfer/meta/federated versions of these algorithms.
- Chapter 022 (ML Engineering; AIIS-04-022) — HPO, pipelines, and deployment for classical models.
- Chapter 023–028 (Deep Learning; AIIS-05-023–028) — neural networks as universal approximators and their comparison with classical families.

## References / Further Reading

- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer.
- Breiman, L. (2001). "Random forests." *Machine Learning* 45: 5–32.
- Friedman, J. H. (2001). "Greedy function approximation: A gradient boosting machine." *Annals of Statistics* 29(5): 1189–1232.
- Chen, T., & Guestrin, C. (2016). "XGBoost: A scalable tree boosting system." *KDD*.
- Ke, G., et al. (2017). "LightGBM: A highly efficient gradient boosting decision tree." *NeurIPS*.
- Prokhorenkova, L., Gusev, G., Vorobev, A., Dorogush, A. V., & Gulin, A. (2018). "CatBoost: Unbiased boosting with categorical features." *NeurIPS*.
- Cortes, C., & Vapnik, V. (1995). "Support-vector networks." *Machine Learning* 20: 273–297.
- Schölkopf, B., & Smola, A. J. (2002). *Learning with Kernels*. MIT Press.
- Rasmussen, C. E., & Williams, C. K. I. (2006). *Gaussian Processes for Machine Learning*. MIT Press.
- Rabiner, L. R. (1989). "A tutorial on hidden Markov models and selected applications in speech recognition." *Proceedings of the IEEE* 77(2): 257–286.
- Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). "Why do tree-based models still outperform deep learning on typical tabular data?" *NeurIPS*.
- Shwartz-Ziv, R., & Armon, A. (2022). "Tabular data: Deep learning is not all you need." *Information Fusion* 81: 84–90.
- Bishop, C. M. (2006). *Pattern Recognition and Machine Learning*. Springer.
- Murphy, K. P. (2012). *Machine Learning: A Probabilistic Perspective*. MIT Press.
