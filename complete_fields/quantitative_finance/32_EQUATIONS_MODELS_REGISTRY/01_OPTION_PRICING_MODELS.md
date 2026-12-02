---
title: "Equations and Models Registry — Option Pricing Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/01_OPTION_PRICING_MODELS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Every major option-pricing model in the corpus, with formula, assumptions, calibration notes, and canonical reference."
---
# Equations and Models Registry — Option Pricing Models

**Status:** Deep
**Scope:** Every major option-pricing model in the corpus, with formula, assumptions, calibration notes, and canonical reference.

This file expands §3 of `00_MASTER_REGISTRY.md` with additional detail: calibration procedures, characteristic functions, Greeks, and known empirical performance.

---







## 1. Black–Scholes–Merton (BSM)

### 1.1 Governing Equation

Under risk-neutral measure $\mathbb{Q}$:
$$dS_t = (r - q)S_t dt + \sigma S_t dW_t$$

European call:
$$C = S_0 e^{-qT} N(d_1) - Ke^{-rT}N(d_2)$$
$$d_1 = \frac{\ln(S_0/K) + (r - q + \sigma^2/2)T}{\sigma\sqrt{T}}, \quad d_2 = d_1 - \sigma\sqrt{T}$$

Put via put–call parity: $P = C - S_0 e^{-qT} + Ke^{-rT}$.

### 1.2 Greeks

$$\Delta = e^{-qT}N(d_1), \quad \Gamma = \frac{e^{-qT}n(d_1)}{S_0\sigma\sqrt{T}}, \quad \Theta = -\frac{S_0 e^{-qT} n(d_1)\sigma}{2\sqrt{T}} - qS_0 e^{-qT}N(d_1) - rKe^{-rT}N(d_2)$$
$$\mathcal{V} = \frac{S_0 e^{-qT} n(d_1)\sqrt{T}}{\sigma}, \quad \rho = -Ke^{-rT}T N(d_2)$$

### 1.3 Extensions

- **Discrete dividends:** subtract PV of dividends from $S_0$.
- **Garman–Kohlhagen (FX):** replace $r$ with domestic rate $r_d$, subtract foreign rate $r_f$ from drift: $d_1 = \frac{\ln(S_0/K) + (r_d - r_f + \sigma^2/2)T}{\sigma\sqrt{T}}$.
- **Black-76 (futures options):** $C = e^{-rT}[F N(d_1) - KN(d_2)]$ with $d_1 = \frac{\ln(F/K) + \sigma^2 T/2}{\sigma\sqrt{T}}$.

### 1.4 Calibration

Implied volatility inversion: given market price $C_{mkt}$, solve $\sigma$ s.t. $C_{BS}(\sigma) = C_{mkt}$ via Newton–Raphson or Brent's method.

### 1.5 Limitations

- Constant volatility contradicts the volatility smile/skew.
- No jumps; underestimates short-dated OTM options.
- European exercise only; American requires numerical methods.

### 1.6 Canonical Reference

Black and Scholes (1973); Merton (1973); Hull (2018), *Options, Futures, and Other Derivatives*.

---

## 2. Heston Stochastic Volatility

### 2.1 Model

$$dS_t = r S_t dt + \sqrt{v_t} S_t dW_t^S$$
$$dv_t = \kappa(\theta - v_t)dt + \sigma_v\sqrt{v_t}dW_t^v$$
$$dW_t^S dW_t^v = \rho\,dt$$

Parameters: $\kappa$ mean-reversion speed, $\theta$ long-run variance, $\sigma_v$ vol-of-vol, $\rho$ correlation, $v_0$ initial variance.

### 2.2 Characteristic Function

Log-price $x = \ln S_T$ has characteristic function:
$$\phi(u) = E[e^{iu x}] = \exp(C(u,T) + D(u,T)v_0 + iu\ln S_0 + iu rT)$$
where
$$D = \frac{\kappa - \rho\sigma_v iu - d}{\sigma_v^2}\cdot\frac{1 - e^{-dT}}{1 - g e^{-dT}}, \quad g = \frac{\kappa - \rho\sigma_v iu - d}{\kappa - \rho\sigma_v iu + d}$$
$$d = \sqrt{(\rho\sigma_v iu - \kappa)^2 - \sigma_v^2(-iu - u^2)}$$
$$C = \frac{\kappa\theta}{\sigma_v^2}\left[(\kappa - \rho\sigma_v iu - d)T - 2\ln\left(\frac{1 - ge^{-dT}}{1-g}\right)\right]$$

### 2.3 Pricing

Call price via Fourier inversion (Heston 1993; Gatheral 2006):
$$C = S_0 P_1 - Ke^{-rT}P_2$$
$$P_j = \frac{1}{2} + \frac{1}{\pi}\int_0^\infty \mathrm{Re}\left(\frac{e^{-iu\ln K}\phi_j(u)}{iu}\right)du$$

