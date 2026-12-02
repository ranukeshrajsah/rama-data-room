---
title: "Portfolio Risk Models — HRP, NCO, Spectral Risk, Expectiles, and Beyond"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/13_PORTFOLIO_RISK_MODELS_DEEP.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Hierarchical Risk Parity (HRP), Nested Clustered Optimization (NCO), spectral risk measures, expectile-based risk, and modern coherent-portfolio approaches. Extends `05_RISK_MEASURES_PORTFOLIO_MODELS.md` and `11_PORTFOLIO_THEORY`."
---
# Portfolio Risk Models — HRP, NCO, Spectral Risk, Expectiles, and Beyond

**Status:** Deep (expanded)
**Scope:** Hierarchical Risk Parity (HRP), Nested Clustered Optimization (NCO), spectral risk measures, expectile-based risk, and modern coherent-portfolio approaches. Extends `05_RISK_MEASURES_PORTFOLIO_MODELS.md` and `11_PORTFOLIO_THEORY`.

---

## 1. Hierarchical Risk Parity (HRP)

### 1.1 Motivation

Mean–variance optimization (MVO) requires inverting the covariance matrix $\Sigma^{-1}$. When $\Sigma$ is ill-conditioned (highly correlated assets, $n > T$), $\Sigma^{-1}$ explodes and produces extreme, unstable weights. HRP (López de Prado 2016) avoids matrix inversion entirely.

### 1.2 Algorithm

1. **Distance matrix:** compute a distance $d_{ij} = \sqrt{\frac{1}{2}(1 - \rho_{ij})}$ between assets.
2. **Hierarchical clustering:** apply agglomerative clustering (e.g., single/complete linkage) to the distance matrix → dendrogram.
3. **Quasi-diagonalization:** reorder $\Sigma$ so highly correlated assets are adjacent along the diagonal.
4. **Recursive bisection:** split the cluster into two sub-clusters; allocate capital inversely proportional to cluster variance; recurse until single assets.

### 1.3 Properties and Evidence

- **No matrix inversion:** robust to singular/near-singular $\Sigma$.
- **Out-of-sample:** López de Prado (2016) and subsequent studies (e.g., Raffinot 2018) show HRP beats MVO on out-of-sample Sharpe and turnover, especially in high-dimensional equity universes.
- **Limitations:** ignores expected returns entirely (pure risk parity); clustering step is heuristic; recursive bisection can be sensitive to linkage choice; no formal optimality guarantee.

**When to use:** risk budgeting across many assets, robust baseline allocation, when covariance is unreliable. **Canonical reference:** López de Prado (2016), "Building Diversified Portfolios that Outperform Out-of-Sample," *Journal of Portfolio Management* 42(4); López de Prado (2018) *Advances in Financial Machine Learning*, Ch. 16.

---

## 2. Nested Clustered Optimization (NCO)

### 2.1 Concept

NCO (Pfitzinger 1999; refined by López de Prado and others) combines clustering with optimization: cluster assets hierarchically, then optimize **within** clusters (where the covariance sub-matrix is well-conditioned), then optimize **across** clusters using cluster-level covariance. This reduces the dimensionality of the inversion problem.

### 2.2 Properties

- Preserves some expected-return information (unlike HRP).
- Reduces estimation error by shrinking within-cluster weights toward equal or risk-parity.
- **Limitation:** the two-stage optimization can still produce unstable weights if cluster-level covariance is ill-conditioned; results depend on clustering quality.

**Canonical reference:** Pfitzinger (1999) "A Practitioner's Guide to Testing Hypotheses"; implementations in López de Prado (2018) and open-source `riskfolio-lib` (Daniel Pallares).

---

## 3. Spectral Risk Measures

### 3.1 Definition

A spectral risk measure (Acerbi 2002) assigns a user-specified weight function $\phi(p)$ to the quantile function of losses:

$$M_\phi(X) = \int_0^1 \phi(p)\, q_p(X)\, dp, \quad \phi \ge 0,\ \int_0^1 \phi(p)\, dp = 1,\ \phi \text{ non-decreasing},$$

where $q_p$ is the $p$-quantile of the loss distribution $X$. Expected Shortfall is the special case $\phi(p) = \frac{1}{1-\alpha}\mathbf{1}_{p > \alpha}$.

