---
domain_id: AIIS-04-017
title: "Supervised Learning: Classification, Regression, and Structured Prediction"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div04-05-12
keywords: [supervised learning, classification, regression, multiclass, ordinal regression, ranking, calibration, cost-sensitive learning, structured prediction]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/04_MACHINE_LEARNING/CH017_SUPERVISED_LEARNING_CLASSICAL.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Supervised Learning: Classification, Regression, and Structured Prediction

## Abstract

Supervised learning is the branch of machine learning in which a model is trained on labeled examples $(x_i, y_i)$ to predict the label of unseen inputs. This chapter formalizes the main task families—binary and multiclass classification, regression, multilabel and multioutput prediction, ordinal regression, ranking, and structured prediction—together with the loss functions and evaluation metrics appropriate to each. It covers the probabilistic view of prediction (conditional distributions, Bayes risk, proper scoring rules), decision-theoretic prediction under asymmetric costs, probability calibration, and the classical algorithm families: linear models, generalized linear models, naive Bayes, k-nearest neighbors, decision trees, ensembles (random forests, gradient boosting), support vector machines, and Gaussian processes. For each family the chapter gives the core mathematical formulation, representative algorithms, strengths and weaknesses, and known limitations, culminating in open problems such as reliable uncertainty quantification, fairness under asymmetric costs, and calibration under distribution shift.

## Keywords

supervised learning, classification, regression, multiclass, multilabel, ordinal regression, ranking, calibration, cost-sensitive learning, decision trees, gradient boosting, support vector machines, Gaussian processes, structured prediction

## 1. The Supervised Learning Problem

### 1.1 Formal setup

Given i.i.d. samples $(x_i, y_i) \sim P_{XY}$ with $x \in \mathcal{X} \subseteq \mathbb{R}^d$ and $y \in \mathcal{Y}$, learn $f: \mathcal{X} \to \mathcal{Y}$ minimizing expected loss $R(f) = \mathbb{E}[\ell(f(x), y)]$ (Chapter 016). Supervision means $y$ is observed for training inputs; the challenge is transferring the learned mapping to new $x$ drawn from the same (or a related) distribution.

### 1.2 Task taxonomy

| Task | Output space $\mathcal{Y}$ | Canonical losses |
|---|---|---|
| Binary classification | $\{0,1\}$ or $[0,1]$ | 0–1, log-loss, hinge |
| Multiclass classification | $\{1,\dots,K\}$ | 0–1, cross-entropy |
| Multilabel classification | $\{0,1\}^L$ | per-label log-loss, subset 0–1 |
| Multioutput regression | $\mathbb{R}^q$ | squared/absolute error |
| Ordinal regression | Ordered categories $\{1 < \dots < K\}$ | cumulative link, threshold losses |
| Ranking / scoring | Scores over items | Pairwise hinge, AUC surrogate, listwise losses |
| Structured prediction | Combinatorial outputs (sequences, graphs, trees) | Task-specific decomposable losses |

## 2. Classification

### 2.1 Binary classification

The Bayes-optimal classifier under 0–1 loss predicts $\hat{y}(x) = \mathbb{1}[P(y{=}1|x) \ge 1/2]$—the decision depends only on the posterior probability. Under asymmetric costs $C_{FP}, C_{FN}$, the optimal threshold shifts to $\hat{y}(x) = \mathbb{1}[P(y{=}1|x) \ge C_{FP}/(C_{FP}+C_{FN})]$ [ESTABLISHED]. This makes probability estimation, not just ranking, decision-relevant.

The workhorse models:

