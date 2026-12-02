---
title: "Exotic Options I: Barrier, Asian, Lookback, and Digital Options"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/07_EXOTICS_BARRIER_ASIAN_LOOKBACK_DIGITAL.md
document_type: document
last_reviewed: 2026-11-30
parity_relations: "knock-in and knock-out options on the same underlying, strike, barrier, and maturity satisfy"
---
# Exotic Options I: Barrier, Asian, Lookback, and Digital Options

## 7.1 The Exotic Option Landscape

Exotic options are derivatives whose payoffs depend on more than just the terminal asset price — they depend on the path (barriers, Asians, lookbacks), on multiple assets (baskets, spreads, rainbows), on volatility (variance swaps, vol swaps), or on early exercise (Americans, Bermudans, cliquets, autocallables). This chapter covers the four most common single-asset path-dependent exotics: barrier, Asian, lookback, and digital options. Each has a distinct payoff structure, a distinct set of pricing methods, and distinct market applications. Understanding these four provides the foundation for the more complex structures (cliquets, autocallables, mountain ranges) covered in §8 and the multi-asset exotics covered in the basket/spread literature.

The key challenge for all path-dependent exotics is that the payoff is not a function of $S_T$ alone but of the entire path $\{S_t\}_{0 \le t \le T}$. This means: (1) closed-form solutions exist only for special cases (geometric Asians, continuous barrier/lookback under BS); (2) Monte Carlo is the general-purpose method but requires variance reduction; (3) PDE methods require augmenting the state space with path-dependent variables; (4) trees break recombination unless the path dependence is handled carefully.

## 7.2 Barrier Options

### 7.2.1 Definition and taxonomy

A barrier option's payoff is contingent on whether the underlying price crosses a specified barrier $H$ during the option's life. The taxonomy:

- **Knock-out (KO):** the option expires worthless if the barrier is hit. If not hit, it pays like a vanilla option.
- **Knock-in (KI):** the option comes into existence only if the barrier is hit. If not hit, it expires worthless.
- **Up vs. down:** the barrier is above (up) or below (down) the current spot.
- **Out vs. in:** KO vs. KI.
- **Rebate:** some barrier options pay a fixed rebate $R$ if the barrier is hit (for KO) or not hit (for KI).

The eight combinations give the standard barrier family: up-and-out call (UOC), up-and-in call (UIC), down-and-out call (DOC), down-and-in call (UIC... wait, DIC), down-and-out put (DOP), down-and-in put (DIP), up-and-out put (UOP), up-and-in put (UIP).

**Parity relations:** knock-in and knock-out options on the same underlying, strike, barrier, and maturity satisfy

$$C_{KI} + C_{KO} = C_{vanilla}, \qquad P_{KI} + P_{KO} = P_{vanilla}.$$

This is because exactly one of the two must pay off — either the barrier is hit (KI survives, KO dies) or it is not (KO survives, KI dies). This parity is useful for pricing: compute the KO price and subtract from vanilla to get KI, or vice versa.

### 7.2.2 Closed-form solutions under Black-Scholes

For **continuous monitoring** and constant volatility, barrier options have closed-form solutions (Reiner & Rubinstein, 1991; Hull, Ch. 26). The general formula for a down-and-out call with barrier $H < S_0$ is

$$C_{DO} = C_{BS}(S_0, K, T) - C_{BS}^{image}(S_0, K, T; H),$$

where $C_{BS}^{image}$ is the BS price of an option on an "image" asset with adjusted parameters. More precisely, the solution uses the **method of images**: the barrier condition $V(H,t) = 0$ is satisfied by subtracting the value of an option on a reflected asset $S' = H^2/S$.

The full Reiner–Rubinstein formula is complex but implementable; Haug's *The Complete Guide to Option Pricing Formulas* gives all eight barrier types with rebate adjustments. For **discrete monitoring** (e.g., daily), the closed-form is an infinite series (Broadie, Glasserman & Kou, 1997) or requires numerical methods — the continuous-monitoring formula underestimates the KO probability (and overestimates the KO price) because discrete monitoring misses intraday crossings.

