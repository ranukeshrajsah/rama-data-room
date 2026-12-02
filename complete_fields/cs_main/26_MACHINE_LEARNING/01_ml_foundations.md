---
id: ml-foundations
title: "Machine Learning Foundations: Paradigms, Learning Theory, and the ML Pipeline"
domain: machine_learning
subdomain: foundations
abstract: "An overview of machine learning as a discipline: the three paradigms (supervised, unsupervised, reinforcement), the learning pipeline, core concepts of generalization and bias-variance, and the mathematical foundations underlying modern practice."
keywords: ["machine learning", "supervised learning", "unsupervised learning", "reinforcement learning", "generalization", "bias-variance"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Mitchell, T. M. (1997). Machine Learning. McGraw-Hill."
  - "Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning, 2nd ed. Springer."
  - "Bishop, C. M. (2006). Pattern Recognition and Machine Learning. Springer."
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/01_ml_foundations.md
document_type: document
last_reviewed: 2026-11-25
---

# Machine Learning Foundations

## What machine learning is

Machine learning (ML) is the study of algorithms that improve performance on a task through experience, formalized as learning a function `f: X → Y` from data without being explicitly programmed. Mitchell's (1997) definition: "A computer program is said to learn from experience E with respect to some task T and some performance measure P, if its performance at task T, as measured by P, improves with experience E."

ML differs from classical programming: instead of writing rules, we provide examples and let the algorithm infer the mapping. This shift enables applications where rules are unknown, too complex, or too numerous to hand-encode.

## The three paradigms

### Supervised learning

Learning from labeled examples `(x_i, y_i)` where `y_i` is the target. Two subtypes:

- **Classification**: `y` discrete (spam detection, image labels, disease diagnosis).
- **Regression**: `y` continuous (house prices, temperature, stock prices).

Goal: learn `f` minimizing prediction error on unseen data. The learner has access to input-output pairs; generalization to new inputs is the challenge.

### Unsupervised learning

Learning structure from unlabeled data `x_i`. Subtypes:

- **Clustering**: partition data into groups (k-means, hierarchical, DBSCAN).
- **Dimensionality reduction**: find low-dimensional representations (PCA, t-SNE, autoencoders).
- **Density estimation**: model `p(x)` (Gaussian mixtures, normalizing flows).
- **Association rules**: find co-occurrence patterns (market basket analysis).

No ground truth exists; evaluation is intrinsic (cluster quality metrics) or downstream (does the representation help a subsequent task?).

### Reinforcement learning (RL)

Learning through interaction: an agent takes actions in an environment, receives rewards, and learns a policy maximizing cumulative reward. Unlike supervised learning, feedback is scalar and delayed; unlike unsupervised learning, there is an explicit objective. RL connects to Markov decision processes and dynamic programming (see companion treatise).

## The ML pipeline

A typical ML project follows: problem formulation → data collection → preprocessing → feature engineering → model selection → training → validation → deployment → monitoring. Each stage has failure modes: biased data collection, leakage between train/test, overfitting to validation, distribution shift in deployment.

### Data preprocessing

- **Missing values**: imputation (mean/median/mode, model-based), or learning with missingness indicators.
- **Scaling**: standardization `z = (x - μ)/σ` for distance/kernel methods; min-max for bounded ranges.
- **Encoding categorical variables**: one-hot, ordinal, target encoding, embeddings.
- **Outliers**: detection (IQR, isolation forests), robust methods, or domain-specific handling.

### Feature engineering

Creating informative representations from raw data: polynomial features, interactions, domain transformations (log for skewed data), text features (TF-IDF, embeddings), image features (before deep learning dominated). Modern deep learning largely automates feature engineering via learned representations.

## Generalization and the bias-variance tradeoff

The central problem: minimize **expected prediction error** on unseen data, decomposed as:

```
E[(y - f̂(x))²] = Bias²(f̂) + Variance(f̂) + σ²
```

- **Bias**: error from wrong assumptions (underfitting) — high bias models miss patterns.
- **Variance**: error from sensitivity to training data (overfitting) — high variance models memorize noise.
- **Irreducible error** σ²: inherent noise in the data.

The tradeoff: complex models have low bias/high variance; simple models high bias/low variance. **Regularization** (penalizing complexity) navigates this tradeoff.

## The ML pipeline in practice

### Training/validation/test split

Data is partitioned to estimate generalization: train (fit model), validation (tune hyperparameters/model selection), test (final unbiased estimate). Common splits: 60/20/20 or 80/10/10. **Cross-validation** (k-fold) uses all data more efficiently for model selection; nested CV prevents optimistic bias when both tuning and evaluation occur.

### Evaluation metrics

Classification: accuracy (misleading under class imbalance), precision, recall, F1, ROC-AUC, PR-AUC, log-loss, calibration. Regression: MSE, RMSE, MAE, R², quantile losses. The metric must match the deployment cost structure — asymmetric costs demand asymmetric metrics.

## Mathematical foundations

ML theory draws on: probability theory (generative models, Bayesian methods), statistics (hypothesis testing, confidence intervals), optimization (gradient descent, convex optimization), linear algebra (eigendecomposition, SVD), information theory (entropy, KL divergence, mutual information), and learning theory (VC dimension, PAC learning, Rademacher complexity — see companion statistical learning theory treatise).

## Modern context

Deep learning has shifted the field toward representation learning: instead of hand-engineering features, neural networks learn hierarchical representations from raw data. Foundation models (LLMs, vision transformers) exemplify a new paradigm — pretraining on massive data followed by adaptation — but the foundational concepts of generalization, bias-variance, and evaluation remain central.

## References within the treatise

Mitchell (1997); Hastie, Tibshirani & Friedman (2009); Bishop (2006); James, Witten, Hastie & Tibshirani (2021) *An Introduction to Statistical Learning*.

## The learning problem formalized

A learning problem is fully specified by three ingredients: a **data distribution** `P` over instances `X` (and labels `Y` in supervised settings), a **hypothesis class** `H` of functions the learner may choose from, and a **loss function** `L` measuring prediction quality. The learner observes a finite sample `S = {(x_1, y_1), ..., (x_n, y_n)}` drawn i.i.d. from `P` and must output `h ∈ H` (or a distribution over `H`) minimizing the **risk**:

```
R(h) = E_{(x,y)~P}[L(h(x), y)]
```

Because `P` is unknown, the learner instead minimizes the **empirical risk** `R̂_S(h) = (1/n) Σ_i L(h(x_i), y_i)`. The entire theory of learning asks: *when does minimizing empirical risk on a finite sample guarantee low true risk?* Two failure modes bound the answer — the learner may choose an `h` that fits the sample but not the distribution (**overfitting**, high variance), or the hypothesis class may be too restrictive to contain a good predictor (**underfitting**, high bias).

### Inductive bias

Every learner encodes **inductive bias** — assumptions about what the target function looks like that let it generalize from finite data. Linear regression assumes linearity; convolutional networks assume translation invariance and local spatial structure; transformers assume sequence structure with attention-based long-range dependencies. Inductive bias is not a flaw but a necessity: by the no-free-lunch theorems, no learner can be universally best; bias traded against variance is what makes learning possible at all.

## A worked example: the k-nearest-neighbors classifier

To make the abstract concrete, consider **k-NN**: given a new point `x`, find the `k` training points closest under a distance metric (usually Euclidean), and predict the majority class among them. There is no training phase — the "model" is the data itself. This illustrates key concepts:

- **Lazy learning / instance-based learning**: all computation is deferred to prediction; the hypothesis class is effectively all functions consistent with local neighborhoods.
- **Bias-variance behavior**: small `k` gives low bias (flexible, follows local structure) but high variance (sensitive to noise and to which points happen to be neighbors); large `k` smooths aggressively, raising bias and lowering variance. Choosing `k` is a direct bias-variance tradeoff.
- **Curse of dimensionality**: in high dimensions, distances concentrate — the ratio of nearest to farthest neighbor distances approaches 1, so "nearness" becomes uninformative. k-NN degrades sharply as `d` grows, which is why dimensionality reduction or feature learning matters.
- **The decision boundary**: k-NN produces piecewise-linear (for Euclidean distance) boundaries that are locally adaptive but jagged — it approximates the Bayes-optimal boundary only with enough data.

A tiny worked trace: suppose `k=3`, and a test point's three nearest neighbors have labels `{cat, cat, dog}`. Prediction: `cat` with estimated probability `2/3`. If instead the neighbors were `{cat, dog, fish}` (3 classes), the prediction is a tie broken arbitrarily — illustrating that k-NN's probability estimates are coarse, taking only `k+1` distinct values.

## Generative vs. discriminative models

A recurring design choice is whether to model `p(x|y)` (generative) or `p(y|x)` (discriminative):

| Aspect | Generative (e.g., LDA, naive Bayes, GMM) | Discriminative (e.g., logistic regression, SVM, neural nets) |
|---|---|---|
| What is modeled | `p(x|y)`, `p(y)` | `p(y|x)` directly |
| Decision via | Bayes' rule | Direct optimization |
| Sample efficiency | Often better with few labels | Needs more data |
| Missing data | Natural (marginalize) | Requires imputation or masking |
| Outliers | Sensitive (must model `p(x)` fully) | Less sensitive |
| Typical use | Small data, probabilistic output needed | Large data, accuracy priority |

Ng & Jordan (2002) showed discriminative models converge to the optimal classifier faster than generative ones as `n` grows, while generative models can reach lower asymptotic error if the model family is well-specified — a subtle but practically important distinction.

## Deriving the bias-variance decomposition

The decomposition quoted earlier can be derived for squared-error loss. Write `y = f(x) + ε` where `f(x) = E[Y|X=x]` is the regression function and `ε` is zero-mean noise independent of `x`. For an estimator `f̂` trained on random data:

```
E[(y - f̂(x))²] = E[(f(x) + ε - f̂(x))²]
              = E[(f(x) - f̂(x))²] + σ²          (cross term vanishes: E[ε]=0)
              = (f(x) - E[f̂(x)])² + Var(f̂(x)) + σ²
              = Bias²(x) + Variance(x) + σ²
```

Three consequences follow:

1. **σ² is irreducible** — no algorithm can beat it; it sets the Bayes error floor.
2. **Bias and variance trade off** only through model complexity *for a fixed hypothesis class and training procedure*; techniques like regularization, early stopping, and ensemble averaging move along this frontier.
3. **Averaging reduces variance**: since `Var(mean of m independent estimators) = Var/m`, bagging (bootstrap aggregating) provably reduces variance — the theoretical justification for random forests.

## The ML pipeline stage by stage

### Problem formulation

Before any algorithm, specify: the input space `X`, target `Y`, the loss aligned with business cost, the data-generating process, and the deployment context (latency, interpretability, fairness constraints). Poor formulation — e.g., optimizing accuracy when false negatives cost 100× false positives — dooms downstream work regardless of model quality.

### Data collection and auditing

Audit for: **selection bias** (sample not representative of deployment population), **measurement error** (label noise, sensor drift), **temporal leakage** (features that wouldn't be available at prediction time), **duplicates and near-duplicates** across splits, and **protected-attribute proxies** that enable discriminatory outcomes. Documentation of these audits is increasingly required in regulated domains.

### Preprocessing and feature engineering

All preprocessing that *learns* from data (scalers, encoders, feature selection, target encodings, imputation statistics) must be fit on training folds only and applied to validation/test — doing it on the full dataset before splitting leaks information and produces optimistic estimates. This is the single most common cause of inflated offline metrics.

### Model selection and training

Choose hypothesis class, regularization strength, and hyperparameters via cross-validation. Nested cross-validation is required when the evaluation itself involves tuning — otherwise the outer estimate is biased. Learning curves (performance vs. training-set size) diagnose whether more data or more capacity would help.

### Deployment and monitoring

Deployment introduces **training-serving skew** (features computed differently in production), **distribution shift** (population drift, seasonality), and **feedback loops** (the model's predictions influence future data — e.g., a recommender system shaping what users see). Monitoring tracks input distributions, prediction distributions, and delayed outcomes; retraining schedules balance staleness against cost.

## Common pitfalls checklist

- **Leakage**: preprocessing fit on all data; using post-outcome information as a feature; duplicate entities split across train/test.
- **Metric mismatch**: optimizing accuracy on imbalanced data; reporting ROC-AUC when precision at a fixed recall is what matters.
- **Validation overfitting**: iterating on the test set; adaptive data analysis erodes the meaning of "held-out" evaluation.
- **Unstable baselines**: comparing a tuned complex model to an untuned linear baseline.
- **Ignoring baselines**: always benchmark against trivial predictors (majority class, global mean) and simple models before reaching for complexity.

## Further reading

- Mitchell, T. M. (1997). *Machine Learning*. McGraw-Hill — the classic definitional text.
- Hastie, Tibshirani & Friedman (2009). *The Elements of Statistical Learning* — the standard graduate reference; chapters 2–7 cover foundations through trees.
- Bishop (2006). *Pattern Recognition and Machine Learning* — probabilistic perspective.
- James, Witten, Hastie & Tibshirani (2021). *An Introduction to Statistical Learning* — accessible companion.
- Shalev-Shwartz & Ben-David (2014). *Understanding Machine Learning* — rigorous learning-theory treatment.

## Pseudocode: the generic supervised learning loop

```
function TRAIN_AND_EVALUATE(D_raw, model_family, loss, k):
    D ← AUDIT_AND_CLEAN(D_raw)            # dedupe, fix labels, document missingness
    splits ← STRATIFIED_KFOLD_SPLIT(D, k) # preserve class ratios per fold
    best ← None
    for params in GRID_OR_SEARCH_SPACE:
        scores ← []
        for (train_idx, val_idx) in splits:
            preproc ← FIT_PREPROCESSOR(D[train_idx])   # fit on train ONLY
            model ← TRAIN(model_family, preproc(D[train_idx]), params)
            scores.append(EVALUATE(model, preproc(D[val_idx])))
        if MEAN(scores) > best.score: best ← (params, MEAN(scores))
    final ← TRAIN(model_family, PREPROCESS_ALL_TRAIN(D), best.params)
    report ← EVALUATE(final, held_out_test_set)         # untouched until now
    return final, report
```

Two properties deserve emphasis: the preprocessor is re-fit inside every fold (so validation estimates reflect realistic deployment where preprocessing is learned from training data only), and the test set is evaluated exactly once at the end.

## Worked example: computing expected risk for a trivial learner

Suppose a binary classification problem where 90% of instances are class 0, and consider the constant predictor `f̂(x) = 0` under 0-1 loss. Its true risk is `R = P(Y=1) = 0.1` — better than random guessing in accuracy terms, yet useless if the cost of a false negative is high. Now suppose a perfect classifier exists with `R = 0`. The gap between `0.1` and `0` is the entire room for learning; the learner's job is to capture the 10% minority signal without the variance cost of a needlessly complex model. This example illustrates why the *problem formulation* — particularly the loss — dominates algorithm choice.

## Inductive bias in depth

Bias appears at every level of a system:

- **Algorithmic bias**: the hypothesis class itself (e.g., linear separator vs. arbitrary function).
- **Optimization bias**: even within a rich class, gradient descent converges to particular solutions (e.g., minimum-norm interpolators in overparameterized regimes).
- **Data bias**: the training distribution shapes what can be learned; models cannot learn patterns absent from data.

Modern deep learning operates in the **overparameterized regime** where the model can interpolate the training data exactly (zero empirical risk) yet generalizes well — a phenomenon classical bias-variance theory does not fully explain and an active research area (double descent, benign overfitting).

## Exercises

1. **Bias-variance by hand.** Consider regression on a single feature with true function `f(x) = x²` on `x ∈ [-1,1]`. Sketch how the expected error of (a) a constant predictor `f̂ = 0`, (b) the linear fit `f̂ = ax + b`, and (c) a high-degree polynomial would decompose into bias, variance, and noise terms as training-set size grows. Which term dominates for each?

2. **Leakage hunt.** A team computes TF-IDF features on all documents, then splits into train/test and trains a classifier. Identify the leakage, explain why it inflates test scores, and rewrite the pipeline so preprocessing is leak-free.

3. **Metric design.** A hospital deploys a sepsis predictor. False negatives delay treatment; false positives cause unnecessary tests. Propose a loss function and an evaluation metric aligned with this cost structure, and explain why accuracy is inappropriate.

4. **k-NN trace.** Given 2-D points with labels, manually trace k-NN with `k=3` for a query point near a class boundary. How does the prediction change for `k=1`, `k=5`, `k=11`?

5. **Inductive bias audit.** For each of: linear regression, random forest, convolutional network, transformer — state the core inductive bias and one problem type where it is well-matched and one where it fails.

## Glossary of core terms

- **Empirical risk** `R̂_S(h)`: average loss on the observed sample; the quantity actually minimized.
- **Generalization gap**: `R(h) − R̂_S(h)`; the price of finite data.
- **Hypothesis class** `H`: the set of functions the learner may output; determines inductive bias.
- **ERM**: empirical risk minimization — the dominant learning paradigm.
- **Sample complexity**: number of examples needed to achieve error `ε` with probability `1−δ`; grows with hypothesis-class capacity.
- **Distribution shift**: mismatch between training distribution `P_train` and deployment distribution `P_test`.
- **Calibration**: agreement between predicted probabilities and empirical frequencies.
- **Pretext task**: an unsupervised objective (next-token prediction, contrastive discrimination) whose solution yields useful representations.

## Theorem–proof pair: why regularization can reduce expected error

**Theorem (informal).** Let `H` be a hypothesis class containing both a complex predictor `f_c` and a restricted predictor `f_s`, where `f_s` is a smoothed/regularized version of `f_c`. If the true function lies closer (in `L2`) to `f_s` than to the particular `f_c` selected by ERM on a finite sample, then for sufficiently large `n`, `E[R(f̂_s)] < E[R(f̂_c)]` even though `R̂(f̂_c) ≤ R̂(f̂_s)` on the training data.

**Proof sketch.** Decompose expected error via bias-variance. ERM over `H` minimizes `R̂`, which with probability approaching 1 approaches `min_{h∈H} R(h)` as `n→∞` — but for finite `n`, the minimizer of `R̂` has variance `Var(f̂_c)` proportional to the effective capacity of `H` (formalized by VC dimension / Rademacher complexity). The restricted class `H_s ⊂ H` has strictly smaller capacity, hence `Var(f̂_s) < Var(f̂_c)`. Its bias is higher in the worst case, but if the true `f` lies within (or near) `H_s`, the bias increase is small while the variance reduction is first-order in `n^{-1/2}`-type bounds. Since `E[R] = Bias² + Var + σ²`, the variance term dominates at moderate `n`, giving `E[R(f̂_s)] < E[R(f̂_c)]`. ∎

**Intuition.** This is exactly why ridge regression beats OLS when `p` is large relative to `n`, why early stopping regularizes neural networks, and why bagging helps: all restrict effective capacity to buy variance reduction. The theorem's hypothesis — that truth is "simple" relative to the hypothesis class — is the inductive-bias assumption underlying virtually all practical ML.

## Notes on scale and computation

Modern ML systems must also reason about **compute** as a resource: training cost grows with model size, data size, and optimization steps; inference cost constrains deployment (latency, energy). The scaling laws observed in deep learning — loss decreasing as a power law in parameters, data, and compute — are empirical regularities, not theorems, and remain active research topics. Practitioners should treat reported benchmark numbers with skepticism: results depend on tuning budgets, hardware, and evaluation protocols; see the companion treatise on model selection for disciplined comparison methodology.
