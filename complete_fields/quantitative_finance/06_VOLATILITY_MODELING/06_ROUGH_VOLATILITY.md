---
title: "Rough Volatility: Fractional Brownian Motion, Rough Heston, and the Rough Bergomi Model"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/06_ROUGH_VOLATILITY.md
document_type: document
last_reviewed: 2026-11-30
---
# Rough Volatility: Fractional Brownian Motion, Rough Heston, and the Rough Bergomi Model

## 1. Introduction

Classical stochastic volatility models — Heston, SABR, Bergomi — are built on Brownian motion, which has independent increments and a Hurst exponent $H = 1/2$. A remarkable empirical discovery of the 2010s is that equity index volatility behaves as if it were driven by a process with **Hurst exponent $H \approx 0.1$** — far below $1/2$ — meaning volatility has *rough* sample paths, much rougher than Brownian motion. This **rough volatility** paradigm, pioneered by Gatheral, Jaisson, and Rosenbaum (2018) and Bayer, Friz, and Gatheral (2016), resolves several puzzles of classical SV models: it reproduces the observed power-law decay of at-the-money implied variance skew ($\partial_k \sigma_{BS} \propto T^{H-1/2}$) and the term structure of volatility with essentially one parameter. This chapter develops the theory of fractional Brownian motion, the rough Heston model, and the rBergomi model, with calibration and pricing methods.

## 2. Fractional Brownian Motion

### 2.1 Definition

The **fractional Brownian motion** (fBm) $B^H = (B_t^H)_{t\ge0}$ with Hurst parameter $H \in (0,1)$ is the centered Gaussian process with $B_0^H = 0$ and covariance

$$
E[B_t^H B_s^H] = \frac12\bigl(t^{2H} + s^{2H} - |t-s|^{2H}\bigr).
$$

For $H = 1/2$ this is standard Brownian motion; $H > 1/2$ gives *persistent* (positively correlated) increments — long memory; $H < 1/2$ gives *anti-persistent* increments — roughness. The increments are stationary and self-similar: $B_{at}^H \overset{d}{=} a^H B_t^H$.

### 2.2 Properties

- **Non-Markovian for $H \ne 1/2$:** fBm is not a semimartingale for $H \ne 1/2$, so classical Itô calculus does not apply directly. For $H > 1/2$ pathwise Riemann–Stieltjes integration works; for $H < 1/2$ (our case of interest) one needs rough path theory or Malliavin calculus.
- **Hölder regularity:** fBm paths are $\alpha$-Hölder continuous for any $\alpha < H$. For $H = 0.1$, paths are extremely rough — nowhere differentiable, with infinite quadratic variation in the classical sense.
- **Quadratic variation:** for $H > 1/2$, $[B^H]_t = 0$; for $H < 1/2$, the quadratic variation is infinite. This is why fBm cannot be a price process directly (it would admit arbitrage), but it can drive volatility, which is not traded.

### 2.3 The fractional Ornstein–Uhlenbeck process

The mean-reverting version is

$$
dX_t = -\lambda X_t\,dt + \eta\,dB_t^H, \qquad X_0 = 0,
$$

with solution $X_t = \eta\int_0^t e^{-\lambda(t-s)}\,dB_s^H$. This is the building block of rough volatility models: $X_t$ represents the log-volatility deviation from its mean, driven by rough noise.

## 3. Evidence for Rough Volatility

### 3.1 The Gatheral–Jaisson–Rosenbaum analysis

Gatheral, Jaisson, and Rosenbaum (2018) estimated the Hurst exponent of log-volatility from high-frequency S&P 500 data using the **wavelet-based log-regression estimator**. The key idea: for a process $X_t$ with Hurst $H$, the wavelet coefficients at scale $j$ have variance $\propto 2^{-2jH}$, so regressing $\log(\text{wavelet variance})$ on $j$ gives an estimate of $H$. Applied to realized variance (a proxy for spot variance), they found $\hat H \approx 0.1$–$0.2$ across multiple equity indices and time periods — remarkably consistent and far below $1/2$.

