---
title: "Exotic Options II: Cliquets, Autocallables, Bermudans, and Structured Products"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/08_EXOTICS_CLIQUETS_AUTOCALLABLES_BERMUDANS.md
document_type: document
last_reviewed: 2026-11-30
market_applications: "cliquets are used in variable annuities (guaranteed minimum accumulation benefits), structured notes (yield enhancement), and equity-linked deposits. They are cheaper than a single long-dated option because the caps limit upside participation."
---
# Exotic Options II: Cliquets, Autocallables, Bermudans, and Structured Products

## 8.1 The Structured-Product Landscape

The second family of exotics — cliquets, autocallables, mountain ranges, Napoleons, Everest options, and Bermudan structures — forms the backbone of the **structured products** market. These are not exchange-traded vanilla options but over-the-counter (OTC) or note-embedded derivatives sold to retail and institutional investors. They typically combine a zero-coupon bond with one or more option components, offering enhanced yield in exchange for capital protection, participation caps, or knockout features. Pricing them requires not just option-pricing theory but also an understanding of the embedded optionality, the early-exercise features, and the interaction between multiple underlyings and observation dates.

This chapter covers the major structured-product families: cliquets (ratchet options), autocallables (principal-protected notes with knockout), Bermudan options (discrete exercise dates), mountain-range and Everest options (multi-asset cliquets), and the pricing challenges they present. These products are priced almost exclusively by Monte Carlo (for path dependence and high dimensionality) or by PDE with state augmentation (for low-dimensional cases).

## 8.2 Cliquet Options

### 8.2.1 Definition and payoff

A cliquet (ratchet) option pays the **sum of periodic returns** over sub-periods, with each period's return typically capped (capped cliquet) or floored (floored cliquet) or both. The simplest cliquet has payoff

$$\text{Payoff} = \sum_{i=1}^n \min\left(\max\left(\frac{S_{t_i}}{S_{t_{i-1}}} - 1,\; L_i\right),\; U_i\right),$$

where $t_0 = 0 < t_1 < \cdots < t_n = T$ are the observation dates, $L_i$ is the floor (lower cap) and $U_i$ is the cap (upper cap) for period $i$. A **capped cliquet** has $L_i = 0$ and $U_i = c$ (e.g., 5% per quarter); a **floored cliquet** has $L_i = -f$ and $U_i = \infty$; a **collared cliquet** has both $L_i < 0$ and $U_i > 0$.

**Market applications:** cliquets are used in variable annuities (guaranteed minimum accumulation benefits), structured notes (yield enhancement), and equity-linked deposits. They are cheaper than a single long-dated option because the caps limit upside participation.

### 8.2.2 Pricing methods

**Monte Carlo:** simulate the path, compute each period's return $S_{t_i}/S_{t_{i-1}} - 1$, apply the cap/floor, sum. The payoff is path-dependent but the period returns are independent under GBM (each depends only on the ratio of consecutive prices), so the cliquet can be priced as a sum of independent period options — each period is essentially a forward-start option.

**PDE:** for a single-period cliquet, it reduces to a forward-start option (the strike is set at $t_{i-1}$ as $S_{t_{i-1}}$). For multi-period cliquets, the state must include the accumulated payoff and the current period's progress — a 2D or 3D PDE.

**Forward-start options:** a single-period cliquet is equivalent to a forward-start option — an option whose strike is set at a future date. Under BS, a forward-start call has price

$$C_{forward} = S_0 e^{-qT_1}\left[N(d_1) - e^{-r(T_2-T_1)}N(d_2)\right],$$

where $T_1$ is the strike-setting date and $T_2$ is expiry. The forward-start option is **model-independent** in the sense that its price depends only on the forward price, not on the volatility model — a key property used in cliquet pricing.

### 8.2.3 Worked example: capped cliquet

Consider a 1-year quarterly capped cliquet with cap $U = 5\%$ per quarter, $S_0 = 100$, $r = 0.05$, $\sigma = 0.2$, $q = 0$. Each quarter, the return $R_i = S_{t_i}/S_{t_{i-1}} - 1$ is capped at 5%. Under GBM, $\ln(S_{t_i}/S_{t_{i-1}}) \sim N((r-q-\frac12\sigma^2)\Delta t, \sigma^2\Delta t)$ with $\Delta t = 0.25$. The capped return is $\min(R_i, 0.05)$. The expected capped return per quarter is approximately $\mathbb{E}[\min(e^{X} - 1, 0.05)]$ where $X \sim N(0.0125 - 0.005, 0.01) = N(0.0075, 0.01)$. Numerically, this is about 1.2% per quarter, so the annual cliquet payoff is ~$4.8\%$ of notional. The option price (discounted) is ~$4.5\%$ — cheaper than a vanilla 1-year call (~10.45% of notional) because the cap limits upside.