- **Logistic regression:** $p(y{=}1|x) = \sigma(w^\top x + b)$, fit by penalized maximum likelihood; convex, fast, calibrated, but linearly limited in the raw features [ESTABLISHED].
- **Linear discriminant analysis (LDA):** generative Gaussian model; yields quadratic decision boundaries under unequal covariances (QDA) [ESTABLISHED].
- **Naive Bayes:** $P(x|y) = \prod_j P(x_j|y)$; computationally trivial, robust in high dimensions with small $n$, but the independence assumption is rarely true [ESTABLISHED; performance loss is task-dependent].
- **Support vector machines (SVM):** maximize the margin $\max \frac{2}{\|w\|}$ subject to $y_i(w^\top x_i + b) \ge 1 - \xi_i$, with slack $\xi_i \ge 0$ and penalty $C$. The kernel trick replaces inner products with $k(x,x')$, enabling nonlinear boundaries. Margin maximization gives good generalization bounds; training scales poorly to millions of points; probability estimates require post-hoc calibration [ESTABLISHED].
- **k-nearest neighbors:** nonparametric; prediction is a vote/average among the $k$ closest training points in a chosen metric. Curse of dimensionality makes it impractical in high-dimensional raw spaces; strong with good embeddings or small intrinsic dimension [ESTABLISHED].
- **Decision trees:** recursive axis-aligned splits minimizing impurity (Gini or entropy). Greedy, interpretable, handle mixed features, but high variance; unstable to small data changes [ESTABLISHED].

### 2.2 Multiclass classification

Extensions: softmax regression $p(y{=}k|x) = e^{w_k^\top x}/\sum_j e^{w_j^\top x}$ trained by cross-entropy; one-vs-rest and one-vs-one reductions for arbitrary binary classifiers; native multiclass trees and gradient boosting [ESTABLISHED]. Cross-entropy has the property that its minimizer is the true posterior—an instance of proper scoring rules (Section 5).

### 2.3 Multilabel and multioutput

When an instance can carry several labels simultaneously ($y \in \{0,1\}^L$), two modeling philosophies exist [ESTABLISHED]: **problem transformation** (independent binary classifiers per label, or classifier chains that condition on previous labels) and **algorithm adaptation** (native multilabel trees, neural networks with sigmoid outputs). Label correlations are exploited by classifier chains, conditional random fields, and structured-output approaches; treating labels as independent loses accuracy when correlations are strong [EMERGING].

### 2.4 Ordinal regression

When classes are ordered (ratings, disease stages), treating them as nominal wastes information, while plain regression ignores discreteness. Cumulative link models assume latent $z = w^\top x + \epsilon$ with ordered thresholds $-\infty = \theta_0 < \theta_1 < \dots < \theta_K = \infty$: $P(y \le k|x) = F(\theta_k - w^\top x)$. Neural and gradient-boosted variants exist [ESTABLISHED]. Threshold constraints ($\theta_1 < \theta_2 < \dots$) are enforced by parameterization or penalty [ESTABLISHED].

## 3. Regression

### 3.1 Linear and generalized linear models

Linear regression minimizes $\sum_i (y_i - w^\top x_i - b)^2$, with closed-form solution $w = (X^\top X)^{-1} X^\top y$ when $X^\top X$ is invertible; ridge regression adds $\lambda \|w\|^2$ yielding $w = (X^\top X + \lambda I)^{-1} X^\top y$ [ESTABLISHED]. The $\ell_1$ penalty produces sparse solutions (lasso); elastic net combines both.

**Generalized linear models (GLMs)** extend to non-Gaussian responses via a link function: Poisson regression for counts, binomial for proportions, gamma for positive skewed outcomes [ESTABLISHED].

### 3.2 Nonparametric regression

- **k-NN regression** and **kernel regression** (Nadaraya–Watson: $\hat{f}(x) = \sum_i K_h(x - x_i) y_i / \sum_i K_h(x - x_i)$) [ESTABLISHED].
- **Decision-tree regression** partitions feature space into axis-aligned cells predicting cell means; ensembles (Section 4) dominate modern practice [ESTABLISHED].
- **Gaussian process regression:** places a prior $f \sim \mathcal{GP}(m, k)$ over functions; posterior mean and variance give predictions with calibrated uncertainty. Exact inference is $O(n^3)$, limiting use to $n \lesssim 10^4$ without sparse/approximate variants; excellent for Bayesian optimization and small-data problems [ESTABLISHED].

### 3.3 Regression losses and robustness

Squared loss is statistically efficient under Gaussian noise but sensitive to outliers; absolute loss gives median regression (robust); Huber loss interpolates; quantile regression estimates conditional quantiles, enabling prediction intervals beyond mean±σ assumptions [ESTABLISHED]. Heavy-tailed targets and heteroscedasticity motivate these alternatives.

## 4. Ensemble Methods

### 4.1 Bagging and random forests

**Bootstrap aggregating (bagging)** trains $B$ models on bootstrap resamples and averages: $\hat{f}(x) = \frac{1}{B}\sum_b f_b(x)$. Variance reduction dominates; bagging helps high-variance learners (trees) [ESTABLISHED].

**Random forests** add feature subsampling at each split: at every node, draw $m \approx \sqrt{d}$ features and pick the best split among them. This decorrelates trees, further reducing variance. Out-of-bag error provides a nearly free validation estimate [ESTABLISHED].

### 4.2 Boosting and gradient boosting machines

Boosting fits an additive model $F(x) = \sum_{m=1}^{M} \nu\, h_m(x)$ greedily, at each stage fitting a weak learner to the negative gradient of the loss:

$$h_m \approx \arg\min_h \sum_i \left( -\frac{\partial \ell(y_i, F_{m-1}(x_i))}{\partial F} - h(x_i) \right)^2.$$

For squared loss the negative gradient is the residual $y_i - F_{m-1}(x_i)$; for logistic loss it is the working response. Learning rate $\nu$ (shrinkage) controls overfitting. **XGBoost, LightGBM, CatBoost** are engineered implementations with histogram binning, second-order Taylor approximations, missing-value handling, and leaf-wise tree growth [ESTABLISHED]. GBMs remain state-of-the-art on tabular data, often outperforming deep networks on structured non-image inputs [ESTABLISHED empirically].

AdaBoost (the original boosting) reweights examples exponentially by current error: $w_i \leftarrow w_i \exp(-\alpha_t y_i h_t(x_i))$, $\alpha_t = \frac{1}{2}\ln\frac{1-\epsilon_t}{\epsilon_t}$; effective only for weak learners better than chance and sensitive to label noise [ESTABLISHED].

## 5. Proper Scoring Rules and Probability Estimation

A scoring rule $S(p, y)$ is **proper** if $\mathbb{E}_y[S(p,y)]$ is minimized at the true distribution $p = P(y|x)$. Log-loss (cross-entropy) and Brier score are strictly proper; accuracy (0–1) is not [ESTABLISHED]. This gives a principled route from probabilistic predictions to decisions: estimate $p(y|x)$ well, then apply decision theory. Models trained for accuracy may produce poorly calibrated probabilities; post-hoc calibration (Platt scaling—sigmoid on scores; isotonic regression—monotone remapping) fixes this on held-out data [ESTABLISHED].

## 6. Ranking and Recommendation

### 6.1 Pointwise, pairwise, listwise

Learning-to-rank orders items by relevance rather than classifying them [ESTABLISHED].

- **Pointwise:** treat relevance grades as regression/classification targets.
- **Pairwise:** minimize hinge/logistic loss over pairs $\ell(s_i - s_j, r_i, r_j)$; LambdaRank weights pairs by $|\Delta \mathrm{NDCG}|$.
- **Listwise:** optimize a surrogate of NDCG or MAP over whole lists (ListNet, ListMLE).

### 6.2 Implicit feedback

When only clicks/purchases are observed, missing data are ambiguous (not-interested vs. not-shown). Matrix factorization and Bayesian personalized ranking (BPR) optimize $\sum \log \sigma(s_{ui} - s_{uj})$ over observed/unobserved pairs [ESTABLISHED]. Evaluation uses ranking metrics—MAP, MRR, NDCG—rather than accuracy [ESTABLISHED].

## 7. Structured Prediction

Many real outputs are structured: sequences (NER, parsing), graphs, trees, alignments, sets. Exact inference is often intractable; practical approaches [ESTABLISHED]:

- **Decomposition:** predict parts independently then enforce constraints (BIO tagging with Viterbi decoding).
- **Maximum-margin Markov networks / structured SVMs:** joint scoring $s(x,y) = w^\top \Phi(x,y)$ with loss-augmented decoding.
- **CRFs:** discriminative sequence models $p(y|x) \propto \exp(\sum_t \phi_t(y_{t-1}, y_t, x) + \sum_t \psi_t(y_t, x))$; exact inference via forward–backward and Viterbi.
- **Neural approaches:** encoder + autoregressive or non-autoregressive decoder; see Chapter 022–023.

## 8. Cost-Sensitive and Fairness-Aware Learning

Asymmetric misclassification costs change both the loss and the decision threshold (Section 2.1). Training-time cost weighting (multiply loss of class $k$ by $c_k$), resampling, and threshold-moving on validation data are standard [ESTABLISHED]. Fairness constraints—equalized odds, demographic parity—add constraints to ERM, often via Lagrangian penalties or adversarial debiasing; they trade off accuracy for equity and admit no universal optimum [CONTESTED which criterion is "correct"; ESTABLISHED that tradeoffs exist].

## 9. Evaluation

### 9.1 Classification metrics

Accuracy, precision/recall/F1 (with macro/micro/weighted variants for imbalance), ROC-AUC (threshold-independent ranking quality), PR-AUC (better under extreme imbalance), confusion-matrix-derived metrics, calibration error (ECE, MCE), and log-loss. No single metric captures deployment value; metric choice must reflect cost structure [ESTABLISHED].

### 9.2 Regression metrics

Mean squared error (efficiency under Gaussian noise), mean absolute error (robust), $R^2$, and quantile losses for intervals. Prediction intervals should have target coverage, verified via calibration plots or conformal prediction [ESTABLISHED; conformal methods are distribution-free under exchangeability].

## 10. Classical Algorithm Summary and Selection

| Family | Strengths | Weaknesses | Best for |
|---|---|---|---|
| Logistic/GLM | Convex, calibrated, interpretable | Linear boundary | Baseline, small data, high stakes needing transparency |
| Naive Bayes | Trivial training, high-D | Independence assumption | Text counts, small $n$ |
| kNN | Nonparametric | Curse of dimensionality, slow inference | Low-D, local structure, small data |
| Trees | Interpretable, mixed features | High variance alone | Baselines, rule extraction |
| Random forest | Robust, OOB error | Slower than GBM typically | Medium tabular, stability |
| GBM (XGBoost/LightGBM/CatBoost) | SOTA tabular | Hyperparameter-sensitive | Structured/tabular production |
| SVM | Margin theory, kernels | Poor scaling, uncalibrated | Small/medium data, margin intuition |
| Gaussian processes | Principled uncertainty | $O(n^3)$ | Small data, Bayesian opt, active learning |
| Neural nets | Universal approximators, scalable | Data-hungry, opaque | Large-scale, images/text/audio |

## 11. Limitations and Open Problems

1. **Calibration under shift:** post-hoc calibration assumes test≈validation distribution [ESTABLISHED problem; EMERGING fixes].
2. **Subgroup performance:** average accuracy can mask failure on minority subgroups; mitigation methods exist but trade-offs persist [ESTABLISHED].
3. **Label noise:** real labels are noisy; robust losses and noise-robust boosting help but add complexity [EMERGING].
4. **Counterfactual/deployment performance:** training metrics do not predict field performance under covariate shift; ongoing monitoring and retraining pipelines are required (Chapter 020).
5. **Probabilistic guarantees:** conformal prediction gives distribution-free coverage under exchangeability but widens under shift [EMERGING].

## 12. Worked Examples: From Data to Decision

### 12.1 Cost-sensitive screening: a worked decision problem

A hospital screens chest X-rays for a condition with prevalence $\pi = 0.02$. A model outputs calibrated probability $p(x) = P(y=1|x)$. Suppose a missed case costs $C_{FN} = 50{,}000$ (delayed treatment) and a false positive costs $C_{FP} = 5{,}000$ (unnecessary workup). The Bayes-optimal threshold is

$$p^* = \frac{C_{FP}}{C_{FP} + C_{FN}} = \frac{5}{55} \approx 0.091,$$

so any patient with predicted risk above ~9% is flagged—far below the naive 0.5 threshold [ESTABLISHED]. At this threshold, even the *prior* (2%) is below $p^*$, so an uninformative model correctly flags no one; as the model improves, it concentrates flags on the highest-risk patients [ESTABLISHED]. This example makes concrete why probability calibration, not just ranking, is decision-critical: two models with identical AUC but different calibration produce different optimal-threshold behavior and different realized costs [ESTABLISHED].

### 12.2 Gradient boosting on tabular data: a mechanics sketch

For a binary classification task with log-loss, gradient boosting iterates [ESTABLISHED]:

1. Initialize $F_0(x) = \log\frac{\bar{y}}{1-\bar{y}}$ (log-odds of base rate).
2. For $m = 1..M$: compute negative gradients $r_i = y_i - \sigma(F_{m-1}(x_i))$ (residuals in probability space); fit a regression tree $h_m$ to $r_i$; update $F_m = F_{m-1} + \nu h_m$ with shrinkage $\nu \approx 0.05$–$0.3$.

Each tree typically has depth 4–8 and is fit by histogram binning of features into 256 bins for speed [ESTABLISHED]. The additive structure means feature effects are roughly decomposable—useful for interpretation via SHAP values (Chapter 028). LightGBM's leaf-wise growth and CatBoost's ordered-target encoding handle high-cardinality categoricals that stump XGBoost [ESTABLISHED]. Empirically, a well-tuned GBM on tabular features (a few hundred rows × dozens of columns) frequently matches or beats a fine-tuned transformer on the same data, at a fraction of the training cost [ESTABLISHED empirically].

### 12.3 Structured prediction example: named entity recognition

In NER, the output is a label sequence $y = (y_1, \dots, y_T)$ with BIO tags. A linear-chain CRF scores $s(x,y) = \sum_t \psi_t(y_t, x) + \sum_t \phi_t(y_{t-1}, y_t)$, where emission potentials $\psi$ come from a neural encoder and transition potentials $\phi$ enforce legal tag sequences (e.g., I-ORG must follow B-ORG) [ESTABLISHED]. Inference runs Viterbi decoding—$O(TK^2)$ for $K$ tags—guaranteeing globally optimal tag sequences rather than per-token independent predictions [ESTABLISHED]. This decomposition (encoder for context, structured layer for constraints) is the template for sequence labeling, parsing, and slot filling throughout NLP (Chapter 036) [ESTABLISHED].

## 13. Evaluation Methodology in Practice

### 13.1 Cross-validation schemes that matter

The choice of CV scheme is part of the model, not an afterthought [ESTABLISHED]:

- **K-fold:** standard for i.i.d. data; stratified for imbalanced classes.
- **Group K-fold:** required when samples are correlated within groups (patients, users, documents); prevents optimistic bias from splitting correlated samples.
- **Time-series CV (rolling origin):** train past → validate future; mimics deployment.
- **Nested CV:** outer loop estimates generalization, inner loop tunes hyperparameters; required when reporting unbiased performance.

Repeated CV (multiple random seeds) reduces variance of the estimate; the standard error of a CV score is itself uncertain and should be reported via confidence intervals or bootstrap [ESTABLISHED].

### 13.2 Metric selection discipline

The metric must align with the decision, not the leaderboard [ESTABLISHED]: accuracy for balanced problems; F1 or PR-AUC under imbalance (F1's threshold sensitivity is a feature when deployment fixes a threshold); ROC-AUC for ranking quality regardless of prevalence; calibration metrics (ECE, reliability diagrams) when probabilities drive decisions; and cost-weighted metrics when errors are asymmetric [ESTABLISHED]. A common failure is reporting accuracy on a 99:1 problem where a trivial all-negative classifier scores 99% [ESTABLISHED].

### 13.3 Statistical comparison of models

When comparing two models, a paired test on the same folds (e.g., corrected resampled t-test, or the Nadeau–Bengio correction for CV variance) avoids the inflated significance of naive t-tests on overlapping resamples [ESTABLISHED]. Differences of <1% are rarely significant on moderate datasets; chasing them leads to overfitting the validation set [ESTABLISHED].

## 14. Extensions Beyond the Standard Setup

### 15.1 Survival analysis: learning from censored data

Medical and reliability data are often **right-censored**: we know an event didn't happen before the observation window closed, but not whether/when it will [ESTABLISHED]. Treating censored cases as negatives biases models; discarding them wastes data. **Survival models** estimate the hazard function $h(t|x) = \lim_{dt\to0} P(t \le T < t+dt | T \ge t, x)/dt$ or the survival function $S(t|x) = P(T > t|x)$ [ESTABLISHED]. The **Cox proportional hazards model** assumes $h(t|x) = h_0(t)\exp(w^\top x)$—covariates multiply the baseline hazard; semi-parametric, robust, interpretable via hazard ratios [ESTABLISHED]. **Random survival forests** and **deep survival models** (DeepSurv, Cox-MLP) extend to nonlinear effects and high dimensions [ESTABLISHED]. Evaluation uses concordance index (C-index, analogous to AUC for time-to-event) and calibration of survival curves [ESTABLISHED]. This is supervised learning where the label is partially observed—a problem standard classifiers cannot handle natively [ESTABLISHED].

### 15.2 Multi-output and multi-task prediction

When outputs are correlated (predicting temperature, humidity, and pressure jointly; multi-label disease codes), independent per-output models ignore shared structure [ESTABLISHED]. **Multi-output regression** via reduced-rank regression, canonical correlation, or neural networks with shared trunks exploits output correlations [ESTABLISHED]. **Multi-task learning** (Chapter 020) shares representations across related tasks; for classical models, stacked generalization and joint models (multivariate normal linear regression) are the analogues [ESTABLISHED]. The gain is largest when outputs are strongly correlated and per-task data is limited [ESTABLISHED].

### 15.3 Missing data and imputation

Real datasets have missing values; deletion wastes data and can bias if missingness is informative (MNAR—missing not at random) [ESTABLISHED]. Strategies: **mean/median imputation** (fast but biases variance), **model-based imputation** (regression on other features, MICE multiple imputation), **matrix completion** (low-rank assumption for structured missingness), and **native handling** (trees split on missingness direction; neural nets learn masks) [ESTABLISHED]. The critical question is the missingness mechanism: MCAR (random) → any method works; MAR (depends on observed) → model-based imputation valid; MNAR (depends on unobserved) → requires domain assumptions, no free lunch [ESTABLISHED]. Multiple imputation propagates imputation uncertainty into downstream inference—single imputation understates variance [ESTABLISHED].

### 15.4 Learning with noisy and weak labels at scale

Label noise is endemic: annotator errors, weak supervision heuristics, and scraped labels all inject noise [ESTABLISHED]. Beyond Chapter 018's weak supervision: **confident learning** identifies likely label errors by comparing model predictions to labels and pruning or relabeling [ESTABLISHED]; **co-teaching** trains two networks that select clean-looking examples for each other [ESTABLISHED]; **robust losses** (MAE, generalized cross-entropy, symmetric losses) bound the influence of mislabeled points [ESTABLISHED]. The key insight: modern overparameterized networks can *memorize* label noise, so noise-robust training must be combined with early stopping or regularization [ESTABLISHED].

## 15. Model Explainability for Supervised Systems

### 15.1 Local vs. global explanations

**Local explanations** describe individual predictions: SHAP values attribute each feature's contribution to a specific output ($\phi_i$ values summing to the prediction minus baseline); LIME fits a local linear surrogate around the instance; counterfactual explanations show the minimal change that flips the prediction [ESTABLISHED]. **Global explanations** describe overall model behavior: partial dependence plots, accumulated local effects (ALE), and feature-importance rankings [ESTABLISHED]. The choice depends on the question: "why was *this* loan denied?" needs local; "does income matter overall?" needs global [ESTABLISHED].

### 15.2 Explanation faithfulness

An explanation is only useful if it reflects the model's actual reasoning: **faithfulness** measures whether perturbing the explained features changes predictions as the explanation claims [ESTABLISHED]. Common failure: attention weights in transformers are not faithful explanations—high attention doesn't mean high causal influence [ESTABLISHED]. For tabular GBMs, SHAP values are provably consistent (satisfy local accuracy, missingness, consistency axioms) making them the standard for interpretable predictions [ESTABLISHED]. For neural networks, integrated gradients and DeepLIFT offer axiomatic alternatives but are computationally expensive at scale [ESTABLISHED].

### 15.3 When interpretability is mandatory

Regulated domains increasingly require interpretable predictions: credit decisions (ECOA adverse-action notices require specific reasons), medical diagnosis (FDA SaMD guidance), hiring (NYC Local Law 144 audits automated employment tools) [ESTABLISHED]. In these settings, the model choice is constrained: linear/logistic models, GAMs, and shallow trees are preferred because their explanations are exact, not approximate [ESTABLISHED]. The trend is toward **interpretable-by-design** architectures rather than post-hoc explanations of black boxes [EMERGING].

## 16. Conclusion / Synthesis

Supervised learning is decision theory wrapped around probabilistic estimation: models estimate $P(y|x)$ or directly optimize a surrogate, and Bayes-optimal decisions combine these estimates with cost structures. The classical algorithm zoo—linear models through gradient-boosted trees—remains highly competitive on tabular data while deep networks dominate unstructured domains. Key discipline: choose the loss to match the decision, calibrate probabilities when costs are asymmetric, and evaluate under the deployment distribution, not the convenient one.

## Cross-References

- Chapter 016 (Foundations of Machine Learning and Statistical Learning Theory; AIIS-04-016) — ERM, generalization, and learning-theory backdrop.
- Chapter 018 (Unsupervised, Semi-, Weakly, and Self-Supervised Learning; AIIS-04-018) — label-scarce extensions of the supervised problem.
- Chapter 019 (Reinforcement Learning; AIIS-04-019) — learning from rewards rather than labeled pairs.
- Chapter 022–023 (Neural architectures; AIIS-05-022/023) — deep models that implement most modern supervised systems.
- Division 03 (Classical and Symbolic AI) — complementary symbolic approaches to prediction and classification.
- Division 21 (AI Evaluation, Reliability and Safety) — deployment metrics, monitoring, and robustness evaluation.

## References / Further Reading

- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer. (canonical reference for all classical families)
- Bishop, C. M. (2006). *Pattern Recognition and Machine Learning*. Springer.
- Murphy, K. P. (2012). *Machine Learning: A Probabilistic Perspective*. MIT Press.
- Friedman, J. H. (2001). "Greedy function approximation: A gradient boosting machine." *Annals of Statistics* 29(5): 1189–1232.
- Breiman, L. (2001). "Random forests." *Machine Learning* 45: 5–32.
- Cortes, C., & Vapnik, V. (1995). "Support-vector networks." *Machine Learning* 20: 273–297.
- Platt, J. (1999). "Probabilistic outputs for support vector machines." *Advances in Large Margin Classifiers*.
- Zadrozny, B., & Elkan, C. (2002). "Transforming classifier scores into accurate multiclass probability estimates." *KDD*.
- Harrell, F. E. (2015). *Regression Modeling Strategies*. Springer. (ordinal and ordinal-adjacent modeling)
- Burges, C. J. C. (2010). "From rankNet to LambdaRank to LambdaMART: An overview." *Learning* 14(23): 1–19.
- Niculescu-Mizil, A., & Caruana, R. (2005). "Predicting good probabilities with supervised learning." *ICML*.
- Niculescu-Mizil, A., & Caruana, R. (2006). "Obtaining calibrated probabilities from boosting." *UAI*.
- Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). "On calibration of modern neural networks." *ICML*.
- Angelopoulos, A. N., & Bates, S. (2021). "A gentle introduction to conformal prediction." *Foundations and Trends in ML*.
