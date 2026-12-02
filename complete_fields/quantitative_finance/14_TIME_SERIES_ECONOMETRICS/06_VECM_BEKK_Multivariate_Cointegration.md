---
title: "06. VECM and BEKK: Vector Error Correction and Multivariate GARCH"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/06_VECM_BEKK_Multivariate_Cointegration.md
document_type: document
last_reviewed: 2026-11-30
---
# 06. VECM and BEKK: Vector Error Correction and Multivariate GARCH

## 6.1 The Vector Error Correction Model (VECM)

When $n$ I(1) series are cointegrated with rank $r < n$, the appropriate model is the **VECM**, which combines short-run dynamics (lagged differences) with long-run equilibrium (error-correction terms):

$$
\Delta Y_t = \alpha \beta' Y_{t-1} + \sum_{i=1}^{p-1} \Gamma_i \Delta Y_{t-i} + \varepsilon_t,
$$

where $Y_t$ is $n \times 1$, $\alpha$ is $n \times r$ (adjustment coefficients — speed of adjustment to disequilibrium), $\beta$ is $n \times r$ (cointegrating vectors — the long-run relationships), $\Gamma_i$ are short-run dynamics matrices, and $\varepsilon_t \sim N(0, \Sigma)$.

### 6.1.1 Interpretation

- $\beta' Y_{t-1}$ is the vector of $r$ **error-correction terms** (spreads/disequilibria).
- $\alpha$ determines how each variable responds to disequilibrium: $\alpha_{ij}$ is the response of variable $i$ to error-correction term $j$. For stability, $\alpha$ and $\beta$ must satisfy certain rank and sign conditions.
- The model nests VAR in levels: a VAR($p$) in I(1) variables with cointegration rank $r$ is equivalent to a VECM($p-1$).

### 6.1.2 Worked Example: Two-Asset VECM

Two cointegrated stocks, $Y_t = (y_{1t}, y_{2t})'$. Johansen finds $r=1$, $\hat\beta = (1, -1.3)'$ — spread $z_t = y_{1t} - 1.3 y_{2t}$. VECM:

$$
\begin{pmatrix} \Delta y_{1t} \\ \Delta y_{2t} \end{pmatrix}
= \begin{pmatrix} -0.25 \\ 0.10 \end{pmatrix} z_{t-1}
+ \Gamma_1 \begin{pmatrix} \Delta y_{1,t-1} \\ \Delta y_{2,t-1} \end{pmatrix}
+ \varepsilon_t.
$$

When $z_{t-1} > 0$ (stock 1 rich relative to stock 2), $\Delta y_{1t}$ is negative (stock 1 falls) and $\Delta y_{2t}$ positive (stock 2 rises) — error correction restores equilibrium. The half-life of adjustment: $\alpha_1 + \alpha_2 \cdot (\text{relative size})$ — compute numerically.

### 6.1.3 Granger Representation Theorem

The VECM has a **moving-average representation** with two components:

$$
Y_t = C \sum_{i=1}^t \varepsilon_i + C^*(L) \varepsilon_t + Y_0^*,
$$