**Worked example — down-and-out call.** $S_0 = 100$, $K = 100$, $H = 90$, $r = 0.05$, $\sigma = 0.2$, $T = 1$, continuous monitoring. The BS call is $C_{BS} = 10.45$. The probability of hitting 90 at some point during the year is substantial (~40–50%). The down-and-out call prices at approximately $C_{DO} \approx 6.5$–$7.5$ — roughly 30–40% less than vanilla. The down-and-in call (by parity) is $C_{DI} = C_{BS} - C_{DO} \approx 3$–$4$.

### 7.2.3 Pricing methods

**Monte Carlo:** simulate the path, check if the barrier is hit at each time step (or continuously via Brownian bridge), apply the payoff. Variance reduction is essential — use the vanilla option as a control variate (correlation ~0.9) and importance sampling to concentrate paths near the barrier. For continuous monitoring, use the **Brownian bridge correction**: between two simulated points $S_{t_i}, S_{t_{i+1}}$, the probability of crossing the barrier can be computed analytically, avoiding the bias of discrete monitoring.

**PDE:** solve the BS PDE with an additional boundary condition $V(H,t) = 0$ (for KO) or $V(H,t) = $ surviving value (for KI). For discrete monitoring, apply the boundary condition only at monitoring dates. This is exact for continuous monitoring and accurate for discrete with fine time steps.

**Trees:** on a binomial tree, prune nodes beyond the barrier (for KO) or track barrier-hit status (for KI). Recombination is preserved for single barriers but broken for double barriers.

**Analytical approximations:** for discrete monitoring, the Broadie–Glasserman–Kou (1997) formula adjusts the continuous barrier by an effective shift $H_{adj} = H e^{\pm \beta \sigma \sqrt{\Delta t}}$ where $\beta \approx 0.5826$ and $\Delta t$ is the monitoring interval.

### 7.2.4 Exotic barrier variants

- **Double barrier:** two barriers $H_{up} > S_0 > H_{down}$; the option knocks out if either is hit. Used for range-accrual and structured products. No simple closed form; requires PDE or MC.
- **Parisian options:** the barrier must be breached for a **continuous period** (e.g., 5 days) before knockout. This smooths the payoff and is used in structured products to avoid "barrier gaming." Priced by MC or PDE with an additional state variable (time since last breach).
- **Partial barrier / barrier with rebate:** pay a rebate $R$ at hit or maturity. The rebate can be European-style (paid at maturity) or American-style (paid at hit). Adjust the closed-form by adding the rebate's present value.
- **Forward-start barrier:** the barrier is set at a future date (e.g., $H = S_{t_1}$ for $t_1 < T$). Used in cliquets and autocallables.

## 7.3 Asian Options

### 7.3.1 Definition

An Asian option's payoff depends on the **average** of the underlying price over a period, not just the terminal price. The average can be:

- **Arithmetic:** $A_T = \frac{1}{n}\sum_{i=1}^n S_{t_i}$ (discrete) or $A_T = \frac{1}{T}\int_0^T S_t dt$ (continuous). Most common in markets.
- **Geometric:** $G_T = \exp\left(\frac{1}{n}\sum_{i=1}^n \ln S_{t_i}\right)$ or $\exp\left(\frac{1}{T}\int_0^T \ln S_t dt\right)$. Less common but has closed-form solutions.

The option can be a call ($\max(A_T - K, 0)$), put ($\max(K - A_T, 0)$), or more exotic (e.g., average strike, where the strike is the average).

**Market applications:** Asian options are used for commodities (where averaging reduces price volatility), FX (where corporates hedge recurring flows), and equity (where they reduce the impact of timing risk). They are cheaper than vanilla options because averaging reduces volatility.

### 7.3.2 Geometric Asian: closed-form solution

