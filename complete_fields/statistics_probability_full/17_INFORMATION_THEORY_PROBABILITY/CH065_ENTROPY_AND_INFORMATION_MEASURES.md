---
domain_id: STAT-17-065
title: Entropy and Information Measures — Shannon Entropy, Conditional Entropy, Mutual Information, Rényi Entropy, and Fisher Information
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p16-18-v2
keywords: [Shannon entropy, conditional entropy, mutual information, KL divergence, cross-entropy, Rényi entropy, Tsallis entropy, differential entropy, Fisher information, entropy estimation]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/17_INFORMATION_THEORY_PROBABILITY/CH065_ENTROPY_AND_INFORMATION_MEASURES.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Entropy and Information Measures — Shannon Entropy, Conditional Entropy, Mutual Information, Rényi Entropy, and Fisher Information

## Abstract

Information theory provides a universal currency — measured in bits or nats — for uncertainty, dependence, and information content. Starting from the self-information of an event, this chapter develops Shannon entropy $H(X) = -E[\log p(X)]$, conditional and joint entropy, the chain rule, and mutual information $I(X;Y) = H(X) - H(X\mid Y)$ as a symmetric measure of dependence that vanishes iff independence. It then surveys the broader family of entropy functionals — Rényi and Tsallis entropies, cross-entropy, Jensen–Shannon divergence — differential entropy and its pathologies for continuous variables, and Fisher information $I(\theta) = E[(\partial_\theta \log p)^2]$ with its connections to estimation efficiency and the Cramér–Rao bound. Estimation of entropy from samples — with its bias, variance, and the Miller–Madow and NSB corrections — closes the chapter, since every application of information theory to statistics must first confront the fact that entropy is not directly estimable at parametric rates.

## Keywords
Shannon entropy; conditional entropy; mutual information; KL divergence; Rényi entropy; Tsallis entropy; differential entropy; Fisher information; entropy estimation; entropy power inequality.

## 1. From Self-Information to Shannon Entropy

For an event $A$ with probability $p(A)$, the **self-information** (or surprisal) $h(A) = -\log p(A)$ measures how unexpected the event is: certain events carry zero information, improbable events carry much. Shannon (1948) axiomatized the unique (up to a scale factor) function $H$ satisfying continuity, monotonicity in $p$, and additivity over independent events, arriving at

$$H(X) = -\sum_{x} p(x)\log p(x) = E[-\log p(X)] \quad \text{(nats if } \log = \ln\text{; bits if } \log_2\text{).}$$

Properties: $H(X) \ge 0$ with equality iff $X$ is degenerate; $H(X) \le \log |\mathcal{X}|$ with equality iff $X$ is uniform over a finite support (maximal uncertainty); $H$ is concave in $p$ — mixing distributions never decreases entropy. For a Bernoulli($p$) variable, $H(p) = -p\log p - (1-p)\log(1-p)$, the binary entropy function, symmetric about $p=1/2$ and maximal there.

The **entropy power inequality** (Shannon 1948; strengthened by Stam 1959 and Blachman–Stam): for independent $X, Y$, $e^{2h(X+Y)} \ge e^{2h(X)} + e^{2h(Y)}$ (differential entropy form), underpinning the entropy interpretation of the central limit theorem — sums of independent variables are "more Gaussian," and Gaussian maximizes entropy at fixed variance.

## 2. Joint, Conditional Entropy, and the Chain Rule

For jointly distributed $(X,Y)$ with joint pmf $p(x,y)$:

$$H(X,Y) = -\sum_{x,y} p(x,y)\log p(x,y).$$

The **chain rule** $H(X,Y) = H(X) + H(Y\mid X)$ holds exactly, where the conditional entropy $H(Y\mid X) = \sum_x p(x) H(Y\mid X=x) = -E[\log p(Y\mid X)]$ is the expected remaining uncertainty about $Y$ after observing $X$. Unlike entropy, conditional entropy can be negative for continuous variables (differential entropy), but for discrete variables $H(Y\mid X) \ge 0$ always.

