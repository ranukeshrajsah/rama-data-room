---
title: "Volatility Derivatives: Variance Swaps, VIX, and Volatility Surface Arbitrage"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/16_VOLATILITY_DERIVATIVES_VARIANCE_SWAPS_VIX.md
document_type: document
last_reviewed: 2026-11-30
---
# Volatility Derivatives: Variance Swaps, VIX, and Volatility Surface Arbitrage

## 16.1 The Volatility Derivative Landscape

Volatility derivatives are contracts whose payoff depends on **realized or implied volatility** rather than the underlying price. They allow traders to express views on volatility directly — betting that vol will rise or fall, that the vol surface will steepen or flatten, or that correlation will change. The instruments:

- **Variance swaps:** pay the realized variance of the underlying minus a fixed strike — the purest vol derivative.
- **Volatility swaps:** pay the realized volatility (square root of variance) minus a fixed strike — harder to hedge due to convexity.
- **VIX futures and options:** exchange-traded derivatives on the CBOE Volatility Index — the most liquid vol derivatives.
- **Dispersion trades:** long index vol, short single-stock vol (or vice versa) — bets on correlation.
- **Correlation swaps:** pay realized correlation minus a fixed strike.
- **Vol-of-vol derivatives:** options on volatility itself — e.g., options on VIX futures.
- **Volatility surface trades:** calendar spreads, butterflies, risk reversals — bets on the shape of the vol surface.

This chapter covers variance swaps, VIX, and vol surface arbitrage; the volatility surface itself is covered in the volatility-modeling division.

## 16.2 Variance Swaps

### 16.2.1 Definition

A variance swap pays the **realized variance** of the underlying over the swap period minus a fixed strike $K_{var}$:

$$\text{Payoff} = N \cdot \left(\sigma_{realized}^2 - K_{var}\right),$$

where $\sigma_{realized}^2 = \frac{252}{n}\sum_{i=1}^n \left(\ln\frac{S_{t_i}}{S_{t_{i-1}}}\right)^2$ is the annualized realized variance (using daily log-returns), $n$ is the number of trading days, and $N$ is the notional (in variance units, typically $N = 1/\sigma_0^2$ or a fixed dollar amount per unit variance).

The variance swap is the **purest** volatility derivative — it pays on variance directly, not on the underlying price. It is used for:

- **Volatility trading:** betting that realized vol will exceed (or fall below) the strike.
- **Hedging:** hedging the vega risk of a volatility-dependent position.
- **Structured products:** embedding variance exposure in notes.

### 16.2.2 Fair strike: the replication formula

The fair variance strike $K_{var}$ is the **implied variance** — the strike that makes the swap's expected payoff zero. Under the risk-neutral measure, the fair strike is

$$K_{var} = \frac{2}{T}\left[rT - \ln\frac{S_0}{F} - \left(\frac{F}{S_0} - 1\right)\right] + \frac{2}{T}e^{rT}\int_0^F \frac{P(K)}{K^2}dK + \frac{2}{T}e^{rT}\int_F^\infty \frac{C(K)}{K^2}dK,$$

where $F$ is the forward price, $P(K)$ and $C(K)$ are put and call prices at strike $K$, and $T$ is the swap maturity. This is the **Neuberger (1990) replication formula** — it expresses realized variance as a portfolio of options across all strikes.

The intuition: realized variance can be replicated by a dynamically rebalanced portfolio of options — the formula gives the exact replication cost. In practice, the integral is approximated by a discrete sum over traded strikes (typically 20–50 strikes), with interpolation for missing strikes.

### 16.2.3 Worked example: variance swap pricing

For the S&P 500 with $S_0 = 4000$, $F = 4020$, $r = 5\%$, $T = 0.25$ (3 months), and a flat implied vol of 20%: the implied variance is $\sigma_{implied}^2 = 0.04$. The fair variance strike is approximately $K_{var} \approx 0.04$ (the implied variance). If realized variance comes in at 0.05 (22.4% vol), the variance swap pays $N \times (0.05 - 0.04) = N \times 0.01$ — for $N = 1/0.04 = 25$ (a common convention), the payoff is $25 \times 0.01 = 0.25$ per unit notional.

### 16.2.4 Variance swap vs. volatility swap

