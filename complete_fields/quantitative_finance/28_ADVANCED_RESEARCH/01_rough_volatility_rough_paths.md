---
title: "01 — Rough Volatility and Rough Paths in Financial Mathematics"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/01_rough_volatility_rough_paths.md
document_type: document
last_reviewed: 2026-11-30
---
# 01 — Rough Volatility and Rough Paths in Financial Mathematics

## 1.1 Why Rough Volatility?

Classical stochastic volatility models (Heston 1993, SABR) assume volatility follows a diffusion driven by Brownian motion, which implies that log-volatility has finite $p$-variation for all $p > 0$ and that volatility paths are, in a sense, smooth at small scales. Empirically, however, the **roughness** of log-volatility estimated from high-frequency data clusters around $H \approx 0.1$–$0.15$ — far below the Brownian value $H = 0.5$ and below the threshold $H = 1/2$ that separates "rough" from "smooth" paths.

Gatheral, Jaisson, and Rosenbaum (2018, *Quantitative Finance*) established this empirically: using realized volatility over windows of length $\Delta$, they showed

$$\mathbb{E}\left[|\log \sigma_{t+\Delta} - \log \sigma_t|^p\right] \propto \Delta^{pH}, \qquad \hat H \approx 0.1\text{–}0.15$$

across equity indices, FX, and rates. The same team showed that this is consistent with a **fractional Brownian motion** (fBm) driver with Hurst exponent $H \approx 0.1$.

## 1.2 Rough Paths: The Mathematical Foundation

**Rough paths theory** (Lyons 1998; Friz–Hairer 2014, *A Course on Rough Paths*) provides the calculus for integrating against paths rougher than Brownian motion. For $H \le 1/2$, the usual Riemann–Stieltjes integral fails; the **iterated integrals** (signature) must be postulated or estimated.

The **signature** of a path $X: [0,T] \to \mathbb{R}^d$ is the collection of iterated integrals

$$\mathbf{X}_{s,t} = \left(1, \int_{s<u_1<t} dX_{u_1}, \int_{s<u_1<u_2<t} dX_{u_1} \otimes dX_{u_2}, \ldots\right) \in T((\mathbb{R}^d)),$$

living in the **tensor algebra**. Lyons' universal approximation theorem says the signature uniquely characterizes the path (up to tree-like equivalence) and that any continuous functional of the path can be approximated by a linear functional of its signature truncated at some level.

For $H > 1/4$, rough paths are well-defined via Gaussian rough paths theory (Coutin–Qian 2002; Friz–Hairer). For $H \in (0, 1/4]$ the theory becomes delicate — relevant because equity volatility roughness $H \approx 0.1$ sits in this regime, which is why **rough volatility models need special treatment** (e.g., hybrid schemes, regularization).

## 1.3 The Rough Bergomi Model

The canonical rough volatility model is **rBergomi** (Bayer–Friz–Gatheral 2016):

$$S_t = S_0 \exp\left(\eta \tilde W_t - \frac{\eta^2}{2} t - \frac{\eta^2}{2}\alpha t^{2H}\right), \qquad \tilde W_t = \sqrt{2H}\int_0^t (t-s)^{H-1/2} dW_s,$$

with forward variance curve

$$\xi_t(u) = \xi_0(u) \mathcal{E}\left(\eta \tilde W_u\right)(t),$$

where $\mathcal{E}$ is the Wick exponential and $\tilde W$ is a fractional Brownian motion with Hurst $H$. The variance process is

$$v_t = \xi_t(t) = \xi_0(t)\, \mathcal{E}(\eta \tilde W)_t.$$

Key features:

1. **Fewer parameters than Heston** but richer dynamics: one $H$, one $\eta$, one initial curve $\xi_0(\cdot)$.
2. **Volatility of volatility is scale-free:** log-volatility increments scale like $\Delta^H$, reproducing the empirical scaling.
3. **Skew dynamics:** the model reproduces the **leverage effect** — the correlation between spot and volatility is negative for equities because of the structure of the Volterra kernel (see Abi Jaber–El Euch–Gatheral 2019).

The **Volterra–Heston** model (Abi Jaber–El Euch–Gatheral 2019) is the rough analogue of Heston:

$$v_t = v_0 + \frac{1}{\Gamma(\alpha)}\int_0^t (t-s)^{\alpha-1}\left(\kappa(\theta - v_s)ds + \sigma\sqrt{v_s}dW_s\right),$$