### 2.4 Calibration

Minimize sum of squared implied-vol errors across strikes/maturities:
$$\min_{\Theta} \sum_{i,j} w_{ij} (\sigma_{model}(K_i,T_j) - \sigma_{mkt}(K_i,T_j))^2$$

Typical issues: Feller condition violation; multiple local minima; slow convergence in FFT.

### 2.5 Greeks

Computed via finite differences or automatic differentiation (e.g., `QuantLib` `HestonModel` with `AnalyticHestonEngine`).

### 2.6 Limitations

- Pure Heston has limited smile dynamics for exotics.
- Calibration can be unstable for short maturities.
- Variance process can hit zero (absorbing boundary).

### 2.7 Canonical Reference

Heston (1993); Gatheral (2006); Andersen and Piterbarg (2010).

---

## 3. Merton Jump-Diffusion

### 3.1 Model

$$\frac{dS_t}{S_t} = (r - \lambda k)dt + \sigma dW_t + (e^J - 1)dN_t$$
where $J \sim N(\mu_J, \sigma_J^2)$, $k = e^{\mu_J + \sigma_J^2/2} - 1$.

### 3.2 Characteristic Function

$$\phi(u) = \exp\left(iu(\ln S_0 + (r-\lambda k)T) - \frac{1}{2}\sigma^2 u^2 T + \lambda T(e^{iu\mu_J - u^2\sigma_J^2/2} - 1 - iu k)\right)$$

### 3.3 Pricing

Merton's series: condition on number of jumps $n$, price is Black–Scholes with adjusted parameters:
$$\sigma_n^2 = \sigma^2 + \frac{n\sigma_J^2}{T}, \quad r_n = r - \lambda k + \frac{n\ln(1+k)}{T}$$
$$C = \sum_{n=0}^{\infty} \frac{e^{-\lambda'T} (\lambda'T)^n}{n!} C_{BS}(S_0, K, T, r_n, \sigma_n)$$
where $\lambda' = \lambda(1+k)$.

### 3.4 When to Use

- Short-dated options with large skew.
- Earnings/event risk.
- Crash insurance pricing.

### 3.5 Canonical Reference

Merton (1976); Kou (2002), "A Jump-Diffusion Model for Option Pricing," *Management Science* 48(8), 1086–1101.

---

## 4. Local Volatility (Dupire)

### 4.1 Forward Equation

Given call prices $C(K,T)$, local variance:
$$\sigma_{loc}^2(K,T) = \frac{\partial_T C + (r-q)K\partial_K C + qC}{\frac{1}{2}K^2 \partial_{KK}C}$$

### 4.2 Calibration

1. Interpolate market implied vols to a dense $(K,T)$ grid.
2. Convert to prices via Black–Scholes.
3. Compute derivatives via finite differences.
4. Solve Dupire PDE forward in $T$ for exotic payoffs.

### 4.3 Smile Dynamics

Local vol produces "sticky strike" behavior; forward smile dynamics are wrong for forward-starting options. See Bergomi (2005), "How Could the Smile Be Dynamics?"

### 4.4 Canonical Reference

Dupire (1994); Gatheral (2006); Lipton (2002).

---

## 5. Stochastic Local Volatility (SLV)

### 5.1 Model

$$\frac{dS_t}{S_t} = r dt + \sqrt{v_t} L(S_t,t) dW_t^S, \quad dv_t = \kappa(\theta - v_t)dt + \sigma_v\sqrt{v_t}dW_t^v$$

$L(S,t)$ is calibrated so that marginal distributions match market European prices at each maturity.

### 5.2 Calibration

Typically via Fokker–Planck forward PDE or particle method (Guyon and Henry-Labordère 2012). The leverage function $L$ is updated iteratively.

### 5.3 When to Use

- Exotic options requiring both correct vanilla prices and realistic smile dynamics.
- Barrier options, lookbacks, cliquets.

### 5.4 Canonical Reference

Guyon and Henry-Labordère (2012), "Being Particular About Calibration"; Lipton (2002); Clark (2011).

---

## 6. SABR Model

### 6.1 Model

$$dF_t = \alpha_t F_t^\beta dW_t^1, \quad d\alpha_t = \nu\alpha_t dW_t^2, \quad dW^1 dW^2 = \rho dt$$

Parameters: $\alpha$ initial vol, $\beta$ CEV exponent, $\nu$ vol-of-vol, $\rho$ correlation.

### 6.2 Implied Volatility Approximation

Hagan et al. (2002) formula (see `00_MASTER_REGISTRY.md` §3.6). Also given by Hagan et al. (2014) "Arbitrage-Free SABR" for arbitrage-free version.

### 6.3 Calibration

- ATM: $\alpha$ from ATM vol; $\rho$ from skew; $\nu$ from smile curvature; $\beta$ fixed or fitted.
- For each expiry, fit $\alpha, \rho, \nu$ with $\beta$ global.

