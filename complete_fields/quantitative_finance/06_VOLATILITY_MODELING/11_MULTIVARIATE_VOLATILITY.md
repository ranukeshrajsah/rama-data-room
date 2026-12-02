---
title: "Multivariate Volatility: DCC, GO-GARCH, and BEKK"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/11_MULTIVARIATE_VOLATILITY.md
document_type: document
last_reviewed: 2026-11-30
---
# Multivariate Volatility: DCC, GO-GARCH, and BEKK

## 1. Introduction

Portfolio risk management requires modeling not just individual asset volatilities but their **correlations** and **covariances**. Multivariate volatility models extend univariate GARCH to vectors of returns, capturing time-varying correlations and volatilities simultaneously. This chapter develops the three dominant approaches: **DCC** (Dynamic Conditional Correlation, Engle 2002), **GO-GARCH** (Generalized Orthogonal GARCH, van der Weide 2002), and **BEKK** (Baba-Engle-Kraft-Kroner, Engle and Kroner 1995), with attention to their computational properties, estimation, and practical use in portfolio risk and derivatives pricing.

## 2. The Multivariate GARCH Framework

### 2.1 Problem setup

Let $\mathbf{r}_t = (r_{1t},\dots,r_{nt})'$ be an $n$-vector of demeaned returns. The conditional covariance matrix is

