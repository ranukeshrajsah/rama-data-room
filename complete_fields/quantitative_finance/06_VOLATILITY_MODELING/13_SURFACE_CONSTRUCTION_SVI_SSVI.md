---
title: "Volatility Surface Construction: SVI, SSVI, and No-Arbitrage Constraints"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/13_SURFACE_CONSTRUCTION_SVI_SSVI.md
document_type: document
last_reviewed: 2026-11-30
asymptotic_behavior: "as $|k| \\to \\infty$,"
atm_point: "at $k = m$ (which is not necessarily $k=0$), $w(m) = a + b\\sigma_{SVI}$. The actual ATM total variance $w(0)$ must be computed from the formula."
---
# Volatility Surface Construction: SVI, SSVI, and No-Arbitrage Constraints

## 1. Introduction

A volatility surface is the map $(K,T) \mapsto \sigma_{IV}(K,T)$ — or in log-moneyness coordinates $(k,T) \mapsto w(k,T)/T$ where $w = \sigma_{IV}^2 T$ is total implied variance. Constructing a surface from sparse, noisy market quotes that is simultaneously accurate, smooth, and **free of arbitrage** is one of the central practical problems in quantitative finance. This chapter develops the two dominant modern parameterizations — **SVI** (Stochastic Volatility Inspired) and **SSVI** (Surface SVI) — the no-arbitrage constraints they must satisfy, and the calibration workflow used in production systems.

## 2. Total Implied Variance

### 2.1 Why total variance?

The natural coordinate for surface analysis is **total implied variance** $w(k,T) = \sigma_{IV}^2(k,T)\,T$, not implied variance itself. Reasons:

- $w$ is the quantity that appears in the Breeden–Litzenberger formula for risk-neutral densities.
- Calendar arbitrage constraints are simplest in terms of $w$: for fixed $k$, $w(k,T)$ must be non-decreasing in $T$.
- The Lee moment formula bounds $w$ directly.
- SVI/SSVI are defined on $w$, not $\sigma_{IV}$.

### 2.2 The SVI parameterization

Gatheral and Jacquier (2014) proposed the **SVI** form for a single slice (fixed $T$):

$$
w(k) = a + b\bigl[\rho(k-m) + \sqrt{(k-m)^2 + \sigma_{SVI}^2}\bigr],
$$

with five parameters: $a \ge 0$ (vertical level), $b \ge 0$ (angle/slope scale), $\rho \in [-1,1]$ (skew), $m$ (horizontal shift), $\sigma_{SVI} > 0$ (smile curvature). Here $\sigma_{SVI}$ is *not* implied volatility — it is the SVI curvature parameter, unfortunately sharing the symbol.

**Asymptotic behavior:** as $|k| \to \infty$,

$$
w(k) \sim a + b(1+\rho)(k-m) \quad (k\to+\infty), \qquad
w(k) \sim a - b(1-\rho)(k-m) \quad (k\to-\infty).

$$

So the right wing slope is $b(1+\rho)$ and the left wing slope is $b(1-\rho)$ — the asymmetry between wings is controlled by $\rho$.

**ATM point:** at $k = m$ (which is not necessarily $k=0$), $w(m) = a + b\sigma_{SVI}$. The actual ATM total variance $w(0)$ must be computed from the formula.

### 2.3 SVI no-arbitrage conditions

For a single SVI slice to be free of butterfly arbitrage, the function $g(k)$ defined by