### 3.2 The implied skew puzzle

In classical SV models (Heston, Bergomi), the at-the-money implied variance skew behaves as

$$
\partial_k \sigma_{BS}(k,T)\big|_{k=0} \sim c\,T^{-1/2} \quad \text{as } T\to0,
$$

which blows up too fast compared to market data, where the skew decays like $T^{H-1/2}$ with $H \approx 0.1$, i.e., $T^{-0.4}$ — slower than $T^{-1/2}$. Rough volatility models naturally produce this power law because the variance process has memory at short scales. This was the original motivation for the rough volatility paradigm.

### 3.3 Other evidence

- **Volatility autocorrelation:** realized variance autocorrelations decay hyperbolically (power law) rather than exponentially, consistent with long memory — but rough volatility with $H<1/2$ is *anti*-persistent at short scales while the variance itself can still exhibit long memory through the mean-reversion mechanism.
- **Microstructure:** the roughness of volatility is consistent with the observation that order flow and trading activity are themselves rough processes.

## 4. The Rough Heston Model

### 4.1 Fractional Riccati equation

El Euch and Rosenbaum (2019) introduced the **rough Heston** model by replacing the Brownian driver of Heston variance with fractional Brownian motion:

$$
dS_t = (r-q)S_t\,dt + \sqrt{v_t}S_t\,dW_t^1,
$$

$$
v_t = v_0 + \frac{1}{\Gamma(H+1/2)}\int_0^t (t-s)^{H-1/2}\kappa(\theta - v_s)\,ds + \frac{1}{\Gamma(H-1/2)}\int_0^t (t-s)^{H-3/2}\xi\sqrt{v_s}\,dW_s^2,
$$

where $H \in (0,1/2)$ is the roughness parameter and $\Gamma$ is the Gamma function. The variance process is a **fractional CIR** process: the drift and diffusion are convolved with power-law kernels, giving long memory and roughness simultaneously.

The characteristic function of $\log S_T$ is available in semi-explicit form via a **fractional Riccati equation**:

$$
\phi(u) = \exp\bigl(C(t,T,u) + D(t,T,u)\,v_t\bigr),
$$

where $D$ solves the fractional Riccati equation

$$
D(t,T,u) = \int_t^T K(T-s)\,F(u, D(s,T,u))\,ds,
$$

with $K$ the fractional kernel and $F$ the same function as in classical Heston. This equation is solved numerically by fixed-point iteration or Adams-type fractional ODE solvers — more expensive than classical Heston but still far cheaper than Monte Carlo.

### 4.2 Properties

- **Exact fit to short-end skew:** rough Heston with $H \approx 0.1$–$0.15$ reproduces the observed power-law decay of ATM skew across maturities with a single parameter.
- **Volatility of volatility:** the model can match both the level and the dynamics of volatility with fewer parameters than classical models.
- **Fractional kernel:** the memory kernel $(t-s)^{H-3/2}$ is singular at $s=t$, reflecting the roughness; the process is well-defined as a stochastic Volterra equation.

### 4.3 Calibration

Calibration proceeds by minimizing the squared difference between model and market implied variances across strikes and maturities, using the fractional Riccati solver for each evaluation. The parameter vector is $(v_0, \kappa, \theta, \xi, \rho, H)$ — six parameters, with $H$ typically fixed at $0.1$–$0.15$ or estimated. The model fits SPX surfaces remarkably well, especially at short maturities where classical models fail.

## 5. The Rough Bergomi Model

### 5.1 Forward variance formulation

Bayer, Friz, and Gatheral (2016) proposed the **rBergomi** model as a rough-volatility analog of the Bergomi forward-variance model. The forward variance curve $\xi_t(u)$ evolves as

$$
d\xi_t(u) = \xi_t(u)\,\eta\,(u-t)^{H-1/2}\,dW_t^2, \qquad d\langle W^1,W^2\rangle = \rho\,dt,
$$

where $H \in (0,1/2)$ is the Hurst parameter and $\eta$ is the vol-of-vol. The spot variance is $\xi_t(t) = v_t$, and the initial curve $\xi_0(u)$ is calibrated to the variance swap curve as in classical Bergomi.

