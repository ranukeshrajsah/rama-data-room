---
id: clustering
title: "Clustering: Algorithms, Evaluation, and Applications"
domain: machine_learning
subdomain: unsupervised
abstract: "A detailed treatise on clustering algorithms: partitioning (k-means, k-medoids), hierarchical methods, density-based approaches, model-based clustering, spectral methods, and cluster evaluation metrics."
keywords: ["clustering", "k-means", "hierarchical clustering", "DBSCAN", "Gaussian mixture", "cluster evaluation"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Jain, A. K. (2010). Data clustering: 50 years beyond K-means. Pattern Recognition Letters, 31(8), 651–666."
  - "Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning, 2nd ed. Springer."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/08_clustering.md
document_type: document
last_reviewed: 2026-11-25
---

# Clustering

## The clustering problem

Clustering partitions data into groups such that points within a cluster are similar and points across clusters are dissimilar. Unlike classification, there's no ground truth — clustering discovers structure. The fundamental challenge: different algorithms find different "correct" partitions; there's no universally right answer.

### Similarity measures

- **Euclidean distance**: `d(x,y) = ||x-y||` — standard for continuous data.
- **Manhattan distance**: `d(x,y) = Σ|x_i - y_i|` — robust to outliers.
- **Cosine similarity**: `cos(x,y) = x·y/(||x||·||y||)` — for high-dimensional sparse data (text).
- **Correlation distance**: `1 - corr(x,y)` — for time series.
- **Mahalanobis distance**: accounts for covariance structure.
- **Jaccard similarity**: for sets/binary data.

## Partitioning methods

### K-means

Minimizes within-cluster sum of squares:

```
J = Σ_{i=1}^k Σ_{x∈C_i} ||x - μ_i||²
```

Algorithm (Lloyd's):
1. Initialize centroids (k-means++ for better initialization)
2. Assign each point to nearest centroid
3. Update centroids as cluster means
4. Repeat until convergence

Properties: converges to local optimum, `O(n·k·d·iterations)` per run, assumes spherical equal-variance clusters. Sensitive to outliers and initialization.

**K-means++ initialization**: probabilistic seeding spreading centroids apart — dramatically improves convergence.

**Bisecting k-means**: recursively split largest cluster — often better than standard k-means.

### K-medoids (PAM)

Like k-means but uses actual data points (medoids) as centers instead of means. More robust to outliers, works with any distance metric. Computationally more expensive (`O(n²)` per iteration).

### Fuzzy c-means

Soft clustering: each point has membership degree `u_ij ∈ [0,1]` in each cluster. Objective:

```
J = Σ_i Σ_j u_ij^m ||x_i - c_j||²
```

where `m > 1` controls fuzziness. Useful when clusters overlap.

## Hierarchical clustering

Builds nested cluster hierarchy as dendrogram.

### Agglomerative (bottom-up)

Start with each point as singleton cluster; iteratively merge closest pair. Linkage criteria:

- **Single linkage**: minimum distance between clusters — can chain, sensitive to noise.
- **Complete linkage**: maximum distance — compact clusters.
- **Average linkage**: mean distance — compromise.
- **Ward's method**: minimize increase in within-cluster variance — often best.
- **Centroid/median linkage**: distance between centroids.

Complexity: `O(n²)` memory, `O(n³)` time naive; `O(n²)` with priority queue. Cut dendrogram at desired level.

### Divisive (top-down)

Start with one cluster, recursively split. Rare in practice due to computational cost.

### BIRCH

Balanced Iterative Reducing and Clustering using Hierarchies: builds CF-tree (clustering feature tree) summarizing data, then clusters summaries. Scales to large datasets.

## Density-based clustering

### DBSCAN

Density-Based Spatial Clustering of Applications with Noise (Ester et al., 1996). Finds clusters as dense regions separated by sparse regions.

Parameters: `ε` (neighborhood radius), `minPts` (minimum points for core point).

Point classification:
- **Core point**: has ≥ minPts neighbors within ε
- **Border point**: within ε of core point but not core itself
- **Noise point**: neither core nor border

Advantages: finds arbitrary shapes, handles outliers, doesn't need `k`. Disadvantages: struggles with varying densities, parameter sensitivity.

### OPTICS

Ordering Points To Identify Clustering Structure: extends DBSCAN to handle varying densities via reachability plot. Produces cluster ordering rather than hard assignment.

### HDBSCAN

Hierarchical DBSCAN (Campello et al., 2013): builds hierarchy of DBSCAN clusterings across ε values, extracts most stable clusters. More robust to parameters, handles varying densities better.

## Model-based clustering

### Gaussian Mixture Models (GMM)

Assumes data from mixture of `k` Gaussians:

```
p(x) = Σ_{j=1}^k π_j N(x | μ_j, Σ_j)
```

Fit by EM algorithm:
- **E-step**: compute responsibilities `r_ij = π_j N(x_i|μ_j,Σ_j) / Σ_l π_l N(x_i|μ_l,Σ_l)`
- **M-step**: update `π_j`, `μ_j`, `Σ_j` using responsibilities

Soft assignments, probabilistic, provides density estimates. Model selection via BIC/AIC.

### Other model-based

- **Hidden Markov Models**: temporal sequences.
- **Latent Dirichlet Allocation**: topic modeling for text.
- **Bayesian nonparametric**: infinite mixture models (Dirichlet process mixtures) — don't need to specify `k`.

## Spectral clustering

Uses graph Laplacian eigenvectors:

1. Build similarity graph (k-NN or ε-ball)
2. Compute normalized Laplacian `L = I - D^{-1/2} W D^{-1/2}`
3. Take eigenvectors of smallest eigenvalues
4. Cluster in eigenvector space (k-means)

Handles non-convex cluster shapes that k-means misses. Related to normalized cuts (Shi & Malik, 2000).

## Deep clustering

Neural approaches learn representations then cluster:

- **DEC** (Deep Embedded Clustering, Xie et al., 2016): autoencoder + clustering layer, jointly optimize reconstruction and clustering.
- **IDEC**: improved with reconstruction to preserve local structure.
- **Contrastive clustering** (Li et al., 2021): contrastive learning for cluster-friendly representations.
- **SCAN** (Semantic Clustering): nearest-neighbor consistency classification.

## Cluster evaluation

No ground truth makes evaluation challenging.

### Internal metrics (no labels needed)

- **Silhouette score**: `(b - a) / max(a, b)` where `a` = mean intra-cluster distance, `b` = mean nearest-cluster distance. Range [-1,1]; higher is better.
- **Calinski-Harabasz index**: ratio of between-cluster to within-cluster dispersion.
- **Davies-Bouldin index**: average similarity between clusters; lower is better.
- **Dunn index**: ratio of minimum inter-cluster distance to maximum intra-cluster distance.

### External metrics (with ground truth)

- **Rand index**: probability that pair assignments agree.
- **Adjusted Rand index (ARI)**: Rand index corrected for chance.
- **Normalized mutual information (NMI)**: mutual information normalized by entropies.
- **Purity**: fraction of points in majority class per cluster.
- **Fowlkes-Mallows index**: geometric mean of precision and recall for pairs.

### Stability

Do clusters persist across:
- Different random seeds?
- Resampled data?
- Parameter perturbations?
- Different algorithms?

## Choosing k

- **Elbow method**: plot within-cluster variance vs. k, look for elbow.
- **Silhouette analysis**: choose k maximizing average silhouette.
- **Gap statistic**: compare to null reference distribution.
- **Domain knowledge**: sometimes k is determined by application.

## Applications

- **Customer segmentation**: marketing, churn prediction.
- **Document clustering**: topic discovery, organization.
- **Image segmentation**: region detection.
- **Anomaly detection**: points far from any cluster.
- **Bioinformatics**: gene expression clustering, single-cell analysis.
- **Social network analysis**: community detection.

## Practical considerations

### Preprocessing

- **Standardization**: essential for distance-based methods.
- **Dimensionality reduction**: PCA before clustering high-dimensional data.
- **Outlier removal**: outliers can distort clusters.

### Algorithm selection

- **K-means**: large datasets, spherical clusters, known k.
- **Hierarchical**: need dendrogram, unknown k, small-medium data.
- **DBSCAN**: arbitrary shapes, unknown k, outliers present.
- **GMM**: probabilistic assignments, density estimation needed.
- **Spectral**: non-convex shapes, graph-structured data.

### Scalability

- **Mini-batch k-means**: for very large datasets.
- **BIRCH**: hierarchical clustering for large data.
- **Approximate methods**: LSH, random projections for similarity search.

## References within the treatise

Jain (2010); Hastie, Tibshirani & Friedman (2009); Ester et al. (1996) DBSCAN; Campello et al. (2013) HDBSCAN; Xie et al. (2016) DEC; Shi & Malik (2000) normalized cuts.

## Worked example: Lloyd's algorithm trace

Dataset in 1-D: `x = {1, 2, 3, 8, 9, 10}`, `k = 2`, initial centroids `μ₁ = 1`, `μ₂ = 8`.

**Iteration 1 — assignment:**

| Point | d to μ₁=1 | d to μ₂=8 | Assigned |
|---|---|---|---|
| 1 | 0 | 7 | C₁ |
| 2 | 1 | 6 | C₁ |
| 3 | 2 | 5 | C₁ |
| 8 | 7 | 0 | C₂ |
| 9 | 8 | 1 | C₂ |
| 10 | 9 | 2 | C₂ |

`C₁ = {1,2,3}`, `C₂ = {8,9,10}`.

**Iteration 1 — update:** `μ₁ = 2`, `μ₂ = 9`.

**Iteration 2 — assignment:** `x=3`: `|3−2|=1` vs `|3−9|=6` → C₁; `x=8`: `|8−2|=6` vs `|8−9|=1` → C₂. Same assignments.

**Iteration 2 — update:** `μ₁ = 2`, `μ₂ = 9` — unchanged → **converged**.

Final `J = [(1−2)²+(2−2)²+(3−2)²] + [(8−9)²+(9−9)²+(10−9)²] = 2 + 2 = 4`.

**Bad initialization:** `μ₁ = 1`, `μ₂ = 2`. Assignment: `C₁ = {1}`, `C₂ = {2,3,8,9,10}` (x=2 ties? `|2−1|=1` vs `|2−2|=0` → C₂). Update: `μ₁=1`, `μ₂=6.4`. Next iteration `x=3`: `|3−1|=2` vs `|3−6.4|=3.4` → C₁! Now `C₁={1,3}`, `C₂={2,8,9,10}`, `μ₁=2`, `μ₂=7.25`. Next: `x=2` → `|2−2|=0` vs `|2−7.25|=5.25` → C₁; `x=3` → `|3−2|=1` vs `|3−7.25|=4.25` → C₁; `x=8` → C₂. `C₁={1,2,3}`, `C₂={8,9,10}` — converges to same optimum this time, but took extra iterations. With different data it could get stuck.

## DBSCAN worked example

Points on a line: `{1, 2, 3, 10, 11, 12, 20}`, `ε = 3`, `minPts = 3`.

Neighborhoods (`ε=3` ball):
- `x=1`: `{1,2,3}` → 3 points = minPts → **core**
- `x=2`: `{1,2,3}` → **core**
- `x=3`: `{1,2,3,10}`? `|3−10|=7 > 3` → `{1,2,3}` → **core**
- `x=10`: `{8..13}` ∩ data = `{10,11,12}` → **core**
- `x=11`: `{10,11,12}` → **core**
- `x=12`: `{10,11,12}` → **core**
- `x=20`: `{17..23}` ∩ data = `{20}` → 1 point < minPts → **noise**

Clusters: density-reachable from core points → `{1,2,3}` and `{10,11,12}`; `20` is noise. DBSCAN finds both clusters without knowing `k=2` and correctly identifies the outlier.

**Varying density failure:** if the left cluster were `{1, 1.5, 2, 2.5, 3}` (denser) and right `{10, 15, 20}` (sparser), a single `ε` might merge or split incorrectly — this is the motivation for OPTICS/HDBSCAN.

## Hierarchical linkage comparison

For clusters `A = {a₁, a₂}` and `B = {b₁}` with distances: `d(a₁,b₁) = 1`, `d(a₂,b₁) = 10`, `d(a₁,a₂) = 5`:

| Linkage | Distance A–B | Behavior |
|---|---|---|
| Single | `min(1, 10) = 1` | Merges on one close pair — chaining risk |
| Complete | `max(1, 10) = 10` | Requires all pairs close — compact clusters |
| Average | `(1+10)/2 = 5.5` | Compromise |
| Ward | Variance increase | Minimizes within-cluster SSE — usually best |
| Centroid | `d(centroid_A, b₁)` | Can produce inversions (dendrogram crosses) |

**Chaining example:** single linkage on `{0, 1, 2, ..., 10}` with `ε`-like threshold merges everything into one cluster because each point is close to its neighbor — even though endpoints are far apart. Complete linkage would keep them separate until the threshold reaches 10.

## Silhouette score computation

For point `i` in cluster `C`:

- `a(i)` = mean distance to other points in `C`
- `b(i)` = mean distance to points in the *nearest* other cluster
- `s(i) = (b(i) − a(i)) / max(a(i), b(i))`

Example: point `i` with `a(i) = 2`, `b(i) = 6` → `s(i) = (6−2)/6 = 0.67` — well-clustered. If `a(i) = 5`, `b(i) = 4` → `s(i) = (4−5)/5 = −0.2` — closer to another cluster than its own (misassigned).

Mean silhouette over all points ∈ [−1, 1]; typical good clusterings score > 0.5. Used to select `k` for k-means: run for `k = 2..15`, pick `k` with highest mean silhouette. Caveat: silhouette assumes roughly convex clusters — it penalizes valid non-convex structures.

## GMM EM worked example

Two-component 1-D GMM, `π = (0.5, 0.5)`, `μ = (0, 5)`, `σ = 1`. Point `x = 2`:

**E-step:**

```
N(2|0,1) = 0.054 · 0.5 = 0.027
N(2|5,1) = 0.0044 · 0.5 = 0.0022
r_1 = 0.027/(0.027+0.0022) = 0.925   (92.5% component 1)
r_2 = 0.075
```

Point `x = 3`:

```
N(3|0,1) = 0.0044 · 0.5 = 0.0022
N(3|5,1) = 0.054 · 0.5 = 0.027
r_1 = 0.075, r_2 = 0.925
```

The decision boundary is at `x = 2.5` where responsibilities are equal. **M-step** would update `μ_j` as responsibility-weighted means — points near boundaries contribute fractionally to both components.

## Spectral clustering steps

1. Build similarity graph: `W_ij = exp(−||x_i − x_j||²/2σ²)` for k-NN or ε-ball neighbors.
2. Compute degree matrix `D` (diagonal of row sums) and normalized Laplacian `L = I − D^{−1/2} W D^{−1/2}`.
3. Compute the `k` eigenvectors of `L` with smallest eigenvalues → embedding matrix `U ∈ R^{n×k}`.
4. Run k-means on rows of `U` (normalized to unit length).

The eigenvectors corresponding to small eigenvalues vary slowly across the graph — they encode cluster membership. This handles non-convex shapes (e.g., two interleaved moons) that k-means cannot separate in original space.

## Choosing k and validating clusters

**Elbow method**: plot within-cluster SSE vs. `k`; look for the "elbow" where adding clusters stops helping much. Subjective; works when clusters are well-separated.

**Silhouette**: maximize mean silhouette — more principled than elbow.

**Gap statistic**: compare `log W_k` to expected `log W_k` under null reference (uniform data); choose smallest `k` where `Gap(k) ≥ Gap(k+1) − s_{k+1}`.

**Stability**: resample data, re-cluster, measure agreement (ARI) across runs — stable clusters persist under perturbation.

**Domain knowledge**: sometimes `k` is fixed by application (e.g., 5 customer segments for marketing).

## Exercises

1. **K-means trace.** Run Lloyd's algorithm on `x = {2, 3, 10, 11, 12}` with `k=2`, `μ₁=2`, `μ₂=10`. Show assignments, updates, and final `J`.

2. **DBSCAN parameters.** For points `{0, 1, 2, 10, 11, 12, 13}`, find `ε` and `minPts` that yield two clusters plus noise at `x=13`. Explain your choice.

3. **Linkage comparison.** Given clusters `A={0,1}`, `B={5,6}`, `C={10}`, compute single/complete/average linkage distances between all pairs and describe the merge order.

4. **Silhouette.** For clusters `A={(0,0),(0,1),(1,0)}` and `B={(5,5),(5,6),(6,5)}`, compute `s(i)` for point `(0,1)` using Euclidean distance.

5. **GMM responsibilities.** For `π=(0.5,0.5)`, `μ=(0,10)`, `σ=2`, compute `r_1` for `x=4` and `x=6`.

6. **Spectral intuition.** Explain why the eigenvectors of the graph Laplacian reveal cluster structure, and what happens if the similarity graph is disconnected.

## K-means convergence proof

Lloyd's algorithm monotonically decreases the objective `J = Σ_i ||x_i − μ_{c(i)}||²`. Proof:

**Assignment step:** given fixed centroids, assigning each point to its nearest centroid minimizes `J` — any other assignment would increase at least one term.

**Update step:** given fixed assignments, setting `μ_c = (1/|C_c|) Σ_{i∈C_c} x_i` minimizes `Σ_{i∈C_c} ||x_i − μ||²`. Proof: expand `||x_i − μ||² = ||x_i||² − 2μ^Tx_i + ||μ||²`; summing and differentiating w.r.t. `μ`: `∇_μ = −2Σx_i + 2|C_c|μ = 0` → `μ = mean(C_c)`.

Since `J` is bounded below by 0 and decreases monotonically, it converges — but only to a **local optimum**, not necessarily global. This is why initialization matters.

## K-means++ initialization analysis

Standard k-means++ seeding: choose first centroid uniformly; each subsequent centroid with probability `∝ D(x)²` where `D(x)` is distance to nearest chosen centroid. This "spread out" initialization gives an expected `O(log k)`-approximation to the optimal clustering — dramatically better than random initialization's unbounded worst case. In practice, k-means++ reduces the number of restarts needed by orders of magnitude.

## External cluster validation metrics

When ground truth labels exist (e.g., known cell types), evaluate clustering against them:

**Rand Index (RI)**: fraction of point pairs where clustering and truth agree (both same-cluster or both different-cluster). Range [0,1]; high values can occur by chance with imbalanced clusters.

**Adjusted Rand Index (ARI)**: `ARI = (RI − E[RI]) / (max(RI) − E[RI])` — corrects for chance; 0 = random, 1 = perfect, negative = worse than random.

**Normalized Mutual Information (NMI)**: `NMI = 2·I(U;V)/(H(U)+H(V))` where `U` = cluster labels, `V` = true labels. Measures shared information; robust to cluster count and label permutation.

**Purity**: for each cluster, fraction of points belonging to the majority true class; average over clusters. Simple but biased toward many small clusters.

**Fowlkes-Mallows**: geometric mean of pairwise precision and recall.

## Deep clustering methods detail

**DEC** (Deep Embedded Clustering, Xie et al., 2016):

1. Pretrain autoencoder on reconstruction.
2. Initialize cluster centers via k-means on encoder embeddings.
3. Jointly optimize: reconstruction loss + KL-divergence between soft cluster assignments `q_ij` and target distribution `p_ij`.

The target `p_ij ∝ q_ij² / Σ_i q_ij` sharpens assignments — a self-training mechanism that prevents degenerate solutions.

**IDEC** adds reconstruction loss during clustering to preserve local structure — prevents the embedding from collapsing clusters that are close in input space.

**Contrastive clustering** (Li et al., 2021): learns cluster-friendly representations via contrastive learning — augmented views of the same image should get the same cluster, different images different clusters. No k-means needed; clusters emerge from the contrastive objective.

## Scalability techniques

For datasets too large for exact methods:

- **Mini-batch k-means**: update centroids using random minibatches — `O(n)` per epoch, converges faster than full-batch on large data.
- **BIRCH**: builds CF-tree (clustering feature tree) summarizing data into subclusters, then clusters summaries — `O(n)` time, `O(n)` memory.
- **CURE**: hierarchical clustering using representative points + shrinking — handles non-spherical shapes.
- **Approximate nearest neighbors**: LSH, random projections, HNSW for similarity search in high dimensions.
- **Random projections**: Johnson-Lindenstrauss lemma — project to `O(log n / ε²)` dimensions preserving distances.

## Applications detail

- **Single-cell RNA-seq**: cluster cells by gene expression to identify cell types; HDBSCAN standard for varying densities; marker genes characterize clusters.
- **Document clustering**: TF-IDF + spherical k-means or spectral clustering; topic modeling (LDA) as alternative.
- **Image segmentation**: superpixels, normalized cuts, deep clustering for unsupervised segmentation.
- **Anomaly detection**: points with low density or far from all clusters; isolation forests as alternative.
- **Community detection**: spectral clustering on graph Laplacian; modularity optimization (Louvain).
- **Customer segmentation**: RFM features + k-means/GMM; actionable segments for marketing.

## Practical preprocessing checklist

Before clustering, always:

1. **Handle missing values**: impute or drop; clustering algorithms assume complete data.
2. **Standardize features**: distance-based methods are scale-sensitive; standardization or min-max normalization is essential.
3. **Remove outliers**: extreme points distort centroids and densities; use robust methods or trim.
4. **Reduce dimensionality**: PCA or feature selection for high-dimensional data; clustering in 1000-dim space is unreliable.
5. **Choose similarity metric**: Euclidean for continuous, cosine for text/sparse, correlation for time series, Hamming for binary.
6. **Validate**: run multiple algorithms, check stability, use internal + external metrics.

## When clustering is the wrong tool

- **Supervised labels exist**: use classification, not clustering.
- **Need predictions on new data**: clustering is unsupervised; use semi-supervised or train a classifier on cluster labels.
- **Data has no cluster structure**: uniform or purely sequential data produces arbitrary partitions; check silhouette scores near 0.
- **Need interpretable rules**: clustering gives groups, not decision rules; use decision trees or rule extraction.
- **Streaming data**: batch algorithms assume fixed datasets; use online clustering (stream k-means, CluStream, DenStream) for real-time data.
