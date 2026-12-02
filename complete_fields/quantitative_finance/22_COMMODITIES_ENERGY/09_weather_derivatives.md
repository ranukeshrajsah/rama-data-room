---
title: "22.09 — Weather Derivatives and Commodity-Linked Financial Products"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/09_weather_derivatives.md
document_type: document
last_reviewed: 2026-11-30
example: "If daily average temperature is 75°F:"
---
# 22.09 — Weather Derivatives and Commodity-Linked Financial Products

## 1. Weather Risk and the Case for Weather Derivatives

Weather is the largest source of non-diversifiable risk for many industries:
agriculture (drought, frost, flooding), energy (heating/cooling demand,
hurricane disruption), insurance (catastrophe losses), and retail (foot
traffic). Weather derivatives — financial contracts whose payoff depends on
weather variables (temperature, rainfall, snowfall, wind speed) — allow
market participants to hedge or speculate on weather risk without
physical exposure.

This chapter covers weather derivative instruments, pricing models,
market structure, and applications in agriculture, energy, and insurance.

## 2. Weather Derivative Instruments

### 2.1 Heating Degree Days (HDD) and Cooling Degree Days (CDD)

The most common weather variables are **degree days**:

- **HDD:** Measures heating demand. $HDD = \max(0, T_{\text{base}} - T_{\text{avg}})$
  where $T_{\text{base}} = 65°F$ (18°C) for US markets.
- **CDD:** Measures cooling demand. $CDD = \max(0, T_{\text{avg}} - T_{\text{base}})$.

**Example:** If daily average temperature is 75°F:

- $HDD = \max(0, 65 - 75) = 0$
- $CDD = \max(0, 75 - 65) = 10$

Monthly HDD/CDD are summed over all days in the month.

### 2.2 Weather futures

Exchange-traded weather futures (CME):

- **Contracts:** HDD/CDD futures for major US cities (NYC, Chicago, Miami,
  Dallas, etc.).
- **Settlement:** Based on NOAA weather station data.
- **Payoff:** $\text{Payoff} = (\text{Realized HDD} - \text{Strike HDD})
  \times \text{Multiplier}$.

**Example:** Buy 1 HDD futures contract at strike 500 HDD for January NYC.
If realized HDD = 600, payoff = $(600 - 500) \times \$20 = \$2,000$.

### 2.3 Weather options

Over-the-counter weather options:

- **Calls/puts:** Payoff depends on HDD/CDD exceeding/not exceeding strike.
- **Rainfall options:** Payoff based on precipitation amounts.
- **Snowfall options:** Payoff based on snowfall amounts.
- **Wind options:** Payoff based on wind speed (for wind power).

### 2.4 Catastrophe bonds and weather-linked securities

- **Cat bonds:** Insurance-linked securities that pay out on catastrophe
  events (hurricanes, earthquakes).
- **Weather-linked notes:** Structured products with weather-based payoffs.
- **Parametric insurance:** Automatic payouts based on weather triggers.

## 3. Weather Derivative Pricing

### 3.1 Temperature modeling

Temperature is modeled as a stochastic process:

$$dT = \kappa(\mu(t) - T)dt + \sigma dW,$$

where $\mu(t)$ is a seasonal mean function, $\kappa$ is mean reversion,
$\sigma$ is volatility, and $dW$ is Brownian motion.

**Key features:**

- **Seasonality:** Mean temperature follows annual cycle.
- **Mean reversion:** Temperature reverts to seasonal mean.
- **Volatility clustering:** Volatility higher in winter/summer.
- **Autocorrelation:** Daily temperatures are autocorrelated.

### 3.2 HDD/CDD distribution

Monthly HDD/CDD are approximately normally distributed:

$$HDD \sim N(\mu_{HDD}, \sigma_{HDD}^2),$$

where $\mu_{HDD}$ is the seasonal mean and $\sigma_{HDD}$ is the standard
deviation.

**Futures pricing:**

$$F_{HDD} = E[HDD] = \mu_{HDD}$$

under risk-neutral measure (assuming no risk premium).

**Options pricing:** Use Black-Scholes-like formula:

$$C = e^{-rT}[\mu_{HDD} N(d_1) - K N(d_2)],$$

where $d_1 = \frac{\ln(\mu_{HDD}/K) + 0.5\sigma^2 T}{\sigma\sqrt{T}}$,
$d_2 = d_1 - \sigma\sqrt{T}$.

### 3.3 Weather risk premia

Weather derivatives may have risk premia:

- **Hedging demand:** Energy companies hedge heating/cooling demand.
- **Insurance demand:** Insurers hedge catastrophe risk.
- **Speculative demand:** Traders speculate on weather forecasts.

**Empirical evidence:** Weather futures often trade at a premium to
expected HDD/CDD — the "weather risk premium."

## 4. Market Structure

### 4.1 Exchange-traded markets

- **CME (Chicago Mercantile Exchange):** HDD/CDD futures and options for
  major US cities.
- **EEX (European Energy Exchange):** HDD/CDD futures for European cities.
- **ASX (Australian Securities Exchange):** HDD/CDD futures for Australian
  cities.

### 4.2 OTC markets

- **Banks:** Offer customized weather derivatives.
- **Insurance companies:** Use weather derivatives for hedging.
- **Energy companies:** Hedge weather-related demand risk.
- **Agricultural companies:** Hedge weather-related yield risk.

### 4.3 Market size

Weather derivatives market is relatively small:

- **CME HDD/CDD futures:** ~10,000 contracts/day.
- **OTC weather derivatives:** ~$1–2 billion notional.
- **Cat bonds:** ~$40 billion outstanding.

## 5. Applications

### 5.1 Energy sector

- **Natural gas utilities:** Hedge heating demand risk.
- **Electric utilities:** Hedge cooling demand risk.
- **Power generators:** Hedge revenue risk from weather variability.

**Example:** A gas utility in Chicago buys HDD futures to hedge against
mild winter (low heating demand → low revenue).

### 5.2 Agriculture

- **Crop insurance:** Parametric insurance based on rainfall/temperature.
- **Futures hedging:** Farmers hedge yield risk with weather derivatives.
- **Input suppliers:** Hedge demand risk for fertilizers, seeds.

**Example:** A corn farmer buys rainfall options to hedge against drought
(low rainfall → low yield → low revenue).

### 5.3 Insurance

- **Catastrophe bonds:** Transfer catastrophe risk to capital markets.
- **Parametric insurance:** Automatic payouts based on weather triggers.
- **Reinsurance:** Weather derivatives as reinsurance alternative.

**Example:** An insurer issues cat bonds that pay out if hurricane
wind speeds exceed 150 mph in Florida.

### 5.4 Retail and consumer

- **Retailers:** Hedge foot traffic risk (weather affects shopping).
- **Restaurants:** Hedge patio dining revenue (weather-dependent).
- **Theme parks:** Hedge attendance risk (weather-dependent).

## 6. Challenges and Limitations

### 6.1 Basis risk

Weather derivatives are based on specific weather stations, not the
hedger's actual exposure:

- **Location basis:** Weather at hedger's location may differ from
  station.
- **Measurement basis:** Different measurement methods (temperature,
  humidity, wind).
- **Time basis:** Different time periods (daily vs monthly).

### 6.2 Model risk

Weather derivative pricing relies on models that may be wrong:

- **Temperature models:** May not capture extreme events.
- **Volatility models:** May underestimate tail risk.
- **Correlation models:** May not capture spatial correlations.

### 6.3 Liquidity risk

Weather derivative markets are relatively illiquid:

- **Low volume:** Few contracts traded.
- **Wide spreads:** Bid-ask spreads can be large.
- **Limited counterparties:** Few market makers.

## 7. Worked Example: HDD Futures Hedging

**Scenario:** Natural gas utility in Chicago, winter heating season.

**Exposure:** $10M revenue at risk if winter is mild (low HDD → low gas
sales).

**Hedge:** Buy 500 HDD futures contracts at strike 500 HDD for January.

**Contract specifications:**

- Contract size: $20 per HDD.
- Settlement: Based on NOAA Chicago weather station.

**Outcomes:**

- **Cold winter (HDD = 700):** Payoff = $(700 - 500) \times 500 \times
  \$20 = \$2,000,000$. Revenue increases, hedge profits offset.
- **Mild winter (HDD = 300):** Payoff = $(300 - 500) \times 500 \times
  \$20 = -\$2,000,000$. Revenue decreases, hedge losses offset.
- **Normal winter (HDD = 500):** Payoff = $0$. No gain/loss.

**Key insight:** Weather derivatives provide effective hedging against
weather-related revenue risk.

## 8. Key References

- CME HDD/CDD futures specifications.
- NOAA weather data; National Weather Service.
- Energy Exports LLC weather derivative research.
- WeatherRisk Analytics research.
- Munich Re cat bond reports.
- Swiss Re sigma reports on weather risk.
