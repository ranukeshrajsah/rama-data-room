---
title: "Stochastic Volatility Models: Heston, SABR, Local Vol, SLV, Bergomi, and the 3/2 Model"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/05_STOCHASTIC_VOLATILITY_MODELS.md
document_type: document
last_reviewed: 2026-11-30
---
# Stochastic Volatility Models: Heston, SABR, Local Vol, SLV, Bergomi, and the 3/2 Model

## 1. Introduction

Stochastic volatility (SV) models treat variance as a latent diffusion driven by its own Brownian motion, correlated with the spot price's Brownian motion. This chapter surveys the principal SV specifications used in equity, FX, rates, and commodity markets: the **Heston** square-root model, the **SABR** model (dominant in rates), **local volatility** (Dupire's deterministic counterpart), **local-stochastic volatility** hybrids, the **Bergomi** forward-variance family, and the **3/2 model**. For each we give the dynamics, the economic rationale, the pricing machinery, calibration considerations, and known limitations. Rough extensions (rough Heston, rBergomi) are deferred to the chapter on rough volatility.

## 2. The Heston Model in Depth

### 2.1 Dynamics and parameters

Under the risk-neutral measure,

$$
dS_t = (r-q)S_t\,dt + \sqrt{v_t}\,S_t\,dW_t^1,
$$

$$
dv_t = \kappa(\theta - v_t)\,dt + \xi\sqrt{v_t}\,dW_t^2,
\qquad d\langle W^1,W^2\rangle_t = \rho\,dt .
$$

Parameters: $v_0$ (initial variance), $\kappa$ (mean-reversion speed), $\theta$ (long-run variance), $\xi$ (**vol-of-vol**), $\rho$ (spot–variance correlation, typically $\rho<0$ for equities), $r$, $q$. The square-root (CIR) variance process guarantees positivity when $2\kappa\theta \ge \xi^2$ (Feller condition); when violated, $v_t$ can reach zero but remains nonnegative.

### 2.2 Characteristic function and Fourier pricing

The Heston model admits a closed-form characteristic function for $\log S_T$. Define $x = \log S_0$, $\tau = T-t$. The characteristic function $\phi(u) = E[e^{iu\log S_T}]$ is

$$
\phi(u) = \exp\bigl(C(u,\tau) + D(u,\tau)\,v_t + iu(x + (r-q)\tau)\bigr),
$$

where, with $d = \sqrt{(\rho\xi iu - \kappa)^2 + \xi^2(iu + u^2)}$,

$$
C(u,\tau) = \kappa\theta\Bigl[\frac{2}{\xi^2}\log\frac{1 - g e^{-d\tau}}{1-g} + \Bigl(\frac{\kappa - \rho\xi iu - d}{\xi^2}\Bigr)\tau\Bigr],
$$

$$
D(u,\tau) = \frac{\kappa - \rho\xi iu - d}{\xi^2}\cdot\frac{1 - e^{-d\tau}}{1 - g e^{-d\tau}},
\qquad g = \frac{\kappa - \rho\xi iu - d}{\kappa - \rho\xi iu + d}.
$$

Prices are then computed by Fourier inversion — the Carr–Madan (1999) FFT formula for a whole strike grid, or the Lewis (2001) formula for a single option:

$$
C = S_0 e^{-qT} - \frac{\sqrt{S_0 K}\,e^{-(r+q)T/2}}{\pi}\int_0^\infty \operatorname{Re}\Bigl[e^{-iu k}\,\phi(u - i/2)\Bigr]\frac{du}{u^2 + 1/4},
\qquad k = \log(K/S_0).
$$

The integrand decays exponentially for Heston, so the integral is numerically trivial once the characteristic function is correct. The main numerical hazard is **branch-cut discontinuities** in $\log$ when integrating along paths that cross the principal branch; the "little trap" formulation of Albrecher et al. (2007) fixes this by choosing the formulation that keeps the argument of the logarithm away from the negative real axis.

### 2.3 Moments and tails

Heston returns have semi-heavy tails: the characteristic function is analytic in a strip, implying finite moments up to a critical order determined by the model parameters. The critical moment $u^*$ solves a quadratic equation; for typical equity calibrations $u^* \approx 3$–$5$, consistent with the empirical finding that equity index returns have finite moments of order up to about 4–5 (Cont 2001). This tail behavior is important for pricing deep OTM options and for the moment formula bounds on implied variance wings.

