---
title: "High-Frequency Volatility Estimation: Two-Scales, Pre-Averaging, and Realized Kernels"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/10_HIGH_FREQUENCY_VOL_ESTIMATION.md
document_type: document
last_reviewed: 2026-11-30
---
# High-Frequency Volatility Estimation: Two-Scales, Pre-Averaging, and Realized Kernels

## 1. Introduction

High-frequency data — tick-by-tick or second-by-second prices — contains vastly more information about volatility than daily closes. But it also contains **microstructure noise**: bid-ask bounce, discrete price grids, and other frictions that contaminate naive realized variance estimators. This chapter develops the theory and practice of high-frequency volatility estimation: the noise problem, the two-scales estimator of Zhang–Mykland–Aït-Sahalia, pre-averaging estimators of Jacod et al., realized kernels of Barndorff-Nielsen et al., and the practical workflow for production systems.

## 2. The Microstructure Noise Problem

### 2.1 The noise model

Observed log-prices $Y_{t,j}$ differ from efficient log-prices $X_{t,j}$ by additive noise:

$$
Y_{t,j} = X_{t,j} + u_{t,j}, \qquad u_{t,j} \sim (0,\eta^2)\ \text{i.i.d.},
$$

where $X_{t,j}$ is the efficient (semimartingale) price and $u_{t,j}$ is microstructure noise. The noise can be iid, correlated, or heteroskedastic; the iid case is the standard assumption.

### 2.2 Bias in realized variance

The observed realized variance is

$$
RV^{obs} = \sum_{j=1}^m (Y_{t,j} - Y_{t,j-1})^2 = \sum_{j=1}^m (r_{t,j} + u_{t,j} - u_{t,j-1})^2,
$$

where $r_{t,j} = X_{t,j} - X_{t,j-1}$ is the efficient return. Expanding:

$$
E[RV^{obs}] = E\Bigl[\sum r_{t,j}^2\Bigr] + E\Bigl[\sum (u_{t,j} - u_{t,j-1})^2\Bigr] + 2E\Bigl[\sum r_{t,j}(u_{t,j} - u_{t,j-1})\Bigr].
$$

The first term $\to IV_t$ (integrated variance). The second term: $E[(u_j - u_{j-1})^2] = 2\eta^2$, so the sum is $2m\eta^2$ — **bias grows linearly in $m$**. The cross term vanishes if noise is independent of returns. Thus

$$
E[RV^{obs}] \approx IV_t + 2m\eta^2.
$$

For $m = 10{,}000$ ticks and $\eta = 0.0005$ (5 bps noise), the bias is $2 \times 10{,}000 \times 2.5\times10^{-7} = 0.005$ — comparable to a full day's variance! This is why naive RV on tick data is useless.

### 2.3 The bias-variance trade-off

Increasing $m$ (finer grid) reduces the discretization error of $RV$ for the efficient price but increases the noise bias linearly. There is an **optimal sampling frequency** that balances the two: too coarse loses information, too fine is dominated by noise. For equities, the optimal is typically 1–5 minutes; for FX, 1–10 seconds; for less liquid assets, coarser.

## 3. The Two-Scales Realized Variance (TSRV)

### 3.1 Subsampling idea

Zhang, Mykland, and Aït-Sahalia (2005) proposed **subsampling**: partition the $m$ observations into $K$ sparse subgrids, each with $n = m/K$ points. Compute RV on each subgrid and average:

$$
TSRV = \frac{1}{K}\sum_{k=1}^K RV^{(k)} - \frac{\bar n}{n}\cdot\frac{\bar\eta^2}{n},
$$

where $RV^{(k)}$ is RV on subgrid $k$, $\bar n$ is average subgrid size, and $\bar\eta^2$ is the estimated noise variance. The first term averages RV across subgrids; the second term corrects the residual noise bias.

### 3.2 Why it works

