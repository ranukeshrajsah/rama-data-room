---
title: "Model Calibration: SABR, SVI, Local Vol, and Volatility Surface Fitting"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/18_MODEL_CALIBRATION_SABR_SVI_LOCAL_VOL.md
document_type: document
last_reviewed: 2026-11-30
---
# Model Calibration: SABR, SVI, Local Vol, and Volatility Surface Fitting

## 18.1 The Calibration Problem

Model calibration is the process of fitting a pricing model's parameters to market data — typically the implied volatility surface. A model with too few parameters cannot fit the surface; a model with too many parameters overfits and produces unstable prices for exotics. The calibration problem is:

$$\min_{\theta} \sum_{i=1}^n w_i \left(\sigma_{model}(K_i, T_i; \theta) - \sigma_{market}(K_i, T_i)\right)^2 + \lambda \cdot \text{regularization}(\theta),$$

where $\sigma_{model}$ is the model's implied vol at strike $K_i$ and maturity $T_i$, $\sigma_{market}$ is the market implied vol, $w_i$ are weights (typically inverse bid-ask spread or vega-weighted), and $\lambda$ is a regularization parameter.

The key challenges:

- **Non-convexity:** the objective function is typically non-convex — multiple local minima.
- **Overfitting:** too many parameters fit the surface exactly but produce unstable prices for exotics.
- **Parameter stability:** small changes in market data should not cause large changes in calibrated parameters.
- **Exotic pricing:** the calibrated model must price exotics consistently with the vanilla surface — the calibration must capture the smile dynamics, not just the static surface.

This chapter covers the major calibration models: SABR, SVI, local vol, and stochastic-local vol.

## 18.2 The SABR Model

### 18.2.1 Definition

The SABR (Stochastic Alpha Beta Rho) model (Hagan et al., 2002) is a stochastic volatility model for a single forward rate or swap rate:

$$dF = \alpha F^\beta \, dW_1, \qquad d\alpha = \nu \alpha \, dW_2, \qquad \mathrm{Corr}(dW_1, dW_2) = \rho,$$

where $F$ is the forward rate/swap rate, $\alpha$ is the volatility, $\beta$ is the elasticity (0 = normal, 1 = lognormal), $\nu$ is the vol-of-vol, and $\rho$ is the correlation between rate and vol.

### 18.2.2 The SABR formula

Hagan et al. derived an approximate closed-form formula for the implied Black vol under SABR:

$$\sigma_B(K, F) = \frac{\alpha}{(FK)^{(1-\beta)/2}\left[1 + \frac{(1-\beta)^2}{24}\ln^2(F/K) + \frac{(1-\beta)^4}{1920}\ln^4(F/K)\right]} \cdot \frac{z}{\chi(z)} \cdot \left\{1 + \left[\frac{(1-\beta)^2}{24}\frac{\alpha^2}{(FK)^{1-\beta}} + \frac{1}{4}\frac{\rho\beta\nu\alpha}{(FK)^{(1-\beta)/2}} + \frac{2-3\rho^2}{24}\nu^2\right]T\right\},$$

where $z = \frac{\nu}{\alpha}(FK)^{(1-\beta)/2}\ln(F/K)$ and $\chi(z) = \ln\left(\frac{\sqrt{1-2\rho z + z^2} + z - \rho}{1-\rho}\right)$.

The formula is accurate for $\alpha \sqrt{T} \ll 1$ and $\nu \sqrt{T} \ll 1$ — typically good for short-dated options and moderate vols.

### 18.2.3 Calibration

SABR has four parameters ($\alpha, \beta, \rho, \nu$) per forward rate/swap rate. The calibration:

1. **Fix $\beta$:** typically $\beta = 0$ (normal) for rates or $\beta = 0.5$ for equity/FX.
2. **Calibrate $\alpha$:** to the ATM vol (the at-the-money implied vol determines $\alpha$).
3. **Calibrate $\rho$:** to the risk reversal (the skew — the difference between OTM call and put vols).
4. **Calibrate $\nu$:** to the butterfly (the smile curvature — the difference between ATM and OTM vols).

This is the **Hagan calibration** — a simple, fast calibration that works well for a single expiry. For multiple expiries, calibrate each expiry separately or use a term structure of parameters.

### 18.2.4 SABR limitations

