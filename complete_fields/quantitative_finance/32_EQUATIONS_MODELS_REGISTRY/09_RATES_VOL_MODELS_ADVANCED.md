---
title: Advanced Volatility and Rates Models Registry
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/09_RATES_VOL_MODELS_ADVANCED.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "SABR (full dynamics and arbitrage-free variants), SVI parameterization, shifted SABR for negative rates, and the quadratic Gaussian (QG) short-rate model. These extend `02_INTEREST_RATE_MODELS.md` and `04_VOLATILITY_MODELS.md`."
---
# Advanced Volatility and Rates Models Registry

**Status:** Deep (expanded)
**Scope:** SABR (full dynamics and arbitrage-free variants), SVI parameterization, shifted SABR for negative rates, and the quadratic Gaussian (QG) short-rate model. These extend `02_INTEREST_RATE_MODELS.md` and `04_VOLATILITY_MODELS.md`.

---

## 1. SABR Model — Full Specification

### 1.1 Dynamics

The stochastic alpha, beta, rho model (Hagan et al., 2002) describes the forward rate $F$ and its instantaneous volatility $\alpha$:

$$dF_t = \alpha_t F_t^\beta dW_t^1, \qquad \frac{d\alpha_t}{\alpha_t} = \nu dW_t^2, \qquad d\langle W^1, W^2 \rangle_t = \rho\, dt.$$

Parameters: $\alpha_0$ (initial vol level), $\beta \in [0,1]$ (CEV elasticity), $\nu$ (vol-of-vol), $\rho$ (spot–vol correlation). $\alpha_t$ follows lognormal dynamics under the forward measure.

### 1.2 Hagan Lognormal-Black Implied Volatility

For $\beta < 1$, defining $\zeta = \frac{\nu}{\alpha_0} \frac{F^{1-\beta} - K^{1-\beta}}{1-\beta}$:

$$\sigma_{\mathrm{BS}}(F,K,T) = \frac{\alpha_0}{(FK)^{(1-\beta)/2} \left[1 + \frac{(1-\beta)^2}{24}\ln^2(F/K) + \frac{(1-\beta)^4}{1920}\ln^4(F/K)\right]} \cdot \frac{z}{\chi(z)} \cdot \left\{1 + \left[\frac{(1-\beta)^2}{24}\frac{\alpha_0^2}{(FK)^{1-\beta}} + \frac{1}{4}\frac{\rho\beta\nu\alpha_0}{(FK)^{(1-\beta)/2}} + \frac{2-3\rho^2}{24}\nu^2\right]T \right\}$$

where $z = \frac{\nu}{\alpha_0}(FK)^{(1-\beta)/2}\ln(F/K)$ and $\chi(z) = \ln\left(\frac{\sqrt{1-2\rho z + z^2} + z - \rho}{1-\rho}\right)$.

### 1.3 Key Properties

- **Smile skew:** controlled by $\rho$; negative $\rho$ produces downward-sloping implied vol in strike (equity-like skew).
- **Smile convexity:** controlled by $\nu$; higher $\nu$ fattens wings.
- **Backbone:** $\beta$ governs how ATM vol moves with the forward — the "volatility backbone" $\alpha F^{\beta-1}$. $\beta=0$ (normal SABR) gives additive backbone; $\beta=1$ gives lognormal.
- **Term structure:** the $O(T)$ correction term encodes the term structure; SABR produces a non-flat ATM term structure only through this correction.

### 1.4 Assumptions and Limitations

- Assumes the forward is a martingale under the annuity measure (single-curve, pre-crisis convention).
- Lognormal vol dynamics preclude negative rates and vol spikes that revert faster than lognormal.
- The original Hagan formula is an asymptotic expansion in $\varepsilon$ (small $\nu T$, small $|\ln(F/K)|$); accuracy degrades for long maturities, high $\nu$, or far OTM strikes.
- Hagan's formula can produce **static arbitrage** (negative densities / butterfly arbitrage) in extreme wings.

