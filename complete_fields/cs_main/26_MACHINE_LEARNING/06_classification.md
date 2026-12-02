---
id: classification
title: "Classification: Algorithms, Evaluation, and Imbalanced Data"
domain: machine_learning
subdomain: supervised
abstract: "A detailed treatise on classification: probabilistic and discriminative approaches, evaluation metrics (precision, recall, ROC, calibration), class imbalance strategies, and multiclass/multilabel extensions."
keywords: ["classification", "precision", "recall", "ROC-AUC", "class imbalance", "calibration", "multiclass"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning, 2nd ed. Springer."
  - "Fawcett, T. (2006). An introduction to ROC analysis. Pattern Recognition Letters, 27(8), 861–874."
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/06_classification.md
document_type: document
last_reviewed: 2026-11-25
---

# Classification

## Problem formulation

Classification assigns discrete labels `y ∈ {1,...,K}` to inputs `x`. Binary classification (`K=2`) is the foundation; multiclass extends to `K>2`; multilabel allows multiple labels per instance.

Two paradigms:

- **Generative classifiers**: model `p(x|y)` and `p(y)`, derive `p(y|x) ∝ p(x|y)p(y)` via Bayes. Examples: LDA, QDA, naive Bayes, GMM-based classifiers. Advantages: can generate data, handle missing data naturally, work with small samples. Disadvantage: must model full data distribution.
- **Discriminative classifiers**: model `p(y|x)` directly. Examples: logistic regression, SVM, decision trees, neural networks. Advantages: focus capacity on decision boundary, often better accuracy. Disadvantage: no generative model.

## Evaluation metrics

### Confusion matrix and derived metrics

For binary classification with positive class:

- **True positives (TP)**: correctly predicted positive
- **False positives (FP)**: incorrectly predicted positive
- **True negatives (TN)**: correctly predicted negative
- **False negatives (FN)**: incorrectly predicted negative

```
Accuracy = (TP+TN)/(TP+TN+FP+FN)          Precision = TP/(TP+FP)
Recall    = TP/(TP+FN)                    F1 = 2·Precision·Recall/(Precision+Recall)
Specificity = TN/(TN+FP)
```

Accuracy is misleading under class imbalance; F1 balances precision and recall but can also mislead when classes are very imbalanced.

### ROC and PR curves

**ROC curve**: plots True Positive Rate (TPR = recall) vs. False Positive Rate (FPR = 1-specificity) across all classification thresholds. **AUC-ROC** measures overall discrimination ability; 0.5 = random, 1.0 = perfect.

**PR curve**: plots Precision vs. Recall across thresholds. **AUC-PR** is more informative than ROC for imbalanced data — ROC can look good even when precision is terrible on the minority class.

### Calibration

A classifier is **calibrated** if predicted probabilities match empirical frequencies: among predictions of `p=0.8`, ~80% should be positive. Calibration matters when probabilities feed into decisions (medical diagnosis, risk assessment). Methods: Platt scaling (sigmoid on scores), isotonic regression (non-parametric), temperature scaling (for neural nets). **Reliability diagrams** visualize calibration.

### Log-loss and proper scoring

Log-loss (cross-entropy) `-Σ y log p̂` is a proper scoring rule — minimized by true probabilities. More informative than accuracy for probabilistic predictions.

## Class imbalance

When classes are imbalanced (fraud: 0.1% positive, disease: rare), standard training fails — model predicts majority class. Strategies:

### Data-level

- **Random oversampling**: duplicate minority examples (risk: overfitting).
- **SMOTE** (Chawla et al., 2002): synthetic minority examples via interpolation between neighbors.
- **ADASYN**: adaptive synthetic sampling focusing on hard examples.
- **Undersampling**: remove majority examples (risk: information loss); variants: Tomek links, ENN.
- **Hybrid**: combine over/undersampling.

### Algorithm-level

- **Cost-sensitive learning**: weight loss by class importance `L_weighted = w_y · L(y, ŷ)`.
- **Class-weighted loss**: in neural nets, weight per-class in cross-entropy.
- **Focal loss** (Lin et al., 2017): down-weight easy examples: `L = -(1-p_t)^γ log(p_t)`.

### Threshold adjustment

Default 0.5 threshold is suboptimal under imbalance. Tune threshold on validation set to optimize target metric (e.g., maximize F1, or set precision ≥ required level).

### Evaluation under imbalance

Use PR-AUC, not ROC-AUC. Report per-class metrics. Consider using balanced accuracy `(TPR+TNR)/2`.

## Multiclass classification

Extensions from binary:

- **One-vs-rest (OvR)**: train K binary classifiers, predict class with highest score.
- **One-vs-one (OvO)**: train K(K-1)/2 pairwise classifiers, vote.
- **Multinomial logistic regression**: softmax over K classes, trained jointly.
- **Native multiclass**: decision trees, random forests, gradient boosting, neural networks handle multiclass natively.

**Macro vs. micro averaging**: macro averages per-class metrics equally (good for balanced importance); micro pools all predictions (dominated by majority class).

## Multilabel classification

Each instance can have multiple labels (e.g., image with multiple objects). Approaches:

- **Binary relevance**: train independent classifier per label.
- **Classifier chains**: chain classifiers, each sees previous labels as features.
- **Label powerset**: treat label combinations as single multiclass problem (works when few combinations).
- **Neural networks**: multi-output sigmoid with binary cross-entropy per label.

Metrics: Hamming loss, subset accuracy (exact match), micro/macro F1 over labels.

## Modern approaches

### Deep learning classifiers

Convolutional networks for images, transformers for text, etc. Key considerations:

- **Transfer learning**: pretrain on large dataset, fine-tune on target — standard practice.
- **Data augmentation**: random crops, flips, color jitter for images; back-translation for text.
- **Regularization**: dropout, weight decay, early stopping.
- **Architecture**: ResNet, EfficientNet, ViT for vision; BERT, GPT for NLP.

### Zero-shot and few-shot classification

- **Zero-shot**: classify without task-specific training, using semantic descriptions (CLIP, ALIGN for vision-language).
- **Few-shot**: learn from very few examples (MAML, prototypical networks, in-context learning in LLMs).

## Practical considerations

### Feature selection

Remove irrelevant/redundant features: filter methods (correlation, mutual information), wrapper methods (recursive feature elimination), embedded methods (L1 regularization, tree importance). Reduces overfitting, improves interpretability, speeds training.

### Probability calibration

Raw model outputs may be uncalibrated. Post-hoc calibration on held-out set: Platt scaling, isotonic regression, temperature scaling for neural nets.

### Threshold selection

For imbalanced problems or asymmetric costs, tune threshold on validation data. Consider ROC/PR curves to understand precision-recall tradeoff.

### Error analysis

Manually inspect misclassified examples to identify patterns: label errors, ambiguous cases, systematic biases, feature gaps. Drives targeted improvements.

## References within the treatise

Hastie, Tibshirani & Friedman (2009); Fawcett (2006); Chawla et al. (2002) SMOTE; Lin et al. (2017) focal loss; Pedregosa et al. (2011) scikit-learn.

## Worked example: confusion matrix and derived metrics

A fraud detector evaluates 1000 transactions with 50 actual frauds (5% prevalence). Results:

- TP = 40 (fraud caught), FN = 10 (fraud missed)
- TN = 940 (legitimate cleared), FP = 10 (false alarms)

Derived metrics:

```
Accuracy    = (40+940)/1000 = 0.98          ← looks great
Precision   = 40/(40+10)  = 0.80            ← 80% of flagged are fraud
Recall      = 40/(40+10)  = 0.80            ← 80% of fraud caught
Specificity = 940/(940+10) = 0.989          ← 98.9% of legit cleared
F1          = 2·0.8·0.8/(0.8+0.8) = 0.80
Balanced acc = (0.80 + 0.989)/2 = 0.895
```

**Why accuracy misleads:** a trivial classifier predicting "legitimate" for everything achieves accuracy `950/1000 = 0.95` — worse than our model's 0.98 but deceptively close, while catching zero fraud. The F1 of the trivial classifier is 0. Accuracy compresses the minority-class performance into the majority-class noise.

**Cost analysis:** if each missed fraud costs $10,000 and each false alarm costs $50, expected cost of our model = `10·10000 + 10·50 = $100,500`. The trivial classifier costs `50·10000 = $500,000`. The model saves $400k — but a model with recall 0.95 and precision 0.5 might cost less still. This is why threshold tuning against the actual cost matrix beats optimizing any single metric.

## ROC curve construction, step by step

A classifier outputs scores; sweeping the threshold from `+∞` to `−∞` traces the ROC curve. Example with 6 test points (3 positive, 3 negative) and scores:

| Score | Label | Threshold sweep result |
|---|---|---|
| 0.95 | + | TP=1, FP=0 → TPR=1/3, FPR=0/3=0 |
| 0.80 | − | TP=1, FP=1 → TPR=1/3, FPR=1/3 |
| 0.70 | + | TP=2, FP=1 → TPR=2/3, FPR=1/3 |
| 0.55 | − | TP=2, FP=2 → TPR=2/3, FPR=2/3 |
| 0.40 | + | TP=3, FP=2 → TPR=1, FPR=2/3 |
| 0.20 | − | TP=3, FP=3 → TPR=1, FPR=1 |

Points: `(0, 1/3), (1/3, 1/3), (1/3, 2/3), (2/3, 2/3), (2/3, 1), (1, 1)` — plotting TPR vs FPR gives the ROC curve. **AUC** is the area under it; for this example, trapezoidal integration gives approximately `AUC ≈ 0.78`.

**AUC interpretation:** the probability that a random positive scores higher than a random negative — the Mann-Whitney U statistic. AUC = 0.5 means scores carry no ranking information; AUC = 1.0 perfect ranking.

**When ROC misleads:** with 1% prevalence, a classifier can achieve AUC = 0.9 while precision at 80% recall is only 0.2 — the FPR of 0.1 still produces 10× more false positives than true positives. PR curves expose this; always check both under imbalance.

## SMOTE worked example

SMOTE (Chawla et al., 2002) generates synthetic minority examples by interpolating between a minority point and its minority neighbors. For minority points `x_i` and `x_j` (both class 1) and random `λ ∈ [0,1]`:

```
x_new = x_i + λ(x_j − x_i)
```

Example: fraud cases at feature vectors `x_i = (amount=100, freq=2)` and `x_j = (amount=300, freq=5)`, `λ = 0.5` → `x_new = (200, 3.5)` labeled fraud. This fills gaps between minority examples rather than duplicating them, reducing overfitting vs. random oversampling.

**Variants:**
- **Borderline-SMOTE**: only oversample minority points near the decision boundary (using k-NN majority-class neighbors) — focuses capacity where it matters.
- **ADASYN**: generates more synthetic points for minority examples that are harder to learn (more majority neighbors).
- **SMOTE-NC**: handles nominal/categorical features.
- **SMOTE-ENN / SMOTE-Tomek**: clean overlapping examples after oversampling.

**Limitations:** SMOTE assumes minority examples lie on a locally linear manifold; for complex/nonlinear class boundaries it can generate unrealistic points in sparse regions. It also ignores feature correlations unless applied carefully.

## Multiclass metrics formalized

For `K` classes with one-vs-rest confusion:

- **Micro precision/recall/F1**: pool all class-wise TP/FP/FN; dominated by majority class.
- **Macro**: compute per-class metric, average equally — treats all classes as equally important.
- **Weighted**: per-class metric weighted by support (class frequency) — between micro and macro.

Example: 3 classes with recalls `[0.9, 0.9, 0.5]` and supports `[900, 90, 10]`:
- Micro recall = `(0.9·900 + 0.9·90 + 0.5·10)/1000 = 0.895`
- Macro recall = `(0.9+0.9+0.5)/3 = 0.767`
- Weighted = same as micro here since weighted by support.

Macro exposes the weak class; micro hides it. For imbalanced multiclass, report both plus per-class recall.

## Calibration worked example

A model outputs probabilities; on a calibration set of 1000 predictions:

| Predicted p | Count | Actual positive rate |
|---|---|---|
| 0.1–0.2 | 400 | 0.15 |
| 0.4–0.5 | 300 | 0.42 |
| 0.8–0.9 | 200 | 0.65 |
| 0.9–1.0 | 100 | 0.88 |

The model is **overconfident**: predictions of 0.85 are right only 65% of the time. Platt scaling fits `σ(a·s + b)` mapping raw scores to calibrated probabilities; isotonic regression fits a monotone step function. After calibration, a prediction of 0.85 should correspond to ~85% empirical accuracy.

**Reliability diagram** plots predicted vs. empirical frequency per bin; perfect calibration is the diagonal. **Expected Calibration Error (ECE)**: `Σ_b (n_b/N)·|acc(b) − conf(b)|` — a single-number summary.

## Error analysis methodology

Systematic error analysis drives improvement:

1. **Sample misclassifications** stratified by confidence (high-confidence errors are most damaging).
2. **Categorize**: label noise, ambiguous cases, systematic biases (e.g., all errors on a subgroup), feature gaps (missing information), model limitations.
3. **Quantify**: what fraction of errors fall in each category?
4. **Prioritize**: fix label noise first (data-centric), then feature gaps, then model capacity.

Common finding: 10–30% of "model errors" are actually label errors — cleaning the data often beats model changes.

## Exercises

1. **Confusion matrix.** Given TP=80, FP=20, FN=40, TN=860, compute accuracy, precision, recall, F1, specificity, balanced accuracy.

2. **ROC construction.** For scores `[0.9, 0.7, 0.6, 0.4, 0.3]` with labels `[+, −, +, −, +]`, list the (FPR, TPR) points as the threshold sweeps and estimate AUC.

3. **SMOTE trace.** Given minority points `(1,1)` and `(3,3)` and `λ = 0.25`, compute the synthetic point. Explain why SMOTE might fail if the two points are actually from different sub-clusters.

4. **Multiclass metrics.** For recalls `[0.95, 0.80, 0.60]` with supports `[500, 300, 200]`, compute micro, macro, and weighted recall.

5. **Calibration decision.** A model has AUC = 0.92 but ECE = 0.15. A downstream system thresholds at `p = 0.8` for auto-approval. Should you calibrate first? What could go wrong?

6. **Cost-sensitive threshold.** With FN cost = $1000 and FP cost = $10, derive the optimal threshold on predicted probability and explain how you'd find it on validation data.

## Generative vs. discriminative: a concrete comparison

Consider handwritten digit classification with `n = 100` labeled examples per class.

**Generative approach (QDA/Gaussian per class):** estimate `μ_k`, `Σ_k` for each class, compute `p(x|k)`, apply Bayes. With 100 samples and `d = 784` pixels, `Σ_k` is singular — must regularize heavily (diagonal covariance = naive Bayes assumption). Works but crude.

**Discriminative approach (logistic regression):** directly learn `w_k` for `p(y=k|x)`. With `d = 784` features and `n = 1000` total, the system is underdetermined — needs L2 regularization or dimensionality reduction. Still, the decision boundary is optimized for classification, not density estimation.

**Empirical finding:** on small data with well-specified generative models (e.g., Gaussian class-conditional with shared covariance = LDA), generative classifiers often win because they need fewer parameters. On larger data or when the generative assumption is violated, discriminative wins because it doesn't waste capacity modeling `p(x)` regions irrelevant to the boundary.

## Ordinal classification

When classes have natural order (disease severity: mild < moderate < severe; ratings: 1–5 stars), treat as ordinal rather than nominal:

- **Threshold models**: cumulative link models `P(Y ≤ k|x) = σ(θ_k − w^Tx)` — learn a single direction `w` and ordered thresholds `θ_1 < θ_2 < ...`.
- **Regression-then-round**: predict continuous score, round to nearest class — simple but ignores class boundaries.
- **Ordinal losses**: penalize predictions by distance from true class (`|ŷ − y|`), not just correctness.

Ordinal structure reduces the hypothesis space (one direction vs. `K` independent directions) and improves sample efficiency when the ordering is real.

## Class imbalance: beyond resampling

Beyond SMOTE and class weights, modern approaches:

- **Focal loss** (Lin et al., 2017): `L = −(1−p_t)^γ log(p_t)` — down-weights easy examples so the model focuses on hard minority cases. `γ = 2` standard.
- **Class-balanced loss**: weights inversely proportional to effective number of samples `(1−β)/(1−β^{n_j})`.
- **LDAM** (label-distribution-aware margin): enforces larger margins for minority classes.
- **Decoupled training**: learn representations on imbalanced data, then retrain only the classifier head on balanced data (cRT, classifier retraining).
- **Ensemble methods**: balance cascades, easy ensemble — train multiple models on different balanced subsets.

## Zero-shot and few-shot classification details

**Zero-shot learning**: classify into classes never seen in training, using semantic descriptions. CLIP aligns image and text embeddings in a shared space; classification = nearest text embedding. Requires a good vision-language model and descriptive class names.

**Few-shot learning**: learn from `k` examples per class (typically `k ∈ {1, 5}`). Approaches:

- **Prototypical networks**: embed support examples, compute class prototypes (means), classify by nearest prototype in embedding space.
- **MAML** (model-agnostic meta-learning): learn initialization that adapts quickly to new tasks via few gradient steps.
- **In-context learning** (LLMs): provide examples in the prompt; the model infers the task without weight updates — emergent few-shot ability at scale.

Few-shot performance depends heavily on the quality of the pretrained embeddings — self-supervised pretraining on massive data is what makes modern few-shot viable.

## Evaluation metrics comparison table

| Metric | Sensitive to imbalance? | Probabilistic? | Use when |
|---|---|---|---|
| Accuracy | Yes (misleading) | No | Balanced classes only |
| Precision | Yes (per-class) | No | Cost of FP high |
| Recall | Yes (per-class) | No | Cost of FN high |
| F1 | Partially | No | Balanced precision/recall |
| ROC-AUC | No (misleading under imbalance) | No | Ranking quality, balanced data |
| PR-AUC | Yes (appropriate) | No | Imbalanced data |
| Log-loss | No | Yes | Probabilities matter |
| Brier score | No | Yes | Probabilities matter, bounded |
| ECE | No | Yes | Calibration specifically |
| Balanced accuracy | No | No | Imbalanced, equal class importance |

## Exercises (continued)

7. **Generative vs. discriminative.** Construct a scenario where QDA outperforms logistic regression and explain why (hint: think about class-conditional distributions).

8. **Ordinal regression.** For disease severity with 4 ordered classes, write the cumulative link model and explain why it needs fewer parameters than multinomial logistic regression.

9. **Focal loss computation.** For `p_t = 0.9` (easy example) and `p_t = 0.3` (hard example) with `γ = 2`, compute the focal loss for each and explain how it differs from standard cross-entropy.

10. **Few-shot design.** Design a few-shot classification system for rare plant diseases: what pretrained encoder would you use, how would you compute prototypes, and how would you evaluate with only 5 examples per class?

## Multilabel evaluation detail

For multilabel classification (each instance has a subset of labels), standard metrics extend:

- **Hamming loss**: fraction of labels incorrectly predicted (per-label error rate).
- **Subset accuracy**: exact match — all labels correct. Very strict; rare in practice.
- **Micro/macro F1**: pool or average per-label F1.
- **Label ranking average precision**: for ranked label predictions.
- **Example-based metrics**: macro/micro precision/recall over label sets.
- **Jaccard index**: intersection over union of predicted and true label sets, averaged over instances — a stricter measure than Hamming loss that penalizes both false positives and false negatives symmetrically.
- **Macro-averaged AUC**: compute ROC-AUC per label, average across labels — standard for multilabel ranking evaluation.

Example: 3 labels, true `{A, C}`, predicted `{A, B}` → subset accuracy = 0 (B wrong, C missed), Hamming loss = 2/3 incorrect labels... actually 2 labels wrong out of 3 → 0.667. Per-label: A correct, B FP, C FN.

## Practical checklist for classification projects

1. Define classes and labeling protocol; audit label quality.
2. Check class distribution; decide metrics before modeling.
3. Baseline: majority class / simple model.
4. Handle imbalance via resampling/weights/loss — validate each.
5. Tune threshold on validation set against cost matrix.
6. Calibrate probabilities if downstream decisions need them.
7. Evaluate on held-out test once; report per-class metrics.
8. Error analysis: categorize failures, iterate.

**Further reading:** Hastie et al. (2009) chapters 4, 10; Fawcett (2006) ROC analysis; Chawla et al. (2002) SMOTE; Lin et al. (2017) focal loss; Pedregosa et al. (2011) scikit-learn; Ng & Jordan (2002) on generative vs. discriminative convergence rates; Niculescu-Mizil & Caruana (2005) on classifier calibration across methods.