### 8.2.4 Variations

- **Autocallable cliquet:** the cliquet knocks out (stops paying) if the underlying reaches a barrier — combines cliquet with barrier feature.
- **Reverse cliquet:** pays the sum of **negative** returns (floored at $-L$, capped at 0) — used for capital protection.
- **Geared cliquet:** multiplies the period return by a factor $g > 1$ — increases participation but also risk.
- **Quanto cliquet:** the period returns are converted at fixed FX rates — used in multi-currency structured products.

## 8.3 Autocallable Options

### 8.3.1 Definition

An autocallable (auto-callable) note is a structured product that pays a periodic coupon and **knocks out** (calls the note) if the underlying is above a barrier at an observation date. The typical structure:

- **Notional:** $100\%$ of the investment.
- **Coupons:** periodic (e.g., quarterly or annually) coupons of $c\%$ paid if the underlying is above a coupon barrier (e.g., 70% of initial price) at the observation date.
- **Autocall:** if the underlying is above an autocall barrier (e.g., 100% of initial price) at an observation date, the note is redeemed early at par plus the coupon.
- **Maturity:** if not called, the note pays the final coupon and returns the notional **minus** any downside (if the final price is below the strike).

The payoff at each observation date $t_i$ is:

$$\text{Payoff}_i = \begin{cases} c_i + 1 & \text{if } S_{t_i} \ge H_{call} \text{ (autocall)} \\ c_i & \text{if } H_{coupon} \le S_{t_i} < H_{call} \text{ (coupon only)} \\ \min(S_{t_i}/S_0, 1) & \text{if } S_{t_i} < H_{coupon} \text{ (no coupon, capital at risk)} \end{cases}$$

### 8.3.2 Pricing methods

Autocallables are path-dependent and multi-date — almost always priced by Monte Carlo. The simulation must track the underlying at each observation date and determine the first autocall date (if any). Variance reduction: use a European option on the same underlying as a control variate; the autocallable's payoff is highly correlated with a basket of digitals and barrier options.

**Backward induction on a tree:** for a single underlying with discrete observation dates, one can build a binomial tree and at each observation date check the autocall/coupon conditions. This is feasible for ~5–10 observation dates but becomes expensive for more.

**PDE with state augmentation:** the state must include the accrued coupons and whether the note has been called — a 3D or 4D PDE, generally infeasible.

### 8.3.3 Worked example: 3-year autocallable

Consider a 3-year autocallable on the S&P 500 with quarterly observations, coupon 8% p.a. (2% per quarter), autocall barrier at 100% of initial, coupon barrier at 70%, strike at 70% (capital protected above 70%). Under risk-neutral measure, the probability of autocall at each date is ~50–60% (depending on drift), so the expected life is ~1.5–2 years. The option value (the "fair" coupon) is the present value of expected coupons minus the cost of the downside put. For a typical autocallable, the issuer charges ~5–8% upfront for the enhanced yield — this is the option premium embedded in the structure.

### 8.3.4 Risks and market practice

Autocallables are popular in low-rate environments because they offer yield enhancement. However, they embed significant risks:

- **Autocall risk:** the note may be called early, forfeiting future upside.
- **Downside risk:** if the underlying falls below the strike, the investor loses capital (the "principal protection" is only partial).
- **Counterparty risk:** the note is an OTC derivative — the issuer's credit risk matters.
- **Volatility risk:** the price depends on implied volatility; if vol rises, the autocallable's value falls (the issuer is short vol).

These products are priced by the issuer's derivatives desk using MC with the full volatility surface, not just ATM vol.

## 8.4 Bermudan Options

### 8.4.1 Definition

A Bermudan option can be exercised at **discrete** dates (e.g., quarterly) but not continuously — intermediate between European (one date) and American (any time). Bermudans are common in:

- **Callable bonds:** the issuer can call the bond on coupon dates.
- **Bermudan swaptions:** the holder can enter into a swap on specific dates — the standard instrument for hedging callable debt.
- **Employee stock options:** exercisable on vesting dates.
- **Structured products:** autocallables and cliquets with discrete observation dates.

### 8.4.2 Pricing methods

**Trees:** the natural method — at each exercise date, compare continuation value with intrinsic value and take the max. For a Bermudan swaption on a trinomial tree (Hull–White), this is standard. The number of exercise dates determines the tree depth.

