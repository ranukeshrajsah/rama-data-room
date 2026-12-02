---
domain_id: STAT-15-060
title: Machine Learning Theory — PAC, VC Dimension, Rademacher Complexity, and Conformal Prediction
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p13-15
keywords: [PAC learning, VC dimension, Rademacher complexity, uniform convergence, sample complexity, conformal prediction, distribution-free, coverage guarantee]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/15_STATISTICAL_LEARNING/CH060_ML_THEORY.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Machine Learning Theory — PAC, VC Dimension, Rademacher Complexity, and Conformal Prediction

## Abstract

This chapter covers the theoretical foundations of machine learning: the **PAC (probably approximately correct)** framework, which formalizes when learning is possible; the **VC dimension**, which measures the capacity of a function class; **Rademacher complexity** and **uniform convergence**, which provide finite-sample generalization bounds; **sample complexity** bounds that quantify how much data is needed; and **conformal prediction**, which provides distribution-free prediction intervals with finite-sample coverage guarantees. We derive the key theorems, give worked examples, and discuss the gap between theory and practice. The chapter connects statistical learning theory to classical statistics through the bias–variance tradeoff and to modern ML through the focus on generalization guarantees.

## Keywords

PAC learning · VC dimension · Rademacher complexity · uniform convergence · sample complexity · conformal prediction · distribution-free · generalization bound · covering number

## 1. The PAC Framework

### 1.1 The PAC model

**Probably Approximately Correct (PAC)** learning (Valiant 1984) formalizes the learning problem: given a training sample of size $n$, find a hypothesis $h \in \mathcal{H}$ such that with probability at least $1 - \delta$ ("probably"), the true error $R(h)$ is at most $\epsilon$ ("approximately correct") above the best achievable error.

Formally, a concept class $\mathcal{C}$ is **PAC-learnable** if there exists an algorithm that, for any $\epsilon, \delta > 0$, uses $n = n(\epsilon, \delta)$ samples and outputs $h$ such that

$$P\left(R(h) \le \min_{c \in \mathcal{C}} R(c) + \epsilon\right) \ge 1 - \delta.$$

### 1.2 The realizable case

In the **realizable case**, there exists $c^* \in \mathcal{C}$ with zero error ($R(c^*) = 0$). PAC learning then requires finding $h$ with $R(h) \le \epsilon$. The sample complexity depends on the complexity of $\mathcal{C}$.

### 1.3 The agnostic case

In the **agnostic case**, no hypothesis in $\mathcal{C}$ achieves zero error. PAC learning requires finding $h$ with $R(h) \le \min_{c \in \mathcal{C}} R(c) + \epsilon$. This is the realistic setting — the model class is misspecified.

### 1.4 PAC vs. ERM

ERM is the algorithm; PAC is the framework. The question "is ERM PAC-learnable?" is answered by bounding the uniform convergence of empirical risk to true risk over the function class. If the class has finite complexity (e.g., finite VC dimension), ERM is PAC-learnable.

## 2. VC Dimension

### 2.1 Definition

The **VC dimension** of a function class $\mathcal{F}$ is the largest number of points that can be *shattered* by $\mathcal{F}$ — i.e., for any labeling of those points, there exists $f \in \mathcal{F}$ that realizes that labeling.

Formally, $\text{VC}(\mathcal{F}) = \max\{d : \exists x_1, \ldots, x_d \text{ such that } \mathcal{F} \text{ shatters } \{x_1, \ldots, x_d\}\}$.

### 2.2 Examples

- **Linear classifiers in $\mathbb{R}^d$**: VC dimension is $d + 1$.
- **Threshold functions on $\mathbb{R}$**: VC dimension is 2.
- **Axis-aligned rectangles in $\mathbb{R}^d$**: VC dimension is $2d$.
- **Polynomial classifiers of degree $k$ in $\mathbb{R}^d$**: VC dimension is $\binom{d+k}{k}$.
- **Decision trees of depth $k$**: VC dimension grows exponentially in $k$.
- **Neural networks**: VC dimension bounds are complex and depend on architecture.

### 2.3 VC dimension and generalization

The **VC theorem** (Vapnik–Chervonenkis 1971) states that for a function class $\mathcal{F}$ with VC dimension $d$, the uniform convergence bound is