The solution is explicit:

$$
\xi_t(u) = \xi_0(u)\exp\Bigl(\eta\int_0^t (u-s)^{H-1/2}\,dW_s^2 - \frac{\eta^2}{2}\int_0^t (u-s)^{2H-1}\,ds\Bigr),
$$

which is a **log-normal** process with correlated increments — the forward variance curve is a Gaussian process in log-space.

### 5.2 Option pricing

European option prices under rBergomi have no closed form, but there is a powerful **Markovian approximation**: the model can be approximated by a finite-dimensional Markovian system using the **affine Volterra** structure or by hybrid schemes. Bayer, Friz, and Gatheral (2019) developed a **quasi-Monte Carlo** scheme that exploits the Gaussian structure of the forward curve to achieve fast convergence. For a single option, the price is

$$
C = E^{\mathbb{Q}}\Bigl[e^{-rT}(S_T - K)^+\Bigr],
$$

computed by simulating the joint process $(S_t, \xi_t(\cdot))$. The spot follows

$$
dS_t = (r-q)S_t\,dt + \sqrt{\xi_t(t)}S_t\bigl(\sqrt{1-\rho^2}\,dW_t^1 + \rho\,dW_t^2\bigr),
$$

with $\xi_t(t)$ driven by $W_t^2$ as above.

### 5.3 Calibration

The rBergomi model has parameters $(\eta, \rho, H)$ plus the initial curve $\xi_0(u)$. Calibration typically fixes $H = 0.1$–$0.15$ and fits $(\eta, \rho)$ to the SPX surface, with $\xi_0$ fit to variance swaps. The model achieves excellent fit across all maturities, particularly at short maturities where classical models struggle.

## 6. Rough Heston vs rBergomi: Comparison

| Feature | Rough Heston | rBergomi |
|---|---|---|
| State variable | Spot variance $v_t$ (fractional CIR) | Forward variance curve $\xi_t(\cdot)$ |
| Markovian | No (Volterra) | No (infinite-dimensional) |
| Characteristic function | Fractional Riccati (semi-explicit) | No closed form |
| Pricing | Fourier via Riccati solver | Monte Carlo (QMC) |
| Calibration cost | Medium | High |
| Variance swaps | Approximate | Exact (by construction) |
| Short-end smile | Excellent | Excellent |
| Long-end behavior | Mean-reverting | Controlled by kernel |

Rough Heston is more tractable for European options (characteristic function available); rBergomi is more natural for volatility derivatives (exact variance curve fit). Both capture the key empirical features of rough volatility.

## 7. Fractional Brownian Motion in Finance: Broader Context

### 7.1 Comte–Renault long memory

Before the rough volatility paradigm, Comte and Renault (1998) proposed **long-memory GARCH** models where volatility has hyperbolically decaying autocorrelations — a discrete-time analog of fractional processes. The FIGARCH model (Chapter on GARCH) is the discrete-time version. Rough volatility provides a continuous-time foundation for these models.

### 7.2 Fractional Brownian motion as a driver

fBm can drive not only volatility but also interest rates (fractional Vasicek/CIR), rough paths in other assets, and rough volatility in multiple underlyings. The mathematical machinery — stochastic Volterra equations, rough path theory, Malliavin calculus for fBm — is an active research area.

### 7.3 Arbitrage considerations

