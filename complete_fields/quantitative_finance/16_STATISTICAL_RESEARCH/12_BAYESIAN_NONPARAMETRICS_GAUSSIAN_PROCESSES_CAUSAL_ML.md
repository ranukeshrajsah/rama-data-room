---
title: "16.12 Bayesian Nonparametrics: Dirichlet Process Mixtures, Gaussian Process Regression, and Causal Machine Learning"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/12_BAYESIAN_NONPARAMETRICS_GAUSSIAN_PROCESSES_CAUSAL_ML.md
document_type: document
last_reviewed: 2026-11-30
---
# 16.12 Bayesian Nonparametrics: Dirichlet Process Mixtures, Gaussian Process Regression, and Causal Machine Learning

## 1. Introduction

This file covers three advanced statistical topics: (i) **Bayesian nonparametrics** — Dirichlet process mixtures and related models that avoid fixing the number of clusters/components; (ii) **Gaussian process regression** deep dive — kernels, scalability, and uncertainty quantification; and (iii) **causal machine learning** — methods for estimating treatment effects from observational data. Canonical references: Ghosal & van der Vaart (2017); Rasmussen & Williams (2006); Chernozhukov et al. (2018) *Double/Debiased Machine Learning*.

## 2. Bayesian Nonparametrics

### 2.1 Dirichlet process (DP)

The **Dirichlet process** $DP(\alpha, H)$ is a distribution over distributions: $G \sim DP(\alpha, H)$ where $G$ is a random probability measure with base measure $H$ and concentration $\alpha$. Key property: $G$ is discrete almost surely — draws are atomic measures.

**Chinese restaurant process (CRP)** representation: customers sit at tables; probability of joining existing table $k$ is $n_k/(n-1+\alpha)$, new table $\alpha/(n-1+\alpha)$. This gives a **predictive distribution** without fixing the number of clusters:

$$P(\text{new obs} \sim G_k | \text{data}) = \frac{n_k}{n + \alpha}, \quad P(\text{new cluster}) = \frac{\alpha}{n + \alpha}$$

### 2.2 DP mixture models

For density estimation: $x_i | \theta_i \sim F(\theta_i)$, $\theta_i | G \sim G$, $G \sim DP(\alpha, H)$. This gives a **countably infinite mixture** model:

$$p(x) = \sum_{k=1}^\infty \pi_k f(x | \theta_k)$$

where $\pi_k$ are stick-breaking weights (Sethuraman construction):

$$\pi_k = v_k \prod_{j<k}(1-v_j), \quad v_k \sim \text{Beta}(1, \alpha)$$

### 2.3 Applications in finance

- **Regime detection**: DP-HMM for market regimes without fixing number of states.
- **Anomaly detection**: DP mixture for unusual return patterns.
- **Asset clustering**: DP for grouping correlated assets.
- **Volatility modeling**: DP for stochastic volatility regimes.

### 2.4 Inference

- **Gibbs sampling**: conjugate models allow exact conditional updates.
- **Variational inference**: truncated stick-breaking for scalability.
- **Slice sampling**: auxiliary variable methods for non-conjugate models.

**Worked example 2.1.** S&P 500 returns: DP mixture with 3 components (low/med/high vol) fits better than fixed 3-component GMM because $\alpha$ adapts to data — effective number of components varies with market conditions.

## 3. Gaussian Process Regression Deep Dive

### 3.1 GP regression

For data $\{(x_i, y_i)\}_{i=1}^n$, GP prior $f \sim \mathcal{GP}(0, k)$ gives posterior

$$f_* | X, y, x_* \sim \mathcal{N}(\mu_*, \sigma_*^2)$$

where

$$\mu_* = k_*^T (K + \sigma_n^2 I)^{-1} y, \quad \sigma_*^2 = k(x_*, x_*) - k_*^T (K + \sigma_n^2 I)^{-1} k_*$$

$K_{ij} = k(x_i, x_j)$, $k_* = [k(x_i, x_*)]$.

### 3.2 Kernel choice