$$P\left(\sup_{f \in \mathcal{F}} |R(f) - \hat R(f)| > \epsilon\right) \le 4 \mathcal{S}_{\mathcal{F}}(2n) \exp\left(-\frac{n\epsilon^2}{8}\right),$$

where $\mathcal{S}_{\mathcal{F}}(n)$ is the **growth function** — the maximum number of distinct labelings of $n$ points by $\mathcal{F}$. For VC dimension $d$, $\mathcal{S}_{\mathcal{F}}(n) \le (en/d)^d$.

This gives the **sample complexity** bound: to achieve error $\epsilon$ with probability $1 - \delta$, we need

$$n \ge \frac{8}{\epsilon^2}\left(d \log\frac{2en}{d} + \log\frac{4}{\delta}\right).$$

### 2.4 VC dimension in practice

VC dimension is a worst-case measure — it bounds the complexity of the function class, not the specific function learned. In practice, the effective complexity is often much lower than the VC dimension suggests, especially with regularization and early stopping. This is why deep neural networks with enormous VC dimensions can still generalize well.

## 3. Rademacher Complexity

### 3.1 Definition

**Rademacher complexity** is a data-dependent measure of function class complexity. For a function class $\mathcal{F}$ and sample $S = \{x_1, \ldots, x_n\}$, the empirical Rademacher complexity is

$$\hat{\mathfrak{R}}_S(\mathcal{F}) = E_\sigma \left[\sup_{f \in \mathcal{F}} \frac{1}{n} \sum_{i=1}^n \sigma_i f(x_i)\right],$$

where $\sigma_i$ are i.i.d. Rademacher random variables ($P(\sigma_i = 1) = P(\sigma_i = -1) = 1/2$). The Rademacher complexity measures the ability of $\mathcal{F}$ to fit random noise.

### 3.2 Generalization bounds

Rademacher complexity gives tighter, data-dependent generalization bounds than VC dimension. For bounded loss functions, with probability at least $1 - \delta$:

$$R(f) \le \hat R(f) + 2\mathfrak{R}_n(\mathcal{F}) + \sqrt{\frac{\log(1/\delta)}{2n}},$$

where $\mathfrak{R}_n(\mathcal{F})$ is the expected Rademacher complexity. This bound is tighter than VC bounds because it depends on the actual data, not just the worst-case class complexity.

### 3.3 Rademacher complexity of common classes

- **Linear functions with bounded norm**: $\mathfrak{R}_n \le B \sqrt{d/n}$ where $B$ is the norm bound and $d$ the dimension.
- **Kernel methods**: $\mathfrak{R}_n \le \sqrt{\text{tr}(K)/n}$ where $K$ is the kernel matrix.
- **Neural networks**: bounds depend on norm constraints on weights and activations.

## 4. Uniform Convergence and Sample Complexity

### 4.1 Uniform convergence

**Uniform convergence** is the property that empirical risk converges to true risk uniformly over the function class:

$$\sup_{f \in \mathcal{F}} |R(f) - \hat R(f)| \xrightarrow{p} 0 \text{ as } n \to \infty.$$

Uniform convergence is the key to ERM consistency: if it holds, ERM is consistent. It holds for function classes with finite VC dimension, finite Rademacher complexity, or other complexity measures.

### 4.2 Sample complexity

The **sample complexity** of a learning problem is the number of samples needed to achieve a given risk with a given confidence. For PAC learning with VC dimension $d$, the sample complexity is $O((d + \log(1/\delta))/\epsilon^2)$. For agnostic learning, it is $O((d \log(1/\epsilon) + \log(1/\delta))/\epsilon^2)$.

### 4.3 The curse of dimensionality

Sample complexity typically grows with the dimension $d$ of the input space or the complexity of the function class. This is the **curse of dimensionality** — in high dimensions, we need exponentially more data to achieve the same accuracy. This is why dimensionality reduction and regularization are essential in high-dimensional settings.

## 5. Conformal Prediction

### 5.1 The problem with standard prediction intervals

Standard prediction intervals (e.g., from linear regression) assume a specific distribution (Gaussian) and estimate parameters from data. They can undercover when assumptions are violated. **Conformal prediction** provides **distribution-free** prediction intervals with **finite-sample coverage guarantees**.

### 5.2 The conformal framework

