---
title: 03.9 Rough Paths and Signatures in Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/20_ROUGH_PATHS_AND_SIGNATURE_METHODS.md
document_type: document
last_reviewed: 2026-11-30
---
# 03.9 Rough Paths and Signatures in Finance

## 1. Introduction

**Rough path theory** (Lyons, Gubinelli) provides a deterministic framework for controlled differential equations driven by signals too irregular for classical calculus — Brownian motion, fractional Brownian motion, and any path of finite $p$-variation with $p \ge 2$. The central object is the **signature** of a path: an infinite sequence of iterated integrals that uniquely characterizes the path up to tree-like equivalence and serves as a universal feature map for sequential data.

This file covers: (i) rough paths and controlled paths, (ii) the signature and its kernel, (iii) signature-based models for financial time series, and (iv) deep signature models. Canonical references: Lyons (1998, 2007), Chevyrev & Kormilitzin (2016), Lyons et al. (2020) *Signature-Based Models in Finance*.

## 2. Rough Paths: Definitions

### 2.1 $p$-variation and controlled paths

For a path $X: [0,T] \to \mathbb{R}^d$, define its $p$-variation norm

$$\|X\|_{p\text{-var};[s,t]} = \left(\sup_{\Pi} \sum_{[u,v] \in \Pi} \|X_v - X_u\|^p\right)^{1/p}$$

A path has **finite $p$-variation** if this is finite for some partition. Brownian motion has finite $p$-variation a.s. for all $p > 2$, but infinite 2-variation — classical Riemann–Stieltjes integration fails, yet the stochastic integral exists because Brownian motion is "controlled" by itself.

A path $Y$ is **controlled by $X$** (in the Gubinelli sense) if there exists a Gubinelli derivative $Y'$ such that the remainder

$$R^Y_{s,t} = Y_t - Y_s - Y'_s (X_t - X_s)$$

satisfies $\|R^Y\|_{p/2\text{-var}} < \infty$ with $1/p + 1/q = 1$, $p,q \ge 2$. Intuitively, $Y$ "looks like" $Y'_s X$ locally up to higher-order terms.

### 2.2 Rough paths and lifts

A **rough path** is a pair $\mathbf{X} = (X, \mathbb{X})$ where $X$ is the base path and $\mathbb{X}$ is the **second-level lift** (iterated integrals). For smooth $X$:

$$\mathbb{X}^{i,j}_{s,t} = \int_s^t X^i_u \, dX^j_u$$

For Brownian motion, the lift uses Itô or Stratonovich integration; the Stratonovich lift satisfies the shuffle identity and is the natural geometric rough path.