- **No dynamics:** SABR is a static model — it calibrates to the surface but does not specify the dynamics of the surface over time. For hedging exotics, one needs a dynamic model (e.g., SABR with stochastic vol, or a full stochastic vol model).
- **Arbitrage:** the SABR formula can produce arbitrage for extreme parameters — the implied density can be negative for very OTM options.
- **Single rate:** SABR models one rate at a time — for multi-rate exotics (CMS, callable bonds), need a multi-rate model (e.g., SABR-LMM).

## 18.3 The SVI Parameterization

### 18.3.1 Definition

SVI (Stochastic Volatility Inspired) is a **parameterization of the implied variance smile**, not a model. It provides a flexible, arbitrage-free way to fit the smile for a single expiry:

$$w(k) = a + b\left(\rho(k - m) + \sqrt{(k - m)^2 + \sigma^2}\right),$$

where $w(k) = \sigma_{implied}^2(k) \cdot T$ is the total implied variance at log-strike $k = \ln(K/F)$, and $(a, b, \rho, m, \sigma)$ are the parameters. $b > 0$ controls the overall level, $\rho \in (-1, 1)$ controls the skew, $m$ controls the location, $\sigma > 0$ controls the smile curvature, and $a$ is a shift.

### 18.3.2 Properties

- **Arbitrage-free:** SVI can be constrained to satisfy no-arbitrage conditions (Gatheral & Jacquier, 2014) — the parameters must satisfy $b(1 + |\rho|) \le 4/\sqrt{T}$ and $b \sigma (1 + |\rho|) \le 4$ for calendar arbitrage-free, and additional conditions for butterfly arbitrage.
- **Flexible:** SVI can fit a wide range of smiles — from flat to steep skew to pronounced smile.
- **Fast:** SVI is a simple formula — calibration is fast (5 parameters per expiry).

### 18.3.3 Calibration

SVI is calibrated to the implied variance smile for each expiry separately. The calibration is a least-squares fit to the market implied variances, subject to no-arbitrage constraints. For a full surface, calibrate each expiry and then interpolate across expiries.

### 18.3.4 SVI vs. SABR

- **SABR:** a model with dynamics (stochastic vol) — can be used for pricing exotics, not just fitting the surface.
- **SVI:** a parameterization — only fits the surface, no dynamics.

For pricing exotics, SABR (or a full stochastic vol model) is needed; SVI is used for surface construction and interpolation.

## 18.4 Local Volatility

### 18.4.1 Definition

Local volatility is a model where the volatility $\sigma_{local}(S, t)$ depends on the current spot price and time — $dS/S = r dt + \sigma_{local}(S,t) dW$. The local vol surface is calibrated to the implied vol surface via **Dupire's equation**:

$$\sigma_{local}^2(K, T) = \frac{\frac{\partial C}{\partial T} + rK\frac{\partial C}{\partial K}}{\frac{1}{2}K^2\frac{\partial^2 C}{\partial K^2}},$$

where $C(K,T)$ is the call price at strike $K$ and maturity $T$. Dupire's equation relates the local vol to the derivatives of the call price surface — in practice, one computes the implied vol surface, converts to call prices, and applies Dupire's formula.

### 18.4.2 Calibration

Local vol calibration is **exact** — it reproduces the implied vol surface by construction (for European options). The challenge is:

- **Stability:** Dupire's formula involves second derivatives of call prices — small errors in the surface are amplified.
- **Dynamics:** local vol is a deterministic function of $(S,t)$ — it does not capture the stochastic nature of volatility. For hedging exotics, local vol can produce unrealistic hedge ratios (the "local vol smile dynamics" problem).
- **Exotic pricing:** local vol prices exotics consistently with the vanilla surface but may produce unrealistic prices for path-dependent exotics (barriers, Asians) because it does not capture vol-of-vol.

### 18.4.3 Local vol vs. stochastic vol

- **Local vol:** deterministic vol as a function of $(S,t)$ — fits the surface exactly but has wrong dynamics.
- **Stochastic vol:** random vol — captures vol-of-vol but may not fit the surface exactly.
- **Stochastic-local vol:** combine both — $\sigma_{local}(S,t) \times \sigma_{stoch}(t)$ — fits the surface and captures dynamics. The industry standard for equity exotics.

## 18.5 Stochastic-Local Volatility

