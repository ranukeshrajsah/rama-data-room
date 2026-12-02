---
title: Foreign Exchange Derivatives
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/13_FX_DERIVATIVES.md
document_type: document
last_reviewed: 2026-11-30
---
# Foreign Exchange Derivatives

## 13.1 The FX Derivative Landscape

Foreign exchange (FX) derivatives are the largest OTC market by daily turnover (~$7.5 trillion/day per BIS 2022). The underlying is the **exchange rate** between two currencies — a price that is itself a traded asset (spot FX). This makes FX derivatives conceptually similar to equity derivatives but with key differences: (1) the "dividend yield" is the foreign interest rate (covered interest parity); (2) FX is a relative price — one currency against another; (3) the market is decentralized and OTC-dominated; (4) emerging-market FX has unique features (capital controls, NDFs, fixings).

The core instruments:

- **FX forwards and futures:** forward contracts on exchange rates — the workhorse for hedging.
- **FX swaps:** simultaneous spot and forward transactions — used for rolling hedges and funding.
- **FX options:** European, American, and exotic options on exchange rates — Garman–Kohlhagen is the standard model.
- **Non-deliverable forwards (NDFs):** cash-settled FX forwards for restricted currencies.
- **Quanto and composite options:** options with currency conversion features.
- **Exotics:** barriers, Asians, lookbacks, digitals, cliquets, autocallables — same as equity but with FX-specific features.
- **EM FX derivatives:** NDFs, deliverable vs. non-deliverable, fixing risk.

This chapter covers FX forwards, swaps, options, and the FX-specific features; equity-style exotics are covered in §§7–8.

## 13.2 FX Forwards and Covered Interest Parity

### 13.2.1 The forward rate

The FX forward rate $F(t, T)$ for delivery at time $T$ is determined by **covered interest parity (CIP)**:

$$F(t,T) = S_t \cdot \frac{P_f(t,T)}{P_d(t,T)} = S_t \cdot e^{(r_d - r_f)(T-t)},$$

where $S_t$ is the spot rate (domestic per foreign), $r_d$ is the domestic interest rate, $r_f$ is the foreign interest rate, and $P_d, P_f$ are the domestic and foreign discount factors. CIP is an **arbitrage condition** — if it doesn't hold, there is a riskless profit (borrow domestic, buy foreign, invest foreign, sell forward).

### 13.2.2 Worked example: EUR/USD forward

Spot EUR/USD = 1.10 (USD per EUR), $r_{USD} = 5\%$, $r_{EUR} = 3\%$, $T = 1$ year. Then

$$F = 1.10 \cdot e^{(0.05 - 0.03)(1)} = 1.10 \cdot e^{0.02} = 1.10 \times 1.0202 = 1.1222.$$

The forward is above spot because USD rates are higher — the forward premium compensates for the interest differential. If you buy EUR forward at 1.1222, you lock in the exchange rate; at maturity, the EUR is worth 1.1222 USD regardless of the spot rate.

### 13.2.3 FX swaps

An FX swap is a simultaneous spot and forward transaction: buy EUR spot, sell EUR forward (or vice versa). The swap points (the difference between forward and spot) reflect the interest differential. FX swaps are used for:

- **Rolling hedges:** a company with a EUR receivable in 3 months can sell EUR spot and buy EUR forward, then roll the hedge.
- **Funding:** a bank can borrow USD, swap into EUR, and invest in EUR assets — the FX swap provides the currency conversion.
- **Carry trades:** borrowing in low-rate currency, investing in high-rate currency, hedged via FX swap.

### 13.2.4 CIP deviations

