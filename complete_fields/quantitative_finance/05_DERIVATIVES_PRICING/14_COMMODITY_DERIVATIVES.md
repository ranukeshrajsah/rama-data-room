---
title: Commodity Derivatives
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/14_COMMODITY_DERIVATIVES.md
document_type: document
last_reviewed: 2026-11-30
---
# Commodity Derivatives

## 14.1 The Commodity Derivative Landscape

Commodity derivatives are contracts on physical commodities — energy (oil, gas, power), metals (gold, silver, copper, aluminum), and agriculture (wheat, corn, soybeans, livestock). The market is unique because the underlying is a **physical asset** with storage, transportation, and convenience-yield considerations that do not apply to financial assets. Commodity derivatives are used for hedging (producers, consumers), speculation (trend-following, mean-reversion), and structured products (notes linked to commodity indices).

The core instruments:

- **Forwards and futures:** forward contracts on commodity prices — the workhorse for hedging.
- **Swaps:** fixed-for-floating price swaps — used for retail energy hedging.
- **Options:** European, American, and exotic options on commodity prices.
- **Exotics:** Asian options (average price), barrier options, lookbacks, cliquets — common in structured products.
- **Commodity indices:** diversified baskets (S&P GSCI, Bloomberg Commodity Index) — the underlying for index derivatives.
- **Power and emissions:** electricity, natural gas, carbon credits — unique market structures.

This chapter covers commodity forwards, options, and the unique features of commodity markets; equity-style exotics are covered in §§7–8.

## 14.2 Commodity Forwards and Futures

### 14.2.1 The forward-spot relationship

The commodity forward price $F(t,T)$ is determined by the **cost of carry** — the cost of storing the commodity from $t$ to $T$ plus financing, minus the **convenience yield** (the benefit of holding the physical commodity):

$$F(t,T) = S_t \cdot e^{(r + u - y)(T-t)},$$

where $r$ is the risk-free rate, $u$ is the storage cost (as a fraction of price), and $y$ is the convenience yield. Unlike financial assets, $y$ is not observable and varies with inventory levels — high inventories → low convenience yield → contango (forward > spot); low inventories → high convenience yield → backwardation (forward < spot).

### 14.2.2 Contango and backwardation

- **Contango:** $F > S$ — the forward curve slopes upward. Occurs when inventories are high and storage costs dominate.
- **Backwardation:** $F < S$ — the forward curve slopes downward. Occurs when inventories are low and convenience yield is high.
- **Normal backwardation:** the expected spot price is expected to fall (producers hedge by selling forward).
- **Contango bias:** commodity futures tend to be in contango more often than backwardation, leading to negative roll returns for long-only investors.

### 14.2.3 Futures vs. forwards

