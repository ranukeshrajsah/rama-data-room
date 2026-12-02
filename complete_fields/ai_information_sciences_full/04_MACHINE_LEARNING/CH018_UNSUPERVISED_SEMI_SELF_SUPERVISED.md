---
domain_id: AIIS-04-018
title: "Unsupervised, Semi-Supervised, Weakly-Supervised, and Self-Supervised Learning"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div04-05-12
keywords: [unsupervised learning, clustering, density estimation, dimensionality reduction, anomaly detection, semi-supervised learning, weak supervision, self-supervised learning, contrastive learning, masked prediction]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/04_MACHINE_LEARNING/CH018_UNSUPERVISED_SEMI_SELF_SUPERVISED.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Unsupervised, Semi-Supervised, Weakly-Supervised, and Self-Supervised Learning

## Abstract

When labels are absent, scarce, or noisy, machine learning must extract structure from the data itself. This chapter covers the unsupervised learning problem—clustering, density estimation, dimensionality reduction, manifold learning, anomaly detection, association rules, and topic modeling—then the spectrum of label-efficient paradigms: semi-supervised learning (pseudo-labeling, label propagation, consistency regularization), weak supervision (noisy, distant, incomplete labels), and self-supervised learning (contrastive, masked prediction, autoregressive, multimodal, predictive pretext tasks). Each method family is presented with its formal objective, core algorithms, theoretical motivation, failure modes, and current status, with particular attention to how self-supervised pretraining became the foundation of modern foundation models.

## Keywords

unsupervised learning, clustering, k-means, DBSCAN, hierarchical clustering, Gaussian mixtures, density estimation, PCA, dimensionality reduction, anomaly detection, semi-supervised learning, label propagation, weak supervision, self-supervised learning, contrastive learning, masked language modeling

## 1. The Unsupervised Learning Problem

Unsupervised learning seeks structure in unlabeled data $\{x_i\}_{i=1}^n \sim P_X$ without targets. Unlike supervised learning, there is no ground truth to check against: "good" structure is defined indirectly through cluster cohesion, density support, reconstruction quality, or downstream utility [ESTABLISHED]. This makes evaluation intrinsically harder—internal metrics (inertia, silhouette, likelihood) often disagree with human judgments—and motivates evaluating unsupervised representations by their usefulness on downstream supervised tasks [ESTABLISHED].

## 2. Clustering

### 2.1 Partitional methods

**k-means** minimizes within-cluster sum of squares $\sum_k \sum_{x \in C_k} \|x - \mu_k\|^2$ via Lloyd's algorithm: alternate assignment $c(x) = \arg\min_k \|x-\mu_k\|^2$ and centroid update $\mu_k = \frac{1}{|C_k|}\sum_{x\in C_k} x$. Converges to a local optimum; sensitive to initialization (k-means++ seeding helps), scale, and the spherical-cluster assumption; requires choosing $k$ (elbow, gap statistic, silhouette) [ESTABLISHED].

**Gaussian mixture models (GMMs)** replace hard assignments with soft responsibilities under a mixture $p(x) = \sum_k \pi_k \mathcal{N}(x; \mu_k, \Sigma_k)$, fit by EM:

- E-step: $\gamma_{ik} = \pi_k \mathcal{N}(x_i;\mu_k,\Sigma_k) / \sum_j \pi_j \mathcal{N}(x_i;\mu_j,\Sigma_j)$
- M-step: $\mu_k = \frac{\sum_i \gamma_{ik} x_i}{\sum_i \gamma_{ik}}$, similarly for $\Sigma_k, \pi_k$.

Full covariances capture ellipsoidal clusters; regularization needed when $n$ per cluster is small [ESTABLISHED].

### 2.2 Density-based methods

**DBSCAN** defines clusters as maximal sets of density-connected points: core points have $\ge \mathrm{min\_samples}$ neighbors within radius $\epsilon$; border points are density-reachable; everything else is noise. It discovers arbitrary shapes and needs no $k$, but struggles with varying densities [ESTABLISHED]. **HDBSCAN** builds a hierarchy of DBSCAN clusterings across $\epsilon$ and selects by stability—robust to parameter choice [ESTABLISHED].