Subadditivity: $H(X,Y) \le H(X) + H(Y)$ with equality iff independent — entropy rewards independence. Conditioning reduces entropy on average: $H(Y\mid X) \le H(Y)$, with equality iff $X \perp Y$ — "information never hurts on average," though it can hurt for particular observations (the *conditioning reduces entropy on average* principle behind Fano-type arguments).

## 3. Mutual Information

Mutual information is the symmetric reduction in uncertainty:

$$I(X;Y) = H(X) - H(X\mid Y) = H(Y) - H(Y\mid X) = H(X) + H(Y) - H(X,Y) = E\left[\log \frac{p(X,Y)}{p(X)p(Y)}\right] = D_{KL}(p_{XY} \| p_X \otimes p_Y).$$

It is nonnegative, symmetric, zero iff $X \perp Y$, and invariant under invertible transformations of either variable. $I(X;Y)$ measures *all* dependence — linear and nonlinear — unlike correlation which captures only linear association. For jointly Gaussian variables, $I = -\frac{1}{2}\log(1-\rho^2)$: even $\rho = 0.5$ yields $I \approx 0.14$ nats.

Higher-order analogues: **interaction information** $I(X;Y;Z) = I(X;Y) - I(X;Y\mid Z)$ can be negative (synergistic or redundant information) — the seed of Partial Information Decomposition [EMERGING]. **Conditional mutual information** $I(X;Y\mid Z)$ extends the chain rule; its data-processing behavior (below) makes it the workhorse of information-theoretic statistics.

## 4. KL Divergence and Related Divergences

The **Kullback–Leibler divergence** (relative entropy)

$$D_{KL}(p\|q) = E_p\left[\log \frac{p(X)}{q(X)}\right] = \int p \log \frac{p}{q}\,dx$$