**PDE:** at each exercise date, apply the early-exercise constraint $V = \max(V, \phi)$. Between exercise dates, solve the PDE normally. This is efficient for 1–2 underlying assets.

**Monte Carlo + LSM:** for high-dimensional Bermudans (e.g., callable baskets), use Longstaff–Schwartz regression at each exercise date. The regression estimates the continuation value conditional on the state at each date.

**Forward induction:** for Bermudan swaptions, the "forward induction" method (Andersen) computes the exercise boundary by forward simulation, avoiding the backward induction's curse of dimensionality. This is the standard for callable bonds and is more efficient than LSM for moderate dimensions.

### 8.4.3 Worked example: Bermudan swaption

A 5-year Bermudan swaption gives the holder the right to enter into a 5-year swap at par on any of 5 annual exercise dates. Under the Hull–White model, the swaption is priced on a trinomial tree with the exercise decision at each node. The Bermudan swaption is worth more than a European swaption (more exercise opportunities) but less than an American swaption (discrete vs. continuous exercise). For typical parameters, the Bermudan premium over European is ~5–15% of the swaption value.

## 8.5 Mountain Range and Everest Options

### 8.5.1 Mountain range options

A mountain range option pays based on the performance of **multiple underlyings** over multiple periods. The simplest is a **best-of** or **worst-of** option on a basket: at maturity, pay based on the best or worst performing asset. More complex versions pay a coupon if **any** of the underlyings hits a barrier (a "mountain range" of barriers).

**Best-of call:** $\max(\max_i S_i(T) - K, 0)$ — pays the best-performing asset's excess over strike. **Worst-of put:** $\max(K - \min_i S_i(T), 0)$ — pays the worst-performing asset's shortfall.

**Mountain range cliquet:** pays the sum of period returns, where each period's return is the **best** or **worst** of the underlyings' returns. This is used in multi-asset structured notes for enhanced yield.

### 8.5.2 Everest options

An Everest option pays based on the **maximum** of several underlyings' returns over a period — the "highest peak." Used in structured products for yield enhancement on diversified portfolios.

### 8.5.3 Pricing methods

Multi-asset options require Monte Carlo (for high dimensions) or multi-dimensional PDE (for 2–3 assets). For a best-of/worst-of on $n$ assets, simulate all $n$ correlated Brownian motions and compute the payoff. The correlation matrix is critical — best-of options benefit from low correlation (diversification), worst-of from high correlation.

## 8.6 Callable Bonds and Convertible Bonds

### 8.6.1 Callable bonds

A callable bond gives the issuer the right to redeem the bond early at a call price (usually par plus a premium). The bond is equivalent to a straight bond minus a Bermudan call option on the bond's price. Pricing requires a short-rate model (Hull–White, CIR) and a trinomial tree with exercise at coupon dates.

### 8.6.2 Convertible bonds

A convertible bond is a bond plus a conversion option — the holder can convert into a fixed number of shares. The payoff is $\max(B_t, c \cdot S_t)$ where $B_t$ is the bond value and $c \cdot S_t$ is the conversion value. Pricing requires a model for both the stock and the interest rate (or credit spread), typically a 2-factor model. The conversion feature makes the bond's delta and gamma state-dependent, complicating hedging.

### 8.6.3 Pricing challenges

- **Early exercise:** both callable and convertible bonds have Bermudan/American features.
- **Credit risk:** the bond's value depends on the issuer's credit quality — requires a credit model (reduced-form or structural).
- **Multi-factor:** convertible bonds need stock + rate + credit models — typically 3 factors, pushing the limits of PDE methods.
- **Calibration:** the model must fit both the bond's yield curve and the stock's volatility surface simultaneously.

## 8.7 Pricing Challenges for Structured Products

### 8.7.1 High dimensionality

Structured products often depend on 5–50 underlyings (e.g., a worst-of on 20 stocks). Monte Carlo is the only feasible method; PDE is out. Variance reduction (control variates, importance sampling, MLMC) is essential.

### 8.7.2 Path dependence

Autocallables, cliquets, and mountain ranges are path-dependent — the payoff depends on the sequence of observations, not just the terminal value. MC must simulate the full path at all observation dates.

### 8.7.3 Early exercise and knockout

The autocall feature is a Bermudan-style early exercise; the knockout is a barrier. Both require backward induction (trees/PDE) or LSM (MC).

### 8.7.4 Volatility surface dependence

Structured products are priced off the full implied volatility surface, not just ATM vol. The skew matters for out-of-the-money barriers and autocall barriers. Calibrating the model to the surface is critical.

