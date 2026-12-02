---
title: Weather Derivatives
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/15_WEATHER_DERIVATIVES.md
document_type: document
last_reviewed: 2026-11-30
market_convention: "US weather derivatives use HDD/CDD based on 65°F; European markets use 18°C; Asian markets vary by country. The indices are calculated by weather services (NOAA, ECMWF, private providers) and are the settlement basis for weather derivatives."
---
# Weather Derivatives

## 15.1 The Weather Derivative Landscape

Weather derivatives are financial contracts whose payoff depends on a **weather index** — temperature, rainfall, snowfall, wind speed, or a composite index. They are used to hedge weather-related risks that cannot be hedged with traditional financial instruments: energy demand (temperature), agricultural yields (rainfall), construction delays (rain), and renewable energy output (wind).

The market for weather derivatives is small compared to traditional derivatives (~$10B notional vs. $600T for interest rates) but growing, driven by climate change, energy market deregulation, and the increasing volatility of weather patterns. The instruments:

- **Temperature swaps and options:** the most common — based on heating degree days (HDD) or cooling degree days (CDD).
- **Rainfall derivatives:** based on precipitation indices — used for agriculture and insurance.
- **Snowfall derivatives:** based on snowfall indices — used for winter tourism and construction.
- **Wind derivatives:** based on wind speed indices — used for wind farm revenue hedging.
- **Solar derivatives:** based on solar radiation indices — used for solar farm revenue hedging.
- **Composite indices:** combinations of weather variables — used for complex risks.

This chapter covers the structure, pricing, and risk management of weather derivatives.

## 15.2 Weather Indices and Degree Days

### 15.2.1 Heating and cooling degree days

The most common weather index is the **heating degree day (HDD)** and **cooling degree day (CDD)**, defined relative to a base temperature (typically 65°F = 18.3°C for US markets):

$$\text{HDD} = \max(T_{base} - T_{avg}, 0), \quad \text{CDD} = \max(T_{avg} - T_{base}, 0),$$

where $T_{avg}$ is the average daily temperature. HDD measures heating demand (cold days); CDD measures cooling demand (hot days). The indices are summed over a period (month, season, year) to give the total HDD/CDD.

**Market convention:** US weather derivatives use HDD/CDD based on 65°F; European markets use 18°C; Asian markets vary by country. The indices are calculated by weather services (NOAA, ECMWF, private providers) and are the settlement basis for weather derivatives.

### 15.2.2 Other weather indices

- **Rainfall index:** total precipitation over a period, or the number of days with precipitation above a threshold.
- **Snowfall index:** total snowfall over a period, or the number of days with snowfall above a threshold.
- **Wind index:** average wind speed, or the number of hours with wind speed above a threshold (for wind farm output).
- **Solar index:** total solar radiation, or the number of hours with radiation above a threshold (for solar farm output).

### 15.2.3 Index construction

Weather indices are constructed from weather station data or model output. The index is typically an average over a region (e.g., a city, a state, a country) and a period (e.g., a month, a season). The index provider (NOAA, ECMWF, private) is specified in the contract — different providers may give different values for the same weather event.

## 15.3 Weather Derivative Structures

### 15.3.1 Swaps

A weather swap exchanges a fixed payment for a floating payment based on the weather index. The buyer pays fixed and receives floating; the seller pays floating and receives fixed.

$$\text{Swap payoff} = N \cdot \left(\text{Index}_{actual} - K\right) \cdot \Delta t,$$

where $\text{Index}_{actual}$ is the realized weather index (e.g., total HDD over the period), $K$ is the fixed strike (e.g., expected HDD), $N$ is the notional, and $\Delta t$ is the period length.

**Worked example — HDD swap.** A utility buys a winter HDD swap on Chicago HDD for January–March. The strike is 1,500 HDD (the expected value), the notional is $10,000 per HDD, and the period is 90 days. If the actual HDD is 1,700, the utility receives $10,000 \times (1700 - 1500) = 200{,}000$. If HDD is 1,300, the utility pays $10,000 \times (1300 - 1500) = -200{,}000$ (i.e., pays $200,000$).

### 15.3.2 Options

A weather option pays a fixed amount if the weather index exceeds (or falls below) a strike. A **call** on HDD pays if HDD > K; a **put** pays if HDD < K.

$$\text{Option payoff} = N \cdot \max(\text{Index}_{actual} - K, 0) \quad \text{(call)} \quad \text{or} \quad N \cdot \max(K - \text{Index}_{actual}, 0) \quad \text{(put)}.$$