### 18.5.1 Definition

Stochastic-local vol (SLV) combines local vol (for the smile) with stochastic vol (for the dynamics):

$$dS/S = r dt + \sigma_{local}(S,t) \cdot \sqrt{v_t} \cdot dW_1, \qquad dv_t = \kappa(\bar v - v_t)dt + \xi\sqrt{v_t}dW_2, \quad \mathrm{Corr}(dW_1,dW_2) = \rho.$$

The local vol component $\sigma_{local}(S,t)$ is calibrated to the implied vol surface (via Dupire or a calibration routine); the stochastic vol component $v_t$ captures the vol-of-vol and the dynamics of the surface.

### 18.5.2 Calibration

SLV calibration is a two-step process:

1. **Calibrate the stochastic vol parameters** ($\kappa, \bar v, \xi, \rho$) to the ATM vol term structure and the vol-of-vol.
2. **Calibrate the local vol surface** $\sigma_{local}(S,t)$ to the full implied vol surface, conditional on the stochastic vol parameters.

This is typically done by Monte Carlo simulation — simulate the SLV model, compute implied vols, and adjust the local vol surface to match the market. The calibration is computationally intensive but produces a model that fits the surface and has realistic dynamics.

### 18.5.3 Applications

SLV is the industry standard for pricing equity exotics (barriers, Asians, lookbacks, cliquets) because it:

- Fits the implied vol surface exactly (via local vol).
- Captures the dynamics of the surface (via stochastic vol).
- Produces realistic hedge ratios for exotics.

## 18.6 Implied Volatility Surface Construction

### 18.6.1 Market data

The market provides implied vols for a discrete set of strikes and maturities — typically quoted by delta (10-delta, 25-delta, ATM) and expiry (1M, 3M, 6M, 1Y, 2Y, 5Y). The surface must be interpolated to arbitrary strikes and maturities.

### 18.6.2 Interpolation methods

- **SVI per expiry:** fit SVI to each expiry's smile, then interpolate across expiries (e.g., cubic spline in total variance).
- **SABR per expiry:** fit SABR to each expiry, then interpolate parameters across expirages.
- **Arbitrage-free interpolation:** ensure the interpolated surface satisfies no-arbitrage conditions (calendar, butterfly).
- **Local vol:** compute local vol from the interpolated surface via Dupire — the local vol surface is smoother than the implied vol surface.

### 18.6.3 Extrapolation

For strikes beyond the traded range, extrapolate the smile using a model (SVI, SABR) or a flat extrapolation of the wing vols. The extrapolation affects the pricing of far-OTM exotics (deep barriers, far digitals) — a key source of model risk.

## 18.7 Calibration Validation

### 18.7.1 Out-of-sample testing

A good calibration should not only fit the calibration instruments but also price out-of-sample instruments consistently. For example, calibrate to vanillas and test on exotics (barriers, Asians) — the model should produce reasonable prices that are consistent with market quotes (if available).

### 18.7.2 Parameter stability

The calibrated parameters should be stable over time — small changes in market data should not cause large changes in parameters. Unstable parameters indicate overfitting or model misspecification.

### 18.7.3 Hedge ratio testing

The model's hedge ratios (Greeks) should be realistic — compare model Greeks to market-implied Greeks (from option prices). Unrealistic Greeks indicate model misspecification or poor calibration.

### 18.7.4 Backtesting

Backtest the model on historical data — calibrate to the surface at time $t$, price options at time $t+1$, and compare to market prices. The model should produce prices that are within bid-ask spreads.

## 18.8 Summary

Model calibration fits a pricing model to the implied volatility surface. SABR is a stochastic vol model for a single rate with a closed-form implied vol formula; SVI is an arbitrage-free parameterization of the smile; local vol is a deterministic vol function calibrated via Dupire's equation; stochastic-local vol combines both for realistic dynamics. The calibration must balance fit (matching the surface) with stability (parameter robustness) and consistency (pricing exotics correctly). The choice of calibration model depends on the product — SABR for rates, SVI for surface construction, SLV for equity exotics.

## 18.9 SABR in Detail

### 18.9.1 Model dynamics

The SABR model (Hagan et al., 2002) is a stochastic volatility model for a single forward rate or swap rate:

$$dF = \alpha F^\beta \, dW_1, \qquad d\alpha = \nu \alpha \, dW_2, \qquad \mathrm{Corr}(dW_1, dW_2) = \rho,$$

where $F$ is the forward rate/swap rate, $\alpha$ is the volatility, $\beta$ is the elasticity (0 = normal, 1 = lognormal), $\nu$ is the vol-of-vol, and $\rho$ is the correlation between rate and vol.

### 18.9.2 The SABR formula

Hagan et al. derived an approximate closed-form formula for the implied Black vol under SABR:

$$\sigma_B(K, F) = \frac{\alpha}{(FK)^{(1-\beta)/2}\left[1 + \frac{(1-\beta)^2}{24}\ln^2(F/K) + \frac{(1-\beta)^4}{1920}\ln^4(F/K)\right]} \cdot \frac{z}{\chi(z)} \cdot \left\{1 + \left[\frac{(1-\beta)^2}{24}\frac{\alpha^2}{(FK)^{1-\beta}} + \frac{1}{4}\frac{\rho\beta\nu\alpha}{(FK)^{(1-\beta)/2}} + \frac{2-3\rho^2}{24}\nu^2\right]T\right\},$$

where $z = \frac{\nu}{\alpha}(FK)^{(1-\beta)/2}\ln(F/K)$ and $\chi(z) = \ln\left(\frac{\sqrt{1-2\rho z + z^2} + z - \rho}{1-\rho}\right)$.

The formula is accurate for $\alpha \sqrt{T} \ll 1$ and $\nu \sqrt{T} \ll 1$ — typically good for short-dated options and moderate vols.

### 18.9.3 Calibration

SABR has four parameters ($\alpha, \beta, \rho, \nu$) per forward rate/swap rate. The calibration:

1. **Fix $\beta$:** typically $\beta = 0$ (normal) for rates or $\beta = 0.5$ for equity/FX.
2. **Calibrate $\alpha$:** to the ATM vol (the at-the-money implied vol determines $\alpha$).
3. **Calibrate $\rho$:** to the risk reversal (the skew — the difference between OTM call and put vols).
4. **Calibrate $\nu$:** to the butterfly (the smile curvature — the difference between ATM and OTM vols).

This is the **Hagan calibration** — a simple, fast calibration that works well for a single expiry. For multiple expiries, calibrate each expiry separately or use a term structure of parameters.

### 18.9.4 SABR limitations

- **No dynamics:** SABR is a static model — it calibrates to the surface but does not specify the dynamics of the surface over time. For hedging exotics, one needs a dynamic model (e.g., SABR with stochastic vol, or a full stochastic vol model).
- **Arbitrage:** the SABR formula can produce arbitrage for extreme parameters — the implied density can be negative for very OTM options.
- **Single rate:** SABR models one rate at a time — for multi-rate exotics (CMS, callable bonds), need a multi-rate model (e.g., SABR-LMM).

## 18.10 SVI in Detail

### 18.10.1 Definition

SVI (Stochastic Volatility Inspired) is a **parameterization of the implied variance smile**, not a model. It provides a flexible, arbitrage-free way to fit the smile for a single expiry:

$$w(k) = a + b\left(\rho(k - m) + \sqrt{(k - m)^2 + \sigma^2}\right),$$

where $w(k) = \sigma_{implied}^2(k) \cdot T$ is the total implied variance at log-strike $k = \ln(K/F)$, and $(a, b, \rho, m, \sigma)$ are the parameters. $b > 0$ controls the overall level, $\rho \in (-1, 1)$ controls the skew, $m$ controls the location, $\sigma > 0$ controls the smile curvature, and $a$ is a shift.

### 18.10.2 Properties

- **Arbitrage-free:** SVI can be constrained to satisfy no-arbitrage conditions (Gatheral & Jacquier, 2014) — the parameters must satisfy $b(1 + |\rho|) \le 4/\sqrt{T}$ and $b \sigma (1 + |\rho|) \le 4$ for calendar arbitrage-free, and additional conditions for butterfly arbitrage.
- **Flexible:** SVI can fit a wide range of smiles — from flat to steep skew to pronounced smile.
- **Fast:** SVI is a simple formula — calibration is fast (5 parameters per expiry).

### 18.10.3 Calibration

SVI is calibrated to the implied variance smile for each expiry separately. The calibration is a least-squares fit to the market implied variances, subject to no-arbitrage constraints. For a full surface, calibrate each expiry and then interpolate across expiries.