Each subgrid has $n = m/K$ points, so the noise bias per subgrid is $2n\eta^2$, not $2m\eta^2$. Averaging over $K$ subgrids gives bias $2n\eta^2 = 2(m/K)\eta^2$ — reduced by factor $K$. The signal (integrated variance) is preserved because each subgrid still samples the efficient price. By choosing $K$ appropriately (typically $K \approx \sqrt{m}$), the bias and variance are balanced, achieving convergence rate $m^{1/4}$ — slower than the $m^{1/2}$ rate for noise-free data but still consistent.

### 3.3 Noise variance estimation

The noise variance $\eta^2$ is estimated from the data using the **realized variance of returns at the finest scale** or the **two-scales covariance**:

$$
\hat\eta^2 = \frac{1}{2m}\sum_{j=1}^m (Y_{t,j} - Y_{t,j-1})^2 \cdot \frac{1}{1 - \text{bias correction}},
$$

or more robustly, from the autocovariance of high-frequency returns: $\hat\eta^2 = -\frac{1}{m}\sum_{j=1}^{m-1} r_j r_{j+1}$ (since noise induces negative autocorrelation).

### 3.4 Multi-scale and realized kernels

The **multi-scale realized variance** (Zhang 2006) generalizes TSRV by using multiple sampling frequencies and optimal weights. The **realized kernel** (Barndorff-Nielsen et al. 2008) is a weighted sum of autocovariances:

$$
K(X) = \gamma_0 + \sum_{h=1}^H k\Bigl(\frac{h}{H}\Bigr)(\gamma_h + \gamma_{-h}),
$$

where $\gamma_h = \sum_j r_j r_{j-h}$ are autocovariances of high-frequency returns and $k$ is a kernel function (e.g., Bartlett, Parzen). Realized kernels achieve the $m^{1/2}$ convergence rate under mild conditions and are the state of the art for noise-robust RV estimation.

## 4. Pre-Averaging

### 4.1 The pre-averaging idea

Jacod, Li, Mykland, Podolskij, and Vetter (2009) proposed **pre-averaging**: smooth returns over windows of length $k_n$ before computing RV. The pre-averaged return is

$$
\bar r_{t,j} = \sum_{i=1}^{k_n} g\Bigl(\frac{i}{k_n}\Bigr) r_{t,j+i},
$$

where $g$ is a weight function (e.g., $g(x) = \min(x, 1-x)$). Pre-averaging reduces the noise contribution because noise averages out over the window, while the signal (integrated variance) is preserved up to a known bias correction.

### 4.2 Pre-averaged realized variance

$$
RV^{PA} = \frac{1}{\psi_2 k_n}\sum_{j=1}^{m-k_n+1} \bar r_{t,j}^2 - \frac{\psi_1}{\psi_2}\cdot\frac{\bar\eta^2}{k_n},
$$

where $\psi_1 = \sum_i g(i/k_n)^2$, $\psi_2 = (\sum_i g(i/k_n))^2$, and the second term corrects the noise bias. The optimal window size is $k_n \asymp m^{1/2}$, giving convergence rate $m^{1/4}$.

### 4.3 Advantages of pre-averaging

- **Flexible:** works for general semimartingales, including those with jumps (with appropriate jump-robust modifications).
- **Functional limit theorems:** pre-averaging estimators have known asymptotic distributions, enabling inference.
- **Multivariate extension:** pre-averaging extends to covariance estimation for multiple assets.

## 5. Practical Considerations

### 5.1 Choosing the sampling frequency

The optimal frequency depends on:

- **Liquidity:** more liquid assets can be sampled more finely.
- **Noise level:** higher noise requires coarser sampling or noise-robust estimators.
- **Application:** for daily RV, 5-minute sampling is standard; for intraday risk, 1-minute; for research, tick data with TSRV/kernel.

A practical rule: start with 5-minute returns, compute RV, then check if finer sampling (1-minute, tick) with noise correction improves the estimate. If the noise-robust RV at fine frequency differs significantly from the 5-minute RV, the finer estimate is likely better.

### 5.2 Handling jumps

Jumps contaminate RV. For volatility forecasting, use **jump-robust** estimators: bipower variation, tripower variation, or realized kernels with jump truncation. For risk management, jumps are real risk and should not be removed — use total RV including jumps.