**Key theorem (Lyons' universal limit theorem):** the solution map $(\mathbf{X}, Y_0) \mapsto Y$ of a controlled/rough differential equation is continuous in the $p$-variation topology. This yields pathwise (non-probabilistic) existence, uniqueness, and stability — no martingale assumption needed.

### 2.3 Finance interpretation

In finance, rough paths formalize the intuition that asset prices are too rough for classical calculus but still admit a well-defined integration theory. The lift $\mathbb{X}$ encodes **lead-lag and quadratic covariation** information that the path $X$ alone loses — precisely the information needed for volatility estimation and hedging.

## 3. The Signature

### 3.1 Definition

For a path $X: [0,T] \to \mathbb{R}^d$, the **signature** is the sequence of tensors

$$S(X)_{s,t} = \left(1, \int_{s<t_1<t} dX_{t_1}, \int_{s<t_1<t_2<t} dX_{t_1} \otimes dX_{t_2}, \dots\right)$$

where the $k$-th level is the $k$-fold iterated integral

$$S^k(X)_{s,t}^{i_1,\dots,i_k} = \int_{s<t_1<\dots<t_k<t} dX^{i_1}_{t_1} \cdots dX^{i_k}_{t_k}$$

### 3.2 Properties

1. **Uniqueness (up to tree-like equivalence):** $S(X) = S(Y)$ iff $X$ and $Y$ differ by a tree-like path (backtracking). For non-backtracking paths, signature determines the path uniquely.
2. **Shuffle product:** signatures form a group under concatenation; the shuffle product gives algebraic relations among levels.
3. **Reparameterization invariance:** $S(X \circ \phi) = S(X)$ for monotone reparametrization $\phi$ — ideal for irregularly-sampled financial data.
4. **Universal feature map:** any continuous function of the path can be approximated by a linear functional of its signature (signature kernel universality).

### 3.3 Signature kernel

The **signature kernel** $k(x,y) = \langle S(x), S(y) \rangle$ admits a closed-form PDE characterization (Salvi et al. 2021):

$$\frac{\partial^2 k}{\partial s \, \partial t} = \left\langle \dot{x}_s, \dot{y}_t \right\rangle k(s,t), \quad k(s,0) = k(0,t) = 1$$

This allows computing kernel matrices for time series without explicitly computing signatures — the basis of signature kernel methods (signature Gaussian processes, signature kernels for SVMs).

**Worked example 3.1.** For a 1-D path $X_t = t$ on $[0,1]$, signature levels are $S^k = 1/k!$ (since iterated integrals of $dt$ give $1/k!$). For Brownian motion, expected signature levels grow like $(T/2)^{k/2}/\Gamma(k/2+1)$ — signatures encode the path's quadratic variation and higher-order structure.

## 4. Signatures in Finance

### 4.1 Signature-based features

Traditional features (returns, volatility, volume) are low-order summaries. Signatures capture **path-dependent structure**: order of movements, lead-lag, multi-asset interactions. Applications:

- **Volatility forecasting:** signature features of price paths predict realized vol better than GARCH on high-frequency data.
- **Pairs trading:** signature distance between two assets' paths measures divergence beyond price levels.
- **Market regime detection:** signature clustering identifies regimes (trending vs. mean-reverting) without parametric assumptions.
- **Execution algos:** signature features of order book paths predict short-term price impact.

### 4.2 Signature Gaussian processes

Chevyrev & Oberhauser (2022) develop **signature Gaussian processes**: GP regression where the kernel is the signature kernel of the input path. This gives nonparametric regression on path-valued inputs with principled uncertainty quantification.

Model: $y = f(X) + \epsilon$, $f \sim \mathcal{GP}(0, k_{\text{sig}})$. Posterior mean:

$$\hat{f}(X_*) = k_{\text{sig}}(X_*, X_{\text{train}}) [K + \sigma^2 I]^{-1} y$$

where $K_{ij} = k_{\text{sig}}(X_i, X_j)$. Used for option pricing, volatility surface modeling, and yield curve forecasting.

### 4.3 Rough volatility connection

Gatheral, Jaisson & Rosenbaum (2018) show that log-volatility of equity indices behaves like a **rough fractional Brownian motion** with Hurst exponent $H \approx 0.1$:

$$\log \sigma_t = \nu W^H_t, \quad H < 0.5$$

Rough volatility models (rBergomi) capture the observed power-law skew of implied volatility and the roughness of volatility paths. Signatures and rough paths provide the analytical machinery to work with such paths rigorously.

## 5. Deep Signature Models

### 5.1 Neural rough differential equations (Neural RDEs)

Kidger et al. (2020) combine neural ODEs with rough paths: a neural network controls a rough differential equation driven by the data path $X$:

$$dZ_t = f_\theta(Z_t) \, d\mathbf{X}_t$$

where $f_\theta$ is a neural vector field and $\mathbf{X}$ is the signature lift. This gives **continuous-time, path-dependent neural models** that handle irregular sampling natively.

### 5.2 Signature transforms in deep learning

The **signature transform** (Bonnier & Oberhauser 2021) is a learnable generalization of the signature: at each step, apply a learnable map to the path increment and accumulate. This gives deep models with signature-like universality but trainable parameters.

Architecture:

$$Z_{t+1} = Z_t + \phi_\theta(Z_t, X_{t+1} - X_t)$$

where $\phi_\theta$ is a neural network. Used in financial time series classification, regime detection, and portfolio optimization.

### 5.3 Quantitative performance

Empirical results (Chevyrev & Kormilitzin 2016; Lyons et al. 2020):

- Signature features + linear model ≈ or > LSTM on financial classification tasks.
- Signature kernels + GP regression competitive with deep ensembles on volatility forecasting.
- Neural RDEs out-perform GRUs on irregularly-sampled medical/financial data.

The advantage is **sample efficiency**: signatures capture path structure that sequence models must learn from scratch, so signature models need less data — critical in finance where regimes shift and data is non-stationary.

## 6. Canonical References

- Lyons, T. (1998). *Differential equations driven by rough signals*, Rev. Mat. Iberoamericana.
- Lyons, T., Caruana, M., Lévy, T. (2007). *Differential Equations Driven by Rough Paths*, Springer.
- Chevyrev, I., Kormilitzin, A. (2016). *A primer on the signature method in machine learning*, arXiv:1603.03788.
- Salvi, C., Cass, T., Foster, J., Lyons, T., Yang, W. (2021). *The Signature Kernel is the solution of a Goursat PDE*, arXiv:2006.14749.
- Chevyrev, I., Oberhauser, H. (2022). *Signature moments to characterize laws of stochastic processes*, JMLR.
- Kidger, P., et al. (2020). *Neural Rough Differential Equations for Long Time Series*, ICML.
- Gatheral, J., Jaisson, T., Rosenbaum, M. (2018). *Volatility is rough*, Quantitative Finance.
- Lyons, T., et al. (2020). *Signature-Based Models in Finance*, arXiv:2005.04979.
- Bonnier, P., Oberhauser, H. (2021). *The Signature Product*, arXiv:2101.04973.

## 7. Exercises

1. Compute the first two signature levels of the path $X_t = (t, t^2)$ on $[0,1]$.
2. Explain why signatures are reparameterization-invariant and why this matters for irregularly-sampled tick data.
3. A signature GP uses the signature kernel for regression. Derive the posterior mean formula and explain the role of the kernel matrix $K$.
4. Compare signature features vs. returns/volatility features for predicting realized volatility — what path information does each capture?
