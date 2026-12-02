---
title: "22.17 — LNG Markets and Natural Gas Trading Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/17_lng_markets.md
document_type: document
last_reviewed: 2026-11-30
---
# 22.17 — LNG Markets and Natural Gas Trading Strategies

## 1. The Global LNG Market

Liquefied natural gas (LNG) has transformed natural gas from a regional
commodity into a globally traded one. LNG — natural gas cooled to -162°C
and transported by ship — allows gas to be traded across oceans, creating
a global market linking US (Henry Hub), European (TTF), and Asian (JKM)
prices. Global LNG trade reached ~400 million tonnes (~550 Bcm) in 2023,
growing ~5%/year. This chapter covers LNG market structure, pricing
mechanisms, shipping economics, and trading strategies.




## 2. LNG Market Structure

### 2.1 Producers and exporters

- **Qatar:** Largest exporter (~80 Mtpa), North Field expansion to
  ~110 Mtpa by 2027.
- **Australia:** Second-largest (~70 Mtpa), coal-bed methane and
  conventional.
- **US:** Third-largest and fastest-growing (~90 Mtpa by 2025), shale
  gas liquefaction.
- **Russia:** ~30 Mtpa (Sakhalin, Yamal).
- **Malaysia, Indonesia, Nigeria, Algeria, Oman:** Significant exporters.

### 2.2 Importers

- **Japan:** Largest importer (~70 Mtpa), post-Fukushima nuclear shutdown.
- **China:** Fastest-growing importer (~70 Mtpa), coal-to-gas switching.
- **South Korea, India, Taiwan:** Major Asian importers.
- **Europe:** Growing importer post-2022 (Russian pipeline gas replaced
  by LNG).

### 2.3 Market participants

- **Producers:** National oil companies (QatarEnergy, Petronas),
  majors (Shell, BP, TotalEnergies), independents.
- **Traders:** Vitol, Trafigura, Glencore, Gunvor, Mercuria — intermediate
  between producers and buyers.
- **Buyers:** Utilities, industrial users, traders.
- **Shipowners:** Flex LNG, Golar LNG, Dynagas, Awilco — own/charter LNG
  carriers.

## 3. LNG Pricing Mechanisms

### 3.1 Oil-linked pricing (legacy)

Historically, LNG was priced as a percentage of crude oil (Japan Crude
Cocktail, JCC):

$$P_{LNG} = \alpha \times P_{oil} + \beta,$$

where $\alpha$ is typically 12–15% (oil parity slope). This linked LNG
to oil prices — when oil was $100/bbl, LNG was ~$15–18/MMBtu.

### 3.2 Hub-linked pricing (modern)

Increasing share of LNG is priced off gas hubs:

- **JKM (Japan Korea Marker):** Asian benchmark, ~30% of Asian LNG.
- **TTF (Title Transfer Facility):** European benchmark, growing share.
- **Henry Hub:** US benchmark for US-domestic contracts.

### 3.3 Spot vs contract

- **Spot/short-term:** ~30% of trade, priced off JKM/TTF.
- **Long-term contracts:** 15–25 year contracts, oil-linked or hub-linked
  with take-or-pay provisions.

## 4. LNG Shipping Economics

### 4.1 LNG carriers

- **Size:** ~175,000 m³ capacity (Q-Max), ~155,000 m³ (Q-Flex).
- **Fleet:** ~600 LNG carriers globally.
- **Charter rates:** ~$50,000–150,000/day (varies with demand).

### 4.2 Shipping routes

- **Qatar→Asia:** ~6,500 nautical miles, ~20 days.
- **US→Asia:** ~10,000 nautical miles, ~30 days.
- **US→Europe:** ~5,000 nautical miles, ~15 days.
- **Australia→Asia:** ~4,000 nautical miles, ~10 days.

### 4.3 Freight economics

- **Voyage costs:** Bunker fuel, port fees, canal tolls (Panama/Suez).
- **Time charter:** Fixed daily rate for vessel availability.
- **Spot charter:** Per-voyage rate, varies with demand.

## 5. LNG Trading Strategies

### 5.1 Arbitrage trading

Trade price differentials between regions:

- **US→Asia:** Export US LNG when JKM > Henry Hub + shipping + liquefaction.
- **Atlantic→Pacific:** Move LNG from Atlantic to Asian markets when
  price differential exceeds shipping costs.
- **Regional arbitrage:** Exploit TTF vs JKM spreads.

### 5.2 Calendar spreads

Trade LNG futures term structure:

- **Winter vs summer:** Winter demand higher → winter contracts premium.
- **Backwardation/contango:** Trade curve shape.

### 5.3 Volatility trading

LNG options and structured products:

- **JKM options:** Exchange-traded and OTC options on JKM.
- **TTF options:** European gas options.
- **Swing options:** Right to adjust delivery volumes.

## 6. LNG Market Drivers

### 6.1 Supply factors

- **New liquefaction capacity:** US, Qatar expansions.
- **Feedgas prices:** Henry Hub, associated gas, coal-bed methane.
- **Project delays:** Regulatory, financing, construction issues.

### 6.2 Demand factors

- **Asian demand:** China, India, Japan, South Korea.
- **European demand:** Post-2022 structural increase.
- **Coal-to-gas switching:** When gas is competitive with coal.
- **Industrial demand:** Fertilizer, chemicals, steel.

### 6.3 Geopolitical factors

- **Russia-Ukraine:** European LNG demand surge, Russian LNG sanctions.
- **US-China tensions:** Trade restrictions on LNG.
- **Middle East instability:** Qatar supply risk.

## 7. Worked Example: LNG Arbitrage Trade

**Scenario:** Henry Hub $3/MMBtu, JKM $12/MMBtu.

**Costs:**

- Liquefaction: $3/MMBtu
- Shipping (US→Asia): $2/MMBtu
- Regasification: $0.5/MMBtu
- Total: $5.5/MMBtu

**Margin:** $12 - $3 - $5.5 = $3.5/MMBtu profit.

**Trade:** Buy US LNG at Henry Hub + liquefaction ($6/MMBtu), sell at
JKM ($12/MMBtu) → $6/MMBtu gross margin, $3.5/MMBtu net.

**Risk:** JKM- Henry Hub spread can narrow; shipping costs vary; contract
terms (take-or-pay) create volume risk.

## 8. Key References

- GIIGNL (International Group of Liquefied Natural Gas Importers) data.
- IEA (International Energy Agency) gas market reports.
- Platts JKM and TTF price assessments.
- BloombergNEF LNG research.
- Energy Intelligence LNG reports.
- GIE (Gas Infrastructure Europe) data.