measures the expected excess surprise when coding samples from $p$ with a code optimal for $q$. Properties: nonnegative (Gibbs' inequality), $= 0$ iff $p = q$ a.e., but **asymmetric** and infinite when $q$ fails to dominate $p$ — hence a divergence, not a metric. It is the Bregman divergence generated by negative entropy.

Variants in common statistical use:

- **Cross-entropy:** $H(p,q) = -E_p[\log q] = H(p) + D_{KL}(p\|q)$ — the loss minimized by maximum likelihood (Chapter 21–22 connection: minimizing cross-entropy over a parametric family *is* MLE).
- **Jensen–Shannon divergence:** $JS(p,q) = \frac{1}{2}D_{KL}(p\|m) + \frac{1}{2}D_{KL}(q\|m)$ with $m = (p+q)/2$ — symmetric, bounded by $\log 2$, always finite; the standard symmetric divergence for clustering and two-sample testing.
- **Rényi divergences:** $D_\alpha(p\|q) = \frac{1}{\alpha-1}\log E_q[(p/q)^\alpha]$ for $\alpha > 0$, $\alpha \neq 1$ — interpolating between KL ($\alpha\to1$), total variation ($\alpha\to\infty$), and Chernoff-type quantities; used in robust estimation and large-deviation analysis.
- **Tsallis divergence:** $\frac{1}{q-1}\left(1 - E_q[(p/q)^q]\right)$ — non-additive generalization tied to nonextensive thermodynamics; rare in mainstream statistics.

## 5. Rényi and Tsallis Entropies

**Rényi entropy** of order $\alpha$:

$$H_\alpha(X) = \frac{1}{1-\alpha}\log \sum_x p(x)^\alpha, \qquad \alpha > 0,\; \alpha \neq 1,$$

with $H_1 = $ Shannon entropy (limit), $H_0 = \log |\mathrm{supp}(X)|$ (Hartley entropy), $H_2 = -\log \sum p^2$ (collision entropy, governing birthday-paradox bounds), $H_\infty = -\log \max_x p(x)$ (min-entropy, governing guessing probabilities). Rényi entropies are non-increasing in $\alpha$ and generate the Rényi divergences above. They appear in randomness extraction, privacy (min-entropy in differential privacy — Chapter 30 frontier), and strong converse results in information theory.

**Tsallis entropy** $S_q = \frac{1}{q-1}\left(1 - \sum p^q\right)$ is non-additive for independent variables: $S_q(X,Y) = S_q(X) + S_q(Y) + (1-q)S_q(X)S_q(Y)$ — useful in nonextensive statistical mechanics but rarely in statistical inference proper [EMERGING as an applied tool].

## 6. Differential Entropy

For a continuous random variable with density $f$ on $\mathbb{R}$, **differential entropy** $h(X) = -E[\log f(X)] = -\int f\log f\,dx$. Key differences from discrete entropy:

- $h$ can be **negative** — densities can exceed 1, concentrating probability. For $N(\mu,\sigma^2)$, $h = \frac12\log(2\pi e\sigma^2)$, which is negative when $\sigma^2 < (2\pi e)^{-1} \approx 0.0585$.
- $h$ is **not invariant under change of variables**: for $Y = g(X)$, $h(Y) = h(X) + E[\log|g'(X)|]$ — it depends on the units of measurement. Only *differences* of differential entropy (or mutual information, which is a difference) are physically meaningful.
- Maximum entropy at fixed variance is Gaussian — the basis of the **maximum entropy principle** in statistical mechanics, tomography, and moment-constrained density estimation: among all densities with given moments, the maxent density is exponential-family with those as sufficient statistics.
- For a uniform on an interval of length $L$, $h = \log L$ — differential entropy measures effective volume, not uncertainty.

## 7. Fisher Information

For a parametric family $\{p_\theta\}$, the **Fisher information**

$$I(\theta) = E_\theta\left[\left(\frac{\partial}{\partial\theta}\log p_\theta(X)\right)^2\right] = -E_\theta\left[\frac{\partial^2}{\partial\theta^2}\log p_\theta(X)\right]$$

(the equality requires regularity conditions) measures the sensitivity of the log-likelihood to the parameter. Key properties: additive over independent observations ($I_n = nI_1$); it lower-bounds estimator variance via the **Cramér–Rao bound** $\mathrm{Var}(\hat\theta) \ge 1/I_n(\theta)$; it is the metric tensor of information geometry (Chapter 66); and it equals the KL divergence's local curvature: $D_{KL}(p_\theta \| p_{\theta+d\theta}) \approx \frac{1}{2}I(\theta)d\theta^2$ — the local second-order expansion connecting estimation theory and information theory [ESTABLISHED].

**Fisher information in quantum and matrix settings** generalizes to the quantum Fisher information and the Fisher information matrix $I_{ij} = E[\partial_i\log p\,\partial_j\log p]$, whose inverse is the asymptotic covariance of the MLE (Chapter 22). The **Fisher–Rao metric** $ds^2 = \sum I_{ij}d\theta^i d\theta^j$ makes the parameter space a Riemannian manifold — the foundation of information geometry.

## 8. Estimating Entropy from Data

Empirical entropy $\hat H = -\sum \hat p_i \log \hat p_i$ (plug-in) is biased: $E[\hat H] < H$ typically, with bias $O(1/n)$ for finite alphabets. Corrections:

- **Miller–Madow:** $\hat H_{MM} = \hat H + \frac{K-1}{2n}$ where $K$ = number of observed symbols — first-order unbiased for discrete distributions.
- **Jackknife and NSB (Nemenman–Shafee–Bialek 2002):** Bayesian estimators with Dirichlet-mixture priors; NSB performs well even when the alphabet is much larger than $n$ — the regime where plug-in fails catastrophically.
- **Differential entropy estimation** is harder: $k$-nearest-neighbor estimators (Kozachenko–Leonenko 1987), spacing estimators (Vasicek), and entropy estimators via log-densities from kernel density or probabilistic models; consistency requires smoothness assumptions, and bias–variance trade-offs mirror density estimation (Chapter 11).
- **Mutual information estimation** compounds the problem: estimators based on $k$NN (Kraskov–Stögbauer–Grassberger 2004) or classifier two-sample approaches (e.g., training a classifier to distinguish joint from product samples) are standard in modern applications but remain active research [EMERGING].

## 9. Applications, Worked Examples, and Comparative Assessment

### 9.1 Entropy in feature selection and independence testing

Mutual information $I(X;Y)$ detects *any* dependence, not just linear correlation — the key advantage over Pearson's $\rho$ for feature selection. For a feature $X$ and target $Y$, $I(X;Y) = 0$ iff independence; nonzero $I$ indicates predictive relevance regardless of functional form. The catch: estimating $I$ from data is harder than estimating correlation — the $k$NN estimator (Kraskov et al.) requires smooth densities and has bias–variance trade-offs comparable to density estimation. For high-dimensional features, $I$ estimation becomes unreliable; dimensionality reduction or model-based MI (via classifiers) is often necessary.

### 9.2 Differential entropy and the Gaussian maximum

Among all distributions with variance $\sigma^2$, the Gaussian maximizes differential entropy: $h = \frac12 \log(2\pi e \sigma^2)$. This is the **maximum entropy principle** — the Gaussian is the "least informative" distribution consistent with a variance constraint. The same principle yields exponential distributions (max entropy with fixed mean on $[0,\infty)$), uniform distributions (max entropy on a bounded interval), and the exponential-family connections in Chapter 066's information geometry. The practical implication: when only moments are known, the maxent distribution is the principled default.

### 9.3 Fisher information and experimental design

Fisher information $I(\theta)$ measures the sensitivity of the likelihood to the parameter; it lower-bounds estimator variance via the Cramér–Rao bound and determines the asymptotic efficiency of the MLE. In experimental design, maximizing Fisher information over the design space yields **D-optimal** designs (maximize $\det I$) — the information-theoretic foundation of optimal design (Part IX). For a linear model $Y = X\beta + \varepsilon$ with $\varepsilon \sim N(0,\sigma^2)$, $I(\beta) = X'X/\sigma^2$, so D-optimality reduces to maximizing the determinant of the information matrix — a geometric criterion on the design space.

### 9.4 Entropy estimation in practice

The plug-in estimator $\hat H = -\sum \hat p_i \log \hat p_i$ is biased downward; the Miller–Madow correction $\hat H + (K-1)/(2n)$ helps for finite alphabets. For continuous data, $k$NN estimators (Kozachenko–Leonenko) or model-based estimators (fit a density model, compute entropy analytically) are standard. The NSB estimator (Nemenman–Shafee–Bialek) performs well when the alphabet is much larger than $n$ — the regime where plug-in fails. For mutual information, the classifier approach (train a classifier to distinguish joint from product samples) is a modern, flexible method but requires care with overfitting.

## 10. Limitations and Open Problems

- **Entropy is not directly estimable at parametric rates**: for continuous distributions, entropy estimation requires smoothness assumptions; the convergence rate depends on the dimension and smoothness — the curse of dimensionality applies.
- **Differential entropy is not invariant**: $h(X)$ depends on units; only differences (mutual information) are meaningful. This confuses practitioners who treat $h$ as "uncertainty."
- **Rényi/Tsallis entropies are less interpretable**: they lack the clean operational meaning of Shannon entropy (coding, channel capacity); their use in statistics is often ad hoc.
- **Open problems**: sharp entropy-estimation rates under minimal assumptions; information-theoretic lower bounds for modern ML; the statistical properties of entropy under misspecification; and the relationship between mutual information and generalization in deep learning remain active research [EMERGING].

## 11. Technical Details and Further Applications

### 11.1 Shannon's Axioms and the Uniqueness Theorem

Shannon entropy is uniquely determined (up to a multiplicative constant) by three axioms: **continuity** in the probabilities, **monotonicity** (uniform distribution over $n$ outcomes has entropy increasing in $n$), and **additivity** for independent events ($H(X,Y) = H(X) + H(Y)$ when independent). The fourth axiom — **decomposability** or the grouping property — requires that the entropy of a distribution be expressible as a weighted sum of entropies of sub-distributions plus the entropy of the grouping. These axioms characterize entropy uniquely; relaxing them yields the Rényi/Tsallis families.

### 11.2 The Chain Rule and Conditional Entropy

The chain rule $H(X,Y) = H(X) + H(Y \mid X)$ follows from the definition: $H(X,Y) = -E[\log p(X,Y)] = -E[\log p(X)] - E[\log p(Y \mid X)] = H(X) + H(Y \mid X)$. Iterating gives $H(X_1,\dots,X_n) = \sum_i H(X_i \mid X_1,\dots,X_{i-1})$ — the foundation of entropy coding (arithmetic coding achieves this bound) and of the entropy interpretation of the central limit theorem (sums of independent variables are "more Gaussian").

### 11.3 Mutual Information: Properties and Examples

$MI(X;Y) = H(X) - H(X \mid Y)$ measures the reduction in uncertainty about $X$ from observing $Y$. Properties: symmetric, nonnegative, zero iff independence, invariant under invertible transformations, and upper-bounded by $\min(H(X), H(Y))$. For jointly Gaussian $(X,Y)$ with correlation $\rho$, $I = -\frac12 \log(1-\rho^2)$ — even moderate correlation yields substantial MI. MI captures *all* dependence (linear and nonlinear), unlike correlation which captures only linear association — the key advantage for feature selection and independence testing.

### 11.4 Differential Entropy: Examples and Pathologies

For $N(\mu,\sigma^2)$, $h = \frac12 \log(2\pi e \sigma^2)$; for uniform on $[a,b]$, $h = \log(b-a)$; for exponential with rate $\lambda$, $h = 1 - \log\lambda$. Differential entropy can be negative (densities can exceed 1) and is not invariant under change of variables — only *differences* of differential entropy (mutual information) are meaningful. The maximum entropy principle: among all densities with fixed variance, the Gaussian maximizes $h$; among all densities on $[0,\infty)$ with fixed mean, the exponential maximizes $h$ — the foundation of maxent density estimation.

### 11.5 Fisher Information: The Matrix Case

For a parametric family $\{p_\theta : \theta \in \Theta \subset \mathbb{R}^d\}$, the Fisher information matrix is $I_{ij}(\theta) = E_\theta[\partial_i \log p_\theta \cdot \partial_j \log p_\theta]$. Its inverse lower-bounds the covariance matrix of any unbiased estimator (Cramér–Rao) and gives the asymptotic covariance of the MLE (Chapter 22). The Fisher–Rao metric $ds^2 = \sum I_{ij}d\theta^i d\theta^j$ makes the parameter space a Riemannian manifold — the foundation of information geometry (Chapter 066).

### 11.6 Entropy in Machine Learning

Entropy underlies modern ML: cross-entropy loss is the KL divergence between empirical and predicted distributions (MLE = minimum cross-entropy); the information bottleneck (Chapter 068) compresses representations while preserving information about the target; VAEs maximize the ELBO, which is a variational lower bound on log-likelihood expressed via KL divergence; and entropy regularization encourages exploration in reinforcement learning. The data-processing inequality (Chapter 066) bounds what any representation can capture.

### 11.7 Entropy Estimation: A Worked Comparison

For a discrete distribution with $K$ symbols and $n$ observations, the plug-in estimator $\hat H = -\sum \hat p_i \log \hat p_i$ has bias $\approx -(K-1)/(2n)$ — the Miller–Madow correction $\hat H + (K-1)/(2n)$ removes the first-order bias. For $K = 100$ and $n = 1000$, the bias is $\approx -0.05$ nats — small but non-negligible. For $K \gg n$ (e.g., $K = 10^6$, $n = 1000$), plug-in fails catastrophically; the NSB estimator (Nemenman–Shafee–Bialek) with a Dirichlet-mixture prior performs well even in this regime. For continuous data, $k$NN estimators (Kozachenko–Leonenko) or model-based estimators (fit a density model, compute entropy analytically) are standard.

### 11.8 Information Measures in Causal Inference

Mutual information underlies causal discovery: $I(X;Y) > 0$ does not imply causation, but conditional independence tests ($I(X;Y \mid Z) = 0$) are the foundation of constraint-based causal discovery (Chapter 036). The data-processing inequality ensures that causal information flows through the causal graph — a variable cannot provide more information about its effect than its causes provide about it. Entropy-based measures also appear in causal effect estimation: the entropy of the potential-outcome distribution bounds the achievable precision.

### 11.9 Entropy in Coding and Communication

Shannon's original motivation was communication: entropy $H(X)$ is the minimum average code length for lossless compression of $X$; mutual information $I(X;Y)$ is the channel capacity — the maximum rate at which information can be transmitted reliably. The source coding theorem states $H(X)$ is the fundamental limit; the channel coding theorem states $I(X;Y)$ is the limit for noisy channels. These theorems connect entropy to practical compression (arithmetic coding achieves $H(X)$ bits per symbol) and to the statistical limits of estimation (Chapter 066's lower bounds).

## 12. Synthesis

Information measures form a hierarchy: self-information → entropy (uncertainty) → conditional entropy (residual uncertainty) → mutual information (dependence) → KL/cross-entropy (model fit) → Fisher information (local sensitivity). Each specializes the last; the chain rule and data-processing inequality (below, Chapter 66) tie them together. The practical message for statistics: entropy is a *population* quantity that must be estimated with care, and mutual information — unlike correlation — captures arbitrary dependence but at higher estimation cost.

## Cross-References
- Chapter 5 (Axiomatic Probability; STAT-02-005)
- Chapter 7 (Random Variables; STAT-02-007)
- Chapter 21 (Statistical Inference Foundations; STAT-06-021)
- Chapter 22 (Point Estimation; STAT-06-022)
- Chapter 57 (Statistical Learning Foundations; STAT-15-057)
- Chapter 60 (Machine Learning Theory; STAT-15-060)
- Chapter 66 (Divergences, Information Geometry, and Information-Theoretic Lower Bounds; STAT-17-066)

## References / Further Reading
- Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal* 27: 379–423, 623–656.
- Cover, T. M., & Thomas, J. A. (2006). *Elements of Information Theory* (2nd ed.). Wiley. — The standard textbook.
- Rényi, A. (1961). On measures of entropy and information. In *Proc. Fourth Berkeley Symposium*.
- Kullback, S., & Leibler, R. A. (1951). On information and sufficiency. *Annals of Mathematical Statistics* 22(1): 79–86.
- Tsallis, C. (1988). Possible generalization of Boltzmann–Gibbs statistics. *J. Statistical Physics* 52: 479–487.
- Jaynes, E. T. (1957). Information theory and statistical mechanics. *Physical Review* 106(4): 620–630. — The maximum entropy principle.
- Stam, A. J. (1959). Some inequalities satisfied by the quantities of information of Fisher and Shannon. *Information and Control* 2(2): 101–112.
- Blachman, N. M. (1965). The convolution inequality for entropy powers. *IEEE Trans. Information Theory* 11(2): 267–271.
- Nemenman, I., Shafee, F., & Bialek, W. (2002). Entropy and inference, revisited. In *Advances and Challenges in Computational Biology* (NIPS 2001).
- Kozachenko, L. F., & Leonenko, N. N. (1987). Sample estimate of the entropy of a random vector. *Problems of Information Transmission* 23(2): 95–101.
- Kraskov, A., Stögbauer, H., & Grassberger, P. (2004). Estimating mutual information. *Physical Review E* 69: 066138.
- Amari, S. (2016). *Information Geometry and Its Applications*. Springer. — Fisher information as Riemannian metric.
- Polyanskiy, Y., & Wu, Y. (2025). *Information Theory: From Coding to Learning*. Cambridge University Press. — Modern treatment connecting info theory to learning.