### 2.3 Hierarchical clustering

Agglomerative methods start with singletons and merge by linkage (single, complete, average, Ward). Ward's linkage minimizes variance increase and often matches k-means quality. Complexity $O(n^2)$–$O(n^3)$ limits use to $n \lesssim 10^4$–$10^5$; approximate methods (BIRCH, scalable k-means) handle larger data [ESTABLISHED].

### 2.4 Spectral and graph clustering

Build an affinity graph $W$ (kNN or RBF kernel), compute normalized graph Laplacian $L = I - D^{-1/2} W D^{-1/2}$, and cluster the bottom eigenvectors of $L$—a relaxation of normalized cut [ESTABLISHED]. Handles non-convex clusters but is $O(n^3)$ naively; scalable approximations exist [EMERGING].

### 2.5 Deep clustering

Modern pipelines combine representation learning with clustering: train an autoencoder or self-supervised encoder, then run k-means in embedding space; or jointly optimize clustering and representation (DEC, IDEC). Deep clustering improves over raw-feature clustering on images/text but can collapse or overfit to augmentations [EMERGING].

## 3. Dimensionality Reduction and Manifold Learning

### 3.1 Linear methods

**Principal component analysis (PCA)** projects onto top eigenvectors of the covariance matrix $\Sigma = \frac{1}{n}X^\top X$ (centered), maximizing retained variance: $\max_{U: U^\top U = I_k} \mathrm{tr}(U^\top \Sigma U)$. Linear, fast, but only captures linear structure [ESTABLISHED]. **Factor analysis** and **probabilistic PCA** model $x = Wz + \mu + \epsilon$ with latent $z$—generative counterparts useful for missing data and density modeling [ESTABLISHED].

### 3.2 Manifold and nonlinear methods

**Isomap** preserves geodesic distances via shortest paths on a kNN graph; **LLE** preserves local linear reconstruction weights; **t-SNE** and **UMAP** produce 2-D visualizations by matching neighborhood distributions—excellent for visualization, but distances between clusters in t-SNE plots are not quantitatively meaningful [ESTABLISHED]. **Autoencoders** learn nonlinear bottleneck representations (Chapter 022); **VAE** adds a probabilistic latent space [ESTABLISHED]. Manifold assumption—data lie near a low-dimensional submanifold—is plausible for images/text but fails for tabular or adversarial data [CONTESTED generality].

### 3.3 Evaluation caveat

Dimensionality reduction trades information loss for tractability or visualization. There is no ground truth; quality is measured by reconstruction error, downstream task performance, or trustworthiness metrics—not by visual appeal [ESTABLISHED].

## 4. Density Estimation and Anomaly Detection

### 4.1 Density estimation

Nonparametric density estimators include **kernel density estimation** $\hat{p}(x) = \frac{1}{nh^d}\sum_i K((x-x_i)/h)$ (bandwidth $h$ controls bias–variance) and **kNN density estimates** $\hat{p}(x) \propto k/(n \cdot V_d(x, x_{(k)}))$ [ESTABLISHED]. Parametric approaches (GMMs, normalizing flows, VAEs) scale better but make stronger assumptions [ESTABLISHED]. Density estimation suffers the curse of dimensionality; in high dimensions, likelihood estimates are dominated by tail behavior and are hard to validate [ESTABLISHED].

### 4.2 Anomaly detection

Assume normal data dominate; anomalies are rare and different. Classical detectors:

- **Distance-based:** $k$-NN distance, LOF (local outlier factor—compares local density to neighbors') [ESTABLISHED].
- **Density-based:** low KDE/GMM likelihood [ESTABLISHED].
- **Reconstruction-based:** autoencoders trained on normals; high reconstruction error flags anomalies [EMERGING—can fail when anomalies reconstruct well].
- **One-class methods:** one-class SVM, isolation forests (random splits isolate anomalies faster—shorter average path lengths) [ESTABLISHED].

Open problems: anomalies may be clustered or contextual (anomalous only given context); "anomaly" needs a definition tied to the decision cost [EMERGING].

## 5. Association Rules and Pattern Mining

**Association rule mining** finds implications $A \Rightarrow B$ among items with support $\mathrm{supp}(A\cup B)$ and confidence $P(B|A) = \mathrm{supp}(A\cup B)/\mathrm{supp}(A)$. Apriori prunes via the anti-monotonicity of support; FP-growth avoids candidate generation [ESTABLISHED]. **Sequential pattern mining** extends to ordered events (PrefixSpan, GSP) [ESTABLISHED]. Modern graph-pattern and motif mining generalizes to networks [EMERGING]. Rule explosion and statistical-significance issues (multiple testing) remain challenges [ESTABLISHED].

## 6. Topic Modeling and Text Structure

**Latent Dirichlet allocation (LDA)** models documents as mixtures of $K$ topics and words as drawn from topic-word distributions: $p(w|d) = \sum_k p(k|d) p(w|k)$, fit by variational inference or collapsed Gibbs sampling [ESTABLISHED]. **Neural topic models** and **BERTopic** (embeddings + clustering + c-TF-IDF) now dominate practical use [EMERGING]. Interpretability of learned topics remains imperfect—topics are statistical regularities, not semantic guarantees [ESTABLISHED].

## 7. Semi-Supervised Learning

Semi-supervised learning exploits abundant unlabeled data $X_u$ alongside few labels $X_l$ under the **cluster assumption** (points in the same cluster share labels) or **manifold assumption** (data lie on a low-dim manifold) [ESTABLISHED].

### 7.1 Self-training / pseudo-labeling

Train on labeled data, predict labels for unlabeled points, add high-confidence predictions to training, iterate. Risks: confirmation bias—early errors propagate; mitigated by confidence thresholds, class balancing, and strong augmentations [ESTABLISHED].

### 7.2 Label propagation and spreading

Construct a graph over all points (labeled + unlabeled) with edge weights $W_{ij} = \exp(-\|x_i - x_j\|^2/2\sigma^2)$; labels diffuse via the harmonic function minimizing $\sum_{ij} W_{ij}\|f_i - f_j\|^2$ subject to fixed labels—equivalently solving $(L_{uu}) f_u = -L_{ul} f_l$ where $L$ is the graph Laplacian [ESTABLISHED]. Works when clusters align with labels; fails when the manifold assumption breaks.

### 7.3 Consistency regularization and co-training

**Consistency regularization** penalizes prediction disagreement under augmentations: $\ell_{sup} + \lambda \sum_u d(p(f(x_u)), p(f(\tilde{x}_u)))$ where $\tilde{x}$ is an augmented view [ESTABLISHED]. **Co-training** trains two views/classifiers on each other's confident predictions, valid when views are conditionally independent given the label [ESTABLISHED].

### 7.4 Entropy minimization and transduction

Low-density-separation and entropy minimization push decision boundaries into low-density regions [ESTABLISHED]; transductive SVMs optimize the test points directly. Theoretical guarantees exist under cluster/manifold assumptions [ESTABLISHED]; in practice, unlabeled data help most when they reveal structure labels alone miss [ESTABLISHED].

## 8. Weakly-Supervised Learning

Weak supervision covers labels that are cheap but imperfect: **noisy labels** (random or instance-dependent corruption—robust losses, co-teaching, confident learning), **distant supervision** (labels heuristically derived from external databases, e.g., Freebase for relation extraction), **incomplete labels** (only positive labels known—positive-unlabeled learning), and **label proportions** (only class frequencies known—learning from label proportions, LLP) [ESTABLISHED].

**Data programming / weak supervision frameworks** (Snorkel) let domain experts write labeling functions—heuristics, dictionaries, models—whose noisy outputs are combined by a generative model that estimates each function's accuracy and correlations, producing probabilistic training labels at scale [ESTABLISHED]. This industrialized label acquisition for tasks where manual labeling is infeasible [ESTABLISHED].

## 9. Self-Supervised Learning

Self-supervised learning creates supervision from the data itself via **pretext tasks**—auxiliary objectives whose solution requires understanding the data. It has become the dominant pretraining paradigm for foundation models [ESTABLISHED].

### 9.1 Contrastive learning

Contrastive objectives pull augmented views of the same instance together and push others apart. **InfoNCE**:

$$\mathcal{L}_{NCE} = -\mathbb{E}\left[\log \frac{\exp(\mathrm{sim}(z_i, z_i^+)/\tau)}{\sum_{j} \exp(\mathrm{sim}(z_i, z_j)/\tau)}\right],$$

where $z_i, z_i^+$ are embeddings of two augmented views and the denominator includes in-batch negatives. SimCLR showed that strong augmentations + large batch + projection head suffice for ImageNet-level representations without labels [ESTABLISHED]. **MoCo** uses a momentum encoder and queue of negatives for memory efficiency [ESTABLISHED]. **BYOL** drops negatives entirely, relying on asymmetric predictor + stop-gradient to avoid collapse [EMERGING—works empirically, collapse-avoidance mechanism still studied].

Theoretical grounding: InfoNCE lower-bounds mutual information between views; contrastive learning maximizes $I(z; z^+)$ while controlling for augmentation-invariant information [ESTABLISHED analysis under simplifying assumptions].

### 9.2 Masked prediction

**Masked language modeling (BERT):** randomly mask tokens, predict them from bidirectional context—$\mathcal{L} = -\sum_{i \in \mathcal{M}} \log p(x_i | x_{\setminus \mathcal{M}})$ [ESTABLISHED]. **Masked image modeling (MAE):** mask random patches, reconstruct pixels or latent features [ESTABLISHED]. Masked autoencoding learns representations by solving a denoising problem—unified view of BERT, MAE, and diffusion pretraining [EMERGING unification].

### 9.3 Autoregressive and predictive objectives

**Autoregressive modeling** factorizes $p(x) = \prod_i p(x_i | x_{<i})$ and predicts the next token/patch/pixel [ESTABLISHED—basis of GPT-style LMs and PixelCNN]. **Jigsaw puzzles, rotation prediction, colorization, inpainting** are classical pretext tasks [HISTORICAL→still used]. Predictive coding and forward dynamics models in RL-related settings learn by predicting future observations [EMERGING].

### 9.4 Multimodal self-supervision

**CLIP** aligns image and text embeddings via contrastive loss over paired data: $\mathcal{L} = -\frac{1}{N}\sum_i \log \frac{\exp(\mathrm{sim}(v_i, t_i)/\tau)}{\sum_j \exp(\mathrm{sim}(v_i, t_j)/\tau)}$ over image-text pairs [ESTABLISHED]. Enables zero-shot classification and underpins modern multimodal models. Audio (wav2vec 2.0 masked prediction), video (temporal contrastive), and graph (node/edge masking) SSL extend the paradigm [EMERGING].

### 9.5 Collapse and its avoidance

A degenerate solution maps all inputs to the same point (zero loss for some objectives). Avoided by: negatives (InfoNCE), stop-gradient + predictor (BYOL), redundancy reduction (Barlow Twins: cross-correlation matrix → identity), clustering-based objectives (SwAV: assignments via Sinkhorn), or architectural asymmetry [EMERGING—multiple working solutions, no single theory].

## 10. Evaluation of Unsupervised and Self-Supervised Methods

- **Intrinsic:** reconstruction error, cluster quality indices, likelihood (density models), alignment/uniformity of embeddings.
- **Extrinsic:** linear-probe accuracy, kNN accuracy, fine-tuning performance on downstream tasks—now the standard for SSL [ESTABLISHED].
- **Theoretical:** identifiability of latent variables (nonlinear ICA requires auxiliary variables or temporal structure) [EMERGING].

## 11. Limitations and Open Problems

1. **Evaluation mismatch:** unsupervised metrics rarely predict downstream utility [ESTABLISHED].
2. **SSL compute cost:** contrastive/masked pretraining requires massive data and compute; small-data SSL remains hard [ESTABLISHED].
3. **Collapse and shortcut learning:** SSL can latch onto spurious features (e.g., image borders) that hurt transfer [EMERGING].
4. **Theoretical gaps:** why masked prediction yields semantically meaningful representations is understood only partially [EMERGING/HYPOTHESIS].
5. **Weak-label quality:** learned label models depend on labeling-function coverage; unmodeled correlations bias labels [EMERGING].
6. **Distribution assumptions:** cluster/manifold assumptions that justify semi-supervised gains are unverifiable in practice [CONTESTED].

## 12. Worked Examples: Clustering Mechanics and Contrastive Loss

### 12.1 k-means by hand on six 1-D points

Points: $\{1, 2, 10, 11, 20, 21\}$, $k = 3$, initial centroids $\{1, 10, 20\}$ (k-means++-style spread) [ESTABLISHED as illustration].

**Iteration 1.** Assign by nearest centroid: cluster A $\{1,2\}$ (centroid 1.5), cluster B $\{10,11\}$ (10.5), cluster C $\{20,21\}$ (20.5). Distances: each point is within 0.5 of its centroid; total within-cluster SS $= (0.25 + 0.25) \times 3 = 1.5$.

**Iteration 2.** Recompute centroids: $\{1.5, 10.5, 20.5\}$. Assignments unchanged → converged. Within-cluster SS stays 1.5.

**Bad initialization contrast.** If all centroids start at $\{5, 5, 5\}$, all points assign to one cluster, empty clusters must be reinitialized (common implementation detail), and convergence may land on $\{\{1,2,10\}, \{11\}, \{20,21\}\}$—a local optimum with higher SS [ESTABLISHED]. This illustrates why initialization (k-means++, multiple restarts) is not cosmetic—it determines solution quality [ESTABLISHED].

**Choosing $k$.** The elbow method plots within-cluster SS vs. $k$; here SS drops sharply from $k=1$ to $k=3$ then flattens—the "elbow" at $k=3$ matches the true structure [ESTABLISHED]. The silhouette score for this clustering is near 1.0 (tight, well-separated clusters); for overlapping data it drops below ~0.3, signaling poor cluster structure [ESTABLISHED].

### 12.2 Contrastive loss computation on a toy batch

Three images, two augmentations each: $v_1, v_1^+$ (same image), $v_2, v_2^+$, $v_3, v_3^+$; embeddings on the unit sphere with temperature $\tau = 0.1$. For anchor $v_1$, similarities $s_{ij} = \cos(v_i, v_j)/\tau$: suppose $s(v_1, v_1^+) = 5.0$, $s(v_1, v_2) = 1.0$, $s(v_1, v_2^+) = 0.5$, $s(v_1, v_3) = 0.8$, $s(v_1, v_3^+) = 0.3$. InfoNCE loss:

$$\mathcal{L} = -\log \frac{e^{5.0}}{e^{5.0} + e^{1.0} + e^{0.5} + e^{0.8} + e^{0.3}} = -\log \frac{148.4}{148.4 + 2.72 + 1.65 + 2.23 + 1.35} \approx -\log(0.949) \approx 0.052.$$

The loss is small because the positive pair dominates; pushing negatives further (lower their similarities) reduces it toward 0 [ESTABLISHED]. With $\tau = 0.5$ instead, $e^{5/5}$ vs. softer negatives give a larger loss—temperature controls how hard negatives are pushed [ESTABLISHED]. In practice, in-batch negatives mean batch size matters: batch 256 gives 255 negatives per anchor, but many are trivially easy ("easy negatives" problem); hard-negative mining and large batches improve representation quality [ESTABLISHED].

## 13. Choosing the Right Paradigm: A Decision Guide

### 13.1 Label availability spectrum

| Situation | Recommended approach | Why |
|---|---|---|
| No labels, exploratory analysis | Clustering + dimensionality reduction | Structure discovery; evaluation is indirect |
| Few labels (<1% of data) | Semi-supervised (consistency, pseudo-labeling) | Unlabeled data regularize the decision boundary |
| Noisy labels at scale | Weak supervision (Snorkel, confident learning) | Labeling functions + generative label model |
| Large unlabeled corpus, downstream tasks | Self-supervised pretraining → fine-tune | Pretext tasks learn transferable representations |
| Only positive labels known | PU learning | Unlabeled treated as mixture of pos/neg |
| Streaming data, concept drift | Online/semi-supervised with drift detection | Adapt to changing distributions |

[ESTABLISHED as engineering consensus]

### 13.2 Practical failure modes to check first

- **Clustering:** verify clusters aren't artifacts of scaling (standardize features!), outliers dominating distance metrics, or high-dimensional noise (curse of dimensionality—consider PCA/embeddings first) [ESTABLISHED].
- **Semi-supervised:** if labeled and unlabeled distributions differ (sample-selection bias), pseudo-labels amplify the bias; check label rate among high-confidence predictions [ESTABLISHED].
- **Self-supervised:** monitor embedding uniformity (alignment/uniformity metrics) and probe for shortcut features—models often exploit augmentations artifacts (e.g., border color in Jigsaw) rather than semantic content [EMERGING].
- **Weak supervision:** labeling functions that all encode the same heuristic provide no diversity; the generative model needs conditionally independent functions to estimate accuracies correctly [ESTABLISHED].

## 14. Nonlinear ICA and the Identifiability Frontier

### 15.1 The fundamental question

Unsupervised learning seeks to recover latent factors $z$ from observations $x = g(z)$ where $g$ is an unknown nonlinear mixing function. **Identifiability** asks: is $z$ recoverable up to trivial transformations (permutation, scaling)? For linear ICA with non-Gaussian independent sources, yes—classical ICA provably recovers sources [ESTABLISHED]. For *nonlinear* ICA, the answer is generally **no** without additional assumptions: infinitely many factorizations explain the same data [ESTABLISHED as impossibility].

### 15.2 Breaking the impossibility with auxiliary structure

Recent theory shows identifiability is achievable when the latent distribution varies across conditions or time [ESTABLISHED/EMERGING]:

- **Temporal structure:** if $z_t$ evolves independently over time (e.g., nonstationary sources), contrastive or nonlinear ICA objectives can disentangle factors—this underlies some self-supervised video/audio methods [EMERGING].
- **Auxiliary variables:** conditioning on observed labels, domain indices, or augmentations provides the "different views" needed to pin down the latent geometry [ESTABLISHED for specific settings].
- **Sparse or clustered latents:** priors favoring sparse or clustered latent distributions make recovery possible [EMERGING].

The practical implication: self-supervised objectives work *because* real data has structure beyond i.i.d. samples—temporal continuity, augmentation invariances, multimodal correspondence. Pure i.i.d. unlabeled data is fundamentally ambiguous [ESTABLISHED].

### 15.3 Disentanglement revisited

The original promise of disentangled representations—each latent dimension controls one factor (pose, color, size)—has proven elusive [ESTABLISHED]. Theoretical results show that without supervision or strong priors, disentanglement is unidentifiable; empirically, most SSL representations entangle factors in complex ways [CONTESTED whether disentanglement is even the right goal]. Downstream tasks often don't need disentanglement—they need task-relevant features, which SSL provides without full disentanglement [ESTABLISHED as empirical observation]. This reframes the goal: representation *utility* matters more than interpretability-by-dimensions [EMERGING].

### 15.4 Evaluation beyond downstream accuracy

Intrinsic metrics attempt to measure representation quality without labels: **alignment and uniformity** (do positive pairs cluster while the overall distribution stays uniform on the hypersphere?), **mutual information** between views (InfoNCE lower bound), and **probing accuracy** for specific attributes [ESTABLISHED]. No single metric captures "good representation" universally—this remains an open evaluation problem [ESTABLISHED].

## 15. SSL in the Wild: What Actually Works

### 16.1 The scaling law of self-supervision

Empirical evidence across vision, language, and audio shows a consistent pattern: self-supervised pretraining quality improves predictably with data scale, model size, and compute—following power laws similar to supervised learning [ESTABLISHED]. The key finding: SSL representations transfer to diverse downstream tasks better than supervised pretraining on the same data, because the pretext task forces broader feature learning than any single label set [ESTABLISHED]. This is why foundation models are pretrained with SSL objectives (next-token prediction, masked modeling, contrastive) rather than task-specific labels [ESTABLISHED].

### 16.2 What makes SSL work in practice

- **Augmentation choice is critical:** too weak → model learns trivial shortcuts; too strong → destroys semantic content. For images, random crop + color jitter + blur is standard; for text, token masking at 15% works well; the optimal augmentation is domain-specific [ESTABLISHED].
- **Batch size and negatives matter:** contrastive learning needs large batches (SimCLR: 4096+) or memory banks (MoCo) for enough negatives; masked prediction doesn't need negatives but needs enough context [ESTABLISHED].
- **Projection heads help:** a small MLP on top of the encoder for the SSL objective, discarded for downstream tasks—prevents the representation from collapsing into the pretext task's geometry [ESTABLISHED].
- **Longer training helps:** SSL benefits from more epochs than supervised learning; representations continue improving well past supervised convergence [ESTABLISHED].

### 16.3 Failure modes observed in deployment

- **Domain mismatch:** SSL pretrained on natural images transfers poorly to medical imaging, satellite, or industrial inspection without domain-adaptive pretraining [ESTABLISHED].
- **Shortcut learning:** models exploit spurious correlations (image borders in Jigsaw, metadata in text) that hurt downstream transfer; augmentation design must anticipate shortcuts [EMERGING].
- **Evaluation gaps:** linear probe accuracy overestimates real-world utility; fine-tuning on the actual target task with limited labels is the honest test [ESTABLISHED].
- **Compute inequality:** SSL's compute requirements concentrate capability in well-resourced labs; smaller teams rely on pretrained models, creating dependency [ESTABLISHED as observation].

### 16.4 Theoretical understanding gaps

Why does masked token prediction produce semantically meaningful representations? Partial answers exist: the objective forces modeling of long-range dependencies and world knowledge implicit in text; information-theoretic analyses connect it to mutual information maximization [EMERGING]. But a complete theory—why certain objectives yield certain representations—remains elusive [HYPOTHESIS]. This is representation learning's central open problem (Chapter 026) [ESTABLISHED].

## 16. Conclusion / Synthesis

Unsupervised learning extracts structure without labels—clustering, density, and dimension reduction—but evaluation is indirect. Semi-supervised methods exploit the cluster/manifold assumptions to amplify few labels; weak supervision industrializes noisy labeling at scale; self-supervised learning has become the engine of foundation models by turning the data itself into a pretext task. The frontier is making these representations reliable, interpretable, and robust under distribution shift.

## Cross-References

- Chapter 016 (Foundations of Machine Learning and Statistical Learning Theory; AIIS-04-016) — ERM and generalization framework that semi/self-supervised methods extend.
- Chapter 017 (Supervised Learning; AIIS-04-017) — downstream evaluation and decision-theoretic use of learned representations.
- Chapter 019 (Reinforcement Learning; AIIS-04-019) — self-supervised objectives for world models and representation learning in agents.
- Chapter 021–025 (Deep Learning; AIIS-05-021+) — neural implementations of contrastive, masked, and multimodal SSL.
- Chapter 030 (Optimization Methods; AIIS-12-030) — EM, variational inference, and Sinkhorn as optimization tools used throughout.
- Division 06 (Generative AI and Foundation Models) — self-supervised pretraining as the basis of LLMs and multimodal models.

## References / Further Reading

- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer.
- MacQueen, J. (1967). "Some methods for classification and analysis of multivariate observations." *Berkeley Symposium on Mathematical Statistics and Probability* 1: 281–297.
- Arthur, D., & Vassilvitskii, S. (2007). "k-means++: The advantages of careful seeding." *SODA*.
- Ester, M., Kriegel, H.-P., Sander, J., & Xu, X. (1996). "A density-based algorithm for discovering clusters in large spatial databases with noise." *KDD*.
- Campello, R. J. G. B., Moulavi, D., & Sander, J. (2013). "Density-based clustering based on hierarchical density estimates." *PAKDD* (HDBSCAN).
- Jolliffe, I. T., & Cadima, J. (2016). "Principal component analysis: A review and recent developments." *Philosophical Transactions of the Royal Society A* 374: 20150202.
- Roweis, S. T., & Saul, L. K. (2000). "Nonlinear dimensionality reduction by locally linear embedding." *Science* 290: 2323–2326.
- van der Maaten, L., & Hinton, G. (2008). "Visualizing data using t-SNE." *JMLR* 9: 2579–2605.
- McInnes, L., Healy, J., & Melville, J. (2018). "UMAP: Uniform manifold approximation and projection." *arXiv:1802.03426*.
- Ester, M., et al. (1994). "A survey of association rules mining." *Knowledge Discovery and Data Mining*.
- Agrawal, R., & Srikant, R. (1994). "Fast algorithms for mining association rules." *VLDB*.
- Blei, D. M., Ng, A. Y., & Jordan, M. I. (2003). "Latent Dirichlet allocation." *JMLR* 3: 993–1022.
- Chapelle, O., Schölkopf, B., & Zien, A. (Eds.) (2006). *Semi-Supervised Learning*. MIT Press.
- Zhu, X., & Goldberg, A. (2009). "Introduction to semi-supervised learning." *Synthesis Lectures on AI and ML*.
- Ratner, A., De Sa, C., Wu, S., Selsam, D., & Ré, C. (2017). "Data programming: Creating large training sets, quickly." *NeurIPS*.
- Ratner, A., Bach, S. H., Ehrenberg, H., et al. (2019). "Snorkel: Rapid training data creation with weak supervision." *VLDB*.
- LeCun, Y. (2022). "A path towards autonomous machine intelligence." OpenReview. (self-supervised framing)
- Chen, T., Kornblith, S., Norouzi, M., & Hinton, G. (2020). "A simple framework for contrastive learning of visual representations." *ICML* (SimCLR).
- He, K., Fan, H., Wu, Y., Xie, S., & Girshick, R. (2020). "Momentum contrast for unsupervised visual representation learning." *CVPR* (MoCo).
- Grill, J.-B., et al. (2020). "Bootstrap your own latent: A new approach to self-supervised learning." *NeurIPS* (BYOL).
- Zbontar, J., Jing, L., Misra, I., et al. (2021). "Barlow twins: Self-supervised learning via redundancy reduction." *ICML*.
- Caron, M., et al. (2020). "Unsupervised learning of visual features by contrasting cluster assignments." *NeurIPS* (SwAV).
- Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). "BERT: Pre-training of deep bidirectional transformers for language understanding." *NAACL*.
- He, K., Chen, X., Xie, S., Li, Y., Dollár, P., & Girshick, R. (2022). "Masked autoencoders are scalable vision learners." *CVPR*.
- van den Oord, A., Li, Y., & Vinyals, O. (2018). "Representation learning with contrastive predictive coding." *arXiv:1807.03748*.
- Radford, A., Kim, J. W., Hallacy, C., et al. (2021). "Learning transferable visual models from natural language supervision." *ICML* (CLIP).
- Baevski, A., Zhou, Y., Mohamed, A., & Auli, M. (2020). "wav2vec 2.0: A framework for self-supervised learning of speech representations." *NeurIPS*.
- Caron, M., Touvron, H., Misra, I., Jégou, H., Mairal, J., Bojanowski, P., & Joulin, A. (2021). "Emerging properties in self-supervised vision transformers." *ICCV* (DINO).