A **volatility swap** pays $\sigma_{realized} - K_{vol}$ (the square root of variance). The volatility swap is harder to price because $\sqrt{x}$ is concave — by Jensen's inequality, $\mathbb{E}[\sqrt{x}] < \sqrt{\mathbb{E}[x]}$, so the volatility swap's fair strike is less than $\sqrt{K_{var}}$. The difference is the **convexity adjustment** — typically ~0.5–1.5 vol points for equity indices.

### 16.2.5 Variance swap replication in practice

The replication formula requires options at all strikes — in practice, only a finite set is traded. The standard approach:

1. **Select strikes:** use OTM puts below the forward and OTM calls above, typically 5–10 strikes on each side.
2. **Interpolate:** fit a smooth curve (e.g., cubic spline) to the implied vol surface and compute option prices at intermediate strikes.
3. **Discretize:** approximate the integral by a sum over the selected strikes with appropriate weights.
4. **Adjust:** add a correction for the discrete sampling and the missing wings.

The replication is exact for continuous monitoring and continuous strikes; in practice, the error is ~1–5% of the variance strike, depending on the strike range and interpolation quality.

## 16.3 The VIX Index

### 16.3.1 Definition

The VIX (CBOE Volatility Index) is a measure of **implied volatility** of the S&P 500 over the next 30 days. It is calculated from the prices of S&P 500 options (both puts and calls) across a range of strikes, using a model-free formula that is essentially the variance swap replication formula applied to the S&P 500 options.

### 16.3.2 VIX methodology

The VIX is calculated as follows (CBOE methodology):

1. **Select options:** use S&P 500 options with expiries between 23 and 37 days, selecting two expiries that bracket 30 days.
2. **Compute implied variances:** for each expiry, compute the risk-neutral expected variance using the replication formula — a weighted sum of OTM option prices across strikes.
3. **Interpolate:** interpolate the two expiries to get the 30-day variance.
4. **Take square root:** the VIX is the square root of the 30-day implied variance, expressed in annualized percentage terms.

The VIX is quoted in percentage points — a VIX of 20 means 20% implied vol (annualized). It is the most widely watched vol index and the underlying for VIX futures and options.

### 16.3.3 VIX futures and options

VIX futures are futures contracts on the VIX index — they allow traders to bet on future VIX levels. VIX options are options on VIX futures — they allow traders to bet on VIX volatility (vol-of-vol). The VIX futures market is the most liquid vol derivatives market, with ~$10B daily volume.

**VIX futures pricing:** VIX futures are not priced by no-arbitrage (the VIX is not a traded asset) — they are priced by supply and demand, with the futures price reflecting the expected future VIX level plus a risk premium. The VIX futures curve typically slopes upward (contango) — the market expects vol to rise over time.

### 16.3.4 VIX vs. realized vol

The VIX is implied vol; realized vol is the actual vol that occurs. The difference between VIX and realized vol is the **volatility risk premium** — historically, implied vol has exceeded realized vol by ~2–4 vol points on average, reflecting the cost of insurance against vol spikes.

## 16.4 Volatility Surface Arbitrage

### 16.4.1 Static arbitrage bounds

The implied volatility surface must satisfy **no-arbitrage conditions** — otherwise, there is a riskless profit. The key bounds:

- **Calendar arbitrage:** implied variance must be non-decreasing in maturity — $\sigma_{implied}^2(T_1) \le \sigma_{implied}^2(T_2)$ for $T_1 < T_2$. If violated, buy the short-dated option and sell the long-dated option for a riskless profit.
- **Butterfly arbitrage:** the call price must be convex in strike — $\partial^2 C/\partial K^2 \ge 0$. If violated, buy the butterfly spread for a riskless profit.
- **Vertical arbitrage:** call prices must be non-increasing in strike — $C(K_1) \ge C(K_2)$ for $K_1 < K_2$. If violated, buy the lower-strike call and sell the higher-strike call.
- **Boundary conditions:** call prices must be bounded below by $\max(S_0 - Ke^{-rT}, 0)$ and above by $S_0$; put prices must be bounded below by $\max(Ke^{-rT} - S_0, 0)$ and above by $Ke^{-rT}$.

### 16.4.2 Calendar arbitrage in practice

