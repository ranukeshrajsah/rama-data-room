---
title: 07. Vector Autoregression and Structural VAR
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/07_VAR_and_Structural_VAR.md
document_type: document
last_reviewed: 2026-11-30
---
# 07. Vector Autoregression and Structural VAR

## 7.1 The VAR Model

A vector autoregression of order $p$, VAR($p$), models an $n$-dimensional vector $Y_t$ as linear functions of its own lags:

$$
Y_t = c + A_1 Y_{t-1} + A_2 Y_{t-2} + \cdots + A_p Y_{t-p} + \varepsilon_t,
$$

where $A_i$ are $n \times n$ coefficient matrices and $\varepsilon_t \sim N(0, \Sigma)$ is the innovation vector. In matrix form with $X_t = (1, Y_{t-1}', \ldots, Y_{t-p}')'$:

$$
Y_t = \Pi X_t + \varepsilon_t.
$$

### 7.1.1 Reduced Form vs. Structural Form

The VAR above is the **reduced form** — it describes how variables co-move but doesn't identify causal effects because $\varepsilon_t$ are correlated across equations (a shock to one variable contemporaneously affects others). The **structural form** imposes contemporaneous restrictions:

$$
B_0 Y_t = c + B_1 Y_{t-1} + \cdots + B_p Y_{t-p} + u_t,
$$