### 8.7.5 Counterparty and funding
z
xVA considerations (CV A, DVA, FVA) apply to OTC structured products — the price must include the cost of counterparty risk and funding. This is covered in §21.

## 8.8 Summary

Cliquets, autocallables, Bermudans, and structured products are the practical exotics of the OTC market. Cliquets pay periodic capped returns; autocallables pay coupons with early redemption; Bermudans have discrete exercise dates; mountain ranges and Everest options span multiple underlyings. Pricing requires Monte Carlo (for path dependence and high dimensions), trees/PDE (for low-dimensional Bermudans), and careful calibration to the volatility surface. These products embed optionality that is short volatility and long skew — the issuer is typically short the exotic and hedges with vanilla options, making the volatility surface and hedging strategy central to the business.

## 8.9 More on Autocallable Structures

### 8.9.1 Snowball autocallables

A snowball autocallable pays an **increasing** coupon over time — the coupon rate increases each period the note is not called. For example, a 3-year snowball might pay 5% in year 1, 10% in year 2, 15% in year 3 — the "snowball" effect rewards patience. The increasing coupon compensates for the increasing risk of not being called (the note may be called early, forfeiting the higher future coupons).

### 8.9.2 Range accrual autocallables

A range accrual autocallable pays a coupon only if the underlying stays within a range at each observation date — the coupon is proportional to the number of days in range. This is a hybrid of a range accrual and an autocallable — it offers enhanced yield if the underlying stays in range but pays less if it exits.

### 8.9.3 Worst-of autocallables

A worst-of autocallable links to multiple underlyings — the autocall and coupon conditions depend on the **worst-performing** underlying. This is more conservative than a best-of autocallable — the note is less likely to be called and pays less if any underlying performs poorly.

### 8.9.4 Autocallable with memory

An autocallable with memory pays a **missed coupon** if the underlying was above the barrier at a previous date but below at the current date — the "memory" feature ensures the investor doesn't lose coupons for temporary dips below the barrier.

## 8.10 Callable Bonds in Detail

### 8.10.1 Call schedules

Callable bonds typically have a **call schedule** — the call price decreases over time (e.g., call at 105 in year 1, 103 in year 2, 101 in year 3, par thereafter). The decreasing call schedule reflects the issuer's incentive to call when rates fall — early calls are at a premium to compensate the investor for the lost upside.

### 8.10.2 Make-whole calls

A make-whole call allows the issuer to call the bond at a price that compensates the investor for the lost future coupons — typically the present value of the remaining cash flows discounted at a benchmark rate (e.g., Treasury + 50bp). Make-whole calls are less punitive to the investor than fixed-price calls.

### 8.10.3 Call protection periods

Callable bonds typically have a **call protection period** — the first few years are non-callable (e.g., 5-year bond callable after year 3). The call protection gives the investor time to earn the coupon before the call risk begins.

### 8.10.4 Pricing callable bonds

Callable bonds are priced by a short-rate model (Hull–White, CIR) on a trinomial tree. At each call date, the issuer's optimal exercise is determined by comparing the call price with the continuation value — the issuer calls if the continuation value exceeds the call price. The callable bond's yield is higher than a straight bond (the investor is short the call option).

## 8.11 Convertible Bonds in Detail

### 8.11.1 Conversion features

A convertible bond can be converted into a fixed number of shares — the **conversion ratio** is the number of shares per bond. The **conversion price** is the bond price divided by the conversion ratio — the effective price per share if converted. The conversion price is typically set at a premium to the current stock price (e.g., 20–30% above).

### 8.11.2 Call provisions

Convertible bonds are often callable — the issuer can call the bond, forcing the holder to convert or sell. The call provision is typically exercised when the stock price is high (the conversion value exceeds the call price) — the issuer forces conversion to avoid repaying the bond.

### 8.11.3 Put provisions

Some convertible bonds are puttable — the holder can put the bond back to the issuer at a put price. The put provision provides downside protection — the holder can exit if the stock price falls.

### 8.11.4 Pricing convertible bonds

Convertible bonds are priced by a 2-factor model (stock + interest rate) or a 3-factor model (stock + rate + credit). The conversion option is an American option on the stock — the holder can convert at any time. The bond's credit risk is modeled by a credit spread or a reduced-form default model. The pricing is typically done by Monte Carlo or a 2D/3D PDE.

