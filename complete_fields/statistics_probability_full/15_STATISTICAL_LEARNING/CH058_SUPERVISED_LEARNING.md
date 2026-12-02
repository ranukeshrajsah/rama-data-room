---
domain_id: STAT-15-058
title: Supervised Learning Algorithms — Trees, Ensembles, Kernels, and SVMs
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p13-15
keywords: [decision tree, random forest, gradient boosting, SVM, kernel method, k-nearest neighbors, naive Bayes, ensemble, boosting, bagging]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/15_STATISTICAL_LEARNING/CH058_SUPERVISED_LEARNING.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Supervised Learning Algorithms — Trees, Ensembles, Kernels, and SVMs

## Abstract

This chapter surveys the major supervised learning algorithms, organized by their underlying principles. We cover **linear methods** (linear regression, logistic regression, ridge/lasso), **tree-based methods** (decision trees, random forests, gradient boosting), **kernel methods** (kernel regression, support vector machines), **instance-based methods** (k-nearest neighbors), **probabilistic methods** (naive Bayes, discriminant analysis), and **ensemble methods** (bagging, boosting, stacking). For each, we give the model, the loss function, the estimation procedure, key hyperparameters, strengths and weaknesses, and when to use it. We emphasize that these algorithms are all instances of ERM/SRM from the foundations chapter — they differ in the function class $\mathcal{F}$ and the regularization strategy. The chapter is a practical guide to choosing and understanding supervised learners.

## Keywords

decision tree · random forest · gradient boosting · SVM · kernel method · k-NN · naive Bayes · ensemble · boosting · bagging · supervised learning

## 1. Linear Methods

### 1.1 Linear regression

**Linear regression** models $E[Y \mid X] = X'\beta$ and minimizes squared loss. The OLS estimator $\hat\beta = (X'X)^{-1}X'Y$ is the ERM solution. **Ridge** adds L2 penalty; **lasso** adds L1 penalty; **elastic net** combines both. Linear regression is the baseline for regression tasks — interpretable, fast, and optimal under Gaussian errors.

### 1.2 Logistic regression

