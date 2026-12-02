---
domain_id: STAT-15-059
title: Unsupervised Learning — Clustering, Dimensionality Reduction, and Anomaly Detection
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p13-15
keywords: [clustering, k-means, hierarchical clustering, DBSCAN, Gaussian mixture, PCA, dimensionality reduction, t-SNE, UMAP, anomaly detection, isolation forest]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/15_STATISTICAL_LEARNING/CH059_UNSUPERVISED_LEARNING.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Unsupervised Learning — Clustering, Dimensionality Reduction, and Anomaly Detection

## Abstract

Unsupervised learning deals with data without labels — the goal is to discover structure rather than predict outcomes. This chapter covers the three main families: **clustering** (partitioning data into groups), **dimensionality reduction** (projecting high-dimensional data to lower dimensions while preserving structure), and **anomaly detection** (identifying outliers and unusual observations). For each, we describe the algorithms, their assumptions, strengths and weaknesses, and when to use them. We emphasize that unsupervised learning is exploratory — the "right" answer depends on the data and the research question, and validation is harder than in supervised learning because there is no ground truth. We connect these methods to classical statistical techniques (mixture models, factor analysis, PCA) and to modern manifold learning (t-SNE, UMAP).

## Keywords

clustering · k-means · hierarchical clustering · DBSCAN · Gaussian mixture · PCA · dimensionality reduction · t-SNE · UMAP · anomaly detection · isolation forest

## 1. Clustering

### 1.1 The clustering problem

Given data $X = \{x_1, \ldots, x_n\}$ with $x_i \in \mathbb{R}^d$, clustering assigns each point to a cluster $c_i \in \{1, \ldots, K\}$ such that points in the same cluster are similar and points in different clusters are dissimilar. The number of clusters $K$ is often unknown.

### 1.2 k-means

**k-means** is the most widely used clustering algorithm. It minimizes the within-cluster sum of squares:

$$\min_{\{c_i\}, \{\mu_k\}} \sum_{i=1}^n \|x_i - \mu_{c_i}\|^2,$$

where $\mu_k$ is the centroid of cluster $k$. The algorithm alternates between assigning points to the nearest centroid and updating centroids as the mean of assigned points.

**Assumptions**: clusters are spherical, roughly equal in size, and well-separated.
**Strengths**: fast, simple, scales to large datasets.
**Weaknesses**: requires specifying $K$, sensitive to initialization, assumes spherical clusters, sensitive to outliers.

**Choosing $K$**: elbow method (plot within-cluster SS vs. $K$), silhouette score, gap statistic, or domain knowledge.

### 1.3 Hierarchical clustering

**Hierarchical clustering** builds a tree of clusters (dendrogram) by either:
- **Agglomerative** (bottom-up): start with each point as its own cluster, merge the closest pair until one cluster remains.
- **Divisive** (top-down): start with all points in one cluster, recursively split.

**Linkage methods**: single (nearest neighbor), complete (farthest neighbor), average (UPGMA), Ward's (minimize within-cluster variance).

**Strengths**: no need to specify $K$ in advance (cut the dendrogram later), produces a hierarchy, handles any distance metric.
**Weaknesses**: computationally expensive ($O(n^2)$ or $O(n^3)$), sensitive to outliers, doesn't scale to large datasets.

### 1.4 Density-based clustering: DBSCAN

**DBSCAN** (Ester et al. 1996) clusters based on density: a point is a core point if it has at least $\text{minPts}$ neighbors within radius $\epsilon$; border points are within $\epsilon$ of a core point; noise points are neither. Clusters are maximal sets of density-connected points.

**Strengths**: finds arbitrarily shaped clusters, handles noise, doesn't require $K$.
**Weaknesses**: requires choosing $\epsilon$ and $\text{minPts}$, struggles with varying densities, doesn't scale well.

### 1.5 Gaussian mixture models (GMM)

**GMM** assumes data are generated from a mixture of $K$ Gaussian distributions:

$$p(x) = \sum_{k=1}^K \pi_k \mathcal{N}(x \mid \mu_k, \Sigma_k).$$

