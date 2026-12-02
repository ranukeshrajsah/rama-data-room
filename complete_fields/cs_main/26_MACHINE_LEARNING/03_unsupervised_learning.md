---
id: unsupervised-learning
title: "Unsupervised Learning: Clustering, Density Estimation, and Representation Learning"
domain: machine_learning
subdomain: unsupervised
abstract: "A treatise on unsupervised learning: clustering algorithms (k-means, hierarchical, DBSCAN, Gaussian mixtures), dimensionality reduction (PCA, ICA, t-SNE, UMAP), density estimation, and evaluation challenges."
keywords: ["unsupervised learning", "clustering", "k-means", "PCA", "t-SNE", "density estimation"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning, 2nd ed. Springer."
  - "Murphy, K. P. (2012). Machine Learning: A Probabilistic Perspective. MIT Press."
  - "Maaten, L. v. d. & Hinton, G. (2008). Visualizing Data using t-SNE. JMLR, 9, 2579–2605."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/03_unsupervised_learning.md
document_type: document
last_reviewed: 2026-11-25
---

# Unsupervised Learning

## The unsupervised problem

Unsupervised learning discovers structure in data without labels. The core challenge: no ground truth exists, so evaluation is indirect. Approaches cluster into: **clustering** (partition into groups), **dimensionality reduction** (compress while preserving structure), **density estimation** (model `p(x)`), and **representation learning** (learn features useful for downstream tasks).

## Clustering algorithms

### K-means

Partitions `n` points into `k` clusters by minimizing within-cluster sum of squares:

```
min Σ_{i=1}^k Σ_{x∈C_i} ||x - μ_i||²
```

Algorithm: initialize centroids (k-means++ improves initialization), assign points to nearest centroid, update centroids, repeat until convergence. Lloyd's algorithm converges to local optimum; run multiple times and take best. Complexity `O(n·k·d·iterations)`. Assumes spherical, equal-variance clusters; sensitive to outliers and initialization.

**K-means++** initialization: choose first centroid randomly, then each subsequent centroid with probability proportional to squared distance from nearest existing centroid — spreads initial centroids, improves convergence.

### Hierarchical clustering

Builds a dendrogram (tree) of nested clusters:
- **Agglomerative**: start with each point as its own cluster, merge closest pair iteratively. Linkage criteria: single (min distance), complete (max distance), average, Ward's (minimize variance increase).
- **Divisive**: start with one cluster, split recursively (rare in practice).

Complexity `O(n²)` memory, `O(n³)` time naive; scalable implementations exist. Dendrograms provide cluster hierarchy and don't require pre-specifying `k` (cut at desired level).

### Density-based clustering

**DBSCAN** (Ester et al., 1996): finds clusters as dense regions separated by sparse regions. Parameters: `ε` (neighborhood radius), `minPts` (minimum points for core point). Classifies points as core, border, or noise. Advantages: finds arbitrary-shaped clusters, handles outliers, doesn't need `k`. Disadvantages: struggles with varying densities, parameter sensitivity.

**OPTICS** extends DBSCAN to handle varying densities via reachability plot. **HDBSCAN** (Campello et al., 2013) uses hierarchical density-based clustering, more robust to parameters.

### Model-based clustering

**Gaussian Mixture Models (GMMs)**: assume data generated from mixture of `k` Gaussians:

```
p(x) = Σ_{j=1}^k π_j N(x | μ_j, Σ_j)
```

Fit by **EM algorithm**: E-step computes responsibilities `r_ij = P(cluster j | x_i)`; M-step updates parameters. Soft assignments (vs. k-means' hard). Model selection via BIC/AIC. GMMs provide probabilistic cluster assignments and density estimates.

### Spectral clustering

Uses graph Laplacian eigenvectors to embed data, then clusters in embedding space. Handles non-convex cluster shapes that k-means misses. Related to graph partitioning and normalized cuts (Shi & Malik, 2000).

### Deep clustering

Neural approaches learn representations then cluster: DEC (Deep Embedded Clustering, Xie et al., 2016), IDEC (improved with reconstruction), contrastive clustering (Li et al., 2021). Autoencoder-based methods learn cluster-friendly representations.

## Dimensionality reduction

### PCA (Principal Component Analysis)

Finds orthogonal directions of maximum variance. Solution: eigendecomposition of covariance matrix `Σ = X^TX/n`; principal components are eigenvectors. Projection onto top `k` components minimizes reconstruction error. Assumes linear structure; sensitive to scaling (standardize first). Used for denoising, visualization, preprocessing.

**Kernel PCA** extends to nonlinear via kernel trick.

### ICA (Independent Component Analysis)

Finds linear transformation making components statistically independent (non-Gaussian). Used for signal separation (EEG, audio). FastICA algorithm. Assumes sources are independent and non-Gaussian.

### Manifold learning

Assumes data lies on low-dimensional manifold embedded in high-dimensional space:
- **Isomap**: geodesic distances along manifold.
- **LLE** (Locally Linear Embedding): preserve local linear relationships.
- **t-SNE** (Maaten & Hinton, 2008): preserves local neighborhoods via Student-t distribution; excellent for visualization but doesn't preserve global structure, sensitive to perplexity parameter.
- **UMAP** (McInnes et al., 2018): faster than t-SNE, better global structure preservation, more theoretically grounded via Riemannian geometry.

### Autoencoders

Neural networks that compress to bottleneck then reconstruct; the bottleneck is a learned low-dimensional representation. Variants: sparse autoencoders, denoising autoencoders, variational autoencoders (see companion treatise).

## Density estimation

Model `p(x)` to understand data distribution:

- **Parametric**: Gaussian, mixture of Gaussians, exponential family.
- **Non-parametric**: kernel density estimation `p̂(x) = (1/nh) Σ K((x-x_i)/h)`, k-nearest neighbor density.
- **Normalizing flows**: sequence of invertible transformations mapping simple distribution to complex; exact likelihood computation.
- **Score-based models**: learn gradient of log-density (`∇ log p(x)`); foundation of diffusion models.
- **Energy-based models**: learn unnormalized density `p(x) ∝ exp(-E(x))`.

## Evaluation challenges

Unsupervised learning lacks ground truth. Evaluation approaches:

- **Internal metrics**: silhouette score, Calinski-Harabasz index, Davies-Bouldin index for clustering; reconstruction error for dimensionality reduction.
- **Stability**: do clusters persist across resamples/parameter perturbations?
- **Downstream utility**: does the representation improve supervised task performance?
- **Visual inspection**: for visualization methods (t-SNE, UMAP), but can be misleading.
- **Domain knowledge**: do clusters correspond to meaningful categories?

The fundamental problem: clustering algorithms find *a* partition, not *the* partition. Different algorithms give different results; there's no universally correct answer.

## Applications

- **Customer segmentation**: marketing, churn prediction.
- **Anomaly detection**: fraud, network intrusion, equipment failure (via density estimation).
- **Data compression**: PCA, autoencoders.
- **Visualization**: t-SNE, UMAP for exploratory data analysis.
- **Feature learning**: representations for downstream tasks.
- **Bioinformatics**: gene expression clustering, single-cell RNA-seq analysis.

## References within the treatise

Hastie, Tibshirani & Friedman (2009); Murphy (2012); Ester et al. (1996) DBSCAN; Maaten & Hinton (2008) t-SNE; McInnes et al. (2018) UMAP; Campello et al. (2013) HDBSCAN; Xie et al. (2016) DEC.

## Worked example: one Lloyd iteration of k-means

Take four 1-D points `x = {1, 2, 10, 11}` and `k = 2`, with initialization `μ₁ = 1`, `μ₂ = 10`.

**Assignment step:** distances to `μ₁=1` are `{0, 1, 9, 10}`; to `μ₂=10` are `{9, 8, 0, 1}`.
- `x=1` → cluster 1 (dist 0 < 9)
- `x=2` → cluster 1 (dist 1 < 8)
- `x=10` → cluster 2 (dist 0 < 9)
- `x=11` → cluster 2 (dist 1 < 9)

Clusters: `C₁ = {1, 2}`, `C₂ = {10, 11}`.

**Update step:** `μ₁ = (1+2)/2 = 1.5`; `μ₂ = (10+11)/2 = 10.5`.

**Objective:** `J = [(1−1.5)² + (2−1.5)²] + [(10−10.5)² + (11−10.5)²] = 0.25+0.25+0.25+0.25 = 1.0`.

Next iteration: `x=2` is now equidistant-ish (`|2−1.5|=0.5` vs `|2−10.5|=8.5`) → still cluster 1. Converged. `J` decreased monotonically from initialization — Lloyd's algorithm guarantees `J` never increases, because each step (assignment = optimal given centroids; update = optimal given assignments) minimizes `J` conditioned on the other.

**Local optima:** initialize `μ₁ = 1`, `μ₂ = 2` instead. Then `C₁ = {1}`, `C₂ = {2,10,11}` after assignment (distances: `x=1`→μ₁; `x=2`→μ₂ (0 vs 1); `x=10`,`x=11`→μ₂). Update: `μ₁=1`, `μ₂=7.67`. Next iteration `x=2` still → C₂ (`|2−1|=1` vs `|2−7.67|=5.67`); `x=10` → `|10−1|=9` vs `|10−7.67|=2.33` → C₂; `x=11` → C₂. Converged with `J = 0 + (2−7.67)² + (10−7.67)² + (11−7.67)² ≈ 0 + 32.1 + 5.4 + 11.1 ≈ 48.7` — vastly worse than `J=1.0`. This is why multiple restarts or k-means++ matter.

## Derivation: PCA as maximum-variance projection

PCA seeks the unit vector `w` maximizing the variance of projected data `z_i = w^T x_i`:

```
maximize_w  Var(w^TX) = w^T Σ w    subject to  ||w|| = 1
```

where `Σ = (1/n) X^TX` is the covariance matrix. By the **Rayleigh quotient** theorem, the maximum of `w^TΣw` over unit `w` is the largest eigenvalue `λ₁` of `Σ`, attained at the corresponding eigenvector. The second component maximizes variance subject to orthogonality to `w₁`, yielding the second eigenvector, and so on.

**Reconstruction view:** projecting onto top-`k` eigenvectors minimizes `E||x − x̂||²` over all rank-`k` linear reconstructions — PCA is the optimal linear dimensionality reducer under squared error.

**Explained variance ratio:** `λ_j / Σ_l λ_l` tells what fraction of total variance component `j` captures; cumulative ratio guides the choice of `k`. With standardized features, `λ_j` relates directly to correlation structure — PCA on the correlation matrix is equivalent to PCA on standardized data.

## Worked example: computing a silhouette score

For a point `i` in cluster `A` with two clusters `A = {a₁..a₄}` and `B = {b₁..b₃}`:

- `a(i)` = mean distance from `i` to other points in `A`.
- `b(i)` = mean distance from `i` to all points in `B` (the *nearest* other cluster).
- `s(i) = (b(i) − a(i)) / max(a(i), b(i))`.

If `i` sits at the cluster center, `a(i)` is small → `s(i) ≈ 1` (well-clustered). If `i` is near the boundary, `a(i) ≈ b(i)` → `s(i) ≈ 0`. If `i` is closer to another cluster's center than its own, `s(i) < 0`. The mean silhouette over all points summarizes cluster quality; it is commonly used to select `k` for k-means — compute k-means for `k = 2..10`, pick the `k` with highest mean silhouette.

## Density estimation worked example: kernel density estimation

KDE places a small kernel (e.g., Gaussian `K(u) = (2π)^{−1/2} e^{−u²/2}`) at each data point and averages:

```
p̂(x) = (1/(n·h)) Σ_i K((x − x_i)/h)
```

For data `{0, 1, 2, 3, 10}` with bandwidth `h = 1`, evaluate at `x = 1.5`:

```
p̂(1.5) = (1/5) Σ_i φ(1.5 − x_i)
       = (1/5)[φ(1.5) + φ(0.5) + φ(−0.5) + φ(−1.5) + φ(−8.5)]
       ≈ (1/5)[0.1295 + 0.3521 + 0.3521 + 0.1295 + ~0]
       ≈ 0.1926
```

The bandwidth `h` is critical: too small → spiky, overfit density; too large → oversmoothed, misses modes. Rule-of-thumb: Silverman's rule `h ≈ 0.9 · min(σ, IQR/1.34) · n^{−1/5}` for Gaussian kernels. Cross-validation can select `h` by maximizing held-out log-likelihood.

## Clustering evaluation metrics formalized

**Adjusted Rand Index (ARI)** corrects the Rand index for chance agreement:

```
ARI = (RI − E[RI]) / (max(RI) − E[RI])
```

where `RI` counts agreeing pairs (both in same cluster or both not) over all `n(n−1)/2` pairs, and `E[RI]` is its expectation under random labeling. ARI = 1 for perfect agreement, ≈ 0 for chance, negative for worse-than-chance. ARI is the standard external metric because it is chance-corrected and bounded.

**Normalized Mutual Information (NMI)**: `NMI = 2·I(U;V) / (H(U) + H(V))` where `U`, `V` are cluster and true-label assignments, `I` mutual information, `H` entropy. NMI ∈ [0,1], robust to different cluster counts and label permutations.

## Manifold learning: what each method preserves

| Method | Preserves | Fails to preserve | Scalability |
|---|---|---|---|
| PCA | Global linear variance | Nonlinear structure | `O(nd²)` — fast |
| Isomap | Geodesic distances | Local detail at large `k` | `O(n²)` — moderate |
| LLE | Local linear reconstructions | Global geometry | `O(n²)` eigendecomposition |
| t-SNE | Local neighborhoods | Global distances, cluster sizes | `O(n²)` — slow for large n |
| UMAP | Local + some global | Fine density details | `O(n log n)` approximate — fast |

A common pitfall: interpreting t-SNE/UMAP distances quantitatively. Cluster *positions*, sizes, and separations in the embedding are artifacts of the algorithm's normalization — only neighborhood membership is meaningful. Two clusters far apart in t-SNE may be adjacent in data space.

## Clustering high-dimensional and sparse data

Text and genomics data are high-dimensional and sparse. Practical approaches:

- **Spherical k-means**: normalize vectors to unit length, cluster by cosine similarity — standard for document clustering.
- **Spectral clustering on k-NN graphs**: build sparse similarity graph, embed via Laplacian eigenmaps — handles the "hubness" problem where some points are near everything.
- **NMF (non-negative matrix factorization)**: for non-negative data (counts, images), learns parts-based representations that often align with clusters.
- **Deep clustering**: autoencoder embeddings fed to k-means (DEC/IDEC) or contrastive objectives — current state of the art for image clustering benchmarks.

## Exercises

1. **K-means trace.** Run Lloyd's algorithm by hand on `x = {2, 3, 10, 11, 12}` with `k=2`, `μ₁=2`, `μ₂=10`. Show each assignment/update and the final `J`. Then try `μ₁=3`, `μ₂=11` and compare.

2. **PCA by hand.** For centered 2-D data with covariance `Σ = [[4, 2],[2, 1]]`, compute eigenvalues/eigenvectors, the explained variance ratio of PC1, and the projection of point `(3, 1)`.

3. **Silhouette computation.** Given clusters `A = {(0,0), (0,1), (1,0)}` and `B = {(5,5), (5,6), (6,5)}`, compute the silhouette score for point `(0,1)` using Euclidean distance.

4. **KDE bandwidth.** For the dataset `{0,1,2,3,10}` above, recompute `p̂(1.5)` with `h = 0.5` and `h = 3`. Describe how the estimate changes and which bandwidth better reveals the bimodal structure.

5. **Algorithm selection.** For each scenario choose a clustering method and justify: (a) customer segments with unknown count and non-spherical shapes; (b) gene expression with 20k features and 500 samples; (c) network traffic anomaly detection where anomalies are rare and scattered.

6. **Stability analysis.** Describe an experiment to test whether k-means clusters on a gene-expression dataset are stable: what resampling, seeds, and metrics would you use?

## Further reading

- Jain (2010), "Data clustering: 50 years beyond K-means" — comprehensive survey.
- Hastie et al. (2009), Chapters 14–15 — unsupervised methods.
- Murphy (2012), Chapters 12–13 — mixture models, topic models, EM.
- Maaten & Hinton (2008) — t-SNE original paper; McInnes et al. (2018) — UMAP.
- Campello et al. (2013) — HDBSCAN.

## The EM algorithm in detail

The Expectation-Maximization algorithm for GMMs alternates between computing soft assignments (E-step) and updating parameters (M-step). Writing `N(x_i | μ_j, Σ_j)` for the Gaussian density:

**E-step:** for each point `i` and component `j`:

```
r_ij = π_j · N(x_i | μ_j, Σ_j) / Σ_{l=1}^k π_l · N(x_i | μ_l, Σ_l)
```

`r_ij` is the posterior probability that point `i` belongs to component `j`.

**M-step:** update parameters using responsibilities as weights:

```
N_j = Σ_i r_ij
π_j ← N_j / n
μ_j ← (1/N_j) Σ_i r_ij x_i
Σ_j ← (1/N_j) Σ_i r_ij (x_i − μ_j)(x_i − μ_j)^T
```

EM is guaranteed to monotonically increase the log-likelihood `Σ_i log Σ_j π_j N(x_i|μ_j,Σ_j)` — each step is a coordinate ascent on a lower bound (the EM "Q-function"). It converges to a local optimum; multiple random initializations are standard practice.

**Model selection:** choose `k` by maximizing the **BIC** (Bayesian Information Criterion):

```
BIC = −2·logLik + p·log(n)
```

where `p` is the number of free parameters (for full-covariance GMM with `k` components in `d` dimensions: `p = k·d + k·d(d+1)/2 + (k−1)`). BIC penalizes complexity; AIC (`−2·logLik + 2p`) penalizes less and tends to choose larger `k`. Neither is guaranteed correct — they are heuristics grounded in asymptotic approximations.

**Regularization:** full covariance matrices can be singular for small clusters; common fixes are diagonal covariance, tying covariances across components, or adding `εI` to each `Σ_j`.

## Association rule mining

Beyond clustering and density estimation, unsupervised structure includes **association rules** — patterns of the form `X ⇒ Y` meaning "if items in `X` appear, items in `Y` tend to appear." The canonical application is market-basket analysis.

Key metrics:

- **Support**: `P(X ∪ Y)` — fraction of transactions containing both.
- **Confidence**: `P(Y|X) = support(X∪Y)/support(X)` — reliability of the rule.
- **Lift**: `confidence / P(Y)` — how much more likely `Y` is given `X` vs. baseline; lift > 1 indicates genuine association beyond chance.

The **Apriori algorithm** exploits the anti-monotonicity property (if `X ⇒ Y` is frequent, all subsets are frequent) to prune the search space efficiently. Modern extensions handle streaming data and rare-item problems.

## Pseudocode: full unsupervised analysis pipeline

```
function UNSUPERVISED_ANALYSIS(X_raw):
    X ← PREPROCESS(X_raw)          # standardize, handle missing, remove duplicates
    # 1. Exploratory dimensionality reduction
    pca ← FIT_PCA(X, n_components=0.95)   # keep 95% variance
    Z ← TRANSFORM(pca, X)
    VIZ ← FIT_UMAP(Z, n_neighbors=15)     # for visualization only
    # 2. Cluster in reduced space
    for k in 2..15:
        km ← KMEANS(Z, k, n_init=10)
        sil[k] ← SILHOUETTE(Z, km.labels)
    k* ← argmax sil
    labels ← KMEANS(Z, k*, n_init=50).labels
    # 3. Validate stability
    stability ← CLUSTER_STABILITY(X, labels, n_resamples=20)
    # 4. Characterize clusters
    for c in unique(labels):
        report ← SUMMARIZE(Z[labels==c])   # means, sizes, top features
    return labels, stability, report
```

## When unsupervised learning fails

- **No cluster structure exists**: forcing k-means on uniform data produces arbitrary partitions; silhouette scores near 0 signal this.
- **High-dimensional noise**: distances concentrate; clustering becomes meaningless without feature selection or representation learning.
- **Non-Euclidean structure**: graph data, sequences, and strings need specialized similarity measures before any standard algorithm applies.
- **Cluster number unknown and unstable**: if different reasonable methods give wildly different partitions, the data may not support clustering conclusions — report this honestly rather than picking the most convenient result.

## Exercises (continued)

7. **EM trace.** For a 1-D two-component GMM with `π = (0.5, 0.5)`, `μ = (0, 5)`, `σ = 1`, compute responsibilities for points `x = {0.5, 4.5}` in the first E-step. Then perform one M-step update for `μ₁` assuming `r_{i1}` values you computed.

8. **BIC comparison.** Two GMMs fit the same data: `k=2` with log-likelihood `−1000`, `k=5` with log-likelihood `−950`. Each full-covariance component in `d=10` has ~65 parameters. Which model does BIC prefer? Show the calculation.

9. **Association rules.** Given transactions: `{bread, milk}`, `{bread, eggs}`, `{milk, eggs}`, `{bread, milk, eggs}`, `{coffee}` — compute support, confidence, and lift for rule `{bread, milk} ⇒ {eggs}`.

10. **UMAP vs. t-SNE.** Explain why UMAP generally preserves more global structure than t-SNE, and describe a scenario where you would trust UMAP cluster separation more than t-SNE separation.

11. **Cluster validation design.** Design a stability experiment for HDBSCAN on single-cell RNA-seq data: what perturbations (resampling, feature subsampling, parameter jitter) and metrics (ARI between runs) would you use?

## Summary: the unsupervised toolkit

Unsupervised learning spans a spectrum from simple geometric partitioning (k-means, hierarchical) through probabilistic modeling (GMMs, EM) to modern representation learning (contrastive methods, masked autoencoders). The choice of method encodes assumptions about cluster shape, density, and scale; evaluation is inherently indirect. The practitioner's discipline is to (1) match the method's assumptions to the data's structure, (2) validate stability across perturbations, and (3) confirm clusters are meaningful via domain knowledge or downstream utility rather than trusting a single internal metric.

**Further reading:** Jain (2010) survey; Hastie et al. (2009) chapters 14–15; Murphy (2012) chapters 12–13; Maaten & Hinton (2008); McInnes et al. (2018); Campello et al. (2013); Xie et al. (2016); Ester et al. (1996); scikit-learn documentation for practical implementations.