### 2.4 Calibration

Calibration minimizes the discrepancy between model and market prices (or implied variances) over a set of strikes and maturities:

$$
\min_{\Theta} \sum_{i,j} w_{ij}\bigl(\sigma_{IV}^{model}(K_i,T_j;\Theta) - \sigma_{IV}^{mkt}(K_i,T_j)\bigr)^2,
$$

with weights $w_{ij}$ typically proportional to inverse bid-ask spread or vega. The Heston parameter vector $\Theta = (v_0,\kappa,\theta,\xi,\rho)$ has 5 parameters, but the surface has many more degrees of freedom, so the fit is imperfect — especially at short maturities where Heston cannot reproduce the steep short-end skew observed empirically. Common fixes: time-dependent parameters, adding jumps (Heston++), or using rough Heston.

### 2.5 Limitations

- **Short-maturity skew too shallow:** Heston's implied skew decays like $1/\sqrt{T}$... actually the ATM skew behaves like $T^{-1/2}$ times a constant, but the *shape* at very short $T$ cannot match the power-law $|k|^\alpha$ with $\alpha<1$ seen in equity smiles.
- **Vol-of-vol constraint:** the Feller condition $2\kappa\theta \ge \xi^2$ is often violated in calibrations, meaning the variance process touches zero — acceptable mathematically but economically odd.
- **Correlation–vol-of-vol tension:** fitting both the skew (controlled by $\rho$) and the smile curvature (controlled by $\xi$) simultaneously is difficult; increasing $\xi$ to fit the smile worsens the skew fit.

## 3. The SABR Model

### 3.1 Dynamics

The SABR model (Hagan et al. 2002) describes the forward rate $F_t$ and its volatility $\alpha_t$:

$$
dF_t = \alpha_t F_t^\beta\,dW_t^1, \qquad
d\alpha_t = \nu\alpha_t\,dW_t^2, \qquad d\langle W^1,W^2\rangle_t = \rho\,dt,
$$

with $\beta \in [0,1]$ the CEV exponent, $\nu$ the vol-of-vol, and $\rho$ the correlation. The lognormal case $\beta=1$ gives a stochastic-volatility Black model; $\beta=0$ gives a normal (Bachelier) backbone.

### 3.2 The Hagan formula

SABR has no closed-form price, but Hagan et al. derived an asymptotic expansion for implied Black volatility that is accurate for small $T$ and moderate moneyness (see Section 3.2 of the implied-volatility chapter for the full formula). The formula's key properties:

- **Backbone:** for $\beta<1$, ATM vol scales as $F^{\beta-1}$, producing a downward-sloping backbone in rates markets.
- **Skew:** controlled by $\rho$; negative $\rho$ gives downward skew.
- **Smile:** controlled by $\nu$; higher $\nu$ gives more curvature.

### 3.3 Calibration and usage

In interest-rate markets, SABR is calibrated slice-by-slice to each expiry, with parameters interpolated across expiries (the "SABR surface"). The model is used for pricing and risk-managing swaptions, caps/floors, and exotics. Its main weakness is that the Hagan formula is an approximation — for long maturities or extreme strikes it can produce arbitrage, and the model itself does not guarantee positive densities for all payoffs.

## 4. Local Volatility: Dupire's Equation

### 4.1 Definition

Local volatility models specify the spot diffusion coefficient as a deterministic function of spot and time:

$$
dS_t = (r-q)S_t\,dt + \sigma_{loc}(S_t,t)\,S_t\,dW_t .
$$

Unlike stochastic volatility, there is no separate variance process — volatility is a function of the current price level. This is the "opposite" of stochastic volatility in a precise sense: in SV models, volatility depends on a latent state variable; in local vol, it depends deterministically on the observable price.

### 4.2 Dupire's formula

Given European call prices $C(K,T)$ for all strikes and maturities, the local variance is recovered by **Dupire's equation** (1994):

$$
\sigma_{loc}^2(K,T) = \frac{\partial_T C + (r-q)K\,\partial_K C + q\,C}{\tfrac12 K^2 \partial_{KK} C},
$$