### 15.3.3 Baskets and composites

A basket weather derivative pays based on multiple weather indices — e.g., HDD in Chicago AND CDD in Phoenix. A composite index combines multiple variables into a single index — e.g., a "comfort index" combining temperature and humidity.

### 15.3.4 Exotic structures

- **Range accrual:** pays a coupon for each day the temperature is in a range — similar to rate range accruals.
- **Digital:** pays a fixed amount if the index exceeds a strike — similar to rate digitals.
- **Autocallable:** pays a coupon and knocks out if the index stays in a range — similar to rate autocallables.
- **Lookback:** pays based on the maximum/minimum temperature over the period.

## 15.4 Pricing Weather Derivatives

### 15.4.1 The challenge

Weather derivatives are hard to price because:

- **No traded underlying:** the weather index is not a traded asset — there is no spot price or forward curve.
- **No risk-neutral measure:** there is no unique risk-neutral measure for weather — the "market price of weather risk" is not well-defined.
- **Non-stationary:** weather patterns are non-stationary (climate change, ENSO cycles) — historical data may not predict future.
- **Weather forecasts:** the weather forecast is a key input — short-dated weather derivatives are priced off forecasts, not historical data.

### 15.4.2 Burn analysis

The simplest pricing method is **burn analysis** — use historical weather data to estimate the distribution of the weather index. For a temperature swap, compute the historical HDD/CDD for the same period over many years, fit a distribution (normal, lognormal, or empirical), and price the swap as the expected payoff under that distribution.

**Worked example — burn analysis for HDD swap.** Historical Chicago HDD for Jan–Mar over 30 years: mean = 1,500, std = 200. Assume normal distribution. The expected payoff of the swap (strike = 1,500) is $E[\text{HDD} - 1500] = 0$ — the swap is at par. For a call option with strike 1,700, the expected payoff is $E[\max(\text{HDD} - 1700, 0)] = \sigma \phi(d) + (\mu - K)(1 - \Phi(d))$ where $d = (K - \mu)/\sigma = (1700 - 1500)/200 = 1.0$. This gives ~$20$ per HDD — the option is worth ~$20,000 for $10,000 notional per HDD... wait, $N = 10,000$ per HDD, so the option is worth $10,000 \times 20 = 200{,}000$.

### 15.4.3 Regression-based pricing

For weather derivatives linked to energy prices (e.g., a temperature swap hedging electricity demand), the weather index is correlated with the energy price. Regression-based pricing uses historical data to estimate the relationship between weather and energy prices, then prices the weather derivative as a hedge for the energy price risk.

### 15.4.4 Monte Carlo with weather models

For more complex weather derivatives (e.g., options on rainfall, wind, or composite indices), Monte Carlo simulation of weather variables is used. Weather models (numerical weather prediction, stochastic weather generators) simulate the weather index's distribution, and the derivative is priced by averaging payoffs.

### 15.4.5 Actuarial pricing

For insurance-linked weather derivatives (e.g., a rainfall derivative for crop insurance), actuarial methods are used — the weather index's distribution is estimated from historical data and the derivative is priced as an insurance contract.

## 15.5 Weather Derivatives Markets

### 15.5.1 Market structure

The weather derivatives market is OTC and small — dominated by a few dealers (utility companies, energy traders, reinsurers). The market is not as liquid as traditional derivatives — wider spreads, fewer counterparties, more bespoke structures.

### 15.5.2 Major exchanges

- **CME (Chicago Mercantile Exchange):** lists weather futures and options on HDD/CDD for major US cities — the most liquid weather derivatives market.
- **EEX (European Energy Exchange):** lists weather derivatives for European cities.
- **ASX (Australian Securities Exchange):** lists weather derivatives for Australian cities.
- **Over-the-counter:** bespoke weather derivatives for specific risks.

### 15.5.3 Market participants

- **Utilities:** hedge electricity/gas demand risk (temperature).
- **Agribusiness:** hedge crop yield risk (rainfall, temperature).
- **Insurers/reinsurers:** hedge weather-related insurance claims.
- **Energy traders:** speculate on weather-driven energy prices.
- **Hedge funds:** speculate on weather patterns and climate trends.

## 15.6 Applications

### 15.6.1 Energy hedging

Utilities and energy companies use temperature derivatives to hedge demand risk — cold winters increase heating demand (HDD), hot summers increase cooling demand (CDD). A utility can buy a HDD swap to hedge the risk of a warm winter (low HDD → low demand → low revenue).

### 15.6.2 Agriculture hedging