### 6.4 When to Use

- Interest-rate caps/floors, swaptions.
- Short-dated FX options.
- Any market where SABR smile is the standard quoting convention.

### 6.5 Limitations

- Original SABR admits arbitrage for large $\nu$ or long maturities.
- Normal ($\beta=0$), lognormal ($\beta=1$), and CEV ($\beta\in(0,1)$) versions.
- Not a full model for exotic payoffs without extension.

### 6.6 Canonical Reference

Hagan et al. (2002); Hagan et al. (2014); Oblój (2008), "Fine-Tune Your Smile," *Risk*.

---

## 7. Variance Gamma

### 7.1 Model

$$X_t = \theta G_t + \sigma W_{G_t}, \quad G_t \sim \Gamma(t/\nu, \nu)$$

Parameters: $\sigma$ diffusion vol, $\nu$ variance rate of gamma time, $\theta$ drift of gamma time.

### 7.2 Characteristic Function

$$\phi(u) = \left(1 - i u \theta \nu + \frac{1}{2}\sigma^2 \nu u^2\right)^{-t/\nu}$$

### 7.3 Pricing

European options via Fourier inversion (Carr–Madan 1999) or COS method.

### 7.4 When to Use

- Captures skew and excess kurtosis with only three parameters.
- European options on equities, indices.

### 7.5 Canonical Reference

Madan, Carr, Chang (1998); Madan and Seneta (1990), "The Variance Gamma (V.G.) Model for Share Market Returns," *Journal of Business* 63(4), 511–524.

---

## 8. CGMY / Tempered Stable Processes

### 8.1 Model

Lévy process with characteristic function:
$$\phi(u) = \exp\left(t\left[iu\gamma + C\Gamma(-Y)((M-iu)^Y - M^Y + (G+iu)^Y - G^Y)\right]\right)$$

Parameters: $C>0$ scale, $G,M>0$ decay rates, $Y\in(0,2)$ activity, $\gamma$ drift.

### 8.2 When to Use

- Flexible jump structure; equity index options.
- Infinite activity jumps.

### 8.3 Canonical Reference

Carr, Geman, Madan, Yor (2002), "The Fine Structure of Asset Returns: An Empirical Investigation," *Journal of Business* 75(2), 305–332.

---

## 9. Rough Volatility

### 9.1 rBergomi Model

$$v_t = \xi_0 \mathcal{E}\left(\eta\sqrt{2H}\int_0^t (t-s)^{H-1/2} dW_s^v\right)$$
where $\mathcal{E}$ is the Wick exponential, $H \approx 0.1$–0.15.

### 9.2 Signature

- At-the-money skew $\propto T^{H-1/2}$ (power-law, not $T^{-1/2}$).
- Term structure of ATM variance nearly flat.
- Volatility of volatility nearly constant.

### 9.3 Calibration

Typically to SPX variance curve and ATM skew; parameters $(\xi_0, \eta, H, \rho)$.

### 9.4 When to Use

- State-of-the-art equity/FX volatility modeling.
- Path-dependent exotics where realistic vol dynamics matter.

### 9.5 Limitations

- Computational cost (fractional Brownian simulation).
- Rough paths theory still developing.
- Limited empirical validation on exotics.

### 9.6 Canonical Reference

Gatheral, Jaisson, Rosenbaum (2018); Bayer, Friz, Gatheral (2016); Bayer, Friz, Gatheral, Jacquier, Rosenbaum (2018), "Deep Hedging," *Quantitative Finance*.

---

## 10. Model Comparison Summary

| Model | Smile | Skew | Term Structure | Exotic Fit | Calibration | Speed |
|-------|-------|------|----------------|------------|-------------|-------|
| BSM | None | None | Flat | Poor | Fast | Instant |
| Heston | Yes | Yes | Yes | Moderate | Medium | Fast |
| Merton JD | Yes | Yes | Limited | Poor | Medium | Fast |
| Local Vol | Exact | Exact | Exact | Poor dynamics | Medium | Medium |
| SLV | Exact | Yes | Exact | Good | Slow | Slow |
| SABR | Yes | Yes | Per-expiry | Moderate | Fast | Instant |
| VG/CGMY | Yes | Yes | Limited | Poor | Medium | Fast |
| Rough Vol | Yes | Yes | Yes | Good | Slow | Slow |

## 11. Implementation Notes

- **Python:** `QuantLib` (`HestonModel`, `LocalVolSurface`, `SABR` swaption engines), `py_vollib` (BS), `FINCAD` (commercial), `Numerix` (SLV).
- **Calibration:** Levenberg–Marquardt or differential evolution for global search; multi-start for Heston.
- **Greeks:** Use algorithmic differentiation (e.g., `JAX`, `Torch`) for stable Greeks under complex models.
- **Validation:** Check put–call parity, butterfly/calendar arbitrage, Feller condition, moment matching.
