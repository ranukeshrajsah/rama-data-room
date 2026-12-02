---
title: "19 — Optimal Transport for Financial Applications"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/19_optimal_transport_finance.md
document_type: document
last_reviewed: 2026-11-30
---
# 19 — Optimal Transport for Financial Applications

## 19.1 What Is Optimal Transport?

**Optimal transport (OT)** is the mathematical theory of moving mass from one distribution to another at minimum cost. Given two probability measures $\mu$ and $\nu$ on spaces $X$ and $Y$, the OT problem finds the coupling $\pi$ minimizing total transport cost:

$$W_p(\mu, \nu) = \left(\inf_{\pi \in \Pi(\mu, \nu)} \int c(x, y)^p \, d\pi(x, y)\right)^{1/p},$$

where $c(x,y)$ is the cost function and $\Pi(\mu,\nu)$ is the set of couplings with marginals $\mu, \nu$. The $p=2$ case is the **Wasserstein distance** — a metric on probability distributions that respects geometry (unlike KL divergence).

## 19.2 Why OT for Finance?

1. **Distribution comparison:** Wasserstein distance compares return distributions, volatility surfaces, or scenario sets while respecting the geometry of the underlying space.
2. **Robust optimization:** Wasserstein balls around empirical distributions give distributionally robust portfolios (Blanchet–Murthy 2019).
3. **Generative modeling:** OT-based GANs (WGAN) and flow matching generate realistic financial scenarios.
4. **Clustering and classification:** OT distances between time series improve regime detection and pairs trading.
5. **Model validation:** OT distance measures how far model-implied distributions are from market-implied ones.

## 19.3 Key Concepts

### 19.3.1 The Wasserstein distance

For two distributions $\mu, \nu$ on $\mathbb{R}$, the 1-Wasserstein distance is:

$$W_1(\mu, \nu) = \int_{-\infty}^{\infty} |F_\mu(x) - F_\nu(x)| \, dx,$$

where $F$ is the CDF — the area between the two CDFs. For empirical distributions, $W_1$ reduces to the **earthmover's distance**: the minimum work to move mass from one histogram to another.

### 19.3.2 Entropic regularization

Exact OT is computationally expensive ($O(n^3)$). **Entropic regularization** adds an entropy term:

$$W_{p,\epsilon}(\mu, \nu) = \inf_{\pi} \int c^p \, d\pi + \epsilon \int \pi \log \pi,$$

which can be solved efficiently by **Sinkhorn's algorithm** (matrix scaling) — $O(n^2)$ per iteration. This is the workhorse of practical OT.

### 19.3.3 Gromov-Wasserstein for different spaces

When comparing distributions on **different spaces** (e.g., returns vs. order book shapes), **Gromov-Wasserstein** compares their internal distance structures:

$$GW(\mu, \nu) = \min_{\pi} \sum_{i,j,k,l} |d_X(x_i, x_k) - d_Y(y_j, y_l)|^2 \, \pi_{ij} \pi_{kl}.$$

Used to compare market regimes across different assets or time periods.

## 19.4 Financial Applications

### 19.4.1 Distributionally robust portfolio optimization

**Blanchet–Murthy (2019)** formulate mean-variance optimization with Wasserstein ambiguity:

$$\max_w \min_{Q \in \mathcal{B}_\epsilon(\hat P)} \mathbb{E}^Q[r^T w] - \lambda \, \text{Var}^Q[r^T w],$$

where $\mathcal{B}_\epsilon$ is a Wasserstein ball of radius $\epsilon$ around the empirical distribution. The robust portfolio hedges against distribution shift — directly applicable to regime changes in markets.

### 19.4.2 Scenario generation for stress testing

OT generates **plausible scenarios**: given historical returns $\{r_1, ..., r_n\}$, find the transport map to a target distribution (e.g., stressed distribution). The mapped scenarios preserve realistic dependence structure — better than bootstrap or Gaussian copula.

### 19.4.3 Volatility surface interpolation

OT interpolates between implied volatility surfaces: given surfaces at times $t_1, t_2$, compute the Wasserstein barycenter — the "average" surface that respects geometry. Used for calendar spread pricing and surface arbitrage.

### 19.4.4 Time-series comparison

OT distances between return time series detect **regime similarity**: a current market segment is classified by which historical regime it most resembles in Wasserstein distance — a robust regime classifier.

## 19.5 Worked Example: Wasserstein Distance Between Two Return Distributions

**Setup:** compare daily SPX returns 2010–2015 vs. 2020–2025.

**Method:** compute empirical distributions, then $W_1$ distance.

**Result:** $W_1 \approx 0.8\%$ daily — reflecting higher volatility and fatter tails post-2020. The CDF gap is largest in the tails (±3σ), confirming the tail-risk increase.

**Use:** this distance feeds a regime classifier — when current $W_1$ to a "crisis" reference distribution drops below a threshold, flag elevated risk.

## 19.6 Computational Tools

- **Python:** `ot` (POT library), `geomloss`, `ott-jax`.
- **Sinkhorn:** entropic regularization for speed.
- **GPU:** JAX/PyTorch implementations for large problems.

## 19.7 Limitations

1. **Computational cost:** exact OT is $O(n^3)$; entropic regularization helps but adds bias.
2. **Curse of dimensionality:** OT distances concentrate in high dimensions.
3. **Interpretability:** Wasserstein geometry is less intuitive than correlation.
4. **Choice of cost function:** results depend on the metric $c(x,y)$.

## 19.8 References

- Villani, C. (2009), *Optimal Transport: Old and New*, Springer.
- Peyré, G. and Cuturi, M. (2019), "Computational Optimal Transport," *Foundations and Trends in Machine Learning*.
- Blanchet, J. and Murthy, K. (2019), "Quantifying Distributional Model Risk via Optimal Transport," *Mathematics of Operations Research*.
- Genevay, A. et al. (2016), "Learning Generative Models with Sinkhorn Divergences," *AISTATS*.
- Frogner, C. et al. (2015), "Learning with a Wasserstein Loss," *NeurIPS*.
