---
id: semi-self-supervised-learning
title: "Semi-Supervised, Self-Supervised, and Weakly-Supervised Learning"
domain: machine_learning
subdomain: learning_paradigms
abstract: "A treatise on learning paradigms between supervised and unsupervised: semi-supervised learning with limited labels, self-supervised learning from unlabeled data, weak supervision via noisy labels, and their role in modern foundation models."
keywords: ["semi-supervised learning", "self-supervised learning", "weak supervision", "pseudo-labeling", "contrastive learning", "foundation models"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Chapelle, O., Schölkopf, B., & Zien, A. (eds.) (2006). Semi-Supervised Learning. MIT Press."
  - "LeCun, Y. (2019). A Path Towards Autonomous Machine Intelligence. OpenReview."
  - "Chen, T. et al. (2020). A Simple Framework for Contrastive Learning of Visual Representations. ICML 2020."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/04_semi_self_supervised.md
document_type: document
last_reviewed: 2026-11-25
---

# Semi-Supervised, Self-Supervised, and Weakly-Supervised Learning

## The label scarcity problem

Supervised learning requires large labeled datasets; labeling is expensive and slow. Unsupervised learning doesn't use labels at all. The middle ground — learning with limited or noisy supervision — has become central to modern ML, especially foundation models pretrained on unlabeled data.

## Semi-supervised learning

Semi-supervised learning uses a small labeled set `L = {(x_i, y_i)}` and a large unlabeled set `U = {x_j}`. Assumptions that make this work:

- **Smoothness**: points close in input space likely share labels.
- **Cluster/low-density separation**: decision boundaries should pass through low-density regions.
- **Manifold**: data lies on low-dimensional manifold; labels propagate along it.

### Algorithms

**Self-training** (pseudo-labeling): train on labeled data, predict labels for unlabeled data, add high-confidence predictions to training set, retrain. Iterate. Simple but can amplify errors (confirmation bias).

**Co-training**: train two views/classifiers on different feature subsets; each labels data for the other. Assumes views are conditionally independent given the label.

**Label propagation/spreading**: build similarity graph, propagate labels from labeled to unlabeled nodes. Closed-form solution via graph Laplacian. Effective for transductive learning (labels for specific unlabeled points, not a general classifier).

**Semi-supervised SVMs**: TSVM (transductive SVM) finds hyperplane maximizing margin while respecting cluster assumptions on unlabeled data. TSVM is NP-hard; approximate via CCCP or local search.

**Generative approaches**: fit `p(x,y)` jointly; use EM to handle missing labels. Mixture models, HMMs for sequences.

**Consistency regularization**: enforce that model predictions are consistent under perturbations (noise, augmentations). Π-model, Mean Teacher, Virtual Adversarial Training.

**MixMatch** (Berthelot et al., 2019): combines pseudo-labeling, consistency regularization, and MixUp data augmentation; state-of-the-art on CIFAR-10 with 250 labels.

## Self-supervised learning

Self-supervised learning creates supervision from the data itself — no human labels needed. The model learns representations by solving a **pretext task** whose solution requires understanding structure.

### Contrastive learning

Learn embeddings where augmented views of the same instance are close, different instances are far apart. **InfoNCE loss**:

```
L = -log [ exp(sim(z_i, z_i^+) / τ) / Σ_j exp(sim(z_i, z_j) / τ) ]
```

where `z_i^+` is the positive (augmented) view, `z_j` are negatives, `τ` is temperature. Key methods:

- **SimCLR** (Chen et al., 2020): strong augmentations (crop, color jitter, blur), large batch negatives, projection head.
- **MoCo** (He et al., 2020): momentum encoder + queue of negatives, enables small-batch training.
- **BYOL** (Grill et al., 2020): bootstrap latent — no negatives needed, just consistency between online and momentum networks.
- **SimSiam** (Chen & He, 2021): stop-gradient prevents collapse without negatives or momentum.

Contrastive learning dominates visual representation learning; CLIP extends to vision-language by contrasting image-text pairs.

### Predictive/self-distillation methods

- **Masked autoencoders (MAE)**: mask 75% of image patches, reconstruct pixels. Simple, effective for vision transformers.
- **BEiT, data2vec**: masked prediction in token/latent space rather than pixels.
- **DINO** (Caron et al., 2021): self-distillation with no labels — student matches teacher's output distribution on augmented views; emerges with attention maps that segment objects without supervision.
- **Bootstrap Your Own Latent**: as above, no negatives.
- **JEPA** (LeCun's joint embedding predictive architecture): predict representations of masked regions rather than pixels — avoids pixel-level detail, focuses on semantics.

### Language model pretraining

LLMs are the ultimate self-supervised learners: predict next token (autoregressive) or masked tokens (BERT). The supervision signal is the text itself; scale provides the learning signal. See companion foundation model treatises.

## Weakly-supervised learning

Weak supervision uses noisy, imprecise, or indirect labels:

### Noisy labels

Labels may be wrong due to annotator error, automation bias, or adversarial corruption. Methods:

- **Loss correction**: model label noise transition matrix `P(ỹ|y)` and correct the loss.
- **Robust losses**: symmetric losses (MAE, generalized cross-entropy) less sensitive to outliers.
- **Co-teaching** (Han et al., 2018): two networks teach each other, selecting small-loss samples as likely clean.
- **Confident learning** (Northcutt et al., 2021): identify mislabeled examples via predicted probabilities; clean and relabel dataset.
- **Label smoothing**: replace hard labels with soft targets, reduces overconfidence.

### Multiple instance learning (MIL)

Labels apply to bags of instances, not individual instances: a bag is positive if at least one instance is positive. Applications: medical imaging (bag = scan, instances = patches), drug discovery (bag = molecule, instances = conformations). Methods: attention-based MIL (Ilse et al., 2018), instance-level classifiers with MIL loss.

### Weak supervision via labeling functions

**Snorkel** (Ratner et al., 2017): users write labeling functions (heuristics, patterns, distant supervision) that produce noisy labels; a generative model estimates labeling function accuracies and produces probabilistic labels; a discriminative model trains on these. Enables rapid dataset creation without manual labeling — used at industrial scale (Google, Apple).

**Distant supervision**: use existing knowledge bases or heuristics to auto-label text (e.g., all sentences mentioning "born in" are birth relations). Noisy but scalable.

## The spectrum of supervision

```
Unsupervised ←→ Self-supervised ←→ Semi-supervised ←→ Weakly-supervised ←→ Supervised
(no labels)    (pretext tasks)   (few labels)      (noisy labels)       (clean labels)
```

Modern practice blurs boundaries: LLMs pretrained self-supervised, then instruction-tuned with human feedback (RLHF — a form of weak supervision at scale). Foundation models represent the extreme of self-supervised learning: massive pretraining on unlabeled text/images, followed by minimal supervision for alignment.

## Evaluation

- **Semi-supervised**: compare to supervised baseline on same labeled set; measure improvement from unlabeled data.
- **Self-supervised**: linear probe evaluation (freeze representations, train linear classifier) or fine-tuning on downstream tasks; compare to supervised pretraining.
- **Weakly-supervised**: end-task performance; label quality metrics.

## References within the treatise

Chapelle, Schölkopf & Zien (2006); LeCun (2019); Chen et al. (2020) SimCLR; He et al. (2020) MoCo; Grill et al. (2020) BYOL; Xie et al. (2016) DEC; Ratner et al. (2017) Snorkel; Han et al. (2018) Co-teaching; Northcutt et al. (2021) confident learning.

## Semi-supervised learning assumptions, formalized

Semi-supervised learning is only possible because of assumptions linking labeled and unlabeled data. The three classical assumptions (Chapelle, Schölkopf & Zien, 2006):

### Smoothness assumption

If two points `x_i, x_j` are close in high-density regions, `p(y_i = y_j | x_i, x_j)` is high. Formally, the conditional expectation `f(x) = E[Y|X=x]` is smooth where `p(x)` is large. This justifies label propagation on similarity graphs: labels diffuse along high-density manifolds but not across low-density gaps.

### Cluster assumption

Data forms clusters; points in the same cluster share labels. Decision boundaries should lie in low-density regions. This is the assumption behind TSVM and spectral methods — the unlabeled data reveals where boundaries *cannot* be.

### Manifold assumption

Data lies on a low-dimensional manifold embedded in high-dimensional space; the target function is smooth *on the manifold* even if it is not smooth in ambient space. This justifies methods that first learn the manifold (via autoencoders, spectral embeddings) then classify on it.

**When assumptions fail:** if classes overlap heavily in input space, or if the manifold assumption is violated (data is truly high-dimensional), semi-supervised methods can *hurt* — pseudo-labels amplify errors. Always validate against a supervised-only baseline.

## Pseudocode: self-training

```
function SELF_TRAIN(X_l, y_l, X_u, model, threshold, max_iter):
    model ← TRAIN(model, X_l, y_l)
    for iter in 1..max_iter:
        probs ← PREDICT_PROBA(model, X_u)
        confident ← {x_u : max(probs[x_u]) ≥ threshold}
        pseudo_labels ← argmax(probs[confident])
        X_l' ← X_l ∪ confident
        y_l' ← y_l ∪ pseudo_labels
        model ← TRAIN(model, X_l', y_l')
        if NO_IMPROVEMENT_ON_VAL(model): break
    return model
```

Key hyperparameters: confidence threshold (higher = safer but slower), class-balancing of pseudo-labels (to avoid reinforcing majority-class bias), and early stopping on a held-out labeled validation set.

## Pseudocode: co-training

```
function CO_TRAIN(X_l, y_l, X_u, view_split, max_iter):
    (X_l^1, X_l^2) ← SPLIT_FEATURES(X_l, view_split)
    (X_u^1, X_u^2) ← SPLIT_FEATURES(X_u, view_split)
    h1 ← TRAIN(X_l^1, y_l); h2 ← TRAIN(X_l^2, y_l)
    for iter in 1..max_iter:
        # h1 labels data for h2, and vice versa
        pseudo_2 ← h1.PREDICT(X_u^1)   # most confident examples
        pseudo_1 ← h2.PREDICT(X_u^2)
        h1 ← TRAIN(X_l^2 ∪ pseudo_2_examples, y_l ∪ pseudo_2)
        h2 ← TRAIN(X_l^1 ∪ pseudo_1_examples, y_l ∪ pseudo_1)
    return h1, h2   # ensemble at test time
```

Co-training's conditional-independence assumption (views independent given the label) is strong; in practice it works when views are genuinely different modalities (text + image) or feature groups (syntax + semantics). When views are correlated, errors correlate and amplification occurs.

## Contrastive learning derivation

InfoNCE loss for a batch of `N` augmented pairs `{(z_i, z_i^+)}`:

```
L = −(1/N) Σ_i log [ exp(sim(z_i, z_i^+)/τ) / Σ_{j=1}^N exp(sim(z_i, z_j)/τ) ]
```

where `sim` is cosine similarity and `τ` is temperature. Analysis:

- **τ controls hardness**: small `τ` sharpens the softmax — only the hardest negatives matter; large `τ` softens, treating all negatives roughly equally.
- **The denominator is the partition function**: minimizing `L` maximizes the probability of the positive pair under a softmax over all pairs in the batch — a classification problem where each anchor must identify its augmentation among `N−1` impostors.
- **Collapse prevention**: without care, all embeddings can collapse to a single point (sim = 1 everywhere, loss = log N). Mechanisms that prevent collapse: large batch negatives (SimCLR), momentum encoder + queue (MoCo), stop-gradient (SimSiam), or non-contrastive predictive objectives (BYOL, DINO, MAE).

**Alignment vs. uniformity** (Wang & Isola, 2020): the loss decomposes into an *alignment* term (positive pairs close) and a *uniformity* term (embeddings spread on the hypersphere). Good representations need both; contrastive learning explicitly optimizes both.

## Comparison of self-supervised paradigms

| Paradigm | Signal | Prevents collapse via | Strengths | Weaknesses |
|---|---|---|---|---|
| Contrastive (SimCLR/MoCo) | Instance discrimination | Negatives | Strong representations, well-understood | Needs large batches/queues |
| Non-contrastive (BYOL/SimSiam) | Consistency | Stop-grad/momentum | Small batches | Collapse risk if misconfigured |
| Masked modeling (MAE/BEiT) | Reconstruct masked tokens | Reconstruction objective | Scales well, no negatives | Pixel/token-level focus may miss semantics |
| Self-distillation (DINO) | Match teacher distribution | Teacher EMA | Emergent segmentation | Sensitive to augmentation choice |
| Next-token prediction | Language modeling | Causal structure | Ultimate scalability | Text-specific; needs huge data |

## Weak supervision: the labeling-function pipeline

Snorkel's three-stage pipeline:

1. **Labeling functions (LFs)**: users write `λ_j: x → {−1, 0, +1}` (abstain = 0) using heuristics — regex patterns, distant supervision from KBs, pre-trained models, domain rules.
2. **Generative model**: estimates each LF's accuracy and correlations *without ground truth* by modeling `P(λ_1,...,λ_m | y)`; produces probabilistic labels `P(y|λ_1,...,λ_m)` for each example.
3. **Discriminative model**: trains on the probabilistic labels, optionally with the LF outputs as features (multi-task).

The key insight: LF accuracies are identifiable up to permutation from their agreement statistics alone — you don't need labeled data to estimate which LFs are reliable, only their outputs on unlabeled data. This is what made industrial-scale dataset creation practical.

## Evaluation protocols

- **Semi-supervised**: fix the labeled set; compare model trained on `L` alone vs. `L ∪ U` with method. Improvement must exceed noise; use multiple labeled-set sizes to plot learning curves.
- **Self-supervised**: **linear probe** — freeze encoder, train logistic regression on labels; if probe accuracy is high, representations are good. Also **fine-tuning** on downstream tasks. Compare against supervised pretraining on same architecture.
- **Weakly-supervised**: end-task metric; also estimate label quality via LF agreement statistics.

## Exercises

1. **Assumption check.** Give a concrete dataset where the cluster assumption holds and one where it fails, and predict whether self-training would help or hurt in each.

2. **Self-training trace.** With 10 labeled and 100 unlabeled points, threshold 0.9, and a model that outputs confidence `[0.95, 0.85, 0.92, ...]` on unlabeled points, trace two iterations of self-training and identify where confirmation bias could enter.

3. **InfoNCE computation.** For `N=3` pairs with similarities `sim(z1,z1+) = 0.8`, `sim(z1,z2) = 0.5`, `sim(z1,z3) = 0.3`, `τ = 0.1`, compute the loss contribution for anchor `z1`.

4. **LF design.** For a sentiment-classification task, write three labeling functions (regex, lexicon, pre-trained model) and predict which would have highest estimated accuracy and why.

5. **Co-training views.** For image classification, propose two conditionally-independent feature views and explain why they might satisfy co-training's assumption better than random feature splits.

6. **Collapse analysis.** Explain mathematically why SimCLR with `τ → ∞` still avoids trivial collapse but performs poorly, while BYOL without stop-gradient collapses immediately.

## Label propagation: the graph formulation

Label propagation constructs a similarity graph over `L ∪ U` with weight matrix `W` (e.g., Gaussian kernel on k-NN). The goal: find label matrix `F` minimizing:

```
Q(F) = Σ_{i,j} W_ij ||F_i − F_j||²   subject to F_i = y_i for labeled i
```

The solution is harmonic: `F_u = (I − S_uu)^{−1} S_ul Y_l` where `S = D^{−1/2} W D^{−1/2}` is the normalized similarity and subscripts denote unlabeled/labeled blocks. Intuitively, each unlabeled point's label is a weighted average of its neighbors' labels — labels flow along high-weight edges and equilibrate.

**Transductive vs. inductive:** label propagation assigns labels to *specific* unlabeled points; it does not produce a classifier for new data. To generalize, train a classifier on the propagated labels (self-training) or use the graph embedding as features.

## MixMatch and modern semi-supervised recipes

MixMatch (Berthelot et al., 2019) unified several ideas:

1. **Pseudo-labeling**: for each unlabeled point, average predictions over `K` augmentations; keep only high-confidence guesses.
2. **MixUp augmentation**: convex combinations `x̃ = λx_i + (1−λ)x_j` with corresponding label mixing — encourages linear behavior between samples, a strong regularizer.
3. **Consistency regularization**: the model's prediction on an augmented unlabeled point should match the pseudo-label.

The combined loss: supervised cross-entropy on labeled data + consistency loss (MSE between predictions on mixed unlabeled augmentations and their pseudo-label distributions) + entropy minimization on unlabeled predictions.

Subsequent methods (FixMatch, FlexMatch, FreeMatch) simplified this: FixMatch uses weak augmentation for pseudo-label generation and strong augmentation for the consistency target — a deceptively simple recipe that achieves state-of-the-art with very few labels. The key insight across all: **the unsupervised signal is consistency under augmentation** — the model should not change its mind when the input is perturbed in label-preserving ways.

## TSVM: semi-supervised SVMs

Transductive SVMs seek the max-margin hyperplane that also respects cluster structure on unlabeled data. The optimization is non-convex (label assignments for unlabeled points are discrete); practical approaches:

- **CCCP** (concave-convex procedure): iteratively linearize the concave part, solve a sequence of convex SVMs.
- **Local search / branch and bound**: exact but exponential; viable only for tiny problems.
- **S3VM** and **LDS**: heuristic approximations.

TSVM embodies the cluster assumption directly — it places the boundary in low-density regions — but is rarely used today because kernel methods don't scale and neural consistency regularization subsumes the same inductive bias more efficiently.

## Domain adaptation: when train and test distributions differ

A closely related problem: labeled source domain `D_s` and unlabeled (or differently-labeled) target domain `D_t`. Methods:

- **Importance weighting**: weight source examples by `p_t(x)/p_s(x)` estimated via domain classifier.
- **Domain-adversarial training**: gradient reversal so features become domain-invariant.
- **Self-training on target**: pseudo-label target data, fine-tune.
- **Batch normalization alignment**: match feature statistics across domains.

Domain adaptation is semi-supervised learning across a distribution shift; the same smoothness/cluster assumptions apply but are stressed by the covariate shift `p_s(x) ≠ p_t(x)`.

## Theoretical guarantees

Semi-supervised learning has PAC-style guarantees under the cluster assumption: if the data has `k` clusters with margin `γ` and the labeling is consistent within clusters, `O(k/γ²)` unlabeled points suffice to learn with error `ε` using only `O(1/ε)` labeled points — exponentially fewer labels than supervised learning requires. This is the formal justification for why unlabeled data helps: it reveals the cluster structure that constrains where boundaries can lie.

## Exercises (continued)

7. **Label propagation computation.** For a 3-node graph with `W = [[0,1,0],[1,0,1],[0,1,0]]`, labels `y = [1, ?, 0]`, compute the harmonic solution for the middle node's label by solving the propagation equation.

8. **MixMatch components.** Identify which component of MixMatch addresses which failure mode: (a) confirmation bias, (b) overfitting to pseudo-labels, (c) decision boundary smoothness. Explain your mapping.

9. **Consistency intuition.** Why does requiring prediction consistency under strong augmentation (FixMatch) prevent confirmation bias better than naive self-training with hard pseudo-labels?

10. **TSVM vs. self-training.** Compare TSVM and self-training on: (a) scalability to 1M unlabeled points, (b) use of cluster structure, (c) risk of error amplification. Which would you choose for a medical imaging task with 500 labeled and 50k unlabeled scans?

## Summary: choosing a paradigm

The supervision spectrum maps to data availability:

- **Abundant clean labels** → standard supervised learning; semi-supervised methods add little.
- **Few clean labels, abundant unlabeled** → semi-supervised (self-training, FixMatch, label propagation); verify against supervised baseline.
- **No labels, want representations** → self-supervised pretraining (contrastive, masked modeling, next-token); evaluate via linear probe.
- **Noisy/heuristic labels** → weak supervision (Snorkel pipeline, co-teaching, confident learning).
- **No labels at all, exploratory** → unsupervised clustering/density estimation.

**Further reading:** Chapelle, Schölkopf & Zien (2006) *Semi-Supervised Learning* (foundational theory); Zhu (2005/2008) on semi-supervised learning surveys; Chen et al. (2020) SimCLR; He et al. (2020) MoCo; Grill et al. (2020) BYL; Xie et al. (2016) DEC; Ratner et al. (2017) Snorkel; Han et al. (2018) Co-teaching; Northcutt et al. (2021) confident learning; Berthelot et al. (2019) MixMatch; Sohn et al. (2020) FixMatch; Wang & Isola (2020) on alignment/uniformity.

The modern trend — foundation models — pushes self-supervision to the limit: pretrain on everything available, then adapt with minimal supervision (fine-tuning, instruction tuning, RLHF). The principles in this treatise — smoothness, cluster, manifold assumptions; consistency regularization; proper evaluation via probes and downstream tasks — remain the tools for reasoning about when and why these methods work.

**Key takeaways:** (1) unlabeled data helps only under explicit assumptions — verify them; (2) consistency under augmentation is the dominant modern signal; (3) evaluation must compare against supervised baselines on identical labeled data; (4) weak supervision trades label quality for quantity via probabilistic label models.