where $u_t$ are **structurally uncorrelated** shocks ($\mathbb{E}[u_t u_t'] = \Sigma_u$ diagonal) and $B_0$ captures contemporaneous interactions. The reduced form is obtained by premultiplying by $B_0^{-1}$:

$$
Y_t = B_0^{-1} c + B_0^{-1} B_1 Y_{t-1} + \cdots + B_0^{-1} u_t,
$$

so $A_i = B_0^{-1} B_i$ and $\varepsilon_t = B_0^{-1} u_t$ — the reduced-form residuals are linear combinations of structural shocks.

### 7.1.2 Stationarity and Stability

A VAR($p$) is stationary iff the roots of $\det(I - A_1 z - \cdots - A_p z^p) = 0$ lie outside the unit circle. Equivalently, the companion matrix has eigenvalues inside the unit circle. For VAR(1), stationarity requires eigenvalues of $A_1$ to have modulus < 1.

### 7.1.3 Worked Example: Bivariate VAR(1) for Returns

Two assets' returns $Y_t = (r_{1t}, r_{2t})'$. VAR(1):

$$
\begin{pmatrix} r_{1t} \\ r_{2t} \end{pmatrix}
= \begin{pmatrix} c_1 \\ c_2 \end{pmatrix}
+ \begin{pmatrix} 0.05 & 0.10 \\ -0.02 & 0.03 \end{pmatrix}
\begin{pmatrix} r_{1,t-1} \\ r_{2,t-1} \end{pmatrix}
+ \begin{pmatrix} \varepsilon_{1t} \\ \varepsilon_{2t} \end{pmatrix}.
$$

$A_{12} = 0.10$ means stock 2's lagged return positively predicts stock 1's return — lead-lag effect (e.g., large-cap leads small-cap). Check stationarity: eigenvalues of $A_1$ are roots of $(0.05-\lambda)(0.03-\lambda) - (0.10)(-0.02) = 0$ → $\lambda^2 - 0.08\lambda + 0.0015 + 0.002 = 0$ → $\lambda = (0.08 \pm \sqrt{0.0064 - 0.014})/2$ — complex, modulus $\sqrt{0.0035} \approx 0.06 < 1$ → stationary. ✓

## 7.2 Estimation and Lag Selection

VAR is estimated by equation-by-equation OLS (equivalent to ML for Gaussian errors). Lag order $p$ selected by:

- **AIC/BIC:** minimize information criterion; BIC more parsimonious.
- **Sequential testing:** test $p$ vs. $p+1$ via LR or Wald test.
- **Residual diagnostics:** Ljung-Box on residuals; ensure white noise.

For financial data, $p=1$ or $p=5$ (weekly) typical; higher lags for daily data with microstructure effects.

## 7.3 Impulse Response Functions (IRFs)

IRFs trace the dynamic response of $Y_t$ to a one-time structural shock $u_j$. From the moving-average representation:

$$
Y_t = \sum_{i=0}^{\infty} \Theta_i u_{t-i}, \qquad \Theta_i = \Phi_i B_0^{-1},
$$

where $\Phi_i$ are the reduced-form MA coefficients ($\Phi_0 = I$, $\Phi_i = \sum_{j=1}^{\min(i,p)} A_j \Phi_{i-j}$). The IRF to shock $j$ is the $j$-th column of $\Theta_i$ over $i$.

### 7.3.1 Orthogonalization Problem

Reduced-form residuals $\varepsilon_t$ are correlated; IRFs require **orthogonalized** shocks. Cholesky decomposition $\Sigma = PP'$ gives a recursive ordering: the first variable's shock affects all contemporaneously, the last affects only itself. This is the **Cholesky ordering** — results depend on variable order.

### Worked example: IRF for lead-lag

VAR(1) above with Cholesky ordering (stock 2 first): a shock to stock 2's return raises stock 1's return contemporaneously (via $P_{12}$) and over subsequent periods via $A_{12}$. The IRF shows stock 1 responding with a lag — consistent with lead-lag. Ordering matters: if stock 1 ordered first, the contemporaneous effect reverses.

## 7.4 Forecast Error Variance Decomposition (FEVD)

FEVD attributes the $h$-step-ahead forecast error variance of variable $i$ to each structural shock $j$:

$$
\text{FEVD}_{ij}(h) = \frac{\sum_{k=0}^{h-1} (e_i' \Theta_k P e_j)^2}{\sum_{k=0}^{h-1} e_i' \Theta_k \Sigma \Theta_k' e_i},
$$

where $e_i$ is the selection vector. FEVD shows which shocks drive uncertainty in which variables — e.g., in a stock-bond VAR, how much of stock-return variance is due to bond shocks vs. own shocks.

## 7.5 Structural VAR: Identification

The challenge: $B_0$ has $n^2$ unknowns but only $n(n+1)/2$ moments in $\Sigma$ — underidentified. Identification requires **restrictions** on $B_0$ or $B_i$:

### 7.5.1 Recursive (Cholesky) Identification

Assume $B_0$ lower-triangular — variables ordered so earlier ones affect later contemporaneously but not vice versa. Just-identified: $n(n-1)/2$ zero restrictions.

### 7.5.2 Short-Run Restrictions

Impose zeros in contemporaneous matrix $B_0$ based on economic theory: e.g., monetary policy doesn't respond to stock prices within the period (Christiano-Eichenbaum-Evans 1999).

### 7.5.3 Long-Run Restrictions

Restrict the long-run impact matrix $C = \beta_\perp(\alpha_\perp'\Gamma\beta_\perp)^{-1}\alpha_\perp'$ (Blanchard-Quah 1989): e.g., demand shocks have no long-run effect on output, only supply shocks do.

### 7.5.4 Sign and Zero Restrictions

Baumeister-Hamilton (2015) combine sign restrictions (shock must move variables in economically sensible directions) with zero restrictions for robust identification.

## 7.6 Financial Applications
n- **Return spillovers:** VAR for sector returns captures cross-sector predictability.
- **Term structure:** VAR for yields of different maturities; cointegration via VECM.
- **Monetary policy transmission:** SVAR for interest rate, inflation, output responses to policy shocks.
- **Volatility spillovers:** VAR for realized volatilities across assets.
- **Pairs trading:** VAR/VECM for cointegrated pairs.

## 7.7 Limitations

- VAR is linear — misses nonlinear dynamics (regime switching, Chapter 9).
- Lag order trade-off: too few → residual autocorrelation; too many → overfitting.
- Identification is fragile: IRFs depend heavily on ordering/restrictions.
- High-dimensional systems: $n$ variables × $p$ lags → many parameters; regularization needed (Chapter 16).

## 7.8 Summary

VAR models multivariate dynamics via lagged values; SVAR adds structural restrictions to identify causal shocks. IRFs trace shock propagation; FEVD attributes forecast variance. VAR is the workhorse for macro-finance and multivariate return modeling; VECM (Chapter 6) handles cointegration; high-dimensional extensions (Chapter 16) handle many assets.

## 7.9 VAR in Practice: A Detailed Workflow

### 7.9.1 Model Specification

1. **Choose variables:** typically returns, volatilities, or macro variables — stationary or cointegrated.
2. **Choose lag order:** AIC/BIC or sequential testing; typically 1–5 for daily, 4–12 for monthly.
3. **Check stationarity:** VAR requires stationary variables (or VECM for cointegrated).
4. **Estimate:** equation-by-equation OLS.
5. **Diagnostics:** residual autocorrelation (Ljung-Box), normality, heteroskedasticity.
6. **IRFs/FEVD:** analyze shock propagation and variance decomposition.

### 7.9.2 Interpreting IRFs

Impulse response functions show how variables respond to a one-time shock:

- **Sign:** positive/negative response.
- **Magnitude:** size of response.
- **Timing:** immediate vs. delayed.
- **Persistence:** how long the effect lasts.

For financial VARs, typical findings:
- **Volatility spillovers:** VIX shock raises stock volatility for days.
- **Lead-lag:** large-cap return shock affects small-cap with lag.
- **Flight to quality:** stock shock raises bond returns (negative correlation).

### 7.9.3 FEVD Interpretation

Forecast error variance decomposition shows which shocks drive uncertainty:

- **Own shocks dominate:** each variable's variance mostly from own innovations.
- **Cross-shocks matter:** e.g., bond shocks explain 20% of stock variance.
- **Horizon dependence:** short-run vs. long-run contributions differ.

## 7.10 SVAR Identification: Detailed Methods

### 7.10.1 Recursive (Cholesky)

Order variables so earlier ones affect later contemporaneously but not vice versa. Just-identified: $n(n-1)/2$ zero restrictions. Simple but ordering-dependent.

### 7.10.2 Short-Run Restrictions

Impose zeros in contemporaneous matrix $B_0$ based on economic theory. E.g., monetary policy doesn't respond to stock prices within the period.

### 7.10.3 Long-Run Restrictions

Restrict the long-run impact matrix $C$. E.g., Blanchard-Quah: demand shocks have no long-run effect on output.

### 7.10.4 Sign and Zero Restrictions

Baumeister-Hamilton (2015): combine sign restrictions (shock must move variables sensibly) with zero restrictions for robust identification. More robust than pure Cholesky.

### Worked example: SVAR for monetary policy

Variables: interest rate, inflation, output. Identify monetary policy shock via short-run restriction: interest rate responds to output/inflation with a lag (policy doesn't react contemporaneously). IRF shows rate hike reduces output/inflation over 4–8 quarters.

## 7.11 Large VAR and Dimension Reduction

For many variables ($n > 20$), standard VAR is infeasible. Solutions:

- **Factor-augmented VAR (FAVAR):** extract factors from large dataset, include in small VAR.
- **Bayesian VAR (BVAR):** Minnesota priors shrink coefficients — handles $n > T$.
- **Sparse VAR:** LASSO or adaptive LASSO selects predictors.
- **Panel VAR:** pool across units with fixed effects.

Covered in Chapter 16 (high-dimensional time series).

## 7.12 Financial Applications: Detailed Examples

### 7.12.1 Term Structure

VAR for yields of different maturities (2y, 5y, 10y, 30y). Cointegration via VECM: yields share common level factor. IRFs show how a long-rate shock propagates to short rates.

### 7.12.2 Sector Returns

VAR for sector index returns (tech, finance, energy, etc.). Lead-lag: tech leads finance; market factor affects all. FEVD shows market shock explains ~60% of sector variance.

### 7.12.3 Volatility Spillovers

VAR for realized volatilities across assets. Spillovers: VIX shock raises all volatilities; individual vol shocks have limited cross-effects.

### 7.12.4 Pairs Trading

VAR/VECM for cointegrated pairs — error-correction terms are the trading signal (Chapter 6).

## 7.13 Summary (Extended)

VAR models multivariate dynamics via lagged values; SVAR adds structural restrictions to identify causal shocks. IRFs trace shock propagation; FEVD attributes forecast variance. VAR is the workhorse for macro-finance and multivariate return modeling; VECM handles cointegration; high-dimensional extensions handle many assets.

## References

- Sims, C. A. (1980). Macroeconomics and reality. *Econometrica*, 48(1), 1–48.
- Lütkepohl, H. (2005). *New Introduction to Multiple Time Series Analysis*. Springer.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Christiano, L. J., Eichenbaum, M., & Evans, C. C. (1999). Monetary policy shocks: what have we learned? *Handbook of Macroeconomics*.
- Blanchard, O. J., & Quah, D. (1989). The dynamic effects of aggregate demand and supply disturbances. *American Economic Review*, 79(4), 655–673.
- Baumeister, C., & Hamilton, J. D. (2015). Sign restrictions, structural vector autoregressions, and useful macroeconomic models. *Journal of Economic Dynamics and Control*, 62, 1–16.