$$
g(k) = \bigl(1 - \tfrac{k w'(k)}{2w(k)}\bigr)^2 - \tfrac{w'(k)^2}{4}\Bigl(\tfrac{1}{w(k)} + \tfrac14\Bigr) + \tfrac12 w''(k)
$$

must satisfy $g(k) \ge 0$ for all $k$. For SVI, this can be checked numerically; sufficient conditions include $b(1+|\rho|) \le 4$ and $b\,\sigma_{SVI}(1+|\rho|) \le 4$... more precisely, the condition $\theta \varphi(\theta)(1+|\rho|) < 4$ in SSVI terms. The Lee bound requires the asymptotic slopes to satisfy $b(1\pm\rho) \le 2$ in the appropriate normalization.






## 3. SSVI: Surface SVI

### 3.1 The SSVI definition

SSVI extends SVI to a full surface by letting the parameters depend on the ATM total variance $\theta_t = w(0,t)$:

$$
w(k,\theta_t) = \frac{\theta_t}{2}\Bigl(1 + \rho\,\varphi(\theta_t)\,k + \sqrt{(\varphi(\theta_t)\,k + \rho)^2 + 1 - \rho^2}\Bigr),
$$

where $\varphi: \mathbb{R}_+ \to \mathbb{R}_+$ is a function of $\theta_t$. The natural power-law choice is

$$
\varphi(\theta) = \frac{\eta}{\theta^\gamma}, \qquad \eta > 0,\ 0 \le \gamma < 1.
$$

The parameters of the surface are then $(\rho, \eta, \gamma)$ plus the ATM total variance curve $\theta_t$ — a very parsimonious representation.

### 3.2 SSVI no-arbitrage conditions

Gatheral and Jacquier (2014) proved that SSVI is free of static arbitrage (calendar and butterfly) iff:

$$
\theta_t\,\varphi(\theta_t)\,(1+|\rho|) < 4 \quad \text{for all } t,
$$

and

$$
0 \le \partial_t \theta_t \le \frac{4}{\varphi(\theta_t)(1+|\rho|)}.
$$

For the power-law $\varphi(\theta) = \eta/\theta^\gamma$, the first condition becomes $\eta\,\theta^{1-\gamma}(1+|\rho|) < 4$. Since $\theta$ varies with $t$, this must hold at the maximum $\theta$ (usually the longest maturity).

The second condition — $\partial_t\theta_t \le 4/(\varphi(\theta_t)(1+|\rho|))$ — limits how fast ATM total variance can grow with maturity. In practice, the ATM term structure $\theta_t$ is fit to market data first, then $\eta$ and $\gamma$ are chosen to satisfy the constraint.

### 3.3 Natural SSVI ($\gamma = 0$)

The simplest case is $\gamma = 0$, giving $\varphi(\theta) = \eta$ constant. This is called **natural SSVI**. The conditions become:

$$
\theta_{max}\,\eta(1+|\rho|) < 4, \qquad
\partial_t\theta_t \le \frac{4}{\eta(1+|\rho|)}.
$$

Natural SSVI has only 3 parameters ($\rho$, $\eta$, plus the ATM curve) and fits equity index surfaces remarkably well.

## 4. Calibration Workflow

### 4.1 Step 1: Extract market implied variances

From option quotes (calls and puts), compute implied volatilities using a robust inversion (Brent's method or Newton with a good initial guess). Convert to total variance $w = \sigma_{IV}^2 T$ and log-moneyness $k = \log(K/F_T)$. Filter out illiquid quotes (wide bid-ask, low open interest) and outliers.

### 4.2 Step 2: Fit the ATM term structure

Fit $\theta_t = w(0,t)$ to the market ATM total variances across maturities. Common choices:

- **Piecewise linear** in $\sqrt{T}$ or $T$.
- **Parametric:** $\theta_t = a + b(1 - e^{-ct})/c$ (exponential approach to long-run).
- **SSVI-consistent:** ensure $\partial_t\theta_t$ satisfies the arbitrage bound.

### 4.3 Step 3: Fit the skew and smile parameters

For each maturity slice, fit the SSVI parameters $(\rho, \eta, \gamma)$ to the market implied variances across strikes. This is typically done by minimizing a weighted sum of squared differences:

$$
\min_{\rho,\eta,\gamma} \sum_{i,j} w_{ij}\bigl(w^{model}(k_{ij},t_j) - w^{mkt}(k_{ij},t_j)\bigr)^2,
$$

with weights $w_{ij}$ proportional to inverse bid-ask spread or vega. The parameters can be fit globally (same $\rho,\eta,\gamma$ for all maturities) or slice-by-slice (different parameters per maturity, then interpolated).

### 4.4 Step 4: Arbitrage check and repair

After fitting, verify:

- **Calendar arbitrage:** $\partial_T w(k,T) \ge 0$ for all $k,T$ — check numerically on a grid.
- **Butterfly arbitrage:** $g(k) \ge 0$ for all $k$ in each slice — check numerically.
- **Lee bounds:** asymptotic slopes $\le 2$ — check analytically.

If violations are found, adjust parameters (reduce $\eta$ or $|\rho|$, smooth $\theta_t$) or apply an arbitrage-removal algorithm (e.g., Gatheral's "most likely path" or the Roper/Avellaneda repair).

## 5. Alternative Parameterizations

### 5.1 Slice-by-slice SVI

Fit each maturity independently with 5-parameter SVI. Pros: maximum flexibility per slice. Cons: no guarantee of calendar arbitrage across slices; more parameters to manage.

### 5.2 Polynomial in delta

For FX markets, the Malz (1997) formula fits implied vol as a quadratic in delta:

$$
\sigma_{IV}(\Delta) = a + b(\Delta - 0.5) + c(\Delta - 0.5)^2,
$$

which is simple and fits FX smiles well but has no no-arbitrage guarantees.

### 5.3 Vanna-volga

The vanna-volga method (see the chapter on vanna-volga) constructs the smile from three liquid options (ATM, 25-delta risk reversal, 25-delta butterfly) using second-order Greeks. It is fast and intuitive but does not guarantee no-arbitrage for extreme strikes.

## 6. Extrapolation and Interpolation

### 6.1 Strike interpolation

Between quoted strikes, use cubic splines in $k$ on total variance $w$ (not on implied vol, to preserve calendar arbitrage properties). For SSVI, the functional form provides natural interpolation.

### 6.2 Strike extrapolation

Beyond the quoted range, SSVI extrapolates naturally with the correct asymptotic behavior (linear wings). For slice-by-slice SVI, extrapolation requires care to respect Lee bounds.

### 6.3 Maturity interpolation

Between quoted maturities, interpolate $\theta_t$ and the SSVI parameters. For $\theta_t$, linear interpolation in $\sqrt{T}$ is common; for parameters, linear or smooth interpolation.

### 6.4 Short-end behavior

For very short maturities ($T < 1$ week), the surface is dominated by event risk (earnings, FOMC). SSVI may not capture the discontinuities; special handling (e.g., adding a jump component or using a separate short-end parameterization) is needed.

## 7. Worked Examples

### 7.1 SSVI fit to SPX

For SPX with $T = 1$ month, suppose $\theta_t = 0.04$ (20% vol), $\rho = -0.6$, $\eta = 1.5$, $\gamma = 0$. The SSVI parameters give $\varphi(0.04) = 1.5$ (natural SSVI). At $k = -0.1$ (10% OTM put):

$$
w(-0.1, 0.04) = \frac{0.04}{2}\Bigl(1 + (-0.6)(1.5)(-0.1) + \sqrt{(1.5(-0.1) + (-0.6))^2 + 1 - 0.36}\Bigr)
= 0.02\Bigl(1 + 0.09 + \sqrt{(-0.75)^2 + 0.64}\Bigr)
= 0.02\Bigl(1.09 + \sqrt{0.5625 + 0.64}\Bigr)
= 0.02(1.09 + 1.097) = 0.0439.
$$

Implied vol: $\sigma_{IV} = \sqrt{0.0439/0.0833} = \sqrt{0.527} \approx 22.6\%$ — higher than ATM 20%, consistent with equity skew.

### 7.2 Calendar arbitrage detection

Suppose $w(k=0, T_1) = 0.01$ for $T_1 = 0.25$ and $w(k=0, T_2) = 0.009$ for $T_2 = 0.5$. Since $w$ decreased with $T$, there is calendar arbitrage. The fix: adjust $\theta_t$ to be non-decreasing, or reduce the long-maturity parameters.

## 8. Summary

Volatility surface construction requires parameterizations that are both flexible enough to fit market data and constrained enough to avoid arbitrage. SVI provides a flexible slice-by-slice fit; SSVI extends it to a full surface with provable no-arbitrage conditions. The calibration workflow — extract implied variances, fit ATM term structure, fit skew/smile parameters, check arbitrage — is standard in production systems. The key insight: **total implied variance $w(k,T)$ is the natural coordinate**, and its constraints (calendar monotonicity, butterfly convexity, Lee bounds) are non-negotiable.

## 9. References

- Gatheral, J. (2006). *The Volatility Surface: A Practitioner's Guide*. Wiley.
- Gatheral, J., & Jacquier, A. (2014). "Arbitrage-free SVI Volatility Surfaces." *Quantitative Finance* 14(1), 59–71.
- Lee, R. W. (2004). "The Moment Formula for Implied Volatility at Extreme Strikes." *Mathematical Finance* 14(3), 469–480.
- Malz, A. M. (1997). "Foreign Exchange Option Pricing with a Smile." *Risk*, October.