**Logistic regression** models $P(Y=1 \mid X) = \text{logit}^{-1}(X'\beta)$ and minimizes log loss. It is the standard for binary classification. Multinomial and ordinal extensions handle multi-category outcomes (see the categorical data chapters).

### 1.3 When linear methods fail

Linear methods assume a linear relationship between $X$ and the response. When the relationship is nonlinear or involves interactions, they underfit. Solutions: polynomial features, splines, GAMs, or switch to nonlinear methods (trees, kernels, neural networks).

## 2. Tree-Based Methods

### 2.1 Decision trees

A **decision tree** partitions the feature space into rectangular regions and predicts the majority class (classification) or mean (regression) in each region. The tree is built by recursively splitting on the feature that most reduces impurity (Gini, entropy, or variance).

**Strengths**: interpretable, handles nonlinear relationships and interactions, requires no feature scaling, handles missing values.
**Weaknesses**: high variance (small changes in data → different trees), prone to overfitting, unstable.

**Key hyperparameters**: max depth, min samples per leaf, min samples per split, criterion.

### 2.2 Random forests

**Random forests** (Breiman 2001) are an ensemble of decision trees trained on bootstrap samples with random feature subsets at each split. The final prediction is the majority vote (classification) or average (regression) over trees.

**Why it works**: bagging (bootstrap aggregating) reduces variance; random feature selection decorrelates trees, further reducing variance. Random forests are robust, accurate, and require little tuning.

**Strengths**: high accuracy, handles high-dimensional data, provides feature importance, robust to outliers.
**Weaknesses**: less interpretable than single trees, can overfit noisy data, memory-intensive for large forests.

**Key hyperparameters**: number of trees, max depth, min samples per leaf, max features per split.

### 2.3 Gradient boosting

**Gradient boosting** (Friedman 2001) builds trees sequentially, each tree fitting the residuals (negative gradient) of the previous ensemble. The final prediction is a weighted sum of trees.

**Key variants**:
- **AdaBoost**: weights observations by classification error; focuses on hard examples.
- **Gradient boosting machines (GBM)**: fits residuals with squared loss; general loss functions.
- **XGBoost**: optimized GBM with regularization, handling missing values, and efficient implementation.
- **LightGBM**: faster GBM with histogram-based splitting and leaf-wise growth.
- **CatBoost**: GBM with native handling of categorical features.

**Strengths**: state-of-the-art accuracy on tabular data, handles nonlinear relationships, provides feature importance.
**Weaknesses**: prone to overfitting with too many trees, sensitive to hyperparameters, less interpretable.

**Key hyperparameters**: learning rate, number of trees, max depth, subsample, colsample.

## 3. Kernel Methods

### 3.1 The kernel trick

Kernel methods map data to a high-dimensional feature space where linear methods work, without explicitly computing the mapping. A **kernel function** $K(x, x')$ computes the inner product in the feature space: $K(x, x') = \langle \phi(x), \phi(x') \rangle$.

Common kernels:
- **Linear**: $K(x, x') = x'x'$.
- **Polynomial**: $K(x, x') = (1 + x'x')^d$.
- **RBF/Gaussian**: $K(x, x') = \exp(-\gamma \|x - x'\|^2)$.
- **Laplacian**: $K(x, x') = \exp(-\gamma \|x - x'\|_1)$.

### 3.2 Kernel regression

**Kernel regression** (Nadaraya–Watson) estimates $E[Y \mid X = x]$ as a weighted average of nearby observations, with weights given by the kernel. It is a nonparametric smoother.

### 3.3 Support vector machines (SVM)

**SVM** finds the hyperplane that maximizes the margin between classes. For non-separable data, it uses **soft margins** (slack variables) and **kernel functions** for nonlinear boundaries.

**The SVM optimization problem**:

$$\min_{w, b, \xi} \frac{1}{2}\|w\|^2 + C \sum_i \xi_i$$

subject to $y_i(w'x_i + b) \ge 1 - \xi_i$ and $\xi_i \ge 0$. The parameter $C$ controls the tradeoff between margin maximization and classification error.

**Kernel SVM** replaces $x'x'$ with $K(x, x')$, allowing nonlinear decision boundaries.

**Strengths**: effective in high dimensions, robust to overfitting (margin maximization), kernel flexibility.
**Weaknesses**: doesn't scale to large datasets ($O(n^2)$ or $O(n^3)$), requires feature scaling, probabilistic outputs require calibration.

### 3.4 Gaussian process regression

**Gaussian process regression (GPR)** is a Bayesian kernel method that provides a full predictive distribution, not just a point estimate. It is the supervised learning analog of kriging (see the spatial statistics chapters). GPR is powerful but computationally expensive ($O(n^3)$).

## 4. Instance-Based Methods

### 4.1 k-nearest neighbors (k-NN)

**k-NN** predicts the class of a new point by majority vote of its $k$ nearest neighbors in feature space. It is the simplest nonparametric method — no training, just store the data.

**Strengths**: simple, no training, handles nonlinear boundaries.
**Weaknesses**: suffers from curse of dimensionality, sensitive to feature scaling, requires storing all data, slow prediction for large datasets.

**Key hyperparameters**: $k$, distance metric, weighting scheme.

## 5. Probabilistic Methods

### 5.1 Naive Bayes

**Naive Bayes** assumes features are conditionally independent given the class:

$$P(Y = k \mid X) \propto P(Y = k) \prod_j P(X_j \mid Y = k).$$

Despite the strong independence assumption, naive Bayes often works well in practice (text classification, spam filtering). Variants: Gaussian NB (continuous features), multinomial NB (count features), Bernoulli NB (binary features).

### 5.2 Linear discriminant analysis (LDA)

**LDA** models the class-conditional distributions as Gaussians with shared covariance and applies Bayes' rule. It finds the linear discriminant that best separates classes. **Quadratic discriminant analysis (QDA)** allows different covariances per class, giving quadratic boundaries.

## 6. Ensemble Methods

### 6.1 Bagging

**Bagging** (bootstrap aggregating) trains multiple models on bootstrap samples and averages their predictions. It reduces variance without increasing bias. Random forests are a specialized form of bagging for trees.

### 6.2 Boosting

**Boosting** trains models sequentially, each focusing on the errors of the previous. AdaBoost and gradient boosting are the main variants. Boosting reduces bias and can achieve high accuracy but is prone to overfitting with too many iterations.

### 6.3 Stacking

**Stacking** (stacked generalization) trains a meta-model on the predictions of base models. It combines the strengths of different algorithms but requires careful cross-validation to avoid overfitting.

## 7. Worked Example: Comparing Algorithms on a Tabular Dataset

Consider predicting house prices from 20 features (size, location, age, amenities) on $n = 10,000$ observations. We compare five algorithms using 10-fold CV:

| Algorithm | CV RMSE | Training time | Interpretability |
|-----------|---------|---------------|------------------|
| Linear regression | $45,000 | 0.1s | High |
| Random forest | $32,000$ | 30s | Medium |
| Gradient boosting (XGBoost) | $28,000$ | 60s | Medium |
| SVM (RBF) | $30,000$ | 300s | Low |
| Neural network (MLP) | $29,000$ | 120s | Low |

The linear model underfits (RMSE 45k) because price relationships are nonlinear. The tree-based methods perform best — gradient boosting wins on accuracy, random forest is close and faster to tune. SVM is competitive but slow. The neural network doesn't beat gradient boosting on this tabular dataset — a common finding: for structured/tabular data, gradient boosting often outperforms deep learning.

This example illustrates the practical workflow: start with a simple baseline (linear), then try nonlinear methods (trees, kernels), tune hyperparameters with CV, and select based on CV error + computational cost + interpretability needs.

### 7.1 The role of feature engineering

For many algorithms, especially linear models and SVMs, **feature engineering** — creating informative predictors from raw data — matters more than algorithm choice. Examples: log-transforming skewed variables, creating interaction terms, binning continuous variables, encoding categorical variables. Tree-based methods perform automatic feature selection but still benefit from informative features. Neural networks can learn features automatically but require more data.

## 8. Hyperparameter Tuning

Every supervised algorithm has hyperparameters that control model complexity and must be tuned:

- **Grid search**: evaluate all combinations of hyperparameter values on a grid; exhaustive but expensive.
- **Random search**: sample hyperparameters randomly; often as effective as grid search with fewer evaluations (Bergstra & Bengio 2012).
- **Bayesian optimization**: use a surrogate model (e.g., Gaussian process) to guide the search; efficient for expensive evaluations.
- **Successive halving / Hyperband**: allocate resources (epochs, CV folds) adaptively, discarding poor configurations early.

Hyperparameters are tuned on a validation set or via nested CV to avoid overfitting the tuning process itself. The tuning budget is a practical constraint — for expensive models (deep learning, SVM), Bayesian optimization or random search is preferred.

## 9. Interpretability and Explainability

For high-stakes applications (medicine, finance, criminal justice), model interpretability is essential. Methods include:

- **Intrinsic interpretability**: linear models, decision trees, GAMs — the model structure itself is interpretable.
- **Post-hoc explanation**: SHAP (Shapley additive explanations), LIME (local interpretable model-agnostic explanations), permutation importance — explain individual predictions of black-box models.
- **Global explanation**: partial dependence plots, accumulated local effects (ALE), feature importance — describe overall model behavior.

Interpretability is not the same as causality — a feature can be important for prediction without being causal. For causal inference, see the causal inference part of the corpus.

## 10. When Not to Use Machine Learning

ML is not always the right tool:

- **Small samples**: with $n < 100$, simple models (linear, logistic) often outperform complex ones; ML methods need data to learn.
- **Need for interpretability**: if the model must be explained to regulators or clinicians, linear/logistic models may be required.
- **Causal inference**: ML predicts associations, not causation; causal inference requires different methods (see Part IX).
- **Extrapolation**: ML models interpolate; they perform poorly when predicting outside the training data range.
- **Rare events**: with very few positive cases, ML can overfit; careful validation is essential.

## 11. Evaluation Metrics

The choice of evaluation metric determines what the learner optimizes and how performance is judged:

**Classification**:
- **Accuracy**: fraction correct; misleading for imbalanced classes.
- **Precision/recall/F1**: precision = TP/(TP+FP), recall = TP/(TP+FN), F1 = harmonic mean. Essential for imbalanced data.
- **AUC-ROC**: area under the ROC curve; measures ranking quality across thresholds.
- **AUC-PR**: area under the precision-recall curve; more informative than ROC for rare events.
- **Log loss / Brier score**: proper scoring rules for probabilistic predictions.

**Regression**:
- **RMSE/MAE**: root mean squared error / mean absolute error; RMSE penalizes large errors more.
- **R²**: proportion of variance explained; can be negative for poor models.
- **MAPE**: mean absolute percentage error; problematic when true values are near zero.

**Choosing the metric** should reflect the cost of errors: for fraud detection, recall matters more than precision (missed fraud is costly); for spam filtering, precision matters more (false positives annoy users). The metric is part of the problem specification, not an afterthought.

## 12. Deep Learning Fundamentals

Deep learning is a family of supervised (and unsupervised) methods based on neural networks with many layers. The key ideas:

- **Neural networks**: compositions of linear transformations and nonlinear activations (ReLU, sigmoid, tanh). A deep network can represent complex functions; the universal approximation theorem guarantees that sufficiently wide networks can approximate any continuous function.
- **Training**: minimize a loss function via stochastic gradient descent (SGD) or variants (Adam, RMSProp). Backpropagation computes gradients efficiently via the chain rule.
- **Architecture matters**: convolutional networks (CNNs) for images, recurrent networks (RNNs/LSTMs) for sequences, transformers for language — each encodes domain-specific structure.
- **Regularization**: dropout, weight decay, data augmentation, early stopping — essential for preventing overfitting in high-capacity models.
- **Data hunger**: deep learning requires large datasets; for small data, classical methods often outperform.

Deep learning has achieved state-of-the-art results on images, speech, and text, but for tabular data, gradient boosting remains competitive or superior. The choice between deep learning and classical methods depends on data type, size, and available resources.

## 13. Imbalanced Classification

When one class is rare (fraud detection, disease diagnosis, defect detection), standard accuracy is misleading — a classifier that predicts the majority class for everyone achieves high accuracy but is useless. Strategies include:

- **Resampling**: oversample the minority class (SMOTE, ADASYN) or undersample the majority class.
- **Class weights**: weight the loss function to penalize minority-class errors more.
- **Threshold tuning**: adjust the classification threshold to optimize precision/recall tradeoff.
- **Evaluation**: use precision-recall curves, F1, or AUC-PR instead of accuracy or ROC-AUC.
- **Algorithm choice**: gradient boosting and random forests handle imbalance better than logistic regression when interactions are complex.

Imbalanced classification is a common real-world problem; the key is to define the cost of errors explicitly and optimize for the metric that matters.

## 14. Choosing a Supervised Learner

| Algorithm | Best for | Strengths | Weaknesses |
|-----------|----------|-----------|------------|
| Linear regression | Regression, interpretable | Fast, interpretable, optimal for linear | Assumes linearity |
| Logistic regression | Binary classification | Interpretable, probabilistic | Linear decision boundary |
| Decision tree | Interpretable, mixed data | Handles nonlinearity, interactions | High variance |
| Random forest | Tabular data, high accuracy | Robust, handles high-D | Less interpretable |
| Gradient boosting | Tabular data, max accuracy | State-of-the-art | Overfitting, tuning |
| SVM | High-D, small data | Margin maximization | Scaling, no probabilities |
| k-NN | Simple, nonparametric | No training | Curse of dimensionality |
| Naive Bayes | Text, high-D | Fast, works with small data | Independence assumption |
| Neural network | Complex patterns, images | Universal approximator | Needs lots of data, tuning |

### 14.1 A practical workflow

A typical supervised learning workflow: (1) explore the data — distributions, missingness, correlations; (2) preprocess — handle missing values, encode categoricals, scale features if needed; (3) split into train/validation/test; (4) establish a baseline (logistic regression or random forest); (5) try more complex models (gradient boosting, SVM, neural network); (6) tune hyperparameters via CV; (7) evaluate on the test set; (8) interpret the model (coefficients, feature importance, SHAP); (9) deploy and monitor. The baseline is essential — it tells you whether complex methods are worth the cost.

### 14.2 When simple models win

It is worth emphasizing that simpler models often outperform complex ones: (i) small samples — complex models overfit; (ii) linear relationships — linear models are optimal and interpretable; (iii) high noise — complex models fit noise; (iv) interpretability requirements — linear/logistic models are required for regulatory or clinical use; (v) extrapolation — simple models extrapolate more predictably. The best model is the simplest one that achieves adequate performance — Occam's razor in statistical form.

## 15. Probabilistic Classification and Calibration

Many applications require not just class labels but **probabilities** — the likelihood that an observation belongs to each class. Probabilistic classifiers include logistic regression, naive Bayes, GDA/QDA, GMM-based classifiers, and neural networks with softmax output. **Calibration** measures whether predicted probabilities match observed frequencies: a well-calibrated model predicting 0.7 should be correct ~70% of the time. Common calibration diagnostics: reliability diagrams, Brier score, log loss. **Calibration methods**: Platt scaling (logistic regression on predicted probabilities), isotonic regression (nonparametric), temperature scaling (for neural networks). Many ML classifiers (SVM, random forests) produce uncalibrated scores; calibration is essential when probabilities are used for decision-making.

## 16. Conclusion / Synthesis

Supervised learning algorithms are all instances of ERM/SRM: they choose a function from a class that minimizes loss on the data. Linear methods provide interpretable baselines; tree methods capture nonlinear structure; kernel methods map to high-dimensional spaces; instance-based methods avoid training; probabilistic methods provide calibrated outputs; and ensembles combine multiple models to reduce variance or bias. The choice of algorithm depends on the data (size, dimensionality, linearity), the task (classification vs. regression), the need for interpretability, and computational constraints. Modern practice favors gradient boosting for tabular data and neural networks for unstructured data, but the classical methods remain essential for understanding and for problems where they suffice.

## Cross-References

- Chapter 57 (Statistical Learning Foundations — ERM, Bias–Variance, and Cross-Validation; STAT-15-057)
- Chapter 59 (Unsupervised Learning, Clustering, and Dimensionality Reduction; STAT-15-059)
- Chapter 60 (Machine Learning Theory — PAC, VC, Rademacher, and Conformal Prediction; STAT-15-060)
- Part VIII regression chapters (linear regression, GLM, GAM)
- Part XV remaining chapters (deep learning, online learning, distribution shift)

## References / Further Reading

- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer.
- Bishop, C. M. (2006). *Pattern Recognition and Machine Learning*. Springer.
- Breiman, L. (2001). Random forests. *Machine Learning*, 45, 5–32.
- Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. *Annals of Statistics*, 29, 1189–1232.
- Cortes, C., & Vapnik, V. (1995). Support-vector networks. *Machine Learning*, 20, 273–297.
- Cover, T., & Hart, P. (1967). Nearest neighbor pattern classification. *IEEE Transactions on Information Theory*, 13, 21–27.
- Drucker, H., Burges, C. J. C., Kaufman, L., Smola, A., & Vapnik, V. (1996). Support vector regression machines. *NeurIPS*.
- Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *KDD*.
