---
title: "Volatility of Volatility, Smile Dynamics, and Exotic Volatility Products"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/14_VOL_OF_VOL_AND_EXOTIC_VOL_PRODUCTS.md
document_type: document
last_reviewed: 2026-11-30
---
# Volatility of Volatility, Smile Dynamics, and Exotic Volatility Products

## 1. Introduction

**Volatility of volatility** (vol-of-vol) is the second-order risk in volatility modeling: not just that volatility is uncertain, but that the *uncertainty itself* is uncertain. In stochastic volatility models, vol-of-vol is the parameter controlling the diffusion of the variance process — $\xi$ in Heston, $\nu$ in SABR, $\eta$ in Bergomi. It determines the curvature of the volatility smile, the price of volatility derivatives, and the dynamics of the volatility surface. This chapter develops vol-of-vol theory, its impact on option prices and surface dynamics, and the exotic volatility products that trade vol-of-vol risk.

## 2. Vol-of-Vol in Stochastic Volatility Models

### 2.1 Definition and parameterization

In the Heston model

$$
dv_t = \kappa(\theta - v_t)dt + \xi\sqrt{v_t}\,dW_t^2,
$$

the **vol-of-vol** is $\xi$: the instantaneous volatility of the variance process. A larger $\xi$ means variance is more volatile — the variance process has fatter tails and more extreme excursions. In SABR, vol-of-vol is $\nu$; in Bergomi, it is $\eta$; in rough volatility models, it is also $\eta$ (the vol-of-vol of the forward variance curve).

### 2.2 Empirical magnitude

Vol-of-vol is high in equity markets: the annualized volatility of realized variance is typically 50–100% of the variance level. For example, if variance $v = 0.04$ (20% vol), the vol-of-vol $\xi = 0.3$ implies variance shocks of $0.3\sqrt{0.04} = 0.06$ per year — a 30% relative vol-of-vol. This is much higher than the vol-of-vol in interest rates (where $\nu \approx 0.3$–$0.5$ in SABR but the underlying vol is lower).

### 2.3 Vol-of-vol and smile curvature

Vol-of-vol is the primary determinant of **smile curvature** (the butterfly wing). In Heston, increasing $\xi$ makes the smile more curved — options at all strikes become more expensive relative to ATM. This is because higher vol-of-vol means more uncertainty about future volatility, which increases the value of convexity (options).

The relationship is approximately:

$$
\text{Smile curvature} \propto \xi^2 \cdot T \quad \text{(for small } T\text{)}.

$$

For short maturities, even modest vol-of-vol produces significant curvature. For long maturities, mean reversion dampens the effect.

### 2.4 Vol-of-vol and skew

Vol-of-vol also affects skew indirectly: higher $\xi$ with fixed $\rho$ can produce a steeper skew because the variance process has more extreme excursions, which interact with the correlation $\rho$ to produce larger asymmetry. However, the primary skew determinant is $\rho$ (correlation between spot and variance shocks).

## 3. Vol-of-Vol and Volatility Surface Dynamics

### 3.1 Sticky strike vs sticky delta revisited

The dynamics of the volatility surface — how it moves when spot moves — depend on vol-of-vol. In models with high vol-of-vol, the surface is more "sticky delta" (the smile moves with spot); in models with low vol-of-vol, it is more "sticky strike" (the smile is fixed in strike). Empirically, equity index surfaces exhibit a mix: short-dated smiles are closer to sticky delta, long-dated closer to sticky moneyness.

### 3.2 Vol-of-vol and forward smile

The **forward smile** — the implied volatility for a forward-starting option — depends on vol-of-vol. In models with high vol-of-vol, forward smiles are more curved because the variance process has more room to move. This affects the pricing of cliquets, autocallables, and other forward-volatility products.

### 3.3 Vol-of-vol and variance swaps

Vol-of-vol affects variance swap prices through the **convexity** of the variance payoff. A variance swap pays realized variance; its price is the expected realized variance under $\mathbb{Q}$. Higher vol-of-vol increases the variance of realized variance, which affects the price of options on variance (volatility swaps, variance options) but not the variance swap itself (which is linear in variance).

## 4. Vol-of-Vol Derivatives

### 4.1 Options on VIX

VIX options are the most liquid vol-of-vol derivatives. The VIX index itself is volatile (annualized vol-of-vol ~80%), so VIX options have their own smile and skew. VIX calls are expensive because they protect against vol spikes (vol-of-vol risk). The VIX smile reflects the market's pricing of vol-of-vol.

### 4.2 Variance options

Options on realized variance (variance calls/puts) directly trade vol-of-vol. A variance call pays $\max(\frac{1}{T}\int \sigma_t^2 dt - K, 0)$ — it profits if realized variance exceeds strike. These are priced using stochastic volatility models; the vol-of-vol parameter is crucial for the price.

### 4.3 Volatility swaps on volatility