Agribusinesses use rainfall and temperature derivatives to hedge crop yield risk — drought reduces yields, excessive rain causes flooding. A farmer can buy a rainfall put to hedge the risk of drought.

### 15.6.3 Insurance hedging

Insurers use weather derivatives to hedge weather-related claims — e.g., a hurricane insurer can buy a wind derivative to hedge the risk of a major hurricane. Reinsurers use weather derivatives to hedge catastrophe risk.

### 15.6.4 Renewable energy hedging

Wind and solar farms use weather derivatives to hedge revenue risk — low wind speeds reduce wind farm output, low solar radiation reduces solar farm output. A wind farm can buy a wind swap to hedge the risk of low wind.

## 15.7 Weather Derivatives Risk Management

### 15.7.1 Basis risk

The weather index may not perfectly match the hedged risk — e.g., a utility hedges with Chicago HDD but its customers are in Milwaukee. The basis risk (the difference between the index and the actual risk) is a key challenge.

### 15.7.2 Model risk

Weather models are imperfect — the distribution of the weather index may be misestimated, especially for rare events (extreme temperatures, droughts). Model risk is a key concern for weather derivative pricing.

### 15.7.3 Climate change

Climate change is making historical weather data less predictive — the distribution of weather indices is shifting. Weather derivative pricing must account for non-stationarity — historical burn analysis may underestimate future volatility.

### 15.7.4 Liquidity risk

The weather derivatives market is small and illiquid — exiting a position may be difficult, especially for bespoke structures. Liquidity risk is a key concern for large positions.

## 15.8 Summary

Weather derivatives are contracts on weather indices — temperature (HDD/CDD), rainfall, snowfall, wind, solar. They are priced by burn analysis (historical data), regression (weather-energy relationship), Monte Carlo (weather models), or actuarial methods (insurance). The market is small and OTC-dominated, with CME listing the most liquid exchange-traded weather derivatives. Applications include energy hedging (temperature), agriculture hedging (rainfall), insurance hedging (wind, hurricane), and renewable energy hedging (wind, solar). The key challenges are basis risk, model risk, climate change non-stationarity, and liquidity risk.

## 15.9 Weather Derivative Structures in Detail

### 15.9.1 Swaps

A weather swap exchanges a fixed payment for a floating payment based on the weather index. The buyer pays fixed and receives floating; the seller pays floating and receives fixed.

$$\text{Swap payoff} = N \cdot \left(\text{Index}_{actual} - K\right) \cdot \Delta t,$$

where $\text{Index}_{actual}$ is the realized weather index (e.g., total HDD over the period), $K$ is the fixed strike (e.g., expected HDD), $N$ is the notional, and $\Delta t$ is the period length.

**Worked example — HDD swap.** A utility buys a winter HDD swap on Chicago HDD for January–March. The strike is 1,500 HDD (the expected value), the notional is $10,000 per HDD, and the period is 90 days. If the actual HDD is 1,700, the utility receives $10,000 \times (1700 - 1500) = 200{,}000$. If HDD is 1,300, the utility pays $10,000 \times (1300 - 1500) = -200{,}000$ (i.e., pays $200,000$).

### 15.9.2 Options

A weather option pays a fixed amount if the weather index exceeds (or falls below) a strike. A **call** on HDD pays if HDD > K; a **put** pays if HDD < K.

$$\text{Option payoff} = N \cdot \max(\text{Index}_{actual} - K, 0) \quad \text{(call)} \quad \text{or} \quad N \cdot \max(K - \text{Index}_{actual}, 0) \quad \text{(put)}.$$

### 15.9.3 Baskets and composites

A basket weather derivative pays based on multiple weather indices — e.g., HDD in Chicago AND CDD in Phoenix. A composite index combines multiple variables into a single index — e.g., a "comfort index" combining temperature and humidity.

### 15.9.4 Exotic structures

- **Range accrual:** pays a coupon for each day the temperature is in a range — similar to rate range accruals.
- **Digital:** pays a fixed amount if the index exceeds a strike — similar to rate digitals.
- **Autocallable:** pays a coupon and knocks out if the index stays in a range — similar to rate autocallables.
- **Lookback:** pays based on the maximum/minimum temperature over the period.

## 15.10 Weather Derivative Pricing in Detail

### 15.10.1 Burn analysis

The simplest pricing method is **burn analysis** — use historical weather data to estimate the distribution of the weather index. For a temperature swap, compute the historical HDD/CDD for the same period over many years, fit a distribution (normal, lognormal, or empirical), and price the swap as the expected payoff under that distribution.