Calendar arbitrage occurs when short-dated implied vol exceeds long-dated implied vol — e.g., a 1-month 20% vol vs. a 3-month 18% vol. The total implied variance for 3 months is $0.18^2 \times 0.25 = 0.0081$ vs. $0.20^2 \times 0.083 = 0.0033$ for 1 month — the 3-month total variance is higher, so no arbitrage. But if the 1-month vol were 30%, the 1-month total variance would be $0.30^2 \times 0.083 = 0.0075$ vs. $0.18^2 \times 0.25 = 0.0081$ for 3 months — still no arbitrage but closer. Calendar arbitrage is rare in liquid markets but can occur in stressed markets or for illiquid underlyings.

### 16.4.3 Butterfly arbitrage

Butterfly arbitrage occurs when the call price is not convex in strike — e.g., the implied vol smile is too steep, creating a region where $\partial^2 C/\partial K^2 < 0$. This is detected by computing the **butterfly spread** price: $C(K-\Delta K) - 2C(K) + C(K+\Delta K)$ — if negative, there is arbitrage. In practice, butterfly arbitrage is more common than calendar arbitrage, especially for illiquid underlyings or during market stress.

### 16.4.4 Static vs. dynamic arbitrage

Static arbitrage is detectable from the current option prices — it violates no-arbitrage bounds that must hold at all times. Dynamic arbitrage is more subtle — it involves the dynamics of the underlying and the hedging strategy — e.g., a model that implies negative probabilities for certain states. Static arbitrage is easier to detect and exploit; dynamic arbitrage requires a model to identify.

## 16.5 Dispersion and Correlation Trading

### 16.5.1 Dispersion trades

A dispersion trade is long index volatility and short single-stock volatility (or vice versa). The trade profits if the correlation between stocks increases (index vol rises relative to single-stock vol) or decreases (single-stock vol rises relative to index vol).

**Mechanics:** buy index variance swap, sell single-stock variance swaps on the index constituents. The trade is short correlation — it profits when correlation falls (stocks move independently, index vol falls relative to single-stock vol).

### 16.5.2 Correlation swaps

A correlation swap pays the realized correlation of a basket of assets minus a fixed strike. The payoff is

$$\text{Payoff} = N \cdot \left(\rho_{realized} - K_{corr}\right),$$

where $\rho_{realized}$ is the average pairwise correlation of the basket over the swap period. Correlation swaps are used for correlation trading and hedging basket options.

### 16.5.3 Implied vs. realized correlation

The implied correlation (from index and single-stock options) differs from realized correlation — the **correlation risk premium**. Historically, implied correlation has exceeded realized correlation, reflecting the cost of hedging correlation risk.

## 16.6 Vol-of-Vol and Volatility Derivatives on Volatility

### 16.6.1 Options on VIX

VIX options are options on VIX futures — they allow traders to bet on VIX volatility (vol-of-vol). A VIX call option pays if VIX rises above a strike; a VIX put pays if VIX falls below. VIX options are the most liquid vol-of-vol derivatives.

### 16.6.2 Variance swap options

Options on variance swaps (e.g., a call on the realized variance) are OTC derivatives that pay if realized variance exceeds a strike. They are used for vol-of-vol trading and hedging.

### 16.6.3 Volatility swaps

Volatility swaps pay realized volatility (not variance) — they are harder to hedge due to the square-root convexity. The fair strike is the implied volatility minus a convexity adjustment (~0.5–1.5 vol points).

## 16.7 Volatility Surface Dynamics

### 16.7.1 The volatility surface

The implied volatility surface $\sigma_{implied}(K, T)$ maps strike and maturity to implied vol. It is the primary input for option pricing and hedging. The surface has a **smile** (vol varies with strike) and a **term structure** (vol varies with maturity).

### 16.7.2 Surface dynamics

The surface dynamics are critical for hedging exotics — the surface can move in ways that are not captured by the underlying price alone. Key dynamics:

- **Sticky delta:** the surface moves with the underlying — implied vol at a given delta stays constant as the underlying moves.
- **Sticky strike:** the surface stays fixed in strike — implied vol at a given strike stays constant as the underlying moves.
- **Sticky moneyness:** the surface moves with moneyness — implied vol at a given moneyness stays constant.