Parameters are estimated by **EM algorithm**: E-step computes posterior probabilities of cluster membership; M-step updates parameters. GMM is more flexible than k-means (elliptical clusters, soft assignments, probabilistic).

**Strengths**: soft clustering, handles elliptical clusters, provides uncertainty.
**Weaknesses**: requires specifying $K$, sensitive to initialization, can overfit with full covariance.

### 1.6 Other clustering methods

- **Spectral clustering**: uses eigenvectors of the similarity matrix; effective for non-convex clusters.
- **Mean shift**: finds modes of the density; doesn't require $K$.
- **HDBSCAN**: hierarchical DBSCAN; handles varying densities better.
- **BIRCH**: balanced iterative reducing and clustering; scales to large datasets.

## 2. Dimensionality Reduction

### 2.1 Principal component analysis (PCA)

**PCA** finds the directions of maximum variance in the data and projects onto them. The first principal component is the direction of maximum variance; subsequent components are orthogonal and capture decreasing variance.

**Mathematical formulation**: PCA solves the eigenvalue problem $\Sigma v = \lambda v$ for the covariance matrix $\Sigma$. The eigenvectors are the principal components; the eigenvalues are the variances explained.

**Use cases**: visualization (2D/3D scatter plots), noise reduction (keep top components), feature extraction (use PC scores as features), preprocessing for other methods.

**Strengths**: fast, optimal for Gaussian data, interpretable loadings.
**Weaknesses**: linear only, assumes Gaussianity for optimality, sensitive to scaling.

### 2.2 Linear discriminant analysis (LDA) for dimensionality reduction

**LDA** finds directions that maximize class separation (between-class variance / within-class variance). It is supervised dimensionality reduction — requires class labels.

### 2.3 Nonlinear dimensionality reduction

- **Kernel PCA**: PCA in a kernel-induced feature space; handles nonlinear structure.
- **Isomap**: preserves geodesic distances; effective for manifold data.
- **Locally linear embedding (LLE)**: preserves local linear relationships.
- **t-SNE**: stochastic neighbor embedding; excellent for visualization but doesn't preserve global structure or distances.
- **UMAP**: uniform manifold approximation; faster than t-SNE, better preserves global structure.

**t-SNE and UMAP** are primarily for visualization — they produce 2D/3D embeddings that reveal clusters but should not be used for quantitative analysis (distances are not meaningful).

### 2.4 Matrix factorization

**Matrix factorization** decomposes a data matrix $X \approx UV'$ where $U$ and $V$ are low-rank. **Non-negative matrix factorization (NMF)** constrains $U, V \ge 0$, producing interpretable parts-based representations. **Singular value decomposition (SVD)** is the underlying linear algebra for PCA and matrix factorization.

## 3. Anomaly Detection

### 3.1 The anomaly detection problem

Given data $X = \{x_1, \ldots, x_n\}$, identify observations that are "unusual" — different from the majority. Anomalies can be errors, fraud, outliers, or novel events.

### 3.2 Statistical methods