**Worked example — convertible bond.** A 5-year convertible bond, $1,000 face, 3% coupon, convertible into 20 shares at $50/share. The stock is currently $45, the bond yield is 6%, the stock vol is 30%, the rate is 3%, the credit spread is 200bp. The bond's straight value is ~$850 (yield 6% on 3% coupon); the conversion value is $900 (20 shares × $45); the option value is ~$100–$150. The total bond value is ~$950–$1,000 — the conversion option adds significant value.

## 8.12 Structured Note Types

### 8.12.1 Principal-protected notes

A principal-protected note guarantees return of principal at maturity — the investor cannot lose money (ignoring issuer credit risk). The note pays a coupon linked to the underlying's performance — e.g., 80% of the S&P 500's return, capped at 10%. The principal protection is achieved by investing in a zero-coupon bond (for the principal) plus a call option (for the upside).

### 8.12.2 Yield-enhancement notes

A yield-enhancement note offers a higher coupon than a risk-free bond by selling a put option on the underlying — e.g., a note that pays 8% if the S&P 500 stays above 80% of initial, but loses principal if it falls below. The investor is short a put option — the enhanced yield compensates for the downside risk.

### 8.12.3 Participation notes

A participation note offers participation in the underlying's upside with a cap — e.g., 100% of the S&P 500's return up to 15%, then 0% above. The investor is long a call spread — the cap limits the upside but also limits the cost.

### 8.12.4 Autocallable notes

Autocallable notes combine a coupon with an early redemption feature — the note is called if the underlying is above a barrier at an observation date. The investor receives enhanced yield in exchange for the call risk and the downside risk.

## 8.13 Exotic Option Pricing in Practice

### 8.13.1 Model selection

The choice of pricing model depends on the product:

- **Vanilla options:** Black-Scholes or Black-76 — fast and accurate.
- **Barrier/Asian/lookback:** Monte Carlo with variance reduction, or PDE with state augmentation — for path dependence.
- **Cliquets/autocallables:** Monte Carlo — for path dependence and multi-date features.
- **Bermudans:** trees or PDE for low dimensions; LSM for high dimensions.
- **Convertible bonds:** 2D/3D PDE or Monte Carlo — for multi-factor dynamics.

### 8.13.2 Calibration

Exotic options are priced off the full implied volatility surface — the calibration must fit the surface exactly for vanillas and produce consistent prices for exotics. The calibration model (local vol, stochastic vol, SABR) determines the exotic prices — different models give different exotic prices even if they fit the vanillas.

### 8.13.3 Hedging

Exotic option desks hedge by:

- **Delta hedging:** hedge the delta with the underlying or vanilla options.
- **Vega hedging:** hedge the vega with vanilla options or variance swaps.
- **Gamma scalping:** profit from the gamma by delta-hedging and rebalancing.
- **Static hedging:** use a portfolio of vanilla options to replicate the exotic payoff — eliminates hedging error but requires many options.

## 8.14 Exotic Option Risks

### 8.14.1 Model risk

Exotic options are more sensitive to model choice than vanilla options — the implied vol surface, the smile dynamics, and the correlation structure all matter. A model that prices vanilla options correctly may price exotics incorrectly — model risk is a key concern.

### 8.14.2 Liquidity risk

Exotic options are OTC — the market is less liquid than vanilla options. Exiting a position may be difficult, especially for bespoke structures. Liquidity risk is a key concern for large positions.

### 8.14.3 Counterparty risk

Exotic options are OTC derivatives — the counterparty may default. Counterparty risk is managed by CVA/DVA adjustments, collateral agreements, and netting.

### 8.14.4 Operational risk

Exotic options are complex — operational errors (wrong strike, wrong barrier, wrong observation dates) can cause significant losses. Operational risk is managed by trade confirmation, reconciliation, and audit.

## 8.15 The Role of Exotic Options in Structured Products

Exotic options are the building blocks of structured products — the notes sold to retail and institutional investors. The exotic option provides the payoff structure; the bond provides the principal protection or yield enhancement. The structured product's value is the sum of the bond and the exotic option — the exotic option's price determines the note's coupon or participation rate.

The structured product market is large (~$2 trillion/year) and growing — driven by low interest rates (investors seek yield enhancement) and the demand for customized payoff structures. The exotic option desk is the engine of the structured product market — it prices the exotic, hedges the risk, and manages the product lifecycle.

**References:** Hull (2023), Chs. 26–27; Haug (2007), Chs. 4–5; Brigo & Mercurio (2006), *Interest Rate Models*, Ch. 6 (callable bonds); Andersen (2000), "A simple approach to pricing Bermudan swaptions in the multifactor LIBOR market model"; Piterbarg (2010), *Funding Beyond Discounting*; Rebonato (2004), *Volatility and Correlation*.