### 18.10.4 SVI vs. SABR

- **SABR:** a model with dynamics (stochastic vol) — can be used for pricing exotics, not just fitting the surface.
- **SVI:** a parameterization — only fits the surface, no dynamics.

For pricing exotics, SABR (or a full stochastic vol model) is needed; SVI is used for surface construction and interpolation.

## 18.11 Local Volatility in Detail

### 18.11.1 Definition

Local volatility is a model where the volatility $\sigma_{local}(S, t)$ depends on the current spot price and time — $dS/S = r dt + \sigma_{local}(S,t) dW$. The local vol surface is calibrated to the implied vol surface via **Dupire's equation**:

$$\sigma_{local}^2(K, T) = \frac{\frac{\partial C}{\partial T} + rK\frac{\partial C}{\partial K}}{\frac{1}{2}K^2\frac{\partial^2 C}{\partial K^2}},$$

where $C(K,T)$ is the call price at strike $K$ and maturity $T$. Dupire's equation relates the local vol to the derivatives of the call price surface — in practice, one computes the implied vol surface, converts to call prices, and applies Dupire's formula.

### 18.11.2 Calibration

Local vol calibration is **exact** — it reproduces the implied vol surface by construction (for European options). The challenge is:

- **Stability:** Dupire's formula involves second derivatives of call prices — small errors in the surface are amplified.
- **Dynamics:** local vol is a deterministic function of $(S,t)$ — it does not capture the stochastic nature of volatility. For hedging exotics, local vol can produce unrealistic hedge ratios (the "local vol smile dynamics" problem).
- **Exotic pricing:** local vol prices exotics consistently with the vanilla surface but may produce unrealistic prices for path-dependent exotics (barriers, Asians) because it does not capture vol-of-vol.

### 18.11.3 Local vol vs. stochastic vol

- **Local vol:** deterministic vol as a function of $(S,t)$ — fits the surface exactly but has wrong dynamics.
- **Stochastic vol:** random vol — captures vol-of-vol but may not fit the surface exactly.
- **Stochastic-local vol:** combine both — $\sigma_{local}(S,t) \times \sigma_{stoch}(t)$ — fits the surface and captures dynamics. The industry standard for equity exotics.

## 18.12 Stochastic-Local Volatility in Detail

### 18.12.1 Definition

Stochastic-local vol (SLV) combines local vol (for the smile) with stochastic vol (for the dynamics):

$$dS/S = r dt + \sigma_{local}(S,t) \cdot \sqrt{v_t} \cdot dW_1, \qquad dv_t = \kappa(\bar v - v_t)dt + \xi\sqrt{v_t}dW_2, \quad \mathrm{Corr}(dW_1,dW_2) = \rho.$$

The local vol component $\sigma_{local}(S,t)$ is calibrated to the implied vol surface (via Dupire or a calibration routine); the stochastic vol component $v_t$ captures the vol-of-vol and the dynamics of the surface.

### 18.12.2 Calibration

SLV calibration is a two-step process:

1. **Calibrate the stochastic vol parameters** ($\kappa, \bar v, \xi, \rho$) to the ATM vol term structure and the vol-of-vol.
2. **Calibrate the local vol surface** $\sigma_{local}(S,t)$ to the full implied vol surface, conditional on the stochastic vol parameters.

This is typically done by Monte Carlo simulation — simulate the SLV model, compute implied vols, and adjust the local vol surface to match the market. The calibration is computationally intensive but produces a model that fits the surface and has realistic dynamics.

### 18.12.3 Applications

SLV is the industry standard for pricing equity exotics (barriers, Asians, lookbacks, cliquets) because it:

- Fits the implied vol surface exactly (via local vol).
- Captures the dynamics of the surface (via stochastic vol).
- Produces realistic hedge ratios for exotics.

## 18.13 Implied Volatility Surface Construction in Detail

### 18.13.1 Market data

The market provides implied vols for a discrete set of strikes and maturities — typically quoted by delta (10-delta, 25-delta, ATM) and expiry (1M, 3M, 6M, 1Y, 2Y, 5Y). The surface must be interpolated to arbitrary strikes and maturities.

### 18.13.2 Interpolation methods