The choice of dynamics affects the hedging of exotics — e.g., barrier options are sensitive to whether the surface is sticky delta or sticky strike.

### 16.7.3 Surface arbitrage

The surface must satisfy no-arbitrage conditions at all times — calendar, butterfly, and vertical arbitrage must be absent. In practice, the surface is constructed to satisfy these conditions by construction (e.g., SVI, SABR) or by arbitrage-free interpolation.

## 16.8 Summary

Volatility derivatives allow direct trading of volatility. Variance swaps pay realized variance minus a fixed strike, priced by the Neuberger replication formula (a portfolio of options across strikes). VIX is the 30-day implied vol of the S&P 500, calculated from option prices using a model-free formula; VIX futures and options are the most liquid vol derivatives. The volatility surface must satisfy no-arbitrage bounds (calendar, butterfly, vertical) — violations are static arbitrage. Dispersion trades bet on correlation; correlation swaps pay realized correlation; VIX options bet on vol-of-vol. The surface dynamics (sticky delta/strike/moneyness) are critical for hedging exotics.

## 16.9 Variance Swaps in Detail

### 16.9.1 Structure

A variance swap pays the **realized variance** of the underlying over the swap period minus a fixed strike $K_{var}$:

$$\text{Payoff} = N \cdot \left(\sigma_{realized}^2 - K_{var}\right),$$

where $\sigma_{realized}^2 = \frac{252}{n}\sum_{i=1}^n \left(\ln\frac{S_{t_i}}{S_{t_{i-1}}}\right)^2$ is the annualized realized variance (using daily log-returns), $n$ is the number of trading days, and $N$ is the notional (in variance units, typically $N = 1/\sigma_0^2$ or a fixed dollar amount per unit variance).

### 16.9.2 Fair strike: the replication formula

The fair variance strike $K_{var}$ is the **implied variance** — the strike that makes the swap's expected payoff zero. Under the risk-neutral measure, the fair strike is

$$K_{var} = \frac{2}{T}\left[rT - \ln\frac{S_0}{F} - \left(\frac{F}{S_0} - 1\right)\right] + \frac{2}{T}e^{rT}\int_0^F \frac{P(K)}{K^2}dK + \frac{2}{T}e^{rT}\int_F^\infty \frac{C(K)}{K^2}dK,$$

where $F$ is the forward price, $P(K)$ and $C(K)$ are put and call prices at strike $K$, and $T$ is the swap maturity. This is the **Neuberger (1990) replication formula** — it expresses realized variance as a portfolio of options across all strikes.

### 16.9.3 Variance swap vs. volatility swap

A **volatility swap** pays $\sigma_{realized} - K_{vol}$ (the square root of variance). The volatility swap is harder to price because $\sqrt{x}$ is concave — by Jensen's inequality, $\mathbb{E}[\sqrt{x}] < \sqrt{\mathbb{E}[x]}$, so the volatility swap's fair strike is less than $\sqrt{K_{var}}$. The difference is the **convexity adjustment** — typically ~0.5–1.5 vol points for equity indices.

### 16.9.4 Variance swap replication in practice

The replication formula requires options at all strikes — in practice, only a finite set is traded. The standard approach:

1. **Select strikes:** use OTM puts below the forward and OTM calls above, typically 5–10 strikes on each side.
2. **Interpolate:** fit a smooth curve (e.g., cubic spline) to the implied vol surface and compute option prices at intermediate strikes.
3. **Discretize:** approximate the integral by a sum over the selected strikes with appropriate weights.
4. **Adjust:** add a correction for the discrete sampling and the missing wings.

The replication is exact for continuous monitoring and continuous strikes; in practice, the error is ~1–5% of the variance strike, depending on the strike range and interpolation quality.

## 16.10 VIX in Detail

### 16.10.1 Definition

The VIX (CBOE Volatility Index) is a measure of **implied volatility** of the S&P 500 over the next 30 days. It is calculated from the prices of S&P 500 options (both puts and calls) across a range of strikes, using a model-free formula that is essentially the variance swap replication formula applied to the S&P 500 options.

### 16.10.2 VIX methodology

The VIX is calculated as follows (CBOE methodology):