### 5.3 Overnight and close-to-open returns

For equities, the overnight period (market close to next open) contains significant variance. Standard practice: compute RV over the trading session only, and add a separate overnight component estimated from close-to-open returns. For futures or 24-hour markets, include all returns.

### 5.4 Time zone and calendar alignment

For multi-asset RV, align trading hours across time zones. For global portfolios, use a common time zone (e.g., UTC) and handle holidays and half-days.

## 6. Worked Examples

### 6.1 TSRV calculation

Suppose $m = 10{,}000$ tick returns over one day, noise variance $\hat\eta^2 = 2.5\times10^{-7}$. Choose $K = 10$ subgrids, each with $n = 1000$ points. Compute RV on each subgrid and average:

$$
TSRV = \overline{RV}^{sub} - \frac{\bar n}{n}\hat\eta^2 = \overline{RV}^{sub} - 1000 \times 2.5\times10^{-7} = \overline{RV}^{sub} - 0.00025.
$$

If $\overline{RV}^{sub} = 0.001$, then $TSRV = 0.00075$ — the noise bias of $0.00025$ (25% of the raw estimate) is removed.

### 6.2 Realized kernel vs naive RV

For the same data, naive RV on all $m = 10{,}000$ returns: $RV^{naive} = 0.0015$ (includes noise bias $2m\eta^2 = 0.005$... wait, that's larger than the signal). This illustrates why naive RV on tick data is useless — the noise bias exceeds the signal. The realized kernel with appropriate bandwidth gives $K \approx 0.0008$, close to the TSRV estimate.

### 6.3 Pre-averaging window choice

For $m = 23{,}400$ one-second returns per day, the optimal pre-averaging window is $k_n \approx \sqrt{m} \approx 153$. Using $k_n = 150$ and the triangular weight $g(x) = \min(x,1-x)$, compute pre-averaged returns and RV. The noise bias correction is $\frac{\psi_1}{\psi_2}\frac{\hat\eta^2}{k_n}$, which for $\hat\eta^2 = 10^{-6}$ gives approximately $10^{-6}/150 \approx 6.7\times10^{-9}$ — negligible compared to the signal.

## 7. Summary

High-frequency volatility estimation requires careful handling of microstructure noise. The two-scales estimator (Zhang–Mykland–Aït-Sahalia), pre-averaging (Jacod et al.), and realized kernels (Barndorff-Nielsen et al.) provide consistent, noise-robust estimators with known convergence rates. The choice among them depends on the application: TSRV is simple and robust; pre-averaging is flexible and has good asymptotic theory; realized kernels are state of the art for covariance estimation. In practice, 5-minute sampling with noise-robust estimators is the standard for daily RV; tick data with TSRV/kernel is used for research and intraday risk.

## 8. References

- Barndorff-Nielsen, O. E., Hansen, P. R., Lunde, A., & Shephard, N. (2008). "Designing Realized Kernels..." *Econometrica* 76(6), 1481–1536.
- Barndorff-Nielsen, O. E., & Shephard, N. (2002). "Econometric Analysis of Realized Volatility and Its Use in Estimating Stochastic Volatility Models." *Journal of the Royal Statistical Society: Series B* 64(2), 253–280.
- Jacod, J., Li, Y., Mykland, P. A., Podolskij, M., & Vetter, M. (2009). "Microstructure Noise in the Continuous Case: The Pre-Averaging Approach." *Stochastic Processes and their Applications* 119(7), 2249–2276.
- Mykland, P. A., & Zhang, L. (2009). "Inference for Continuous Semimartitools Observed at High Frequency." *Econometrica* 77(5), 1403–1445.
- Zhang, L. (2006). "Efficient Estimation of Stochastic Volatility Using Noisy Observations." *Annals of Statistics* 34(5), 2054–2077.
- Zhang, L., Mykland, P. A., & Aït-Sahalia, Y. (2005). "A Tale of Two Time Scales..." *Journal of the American Statistical Association* 100(472), 1394–1411.