**Canonical reference:** Hagan, Kumar, Lesniewski, Woodward (2002), "Managing Smile Risk," *Wilmott Magazine*, 84–108; (2014 revision) "Arbitrage Free SABR," *Wilmott*.

### 1.5 Calibration

Standard practice: fix $\beta$ globally (0 for rates, ~0.5 for FX); per-expiry calibrate $(\alpha_0, \rho, \nu)$ by least squares on implied vols. The near-linear dependence between $\rho$ and $\nu$ for short expiries makes the problem ill-conditioned — practitioners regularize or use the Hagan formula with error-function weighting. Obloj (2008) documents systematic calibration instability.

**When to use:** Interbank rates (pre-2010s), FX smile quoting, quick smile interpolation. **Limitation:** not a full model — no dynamics for the underlying beyond the single forward; cannot price path-dependent exotics consistently.

---


## 2. SVI (Stochastic Volatility Inspired) Parameterization

### 2.1 Raw SVI

Gatheral (2004) proposed a parametric fit of implied total variance $w(k) = \sigma_{\mathrm{BS}}^2(k) T$ as a function of log-moneyness $k = \log(K/F)$:

$$w(k) = a + b\left\{\rho(k - m) + \sqrt{(k-m)^2 + \sigma^2}\right\}.$$

Parameters: $a \ge 0$ (ATM level offset), $b \ge 0$ (overall slope), $\rho \in [-1,1]$ (skew), $m$ (ATM location), $\sigma > 0$ (curvature / minimum location).

### 2.2 Natural SVI and no-arbitrage conditions

Natural SVI sets $m=0$, $\sigma = 1/(\sqrt{w_{\mathrm{ATM}}} b)$... more precisely natural SVI uses $\sigma = 1/(b\sqrt{T})$-style normalization so that parameters remain stable across maturities. Gatheral–Jacquier (2014) give no-static-arbitrage conditions:

- **No butterfly arbitrage:** $g(k) = \left(1 - \frac{k w'(k)}{2w(k)}\right)^2 - \frac{w'(k)^2}{4}\left(\frac{1}{w(k)} + \frac{1}{4}\right) + \frac{w''(k)}{2} \ge 0$.
- **No calendar arbitrage:** $\partial_T w(k,T) \ge 0$ for all $k$ (SVI is per-slice; a calendar surface is arbitrage-free iff slices are non-decreasing in $T$).

### 2.3 Calibration and Use

SVI fits a single expiry's smile with 5 parameters, often better than SABR for steep short-dated smiles. It is used as a quoting/interpolation layer rather than a pricing model. Fitting is fast (convex-ish optimization); arbitrage checks are analytic.

**Limitation:** purely static — contains no dynamics; cannot price exotics or compute hedge ratios consistently. Smile extrapolation to extreme wings can violate no-arbitrage unless constrained (e.g., SSVI, Gatheral–Jacquier 2014, which parameterizes the surface in $(k,\theta)$ with $\theta = w_{\mathrm{ATM}}$).

---

## 3. Shifted SABR

### 3.1 Motivation

Post-2008 negative rates broke standard SABR ($F \ge 0$ required for $\beta > 0$ and for $\ln(F/K)$). The shifted SABR applies the model to $F + c$ where the shift $c \ge 0$ is a constant (per expiry or global):

$$d(F_t + c) = \alpha_t (F_t + c)^\beta dW_t^1,$$

and prices options on $F$ by applying Hagan's formula to the shifted forward and strike $K + c$.

### 3.2 Properties and Calibration

- $c$ controls the transition from normal to lognormal behavior near zero; typical equity-index shifts are 1–3%, rates shifts are the absolute level of rates plus buffer.
- Hagan's formula applies with $F \to F+c$, $K \to K+c$; the backbone is shifted but otherwise unchanged.
- Calibration: $c$ is usually fixed a priori or calibrated globally; $(\alpha,\rho,\nu)$ per expiry as usual. Negative-strike options are handled natively.

### 3.3 Limitations

- The shift is an ad hoc regularization, not derived from no-arbitrage dynamics; a time-dependent shift $c(t)$ can introduce calendar arbitrage if not handled carefully (Hagan et al. 2014 "Arbitrage Free SABR" proposes a shifted-and-free-boundary SABR with a reflecting boundary at $-c$).
- Vol-of-vol dynamics remain lognormal — negative vol cannot occur but vol can still spike unrealistically.

**Canonical reference:** Hagan, Lesniewski (2023) on shifted SABR conventions; Antonov, Konikov, Spector (2015) for negative-rate SABR variants.

---

## 4. Quadratic Gaussian (QG) Model

### 4.1 Dynamics

The quadratic Gaussian model (El Karoui, Geman, Rochet 1995) is a tractable short-rate model where the short rate is a quadratic function of a Gaussian factor $X_t$:

$$r_t = q(X_t) = \frac{1}{2}X_t^2 + \text{(linear/affine terms)}, \qquad dX_t = -\kappa X_t\,dt + \sigma dW_t,$$

more generally $r_t = \langle Q X_t, X_t\rangle + \langle R X_t, 1\rangle + r_0$ with $X_t$ a vector Gaussian Ornstein–Uhlenbeck process. Bond prices have the exponential-quadratic form

$$P(t,T) = \exp\left( A(t,T) + \langle B(t,T), X_t\rangle + \frac{1}{2}\langle C(t,T) X_t, X_t\rangle \right)$$

(or a scalar quadratic equivalent), where $A,B,C$ solve Riccati equations — generalizing the affine structure of Vasicek/CIR.

### 4.2 Properties

- **Nonnegative rates:** $r_t \ge 0$ (or bounded below) by construction while remaining Gaussian-driven — avoiding CIR's boundary issues.
- **Volatility proportional to rate:** $\mathrm{Vol}(dr_t) \approx \sqrt{2 r_t}\,\sigma$, giving near-CEV behavior and matching empirical rate-vol scaling better than Vasicek.
- **Rich term structure:** the quadratic dependence allows non-parallel curve moves and humps that affine models struggle to fit.
- **Tractability:** closed-form bond options and European swaption prices via Fourier transform of Gaussian quadratic forms.

### 4.3 Calibration and Limitations

Calibrated to the initial curve and a set of swaption/cap prices by matching $A,B,C$ Riccati coefficients; more parameters than Hull–White, fewer than a full LMM. **Limitations:** the factor dimension is small (typically 1–3); smile dynamics are limited (one-factor QG produces a restricted skew); numerical stability of Riccati solutions for long maturities requires care. Largely superseded in practice by LMM/SABR hybrids, but remains the canonical "tractable quadratic" reference model and underlies some quadratic term-structure papers.

**Canonical reference:** El Karoui, Geman, Rochet (1995), "A Laurent–Schwartz-type Model of the Yield Curve," *Mathematical Finance* 5(1), 57–74; Beaglehole, Teffeteller (1998) for the QG formulation used in practice.

---

## 5. Comparison and When-to-Use

| Model | Nature | Smile/skew | Negative rates | Path-dependent exotics | Calibration speed |
|-------|--------|-----------|----------------|------------------------|-------------------|
| SABR | Smile param (per slice) | Yes | No (pre-shift) | No | Instant |
| SVI/SSVI | Smile param (surface) | Yes | Yes | No | Fast |
| Shifted SABR | Smile param | Yes | Yes | No | Instant |
| QG | Full short-rate SDE | Limited | Yes | Limited | Medium |

**Recommendation:** use SVI/SSVI as the quoting layer; shifted SABR or a SABR-hybrid (e.g., SABR-LMM) for smile dynamics; QG when a Gaussian-factor analytic model with nonnegativity is required; LMM (see `10_LMM_CHEYETTE_MARKOV.md`) for path-dependent rates exotics.

**References (cross-cutting):** Gatheral (2006) *The Volatility Surface*; Brigo & Mercurio (2006) *Interest Rate Models*; Hagan et al. (2002, 2014); Obloj (2008), "Fine-Tune Your Smile," *Journal of Computational Finance*.