where $C = \beta_\perp (\alpha_\perp' \Gamma \beta_\perp)^{-1} \alpha_\perp'$ captures the **common stochastic trends** ($n - r$ of them) and $C^*(L)$ captures the stationary error-correction dynamics. This decomposition underlies impulse-response analysis and forecast-error variance decomposition in cointegrated systems.

## 6.2 BEKK: Multivariate GARCH

Univariate GARCH (Chapter 11) models volatility of a single series. **BEKK** (Baba, Engle, Kraft & Kroner 1989) extends to multivariate volatility:

$$
H_t = C'C + A' H_{t-1} A + B' \varepsilon_{t-1} \varepsilon_{t-1}' B,
$$

where $H_t$ is the $n \times n$ conditional covariance matrix, $C$ is lower-triangular (ensures positive definiteness), $A, B$ are $n \times n$ coefficient matrices, and $\varepsilon_t$ is the residual vector.

### 6.2.1 Interpretation

- $C'C$ is the unconditional covariance component.
- $A' H_{t-1} A$ captures **volatility clustering** — past covariance persists.
- $B' \varepsilon_{t-1}\varepsilon_{t-1}' B$ captures **news impact** — shocks affect future covariance.

For $n=2$, BEKK has 22 parameters — parsimonious relative to unrestricted VEC/BEKK but still flexible.

### 6.2.2 Worked Example: Two-Asset BEKK

Two correlated stocks. Estimate BEKK(1,1): $H_t = C'C + A'H_{t-1}A + B'\varepsilon_{t-1}\varepsilon_{t-1}'B$. Diagonal elements of $A, B$ capture own-volatility persistence and shock response; off-diagonals capture **volatility spillovers** — e.g., stock 1's shock affecting stock 2's volatility. In crises, off-diagonal terms spike — volatility contagion.

### 6.2.3 Alternatives to BEKK

- **DCC (Dynamic Conditional Correlation):** Engle (2002) — models correlation separately from volatilities: $H_t = D_t R_t D_t$ where $D_t$ is diagonal vol matrix, $R_t$ is DCC correlation matrix. More parsimonious, easier to estimate.
- **CCC (Constant Conditional Correlation):** Bollerslev (1990) — constant correlation, GARCH variances.
- **GO-GARCH:** orthogonal GARCH — factor structure.

For portfolios, DCC is preferred: estimate univariate GARCH for each asset, then model correlation dynamics.

## 6.3 Financial Applications

- **Portfolio risk:** VECM captures long-run relationships for cointegrated assets; BEKK/DCC for time-varying covariance in risk models (VaR, ES).
- **Pairs trading:** VECM error-correction terms are the trading signal.
- **Volatility forecasting:** BEKK/DCC for multivariate volatility forecasting in options and risk management.
- **Macro-finance:** VECM for term structure, monetary policy transmission.

## 6.4 Estimation

- **VECM:** Johansen ML (Chapter 5) or OLS equation-by-equation (consistent but less efficient).
- **BEKK:** maximum likelihood with numerical optimization; positive-definiteness enforced by $C'C$ structure.
- **DCC:** two-step — univariate GARCH first, then correlation ML.

## 6.5 Summary

VECM models cointegrated I(1) systems with error-correction dynamics; BEKK models multivariate volatility with clustering and spillovers. DCC offers a parsimonious alternative for correlation dynamics. Together they extend univariate ARIMA/GARCH to multivariate financial systems — essential for portfolio risk, pairs trading, and macro-finance.

## 6.6 VECM: Detailed Estimation and Interpretation

### 6.6.1 Johansen ML Estimation

The Johansen procedure (Chapter 5) estimates $\alpha, \beta$ by ML. Given cointegration rank $r$:

1. Compute eigenvalues $\lambda_1 > \cdots > \lambda_n$.
2. $\hat\beta$ = eigenvectors corresponding to $r$ largest eigenvalues.
3. $\hat\alpha$ = OLS regression of $\Delta Y_t$ on $\hat\beta' Y_{t-1}$ and lagged differences.

### 6.6.2 Interpreting Adjustment Coefficients

$\alpha_{ij}$ is the response of variable $i$ to error-correction term $j$. For stability:

- $\alpha$ and $\beta$ must satisfy rank conditions.
- For a single cointegrating relationship ($r=1$), at least one $\alpha_i \neq 0$ — at least one variable adjusts.
- The **adjustment speed** is measured by the half-life: $HL = -\ln(2)/\ln(1 + \lambda_{ECM})$ where $\lambda_{ECM}$ is the error-correction coefficient.

### Worked example: Half-life calculation

VECM for two stocks: $\Delta y_{1t} = -0.3 z_{t-1} + \cdots$, $\Delta y_{2t} = 0.1 z_{t-1} + \cdots$. Total adjustment $0.3 + 0.1 = 0.4$ per period. Half-life $= -\ln(0.5)/\ln(0.6) \approx 1.36$ periods — spread corrects 50% in ~1.4 days.

## 6.7 BEKK: Detailed Specification and Estimation

### 6.7.1 BEKK(1,1) Form

$$
H_t = C'C + A' H_{t-1} A + B' \varepsilon_{t-1} \varepsilon_{t-1}' B,
$$

where $H_t$ is $n \times n$ conditional covariance, $C$ lower-triangular, $A, B$ coefficient matrices. For $n=2$, 22 parameters.

### 6.7.2 Interpreting BEKK Parameters

- **Diagonal $A_{ii}$:** own-volatility persistence.
- **Off-diagonal $A_{ij}$:** volatility spillover from $j$ to $i$.
- **Diagonal $B_{ii}$:** own-shock impact on future variance.
- **Off-diagonal $B_{ij}$:** cross-shock impact.

### 6.7.3 BEKK vs. DCC

- **BEKK:** full covariance dynamics; flexible but many parameters; hard to estimate for large $n$.
- **DCC (Engle 2002):** $H_t = D_t R_t D_t$ where $D_t$ is diagonal vol matrix, $R_t$ is correlation matrix with GARCH dynamics. More parsimonious; preferred for large portfolios.

### Worked example: BEKK for two stocks

Estimate BEKK(1,1) for two correlated stocks. Diagonal $A_{11} = 0.9$, $A_{22} = 0.85$ — both persistent. Off-diagonal $A_{12} = 0.1$ — stock 1's volatility affects stock 2's. During crises, off-diagonal terms spike — volatility contagion.

## 6.8 Multivariate GARCH for Portfolios

For portfolio risk management, multivariate GARCH provides time-varying covariance:

$$
\Sigma_t = D_t R_t D_t,
$$

where $D_t$ is diagonal matrix of asset volatilities (from univariate GARCH) and $R_t$ is correlation matrix (from DCC or CCC). Used for:

- **VaR/ES:** time-varying covariance for risk measurement.
- **Portfolio optimization:** time-varying weights for minimum-variance portfolios.
- **Pairs trading:** time-varying hedge ratios and spread volatility.

## 6.9 Financial Applications: A Summary

| Application | Model | Use |
|---|---|---|
| Pairs trading | VECM | Error-correction signal, hedge ratio |
| Portfolio risk | BEKK/DCC | Time-varying covariance for VaR |
| Term structure | VECM | Yield curve dynamics |
| Monetary policy | SVAR/VECM | Policy transmission |
| Volatility forecasting | BEKK/DCC | Multivariate vol forecasts |
| Index arbitrage | VECM | Index-futures cointegration |

## 6.10 Summary (Extended)

VECM models cointegrated I(1) systems with error-correction dynamics; BEKK models multivariate volatility with clustering and spillovers. DCC offers a parsimonious alternative for correlation dynamics. Together they extend univariate ARIMA/GARCH to multivariate financial systems — essential for portfolio risk, pairs trading, and macro-finance.

## References

- Engle, R. F., & Granger, C. W. J. (1987). Co-integration and error correction. *Econometrica*, 55(2).
- Johansen, S. (1995). *Likelihood-Based Inference in Cointegrated Vector Autoregressive Models*. Oxford University Press.
- Baba, Y., Engle, R. F., Kraft, D. F., & Kroner, K. (1989). Multivariate simultaneous generalized ARCH. In *Applied Economic Forecasting*. Cambridge University Press.
- Engle, R. F. (2002). Dynamic conditional correlation. *Journal of Business & Economic Statistics*, 20(3), 339–350.
- Bollerslev, T. (1990). Modeling the coherence in short-run nominal exchange rates. *Review of Economics & Statistics*, 72(2), 498–505.
- Lütkepohl, H. (2005). *New Introduction to Multiple Time Series Analysis*. Springer.
