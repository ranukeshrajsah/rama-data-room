---
title: "03.19 Stochastic Volatility Models: Heston, SABR, and Rough Volatility in Practice"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/19_STOCHASTIC_VOLATILITY_HESTON_SABR_ROUGH_VOL.md
document_type: document
last_reviewed: 2026-11-30
---
# 03.19 Stochastic Volatility Models: Heston, SABR, and Rough Volatility in Practice

## 1. Introduction

Stochastic volatility models treat volatility itself as a random process, capturing the **volatility smile/skew** that Black-Scholes cannot. This file covers the three workhorse models — **Heston** (affine stochastic vol), **SABR** (shifted lognormal stochastic alpha-beta-rho, the market standard for rates/FX vol), and **rough volatility** (rBergomi, rough Heston) — with calibration practice and numerical methods. Canonical references: Heston (1993); Hagan et al. (2002) *Managing Smile Risk*; Gatheral, Jaisson & Rosenbaum (2018).

## 2. The Heston Model

### 2.1 Dynamics

$$\frac{dS_t}{S_t} = r\,dt + \sqrt{v_t}\,dW_t^S, \qquad dv_t = \k(\theta - v_t)\,dt + \sigma\sqrt{v_t}\,dW_t^v$$

with $\text{Corr}(dW^S, dW^v) = \rho\,dt$. Parameters: $v_0$ (initial variance), $k$ (mean reversion), $\theta$ (long-run variance), $\sigma$ (vol-of-vol), $\rho$ (spot-vol correlation, typically $-0.7$ for equities).

### 2.2 Characteristic function and pricing

Heston is affine → the log-price characteristic function has closed form:

$$\phi(u; \tau) = \exp\left(C(u,\tau) + D(u,\tau) v_0 + iu \log S_0\right)$$

with $C, D$ solving Riccati equations. European option prices via Fourier inversion (Carr-Madan):

$$C(K) = e^{-rT}\int_0^\infty \text{Re}\left[e^{-iu k} \psi(u)\right] du$$

Calibration: minimize squared error between model and market implied vols across strikes/maturities — typically 5 parameters fit a full surface.

### 2.3 Limitations

- **Vol-of-vol too low**: Heston can't produce steep short-dated skew.
- **Single factor**: can't capture term structure of vol-of-vol.
- **Simulation**: exact simulation needs QE scheme (Andersen 2008) for large $\Delta t$.

## 3. SABR Model

### 3.1 Dynamics

$$dF_t = \alpha_t F_t^\beta dW_t^1, \qquad d\alpha_t = \nu \alpha_t dW_t^2, \qquad dW^1 dW^2 = \rho\,dt$$

Parameters: $\alpha$ (initial vol), $\beta$ (elasticity, 0–1), $\rho$ (correlation), $\nu$ (vol-of-vol). For $\beta = 1$ reduces to lognormal stochastic vol; $\beta = 0$ normal (Bachelier).

### 3.2 Hagan's implied volatility formula

Hagan et al. (2002) derived a closed-form approximation for implied normal/Bachelier vol:

$$\sigma_B(K,f) = \frac{\alpha \cdot z}{\chi(z)} \left[1 + \left(\frac{(1-\beta)^2}{24}\frac{\alpha^2}{f^{2-2\beta}} + \frac{\rho\beta\nu\alpha}{4 f^{1-\beta}} + \frac{2-3\rho^2}{24}\nu^2\right)T_{\text{ex}}\right]$$

where $z = \frac{\nu}{\alpha(1-\beta)} f^{1-\beta} \log(f/K)$ and $\chi(z) = \log\frac{\sqrt{1-2\rho z + z^2} + z - \rho}{1-\rho}$.

This formula is the **industry standard** for interpolating/extrapolating swaption and cap/floor vol surfaces — used daily on every rates and FX vol desk.

### 3.3 SABR arbitrage and extensions

The basic SABR formula can produce **butterfly arbitrage** (negative densities) for extreme parameters. Fixes: Hagan et al. (2014) revised formula, or full PDE/Monte Carlo pricing for exotic payoffs. Extensions: SABR-LIBOR (multi-factor), free-boundary SABR.

## 4. Rough Volatility

### 4.1 rBergomi

$$\frac{dS_t}{S_t} = \sqrt{v_t}\left(\rho\, dW_t + \sqrt{1-\rho^2}\, dW_t^\perp\right), \quad v_t = \xi_t \exp\left(\eta \tilde{W}_t^H - \frac{\eta^2}{2}t^{2H}\right)$$

with $H \approx 0.07$–$0.15$ calibrated to SPX. Reproduces power-law skew $\psi(\tau) \sim \tau^{H-1/2}$ and the observed roughness of log-volatility (variogram exponent $2H \approx 0.2$).

### 4.2 Rough Heston

Fractional CIR variance process preserves affine structure → semi-analytical Fourier pricing:

$$v_t = v_0 + \frac{1}{\Gamma(\alpha)}\int_0^t (t-s)^{\alpha-1}\kappa(\theta - v_s)ds + \frac{\sigma}{\Gamma(\alpha+\tfrac12)}\int_0^t (t-s)^{\alpha-1/2}\sqrt{v_s}\,dW_s$$

with $\alpha = H + 1/2 \approx 0.6$. Combines rough-vol empirics with tractable pricing — now standard for equity index exotics.

### 4.3 Calibration and simulation

- **rBergomi**: hybrid scheme (Bennedsen, Lunde, Pakkanen 2017) for Monte Carlo; FFT for characteristic function approximations.
- **Rough Heston**: fractional Riccati equation solved by Adams scheme; characteristic function via fractional calculus.

## 5. Practical Comparison

| Model | Params | Calibration | Exotic pricing | Market usage |
|---|---|---|---|---|
| Heston | 5 | Fast (FFT) | PDE/Fourier | Legacy equity exotics |
| SABR | 4 | Instant (formula) | Formula + MC | Rates/FX vol standard |
| rBergomi | 3–4 | Moderate | Hybrid MC | Equity index research |
| Rough Heston | 4 | Moderate | Fourier (fractional) | Equity index production |

## 6. Canonical References

- Heston, S. (1993). *A closed-form solution for options with stochastic volatility*, RFS.
- Hagan, P., et al. (2002). *Managing smile risk*, Wilmott.
- Hagan, P., et al. (2014). *Arbitrage free SABR*, Wilmott.
- Gatheral, J., Jaisson, T., Rosenbaum, M. (2018). *Volatility is rough*, Quantitative Finance.
- El Euch, O., Rosenbaum, M. (2019). *The characteristic function of rough Heston models*, Mathematical Finance.
- Andersen, L. (2008). *Simple and efficient simulation of the Heston stochastic volatility model*, JCF.
- Bayer, C., Friz, P., Gatheral, J. (2016). *Pricing under rough volatility*, Quantitative Finance.

## 7. Exercises

1. Calibrate Heston to a 5-point SPX vol surface. Report parameters and RMSE in vol points.
2. Use Hagan's SABR formula to compute implied vol for $f = 4\%$, $K = 3.5\%$, $\alpha = 20\%\sqrt{f}$, $\beta = 0.5$, $\rho = -0.3$, $\nu = 40\%$, $T = 1$y.
3. For rBergomi with $H = 0.1$, compute the predicted short-maturity skew exponent and compare to market.
4. Explain why rough Heston preserves affine structure and why this matters for pricing exotics.