| Kernel | Formula | Properties |
|---|---|---|
| RBF | $\exp(-\|x-x'\|^2/2\ell^2)$ | Smooth, stationary |
| Matérn-$\nu$ | $\frac{2^{1-\nu}}{\Gamma(\nu)}(\sqrt{2\nu}r/\ell)^\nu K_\nu(\sqrt{2\nu}r/\ell)$ | Finite differentiability |
| Rational quadratic | $(1 + r^2/2\alpha\ell^2)^{-\alpha}$ | Scale mixture of RBF |
| Periodic | $\exp(-2\sin^2(\pi\|x-x'\|/p)/\ell^2)$ | Cyclical patterns |
| Linear | $x^T x'$ | Linear regression |

**Financial time series**: Matérn-$3/2$ or Matérn-$5/2$ often better than RBF because financial paths are rougher than infinitely differentiable.

### 3.3 Scalability

Exact GP is $O(n^3)$ — infeasible for large datasets. Approximations:

- **Sparse GPs**: inducing points $m \ll n$ → $O(nm^2)$.
- **Variational inference**: stochastic optimization for large $n$.
- **Structured kernels**: Kronecker/Toeplitz structure for grid data.
- **Deep kernel learning**: learn kernel via neural network.

### 3.4 Hyperparameter learning

Marginal likelihood:

$$\log p(y | X, \theta) = -\frac{1}{2} y^T K_y^{-1} y - \frac{1}{2} \log |K_y| - \frac{n}{2} \log 2\pi$$

Maximize over kernel hyperparameters $\theta$ (lengthscales, signal variance, noise). This is **empirical Bayes** — automatic relevance determination (ARD) gives feature importance.

## 4. Causal Machine Learning

### 4.1 The causal inference problem

For treatment $W \in \{0,1\}$ and outcome $Y$, we want the **average treatment effect (ATE)**:

$$\tau = \mathbb{E}[Y(1) - Y(0)]$$

The fundamental problem: we observe only $Y(W)$, not both potential outcomes. Identification requires **unconfoundedness**: $(Y(0), Y(1)) \perp W | X$.

### 4.2 Double/debiased machine learning (DML)

Chernozhukov et al. (2018) combine ML for nuisance functions with orthogonal scores:

$$\hat{\tau} = \frac{1}{n} \sum_i \left[\frac{W_i - \hat{e}(X_i)}{\hat{e}(X_i)(1-\hat{e}(X_i))} (Y_i - \hat{m}(X_i)) + \hat{g}(X_i)\right]$$

where $\hat{e}(X) = P(W=1|X)$ is propensity score, $\hat{m}(X) = E[Y|X]$ is outcome regression, $\hat{g}(X) = E[Y(0)|X]$.

**Key property**: orthogonal score → $\sqrt{n}$-consistent even with ML nuisance estimates, robust to overfitting.

### 4.3 Methods

| Method | Description | Use case |
|---|---|---|
| Propensity score matching | Match treated/control on $e(X)$ | Simple ATE |
| Inverse probability weighting | Weight by $1/e(X)$ or $1/(1-e(X))$ | ATE with covariates |
| Doubly robust | Combine outcome regression + IPW | Robust ATE |
| Instrumental variables | Use instrument $Z$ correlated with $W$ | Endogeneity |
| Regression discontinuity | Exploit cutoff in treatment assignment | Local ATE |
| Difference-in-differences | Compare changes over time | Panel data |

### 4.4 Causal ML in finance

- **Treatment effect of monetary policy**: estimate impact of rate changes on asset prices.
- **Customer churn intervention**: effect of retention offers.
| **Algorithmic trading**: causal effect of signals on returns.
- **Risk factors**: causal vs. correlational risk premia.

**Worked example 4.1.** A bank tests a new credit model. Treatment = new model, control = old model. Confounders: borrower quality, macro conditions. Use DML with gradient boosting for $e(X)$ and $m(X)$ → estimate causal effect of new model on default rates, controlling for confounders.

## 5. Canonical References

- Ghosal, S., van der Vaart, A. (2017). *Fundamentals of Nonparametric Bayesian Inference*, Cambridge.
- Rasmussen, C., Williams, C. (2006). *Gaussian Processes for Machine Learning*, MIT Press.
- Chernozhukov, V., et al. (2018). *Double/debiased machine learning for treatment and structural parameters*, Econometrics Journal.
- Imbens, G., Rubin, D. (2015). *Causal Inference for Statistics, Social, and Biomedical Sciences*, Cambridge.
- Griffiths, T., Ghahramani, Z. (2011). *The Indian buffet process*, JMLR.
- Teh, Y., Jordan, M. (2010). *Hierarchical Bayesian nonparametric models*, Bayesian Nonparametrics.

## 6. Exercises

1. For a DP mixture with $\alpha = 1$, $n = 100$ observations in $k = 3$ clusters of sizes 50, 30, 20, compute the posterior probability that a new observation joins each cluster.
2. GP regression with RBF kernel, $\ell = 1$, $\sigma_f = 1$, $\sigma_n = 0.1$. For 2 training points at $x = 0, 1$ with $y = 0, 1$, predict at $x = 0.5$ with variance.
3. Explain why DML is robust to overfitting in nuisance functions, and why this matters for high-dimensional confounders.
4. Design a causal ML study to estimate the effect of a new trading algorithm on returns — specify treatment, outcome, confounders, and method.
