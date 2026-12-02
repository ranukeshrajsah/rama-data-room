---
title: "22.18 Agricultural Derivatives Deep Dive, Power Derivatives/Shape Risk, and LNG Shipping Markets"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/18_AGRICULTURAL_DERIVATIVES_POWER_SHAPE_LNG_SHIPPING.md
document_type: document
last_reviewed: 2026-11-30
---
# 22.18 Agricultural Derivatives Deep Dive, Power Derivatives/Shape Risk, and LNG Shipping Markets

## 1. Introduction

This file covers three specialized commodity areas: (i) **agricultural derivatives** — grain, livestock, and soft commodity futures/options with unique seasonality and storage economics; (ii) **power derivatives** — electricity futures, options, and the unique **shape risk** of forward curves; and (iii) **LNG shipping markets** — freight rates, vessel chartering, and the linkage between gas prices and shipping costs. Canonical references: Hull (Options, Futures); Eydeland & Wolyniec (Energy and Power Risk Management); International Group of Liquefied Natural Gas Importers (GIIGNL).

## 2. Agricultural Derivatives

### 2.1 Grain markets

Major grain futures:

| Commodity | Exchange | Contract size | Key drivers |
|---|---|---|---|
| Corn | CBOT | 5,000 bushels | US ethanol, feed demand |
| Wheat | CBOT/KC | 5,000 bushels | Black Sea exports, weather |
| Soybeans | CBOT | 5,000 bushels | China demand, crush margins |
| Rice | CME | 200,000 lbs | Asian demand, weather |

### 2.2 Seasonality and storage

Agricultural commodities have strong **seasonal patterns**:

- **Planting season** (spring): price uncertainty peaks → implied vol high.
- **Growing season** (summer): weather risk → vol spikes.
- **Harvest** (fall): supply arrives → prices fall, storage costs matter.
- **Storage season** (winter): carry costs, basis narrowing.

**Storage economics**: the **cost of carry** for grains = storage + interest + insurance - convenience yield. When carry is high, contango (futures > spot); when low, backwardation (futures < spot).

### 2.3 Basis and hedging

**Basis** = local cash price - futures price. Basis risk is the risk that basis changes between hedge initiation and closing.

**Worked example 2.1.** Farmer expects 10,000 bushels corn harvest in 3 months. Sells December futures at $4.50/bu. At harvest, local cash price = $4.30, futures = $4.40 → basis = -$0.10. Effective price = $4.40 - $0.10 = $4.30. If basis widened to -$0.20, effective price = $4.20 — basis risk materializes.

### 2.4 Options and spreads

- **Grain options**: puts/calls on futures, used for price protection.
- **Calendar spreads**: long/short different delivery months — trade seasonality.
- **Inter-commodity spreads**: corn-soybean, wheat-corn — crush margins, feed substitution.
- **Weather derivatives**: temperature/precipitation contracts for crop insurance.

## 3. Power Derivatives and Shape Risk

### 3.1 Electricity market structure

Electricity is unique:

- **Non-storable**: must be consumed when produced (limited storage via batteries/pumped hydro).
- **Network constrained**: transmission bottlenecks create **nodal pricing** — different prices at different locations.
- **Real-time vs. day-ahead**: two-settlement markets with price volatility.

### 3.2 Power forward curve

Power forward curves are **not smooth** like other commodities — they have **spikes** at peak hours, **shape** (daily/weekly patterns), and **seasonality**.

**Shape risk**: the risk that the **shape** of the forward curve changes (e.g., peak/off-peak spread widens/narrows). This is unique to power because:

- Load profiles are predictable but weather-dependent.
- Generation mix changes (renewables → more volatile).
- Transmission constraints create locational price differences.

### 3.3 Power derivatives

| Derivative | Underlying | Use |
|---|---|---|
| Futures | Day-ahead or real-time prices | Hedging, speculation |
| Options | Futures prices | Price protection |
| Swing options | Quantity flexibility | Load following |
| Spark spread options | Power - fuel cost | Generation margin |
| Virtual transmission | Nodal price differences | Congestion trading |

**Worked example 3.1.** A generator sells 100 MW peak power at $50/MWh forward. Realized price = $80/MWh → loses $30/MWh × 100 MW × 4 hours = $12k/day. To hedge, buy call options on peak power or sell spark spread options.

### 3.4 Shape risk modeling

Power forward curves are modeled as:

$$F(t, T) = F_{\text{base}}(T) + F_{\text{shape}}(t, T) + F_{\text{seasonal}}(t, T) + \epsilon$$

where $F_{\text{shape}}$ captures hourly/daily patterns, $F_{\text{seasonal}}$ captures monthly/annual patterns. Shape risk = volatility of $F_{\text{shape}}$ — typically 20–50% of total vol.

## 4. LNG Shipping Markets

### 4.1 LNG value chain

1. **Production**: natural gas liquefaction at export terminals.
2. **Shipping**: LNG carriers transport liquefied gas.
3. **Regasification**: import terminals convert back to gas.
4. **Trading**: spot and long-term contracts.

### 4.2 Freight rate drivers

LNG freight rates (typically $30k–$200k/day for modern carriers) depend on:

- **Distance**: longer routes → higher rates.
- **Fleet supply**: newbuild deliveries, scrapping.
- **Demand**: seasonal (winter heating), economic growth.
- **Bunker fuel costs**: fuel is ~50% of operating cost.
- **Charter type**: spot vs. time charter vs. voyage charter.

### 4.3 LNG shipping derivatives

- **Freight futures**: contracts on LNG freight rates (PLATTS index).
- **Route options**: options on specific routes (e.g., US Gulf → Japan).
- **Time charter equivalents**: annualized freight rate benchmarks.

### 4.4 LNG price linkage

LNG prices are linked to:

- **Henry Hub** (US): domestic gas price.
- **TTF** (Europe): European gas price.
- **JKM** (Asia): Asian spot LNG price.
- **Oil-linked contracts**: legacy pricing (oil basket × slope + constant).

**Worked example 4.1.** US LNG cargo to Japan: shipping cost $60k/day × 20 days = $1.2M. Cargo size ~70,000 m³ LNG ≈ 48 Bcf gas. Shipping cost per MMBtu = $1.2M / 48,000 MMBtu = $25/MMBtu — significant vs. Henry Hub ~$3/MMBtu. Arbitrage: if JKM - Henry Hub > $25/MMBtu, profitable to export.

## 5. Canonical References

- Hull, J. (2022). *Options, Futures, and Other Derivatives*, 10th ed.
- Eydeland, A., Wolyniec, K. (2003). *Energy and Power Risk Management*, Wiley.
- Clewlow, L., Strickland, C. (2000). *Energy Derivatives*, Prentice Hall.
- GIIGNL Annual Report (LNG trade statistics).
- PLATTS LNG freight assessments.
- CME/ICE agricultural futures contract specifications.

## 6. Exercises

1. Corn farmer: expects 50,000 bushels harvest in 4 months. December futures at $4.50. At harvest, cash = $4.20, futures = $4.30. Compute effective price and basis risk.
2. Power forward curve: peak $60/MWh, off-peak $30/MWh, shape spread $30. If shape vol is 40%, compute 1-month VaR for a 100 MW peak position.
3. LNG arbitrage: Henry Hub $3/MMBtu, JKM $15/MMBtu, shipping $25/MMBtu, liquefaction $2/MMBtu, regas $1/MMBtu. Is US→Asia export profitable? Compute margin.
4. Design a power portfolio hedge: 500 MW generation, 70% baseload, 30% peaker. What derivatives hedge shape risk vs. volume risk?