with $\alpha = H + 1/2 \in (1/2, 1)$. This nests rough Heston and admits a **fractional Riccati equation** for the characteristic function — the key to Fourier pricing.

## 1.4 Pricing and Simulation

### 1.4.1 Characteristic function and Fourier methods

For Volterra models, the log-price characteristic function has the form

$$\mathbb{E}[e^{iu\log S_T}] = \exp\left(\psi(u; T)\right),$$

where $\psi$ solves a **fractional Riccati equation**:

$$D^{\alpha} \psi(u,t) = F(u, \psi(u,t)),$$

with $D^\alpha$ the Caputo fractional derivative. This is solved numerically by quadrature on a grid — typically fast enough for calibration (minutes per surface).

### 1.4.2 Simulation: hybrid scheme

Direct simulation of fBm at fine time steps is expensive and biased. The **hybrid scheme** (Bennedsen–Lunde–Pakkanen 2017) simulates the Volterra kernel convolution using a mixture of exact fractional Gaussian noise on coarse steps and a correction for the fine-scale part. It achieves $O(\Delta^{H+1/2})$ weak convergence with far fewer steps than Euler–Maruyama.

A practical implementation:

```
# Pseudocode for rBergomi Monte Carlo (N paths, M steps)
for path in range(N):
    W = simulate_brownian(M)         # dW
    Wf = fractional_gaussian_noise(W, H)   # fBm via circulant embedding or Davies-Harte
    for t in range(M):
        xi_t = xi0(t) * exp(eta * Wf[t] - 0.5 * eta^2 * t^(2H))
        logS[t+1] = logS[t] + -0.5*xi_t*dt + sqrt(xi_t*dt)*z
```

### 1.4.3 Calibration

Calibration to the SPX surface uses the characteristic function and a Levenberg–Marquardt or Adam optimizer on implied vols. Typical results: $H \approx 0.07$–$0.15$, $\eta \approx 1.5$–$2.5$, $\rho \approx -0.7$ for SPX. The model reproduces the **term structure of ATM skew** (skew ∝ $T^{H-1/2}$ — steep at short maturities, flattening at long) and the **skew-smile dynamics** better than Heston.

## 1.5 Why Roughness Matters for Quants

1. **Short-maturity options:** rough models produce the correct steepness of short-dated skew, which is where most option volume is.
2. **Volatility forecasting:** the fBm driver gives volatility clustering with the right autocorrelation decay — log-vol autocorrelation decays like $k^{2H-2}$, matching data.
3. **Hedging:** delta-hedging under rough vol differs from Heston because the volatility process is not Markovian — hedges must account for the entire history (the "memory" of the path).
4. **Risk:** expected shortfall and VaR under rough vol are fatter-tailed than Heston at short horizons, affecting intraday risk.

## 1.6 Open Problems

- **Joint calibration to SPX and VIX:** the rough Bergomi model calibrates SPX well but struggles with VIX futures and the VIX smile simultaneously. Rough models for VIX itself are an active area (e.g., Abi Jaber–Cuchiero–Larsson–Pulido 2019).
- **Rough volatility for rates:** extension to the yield curve (rough HJM) is underdeveloped.
- **Microstructure foundation:** why is volatility rough? The leading hypothesis is that order flow and liquidity provision operate on multiple time scales, producing long-memory in volatility (Gatheral–Jaisson 2014). A fully satisfactory microfoundation is lacking.
- **Estimation at ultra-high frequency:** realized kernels and pre-averaging are needed to estimate $H$ robustly from tick data.

## 1.7 References

- Gatheral, J., Jaisson, T., and Rosenbaum, M. (2018), "Volatility Is Rough," *Quantitative Finance* 18(6).
- Bayer, C., Friz, P., and Gatheral, J. (2016), "Pricing Under Rough Volatility," *Quantitative Finance* 16(6).
- Abi Jaber, E., El Euch, O., and Gatheral, J. (2019), "Multifactor Approximation of Rough Volatility Models," *SIAM J. Financial Mathematics* 10(2).
- Friz, P. and Hairer, M. (2014), *A Course on Rough Paths*, Springer.
- Bennedsen, M., Lunde, A., and Pakkanen, M. (2017), "Hybrid Scheme for Fractional Stochastic Volatility," *Mathematics and Computers in Simulation* 131.
- Lyons, T. (1998), "Differential Equations Driven by Rough Signals," *Rev. Mat. Iberoamericana* 14(2).
- Cont, R. and Das, P. (2022), "Rough Volatility: Fact or Fiction?" *Risk.net*.