- **SVI per expiry:** fit SVI to each expiry's smile, then interpolate across expiries (e.g., cubic spline in total variance).
- **SABR per expiry:** fit SABR to each expiry, then interpolate parameters across expirages.
- **Arbitrage-free interpolation:** ensure the interpolated surface satisfies no-arbitrage conditions (calendar, butterfly).
- **Local vol:** compute local vol from the interpolated surface via Dupire — the local vol surface is smoother than the implied vol surface.

### 18.13.3 Extrapolation

For strikes beyond the traded range, extrapolate the smile using a model (SVI, SABR) or a flat extrapolation of the wing vols. The extrapolation affects the pricing of far-OTM exotics (deep barriers, far digitals) — a key source of model risk.

## 18.14 Calibration Validation in Detail

### 18.14.1 Out-of-sample testing

A good calibration should not only fit the calibration instruments but also price out-of-sample instruments consistently. For example, calibrate to vanillas and test on exotics (barriers, Asians) — the model should produce reasonable prices that are consistent with market quotes (if available).

### 18.14.2 Parameter stability

The calibrated parameters should be stable over time — small changes in market data should not cause large changes in parameters. Unstable parameters indicate overfitting or model misspecification.

### 18.14.3 Hedge ratio testing

The model's hedge ratios (Greeks) should be realistic — compare model Greeks to market-implied Greeks (from option prices). Unrealistic Greeks indicate model misspecification or poor calibration.

### 18.14.4 Backtesting

Backtest the model on historical data — calibrate to the surface at time $t$, price options at time $t+1$, and compare to market prices. The model should produce prices that are within bid-ask spreads.

## 18.15 Calibration Best Practices

### 18.15.1 Model selection

Choose the calibration model based on the product — SABR for rates, SVI for surface construction, SLV for equity exotics. The model must fit the surface exactly for vanillas and produce consistent prices for exotics.

### 18.15.2 Calibration robustness

- **Regularization:** add a penalty term to the calibration objective to prevent overfitting — the penalty should be small enough to allow a good fit but large enough to prevent instability.
- **Parameter constraints:** constrain parameters to reasonable ranges (e.g., $\rho \in (-1, 1)$, $\nu > 0$) to prevent unrealistic values.
- **Multi-start optimization:** use multiple starting points to avoid local minima — the calibration objective is typically non-convex.

### 18.15.3 Calibration monitoring

Monitor the calibration over time — track the calibrated parameters, the fit quality, and the parameter stability. If the calibration deteriorates (parameters become unstable, fit quality declines), investigate the cause — market data issues, model misspecification, or implementation bugs.

## 18.16 Calibration in Practice

### 18.16.1 Model selection

The choice of calibration model depends on the product:

- **Rates:** SABR per expiry — for swaption/cap vol surfaces.
- **Equity:** SLV or SABR — for exotic option pricing.
- **FX:** SABR or local vol — for FX vol surfaces.
- **Credit:** Gaussian copula with base correlation — for CDO tranches.

### 18.16.2 Calibration workflow

1. **Market data:** collect implied vols for liquid instruments (vanillas, swaptions, caps).
2. **Model selection:** choose the calibration model based on the product and market.
3. **Calibration:** fit the model parameters to the market data — minimize the squared differences between model and market implied vols.
4. **Validation:** check the calibrated model against out-of-sample instruments and theoretical bounds.
5. **Monitoring:** monitor the calibration over time — track parameter stability and fit quality.

### 18.16.3 Calibration challenges

- **Non-convexity:** the calibration objective is typically non-convex — multiple local minima may exist.
- **Overfitting:** too many parameters fit the surface exactly but produce unstable prices for exotics.
- **Parameter stability:** small changes in market data should not cause large changes in calibrated parameters.
- **Exotic pricing:** the calibrated model must price exotics consistently with the vanilla surface.

**References:** Hagan, Kumar, Lesniewski & Woodward (2002), "Managing smile risk"; Gatheral & Jacquier (2014), "Arbitrage-free SVI volatility surfaces"; Dupire (1994), "Pricing with a smile"; Berestycki, Busca & Florent (2002), "Computing the implied volatility in stochastic volatility models"; Lipton & McGhee (2002), "The vol smile problem"; Bergomi (2016), *Stochastic Volatility Modeling*; Piterbarg (2010), *Funding Beyond Discounting*.