fBm-driven price processes can admit arbitrage because fBm is not a semimartingale for $H<1/2$. However, when fBm drives *volatility* (not price), the price process remains a semimartingale (it's a stochastic integral with respect to Brownian motion), so no arbitrage arises. This is why rough volatility is viable while rough *price* models are not.

## 8. Numerical Methods for Rough Volatility

### 8.1 Hybrid scheme for Volterra processes

Simulating fractional processes requires care because the kernel is singular. The **hybrid scheme** (Bennedsen, Lunde, Pakkanen 2017) combines exact simulation on a fine grid near the singularity with a power-law approximation on coarser grids, achieving $O(n^{-H})$ weak convergence. For rBergomi, this is the standard simulation method.

### 8.2 Fractional Riccati solver

For rough Heston, the fractional Riccati equation is solved by discretizing the Volterra integral equation on a grid and iterating. The kernel $(t-s)^{H-3/2}$ is singular but integrable; the discretization must handle the singularity carefully (e.g., by using the exact integral over each subinterval rather than a point approximation).

### 8.3 Quasi-Monte Carlo

For rBergomi, the forward variance curve is log-Gaussian, so the joint distribution of $(S_T, \int_0^T \xi_t(t)dt)$ can be simulated efficiently. QMC methods (Sobol sequences) exploit the low effective dimension of the problem, achieving fast convergence for option prices.

## 9. Worked Examples

### 9.1 Wavelet estimation of H

For daily realized variance of SPX over 2008–2018, compute wavelet coefficients at scales $j = 1,\dots,10$ using a Daubechies wavelet with sufficient vanishing moments. Regress $\log(E|d_j|^2)$ on $j$; the slope is $-2H\ln 2$. Typical estimates: $H \approx 0.10$–$0.15$, with $R^2 > 0.95$ — strong evidence for roughness.

### 9.2 rBergomi calibration to SPX

Calibrate rBergomi to SPX options with maturities 1 week to 1 year. Fix $H = 0.12$, fit $\eta \approx 1.5$, $\rho \approx -0.7$, and the initial curve $\xi_0(u)$ to variance swaps. The model reproduces the ATM skew across all maturities to within 0.5 vol points — far better than Heston, which is off by 2–3 vol points at short maturities.

### 9.3 Rough Heston fractional Riccati

Solve the fractional Riccati equation for $H = 0.1$, $\kappa = 2$, $\theta = 0.04$, $\xi = 0.3$, $\rho = -0.7$, $v_0 = 0.04$, $T = 0.25$. The characteristic function is computed by iterating the Volterra equation on a grid of 100 time steps. The resulting ATM call price implies vol $\approx 22\%$, with 25-delta put at $\approx 26\%$ — a steeper short-end skew than classical Heston.

## 10. Summary

Rough volatility is a paradigm shift in volatility modeling: it replaces Brownian drivers with fractional Brownian motion ($H \approx 0.1$), naturally reproducing the power-law decay of implied skew and the hyperbolic decay of volatility autocorrelations. The rough Heston and rBergomi models provide tractable (if computationally demanding) frameworks for pricing and calibration. The paradigm has become the state of the art for equity index volatility, though it introduces new mathematical challenges (non-semimartingale drivers, Volterra equations, rough path theory) that are active areas of research.

## 11. References

- Bayer, C., Friz, P., & Gatheral, J. (2016). "Pricing under Rough Volatility." *Quantitative Finance* 16(6), 887–904.
- Bayer, C., Friz, P., & Gatheral, J. (2019). "Risk-neutral Pricing of VIX Futures." *Mathematical Finance* 29(2), 405–428.
- Bennedsen, M., Lunde, A., & Pakkanen, M. S. (2017). "Decoupling the Short- and Long-Term Behavior of Stochastic Volatility." *Journal of Financial Econometrics* 15(4), 649–673.
- Comte, F., & Renault, E. (1998). "Long Memory in Continuous-Time Stochastic Volatility Models." *Mathematical Finance* 8(4), 291–323.
- El Euch, O., & Rosenbaum, M. (2019). "Perfect Hedging in Rough Heston Models." *Annals of Applied Probability* 29(6), 3776–3819.
- Gatheral, J., Jaisson, T., & Rosenbaum, M. (2018). "Volatility is Rough." *Quantitative Finance* 18(6), 933–949.
- Nualart, D., & Rascanu, A. (2002). "Differential Equations Driven by Fractional Brownian Motion." *Collectanea Mathematica* 53(3), 55–81.
- Rosenbaum, M., & El Euch, O. (2019). "Rough Heston: The Volatility Index and the Forecasting of Volatility." *International Journal of Theoretical and Applied Finance* 22(2), 1950004.