$$
H_t = E_t[\mathbf{r}_t\mathbf{r}_t'] = D_t R_t D_t,
$$

where $D_t = \operatorname{diag}(\sqrt{h_{1t}},\dots,\sqrt{h_{nt}})$ contains conditional standard deviations and $R_t$ is the conditional correlation matrix. Multivariate GARCH models specify the dynamics of $H_t$ (or equivalently $D_t$ and $R_t$) as functions of past returns and past covariances.

### 2.2 The VECH representation

The most general multivariate GARCH writes the vec of the covariance matrix as a function of past vecs:

$$
\operatorname{vech}(H_t) = \boldsymbol\omega + \sum_{i=1}^q A_i \operatorname{vech}(\mathbf{r}_{t-i}\mathbf{r}_{t-i}') + \sum_{j=1}^p B_j \operatorname{vech}(H_{t-j}).
$$

This has $O(n^4)$ parameters — intractable for large $n$. Parsimonious restrictions (BEKK, DCC, GO-GARCH) reduce this to $O(n^2)$ or less.

## 3. BEKK Models

### 3.1 Definition

The BEKK model (Engle and Kroner 1995) writes

$$
H_t = C'C + A'\mathbf{r}_{t-1}\mathbf{r}_{t-1}'A + B'H_{t-1}B,
$$

where $C$ is lower triangular (ensuring positive definiteness), and $A, B$ are $n\times n$ matrices. The scalar BEKK(1,1) is

$$
H_t = C'C + A'\mathbf{r}_{t-1}\mathbf{r}_{t-1}'A + B'H_{t-1}B.
$$

### 3.2 Properties

- **Positive definiteness:** guaranteed by construction if $C'C$ is positive definite.
- **Parameter count:** $n(n+1)/2 + 2n^2$ parameters — manageable for small $n$ (up to ~10 assets) but grows quickly.
- **Flexibility:** captures all cross-asset volatility and correlation dynamics; can represent nearly any stationary multivariate GARCH.
- **Estimation:** by QML; the likelihood is complex but tractable for small $n$.

### 3.3 Diagonal BEKK

To reduce parameters, diagonal BEKK restricts $A$ and $B$ to diagonal matrices:

$$
H_t = C'C + A'\mathbf{r}_{t-1}\mathbf{r}_{t-1}'A + B'H_{t-1}B, \quad A = \operatorname{diag}(a_i),\ B = \operatorname{diag}(b_i).
$$

This has $n(n+1)/2 + 2n$ parameters — much more tractable but less flexible (no cross-asset volatility spillovers).

## 4. DCC: Dynamic Conditional Correlation

### 4.1 Two-step estimation

Engle's DCC model separates marginal volatilities from correlations:

**Step 1:** Estimate univariate GARCH for each asset, obtaining standardized residuals $\tilde z_{it} = r_{it}/\sqrt{h_{it}}$.

**Step 2:** Model the correlation dynamics using the standardized residuals:

$$
Q_t = (1-a-b)\bar R + a\,\tilde z_{t-1}\tilde z_{t-1}' + b Q_{t-1},
$$

where $\bar R$ is the unconditional correlation matrix of the standardized residuals, and $a, b \ge 0$ with $a+b<1$. The conditional correlation is

$$
R_t = \operatorname{diag}(Q_t)^{-1/2} Q_t \operatorname{diag}(Q_t)^{-1/2}.
$$

The full covariance is $H_t = D_t R_t D_t$ with $D_t = \operatorname{diag}(\sqrt{h_{it}})$ from step 1.

### 4.2 Properties

- **Parsimony:** only 2 correlation parameters ($a, b$) regardless of $n$ — the correlation dynamics are the same for all pairs.
- **Positive definiteness:** guaranteed if $Q_t$ is positive definite, which holds if $\bar R$ is positive definite and $a+b<1$.
- **Two-step estimation:** fast and robust; the marginal GARCHs can be estimated independently.
- **Flexibility:** captures time-varying correlations but assumes the correlation dynamics are the same across all pairs — a limitation for heterogeneous portfolios.

### 4.3 DCC extensions

- **ADCC (Asymmetric DCC):** adds a leverage term to correlation dynamics, capturing the fact that correlations increase more after negative returns.
- **cDCC (Corrected DCC):** corrects for small-sample bias in the correlation estimates.
- **DCC-GARCH:** uses GARCH(1,1) for marginals and DCC for correlations — the standard specification.

## 5. GO-GARCH

### 5.1 Orthogonal factor structure

van der Weide's GO-GARCH model assumes returns are driven by orthogonal factors with time-varying volatilities:

$$
\mathbf{r}_t = \mu + H_t^{1/2} z_t = \mu + \sum_{k=1}^n g_k \sigma_{kt} z_{kt},
$$

where $g_k$ are orthogonal factor loadings (principal components of the unconditional covariance), $\sigma_{kt}$ are factor volatilities following univariate GARCH, and $z_{kt}$ are independent standardized innovations. The covariance is

$$
H_t = \sum_{k=1}^n \sigma_{kt}^2 g_k g_k'.
$$

### 5.2 Properties

- **Factor structure:** reduces the problem to $n$ univariate GARCH models — computationally efficient.
- **Positive definiteness:** guaranteed by construction.
- **Economic interpretation:** factors often correspond to market, sector, and idiosyncratic components.
- **Limitation:** assumes constant factor loadings — the correlation structure is fixed up to the time-varying factor volatilities.

## 6. Comparison and Model Selection

| Model | Parameters | Positive definite | Computational cost | Flexibility | Best for |
|---|---|---|---|---|---|
| BEKK | $O(n^2)$ | Yes | High | High | Small portfolios, research |
| DCC | $O(n)$ | Yes | Low | Medium | Large portfolios, production |
| GO-GARCH | $O(n)$ | Yes | Medium | Medium | Factor-driven portfolios |
| VECH | $O(n^4)$ | Not guaranteed | Very high | Very high | Small $n$, theoretical |

**Selection principles:**

- For **large portfolios** (hundreds of assets), DCC is the only feasible option.
- For **small portfolios** (5–20 assets), BEKK or DCC-GARCH are both viable; BEKK is more flexible but harder to estimate.
- For **factor models** (e.g., Fama-French factors), GO-GARCH is natural.
- For **derivatives pricing** on multiple underlyings, the correlation dynamics matter — DCC or BEKK are preferred over static correlation.

## 7. Applications

### 7.1 Portfolio risk management

Multivariate GARCH is used for VaR and expected shortfall calculation. The conditional covariance matrix $H_t$ gives the portfolio variance $\sigma_p^2 = w'H_t w$ for weights $w$. Time-varying correlations are crucial: correlations spike in crises, so static correlation models underestimate risk.

### 7.2 Optimal portfolio allocation

Mean-variance optimization requires the covariance matrix. Using $H_t$ from a multivariate GARCH model gives time-varying optimal weights that reduce risk in high-volatility periods.

### 7.3 Multi-asset derivatives

Basket options, spread options, and correlation swaps require the joint distribution of multiple underlyings. Multivariate GARCH provides the covariance dynamics; for pricing, one typically uses a Gaussian copula with GARCH margins or a full multivariate model.

### 7.4 Risk parity and risk budgeting

Risk parity strategies require accurate estimates of asset volatilities and correlations. DCC-GARCH is the standard tool for updating these estimates daily.

## 8. Worked Examples

### 8.1 DCC(1,1) correlation forecast

For a two-asset portfolio with standardized residuals $\tilde z_{1,t-1} = -2$, $\tilde z_{2,t-1} = 1.5$, current $Q_t = \begin{pmatrix} 1 & 0.3 \\ 0.3 & 1 \end{pmatrix}$, $\bar R = \begin{pmatrix} 1 & 0.2 \\ 0.2 & 1 \end{pmatrix}$, $a = 0.05$, $b = 0.90$:

$$
Q_{t+1} = (1-0.95)\begin{pmatrix} 1 & 0.2 \\ 0.2 & 1 \end{pmatrix} + 0.05\begin{pmatrix} 4 & -3 \\ -3 & 2.25 \end{pmatrix} + 0.90\begin{pmatrix} 1 & 0.3 \\ 0.3 & 1 \end{pmatrix}.
$$

The off-diagonal element: $0.05(0.2) + 0.05(-3) + 0.90(0.3) = 0.01 - 0.15 + 0.27 = 0.13$. The correlation decreases because the assets moved in opposite directions — a negative correlation shock.

### 8.2 BEKK covariance forecast

For a two-asset BEKK(1,1) with $A = \begin{pmatrix} 0.1 & 0 \\ 0 & 0.1 \end{pmatrix}$, $B = \begin{pmatrix} 0.9 & 0 \\ 0 & 0.9 \end{pmatrix}$, $C'C = \begin{pmatrix} 0.0001 & 0 \\ 0 & 0.0001 \end{pmatrix}$, and $H_t = \begin{pmatrix} 0.04 & 0.01 \\ 0.01 & 0.09 \end{pmatrix}$, the next-period covariance is

$$
H_{t+1} = C'C + A'\mathbf{r}_t\mathbf{r}_t'A + B'H_tB.
$$

If $\mathbf{r}_t = (0.02, -0.01)'$, then $A'\mathbf{r}_t\mathbf{r}_t'A = \begin{pmatrix} 0.1 & 0 \\ 0 & 0.1 \end{pmatrix}\begin{pmatrix} 0.0004 & -0.0002 \\ -0.0002 & 0.0001 \end{pmatrix}\begin{pmatrix} 0.1 & 0 \\ 0 & 0.1 \end{pmatrix} = \begin{pmatrix} 0.000004 & -0.000002 \\ -0.000002 & 0.000001 \end{pmatrix}$, a small contribution. The dominant term is $B'H_tB$, which scales the current covariance by $0.81$ — strong persistence.

## 9. Summary

Multivariate volatility models extend GARCH to capture time-varying correlations and covariances. DCC is the industry standard for large portfolios due to its parsimony and computational efficiency; BEKK is more flexible for small portfolios; GO-GARCH is natural for factor models. The choice depends on portfolio size, computational constraints, and the application. Time-varying correlations are essential for accurate risk management, especially in crises when correlations spike.

## 10. References

- Baba, Y., Engle, R. F., Kraft, K., & Kroner, K. (1991). "Multivariate Simultaneous Generalized ARCH." *Department of Economics Discussion Paper*. University of California, San Diego.
- Engle, R. F. (2002). "Dynamic Conditional Correlation..." *Journal of Business & Economic Statistics* 20(3), 339–350.
- Engle, R. F., & Kroner, K. F. (1995). "Multivariate Simultaneous Generalized ARCH." *Econometric Theory* 11(1), 122–150.
- van der Weide, R. (2002). "GO-GARCH: A Multivariate Generalized Orthogonal GARCH Model." *Journal of Applied Econometrics* 17(5), 549–564.