Given a training set $S = \{(X_i, Y_i)\}_{i=1}^n$ and a new point $X_{n+1}$, conformal prediction constructs a prediction set $C(X_{n+1})$ such that

$$P(Y_{n+1} \in C(X_{n+1})) \ge 1 - \alpha,$$

where $\alpha$ is the desired miscoverage rate. The guarantee is **marginal** (over the joint distribution of training and test data) and **distribution-free** (no assumptions on $P$ beyond exchangeability).

### 5.3 Split conformal prediction

The simplest version is **split conformal**: split the data into a training set and a calibration set. Train a model on the training set, compute nonconformity scores on the calibration set, and use them to construct prediction sets for new data.

**Nonconformity score**: $s_i = |Y_i - \hat f(X_i)|$ for regression, or $s_i = 1 - \hat p(Y_i \mid X_i)$ for classification.

The prediction set for $X_{n+1}$ is

$$C(X_{n+1}) = \{y : s(X_{n+1}, y) \le \hat q_{1-\alpha}\},$$

where $\hat q_{1-\alpha}$ is the $(1-\alpha)$-quantile of the calibration nonconformity scores (adjusted for finite sample size).

### 5.4 Coverage guarantee

Split conformal prediction guarantees

$$P(Y_{n+1} \in C(X_{n+1})) \ge 1 - \alpha,$$

with equality in the continuous case. The guarantee is **marginal** — it holds on average over the joint distribution, not conditionally on $X_{n+1}$. **Conditional coverage** (coverage for each $X$) is much harder and requires stronger assumptions.

### 5.5 Full conformal vs. split conformal

**Full conformal** uses all data for both training and calibration (retraining for each candidate $y$), giving tighter sets but at $O(n)$ computational cost per prediction. **Split conformal** is faster but less efficient. **Jackknife+** and other variants balance efficiency and computation.

### 5.6 Worked example: regression prediction interval

Suppose we train a linear regression on $n_{train} = 80$ points and calibrate on $n_{cal} = 20$ points. The nonconformity scores on the calibration set are the absolute residuals $|Y_i - \hat f(X_i)|$. For 90% coverage ($\alpha = 0.1$), we need the 18th smallest score (since $\lceil (n_{cal}+1)(1-\alpha) \rceil = \lceil 21 \times 0.9 \rceil = 19$). If the 19th smallest absolute residual is 2.5, the prediction interval for a new point is $\hat f(X_{new}) \pm 2.5$.

### 5.6 Worked example: conformal prediction for classification

Suppose we train a classifier that outputs class probabilities $\hat p(y \mid x)$. For a new point $x_{new}$, we want a prediction set $C(x_{new}) \subseteq \{1, \ldots, K\}$ with 90% coverage.

**Nonconformity score**: $s_i = 1 - \hat p(y_i \mid x_i)$ — low when the model assigns high probability to the true class. On the calibration set of size $n_{cal}$, compute scores $s_1, \ldots, s_{n_{cal}}$ and find the $\lceil (n_{cal}+1)(1-\alpha) \rceil$-th smallest score $\hat q$.

For a new point, the prediction set is

$$C(x_{new}) = \{y : 1 - \hat p(y \mid x_{new}) \le \hat q\} = \{y : \hat p(y \mid x_{new}) \ge 1 - \hat q\}.$$

If the model is confident (probabilities concentrated on one class), $C(x_{new})$ is a singleton. If uncertain, $C(x_{new})$ includes multiple classes. The coverage guarantee is marginal: $P(Y_{new} \in C(X_{new})) \ge 0.9$ over the joint distribution of training and test data.

**Efficiency**: the size of $C(x_{new})$ depends on the model's confidence — better models produce smaller sets. Conformal prediction does not improve the model; it quantifies its uncertainty honestly.

## 6. Other Theoretical Results

### 6.1 PAC-Bayes bounds

**PAC-Bayes** theory provides bounds on the expected risk of a *distribution* over hypotheses, rather than a single hypothesis. For any prior $P$ over hypotheses and posterior $Q$,

$$E_{h \sim Q}[R(h)] \le E_{h \sim Q}[\hat R(h)] + \sqrt{\frac{\text{KL}(Q \| P) + \log(2\sqrt{n}/\delta)}{2n}},$$

