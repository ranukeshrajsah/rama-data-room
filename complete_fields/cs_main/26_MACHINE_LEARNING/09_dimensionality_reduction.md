---
id: dimensionality-reduction
title: "Dimensionality Reduction: Linear, Nonlinear, and Learned Methods"
domain: machine_learning
subdomain: unsupervised
abstract: "A comprehensive treatise on dimensionality reduction: PCA and variants, linear discriminant analysis, nonlinear manifold learning (Isomap, LLE, t-SNE, UMAP), autoencoders, and applications to visualization and feature learning."
keywords: ["dimensionality reduction", "PCA", "t-SNE", "UMAP", "autoencoder", "manifold learning", "visualization"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Jolliffe, I. T. & Cadima, J. (2016). Principal component analysis: a review and recent developments. Philosophical Transactions of the Royal Society A, 374(2065)."
  - "Maaten, L. v. d. & Hinton, G. (2008). Visualizing Data using t-SNE. JMLR, 9, 2579–2605."
  - "McInnes, L., Healy, J., & Melville, J. (2018). UMAP: Uniform Manifold Approximation and Projection. arXiv:1802.03426."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/09_dimensionality_reduction.md
document_type: document
last_reviewed: 2026-11-25
---

# Dimensionality Reduction

## Why reduce dimensions?

High-dimensional data suffers from the **curse of dimensionality**: distances become less informative, data becomes sparse, and many algorithms degrade. Dimensionality reduction finds low-dimensional representations preserving important structure. Applications:

- **Visualization**: 2D/3D for human inspection.
- **Preprocessing**: reduce noise, speed up downstream algorithms.
- **Feature learning**: discover informative representations.
- **Compression**: store/transmit data efficiently.
- **Interpretability**: identify important factors.

## Linear methods

### PCA (Principal Component Analysis)

Finds orthogonal directions of maximum variance.

**Mathematical formulation**: Given centered data matrix `X` (n×d), find projection `w` maximizing variance `w^T Σ w` subject to `||w||=1`, where `Σ = X^TX/n` is covariance matrix.

Solution: eigenvectors of `Σ` are principal components; eigenvalues are variances explained.

```
X ≈ Z V_k^T    where V_k = top-k eigenvectors
```

Algorithm:
1. Center data (subtract mean)
2. Compute covariance matrix `Σ = X^TX/n`
3. Eigendecompose `Σ = VΛV^T`
4. Project onto top-k eigenvectors: `Z = XV_k`

Properties:
- Uncorrelated components
- Minimizes reconstruction error among linear projections
- Sensitive to scaling (standardize first)
- Assumes linear structure

**Kernel PCA**: extends to nonlinear via kernel trick — compute PCA in implicit feature space.

### LDA (Linear Discriminant Analysis)

Supervised dimensionality reduction: find projection maximizing class separation.

Objective: maximize between-class variance / within-class variance:

```
w* = argmax_w (w^T S_B w) / (w^T S_W w)
```

where `S_B` = between-class scatter, `S_W` = within-class scatter.

Solution: generalized eigenvalue problem `S_B w = λ S_W w`. Unlike PCA, LDA uses class labels — for classification, not just visualization.

### ICA (Independent Component Analysis)

Finds linear transformation making components statistically independent and non-Gaussian. Unlike PCA (uncorrelated), ICA finds truly independent sources.

Model: `x = As` where `s` are independent sources, `A` is mixing matrix. Goal: recover `s` from `x`.

Algorithms: FastICA (Hyvärinen), Infomax. Applications: EEG signal separation, audio source separation, fMRI analysis.

### NMF (Non-negative Matrix Factorization)

Factorize `X ≈ WH` where `W, H ≥ 0`. Parts-based representation — useful for interpretability (facial features, topic modeling). KL-divergence or Frobenius norm objectives.

## Nonlinear manifold learning

Assumes data lies on low-dimensional manifold embedded in high-dimensional space.

### Isomap

Isometric Mapping: preserve geodesic distances along manifold.

1. Build k-NN graph
2. Compute geodesic distances via shortest paths
3. Classical MDS on geodesic distances

Handles nonlinear manifolds (swiss roll, curved surfaces) that PCA can't.

### LLE (Locally Linear Embedding)

Preserve local linear relationships:

1. For each point, find k nearest neighbors
2. Compute weights reconstructing point from neighbors
3. Find low-dimensional embedding preserving weights

Preserves local structure well; sensitive to noise.

### Laplacian Eigenmaps

Build similarity graph, compute graph Laplacian, embed using smallest eigenvectors. Related to spectral clustering.

### t-SNE

t-Distributed Stochastic Neighbor Embedding (Maaten & Hinton, 2008). Excellent for visualization.

**Algorithm**:
1. Compute pairwise similarities in high-D: `p_{j|i} = exp(-||x_i-x_j||²/2σ²) / Σ_k exp(-||x_i-x_k||²/2σ²)`
2. In low-D, use Student-t distribution: `q_{ij} = (1+||y_i-y_j||²)^{-1} / Σ_{k≠l}(1+||y_k-y_l||²)^{-1}`
3. Minimize KL divergence `KL(P||Q) = Σ p_{ij} log(p_{ij}/q_{ij})`

Properties:
- Preserves local neighborhoods well
- Does NOT preserve global structure reliably
- Sensitive to perplexity parameter
- Non-parametric (can't embed new points directly)
- Slow for large datasets (`O(n²)`)

### UMAP

Uniform Manifold Approximation and Projection (McInnes et al., 2018). Addresses t-SNE limitations.

Based on Riemannian geometry and algebraic topology:
1. Construct fuzzy simplicial set representation
2. Optimize low-D embedding via cross-entropy

Advantages over t-SNE:
- Faster (`O(n log n)` approximate)
- Better global structure preservation
- Theoretically grounded
- More reproducible
- Can embed new points (parametric UMAP)

## Autoencoders

Neural networks that learn compressed representations:

```
Encoder: x → z = f(x)    (compress to bottleneck)
Decoder: ẑ → x̂ = g(z)   (reconstruct)
```

Trained to minimize reconstruction error `||x - x̂||²`. The bottleneck `z` is a learned low-dimensional representation.

### Variants

- **Denoising autoencoder**: reconstruct clean input from corrupted input — learns robust features.
- **Sparse autoencoder**: add sparsity penalty on hidden activations — interpretable features.
- **Contractive autoencoder**: penalize Jacobian norm — robust representations.
- **Variational autoencoder (VAE)**: learn probabilistic latent space (see companion treatise).
- **Adversarial autoencoder**: match latent distribution to prior via adversarial training.

### Applications

- Anomaly detection (high reconstruction error = anomaly)
- Feature learning for downstream tasks
- Data compression
- Generative modeling (VAE, GAN-based)

## Supervised dimensionality reduction

### LDA (mentioned above)

Uses class labels for supervised projection.

### Neighborhood Components Analysis (NCA)

Learns linear transformation optimizing k-NN classification performance. Gradient-based, differentiable.

### Large Margin Nearest Neighbor (LMNN)

Learns Mahalanobis metric for k-NN classification.

## Choosing a method

| Method | Type | Preserves | Best for | Scalability |
|--------|------|-----------|----------|-------------|
| PCA | Linear | Variance | Linear structure, preprocessing | Excellent |
| LDA | Linear | Class separation | Supervised classification | Excellent |
| ICA | Linear | Independence | Signal separation | Good |
| Isomap | Nonlinear | Geodesic distances | Manifold structure | Moderate |
| LLE | Nonlinear | Local linearity | Local structure | Poor |
| t-SNE | Nonlinear | Local neighborhoods | Visualization | Poor |
| UMAP | Nonlinear | Local + global | Visualization, clustering | Good |
| Autoencoder | Nonlinear | Reconstruction | Feature learning | Good |

## Practical considerations

### Preprocessing

- **Standardization**: essential for PCA, distance-based methods.
- **Outlier removal**: outliers distort PCA, t-SNE.
- **Missing data**: imputation before reduction.

### Parameter selection

- **Number of components**: elbow plot, scree plot, explained variance ratio.
- **t-SNE perplexity**: typically 5-50, affects cluster granularity.
- **UMAP neighbors**: controls local vs. global balance.

### Interpretation

- PCA: loadings show feature contributions.
- t-SNE/UMAP: visual inspection only, distances not meaningful.
- Autoencoders: decoder weights less interpretable than PCA loadings.

## Applications

- **Visualization**: explore high-dimensional data (single-cell RNA-seq, embeddings).
- **Preprocessing**: reduce dimensionality before classification/regression.
- **Compression**: store/transmit data efficiently.
- **Feature learning**: representations for downstream tasks.
- **Noise reduction**: project onto top components.
- **Anomaly detection**: unusual points in reduced space.

## References within the treatise

Jolliffe & Cadima (2016); Maaten & Hinton (2008); McInnes et al. (2018); Roweis & Saul (2000) LLE; Tenenbaum et al. (2000) Isomap; Hyvärinen (1999) FastICA.

## Worked example: PCA by hand

To make the mechanics concrete, consider four two-dimensional points that roughly lie along a diagonal trend:

```
x1 = (1, 1),  x2 = (2, 2),  x3 = (3, 2),  x4 = (4, 3)
```

**Step 1 — center the data.** The mean is `μ = (2.5, 2)`, so the centered points are `(-1.5,-1), (-0.5,0), (0.5,0), (1.5,1)`.

**Step 2 — covariance matrix.** With `n = 4`,

```
Σ = (1/4) Σ_i x_i x_iᵀ = [[1.25, 0.75], [0.75, 0.5]]
```

**Step 3 — eigendecomposition.** The eigenvalues are the roots of `det(Σ - λI) = 0`, i.e. `(1.25-λ)(0.5-λ) - 0.75² = 0`, giving `λ₁ ≈ 1.64` and `λ₂ ≈ 0.11`. The eigenvector for `λ₁` satisfies `(1.25-1.64)w₁ + 0.75 w₂ = 0`, yielding `w₁ ≈ (0.90, 0.44)` (normalized). This is the first principal component: a direction slightly steeper than the `y = x` diagonal.

**Step 4 — projection.** Projecting the centered data onto `w₁` gives scores approximately `-1.77, -0.56, 0.31, 1.77` — the data collapses cleanly onto a line. Projecting onto the second component `w₂ ≈ (-0.44, 0.90)` gives small residuals `-0.23, 0.25, -0.25, 0.23`, confirming that `PC1` explains `λ₁/(λ₁+λ₂) ≈ 94%` of total variance.

The same result is obtained by SVD: `X = UΣVᵀ`, and the right singular vectors `V` are exactly the eigenvectors of `XᵀX` — this is why `PCA` and `SVD` are interchangeable in practice.

## Choosing the number of components

The number `k` of retained components is a modeling choice with no universal answer. The standard tools:

- **Scree plot**: plot eigenvalues in decreasing order. Look for the "elbow" where the curve flattens. The intuition is that components beyond the elbow explain mostly noise-level variance. Scree plots are subjective; two analysts may pick different `k`.
- **Cumulative explained variance**: choose the smallest `k` such that `Σ_{i≤k} λᵢ / Σ_all λᵢ ≥ threshold`, commonly 0.80–0.95. In genomics and chemometrics thresholds near 0.90 are common; for visualization pipelines people often just take `k = 2` or `3`.
- **Cross-validated reconstruction error**: hold out data, fit PCA on the training fold, measure reconstruction error on the held-out fold for each `k`, and pick the minimizer. This is more principled than the elbow but costs more compute.
- **Downstream task performance**: when PCA is preprocessing for classification, select `k` by cross-validated classification accuracy rather than variance explained — a component with small variance can still be highly predictive (e.g., a rare but diagnostic biomarker).

A subtlety: eigenvalues computed on training data are optimistic estimates of population variance explained when `p` is comparable to `n`. When `p > n`, at most `n-1` components are nonzero and the top eigenvalues are inflated — this is the regime where sparse PCA and probabilistic PCA variants matter.

## The linear autoencoder theorem

A useful theoretical anchor: a linear autoencoder with a `k`-dimensional bottleneck and squared reconstruction loss learns (up to rotation) the same subspace as PCA. Proof sketch: minimize `||X - Z Wᵀ||²_F` over encoder weights `Z = X B` and decoder `W`, subject to an orthogonality constraint on `W`. The solution sets the columns of `W` equal to the top-`k` eigenvectors of the sample covariance matrix. With nonlinear activation functions or multiple layers, the autoencoder generalizes PCA — it can capture nonlinear manifolds — but the optimization landscape becomes non-convex and results depend on initialization.

Practical consequences:

- If you only need linear compression, PCA is faster, deterministic, and needs no tuning — use it.
- Autoencoders earn their keep when the bottleneck representation must feed a nonlinear decoder, or when denoising/sparse/contractive objectives are wanted.
- The encoder weights of a trained autoencoder are not directly comparable across runs because the latent coordinates are only identified up to invertible linear transformations.

## Failure modes and counterexamples

**PCA fails on nonlinear structure.** Points arranged on a circle in 2D have equal variance in every direction; PCA finds no preferred axis and the 1-D projection is meaningless. Points on a swiss-roll manifold are collapsed by PCA because variance is dominated by the roll's extent, not its intrinsic coordinates. Kernel PCA with an RBF kernel can capture some of this structure, but choosing the kernel bandwidth is delicate.

**t-SNE can invent structure.** Because t-SNE optimizes neighborhood preservation at multiple scales simultaneously, it can split a single Gaussian blob into several tight clusters when perplexity is small, or merge distinct clusters when perplexity is large. Distances between clusters in a t-SNE plot are essentially meaningless — only within-cluster neighborhoods are trustworthy. This is a well-documented artifact, not a bug in a particular implementation.

**UMAP preserves more global structure but is not distance-faithful either.** UMAP's fuzzy simplicial set construction means that the low-dimensional embedding approximates membership strengths in a weighted graph, not Euclidean distances. Two points far apart in the embedding can still be close on the manifold if they sit in a sparse region. Cross-entropy optimization also produces embeddings that vary with the random initialization unless a fixed seed and `n_neighbors`/`min_dist` are set.

**Isomap and LLE fail on disconnected or noisy manifolds.** Isomap's geodesic distances are shortest paths on a k-NN graph; a single bad edge bridging two clusters corrupts all downstream distances. LLE's locally linear weights become meaningless when the neighborhood is not actually linear — e.g., near sharp curvature or in the presence of noise the reconstruction weights explode. Both methods are also `O(n²)` memory and effectively unusable beyond a few tens of thousands of points without approximation.

**LDA assumes shared covariance.** When class covariances genuinely differ, LDA's linear boundary is misspecified and QDA (or a kernel method) does better. LDA also breaks down when `n` per class is smaller than the feature dimension — the within-class scatter matrix becomes singular; regularized LDA fixes this.

## Pseudocode: t-SNE

```
Input: data X ∈ R^{n×d}, target dim m (usually 2), perplexity P
1. For each i, set σ_i via binary search so that the perplexity of
   P_{·|i} equals P:
       P_{j|i} = exp(-||x_i - x_j||² / 2σ_i²) / Σ_{k≠i} exp(-||x_i - x_k||² / 2σ_i²)
2. Symmetrize: P_{ij} = (P_{j|i} + P_{i|j}) / 2; normalize so Σ P_{ij} = 1.
3. Initialize Y ∈ R^{n×m} randomly (small Gaussian) or via PCA.
4. Repeat until convergence:
     a. Compute q_{ij} ∝ (1 + ||y_i - y_j||²)^{-1} for all i≠j; normalize.
     b. Gradient: ∂KL/∂y_i = 4 Σ_j (p_{ij} - q_{ij})(y_i - y_j)(1+||y_i-y_j||²)^{-1}
     c. Update Y with gradient descent (or Barnes-Hut approximation for speed).
5. Return Y.
```

The gradient has a nice interpretation: attractive forces between pairs with high `p_{ij}` and repulsive forces between all pairs weighted by `q_{ij}`. The heavy-tailed Student-t kernel in the low-dimensional space gives moderate-distance pairs a repulsive push that prevents collapse — this is why t-SNE clusters separate so cleanly.

For large `n`, exact t-SNE is `O(n²)` per iteration; Barnes-Hut t-SNE approximates repulsive forces with a quadtree in `O(n log n)`, and FFT-based interpolation methods reduce it further. UMAP sidesteps this by building a k-NN graph once (`O(n log n)` approximate) and optimizing cross-entropy only over graph edges plus negative sampling.

## Parameter sensitivity and reproducibility

- **t-SNE perplexity**: roughly the effective number of neighbors each point considers. Values 5–50 are typical; small values fragment clusters, large values merge them. Perplexity should be smaller than the smallest cluster you care about.
- **UMAP n_neighbors**: analogous to perplexity but also controls the balance between local and global structure. `min_dist` controls how tightly points pack — small values produce clumped clusters, large values produce diffuse clouds.
- **PCA k**: deterministic given the data; no seed sensitivity.
- **Autoencoders**: results depend on initialization, architecture, and training budget; always fix seeds and report multiple runs for small datasets.

Reproducibility note: t-SNE and UMAP results are not stable across runs unless seeds are fixed, and even then small library versions can change nearest-neighbor approximations. For publication-quality visualizations, fix the random seed, report perplexity/`n_neighbors`, and ideally show multiple parameter settings.

## Multidimensional scaling and spectral embedding

Two methods complete the standard toolkit and deserve explicit mention because they bridge linear and nonlinear regimes.

**Classical MDS** takes a matrix of pairwise distances (or dissimilarities) `D` and finds a low-dimensional configuration whose Euclidean distances match `D`. The algorithm double-centers the squared-distance matrix `B = -½ J D² J` (where `J` is the centering matrix) and takes the top eigenvectors of `B` scaled by the square roots of their eigenvalues. Classical MDS applied to Euclidean distances recovers exactly the PCA projection — a fact that explains why MDS and PCA agree on Euclidean data and diverge once distances are non-Euclidean.

**Laplacian eigenmaps** (Belkin & Niyogi, 2003) build a weighted k-NN graph with weights `W_ij = exp(-||x_i - x_j||² / σ²)` and embed using the eigenvectors of the graph Laplacian `L = D - W` corresponding to its smallest nonzero eigenvalues. The solution minimizes `Σ_ij W_ij ||y_i - y_j||²` subject to a variance constraint — a quadratic form that penalizes mapping neighbors far apart. Spectral embedding is closely related to spectral clustering: the same eigenvectors that give a good embedding often give good cluster assignments.

**Sammon mapping** is a nonlinear stress-minimization method that preserves small distances preferentially, weighting pairs by `1/d_ij`. It is elegant but `O(n²)` and rarely competitive with modern methods.

## Practical pipeline example

A typical visualization pipeline for, say, single-cell RNA-seq data with 20,000 cells and 2,000 genes:

1. **Normalize** counts (e.g., library-size normalization), then `log1p` transform.
2. **Select highly variable genes** (a feature-selection step, not dimensionality reduction proper).
3. **Standardize** each gene to zero mean, unit variance.
4. **PCA to ~50 components** — this denoises and makes downstream methods tractable; t-SNE/UMAP on 2,000 raw dimensions would be dominated by noise.
5. **UMAP on the 50 PCs** to 2-D for visualization, with `n_neighbors ≈ 15` and `min_dist ≈ 0.1` as reasonable starting values.
6. **Cluster** in the 50-D PC space (e.g., Leiden/Louvain on a k-NN graph) rather than in the 2-D embedding, because cluster boundaries in 2-D t-SNE/UMAP plots are distorted.

This ordering — reduce linearly, then visualize nonlinearly, then cluster in the higher-dimensional latent space — is the standard workflow precisely because each method is good at what the others are bad at.

## Exercises

1. Compute PCA by hand for the dataset `x1=(1,0), x2=(2,1), x3=(3,1), x4=(4,2)`. Report eigenvalues, first principal component, and the variance explained.
2. Prove that the first principal component maximizes `wᵀΣw` subject to `||w|| = 1`. (Hint: Lagrange multipliers reduce to an eigenvalue equation.)
3. Construct a 2-D dataset where t-SNE with perplexity 5 splits a single Gaussian blob into multiple clusters. Explain why this happens using the gradient formula.
4. A colleague claims "UMAP distances are meaningful because it preserves manifold distances." Evaluate this claim and describe two experiments that would test it.
5. When would you prefer LDA over PCA for dimensionality reduction, and what goes wrong with LDA when classes have different covariance matrices?
6. Implement a linear autoencoder with a 1-D bottleneck on a 2-D dataset and verify empirically that its latent coordinate correlates with PC1.

## Further reading

- Jolliffe, *Principal Component Analysis* (2nd ed., Springer, 2002) — the standard reference.
- van der Maaten & Hinton (2008), "Visualizing Data using t-SNE" — the original paper with the KL-divergence objective.
- McInnes, Healy & Melville (2018), "UMAP" — arXiv:1802.03426.
- Roweis & Saul (2000), "Nonlinear Dimensionality Reduction by Locally Linear Embedding" — LLE.
- Tenenbaum, de Silva & Langford (2000), "A Global Geometric Framework for Nonlinear Dimensionality Reduction" — Isomap.
- Bengio, Courville & Vincent (2013), "Representation Learning: A Review and New Perspectives" — autoencoders and feature learning survey.
- Hastie, Tibshirani & Friedman, *The Elements of Statistical Learning* (2nd ed.), Ch. 14 — dimension reduction chapter covering PCA, LDA, and MDS.