For a geometric Asian under GBM, the average $G_T$ is lognormal and the option has a closed-form price (Kemna & Vorst, 1990). The key insight: $\ln G_T = \frac{1}{n}\sum_{i=1}^n \ln S_{t_i}$ is a sum of jointly normal variables, hence normal. The effective forward and volatility are adjusted:

$$F_A = S_0 \exp\left(\left(r - q - \tfrac12\sigma^2\right)\frac{T}{2}\left(1 + \frac{1}{n}\right) + \tfrac12\sigma^2\frac{T}{3}\left(1 + \frac{1}{n}\right)\left(2 + \frac{1}{n}\right)\right),$$

$$\sigma_A^2 = \sigma^2\left[\frac{1}{3}\left(1 + \frac{1}{n}\right)\left(2 + \frac{1}{n}\right)\right] \cdot \frac{T}{n} \cdot \frac{1}{T} \cdot T = \sigma^2\left(\frac{1}{3} + \frac{1}{2n} + \frac{1}{6n^2}\right)T.$$

Wait — the standard result (Hull, Ch. 26) for a geometric Asian call with continuous averaging is:

$$C_{geo} = e^{-rT}\left[F_A N(d_1) - K N(d_2)\right],$$

where $F_A = S_0 \exp\left[\left(r - q - \frac{\sigma^2}{6}\right)T\right]$ (continuous) or the discrete analogue, and $d_{1,2} = \frac{\ln(F_A/K) \pm \tfrac12\sigma_A^2 T}{\sigma_A\sqrt{T}}$ with $\sigma_A^2 = \frac{\sigma^2}{3}$ for continuous averaging. For discrete averaging with $n$ points, the formulas are more complex but given in Haug.