Commodity futures are exchange-traded (standardized, daily margin, clearinghouse) while forwards are OTC (customized, no daily margin). Futures are more liquid for major commodities (crude oil, gold, corn) but less liquid for niche commodities. The futures price converges to spot at expiry; the forward does not (it's a contract, not a traded asset).

### 14.2.4 Worked example: gold forward

Spot gold = $2,000/oz, $r = 5\%$, storage cost $u = 0.5\%$, convenience yield $y = 1\%$, $T = 1$ year. Then

$$F = 2000 \cdot e^{(0.05 + 0.005 - 0.01)(1)} = 2000 \cdot e^{0.045} = 2000 \times 1.046 = 2092.$$

The forward is $92 above spot — the cost of carry (5% + 0.5%) exceeds the convenience yield (1%). If convenience yield were 6%, the forward would be below spot (backwardation).

## 14.3 Commodity Options

### 14.3.1 Black-76 for commodity options

Commodity options are typically priced by the Black-76 formula (options on futures) or Black-Scholes with convenience yield. For an option on a futures price $F$ with expiry $T$:

$$C = e^{-rT}[F N(d_1) - K N(d_2)], \quad d_{1,2} = \frac{\ln(F/K) \pm \tfrac12\sigma^2 T}{\sigma\sqrt{T}}.$$

For an option on the spot price with convenience yield $y$, use Black-Scholes with $q = y$:

$$C = S_0 e^{-yT}N(d_1) - K e^{-rT}N(d_2), \quad d_{1,2} = \frac{\ln(S_0/K) + (r - y \pm \tfrac12\sigma^2)T}{\sigma\sqrt{T}}.$$

### 14.3.2 Commodity volatility

Commodity vols are typically higher than equity vols and have different term structures. Energy vols are highest (oil, gas, power); metals are moderate (gold, silver); agriculture is lower but has seasonal spikes. The commodity vol surface has a smile/skew similar to equity but with commodity-specific features (e.g., oil puts are expensive due to crash risk).

### 14.3.3 American vs. European commodity options

Many commodity options are American (exercisable any time) because the underlying is a physical asset — the holder may want to exercise early to take delivery. American commodity options are priced by binomial trees or PDE with early-exercise constraints. For options on futures, early exercise is less common (the futures can be sold instead).

## 14.4 Commodity Swaps

### 14.4.1 Fixed-for-floating swaps

A commodity swap exchanges a fixed price for a floating (spot or average) price. The buyer pays fixed and receives floating; the seller pays floating and receives fixed. Used for retail energy hedging (e.g., a company locks in natural gas prices for a year).

$$\text{Swap payoff} = N \cdot \sum_i \left(S_{avg,i} - K\right) \Delta t_i,$$

where $S_{avg,i}$ is the average spot price over period $i$ and $K$ is the fixed swap price.

### 14.4.2 Pricing

The swap is priced by discounting the expected floating leg minus the fixed leg. The floating leg is the expected average spot price — for a commodity with convenience yield $y$, the expected spot price is $S_0 e^{(r - y)t}$ under risk-neutral measure. The fixed leg is $K \cdot T$.

### 14.4.3 Applications

- **Energy hedging:** airlines hedge jet fuel, utilities hedge natural gas, manufacturers hedge metals.
- **Retail energy:** fixed-price electricity/gas contracts for consumers.
- **Structured products:** commodity-linked notes with embedded swaps.

## 14.5 Commodity Exotics

### 14.5.1 Asian options

Asian options on commodities are common because they hedge **average price** risk — e.g., an airline buys an Asian call on jet fuel to hedge the average fuel cost over a quarter. The averaging reduces volatility and is more appropriate for recurring purchases. Priced by MC with geometric Asian control variate, or by Turnbull–Wakeman.

### 14.5.2 Barrier options

Commodity barrier options are used for structured products — e.g., a note that pays a coupon if oil stays above $80. Priced by Reiner–Rubinstein (continuous) or MC (discrete).

### 14.5.3 Lookback options

Commodity lookbacks are less common but exist for structured products — e.g., a note that pays the best price over the life. Priced by Goldman–Sosin–Gatto or MC.

### 14.5.4 Cliquets and autocallables

Commodity cliquets and autocallables are common in structured notes — e.g., a note linked to gold that pays a coupon if gold stays above a barrier. Priced by MC with the full commodity vol surface.

### 14.5.5 Basket options

Commodity basket options (e.g., an option on the average of oil, gas, and coal) are used for diversified commodity exposure. Priced by MC or moment-matching approximations.

## 14.6 Commodity Indices and Index Derivatives

### 14.6.1 Commodity indices

Commodity indices are diversified baskets of commodity futures:

- **S&P GSCI:** 24 commodities, energy-weighted (~60% energy).
- **Bloomberg Commodity Index (BCOM):** 23 commodities, more diversified (~33% energy).
- **Rogers International Commodity Index:** broader, includes more agriculture.

The index is a **futures-based** index — it holds futures contracts, not physical commodities, and is rolled periodically. The roll return (the difference between futures and spot returns) is a key performance driver.

### 14.6.2 Index derivatives

Commodity index futures and options are traded on exchanges (e.g., CME). The index option is priced by Black-76 on the index futures. The index's volatility is lower than individual commodities (diversification) but still higher than equities.

### 14.6.3 Roll yield and contango

The roll yield is the return from rolling futures contracts — buying the next contract when the current expires. In contango, the roll yield is negative (you buy high, sell low); in backwardation, it's positive. The roll yield is a major determinant of long-only commodity index returns — historically, commodity indices have underperformed spot due to contango.

## 14.7 Energy, Metals, and Agriculture Specifics

### 14.7.1 Energy

- **Crude oil:** the most liquid commodity — WTI and Brent benchmarks, options on futures, crack spreads (refinery margins), calendar spreads.
- **Natural gas:** highly seasonal (winter demand), storage constraints, basis risk (regional price differences), options on futures and swings.
- **Power:** electricity is unique — non-storable, must be consumed immediately, highly volatile, market-specific (day-ahead, real-time, capacity markets). Power derivatives are complex — swing options, virtual bids, scarcity pricing.
- **Emissions:** carbon credits (EU ETS, RGGI) — a new asset class with regulatory risk.

### 14.7.2 Metals

- **Gold:** the most liquid metal — used as a safe haven, central bank reserve asset, inflation hedge. Gold leases and forwards are used for hedging.
- **Silver:** more volatile than gold, industrial + monetary uses.
- **Base metals:** copper, aluminum, zinc, nickel — industrial demand, LME trading, warehouse stocks.
- **Precious metals:** platinum, palladium — automotive catalysts, supply constraints.

### 14.7.3 Agriculture

- **Grains:** wheat, corn, soybeans — seasonal production, weather risk, USDA reports, options on futures.
- **Softs:** coffee, sugar, cocoa — weather, disease, political risk.
- **Livestock:** cattle, hogs — feed costs, disease (BSE, avian flu), seasonal demand.
- **Dairy:** milk, butter, cheese — perishability, quota systems (EU), weather.

## 14.8 Commodity Volatility and Models

### 14.8.1 Commodity volatility models

- **Black-Scholes with convenience yield:** the standard for options on spot.
- **Black-76:** for options on futures.
- **Stochastic convenience yield:** models the convenience yield as stochastic — more realistic but harder to calibrate (Schwartz, 1997).
- **Multi-factor models:** separate short-term and long-term factors for the spot price and convenience yield.
- **Jump-diffusion:** captures supply shocks (oil shocks, weather events).

### 14.8.2 Commodity volatility surface

Commodity vols have a smile/skew similar to equity but with commodity-specific features — e.g., oil puts are expensive (crash risk), gold calls are expensive (safe-haven demand). The surface is typically quoted by delta and expiry.

### 14.8.3 Hedging commodity options

Commodity options are hedged by delta-hedging with futures — the same as equity options but with futures as the underlying. The Greeks are the same; the commodity-specific consideration is the **hedging instrument** — futures are more liquid than spot for most commodities, so hedging is done with futures.

## 14.9 Summary

Commodity derivatives cover energy, metals, and agriculture. Forwards are determined by cost of carry (storage + financing - convenience yield); options are priced by Black-76 or Black-Scholes with convenience yield. Commodity swaps hedge recurring price risk; exotics (Asians, barriers, lookbacks, cliquets) are common in structured products. Commodity indices are diversified futures baskets with roll-yield considerations. The commodity market's unique features — physical delivery, storage, convenience yield, seasonality — require specialized models beyond the standard Black-Scholes framework.

## 14.10 Commodity Forwards in Detail

### 14.10.1 The forward curve

The commodity forward curve is the term structure of forward prices — it reflects the expected spot prices plus the cost of carry (storage + financing - convenience yield). The forward curve can be in contango (forward > spot) or backwardation (forward < spot) depending on inventory levels and convenience yield.

### 14.10.2 Convenience yield dynamics

The convenience yield is the benefit of holding the physical commodity — it is high when inventories are low (the commodity is scarce) and low when inventories are high. The convenience yield is not observable and varies with market conditions — it is typically estimated from the forward curve (the spread between forward and spot prices).

### 14.10.3 Seasonal patterns

Commodity prices have strong seasonal patterns — agricultural commodities have harvest cycles, energy commodities have seasonal demand (winter heating, summer cooling), and metals have industrial cycles. The forward curve reflects these seasonal patterns — the forward price for a specific month reflects the expected spot price for that month.

## 14.11 Commodity Options in Detail

### 14.11.1 Option types

Commodity options come in several types:

- **European:** exercisable only at expiry — the most common for exchange-traded options.
- **American:** exercisable any time — common for OTC options on physical commodities.
- **Barrier:** knocks in or out at a barrier — used for structured products.
- **Asian:** pays based on the average price — used for hedging recurring purchases.
- **Lookback:** pays based on the extreme price — used for structured products.
- **Cliquet:** pays periodic returns — used for structured notes.
- **Basket:** pays based on a basket of commodities — used for diversified exposure.

### 14.11.2 Commodity volatility

Commodity vols are typically higher than equity vols and have different term structures. Energy vols are highest (oil, gas, power); metals are moderate (gold, silver); agriculture is lower but has seasonal spikes. The commodity vol surface has a smile/skew similar to equity but with commodity-specific features (e.g., oil puts are expensive due to crash risk).

### 14.11.3 Commodity option Greeks

Commodity options have the same Greeks as equity options — delta, gamma, vega, theta, rho. The commodity-specific consideration is the **hedging instrument** — futures are more liquid than spot for most commodities, so hedging is done with futures.

## 14.12 Commodity Swaps in Detail

### 14.12.1 Fixed-for-floating swaps

A commodity swap exchanges a fixed price for a floating (spot or average) price. The buyer pays fixed and receives floating; the seller pays floating and receives fixed. Used for retail energy hedging (e.g., a company locks in natural gas prices for a year).

$$\text{Swap payoff} = N \cdot \sum_i \left(S_{avg,i} - K\right) \Delta t_i,$$

where $S_{avg,i}$ is the average spot price over period $i$ and $K$ is the fixed swap price.

### 14.12.2 Pricing

The swap is priced by discounting the expected floating leg minus the fixed leg. The floating leg is the expected average spot price — for a commodity with convenience yield $y$, the expected spot price is $S_0 e^{(r - y)t}$ under risk-neutral measure. The fixed leg is $K \cdot T$.

### 14.12.3 Applications

- **Energy hedging:** airlines hedge jet fuel, utilities hedge natural gas, manufacturers hedge metals.
- **Retail energy:** fixed-price electricity/gas contracts for consumers.
- **Structured products:** commodity-linked notes with embedded swaps.

## 14.13 Commodity Indices in Detail

### 14.13.1 Index construction

Commodity indices are diversified baskets of commodity futures:

- **S&P GSCI:** 24 commodities, energy-weighted (~60% energy).
- **Bloomberg Commodity Index (BCOM):** 23 commodities, more diversified (~33% energy).
- **Rogers International Commodity Index:** broader, includes more agriculture.

The index is a **futures-based** index — it holds futures contracts, not physical commodities, and is rolled periodically. The roll return (the difference between futures and spot returns) is a key performance driver.

### 14.13.2 Roll yield

The roll yield is the return from rolling futures contracts — buying the next contract when the current expires. In contango, the roll yield is negative (you buy high, sell low); in backwardation, it's positive. The roll yield is a major determinant of long-only commodity index returns — historically, commodity indices have underperformed spot due to contango.

### 14.13.3 Index derivatives

Commodity index futures and options are traded on exchanges (e.g., CME). The index option is priced by Black-76 on the index futures. The index's volatility is lower than individual commodities (diversification) but still higher than equities.

## 14.14 Energy, Metals, and Agriculture Specifics

### 14.14.1 Energy

- **Crude oil:** the most liquid commodity — WTI and Brent benchmarks, options on futures, crack spreads (refinery margins), calendar spreads.
- **Natural gas:** highly seasonal (winter demand), storage constraints, basis risk (regional price differences), options on futures and swings.
- **Power:** electricity is unique — non-storable, must be consumed immediately, highly volatile, market-specific (day-ahead, real-time, capacity markets). Power derivatives are complex — swing options, virtual bids, scarcity pricing.
- **Emissions:** carbon credits (EU ETS, RGGI) — a new asset class with regulatory risk.

### 14.14.2 Metals

- **Gold:** the most liquid metal — used as a safe haven, central bank reserve asset, inflation hedge. Gold leases and forwards are used for hedging.
- **Silver:** more volatile than gold, industrial + monetary uses.
- **Base metals:** copper, aluminum, zinc, nickel — industrial demand, LME trading, warehouse stocks.
- **Precious metals:** platinum, palladium — automotive catalysts, supply constraints.

### 14.14.3 Agriculture

- **Grains:** wheat, corn, soybeans — seasonal production, weather risk, USDA reports, options on futures.
- **Softs:** coffee, sugar, cocoa — weather, disease, political risk.
- **Livestock:** cattle, hogs — feed costs, disease (BSE, avian flu), seasonal demand.
- **Dairy:** milk, butter, cheese — perishability, quota systems (EU), weather.

## 14.15 Commodity Volatility and Models

### 14.15.1 Commodity volatility models

- **Black-Scholes with convenience yield:** the standard for options on spot.
- **Black-76:** for options on futures.
- **Stochastic convenience yield:** models the convenience yield as stochastic — more realistic but harder to calibrate (Schwartz, 1997).
- **Multi-factor models:** separate short-term and long-term factors for the spot price and convenience yield.
- **Jump-diffusion:** captures supply shocks (oil shocks, weather events).

### 14.15.2 Commodity volatility surface

Commodity vols have a smile/skew similar to equity but with commodity-specific features — e.g., oil puts are expensive (crash risk), gold calls are expensive (safe-haven demand). The surface is typically quoted by delta and expiry.

### 14.15.3 Hedging commodity options

Commodity options are hedged by delta-hedging with futures — the same as equity options but with futures as the underlying. The Greeks are the same; the commodity-specific consideration is the **hedging instrument** — futures are more liquid than spot for most commodities, so hedging is done with futures.

## 14.16 Commodity Derivative Risks

### 14.16.1 Commodity price risk

Commodity derivatives are exposed to commodity price risk — the risk that commodity prices move adversely. This is the primary risk for all commodity derivatives.

### 14.16.2 Basis risk

Commodity derivatives have basis risk — the risk that the basis between two prices (e.g., spot vs. futures, WTI vs. Brent, regional vs. national) moves adversely. Basis risk is a key concern for hedging with futures.

### 14.16.3 Liquidity risk

Commodity derivatives are OTC or exchange-traded — the market is less liquid than equity or rates derivatives for niche commodities. Exiting a position may be difficult, especially for bespoke structures or illiquid commodities. Liquidity risk is a key concern for large positions.

### 14.16.4 Regulatory risk

Commodity markets are subject to regulatory risk — position limits, margin requirements, and trading restrictions can affect liquidity and pricing. Regulatory risk is a key concern for commodity derivatives.

### 14.16.5 Operational risk

Commodity derivatives involve physical delivery — operational risks (transportation, storage, quality) can affect the value of the derivative. Operational risk is managed by careful contract specification and quality controls.

## 14.17 Commodity Hedging Strategies in Detail

### 14.17.1 Producer hedging

Producers (oil companies, miners, farmers) hedge by selling futures or buying puts — they lock in a minimum price for their output. A wheat farmer can sell wheat futures at harvest to lock in the price, or buy a put option to protect against price declines while retaining upside.

### 14.17.2 Consumer hedging

Consumers (airlines, utilities, manufacturers) hedge by buying futures or calls — they lock in a maximum price for their inputs. An airline can buy jet fuel futures to hedge fuel costs, or buy call options to protect against price spikes while retaining the benefit of lower prices.

### 14.17.3 Spread hedging

Refiners and processors hedge the **spread** between input and output prices — e.g., a refinery hedges the crack spread (crude oil vs. refined products), a processor hedges the crush spread (soybeans vs. meal and oil). Spread hedging uses calendar spreads, intercommodity spreads, or crack spread swaps.

### 14.17.4 Basis hedging

Basis hedging accounts for the difference between the hedging instrument (futures) and the actual exposure (spot or regional price). A farmer hedging with Chicago wheat futures but selling in Kansas City has basis risk — the Kansas City price may differ from Chicago. Basis hedging uses basis swaps or regional futures to eliminate the basis risk.

## 14.18 Commodity Derivative Pricing in Practice

### 14.18.1 Model selection

The choice of pricing model depends on the product:

- **Vanilla options:** Black-76 or Black-Scholes with convenience yield — fast and accurate.
- **Asian/barrier/lookback:** Monte Carlo with variance reduction, or PDE with state augmentation — for path dependence.
- **Cliquets/autocallables:** Monte Carlo — for path dependence and multi-date features.
- **Basket options:** Monte Carlo or moment-matching — for multi-commodity exposure.

### 14.18.2 Calibration

Commodity options are priced off the commodity vol surface — the calibration must fit the surface exactly for vanillas and produce consistent prices for exotics. The convenience yield is typically estimated from the forward curve and used as the "dividend yield" in Black-Scholes.

### 14.18.3 Hedging

Commodity option desks hedge by delta-hedging with futures — the same as equity options but with futures as the underlying. The Greeks are the same; the commodity-specific consideration is the **hedging instrument** — futures are more liquid than spot for most commodities, so hedging is done with futures.

## 14.19 Commodity Derivative Pricing in Practice

### 14.19.1 Model selection

The choice of pricing model depends on the product:

- **Vanilla options:** Black-76 or Black-Scholes with convenience yield — fast and accurate.
- **Asian/barrier/lookback:** Monte Carlo with variance reduction, or PDE with state augmentation — for path dependence.
- **Cliquets/autocallables:** Monte Carlo — for path dependence and multi-date features.
- **Basket options:** Monte Carlo or moment-matching — for multi-commodity exposure.
- **Swaps:** discounted cash flow with convenience yield — for fixed-for-floating.

### 14.19.2 Calibration

Commodity options are priced off the commodity vol surface — the calibration must fit the surface exactly for vanillas and produce consistent prices for exotics. The convenience yield is typically estimated from the forward curve and used as the "dividend yield" in Black-Scholes.

### 14.19.3 Hedging

Commodity option desks hedge by delta-hedging with futures — the same as equity options but with futures as the underlying. The Greeks are the same; the commodity-specific consideration is the **hedging instrument** — futures are more liquid than spot for most commodities, so hedging is done with futures.

**References:** Hull (2023), Ch. 33; Geman (2005), *Commodities and Commodity Derivatives*; Schwartz (1997), "Stochastic behavior of commodity prices: implications for valuation and hedging"; Clewlow & Strickland (2000), *Valuing Energy Options and Assets*; Eydeland & Wolyniec (2003), *Energy and Power Risk Management*; Pirrong (2012), *Commodity Supply Chain Management*.