for a non-dividend asset with $q=0$ this simplifies to $\sigma_{loc}^2 = 2\,\partial_T C/(K^2 \partial_{KK}C)$. In terms of implied variance $w(k,T) = \sigma_{IV}^2 T$, there is a more stable formulation (Gatheral's "most likely path" formula):

$$
\sigma_{loc}^2(K,T) \approx \frac{\partial_T w}{1 - \frac{k}{w}\partial_k w + \frac14\bigl(-\frac14 - \frac{1}{w} + \frac{k^2}{w^2}\bigr)(\partial_k w)^2 + \frac12 \partial_{kk} w},
$$

where $k = \log(K/F_T)$. This formula shows that local variance is a nonlinear functional of the implied variance surface — it depends on time derivative, moneyness derivative, and curvature.

### 4.3 Properties and limitations

- **Perfect fit:** local vol reproduces the entire European option surface exactly by construction (given arbitrage-free input prices).
- **Dynamics problem:** local vol implies that when spot moves, volatility moves *opposite* to the market's actual behavior. If spot drops, local vol at the new lower spot is higher (since the skew implies higher IV at lower strikes), which is qualitatively right for equities but quantitatively wrong — the market's volatility response to spot moves is much weaker than local vol predicts. This causes local vol to **underprice forward-starting options and cliquets** badly.
- **Negative probabilities:** local vol can produce negative densities for some payoffs, especially for barriers and lookbacks.
- **Practical use:** still used for exotics where the European surface is the only calibration target and the exotic's payoff depends mainly on the terminal distribution; less used for path-dependent exotics.

## 5. Local-Stochastic Volatility (LSV)

### 5.1 Motivation

LSV models combine a stochastic variance process (capturing vol dynamics) with a local-volatility leverage function (ensuring exact fit to the European surface). The general form:

$$
dS_t = (r-q)S_t\,dt + L(S_t,t)\sqrt{v_t}\,S_t\,dW_t^1, \qquad
dv_t = \text{SV dynamics},
$$

where $L(S,t)$ is the **leverage function** calibrated so that the model's European prices match market prices exactly. The simplest version uses Heston variance dynamics:

$$
dv_t = \kappa(\theta - v_t)dt + \xi\sqrt{v_t}\,dW_t^2, \qquad d\langle W^1,W^2\rangle = \rho\,dt,
$$

with $L(S,t)$ chosen to match the surface.

### 5.2 Calibration: the McKean–Gyöngy / particle method

The leverage function is computed iteratively. Given a guess $L(S,t)$, simulate the SDE (or solve the Fokker–Planck PDE) to obtain the marginal density $p(S_t,t)$. The requirement that the model's implied variance matches market implied variance at each $(S,t)$ gives an integral equation for $L$:

$$
L^2(S,t) = \frac{\sigma_{mkt}^2(S,t)}{E[v_t \mid S_t = S]},
$$

where $\sigma_{mkt}^2(S,t)$ is the local variance implied by the market surface (via Dupire) and the denominator is the expected variance conditional on spot. This is a **McKean–Vlasov** type equation (the coefficients depend on the law of the solution), solved by fixed-point iteration: start with $L \equiv 1$, compute conditional expectations by simulation or PDE, update $L$, repeat until convergence. In practice 5–20 iterations suffice.

### 5.3 Advantages

- **Exact European fit** (like local vol) with **realistic dynamics** (like SV).
- **Forward smile dynamics** are much better than local vol's, because the stochastic variance component allows volatility to move independently of spot.
- **Used in production** for equity exotics (barriers, autocallables, cliquets) where both European calibration and path-dependent dynamics matter.

### 5.4 Computational cost

LSV calibration requires repeated Monte Carlo simulation or 2D PDE solves for each iteration — significantly more expensive than pure local vol or pure SV. For each new surface (daily), the calibration must be redone. This is the main practical barrier to adoption.

## 6. The Bergomi Family: Forward Variance Models

### 6.1 Motivation

The Bergomi models (Bergomi 2005) are built on the observation that the natural state variable for volatility is the **forward variance curve** — the expected future variance as seen from today. This gives exact fit to the variance swap curve by construction and a natural framework for volatility derivatives.

### 6.2 The one-factor Bergomi model

Let $\xi_t(u)$ denote the forward variance for maturity $u$ at time $t$. Under the risk-neutral measure, the spot follows

$$
dS_t = (r-q)S_t\,dt + \sqrt{\xi_t(t)}\,S_t\,dW_t^1,
$$

and the forward variance curve evolves as

$$
d_t\xi_t(u) = \xi_t(u)\,\frac{\kappa(u-t)}{u-t}\,dW_t^2, \qquad d\langle W^1,W^2\rangle = \rho\,dt,
$$

where $\kappa(\tau)$ is a deterministic **vol-of-vol kernel** controlling the volatility of forward variances at different horizons. A common choice is $\kappa(\tau) = \eta\sqrt{\tau}$ or $\kappa(\tau) = \eta$ (flat). The initial curve $\xi_0(u)$ is calibrated to the market variance swap curve:

$$
\xi_0(u) = \frac{\partial}{\partial u}\bigl(u\,\sigma_{varswap}^2(u)\bigr),
$$

where $\sigma_{varswap}^2(u)$ is the fair strike of the variance swap maturing at $u$.

### 6.3 Properties

- **Exact variance curve fit:** by construction, the model reproduces all variance swap prices.
- **Vol-of-vol smile:** the parameter $\eta$ (vol-of-vol) controls the smile of options; higher $\eta$ gives more curvature.
- **Correlation $\rho$:** controls skew, analogous to Heston.
- **Non-Markovian:** the state is the entire forward curve, not a finite-dimensional vector — computationally demanding but conceptually clean.
- **Gaussian structure:** the log-forward-variance is Gaussian, enabling some semi-analytic results for variance options.

### 6.4 Multi-factor and Wishart extensions

Multi-factor Bergomi models use several Brownian motions for the forward curve, allowing richer correlation structures. The **Wishart Bergomi** model replaces scalar forward variance with a matrix-valued process, capturing correlation risk between underlyings.

## 7. The 3/2 Model

### 7.1 Dynamics

The 3/2 model (Heston 1997, Drimus 2012) specifies variance as

$$
dv_t = \kappa v_t(\theta - v_t)\,dt + \xi v_t^{3/2}\,dW_t^2,
$$

with spot $dS_t = (r-q)S_t dt + \sqrt{v_t}S_t dW_t^1$. The key feature: the diffusion coefficient is $v^{3/2}$ rather than $\sqrt{v}$, making variance more volatile at high levels — consistent with the empirical observation that vol-of-vol increases with volatility.

### 7.2 Properties

- **Heavy right tail for variance:** the $v^{3/2}$ diffusion produces a power-law tail for the variance distribution, generating fatter implied-vol smiles at high strikes than Heston.
- **Mean reversion at high vol:** the drift $\kappa v(\theta - v)$ is strongly negative for $v > \theta$, providing stronger mean reversion at high variance than CIR.
- **Relation to Heston:** the reciprocal $1/v$ follows a CIR-like process, which enables some analytic tractability.
- **Calibration:** similar to Heston but with different smile dynamics; often fits equity smiles better at short maturities.

### 7.3 The 4/2 and general $p/q$ models

The general class $dv = \kappa v^p(\theta - v^q)dt + \xi v^{p+1/2}dW$ includes the 3/2 ($p=q=1$), Heston ($p=1/2, q=1$... actually Heston is $p=0,q=1$ in drift terms), and 4/2 models. These provide a flexible family for fitting different smile shapes.

## 8. Comparison and Model Selection

| Model | State variables | European fit | Dynamics | Calibration cost | Best for |
|---|---|---|---|---|---|
| Heston | $(S,v)$ | Approximate | Markovian | Low (FFT) | Equity/FX options, variance swaps |
| SABR | $(F,\alpha)$ | Approximate | Markovian | Low (formula) | Rates swaptions, FX smiles |
| Local vol | $(S)$ | Exact | Markovian | Medium (Dupire) | European exotics, cliquets (poor dynamics) |
| LSV | $(S,v)$ | Exact | Markovian | High (iteration) | Equity exotics, barriers |
| Bergomi 1F | $(S,\xi_\cdot)$ | Exact (var swaps) | Non-Markovian | Medium (MC/PDE) | Variance derivatives, hybrid exotics |
| 3/2 | $(S,v)$ | Approximate | Markovian | Low | Equity smiles with fat tails |
| Rough Heston/rBergomi | $(S,v)$ or curve | Approximate/Exact | Non-Markovian | Medium | Short-end smiles, SPX |

**Selection principles:**

- For **European option pricing** with a liquid surface, any model that fits the surface is adequate; the choice matters for **exotics** and **hedging**.
- For **path-dependent exotics** (barriers, Americans, cliquets), dynamics matter — LSV or Bergomi are preferred over local vol.
- For **volatility derivatives** (variance swaps, vol swaps, VIX options), Bergomi or rough models are natural because they model the forward variance curve directly.
- For **multi-asset** problems, Wishart or multi-factor extensions are needed.

## 9. Worked Examples

### 9.1 Heston characteristic function evaluation

For $S_0 = 100$, $K = 100$, $T = 1$, $r = 0.05$, $q = 0$, $v_0 = 0.04$, $\kappa = 2$, $\theta = 0.04$, $\xi = 0.3$, $\rho = -0.7$: the ATM call price via Lewis formula is approximately $C \approx 10.45$, corresponding to implied vol $\approx 20.4\%$ — slightly above $\sqrt{v_0} = 20\%$ due to the vol-of-vol and correlation effects. The 25-delta put has IV $\approx 23\%$ (skew from $\rho<0$), and the 25-delta call has IV $\approx 18\%$ — a realistic equity-like skew.

### 9.2 Local vol from a SVI surface

Given SSVI parameters $\theta_t = 0.04t$, $\rho = -0.6$, $\varphi = 0.3/\sqrt{\theta}$, compute $w(k,t)$ on a grid, then apply Dupire's formula to get $\sigma_{loc}^2(K,T)$. The resulting local vol surface will have a steep skew at short maturities (matching the market) but will imply unrealistic forward smile dynamics — when spot drops 10%, the local vol at the new spot will be much higher than the market's actual forward vol, causing barrier options to be mispriced.

### 9.3 Bergomi variance swap pricing

In the one-factor Bergomi model with flat kernel $\kappa(\tau) = \eta$, the variance swap rate for maturity $T$ is

$$
E\Bigl[\frac{1}{T}\int_0^T \xi_t(t)\,dt\Bigr] = \frac{1}{T}\int_0^T \xi_0(t)\,dt,
$$

since $E[\xi_t(u)] = \xi_0(u)$ (the forward variance is a martingale under the risk-neutral measure). Thus variance swaps are priced by the initial curve alone — no simulation needed. Options on variance (e.g., variance calls) require simulation or PDE because they depend on the distribution of $\int \xi_t(t)dt$.

## 10. Summary

Stochastic volatility models span a spectrum from simple Markovian diffusions (Heston, 3/2) to flexible surface-fitting frameworks (local vol, LSV) to forward-looking term-structure models (Bergomi) and rough extensions. The choice depends on the application: European pricing favors surface fit; exotic pricing favors realistic dynamics; volatility derivatives favor forward-variance models. No single model dominates all applications, and model risk — the uncertainty about which model is "true" — is a first-order concern in production systems.

## 11. References

- Bergomi, L. (2005). "Smile Dynamics II." *Risk*, September, 117–123.
- Berestycki, H., Busca, J., & Florent, I. (2004). "Computing the Implied Volatility in Stochastic Volatility Models." *Finance and Stochastics* 8(2), 169–203.
- Carr, P., & Madan, D. (1999). "Option Valuation Using the Fast Fourier Transform." *Journal of Computational Finance* 2(4), 61–73.
- Drimus, G. G. (2012). "Options on Realized Variance by Transform Methods: A Non-Affine Stochastic Volatility Model." *Review of Derivatives Research* 15(2), 125–143.
- Dupire, B. (1994). "Pricing with a Smile." *Risk*, January, 18–20.
- Gatheral, J. (2006). *The Volatility Surface: A Practitioner's Guide*. Wiley.
- Gatheral, J., & Jacquier, A. (2014). "Arbitrage-free SVI Volatility Surfaces." *Quantitative Finance* 14(1), 59–71.
- Hagan, P. S., Kumar, D., Lesniewski, A. S., & Woodward, D. E. (2002). "Managing Smile Risk." *Wilmott Magazine*, 84–108.
- Heston, S. L. (1993). "A Closed-Form Solution for Options with Stochastic Volatility..." *Review of Financial Studies* 6(2), 327–343.
- Lewis, A. L. (2000). *Option Valuation under Stochastic Volatility*. Finance Press.
- McKean, H. P. (1966). "A Class of Markov Processes Associated with Nonlinear Parabolic Equations." *Proceedings of the National Academy of Sciences* 56(6), 1907–1911.