1. **Select options:** use S&P 500 options with expiries between 23 and 37 days, selecting two expiries that bracket 30 days.
2. **Compute implied variances:** for each expiry, compute the risk-neutral expected variance using the replication formula — a weighted sum of OTM option prices across strikes.
3. **Interpolate:** interpolate the two expiries to get the 30-day variance.
4. **Take square root:** the VIX is the square root of the 30-day implied variance, expressed in annualized percentage terms.

The VIX is quoted in percentage points — a VIX of 20 means 20% implied vol (annualized). It is the most widely watched vol index and the underlying for VIX futures and options.

### 16.10.3 VIX futures and options

VIX futures are futures contracts on the VIX index — they allow traders to bet on future VIX levels. VIX options are options on VIX futures — they allow traders to bet on VIX volatility (vol-of-vol). The VIX futures market is the most liquid vol derivatives market, with ~$10B daily volume.

**VIX futures pricing:** VIX futures are not priced by no-arbitrage (the VIX is not a traded asset) — they are priced by supply and demand, with the futures price reflecting the expected future VIX level plus a risk premium. The VIX futures curve typically slopes upward (contango) — the market expects vol to rise over time.

### 16.10.4 VIX vs. realized vol

The VIX is implied vol; realized vol is the actual vol that occurs. The difference between VIX and realized vol is the **volatility risk premium** — historically, implied vol has exceeded realized vol by ~2–4 vol points on average, reflecting the cost of insurance against vol spikes.

## 16.11 Volatility Surface Arbitrage in Detail

### 16.11.1 Static arbitrage bounds

The implied volatility surface must satisfy **no-arbitrage conditions** — otherwise, there is a riskless profit. The key bounds:

- **Calendar arbitrage:** implied variance must be non-decreasing in maturity — $\sigma_{implied}^2(T_1) \le \sigma_{implied}^2(T_2)$ for $T_1 < T_2$. If violated, buy the short-dated option and sell the long-dated option for a riskless profit.
- **Butterfly arbitrage:** the call price must be convex in strike — $\partial^2 C/\partial K^2 \ge 0$. If violated, buy the butterfly spread for a riskless profit.
- **Vertical arbitrage:** call prices must be non-increasing in strike — $C(K_1) \ge C(K_2)$ for $K_1 < K_2$. If violated, buy the lower-strike call and sell the higher-strike call.
- **Boundary conditions:** call prices must be bounded below by $\max(S_0 - Ke^{-rT}, 0)$ and above by $S_0$; put prices must be bounded below by $\max(Ke^{-rT} - S_0, 0)$ and above by $Ke^{-rT}$.

### 16.11.2 Calendar arbitrage in practice

Calendar arbitrage occurs when short-dated implied vol exceeds long-dated implied vol — e.g., a 1-month 20% vol vs. a 3-month 18% vol. The total implied variance for 3 months is $0.18^2 \times 0.25 = 0.0081$ vs. $0.20^2 \times 0.083 = 0.0033$ for 1 month — the 3-month total variance is higher, so no arbitrage. But if the 1-month vol were 30%, the 1-month total variance would be $0.30^2 \times 0.083 = 0.0075$ vs. $0.18^2 \times 0.25 = 0.0081$ for 3 months — still no arbitrage but closer. Calendar arbitrage is rare in liquid markets but can occur in stressed markets or for illiquid underlyings.

### 16.11.3 Butterfly arbitrage

Butterfly arbitrage occurs when the call price is not convex in strike — e.g., the implied vol smile is too steep, creating a region where $\partial^2 C/\partial K^2 < 0$. This is detected by computing the **butterfly spread** price: $C(K-\Delta K) - 2C(K) + C(K+\Delta K)$ — if negative, there is arbitrage. In practice, butterfly arbitrage is more common than calendar arbitrage, especially for illiquid underlyings or during market stress.

### 16.11.4 Static vs. dynamic arbitrage

Static arbitrage is detectable from the current option prices — it violates no-arbitrage bounds that must hold at all times. Dynamic arbitrage is more subtle — it involves the dynamics of the underlying and the hedging strategy — e.g., a model that implies negative probabilities for certain states. Static arbitrage is easier to detect and exploit; dynamic arbitrage requires a model to identify.

## 16.12 Dispersion and Correlation Trading in Detail

### 16.12.1 Dispersion trades