**Worked example — burn analysis for HDD swap.** Historical Chicago HDD for Jan–Mar over 30 years: mean = 1,500, std = 200. Assume normal distribution. The expected payoff of the swap (strike = 1,500) is $E[\text{HDD} - 1500] = 0$ — the swap is at par. For a call option with strike 1,700, the expected payoff is $E[\max(\text{HDD} - 1700, 0)] = \sigma \phi(d) + (\mu - K)(1 - \Phi(d))$ where $d = (K - \mu)/\sigma = (1700 - 1500)/200 = 1.0$. This gives ~$20$ per HDD — the option is worth ~$20,000 for $10,000 notional per HDD... wait, $N = 10,000$ per HDD, so the option is worth $10,000 \times 20 = 200{,}000$.

### 15.10.2 Regression-based pricing

For weather derivatives linked to energy prices (e.g., a temperature swap hedging electricity demand), the weather index is correlated with the energy price. Regression-based pricing uses historical data to estimate the relationship between weather and energy prices, then prices the weather derivative as a hedge for the energy price risk.

### 15.10.3 Monte Carlo with weather models

For more complex weather derivatives (e.g., options on rainfall, wind, or composite indices), Monte Carlo simulation of weather variables is used. Weather models (numerical weather prediction, stochastic weather generators) simulate the weather index's distribution, and the derivative is priced by averaging payoffs.

### 15.10.4 Actuarial pricing

For insurance-linked weather derivatives (e.g., a rainfall derivative for crop insurance), actuarial methods are used — the weather index's distribution is estimated from historical data and the derivative is priced as an insurance contract.

## 15.11 Weather Derivative Markets in Detail

### 15.11.1 Market structure

The weather derivatives market is OTC and small — dominated by a few dealers (utility companies, energy traders, reinsurers). The market is not as liquid as traditional derivatives — wider spreads, fewer counterparties, more bespoke structures.

### 15.11.2 Major exchanges

- **CME (Chicago Mercantile Exchange):** lists weather futures and options on HDD/CDD for major US cities — the most liquid weather derivatives market.
- **EEX (European Energy Exchange):** lists weather derivatives for European cities.
- **ASX (Australian Securities Exchange):** lists weather derivatives for Australian cities.
- **Over-the-counter:** bespoke weather derivatives for specific risks.

### 15.11.3 Market participants

- **Utilities:** hedge electricity/gas demand risk (temperature).
- **Agribusiness:** hedge crop yield risk (rainfall, temperature).
- **Insurers/reinsurers:** hedge weather-related insurance claims.
- **Energy traders:** speculate on weather-driven energy prices.
- **Hedge funds:** speculate on weather patterns and climate trends.

## 15.12 Weather Derivative Applications in Detail

### 15.12.1 Energy hedging

Utilities and energy companies use temperature derivatives to hedge demand risk — cold winters increase heating demand (HDD), hot summers increase cooling demand (CDD). A utility can buy a HDD swap to hedge the risk of a warm winter (low HDD → low demand → low revenue).

### 15.12.2 Agriculture hedging

Agribusinesses use rainfall and temperature derivatives to hedge crop yield risk — drought reduces yields, excessive rain causes flooding. A farmer can buy a rainfall put to hedge the risk of drought.

### 15.12.3 Insurance hedging

Insurers use weather derivatives to hedge weather-related claims — e.g., a hurricane insurer can buy a wind derivative to hedge the risk of a major hurricane. Reinsurers use weather derivatives to hedge catastrophe risk.

### 15.12.4 Renewable energy hedging

Wind and solar farms use weather derivatives to hedge revenue risk — low wind speeds reduce wind farm output, low solar radiation reduces solar farm output. A wind farm can buy a wind swap to hedge the risk of low wind.

## 15.13 Weather Derivative Risks in Detail

### 15.13.1 Basis risk

The weather index may not perfectly match the hedged risk — e.g., a utility hedges with Chicago HDD but its customers are in Milwaukee. The basis risk (the difference between the index and the actual risk) is a key challenge.

### 15.13.2 Model risk

Weather models are imperfect — the distribution of the weather index may be misestimated, especially for rare events (extreme temperatures, droughts). Model risk is a key concern for weather derivative pricing.

### 15.13.3 Climate change

Climate change is making historical weather data less predictive — the distribution of weather indices is shifting. Weather derivative pricing must account for non-stationarity — historical burn analysis may underestimate future volatility.

### 15.13.4 Liquidity risk

The weather derivatives market is small and illiquid — exiting a position may be difficult, especially for bespoke structures. Liquidity risk is a key concern for large positions.