The geometric Asian is always worth less than the arithmetic Asian (by Jensen's inequality, since $G \le A$), but the difference is small for typical parameters — usually <1% of the option price. This makes the geometric Asian an excellent **control variate** for pricing arithmetic Asians by Monte Carlo.

### 7.3.3 Arithmetic Asian: pricing methods

**Monte Carlo:** simulate the path, compute the arithmetic average, apply the payoff. Use the geometric Asian as a control variate (correlation ~0.99) for massive variance reduction. For discrete averaging, simulate at the fixing dates only; for continuous, simulate finely or use the Brownian bridge to compute the integral.

**PDE:** add the running average $A_t$ as a state variable. The 2D PDE in $(S, A)$ is

$$\frac{\partial V}{\partial t} + (r-q)S\frac{\partial V}{\partial S} + \frac{S - A}{t_{rem}}\frac{\partial V}{\partial A} + \frac{1}{2}\sigma^2S^2\frac{\partial^2 V}{\partial S^2} - rV = 0,$$

where $t_{rem}$ is the remaining averaging time. This is degenerate in the $A$ direction (no diffusion) but solvable. For discrete averaging, the $A$-derivative term is replaced by jumps at fixing dates.

**Approximations:**
- **Turnbull–Wakeman (1991):** approximate the arithmetic average as lognormal with matched first two moments. Compute $\mathbb{E}[A_T]$ and $\mathrm{Var}[A_T]$ analytically under GBM, then use a BS-like formula with adjusted forward and vol. Accurate to ~1% for typical parameters.
- **Levy (1992):** similar moment-matching but with a different adjustment; slightly more accurate for short maturities.
- **Curran (1994):** conditioning approximation — condition on the terminal price and compute the expected average analytically. More accurate but more complex.
- **Vorst (1992):** geometric approximation with a correction factor.

**Worked example — arithmetic Asian call.** $S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.2$, $T = 1$, monthly averaging ($n=12$). The geometric Asian price is ~$7.5$; the arithmetic Asian is ~$7.8$–$8.2$ (slightly higher due to Jensen's inequality). The vanilla call is $10.45$ — the Asian is ~25% cheaper because averaging reduces volatility by a factor of ~$\sqrt{3}$ for continuous averaging.

## 7.4 Lookback Options

### 7.4.1 Definition

A lookback option's payoff depends on the **extreme** (maximum or minimum) of the underlying price over the option's life:

- **Floating-strike lookback call:** $\max(S_T - \min_{t \le T} S_t, 0)$ — pays the rise from the minimum to the terminal price.
- **Floating-strike lookback put:** $\max(\max_{t \le T} S_t - S_T, 0)$ — pays the fall from the maximum to the terminal price.
- **Fixed-strike lookback call:** $\max(\max_{t \le T} S_t - K, 0)$ — pays the rise from a fixed strike to the maximum.
- **Fixed-strike lookback put:** $\max(K - \min_{t \le T} S_t, 0)$ — pays the fall from a fixed strike to the minimum.

Lookbacks are the most path-dependent of the standard exotics — the payoff depends on the entire path's extreme, not just the terminal value or average.

### 7.4.2 Closed-form solutions

For **continuous monitoring** under GBM, lookback options have closed-form solutions (Goldman, Sosin & Gatto, 1979; Conze & Viswanathan, 1991). The formulas involve the cumulative distribution function of the maximum/minimum of GBM, which has a known form (the reflection principle). For example, the floating-strike lookback call is

$$C_{float} = S_0 N(a_1) - m_0 e^{-rT}N(a_2) + \frac{\sigma^2 S_0}{2(r-q)}\left[\left(\frac{S_0}{m_0}\right)^{-2(r-q)/\sigma^2}N(-a_3) - e^{(r-q)T}N(-a_4)\right],$$

where $m_0 = \min_{t \le T} S_t$ is the running minimum, $a_1 = \frac{\ln(S_0/m_0) + (r-q+\frac12\sigma^2)T}{\sigma\sqrt{T}}$, etc. The formulas are given in Haug and Hull.

For **discrete monitoring**, the closed-form is an infinite series or requires numerical methods. The discrete lookback is cheaper than continuous (fewer opportunities to set the extreme) but the difference is small for daily monitoring.

### 7.4.3 Pricing methods

**Monte Carlo:** simulate the path, track the running min/max, compute the payoff. Variance reduction: use a vanilla option or a geometric average as a control variate. For continuous monitoring, use the Brownian bridge to compute the exact min/max between time steps.

**PDE:** add the running min/max as a state variable. The 2D PDE in $(S, m)$ for a lookback put is

$$\frac{\partial V}{\partial t} + (r-q)S\frac{\partial V}{\partial S} + \frac12\sigma^2S^2\frac{\partial^2 V}{\partial S^2} - rV = 0, \quad S \ge m,$$

with boundary condition $V(m,t) = $ payoff when $S = m$ (the minimum is updated). The domain is triangular ($m \le S$ for a put looking at the min), which simplifies the grid.

**Worked example — floating-strike lookback call.** $S_0 = 100$, $r = 0.05$, $\sigma = 0.2$, $T = 1$, $m_0 = 100$ (no prior minimum). The floating lookback call pays $S_T - \min S_t$ — it is always positive (since $S_T \ge \min S_t$) and can be large if the stock drops then recovers. The price is approximately $C_{float} \approx 12$–$15$ — significantly more than the vanilla call ($10.45$) because the lookback captures the full range of the path, not just the terminal move.

## 7.5 Digital Options

### 7.5.1 Definition

A digital (binary) option pays a fixed amount $\$1$ (or $\$100$) if a condition is met at expiry, and zero otherwise:

- **Cash-or-nothing call:** pays $\$1$ if $S_T > K$, zero otherwise.
- **Asset-or-nothing call:** pays $S_T$ if $S_T > K$, zero otherwise (equivalent to a call with zero strike plus a digital).
- **Cash-or-nothing put:** pays $\$1$ if $S_T < K$.
- **Asset-or-nothing put:** pays $S_T$ if $S_T < K$.

Digitals are the simplest exotics — their payoff is discontinuous, which makes them sensitive to volatility, gaps, and discrete monitoring.

### 7.5.2 Closed-form solutions

Under BS, the cash-or-nothing call price is

$$D_{call} = e^{-rT}N(d_2), \quad d_2 = \frac{\ln(S_0/K) + (r-q-\tfrac12\sigma^2)T}{\sigma\sqrt{T}}.$$

The asset-or-nothing call is $S_0 e^{-qT}N(d_1)$. The put versions use $N(-d_2)$ and $S_0 e^{-qT}N(-d_1)$.

**Put-call parity for digitals:** $D_{call} + D_{put} = e^{-rT}$ (the sum of the two digital prices is the discounted $\$1$ payoff, which is certain).

### 7.5.3 Pricing methods and challenges

**Monte Carlo:** simulate $S_T$, check if $S_T > K$, average the payoff. The discontinuity makes MC inefficient — most paths are either $0$ or $1$ with little variation. Variance reduction: use a vanilla option as a control variate (the digital is the limit of a call spread), or use importance sampling to concentrate paths near the strike.

**PDE:** the discontinuous payoff causes oscillations in the numerical solution. Use **Rannacher smoothing** (a few implicit steps at the start) or a **smoothed payoff** (replace the step function with a steep sigmoid). The PDE gives the digital price directly but requires fine grids near the strike.

**Fourier methods:** digitals are ideal for Fourier pricing — the characteristic function of $\ln S_T$ gives the digital price as a simple integral. This is one of the best use cases for COS/FFT methods.

**Barrier digitals:** a digital that knocks in/out at a barrier. Priced by MC or PDE with barrier conditions.

### 7.5.4 Applications

Digitals are used for: (1) **binary bets** on market direction (retail products); (2) **range accruals** in structured products (pay a coupon if the underlying stays in a range); (3) **volatility derivatives** (the VIX is essentially a digital on the S&P 500); (4) **credit derivatives** (digital default swaps pay $\$1$ on default).

**Worked example — cash-or-nothing call.** $S_0 = K = 100$, $r = 0.05$, $\sigma = 0.2$, $T = 1$, $q = 0$. Then $d_2 = (0 + 0.03)/0.2 = 0.15$, $N(0.15) = 0.5596$, so $D_{call} = e^{-0.05}(0.5596) = 0.532$. The digital call costs $53.2\%$ of $\$1$ — it is essentially a bet that the stock finishes above strike, with probability ~56% under risk-neutral measure. The corresponding asset-or-nothing call is $S_0 N(d_1) = 100(0.6368) = 63.68$ — wait, that's not right. Asset-or-nothing pays $S_T$ if $S_T > K$, so its price is $e^{-rT}\mathbb{E}[S_T \mathbf{1}_{S_T > K}] = S_0 e^{-qT}N(d_1) = 100(0.6368) = 63.68$. This is the price of receiving $S_T$ (not $\$1$) conditional on $S_T > K$.

## 7.6 Summary

Barrier, Asian, lookback, and digital options are the four foundational path-dependent exotics. Barrier options depend on whether a barrier is crossed; Asians on the average; lookbacks on the extreme; digitals on a binary condition. Each has closed-form solutions under Black-Scholes for continuous monitoring (barriers, lookbacks) or special cases (geometric Asians, digitals), but requires Monte Carlo, PDE, or Fourier methods for the general case. Variance reduction (control variates, importance sampling) is essential for MC; state augmentation is essential for PDE; Fourier methods excel for European-style digitals and barrier options under models with known characteristic functions. These four exotics are the building blocks for the more complex structures — cliquets, autocallables, mountain ranges, and multi-asset exotics — covered in subsequent chapters.

## 7.7 Basket and Rainbow Options

### 7.7.1 Basket options

A basket option's payoff depends on a **basket** of underlyings — e.g., $\max(\sum_i w_i S_i(T) - K, 0)$ where $w_i$ are weights. Basket options are common in equity (index options are a special case), FX (currency baskets), and commodities (commodity baskets).

**Pricing:** for a small basket (2–3 assets), use multi-dimensional PDE or Monte Carlo; for a large basket (10+ assets), Monte Carlo is the only feasible method. The correlation matrix is critical — basket options benefit from diversification (low correlation) for calls and suffer from correlation for puts.

**Approximations:** moment-matching (approximate the basket as lognormal with matched mean and variance), conditioning (condition on one asset and integrate over the rest), and copula methods (model the joint distribution with a copula).

### 7.7.2 Rainbow options

A rainbow option's payoff depends on the **best or worst** of several underlyings — e.g., $\max(\max_i S_i(T) - K, 0)$ (best-of call) or $\max(K - \min_i S_i(T), 0)$ (worst-of put). Rainbow options are used for multi-asset structured products.

**Pricing:** Monte Carlo is the standard — simulate all underlyings, compute the best/worst, apply the payoff. For 2 assets, a 2D PDE is feasible; for more assets, Monte Carlo.

### 7.7.3 Spread options

A spread option's payoff depends on the **difference** between two underlyings — e.g., $\max(S_1(T) - S_2(T) - K, 0)$. Spread options are used for pairs trading, calendar spreads, and crack spreads (refinery margins).

**Margrabe's formula:** for an exchange option (the right to exchange asset 1 for asset 2), the price is

$$C = S_1 N(d_1) - S_2 N(d_2), \quad d_{1,2} = \frac{\ln(S_1/S_2) \pm \tfrac12\sigma^2 T}{\sigma\sqrt{T}},$$

where $\sigma^2 = \sigma_1^2 + \sigma_2^2 - 2\rho\sigma_1\sigma_2$ is the spread volatility. Margrabe's formula is exact for exchange options under GBM — the spread option with $K = 0$ is an exchange option.

## 7.8 Options on Options (Compound Options)

### 7.8.1 Definition

A compound option is an option on another option — e.g., a call on a call, a put on a put. The underlying is the option's price, not the asset price. Compound options are used for:

- **Guaranteed minimum accumulation benefits (GMAB):** variable annuities with a floor on the accumulated value.
- **Structured products:** notes with embedded options on options.
- **Real options:** the option to invest in a project that itself has option value.

### 7.8.2 Pricing

Compound options are priced by a 2D PDE or Monte Carlo — the state includes both the asset price and the option's value. For a call on a call, the payoff at the intermediate date is the call's value $C(S_{t_1}, t_1)$, and the compound option's payoff at maturity is $\max(C(S_{t_1}, t_1) - K_c, 0)$.

**Worked example — call on a call.** A 6-month call on a 1-year ATM call, strike $K_c = 5$. At the 6-month date, the 1-year call's value is computed by BS; if it exceeds 5, the compound option pays the excess. The compound option's price is ~$3$–$5$ — significantly less than the underlying call (~$10$) because the compound option only pays if the call's value exceeds the strike.

## 7.9 Forward-Start Options

### 7.9.1 Definition

A forward-start option's strike is set at a future date $T_1$ as a function of the spot price at that date — e.g., a call with strike $K = S_{T_1}$ (at-the-money forward-start) or $K = \alpha S_{T_1}$ (percentage forward-start).

### 7.9.2 Pricing

For an ATM forward-start call ($K = S_{T_1}$), the payoff at expiry $T_2$ is $\max(S_{T_2}/S_{T_1} - 1, 0) \cdot S_{T_1} = \max(S_{T_2} - S_{T_1}, 0)$ — the option on the **return** $S_{T_2}/S_{T_1}$. Under GBM, $S_{T_2}/S_{T_1}$ is lognormal and independent of $S_{T_1}$, so the forward-start call is priced by BS with spot $= 1$, strike $= 1$, and the appropriate forward and vol.

**Worked example — ATM forward-start call.** $S_0 = 100$, $T_1 = 0.5$, $T_2 = 1$, $r = 0.05$, $\sigma = 0.2$. The forward-start call pays $\max(S_1 - S_{0.5}, 0)$ at $T = 1$. The price is ~$8$–$10$ — similar to a vanilla 6-month call but with the strike set at the 6-month spot.

### 7.9.3 Applications

Forward-start options are used in cliquets (each period is a forward-start option), in structured products (e.g., "participation" notes), and in employee stock options (the strike is set at vesting).

## 7.10 Options on Volatility

### 7.10.1 Volatility options

A volatility option's payoff depends on the **realized volatility** of the underlying — e.g., a call on realized vol pays $\max(\sigma_{realized} - K, 0)$. These are OTC derivatives used for volatility trading.

### 7.10.2 Pricing

Volatility options are priced by Monte Carlo — simulate the underlying's path, compute the realized vol, apply the payoff. The fair strike is the implied vol minus a convexity adjustment (for vol swaps) or the implied variance (for variance swaps).

### 7.10.3 Variance swaps vs. volatility swaps

Variance swaps pay realized variance; volatility swaps pay realized volatility. The volatility swap's fair strike is less than $\sqrt{\text{implied variance}}$ due to the square-root convexity — the difference is the convexity adjustment, typically ~0.5–1.5 vol points.

## 7.11 Exotic Option Hedging Challenges

### 7.11.1 Path dependence

Path-dependent options (Asians, barriers, lookbacks) have deltas that depend on the path — the delta must be computed by bump-and-revalue rather than by analytical formulas. The hedge is more complex and requires frequent rebalancing.

### 7.11.2 Discontinuous payoffs

Digital and barrier options have discontinuous payoffs — the delta jumps at the barrier or strike. This makes delta hedging difficult — the hedge must be rebalanced frequently near the discontinuity, incurring transaction costs. Semi-static hedging (a portfolio of vanilla options) is often used.

### 7.11.3 Early exercise

American and Bermudan options have early-exercise features — the delta and gamma are state-dependent and change at exercise dates. The hedge must account for the exercise boundary.

### 7.11.4 Model risk

Exotic options are more sensitive to model choice than vanilla options — the implied vol surface, the smile dynamics, and the correlation structure all matter. A model that prices vanilla options correctly may price exotics incorrectly — model risk is a key concern for exotic option pricing.

## 7.12 Exotic Option Market Practices

### 7.12.1 OTC vs. exchange-traded

Most exotic options are OTC — customized to the client's needs. Exchange-traded exotics are rare (e.g., some barrier options on futures). The OTC market is less liquid — wider spreads, more counterparty risk, and more bespoke structures.

### 7.12.2 Pricing and quoting

Exotic options are priced by the dealer's derivatives desk using the full volatility surface and a sophisticated model (local vol, stochastic vol, or Monte Carlo). The dealer quotes a bid-ask spread that reflects the model uncertainty, the hedging cost, and the profit margin.

### 7.12.3 Risk management

Exotic option desks manage risk by:

- **Delta hedging:** hedge the delta with the underlying or vanilla options.
- **Vega hedging:** hedge the vega with vanilla options or variance swaps.
- **Gamma scalping:** profit from the gamma by delta-hedging and rebalancing.
- **Static hedging:** use a portfolio of vanilla options to replicate the exotic payoff — eliminates hedging error but requires many options.

**References:** Hull (2023), Ch. 26; Haug (2007), *The Complete Guide to Option Pricing Formulas*; Reiner & Rubinstein (1991), "Breaking down the barriers"; Broadie, Glasserman & Kou (1997), "A continuity correction for discrete barrier options"; Kemna & Vorst (1990); Goldman, Sosin & Gatto (1979), "Path dependent options: 'Buy at the low, sell at the high'"; Conze & Viswanathan (1991); Turnbull & Wakeman (1991), "A quick algorithm for pricing European average options"; Levy (1992); Carr & Madan (1999), "Option valuation using the fast Fourier transform."