A volatility swap on VIX pays realized VIX minus strike — a bet on the volatility of volatility itself. These are rare but theoretically interesting.

### 4.4 Dispersion and correlation trades

Dispersion trades (index vs component vol) implicitly trade vol-of-vol: index vol is lower than component vol due to diversification, and the difference depends on correlation dynamics and vol-of-vol. Correlation swaps pay realized correlation minus strike.

## 5. Estimation and Calibration

### 5.1 Calibrating vol-of-vol

Vol-of-vol is estimated by fitting stochastic volatility models to the option surface. The smile curvature identifies vol-of-vol: steeper curvature → higher vol-of-vol. For Heston, the calibration minimizes the squared difference between model and market implied variances across strikes and maturities, with $\xi$ as a free parameter.

### 5.2 Time-series estimation

Vol-of-vol can also be estimated from time series of realized variance:

$$
\widehat{\text{vol-of-vol}} = \operatorname{Std}\Bigl(\frac{RV_t}{\bar{RV}}\Bigr) \times \sqrt{252},
$$

the annualized standard deviation of relative realized variance. For SPX, this is typically 50–100%.

### 5.3 Implied vol-of-vol

The VIX's own volatility (sometimes called "VVIX" or "VIX of VIX") is a market measure of vol-of-vol. VVIX futures and options trade this directly.

## 6. Worked Examples

### 6.1 Vol-of-vol and smile curvature

For Heston with $v_0 = 0.04$, $\kappa = 2$, $\theta = 0.04$, $\rho = -0.7$, $T = 0.25$: 

- With $\xi = 0.3$: 25-delta put IV ≈ 23%, 25-delta call IV ≈ 18%, ATM IV ≈ 20%. Smile curvature (put-call IV difference) ≈ 5 vol points.
- With $\xi = 0.6$: 25-delta put IV ≈ 26%, 25-delta call IV ≈ 17%, ATM IV ≈ 20.5%. Smile curvature ≈ 9 vol points.

Higher vol-of-vol produces a more curved smile — options at all strikes are more expensive relative to ATM.

### 6.2 VIX option pricing and vol-of-vol

A 3-month VIX call with strike 25 when VIX spot = 20: the option value depends on the expected future VIX and its volatility. If vol-of-vol is high (VIX is very volatile), the call is more valuable because there's more chance VIX will spike above 25. Models for VIX options (e.g., affine Volterra models) explicitly model the vol-of-vol of the VIX process.

### 6.3 Variance swap vs volatility swap

A variance swap pays realized variance $\frac{1}{T}\int \sigma_t^2 dt$; a volatility swap pays realized volatility $\sqrt{\frac{1}{T}\int \sigma_t^2 dt}$. The vol swap is convex in variance, so its price depends on the distribution of realized variance — which depends on vol-of-vol. Higher vol-of-vol → higher variance of realized variance → higher vol swap price relative to variance swap (the convexity correction is larger).

## 7. Challenges and Limitations

### 7.1 Identification problem

Vol-of-vol is hard to identify separately from other parameters. In Heston, $\xi$ affects both smile curvature and the dynamics of variance; disentangling them requires options at multiple maturities and the variance swap curve.

### 7.2 Model dependence

Different models imply different vol-of-vol dynamics. Rough volatility models have a different vol-of-vol structure than classical SV models. The choice of model affects vol-of-vol estimates and derivative prices.

### 7.3 Extreme events

Vol-of-vol spikes in crises (2008, 2020) — the uncertainty about volatility itself increases dramatically. Models calibrated in calm markets may underestimate vol-of-vol in crises, leading to underpriced tail protection.

## 8. Summary

Volatility of volatility is the second-order risk in volatility modeling, controlling smile curvature, forward smile dynamics, and the price of volatility derivatives. It is a key parameter in all stochastic volatility models ($\xi$ in Heston, $\nu$ in SABR, $\eta$ in Bergomi) and is estimated by calibrating to the option surface. Vol-of-vol derivatives — VIX options, variance options, dispersion trades — allow direct trading of this risk. The main challenges are identification (vol-of-vol is correlated with other parameters) and model dependence (different models imply different vol-of-vol dynamics).

## 9. References

- Bergomi, L. (2005). "Smile Dynamics II." *Risk*, September.
- Carr, P., & Wu, L. (2009). "Variance Risk Premiums." *Review of Financial Studies* 22(3), 1311–1341.
- Demeterfi, K., Derman, E., Kamal, M., & Zou, J. (1999). "More Than You Ever Wanted to Know About Volatility Swaps." *Goldman Sachs Quantitative Strategies Research Notes*.
- Gatheral, J. (2006). *The Volatility Surface: A Practitioner's Guide*. Wiley.
- Heston, S. L. (1993). "A Closed-Form Solution for Options with Stochastic Volatility..." *Review of Financial Studies* 6(2), 327–343.