### 3.2 Properties

- **Coherent** if $\phi$ is non-decreasing (Acerbi–Tasche 2002).
- **Flexible:** a risk-averse user can weight tail quantiles more heavily than ES does.
- **Estimation:** harder than ES — requires the full quantile function; spectral measures are less commonly used in practice than ES/VaR.

### 3.3 Limitation

The choice of $\phi$ is subjective; regulatory frameworks (FRTB) chose ES rather than a general spectral measure for standardization.

**Canonical reference:** Acerbi (2002), "Spectral Measures of Risk: A Coherent Representation of Subjective Risk Aversion," *Journal of Banking & Finance* 26(7); Acerbi & Tasche (2002), *Mathematical Finance* 12(4).

---

## 4. Expectiles and Expectile-Based Risk

### 4.1 Expectile Definition

The $\tau$-expectile $e_\tau$ of a random variable $X$ solves

$$\tau \mathbb{E}[(X - e_\tau)^+] = (1-\tau)\mathbb{E}[(e_\tau - X)^+],$$

or equivalently minimizes the asymmetric squared loss $\mathbb{E}[|\tau - \mathbf{1}_{X < e}|(X-e)^2]$. Expectiles are elicitable (unlike VaR/ES), smooth, and interpolate between mean ($\tau=0.5$) and extreme tail ($\tau \to 1$).

### 4.2 Expectile-Based Risk Measures

- **Expectile VaR (EVaR):** $e_\tau$ as a tail-risk measure; for $\tau$ near 1 it approximates ES.
- **Expectile-based portfolio optimization:** replace variance with expectile asymmetry to capture downside risk.

### 4.3 Properties

- **Elicitability:** expectiles admit consistent backtesting (unlike VaR alone; ES is elicitable jointly with VaR per Fissler–Ziegel 2016).
- **Computation:** solving the expectile equation is a convex optimization — fast.
- **Limitation:** less intuitive than VaR/ES; not yet standard in regulation.

**Canonical reference:** Newey & Powell (1987), *Econometrica*; Bellini & Di Bernardino (2017) for expectile risk measures; Fissler & Ziegel (2016), *Annals of Statistics* for elicitability.

---

## 5. Other Modern Portfolio Approaches

- **Risk Parity (ERC — Equal Risk Contribution):** weights such that each asset contributes equally to portfolio volatility: $w_i (\Sigma w)_i = w_j (\Sigma w)_j \ \forall i,j$. Requires $\Sigma^{-1}$-type solve but is better conditioned than MVO. Spinu (2013) gives the convex formulation.
- **Maximum Diversification / Diversification Ratio:** maximize $\frac{w^\top \sigma}{\sqrt{w^\top \Sigma w}}$ (Choueifaty & Coignard 2008) — concentrates on low-correlation assets.
- **Hierarchical Equal Risk Contribution (HERC):** HRP but with risk-parity allocation within clusters instead of inverse-variance — combines clustering stability with risk budgeting.
- **Deep-learning portfolios:** end-to-end neural allocation (e.g., deep ensembles for weight prediction) — see `16_MACHINE_LEARNING_FINANCE`; still experimental for production.

---

## 6. Comparison and When-to-Use

| Method | Uses returns? | Inverts $\Sigma$? | Robust to singular $\Sigma$ | Elicitability | Practical status |
|--------|--------------|-------------------|----------------------------|---------------|------------------|
| MVO | Yes | Yes | No | — | Classic, fragile |
| ERC/RP | No | Partially | Moderate | — | Widely used |
| HRP | No | No | Yes | — | Growing adoption |
| NCO | Yes | Reduced | Moderate | — | Niche |
| Spectral | N/A (risk) | — | — | Yes (joint) | Research |
| Expectile | N/A (risk) | — | — | Yes | Emerging |

**Recommendation:** HRP or ERC as robust allocation baselines; NCO when return views matter; expectiles for tail-risk-aware risk measurement; spectral measures for customized risk aversion.

**Canonical references:** López de Prado (2016, 2018); Spinu (2013), *Journal of Asset Management*; Acerbi (2002); Newey & Powell (1987); Choueifaty & Coignard (2008), *Journal of Portfolio Management*.