- **Z-score**: flag observations with $|z| > 3$; assumes Gaussianity.
- **IQR method**: flag observations outside $[Q_1 - 1.5 \cdot IQR, Q_3 + 1.5 \cdot IQR]$; robust to outliers.
- **Mahalanobis distance**: accounts for correlations; $D_M(x) = \sqrt{(x - \mu)'\Sigma^{-1}(x - \mu)}$.

### 3.3 Density-based methods

- **Local outlier factor (LOF)**: compares local density of a point to its neighbors; effective for varying densities.
- **k-NN distance**: points far from their $k$ nearest neighbors are anomalous.

### 3.4 Isolation forest

**Isolation forest** (Liu et al. 2008) isolates anomalies by randomly partitioning the feature space. Anomalies are easier to isolate (fewer splits needed) than normal points. It is fast, effective, and doesn't require specifying the number of anomalies.

### 3.5 One-class SVM

**One-class SVM** finds the smallest hypersphere enclosing the data; points outside the sphere are anomalies. It is effective for high-dimensional data but requires careful tuning.

### 3.6 Worked example: detecting credit card fraud

Suppose we have transaction data with features (amount, time, merchant category, location) and want to flag fraudulent transactions. An isolation forest with 100 trees isolates anomalies in ~log(n) splits on average; fraudulent transactions (unusual amounts, unusual locations) are isolated quickly, while normal transactions require many splits. The anomaly score is $2^{-E(h(x))/c(n)}$ where $E(h(x))$ is the average path length and $c(n)$ is the expected path length for random data. Scores near 1 indicate anomalies.

The key challenge is that "anomaly" is defined relative to the training data — if the training data contain fraud, the model learns it as normal. In practice, anomaly detection is often semi-supervised: train on known-normal data, flag deviations. The false positive rate must be balanced against the cost of missed fraud — a threshold that flags 1% of transactions as anomalous may generate too many false alarms for manual review.

## 4. Worked Example: k-means vs. GMM on a Two-Cluster Dataset

Suppose we have customer data with two features (annual spending, visit frequency) and want to segment customers. We fit k-means with $K = 2$ and GMM with $K = 2$.

**k-means** assigns each customer to the nearest centroid and updates centroids iteratively. It converges quickly but assumes spherical clusters of equal variance. If the two segments have different spreads or are elliptical, k-means may split them incorrectly.

**GMM** fits two Gaussian distributions by EM. It allows different covariances per cluster, so it can capture elliptical clusters and provides posterior probabilities of membership. For a customer exactly between the two clusters, GMM gives ~0.5/0.5 probabilities, while k-means forces a hard assignment.

**Choosing $K$**: we try $K = 2, 3, 4, 5$ and compare BIC (for GMM) or silhouette score (for k-means). BIC favors the model with the best fit per parameter; silhouette measures cluster cohesion vs. separation. If BIC keeps decreasing with $K$, the data may have more clusters than expected — or the model is overfitting.

### 4.1 Clustering pitfalls

- **The curse of dimensionality**: distances become uninformative in high dimensions; clustering requires dimensionality reduction first (PCA, UMAP) or feature selection.
- **Cluster shape assumptions**: k-means assumes spheres; DBSCAN assumes density; GMM assumes Gaussians. Real clusters may be none of these.
- **Choosing $K$ is subjective**: different criteria give different answers; there is no "correct" $K$ without domain knowledge.
- **Stability**: small changes in data or initialization can produce very different clusters; bootstrap stability analysis is recommended.
- **Validation**: without labels, we cannot know if clusters are "real"; internal metrics measure cohesion/separation but not meaningfulness.

## 5. Validation in Unsupervised Learning

Unlike supervised learning, unsupervised learning has no ground truth. Validation strategies include:

- **Internal validation**: silhouette score, Calinski–Harabasz index, Davies–Bouldin index — measure cluster cohesion and separation.
- **Stability**: bootstrap or subsample the data, cluster repeatedly, and measure agreement (e.g., adjusted Rand index).
- **External validation**: if partial labels exist, compare clusters to labels.
- **Visual inspection**: for low-dimensional embeddings, plot the clusters.

### 5.1 Quantifying cluster quality

Several internal metrics quantify cluster quality without labels:

- **Silhouette score**: for each point, $s(i) = (b(i) - a(i))/\max(a(i), b(i))$ where $a(i)$ is the mean distance to points in the same cluster and $b(i)$ is the mean distance to points in the nearest other cluster. $s \in [-1, 1]$; higher is better. $s > 0.5$ indicates good clustering; $s < 0.25$ suggests weak structure.
- **Calinski–Harabasz index**: ratio of between-cluster to within-cluster dispersion; higher is better.
- **Davies–Bouldin index**: average similarity between clusters; lower is better.
- **Gap statistic**: compares within-cluster dispersion to that of a null reference distribution; chooses $K$ where the gap is maximized.

These metrics measure cohesion and separation but not meaningfulness — a dataset can have high silhouette score for meaningless clusters. Domain knowledge and stability analysis are essential complements.

## 6. Density Estimation: The Foundation of Unsupervised Learning

Many unsupervised methods are implicitly density estimators. **Kernel density estimation (KDE)** estimates $p(x)$ as a weighted average of kernels centered at the data:

$$\hat p(x) = \frac{1}{nh^d} \sum_{i=1}^n K\left(\frac{x - x_i}{h}\right),$$

where $K$ is a kernel (typically Gaussian) and $h$ is the bandwidth. KDE is the basis for mean-shift clustering, anomaly detection (low-density points are anomalous), and generative modeling. The bandwidth $h$ controls smoothness — too small gives a spiky estimate, too large oversmooths.

**Parametric density estimation** assumes a distribution family (Gaussian, mixture of Gaussians) and estimates parameters. **Nonparametric density estimation** (KDE, k-NN density) makes fewer assumptions but requires more data.

**Mixture models** generalize KDE: instead of fixed kernels, the mixture components (means, covariances, weights) are estimated by EM. GMM is the most common mixture model; other mixtures include t-distributions (robust to outliers) and Dirichlet process mixtures (automatic selection of number of components).

## 7. Representation Learning and Autoencoders

**Autoencoders** are neural networks that learn to compress data into a low-dimensional latent representation and reconstruct it. The encoder maps $x \to z$ (low-dimensional); the decoder maps $z \to \hat x$. Training minimizes reconstruction error $\|x - \hat x\|^2$. The latent representation $z$ captures the essential structure of the data — useful for dimensionality reduction, denoising, and as input to downstream supervised models.

**Variational autoencoders (VAEs)** add a probabilistic layer: the encoder outputs parameters of a distribution over $z$, and the decoder reconstructs from samples. VAEs are generative models — they can generate new data by sampling from the latent space.

**Self-supervised learning** is a modern paradigm that creates labels from the data itself: predict masked tokens (BERT), predict the next pixel (PixelCNN), or contrast augmented views (SimCLR). These methods learn representations without human labels and have revolutionized NLP and computer vision. They are unsupervised in the sense that no external labels are needed, but supervised in the sense that the task is defined.

### 7.1 Unsupervised evaluation is harder than supervised

A fundamental asymmetry: supervised learning has ground truth (test labels), so generalization is measurable; unsupervised learning has no ground truth, so "correctness" is defined by internal coherence (cluster quality, reconstruction error, density fit) rather than external validity. A clustering algorithm can achieve perfect internal metrics on meaningless clusters. This is why unsupervised results require domain validation — do the clusters correspond to meaningful groups? Do they replicate? Do they predict outcomes? The lack of ground truth is not a technical limitation but a conceptual one: unsupervised learning discovers structure, and whether that structure is meaningful is a scientific question, not a statistical one.

## 8. Advanced and Specialized Clustering Methods

Several specialized clustering methods deserve mention:

- **Spectral clustering**: constructs a similarity graph (k-NN or RBF kernel), computes the graph Laplacian, and clusters in the eigenvector space. Effective for non-convex clusters (e.g., concentric circles) where k-means fails. Scales poorly to very large datasets but is often the best choice for complex cluster shapes.
- **Mean shift**: a mode-seeking algorithm that moves each point toward the local density maximum; doesn't require specifying $K$ but is computationally expensive ($O(n^2)$).
- **Birch**: balanced iterative reducing and clustering; builds a clustering feature tree (CF-tree) for scalability to large datasets.
- **Clustering with constraints**: semi-supervised clustering incorporates must-link and cannot-link constraints; useful when partial knowledge exists.
- **Subspace clustering**: clusters data that lie on different low-dimensional subspaces; effective for high-dimensional data with heterogeneous structure.
- **Consensus clustering**: runs multiple clustering algorithms and combines their results; robust to algorithm choice and initialization.

### 8.1 Clustering vs. classification: the fundamental distinction

It is worth emphasizing that clustering is not classification. Classification uses labeled training data to learn a decision boundary; clustering discovers groups without labels. A clustering algorithm can find groups that have no predictive value, and a classifier can achieve high accuracy on data with no natural clusters. The two are complementary: clustering can reveal structure that motivates feature engineering or label definition; classification can validate whether discovered clusters correspond to meaningful categories. In practice, unsupervised methods are often used for exploration and preprocessing, with supervised methods for the final prediction task.

### 8.2 Practical guidance for clustering

For applied clustering work: (1) always visualize the data first (PCA plot, pairwise scatter); (2) try multiple algorithms and multiple values of $K$; (3) validate stability via bootstrap or subsampling; (4) interpret clusters in the context of the domain — do they correspond to meaningful groups? (5) report the method, distance metric, preprocessing, and validation metrics transparently. Clustering is exploratory — the goal is insight, not a single "correct" partition.

### 8.3 Dimensionality reduction for clustering

High-dimensional data breaks clustering: distances become uninformative (all points are roughly equidistant), and the curse of dimensionality makes density estimation impossible. The standard remedy is to reduce dimension first — PCA for linear structure, UMAP/t-SNE for visualization (though these distort distances), or autoencoders for learned representations. After reduction, clustering in the low-dimensional space is more reliable. The choice of dimensionality reduction method affects the clustering results — there is no free lunch here either.

## 9. Worked Example: Hierarchical Clustering on Gene Expression Data

Suppose we have gene expression data for 100 samples (patients) across 5,000 genes. We want to find patient subtypes. Steps:

1. **Preprocessing**: log-transform, standardize genes, reduce dimension via PCA to 50 components (captures most variance).
2. **Distance metric**: Euclidean distance on PC scores.
3. **Linkage**: Ward's method (minimizes within-cluster variance increase at each merge).
4. **Dendrogram**: plot the merge tree; cut at $K = 4$ clusters based on a large gap in merge heights.
5. **Validation**: compute silhouette score for $K = 2, 3, 4, 5$; bootstrap stability — resample patients, re-cluster, measure agreement (adjusted Rand index > 0.8 indicates stable clusters).

The resulting clusters might correspond to disease subtypes. Validation checks: do the clusters differ on clinical outcomes? Are they stable across resampling? Do they replicate in an independent cohort? These external validations are more meaningful than internal metrics.

## 10. Conclusion / Synthesis

Unsupervised learning discovers structure in unlabeled data through clustering, dimensionality reduction, and anomaly detection. Clustering partitions data into groups (k-means, hierarchical, DBSCAN, GMM); dimensionality reduction projects to lower dimensions (PCA, t-SNE, UMAP); anomaly detection identifies outliers (isolation forest, LOF, one-class SVM). All are exploratory methods — the "right" answer depends on the data and the question, and validation is harder than in supervised learning. The chapter's central lesson is that unsupervised learning is about finding structure, not predicting outcomes — and that the structure found is only as meaningful as the assumptions and validation behind it.

## Cross-References

- Chapter 57 (Statistical Learning Foundations — ERM, Bias–Variance, and Cross-Validation; STAT-15-057)
- Chapter 58 (Supervised Learning Algorithms and Ensembles; STAT-15-058)
- Chapter 60 (Machine Learning Theory — PAC, VC, Rademacher, and Conformal Prediction; STAT-15-060)
- Part VIII multivariate chapters (PCA, factor analysis, cluster analysis)
- Part XI nonparametric chapters (kernel density estimation, mixture models)

## References / Further Reading

- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer.
- Bishop, C. M. (2006). *Pattern Recognition and Machine Learning*. Springer.
- Jolliffe, I. T. (2002). *Principal Component Analysis* (2nd ed.). Springer.
- Ester, M., Kriegel, H.-P., Sander, J., & Xu, X. (1996). A density-based algorithm for discovering clusters. *KDD*.
- Liu, F. T., Ting, K. M., & Zhou, Z.-H. (2008). Isolation forest. *ICDM*.
- van der Maaten, L., & Hinton, G. (2008). Visualizing data using t-SNE. *JMLR*, 9, 2579–2605.
- McInnes, L., Healy, J., & Melville, J. (2018). UMAP: Uniform manifold approximation and projection. *arXiv*.
- McLachlan, G. J., & Peel, D. (2000). *Finite Mixture Models*. Wiley.