with probability $1 - \delta$. PAC-Bayes bounds are often tighter than VC bounds because they depend on the actual posterior, not just the worst-case class complexity. They connect to Bayesian methods: a good prior (low KL to posterior) improves the bound.

### 6.2 Stability

**Algorithmic stability** measures how much the output of a learning algorithm changes when one training point is removed. Stable algorithms (e.g., regularized regression, k-NN with large $k$) generalize better. Stability bounds are an alternative to uniform convergence.

### 6.3 No-free-lunch theorem

The **no-free-lunch theorem** (Wolpert 1996) states that averaged over all possible data distributions, no learning algorithm is better than any other. This means there is no universally best model — the best model depends on the data distribution. In practice, this means we must use domain knowledge and cross-validation to choose models.

### 6.4 Minimax bounds

**Minimax theory** asks: what is the best possible worst-case risk over a class of distributions? Minimax bounds provide fundamental limits on what can be learned. For example, the minimax rate for nonparametric regression is $n^{-2/(2+d)}$ for $d$-dimensional covariates.

## 7. The Gap Between Theory and Practice

### 7.1 Theory is pessimistic

VC bounds are often very loose — they suggest we need far more data than we actually do. This is because they are worst-case bounds over all possible data distributions. In practice, real data have structure that makes learning easier.

### 7.2 Deep learning defies theory

Deep neural networks have enormous VC dimensions (often exceeding the number of parameters), yet they generalize well in practice. This is explained by implicit regularization (SGD tends to find simple solutions), the structure of real data (images, text have low intrinsic dimension), and the fact that the effective complexity is much lower than the worst-case bound.

### 7.3 Conformal prediction bridges theory and practice

Conformal prediction is one of the few methods that provides rigorous, finite-sample guarantees without strong assumptions. It is increasingly used in practice for uncertainty quantification in high-stakes applications (medicine, finance, autonomous systems).

### 7.4 A worked example: PAC bound for a finite class

Consider a finite hypothesis class $\mathcal{H}$ with $|\mathcal{H}| = M$. For any $\epsilon, \delta > 0$, the union bound gives

$$P\left(\exists h \in \mathcal{H}: |R(h) - \hat R(h)| > \epsilon\right) \le M \cdot 2e^{-2n\epsilon^2},$$

using Hoeffding's inequality for each $h$. Setting this equal to $\delta$ and solving for $n$:

$$n \ge \frac{\log(2M/\delta)}{2\epsilon^2}.$$

For $M = 1000$ hypotheses, $\epsilon = 0.05$, $\delta = 0.05$: $n \ge \log(40000)/(2 \times 0.0025) = 10.6/0.005 = 2120$ samples. This is the sample complexity for ERM over a finite class — it grows logarithmically in $M$, which is why VC theory (which replaces $M$ with the growth function) is powerful for infinite classes.

### 7.5 From finite to infinite classes

For infinite classes, the union bound fails because there are infinitely many hypotheses. The VC theorem replaces $M$ with the growth function $\mathcal{S}_{\mathcal{F}}(n)$, which grows polynomially in $n$ for finite VC dimension. The key insight is that even infinite classes can have finite "effective size" — the number of distinct labelings they can produce on $n$ points is finite and bounded by $(en/d)^d$.

### 7.6 Online learning and regret bounds

**Online learning** is a sequential framework where the learner predicts, observes the loss, and updates — one sample at a time. Performance is measured by **regret**: the difference between the learner's cumulative loss and the best fixed comparator's cumulative loss. Algorithms like **Follow the Leader**, **Hedge** (multiplicative weights), and **Online Gradient Descent** achieve sublinear regret $O(\sqrt{T})$ or $O(\log T)$ under convexity or exp-concavity. Regret bounds connect online learning to batch learning: average regret $\to 0$ implies consistency. Online learning is the foundation of bandits, reinforcement learning, and streaming data analysis.

### 7.7 Minimax lower bounds and the fundamental limits of learning

**Minimax theory** asks: what is the best possible worst-case risk over a class of distributions? For nonparametric regression with $d$-dimensional covariates and smoothness $s$, the minimax rate is $n^{-2s/(2s+d)}$ — the curse of dimensionality in precise form. For classification with VC dimension $d$, the minimax rate is $\sqrt{d/n}$. These bounds are fundamental: no algorithm can do better in the worst case, and algorithms achieving them are optimal. The gap between minimax rates and practical performance reflects the fact that real data are not worst-case — they have structure that makes learning easier than the bounds suggest.