## 15.14 The Future of Weather Derivatives

### 15.14.1 Climate change and weather risk

Climate change is increasing weather volatility — more extreme temperatures, more frequent droughts, more intense storms. This is driving demand for weather derivatives as a hedging tool for weather-related risks.

### 15.14.2 New weather indices

New weather indices are being developed — air quality indices, heat stress indices, and composite indices combining multiple weather variables. These indices expand the range of weather risks that can be hedged.

### 15.14.3 Technology

Technology is transforming weather derivatives — satellite data, IoT sensors, and machine learning are improving weather forecasting and index construction. The future of weather derivatives is more accurate, more liquid, and more accessible.

### 15.14.4 Regulatory developments

Regulators are paying more attention to weather derivatives — as the market grows, concerns about market manipulation, insider trading, and systemic risk are emerging. Regulatory frameworks for weather derivatives are still developing.

## 15.15 Weather Derivative Hedging in Detail

### 15.15.1 Utility hedging

Utilities use temperature derivatives to hedge demand risk — a warm winter reduces heating demand (low HDD → low revenue), a hot summer increases cooling demand (high CDD → high revenue). A utility can buy a HDD swap to hedge the risk of a warm winter, or sell a CDD swap to hedge the risk of a hot summer.

### 15.15.2 Agribusiness hedging

Agribusinesses use rainfall and temperature derivatives to hedge crop yield risk — drought reduces yields, excessive rain causes flooding. A farmer can buy a rainfall put to hedge the risk of drought, or buy a temperature swap to hedge the risk of extreme heat during flowering.

### 15.15.3 Insurance hedging

Insurers use weather derivatives to hedge weather-related claims — e.g., a hurricane insurer can buy a wind derivative to hedge the risk of a major hurricane. Reinsurers use weather derivatives to hedge catastrophe risk.

### 15.15.4 Renewable energy hedging

Wind and solar farms use weather derivatives to hedge revenue risk — low wind speeds reduce wind farm output, low solar radiation reduces solar farm output. A wind farm can buy a wind swap to hedge the risk of low wind, or a solar farm can buy a solar swap to hedge the risk of low radiation.

## 15.16 Weather Derivative Pricing in Practice

### 15.16.1 Model selection

The choice of pricing model depends on the product:

- **Temperature swaps/options:** burn analysis (historical data) or Monte Carlo (weather models) — for HDD/CDD indices.
- **Rainfall/snowfall:** Monte Carlo (weather models) or actuarial methods — for precipitation indices.
- **Wind/solar:** Monte Carlo (weather models) — for wind/solar indices.
- **Exotics:** Monte Carlo or actuarial methods — for range accruals, digitals, autocallables.

### 15.16.2 Calibration

Weather derivatives are priced off historical weather data — the calibration is the estimation of the weather index's distribution. Burn analysis uses historical data directly; Monte Carlo uses weather models; actuarial methods use insurance data.

### 15.16.3 Hedging

Weather derivatives are hedged by the underlying weather index — e.g., a utility hedges with HDD swaps, a farmer hedges with rainfall puts. The hedge is not perfect — basis risk (the difference between the index and the actual risk) remains.

## 15.17 Weather Derivative Pricing in Practice

### 15.17.1 Model selection

The choice of pricing model depends on the product:

- **Temperature swaps/options:** burn analysis (historical data) or Monte Carlo (weather models) — for HDD/CDD indices.
- **Rainfall/snowfall:** Monte Carlo (weather models) or actuarial methods — for precipitation indices.
- **Wind/solar:** Monte Carlo (weather models) — for wind/solar indices.
- **Exotics:** Monte Carlo or actuarial methods — for range accruals, digitals, autocallables.

### 15.17.2 Calibration

Weather derivatives are priced off historical weather data — the calibration is the estimation of the weather index's distribution. Burn analysis uses historical data directly; Monte Carlo uses weather models; actuarial methods use insurance data.

### 15.17.3 Hedging

Weather derivatives are hedged by the underlying weather index — e.g., a utility hedges with HDD swaps, a farmer hedges with rainfall puts. The hedge is not perfect — basis risk (the difference between the index and the actual risk) remains.

**References:** Jewson & Brix (2005), *Weather Derivative Valuation*; Benth & Benth (2014), *Modeling and Pricing in Financial Markets for Weather Derivatives*; CME Group (2023), *Weather Futures and Options*; World Meteorological Organization (2023), *Climate and Weather Services*; IPCC (2021), *Climate Change 2021: The Physical Science Basis*.