In theory, CIP holds exactly (it's an arbitrage condition). In practice, CIP deviations occur due to:

- **Transaction costs:** bid-ask spreads, fees.
- **Balance sheet constraints:** banks' leverage ratios make CIP arbitrage costly.
- **Credit risk:** the forward counterparty may default.
- **Capital controls:** in emerging markets, CIP can deviate significantly.

The CIP deviations widened dramatically during the 2008 crisis and again during COVID-19 — a topic of ongoing research (Du, Tepper & Verdelhan, 2018).

## 13.3 FX Options: Garman–Kohlhagen

### 13.3.1 The model

The Garman–Kohlhagen (GK) model is the FX analogue of Black-Scholes. Under the domestic risk-neutral measure, the exchange rate $S_t$ (domestic per foreign) follows

$$dS_t = (r_d - r_f)S_t\,dt + \sigma S_t\,dW_t,$$

where $r_d$ is the domestic rate and $r_f$ is the foreign rate (the "dividend yield" of the foreign currency). The option price is Black-Scholes with $r \to r_d$ and $q \to r_f$:

$$C = S_0 e^{-r_f T}N(d_1) - K e^{-r_d T}N(d_2), \quad d_{1,2} = \frac{\ln(S_0/K) + (r_d - r_f \pm \tfrac12\sigma^2)T}{\sigma\sqrt{T}}.$$

### 13.3.2 Worked example: EUR call/USD put

Spot EUR/USD = 1.10, $K = 1.10$, $T = 1$, $r_{USD} = 5\%$, $r_{EUR} = 3\%$, $\sigma = 10\%$. Then $d_1 = (0 + (0.05 - 0.03 + 0.005)(1))/(0.1) = 0.25$, $d_2 = 0.15$. $N(0.25) = 0.5987$, $N(0.15) = 0.5596$. Call $= 1.10 e^{-0.03}(0.5987) - 1.10 e^{-0.05}(0.5596) = 1.10(0.9704)(0.5987) - 1.10(0.9512)(0.5596) = 0.6391 - 0.5857 = 0.0534$ USD per EUR. For €1M notional, the call is worth ~$53,400.

### 13.3.3 FX volatility surface

FX implied vols vary by strike and maturity — the **FX volatility surface**. For major currency pairs (EUR/USD, USD/JPY, GBP/USD), the surface is relatively flat but has a smile/skew; for emerging-market pairs, the skew is steep (OTM puts on the local currency are expensive due to depreciation risk). The FX vol surface is the primary calibration target for FX exotics.

### 13.3.4 American vs. European FX options

FX options are typically European (exercisable only at expiry) but American options exist (exercisable any time). For a non-dividend-paying stock, early exercise of an American call is never optimal; for FX, the foreign interest rate acts like a dividend yield, so early exercise of calls can be optimal (to earn the foreign interest). American FX options are priced by binomial trees or PDE with early-exercise constraints.

## 13.4 FX Swaps and NDFs

### 13.4.1 Non-deliverable forwards (NDFs)

For currencies with capital controls or settlement restrictions (e.g., CNY, INR, BRL, KRW), the FX forward is settled in USD (or another convertible currency) rather than in the underlying currencies. The NDF payoff at maturity $T$ is

$$\text{NDF payoff} = N \cdot \frac{S_T - F}{S_T} \quad \text{(in USD)},$$

where $S_T$ is the fixing rate (e.g., the PBOC fixing for CNY) and $F$ is the NDF rate. The NDF allows hedging without delivering the restricted currency.

### 13.4.2 NDF pricing

The NDF rate is the forward rate adjusted for the fact that the payoff is in USD, not the underlying currency. Under the domestic (USD) risk-neutral measure, the NDF rate is

$$F_{NDF} = S_0 \cdot e^{(r_d - r_f^{NDF})(T-t)},$$

where $r_f^{NDF}$ is the "NDF-implied" foreign rate — not the onshore rate but the rate implied by the NDF market. The NDF-implied rate can differ from the onshore rate due to capital controls and the cost of hedging.

### 13.4.3 EM FX specifics

Emerging-market FX has unique features:

- **Fixing risk:** the NDF payoff depends on an official fixing (e.g., PBOC fixing for CNY) that may differ from the market rate — the fixing is a source of risk.
- **Capital controls:** the onshore rate may be pegged or managed; the offshore (NDF) rate can deviate.
- **Convertibility:** some currencies are not fully convertible — the NDF provides synthetic exposure.
- **Liquidity:** EM FX is less liquid than G10 — wider spreads, more slippage.

## 13.5 Quanto and Composite FX Options

### 13.5.1 Quanto options

A quanto option pays based on an underlying in one currency but settled in another — e.g., a USD investor buys a call on the Nikkei (JPY) that pays in USD. The payoff is $\max(S_T^{JPY} - K, 0)$ in JPY, converted to USD at a **fixed** exchange rate (not the spot rate at expiry). The quanto adjustment accounts for the correlation between the underlying and the FX rate.

Under the domestic (USD) risk-neutral measure, the quanto option price is Black-Scholes with a **quanto drift adjustment**:

$$C_{quanto} = S_0 e^{-q_{quanto}T}N(d_1) - K e^{-r_d T}N(d_2),$$

where $q_{quanto} = r_f + \rho \sigma_S \sigma_{FX}$ is the quanto-adjusted dividend yield, $\rho$ is the correlation between the underlying and FX, $\sigma_S$ is the underlying vol, and $\sigma_{FX}$ is the FX vol.

### 13.5.2 Composite options

A composite option pays based on a **basket** of underlyings in different currencies, converted at spot rates. E.g., an option on a portfolio of US and European stocks, paid in USD. The composite option is priced by a multi-asset model with FX conversion — the correlation between assets and FX rates matters.

### 13.5.3 Worked example: quanto Nikkei call

A USD investor buys a 1Y call on the Nikkei 225 with $K = 30{,}000$, notional ¥100M, settled in USD at a fixed rate of ¥150/USD. The Nikkei spot is ¥29,000, $r_{JPY} = 0.1\%$, $r_{USD} = 5\%$, $\sigma_{Nikkei} = 20\%$, $\sigma_{USD/JPY} = 10\%$, $\rho = 0.3$. The quanto drift adjustment is $\rho \sigma_S \sigma_{FX} = 0.3 \times 0.2 \times 0.1 = 0.006$ — the quanto yield is $q_{quanto} = 0.001 + 0.006 = 0.007$. The option price is BS with $q = 0.007$, $r = 0.05$, $S_0 = 29{,}000$ (in JPY), $K = 30{,}000$, $\sigma = 0.2$, $T = 1$. Converted to USD at ¥150/USD.

## 13.6 FX Exotic Options

### 13.6.1 Barrier options

FX barrier options are common — e.g., a USD call/JPY put with a barrier at ¥140. Priced by the same methods as equity barriers (Reiner–Rubinstein for continuous monitoring, MC for discrete). The FX-specific feature is that the barrier can be on either currency — a "double barrier" on both USD/JPY and JPY/USD is equivalent to a range option.

### 13.6.2 Asian options

FX Asians are used for hedging recurring FX flows — e.g., a company with monthly EUR receipts buys an Asian option on the average EUR/USD rate. Priced by MC with geometric Asian control variate, or by the Turnbull–Wakeman approximation.

### 13.6.3 Lookback options

FX lookbacks are less common but exist for structured products — e.g., a note that pays the best exchange rate over the life. Priced by the Goldman–Sosin–Gatto formulas or MC.

### 13.6.4 Digitals

FX digitals are used for binary bets on currency moves — e.g., "will EUR/USD be above 1.10 at expiry?" Priced by the digital formula under GK.

### 13.6.5 Cliquets and autocallables

FX cliquets and autocallables are common in structured notes — e.g., a note linked to EUR/USD that pays a coupon if the rate stays above a barrier. Priced by MC with the full FX vol surface.

## 13.7 FX Volatility Modeling

### 13.7.1 The FX volatility surface

FX implied vols vary by strike and maturity. For G10 pairs, the surface is relatively flat with a mild smile; for EM pairs, the skew is steep (OTM puts on the local currency are expensive). The FX vol surface is typically quoted in terms of **delta** (25-delta risk reversal, butterfly) rather than strike — the market convention.

### 13.7.2 Models

- **Garman–Kohlhagen with smile:** use the implied vol for each strike — the simplest approach, exact for European options.
- **Stochastic volatility:** Heston, SABR, or local vol for the smile dynamics — needed for exotics and hedging.
- **Local vol:** Dupire's equation for FX — the FX analogue of equity local vol.
- **Stochastic-local vol:** combine local vol with stochastic vol for the best fit — the industry standard for FX exotics.

### 13.7.3 Hedging FX options

FX options are hedged by delta-hedging with spot FX — the same as equity options but with the spot FX as the underlying. The Greeks are the same as GK; the FX-specific consideration is the **hedging currency** — a USD investor hedging a EUR option must decide whether to hedge in EUR or USD, which affects the funding and the quanto adjustment.

## 13.8 Emerging Market FX Derivatives

### 13.8.1 NDFs and deliverable forwards

For restricted currencies (CNY, INR, BRL, KRW, TWD), NDFs are the standard hedging instrument. The NDF market is OTC and less liquid than G10 — wider spreads, more fixing risk.

### 13.8.2 EM FX options

EM FX options are typically European and priced by GK with EM-specific vol surfaces. The skew is steep — OTM puts on the local currency (calls on USD/local) are expensive due to depreciation risk.

### 13.8.3 Fixing risk

The NDF payoff depends on an official fixing (e.g., PBOC fixing for CNY at 9:15am Beijing time). The fixing may differ from the market rate — the fixing risk is a source of uncertainty for NDF holders. Some NDFs use a "traded fix" or a basket of fixings to reduce fixing risk.

### 13.8.4 Capital controls and convertibility

Capital controls can prevent the delivery of the underlying currency — the NDF provides synthetic exposure. The onshore rate may be pegged or managed; the offshore (NDF) rate can deviate significantly. The basis between onshore and offshore rates is a key risk factor.

## 13.9 Summary

FX derivatives are the largest OTC market. FX forwards are determined by covered interest parity; FX swaps provide currency conversion and rolling hedges; FX options are priced by Garman–Kohlhagen (Black-Scholes with foreign rate as dividend yield). Quanto and composite options handle currency conversion; NDFs provide synthetic exposure to restricted currencies. FX exotics (barriers, Asians, lookbacks, digitals, cliquets) are priced by the same methods as equity exotics but with FX-specific features (fixing risk, capital controls, steep skew). The FX volatility surface is the primary calibration target for FX derivatives pricing.

## 13.10 FX Forwards in Detail

### 13.10.1 Forward points and swap points

The FX forward is quoted as **forward points** — the difference between the forward and spot rates, expressed in pips. For example, if EUR/USD spot is 1.1000 and the 3-month forward is 1.1050, the forward points are +50 pips. The forward points reflect the interest differential — if USD rates are higher than EUR rates, the forward is above spot (the dollar is at a forward discount).

### 13.10.2 Forward curves

The FX forward curve is the term structure of forward rates — it is determined by the interest rate differential at each maturity. The forward curve can be upward-sloping (if the domestic rate exceeds the foreign rate), downward-sloping (if the foreign rate exceeds the domestic rate), or flat (if rates are equal). The forward curve is the primary input for FX swap pricing.

### 13.10.3 Forward arbitrage

Covered interest parity is an arbitrage condition — if it doesn't hold, there is a riskless profit. In practice, CIP deviations occur due to transaction costs, balance sheet constraints, credit risk, and capital controls. The CIP deviations widened dramatically during the 2008 crisis and again during COVID-19 — a topic of ongoing research.

## 13.11 FX Options in Detail

### 13.11.1 Option types

FX options come in several types:

- **European:** exercisable only at expiry — the most common.
- **American:** exercisable any time — less common but exists for some currency pairs.
- **Barrier:** knocks in or out at a barrier — used for structured products.
- **Asian:** pays based on the average exchange rate — used for hedging recurring flows.
- **Lookback:** pays based on the extreme exchange rate — used for structured products.
- **Digital:** pays a fixed amount if the exchange rate exceeds a strike — used for binary bets.
- **Cliquet:** pays periodic returns — used for structured notes.
- **Autocallable:** pays a coupon and knocks out if the exchange rate stays above a barrier — used for structured notes.

### 13.11.2 FX volatility surface

FX implied vols vary by strike and maturity — the **FX volatility surface**. For major currency pairs (EUR/USD, USD/JPY, GBP/USD), the surface is relatively flat but has a smile/skew; for emerging-market pairs, the skew is steep (OTM puts on the local currency are expensive due to depreciation risk). The FX vol surface is typically quoted in terms of **delta** (25-delta risk reversal, butterfly) rather than strike — the market convention.

### 13.11.3 FX option Greeks

FX options have the same Greeks as equity options — delta, gamma, vega, theta, rho. The FX-specific consideration is the **hedging currency** — a USD investor hedging a EUR option must decide whether to hedge in EUR or USD, which affects the funding and the quanto adjustment.

## 13.12 FX Swaps in Detail

### 13.12.1 Structure

An FX swap is a simultaneous spot and forward transaction — buy EUR spot, sell EUR forward (or vice versa). The swap points (the difference between forward and spot) reflect the interest differential. FX swaps are used for:

- **Rolling hedges:** a company with a EUR receivable in 3 months can sell EUR spot and buy EUR forward, then roll the hedge.
- **Funding:** a bank can borrow USD, swap into EUR, and invest in EUR assets — the FX swap provides the currency conversion.
- **Carry trades:** borrowing in low-rate currency, investing in high-rate currency, hedged via FX swap.

### 13.12.2 Pricing

The FX swap is priced by the forward points — the difference between the forward and spot rates. The forward points are determined by covered interest parity — they reflect the interest differential. The FX swap's value is the present value of the forward points.

## 13.13 EM FX Derivatives in Detail

### 13.13.1 NDFs and deliverable forwards

For restricted currencies (CNY, INR, BRL, KRW, TWD), NDFs are the standard hedging instrument. The NDF market is OTC and less liquid than G10 — wider spreads, more fixing risk.

### 13.13.2 EM FX options

EM FX options are typically European and priced by GK with EM-specific vol surfaces. The skew is steep — OTM puts on the local currency (calls on USD/local) are expensive due to depreciation risk.

### 13.13.3 Fixing risk

The NDF payoff depends on an official fixing (e.g., PBOC fixing for CNY at 9:15am Beijing time). The fixing may differ from the market rate — the fixing risk is a source of uncertainty for NDF holders. Some NDFs use a "traded fix" or a basket of fixings to reduce fixing risk.

### 13.13.4 Capital controls and convertibility

Capital controls can prevent the delivery of the underlying currency — the NDF provides synthetic exposure. The onshore rate may be pegged or managed; the offshore (NDF) rate can deviate significantly. The basis between onshore and offshore rates is a key risk factor.

## 13.14 FX Hedging Strategies

### 13.14.1 Transaction exposure hedging

Companies with foreign currency receivables/payables hedge transaction exposure with FX forwards or options. A company with a EUR receivable in 3 months can sell EUR forward to lock in the exchange rate — eliminating the FX risk.

### 13.14.2 Translation exposure hedging

Companies with foreign subsidiaries hedge translation exposure — the risk that the subsidiary's financial statements (in foreign currency) will translate to a different value in the parent's currency. Translation hedging uses FX forwards or options on the subsidiary's net assets.

### 13.14.3 Economic exposure hedging

Companies with economic exposure to FX (e.g., a US exporter competing with foreign firms) hedge the economic risk — the risk that FX movements will affect competitiveness. Economic hedging is more complex — it requires identifying the economic exposure and hedging the underlying drivers.

### 13.14.4 Natural hedging

Natural hedging uses the company's own operations to offset FX risk — e.g., a company with EUR revenue and EUR costs has a natural hedge (the EUR revenue offsets the EUR costs). Natural hedging is the most cost-effective but may not fully eliminate FX risk.

## 13.15 FX Derivative Risks

### 13.15.1 FX risk

FX derivatives are exposed to FX risk — the risk that exchange rates move adversely. This is the primary risk for all FX derivatives.

### 13.15.2 Volatility risk

FX options have volatility risk — the risk that implied vol moves adversely. This is managed by vega hedging with vanilla options.

### 13.15.3 Counterparty risk

FX derivatives are OTC — the counterparty may default. Counterparty risk is managed by CVA/DVA adjustments, collateral agreements, and netting.

### 13.15.4 Liquidity risk

FX derivatives are OTC — the market is less liquid than equity or rates derivatives. Exiting a position may be difficult, especially for exotic structures or EM currencies. Liquidity risk is a key concern for large positions.

### 13.15.5 Fixing risk

NDFs and some FX options depend on official fixings — the fixing may differ from the market rate. Fixing risk is a key concern for EM FX derivatives.

## 13.16 FX Derivative Pricing in Practice

### 13.16.1 Model selection

The choice of pricing model depends on the product:

- **Vanilla options:** Garman–Kohlhagen — fast and accurate.
- **Barrier/Asian/lookback:** Monte Carlo with variance reduction, or PDE with state augmentation — for path dependence.
- **Cliquets/autocallables:** Monte Carlo — for path dependence and multi-date features.
- **Quanto/composite:** multi-factor models — for currency conversion.
- **NDFs:** GK with NDF-implied rates — for restricted currencies.

### 13.16.2 Calibration

FX options are priced off the FX volatility surface — the calibration must fit the surface exactly for vanillas and produce consistent prices for exotics. The surface is typically quoted by delta and expiry — the calibration must convert delta quotes to strike quotes.

### 13.16.3 Hedging

FX options are hedged by delta-hedging with spot FX — the same as equity options but with the spot FX as the underlying. The Greeks are the same as GK; the FX-specific consideration is the **hedging currency** — a USD investor hedging a EUR option must decide whether to hedge in EUR or USD, which affects the funding and the quanto adjustment.

**References:** Hull (2023), Ch. 14; Wystup (2006), *FX Options and Structured Products*; Clark (2011), *Foreign Exchange Option Pricing*; Melvin & Prins (2015), *FX Options and Structured Products*; Du, Tepper & Verdelhan (2018), "Deviations from covered interest rate parity"; BIS (2022), *Triennial Central Bank Survey*.