## 8. Limitations and Open Problems in Learning Theory

Despite its elegance, statistical learning theory has known limitations:

- **Worst-case bounds are loose**: VC and Rademacher bounds are worst-case over all distributions; real data are far easier, so the bounds overestimate required sample sizes by orders of magnitude.
- **Distribution-free is unrealistic**: conformal prediction's guarantee is marginal and distribution-free, but conditional coverage (for each $x$) requires stronger assumptions. In practice, marginal coverage can mask poor conditional coverage — a model can have 90% overall coverage but 50% coverage for a subgroup.
- **No theory of deep learning**: despite enormous progress, there is no complete theory explaining why deep networks generalize. Implicit regularization, the lottery ticket hypothesis, and neural tangent kernel theory are partial explanations.
- **Computational hardness**: PAC learning is about sample complexity, not computational complexity. Some PAC-learnable problems are computationally intractable (e.g., learning parity with noise is statistically easy but computationally hard under cryptographic assumptions).
- **Distribution shift**: all theory assumes training and test data are i.i.d. Real deployments face covariate shift, concept drift, and adversarial perturbations — active research areas.

### 8.1 The role of assumptions

All learning theory rests on assumptions: i.i.d. data, a function class of bounded complexity, a loss function with certain properties. When these assumptions fail — distribution shift, adversarial data, heavy-tailed losses — the guarantees break down. Understanding which assumptions matter and how sensitive the bounds are to their violation is an active research area. Conformal prediction is notable for requiring only exchangeability, making it the most assumption-light guarantee available.

## 9. Conclusion / Synthesis

Statistical learning theory provides the mathematical foundation for understanding when and how learning is possible. The PAC framework formalizes the learning problem; VC dimension measures function class capacity; Rademacher complexity provides tighter, data-dependent bounds; uniform convergence and sample complexity quantify how much data is needed; and conformal prediction provides distribution-free prediction intervals with finite-sample coverage guarantees. The theory is often pessimistic (worst-case bounds) but provides the conceptual framework for understanding generalization, overfitting, and the bias–variance tradeoff. The chapter's central lesson is that learning is possible when the function class has controlled complexity — and that the art is in choosing a class that is complex enough to fit the data but simple enough to generalize.

## Cross-References

- Chapter 57 (Statistical Learning Foundations — ERM, Bias–Variance, and Cross-Validation; STAT-15-057)
- Chapter 58 (Supervised Learning Algorithms and Ensembles; STAT-15-058)
- Chapter 59 (Unsupervised Learning, Clustering, and Dimensionality Reduction; STAT-15-059)
- Part XV remaining chapters (online learning, distribution shift, deep learning theory)
- Part XX high-dimensional chapters (HD asymptotics, RMT, compressed sensing)
- Part XX frontier chapters (foundation-model evaluation, generative-model uncertainty)

## References / Further Reading

- Vapnik, V. N. (1998). *Statistical Learning Theory*. Wiley.
- Vapnik, V. N. (2000). *The Nature of Statistical Learning Theory* (2nd ed.). Springer.
- Valiant, L. G. (1984). A theory of the learnable. *Communications of the ACM*, 27, 1134–1142.
- Vapnik, V. N., & Chervonenkis, A. Y. (1971). On the uniform convergence of relative frequencies of events to their probabilities. *Theory of Probability and its Applications*, 16, 264–280.
- Bartlett, P. L., & Mendelson, S. (2002). Rademacher and Gaussian complexities: Risk bounds and structural results. *JMLR*, 3, 463–482.
- Vovk, V., Gammerman, A., & Shafer, G. (2005). *Algorithmic Learning in a Random World*. Springer.
- Angelopoulos, A. N., & Bates, S. (2021). A gentle introduction to conformal prediction and distribution-free uncertainty quantification. *arXiv*.
- Wolpert, D. H. (1996). The lack of a priori distinctions between learning algorithms. *Neural Computation*, 8, 1341–1390.
- Bousquet, O., Boucheron, S., & Lugosi, G. (2004). Theory of classification: A survey of some recent advances. *ESAIM: Probability and Statistics*, 9, 323–375.