A dispersion trade is long index volatility and short single-stock volatility (or vice versa). The trade profits if the correlation between stocks increases (index vol rises relative to single-stock vol) or decreases (single-stock vol rises relative to index vol).

**Mechanics:** buy index variance swap, sell single-stock variance swaps on the index constituents. The trade is short correlation — it profits when correlation falls (stocks move independently, index vol falls relative to single-stock vol).

### 16.12.2 Correlation swaps

A correlation swap pays the realized correlation of a basket of assets minus a fixed strike. The payoff is

$$\text{Payoff} = N \cdot \left(\rho_{realized} - K_{corr}\right),$$

where $\rho_{realized}$ is the average pairwise correlation of the basket over the swap period. Correlation swaps are used for correlation trading and hedging basket options.

### 16.12.3 Implied vs. realized correlation

The implied correlation (from index and single-stock options) differs from realized correlation — the **correlation risk premium**. Historically, implied correlation has exceeded realized correlation, reflecting the cost of hedging correlation risk.

## 16.13 Vol-of-Vol and Volatility Derivatives on Volatility in Detail

### 16.13.1 Options on VIX

VIX options are options on VIX futures — they allow traders to bet on VIX volatility (vol-of-vol). A VIX call option pays if VIX rises above a strike; a VIX put pays if VIX falls below. VIX options are the most liquid vol-of-vol derivatives.

### 16.13.2 Variance swap options

Options on variance swaps (e.g., a call on the realized variance) are OTC derivatives that pay if realized variance exceeds a strike. They are used for vol-of-vol trading and hedging.

### 16.13.3 Volatility swaps

Volatility swaps pay realized volatility (not variance) — they are harder to hedge due to the square-root convexity. The fair strike is the implied volatility minus a convexity adjustment (~0.5–1.5 vol points).

## 16.14 Volatility Surface Dynamics in Detail

### 16.14.1 The volatility surface

The implied volatility surface $\sigma_{implied}(K, T)$ maps strike and maturity to implied vol. It is the primary input for option pricing and hedging. The surface has a **smile** (vol varies with strike) and a **term structure** (vol varies with maturity).

### 16.14.2 Surface dynamics

The surface dynamics are critical for hedging exotics — the surface can move in ways that are not captured by the underlying price alone. Key dynamics:

- **Sticky delta:** the surface moves with the underlying — implied vol at a given delta stays constant as the underlying moves.
- **Sticky strike:** the surface stays fixed in strike — implied vol at a given strike stays constant as the underlying moves.
- **Sticky moneyness:** the surface moves with moneyness — implied vol at a given moneyness stays constant.

The choice of dynamics affects the hedging of exotics — e.g., barrier options are sensitive to whether the surface is sticky delta or sticky strike.

### 16.14.3 Surface arbitrage

The surface must satisfy no-arbitrage conditions at all times — calendar, butterfly, and vertical arbitrage must be absent. In practice, the surface is constructed to satisfy these conditions by construction (e.g., SVI, SABR) or by arbitrage-free interpolation.

## 16.15 Volatility Derivative Risks

### 16.15.1 Volatility risk

Volatility derivatives are exposed to volatility risk — the risk that realized vol moves adversely. This is the primary risk for variance swaps and VIX futures/options.

### 16.15.2 Model risk

Volatility derivatives are sensitive to model choice — the replication formula, the interpolation method, and the vol surface dynamics all matter. Model risk is a key concern for variance swaps and exotic vol derivatives.

### 16.15.3 Liquidity risk

Volatility derivatives are OTC or exchange-traded — the market is less liquid than equity or rates derivatives. Exiting a position may be difficult, especially for bespoke structures or illiquid underlyings. Liquidity risk is a key concern for large positions.

### 16.15.4 Counterparty risk

Volatility derivatives are OTC — the counterparty may default. Counterparty risk is managed by CVA/DVA adjustments, collateral agreements, and netting.

**References:** Hull (2023), Ch. 26; Neuberger (1990), "The pricing of options on volatility"; Demeterfi, Derman, Kamal & Zou (1999), "More than you ever wanted to know about volatility swaps"; Carr & Madan (1998), "Towards a theory of volatility trading"; CBOE (2023), *VIX White Paper*; Gatheral (2006), *The Volatility Surface*; Bergomi (2016), *Stochastic Volatility Modeling*.
